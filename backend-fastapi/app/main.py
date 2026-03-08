"""
FastAPI 应用入口
挂载所有路由、配置 CORS 跨域、静态文件、全局异常处理
对应原 LostFoundApplication.java + WebMvcConfig.java
"""

import os
from pathlib import Path
from contextlib import asynccontextmanager

from fastapi import FastAPI, Request
from fastapi.middleware.cors import CORSMiddleware
from fastapi.staticfiles import StaticFiles
from fastapi.responses import JSONResponse

from app.config import settings
from app.database import engine, Base

# 导入所有 ORM 模型（确保建表时能发现它们）
from app.models.user import User
from app.models.item import Item
from app.models.message import Message
from app.models.notification import Notification

# 导入所有路由模块
from app.routers import auth, posts, user, my_posts, messages, upload, admin


@asynccontextmanager
async def lifespan(app: FastAPI):
    """应用生命周期管理：启动时创建上传目录"""
    # 创建上传目录
    upload_dir = Path(settings.UPLOAD_PATH).resolve()
    upload_dir.mkdir(parents=True, exist_ok=True)
    yield


# 创建 FastAPI 应用实例
app = FastAPI(
    title="校园失物招领系统",
    description="校园失物招领智能匹配系统后端 API（FastAPI 版）",
    version="2.0.0",
    docs_url="/api/docs",       # Swagger 文档路径
    redoc_url="/api/redoc",     # ReDoc 文档路径
    openapi_url="/api/openapi.json",
    lifespan=lifespan,
)


# ============ CORS 跨域配置（对应原 WebMvcConfig.addCorsMappings）============
app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],         # 允许所有来源
    allow_credentials=True,      # 允许携带凭证
    allow_methods=["*"],         # 允许所有HTTP方法
    allow_headers=["*"],         # 允许所有请求头
    max_age=3600,                # 预检请求缓存1小时
)


# ============ 全局异常处理（对应原 GlobalExceptionHandler）============
@app.exception_handler(Exception)
async def global_exception_handler(request: Request, exc: Exception):
    """捕获所有未处理异常，返回统一错误格式"""
    return JSONResponse(
        status_code=200,  # 保持与原Java端一致，业务错误仍返回200
        content={
            "code": 500,
            "message": str(exc),
            "data": None,
        }
    )


# ============ 注册所有路由（挂载在 /api 前缀下）============
# 所有路由统一添加 /api 前缀，与前端 baseURL: '/api' 保持兼容
api_prefix = "/api"

app.include_router(auth.router, prefix=api_prefix)
app.include_router(posts.router, prefix=api_prefix)
app.include_router(user.router, prefix=api_prefix)
app.include_router(my_posts.router, prefix=api_prefix)
app.include_router(messages.router, prefix=api_prefix)
app.include_router(upload.router, prefix=api_prefix)
app.include_router(admin.router, prefix=api_prefix)


# ============ 静态文件挂载（对应原 WebMvcConfig.addResourceHandlers）============
# 挂载上传文件目录，通过 /api/uploads/ 访问
upload_dir = Path(settings.UPLOAD_PATH).resolve()
upload_dir.mkdir(parents=True, exist_ok=True)
app.mount("/api/uploads", StaticFiles(directory=str(upload_dir)), name="uploads")


# ============ 应用启动入口 ============
if __name__ == "__main__":
    import uvicorn
    uvicorn.run(
        "app.main:app",
        host="0.0.0.0",
        port=settings.SERVER_PORT,
        reload=True,  # 开发模式下自动重载
    )
