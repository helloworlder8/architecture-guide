# 代码示例索引

## 分层后端示例（推荐）

- **examples/layered_backend/**：完整可运行的后端工程，演示：
  - API 层（FastAPI 路由）
  - Service 层（任务/条目业务逻辑）
  - Client 层（存储/外部服务封装）
  - Utils 与 Logging
  - 配置与数据分离（`.env`、`data/`、`logs/`）
  - 类型提示、docstring、统一 logger

可直接拷贝该目录作为新项目骨架，按需增删 api/service/client 模块。

## 使用方式

1. 拷贝 `layered_backend` 到你的项目根目录。
2. 重命名 `app` 内模块与类以匹配你的领域（如 item → order）。
3. 保持分层与依赖方向，在对应层添加新功能。
