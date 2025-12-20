def run(state):
    valid = state["analysis"]["records"] > 0
    return {"valid": valid}
