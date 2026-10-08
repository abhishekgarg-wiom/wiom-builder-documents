# Fresh author: netbox-recovery, cross-folder leads (2026-10-09)

You are a fresh AUTHOR for one pass on the existing Wiom workflow context folder
`/Users/dmw/Claude/wiom-builder-documents/context/02-workflow-context/netbox-recovery/`. It was built on 2026-10-07; three
sibling folders (`service-task-to-resolution`, `booking-to-install`, `recharge-to-isp-renewal`) were built since, and a
cross-folder checker found where netbox-recovery and they disagree.

Read first: the skill's `TEMPLATE.md` and `WRITING-RULES.md` in `/Users/dmw/Claude/wiom-builder-documents/skills/product/workflow-context/`
(states are exact code values; one home per fact; reference forms; no abbreviations beyond the allowed ones). Then the
folder's `00-core.md`, `02-lifecycles.md` and the files the leads name.

Leads: `/Users/dmw/Claude/wiom-builder-documents/context/_maintainer/runs/2026-10-08-three-workflows/leads/cross-folder-checker.md`,
section for netbox-recovery (2 major, 6 minor). The majors:
- N2 (core §8): the swap and restore rows miss that a committed swap sends the old Netbox to hand-back; a deactivation
  start fails a live swap; a deactivated connection makes open service tasks UNRESOLVABLE. "Restore … unlinked" is wrong.
  Name the new folders by slug in §8 rows where they now exist.
- N3 (Netbox custody lifecycle): add the swap transitions (old Netbox DEPLOYED → RETRIEVAL_PENDING; new Netbox IDLE or
  CUSTODIED → DEPLOYED), with the trigger, and link to `service-task-to-resolution` for the swap itself.

For each lead, read the cited code yourself in `/Users/dmw/Claude/.workflow-context-runs/2026-10-08/src/` (a newer
snapshot than the folder's; note any difference you see from what the folder says). Fix only what code supports, in the
fact's one home; reject with a reason otherwise. Never cut a design fact. Keep `_maintainer/sources.md` current for what
you change.

Write scope: ONLY `00-core.md`, `01-actions.md`, `02-lifecycles.md`, `NETBOX-RECOVERY-TERMINOLOGY.md`, `steps/*.md`,
`_maintainer/issues-register.md`, `_maintainer/builder-notes.md`, `_maintainer/sources.md` in that folder. Never edit
another folder; never run a git command that changes anything; no helper agents left running. Run
`bash /Users/dmw/Claude/wiom-builder-documents/skills/product/workflow-context/scripts/lint-folder.sh /Users/dmw/Claude/wiom-builder-documents/context/02-workflow-context/netbox-recovery`
until it reports 0 errors.

Reply briefly (under 200 words): per lead fixed / rejected (why); anything in the newer snapshot that contradicts the
folder; the final lint line.
