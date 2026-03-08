"""
用户路由
提供个人资料、统计、通知接口，对应原 UserController.java
"""

from fastapi import APIRouter, Depends
from sqlalchemy.orm import Session

from app.database import get_db
from app.middleware.auth import get_current_user
from app.services import user_service, notification_service
from app.utils import result

# 创建路由器
router = APIRouter(prefix="/user", tags=["用户模块"])


@router.get("/profile")
def get_profile(
    db: Session = Depends(get_db),
    current_user: dict = Depends(get_current_user),
):
    """获取当前用户个人资料"""
    data = user_service.get_current_user(db, current_user["user_id"])
    return result.success(data)


@router.get("/stats")
def get_user_stats(
    db: Session = Depends(get_db),
    current_user: dict = Depends(get_current_user),
):
    """获取用户统计数据"""
    data = user_service.get_user_stats(db, current_user["user_id"])
    return result.success(data)


@router.put("/profile")
def update_profile(
    params: dict,
    db: Session = Depends(get_db),
    current_user: dict = Depends(get_current_user),
):
    """更新个人资料"""
    try:
        user_service.update_profile(
            db,
            user_id=current_user["user_id"],
            nickname=params.get("nickname"),
            phone=params.get("phone"),
            email=params.get("email"),
            bio=params.get("bio"),
        )
        return result.success()
    except Exception as e:
        return result.error(str(e))


@router.get("/notifications")
def get_notifications(
    db: Session = Depends(get_db),
    current_user: dict = Depends(get_current_user),
):
    """获取用户通知列表"""
    data = notification_service.get_user_notifications(db, current_user["user_id"])
    return result.success(data)


@router.post("/notifications/read")
def mark_notifications_read(
    db: Session = Depends(get_db),
    current_user: dict = Depends(get_current_user),
):
    """标记所有通知为已读"""
    notification_service.mark_all_read(db, current_user["user_id"])
    return result.success()
