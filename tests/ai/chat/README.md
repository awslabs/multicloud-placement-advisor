# Chat Surface Eval — PARKED (not yet built)

Behavioural eval for the **explanation chatbot** (`app/backend/app/services/chat_service.py`).

**Scope (when built):** correctness and appropriateness of the explanation assistant —
staying grounded in the analysis data it is given, honouring the hard decision rules
(readiness ≠ migration recommendation), the redirection protocol for off-topic requests,
and the sentence-level sanitiser that strips decision claims and ungrounded numbers.

This is a distinct surface from `questioning/` — its oracle is the analysis context the
chat is grounded in plus the refusal/redirection rules, not the knowledge-file severity
tables. It is intentionally deferred until the questioning eval is proven end-to-end.

Do not add scenarios here until the design pass for this surface is done.
