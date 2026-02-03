"""
TaskService 单测示例。Service 层不依赖 FastAPI，便于用内存或临时文件测试。
"""
import tempfile
from pathlib import Path

from app.client.storage_client import StorageClient
from app.service.task_service import TaskService


def test_create_and_list_tasks():
    """创建任务后列表应包含该任务。"""
    with tempfile.TemporaryDirectory() as tmp:
        storage = StorageClient(Path(tmp))
        service = TaskService(storage_client=storage)
        task = service.create_task(title="测试任务", description="描述")
        assert task["id"]
        assert task["title"] == "测试任务"
        tasks = service.list_tasks()
        assert len(tasks) == 1
        assert tasks[0]["id"] == task["id"]


def test_get_and_delete_task():
    """获取与删除行为正确。"""
    with tempfile.TemporaryDirectory() as tmp:
        storage = StorageClient(Path(tmp))
        service = TaskService(storage_client=storage)
        created = service.create_task(title="待删除")
        task_id = created["id"]
        assert service.get_task(task_id) is not None
        ok = service.delete_task(task_id)
        assert ok is True
        assert service.get_task(task_id) is None
        assert service.delete_task(task_id) is False
