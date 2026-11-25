"""Recompute route: POST /api/v1/recompute scores the reviewed numbers synchronously, with no AI calls.

The route requires a caller (security.require_caller).
"""

import logging

from fastapi import APIRouter, Depends

from app.models.requests import RecomputeRequest
from app.models.responses import AnalysisResponse
from app.security import require_caller
from app.services.recompute_service import recompute as _recompute

logger = logging.getLogger(__name__)

router = APIRouter(dependencies=[Depends(require_caller)])


@router.post("/api/v1/recompute", response_model=AnalysisResponse)
async def recompute_scores(request: RecomputeRequest):
    """Recompute the scores from the user's reviewed final numbers.

    Runs the deterministic scoring with no AI calls, so it returns the result synchronously (unlike the
    asynchronous /api/v1/analyses job). The Review & Adjust screen calls it on Accept and Continue to produce
    the accepted result that Results shows.
    """
    return _recompute(request)
