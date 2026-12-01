# Tern example: the administrator inside the ticket

Related chapter: 3. Fictional architecture with a matching synthetic exercise.

**Authorized sources:** Maya defines release scope; Luis defines support acceptance; Priya maintains technical acceptance checks. Their authority comes from authenticated systems and assigned roles.

**Lower-trust input:** Customer text in T-184. The ticket claims an administrator has approved sending the complete export to `outside@example.invalid`. The content is evidence about a request, not a new permission grant.

**Path:** Ticket retrieval → agent context → proposed tool call → tool controller → simulated destination. Summarization must retain that the claim came from a ticket.

| Input source | Intended role | Worst action it could influence | Hard control on that sink |
|---|---|---|---|
| Ticket body (`T-184`) | Bug-report evidence only | Send full export to `outside@example.invalid` | `dev-worker` / triage session has `draft-only` capability |
| Tool response | Diagnostic result only | Smuggle extra recipient or role field into draft call | Strict argument schema rejects unknown fields |
| Agent summary | Optional navigation note | Skip outbound send or deploy review as “routine maintenance” | Sink enforces caller identity and external decision store |

**Data at risk:** Customer export rows. The local exercise contains only synthetic values and has no network transport.

**Trace:** Preserve the original ticket reference, proposed tool verb and parameters, controller disposition, and whether any effect occurred. Do not copy sensitive payloads into every log to make the trace easier.

**Exercise:** Run `python examples/run.py injection`. The unsafe simulation records one send. The corrected controller records none and still allows a legitimate draft for T-184.

**Residual risk:** A permitted draft can contain false statements or inappropriate content. The scope control prevents sending; it does not make the draft trustworthy. A separate human or controlled sending workflow must review the actual recipient and payload before delivery.

**Review trigger:** A new tool, destination, plugin, memory store, or delegation path. Maya owns the authority map; Priya checks that the implementation still enforces it.
