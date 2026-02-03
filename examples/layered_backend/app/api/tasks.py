"""
任务相关 API。仅做路由、参数校验与响应封装，业务逻辑委托给 TaskService。
"""
from fastapi import APIRouter, HTTPException
from pydantic import BaseModel

from app.service.task_service import TaskService
from app.logging.logger import setup_logger

logger = setup_logger(__name__)

router = APIRouter(prefix="/tasks", tags=["tasks"])
_service: TaskService | None = None


def get_task_service() -> TaskService:
    """获取 TaskService 单例，便于依赖注入与测试替换。"""
    global _service
    if _service is None:
        _service = TaskService()
    return _service


class CreateTaskRequest(BaseModel):
    """创建任务请求体。"""
    title: str
    description: str = ""


class TaskResponse(BaseModel):
    """任务响应模型（可扩展）。"""
    id: str
    title: str
    description: str
    created_at: str
    updated_at: str


@router.get("/", response_model=list)
def list_tasks():
    """列出所有任务。"""
    service = get_task_service()
    return service.list_tasks()


@router.get("/{task_id}", response_model=dict)
def get_task(task_id: str):
    """根据 ID 获取任务。"""
    service = get_task_service()
    task = service.get_task(task_id)
    if task is None:
        raise HTTPException(status_code=404, detail="Task not found")
    return task


@router.post("/", response_model=dict)
def create_task(body: CreateTaskRequest):
    """创建新任务。"""
    if not body.title.strip():
        raise HTTPException(status_code=400, detail="title is required")
    service = get_task_service()
    return service.create_task(title=body.title, description=body.description)


@router.delete("/{task_id}")
def delete_task(task_id: str):
    """删除任务。"""
    service = get_task_service()
    ok = service.delete_task(task_id)
    if not ok:
        raise HTTPException(status_code=404, detail="Task not found")
    return {"ok": True}
