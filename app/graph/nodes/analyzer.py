def run(state):
    sales = [row["sales"] for row in state["data"]]
    return {
        "analysis": {
            "total_sales": sum(sales),
            "avg_sales": sum(sales) / len(sales)
        }
    }
