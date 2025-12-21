from app.mcp.file_client import write_report

def run(state):
    path = write_report(state["analysis"])
    return {"report_path": path}
