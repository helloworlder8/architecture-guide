"""
文件读写工具。与业务无关，仅提供 JSON 等格式的读写，供 Client/Service 使用。
"""
import json
from pathlib import Path
from typing import Any


def read_json_file(file_path: str | Path) -> Any:
    """读取 JSON 文件。

    Args:
        file_path: 文件路径。

    Returns:
        解析后的对象（dict/list 等）。文件不存在或为空时返回空 dict。
    """
    path = Path(file_path)
    if not path.exists():
        return {}
    with open(path, "r", encoding="utf-8") as f:
        try:
            return json.load(f)
        except json.JSONDecodeError:
            return {}


def write_json_file(file_path: str | Path, data: Any) -> None:
    """写入 JSON 文件。

    Args:
        file_path: 文件路径。
        data: 可 JSON 序列化的对象。
    """
    path = Path(file_path)
    path.parent.mkdir(parents=True, exist_ok=True)
    with open(path, "w", encoding="utf-8") as f:
        json.dump(data, f, ensure_ascii=False, indent=2)
