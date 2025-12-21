from celery import Celery
import os

# Import inside task to avoid heavy work at import time in some runtimes
from typing import Any, Dict

# Broker/result backend: prefer explicit Celery env names, fall back to REDIS_URL
broker_url = os.getenv("CELERY_BROKER_URL") or os.getenv("REDIS_URL") or "redis://localhost:6379/0"
result_backend = os.getenv("CELERY_RESULT_BACKEND") or os.getenv("REDIS_URL") or "redis://localhost:6379/0"

celery = Celery("app", broker=broker_url, backend=result_backend)

# Use JSON for portability and set a few sensible defaults
celery.conf.update(
    task_serializer="json",
    result_serializer="json",
    accept_content=["json"],
    timezone="UTC",
    enable_utc=True,
)


@celery.task
def run_graph(state: Dict[str, Any]):
    # import inside task so worker loads modules only when executing
    from app.graph.graphs import app

    graph = app
    print("Running graph with state:", state)
    return graph.invoke(state)

def submit_job(query: str) -> str:
    state = {
        "user_query": query,
        "sql_query": "select * from users;",
        "data": [],
        "analysis": 15,
        "valid": False,
        "report_path": "",
        "retries": 0
    }
    task = run_graph.apply_async(args=[state])
    return str(task.id)
