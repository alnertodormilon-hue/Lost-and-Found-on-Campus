"""
私信消息表 ORM 模型
对应数据库 message 表
"""

from sqlalchemy import Column, BigInteger, String, Integer, DateTime, Text, func

from app.database import Base


class Message(Base):
    """私信消息表模型"""
    __tablename__ = "message"

    # 消息ID，自增主键
    id = Column(BigInteger, primary_key=True, autoincrement=True, comment="消息ID")
    # 发送者用户ID
    sender_id = Column(BigInteger, nullable=False, comment="发送者ID")
    # 接收者用户ID
    receiver_id = Column(BigInteger, nullable=False, comment="接收者ID")
    # 关联物品ID（可选，标识针对哪个帖子发起的对话）
    item_id = Column(BigInteger, nullable=True, comment="关联物品ID")
    # 消息文本内容
    content = Column(Text, nullable=False, comment="消息内容")
    # 是否已读：0-未读，1-已读
    is_read = Column(Integer, nullable=False, default=0, comment="是否已读")
    # 创建时间
    created_at = Column(DateTime, nullable=False, server_default=func.now(), comment="创建时间")
