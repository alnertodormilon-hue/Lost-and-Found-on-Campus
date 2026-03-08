"""
认证路由
提供登录、注册、验证码、退出接口，对应原 AuthController.java
"""

from fastapi import APIRouter, Depends
from sqlalchemy.orm import Session

from app.database import get_db
from app.services import user_service
from app.utils import result

# 创建路由器
router = APIRouter(prefix="/auth", tags=["认证模块"])


@router.post("/login")
def login(params: dict, db: Session = Depends(get_db)):
    """
    用户登录接口
    请求体: {"username": "xxx", "password": "xxx", "role": "user/admin"}
    返回: token + userInfo
    """
    try:
        username = params.get("username", "")
        password = params.get("password", "")
        role = params.get("role")
        data = user_service.login(db, username, password, role)
        return result.success(data)
    except Exception as e:
        return result.error(str(e))


@router.post("/register")
def register(params: dict, db: Session = Depends(get_db)):
    """
    用户注册接口
    请求体: {"username": "xxx", "password": "xxx", "nickname": "xxx", "role": "user", "inviteCode": "xxx"}
    """
    try:
        user_service.register(
            db,
            username=params.get("username", ""),
            password=params.get("password", ""),
            nickname=params.get("nickname", ""),
            role=params.get("role", "user"),
            invite_code=params.get("inviteCode"),
            avatar=params.get("avatar"),
        )
        return result.success()
    except Exception as e:
        return result.error(str(e))


@router.get("/captcha")
def get_captcha():
    """
    获取验证码（简化版 - 返回静态SVG）
    与原Java端行为一致
    """
    captcha = {
        "captchaId": "test",
        "captchaImage": "data:image/svg+xml;base64,PHN2ZyB3aWR0aD0iMTIwIiBoZWlnaHQ9IjQwIiB4bWxucz0iaHR0cDovL3d3dy53My5vcmcvMjAwMC9zdmciPjxyZWN0IHdpZHRoPSIxMjAiIGhlaWdodD0iNDAiIGZpbGw9IiNmMGYwZjAiLz48dGV4dCB4PSI2MCIgeT0iMjUiIGZvbnQtc2l6ZT0iMjAiIGZpbGw9IiMzMzMiIHRleHQtYW5jaG9yPSJtaWRkbGUiPjEyMzQ8L3RleHQ+PC9zdmc+"
    }
    return result.success(captcha)


@router.post("/logout")
def logout():
    """退出登录"""
    return result.success()
