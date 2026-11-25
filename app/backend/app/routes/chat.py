"""Chat route: POST /api/v1/chat-messages answers a question about an analysis (services/chat_service.py).

The route requires a caller (security.require_caller).
"""

from fastapi import APIRouter, Depends

from app.models.requests import ChatRequest
from app.models.responses import ChatResponse
from app.security import require_caller
from app.services.chat_service import chat_about_analysis as _chat_about_analysis

router = APIRouter(dependencies=[Depends(require_caller)])


@router.post("/api/v1/chat-messages", response_model=ChatResponse)
async def chat_about_analysis(request: ChatRequest):
    """Answer the user's message about the analysis in the request, using the AI model."""
    return _chat_about_analysis(request)
