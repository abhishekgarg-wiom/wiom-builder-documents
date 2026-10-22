# problem-author prompt: booking-fee-to-address, round 2 of the 2026-10-09 run


Write 3 realistic new PROBLEM STATEMENTS about Wiom's `booking-fee-to-address` workflow (from the customer's booking fee payment succeeding, through the install date for groups that pick it first and the customer's address, to the booking being sent to CSP OS as a connection request; and the booking fee's refund when the booking is cancelled at any point). A solving
agent will be handed each one and asked to find the cause and choose a solution.

Ground yourself ONLY in:
- the workflow's profile: search "customer-acquisition-booking (after payment) and serviceability-waitlist" in `/Users/dmw/Claude/wiom-builder-documents/Wiom Design Builder V.0/skills/wiom-design-ux/workflow-inventory-profiles.json` (a list under `profiles`). It may describe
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
- This round's mix (actor and situation only): N1 a customer who wants to change something about their booking (the place or the day) after paying; N2 a Wiom CX team member on a call about a booking made weeks ago; N3 a customer whose booking is passed on to the partner side, a problem that crosses into the install workflow.
  
- Don't repeat or paraphrase any earlier problem in `/Users/dmw/Claude/wiom-builder-documents/context/_maintainer/runs/2026-10-09-skill-evolution/prior-problems-booking-fee-to-address.txt`.

## Write scope
You may write only `/Users/dmw/Claude/wiom-builder-documents/context/_maintainer/runs/2026-10-09-skill-evolution/rounds/booking-fee-to-address/r2-new.md`: 3 paragraphs, each starting "N1.", "N2."… at the start of a line.
Nothing else. Reply with the problems.


## Run notes
Read only what your role allows; edit nothing but your output file; never run a git command that changes anything; no helper agents. Reply briefly (under 250 words); the detail goes in the output file.
