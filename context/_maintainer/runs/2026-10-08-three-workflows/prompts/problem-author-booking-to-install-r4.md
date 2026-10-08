# problem-author prompt: booking-to-install, round 4


Write three realistic PROBLEM STATEMENTS about Wiom's `booking-to-install` workflow (from the customer's booking fee payment succeeding, through allocation to a CSP, slot, Technician assignment and the on-site install (customer security deposit, install Handshake), to the install completing or failing, or the booking being cancelled and refunded). A solving
agent will be handed each one and asked to find the cause and choose a solution.

Ground yourself ONLY in:
- the workflow's profile: search "install-task-lifecycle (and customer-acquisition-booking, install-slot-scheduling, install-security-fee-payment)" in `/Users/dmw/Claude/wiom-builder-documents/Wiom Design Builder V.0/skills/wiom-design-ux/workflow-inventory-profiles.json` (a list under `profiles`). It may describe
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
- This round's mix: one Wiom Ops user working Wiom Hub on a booking (search, refund config, a stuck install, or the Attention Centre); one Technician about getting to the right home and the day's install list (masked call, a wrong address, a date change); one customer or CSP about a booking that keeps getting rerouted between CSPs or cancelled by the system without anyone asking
  
- Don't repeat or paraphrase any earlier problem in `/Users/dmw/Claude/wiom-builder-documents/context/_maintainer/runs/2026-10-08-three-workflows/prior-problems-booking-to-install.txt`.

## Write scope
You may write only `/Users/dmw/Claude/wiom-builder-documents/context/_maintainer/runs/2026-10-08-three-workflows/rounds/booking-to-install/r4-problems.md`: three paragraphs, each starting "P1.", "P2.", "P3." at the start of a line.
Nothing else. Reply with the three problems.


## Run notes
Read only what your role allows; edit nothing but your output file; never run a git command that changes anything. Reply briefly (under 250 words); the detail goes in the output file.
