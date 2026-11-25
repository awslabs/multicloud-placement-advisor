"""Answer check routes, handled by services/validation_service.py.

POST /api/v1/answer-validations runs Pass 1 (is the answer sufficient, and its tier).
POST /api/v1/answer-validations/follow-ups runs Pass 2 (follow-up questions for an insufficient answer).
Both routes require a caller (security.require_caller).
"""

from fastapi import APIRouter, Depends

from app.models.requests import AIFollowUpRequest, FollowUpRequest
from app.models.responses import AIFollowUpResponse
from app.security import require_caller
from app.services.validation_service import (
    generate_followups as _generate_followups,
)
from app.services.validation_service import (
    validate_answer as _validate_answer,
)

router = APIRouter(dependencies=[Depends(require_caller)])


@router.post("/api/v1/answer-validations", response_model=AIFollowUpResponse)
async def validate_answer(request: AIFollowUpRequest) -> AIFollowUpResponse:
    """Judge with the AI model whether the answer gives enough detail, and its tier (Pass 1)."""
    return _validate_answer(request)


@router.post("/api/v1/answer-validations/follow-ups", response_model=AIFollowUpResponse)
async def generate_followups(request: FollowUpRequest) -> AIFollowUpResponse:
    """Write follow-up questions for an insufficient answer from the question's knowledge (Pass 2)."""
    return _generate_followups(request)
