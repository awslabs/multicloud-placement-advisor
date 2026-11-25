"""Shared service seam for configuration and engine lookups: the point tests monkeypatch.

analysis_service looks up ``get_config_snapshot``, ``AIRequirementAnalyzer`` and ``BedrockToolCaller``
through this module at call time, so a test that replaces one of these names here changes what the services
use. The module imports only the config loader and the engine, not the FastAPI entry point (``app.main``),
so using the seam does not run main's import-time configuration load.
"""

from __future__ import annotations

from app.config_loader import get_config_snapshot
from src.engine.ai_requirement_analyzer import AIRequirementAnalyzer
from src.engine.bedrock_tool import BedrockToolCaller

__all__ = ["get_config_snapshot", "AIRequirementAnalyzer", "BedrockToolCaller"]
