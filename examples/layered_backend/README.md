# Layered Backend 示例工程

本目录是一个**可运行的分层后端示例**，对应任务文档中的 Backend 架构（API / Service / Client / Utils），用于参考或作为新项目骨架。

## 目录结构

```
layered_backend/
├── app/
│   ├── api/              # API 层：FastAPI 路由
│   │   ├── __init__.py   # create_app，注册路由
│   │   └── tasks.py      # 任务 CRUD 接口
│   ├── service/          # 业务逻辑层
│   │   └── task_service.py
│   ├── client/           # 外部/存储封装
│   │   └── storage_client.py
│   ├── utils/            # 工具与配置
│   │   ├── file_utils.py
│   │   └── config.py
│   └── logging/
│       └── logger.py
├── data/                 # 数据文件（与代码分离）
├── logs/                 # 日志输出
├── docs/                 # 文档
├── .env.example
├── requirements.txt
├── run.py                # 入口：python run.py
└── README.md
```

## 运行方式

```bash
# 安装依赖
pip install -r requirements.txt

# 复制环境配置（可选）
cp .env.example .env

# 启动服务（默认 http://0.0.0.0:8000）
python run.py
```

- 接口文档：http://localhost:8000/docs  
- 任务列表：`GET /api/tasks/`  
- 创建任务：`POST /api/tasks/`，Body: `{"title": "标题", "description": "描述"}`  

## 设计要点

- **分层**：API 只做路由与校验，业务在 Service，存储访问在 Client，工具在 Utils。
- **配置与数据分离**：数据存于 `data/`，配置用 `.env`，日志输出到 `logs/`。
- **可维护**：单一职责、依赖方向清晰（API → Service → Client/Utils），便于扩展与单测。

## 扩展建议

- 新增领域：在 `api/`、`service/`、`client/` 下增加对应模块，保持同一分层。
- 替换存储：实现新的 Client（如 DBClient），在 TaskService 中注入即可。
- 增加认证：在 `api` 层加依赖（如 `Depends(verify_token)`），或独立 `app/auth` 模块。
