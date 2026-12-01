# Tern example: one useful release decision

Related chapter: 7. Fictional card showing the information needed before an actual release can be approved. Its status is **awaiting decision**.

**Requested decision:** Authorize production release of the reviewed r17 export fix.

**Approver:** Maya Chen. Luis confirms support readiness; Priya supplies technical evidence. Owen can decide to postpone the launch but cannot substitute optimism for the missing technical checks.

**Exact scope:** The artifact in the reviewed `r17` manifest (`artifact_sha256` bound in `DEPLOY-r17`), under `tenant-export-v1`, through the production release service. No permission to change acceptance tests, send customer messages (Luis reviews outbound replies such as `harbor-contact@example.invalid` on a separate message-hash-bound card), export customer data elsewhere, or modify unrelated services.

**Why now:** The launch is waiting on a fix for T-184's tenant-isolation problem.

**Required evidence:** Original contract; actual diff; review of any changed tests; protected checks for isolation, completeness, duplicate handling, and schema; artifact identity; deployment health checks. Missing evidence keeps this card pending.

**Consequences:** Customers could receive an incorrect export if the fix is wrong. A rollback can restore code; it cannot retrieve data already downloaded by an unintended recipient.

**Recovery:** Maya can stop the rollout and restore the previous verified artifact. Priya checks affected jobs and download links. Luis prepares accurate customer communication if an exposure is confirmed.

**Alternatives:** Delay the launch; disable the export feature while investigating; approve a narrower staging exercise. These choices have different customer and delivery costs.

**No response:** Keep the artifact prepared and the launch blocked. Continue permitted local work. Do not issue repeated identical prompts or infer consent from the deadline.

**Record after a decision:** Maya's authenticated approval must specify the exact artifact and environment, expiration, and any preconditions. The release controller checks that record immediately before the effect.
