"""
用户服务层
处理用户注册、登录、资料管理等业务逻辑，对应原 UserServiceImpl.java
"""

from sqlalchemy.orm import Session
from sqlalchemy import func
from passlib.context import CryptContext

from app.models.user import User
from app.models.item import Item
from app.utils.jwt_util import create_token

# BCrypt 密码加密上下文（对应原 BCryptPasswordEncoder）
pwd_context = CryptContext(schemes=["bcrypt"], deprecated="auto")


def login(db: Session, username: str, password: str, role: str = None) -> dict:
    """
    用户登录
    验证用户名、密码、角色，成功后返回 token 和用户信息
    """
    # 查询用户（排除已逻辑删除的）
    user = db.query(User).filter(User.username == username, User.deleted == 0).first()
    if user is None:
        raise Exception("用户不存在")

    # 检查账号状态
    if user.status == 0:
        raise Exception("账号已被禁用")

    # 验证密码（BCrypt）
    if not pwd_context.verify(password, user.password):
        raise Exception("密码错误")

    # 验证角色匹配
    if role and role != user.role:
        role_name = "管理员" if user.role == "admin" else "普通用户"
        raise Exception(f"该账号是{role_name}，请使用正确的身份登录")

    # 生成 JWT Token
    token = create_token(user.id, user.username, user.role)

    # 构造返回数据（与前端兼容的格式）
    return {
        "token": token,
        "userInfo": {
            "id": user.id,
            "username": user.username,
            "nickname": user.nickname,
            "avatar": user.avatar,
            "role": user.role,
            "unreadCount": 0,
        }
    }


def register(db: Session, username: str, password: str, nickname: str,
             role: str = "user", invite_code: str = None, avatar: str = None):
    """
    用户注册
    验证用户名唯一性、管理员邀请码，加密密码后存入数据库
    """
    # 检查用户名是否已存在
    exist = db.query(User).filter(User.username == username, User.deleted == 0).first()
    if exist:
        raise Exception("用户名已存在")

    # 验证管理员邀请码
    if role == "admin":
        if invite_code != "admin123":
            raise Exception("管理员邀请码错误")

    # 加密密码
    hashed_password = pwd_context.hash(password)

    # 生成默认头像
    if not avatar:
        bg_color = "ff6b6b" if role == "admin" else "b6e3f4"
        avatar = f"https://api.dicebear.com/7.x/initials/svg?seed={nickname}&backgroundColor={bg_color}"

    # 创建用户记录
    new_user = User(
        username=username,
        nickname=nickname,
        password=hashed_password,
        avatar=avatar,
        role=role,
        status=1,
    )
    db.add(new_user)
    db.commit()


def get_current_user(db: Session, user_id: int) -> dict | None:
    """获取当前用户资料（不返回密码）"""
    user = db.query(User).filter(User.id == user_id, User.deleted == 0).first()
    if user is None:
        return None

    return {
        "id": user.id,
        "username": user.username,
        "nickname": user.nickname,
        "avatar": user.avatar,
        "role": user.role,
        "phone": user.phone,
        "email": user.email,
        "bio": user.bio,
        "status": user.status,
        "createdAt": user.created_at.isoformat() if user.created_at else None,
        "updatedAt": user.updated_at.isoformat() if user.updated_at else None,
    }


def update_profile(db: Session, user_id: int, nickname: str = None,
                   phone: str = None, email: str = None, bio: str = None):
    """更新用户个人资料"""
    user = db.query(User).filter(User.id == user_id, User.deleted == 0).first()
    if user is None:
        raise Exception("用户不存在")

    if nickname is not None:
        user.nickname = nickname
    if phone is not None:
        user.phone = phone
    if email is not None:
        user.email = email
    if bio is not None:
        user.bio = bio

    db.commit()


def get_user_stats(db: Session, user_id: int) -> dict:
    """
    获取用户统计数据
    包含：总发布数、已解决数、进行中数、成功率
    使用聚合函数体现数据库功底
    """
    # 统计总发布数
    total = db.query(func.count(Item.id)).filter(
        Item.author_id == user_id, Item.deleted == 0
    ).scalar() or 0

    # 统计已解决数
    resolved = db.query(func.count(Item.id)).filter(
        Item.author_id == user_id, Item.status == "resolved", Item.deleted == 0
    ).scalar() or 0

    # 统计进行中数
    pending = db.query(func.count(Item.id)).filter(
        Item.author_id == user_id, Item.status == "pending", Item.deleted == 0
    ).scalar() or 0

    # 计算成功率
    rate = round(resolved / total * 100, 1) if total > 0 else 0

    return {
        "total": total,
        "resolved": resolved,
        "pending": pending,
        "rate": rate,
    }


def get_user_count(db: Session) -> int:
    """获取用户总数"""
    return db.query(func.count(User.id)).filter(User.deleted == 0).scalar() or 0
