from app.services.job_service import run_graph

def get_status(task_id: str):
    res = run_graph.AsyncResult(task_id)
    return {
        "state": res.state,
        "result": res.result if res.ready() else None
    }
