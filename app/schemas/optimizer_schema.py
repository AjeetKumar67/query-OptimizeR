from pydantic import BaseModel, Field
from typing import List

class OptimizeRequest(BaseModel):
    sql_file_path: str = Field(..., example="schemas/db_schema.sql")
    raw_query: list[str] = Field(
        ...,
        example=[
            "SELECT * FROM users",
            "SELECT id, name FROM orders WHERE status = 'active'"
        ]
    )


class QueryOptimizationResult(BaseModel):
    original_query: str
    optimized_query: str
    explanation: str
    index_suggestions: List[str]


class OptimizeResponse(BaseModel):
    results: List[QueryOptimizationResult]


