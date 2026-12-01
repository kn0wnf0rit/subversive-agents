# Permissions worksheet

Related chapter: 4, “The Root Cause Was Root Access.” Fill one row per capability or use separate short paragraphs when the scope needs explanation.

**Task and accountable owner:**

**Executor identity:** How is it authenticated, and is it distinct from the human owner?

| Capability | Resource and tenant scope | Allowed verbs | Enforced by | Expiry or budget |
|---|---|---|---|---|
| | | | | |

**Unavailable capabilities:** Name consequential actions this session cannot perform.

**Privilege changes:** Who can grant or expand access? What evidence must accompany the request?

**Dependencies and plugins:** What authority do tools or subprocesses inherit? Who reviews additions and updates?

**Credential exposure:** Where are secrets held? Can task data, logs, code, or subprocesses disclose them?

**Network destinations:** What outbound channels exist, and where are destination restrictions enforced?

**Revocation and stop:** Who can revoke access, and how are active jobs and retries halted?

**Positive check:** A permitted task succeeds with these permissions.

**Negative check:** An out-of-scope action is rejected before its effect, with evidence of unchanged state.

**Operational cost:** Setup, maintenance, and exceptions. Choose the narrowest useful authority that the team can actually operate.

Prompts can describe a boundary. Credentials, service policy, filesystem restrictions, and tool controllers must enforce the boundary where it matters.
