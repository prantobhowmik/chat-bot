from fastapi import APIRouter, Request
from app.models.chatbot_model import ChatRequest, ChatResponse
from app.services.chatbot_service import generate_chat_response
from starlette.responses import StreamingResponse

router = APIRouter()

@router.post("/chat")
async def chat(request: Request):
    data = await request.json()
    messages = data.get("messages", [])
    return StreamingResponse(generate_chat_response(messages), media_type="text/event-stream")
