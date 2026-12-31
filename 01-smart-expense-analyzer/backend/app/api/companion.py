
from fastapi import APIRouter, Depends
from sqlalchemy.orm import Session

from app.database.dependencies import get_db
from app.schemas.companion import (
    CompanionChatRequest,
    CompanionChatResponse
)
from app.services.companion_context import get_companion_context
from app.services.companion_ai import ask_companion


router = APIRouter(
    prefix="/api/companion",
    tags=["AI Companion"]
)


@router.post("/chat", response_model=CompanionChatResponse)
def chat_with_companion(
    request: CompanionChatRequest,
    db: Session = Depends(get_db)
):
    context = get_companion_context(db)

    answer = ask_companion(
        request.message,
        context
    )

    return CompanionChatResponse(reply=answer)
