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

- [x] **Terminology review** T1–T29 (2026-10-13): global files updated to v0.6; rulings and where applied in
      `TERMINOLOGY-REVIEW.md`. Unknowns moved to `UNKNOWNS.md`.
- [x] **Merge** PR #68 (three-folder run), then PR #69 (skill evolution; stacked on #68). Merged 2026-10-13.

## Folders

- [x] `service-task-to-resolution`: apply the three small gaps the control found (done in the 2026-10-15 revise)
      (`runs/2026-10-09-skill-evolution/interfaces/control-service/COMPARISON.md`: the one-tap gate check and swap
      request; the Resolve failure message after the task left the Technician; swap Help only logs analytics).
- [x] `service-task-to-resolution` (done in the 2026-10-15 revise, ISS-SERVICE-57): on restore tasks whose subtype is "recharge expired", the CSP gateway sends a
      notice and the CSP app shows "Customer's recharge has expired — visit anyway"; the Technician's app shows none.
      The folder doesn't carry this rule (found by recharge round 2, `runs/2026-10-09-skill-evolution/rounds/recharge-to-isp-renewal/r2-grade.md`
      P1-L1; it would be a major lead in this folder).
- [x] **Sweep all five folders to the skill as changed on 2026-10-14** (done 2026-10-14: lint 0 on all five, lint-terms 0; run `runs/2026-10-14-sweep/`) (`MODES.md#sweep`; run
      `runs/2026-10-14-skill-review/`). The stricter lint reports 476 errors (recharge 172, address 127, netbox 119,
      booking-fee 54, service 4; mostly ISSUE heading format, then TERM and netbox's PRODCONFIG and LAYOUT) and
      `lint-terms.py` 30 TERMSPLIT (one identifier, two names: the owner picks names). Also: the booking pair's shared
      rows become links (one home), `Terminology: v0.7` in each provenance, and the duration-unit facts
      (`duration-bindings.py`: the access cut-off delay and the Overdue Time Buffer) into the folders.
- [x] **Revise** `netbox-recovery` and `service-task-to-resolution` (both PASSED 2026-10-15; run `runs/2026-10-14-revise-netbox-service/`; 26 owner questions, none blocking, in its `owner-questions.md`) at the 2026-10-08 snapshot (owner D1, D2,
      2026-10-14; `MODES.md#revise`): interface inventory, checker, cross-folder check, two test rounds. Delete
      netbox's old evidence files first (D9). Netbox read the CSP app at `development`.

- [x] **Terminology pass on all five folders** (done 2026-10-13, all five lint 0; run
      `runs/2026-10-13-terminology-pass/`).
- [x] **Terminology conflicts** from that pass (26, five shared): ruled 2026-10-14 and applied (global v0.7). Follow-up
      questions Q1–Q7 are open in the same file. Originally: owner rulings needed on
      `runs/2026-10-13-terminology-pass/conflicts.md`; then update the global files and the folders. Includes fixing
      TERMINOLOGY-TEMPLATE's example that says extra internet days are "never for service-failure compensation" (S5).
- The pass as planned (kept for reference). Before it ran, the lint reported these
      folders' retired terms as `TERM:` errors (about 160). Per folder, rename in prose and diagrams, keeping code
      identifiers as they are:
      - **retired terms** (lint-enforced): install payout → **Installation ISP Renewal Payout** (address 29, recharge
        23); handshake code → **happy code** (address 29, booking-fee 2); calling code → **IVR PIN** (service 15,
        address 3, netbox 1); Welcome offer → **Acquisition Offer** (address 7, booking-fee 3); free days → **extra
        internet days** (recharge 16, booking-fee 1); install proof → **Installation ISP renewal proof** (recharge 5);
      - **renames the lint doesn't catch**: "the Technician's app" → **Technician App** (all five: 131); the install
        Handshake → **task completion handshake** with **happy code** as its method (address 110, recharge 17,
        booking-fee 6); full-page push → **FPN** (address 9); "connection validation service"/CVS → **Connection
        Verification Service** (service); "the July 2026 journey" and "plan-at-booking group" → **J2**, **J3**
        (booking-fee 10, address 18); notification service → **CSP notification service** or **Unified Attention
        Framework (UAF)**, whichever the code uses (netbox 10, service 5, address 19, recharge 6, plus "attention
        framework" 11); legacy system names → System Terminology §9 names (legacy tickets service, legacy payment
        service, legacy task service, slot service: about 190 mentions across all five);
      - **meaning changes, needing a read**: **grace period** now means the 15 days to the Netbox recovery, and the
        short wait before access is blocked is the **access cut-off delay** (recharge 36, netbox 14, service 8,
        address 2 mentions of "grace"); **entitlement extension** is any grant of extra days, with extra internet days
        as the means, so acquisition-offer days become an entitlement extension given as extra internet days
        (recharge, booking-fee, address); **Booking Confirmed** is the payment plus all details, which
        `booking-fee-to-address` should line up with its connection-request step; **plan validity starts on first
        ping** (intent), with the code's activation start written as the gap (recharge, address); **serviceability
        check** with its stages G1 and G2 (booking-fee, address);
      - **booking groups** (T19): define J2, J3, I3, J4N, J4R, J5N, J5R and the older groups in the booking folders'
        terminology files, with what each does;
      - **"candidate"** in prose → the qualified task name (all but netbox);
      - each folder's terminology file: remove words now in the global files, keep the codes it defines, and update
        "Proposed terms".

      Mostly mechanical; one fresh author per folder (or one for the two booking folders), with lint 0 as the check.
      No test round is needed unless the meaning changes alter a design fact.

## OS context (`02-os-context/`, added 2026-10-13)

- [x] `Master_Summary.md` removed by the owner (an incorrect file); the Capability Intervention OS document added
      (2026-10-13).
- [x] Customer OS abbreviations (ARR, B2I, CM, RS, SQ, SI) expanded from the files and added to the System
      Terminology; "SQ Driver" is no longer a retired name for the CSP Quality OS (owner, 2026-10-13).
- [ ] The customer OS documents are work in progress (owner): when they change, re-check the System Terminology §2.3
      and the context index rows.
- [ ] The workflow-context skill doesn't yet compare a folder's code facts with the OS rules in `02-os-context/`. Add
      a check (author and checker) that flags each divergence between what the code does and what the owning OS
      requires, as the context index now asks.
- [ ] Update `README.md`, `CLAUDE.md` and `context-index.md` together whenever a tier or file is renamed (done
      2026-10-13 for the 02/04 rename).

## Other context layers

- [ ] **Interdependence context** (`context/03-interdependence-context/`, placeholder): seeds are I1–I12 in
      `runs/2026-10-08-three-workflows/updates-for-other-context.md` and the "Seeds for the interdependence context"
      sections of both runs' `leads/cross-folder-checker.md`. Shared Critical defects belong there once (for example
      the plan refund that can refund the booking payment, ISS-RECHARGE-69 with ISS-BOOKING-22).
- [ ] **Platform map** (`/Users/dmw/Claude/wiom-platform-map/`) fixes M1–M3 (same file): payments-service called an
      "empty scaffold"; csp-spr-service only on `origin/spr-qa`; the CSP app's production branch is `master`.
- [ ] **Data context and production settings** (`NEXT-STEPS.md` §6, §7).

## Outside the code (code can't settle these)

Production configuration is out of scope for the context (owner, 2026-10-14; skill `TEMPLATE.md` rule (4)): what an
environment sets, and whether a timer, scheduler or check runs in production, is not recorded or checked. Dropped on
that ruling: the remote-config split of the live booking groups and per-CSP flow settings; whether
`VERIFICATION_DISPATCHER_TOKEN` is set (ISS-RECHARGE-63); who calls the validators' sweeps and expiry poll from
outside the code (ISS-RECHARGE-10, 11); `NEXT-STEPS.md` §7.

- [ ] What AWS EventBridge does with a schedule time already past, and whether the user registry returns the same
      account for the same mobile number (ISS-BOOKING-76).
- [ ] Who sends the Netbox-side BOOKING_CREATE_SIGNAL, and whether it can arrive after the task completion handshake
      (ISS-INSTALL-56).
- [ ] Which CleverTap campaigns turn the CSP notification service's install events into pushes.
- [ ] Which record service is live for service tasks (the legacy tickets service, ticket-service-java, or both).

## For engineering (Critical defects found in code)

Each folder's `_maintainer/issues-register.md` has the full list. New in the 2026-10-09 run, all confirmed in code:
ISS-BOOKING-69 (an unpaid booking can reach a CSP), ISS-BOOKING-76 (a re-booking inherits the old booking's cancel
timers), ISS-INSTALL-17 (a booking no CSP could take is refunded twice), ISS-RECHARGE-63 (the ISP renewal proof review
checks no permission), ISS-RECHARGE-67 (a payout credit marks every open ISP renewal task DISBURSED), ISS-RECHARGE-69
(a plan refund can refund the booking payment).

- [ ] Decide who receives these and how (the hand-off to implementation, `NEXT-STEPS.md` §8).
