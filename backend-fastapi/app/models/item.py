"""
物品发布表 ORM 模型
对应数据库 item 表
"""

from sqlalchemy import Column, BigInteger, String, Integer, DateTime, Text, func

from app.database import Base


class Item(Base):
    """物品发布表模型"""
    __tablename__ = "item"

    # 物品ID，自增主键
    id = Column(BigInteger, primary_key=True, autoincrement=True, comment="物品ID")
    # 标题
    title = Column(String(500), nullable=False, comment="标题")
    # 类型：lost-寻物，found-招领
    type = Column(String(20), nullable=False, comment="类型")
    # 分类（如：Campus Card, Keys, Wallet 等）
    category = Column(String(50), nullable=False, comment="分类")
    # 丢失/拾得地点
    location = Column(String(500), nullable=False, comment="地点")
    # 事件发生时间
    event_time = Column(DateTime, nullable=True, comment="丢失/拾得时间")
    # 详细描述
    description = Column(Text, nullable=True, comment="详细描述")
    # 图片URL列表，以逗号分隔存储
    images = Column(String(2000), nullable=True, comment="图片URL，逗号分隔")
    # 联系方式
    contact = Column(String(100), nullable=True, comment="联系方式")
    # 状态：pending-进行中，resolved-已解决，rejected-已驳回
    status = Column(String(20), nullable=False, default="pending", comment="状态")
    # 是否急寻：0-否，1-是
    is_urgent = Column(Integer, nullable=False, default=0, comment="是否急寻")
    # 发布者ID
    author_id = Column(BigInteger, nullable=False, comment="发布者ID")
    # 浏览次数
    view_count = Column(Integer, nullable=False, default=0, comment="浏览次数")
    # 逻辑删除：0-未删除，1-已删除
    deleted = Column(Integer, nullable=False, default=0, comment="逻辑删除")
    # 创建时间
    created_at = Column(DateTime, nullable=False, server_default=func.now(), comment="创建时间")
    # 更新时间
    updated_at = Column(DateTime, nullable=False, server_default=func.now(), onupdate=func.now(), comment="更新时间")
