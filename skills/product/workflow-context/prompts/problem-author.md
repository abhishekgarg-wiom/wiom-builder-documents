# Problem author (Agent tool, `model: sonnet`, fresh agent per round)

---

Write three realistic PROBLEM STATEMENTS about Wiom's `{{SLUG}}` workflow ({{ONE_LINE_DESCRIPTION}}). A solving
agent will be handed each one and asked to find the cause and choose a solution.

Ground yourself ONLY in:
- the workflow's profile: search "{{SLUG}}" in `{{INVENTORY_PROFILES}}` (a list under `profiles`). It may describe
  specs rather than what is built: use it for topics and actors, not as facts;
- `{{CTX}}/00-global-context/` and `{{CTX}}/01-solution-context/` (personas, principles, terms; skip
  `_archive`).

You must NOT open anything under `{{CTX}}/02-workflow-context/`, and must not read code.

Rules:
- Each is a problem, not a solution: 2–4 sentences, in the voice of the person who would raise it (name the voice
  first, e.g. "Customer:").
- Describe what the person sees, does and fears. **Never state how the system works inside** (which record,
  confirmation or service does what): the solving agent must find the cause.
- Use Wiom's terms from the Operational Terminology file. No abbreviations other than CSP, TAS, IVR and canonical
  terms such as ISP renewal, NAS ID and UPI ID.
- This round's mix: {{MIX}}
  <!-- rotate across rounds: customer; CSP owner or Admin; Technician; Wiom Ops; money; reliability ("X keeps
       happening"); a problem that crosses into another workflow -->
- Don't repeat or paraphrase any earlier problem in `{{PRIOR_PROBLEMS_FILE}}`.

## Write scope
You may write only `{{OUT_FILE}}`: three paragraphs, each starting "P1.", "P2.", "P3." at the start of a line.
Nothing else. Reply with the three problems.
