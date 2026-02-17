import os

def read_sql_file(path: str) -> str:
    if not os.path.exists(path):
        raise FileNotFoundError(f"SQL file not found: {path}")

    with open(path, "r", encoding="utf-8") as file:
        return file.read()
