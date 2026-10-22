# Owner questions from the revise of netbox-recovery and service-task-to-resolution (2026-10-15)

None blocks the folders: each folder states today's code behaviour and marks the question. Duplicates are merged.
Code names only in brackets.

## Main path (what the folders should treat as normal)

| # | What happens today | Question | Options | Recommendation |
|---|---|---|---|---|
| M1 | Quality OS sends a cycle's verdict to the earnings system only while a switch is on; by default it is off, so no CSP's Bonus follows from quality. The CSP app's quality screen still warns a poor verdict can stop the Bonus. | Is sending the verdict the main path? | (a) code default: no Bonus follows from quality; (b) sending is the main path, "off" a branch | (b) — the code says it is held back "until validated" (`QU_EMIT_CYCLE_CLOSED_EVENTS`) |
| M2 | Staff can swap a customer's Netbox from Wiom Hub any time, with no task, and custody never hears of it. The app swap during a service task is off by default. So the Hub swap is the only swap on the main path. | Which swap is meant to be normal? | (a) accept the Hub swap as main; (b) rule the app swap is the intended main path | (a) for describing today; the custody harm is recorded either way (ISS-SERVICE-65) |
| M3 | Customers, CSPs and Technicians mostly reach each other on real numbers; masked calling and IVR PINs work only for a test cohort of CSPs. | Keep real numbers as the main path? | keep; or describe masked calling as main | keep |
| M4 | A CSP leaving voluntarily or for system viability raises no pickups; its customers keep service until the exit's end (the reallocation timeout has no default). | Intended main path? | yes; or set a timeout so pickups start | owner's call |
| M5 | The CSP's once-a-day "money will be deducted on {date}" warning is off by default. | Intended? | off; or on as the main path | owner's call |
| M6 | A swap left at its defaults can't start; if switched on it never verifies and keeps Resolve hidden. Stated as code behaviour, not an issue. | Keep it that way? | keep; or raise an issue | keep |

## Money and scoring

| # | What happens today | Question | Options | Recommendation |
|---|---|---|---|---|
| Q1 | A service task ended because the connection was deactivated (for example the customer stopped paying) counts as a long-open breach against the CSP two days after it was raised (ISS-SERVICE-66). | Should it count? | (a) keep; (b) exclude such ends; (c) count only cases already past 48 hours | (b) |
| Q2 | Only late resolutions count against a CSP; a case nobody resolves costs nothing while the breach timer is off (ISS-SERVICE-62). | Should an open case count? | yes (give every open case a row); no | confirm the intent |
| Q3 | A departed CSP keeps getting "top up your deposit" pushes and a breach notice on every collection date, while its exit screen says "waived" (ISS-NBREC-270, 271). | Stop chasing after exit? | (1) stop and record the residual; (2) keep chasing and show the debt | (1) |
| Q4 | A failed pickup costs the CSP ₹200 from its Security Deposit, but the screen says "money will be refunded" and shows no amount, because the app waits for a reason value no service writes (ISS-NBREC-264). | Where to fix? | app and gateway accept the stored value; or Asset Custody OS writes the app's value | app and gateway |
| Q5 | A Technician who can't recover a Netbox has no button to hand the pickup back; it sits until the owner or an Admin acts (ISS-NBREC-261). | What should exist? | (a) leave; (b) wire report unable (₹200 at once on the Technician's word); (c) "send back to owner", no charge | (c) |
| Q6 | The quality verdict is taken on configured days; code comments name the 1st and 16th but the setting has no default. | Are the 1st and 16th business fact? | confirm in global terminology; or keep "configured verdict days" | confirm if fixed |

## Records, routing and teams

| # | Question | Recommendation |
|---|---|---|
| R1 | A second refund-release route exists (a CSP's pickup confirmation → the customer backend's picked route), and whether the routing registry delivers to it is registry data. Keep it as an UNKNOWN, or treat it as production configuration? (`/RouterPickup/ProcessRouterPicked`) | keep as UNKNOWN (it decides which of two designs applies) |
| R2 | ISS-NBREC-27 is rated Critical while "suspected" (if routed, any CSP knowing a task id could trigger a refund and account removal). Keep Critical? | keep Critical |
| R3 | The author withdrew ISS-NBREC-208 (its premise is false in code). Confirm, or should only the owner withdraw issues? | confirm |
| R4 | The IVR service sends repeat callers to separate "high-pain" stages; which team answers them? | name the team |
| R5 | When the IVR can't look a caller up, a registered customer is handled as unregistered and no record is raised (ISS-SERVICE-68). Intended? | treat as a defect |
| R6 | Which team uses Wiom Hub's Network Diagnostics and Customer Chat tabs (filed as Wiom CX team, team UNKNOWN)? | Wiom CX team, if so |
| R7 | Which team does Wiom Hub's Netbox swap? | name the team |
| R8 | The inventory system is live in code, but System Terminology §8 lists warehouse inventory as dormant. Add it as a live system? | yes |
| R9 | A name for Quality OS's per-task score rows (the code's "ledger" clashes with the wallet's Ledger); "resolution score row" for now. | keep the plain description |
| R10 | Shifting drilldowns are left out of service (shifting is a shared hand-off with no folder). Confirm, or carry them in service until shifting has a folder? | confirm |
