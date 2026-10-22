# Round 3 problem-author prompt: service-task-to-resolution (2026-10-15)


Write 3 realistic new PROBLEM STATEMENTS about Wiom's `service-task-to-resolution` workflow (a customer's internet problem raised through the customer app chat, an IVR call or the Wiom CX team, turned into a service task for the CSP, worked by the CSP or a Technician (including escalation, platform takeover and a Netbox swap), and resolved). A solving
agent will be handed each one and asked to find the cause and choose a solution.

Ground yourself ONLY in:
- the workflow's profile: search "service-task-to-resolution" in `/Users/dmw/Claude/wiom-builder-documents-revise/Wiom Design Builder V.0/skills/wiom-design-ux/workflow-inventory-profiles.json` (a list under `profiles`). It may describe
  specs rather than what is built: use it for topics and actors, not as facts;
- `/Users/dmw/Claude/wiom-builder-documents-revise/context/00-global-context/` and `/Users/dmw/Claude/wiom-builder-documents-revise/context/01-solution-context/` (personas, principles, terms; skip
  `_archive`).

You must NOT open anything under `/Users/dmw/Claude/wiom-builder-documents-revise/context/04-workflow-context/`, and must not read code.

Rules:
- Each is a problem, not a solution: 2–4 sentences, in the voice of the person who would raise it (name the voice
  first, e.g. "Customer:").
- Describe what the person sees, does and fears: **one worry per problem**. **Never state how the system works
  inside** (which record, confirmation or service does what): the solving agent must find the cause.
- Name a tool or screen only if it appears in the global files or the profile. Don't invent a promise or a
  feature the person was given.
- Use Wiom's terms from the Operational Terminology file. Abbreviations only as `/Users/dmw/Claude/wiom-builder-documents-revise/skills/product/workflow-context/WRITING-RULES.md`
  ("Abbreviations") allows.
- This round's mix (actor and situation only): 3 new problems (round 2 had no failing problem):
1. A CSP Admin who sees problems keep happening across many connections in one area.
2. A CSP owner who feels service work is costing them money they cannot account for.
3. A problem that crosses into another workflow, raised by a customer whose trouble began right after a recharge.
  
- Don't repeat or paraphrase any earlier problem in `/Users/dmw/Claude/wiom-builder-documents-revise/context/_maintainer/runs/2026-10-14-revise-netbox-service/rounds/service-task-to-resolution/prior-problems.txt`.

## Write scope
You may write only `/Users/dmw/Claude/wiom-builder-documents-revise/context/_maintainer/runs/2026-10-14-revise-netbox-service/rounds/service-task-to-resolution/r3-new.md`: 3 paragraphs, each starting "N1.", "N2."… at the start of a line.
Nothing else. Reply with the problems.
