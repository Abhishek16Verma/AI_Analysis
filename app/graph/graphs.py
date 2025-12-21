
from langgraph.graph import StateGraph, END
from app.graph.state import GraphState
from app.graph.nodes import planner, fetcher, analyzer, validator, reporter


# def build_graph(state):
#     # Dummy implementation for demonstration
#     state["valid"] = True
#     state["analysis"] = {"result": "Graph executed successfully"}
#     return state

graph = StateGraph(GraphState)

graph.add_node("planner", planner.run)
graph.add_node("fetch", fetcher.run)
graph.add_node("analyze", analyzer.run)
graph.add_node("validate", validator.run)
graph.add_node("report", reporter.run)

graph.set_entry_point("planner")

graph.add_edge("planner", "fetch")
graph.add_edge("fetch", "analyze")
graph.add_edge("analyze", "validate")

graph.add_conditional_edges(
    "validate",
    lambda s: "report" if s["valid"] else "analyze"
)

graph.add_edge("report", END)

app = graph.compile()
