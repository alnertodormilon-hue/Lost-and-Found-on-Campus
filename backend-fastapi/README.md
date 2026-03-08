# 校园失物招领系统 - FastAPI 后端

## 技术栈
- **Web框架**: FastAPI + Uvicorn
- **ORM**: SQLAlchemy (同步模式)
- **数据库**: MySQL (PyMySQL驱动)
- **认证**: JWT (python-jose) + BCrypt (passlib)
- **文件上传**: python-multipart
- **AI识别**: httpx + 通义千问大模型
- **图像处理**: Pillow
- **缓存**: Redis (可选)

## 快速启动

### 1. 安装依赖
```bash
pip install -r requirements.txt
```

### 2. 配置环境变量
编辑 `.env` 文件，修改数据库连接等配置。

### 3. 启动服务
```bash
# 开发模式（自动重载）
uvicorn app.main:app --host 0.0.0.0 --port 8080 --reload

# 或直接运行
python -m app.main
```

### 4. 访问 Swagger 文档
浏览器打开: http://localhost:8080/api/docs

## Docker 部署
```bash
docker build -t campus-lost-found .
docker run -p 8080:8080 --env-file .env campus-lost-found
```

## API 前缀
所有接口统一挂载在 `/api` 前缀下，与前端 Vue3 项目完全兼容。
