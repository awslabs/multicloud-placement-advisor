"""Response envelope middleware, added to the app in main.py.

Wraps every successful (2xx) JSON response under ``/api/`` (including ``/api/v1/health``) in a standard envelope::

    {"data": <original>, "meta": {"requestId": "<uuid>", "timestamp": "<ISO-8601>"}}

Other paths (such as the root ``/``), non-JSON responses and error responses are passed through unchanged.
Error responses carry their own ``{error, meta}`` body from the handlers in main.py.
"""

import json
import uuid
from datetime import UTC, datetime

from starlette.middleware.base import BaseHTTPMiddleware
from starlette.requests import Request
from starlette.responses import Response


def _build_meta() -> dict:
    """Return the ``meta`` block: a new request id and the current UTC time."""
    return {
        "requestId": str(uuid.uuid4()),
        "timestamp": datetime.now(UTC).isoformat(),
    }


class ResponseEnvelopeMiddleware(BaseHTTPMiddleware):
    """Wrap successful JSON responses for ``/api/*`` routes in ``{data, meta}``."""

    async def dispatch(self, request: Request, call_next):
        """Run the request and wrap the response when it is a successful JSON response under ``/api/``."""
        response: Response = await call_next(request)

        if not request.url.path.startswith("/api/"):
            return response

        content_type = response.headers.get("content-type", "")
        if "application/json" not in content_type:
            return response

        status = response.status_code
        if status < 200 or status >= 300:
            return response

        body_chunks: list[bytes] = []
        async for chunk in response.body_iterator:
            if isinstance(chunk, str):
                body_chunks.append(chunk.encode("utf-8"))
            else:
                body_chunks.append(chunk)
        raw_body = b"".join(body_chunks)

        try:
            original = json.loads(raw_body)
        except (json.JSONDecodeError, UnicodeDecodeError):
            # The body iterator is consumed, so the unparsed body is sent from the bytes already read.
            return Response(
                content=raw_body,
                status_code=status,
                headers=dict(response.headers),
                media_type=content_type,
            )

        envelope = {"data": original, "meta": _build_meta()}

        new_body = json.dumps(envelope).encode("utf-8")

        # Keep the original headers, with the content-length of the new body.
        headers = dict(response.headers)
        headers["content-length"] = str(len(new_body))

        return Response(
            content=new_body,
            status_code=status,
            headers=headers,
            media_type="application/json",
        )
