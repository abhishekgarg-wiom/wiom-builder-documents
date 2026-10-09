# Problem author (Agent tool, `model: sonnet`, fresh agent per round)

---

Write {{COUNT}} realistic new PROBLEM STATEMENTS about Wiom's `{{SLUG}}` workflow ({{ONE_LINE_DESCRIPTION}}). A solving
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
- Describe what the person sees, does and fears: **one worry per problem**. **Never state how the system works
  inside** (which record, confirmation or service does what): the solving agent must find the cause.
- Name a tool or screen only if it appears in the global files or the profile. Don't invent a promise or a
  feature the person was given.
- Use Wiom's terms from the Operational Terminology file. No abbreviations beyond those `{{SKILL}}/WRITING-RULES.md`
  ("No abbreviations") keeps.
- This round's mix (actor and situation only): {{MIX}}
  <!-- RUBRIC.md, "Problem mix". Regression problems are copied in by the orchestrator, not written here. -->
- Don't repeat or paraphrase any earlier problem in `{{PRIOR_PROBLEMS_FILE}}`.

## Write scope
You may write only `{{OUT_FILE}}`: {{COUNT}} paragraphs, each starting "N1.", "N2."… at the start of a line.
Nothing else. Reply with the problems.
