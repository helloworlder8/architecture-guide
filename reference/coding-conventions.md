# 编码约定

## 命名规范

- **类名**：`PascalCase`（如 `ItemService`、`BertConfig`）
- **函数/方法/变量**：`snake_case`（如 `get_item_by_id`、`hidden_size`）
- **常量**：`UPPER_SNAKE_CASE`（如 `MAX_PAGE_SIZE`）
- **私有**：单下划线前缀 `_private_method`，仅模块内使用

## 文档字符串（Docstring）

- 使用 Google 风格或 NumPy 风格。
- 必须包含：简短描述、Args、Returns（若有返回值）、Raises（若抛异常）。
- 示例（Google 风格）：

```python
def get_item(item_id: str) -> Optional[dict]:
    """根据 ID 获取单项。

    Args:
        item_id: 项的唯一标识。

    Returns:
        存在则返回该项字典，否则返回 None。
    """
```

## 导入顺序

1. 标准库（按字母序）
2. 第三方库（按字母序）
3. 本地包（如 `from app.service.item_service import ItemService`）

## 类型提示

- 函数参数与返回值尽量标注类型（Python 3.6+）。
- 复杂结构可用 `TypedDict` 或 Pydantic model。

## 错误处理

- 业务错误用自定义异常或明确 HTTP 状态码，避免裸 `Exception`。
- 日志记录异常上下文（如 request_id、关键参数），便于排查。

## 日志

- 使用 `logging.get_logger(__name__)` 或项目封装的 `setup_logger(__name__)`。
- 级别：DEBUG 开发，INFO 正常流程，WARNING 可恢复异常，ERROR 需关注。
