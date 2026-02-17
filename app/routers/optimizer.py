from fastapi import APIRouter, HTTPException
from app.schemas.optimizer_schema import OptimizeRequest, OptimizeResponse
from app.services.optimizer_service import optimize_query
from app.core.logging_config import get_logger

router = APIRouter(prefix="/optimizer", tags=["SQL Optimizer"])
logger = get_logger()

@router.post("/", response_model=OptimizeResponse)
async def optimize(request: OptimizeRequest):
    try:
        result = await optimize_query(
            request.sql_file_path,
            request.raw_query
        )
        logger.info("Query optimized successfully")
        return OptimizeResponse(results=result)
    except FileNotFoundError as e:
        logger.error(str(e))
        raise HTTPException(status_code=404, detail=str(e))
    except Exception as e:
        logger.error(str(e))
        raise HTTPException(status_code=500, detail="Internal Server Error")
