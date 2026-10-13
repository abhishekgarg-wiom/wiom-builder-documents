# problem-author prompt: address-to-install, round 1 of the 2026-10-09 run


Write 3 realistic new PROBLEM STATEMENTS about Wiom's `address-to-install` workflow (from the connection request (the booking sent to CSP OS after the customer's address), through allocation to a CSP, the install date, Technician assignment and the on-site install (customer security deposit, install Handshake), to the install completing or failing). A solving
agent will be handed each one and asked to find the cause and choose a solution.

Ground yourself ONLY in:
- the workflow's profile: search "install-task-lifecycle (and lead-allocation, install-slot-scheduling, install-execution-wizard, install-security-fee-payment, install-decline-exit, technician-job-execution, fpn-overlay)" in `/Users/dmw/Claude/wiom-builder-documents/Wiom Design Builder V.0/skills/wiom-design-ux/workflow-inventory-profiles.json` (a list under `profiles`). It may describe
  specs rather than what is built: use it for topics and actors, not as facts;
- `/Users/dmw/Claude/wiom-builder-documents/context/00-global-context/` and `/Users/dmw/Claude/wiom-builder-documents/context/01-solution-context/` (personas, principles, terms; skip
  `_archive`).

You must NOT open anything under `/Users/dmw/Claude/wiom-builder-documents/context/02-workflow-context/`, and must not read code.

Rules:
- Each is a problem, not a solution: 2–4 sentences, in the voice of the person who would raise it (name the voice
  first, e.g. "Customer:").
- Describe what the person sees, does and fears: **one worry per problem**. **Never state how the system works
  inside** (which record, confirmation or service does what): the solving agent must find the cause.
- Name a tool or screen only if it appears in the global files or the profile. Don't invent a promise or a
  feature the person was given.
- Use Wiom's terms from the Operational Terminology file. No abbreviations beyond those `/Users/dmw/Claude/wiom-builder-documents/skills/product/workflow-context/WRITING-RULES.md`
  ("No abbreviations") keeps.
- This round's mix (actor and situation only): N1 a CSP owner or Admin with a new install to take on; N2 a Technician on an install day; N3 a customer between the day a partner takes the booking and the install day.
  
- Don't repeat or paraphrase any earlier problem in `/Users/dmw/Claude/wiom-builder-documents/context/_maintainer/runs/2026-10-09-skill-evolution/prior-problems-address-to-install.txt`.

## Write scope
You may write only `/Users/dmw/Claude/wiom-builder-documents/context/_maintainer/runs/2026-10-09-skill-evolution/rounds/address-to-install/r1-new.md`: 3 paragraphs, each starting "N1.", "N2."… at the start of a line.
Nothing else. Reply with the problems.


## Run notes
Read only what your role allows; edit nothing but your output file; never run a git command that changes anything; no helper agents. Reply briefly (under 250 words); the detail goes in the output file.
