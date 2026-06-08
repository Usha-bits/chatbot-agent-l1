from fastapi import FastAPI, Request

from app.models import ChatRequest, ChatResponse

from app.middleware import RequestIDMiddleware

from app.service import ChatService

from app.settings import settings

from app.logger import logger

from app.handlers import (
    chatbot_exception_handler
    )

from app.exceptions import (
    ChatbotException,
    global_exception_handler
    )

app = FastAPI(
    title=settings.app_name,
    version="1.0.0"
)

app.add_middleware(RequestIDMiddleware)

app.add_exception_handler(
    Exception,
    global_exception_handler
)

app.add_exception_handler(
    ChatbotException,
    chatbot_exception_handler
)

@app.get("/health")
async def health():
    return {"status": "healthy"}


@app.post(
    "/chat",
    response_model=ChatResponse
)
async def chat(
    request: Request,
    payload: ChatRequest
):

    # raise Exception("Testing Global Handler")

    request_id = getattr(
        request.state,
        "request_id",
        "unknown"
    )
        
    logger.info(
        f"RequestID={request_id} | Incoming chat request"
    )

    response = await ChatService.get_response(
        payload.message
    )

    logger.info(
        f"RequestID={request_id} | Response generated"
    )

    return ChatResponse(
        response=response
    )
    
    