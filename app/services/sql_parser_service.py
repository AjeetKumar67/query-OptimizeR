import sqlparse

def parse_schema(schema_sql: str) -> str:
    parsed = sqlparse.format(
        schema_sql,
        reindent=True,
        keyword_case="upper"
    )
    return parsed
