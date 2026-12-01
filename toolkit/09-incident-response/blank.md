# Agent incident response card

Related chapter: 8, “We've Contained the Incident to Everything.” Adapt this to your existing incident process; establish the stop mechanism before granting consequential authority.

**Incident ID, first observation, and coordinator:**

**Observed facts:** Action, resource, time, evidence, and uncertainty. Separate the agent's explanation from verified effects.

**Stop:** Pause the workflow, revoke relevant capability, stop queues and retries, and verify that new effects have ceased. Preserve evidence needed for investigation.

**Contain:** Restrict affected identities, destinations, tools, and credentials. Identify any delegated workers or scheduled tasks still active.

**Preserve:** Record task and policy versions, artifacts, approvals, tool calls, destination receipts, and relevant logs with appropriate access and retention.

**Assess:** What changed, which data or people were affected, and which outcomes remain unknown? Identify sends, publications, charges, or disclosures that cannot be undone.

**Recover:** Restore verified state where appropriate. Reconcile external effects and involve the responsible human owners for communications or obligations.

**Diagnose:** Identify the failure path and missing or defeated controls. Do not infer intent from a confident explanation alone.

**Replay:** Reproduce the failure in a disposable environment. Test the new control, a legitimate action, and a nearby failure case.

**Resume:** Named owner approves a limited restart after evidence review. Monitor the first run and define fresh stop conditions.

**Follow-up owner and date:** Record unresolved uncertainty and planned improvements.
