"""
我的发布路由
提供用户自己发布的物品列表和删除接口，对应原 MyPostController.java
"""

from fastapi import APIRouter, Depends, Query
from sqlalchemy.orm import Session

from app.database import get_db
from app.middleware.auth import get_current_user
from app.services import item_service
from app.utils import result

# 创建路由器，注意路径前缀要与前端调用匹配
router = APIRouter(prefix="/user/my-posts", tags=["我的发布"])


@router.get("")
def list_my_posts(
    page: int = Query(default=1, description="页码"),
    pageSize: int = Query(default=10, description="每页数量"),
    type: str = Query(default=None, description="类型筛选"),
    db: Session = Depends(get_db),
    current_user: dict = Depends(get_current_user),
):
    """获取当前用户发布的物品列表"""
    data = item_service.get_my_items(db, current_user["user_id"], page, pageSize, type)
    return result.success(data)


@router.delete("/{id}")
def delete_my_post(
    id: int,
    db: Session = Depends(get_db),
    current_user: dict = Depends(get_current_user),
):
    """删除自己发布的物品"""
    try:
        item_service.delete_item(db, current_user["user_id"], id)
        return result.success()
    except Exception as e:
        return result.error(str(e))
