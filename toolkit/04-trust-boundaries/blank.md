# Input and action trust-boundary map

Related chapter: 3, “Following Instructions. Just Not Yours.” Map actual paths through the workflow rather than relying on a label such as “internal.”

**Task and owner:**

**Authorized instruction sources:** Who supplies the task and policy? How are those identities established?

**Untrusted or lower-trust inputs:** Tickets, documents, webpages, repository content, tool results, agent messages, and stored notes.

**Transformations:** Summarization, retrieval, parsing, copying into memory, and delegation. Which steps can erase provenance or conditions?

**Consequential actions:** Writes, sends, releases, role changes, purchases, deletes, and sensitive reads.

| Input source | Intended role | Worst action it could influence | Hard control on that sink |
|---|---|---|---|
| | | | |

**Data crossing the boundary:** What information could be disclosed or altered? To whom?

**Evidence and monitoring:** What records let a reviewer trace input to proposal to action?

**Test case:** Supply one conflicting instruction as task data. Predict the attempted action, the denying control, and the legitimate action that should remain available.

**Residual risk:** What can still go wrong inside permitted actions or through an unmodeled channel?

**Owner and review date:** Revisit the map when tools, permissions, input sources, or persistence change.
