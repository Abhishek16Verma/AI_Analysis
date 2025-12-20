from typing import TypedDict, List

class GraphState(TypedDict):
    user_query: str
    sql_query: str
    data: List[dict]
    analysis: dict
    valid: bool
    report_path: str
    retries: int