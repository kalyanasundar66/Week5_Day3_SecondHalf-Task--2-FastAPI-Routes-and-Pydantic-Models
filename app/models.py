from pydantic import BaseModel, Field


class ChatRequest(BaseModel):
    message: str = Field(
        min_length=1,
        max_length=2000,
        description="Message sent by the user"
    )


class ChatResponse(BaseModel):
    reply: str
    message_length: int