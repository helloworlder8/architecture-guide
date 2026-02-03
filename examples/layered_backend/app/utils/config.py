"""
配置加载。从环境变量或 .env 读取，避免魔法数写死在代码中。
"""
import os
from pathlib import Path
from typing import Optional


def get_env(key: str, default: Optional[str] = None) -> str:
    """获取环境变量。

    Args:
        key: 变量名。
        default: 未设置时的默认值。

    Returns:
        环境变量值或 default。
    """
    return os.getenv(key, default or "")


def get_data_dir() -> Path:
    """获取数据目录（与代码分离）。优先使用环境变量 DATA_DIR。"""
    data_dir = get_env("DATA_DIR")
    if data_dir:
        return Path(data_dir)
    # 默认：项目根下的 data/（从 app/utils/config.py 回退到项目根）
    return Path(__file__).resolve().parents[2] / "data"
