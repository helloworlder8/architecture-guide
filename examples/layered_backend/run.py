"""
应用入口。加载 .env 后启动 FastAPI。可直接运行：python run.py
"""
from pathlib import Path

# 在导入 app 前加载 .env（项目根目录）
try:
    from dotenv import load_dotenv
    env_path = Path(__file__).resolve().parent / ".env"
    load_dotenv(env_path)
except ImportError:
    pass

import uvicorn
from app.api import create_app

app = create_app()

if __name__ == "__main__":
    uvicorn.run(
        "run:app",
        host="0.0.0.0",
        port=8000,
        reload=True,
    )
