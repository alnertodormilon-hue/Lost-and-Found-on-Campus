"""
物品服务层
处理物品 CRUD、搜索分页、统计等业务逻辑，对应原 ItemServiceImpl.java
包含多表 JOIN 和聚合函数的原生 SQL 编写，体现数据库功底
"""

from datetime import datetime, date
from sqlalchemy.orm import Session
from sqlalchemy import func, text, case, and_

from app.models.item import Item
from app.models.user import User


def _populate_user_info(db: Session, items: list[Item]) -> list[dict]:
    """
    批量填充物品列表的用户信息（昵称和头像）
    使用 IN 查询避免 N+1 问题
    """
    if not items:
        return []

    # 收集所有作者ID（去重）
    author_ids = list(set(item.author_id for item in items if item.author_id))

    # 批量查询用户信息
    user_map = {}
    if author_ids:
        users = db.query(User.id, User.nickname, User.avatar).filter(
            User.id.in_(author_ids)
        ).all()
        user_map = {u.id: {"nickname": u.nickname, "avatar": u.avatar} for u in users}

    # 组装结果
    result = []
    for item in items:
        item_dict = _item_to_dict(item)
        user_info = user_map.get(item.author_id, {})
        item_dict["authorName"] = user_info.get("nickname")
        item_dict["authorAvatar"] = user_info.get("avatar")
        result.append(item_dict)

    return result


def _item_to_dict(item: Item) -> dict:
    """将 Item ORM 对象转为字典，images 字段转为数组"""
    return {
        "id": item.id,
        "title": item.title,
        "type": item.type,
        "category": item.category,
        "location": item.location,
        "eventTime": item.event_time.isoformat() if item.event_time else None,
        "description": item.description,
        # images 字段：数据库中逗号分隔，返回时转为数组（与原 Java @JsonProperty 行为一致）
        "images": item.images.split(",") if item.images else [],
        "contact": item.contact,
        "status": item.status,
        "isUrgent": item.is_urgent,
        "authorId": item.author_id,
        "viewCount": item.view_count,
        "createdAt": item.created_at.isoformat() if item.created_at else None,
        "updatedAt": item.updated_at.isoformat() if item.updated_at else None,
        "authorName": None,
        "authorAvatar": None,
    }


def get_item_list(db: Session, page: int, page_size: int, type_: str = None,
                  keyword: str = None, category: str = None, status: str = None,
                  is_urgent: int = None) -> dict:
    """
    分页搜索物品列表
    返回与 MyBatis-Plus IPage 兼容的分页格式
    """
    query = db.query(Item).filter(Item.deleted == 0)

    # 条件筛选
    if type_ and type_ != "all":
        query = query.filter(Item.type == type_)
    if category:
        query = query.filter(Item.category == category)
    if status and status != "all":
        query = query.filter(Item.status == status)
    if is_urgent is not None:
        query = query.filter(Item.is_urgent == is_urgent)
    if keyword:
        query = query.filter(
            (Item.title.like(f"%{keyword}%")) | (Item.description.like(f"%{keyword}%"))
        )

    # 排序
    query = query.order_by(Item.created_at.desc())

    # 统计总数
    total = query.count()

    # 分页查询
    items = query.offset((page - 1) * page_size).limit(page_size).all()

    # 填充用户信息
    records = _populate_user_info(db, items)

    # 返回与 MyBatis-Plus IPage 兼容的格式
    return {
        "records": records,
        "total": total,
        "size": page_size,
        "current": page,
        "pages": (total + page_size - 1) // page_size if page_size > 0 else 0,
    }


def get_item_detail(db: Session, item_id: int) -> dict | None:
    """
    获取物品详情
    使用 LEFT JOIN 一次性查询物品和作者信息，体现多表连接能力
    """
    # 原生 SQL: LEFT JOIN user 表获取作者信息
    result = db.execute(text(
        "SELECT i.*, u.nickname AS author_name, u.avatar AS author_avatar "
        "FROM item i LEFT JOIN user u ON i.author_id = u.id "
        "WHERE i.deleted = 0 AND i.id = :id"
    ), {"id": item_id}).fetchone()

    if result is None:
        return None

    # 自增浏览次数
    db.execute(text("UPDATE item SET view_count = view_count + 1 WHERE id = :id"), {"id": item_id})
    db.commit()

    # 转换为字典
    row = result._mapping
    return {
        "id": row["id"],
        "title": row["title"],
        "type": row["type"],
        "category": row["category"],
        "location": row["location"],
        "eventTime": row["event_time"].isoformat() if row["event_time"] else None,
        "description": row["description"],
        "images": row["images"].split(",") if row["images"] else [],
        "contact": row.get("contact"),
        "status": row["status"],
        "isUrgent": row["is_urgent"],
        "authorId": row["author_id"],
        "viewCount": row["view_count"],
        "createdAt": row["created_at"].isoformat() if row["created_at"] else None,
        "updatedAt": row["updated_at"].isoformat() if row["updated_at"] else None,
        "authorName": row["author_name"],
        "authorAvatar": row["author_avatar"],
    }


def create_item(db: Session, user_id: int, data: dict):
    """创建物品发布"""
    new_item = Item(
        title=data.get("title"),
        type=data.get("type"),
        category=data.get("category"),
        location=data.get("location"),
        event_time=data.get("eventTime") or data.get("event_time"),
        description=data.get("description"),
        images=data.get("images") if isinstance(data.get("images"), str) else None,
        contact=data.get("contact"),
        status="pending",
        is_urgent=data.get("isUrgent", 0) or data.get("is_urgent", 0),
        author_id=user_id,
        view_count=0,
    )
    db.add(new_item)
    db.commit()


def delete_item(db: Session, user_id: int, item_id: int):
    """删除物品（仅允许作者本人操作）"""
    item = db.query(Item).filter(Item.id == item_id, Item.deleted == 0).first()
    if item is None or item.author_id != user_id:
        raise Exception("无权操作")
    item.deleted = 1
    db.commit()


def update_status(db: Session, item_id: int, status: str):
    """更新物品状态"""
    item = db.query(Item).filter(Item.id == item_id, Item.deleted == 0).first()
    if item:
        item.status = status
        db.commit()


def remove_by_id(db: Session, item_id: int):
    """管理员删除物品"""
    item = db.query(Item).filter(Item.id == item_id).first()
    if item:
        item.deleted = 1
        db.commit()


def remove_by_ids(db: Session, ids: list[int]):
    """管理员批量删除物品"""
    db.query(Item).filter(Item.id.in_(ids)).update({Item.deleted: 1}, synchronize_session=False)
    db.commit()


def get_recommendations(db: Session, item_id: int) -> list[dict]:
    """
    获取推荐物品
    简单推荐逻辑：如果当前是lost类型，推荐found类型的同类物品，反之亦然
    """
    item = db.query(Item).filter(Item.id == item_id, Item.deleted == 0).first()
    if item is None:
        return []

    # 反向类型推荐
    opposite_type = "found" if item.type == "lost" else "lost"
    items = db.query(Item).filter(
        Item.id != item_id,
        Item.type == opposite_type,
        Item.status == "pending",
        Item.deleted == 0
    ).order_by(Item.created_at.desc()).limit(5).all()

    return _populate_user_info(db, items)


def get_success_cases(db: Session) -> list[dict]:
    """获取成功案例（已解决的物品）"""
    items = db.query(Item).filter(
        Item.status == "resolved",
        Item.deleted == 0
    ).order_by(Item.updated_at.desc()).limit(8).all()

    return _populate_user_info(db, items)


def get_home_stats(db: Session) -> dict:
    """
    获取首页统计数据
    使用聚合函数 COUNT + 条件过滤
    """
    # 已寻回物品数
    resolved = db.query(func.count(Item.id)).filter(
        Item.status == "resolved", Item.deleted == 0
    ).scalar() or 0

    # 今日新增数
    today_start = datetime.combine(date.today(), datetime.min.time())
    today_new = db.query(func.count(Item.id)).filter(
        Item.created_at >= today_start, Item.deleted == 0
    ).scalar() or 0

    # 紧急寻物数
    urgent = db.query(func.count(Item.id)).filter(
        Item.is_urgent == 1, Item.status == "pending", Item.deleted == 0
    ).scalar() or 0

    return {
        "resolvedCount": resolved,
        "todayNewCount": today_new,
        "urgentCount": urgent,
    }


def get_statistics(db: Session) -> dict:
    """
    获取管理后台统计数据
    包含概览统计、分类统计（GROUP BY）、7日趋势（DATE聚合 + CASE WHEN）
    体现复杂SQL和聚合函数的运用
    """
    # 概览统计
    total_lost = db.query(func.count(Item.id)).filter(
        Item.type == "lost", Item.deleted == 0
    ).scalar() or 0
    total_found = db.query(func.count(Item.id)).filter(
        Item.type == "found", Item.deleted == 0
    ).scalar() or 0
    resolved = db.query(func.count(Item.id)).filter(
        Item.status == "resolved", Item.deleted == 0
    ).scalar() or 0
    pending = db.query(func.count(Item.id)).filter(
        Item.status == "pending", Item.deleted == 0
    ).scalar() or 0

    total = total_lost + total_found
    resolve_rate = round(resolved / total * 100, 1) if total > 0 else 0

    overview = {
        "totalLost": total_lost,
        "totalFound": total_found,
        "resolvedCount": resolved,
        "pendingCount": pending,
        "resolveRate": resolve_rate,
    }

    # 分类统计 —— 使用 GROUP BY 聚合（原生SQL体现数据库功底）
    category_result = db.execute(text(
        "SELECT category AS name, COUNT(*) AS value FROM item WHERE deleted = 0 GROUP BY category"
    )).fetchall()
    category_stats = [{"name": row[0], "value": row[1]} for row in category_result]

    # 7日趋势统计 —— 使用 DATE() + CASE WHEN + GROUP BY + SUM
    trend_result = db.execute(text(
        "SELECT DATE(created_at) AS date, "
        "SUM(CASE WHEN type = 'lost' THEN 1 ELSE 0 END) AS lost_count, "
        "SUM(CASE WHEN type = 'found' THEN 1 ELSE 0 END) AS found_count "
        "FROM item WHERE deleted = 0 AND created_at >= DATE_SUB(NOW(), INTERVAL 7 DAY) "
        "GROUP BY DATE(created_at) ORDER BY date"
    )).fetchall()
    trend = [
        {"date": str(row[0]), "lostCount": int(row[1]), "foundCount": int(row[2])}
        for row in trend_result
    ]

    return {
        "overview": overview,
        "categoryStats": category_stats,
        "trend": trend,
    }


def get_my_items(db: Session, user_id: int, page: int, page_size: int,
                 type_: str = None) -> dict:
    """获取用户自己发布的物品列表"""
    query = db.query(Item).filter(Item.author_id == user_id, Item.deleted == 0)

    if type_ and type_ != "all":
        query = query.filter(Item.type == type_)

    query = query.order_by(Item.created_at.desc())
    total = query.count()
    items = query.offset((page - 1) * page_size).limit(page_size).all()
    records = _populate_user_info(db, items)

    return {
        "records": records,
        "total": total,
        "size": page_size,
        "current": page,
        "pages": (total + page_size - 1) // page_size if page_size > 0 else 0,
    }
