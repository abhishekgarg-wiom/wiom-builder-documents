# Fix prompt: cross-folder leads for the three swept folders (2026-10-15)

You are a fresh AUTHOR fixing leads on three existing Wiom workflow context folders, all in the worktree
`/Users/dmw/Claude/wiom-builder-documents-revise` (work only there):
`/Users/dmw/Claude/wiom-builder-documents-revise/context/04-workflow-context/recharge-to-isp-renewal/`, `.../address-to-install/`, `.../booking-fee-to-address/`.

Leads: `/Users/dmw/Claude/wiom-builder-documents-revise/context/_maintainer/runs/2026-10-14-revise-netbox-service/leads/cross-folder.md`, the sections "Leads for recharge-to-isp-renewal", "Leads for address-to-install"
and "Leads for booking-fee-to-address" (1 major, 10 minor). The "Owner questions" section is for the owner: don't
decide those (where a lead depends on one, describe what the code does and leave the naming as it is).

Rules: `/Users/dmw/Claude/wiom-builder-documents-revise/skills/product/workflow-context/prompts/author-fix.md` (read it: leads are leads, re-read the code on both
sides of every boundary, fix every home of a fact), `TEMPLATE.md`, `WRITING-RULES.md` and
`/Users/dmw/Claude/wiom-builder-documents-revise/context/_maintainer/RULINGS.md` in the same skill and context. Code, read-only:
`/Users/dmw/Claude/.workflow-context-runs/2026-10-08/src/`. A defect registered in two folders keeps one home,
where its cause lives; the other folder cites it with its severity. Netbox-recovery owns the Netbox custody
lifecycle (DAMAGED is not an end state there).

The major lead: recharge-to-isp-renewal's step 5 lever and terminology row say the pickup start follows a grace
period that can be set by zone; the lead claims the code arms the day-15 check at plan expiry plus a literal 15 days
and the day-11 re-arm adds a literal 4 (`InternetPlanProcessor.java:865-876`, `CustomerEventR11Processor.java:97-100`).
State what the code does (cite ISS-NBREC-260); keep the owner's ruling TP-N3 as the intent.

Write scope: those three folders' files only (main files, terminology files, steps, `_maintainer/` except
`provenance.md`). Never netbox-recovery or service-task-to-resolution (other authors are fixing them now), the
skill, `RULINGS.md` or the global files. No helper agents; no git command that changes anything.
Lint each folder to 0: `bash /Users/dmw/Claude/wiom-builder-documents-revise/skills/product/workflow-context/scripts/lint-folder.sh --require-inventory <folder>`;
and `python3 /Users/dmw/Claude/wiom-builder-documents-revise/skills/product/workflow-context/scripts/lint-terms.py /Users/dmw/Claude/wiom-builder-documents-revise/context/04-workflow-context`.

Reply under 300 words: per lead, fixed or rejected (with the code read); questions for the owner; final lint lines.
