# Cross-folder check (phase 5, 2026-10-09)

You are an independent CHECKER of four Wiom workflow context folders taken together. You did not write them. You
report LEADS for their authors; you write no folder files and no replacement wording.

## The folders (read each one's `00-core.md`, `02-lifecycles.md`, `01-actions.md` and terminology file; steps as needed)
- `/Users/dmw/Claude/wiom-builder-documents/context/02-workflow-context/netbox-recovery/` (built earlier, 2026-10-07, against an older snapshot)
- `/Users/dmw/Claude/wiom-builder-documents/context/02-workflow-context/service-task-to-resolution/`
- `/Users/dmw/Claude/wiom-builder-documents/context/02-workflow-context/booking-to-install/` (its last test round is running; it may change slightly)
- `/Users/dmw/Claude/wiom-builder-documents/context/02-workflow-context/recharge-to-isp-renewal/`

Format and rules: `/Users/dmw/Claude/wiom-builder-documents/skills/product/workflow-context/TEMPLATE.md` and
`WRITING-RULES.md`. Code (ground truth, read-only): `/Users/dmw/Claude/.workflow-context-runs/2026-10-08/src/`. The run's
log of known cross-folder items: `/Users/dmw/Claude/wiom-builder-documents/context/_maintainer/runs/2026-10-08-three-workflows/updates-for-other-context.md`
("Interdependence context", I1–I12).

## What to check
1. **Hand-offs both ways.** Every row in each core's §8 hand-offs table that names one of the other three folders (by
   slug or by its inventory slugs) must have a matching row in that folder, with the same records, the same direction
   and compatible wording. Name every one-sided or contradictory pair. netbox-recovery predates the others and names
   inventory slugs; say which of its rows should now name the new folders.
2. **Shared lifecycles.** Where two folders document the same status field (Connection, Netbox custody, Customer
   access and its Connection copy, Customer status, Customer security deposit order, the plan, the legacy record,
   Install verification), check the lifecycle name, every state and every transition they both describe agree. Where
   they differ, check the code and say which is right.
3. **Shared defects.** Where two folders register the same defect (for example correction balance forgiven; first
   plan's confirmation dropped before the access record exists), check the severity and wording agree.
4. **Gaps and overlaps at the seams.** booking → recharge at the first plan; recharge → netbox-recovery at lapse and
   rescue; booking → netbox-recovery at the customer security deposit and bind; service ↔ netbox-recovery at the
   swap; service ↔ recharge where an expired plan or blocked access reaches a service task; booking → service after
   install. Is anything a design would need left in no folder, or described in two with different facts?
5. **Terms.** The same thing named differently across folders (a system, a record, an actor, a term the owner ruled:
   ISP renewal payout, extra internet days, Handshake).

## Write scope
Write only `/Users/dmw/Claude/wiom-builder-documents/context/_maintainer/runs/2026-10-08-three-workflows/leads/cross-folder-checker.md`,
progressively. Group leads by the folder that must change: `folder | file | section | what it says or lacks | what the
other folder or the code shows | code location | severity: critical / major / minor`. Then a short section "Seeds for the
interdependence context": the shared records and hand-offs, each in one line. Read code only from the snapshot; never
run git against a developer's repo.

Reply briefly (under 300 words): counts by folder and severity, and one line per critical and major lead.
