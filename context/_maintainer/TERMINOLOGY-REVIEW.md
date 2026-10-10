# Terminology review

Status: waiting for the owner's review · Started 2026-10-09 · Not published (`_maintainer/`)

Questions about words that the workflow context runs raised. The owner reviews them together; each ruling then goes
into the file named in "Lands in", and the folders that use the word are updated. Until then, folders use the
wording in "Current wording". Folders never add to the global files themselves.

Global files: **Operational** = `00-global-context/Wiom-Operational-Terminology.md`; **System** =
`00-global-context/Wiom-System-Terminology.md`. A folder's own file is `<folder>/<SLUG>-TERMINOLOGY.md`.

## Ruled, waiting to go into the global files

| # | Ruling | Date | Lands in | Folders using it |
|---|---|---|---|---|
| T1 | The CSP's per-connection earning for an ISP renewal is the **ISP renewal payout** (code: "commission", "incentive") | 2026-10-08 | Operational | recharge, booking |
| T2 | The free days of internet an install gives are **extra internet days**. Keep apart from **entitlement extension** (customer-java's `extra_internet_in_hours`, the service-failure compensation) | 2026-10-08 | Operational | booking, recharge |
| T3 | The customer-to-Technician happy code check at install is the **Handshake** | 2026-10-08 | Operational (extend the Handshake row) | booking |
| T4 | Who works a service task moved to the PLATFORM executor: **UNKNOWN** until confirmed | 2026-10-08 | System (Support Resolution OS row) | service |
| T5 | Wiom Hub's ISP renewal proof review is worked by the **Wiom Ops team**; refunds by the **Wiom CX team** | 2026-10-09 | Operational (team rows) and the folders | recharge, booking |
| T6 | Earlier rulings from netbox-recovery (Outstanding Netbox Count, UPI ID, IVR, CAEO, bridge and notification services, slot and legacy task services, CSP exit stage names) | 2026-10-06/07 | as listed in `NEXT-STEPS.md` §10 | netbox |

## Open: needs a ruling

| # | Question | From | Current wording in folders | Lands in |
|---|---|---|---|---|
| T10 | May "restore task" name only TAS's copy of a service task (Support Resolution OS holds the service task)? | Q5, service | "restore task" for TAS's copy only | Operational; service terminology file |
| T11 | What does "CVS" (the connection check behind Resolve) stand for? The code's address reads "connection validation service" | Q6, G8, service | written in full as the code suggests, flagged | System |
| T12 | Accept "calling code" for the IVR PIN a customer uses to reach the executor? | Q8, service | "calling code" (proposed) | service terminology file, or Operational |
| T13 | Is the payout on the install's first ISP renewal an "ISP renewal payout" or a separate "install payout"? (Ownership is ruled: booking hands off at the trigger; earnings owns verification and release) | Q9, recharge, booking | "install payout" | Operational |
| T14 | Which is the canonical "Grace period": the customer backend's open-ended grace before the day-15 pickup, or Customer Access Entitlement OS's short grace window? | Q10, G4, recharge | both described, with their owners | Operational (Grace period row) |
| T15 | The Operational file says plan validity starts on first ping; code starts it at activation and has no first-ping logic. Which governs? | Q11, G3, recharge | what code does (activation) | Operational (First ping row) |
| T16 | Rule on proposed terms: ISP renewal window, supply obligation, install payout, install proof, dominance pilot, portal run | Q12, recharge | used as proposed, defined in the recharge terminology file | recharge terminology file, or Operational |
| T17 | Is the code's "G2" (address check plus connection request) the second canonical G1 check? | Q14, G2, booking | "G2" described plainly | Operational |
| T18 | Accept "Handshake code" for the 4-digit install code? | Q15, booking | "Handshake code" (proposed) | Operational (with T3) |
| T19 | Add "booking group" and the group family names (E, F, G, H, I, J…) as terms? | Q16, booking | "booking group", defined in the booking terminology file | booking terminology file, or Operational |
| T20 | Is the canonical "Confirm" the customer's slot date confirmation? A "booking confirmed" message fires earlier, when the request goes to the CSP side | Q17, G2, booking | described plainly | Operational |
| T21 | Is "full-page push" the right expansion of FPN? | Q18, booking | "full-page push" | System or Operational |
| T22 | Rule on undefined words across these workflows: "Welcome Internet" (the Welcome offer?), "Happy Code" (see T3), "candidate", "commission" (see T1) | G2, scoping report | plain descriptions | Operational |
| T23 | Name the system behind the CSP app's `isp/api/v1|v2/*` calls (renewal trigger, pending claims, portal exists); found to be dead code in the app | G1, recharge | "unknown backend" | System |
| T24 | Add entries for `payment-old-service` (customer recharge payments) and `ticket-service-java` (calls Support Resolution OS events) | G6 | named by repo | System |
| T25 | The System file lists the chat intent classifier as dormant; the booking service calls it for every customer chat message | G7, service | live | System |
| T26 | No owner named for service tasks moved to the PLATFORM executor (with T4) | G5, service | UNKNOWN | System |
| T27 | Proposed terms from the booking split: **booking group**, **legacy payment service**, **connection request** (the booking sent to CSP OS to spawn a connection; the split point), **install-day payment**, **CSP gateway**, **notification service**, **Netbox remote service** | booking-fee-to-address, address-to-install (2026-10-10) | used as proposed, defined in the folders' terminology files | Operational or System; folder terminology files |
| T28 | What is the canonical name of the Technician's app? The global rule forbids inventing one; `address-to-install` now writes "the Technician's app", the other folders "Technician app". Also proposed: "push provider" (CleverTap) and a wider meaning for "notification service" | address-to-install (2026-10-10) | mixed across folders | System (app names) |
| T29 | Plain names for booking groups in prose (the lint treats "J2", "J3" as abbreviations): `booking-fee-to-address` wrote "the July 2026 journey" for J2 and "plan-at-booking group" for J3. Accept, or give canonical group names? | booking-fee-to-address (2026-10-10) | as proposed; code names only in the terminology file | Operational (with T19, booking groups) |

Sources: `runs/2026-10-08-three-workflows/owner-questions.md` (Q numbers) and `updates-for-other-context.md` (G
numbers).
