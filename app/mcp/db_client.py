from sqlalchemy import create_engine, text
import os

# engine = create_engine(os.getenv("DATABASE_URL"))
engine = create_engine("mysql+pymysql://root:root@localhost:3306/sales")

def run_sql(query: str):
    with engine.connect() as conn:
        result = conn.execute(text(query))
        return [dict(row) for row in result]
