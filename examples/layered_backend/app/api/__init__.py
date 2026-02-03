from fastapi import FastAPI
from app.api.tasks import router as tasks_router


def create_app() -> FastAPI:
    """创建 FastAPI 应用并注册路由。"""
    app = FastAPI(title="Layered Backend API", version="1.0.0")
    app.include_router(tasks_router, prefix="/api", tags=["tasks"])
    return app
