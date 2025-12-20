FORBIDDEN = ["DROP", "DELETE", "TRUNCATE"]

def validate_sql(sql: str):
    for word in FORBIDDEN:
        if word in sql.upper():
            raise ValueError("Unsafe SQL detected")
