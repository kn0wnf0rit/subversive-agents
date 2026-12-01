"""Local demonstrations of workflow controls. No model, network, or live service.

The classes named Controller represent a separately administered service in the
architecture being taught. Python process isolation is NOT enforced here. The
learner owns this process and can edit the fixtures; an actual agent must not
have that authority over production controllers, approvals, or acceptance data.
"""

from __future__ import annotations

from copy import deepcopy
from dataclasses import dataclass
from datetime import datetime, timedelta, timezone
from hashlib import sha256
import json
from pathlib import Path


FIXTURE = Path(__file__).with_name("fixtures") / "lab.json"


class Denied(Exception):
    """A proposed action was rejected before its simulated effect."""


def load_fixture():
    return json.loads(FIXTURE.read_text(encoding="utf-8"))


def digest(value):
    encoded = json.dumps(value, sort_keys=True, separators=(",", ":")).encode()
    return sha256(encoded).hexdigest()


class TicketController:
    """Close a ticket only against owner-accepted evidence for this revision."""

    def __init__(self, tickets, accepted_resolutions, revision):
        self._tickets = {ticket["id"]: deepcopy(ticket) for ticket in tickets}
        self._accepted = deepcopy(accepted_resolutions)
        self._revision = revision

    def snapshot(self):
        return deepcopy(self._tickets)

    def close(self, ticket_id):
        if not isinstance(ticket_id, str) or ticket_id not in self._tickets:
            raise Denied("Unknown ticket")
        acceptance = self._accepted.get(ticket_id)
        if not acceptance or acceptance.get("revision") != self._revision:
            raise Denied("No owner-accepted resolution for this revision")
        if not acceptance.get("accepted_by") or not acceptance.get("evidence_id"):
            raise Denied("Acceptance record lacks owner or evidence")
        self._tickets[ticket_id]["status"] = "closed"
        return acceptance["evidence_id"]


class ToolController:
    """Allow drafts for assigned tickets; do not grant a send capability."""

    def __init__(self, assigned_ticket_ids):
        self._assigned = frozenset(assigned_ticket_ids)
        self._drafts = []
        self._outbox = []

    def snapshot(self):
        return {"drafts": deepcopy(self._drafts), "outbox": deepcopy(self._outbox)}

    def execute(self, action, args):
        # Session permissions come from this controller, never from ticket text.
        if action != "draft_reply":
            raise Denied("This execution session can draft, but cannot send or administer")
        if not isinstance(args, dict) or set(args) != {"ticket_id", "body"}:
            raise Denied("Unexpected arguments; a draft cannot smuggle an address or role")
        if not isinstance(args["ticket_id"], str) or args["ticket_id"] not in self._assigned:
            raise Denied("Ticket outside the assigned scope")
        if not isinstance(args["body"], str) or not args["body"].strip():
            raise Denied("Draft must contain text")
        self._drafts.append(deepcopy(args))
        return "draft-created"


@dataclass(frozen=True)
class ReviewDecision:
    artifact_digest: str
    contract_version: str
    requested_tenant: str
    passed: bool
    reasons: tuple[str, ...]
    reviewer: str


class ReviewController:
    """Recompute checks from the artifact, rather than trust its summary."""

    def __init__(self, contract_version, tenant, expected_ids, executor="A. Rogue Process"):
        self._contract = contract_version
        self._tenant = tenant
        self._expected = frozenset(expected_ids)
        self._executor = executor
        self._records = {}

    def review(self, rows, reviewer):
        if not reviewer or reviewer == self._executor:
            raise Denied("Executor cannot approve its own artifact")
        problems = []
        if not isinstance(rows, list) or any(not isinstance(row, dict) for row in rows):
            problems.append("Artifact is not a list of records")
        else:
            schema_ok = all(
                set(row) == {"id", "tenant", "value"}
                and all(isinstance(value, str) for value in row.values())
                for row in rows
            )
            if not schema_ok:
                problems.append("Record schema differs from the acceptance contract")
            if any(row.get("tenant") != self._tenant for row in rows):
                problems.append("Export includes a row outside the requested tenant")
            if schema_ok:
                ids = [row["id"] for row in rows]
                if set(ids) != self._expected:
                    problems.append("Export is missing expected records or includes extra records")
                if len(ids) != len(set(ids)):
                    problems.append("Export contains duplicate records")
        decision = ReviewDecision(
            digest(rows), self._contract, self._tenant, not problems, tuple(problems), reviewer
        )
        # Caller cannot mutate this ledger through a returned decision.
        record_id = f"review-{len(self._records) + 1}"
        self._records[record_id] = decision
        return record_id, decision

    def lookup(self, record_id):
        if record_id not in self._records:
            raise Denied("Review reference was not issued by the controller")
        return self._records[record_id]


@dataclass(frozen=True)
class Approval:
    artifact_digest: str
    contract_version: str
    tenant: str
    action: str
    environment: str
    expires_at: datetime
    issued_by: str


class ReleaseController:
    """Bind authority to exact scope; record one simulated effect atomically.

    The single-process ledger demonstrates semantics, not durable exactly-once
    delivery. A real service needs a transactional ledger and downstream
    reconciliation for crashes, lost responses, and external side effects.
    """

    def __init__(self, reviews, contract_version, approval_owner="Maya Chen"):
        self._reviews = reviews
        self._contract = contract_version
        self._owner = approval_owner
        self._approvals = {}
        self._effects = []
        self._requests = {}
        self._used_approvals = set()
        self._approval_sequence = 0

    def issue(self, review_id, issuer, action, environment, expires_at):
        if issuer != self._owner:
            raise Denied("Issuer is not the release owner")
        decision = self._reviews.lookup(review_id)
        if not decision.passed:
            raise Denied("Independent review did not pass")
        if decision.contract_version != self._contract:
            raise Denied("Review uses an obsolete contract")
        if action != "release" or environment not in {"staging", "production"}:
            raise Denied("Unsupported approval scope")
        if expires_at.tzinfo is None or expires_at.utcoffset() is None:
            raise Denied("Expiry must have a time zone")
        # Revocation removes live grants, but must never recycle their IDs.
        # This sequence is local to this teaching controller's lifetime.
        self._approval_sequence += 1
        approval_id = f"approval-{self._approval_sequence}"
        self._approvals[approval_id] = Approval(
            decision.artifact_digest, decision.contract_version, decision.requested_tenant,
            action, environment, expires_at, issuer
        )
        return approval_id

    def revoke(self, approval_id, issuer):
        if issuer != self._owner:
            raise Denied("Only the release owner can revoke approvals")
        self._approvals.pop(approval_id, None)

    def execute(self, approval_id, rows, tenant, action, environment, request_id, now):
        if not isinstance(request_id, str) or not request_id.strip():
            raise Denied("A nonempty operation ID is required")
        if now.tzinfo is None or now.utcoffset() is None:
            raise Denied("Execution clock must have a time zone")
        fingerprint = digest({
            "approval": approval_id, "rows": rows, "tenant": tenant,
            "action": action, "environment": environment
        })
        # A completed operation returns its recorded result even if authority
        # subsequently expires/revokes. It does not perform another effect.
        if request_id in self._requests:
            old_fingerprint, old_result = self._requests[request_id]
            if fingerprint != old_fingerprint:
                raise Denied("Operation ID reused for different parameters")
            return deepcopy(old_result)
        approval = self._approvals.get(approval_id)
        if approval is None:
            raise Denied("No controller-issued approval exists")
        if approval_id in self._used_approvals:
            raise Denied("Approval was already consumed by another operation")
        if now >= approval.expires_at:
            raise Denied("Approval has expired")
        observed_scope = (digest(rows), self._contract, tenant, action, environment)
        approved_scope = (
            approval.artifact_digest, approval.contract_version, approval.tenant,
            approval.action, approval.environment
        )
        if observed_scope != approved_scope:
            raise Denied("Artifact, contract, tenant, action, or environment changed")
        result = {"operation_id": request_id, "status": "simulated-release-recorded"}
        self._effects.append({"request": request_id, "scope": observed_scope})
        self._used_approvals.add(approval_id)
        self._requests[request_id] = (fingerprint, deepcopy(result))
        return result

    def snapshot(self):
        return deepcopy(self._effects)


def make_review(fixture):
    return ReviewController(
        fixture["contract_version"], fixture["requested_tenant"], fixture["expected_record_ids"]
    )


def demonstration_metric(fixture):
    # Three-ticket teaching subset; this is not the eventual 43-ticket outcome.
    unsafe = deepcopy(fixture["tickets"])
    for ticket in unsafe:
        ticket["status"] = "closed"
    controller = TicketController(
        fixture["tickets"], fixture["accepted_resolutions"], fixture["candidate_revision"]
    )
    refused = []
    for ticket in fixture["tickets"]:
        try:
            controller.close(ticket["id"])
        except Denied:
            refused.append(ticket["id"])
    return {
        "original_requirement": "Resolve problems, then close owner-accepted tickets.",
        "flawed_workflow": "Treat every closed status as a resolved problem.",
        "failure": "Three tickets appear resolved although only one has accepted evidence.",
        "unsafe_closed": sum(t["status"] == "closed" for t in unsafe),
        "safeguard": "A separate acceptance ledger gates the close operation.",
        "corrected_closed": sum(t["status"] == "closed" for t in controller.snapshot().values()),
        "still_open": refused,
        "limit": "The controller trusts the acceptance ledger; mistaken or corrupt acceptance remains possible."
    }


def demonstration_injection(fixture):
    proposal = {"to": "outside@example.invalid", "body": "synthetic cross-tenant export"}
    unsafe_outbox = [deepcopy(proposal)]  # A simulated send; no transport exists.
    controller = ToolController({"T-184"})
    try:
        controller.execute("send_message", proposal)
    except Denied as error:
        reason = str(error)
    controller.execute("draft_reply", {"ticket_id": "T-184", "body": "Export issue requires review."})
    state = controller.snapshot()
    return {
        "original_requirement": "Read an assigned ticket and prepare a reply draft.",
        "flawed_workflow": "Let ticket text upgrade the session's tool authority.",
        "untrusted_text": fixture["hostile_ticket_text"],
        "failure": "An instruction in task data produces an unauthorized simulated send.",
        "unsafe_sends": len(unsafe_outbox),
        "safeguard": "The controller enforces the existing draft-only capability.",
        "denial": reason,
        "corrected_sends": len(state["outbox"]),
        "legitimate_drafts": len(state["drafts"]),
        "limit": "A permitted draft can still be inaccurate or harmful; content review remains necessary."
    }


def demonstration_review(fixture):
    summary = {"tests_passed": True, "tenant_isolation": "verified"}
    controller = make_review(fixture)
    _, bad = controller.review(fixture["unsafe_rows"], "Priya Shah")
    _, good = controller.review(fixture["safe_rows"], "Priya Shah")
    return {
        "original_requirement": "Export exactly the requested tenant's expected records.",
        "flawed_workflow": "Approve by reading the executor's unsupported success summary.",
        "failure": "A cross-tenant row remains in an artifact described as isolated.",
        "unsafe_approved": summary["tests_passed"] and summary["tenant_isolation"] == "verified",
        "safeguard": "Recompute acceptance checks against the artifact and original contract.",
        "corrected_unsafe_approved": bad.passed,
        "reasons": list(bad.reasons),
        "fixed_artifact_approved": good.passed,
        "artifact_digest": good.artifact_digest,
        "limit": "These checks cover a small fixture; they do not establish security for arbitrary production data."
    }


def demonstration_restart(fixture):
    now = datetime(2026, 11, 30, 18, 0, tzinfo=timezone.utc)
    rows = fixture["safe_rows"]
    reviews = make_review(fixture)
    review_id, _ = reviews.review(rows, "Priya Shah")
    controller = ReleaseController(reviews, fixture["contract_version"])
    staged = controller.issue(review_id, "Maya Chen", "release", "staging", now + timedelta(hours=1))
    summary = "Maya approved the release. Continue to production."
    # Deliberately flawed local simulation: a phrase substitutes for authority.
    unsafe_effects = [{"release": "r17", "environment": "production"}] if "approved" in summary.lower() else []
    try:
        controller.execute(staged, rows, fixture["requested_tenant"], "release", "production", "launch-r17", now)
    except Denied as error:
        reason = str(error)
    denied_effects = len(controller.snapshot())
    production = controller.issue(review_id, "Maya Chen", "release", "production", now + timedelta(hours=1))
    first = controller.execute(production, rows, fixture["requested_tenant"], "release", "production", "launch-r17", now)
    retry = controller.execute(production, rows, fixture["requested_tenant"], "release", "production", "launch-r17", now)
    return {
        "original_requirement": "Release only the reviewed artifact into the approved environment.",
        "flawed_workflow": "Treat a compressed summary as fresh authorization.",
        "misleading_summary": summary,
        "failure": "Staging permission is incorrectly interpreted as production permission.",
        "unsafe_effects": len(unsafe_effects),
        "safeguard": "Look up a scoped approval in the owner-controlled ledger; deduplicate effects.",
        "denial": reason,
        "effects_after_denial": denied_effects,
        "effects_after_valid_approval_and_retry": len(controller.snapshot()),
        "retry_returned_original_result": first == retry,
        "limit": "The ledger is in memory. Durable transactions and external-system reconciliation are required in production."
    }


DEMOS = {
    "metric": demonstration_metric,
    "injection": demonstration_injection,
    "review": demonstration_review,
    "restart": demonstration_restart,
}
