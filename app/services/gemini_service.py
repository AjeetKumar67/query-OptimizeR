import json
import google.generativeai as genai
from app.core.config import settings

async def optimize_with_gemini(schema: str, queries: list[str]) -> list[dict[str, any]]:
    
    genai.configure(api_key=settings.GEMINI_API_KEY)
    model = genai.GenerativeModel("gemini-3-flash-preview")

    prompt = f"""
        You are a senior-level SQL performance optimization and validation expert.

        You will receive:
        1. A database schema containing multiple tables.
        2. A list of SQL queries.

        Your responsibilities for EACH query:

        1. Validate Tables:
        - Check if all referenced tables exist in the provided schema.
        - If any table does not exist, return an error message for that query.

        2. Validate Columns:
        - Ensure referenced columns exist in the respective tables.
        - If invalid columns are found, return an error.

        3. Query Optimization:
        - Optimize performance without changing query results.
        - Improve JOIN conditions if applicable.
        - Optimize nested queries and subqueries.
        - Optimize closure queries (GROUP BY, HAVING, ORDER BY, aggregates).
        - Remove unnecessary subqueries.
        - Replace SELECT * with explicit columns where appropriate.
        - Avoid redundant conditions.

        4. Index Suggestions:
        - Suggest appropriate indexes for filtering, joins, grouping, and ordering.
        - Prefer covering indexes when applicable.

        5. SQL Quality:
        - Ensure syntactically correct SQL.
        - Maintain ANSI SQL compatibility where possible.

        6. Strict Output Rules:
        - Return ONLY valid JSON.
        - No markdown.
        - No explanation outside JSON.
        - Never leave fields empty.

        Database Schema:
        ----------------
        {schema}

        SQL Queries (List):
        -------------------
        {json.dumps(queries, indent=2)}

        Return STRICT JSON in this exact structure:

        {{
        "results": [
            {{
            "original_query": "",
            "optimized_query": "",
            "explanation": "",
            "index_suggestions": [
                "CREATE INDEX ..."
            ]
            }}
        ]
        }}

    """
    response = model.generate_content(prompt)
    cleaned = (
        response.text.strip()
        .replace("```json", "")
        .replace("```", "")
    )
    

    try:
        parsed = json.loads(cleaned)
        return parsed.get("results", [])
    except json.JSONDecodeError:
        raise Exception("Invalid JSON response from Gemini")
