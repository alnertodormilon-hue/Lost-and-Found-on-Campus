"""
通知服务层
处理通知发送、查询、已读标记等业务逻辑，对应原 NotificationServiceImpl.java
"""

from sqlalchemy.orm import Session
from sqlalchemy import text

from app.models.notification import Notification


def get_user_notifications(db: Session, user_id: int) -> list[dict]:
    """获取用户的所有通知（按创建时间倒序）"""
    notifications = db.query(Notification).filter(
        Notification.user_id == user_id,
        Notification.deleted == 0
    ).order_by(Notification.created_at.desc()).all()

    return [_notification_to_dict(n) for n in notifications]


def get_unread_count(db: Session, user_id: int) -> int:
    """获取用户的未读通知数"""
    result = db.execute(text(
        "SELECT COUNT(*) FROM notification WHERE user_id = :user_id AND is_read = 0 AND deleted = 0"
    ), {"user_id": user_id}).scalar()
    return result or 0


def mark_all_read(db: Session, user_id: int):
    """标记用户所有未读通知为已读"""
    db.execute(text(
        "UPDATE notification SET is_read = 1 WHERE user_id = :user_id AND is_read = 0 AND deleted = 0"
    ), {"user_id": user_id})
    db.commit()


def send_notification(db: Session, user_id: int, type_: str, title: str,
                      content: str, related_id: int = None):
    """
    发送一条通知
    可被其他服务调用（如私信发送后异步通知接收者）
    """
    notification = Notification(
        user_id=user_id,
        type=type_,
        title=title,
        content=content,
        related_id=related_id,
        is_read=0,
    )
    db.add(notification)
    db.commit()


def _notification_to_dict(n: Notification) -> dict:
    """将 Notification ORM 对象转为字典"""
    return {
        "id": n.id,
        "userId": n.user_id,
        "type": n.type,
        "title": n.title,
        "content": n.content,
        "relatedId": n.related_id,
        "isRead": n.is_read,
        "createdAt": n.created_at.isoformat() if n.created_at else None,
    }
