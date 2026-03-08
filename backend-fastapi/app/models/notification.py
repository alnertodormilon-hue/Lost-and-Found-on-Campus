"""
通知消息表 ORM 模型
对应数据库 notification 表
"""

from sqlalchemy import Column, BigInteger, String, Integer, DateTime, Text, func

from app.database import Base


class Notification(Base):
    """通知消息表模型"""
    __tablename__ = "notification"

    # 通知ID，自增主键
    id = Column(BigInteger, primary_key=True, autoincrement=True, comment="通知ID")
    # 接收用户ID
    user_id = Column(BigInteger, nullable=False, comment="接收用户ID")
    # 通知类型：match-匹配，system-系统，audit-审核，message-私信
    type = Column(String(20), nullable=False, comment="类型")
    # 标题
    title = Column(String(500), nullable=False, comment="标题")
    # 内容
    content = Column(Text, nullable=True, comment="内容")
    # 关联ID（如物品ID或用户ID）
    related_id = Column(BigInteger, nullable=True, comment="关联ID")
    # 是否已读：0-未读，1-已读
    is_read = Column(Integer, nullable=False, default=0, comment="是否已读")
    # 逻辑删除：0-未删除，1-已删除
    deleted = Column(Integer, nullable=False, default=0, comment="逻辑删除")
    # 创建时间
    created_at = Column(DateTime, nullable=False, server_default=func.now(), comment="创建时间")
