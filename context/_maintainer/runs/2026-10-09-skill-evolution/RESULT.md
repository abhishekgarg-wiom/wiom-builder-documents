# Result: how the rerun went (2026-10-10)

For the owner's review. The run stopped after grading, as ruled; this round's leads are not fixed yet.

## Pass or fail

| Folder | First check before (2026-10-08) | Rounds before | First check now | Round now (new rubric) | Same round, 2026-10-08 rubric |
|---|---|---|---|---|---|
| `booking-fee-to-address` | (booking-to-install) 1 / 8 / 15 | (booking-to-install) 2/3/6, 1/2/7, 0/3/9, 1/1/4: never passed | 1 / 1 / 12 | **0 / 0 / 2: passed** | passed (0 / 0–1 / 1–2) |
| `address-to-install` | (as above) | (as above) | 0 / 3 / 9 | **0 / 1 / 6: passed** | passed (0 / 1 / 6) |
| `recharge-to-isp-renewal` | 1 / 6 / 18 | 1/1/1, 1/3/3, 1/3/4: never passed | 0 / 1 / 10 | **0 / 0 / 3: passed** | passed (0 / 1 / 2) |
| Cross-folder check | 0 / 10 / 18 | — | 0 / 2 / 31 | — | — |

Leads are critical / major / minor. All three folders passed their first round under the evolved skill, under both the
new rubric and the old one, so the gain is not just the rubric. Each folder now has one passing round; the rubric
needs two in a row for PASSED.

## Did the targeted mechanisms go away?

| Mechanism (DIAGNOSIS.md) | What the change was | What this run showed |
|---|---|---|
| Interfaces nobody opened (E) | Closed interface inventory: script, Sonnet readers, lint | No round lead was about an interface missing from the inventory. Checkers found few app omissions (one checker: "no interface missing"). The only round major (address-to-install P2-1) sits on an **inventory row the author had**: its status is "action row". |
| Silent refused helpers | Agent budget; refused spawn stops the slice | No spawn was refused in this run (at most 12 agents at once; authors ran 2 helpers each). |
| Facts lost in helper replies (R) | Helpers write pointer notes; readers write pointer rows | No lead traced to a lost helper fact. |
| Misreading the wiring (U) | Wiring and state-space rules | Still the main source of what remained: the round's only major is a misread presenter (where a screen's red colour comes from, and that the gateway's lower-case value never matches the app). Checkers still found wiring leads (per-account timers; credit marks every open task; marker can go back). |
| Errors put in by fixes (F) | Leads stay leads; orchestrator re-reads both sides | No round lead came from a fix pass. Every critical and major checker and cross-folder lead was confirmed in code before relay. |
| Skill's own exclusions | Messages, failure information and record-dropping races kept | No lead traced to a parked fact. |
| Test steering and seams | Mix names actor and situation only; solvers may read siblings | No false premise in the problems; all three solvers read sibling folders for crossing parts, and no lead was charged to the wrong folder. |

## Caveats

- One round is a sample. netbox-recovery alternated pass and fail under one rule; a second round is the real test.
- The problems were new, so this round doesn't re-test the earlier rounds' failures. The checkers confirmed those
  earlier leads still hold as fixed.
- Graders marked some facts "not re-opened" in code (they relied on earlier checks).
- The service control (`interfaces/control-service/COMPARISON.md`) showed the passed service folder already held 21 of
  24 design-level facts the inventory found: the inventory is a good checklist but over-includes as content.

## New Critical defects found in this run (confirmed in code by the orchestrator)

- ISS-BOOKING-69: an unpaid booking can reach a CSP (the request trigger reads CUSTOMER_SLOT_CONFIRMED as paid).
- ISS-BOOKING-76: a re-booking on the same account inherits the old booking's cancel timers.
- ISS-INSTALL-17: a booking no CSP could take is closed twice, and each closure refunds.
- ISS-RECHARGE-63: the ISP renewal proof review and the verification list check no permission.
- ISS-RECHARGE-67: a payout credit marks every open ISP renewal task of the connection DISBURSED.
- ISS-RECHARGE-69: a plan refund can refund the booking payment.

## Cost

About 12–13M tokens, against the plan's 10–12M estimate. Rough split: diagnosis and challenge about 1.5M; 20 interface
readers and the control about 4.4M; three authors, one fresh fix author and the cross-folder fix about 3.3M; three
checkers and the cross-folder check about 1.6M; the round about 2M. Resumed authors' figures include their reused
context.

## Decisions for the owner

1. Fix this round's leads (one major, eleven minor across the three folders) and run a second round, which would make
   the folders PASSED under the rubric.
2. The questions in `owner-questions.md` (R1–R10) and the terminology list (`context/_maintainer/TERMINOLOGY-REVIEW.md`,
   new T27, T28).
3. Merge order: PR #68 (the three-folder run), then this run's PR #69, which is stacked on it.

## Round 2 (2026-10-10, owner: "fix pass and second round")

Fix pass 2 applied round 1's leads and the owner's answers R1–R10; round 2 then tested all three folders, with
siblings frozen at cc4b7ad and graded under the current rubric.

| Folder | Round 1 | Round 2 | Status |
|---|---|---|---|
| `booking-fee-to-address` | 0 / 0 / 2 | 0 / 0 / 1 | **PASSED** |
| `address-to-install` | 0 / 1 / 6 | 0 / 0 / 3 (P1 re-asked round 1's failing problem; the fix held) | **PASSED** |
| `recharge-to-isp-renewal` | 0 / 0 / 3 | 0 / 0 / 4 | **PASSED** |

Round 2's eight minor leads were fixed in fix pass 3 (lint 0). One of them belongs to `service-task-to-resolution`
(the recharge-expired restore notice); it is in `context/_maintainer/OPEN-ITEMS.md`.

Every round-2 lead was "precedent missed" or a detail the design survives; none was an interface missing from the
inventory as a whole. One sat on an interface another folder owns (the install detail's address), which the
inventory of the folder under test didn't list (`absent`), a seam rather than a missed screen.
