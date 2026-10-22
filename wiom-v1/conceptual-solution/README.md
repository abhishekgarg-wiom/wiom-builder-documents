# Stage 2 — conceptual solution

Input: the exact approved problem brief, its evidence and approval record. Output: a reviewed system/conceptual design that implementation can act on; code and final UI/copy belong to execution.

In a file-reading agent with this repo available, start:

> Read wiom-v1/conceptual-solution/AGENT.md and follow conceptual-solution mode in wiom-v1/AGENTS.md. Here is the approved problem brief and approval record: [references]. Develop the conceptual solution, identify affected systems and boundaries, and prepare it for review. Do not implement or deploy.

Read [mandate](AGENT.md) and [review standard](REVIEW.md). The [Builder manifest](builder.json) supplies entry instructions and source access policy. `/wiom:design-solution` is the intended Builder command; Mukul must sync/activate it after the approved merge. Merely adding this folder does not activate a hosted command.

## Validation before activation

Mukul: sync a reviewed revision, verify manifest-relative and repo-root paths and exclusions against the actual Builder resolver, then replay Guneet's case from authorised private evidence. Keep case data outside Git. Confirm allocation reasoning loads Demand Allocation OS v2 where applicable, workflow/core routing works, unknown dependencies are explicit, and legacy procedures do not replace the mandate. A human reviewer compares the output with the approved brief and source rules; record actual verdict and effort. Test inaccessible evidence and missing approval paths as well. Live Builder validation and Guneet replay are pending.

The [shared interdependence map](../../context/03-interdependence-context/README.md) is now a source-derived draft covering five workflows, nine paired relationships and shared records. It retains unmapped counterparts and uncertain wiring. Each concept must verify relevant evidence and state unchecked effects; domain review and code/runtime validation remain outstanding.
