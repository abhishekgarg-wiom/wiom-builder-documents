# Round 2 answers: recharge-to-isp-renewal (solving agent, 2026-10-10)

Abbreviations used for sources:
- **R-core**, **R-actions**, **R-life**, **R-step N**: `context/02-workflow-context/recharge-to-isp-renewal/00-core.md`, `01-actions.md`, `02-lifecycles.md`, `steps/0N-*.md`.
- **S-core**, **S-life**, **S-step N**: the sibling `service-task-to-resolution/` folder (frozen copy at commit cc4b7ad).
- **Guide**: `context/02-workflow-context/USING-WORKFLOW-CONTEXT.md`.
- **G00** Company Context, **G02** Strategic Tradeoffs, **G10** Systems Thinking, **G11** Customer OS Principles, **G12** CSP OS Principles, **G13** CSP Persona, **G14** Customer Persona, **G15** Evidence Principles.
- The interdependence context is not built (`03-interdependence-context/README.md`): every cross-workflow effect below that is not in a core §8 row is **unchecked**.

---

## P1. Technician sent on a restore task; the customer says the plan had already ended

### Checking the reporter's claims first

| Claim | What the folders show | Verdict |
|---|---|---|
| "Sent on a restore task because the internet had stopped" | A restore task is TAS's copy of a service task that Support Resolution OS creates from a legacy service record in the CSP queue (S-step 2 §1–2). The chat path has a plan-active gate that sends an expired customer to recharge with no record (S-step 1 §2 flow, "plan expired" branch; S-core §8 row "Out: recharge-to-isp-renewal"). The helpline path (IVR → Kapture half-record → legacy record) and the Wiom CX team's Kapture path pass **no** plan gate in the files (S-step 1 business branches). Intake reads customer access as enabled; blocked customers are not redirected (S-step 2 §3 "Customer access"). | True, and the plan can be over at the visit by three routes: the record came by helpline or Kapture; the plan ended between record and visit (deadline 4 working hours or 24 calendar hours, S-life Measures and clocks); or the chat gate passed because the status it reads still said live (the customer backend's server status reads "live" through the expiry day, R-step 5 §3; which status the booking service's gate reads is not in the files). |
| "The plan ended, so that is why the internet stopped" (the customer's and Technician's shared belief) | What actually stops a customer's internet at plan end is **UNKNOWN**: the customer backend tells the Netbox's session service only when a plan starts; no call at expiry was found; Customer Access Entitlement OS's block signal has no subscriber (R-step 5 §1, §3 "Internet"; R-core §7.7, §9). A connection PAUSED for a missed ISP renewal also "reads to the customer as supply down" and is routed to the same CSP as a restore task beside the open ISP renewal task (S-core §8 shared row; S-step 2 §3; R-core §8 shared row). | **Unverified.** The plan's end may be a coincidence and the outage real, or the cause may be the CSP's own missed ISP renewal. The design must not take either party's word as the cause. |
| "My task doesn't say what to do when the reason is the plan" | The live actions on a restore task are send to team, call, Resolve and start a swap (S-step 3 §1–2). A recharge-expired subtype exists, with a direct close and an unresolved close with ten reasons (including "connection inactive", "customer refused") in TAS, but **no live app sends either**; such tasks resolve through Resolve like the rest (S-step 4 business branches; S-life Restore task rows "direct close", "unresolved close"). The restore task record holds deadline, named Technician, urgency, check results, resolver, unread count; no plan state (S-life Restore task intro). | True. |
| "Whichever I pick, my visit looks unresolved" | **Resolve**: resolves the service task whatever the connection check answers, records "system verified", scores the turnaround flag, completes the restore task (S-step 4 §2–3; ISS-SERVICE-01, -07). So to Quality OS it looks **resolved**, not unresolved. But the legacy record stays OPEN, nothing tells the customer, and no rating link follows (S-step 4 flow; S-core §7.1, §7.7). **Leave open**: the TAT breach signal fires at the deadline and the task counts in long-open after 48 hours; both feed the CSP's quality verdict and so bonus eligibility (S-life Measures and clocks; S-step 4 §3 "Money"). The Technician himself has nothing recorded either way (S-core §2). | Half wrong: Resolve looks resolved on the CSP's record but false on the customer's; leaving it open hurts the CSP's quality verdict. Neither records the truth ("no fault; plan ended"). |

### Q1. Where does this problem live?
- **Workflow step:** service-task-to-resolution step 1 (intake gates) and step 2 (routing reads access as enabled) create the visit; step 3/4 (the Technician's restore task and Resolve) is where it shows (S-step 1 §2; S-step 2 §3; S-step 3 §1; S-step 4 §1). On this folder's side, step 5 (expiry, grace and lapse) produces the plan end that the visit runs into (R-step 5 §1); R-core §4 journey has the shared hand-off to `restore-flow` and the "In" row for the recharge-expired service task (R-core §8).
- **Actor and action:** Technician, Technician's app: Resolve (S-step 3 action 3; S-step 4 action 1). Upstream actor: the customer, via chat, helpline or the Wiom CX team (S-step 1 §1).
- **Records:** Service task (Support Resolution OS) and Restore task (TAS) (S-life); the customer's plan rows, which have no status field (R-life intro, Measures and clocks); Customer status and the four computed statuses (R-life Customer status; R-core §7.9); Customer access (R-life), which intake ignores.

### Q2. Why does it happen?
1. **The plan gate exists in one channel at one moment.** Only chat checks plan-active, once, at intake (S-step 1 §3 gate order; S-core §7.5). Helpline and Kapture records skip it; a plan that ends after the record is raised is never re-checked.
2. **Four "paid?" answers and no owner named.** The customer backend computes wallet-policy, active-plan, customer-state and app status differently; the stored status lags and is never set back to PAID (R-core §7.9; R-life Customer status). The server status says "live" through the expiry day (R-step 5 §3). Any gate is only as good as the status it reads, and step 5 §5 says a new rule must name which one.
3. **The cause of "no internet" at plan end is unknown to everyone.** Nothing read switches internet off at expiry (R-core §7.7). So the Technician, the customer and the CSP cannot tell plan cause from equipment cause, and nobody is given evidence (ping, data use) that would tell them (R-actions Wiom CX team: network diagnostics is the only service evidence, on Wiom Hub, not in the field).
4. **The restore task has no governed "no fault: plan ended" outcome.** The recharge-expired close exists and is excluded from scoring, but no app sends it (S-step 4 business branches; S-life Measures and clocks "the three direct-close subtypes are excluded"). The only live exit is Resolve, which records a fix that did not happen.
5. **The customer is never told the plan end or days left.** No screen shows the current plan end, days left or a grace countdown (R-actions Customer intro; R-core §7.8). A customer who loses internet at plan end has every reason to report a fault rather than recharge.
6. **Incentives:** the CSP is scored on turnaround and long-open, so the rational move is Resolve (S-step 3 §4 lever "one-tap accept and resolve"; S-step 4 §3). The Technician's own stake is nil (₹20 shown, never paid; S-step 4 §3).

### Q4. What else moves if I change it?
- **Service task / restore task / Quality OS:** any new close or redirect changes the resolution-timeliness and long-open denominators (S-life Measures and clocks). The recharge-expired subtype is already excluded from both, so routing these cases into it moves them **out** of CSP scoring, which is correct only if the cause is verified.
- **Legacy service record and Kapture:** a CSP-side close never reaches the legacy record today (S-core §7.1); a new close inherits that gap unless it also tells the customer.
- **Customer side:** a recharge prompt in place of a visit leads into R-step 2 (recharge), R-step 4 (recharge reaches the CSP platform). If the connection is PAUSED, the recharge raises a reactive ISP renewal task, not service (R-life Customer access row "CAEO_STATE_BLOCKED → CAEO_STATE_BLOCKED_BY_SUPPLY, recharge confirmed"; R-step 8 "No customer entitlement left at the pause").
- **Netbox recovery:** if the plan is 15+ days past end, the connection is PENDING_DEACTIVATION and a pickup is running (R-step 5 §1); a visit then meets a pickup case (netbox-recovery; not opened, **unchecked**).
- **CSP ISP renewal:** a PAUSED connection's open ISP renewal task sits with the same CSP and nothing links it to the restore task (S-core §8; R-core §8). Any "cause" shown on the restore task should name a pause too.

### Q10. Is this the right place to intervene?
The problem shows at the Technician's Resolve (S-step 4) but starts upstream twice: (a) at intake, which dispatches a field visit without checking the plan in two of three channels and never re-checks it (S-step 1, S-step 2); (b) further upstream at R-step 5, where the customer is not told the plan has ended and so reports a fault (R-core §7.8). Improving the Technician's step alone (a better close button) still spends the visit. Removing the need for the visit (a system plan check before dispatch, and again before the Technician goes) is the stronger move, with the field close kept as the fallback for plans that end after dispatch. This is an **information flow** and **rules** problem in G10's terms (G10 §2 "someone acts against their own interest… information flows"; "everyone follows the rules and the outcome is wrong… rules"): the Technician and the CSP follow the only rule they have (Resolve), and the outcome is false.

### Q3. What can change, and what can't?
- **Can't:** the CSP collects no payment and does not enforce it (G00 §5 hard boundary, §7; G12 F2 "they never enforce payment"; G13 §6.5 never design a surface that eases collecting Wiom payment). So no design may make the Technician's close depend on the customer recharging, or have the Technician sell or collect the recharge.
- **Can't:** treat "not recharged" as a flag against the customer (G11 §7 "They have not recharged, so flag them. No."); attribution must come from evidence, and unknown defaults to the customer blameless (G11 C4).
- **Can't:** "the ticket is closed, so it is fixed" (G11 §7) — a Resolve is not evidence of restoration, so the current workaround is already against a settled position.
- **Can:** add a system check and a governed close; G12 §3 "Discretion is a design signal" and §11.4 — a case that needs the Technician's judgement at run time to come out fair means the rule is wrong.
- **Settled tradeoff touched:** "the customer belongs to Wiom" (G02 §2): Wiom holds the payment conversation; the Technician can at most say "Wiom will message you".

### Options
| # | Option | Where in the journey | What changes |
|---|---|---|---|
| 1 | **Remove the visit: one plan check before any dispatch, in every channel** | Moves the chat-only gate to Support Resolution OS intake (S-step 2), so helpline and Kapture records pass it too | At intake, Support Resolution OS asks the customer backend, by one named status computation, whether the plan has ended. If ended: no restore task; the service task ends in the recharge-expired subtype (already excluded from scoring); Wiom messages the customer to recharge, and that a fault check follows if internet does not return after the recharge (the existing "recharge done but no internet" subtype, 4 working hours). |
| 2 | **Intervene upstream at R-step 5: tell the customer the plan ended** | R-step 5 / customer app banner and expiry messages | The banner and expiry messages state the plan end and that internet stops with it; the helpline's IVR reads the same before raising a record. Fewer faults raised for plan reasons. Rests on the UNKNOWN of whether plan end really cuts internet. |
| 3 | **Fix the Technician's step: a governed "plan ended, no fault found" close** | S-step 3/4 | Show "Plan ended on <date>" (from the customer backend) on the restore task card before the visit; wire the existing recharge-expired direct close into both apps, accepted only when the system confirms the plan ended (not on the Technician's word); Wiom, not the Technician, messages the customer. |
| 4 | **Re-check at the moment of work** | S-step 3, when the task is accepted or named to a Technician | TAS re-reads plan status at accept/naming; if the plan has ended since intake, the card turns to "Plan ended — no visit needed" and the task moves to option 3's close by the system, with the customer messaged. |

### Recommendation: options 1 + 3 (with 4 as the same check reused), gated on evidence, not on the plan date alone
**Rules.**
- One owner for "has the plan ended": the customer backend's plan rows, read through **one named computation** (the implementation stage picks it; the wallet-policy status counts queued plans and is what the lapse check reads, R-step 5 §3, so it is the obvious candidate). Never the stored Customer status.
- A case counts as "plan ended, no fault" only when **both** hold: the plan has ended per that computation, **and** evidence does not point to equipment (the Netbox's latest ping from router outage detection is recent; the S-step 1 ping gate already reads it). If the plan ended but the Netbox is not pinging, the case is still a possible fault: keep the visit, show "plan also ended" on the card, and score it normally. This keeps attribution evidence-based (G11 C4) and covers the UNKNOWN of what plan end does to service.
- At intake (all channels): plan ended + Netbox pinging → no restore task; service task ends as the recharge-expired subtype (excluded from scoring; S-life Measures and clocks). At accept or naming (option 4), the same check runs again.
- At the visit: the Technician's app shows the plan state; a new "plan ended, no fault found" close is offered **only** when the system check passes at that moment; it closes as the recharge-expired direct close (exists in TAS; S-life Restore task row) and is excluded from scoring. If the check fails, the Technician has Resolve or swap as today.
- The Technician never asks for payment and his close never waits on a recharge.

**States.** No new state: reuse the recharge-expired subtype and TAS's existing direct close (Restore task: ACCEPTED, ASSIGNED_TECHNICIAN, IN_PROGRESS → COMPLETED; Service task: ASSIGNED, ESCALATED → RESOLVED, excluded from scoring). Note one gap: TAS's direct close does not accept PENDING_ACCEPTANCE (S-life Restore task row), so the intake-side variant needs Support Resolution OS to end the service task without a restore task (a design question for the implementation stage; the "unresolved close" to UNRESOLVABLE is the other existing end, but it is meant for non-fixes).

**Information flow.**
- Customer: Wiom's message orchestrator sends "your plan ended on <date>; recharge to continue; if internet does not return within <setting> after recharging, reply and we will send someone" (wording for the design lane; the timing is a setting, not a number here). The legacy record must be closed with the same reason so the customer and the Wiom CX team see the same end (closing the S-core §7.1 gap for this path at least).
- CSP and Technician: the card shows plan state and, if the connection is PAUSED, "ISP renewal pending for this connection" so the CSP sees the restore task and the ISP renewal task are the same problem (S-core §8 shared row).

**Money.** None directly. Indirect: these cases leave CSP scoring (correctly, once verified); the CSP stops losing quality for cases it could not fix. No payout to the Technician exists to change.

**Who does what.** Support Resolution OS and TAS run the check; Wiom (messages) owns the recharge conversation; the Technician closes with a system-backed reason or works the fault.

**Q4 for the recommendation:** moves Quality OS denominators (fewer CSP-scored tasks), the legacy record close path, customer messages (message orchestrator), and adds a read dependency from Support Resolution OS/TAS onto the customer backend and router outage detection. Cross-workflow: a recharge prompted here enters R-step 2 → R-step 4; on a PAUSED connection it raises a reactive ISP renewal task (R-life Customer access); on a PENDING_DEACTIVATION connection it rescues (R-core §8 netbox-recovery row). Effects on netbox-recovery and on Quality OS beyond the denominators are **unchecked**.

**Q7 cost and shifted burden.** Build: a status read at intake and at accept, an app button wired to an existing TAS close, one message template, a legacy-record close. Moderate. Running: one read per service task. Shifted burden: removes wasted Technician trips (the CSP's cost) and the CSP's quality hit; moves the recharge conversation to Wiom's messages, where it belongs (G02 §2). New burden: the Wiom CX team will get calls from customers turned away who believe they have a fault — bounded by the ping condition and the "reply if not back after recharge" path. Fits G02 §9 automation over headcount.

**Q8 outside the normal case, and who holds it.**
- **Paid but lost recharge** (R-step 2 exit "captured but lost"; R-core §7.3): the system says ended, the customer says paid. The gate would wrongly turn a paying customer away. Rule: if a payment exists in the last <setting> with no plan, the gate must not fire; the case goes to the Wiom CX team (owner of plan and billing, R-actions Wiom CX team). Implementation stage must confirm how a lost recharge looks in the customer backend (R-actions "view payment history" builds a projected bill period for it).
- **Recharge during the visit:** plan starts now (R-step 2 §3); if internet returns, the Technician closes as recharge-done; if not, it is now a real fault on a paying customer (Resolve or swap; existing subtype "recharge done but no internet").
- **Connection PAUSED for a missed ISP renewal:** the plan check may pass (customer has days) and the visit happens, but the cause is the CSP's ISP renewal. Show the pause on the card; do not offer the plan close. Whether a pause cuts service is UNKNOWN (R-step 8 §7).
- **Plan ended and Netbox not pinging:** stays a visit, scored normally, card shows both facts.
- **Connection PENDING_DEACTIVATION (day-15 lapse passed):** pickup in progress; the service task should not dispatch a repair; hand to netbox-recovery (not opened, **unchecked**).
- **Queued plan / autopay pending:** the named computation must count queued plans (wallet-policy does, R-step 5 §3); an autopay debit 37 hours before the end (R-life Measures and clocks) may land late.
- **Abuse:** a CSP trying to close real faults as "plan ended" is blocked because the close needs the system check, not the Technician's word (avoids ISS-SERVICE-01).
- **Check unavailable:** fail open (dispatch as today); never fail closed onto the customer.

**Q5 issues touched and how the design avoids leaning on them.**
- ISS-SERVICE-01 / ISS-SERVICE-07 (Resolve on the CSP's word; every close labelled system verified; S-step 4 §6): the new close is gated by a real system check, and scoring exclusion rests on that check, not on the label.
- ISS-SERVICE-02 / ISS-SERVICE-09 (intake and closure routes accept any caller; S-step 2 §6, S-step 1 §6): the design adds no money-moving route and does not trust a caller to assert "plan ended"; the check is read server-side.
- ISS-RECHARGE-33 (customer backend checks no caller on plan routes; R-step 2 §6, R-step 5 §6): the design only reads plan state and grants no plan.
- The four status computations precedent (R-step 5 §5): the rule names one.
- R-core §7.7 / R-step 5 §7 (what stops internet is unknown): the design does not rely on "plan ended ⇒ no internet"; it pairs it with a ping.

### Q6. How would we know it worked?
- Share of restore tasks where the customer's plan had ended before task creation, and before the Technician's Resolve (join restore tasks to plan rows by account and time).
- Count of restore tasks closed as recharge-expired vs Resolved; repeat records from the same customer within 7 days of a close.
- Recharge within a few days after a "plan ended" redirect, and the share then raising "recharge done but no internet".
- CSP quality: resolution-timeliness and long-open before and after (Quality OS), split by whether the plan had ended (G15 E3: split before explaining).

### Q9. Known and assumed
- **Known (from code, per the folders):** chat-only plan gate; intake ignores access; recharge-expired close exists but is not sent; Resolve resolves on the CSP's word; nothing read cuts internet at plan end.
- **The assumption that could overturn it:** *that a customer whose plan has ended actually loses internet while the Netbox keeps pinging* (that plan end is the cause). If service continues after plan end (nothing found that cuts it, R-step 5 §3), "plan ended" cases are real faults that coincide with expiry, and redirecting them would turn away customers with genuine faults. Second assumption: that most of these visits come from helpline/Kapture or from plans ending after intake (decides whether intake or accept-time is the better check).
- **Data queries to test it (no data access; to run):**
  1. For connections whose plan ended with no recharge, daily data use from the data-usage aggregator for the 3 days before and after the plan end: does use drop to near zero at the end? (`data-usage-aggregator` per Netbox network × plan rows' latest end.)
  2. Restore tasks in the last 90 days: join the service task's intake time and the restore task's resolve time to the customer's latest plan end (plan rows); count where plan end < intake, intake < plan end < resolve; split by intake channel (chat, helpline, Kapture) and by subtype.
  3. For those tasks, the Netbox's last ping at intake (router outage detection) and the connection check result at Resolve.
  4. For those tasks, Connection state at intake (ACTIVE, PAUSED, PENDING_DEACTIVATION) from Connection Lifecycle OS.
  5. Which status the booking service's plan-active gate reads (code question for the implementation stage) and how many chat records were created on the plan's expiry day.

### Questions for a person, and what implementation must confirm
- Person (owner): does plan end cut service, and how (network owners, R-core §9)? Should a customer with a dead Netbox and an ended plan get a visit before recharging (a rule decision on whether repair waits on payment; G11 C4 says unknown attribution defaults to the customer)?
- Implementation: which status the chat gate reads; whether Support Resolution OS can end a service task in the recharge-expired subtype without a restore task; whether TAS's direct close can be reached from the Technician's app safely (the CSP gateway passes any action name through, S-life Restore task row — must not widen that); whether the legacy record can be closed from this path.

### FACTS RELIED ON
1. Chat intake has a plan-active gate; expired → recharge prompt, no record — S-step 1 §2 flow and business branches; S-core §8 row 1.
2. Helpline and Kapture records reach the CSP queue with no plan gate mentioned — S-step 1 business branches ("Wiom CX team logs it in Kapture", "Helpline call").
3. Intake takes the newest connection in any state and reads access as enabled; a PAUSED connection becomes a restore task beside the ISP renewal task — S-step 2 §3; S-core §7.5, §8 shared row; R-core §8 shared row.
4. Restore task live actions: send to team, call, Resolve, swap; start work, diagnose, escalate, customer check not live — S-step 3 §1–3.
5. Recharge-expired subtype has a direct close and an unresolved close in TAS, no live app sends them; excluded from scoring — S-step 4 business branches; S-life Restore task rows; S-life Measures and clocks.
6. Resolve resolves whatever the check says; labelled system verified; turnaround flag scored — S-step 4 §2–3, §6.
7. CSP resolve does not move the legacy record or tell the customer — S-step 4 §1, flow; S-core §7.1.
8. TAT breach signal and long-open (48 h) feed the quality verdict and bonus eligibility — S-life Measures and clocks; S-step 4 §3.
9. Deadlines: 4 working hours for no internet; 24 calendar hours for recharge expired and others — S-life Measures and clocks.
10. Nothing read cuts internet at expiry; the block signal has no subscriber — R-step 5 §1, §3; R-core §7.7, §9.
11. Server status reads live through expiry day, grace after with no end — R-step 5 §3; R-actions Customer "Chat: read the status banner".
12. Four status computations; stored status lags; new rules must name one — R-core §7.9; R-life Customer status; R-step 5 §5.
13. No customer screen shows plan end or days left — R-actions Customer intro; R-core §7.8.
14. Wallet-policy status counts queued plans and is what the lapse check reads — R-step 5 §3.
15. Recharge after the end starts now; recharge while PAUSED raises a reactive ISP renewal task — R-step 2 §3; R-life Customer access row "CAEO_STATE_BLOCKED → CAEO_STATE_BLOCKED_BY_SUPPLY".
16. A captured recharge can be lost in the customer backend with nobody told; payment history projects a bill period for it — R-step 2 §1 exits; R-actions Customer "view payment history".
17. The Technician has nothing recorded; ₹20 shown, not paid — S-core §2; S-step 4 §3.
18. Ping gate reads the Netbox's last ping (10 minutes) from router outage detection — S-step 1 §2–3.
19. Network diagnostics (daily data use, ping) exists on Wiom Hub — R-actions Wiom CX team "view network diagnostics".

### Files read for P1
Guide; R-core (full); R-actions (full, Technician and Customer sections used); R-life (Customer status, Timeline event, Customer access, Connection copy, Supply obligation, Connection, Measures and clocks); R-step 5 (router-adjacent: expiry), R-step 2 (gap: what a recharge after the end does), R-step 8 (gap: what a pause does and whether a reactive task follows); S-core (full); S-step 1, S-step 2 (router: "a customer with a lapsed plan still raises tasks"), S-step 3 (gap: which actions the Technician has), S-step 4 (gap: what Resolve and leaving open do); S-life (Service task, Assignment, Swap mirror, Restore task, Connection, Measures and clocks — Service task and Restore task read because the router names them for the crossing part); global G00, G02, G10, G11, G12, G13, G15; `03-interdependence-context/README.md`.

---
## P2. CSP Admin: an ISP renewal fails mid-batch for low ISP wallet balance; the owner is unreachable

### Checking the reporter's claims first

| Claim | What the folder shows | Verdict |
|---|---|---|
| "One of them won't go through because there isn't enough money with the ISP" | Wiom sees a low ISP wallet balance **only on the automation flow**: Portal run: PROCESSING → PARTNER_ACTION_REQUIRED, ISP renewal payout claim: IN_PROGRESS → FAILED, and a low-balance screen showing the portal, the login name, the customer and a tick, "Yes, I have recharged" (R-step 7 business branches; R-actions CSP owner "run automation", "fix it and run again"; R-life Portal run). On the manual claim flow the renewal happens on the ISP portal outside Wiom and Wiom learns nothing (R-step 7 §2 manual flow, action 1). Which CSPs are on automation is UNKNOWN; the default is manual and no code writes the setting (R-actions CSP owner intro; R-step 7 §4, §7). | True if this CSP is on the automation flow; if it is on the manual flow, the failure happened on the ISP portal and the Wiom app knows nothing of it. |
| "Partway through the batch" | Automation runs **one connection at a time** (R-step 7 §3 "Automation"). The "batch" is the home feed batch card and the list (R-step 6 action 6). A low-balance failure on one row does not stop any other row. On the manual flow, the batch is the **claim**: one refused connection fails the whole claim (R-step 7 §3 "The batch"), but a refusal comes from the Renewal Validator's checks, never from a balance. | Partly wrong: nothing in Wiom stops the rest. But other rows on the **same portal** draw on the same ISP wallet, so they will likely hit the same failure (inferred, not in the folder). |
| "The money and the login are his, not mine" | The CSP pays its ISP from its own ISP portal wallet (R-step 7 §3 "Money"; R-core §1, §7.6). The portal login is a CSP-saved login in recharge automation (R-life terminology "saved ISP portal login"). The ISP renewal screens check no role; Manager Plus and Manager can run automation with the owner's saved login (R-actions Admin intro). Admin authority: money in yes; withdrawals, bank setup and exit owner only (G13 §4). | True. Wiom's apps let the Admin use the owner's login; topping up the ISP wallet is outside Wiom entirely, and Wiom has no rule on it. |
| "I don't know whether to continue or stop" | The low-balance screen offers only "Yes, I have recharged", which starts a new run (R-actions "fix it and run again"). No screen says what happens if he does nothing, or when. The task's countdown is a two-working-hour advisory that moves nothing (R-step 6 §3; R-actions "open the ISP renewal list"); the real deadline is the ISP renewal window end, 48 hours after the warning (R-step 6 §1, §3). | True: the app gives no guidance and shows a false deadline. |
| "I'm the one who will have to explain it to him" | Nothing tells the owner about a failed portal run: the new-task push goes to Owner, Manager Plus and Manager; the payout-credited push to Owner and Manager Plus only (R-actions CSP owner "Push: read a new ISP renewal task"). The list's "low balance" pill reads data only a test mode fills, so it never shows (R-actions "open the ISP renewal list"). Nothing records which Admin claimed or ran anything; no screen shows an Admin his own past ISP renewals (R-actions Admin). | True: the owner has no signal, and the Admin has no record to show him. |

### Q1. Where does this problem live?
- **Step:** R-step 7 (the CSP renews the ISP plan and claims), automation flow, the low-balance branch; it lands in R-step 8 if the window runs out (R-step 7 §1 "Exit, not claimed"; R-step 8 §1 "Entry, missed").
- **Actor and action:** Admin (Manager Plus or Manager) — CSP app: run automation on a connection → low-balance screen → CSP app: fix it and run again (R-actions Admin; CSP owner rows).
- **Records:** Portal run (PROCESSING → PARTNER_ACTION_REQUIRED, sub-status wallet balance too low; R-life Portal run); ISP renewal payout claim (IN_PROGRESS → FAILED; R-life); ISP renewal task stays ACTION_REQUIRED (R-life ISP renewal task); downstream Connection (ACTIVE → PAUSED at window end, if a sweep runs) and Customer access → CAEO_STATE_BLOCKED_BY_SUPPLY (R-life Connection, Customer access).

### Q2. Why does it happen?
1. **The ISP wallet sits outside Wiom and outside the Admin's authority, but the app hands the Admin the action anyway.** Delegated operations, undelegated consequence (G13 §4). The app treats a CSP as one person: no role check on the ISP renewal screens (R-actions Admin).
2. **The failure is routed to the wrong person.** The only signal goes to whoever tapped run; nothing reaches the owner, who controls the wallet (R-actions CSP owner push rows; the low-balance pill never shows).
3. **The app gives a false clock and no consequence.** The two-working-hour countdown moves nothing; the window end is not shown; nothing says what happens if the row waits (R-step 6 §3; R-actions "open the ISP renewal list"). An Admin cannot judge "stop or continue" without the real deadline.
4. **Per-row retries only.** The fix is a per-connection tick; there is no per-portal "topped up, re-run the waiting ones" (R-actions "fix it and run again"; R-step 7 §3 "one connection at a time").
5. **No record of who did what.** Nothing records which Admin ran or claimed; the wallet shows paid credits only (R-actions Admin; CSP owner "view ISP renewal payouts in the wallet"). The Admin's "what will I tell the owner" (G13 §5 row 6) has no answer on screen.
6. **Two flows.** On the manual flow none of this is visible; the Admin might be tempted to mark the stuck one done with the others, and the claim pays on his word (R-step 7 §6 ISS-RECHARGE-07; R-actions "mark ISP renewals done").

### Q4. What else moves if I change it?
- **If the row waits past the window end** (and a sweep runs): Connection: ACTIVE → PAUSED; Customer access → CAEO_STATE_BLOCKED_BY_SUPPLY; a reactive Supply obligation and the same or a new ISP renewal task if the customer still has days (R-step 8 §2; R-life Connection, Supply obligation). A late claim after the task's claim window writes a window already over, so the next sweep pauses again (R-step 7 §3 "The new window"; R-step 8 "Late success", `inferred`).
- **Service side:** a paused connection reads to the customer as supply down and becomes a restore task for the same CSP (R-core §8 shared row; S-core §8) — **unchecked** beyond those rows.
- **Money:** the ISP renewal payout follows the confirmation, credited to the CSP named in the claim (R-step 8 §3); a missed window loses it until a later claim. The Bonus count moves with each credit (earnings; no folder, **unchecked**).
- **Notifications:** a new owner-facing message is a new CSP notification service event (R-core §3 systems map: TAS → CSP notification service → CSP app).
- **Automation:** anything that re-runs portal runs touches recharge automation's portal login lookup and the bypass success (R-step 7 §6).

### Q10. Is this the right place to intervene?
The symptom is at the low-balance screen (R-step 7), but the cause is upstream at R-step 6: the owner learns that N ISP renewals are due on a portal only through the same task push the Admin gets, with no sense of what wallet balance that needs, and delegates before funding (R-step 6 action 5; R-core §7.8). Two interventions are needed at two places: route the failure to the person who controls the wallet (R-step 7), and give the owner the due list per portal early enough to fund it (R-step 6). In G10's terms this is **information flows** (G10 §4: the person who can act — the owner — cannot see the consequence) rather than rules; Wiom cannot and should not make a rule about who inside the CSP's business may spend the CSP's ISP money (G00 §1 "Not an ISP… the CSP holds its own ISP relationship"; G00 §5 platform test). Removing the step (Wiom paying the ISP) crosses the platform hard limit (Q3).

### Q3. What can change, and what can't?
- **Can't (hard limit, platform test):** Wiom must not hold the ISP relationship or fund the CSP's ISP wallet (G00 §5 test 3; G00 §1 "Not an ISP"; G02 §1). So "Wiom tops up / advances the ISP wallet" is out, and so is Wiom deciding the Admin may top up.
- **Can't:** move exposure onto the CSP for what it does not control (G12 P4 "Risk follows control") — the reverse holds here: the ISP wallet is the CSP's control, so its risk stays the CSP's; Wiom's duty is clarity.
- **Must hold (CSP gate, G12 §2):** standing — an Admin left explaining to his owner with nothing in writing fails S1 "never left looking small" and E2 "no panic" (G12 §7); E3 "less to keep track of" — one tick per portal, not per row.
- **Must hold (persona, G13 §6):** "Answer the money fear before he goes looking for it"; "never show an affordance he cannot use" — the Admin should not be shown a "top up" action he has no authority for; "say which shape a decision serves" — the admin shape is **provisional** (G13 §4 evidence note), and this design leans on it.
- **Must not:** expose customer names or phones further through the feed (R-step 6 §6 ISS-RECHARGE-05; G12 P8 "they see their own work… not customer names").

### Options
| # | Option | Where | What changes |
|---|---|---|---|
| 1 | **Route the failure to the owner and tell the Admin what happens next** | R-step 7, the low-balance branch | The row reads "Waiting for ISP wallet top-up on <portal>" with the real window end, not a red failure. The Admin's screen says the rest of the list is unaffected, that other connections on <portal> will need the same top-up, and that the top-up is the owner's. The Owner (and Manager Plus) gets a push and a home feed item: "ISP wallet on <portal> too low; N ISP renewals waiting; earliest window ends <date>". Each run records who started it. |
| 2 | **Merge the retries: one "topped up" per portal** | R-step 7, fix and run again | After a top-up, the owner or Admin taps "I have topped up <portal>" once; the waiting rows on that portal are re-run one after another (each still a normal run, nothing auto-collected). Replaces N per-row ticks. |
| 3 | **Intervene upstream at R-step 6: a due-list per portal for the owner** | R-step 6, when tasks are raised | The owner sees "N ISP renewals due on <portal> by <date>" when the warning sweep raises the tasks (48 hours ahead), so he funds the wallet before handing the batch to an Admin. Counts and dates only, no customer data. |
| 4 | **Remove the step: Wiom pays the ISP** | R-step 7 | Wiom funds ISP renewals and nets them from the payout. **Rejected:** crosses the platform hard limit (Q3). Recorded as an escalation only, not a recommendation (G10 §5). |
| 5 | **Owner-set delegation in the app** ("Admins may top up the ISP wallet") | CSP app settings | Rejected: the ISP wallet top-up is not a Wiom action, so a Wiom permission would show an affordance nobody can use from Wiom (G13 §6.3) and pretend to govern the CSP's own money. |

### Recommendation: option 1 now, with option 3 as its upstream half; option 2 only after the ownership-check hazard is fixed
**Rules.**
- A low-balance failure is a **waiting** condition owned by the CSP owner, not an Admin error. The connection stays the CSP's task until its window end; there is no new deadline and no penalty beyond today's (a missed window pauses the connection, R-step 8).
- The Admin continues the rest of the list by default. The app says so; it never asks him to stop the batch.
- Wiom states no rule on who inside the CSP may top up the ISP wallet; it shows both people the same facts.
- Option 2's per-portal re-run is deferred until automation checks that the task and the portal login belong to the caller's CSP (ISS-RECHARGE-06), and must never auto-collect (ISS-RECHARGE-54).

**States.** None new. Portal run: PARTNER_ACTION_REQUIRED and ISP renewal payout claim: FAILED already carry this; the change is in what is shown and to whom. The sub-status "wallet balance too low" (R-life Portal run; terminology `INSUFFICIENT_WALLET_BALANCE`) is the trigger.

**Information flow.**
- Admin's screen: "The ISP wallet on <portal> is too low. This is for the owner to top up. The other connections in your list carry on. This connection is safe until <window end>; after that it pauses until renewed." Plus the existing tick for when it has been topped up.
- Owner (and Manager Plus, who holds the wallet drawer; R-actions Admin): a push and a feed item with the portal, the count waiting and the earliest window end. No customer names or phones (ISS-RECHARGE-05).
- Both: each portal run records which member started it; the Admin can see "runs I started today: done / waiting / failed" — an answer to "what will I tell the owner" (G13 §5 row 6), and the first record that tells owner and Admin apart (R-actions Admin "nothing records which Admin claimed").
- Upstream (option 3): when tasks are raised, the owner's feed shows "N due on <portal> by <date>".
- Remove the false two-working-hour countdown from these cards, or replace it with the window end (R-step 6 §3).

**Money.** Unchanged: the CSP pays the ISP; Wiom pays the ISP renewal payout on confirmation (R-step 7 §3, R-step 8 §3).

**Who does what.** Admin: runs the list, leaves waiting rows. Owner: tops up, taps once (or the Admin does after being told). Wiom: tells both, records who ran what.

**Q7 cost and shifted burden.** Build: a notification event on a sub-status that already exists, copy on one screen, a run-by-member field, a feed item; option 3 is a count per portal from open tasks. Low to moderate. Running: negligible. Shifted burden: takes the "explain to the owner" burden off the Admin and the discovery burden off the owner; adds one more push for the owner (watch E3 "less to keep track of": one item per portal, not per connection). No cost moves onto Wiom's staff.

**Q8 outside the normal case, and who holds it.**
- **Owner unreachable past the window end:** the connection pauses (if sweeps run), a reactive task follows if the customer has days (R-step 8). Once the owner tops up, a run then collect still confirms, but a claim after the claim window writes a window already over and the next sweep pauses again (R-step 7 §3) — a defect the implementation stage must look at before this case is common; the design does not rely on the late path.
- **Admin tops up from his own money:** outside Wiom; the payout goes to the CSP named in the claim, never to the Admin (R-actions Admin). Wiom stays silent on reimbursement.
- **Manual-flow CSPs:** none of this is visible to Wiom. The only lever is copy on the manual "mark done" screen ("Select only the connections you have renewed; the rest stay until <window end>") and the upstream due-list. A manual claim for an unrenewed connection still pays on the CSP's word (ISS-RECHARGE-07); this design does not fix that and must not make the claim easier.
- **Same portal, other connections:** they fail too; the per-portal message counts them so the Admin is not surprised N times.
- **After top-up, a different failure** (no plan selected, subscriber suspended, technical issue): today's screens apply; the technical-issue screen's promise that Wiom will finish it is false (R-actions "run automation") — out of scope, but the owner message must not repeat that promise.
- **Customer's days end before the top-up:** on the proactive path the obligation dissolves only if the expiry poll runs (R-step 5 §2, ISS-RECHARGE-09); the task may stay open for a customer who left (R-step 6 business branches). The waiting row should drop if the task resolves.
- **CSP exiting or suspended:** still gets tasks (R-step 6 business branches); the owner message would still go out. **Unchecked** across exit workflows.

**Q5 issues touched and how the design avoids leaning on them.**
- ISS-RECHARGE-54 (a run that renewed nothing can be a success and be paid; must not add retries or auto-collect on top; R-step 7 §6): option 1 adds no retry or collect; option 2 is deferred and never auto-collects.
- ISS-RECHARGE-06 (automation runs any task on any CSP's saved portal; must not widen automation before ownership checks): option 1 does not widen automation; option 2 waits for the check.
- ISS-RECHARGE-05 (task list open to any token holder; must not add customer data to the feed): the owner item carries counts and dates only.
- ISS-RECHARGE-07 (manual claim pays on the CSP's word): the design adds no claim path.
- ISS-RECHARGE-09 (sweeps accept any caller; must not depend on who calls them): the window end shown is the stored window, not a sweep's timing; whether the pause actually happens is still UNKNOWN (R-step 8 §7).

### Q6. How would we know it worked?
- Time from a low-balance failure to the next successful run on the same portal, before and after.
- Share of low-balance failures followed by a confirmed ISP renewal before the window end; share that end in a pause.
- Pauses (Connection: ACTIVE → PAUSED, pause reason window expired) on connections that had a low-balance failure in the same window.
- Count of runs started per member role (owner vs Admin), once the run-by field exists.

### Q9. Known and assumed
- **Known:** low balance is visible only on automation; runs are per connection; nothing tells the owner; the countdown is advisory; the window end decides the pause.
- **The assumption that could overturn it:** *that this CSP — and enough CSPs — are on the automation flow.* The default is manual, no code writes the setting, and who is on automation is UNKNOWN (R-actions CSP owner intro; R-step 7 §7). If almost nobody is on automation, Wiom never sees a low balance, the routed failure (option 1) helps almost nobody, and the problem is wholly off-platform: then the upstream due-list (option 3) and the manual-flow copy become the whole answer. A second assumption: that Admins rather than owners do most runs (the admin shape is provisional, G13 §4).
- **Data queries (to run):**
  1. CSP gateway: count of CSPs by `renewal_flow_type` (manual vs `AUTO_RECHARGE_FLOW`) and how many ISP renewal tasks each flow carries.
  2. Recharge automation: portal runs by sub-status in the last 90 days; share with `INSUFFICIENT_WALLET_BALANCE`; per CSP and portal, how many low-balance runs cluster within the same hour (the "batch" effect).
  3. For each low-balance run: the next run on the same task and its result; whether an *ISP renewal confirmed* followed before the window end (Renewal Validator windows); whether the connection paused.
  4. Who runs: the token's member role on run requests (if logged at the CSP gateway), to test the owner-vs-Admin split.
  5. Manual flow: tasks resolved by claim vs tasks that ran out the window, per CSP, to see how often a manual Admin leaves a connection unclaimed.

### Questions for a person, and what implementation must confirm
- Person: who should receive the owner message — Owner only, or Manager Plus too (they hold the wallet drawer)? Is Wiom content to show the Admin "this is for the owner" as plain fact, given the admin shape is provisional?
- Implementation: whether the portal run's sub-status reaches TAS and the CSP gateway in a form a notification can use; whether a run records the member who started it; whether the claim-after-claim-window defect (R-step 7 §3) needs fixing before late top-ups are encouraged.

### FACTS RELIED ON
1. Low ISP wallet balance → Portal run: PROCESSING → PARTNER_ACTION_REQUIRED; payout claim IN_PROGRESS → FAILED; tick starts a new run — R-step 7 business branches; R-life Portal run; R-actions "run automation", "fix it and run again".
2. Automation runs one connection at a time; app polls 2 minutes — R-step 7 §3.
3. The manual claim batch is one transaction; one refusal refuses all; refusals come from the Renewal Validator's checks — R-step 7 §1, §3.
4. On the manual flow the ISP renewal happens on the ISP portal outside Wiom — R-step 7 §2 action 1.
5. Flow per CSP: manual by default; no code writes automation; who is on it UNKNOWN — R-actions CSP owner intro; R-step 7 §4, §7.
6. The CSP pays the ISP from its own ISP portal wallet — R-step 7 §3; R-core §7.6.
7. ISP renewal screens check no role; nothing records which Admin claimed; payout goes to the CSP named — R-actions Admin.
8. New-task push to Owner, Manager Plus, Manager; payout push to Owner and Manager Plus only — R-actions CSP owner push row; R-step 6 action 5.
9. Low-balance pill reads test-mode data only and never shows; countdown moves nothing — R-actions "open the ISP renewal list"; R-step 6 §3.
10. Warning 48 hours before window end; claim window fixed at creation — R-step 6 §1, §3; R-life Measures and clocks.
11. Missed window → Connection ACTIVE → PAUSED, Customer access → CAEO_STATE_BLOCKED_BY_SUPPLY, reactive obligation if customer has days — R-step 8 §2; R-life Connection, Supply obligation.
12. A claim after the claim window writes a window already over; next sweep pauses again (`inferred`) — R-step 7 §3; R-step 8 "Late success".
13. Sweep caller UNKNOWN; whether pauses happen in prod UNKNOWN — R-step 6 action 1; R-step 8 §7.
14. Technical-issue screen promises Wiom will finish; nothing does — R-actions "run automation"; R-step 7 business branches.
15. Admin authority: money in yes, withdrawals/bank/exit owner only; admin shape provisional — G13 §4.

### Files read for P2
Guide; R-core (full); R-actions (CSP owner and Admin sections); R-life (Supply obligation, Connection, ISP renewal task, ISP renewal payout claim, ISP renewal task badge, Portal run, Measures and clocks); R-step 7 and R-step 8 (router: "automation renewed on the portal but… nothing was paid" and "a CSP or Admin cannot see which ISP renewals they did"), R-step 6 (upstream of step 7: how the task and its deadline reach the CSP); terminology file §2–§4 (portal run reasons, saved login, flow names); global G00, G02, G10, G12, G13, G15; `03-interdependence-context/README.md`. No sibling folder opened: the hand-off touched (a pause read as supply down) is covered by R-core §8 and S-core §8 rows already read for P1.

---
## P3. Wiom CX team: a customer wants money back on a plan they have used for a few days

### Checking the reporter's claims first

| Claim / belief | What the folder shows | Verdict |
|---|---|---|
| "I don't know if someone who has used part of a plan can get anything back at all" | The tool already refunds **by day**: amount = paid amount ÷ the plan's days × the days refunded; refund dates must lie inside the plan; payments no older than six months; one open request per payment (R-step 2 §3 "Refunds"; R-life Recharge refund request). The preview shows plan, eligible days, per-day amount, refund amount and percentage (R-actions Wiom CX team "refund a recharge"). | Mechanically yes: a part refund of unused days exists. **What the folder does not hold is any rule on *when* one is owed.** The "refund rules" lever is code only — six months, per-day amount, one open request — owned by Engineering (R-step 2 §4); a "refund scenario" is picked by the CX member, and what scenarios exist is not in the folder. The decision is left to the CX member's judgement. |
| "Or it has to run its full course once paid for" | Nothing in code forces that; nothing in code permits or forbids it either. The settled principle is G11 P3 "Their choice carries its own consequence": a short PayG plan walked away from does not by itself create something owed; "a long commitment is different". | A policy question with an answer in principle but no rule in the system. |
| "Promising money back that never comes" | Real. Approval saves APPROVED with Recharge refund payout: INITIATED **even when the refund message failed to send**; what the legacy payment service does with a refund message is UNKNOWN; the payout status moves to SUCCESS only when someone lists the Refund Requests queue (opening one request does not refresh it) (R-actions Wiom CX team "approve", "work the queue"; R-life Recharge refund payout; R-step 2 §7; R-core §9). On Plan & Billing the preview is computed from the **active** plan but the saved request from the **payment's own** plan, so the amount promised and the amount sent can differ (R-actions "refund a recharge"). | True, from three separate causes. |
| (unstated) "If refunded, the plan stops" | Approval changes no plan row and tells the CSP platform nothing: **the refunded days stay on both sides** (R-actions "approve"; R-life Recharge refund request PENDING → APPROVED "Also moves"; R-step 2 plan refund branch). | False: today a refund returns money and leaves the days running. |
| "Isn't what they expected" | The folder lists several ways a recharge differs from what the customer was shown: an offer's free days refused silently when the offer ended before capture; the success screen's "Plan: N days" leaves offer days out; the offer bill's range leaves out free days; the coupon message is "mostly untrue" and a coupon chosen on My Coupons is not carried to the bill; a paid recharge lost before it made a plan; a connection paused while the customer pays (R-actions Customer rows "open plans", "pick a plan and see the bill", "pay", "read the recharge messages"; R-step 2 business branches; R-core §1 "Failing looks like"). | The complaint may be a Wiom mismatch (owed) or a preference (not owed). The CX member has no prompt to tell which. |

### Q1. Where does this problem live?
- **Step:** R-step 2, the plan refund branch (R-step 2 §2 business branches; R-core §4 "plan refund → Refund raised and decided, plan stays").
- **Actor and actions:** Wiom CX team — Wiom Hub: view plan and billing → refund a recharge → (the queue) approve or reject (R-actions Wiom CX team).
- **Records:** Recharge refund request (new → PENDING → APPROVED or REJECTED) and Recharge refund payout (INITIATED → SUCCESS) in the customer backend (R-life); the plan rows (no status field) that the refund does not touch (R-life Measures and clocks); the payment at the legacy payment service, outside the repos read (R-step 2 §1).
- **Router:** R-core §5 rows "A refunded recharge kept its days, the refund never landed, or the refund amount differs from the preview" (Wiom CX team; Recharge refund request and payout; step 2) and "A refund… dispute: did the customer have service" (steps 8, 7, 2).

### Q2. Why does it happen?
1. **No governed eligibility rule.** The system computes *how much* for any days chosen but not *whether* anything is owed; the CX member decides by judgement, case by case (R-step 2 §3–4). G11 §7 has already settled that "this case needs something outside the toolkit" is not a licence to improvise, and G11 §8 reads "compensation amounts feel arbitrary" as "improvisation outside the governed rule".
2. **The reason is never classified.** Nothing asks whether the plan delivered what the bill, offer and success screen showed, or whether the customer had service, so a Wiom mismatch and a change of mind look the same in the queue (R-actions Wiom CX team; the evidence exists separately on Plan & Billing, network diagnostics and chat).
3. **What the customer was shown differs from the plan made.** Silent offer refusals, success screens without offer days, untrue coupon text (R-actions Customer rows; R-step 2 business branches) generate "not what I expected" contacts upstream.
4. **The refund's outcome is not knowable at the moment the CX member speaks.** Send failures are saved as success-in-progress, status lags until someone lists the queue, the legacy payment service's handling is UNKNOWN, and the preview and saved amount can differ (Q-table above). So even a correct "yes" may become a broken promise.
5. **A refund leaves the days live.** Approval touches no plan row and nothing on the CSP platform (R-life Recharge refund request). So a yes gives the customer both money and days — a cost the business absorbs silently, and an incentive for the buy-use-refund pattern.

### Q4. What else moves if I change it?
- **If refunded days are ended (plan rows trimmed):** every timeline event moves to the new end, so the reminders and the **day-15 lapse check move earlier** (R-life Timeline event; R-step 5), which can start a pickup (netbox-recovery, **unchecked**). The customer entitlement end at Customer Access Entitlement OS is overwritten only by a *recharge confirmed*; there is a *payment reversed* route that clears it but **nothing calls it** (R-life Customer access row "Payment reversed"; Measures and clocks "customer entitlement end… never stacked there"). A shorter customer entitlement can dissolve a proactive supply obligation (if the expiry poll runs) and resolve the CSP's ISP renewal task as customer expired (R-life Supply obligation; R-step 5 business branches). If the CSP already renewed and claimed, the ISP renewal payout stands (R-step 8 "Customer lapsed meanwhile").
- **Queued plans:** later plans start from the latest end (R-step 2 §3 "Start of the new plan"); trimming a plan in the middle of a queue needs a rule for the plans behind it.
- **Money:** customer refunds go through the legacy payment service (R-core §7.6). "A plan refund… changes nothing for the CSP" (R-step 2 §3). Keep it that way: the CSP controls none of this (G12 P4).
- **Booking:** a grouped booking's first plan refunds the booking payment, which a booking cancel may have refunded already (ISS-RECHARGE-69; R-core §8 booking-fee-to-address row) — **cross-folder, not opened, unchecked** beyond the row. The pay-at-install first plan refund belongs to address-to-install (R-core §8 address-to-install row).
- **Offers and rewards:** a refunded plan that carried an offer's Reward (free days) leaves the reward plan in place (R-step 2 action 4) — **unchecked** whether anything reverses it.

### Q10. Is this the right place to intervene?
The symptom is at the CX member's decision (R-step 2 refund branch), and that *is* one right place, because the missing piece there is a **rule** (G10 §4: everyone follows the rules they have and the outcome is still arbitrary). But part of the inflow starts upstream in the same step's purchase screens: the bill, the offer bill and the success screen show the customer something other than the plan the server makes (R-actions Customer). Fixing those removes some of the contacts. And part of the risk sits downstream: the refund's own truth (send, status, days). So the full answer intervenes at three places in order of leverage: the rule (decision), the information the customer is shown (upstream), and the refund's truth (downstream). A step can also be removed: once a rule exists, the cases it settles mechanically (offer days refused, double payment, paid-but-no-plan) need no CX decision at all.

### Q3. What can change, and what can't?
- **Settled (G11 P3):** a short PayG recharge the customer chose and then disliked does not by itself create an obligation; "a long commitment is different, because we created the horizon that made it long".
- **Settled (G11 P7, and "the one that governs the rest"):** the system must decide, and record, whether paid value continues, becomes credit, returns as money, or is forfeited under a governed rule. Today it does none of these by rule; and a refund that leaves the days live is a decision nobody recorded.
- **Settled (G11 C2, P8):** response scales to verified harm; courtesy is not compensation. **G11 P2:** if Wiom (or its CSP's supply) is the reason days could not be used, they are not spent. **G11 P9:** a plan performing well below what was sold is a failure.
- **Settled (G11 §7):** no improvising outside the toolkit; escalate for a toolkit review.
- **Escalation required (G11 §9.3):** deciding what counts as *owed* for a partly used plan changes what the system treats as an obligation — an architectural change for a person, not a CX member and not this answer. The recommendation below proposes the rule's shape; the owner rules on it.
- **Hard limits:** cash-flow fit (G00 §5 test 1) — a customer on uneven cash flow loses most from a refund promise that does not land; the platform test is untouched.
- **Strategic tradeoffs:** PayG over commitment (G02 §3) is why most refunds are not owed; automation over headcount (G02 §9; G02 §5 "almost no tolerance for per-customer cost") argues against case-by-case CX judgement.

### Options
| # | Option | Where | What changes |
|---|---|---|---|
| 1 | **A governed refund rule at the decision** | R-step 2, refund a recharge | The CX member picks a **reason backed by evidence** from a short fixed list; the rule says whether anything is owed and in what form (money, credit, extra days, nothing). No free judgement of eligibility. |
| 2 | **Remove the step for mechanical cases** | R-step 2, the payment path | Cases the system can see by itself — an offer's free days refused at capture, a payment captured twice, a payment with no plan made — are settled automatically by the rule, without a refund request. CX handles only the rest. |
| 3 | **Intervene upstream: show the customer the plan the server makes** | R-step 2 purchase screens and messages | The bill and success screen show the days including any offer days; the customer is told when free days were refused; the coupon text says what it does. Fewer "not what I expected" contacts. |
| 4 | **Make the refund's promise true** | R-step 2 approval and queue | Approval is saved as APPROVED only when the refund message was accepted; the payout status is refreshed on every read and by a periodic check, not only on listing; the preview and the saved amount use the same plan; the refunded days end (or the rule says explicitly that they stay). |

### Recommendation: option 1 as the core, with the parts of option 4 it cannot be honest without; options 2 and 3 next
**Rules (the shape proposed to the owner; G11 §9.3 says a person decides).**
1. **First ask "did we deliver what we sold?" — by evidence, before anything else.** Evidence the CX member already has: the plan rows against the payment's plan (days, start), the bill and success messages in the customer's chat, the offer reward's state, network diagnostics (daily data use, Netbox ping, speed test) for the plan's dates, and whether the connection was PAUSED in that period (R-actions Wiom CX team rows; R-step 8 for pauses).
   - **Not delivered as sold** (missing days, offer days refused after being shown, service down for days, speed far below the plan): this is ours. It is a **restorative** obligation (extra days for the days lost, G11 P2) or a **financial** one (money back for the shortfall, or the whole payment when nothing was delivered) (G11 §6). It is owed whether or not the customer asked, and it does not depend on how many days were used.
   - **Delivered as sold; the customer changed their mind:** for a **short PayG plan** nothing is owed (G11 P3); the plan runs its course and the customer is told so plainly. A courtesy is allowed only under a named rule and never called compensation (G11 P8). For a **long plan** (one the system sold as a commitment; the length that counts as "long" is a setting, not a number here), the unused future days are **value preservation**: they become credit or return as money — the owner rules which (G11 P3, P7, §6).
2. **A yes ends the refunded days.** Money back for days that keep running gives value twice and leaves two facts disagreeing (G11 C1). Either the refund ends those days, or the rule states that they stay (for a restorative refund, say) and records that choice (G11 P7).
3. **The CX member tells the customer only what is true at that moment**: "refund requested on <date> for ₹X"; "sent to your bank on <date>" only once the payment side confirms. No "4-7 days" promise rests on the CX member's word (that promise today rests on the UNKNOWN legacy payment service, R-actions Customer "pay").
4. **The CSP is untouched.** A refund changes nothing for the CSP's ISP renewal payout (R-step 2 §3; G12 P4).

**States.** Recharge refund request keeps PENDING → APPROVED / REJECTED, with a required **reason** (a fixed list) and **obligation kind** (financial, value preservation, restorative, none) stored on it — a new field, not a new state. Recharge refund payout gains an honest start: APPROVED only after the send is accepted (else the request stays PENDING with "send failed"); INITIATED → SUCCESS by a check that runs without anyone listing the queue. Whether a "send failed" needs its own state is for the implementation stage (G11 C3: one label must not hide two meanings — today INITIATED hides "sent" and "not sent").

**Information flow.** The refund page shows the evidence panels side by side (plan rows vs payment, offer state, data use, pauses) and the rule's answer; the preview and the saved amount come from the same plan. The customer gets one message on approval and one when money lands.

**Money.** Customer money only, through the legacy payment service. Credit (for value preservation) uses an existing rupee coupon (Wiom Hub: give the customer a coupon, R-actions Other Wiom staff) or extra days through a guarded path — **not** the customer backend's unguarded plan routes (ISS-RECHARGE-33).

**Who does what.** The rule decides; the CX member gathers evidence, picks the reason, explains. Exceptions the rule does not cover go to a toolkit review (G11 §7), not to the CX member's judgement.

**Q7 cost and shifted burden.** Build: a reason list and obligation field, an eligibility check, a send-confirmation guard, a status check, trimming of refunded days (the hardest part: it touches timeline events, the lapse check and Customer Access Entitlement OS). Moderate to high, mostly in the days-trimming. Running: fewer back-and-forth contacts; refunds stop being a negotiation. Shifted burden: off the CX member's judgement and onto a rule the owner sets once; onto engineering for the honest status. Some customers who would have got money by asking get a plain "no" (the PayG choice principle), which is the intended cost.

**Q8 outside the normal case, and who holds it.**
- **Plan not started yet (queued behind the current one):** all its days are unused; under the rule it is a change of mind before use — the owner rules whether a not-started plan is fully refundable (likely the simplest yes).
- **Payment captured twice** (R-actions Customer "retry payment"; ISS-RECHARGE-34): a financial obligation, full refund of the duplicate, no judgement (option 2).
- **Paid, no plan made** (R-step 2 exit "captured but lost"): financial obligation, or make the plan — never "it has to run its course".
- **Offer or reward plan (₹0) or coupon-discounted plan:** refund is on the amount actually paid; reward days are not money.
- **Grouped booking's first plan** (ISS-RECHARGE-69) and the pay-at-install first plan (address-to-install's): out of this rule; the tool must refuse a transaction the plan does not own.
- **Autopay-debited plan:** the mandate keeps debiting unless stopped (R-step 3, not opened; **unchecked**).
- **Refund older than six months, or dates outside the plan:** the tool refuses today; the rule should state the same.
- **Send failure or money never lands:** the request stays visible as not sent; the Wiom CX team holds it; the legacy payment service owners settle it (R-core §9).
- **Customer already past the day-15 lapse check** (pickup started; deposit order): a recharge refund is separate from the security deposit refund (netbox-recovery, **unchecked**).
- **Buy, use, refund, repeat:** under the rule, a change of mind on a short plan earns nothing, so the pattern pays nothing; no customer is flagged on opinion (G11 P6, C4).
- **Service was down because the CSP missed an ISP renewal:** owed to the customer (P2) as restorative days; the CSP's own consequence stays where it is today (pause, reactive task), not charged through the refund.

**Q5 issues touched and how the design avoids leaning on them.**
- ISS-RECHARGE-69 (refund of a grouped booking's first plan refunds the booking payment; must not refund a transaction the plan does not own; R-step 2 §6): the rule applies only to plans bought after install with their own payment.
- ISS-RECHARGE-33 (no caller check on plan routes; must not build new ways to grant plans on them; R-step 2 §6): credit and extra days go through a guarded path, not the open plan routes.
- ISS-RECHARGE-34 (one payment can make two plans; must not add consumers of *payment captured*): the automatic double-payment case reads payments, it does not consume or replay them.
- Unknowns leaned on: the legacy payment service's refund handling (R-step 2 §7) — the design stops promising on it until confirmed. The *payment reversed* route with no caller (R-life Customer access) — the design does not rely on it to end days without checking it first.

### Q6. How would we know it worked?
- Refund requests by reason and obligation kind; approval rate per reason; repeat contacts from the same customer within 14 days of a decision.
- Time from APPROVED to SUCCESS; share still INITIATED after the payment side's normal refund time (a figure to obtain, not stated here); share of approvals whose refund message failed to send.
- Amount sent vs preview amount, per request.
- Refunded requests whose plan days stayed live (should fall to zero, or match the rule's recorded "days stay" cases).
- Contacts citing "not what I expected" after option 3 ships (G15 E2: check the denominator — recharges in the period — before reading a fall).

### Q9. Known and assumed
- **Known:** part refunds by day exist; no eligibility rule exists; approval does not end the days or tell the CSP platform; send failures are saved as approved; status syncs only on listing; preview and saved amounts can differ.
- **The assumption that could overturn it:** *that the legacy payment service actually executes part-refund messages* (and refunds land). Its handling is UNKNOWN (R-core §9; R-step 2 §7). If part refunds do not land, or only whole refunds work, then a rule that grants money back for unused days produces exactly the broken promise the CX member fears; the remedy for partial cases would have to be credit or days, not money. A second assumption: what "not what I expected" usually means — if most contacts are Wiom mismatches (offer days, double payment), option 2 and option 3 outrank the rule.
- **Data queries (to run):**
  1. Customer backend: all Recharge refund requests in the last 6 months — status, payout status, full vs part amount, time to SUCCESS, remarks; share APPROVED still INITIATED after 14 days.
  2. Legacy payment service: for each APPROVED request, whether a refund record exists for that transaction, its amount and date; compare with the request's amount (tests the assumption directly).
  3. Plan & Billing preview vs saved amount per request (if the preview is logged), or recompute both from plan rows.
  4. For each request: the refunded plan's dates vs the customer's later plan rows — did the refunded days stay live (they all should, today)?
  5. Remarks or reason text grouped against evidence: offer Reward refused at capture, two captured payments for one plan, a connection PAUSED during the plan (Connection Lifecycle OS), daily data use during the plan (data-usage aggregator).

### Questions for a person, and what implementation must confirm
- Person (owner): for a delivered-as-sold plan, is any part refund owed for a long plan's unused days — as money or as credit? Is a not-started queued plan fully refundable? Should a refund end the refunded days? What courtesy, if any, is allowed, under what named rule?
- Implementation: what the legacy payment service does with part and whole refund messages; what the "refund scenario" list in Wiom Hub contains; how to end refunded days safely given timeline events, the day-15 lapse check, queued plans and Customer Access Entitlement OS (which only takes *recharge confirmed*); whether a guarded path exists to grant credit days.

### FACTS RELIED ON
1. Refund amount = paid ÷ plan days × days refunded; dates inside the plan; ≤ six months; one open request per payment — R-step 2 §3; R-life Recharge refund request (new → PENDING).
2. Refund rules are code values owned by Engineering — R-step 2 §4.
3. CX raises by payment (Plan & Billing) or for the active plan (customer search); preview vs saved amount can differ — R-actions Wiom CX team "refund a recharge".
4. Approval saved APPROVED with payout INITIATED even if the send failed; one full or part message to the legacy payment service — R-actions "approve"; R-life Recharge refund request and payout.
5. Payout INITIATED → SUCCESS only when the queue is listed; opening one request does not refresh — R-actions "work the queue"; R-life Recharge refund payout.
6. Approval changes no plan row and tells the CSP platform nothing; refunded days stay — R-actions "approve"; R-step 2 plan refund branch; R-life.
7. A plan refund changes nothing for the CSP — R-step 2 §3 "Money".
8. Legacy payment service's refund handling UNKNOWN — R-core §9; R-step 2 §7.
9. Offer free days refused if offer not live at capture, untold; success screen omits offer days; coupon text mostly untrue — R-actions Customer rows; R-step 2 business branches.
10. A captured payment can make no plan, or two plans — R-step 2 §1 exits, business branches, §3 "No duplicate check".
11. Grouped booking first plan refunds the booking payment (ISS-RECHARGE-69); pay-at-install first plan refund is address-to-install's — R-step 2 §6, business branches; R-core §8.
12. Network diagnostics, chat and Plan & Billing are the CX member's evidence — R-actions Wiom CX team rows.
13. Timeline events move with each plan; the day-15 lapse check runs from the plan end — R-life Timeline event; R-step 5.
14. Customer entitlement end is overwritten by each *recharge confirmed*; *payment reversed* clears it but nothing calls it — R-life Customer access; Measures and clocks.
15. A proactive obligation dissolves only on an expiry from the expiry poll; payout stands after a confirmed claim — R-life Supply obligation; R-step 8 "Customer lapsed meanwhile".
16. New plans start at the latest end, or now — R-step 2 §3.

### Files read for P3
Guide; R-core (full); R-actions (Wiom CX team, Customer, Other Wiom staff sections); R-life (Recharge refund request, Recharge refund payout, Timeline event, Customer access, Supply obligation, Measures and clocks); R-step 2 (router: refund rows), R-step 8 (router: refund dispute — did the customer have service), R-step 5 (gap: what moves if refunded days end); terminology file §2–§4; global G00, G02, G10, G11, G14 (post-install use marked as extrapolation), G15; `03-interdependence-context/README.md`. No sibling folder opened: the booking-fee and address-to-install crossings are named from R-core §8 only and marked unchecked.

---

## Files read in this run (all problems)
- `context/02-workflow-context/USING-WORKFLOW-CONTEXT.md`
- The prompt and `r2-problems.md` (this round)
- `recharge-to-isp-renewal/00-core.md` (full), `01-actions.md` (full), `02-lifecycles.md` (lines 1–150, 243–402, 539–717), `steps/02`, `05`, `06`, `07`, `08`, `RECHARGE-TO-ISP-RENEWAL-TERMINOLOGY.md` (lines 100–175, after a keyword search)
- Not opened: steps 01, 03, 04 (no gap named that needed them)
- Sibling `service-task-to-resolution/` (frozen copy): `00-core.md` (full), `steps/01`–`04`, `02-lifecycles.md` (lines 1–205, 477–551)
- `context/03-interdependence-context/README.md` (not built)
- Global: `00-Wiom-Company-Context.md`, `02-Wiom-Strategic-Tradeoffs.md`, `10-Wiom-Systems-Thinking.md`, `11-Wiom-Customer-OS-Principles-WIP.md`, `12-Wiom-CSP-OS-Principles-WIP.md`, `13-CSP-Persona.md`, `14-Customer-Persona.md`, `15-Wiom-Evidence-Principles-WIP.md`
