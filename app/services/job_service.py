from celery import Celery
import os
from app.graph.graphs import build_graph

celery = Celery(
    "worker",
    broker=os.getenv("REDIS_URL"),
    backend=os.getenv("REDIS_URL")
)

@celery.task
def run_graph(state):
    graph = build_graph()
    return graph.invoke(state)

def submit_job(query: str):
    state = {
        "user_query": query,
        "sql_query": "",
        "data": [],
        "analysis": {},
        "valid": False,
        "report_path": "",
        "retries": 0
    }
    task = run_graph.delay(state)
    return task.id
