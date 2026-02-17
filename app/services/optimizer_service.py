from app.services.gemini_service import optimize_with_gemini
from app.services.sql_parser_service import parse_schema
from app.utils.file_reader import read_sql_file

async def optimize_query(sql_file_path: str, raw_query: str):

    schema = read_sql_file(sql_file_path)
    parsed_schema = parse_schema(schema)

    gemini_response = await optimize_with_gemini(parsed_schema, raw_query)
    if not isinstance(gemini_response, list):
        raise Exception("Invalid response format from Gemini")

    return gemini_response
