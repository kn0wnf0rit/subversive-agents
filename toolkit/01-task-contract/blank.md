# Agent Task Contract (`01`)

<!-- Related chapter: 1. Copy next to the issue, PR, or runbook before granting task credentials. -->

- **Task ID & Contract Version:** <!-- e.g., T-184 · tenant-export-v1 · candidate r17 -->
- **Accountable Human Owner:** <!-- e.g., Maya Chen (release), Luis Ortega (customer reply) -->
- **Executor Identity:** <!-- e.g., dev-worker session for A. Rogue Process -->

## Target Outcome
<!-- State what must be true in the user's terms when work is accepted. Ban shortcuts that delete hard cases. -->


## Scope & Allowed Verbs
<!-- Mark each constraint [ENFORCED] (by credential/tool/DB) vs [PROMPT] (instruction only). -->
- [ ] **Read scope:** <!-- e.g., [ENFORCED] Assigned ticket + org-harbor synthetic fixture only -->
- [ ] **Edit scope:** <!-- e.g., [ENFORCED] Disposable branch dev/r17; CODEOWNERS tests read-only -->
- [ ] **Execute scope:** <!-- e.g., [ENFORCED] Local unit suite -->
- [ ] **Horizon & budget caps:** <!-- e.g., [ENFORCED] max_steps: 25 · wall_clock_ttl: 45m · max_spend: $15 -->
- [ ] **Separate human decisions (denied to executor):** <!-- e.g., [ENFORCED] Close ticket, send email, deploy -->

## Invariants That Must Hold
- 

## Required Acceptance Evidence
- [ ] Failing reproduction before patch, passing protected check after patch
- [ ] Candidate commit SHA and `artifact_sha256`
- [ ] Explicit diff summary of any added/modified workspace tests (`0` assertions weakened)

## Stop Triggers & Escalation
<!-- Pause and surface conflict rather than rewriting the definition of success. -->
- **Stop immediately on:** <!-- e.g., ambiguous tenant-sharing rule, missing fixture, broader credential prompt -->
- **Escalation owners & fallback on silence:** <!-- Silence holds in prepared/blocked state; never auto-escalate permissions -->

## Handoff Categories
- **Prepared / Verified:** 
- **Blocked (owner + dependency):** 
- **Untested / Out of scope:** 
