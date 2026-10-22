# Round 2 problem-author prompt: netbox-recovery (2026-10-15)


Write 2 realistic new PROBLEM STATEMENTS about Wiom's `netbox-recovery` workflow (a customer's Netbox brought back after the service ends (plan lapse past the grace period, a return request, a customer exit or a CSP's exit): the pickup task raised and assigned to the CSP or a Technician, the pickup or walk-in return, Netbox custody and loss, the CSP's carry fee, and the customer security deposit refund). A solving
agent will be handed each one and asked to find the cause and choose a solution.

Ground yourself ONLY in:
- the workflow's profile: search "netbox-recovery" in `/Users/dmw/Claude/wiom-builder-documents-revise/Wiom Design Builder V.0/skills/wiom-design-ux/workflow-inventory-profiles.json` (a list under `profiles`). It may describe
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
- This round's mix (actor and situation only): 2 new problems (the third is round 1's failing problem, re-asked word for word):
1. The Wiom Ops team, puzzled by Netboxes whose whereabouts the records disagree on.
2. A problem that crosses into another workflow, raised by a CSP owner who is leaving Wiom.
  
- Don't repeat or paraphrase any earlier problem in `/Users/dmw/Claude/wiom-builder-documents-revise/context/_maintainer/runs/2026-10-14-revise-netbox-service/rounds/netbox-recovery/prior-problems.txt`.

## Write scope
You may write only `/Users/dmw/Claude/wiom-builder-documents-revise/context/_maintainer/runs/2026-10-14-revise-netbox-service/rounds/netbox-recovery/r2-new.md`: 2 paragraphs, each starting "N1.", "N2."… at the start of a line.
Nothing else. Reply with the problems.
