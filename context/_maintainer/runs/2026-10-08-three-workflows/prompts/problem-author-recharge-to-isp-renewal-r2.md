# problem-author prompt: recharge-to-isp-renewal, round 2


Write three realistic PROBLEM STATEMENTS about Wiom's `recharge-to-isp-renewal` workflow (from the first plan the install creates, through every customer recharge (payment, autopay, validation, grace, lapse), to the CSP's ISP renewal for that connection succeeding or failing). A solving
agent will be handed each one and asked to find the cause and choose a solution.

Ground yourself ONLY in:
- the workflow's profile: search "renewal-recharge-habit (and welcome-internet-first-recharge, recharge-automation, recharge-batch-claim)" in `/Users/dmw/Claude/wiom-builder-documents/Wiom Design Builder V.0/skills/wiom-design-ux/workflow-inventory-profiles.json` (a list under `profiles`). It may describe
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
- This round's mix: one CSP owner about the ISP renewal automation on an ISP portal (credentials, wallet balance, a failed run); one from the Wiom Finance team or Wiom leadership about money that doesn't add up (payouts, refunds, recharges counted twice or not at all); one customer about autopay or grace (charged, stopped, or internet cut)
  
- Don't repeat or paraphrase any earlier problem in `/Users/dmw/Claude/wiom-builder-documents/context/_maintainer/runs/2026-10-08-three-workflows/prior-problems-recharge-to-isp-renewal.txt`.

## Write scope
You may write only `/Users/dmw/Claude/wiom-builder-documents/context/_maintainer/runs/2026-10-08-three-workflows/rounds/recharge-to-isp-renewal/r2-problems.md`: three paragraphs, each starting "P1.", "P2.", "P3." at the start of a line.
Nothing else. Reply with the three problems.


## Run notes
Read only what your role allows; edit nothing but your output file; never run a git command that changes anything. Reply briefly (under 250 words); the detail goes in the output file.
