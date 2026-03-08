"""
私信消息路由
提供发送消息、聊天记录、会话列表、已读标记、未读计数接口
对应原 MessageController.java
使用 BackgroundTasks 异步发送通知，体现异步处理思维
"""

from fastapi import APIRouter, Depends, Query, BackgroundTasks
from sqlalchemy.orm import Session

from app.database import get_db, SessionLocal
from app.middleware.auth import get_current_user
from app.services import message_service, notification_service
from app.models.user import User
from app.utils import result

# 创建路由器
router = APIRouter(prefix="/messages", tags=["私信模块"])


def _send_notification_async(sender_id: int, receiver_id: int, content: str):
    """
    异步发送通知任务
    使用 FastAPI BackgroundTasks 在后台静默执行，接口即时返回响应给前端
    体现"异步处理"思维
    """
    # 创建独立的数据库会话（后台任务在不同线程中运行）
    db = SessionLocal()
    try:
        # 获取发送者昵称
        sender = db.query(User).filter(User.id == sender_id).first()
        sender_name = sender.nickname if sender else "有人"

        # 构建通知内容
        notify_title = "收到一条新私信"
        preview = content[:20] + "..." if len(content) > 20 else content
        notify_content = f"{sender_name} 给你发来了一条私信，快去看看吧！\n内容：{preview}"

        # 发送通知
        notification_service.send_notification(
            db, receiver_id, "message", notify_title, notify_content, sender_id
        )
    finally:
        db.close()


@router.post("/send")
def send_message(
    body: dict,
    background_tasks: BackgroundTasks,
    db: Session = Depends(get_db),
    current_user: dict = Depends(get_current_user),
):
    """
    发送私信
    请求体: {"receiverId": 123, "itemId": 456, "content": "hello"}
    使用 BackgroundTasks 异步创建通知
    """
    sender_id = current_user["user_id"]
    receiver_id = int(body.get("receiverId", 0))
    item_id = int(body["itemId"]) if body.get("itemId") else None
    content = body.get("content", "").strip()

    # 参数验证
    if not content:
        return result.error("消息内容不能为空")
    if sender_id == receiver_id:
        return result.error("不能给自己发送消息")

    # 保存消息到数据库
    message_service.send_message(db, sender_id, receiver_id, item_id, content)

    # 异步发送通知（不阻塞接口响应）
    background_tasks.add_task(_send_notification_async, sender_id, receiver_id, content)

    return result.success()


@router.get("/chat")
def get_chat_history(
    otherUserId: int = Query(..., description="对方用户ID"),
    itemId: int = Query(default=None, description="关联物品ID"),
    db: Session = Depends(get_db),
    current_user: dict = Depends(get_current_user),
):
    """获取与某用户的聊天记录"""
    user_id = current_user["user_id"]
    # 同时标记对方发来的消息为已读
    message_service.mark_as_read(db, user_id, otherUserId)
    data = message_service.get_chat_history(db, user_id, otherUserId, itemId)
    return result.success(data)


@router.get("/conversations")
def get_conversations(
    db: Session = Depends(get_db),
    current_user: dict = Depends(get_current_user),
):
    """获取当前用户的所有会话列表"""
    data = message_service.get_conversations(db, current_user["user_id"])
    return result.success(data)


@router.put("/read")
def mark_as_read(
    otherUserId: int = Query(..., description="对方用户ID"),
    db: Session = Depends(get_db),
    current_user: dict = Depends(get_current_user),
):
    """标记与某用户的消息为已读"""
    message_service.mark_as_read(db, current_user["user_id"], otherUserId)
    return result.success()


@router.get("/unread-count")
def get_unread_count(
    db: Session = Depends(get_db),
    current_user: dict = Depends(get_current_user),
):
    """获取当前用户的未读消息总数"""
    count = message_service.get_unread_count(db, current_user["user_id"])
    return result.success(count)
