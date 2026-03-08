"""
数据库连接管理模块
使用 SQLAlchemy 同步模式连接 MySQL，提供 Session 依赖注入
"""

from sqlalchemy import create_engine
from sqlalchemy.orm import sessionmaker, declarative_base

from app.config import settings

# 创建数据库引擎（同步模式，PyMySQL 驱动）
engine = create_engine(
    settings.DATABASE_URL,
    pool_pre_ping=True,       # 自动检测连接是否有效
    pool_recycle=3600,         # 每小时回收连接，避免 MySQL 超时断开
    echo=False,                # 生产环境关闭SQL日志，调试时可设为True
)

# Session 工厂
SessionLocal = sessionmaker(autocommit=False, autoflush=False, bind=engine)

# ORM 模型基类
Base = declarative_base()


def get_db():
    """
    数据库 Session 依赖注入函数
    在每个请求中提供独立的数据库会话，请求结束后自动关闭
    用法: db: Session = Depends(get_db)
    """
    db = SessionLocal()
    try:
        yield db
    finally:
        db.close()
