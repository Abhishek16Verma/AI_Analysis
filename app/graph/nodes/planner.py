from app.llm.llm_client import get_llm
from textwrap import dedent

def run(state):
    llm = get_llm()
    user_query = state.get("user_query", "")
    prompt = dedent(f"""
    Generate SAFE SQL (SELECT only) for:
    {user_query}
    """).strip()

    sql = ""
    try:
        result = llm(prompt)
        if isinstance(result, str):
            sql = result
        elif hasattr(result, "text"):
            sql = result.text
        elif hasattr(result, "generations"):
            gens = getattr(result, "generations")
            if gens and gens[0] and gens[0][0]:
                sql = getattr(gens[0][0], "text", "") or str(gens[0][0])
        else:
            sql = str(result)
    except Exception:
        try:
            if hasattr(llm, "generate"):
                out = llm.generate([prompt]) if not isinstance(prompt, list) else llm.generate(prompt)
                if hasattr(out, "generations"):
                    gens = getattr(out, "generations")
                    if gens and gens[0] and gens[0][0]:
                        sql = getattr(gens[0][0], "text", "") or str(gens[0][0])
                else:
                    sql = str(out)
            elif hasattr(llm, "predict"):
                sql = llm.predict(prompt)
        except Exception:
            sql = ""

    return {
        "retries": state.get("retries", 0),
        "user_query": user_query,
        "sql": sql
    }
