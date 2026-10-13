# Cross-folder check (2026-10-10, five folders, before round 1)

You are an independent CHECKER of five Wiom workflow context folders taken together. You did not write them. You
report LEADS for their authors; you write no folder files and no replacement wording.

## The folders (read each one's `00-core.md`, `02-lifecycles.md`, `01-actions.md` and terminology file; steps as needed)
- `/Users/dmw/Claude/wiom-builder-documents/context/02-workflow-context/netbox-recovery/` (built earlier, 2026-10-07, against an older snapshot)
- `/Users/dmw/Claude/wiom-builder-documents/context/02-workflow-context/service-task-to-resolution/`
- `/Users/dmw/Claude/wiom-builder-documents/context/02-workflow-context/booking-fee-to-address/` (new, split from booking-to-install on 2026-10-10)
- `/Users/dmw/Claude/wiom-builder-documents/context/02-workflow-context/address-to-install/` (new, split from booking-to-install on 2026-10-10)
- `/Users/dmw/Claude/wiom-builder-documents/context/02-workflow-context/recharge-to-isp-renewal/`

`booking-to-install/` is the old folder the two new ones replace; it is about to be removed. Don't check it; use it
only to see whether a seam fact was lost in the split. Owner rulings: the split point is the booking sent to CSP OS
as a connection request after the customer's address; booking-fee-to-address owns the booking fee and its refund on
any cancellation; address-to-install owns the customer security deposit refund on a failed install and hands the
install payout off at its trigger (verification and release are earnings', no folder); recharge-to-isp-renewal owns
plan refunds and disputes and the ISP renewal proof review; after install, internet problems go to
service-task-to-resolution and plan questions to recharge-to-isp-renewal.

Format and rules: `/Users/dmw/Claude/wiom-builder-documents/skills/product/workflow-context/TEMPLATE.md` and
`WRITING-RULES.md`. Code (ground truth, read-only): `/Users/dmw/Claude/.workflow-context-runs/2026-10-08/src/`. The run's
log of known cross-folder items: `/Users/dmw/Claude/wiom-builder-documents/context/_maintainer/runs/2026-10-08-three-workflows/updates-for-other-context.md`
("Interdependence context", I1–I12).

## What to check
1. **Hand-offs both ways.** Every row in each core's §8 hand-offs table that names one of the other three folders (by
   slug or by its inventory slugs) must have a matching row in that folder, with the same records, the same direction
   and compatible wording. Every row naming `booking-to-install` must now name the right new folder. Name every one-sided or contradictory pair. netbox-recovery predates the others and names
   inventory slugs; say which of its rows should now name the new folders.
2. **Shared lifecycles.** Where two folders document the same status field (Connection, Netbox custody, Customer
   access and its Connection copy, Customer status, Customer security deposit order, the plan, the legacy record,
   Install verification), check the lifecycle name, every state and every transition they both describe agree. Where
   they differ, check the code and say which is right.
3. **Shared defects.** Where two folders register the same defect (for example correction balance forgiven; first
   plan's confirmation dropped before the access record exists), check the severity and wording agree.
4. **Gaps and overlaps at the seams.** booking-fee-to-address → address-to-install at the connection request (and the
   booking fee refund for cancellations after it); address-to-install → recharge at the first plan; recharge → netbox-recovery at lapse and
   rescue; address-to-install → netbox-recovery at the customer security deposit and bind; service ↔ netbox-recovery at the
   swap; service ↔ recharge where an expired plan or blocked access reaches a service task; address-to-install → service after
   install. Is anything a design would need left in no folder, or described in two with different facts?
5. **Issue ids across the split.** address-to-install maps moved issues as "(formerly ISS-BOOKING-NN)";
   booking-fee-to-address kept ISS-BOOKING ids. Find every citation of an ISS-BOOKING id in the other three folders
   and say which id it should now be (list them all, as one lead per folder).
6. **Terms.** The same thing named differently across folders (a system, a record, an actor, a term the owner ruled:
   ISP renewal payout, extra internet days, Handshake).

## Write scope
Write only `/Users/dmw/Claude/wiom-builder-documents/context/_maintainer/runs/2026-10-09-skill-evolution/leads/cross-folder-checker.md`,
progressively. Group leads by the folder that must change: `folder | file | section | what it says or lacks | what the
other folder or the code shows | code location | severity: critical / major / minor`. Then a short section "Seeds for the
interdependence context": the shared records and hand-offs, each in one line. Read code only from the snapshot; never
run git against a developer's repo.

Reply briefly (under 300 words): counts by folder and severity, and one line per critical and major lead.

No helper agents. Never run a git command that changes anything. Use the lead severities in `skills/product/workflow-context/RUBRIC.md` ("What the grader does", step 3).
