# Questions for the owner

Batched during the run. **Blocking** questions are asked at once; the rest at phase boundaries. Answers are recorded
here with the date, then applied.

| # | Folder | Question | Blocking? | Raised | Answer |
|---|---|---|---|---|---|
| Q1 | recharge | The CSP's per-connection earning for an ISP renewal has no canonical term; code says "commission" (banned as a word for Bonus) and "incentive". What should folders call it? | No — authors use a plain description meanwhile | 2026-10-08 | **ISP renewal payout** (owner, 2026-10-08) |
| Q2 | booking, recharge | The free days of internet the install creates (14 days for some booking groups) have no canonical term; "Welcome offer" is the first-recharge reward. What should folders call them? | No | 2026-10-08 | **Extra internet days** (owner, 2026-10-08). Note: customer-java's `extra_internet_in_hours` is service-failure compensation, canonically "entitlement extension"; keep the two apart |
| Q3 | service | Who works a service task moved to the "PLATFORM" executor: the Wiom Ops team or the Wiom CX team? Code doesn't say. | No — written UNKNOWN meanwhile | 2026-10-08 | UNKNOWN for now (owner, 2026-10-08) |
| Q4 | booking | The happy code is the customer-to-Technician check at install. The terminology's **Handshake** ("a verified handover between two parties; banned: OTP check") seems to fit. Use "Handshake" for it? | No — authors use Handshake with the code identifier in the terminology file | 2026-10-08 | **Handshake** (owner, 2026-10-08) |
| Q5 | service | May "restore task" name only TAS's copy of a service task (Support Resolution OS holds the service task)? | No | 2026-10-08 | |
| Q6 | service | What does "CVS" (the connection check behind Resolve) stand for? The code's address reads "connection validation service". | No — written in full as the code suggests, flagged | 2026-10-08 | |
| Q7 | service | Which record service is live for service tasks: the legacy tickets service in the snapshot, or the newer ticket-service-java (not in the snapshot), or both? | No | 2026-10-08 | |
| Q8 | service | "Calling code" (the IVR PIN a customer uses to reach the executor) is proposed as a term. Accept? | No | 2026-10-08 | |
| Q9 | recharge | Is the payout on the install's first ISP renewal an "ISP renewal payout", or a separate "install payout"? | No | 2026-10-08 | Ownership ruled (owner, 2026-10-09): booking ends when the payout is triggered; verification and release are earnings' work; recharge owns only the ISP renewal proof review. The term stays open (`TERMINOLOGY-REVIEW.md` T13) |
| Q10 | recharge | Which is the canonical "Grace period": the customer backend's open-ended grace (before the day-15 pickup) or Customer Access Entitlement OS's short grace window (about 86 seconds as configured)? | No | 2026-10-08 | |
| Q11 | recharge | The terminology says plan validity starts on first ping; code starts it at activation and has no first-ping logic. Which governs the folder's wording? | No — folder states what code does | 2026-10-08 | |
| Q12 | recharge | Proposed terms: ISP renewal window, supply obligation, install payout, install proof, dominance pilot, portal run. Rule on each. | No | 2026-10-08 | |
| Q13 | recharge | Which teams own Wiom Hub's ISP proof review queue and its refund pages? (Written as "proof reviewer" and "customer records user" meanwhile.) | No | 2026-10-08 | **Wiom Ops team** reviews proofs; **Wiom CX team** handles refunds (owner, 2026-10-09) |
| Q14 | booking | Is the code's "G2" (address check plus connection request) the second canonical G1 check? | No | 2026-10-08 | |
| Q15 | booking | The 4-digit install code: the folder proposes "Handshake code" (the code behind the install Handshake). Accept? | No | 2026-10-08 | |
| Q16 | booking | Add "booking group" and the group family names (E, F, G, H, I, J…) as terms? They change the journey and the money model. | No | 2026-10-08 | |
| Q17 | booking | Is the canonical "Confirm" the customer's slot date confirmation? A "booking confirmed" message fires earlier, when the request goes to the CSP side. | No | 2026-10-08 | |
| Q18 | booking | Is "full-page push" the right expansion of FPN? | No | 2026-10-08 | |
| Q19 | booking | For zero-deposit booking groups (other than J2), how is the booking payment split between the booking fee and the first plan? Code doesn't settle it. | No | 2026-10-08 | The whole booking payment is the booking fee; the first plan is separate (owner, 2026-10-09) |
| Q20 | recharge | recharge-to-isp-renewal stopped without a pass under the stop rule (major leads 1 → 3 → 3; each round found screens nobody had read). After its final fix pass, run a fourth round (the rubric's maximum), or accept it as not passed with its leads fixed? | No — raised at the end | 2026-10-08 | Diagnose the agents' sessions first, evolve the skill, then one revise pass and one round for both recharge and booking (owner, 2026-10-09; run `2026-10-09-skill-evolution`) |

Terminology questions (Q5, Q6, Q8, Q9's term, Q10–Q12, Q14–Q18) moved to `context/_maintainer/TERMINOLOGY-REVIEW.md` on 2026-10-09 for a later review.
