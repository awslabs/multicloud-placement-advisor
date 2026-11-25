"""Route registration for the Multicloud Placement Advisor API.

``register_routes`` (called from main.py) adds every route module's router to the FastAPI app.
"""

from fastapi import FastAPI

from app.routes.analysis import router as analysis_router
from app.routes.chat import router as chat_router
from app.routes.config import router as config_router
from app.routes.recompute import router as recompute_router
from app.routes.reports import router as reports_router
from app.routes.validation import router as validation_router


def register_routes(app: FastAPI) -> None:
    """Add the router of every route module to the FastAPI app."""
    app.include_router(config_router)
    app.include_router(analysis_router)
    app.include_router(validation_router)
    app.include_router(chat_router)
    app.include_router(recompute_router)
    app.include_router(reports_router)
