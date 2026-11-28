# Customer OS: two copies compared

28 Nov 2026 · Compared `wiom-tech/customers-os` `os-specs/` (commit `94a5929`, 28 Nov 2026) with `wiom-tech/wiom-builder-documents` `context/02-os-context/02-customer-os/`.

## Short answer

Every file differs. They are not two copies of one text: they are two generations of the Customer OS.

| | `customers-os/os-specs/` | `wiom-builder-documents/.../02-customer-os/` |
| --- | --- | --- |
| What it is | Short "rules, states, gates" files, copied from the owner's PRD kit (`shailpatel-wiom/customer-os-prd-kit`, `reference/lean/`) | Long locked OS documents, one per OS |
| Last changed | 28 Nov 2026 (ruling #26) | 15 Jun to 1 Jul 2026 (dates in file names) |
| Size | 15 files, 3,505 lines | 8 files, 8,021 lines |
| Engineering's validator reads | This one | Not this one |
| Our agents read | Not this one | This one (Guide and Reviewer principles; any Customer OS review) |

Note: the validator prompt says "the HTML file wins". The `os-specs/README.md` says there is no HTML any more; the Markdown is the OS. The prompt is out of date on this point.

## Files in one copy only

In `customers-os` only (no match in our repo):
- `global-rules-and-gates.md`: shared constitution (C1–C4, P1–P13, entity tiers, four gates), global rules, and the log of every ruling to #26
- `entity-register.md`: every customer-side entity and its facts
- `invariants.md`: INV-01 to INV-19, the promises every workflow keeps, and how a PRD must answer them
- `exceptions.md`: approved exceptions (EX- records), what they break and until when
- `ancillary-services.md`, `milestones.md`, `README.md`

In our repo only: none. All 8 OSes exist in both.

## The 8 OS files, matched

| OS | Our file (locked) | customers-os file | Example of a real difference |
| --- | --- | --- | --- |
| B2I | `wiom-cust-b2i-os-v5.1-locked-20260701.md` | `b2i-rules-and-gates.md` | Different state model. Ours: S0, S1, S5, S8, S10, S13, S14, S15 (slot proposed, slot confirmed, dropped, handoff). Theirs: BOOKING_DETAILS_PENDING, BOOKING_CONFIRMED, TECHNICIAN_ASSIGNED, TECHNICIAN_ARRIVED, INSTALL_PREREQS_MET, CONFIGURATION_COMPLETED, INSTALL_COMPLETED, NOT_ACTIVATED. |
| Customer Management | `wiom-cust-customer-management-os-v2.1-locked-20260701.md` | `cm-rules-and-gates.md` | Ours: CREATED, ACTIVE, EXITED_WITH_MEMORY, RETURNED, DORMANT. Theirs: CREATED, ACTIVE, EXITED, plus a retired service-instance state set. |
| Continuity | `wiom-cust-continuity-os-v2.0-locked-20260615.md` | `continuity-rules-and-gates.md` | Ours: ACTIVE_ENTITLED with day windows (T+0 to T+15) and nine postures. Theirs: FUNDED_ACTIVE, FUNDED_INACTIVE, RESERVATION_WINDOW, RESERVATION_EXPIRED, CLOSURE_COMPLETED, TRANSFER_COMPLETED, and three postures. |
| Closure | `wiom-cust-closure-os-v3.0-locked-20260622.md` | `closure-rules-and-gates.md` | End state named CLOSURE_FINAL in ours, CLOSURE_COMPLETED in theirs. |
| Relationship-State (RS) | `wiom-cust-relationship-state-os-v2.0-locked-20260615.md` | `rs-rules-and-gates.md` | Default state ACTIVE_ENTITLED in ours, ACTIVE in theirs. Ours lists 38 doctrines; theirs points to the shared constitution. |
| ARR | `wiom-cust-arr-os-v2.0-locked-20260616.md` | `arr-rules-and-gates.md` | Same case states. Theirs folds in rulings made after June. |
| SQ Driver | `wiom-cust-sq-driver-os-v2.0-locked-20260616.md` | `sq-driver-rules-and-gates.md` | Same five quality states and monitoring states. Theirs folds in later rulings. |
| Recovery | `wiom-cust-recovery-os-v3.0-locked-20260622.md` | `recovery-rules-and-gates.md` | Theirs folds in later rulings. |

How I checked: compared file lists, then the state tables of each OS file side by side. I did not compare every rule line by line; the formats are too different for that to mean much. ARR, SQ Driver and Recovery may still differ in rules even where the states match.

## What it means

1. A PRD checked against our copy can pass and still fail engineering, because states and rules have changed since June (for example B2I and Continuity).
2. Our agents never see the invariants (INV-01 to INV-19) or the exceptions that engineering checks every PRD against.
3. The kit's README says "change the kit first, then copy". The customers-os copy follows the kit; ours does not.

## Proposed fix

Make `customers-os/os-specs/` the single source for the Customer OS. Either point our agents at it (attach the repo) or copy it into `context/02-os-context/02-customer-os/` by the same "kit first, then copy" rule, and move the June files to `_archive/`. The owner of `context/` (tier 02 changes need owner approval) should decide.
