from llm.llm_client import get_llm

def run(state):
    llm = get_llm()
    prompt = f"Generate safe SQL for: {state['user_query']}"
    sql = llm.predict(prompt)

    return {
        "sql_query": sql,
        "retries": state.get("retries", 0)
    }
