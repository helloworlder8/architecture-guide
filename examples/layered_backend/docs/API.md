# API 说明

- 基础路径：`http://localhost:8000/api/tasks`
- 列表：`GET /api/tasks/`
- 获取：`GET /api/tasks/{task_id}`
- 创建：`POST /api/tasks/`，Body: `{"title": "标题", "description": "描述"}`
- 删除：`DELETE /api/tasks/{task_id}`

启动后访问 http://localhost:8000/docs 查看 Swagger UI。
