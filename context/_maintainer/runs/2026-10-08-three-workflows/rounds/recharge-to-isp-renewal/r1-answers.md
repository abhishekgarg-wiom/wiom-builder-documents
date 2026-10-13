# recharge-to-isp-renewal · round 1 · solver answers

Solver: solving agent, 2026-10-08. No data access and no code read; every query below is one I would run, not a
result. Paths are relative to `context/02-workflow-context/recharge-to-isp-renewal/` unless stated.

Read for all three problems (in this order): `../USING-WORKFLOW-CONTEXT.md`; `00-core.md` in full;
`01-actions.md` in full; `02-lifecycles.md` in full; steps 2, 4, 5, 6, 7, 8 in full; `RECHARGE-TO-ISP-RENEWAL-TERMINOLOGY.md`
(grep only: grace, pickup, payout, commission, server status); `00-global-context/00-Wiom-Company-Context.md`,
`00-global-context/02-Wiom-Strategic-Tradeoffs.md`; `01-solution-context/10`, `11`, `12`, `13`, `14`, `15`;
`03-interdependence-context/README.md` (placeholder: NOT BUILT, so every cross-workflow effect below is **unchecked**).
Not read: steps 1 and 3 (see each problem for why), any `_maintainer/` folder of the workflow, the netbox-recovery
folder, any code.

---

## P1 · Customer recharged early; "still shows the same days left"

**Router rows used (core §5):** "The plan's dates or days differ from what the bill, the Technician or the success
screen said" (Technician section, Reward lifecycle, steps 1, 2) and "The customer paid but the app said failed, or the
customer paid twice" (Customer section, Timeline event, steps 2, 4). The Technician row points at step 1 (the install's
first plan); this is a mid-life early recharge, so I read the Customer section instead of the Technician one and
skipped step 1. I added step 5 because it is upstream of step 2 (it feeds reminders and the lapse check, which is the
customer's "asked to pay again" fear).

### Reporter's claims checked against the folder

| Claim | What the folder says | Verdict |
|---|---|---|
| "When I check my plan it still shows the same days left" | The app shows **no current plan, expiry date, days left or grace countdown**; the only plan state drawn is the chat banner, which reads "Live" before and on the expiry day (01-actions §Customer intro, row "Chat: read the status banner") | The screen the customer describes does not exist in the app. They are reading something else: the banner (unchanged by design), payment history (past bill periods; a missing payment status shows "pending"), the bill, a message text, or a CX agent. **Recharge before the end → the new plan queues; the customer sees no change of status** (step 2 §2 business branches) |
| "The payment went through and I got a message" | The customer backend sends the payment-success text **after** writing plan rows (step 2 §2 action 5). The app's success screen appears before any server check (01-actions row "pay online") | If "the message" is Wiom's payment-success text, the plan rows very likely exist. If it is the bank's or UPI's SMS, it proves only capture |
| "Not even one extra day added" | Start rule: new plan starts at the latest end of any plan row if still ahead (step 2 §3); plan end = latest end of any row, queued plans included (02-lifecycles, Measures and clocks) | If a plan row was written, days were added; zero added means no plan row (captured but lost, or an older client) |
| "Will I be asked to pay again when the days run out?" | Every plan slice cancels and reschedules all timeline events from the new end (02-lifecycles Timeline event ACTIVE → INACTIVE; step 5 "Recharge before day 15") | Only if no plan row was made. The stored Customer status never goes back to PAID (02-lifecycles Customer status), but reminders and the lapse check do not read it |

### Q1 · Where does this problem live?
- **Step 2** (customer recharges), exit "normal" vs exit "captured but lost" (step 2 §1); **step 4** only if the plan
  exists on the customer side but not on the CSP platform (step 4 §1 exit lost), which the customer cannot see.
- **Actor and action:** Customer · `Customer app: pay online or by scan-to-pay code`, then `Chat: read the status
  banner` / `Customer app: view payment history` (01-actions §Customer).
- **Records:** plan rows in the customer backend (no status field; 02-lifecycles Measures and clocks); Timeline event
  (moved by every plan slice); downstream, Customer access record's customer entitlement end.
- The primary problem is an **information-flow gap at step 2's exit**: the truth (a queued plan) is never shown. The
  secondary, real-failure branch is step 2's "captured but lost" exit, where the customer is right and nobody is told.

### Q2 · Why does it happen?
1. **Nothing shows the plan end.** The app draws no expiry or days left (01-actions §Customer intro); core §7.8
   "the app shows no expiry date or countdown and can say success or failed against the truth".
2. **An early recharge is designed to be invisible:** it queues behind the current plan and the banner stays "Live"
   (step 2 §2 business branches).
3. **The success screen is the app's guess:** shown three seconds after the payment kit says charged, before the
   server confirms or any plan exists (01-actions row "pay online"; step 2 §2 diagram, `Note over CA: success after
   three seconds, no server check`).
4. **The bill is computed by the app, not the server:** the app works out its own date range and sends its own
   advance-pay flag; the created plan can differ (01-actions row "pick a plan and see the bill"; step 2 §3). What the
   customer backend does with that flag is not stated in the folder.
5. **A captured payment can make no plan, silently:** the customer backend fails while making the plan and acknowledges
   the message anyway (step 2 §1 exit "captured but lost"); older app versions without plan details make no plan
   (step 2 §2 business branches). Nothing reconciles payments with plans (core §7.3; step 4 §5 precedents).
6. **Four status computations** answer "paid?" differently (core §7.9); the stored status lags (02-lifecycles
   Customer status, "No recharge writes PAID back").

### Q3 · What can change, and what can't?
- **Can change:** what the app shows, when the success screen appears, message content, a reconciliation check.
  These are information flow and rules on the customer side; no settled tradeoff is reversed
  (`02-Wiom-Strategic-Tradeoffs` §3 PayG, §2 customer belongs to Wiom: both preserved).
- **Must hold:** cash-flow fit (`00-Wiom-Company-Context` §5 test 1): an early recharge must stay possible and must
  never be lost; the customer must not be pushed into paying twice. **One fact, one owner** (`11-...Customer-OS` §3
  C1): the plan end is owned by the customer backend (step 2 §1 "who owns the truth"); a display must read it, not
  recompute it in the app. **Value is never silently absorbed** (`11` §5 P7; "the one that governs the rest"):
  a captured payment with no plan is exactly the failure that file exists to prevent.
- **Can't:** CSP must not be involved (customer billing is Wiom's: `00` §7).

### Q4 · What else moves if I change it?
- Showing the plan end is read-only: nothing moves (02-lifecycles: plan rows have no status field).
- Making the success screen wait for the server touches the 30-second check and the pending/failed timer (01-actions
  row "pay online"); the "failed then lands later → retry → two plans" branch (step 2 §2; hazard ISS-RECHARGE-34)
  gets rarer if the screen stops saying "failed" while a capture is still possible.
- A reconciliation that repairs a missing plan would, on repair, move everything a plan slice moves: Timeline events
  rescheduled; deposit order → CLOSED (refund owed lost, netbox-recovery step 7); Legacy ISP renewal task (new) → TODO;
  legacy pickup records closed; *recharge paid* → step 4 → Customer access / rescue / Renewal Validator re-warning
  (step 2 §2 diagram; step 4 §2; core §8 netbox-recovery row). Cross-workflow effects **unchecked** (interdependence
  context not built).

### Q5 · What's already broken or unknown nearby?
- ISS-RECHARGE-33: plan routes check no caller (step 2 §6) → a repair must not grant plans through those routes.
- ISS-RECHARGE-34: one payment can make two plans (step 2 §6) → a repair must not replay *payment captured* or add a
  consumer of it.
- ISS-RECHARGE-35: reward plan on a lapsed account counts as first recharge (step 2 §6) → no money may key off the
  first-recharge flag in any repair.
- Unknowns: which queue carries captured payments and whether both paths do (step 2 §7; core §9); whether the legacy
  payment service dedupes a retry (step 2 §7); message texts (step 2 §7) — so I cannot tell what "the message" the
  customer got said; who fires timeline events (core §9).
- Step 4 hazards ISS-RECHARGE-04/09: a *recharge confirmed* can be forged with any token → never display the CSP
  platform's customer entitlement end as "your plan"; display only the customer backend's plan end.

### Q6 · How would we know it worked?
Metrics I would define (exact identifiers to be taken from the analytics layer, `15` §4.1; I name none as existing):
- Captured payments with no plan row within N minutes (target ~0), split by app version and payment path.
- Early-recharge customers who pay again within 48 h of an earlier capture (double-pay rate).
- Contacts or chat tickets tagged "recharge not reflected / days not added".
- Share of success screens later contradicted (success with no capture; failed with a later capture).
- Mismatch count: customer backend plan end vs Customer Access Entitlement OS customer entitlement end per active
  connection (step 4 §7 unknown).

### Q10 · Is this the right place to intervene?
The symptom shows at step 2's exit but has two sources: (a) **information flow** — the customer cannot see a truth that
exists (`10-Wiom-Systems-Thinking` §4 Information flows: "someone is behaving in a way that looks irrational until you
notice they cannot see the consequence"; the customer's next move is to pay again, which ISS-RECHARGE-34 makes
costly); (b) a **missing balancing loop** — nothing compares captured payments with plan rows (`10` §4 Balancing loops,
"the loop was removed rather than weakened"; core §7.3). Intervening at the banner text alone (a parameter) would
leave (b). Intervening at step 4 would fix the CSP-side copy but not what the customer sees. The right place is step 2's
exit, with a check behind it. Removing a step is possible: the app's own optimistic success screen and its own bill
date computation are steps that only exist to guess what the server will do.

### Options
| # | Option | Kind | Where |
|---|---|---|---|
| A | **Show the plan end the server owns.** After payment, the confirmation (screen and the payment-success text) states "Internet paid till <date>" read from the customer backend's latest plan end, queued plans included; the chat home carries a one-line "Paid till <date>" at all times | Information flow | Step 2 exit; Customer section |
| B | **Remove the app's guesses (merge two steps into one server receipt).** Drop the client-side "success after three seconds" and the app-computed bill dates; the app shows "Payment received, adding your days…" until the plan rows exist, then the server's receipt with the new end. The bill's date range comes from the server too | Removes/merges a step | Step 2 actions 2–5 |
| C | **Reconcile captured payments against plans (different place: behind the customer, between payment service and customer backend).** A sweep compares captured transactions with plan rows; any capture with no plan after N minutes goes to a governed repair (make the plan once, by transaction reference) or a refund decision, and Wiom messages the customer either way | Balancing loop, rules | Between step 2's capture and plan creation; extends to step 4 (customer backend vs CSP platform) |
| D | **Self-serve "my recharges" view.** Payment history shows, per payment, the plan dates it bought and its state (added / queued / not added — being fixed) | Information flow | Payment history (01-actions row "view payment history") |

### Recommendation: A + B, with the minimum of C behind them
**Change, in design terms (not code):**
- **Information flow:** one fact, one owner. The customer backend's plan end (latest end of any plan row, queued
  included) is the only "paid till" date shown anywhere to the customer: confirmation screen, payment-success text,
  a persistent line on chat home. The app stops computing dates; the bill preview asks the server.
- **Rules / states on the screen:** the success screen means "plan rows exist" (server-confirmed), not "payment kit
  said charged". Between capture and plan, the app says "payment received, adding your days" rather than "failed".
  No new stored state on any record.
- **Safety net (C, minimum):** a reconciliation that lists captured payments with no plan after a set time
  (threshold is a setting, not stated here: `11` §9.4), and routes each to one governed outcome — plan made once, keyed
  by transaction reference, through an authenticated internal path, or money returned — and tells the customer. Without
  this, A and B would honestly show "not added" and leave the customer stuck.
- **Money:** none new. A repaired plan is the customer's own paid value (`11` §6 Value preservation); a refund is a
  Financial obligation.
- **Who does what:** customer self-serves the check; no CX call needed for the normal case; a person only handles
  reconciliation exceptions that cannot be auto-resolved.

**What else moves (Q4):** A and B move nothing on any record. C's repair moves everything a plan slice moves (timeline,
deposit order closed, legacy task row, legacy pickup close, *recharge paid* to step 4 and possibly a rescue): the repair
must be the same path as a normal plan so those side effects happen once, and the netbox-recovery effects (deposit
refund lost, pickup cancelled) are **unchecked** across workflows.

**Total cost and shifted burden (Q7):** A and B are app and response-shape work in the customer app and customer
backend: small to moderate. C is a new scheduled check plus an exception queue: moderate, and it creates a small
standing human queue for unresolvable captures (shifted onto whoever owns refunds; team UNKNOWN per 01-actions
§Customer records user). It removes CX contacts and double payments, and removes the customer's burden of checking.
Passes cash-flow fit (`00` §5.1), automation (§5.5), Bharat (one date, no interpretation; `14` §2 "reads detail as
warning" → one line, not a breakdown).

**Cases outside the normal path (Q8):**
- Capture arrives late (after the 30-second check): screen says "adding your days"; the receipt follows by message.
- Two captures for one intent (retry after a false "failed"): C should flag same customer, same plan, within minutes;
  outcome is a governed refund or a second queued plan the customer is told about — owner: refunds team (UNKNOWN).
- Older app versions that send no plan details (step 2 §2): they make no plan today; C catches them; the
  implementation stage must confirm whether the payment side then makes one (the code comment says it does).
- Plan made on the customer side but lost on the way to the CSP platform (step 4 exit lost): invisible to the customer
  and fine for them only if nothing on the CSP platform actually cuts internet (core §7.7 says nothing read does). The
  same reconciliation should compare plan end with CAEO's customer entitlement end; repair is a re-send keyed on the
  payment reference, never a replay of *payment captured* (ISS-RECHARGE-34). Owner: engineering on-call.
- Customer on a lapsed account (after day 15): the receipt must also say what happens to the Netbox pickup and the
  deposit refund (netbox-recovery; unchecked).

**Issues touched and how it avoids leaning on them (Q5):** ISS-RECHARGE-33 (repair uses an authenticated internal
path, not the open plan routes); ISS-RECHARGE-34 (never replays *payment captured*; dedupes by transaction reference);
ISS-RECHARGE-04/09 (the date shown comes from the customer backend, not from the CSP platform's forgeable copy);
ISS-RECHARGE-35 (repair carries no first-recharge money).

### Known and assumed (Q9)
- **Known (folder):** early recharges queue silently; the app shows no plan end; success precedes the server; a
  captured payment can make no plan with nobody told.
- **Assumed:** that this customer's plan rows exist (most early recharges are the silent-queue case, not the lost case).
- **The assumption that could overturn it:** if captured-but-no-plan is common rather than rare, the problem is mainly
  a data-loss defect and C becomes the priority, with A/B secondary. Queries:
  1. Captured transactions at the legacy payment service in the last 60 days left-joined to customer backend plan rows
     by transaction reference: count and share with no plan row, by app version and by payment path (online vs
     scan-to-pay).
  2. For this customer: transactions in the last 7 days, their capture status, plan rows created (start, end), and
     whether the payment-success text was sent.
  3. Customers with two captures within 30 minutes for the same plan (double-pay rate), by whether the first showed
     "failed" in the app (if app events exist).
  4. Per active connection: customer backend latest plan end vs Customer Access Entitlement OS customer entitlement end;
     count where they differ by more than a day.
  5. Contacts tagged "recharge not reflected" per 1,000 recharges, split early (before plan end) vs late.

**Questions for a person:** what "check my plan" means to customers today (which screen or channel); whether the
"paid till" date may be shown to the customer (customer-facing wording owner); who owns the reconciliation exception
queue. **Implementation stage must confirm in code:** what the advance-pay flag does to the start rule; whether the
payment side makes a plan for older clients; whether the payment-success text includes the new end.

### FACTS RELIED ON
1. The app shows no current plan, expiry date, days left or grace countdown; only the chat banner — 01-actions §Customer (intro).
2. Banner reads "Live" before and on expiry day; "Net inactive" from the day after — 01-actions §Customer, row "Chat: read the status banner".
3. Success screen shows three seconds after the payment kit says charged, before the server confirms or any plan exists — 01-actions §Customer, row "pay online"; step 2 §2 diagram.
4. A recharge before the end queues behind the current plan; the customer sees no change of status — step 2 §2 business branches.
5. New plan starts at the latest end of any plan row if still ahead, else now — step 2 §3; 02-lifecycles Measures and clocks.
6. The app computes its own bill dates and sends its own advance-pay flag; created plan can differ — 01-actions row "pick a plan and see the bill"; step 2 §3.
7. The customer backend writes plan rows, moves timeline events, closes the deposit order, writes a legacy ISP renewal task and sends the payment-success text, in that order — step 2 §2 actions 5–6.
8. Captured-but-lost: the customer backend fails making the plan and acknowledges anyway; nobody is told — step 2 §1.
9. Older app versions send no plan details and the customer backend makes no plan — step 2 §2 business branches.
10. Every plan slice cancels and reschedules the account's timeline events from the new end — 02-lifecycles Timeline event.
11. The day-15 lapse check reads the wallet-policy status, where queued plans count — step 5 §3.
12. No recharge writes Customer status back to PAID — 02-lifecycles Customer status.
13. Nothing reconciles the customer side with the CSP platform — core §7.3; step 4 §1, §5.
14. One payment can make two plans; no duplicate check — step 2 §3, §6 (ISS-RECHARGE-34).
15. Plan routes check no caller — step 2 §6 (ISS-RECHARGE-33).
16. *Recharge confirmed* can be created by any token holder — step 4 §6 (ISS-RECHARGE-04).
17. Payment history shows a missing payment status as pending — 01-actions row "view payment history".
18. Nothing read switches internet off — core §7.7.

### Files read for P1
`../USING-WORKFLOW-CONTEXT.md`; `00-core.md`; `01-actions.md` (§Customer, §Technician); `02-lifecycles.md`
(Customer status, Timeline event, Reward, Customer security deposit order, Customer access, Measures and clocks);
`steps/02-customer-recharge.md`; `steps/04-recharge-validated.md`; `steps/05-expiry-grace-lapse.md`;
`00-global-context/00-Wiom-Company-Context.md`, `02-Wiom-Strategic-Tradeoffs.md`;
`01-solution-context/10-Wiom-Systems-Thinking.md`, `11-Wiom-Customer-OS-Principles-WIP.md`, `14-Customer-Persona.md`,
`15-Wiom-Evidence-Principles-WIP.md`; `03-interdependence-context/README.md`.

---

## P2 · CSP marked a batch done, told "payout on its way", wallet empty after two days

**Router rows used (core §5):** "Automation renewed on the portal but the connection still paused, or no payout" (CSP
owner, Portal run / ISP renewal payout claim, steps 7, 8) and "The CSP was told ₹300 but the wallet shows something
else" (CSP owner, ISP renewal payout claim, steps 7, 8). Plus step 6, upstream of step 7 (it creates the task, the
claim window and the shown amount). "Marked a batch … as done" is the **manual claim flow** (01-actions §CSP owner row
"mark ISP renewals done"), so the Portal run lifecycle is context only.

### Reporter's claims checked against the folder

| Claim | What the folder says | Verdict |
|---|---|---|
| "I marked a batch as done, and the app told me my payout was on its way" | `CSP app: mark ISP renewals done` → **No state change**; TAS works out ₹300 per connection; the CSP sees "₹X commission will be transferred in some time", **with a claim button and the count still pending** (01-actions §CSP owner) | The promise is shown at a step that records nothing. A payout needs a second action, `CSP app: claim the ISP renewal payout`, whose success screen is "Recharge Successful · You earned ₹X" (same table). The CSP's wording matches the mark-done screen, not the claim screen |
| "No credit … nothing I can go back and check" | Payout credit only follows *ISP renewal confirmed* (step 8 §2). If unclaimed, tasks stay ACTION_REQUIRED and stay in the list (02-lifecycles ISP renewal task). If claimed, the task resolves and "the CSP app drops the card" (02-lifecycles ISP renewal task ACTION_REQUIRED → RESOLVED) | Both branches leave the CSP without a record: unclaimed rows look like before; claimed rows vanish. No history screen is described in 01-actions |
| "Can't tell if the ISP renewal actually went through on the ISP's side" | In the manual flow the CSP renews on its own ISP portal outside any Wiom interface; the ISP portal owns that truth; nothing in Wiom checks it (step 7 §1 owners, §2 action 1, §3 "does not check … any proof") | Correct, and structural: in the manual flow Wiom does not know either. If the CSP believes "mark done" performed the ISP renewal, that belief is wrong — the confirmation asks "Did you recharge N connections?" |
| "If the payout is just slow" | If claimed and accepted, Compensation OS credits on the event; no delay is described. But: credit is the base rate, not ₹300 (prod UNKNOWN); every credit **clears correction debt by as much** (ISS-RECHARGE-48); a **settled CSP is refused** with an error (step 8 §3) | "Nothing in the wallet" has at least three non-slow explanations even after a successful claim |

### Q1 · Where does this problem live?
- **Step 7** (manual claim flow), between `CSP app: mark ISP renewals done` and `CSP app: claim the ISP renewal payout`
  (01-actions §CSP owner; step 7 §2 manual diagram). If the claim was made, it continues into **step 8** (Compensation
  OS credit, TAS DISBURSED, payout push) and out to the **earnings** hand-off (wallet, Payment Settlement OS; core §8).
- **Actor:** CSP owner, or an Admin acting for them (01-actions §Admin).
- **Records:** ISP renewal task (ACTION_REQUIRED or RESOLVED); ISP renewal payout claim (the manual claim **never
  touches it**, 02-lifecycles); ISP renewal window (Renewal Validator); ISP renewal payout entry (Compensation OS);
  wallet (other workflow).

### Q2 · Why does it happen?
1. **Promise before commitment.** The money message appears at mark-done, which changes nothing; the claim is a
   separate tap (01-actions §CSP owner rows "mark … done" and "claim"). A CSP who reads the message as the end of the
   job stops there, and the tasks are never confirmed.
2. **All-or-nothing batch.** One failing connection (ended connection, window already open after the claimed start,
   reference used) refuses the whole batch with "Could not release commission", nothing saved (step 7 §2, §3;
   01-actions row "claim"). Tasks for ended connections stay open (step 6 §2 business branches), so batches routinely
   contain one.
3. **The shown amount is not the paid amount.** TAS's ₹300 constant vs Compensation OS's base rate (core §7.6;
   step 7 §3; step 8 §3).
4. **The credit can be invisible in the wallet.** Full credit clears correction debt by the same amount
   (ISS-RECHARGE-48; step 8 §3, §6); a settled CSP is refused with an error after the window and resume already stand
   (step 8 §2 business branches "Payout refused").
5. **The push may go to someone else.** Payout-credited push goes only to the Owner and Manager Plus; a Manager who did
   the batch hears nothing (01-actions row "Push: read a new ISP renewal task", §Admin).
6. **No trail.** Claimed tasks drop off; the payout claim field the app reads as status is not moved by the manual
   claim (02-lifecycles ISP renewal payout claim); "they disagree routinely" (02-lifecycles badge "Stays in step by").
7. **Wiom does not know if the ISP plan was renewed.** The claim rests on the CSP's word (core §7.4; ISS-RECHARGE-07).
   So no Wiom screen can honestly answer "did it go through on the ISP side" in the manual flow.

### Q3 · What can change, and what can't?
- **Can change:** the mark/claim screens and their order, batch semantics, what is shown after a claim, a
  per-connection history, the source of the displayed amount. No settled tradeoff is reversed.
- **Must hold:** CSP gate (`12-...CSP-OS` §2, §11.1), all four tests: customer at scale and across CSPs (a confirmed
  claim moves the connection and obligation for the customer; must stay correct); **Taking part** and **Standing**
  (`12` §2 tests 3–4): the CSP must be able to show and repeat every word. Friction rules (`12` §4): "Never allowed:
  confusion and unclear rules … extra steps and wasted effort". Persona (`13` §5): fears 3–5 ("did the upstream
  renewal go through", "where is the proof", "is my earning secure, how much, when, where") and §6.2 "must never claim
  something the system has not actually done". Language lock (`12` §11.5): "CSP payout, never commission; ISP renewal,
  never recharge" — the current "commission" and "Recharge Successful" copy breaks it.
- **Can't:** Wiom must not become the holder of the ISP relationship (`00` §5 test 3; `02` §1): any proof must read the
  CSP's portal on the CSP's behalf, not replace the CSP's purchase. The payout amount itself is a commercial value: not
  stated here (`12` §11.6).

### Q4 · What else moves if I change it?
A claim is not just money: Renewal Validator writes a window per connection → *ISP renewal confirmed* → Connection:
PAUSED → ACTIVE or window extended; Supply obligation OPEN → RESOLVED (or DISSOLVED if the customer expired); ISP
renewal task → RESOLVED; Compensation OS credit; TAS payout claim → DISBURSED; payout push; Bonus count (01-actions row
"claim"; step 8 §2; core §8 earnings row). So:
- Making the claim happen at the CSP's first confirmation (merging mark and claim) moves **all** of the above earlier
  and for more connections.
- Splitting the batch per connection lets good connections confirm while bad ones are refused: more windows written,
  more payouts, more Bonus counts; no change for the refused ones.
- A claim made after the task's claim window ended writes a window already over → re-pause and a new reactive task
  (step 7 §3; step 8 business branches). Any "retry" affordance inherits this.
- Earnings/wallet effects are in other workflows (`installation-payout-credit`, `earnings-cycle-payout`,
  `csp-wallet-withdrawal`): **unchecked**.

### Q5 · What's already broken or unknown nearby?
- ISS-RECHARGE-07 (manual claim pays on the CSP's word) → must not pay more on claim counts without proof. **A merged
  mark-and-claim raises claim counts**, so the design must not rely on the extra confirmations being true.
- ISS-RECHARGE-01/02 (claim trusts caller for connection, CSP and window) → the history must not present a confirmed
  claim as proof the ISP renewal happened, nor the claim window as the ISP plan's validity.
- ISS-RECHARGE-48 (credit clears correction debt in full) → the receipt must show the net effect honestly; must not
  rely on corrections to recover wrong payouts.
- ISS-RECHARGE-03 (older release route pays on every call) → do not use it for any "retry".
- ISS-RECHARGE-06 (automation runs any task on any CSP's portal) → do not widen portal reads for proof before ownership
  checks.
- ISS-RECHARGE-05 (task list open to any token holder, with names and phones) → a new history must not add customer
  data to that feed (also `12` §5 P8: "Not customer names, not payment data").
- Unknowns: base payout rate in prod; how often CSPs claim without renewing or renew without claiming; who is on which
  flow (step 7 §7; core §9).

### Q6 · How would we know it worked?
- Share of mark-done actions (TAS amount calls) followed by a claim for the same connections within 24 h.
- Claim batch refusal rate and the count of connections blocked by one bad row.
- Time from claim to Compensation OS credit; credits with net wallet effect ≤ 0 (debt offset) per CSP.
- Confirmed windows later re-paused because the claim window had already ended.
- CSP support contacts about "payout not received".
- Connections paused at window end where the CSP had marked done but not claimed (the CSP renewed, the platform thinks
  not).

### Q10 · Is this the right place to intervene?
Yes, at step 7's two-tap claim and at what the CSP sees after it. The behaviour looks irrational (stopping before
claiming) only until you see the screen promising money at the first tap: an **information-flow** problem (`10` §4).
The all-or-nothing batch is a **rule** producing a failure everyone is complying with (`10` §4 Rules). Upstream (step 6)
the task carries the ₹300 constant and ended connections; those feed the problem but do not cause it. A further-upstream
option (proof of ISP renewal) addresses the CSP's other fear but is a bigger change with hazards (ISS-RECHARGE-06). The
mark-done step is a candidate for **removal**: it exists only to quote TAS's amount.

### Options
| # | Option | Kind | Where |
|---|---|---|---|
| A | **One action, honest result (merge mark-done and claim).** "I renewed these N connections on my ISP portal — confirm" sends the claim. The next screen shows per connection: confirmed (window recorded) or not confirmed (with the reason and what to do). No money words before the confirmation stands | Removes/merges a step | Step 7 manual flow |
| B | **Per-connection batch.** The Renewal Validator accepts the good connections and refuses the bad ones individually, instead of one failure refusing all | Rule | Step 7 §3 |
| C | **ISP renewal record per connection, money from its owner.** From Connections, each connection shows its ISP renewal history: date claimed, who claimed, window recorded, and the CSP payout **as Compensation OS credited it** (amount, date, wallet reference, and any amount used to clear a correction debt), or "refused: <reason>". Remove TAS's ₹300 constant from every screen; any amount shown before a credit comes from Compensation OS's rate | Information flow | Step 8 output → CSP app; earnings hand-off |
| D | **Evidence at the source (different place: before the claim).** Where the CSP has a saved portal login, the platform reads the subscriber's ISP plan expiry from the portal and attaches it to the claim ("ISP plan valid till <date>, read from your portal"); manual CSPs can opt into the read | Evidence, rules | Step 7, using the automation precedent (step 7 §5) |
| E | **Fix it in step 6 (different place: the task).** Clean the task list (close tasks for ended connections) so batches stop failing; show the real rate on the task | Upstream data hygiene | Step 6 |

### Recommendation: A + B + C now; D as the next step, gated on ownership checks
**Change, in design terms:**
- **Who does what / rules:** the CSP does one thing in the app — confirms which connections they renewed on their ISP
  portal. That single confirmation is the claim. The confirmation copy names what the CSP is asserting (they renewed on
  their portal), so the app never implies it renewed anything itself.
- **Rules:** each connection is confirmed or refused on its own; refused rows stay in the list with a plain reason
  (connection ended, already confirmed, window not yet due) and the action that fixes it, if any.
- **Information flow:** after confirming, the CSP sees per connection "Confirmed — CSP payout will be credited" and,
  once Compensation OS credits it, "₹<credited> added to wallet on <date>" (or "₹<x> used to clear an earlier
  correction", or "not paid: <reason>"). A per-connection ISP renewal record stays reachable from Connections. Every
  amount comes from Compensation OS (one fact, one owner); TAS's constant is dropped. The payout push also goes to the
  person who made the claim (and still to the Owner), so an Admin can answer `13` §5 "what will I have to tell the owner".
- **States:** no new stored state; the record reads existing ones (window, credit entry). The implementation stage
  decides whether TAS's payout claim field should follow manual claims too.
- **Money:** unchanged per confirmation. Possibly more confirmations (CSPs who used to stop at mark-done).

**What else moves (Q4):** confirmations land at the first tap, so windows, resumes, obligation resolution, task
resolution, payouts and Bonus counts all happen for connections that today sit unclaimed; fewer connections pause at
window end for want of a claim (good for the customer, `12` §2 test 1). Per-connection batches raise confirmation
counts further. Earnings and wallet presentation are other workflows (**unchecked**).

**Total cost and shifted burden (Q7):** A and B are moderate (CSP app flow, gateway, Renewal Validator batch
semantics). C is moderate (a read across Renewal Validator and Compensation OS into the CSP app; the debt-offset
display needs Compensation OS to expose it). It removes the CSP's tracking burden (`12` §7 E3 "less to keep track of")
and support contacts; it shifts **financial exposure to Wiom**: more claims on the CSP's word get paid. That exposure is
the real cost; D is what eventually prices it down.

**Cases outside the normal path (Q8):**
- CSP confirms connections they did not renew (more likely once the claim is one tap): exposure carried by Wiom until
  D; detectable later by portal reads and by "confirmed but customer reports no service" (service-task-to-resolution,
  unchecked). Owner: the team that owns CSP enforcement.
- Claim after the task's claim window ended → a window already over → re-pause (step 7 §3). The confirm screen should
  refuse or warn rather than write a dead window; implementation must decide.
- Settled CSP: confirmation stands, payout refused (step 8 §3): the record must say so plainly, not stay silent.
- Correction debt: shown as "used to clear an earlier correction" — wording must pass `12` §10 screenshot test.
- Admin confirms for the owner: payout goes to the CSP named in the claim (01-actions §Admin); the record says who
  confirmed.
- Customer lapsed meanwhile: obligation dissolves but the payout still stands (step 8 business branches) — leave
  unchanged here; flag to a person.
- Old app versions keep the two-step flow until updated; gateway must accept both.

**Issues touched and how it avoids leaning on them (Q5):** ISS-RECHARGE-07 (A raises claim counts: the design names the
exposure and does not treat confirmations as proof; D is the remedy); ISS-RECHARGE-01/02 (the record calls it "you
confirmed", not "ISP plan renewed till"); ISS-RECHARGE-48 (shows net effect, does not depend on corrections);
ISS-RECHARGE-03 (no retry via the old release route); ISS-RECHARGE-05 (the record is per connection by identifier, adds
no customer names or phones); ISS-RECHARGE-06 (D waits for ownership checks).

### Known and assumed (Q9)
- **Known (folder):** mark-done changes nothing and shows money; claim is separate; batch is all-or-nothing; shown amount
  is TAS's constant; credits clear debt; claimed tasks disappear; no proof in the manual flow.
- **Assumed:** this CSP stopped at mark-done (their words match that screen). **The assumption that could overturn the
  recommendation:** that most CSPs who stop at mark-done **had not actually renewed** on the portal and stop on purpose.
  Then merging the steps would mainly add unearned payouts (ISS-RECHARGE-07), and D (proof) must come first. Queries:
  1. For the last 60 days: connections where TAS's amount was requested (mark-done) with no Renewal Validator
     confirmation for the same task within 48 h; of those, how many paused at window end, and how many were later
     claimed after the pause.
  2. For automation-flow CSPs (where portal results exist): share of portal runs that returned "did not need renewing"
     — a proxy for CSPs renewing outside the app.
  3. Claim batches refused, by refusal reason, and the number of valid connections in each refused batch.
  4. Compensation OS credits per CSP for the last 60 days: gross credit, amount applied to correction debt, net to
     wallet; credits refused for settled CSPs.
  5. For this CSP: the tasks in the batch, their current state, any Renewal Validator window rows from two days ago,
     any Compensation OS credit rows, and which user (role) acted.

**Questions for a person:** may the CSP app show debt offsets; who owns refused-confirmation follow-up; is Wiom willing
to carry more word-based payouts until proof exists. **Implementation stage must confirm in code:** whether any history
screen exists that 01-actions does not list; whether the CSP app reads Compensation OS at all; how the wallet shows a
credit (Payment Settlement OS).

### FACTS RELIED ON
1. `mark ISP renewals done`: no state change; TAS returns ₹300 per connection; screen "₹X commission will be transferred in some time" with a claim button — 01-actions §CSP owner; step 7 §2 manual diagram.
2. `claim the ISP renewal payout` is a separate action that sends the batch claim; success shows "Recharge Successful · You earned ₹X" — 01-actions §CSP owner; step 7 §2.
3. One failing connection fails the whole batch ("Could not release commission"), nothing saved — 01-actions row "claim"; step 7 §2, §3.
4. Renewal Validator checks fields, unused reference, ACTIVE or PAUSED, no window after the claimed start; not the CSP, task, caller or proof — step 7 §3.
5. In the manual flow the CSP renews on the ISP portal outside Wiom; the ISP portal owns that truth — step 7 §1, §2 action 1.
6. Confirmation moves Connection, Supply obligation, ISP renewal task, Compensation OS credit, payout claim DISBURSED, push — step 8 §2; 01-actions row "claim".
7. Compensation OS credits the base rate (prod UNKNOWN), not TAS's ₹300 — step 8 §3; core §7.6.
8. Each credit clears correction debt by as much — step 8 §3, §6 (ISS-RECHARGE-48).
9. Settled CSP: payout refused with an error; window and resume stand — step 8 §2 business branches, §3.
10. Payout-credited push goes to Owner and Manager Plus only — 01-actions §CSP owner row "Push", §Admin.
11. The manual claim never touches the ISP renewal payout claim field; the app reads that field as status — 02-lifecycles ISP renewal payout claim.
12. Resolved tasks drop off the CSP app — 02-lifecycles ISP renewal task ACTION_REQUIRED → RESOLVED.
13. Tasks for ended connections stay open — step 6 §2 business branches; core §5 router row.
14. Claim window fixed at task creation; a late claim writes a window already over → re-pause — step 6 §3; step 7 §3; step 8 business branches.
15. Admin claims pay the CSP named in the claim — 01-actions §Admin.
16. Portal automation can read the subscriber's plan expiry and could serve as proof — step 7 §5 precedents.
17. Each confirmation counts towards the Bonus — step 8 §3; core §8.

### Files read for P2
`00-core.md`; `01-actions.md` (§CSP owner, §Admin); `02-lifecycles.md` (ISP renewal task, payout claim, badge, Portal
run, Supply obligation, Connection, Measures and clocks); `steps/06-isp-renewal-task.md`;
`steps/07-csp-isp-renewal.md`; `steps/08-isp-renewal-outcome.md`; `RECHARGE-TO-ISP-RENEWAL-TERMINOLOGY.md` (grep);
`00-global-context/00-Wiom-Company-Context.md`, `02-Wiom-Strategic-Tradeoffs.md`;
`01-solution-context/10-Wiom-Systems-Thinking.md`, `12-Wiom-CSP-OS-Principles-WIP.md`, `13-CSP-Persona.md`,
`15-Wiom-Evidence-Principles-WIP.md`; `03-interdependence-context/README.md`.

---

## P3 · Technician at a pickup; the customer shows a payment screen

**Router row used (core §5):** "A recharge after the pickup started did not stop it, or the deposit refund vanished"
(Customer section; Connection, Netbox custody, Customer security deposit order; steps 4, 2). Plus step 5, upstream of
step 4 (it starts the pickup: the day-15 lapse check). The **Technician** section of 01-actions covers only install
briefs; the pickup task, the Technician's app during a pickup, and the cancellation of the pickup task belong to
**netbox-recovery** (core §8 Out row; 02-lifecycles Netbox "Owned by netbox-recovery"). I may not read that folder, so
everything about what the Technician's app shows at the door is **outside my files** and recorded as an assumption or a
question; cross-workflow effects are **unchecked**.

### Reporter's claims checked against the folder

| Claim | What the folder says | Verdict |
|---|---|---|
| "A customer whose grace period had run out" | Three different "graces": the customer backend's server status grace (starts the day after expiry and **never ends**), Customer Access Entitlement OS's grace window (about 86 seconds as written, prod UNKNOWN), and the **pickup grace days** (15) after which the day-15 lapse check starts netbox recovery (terminology rows "grace window", "pickup grace days", and the `grace` ambiguity row; step 5 §3) | A pickup starts at the **day-15 lapse check**, not at the end of any "grace period". The word is ambiguous by the folder's own note |
| "The customer showed me a payment screen saying they had already recharged" | The success screen appears three seconds after the payment kit says charged, before any server check or plan; "failed" can precede a later capture; a captured payment can make no plan (01-actions row "pay online"; step 2 §1 exit captured but lost) | The screen is weak evidence either way: it can show success with no plan, and it does not show whether the payment reached the CSP platform |
| "My task doesn't tell me whether that recharge came in before or after I was sent" | Nothing tells the CSP side that a customer recharged; the bell items never arrive (01-actions intro, row "view connections by group"; step 4 §5 "attention framework … never receives it") | Correct as far as this folder shows. What the pickup task itself shows is netbox-recovery's (unchecked) |
| "If I take the Netbox from someone who paid…" / "if I leave it and the recharge never went through…" | A recharge **before** day 15 means the lapse check finds paid and sends no deactivation, so no pickup (step 5 §2 diagram, `else paid, a queued plan counts`). A recharge **after** day 15 sends a rescue intent: Connection PENDING_DEACTIVATION → ACTIVE or PAUSED; Netbox custody CUSTOMER_RECOVERY_PENDING, LOST, WRITTEN_OFF → DEPLOYED; **the open pickup task is cancelled** (02-lifecycles Connection, Netbox; step 4 §2) | By design, a recharge that reaches the CSP platform cancels the pickup without the Technician deciding anything. The Technician's dilemma exists only when that chain fails or is slower than the visit |

### Q1 · Where does this problem live?
- **Step 4** (the recharge reaches the CSP platform), branch "Connection copy reads PENDING_DEACTIVATION → rescue
  intent" (step 4 §2 diagram), handing to netbox-recovery step 5; fed by **step 2** (the recharge) and **step 5** (the
  day-15 lapse check that started the pickup).
- **Actors:** customer (paid in the app), Technician (at the door, on a netbox-recovery pickup task), CSP (carries the
  complaint).
- **Records:** Connection (PENDING_DEACTIVATION), Connection copy in Customer Access Entitlement OS, Netbox custody
  (CUSTOMER_RECOVERY_PENDING), the pickup task (netbox-recovery), the legacy pickup record (customer backend asks the
  legacy task service to close it on every recharge: step 2 §2 action 6), the customer's plan rows, Customer security
  deposit order (→ CLOSED on any plan).

### Q2 · Why does it happen?
The design makes the system, not the Technician, decide: a recharge after day 15 rescues the connection and cancels the
pickup. The doorstep dilemma appears when one link breaks or lags:
1. **The payment made no plan** (captured but lost; older client) — step 2 §1, §2 business branches. The customer
   honestly paid; nothing downstream moves.
2. **The plan was made but *recharge paid* never arrived**, or the bridge has no dead-letter queue (step 4 §4 levers;
   step 4 §1 exit lost).
3. **It landed on the wrong connection:** Customer Recharge Validator takes the customer's **newest connection in any
   state**; a newer booked or ended one takes the recharge and it is ignored (step 4 §2 business branches, §3).
4. **The Connection copy is stale:** the rescue intent reads Customer Access Entitlement OS's copy; a missed event makes
   it wrong (02-lifecycles Connection copy "Stays in step by").
5. **The rescue gate or custody match refuses:** custody moves only when the Netbox's last connection and CSP both match
   (02-lifecycles Netbox transition condition); the gate itself is netbox-recovery's (unchecked).
6. **Timing:** the customer may pay while the Technician is at the door; the chain is asynchronous, and whether a
   cancelled pickup reaches the Technician's app in time is netbox-recovery's (unchecked).
7. **Two pickup records:** the customer backend closes legacy pickup records directly on a recharge (step 2 §2), while
   the CSP platform cancels the TAS pickup task through the rescue. They can disagree; which one the Technician's task
   follows is unknown to me.
8. **No information crosses to the CSP side:** nothing tells the CSP that a customer recharged (01-actions intro;
   core §7.8). The Technician is left to judge a payment screen.
9. **A lapse check can fire early:** the timeline executor's route checks no caller (ISS-RECHARGE-33, step 5 §6), so a
   pickup can start for a customer whose plan had not lapsed.

### Q3 · What can change, and what can't?
- **Can't:** a design that makes the Technician or CSP **verify, collect or enforce payment** — the CSP "never enforces
  payment" (`12` §7 F2), collection sits with Wiom (`13` §6.5; `00` §7; `02` §2). A CSP must not see payment data
  (`12` §5 P8). These are hard.
- **Must hold:** risk follows control (`12` §5 P4): the CSP controls a correct task, not whether a payment landed, so a
  wrong pickup or a returned pickup must not count against them. "If a case seems to need someone's judgement to come
  out right, the rule is wrong" (`12` §11.4, closing section) — the doorstep judgement is the finding. Standing (`12` §7
  S1): never left looking lost in front of a customer. Customer side: attribution comes from evidence and unknown
  defaults to the customer being blameless (`11` §3 C4); value never silently absorbed (`11` §5 P7) — a paid customer
  must not lose the Netbox or the deposit refund silently; cooperation over completion (`11` §5 P4).
- **Can change:** what the pickup task asks the system before collecting, the order of checks before dispatch, and
  reconciliation between customer backend and CSP platform.

### Q4 · What else moves if I change it?
- A rescue moves Connection (→ ACTIVE or PAUSED), Connection copy, Netbox custody (→ DEPLOYED, loss reversal from
  LOST/WRITTEN_OFF), cancels the pickup task (02-lifecycles Connection, Netbox; step 4 §2). A rescue landing PAUSED
  raises a reactive Supply obligation and an ISP renewal task for the CSP (02-lifecycles Connection PENDING_DEACTIVATION
  → PAUSED; step 4 business branches).
- Any plan closes the deposit order, so a refund owed is lost (02-lifecycles Customer security deposit order; step 2
  business branches) — a rescued customer who was owed a refund loses it.
- A held pickup (not collected, not cancelled) leaves Netbox custody at CUSTOMER_RECOVERY_PENDING and Connection at
  PENDING_DEACTIVATION longer; supply obligations stop opening while pending deactivation (02-lifecycles Connection copy).
- Netbox-recovery's pickup payout, technician task metrics and CSP standing: **unchecked** (other workflow).

### Q5 · What's already broken or unknown nearby?
- ISS-RECHARGE-04 (anyone with a gateway token can create *recharge confirmed*; step 4 §6) → **must not treat Customer
  access or a rescue as proof of payment**. A doorstep check must read the payment/plan owner, not CAEO.
- ISS-RECHARGE-09 (validator and CAEO accept any token) → no new route that trusts the named permission.
- ISS-RECHARGE-33 (timeline route checks no caller; lapse can fire early) and ISS-RECHARGE-34 (no replay of *payment
  captured*; one payment can make two plans) → a repair must not replay or grant plans on open routes.
- Unknowns: how often recharges are dropped or land on the wrong connection (step 4 §7); whether customer and account
  identifiers match across customer backend and Connection Lifecycle OS (step 4 §7); who fires timeline events
  (step 5 §7); what the Technician's pickup task shows and how a cancel reaches it (netbox-recovery, not readable here).

### Q6 · How would we know it worked?
- Pickups **completed** for customers with a captured payment between deactivation start and pickup completion (target
  ~0), split by whether a plan row existed and whether a rescue was sent.
- Pickups cancelled by rescue, and the time from capture to cancellation reaching the Technician.
- Doorstep outcomes "customer says paid" (if logged): resolved by the system check vs left to the Technician.
- Complaints from customers whose Netbox was collected after paying; CSP complaints attributed to such pickups.
- Rescues with a lost deposit refund (customer value absorbed).

### Q10 · Is this the right place to intervene?
The symptom shows at the door (netbox-recovery), but it starts **upstream**: at step 2's silent plan loss and step 4's
unreconciled hand-off (wrong connection, dropped message, stale copy). The doorstep is the last place the error can be
caught, not the first. `10` §4 Balancing loops: nothing pulls a paid-but-unrescued customer back; the Technician is the
person "absorbing the difference by hand" (`10` closing section) — repeated manual judgement locates the missing loop.
So the main fix belongs upstream (a reconciliation before dispatch), with a system-owned check at the door as the last
line. Removing the doorstep decision entirely (the Technician never judges payment) is the "remove a step" move.

### Options
| # | Option | Kind | Where |
|---|---|---|---|
| A | **System check at the door (remove the Technician's judgement).** The pickup task has one action, "Customer says they paid — check". The system checks the payment and plan owner (customer backend plan rows, payment captured) for any payment since deactivation started, and returns a decision, not payment data: "Pickup cancelled — leave the Netbox" (and runs the rescue), "Payment being processed — come back later / task on hold", or "No payment found — continue pickup". The Technician never reads the customer's screen | Removes a step; information flow | Doorstep (netbox-recovery task) reading steps 2/4 owners |
| B | **Reconcile before dispatch (different place: upstream of the pickup).** Before a pickup task is assigned and again on the day, compare the customer backend's computed paid status (queued plans count) with Connection PENDING_DEACTIVATION; if the customer has paid, re-drive the rescue by payment reference; if a plan exists on the customer side but not on the CSP platform, repair it | Balancing loop | Between step 2/4 and netbox-recovery dispatch |
| C | **Hold window before collection.** After the day-15 check, Wiom (not the CSP) messages the customer that a pickup is coming, with a recharge link; pickups are dispatched only after a set hold (a setting) | Rule, timing | Step 5 → netbox-recovery |
| D | **Fix the hand-off at step 4.** Route a recharge to the connection that is pending deactivation (not "newest in any state"); add a dead-letter queue on the bridge; reconcile the Connection copy | Rules, structure | Step 4 |

### Recommendation: B as the main fix, A as the doorstep guarantee
**Change, in design terms:**
- **Rules (B):** a pickup is dispatched, and re-confirmed on the day, only for a connection whose customer the customer
  backend's own computed status reads not paid (name it: the wallet-policy status the lapse check already uses, step 5
  §3, so it is one rule, not a fifth status computation). If paid but the connection is still PENDING_DEACTIVATION, the
  system re-drives the rescue by the payment reference through an authenticated internal path; the pickup cancels
  through the existing rescue (no new way to grant plans or to cancel pickups).
- **Information flow and who does what (A):** at the door, the Technician presses one button; the system answers with
  a decision. The Technician sees no amount, date or payment reference (`12` §5 P8). Wiom, not the Technician,
  messages the customer with the outcome ("your Netbox stays" / "we're confirming your payment" / "no payment found,
  here is how to keep or get it back").
- **States:** "on hold, payment being confirmed" is a new condition on the pickup task — a new kind of state is an
  architectural change (`11` §4; `11` §9.3) and belongs to netbox-recovery: **take to a person**. Absent that, the
  fallback is "Technician leaves, task stays open, no penalty".
- **Money and attribution:** a pickup cancelled or held by this check is not a CSP failure and costs the CSP nothing
  (`12` §5 P4). A rescued customer's lost deposit refund must be decided, not absorbed (`11` §5 P7) — flag to
  netbox-recovery.

**What else moves (Q4):** rescues happen earlier and more often (Connection → ACTIVE/PAUSED, custody → DEPLOYED,
deposit order closed, pickup cancelled, possibly a reactive ISP renewal task for the CSP when the rescue lands PAUSED).
Fewer Netboxes return to the warehouse; Netbox earning improves (`00` §4 Financial "no Netbox left deployed without
earning" — a paid customer's Netbox *is* earning). Netbox-recovery's task, payout and metrics: **unchecked**.

**Total cost and shifted burden (Q7):** B is moderate: a pre-dispatch check reading the customer backend and a
re-drive of the existing rescue. A is moderate and sits in netbox-recovery's Technician task (another workflow's
surface). Both remove the Technician's and CSP's judgement and complaint exposure; they shift work onto the system and
onto Wiom's customer messaging. A small human queue remains for "payment captured, no plan, cannot auto-repair" (same
queue as P1's reconciliation; owner UNKNOWN). Passes cash-flow fit and automation; strengthens the platform test (CSP
stays out of collection).

**Cases outside the normal path (Q8):**
- Customer pays at the door while the Technician waits: A's check may say "being processed"; Technician leaves without
  penalty; B's next pass cancels or re-dispatches. The Technician must not wait indefinitely (`11` §7 "extend the case"
  is settled no).
- Fake or old payment screen: A ignores the screen; only the owner of the payment fact decides. No accusation of the
  customer (`11` §3 C4).
- Payment captured but plan never made (P1's failure): A says "being processed"; the reconciliation repairs or refunds.
- Recharge landed on another (newer) connection of the same customer: B detects via customer-level paid status vs the
  pending-deactivation connection; the repair must target the right connection (step 4 §3) — implementation decides.
- Customer paid before day 15 but a pickup exists anyway (early-fired lapse check, ISS-RECHARGE-33): B cancels it; this
  also surfaces how often the lapse fires wrongly.
- Netbox already collected before the payment: outside this design (netbox-recovery's return path).
- Admin or Technician presses the check for every pickup: harmless, it is a read plus a rescue that already dedupes by
  connection and payment reference (step 4 §3).

**Issues touched and how it avoids leaning on them (Q5):** ISS-RECHARGE-04/09 (the check reads the customer backend and
payment owner, never CAEO's access state, and adds no permission-trusting route); ISS-RECHARGE-33/34 (re-drive uses an
authenticated path keyed by payment reference, never replays *payment captured*, never grants a plan); step 4's
newest-connection rule is not relied on for the rescue target.

### Known and assumed (Q9)
- **Known (folder):** recharge after day 15 rescues and cancels the pickup; before day 15 no pickup starts; the hand-off
  can drop, misroute or arrive stale; the payment screen precedes the server; the CSP side is never told of a recharge.
- **Assumed:** that the Technician's task does reflect a rescue cancellation when the chain works (netbox-recovery,
  unchecked), so the doorstep cases are the chain's failures and lags, not every recharge.
- **The assumption that could overturn it:** if most doorstep "I already paid" cases are customers whose payment
  **reached** the CSP platform and was rescued, but the cancel never reached the Technician's app, then the defect is in
  netbox-recovery's task delivery and B adds little; A (or a fix to cancel delivery) is the whole answer. Queries:
  1. Pickups (netbox-recovery) started in the last 90 days, joined to captured payments for the same customer between
     deactivation start and pickup completion: counts by outcome (rescued and cancelled / rescued but pickup completed /
     no rescue sent).
  2. For "no rescue sent": whether a customer backend plan row exists; whether *recharge paid* reached the bridge and
     Customer Recharge Validator; which connection it landed on vs the pending-deactivation one.
  3. Time from capture to pickup cancellation, and from cancellation to the Technician's task closing.
  4. Pickups started where the wallet-policy status read paid at the lapse check time (early-fired lapse checks).
  5. Rescued customers whose deposit refund order was closed with money owed.

**Questions for a person:** whether a "held, payment being confirmed" pickup state is acceptable (architectural, owned by
netbox-recovery); how the pickup is counted for the CSP when the system cancels it at the door; who decides the lost
deposit refund on a rescue. **Implementation stage must confirm in code:** what the Technician's pickup task shows and
how a cancel reaches it; which pickup record (legacy or TAS) the Technician works from; the rescue gate's conditions.

### FACTS RELIED ON
1. Pickup starts at the day-15 lapse check, which sends a deactivation request unless the wallet-policy status reads paid; queued plans count — step 5 §2 diagram, §3; 02-lifecycles Connection ACTIVE, PAUSED → PENDING_DEACTIVATION.
2. Three different "grace" meanings; server grace never ends; CAEO grace window about 86 seconds; pickup grace days 15 — terminology rows "grace window", "pickup grace days", `grace` ambiguity; step 5 §3.
3. A recharge confirmed while Connection copy reads PENDING_DEACTIVATION sends a rescue intent — 02-lifecycles Customer access "No state change, but…"; step 4 §2.
4. Rescue moves Connection PENDING_DEACTIVATION → ACTIVE or PAUSED by the window — 02-lifecycles Connection.
5. Rescue moves Netbox custody CUSTOMER_RECOVERY_PENDING, LOST, WRITTEN_OFF → DEPLOYED and cancels the open pickup task, only if last connection and CSP match — 02-lifecycles Netbox.
6. A rescue landing PAUSED raises a reactive obligation and ISP renewal task — 02-lifecycles Connection; step 4 business branches.
7. The customer backend closes legacy cash-collection and pickup records on every recharge — step 2 §2 action 6.
8. Every plan closes the deposit order; a refund owed is lost — 02-lifecycles Customer security deposit order; step 2 business branches.
9. Customer Recharge Validator takes the newest connection in any state — step 4 §2, §3.
10. Bridge has no dead-letter queue; recharges can be lost — step 4 §4, §1.
11. The rescue reads the Connection copy, which a missed event makes wrong — 02-lifecycles Connection copy.
12. The app's success screen precedes server confirmation and plan creation — 01-actions row "pay online".
13. Nothing tells the CSP that a customer recharged; bell items never arrive — 01-actions intro and row "view connections by group"; step 4 §5.
14. *Recharge confirmed* can be created by any gateway token holder — step 4 §6 (ISS-RECHARGE-04).
15. The timeline route checks no caller; a lapse check can fire early — step 5 §6 (ISS-RECHARGE-33).
16. Netbox custody and the pickup are owned by netbox-recovery — 02-lifecycles Netbox; core §8.

### Files read for P3
`00-core.md`; `01-actions.md` (intro, §Customer, §Technician, §CSP owner row "view connections"); `02-lifecycles.md`
(Customer access, Connection copy, Connection, Netbox, Customer security deposit order, Supply obligation);
`steps/02-customer-recharge.md`; `steps/04-recharge-validated.md`; `steps/05-expiry-grace-lapse.md`;
`RECHARGE-TO-ISP-RENEWAL-TERMINOLOGY.md` (grep: grace, pickup); `00-global-context/00-Wiom-Company-Context.md`,
`02-Wiom-Strategic-Tradeoffs.md`; `01-solution-context/10`, `11`, `12`, `13`, `15`;
`03-interdependence-context/README.md`. Not read and needed: the netbox-recovery folder (outside my allowed files).
