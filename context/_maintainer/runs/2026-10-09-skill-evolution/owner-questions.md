# Questions for the owner (2026-10-09 run)

Terminology questions are in `context/_maintainer/TERMINOLOGY-REVIEW.md`. These are scope and fact questions raised
during the run; none blocks it.

| # | Folder | Question | Raised | Answer |
|---|---|---|---|---|
| R1 | recharge | The recharge folder keeps the Install verification lifecycle (the first ISP renewal window depends on it) and moves only the install payout's verification-for-payout and release to earnings. Is that the right line? | 2026-10-10 | |
| R2 | recharge | Do Wiom Hub's "Enable CSPs" (the proof verification list) and "Dominance Opt-In" belong to the Wiom Ops team? | 2026-10-10 | |
| R3 | recharge, booking | For J2 (the zero-deposit group the 2026-10-09 ruling left out), does the booking payment cover the first plan? | 2026-10-10 | |
| R4 | booking-fee-to-address | **Ruling vs code.** The 2026-10-09 ruling says for zero-deposit groups other than J2 the whole booking payment is the booking fee. In code, the plan-at-booking group's payment is the price of its first plan, with the booking fee at 0. Which governs the folder's wording (it writes what code does meanwhile)? | 2026-10-10 | |
| R5 | booking-fee-to-address | Wiom Hub's Booking Detail Search is written as used by the Wiom CX team; which team uses the Booking Fee Config and Booking Refund Config screens? | 2026-10-10 | |
| R6 | address-to-install, recharge | The pay-at-install groups pay their first plan on install day. Does refunding that payment belong to `address-to-install` (where the author put it) or `recharge-to-isp-renewal` (plan refunds, by the 2026-10-09 ruling)? | 2026-10-10 | |
| R7 | address-to-install | Which team uses Wiom Hub's Booking Detail and Installation Journey? (Written "Staff user", team UNKNOWN.) | 2026-10-10 | |
| R8 | recharge | ISS-RECHARGE-68: a portal run that finds the ISP plan already covers the customer's days counts as success and the CSP's collect is paid in full. Is that money paid wrongly (Critical), or acceptable (provisionally High)? | 2026-10-10 | |
| R9 | recharge | ISS-RECHARGE-57 (Wiom Hub's "ISP Recharge History" shows claim windows as ISP renewal dates): keep it Critical, or rate it High per the severity table (it misleads; it doesn't itself corrupt a record)? | 2026-10-10 | |
| R10 | recharge | ISS-RECHARGE-44 was raised to Critical by the author: an approved plan refund changes no plan row and tells the CSP platform nothing, so the customer keeps the days and ISP renewals are still paid (orchestrator confirmed the approve path changes no plan row). Confirm Critical? | 2026-10-10 | |
