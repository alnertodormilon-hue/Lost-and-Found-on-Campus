"""
JWT 工具模块
提供 Token 的生成和验证功能，对应原 JwtUtil.java
"""

from datetime import datetime, timedelta, timezone
from jose import jwt, JWTError

from app.config import settings


# JWT 签名算法
ALGORITHM = "HS256"


def create_token(user_id: int, username: str, role: str) -> str:
    """
    生成 JWT Token
    将 user_id 作为 subject，username 和 role 作为自定义声明
    """
    now = datetime.now(timezone.utc)
    # 过期时间：配置中以毫秒为单位，转换为秒
    expire = now + timedelta(milliseconds=settings.JWT_EXPIRATION)

    payload = {
        "sub": str(user_id),        # 用户ID（字符串形式，与原Java端一致）
        "username": username,        # 用户名
        "role": role,                # 角色
        "iat": now,                  # 签发时间
        "exp": expire,               # 过期时间
    }

    return jwt.encode(payload, settings.JWT_SECRET, algorithm=ALGORITHM)


def verify_token(token: str) -> dict | None:
    """
    验证并解析 JWT Token
    成功返回 payload 字典，失败返回 None
    """
    try:
        payload = jwt.decode(token, settings.JWT_SECRET, algorithms=[ALGORITHM])
        return payload
    except JWTError:
        return None


def get_user_id_from_token(token: str) -> int | None:
    """从 Token 中提取用户ID"""
    payload = verify_token(token)
    if payload and "sub" in payload:
        return int(payload["sub"])
    return None
