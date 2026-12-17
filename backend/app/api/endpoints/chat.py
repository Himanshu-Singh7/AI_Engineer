from fastapi import APIRouter,HTTPException
from app.services.chat_service import chat_with_recruiter
from app.schemas.chat import ChatRequest , ChatResponse

router = APIRouter()


@router.post("/chat" , response_model=ChatResponse)
def chat(request : ChatRequest) :
    try:
        answer = chat_with_recruiter(request.question)
        return ChatResponse(answer=answer)
    except:
        HTTPException(status_code=500 , detail=str(e))

