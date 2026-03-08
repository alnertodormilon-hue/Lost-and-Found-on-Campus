"""
文件上传与AI图像识别路由
提供图片上传和通义千问OCR识别接口，对应原 UploadController.java
"""

import uuid
import base64
import io
from pathlib import Path

from fastapi import APIRouter, UploadFile, File
import httpx
from PIL import Image

from app.config import settings
from app.utils import result

# 创建路由器
router = APIRouter(tags=["上传与AI"])


@router.post("/upload/image")
async def upload_image(file: UploadFile = File(...)):
    """
    图片上传接口
    接收 multipart/form-data 格式的文件，保存到 uploads 目录
    返回访问URL
    """
    try:
        # 检查文件类型
        content_type = file.content_type or ""
        if not content_type.startswith("image/"):
            return result.error("只能上传图片文件")

        # 创建上传目录（绝对路径）
        upload_dir = Path(settings.UPLOAD_PATH).resolve()
        upload_dir.mkdir(parents=True, exist_ok=True)

        # 生成唯一文件名
        original_name = file.filename or "upload.jpg"
        extension = Path(original_name).suffix or ".jpg"
        new_filename = f"{uuid.uuid4()}{extension}"

        # 保存文件
        file_path = upload_dir / new_filename
        content = await file.read()
        file_path.write_bytes(content)

        # 返回访问URL
        file_url = settings.UPLOAD_ACCESS_URL + new_filename
        return result.success({"url": file_url})

    except Exception as e:
        return result.error(f"上传失败：{str(e)}")


@router.post("/ai/ocr-recognize")
async def ocr_recognize(file: UploadFile = File(...)):
    """
    AI 图像识别接口
    使用通义千问大模型分析物品图片，提取名称、描述、地点信息
    对应原 Java 端的 ocrRecognize 方法
    """
    try:
        # 1. 读取并压缩图片（使用 Pillow 替代 javax.imageio）
        file_bytes = await file.read()
        image = Image.open(io.BytesIO(file_bytes))

        # 等比缩放：最大边不超过 512 像素
        max_side = 512
        orig_width, orig_height = image.size
        if orig_width > max_side or orig_height > max_side:
            scale = min(max_side / orig_width, max_side / orig_height)
            new_size = (int(orig_width * scale), int(orig_height * scale))
            image = image.resize(new_size, Image.LANCZOS)

        # 转换为 RGB 模式（避免 PNG 透明通道问题）
        if image.mode != "RGB":
            image = image.convert("RGB")

        # 压缩为 JPEG，质量 50%
        buffer = io.BytesIO()
        image.save(buffer, format="JPEG", quality=50)
        buffer.seek(0)

        # 转为 Base64
        base64_image = base64.b64encode(buffer.read()).decode("utf-8")
        image_url = f"data:image/jpeg;base64,{base64_image}"

        # 2. 构造发送给通义千问大模型的请求
        # 针对校园失物招领场景精心设计的提示词
        prompt = (
            "你是一个校园失物招领系统的AI助手。用户正在发布一条寻物/招领信息，上传了一张物品照片。"
            "请你仔细观察图片，提取以下信息并以纯JSON格式返回（不要使用markdown代码块包裹）：\n"
            "1. name: 图中丢失/拾得物品的名称（简短准确，例如：黑色钱包、蓝色水杯、校园卡）\n"
            "2. description: 仅针对该物品本身的外观特征描述（颜色、形状、尺寸、材质、品牌标识、磨损痕迹等显著辨识特征），"
            "以及图片中能看到的周围环境特征（如桌面、地面、草坪等），要求语句通顺自然\n"
            "3. location: 根据图片背景环境推测可能的拾取/丢失地点（如教室、食堂、图书馆、操场等，如果无法判断则返回空字符串）\n"
            '直接返回JSON对象，格式：{"name":"", "description":"", "location":""}'
        )

        request_body = {
            "model": settings.AI_MODEL,
            "messages": [
                {
                    "role": "user",
                    "content": [
                        {"type": "text", "text": prompt},
                        {"type": "image_url", "image_url": {"url": image_url}},
                    ],
                }
            ],
        }

        headers = {
            "Content-Type": "application/json",
        }
        if settings.AI_API_KEY:
            headers["Authorization"] = f"Bearer {settings.AI_API_KEY}"

        # 3. 发送请求（使用 httpx 替代 RestTemplate）
        async with httpx.AsyncClient(timeout=60.0) as client:
            response = await client.post(
                settings.AI_BASE_URL,
                json=request_body,
                headers=headers,
            )

        # 4. 解析结果
        if response.status_code == 200:
            resp_data = response.json()
            choices = resp_data.get("choices", [])
            if choices:
                content_str = choices[0].get("message", {}).get("content", "")

                # 清洗：移除可能的 Markdown 代码块标记
                content_str = content_str.replace("```json", "").replace("```", "").strip()

                import json
                parsed = json.loads(content_str)
                return result.success(parsed)

        return result.error("AI 图像识别失败，模型服务未能成功返回信息结构")

    except Exception as e:
        return result.error(f"AI 图像识别发生系统异常：{str(e)}")
