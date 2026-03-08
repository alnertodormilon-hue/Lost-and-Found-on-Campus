"""
管理后台路由
提供物品管理、用户管理、统计数据、找回记录等管理功能
对应原 AdminController.java
"""

from fastapi import APIRouter, Depends, Query
from sqlalchemy.orm import Session
from sqlalchemy import func

from app.database import get_db
from app.middleware.auth import get_current_user
from app.models.user import User
from app.services import item_service, user_service
from app.utils import result
from passlib.context import CryptContext

# 创建路由器
router = APIRouter(prefix="/admin", tags=["管理后台"])

# BCrypt 密码加密（与 user_service 保持一致）
pwd_context = CryptContext(schemes=["bcrypt"], deprecated="auto")


# ============ 物品管理 ============

@router.get("/items")
def get_items(
    page: int = Query(default=1),
    pageSize: int = Query(default=10),
    keyword: str = Query(default=None),
    type: str = Query(default=None),
    status: str = Query(default=None),
    db: Session = Depends(get_db),
    current_user: dict = Depends(get_current_user),
):
    """分页获取所有物品列表（管理员）"""
    data = item_service.get_item_list(db, page, pageSize, type, keyword, None, status, None)
    return result.success(data)


@router.delete("/items/batch")
def batch_delete_items(
    params: dict,
    db: Session = Depends(get_db),
    current_user: dict = Depends(get_current_user),
):
    """批量删除物品"""
    ids = params.get("ids", [])
    if ids:
        item_service.remove_by_ids(db, ids)
    return result.success()


@router.put("/items/{id}/status")
def update_item_status(
    id: int,
    params: dict,
    db: Session = Depends(get_db),
    current_user: dict = Depends(get_current_user),
):
    """更新物品状态"""
    status = params.get("status", "")
    item_service.update_status(db, id, status)
    return result.success()


@router.delete("/items/{id}")
def delete_item(
    id: int,
    db: Session = Depends(get_db),
    current_user: dict = Depends(get_current_user),
):
    """删除物品"""
    item_service.remove_by_id(db, id)
    return result.success()


# ============ 统计数据 ============

@router.get("/statistics")
def get_statistics(
    db: Session = Depends(get_db),
    current_user: dict = Depends(get_current_user),
):
    """获取管理后台统计数据"""
    stats = item_service.get_statistics(db)
    # 补充用户总数统计
    user_count = user_service.get_user_count(db)
    if "overview" in stats:
        stats["overview"]["userCount"] = user_count
    return result.success(stats)


# ============ 用户管理 ============

@router.get("/users")
def get_users(
    page: int = Query(default=1),
    pageSize: int = Query(default=10),
    keyword: str = Query(default=None),
    db: Session = Depends(get_db),
    current_user: dict = Depends(get_current_user),
):
    """获取所有用户列表（分页+搜索）"""
    query = db.query(User).filter(User.deleted == 0)

    # 按关键词搜索用户名或昵称
    if keyword:
        query = query.filter(
            (User.username.like(f"%{keyword}%")) | (User.nickname.like(f"%{keyword}%"))
        )

    query = query.order_by(User.created_at.desc())
    total = query.count()
    users = query.offset((page - 1) * pageSize).limit(pageSize).all()

    # 转换为字典列表（清除密码字段）
    records = []
    for u in users:
        records.append({
            "id": u.id,
            "username": u.username,
            "nickname": u.nickname,
            "avatar": u.avatar,
            "role": u.role,
            "phone": u.phone,
            "email": u.email,
            "bio": u.bio,
            "status": u.status,
            "createdAt": u.created_at.isoformat() if u.created_at else None,
            "updatedAt": u.updated_at.isoformat() if u.updated_at else None,
        })

    return result.success({
        "records": records,
        "total": total,
        "size": pageSize,
        "current": page,
        "pages": (total + pageSize - 1) // pageSize if pageSize > 0 else 0,
    })


@router.post("/users/admin")
def create_admin_user(
    params: dict,
    db: Session = Depends(get_db),
    current_user: dict = Depends(get_current_user),
):
    """添加管理账户"""
    username = params.get("username")
    password = params.get("password")

    if not username or not password:
        return result.error("用户名和密码不能为空")

    # 检查用户名唯一性
    exist = db.query(User).filter(User.username == username, User.deleted == 0).first()
    if exist:
        return result.error("用户名已存在")

    # 创建管理员用户
    new_user = User(
        username=username,
        password=pwd_context.hash(password),
        nickname=params.get("nickname") or "管理员",
        role="admin",
        avatar="https://cube.elemecdn.com/3/7c/3ea6beec64369c2642b92c6726f1epng.png",
        status=1,
    )
    db.add(new_user)
    db.commit()
    return result.success()


@router.put("/users/{id}/status")
def update_user_status(
    id: int,
    params: dict,
    db: Session = Depends(get_db),
    current_user: dict = Depends(get_current_user),
):
    """更新用户状态（启用/禁用）"""
    status = params.get("status")
    user = db.query(User).filter(User.id == id).first()
    if user:
        user.status = status
        db.commit()
    return result.success()


@router.delete("/users/{id}")
def delete_user(
    id: int,
    db: Session = Depends(get_db),
    current_user: dict = Depends(get_current_user),
):
    """删除用户"""
    user = db.query(User).filter(User.id == id).first()
    if user:
        user.deleted = 1
        db.commit()
    return result.success()


# ============ 找回记录 ============

@router.get("/records")
def get_records(
    page: int = Query(default=1),
    pageSize: int = Query(default=10),
    keyword: str = Query(default=None),
    category: str = Query(default=None),
    db: Session = Depends(get_db),
    current_user: dict = Depends(get_current_user),
):
    """获取已解决物品列表（找回记录）"""
    data = item_service.get_item_list(db, page, pageSize, None, keyword, category, "resolved", None)
    return result.success(data)
