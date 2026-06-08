from fastapi import Request
from fastapi.responses import JSONResponse

from app.logger import logger


class ChatbotException(Exception):

    def __init__(
        self,
        message: str,
        status_code: int = 500
    ):
        self.message = message
        self.status_code = status_code

        super().__init__(message)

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
        f"RequestID={request_id} | Unhandled Exception : {str(exc)}"
    )

    return JSONResponse(
        status_code=500,
        content={
            "detail": "Internal Server Error",
            "request_id": request_id
        }
    )

