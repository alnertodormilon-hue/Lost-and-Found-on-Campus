"""
应用配置模块
从环境变量 / .env 文件中读取所有配置项，对应原 application.yml
"""

from pydantic_settings import BaseSettings
from pathlib import Path


class Settings(BaseSettings):
    """应用配置类，使用 Pydantic Settings 自动读取环境变量"""

    # 数据库连接URL
    DATABASE_URL: str = "mysql+pymysql://root:123456@localhost:3306/lost_found?charset=utf8mb4"

    # JWT 密钥和过期时间（毫秒）
    JWT_SECRET: str = "your-256-bit-secret-key-for-jwt-signing-lost-found-2024"
    JWT_EXPIRATION: int = 86400000  # 24小时

    # 文件上传路径及访问URL前缀
    UPLOAD_PATH: str = "./uploads/"
    UPLOAD_ACCESS_URL: str = "/api/uploads/"

    # AI 模型配置（通义千问）
    AI_API_KEY: str = ""
    AI_MODEL: str = "qwen-vl-plus"
    AI_BASE_URL: str = "https://dashscope.aliyuncs.com/compatible-mode/v1/chat/completions"

    # Redis 连接URL（可选）
    REDIS_URL: str = "redis://localhost:6379/0"

    # 服务端口
    SERVER_PORT: int = 8080

    class Config:
        # 从项目根目录的 .env 文件加载配置
        env_file = Path(__file__).resolve().parent.parent / ".env"
        env_file_encoding = "utf-8"


# 全局单例配置对象
settings = Settings()
