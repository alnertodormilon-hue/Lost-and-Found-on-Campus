"""
用户表 ORM 模型
对应数据库 user 表
"""

from sqlalchemy import Column, BigInteger, String, Integer, DateTime, func

from app.database import Base


class User(Base):
    """用户表模型"""
    __tablename__ = "user"

    # 用户ID，自增主键
    id = Column(BigInteger, primary_key=True, autoincrement=True, comment="用户ID")
    # 用户名（唯一索引）
    username = Column(String(50), nullable=False, unique=True, comment="用户名")
    # 昵称
    nickname = Column(String(100), nullable=False, comment="昵称")
    # 加密后的密码
    password = Column(String(255), nullable=False, comment="密码")
    # 头像URL
    avatar = Column(String(500), nullable=True, comment="头像URL")
    # 角色：user-普通用户，admin-管理员
    role = Column(String(20), nullable=False, default="user", comment="角色")
    # 手机号
    phone = Column(String(20), nullable=True, comment="手机号")
    # 邮箱
    email = Column(String(100), nullable=True, comment="邮箱")
    # 个人简介
    bio = Column(String(500), nullable=True, comment="个人简介")
    # 状态：0-禁用，1-正常
    status = Column(Integer, nullable=False, default=1, comment="状态")
    # 逻辑删除：0-未删除，1-已删除
    deleted = Column(Integer, nullable=False, default=0, comment="逻辑删除")
    # 创建时间
    created_at = Column(DateTime, nullable=False, server_default=func.now(), comment="创建时间")
    # 更新时间
    updated_at = Column(DateTime, nullable=False, server_default=func.now(), onupdate=func.now(), comment="更新时间")
