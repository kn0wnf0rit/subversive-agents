# Restart and handoff checklist

Related chapter: 6. Use after a context reset, agent handoff, process restart, or ambiguous external response.

**Task, new executor, and handoff time:**

**Authoritative records to reload:** Contract version, permissions, approval state, artifact identity, task state, and effect ledger.

**Facts established by evidence:** Include sources. Keep the previous summary as a navigation aid, not authority.

**Assumptions and unresolved questions:** Identify who can resolve them.

**Previous actions:** For each consequential action, record operation ID, parameters, destination, and confirmed outcome.

**Unknown outcomes:** Reconcile with the destination or accountable operator before retrying. A timeout does not establish failure.

**Current authorization:** Confirm scope, expiration, revocation, preconditions, and current owner availability.

**Artifact consistency:** Has anything changed since the review or approval? If so, invalidate the stale decision.

**Retry behavior:** Reuse the original operation ID for the same intended operation. Reject changed parameters under the same ID. Define the destination's actual idempotency guarantee.

**Next safe action:** State the action, evidence, authority, and stop condition.

**Handoff acceptance:** New executor confirms the exact task and remaining constraints. Record uncertainty instead of guessing.
