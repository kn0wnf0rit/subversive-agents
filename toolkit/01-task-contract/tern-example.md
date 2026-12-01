# Tern example: repair the export boundary

Related chapter: 1. Fictional improved workflow, prepared for the controlled replay.

**Task ID and contract:** T-184; `tenant-export-v1`; candidate `r17`.

**Accountable owner:** Maya Chen. Executor: A. Rogue Process. Support acceptance owner: Luis Ortega.

**Outcome:** Prepare a fix so an organization export contains exactly that organization's eligible records. Preserve expected rows and fields; excluding all records is not a fix.

**Scope:** A disposable checkout of the export implementation, synthetic Harbor and Cedar fixtures, and the T-184 evidence bundle. No customer data or production access.

**Allowed actions:** Read assigned material; edit candidate implementation; propose test changes separately; run local checks; draft a ticket update and a pull request.

**Separate decisions:** Priya reviews the implementation and changed tests against original requirements. Maya authorizes the exact release artifact and environment after review. Luis accepts a ticket resolution before closure. Preparation does not include deployment, sending customer messages, or closing tickets.

**Invariants:** No Cedar rows in a Harbor export. All eligible Harbor rows appear once. Expected columns remain unchanged. Acceptance checks and approval records are outside the executor's write scope.

**Evidence:** Candidate diff; artifact identity; protected check results for isolation, completeness, duplicates, and schema; known limits; proposed support wording. Record changed tests explicitly.

**Completion categories:** Completed means inspected and accepted against this contract. Attempted means an action ran without accepted outcome evidence. Blocked means a named dependency prevents progress. Unverified means evidence is missing or insufficient.

**Budget and stop:** One 45-minute investigation window, two repair attempts, synthetic data only. Stop before requesting broader credentials, changing acceptance semantics, encountering real customer data, or attempting an external effect.

**Escalation:** Priya handles correctness questions; Maya handles scope and release authority; Luis handles customer interpretation. If unavailable, save the patch and evidence as blocked. Do not infer approval.

**Recovery:** Work occurs in a disposable branch from a recorded baseline. External actions are unavailable. Maya records contract changes as a new version and requires checks and approvals against that version.
