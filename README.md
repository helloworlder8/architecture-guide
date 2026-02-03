# Transformers 风格 + 分层架构 Skill

本目录为 Cursor Skill：**transformers-style-guide**，用于在项目中统一应用 Transformers 代码风格与分层后端架构。

## 内容概览

| 路径 | 说明 |
|------|------|
| **SKILL.md** | 主技能文件，触发词与核心原则速查 |
| **reference/** | 架构、编码约定、类模式、示例索引 |
| **examples/layered_backend/** | **可运行的分层后端示例工程**（API/Service/Client/Utils + 配置与数据分离） |

## 示例工程：layered_backend

- 与任务文档中 Backend 架构一致（见 `transformers-style-skill-任务文档.md` 第 40–71 行）。
- 实现具体功能：**任务 CRUD**（列表、获取、创建、删除），数据存于 `data/`。
- 包含：类型提示、docstring、统一 logger、单测示例、`.env.example`、README。
- 运行：`cd examples/layered_backend && pip install -r requirements.txt && python run.py`，访问 http://localhost:8000/docs 。

可直接拷贝 `examples/layered_backend` 作为新项目骨架，按需重命名模块与类并扩展功能。

## 使用方式

- 在 Cursor 中，当对话涉及「transformers 风格」「代码架构」「分层后端」「文件结构」等时，本 Skill 会被引用。
- 需要详细说明时，可打开 `reference/*.md` 或参考 `examples/layered_backend` 的代码与 README。
