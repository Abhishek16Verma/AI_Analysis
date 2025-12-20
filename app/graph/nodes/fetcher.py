from mcp.db_client import run_sql

def run(state):
    data = run_sql(state["sql_query"])
    return {"data": data}
