from fastapi import APIRouter
from fastapi import responses
from pydantic import BaseModel
from app.services.chat_service import ChatService

router = APIRouter()
chat_service = ChatService()

class ChatRequest(BaseModel):
    message: str

# @router.post('/chat')
# async def chat(req: ChatRequest):
#     result = await chat_service.chat(req.message)
#     return result

@router.post('/chat')
async def chat(req: ChatRequest):
    result = chat_service.chat(req.message)
    return responses.StreamingResponse(result, media_type="text/plain")
