# Open items

Status: living checklist · Started 2026-10-10 · Not published (`_maintainer/`)

Everything still owed from the workflow-context runs of 2026-10-08 (`runs/2026-10-08-three-workflows/`) and
2026-10-09 (`runs/2026-10-09-skill-evolution/`), in one place. Tick an item when it is done, with the date and the
commit. `NEXT-STEPS.md` holds the longer-term plan; this file holds the concrete backlog.

## Now (in progress)

- [x] **Round-1 fix pass** for `booking-fee-to-address`, `address-to-install` and `recharge-to-isp-renewal`: the
      round's 12 leads (one major) plus the owner's answers R1–R10 (2026-10-10).
- [x] **Round 2** for the same three folders: all passed (0/0/1, 0/0/3 with the regression holding, 0/0/4), so all
      three are PASSED (2026-10-10).
- [x] Fix round 2's eight minor leads (fix pass 3, 2026-10-10).
- [x] Record the result: each folder's provenance, `context-index.md` statuses, `RUN.md`, the PR description (2026-10-10).

## Owner reviews

- [ ] **Terminology review** T1–T29: `context/_maintainer/TERMINOLOGY-REVIEW.md`. After the review, apply each ruling to
      the file in its "Lands in" column (global Operational or System Terminology, or a folder's terminology file),
      then align the folders. It already covers the global-context items G1–G8 of the 2026-10-08 run.
- [ ] **Merge** PR #68 (three-folder run), then PR #69 (skill evolution; stacked on #68).

## Folders

- [ ] `service-task-to-resolution`: apply the three small gaps the control found
      (`runs/2026-10-09-skill-evolution/interfaces/control-service/COMPARISON.md`: the one-tap gate check and swap
      request; the Resolve failure message after the task left the Technician; swap Help only logs analytics).
- [ ] `service-task-to-resolution`: on restore tasks whose subtype is "recharge expired", the CSP gateway sends a
      notice and the CSP app shows "Customer's recharge has expired — visit anyway"; the Technician's app shows none.
      The folder doesn't carry this rule (found by recharge round 2, `runs/2026-10-09-skill-evolution/rounds/recharge-to-isp-renewal/r2-grade.md`
      P1-L1; it would be a major lead in this folder).
- [ ] `service-task-to-resolution` and `netbox-recovery`: build a closed interface inventory (refresh mode, SKILL.md
      step 3b), so every folder meets the evolved skill.
- [ ] `netbox-recovery`: refresh against the 2026-10-08 snapshot (built from the 2026-10-01 one; only cross-folder
      fixes have been applied since). It also read the CSP app at `development`.
- [ ] The Technician's app name differs across folders (T28): align once the owner rules.

## Other context layers

- [ ] **Interdependence context** (`context/03-interdependence-context/`, placeholder): seeds are I1–I12 in
      `runs/2026-10-08-three-workflows/updates-for-other-context.md` and the "Seeds for the interdependence context"
      sections of both runs' `leads/cross-folder-checker.md`. Shared Critical defects belong there once (for example
      the plan refund that can refund the booking payment, ISS-RECHARGE-69 with ISS-BOOKING-22).
- [ ] **Platform map** (`/Users/dmw/Claude/wiom-platform-map/`) fixes M1–M3 (same file): payments-service called an
      "empty scaffold"; csp-spr-service only on `origin/spr-qa`; the CSP app's production branch is `master`.
- [ ] **Data context and production settings** (`NEXT-STEPS.md` §6, §7).

## Production checks (code can't settle these)

- [ ] Remote-config split of the live booking groups (`cost_breakdown_flow`, code default J5N); `renewal_flow_type`
      per CSP (database default manual claim flow); `netbox_swap_enabled` (code default false).
- [ ] Whether `VERIFICATION_DISPATCHER_TOKEN` is set in production (ISS-RECHARGE-63).
- [ ] What AWS EventBridge does with a schedule time already past, and whether the user registry returns the same
      account for the same mobile number (ISS-BOOKING-76).
- [ ] Who calls the Renewal Validator's sweeps and the Customer Recharge Validator's expiry poll (ISS-RECHARGE-10, 11).
- [ ] Who sends the Netbox-side BOOKING_CREATE_SIGNAL, and whether it can arrive after the Handshake (ISS-INSTALL-56).
- [ ] Which CleverTap campaigns turn the notification service's install events into pushes.
- [ ] Which record service is live for service tasks (the legacy tickets service, ticket-service-java, or both).
- [ ] The items already listed in `NEXT-STEPS.md` §7.

## For engineering (Critical defects found in code)

Each folder's `_maintainer/issues-register.md` has the full list. New in the 2026-10-09 run, all confirmed in code:
ISS-BOOKING-69 (an unpaid booking can reach a CSP), ISS-BOOKING-76 (a re-booking inherits the old booking's cancel
timers), ISS-INSTALL-17 (a booking no CSP could take is refunded twice), ISS-RECHARGE-63 (the ISP renewal proof review
checks no permission), ISS-RECHARGE-67 (a payout credit marks every open ISP renewal task DISBURSED), ISS-RECHARGE-69
(a plan refund can refund the booking payment).

- [ ] Decide who receives these and how (the hand-off to implementation, `NEXT-STEPS.md` §8).
