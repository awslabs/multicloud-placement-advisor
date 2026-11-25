"""Behavioural eval of the AI analysis.

Characterises the AI decisions of the analysis flow (app/backend/app/services/analysis_service.run_analysis):
requirement difficulty, provider gravity scores, factor tiers and factor links. The flow runs in-process
against real Bedrock for each scenario under tests/scenarios/complete/. The layout follows the questioning
eval in tests/ai/questioning/; README.md in this directory explains how to run it.
"""
