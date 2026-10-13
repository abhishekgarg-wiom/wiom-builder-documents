# Questions for the owner (2026-10-09 run)

Terminology questions are in `context/_maintainer/TERMINOLOGY-REVIEW.md`. These are scope and fact questions raised
during the run; none blocks it.

| # | Folder | Question | Raised | Answer |
|---|---|---|---|---|
| R1 | recharge | The recharge folder keeps the Install verification lifecycle (the first ISP renewal window depends on it) and moves only the install payout's verification-for-payout and release to earnings. Is that the right line? | 2026-10-10 || **Yes, keep as is** (owner, 2026-10-10): recharge keeps Install verification; earnings owns only the install payout's release. |
| R2 | recharge | Do Wiom Hub's "Enable CSPs" (the proof verification list) and "Dominance Opt-In" belong to the Wiom Ops team? | 2026-10-10 || **Yes, the Wiom Ops team** works both (owner, 2026-10-10). |
| R3 | recharge, booking | For J2 (the zero-deposit group the 2026-10-09 ruling left out), does the booking payment cover the first plan? | 2026-10-10 || **Code governs, as R4** (owner, 2026-10-10). J2 is the July 2026 booking journey, folded into J3 in August 2026 and no longer assigned; the booking service treats it like G (the booking payment is the first recharge). The folders write that, marked as an older group only July–August 2026 bookings carry. |
| R4 | booking-fee-to-address | **Ruling vs code.** The 2026-10-09 ruling says for zero-deposit groups other than J2 the whole booking payment is the booking fee. In code, the plan-at-booking group's payment is the price of its first plan, with the booking fee at 0. Which governs the folder's wording (it writes what code does meanwhile)? | 2026-10-10 || **Code governs** (owner, 2026-10-10): the folder writes what the code does (the plan-at-booking group's payment is its first plan, booking fee 0). This supersedes the 2026-10-09 zero-deposit ruling for that group. |
| R5 | booking-fee-to-address | Wiom Hub's Booking Detail Search is written as used by the Wiom CX team; which team uses the Booking Fee Config and Booking Refund Config screens? | 2026-10-10 || **The Wiom CX team** uses Booking Fee Config and Booking Refund Config (owner, 2026-10-10). |
| R6 | address-to-install, recharge | The pay-at-install groups pay their first plan on install day. Does refunding that payment belong to `address-to-install` (where the author put it) or `recharge-to-isp-renewal` (plan refunds, by the 2026-10-09 ruling)? | 2026-10-10 || **address-to-install** owns refunding the install-day first-plan payment (owner, 2026-10-10); recharge links to it. |
| R7 | address-to-install | Which team uses Wiom Hub's Booking Detail and Installation Journey? (Written "Staff user", team UNKNOWN.) | 2026-10-10 || **The Wiom CX team** uses Booking Detail and Installation Journey (owner, 2026-10-10). |
| R8 | recharge | ISS-RECHARGE-68: a portal run that finds the ISP plan already covers the customer's days counts as success and the CSP's collect is paid in full. Is that money paid wrongly (Critical), or acceptable (provisionally High)? | 2026-10-10 || **Not a defect** (owner, 2026-10-10). Traced in code: the run itself pays nothing; after any successful run, "renewal not required" included, the CSP's Collect sends the ordinary claim (`recharge/csp-app-confirmed/batch` → Renewal Validator → Compensation OS), the same as a manual "mark done", and nothing checks the sub-status. Ruling: the payout is per window covered, so a window the CSP's existing ISP plan already covers is paid. Remove ISS-RECHARGE-68 as a defect; state it as a business rule. |
| R9 | recharge | ISS-RECHARGE-57 (Wiom Hub's "ISP Recharge History" shows claim windows as ISP renewal dates): keep it Critical, or rate it High per the severity table (it misleads; it doesn't itself corrupt a record)? | 2026-10-10 || **High** (owner, 2026-10-10). |
| R10 | recharge | ISS-RECHARGE-44 was raised to Critical by the author: an approved plan refund changes no plan row and tells the CSP platform nothing, so the customer keeps the days and ISP renewals are still paid (orchestrator confirmed the approve path changes no plan row). Confirm Critical? | 2026-10-10 || **High** (owner, 2026-10-10). |

**Applying these (pending):** the folder changes the answers imply go into the round-1 fix pass:
- `recharge-to-isp-renewal`: ISS-68 removed as a defect and stated as a business rule in step 7; ISS-57 and ISS-44
  rated High (out of the design hazards); "Enable CSPs" and "Dominance Opt-In" given to the Wiom Ops team;
- `booking-fee-to-address`: J2 described as an older group; the R4 conflict note replaced by the code's account; the
  config screens given to the Wiom CX team;
- `address-to-install`: Booking Detail and Installation Journey given to the Wiom CX team (R7); R6 already as built.
