"""
存储客户端。封装对持久化存储的读写，此处以 JSON 文件为例。
Service 层只依赖本 Client 的接口，不直接操作文件，便于日后替换为 DB 或远程 API。
"""
from pathlib import Path
from typing import Any

from app.utils.file_utils import read_json_file, write_json_file
from app.logging.logger import setup_logger

logger = setup_logger(__name__)


class StorageClient:
    """基于文件的键值存储客户端。键为字符串，值为可 JSON 序列化的结构。"""

    def __init__(self, base_path: Path):
        """初始化存储路径。

        Args:
            base_path: 数据文件所在目录（与代码分离，如 data/）。
        """
        self._base_path = Path(base_path)
        self._base_path.mkdir(parents=True, exist_ok=True)

    def get(self, key: str) -> Any:
        """按 key 读取整份数据（如 list 或 dict）。

        Args:
            key: 存储键，对应文件名（不含扩展名）。

        Returns:
            读取到的数据；不存在则返回空 dict。
        """
        path = self._base_path / f"{key}.json"
        data = read_json_file(path)
        logger.debug("StorageClient.get key=%s found=%s", key, bool(data))
        return data

    def set(self, key: str, value: Any) -> None:
        """将 value 写入 key 对应存储。

        Args:
            key: 存储键。
            value: 可 JSON 序列化的对象。
        """
        path = self._base_path / f"{key}.json"
        write_json_file(path, value)
        logger.debug("StorageClient.set key=%s", key)
