
from fastapi import APIRouter
from app.models.chatbot_model import ChatRequest
from app.services.chatbot_service import generate_chat_response
from starlette.responses import StreamingResponse

router = APIRouter()

@router.post("/chat")
async def chat(request: ChatRequest):
    """
    POST /api/chat/stream
    Body: { "messages": [{ "role": "user", "content": "Hi there" }] }
    """
    messages = [msg.dict() for msg in request.messages]
    return StreamingResponse(generate_chat_response(messages), media_type="text/event-stream")
