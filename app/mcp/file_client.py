import pandas as pd
import uuid

def write_report(data: dict):
    path = f"reports/{uuid.uuid4()}.xlsx"
    df = pd.DataFrame([data])
    df.to_excel(path, index=False)
    return path
