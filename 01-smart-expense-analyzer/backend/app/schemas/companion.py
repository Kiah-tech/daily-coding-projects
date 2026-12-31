
from pydantic import BaseModel


class CompanionChatRequest(BaseModel):
    message: str


class CompanionChatResponse(BaseModel):
    reply: str
