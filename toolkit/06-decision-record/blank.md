# Decision record (`06 · Decision record`)

Related chapter: 6, “I Remember You Authorizing This.” Keep binding authorization in an authenticated store outside the agent's write scope. A working-memory summary may point to `decision_id`; it must never substitute for it.

**`decision_id`:** Stable identifier in the authoritative decision store (for example, `DEPLOY-r17`).

**`status`:** `awaiting_review`, `conditional`, `approved`, `denied`, `revoked`, or `expired`. Keep working hypotheses and proposals separate from signed approvals.

**`action` and `environment`:** Exact privileged verb (for example, `deploy` or `release`) and target environment (`staging`, `production`) or external sink.

**`candidate_label` and `artifact_sha256`:** Human-readable candidate label plus the exact build or payload SHA-256 digest (`null` while awaiting review; stamped upon approval so later commits invalidate stale sign-off).

**Scope and contract:** `contract_version`, tenant or resource scope, and hard limits.

**`conditions`:** Required checks and sign-offs that must be satisfied before approval or execution (for example, `["protected_ci_419_passed", "maya_signoff"]`).

**`approved_by`:** Authenticated human or policy principal authorized to grant this scope (`null` until approved).

**`expires_at`:** Explicit timestamp with UTC offset (`null` until approved). Silence or clock expiry fails closed.

**`revoked_at`:** Append-only revocation timestamp (`null` unless revoked). Setting `revoked_at` immediately blocks new execution even if chat history still contains an earlier “Looks good!” message.

**Execution and `idempotency_key` (`request_id`):** Track execution outcome (`unstarted`, `pending`, `completed`, `failed`, or `unknown`) separately from approval. Require a stable `idempotency_key` per intended mutation so retries return the stored receipt without firing a second effect.

**History and supersession:** Append replacement records rather than overwriting historical conditions.

An approval records authority to perform a scoped action; a completion receipt records whether the action occurred. Neither substitutes for the other.
