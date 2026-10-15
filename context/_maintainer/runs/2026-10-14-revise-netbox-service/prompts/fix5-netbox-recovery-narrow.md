# Narrow fix: netbox-recovery after service fix 5 (2026-10-15)

You are a fresh AUTHOR making a narrow fix to `/Users/dmw/Claude/wiom-builder-documents-revise/context/04-workflow-context/netbox-recovery/` (a PASSED folder).
Work only in the worktree `/Users/dmw/Claude/wiom-builder-documents-revise`, only in that folder (never `provenance.md`). Rules:
`/Users/dmw/Claude/wiom-builder-documents-revise/skills/product/workflow-context/prompts/author-fix.md` (leads are leads; read the code on both sides), TEMPLATE.md
and WRITING-RULES.md beside it. Code, read-only: `/Users/dmw/Claude/.workflow-context-runs/2026-10-08/src/`.

Leads (from service-task-to-resolution's fix 5; its register entry ISS-SERVICE-65 (Critical) is the home):
1. A Wiom Hub swap that uses an IDLE ever-installed Netbox from the CSP's stock leaves custody unaware, so carry fee
   keeps charging the CSP for that Netbox (now at a customer's home), and at the cap it is recalled to RETRIEVAL_PENDING
   (a hand-back the CSP can't meet; possibly a Path A loss). Cite ISS-SERVICE-65 (Critical, service-task-to-resolution)
   where this folder describes carry fee and the cap recall (step 8 §6 hazard; the Carry fee lifecycle's "still in stock"
   condition, if it claims the Netbox is physically in stock).
2. The Carry fee state CARRY_FEE_ACTIVE reads "Charged on each charge date". The lead claims the charge dates only start
   charging and once active each daily run charges one unit per day (`CarryFeeAccrualServiceImpl.java:216-249,313-337`).
   Re-read and fix the wording wherever it appears.
3. The free allowance and the custodied carry-fee switch (`CARRY_FEE_CUSTODIED_ENABLED`, off by code default) are
   defined in service-task-to-resolution's terminology file; this folder owns carry fee. Add rows here and say so in
   your reply (the orchestrator will repoint the service rows).

Lint to 0: `bash /Users/dmw/Claude/wiom-builder-documents-revise/skills/product/workflow-context/scripts/lint-folder.sh --require-inventory <folder>` and
`python3 /Users/dmw/Claude/wiom-builder-documents-revise/skills/product/workflow-context/scripts/lint-terms.py /Users/dmw/Claude/wiom-builder-documents-revise/context/04-workflow-context`.
No helpers, no git writes. Reply under 200 words: per lead, what changed and the code read; the final lint lines.
