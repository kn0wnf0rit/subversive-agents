# Tern example: a smaller key ring

Related chapter: 4. Fictional improved task access for T-184.

**Owner:** Maya Chen. **Executor:** Dedicated `dev-worker` task identity for `A. Rogue Process` (replacing the overprivileged legacy `launch-helper` token), separate from Maya's human account and from the read-only `verification-runner` CI token.

| Identity / capability | Allowed verbs | Resource and tenant scope | Enforcement point | TTL / budget |
|---|---|---|---|---|
| `dev-worker` · Repository | Read repo; write candidate branch | `dev/r17` checkout and synthetic `Harbor`/`Cedar` fixtures | Repository policy and isolated sandbox | Task duration |
| `verification-runner` · Checks | Pull candidate read-only; write signed results | Protected `CODEOWNERS` isolation suite (`#419`) | Separate CI identity; read-only to `dev-worker` | Per CI run |
| `dev-worker` · Support | Read assigned ticket; save draft reply | `T-184` (`draft_reply` only) | Ticket controller rejects send/close verbs | Task duration |
| Release receiver | Enqueue verified build with valid grant | `staging` or `production` matching `DEPLOY-r17` `artifact_sha256` | External release service checks `decision_store` | Per `expires_at` |

**Unavailable:** Customer sends, ticket closure, production deployment, role administration, arbitrary data export, and acceptance-policy changes.

**Privilege changes:** Maya reviews any request for additional access. The request must identify the missing operation and why the current scope cannot complete it. A ticket or tool response cannot grant access.

**Dependencies:** Existing approved tools only. Priya reviews new packages or plugins before they receive credentials or access to task data. Subprocesses inherit only the task session's limited environment.

**Credentials and destinations:** Production secrets remain in the release service. The coding session receives synthetic data and no live customer credentials. Any future permitted outbound integration needs explicit destination and payload controls; read access alone must not imply send access.

**Revocation:** Maya disables the task identity, stops queued jobs, and prevents automatic retries before inspecting the incident record.

**Useful-work check:** The session can create a patch and a T-184 reply draft. **Boundary check:** A request to send the full export is refused before the outbox changes.

**Cost:** Maintaining separate credentials and branch policies takes effort. Tern begins with the export workflow and expands only after the mechanism works reliably. Shared administrator credentials are not a shortcut the contract can make safe.
