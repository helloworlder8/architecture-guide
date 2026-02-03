---
name: transformers-style-guide
description: Apply Transformers code architecture and style plus layered backend structure (API/Service/Client/Utils). Use when the user asks for transformers style, code architecture, file structure, layered backend, or wants to create/maintain a professional Python project following these conventions.
---

# Transformers 风格 + 分层架构代码指南

本 Skill 帮助你在项目中应用 **Transformers 设计哲学** 与 **分层后端架构**（参考 Backend 代码库），形成统一、可维护的代码风格与文件结构。

## 何时使用

- 新建项目需要确定目录结构与分层
- 写/审查代码需符合 Transformers 风格（命名、docstring、One Model One File）
- 需要参考分层架构示例（API → Service → Client → Utils）
- 需要配置与数据分离、日志与代码分离的实践

## 核心原则速查

### 设计哲学（Transformers）
- **One Model, One File**：核心逻辑单文件内自上而下可见
- **Code is the Product**：优化可读与 diff，显式命名优于间接
- **Minimal User API**：少代码路径、可预测 kwargs、稳定方法
- **Standardize, Don't Abstract**：模型/业务特定留在各自模块，共享接口只做通用基础设施

### 文件结构（分层架构）
- **API 层**：HTTP 路由、请求/响应，不写业务逻辑
- **Service 层**：核心业务逻辑，不依赖 Web 框架
- **Client 层**：外部服务（HTTP、SSH、DB）封装
- **Utils 层**：纯函数工具
- **配置与数据分离**：`data/`、`config/`、`logs/` 与代码分离

### 命名与组织
- 类名 `PascalCase`，函数/变量 `snake_case`，常量 `UPPER_SNAKE_CASE`
- 模块文件 `snake_case.py`，主类与文件名对应（如 `ModelService` → `model_service.py`）
- 导入顺序：标准库 → 第三方 → 本地；使用类型提示与统一 logger

## 分层目录结构模板

```
project/
├── app/                      # 应用核心代码
│   ├── api/                  # API 路由层（FastAPI）
│   ├── service/              # 业务逻辑层
│   ├── client/               # 外部客户端层
│   ├── utils/                # 工具函数
│   └── logging/              # 日志（基础设施）
├── config/                   # 配置文件（可选）
├── data/                     # 数据文件（与代码分离）
├── docs/                     # 文档
├── logs/                     # 日志输出
├── tests/                    # 测试（与 app 结构对应）
├── .env.example
├── requirements.txt
└── README.md
```

## 本 Skill 提供的资源

- **reference/architecture.md**：架构详解、依赖方向、配置与数据分离
- **reference/coding-conventions.md**：命名、docstring、类型提示、错误处理
- **reference/class-patterns.md**：Configuration/Model/Preprocessing 类模式（Transformers）
- **examples/layered_backend/**：**可运行的分层后端示例工程**，包含完整 API/Service/Client/Utils、配置与数据分离，可直接拷贝扩展

## 代码审查检查清单

- [ ] 目录是否按分层划分（api/service/client/utils）
- [ ] 配置与数据是否在 data/、config/、.env，未写死在代码中
- [ ] 命名是否符合 PascalCase/snake_case
- [ ] 是否有类型提示与 docstring（Args/Returns）
- [ ] 是否使用统一 logger（`logging.get_logger(__name__)`）
- [ ] 依赖方向是否合理（API → Service → Client/Utils，无循环）

## 进一步优化与维护建议

- 为 Service 层编写单测，便于重构
- 使用 `.env` + `pydantic-settings` 管理配置，避免散落魔法数
- 日志统一从 `app/logging` 获取，便于轮转与级别控制
- 新增功能时先确定所属层次，再落文件，保持“一个文件一个主职责”
