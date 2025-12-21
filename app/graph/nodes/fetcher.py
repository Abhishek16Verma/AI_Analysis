from app.mcp.db_client import run_sql

def run(state):
    print(state,"------------state")
    data = run_sql(state["sql_query"])
    return {"data": data}
