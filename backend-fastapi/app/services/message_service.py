"""
私信消息服务层
处理私信发送、聊天记录、会话列表等业务逻辑，对应原 MessageServiceImpl.java
包含复杂的子查询和多表 JOIN，体现 SQL 编写能力
"""

from sqlalchemy.orm import Session
from sqlalchemy import text, and_, or_

from app.models.message import Message
from app.models.user import User


def send_message(db: Session, sender_id: int, receiver_id: int,
                 item_id: int = None, content: str = ""):
    """发送一条私信"""
    msg = Message(
        sender_id=sender_id,
        receiver_id=receiver_id,
        item_id=item_id,
        content=content,
        is_read=0,
    )
    db.add(msg)
    db.commit()
    return msg


def get_chat_history(db: Session, user_id: int, other_user_id: int,
                     item_id: int = None) -> list[dict]:
    """
    获取两个用户之间的完整聊天记录，按时间正序排列
    双向查询：A发给B 或 B发给A
    """
    query = db.query(Message).filter(
        or_(
            and_(Message.sender_id == user_id, Message.receiver_id == other_user_id),
            and_(Message.sender_id == other_user_id, Message.receiver_id == user_id),
        )
    )

    # 如果指定了物品ID，则筛选特定物品的对话
    if item_id is not None:
        query = query.filter(Message.item_id == item_id)

    query = query.order_by(Message.created_at.asc())
    messages = query.all()

    return [_message_to_dict(msg) for msg in messages]


def get_conversations(db: Session, user_id: int) -> list[dict]:
    """
    获取用户的所有会话列表
    使用复杂子查询 + LEFT JOIN，每个会话包含：对方用户信息、最后消息、未读数
    体现复杂 SQL 多表连接和子查询编写能力
    """
    result = db.execute(text("""
        SELECT
            t.other_id,
            u.nickname AS other_name,
            u.avatar AS other_avatar,
            t.item_id,
            t.last_content,
            t.last_time,
            t.unread_count
        FROM (
            SELECT
                CASE WHEN sender_id = :user_id THEN receiver_id ELSE sender_id END AS other_id,
                item_id,
                MAX(created_at) AS last_time,
                SUM(CASE WHEN receiver_id = :user_id AND is_read = 0 THEN 1 ELSE 0 END) AS unread_count,
                (SELECT m2.content FROM message m2
                 WHERE ((m2.sender_id = :user_id AND m2.receiver_id = CASE WHEN message.sender_id = :user_id THEN message.receiver_id ELSE message.sender_id END)
                    OR (m2.receiver_id = :user_id AND m2.sender_id = CASE WHEN message.sender_id = :user_id THEN message.receiver_id ELSE message.sender_id END))
                 ORDER BY m2.created_at DESC LIMIT 1
                ) AS last_content
            FROM message
            WHERE sender_id = :user_id OR receiver_id = :user_id
            GROUP BY other_id, item_id
        ) t
        LEFT JOIN user u ON u.id = t.other_id
        ORDER BY t.last_time DESC
    """), {"user_id": user_id}).fetchall()

    conversations = []
    for row in result:
        conversations.append({
            "other_id": row[0],
            "other_name": row[1],
            "other_avatar": row[2],
            "item_id": row[3],
            "last_content": row[4],
            "last_time": row[5].isoformat() if row[5] else None,
            "unread_count": int(row[6]) if row[6] else 0,
        })
    return conversations


def mark_as_read(db: Session, user_id: int, other_user_id: int):
    """将与某用户的所有未读消息标记为已读"""
    db.execute(text(
        "UPDATE message SET is_read = 1 "
        "WHERE receiver_id = :user_id AND sender_id = :other_user_id AND is_read = 0"
    ), {"user_id": user_id, "other_user_id": other_user_id})
    db.commit()


def get_unread_count(db: Session, user_id: int) -> int:
    """获取用户的总未读消息数"""
    result = db.execute(text(
        "SELECT COUNT(*) FROM message WHERE receiver_id = :user_id AND is_read = 0"
    ), {"user_id": user_id}).scalar()
    return result or 0


def _message_to_dict(msg: Message) -> dict:
    """将 Message ORM 对象转为字典"""
    return {
        "id": msg.id,
        "senderId": msg.sender_id,
        "receiverId": msg.receiver_id,
        "itemId": msg.item_id,
        "content": msg.content,
        "isRead": msg.is_read,
        "createdAt": msg.created_at.isoformat() if msg.created_at else None,
    }
