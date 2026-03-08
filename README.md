# 校园智能失物招领系统 (Lost and Found on Campus)

基于 **Vue 3 Frontend** + **Python FastAPI Backend** 架构的高校校园失物招领平台。平台集成了基于 **阿里云大模型** 的 AI 智能匹配与对话助手功能，打破传统信息发布模式的局限，让物品找回过程更高效、更智能。

## 🌟 核心特性

- **🚀 现代技术栈**：前后端分离架构，后端基于高性能异步框架 FastAPI 构建。
- **🛡️ 稳定持久化**：使用 MySQL 作为主要数据存储，SQLAlchemy 提供完善的 ORM 映射及连接池保活。
- **🧠 AI 智能中枢**：集成阿里云大语言模型（通义千问等），实现智能问答、自然语言检索与物品匹配辅助。出于安全考虑，大模型 API 的鉴权及调用收敛在后端的专属路由中闭环处理。
- **🔒 安全与认证**：标准 RESTful API 设计，完善的用户体系与 JWT 身份验证。
- **💬 实时互动**：站内私信系统、系统通知与消息流转（含基于 Redis 的扩展支持）。

## 🛠️ 技术架构

### 后端 (Backend) - FastAPI
- **语言/框架**: Python 3.8+ / [FastAPI](https://fastapi.tiangolo.com/)
- **ORM / 数据库**: SQLAlchemy / MySql (PyMySQL) + Redis (中间件)
- **大模型集成**: 阿里云 Dashscope API
- **核心依赖**: Pydantic (数据校验), uvicorn (ASGI 服务器), passlib/python-jose (安全加密)

### 前端 (Frontend) - Vue.js
- **核心框架**: Vue 3 (Composition API)
- **UI 组件库**: (如 Element Plus 等，根据实际调整)
- **状态管理 / 路由**: Pinia / Vue Router
- **网络请求**: Axios

## 📂 目录结构概述

```text
/
├── backend-fastapi/      # Python 后端服务代码
│   ├── app/
│   │   ├── models/       # SQLAlchemy 数据库模型定义 (User, Item, Message 等)
│   │   ├── routers/      # API 路由控制器 (用户认证、物品发布、AI Chat 等)
│   │   ├── schemas/      # Pydantic 数据校验与响应模型
│   │   ├── services/     # 核心业务逻辑实现
│   │   └── main.py       # FastAPI 启动入口与跨域、异常处理配置
│   ├── requirements.txt  # Python 依赖清单
│   └── .env              # 敏感配置项设定 (如数据库连接、大模型 API KEY)
├── frontend/             # Vue 前端代码
└── release/              # 运行/部署脚本 (如 run.bat)
```

## 🚀 快速启动

这里主要介绍后端的启动方式。完整项目跑通请确保已正确安装 Node.js 和 Python 环境。

### 1. 环境准备与配置

1. 确保本地/远程已启动 MySQL 和 Redis 服务。
2. 复制 `.env.example` 为 `.env` (如果存在)，并填入您自己的配置信息：
   - `DATABASE_URL` (MySQL连接指引)
   - 阿里云大模型的 `API_BASE_URL` (如 `https://dashscope.aliyuncs.com/...`) 及鉴权密钥等。

### 2. 启动 Python 后端

进入 `backend-fastapi` 目录，执行以下命令：

```bash
# 推荐使用虚拟环境
python -m venv venv
# 激活 venv (Windows: venv\Scripts\activate / Linux: source venv/bin/activate)

# 安装依赖
pip install -r requirements.txt

# 启动服务
uvicorn app.main:app --host 0.0.0.0 --port 8000 --reload
```
*API 文档将自动生成在 `http://localhost:8000/api/docs` (Swagger UI)*

### 3. 启动前端页面

进入 `frontend` 目录：

```bash
# 安装依赖
npm install 
# 或者 yarn install / pnpm install

# 本地运行
npm run dev
```

## 📝 核心业务亮点剖析

- **数据库容错与高并发**：在 `database.py` 中利用 SQLAlchemy 提供的 `pool_pre_ping=True` 选项与 `pool_recycle` 配置，防止 MySQL 长时间空闲挂断；通过 FastAPI 的 `Depends(get_db)` 生命周期函数优雅地管理数据库会话。
- **AI 对接策略**：与早期前端直连各大语言模型不同，本项目采用后端路由代理模式。前端统一调用 `/api/messages/chat` 接口，后端负责鉴别用户身份、组装上下文件请求、构建 Prompt，从而在应用层保障系统架构安全，并降低了客户端性能开销。

## 📄 License
MIT License
