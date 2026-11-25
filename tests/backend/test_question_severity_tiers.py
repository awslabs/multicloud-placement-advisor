"""Tests for the per-question severity-tier grid endpoint.

The Review & Adjust UI fetches the full Small/Medium/Large severity ladder for a
question (parsed from its knowledge file's `## Severity Test` table) so a user can
judge the AI's chosen tier against the whole grid. These tests cover the parser
and the GET /api/v1/config/questions/{id}/severity-tiers route.
"""

from fastapi.testclient import TestClient

from app import main
from app.routes.config import _parse_severity_tiers

client = TestClient(main.app)


_SAMPLE_MD = """
# DPQ_TEST

## Severity Test

| Severity | For this question, this means | The answer resolves this tier when it tells you |
|---|---|---|
| **Large** | A binding regulatory mandate forces a move. | The answer names a regulation. |
| **Medium** | An internal policy favours diversification. | The answer describes a risk policy. |
| **Small** | General best-practice awareness only. | The answer treats it as a future consideration. |

## Organisational Knowledge
Nothing here.
"""


def test_parser_extracts_three_tiers_in_order():
    """The parser returns Large, Medium, Small with both description columns."""
    tiers = _parse_severity_tiers(_SAMPLE_MD)
    assert [t["tier"] for t in tiers] == ["Large", "Medium", "Small"]
    assert tiers[0]["description"] == "A binding regulatory mandate forces a move."
    assert tiers[0]["resolves"] == "The answer names a regulation."
    assert tiers[2]["description"] == "General best-practice awareness only."
    assert tiers[2]["resolves"] == "The answer treats it as a future consideration."


def test_parser_ignores_tables_outside_severity_section():
    """A table under a different heading must not be mistaken for the grid."""
    md = (
        "## Other Section\n"
        "| Severity | x | y |\n|---|---|---|\n| **Large** | wrong | wrong |\n"
        "## Severity Test\n"
        "| Severity | For this question, this means | resolves |\n|---|---|---|\n"
        "| **Small** | right | right |\n"
    )
    tiers = _parse_severity_tiers(md)
    assert tiers == [{"tier": "Small", "description": "right", "resolves": "right"}]


def test_parser_ignores_stronger_weaker_columns():
    """Columns 4-5 (Stronger/Weaker within the tier) never leak into the UI's description or criterion."""
    md = (
        "## Severity Test\n"
        "| Severity | For this question, this means | The answer resolves this tier when it tells you "
        "| Stronger within this tier when the answer states | Weaker within this tier when the answer states |\n"
        "|---|---|---|---|---|\n"
        "| **Large** | A mandate forces a move. | The answer names a regulation. | several apply. | one applies. |\n"
    )
    tiers = _parse_severity_tiers(md)
    assert tiers == [
        {"tier": "Large", "description": "A mandate forces a move.", "resolves": "The answer names a regulation."}
    ]


def test_endpoint_returns_grid_for_real_question():
    """A real question id returns its three-tier grid from the knowledge file.

    Responses under /api/ are wrapped by the envelope middleware in {data, meta};
    the frontend unwraps this transparently via an axios interceptor.
    """
    resp = client.get("/api/v1/config/questions/DPQ_D002/severity-tiers")
    assert resp.status_code == 200
    body = resp.json()["data"]
    assert body["question_id"] == "DPQ_D002"
    tiers = body["tiers"]
    assert [t["tier"] for t in tiers] == ["Large", "Medium", "Small"]
    assert all(t["description"].strip() for t in tiers)


def test_endpoint_rejects_malformed_question_id():
    """An id that is not a valid question pattern is a 400, never a file probe."""
    resp = client.get("/api/v1/config/questions/..%2F..%2Fetc/severity-tiers")
    assert resp.status_code in (400, 404)


def test_endpoint_unknown_question_is_404():
    """A well-formed but non-existent question id returns 404."""
    resp = client.get("/api/v1/config/questions/WCQ999/severity-tiers")
    assert resp.status_code == 404
