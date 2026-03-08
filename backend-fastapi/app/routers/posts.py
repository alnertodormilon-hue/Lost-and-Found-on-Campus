"""
物品路由
提供物品搜索、详情、创建、推荐、统计接口，对应原 PostController.java
"""

from fastapi import APIRouter, Depends, Query
from sqlalchemy.orm import Session

from app.database import get_db
from app.middleware.auth import get_current_user
from app.services import item_service
from app.utils import result

# 创建路由器
router = APIRouter(prefix="/posts", tags=["物品模块"])


@router.get("/search")
def search(
    page: int = Query(default=1, description="页码"),
    pageSize: int = Query(default=12, description="每页数量"),
    type: str = Query(default=None, description="类型：lost/found"),
    keyword: str = Query(default=None, description="搜索关键词"),
    category: str = Query(default=None, description="分类"),
    status: str = Query(default=None, description="状态"),
    isUrgent: int = Query(default=None, description="是否急寻"),
    db: Session = Depends(get_db),
):
    """分页搜索物品列表"""
    data = item_service.get_item_list(db, page, pageSize, type, keyword, category, status, isUrgent)
    return result.success(data)


@router.post("/create")
def create(
    item_data: dict,
    db: Session = Depends(get_db),
    current_user: dict = Depends(get_current_user),
):
    """创建物品发布（需要登录）"""
    try:
        item_service.create_item(db, current_user["user_id"], item_data)
        return result.success()
    except Exception as e:
        return result.error(str(e))


@router.get("/recommend")
def recommend(postId: int = Query(..., description="物品ID"), db: Session = Depends(get_db)):
    """获取推荐物品"""
    data = item_service.get_recommendations(db, postId)
    return result.success(data)


@router.get("/success-cases")
def success_cases(db: Session = Depends(get_db)):
    """获取成功案例"""
    data = item_service.get_success_cases(db)
    return result.success(data)


@router.get("/stats")
def get_home_stats(db: Session = Depends(get_db)):
    """获取首页统计数据"""
    data = item_service.get_home_stats(db)
    return result.success(data)


# 路由顺序：参数化的路由 _{id}_ 必须放在最后，否则会拦截如 /stats 等路由
@router.get("/{id}")
def detail(id: int, db: Session = Depends(get_db)):
    """获取物品详情"""
    data = item_service.get_item_detail(db, id)
    if data is None:
        return result.error("物品不存在")
    return result.success(data)
