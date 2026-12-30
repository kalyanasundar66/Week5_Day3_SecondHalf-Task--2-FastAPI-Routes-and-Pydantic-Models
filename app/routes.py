from fastapi import APIRouter
from .models import ChatRequest, ChatResponse

router = APIRouter()


@router.get("/sessions/{session_id}")
async def get_session(session_id: str):
    """
    Retrieve session information using a path parameter.
    """

    return {
        "session_id": session_id,
        "status": "active",
        "message": f"Session {session_id} retrieved successfully"
    }


@router.post("/chat", response_model=ChatResponse)
async def chat(request: ChatRequest):
    """
    Receive a validated chat request and return a response.
    """

    # Convert Pydantic model into a Python dictionary.
    request_data = request.model_dump()

    message = request_data["message"]

    return ChatResponse(
        reply=f"You said: {message}",
        message_length=len(message)
    )