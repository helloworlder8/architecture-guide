# 架构详解

## 分层架构（Layered Architecture）

- **API 层**：只做路由、参数校验、调用 Service、封装 HTTP 响应。不写业务逻辑。
- **Service 层**：核心业务逻辑，与框架无关，可被 API、CLI、Job 等复用。
- **Client 层**：封装所有外部依赖（HTTP API、SSH、数据库、消息队列）。
- **Utils 层**：无状态的工具函数（文件读写、时间格式化、校验等）。
- **基础设施**：日志、配置加载、认证等，独立模块（如 `app/logging`）。

## 依赖方向

- 上层依赖下层，禁止反向或循环：`API → Service → Client/Utils`。
- Service 不 import 来自 api 的符号；Client/Utils 不依赖 Service。

## 配置与数据分离

- **配置**：环境变量（`.env`）、`config/*.yaml` 等，由代码在启动时加载。
- **数据**：业务数据文件放在 `data/` 或 `resources/`，不混在 `app/` 下。
- **日志**：输出目录固定为 `logs/`，便于轮转与排查。

## 目录组织

- **按层次划分**：同一层次的代码放在同一目录（如所有路由在 `api/`）。
- **按功能划分**：同一功能的不同层次可对应不同文件（如 `api/items.py` 调用 `service/item_service.py`）。
- **入口清晰**：每个包有 `__init__.py`；对外入口（如 FastAPI app）集中在少数文件。

## 扩展点

- 新增领域：在 api、service、client 下各增对应模块，保持分层。
- 新增外部依赖：在 client 下新增 client，Service 通过依赖注入或构造注入使用。
- 新增通用能力：放 utils 或独立 core 模块，避免在 service 里堆砌工具逻辑。
