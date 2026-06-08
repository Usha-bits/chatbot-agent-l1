from fastapi import Request
from fastapi.responses import (
    JSONResponse
)

from app.logger import logger
from app.exceptions import (
    ChatbotException
)

async def global_exception_handler(
    request: Request,
    exc: Exception
):

    request_id = getattr(
        request.state,
        "request_id",
        "unknown"
    )

    logger.exception(
        f"RequestID={request_id} | Unhandled Exception"
    )

    return JSONResponse(
        status_code=500,
        content={
            "detail": "Internal Server Error",
            "request_id": request_id
        }
    )
    
async def chatbot_exception_handler(
    request: Request,
    exc: ChatbotException
):

    request_id = getattr(
        request.state,
        "request_id",
        "unknown"
    )

    logger.error(
        f"RequestID={request_id} | {exc.message}"
    )

    return JSONResponse(
        status_code=exc.status_code,
        content={
            "message": exc.message,
            "request_id": request_id
        }
    )