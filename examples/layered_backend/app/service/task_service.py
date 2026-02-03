"""
任务业务逻辑。负责任务的 CRUD 与校验，不依赖 FastAPI，可被 API、CLI、Job 等复用。
"""
from typing import Any, List, Optional
from datetime import datetime

from app.client.storage_client import StorageClient
from app.logging.logger import setup_logger
from app.utils.config import get_data_dir

logger = setup_logger(__name__)

STORAGE_KEY_TASKS = "tasks"


class TaskService:
    """任务服务：创建、列表、获取、删除。"""

    def __init__(self, storage_client: Optional[StorageClient] = None):
        """可选注入 StorageClient，便于测试；默认使用 data 目录。"""
        self._storage = storage_client or StorageClient(get_data_dir())

    def list_tasks(self) -> List[dict]:
        """返回所有任务列表。

        Returns:
            任务字典列表，按创建时间倒序。
        """
        data = self._storage.get(STORAGE_KEY_TASKS)
        tasks = data if isinstance(data, list) else []
        tasks = sorted(tasks, key=lambda t: t.get("created_at", ""), reverse=True)
        logger.info("list_tasks count=%s", len(tasks))
        return tasks

    def get_task(self, task_id: str) -> Optional[dict]:
        """根据 ID 获取单条任务。

        Args:
            task_id: 任务 ID。

        Returns:
            存在则返回该任务字典，否则 None。
        """
        tasks = self._storage.get(STORAGE_KEY_TASKS)
        if not isinstance(tasks, list):
            return None
        for t in tasks:
            if t.get("id") == task_id:
                return t
        return None

    def create_task(self, title: str, description: str = "") -> dict:
        """创建新任务。

        Args:
            title: 标题，必填。
            description: 描述，可选。

        Returns:
            新任务的字典（含 id、created_at 等）。
        """
        tasks = self._storage.get(STORAGE_KEY_TASKS)
        if not isinstance(tasks, list):
            tasks = []
        import uuid
        now = datetime.utcnow().strftime("%Y-%m-%dT%H:%M:%SZ")
        task = {
            "id": str(uuid.uuid4()),
            "title": title,
            "description": description,
            "created_at": now,
            "updated_at": now,
        }
        tasks.append(task)
        self._storage.set(STORAGE_KEY_TASKS, tasks)
        logger.info("create_task id=%s title=%s", task["id"], title)
        return task

    def delete_task(self, task_id: str) -> bool:
        """删除指定任务。

        Args:
            task_id: 任务 ID。

        Returns:
            是否删除成功（存在并删除为 True）。
        """
        tasks = self._storage.get(STORAGE_KEY_TASKS)
        if not isinstance(tasks, list):
            return False
        before = len(tasks)
        tasks = [t for t in tasks if t.get("id") != task_id]
        if len(tasks) == before:
            return False
        self._storage.set(STORAGE_KEY_TASKS, tasks)
        logger.info("delete_task id=%s", task_id)
        return True
