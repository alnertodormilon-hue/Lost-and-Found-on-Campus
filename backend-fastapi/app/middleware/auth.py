"""
JWT 认证中间件
提供 get_current_user 依赖注入函数，对应原 JwtInterceptor.java
"""

from fastapi import Request, HTTPException

from app.utils.jwt_util import verify_token


async def get_current_user(request: Request) -> dict:
    """
    从请求头中提取并验证 JWT Token，返回用户信息字典
    用法: current_user: dict = Depends(get_current_user)

    返回字典包含:
    - user_id: int    用户ID
    - username: str   用户名
    - role: str       角色
    """
    # 从 Authorization 头中提取 Bearer Token
    auth_header = request.headers.get("Authorization", "")
    if not auth_header.startswith("Bearer "):
        raise HTTPException(status_code=401, detail="未提供有效的认证令牌")

    token = auth_header[7:]  # 去掉 "Bearer " 前缀
    payload = verify_token(token)

    if payload is None:
        raise HTTPException(status_code=401, detail="令牌无效或已过期")

    return {
        "user_id": int(payload["sub"]),
        "username": payload.get("username", ""),
        "role": payload.get("role", "user"),
    }


async def get_optional_user(request: Request) -> dict | None:
    """
    可选的用户认证依赖，不强制要求登录
    如果有有效 Token 则返回用户信息，否则返回 None
    """
    auth_header = request.headers.get("Authorization", "")
    if not auth_header.startswith("Bearer "):
        return None

    token = auth_header[7:]
    payload = verify_token(token)
    if payload is None:
        return None

    return {
        "user_id": int(payload["sub"]),
        "username": payload.get("username", ""),
        "role": payload.get("role", "user"),
    }
