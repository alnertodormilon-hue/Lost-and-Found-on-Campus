"""
统一响应封装模块
提供与前端兼容的 JSON 响应格式: {"code": 200, "message": "success", "data": ...}
对应原 Result.java
"""

from typing import Any


def success(data: Any = None) -> dict:
    """成功响应"""
    return {
        "code": 200,
        "message": "success",
        "data": data,
    }


def error(message: str = "请求失败", code: int = 500) -> dict:
    """错误响应"""
    return {
        "code": code,
        "message": message,
        "data": None,
    }


def unauthorized(message: str = "未授权") -> dict:
    """401 未授权响应"""
    return error(message=message, code=401)


def forbidden(message: str = "禁止访问") -> dict:
    """403 禁止访问响应"""
    return error(message=message, code=403)
