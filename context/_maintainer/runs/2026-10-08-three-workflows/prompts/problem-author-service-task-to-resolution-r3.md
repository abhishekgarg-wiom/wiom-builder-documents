# problem-author prompt: service-task-to-resolution, round 3


Write three realistic PROBLEM STATEMENTS about Wiom's `service-task-to-resolution` workflow (a customer's internet problem raised through the customer app, chat, an IVR call or the Wiom CX team, turned into a service task for the CSP, worked by the CSP or a Technician (including escalation, platform takeover and a Netbox swap), and resolved). A solving
agent will be handed each one and asked to find the cause and choose a solution.

Ground yourself ONLY in:
- the workflow's profile: search "restore-flow (and restore-escalation-ladder, netbox-swap)" in `/Users/dmw/Claude/wiom-builder-documents/Wiom Design Builder V.0/skills/wiom-design-ux/workflow-inventory-profiles.json` (a list under `profiles`). It may describe
  specs rather than what is built: use it for topics and actors, not as facts;
- `/Users/dmw/Claude/wiom-builder-documents/context/00-global-context/` and `/Users/dmw/Claude/wiom-builder-documents/context/01-solution-context/` (personas, principles, terms; skip
  `_archive`).

You must NOT open anything under `/Users/dmw/Claude/wiom-builder-documents/context/02-workflow-context/`, and must not read code.

Rules:
- Each is a problem, not a solution: 2–4 sentences, in the voice of the person who would raise it (name the voice
  first, e.g. "Customer:").
- Describe what the person sees, does and fears. **Never state how the system works inside** (which record,
  confirmation or service does what): the solving agent must find the cause.
- Use Wiom's terms from the Operational Terminology file. No abbreviations other than CSP, TAS, IVR and canonical
  terms such as ISP renewal, NAS ID and UPI ID.
- This round's mix: one customer who raised the problem by phone or chat and heard nothing back (the intake, a promised call, or the CSP never coming); one CSP owner or Admin about what their app tells them during a service task (a message, a status or a promised credit that turned out wrong); one problem that crosses into another workflow (a recharge, an install defect, or a Netbox pickup after a swap)
  
- Don't repeat or paraphrase any earlier problem in `/Users/dmw/Claude/wiom-builder-documents/context/_maintainer/runs/2026-10-08-three-workflows/prior-problems-service-task-to-resolution.txt`.

## Write scope
You may write only `/Users/dmw/Claude/wiom-builder-documents/context/_maintainer/runs/2026-10-08-three-workflows/rounds/service-task-to-resolution/r3-problems.md`: three paragraphs, each starting "P1.", "P2.", "P3." at the start of a line.
Nothing else. Reply with the three problems.


## Run notes
Read only what your role allows; edit nothing but your output file; never run a git command that changes anything. Reply briefly (under 250 words); the detail goes in the output file.
