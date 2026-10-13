# Round 1 answers: recharge-to-isp-renewal (solver, 2026-10-10)

Folder read: `context/02-workflow-context/recharge-to-isp-renewal/` (DRAFT, as of 2026-10-09). Paths below are
relative to that folder unless they name `00-global-context/`, `01-solution-context/` or a sibling folder. The
interdependence context is not built (its README says so), so every effect across workflows is checked only
against the core's §8 hand-offs, and is otherwise unchecked. No data was queried; queries are written out instead.

---

## P1. Customer: does recharging early throw away the days I have left?

### Check the reporter's claim first

The customer believes an early recharge may start "the new count straight away" and lose days already paid for.
**As built, it does not.** The customer backend starts a new plan at the latest end of any plan row if that end is
still ahead, otherwise now (`02-lifecycles.md` Measures and clocks, "Plan rows"; `steps/02-customer-recharge.md` §3
"Start of the new plan"; branch "Recharge before the end → the new plan queues behind the current one"). The day-15
lapse check counts queued plans as paid (`steps/05-expiry-grace-lapse.md` §3, "Status the lapse check reads"). The
CSP platform's copy is consistent with this: Customer Recharge Validator sends an end of "plan start plus the full
plan", and Customer Access Entitlement OS keeps the later end and ignores an older one (`steps/04-recharge-validated.md`
§3). So the fear is real but the loss it fears is not what the server does, with two caveats the implementation stage
must close (below: the app's own advance-pay flag, and old app versions that make no plan).

The problem is therefore that **the customer cannot see the rule or the result**, and one rule elsewhere rewards the
waiting the customer is tempted into.

### Q1. Where does this problem live?

- **Step:** step 2, the customer recharges (`steps/02-customer-recharge.md` §1–2), with its decision made earlier, on
  the chat home and in the reminders of step 5 (`steps/05-expiry-grace-lapse.md` §2).
- **Actor and actions:** Customer (`01-actions.md` Customer): "Chat: read the status banner", "Messages: read
  reminders", "Customer app: pick a plan and see the bill", "Customer app: pay online…" (success screen),
  "Customer app: view payment history", "Messages: read the recharge messages".
- **Records:** plan rows in the customer backend (no status field; `02-lifecycles.md` Measures and clocks) and
  Timeline event (`02-lifecycles.md` Timeline event: every plan slice moves the account's events to the new end).
- Router row used: "The customer cannot tell how many days are left…" → Customer, Timeline event, steps 1, 5, 2
  (`00-core.md` §5).

### Q2. Why does it happen?

1. **No screen shows the current plan end or days left.** "No screen shows the current plan end, days left or a grace
   countdown" (`01-actions.md` Customer, intro). The banner reads "Live" for the whole live period and through the
   expiry day (`01-actions.md` banner row; `steps/05-expiry-grace-lapse.md` §2 note).
2. **The one place the rule shows is indirect, and computed by the app, not the server.** The bill shows "a date range
   the app works out: from the current plan end if still ahead, else today", and the created plan "can differ: the
   app sends its own advance-pay flag" (`01-actions.md` "pick a plan and see the bill"; `steps/02-customer-recharge.md`
   §3). A date range is not a statement that nothing is lost.
3. **The success screen points the other way.** It shows "Plan: N days", the **phone's date** and the transaction id,
   before the server has made any plan (`01-actions.md` "pay online…"). Today's date beside "N days" reads as "N days
   from today".
4. **The confirming message is unreadable from here.** The payment-success chat message carries the new plan end, but
   its wording is not in the repos read (`01-actions.md` "read the recharge messages"; `steps/02-customer-recharge.md`
   §7). Payment history shows bill periods, queued plans included (`01-actions.md` "view payment history"), which a
   customer would have to look for after paying.
5. **A rule rewards waiting.** Recharge offers reach customers "whose plan ended between its audience window's start
   and end days ago" (`steps/02-customer-recharge.md` §3, Recharge offers), and the Wiom Hub offer form describes the
   window as "days until the plan ends" while "the server counts days since it ended" (`01-actions.md` Other Wiom
   staff, "create and publish a recharge offer"). A customer who recharges early can never receive offer free days;
   one who lets the plan run out can. The system pays for the behaviour the customer is trying to avoid.
6. **Mental model.** The first-time buyer's whole model is mobile recharge (`01-solution-context/14-Customer-Persona.md`
   §2); he fears "the unanswered specific… what happens to the money I already paid". The question in P1 is exactly
   such a specific, and nothing answers it.

### Q4. What else moves if I change it?

- **If only what the customer is shown changes** (the recommendation): no record moves. The plan end is read from the
  customer backend's plan rows, which already drive the timeline events, the day-15 lapse check and the end sent to
  the CSP platform (`02-lifecycles.md` Measures and clocks; `steps/04-recharge-validated.md` §3). The CSP side never
  sees the customer's screens (`01-actions.md` intro).
- **If the start rule itself changed** (rejected below): every timeline event, the day-15 lapse check and pickup start
  (netbox-recovery hand-off, `00-core.md` §8), the autopay debit time, the end sent to Customer Access Entitlement OS,
  and through it the Renewal Validator's re-sent "window approaching" and so the CSP's proactive ISP renewal tasks
  (`steps/04-recharge-validated.md` action 5; `steps/06-isp-renewal-task.md` branch "Customer recharges after the
  warning went out") would all move. The start rule is listed as an Engineering lever, "Whether early recharges
  stack" (`steps/02-customer-recharge.md` §4).
- **If the offer audience rule changes:** which customers see offer free days, and the reward credits in the customer
  offer service (`02-lifecycles.md` Recharge offer, Reward). No CSP money moves on a customer recharge
  (`steps/02-customer-recharge.md` §3 Money).

### Q10. Is this the right place to intervene?

The symptom is a decision the customer makes **before** reaching the bill: whether to open plans at all, prompted by
the banner and the reminders (`00-core.md` §4 journey: step 5 → step 2). Fixing only the bill or the success screen
reaches customers who have already decided to pay early; the people who wait never see it. So the intervention
belongs upstream, on the chat home and in the pre-expiry reminders, and on the bill and success screen as
confirmation. This is an information-flow problem in `01-solution-context/10-Wiom-Systems-Thinking.md` §2 terms
("someone acts against their own interest… cannot see the consequence"), plus a rules problem in the offer audience
(the rule pays for lapsing). Removing the step (autopay) is considered as option B; it does not fit the customers this
affects (Q3).

### Q3. What can change, and what can't?

- **Cannot change:** the stacking itself. It is what keeps paid-for value from disappearing; "Value is never silently
  absorbed" and "the one that governs the rest" (`01-solution-context/11-Wiom-Customer-OS-Principles-WIP.md` §5 P7 and
  closing). PayG and the customer's choice of duration are settled (`00-global-context/02-Wiom-Strategic-Tradeoffs.md`
  §3; `00-global-context/00-Wiom-Company-Context.md` §4 Product). Cash-flow fit is a hard limit (`00-Wiom-Company-Context.md`
  §5): anything that pushes a customer to pay before they can afford it fails.
- **One fact, one owner** (`11-…Principles-WIP.md` §3 C1): the plan end is owned by the customer backend's plan rows.
  The app must stop working out its own dates and show the owner's value.
- **Bound by §9 of the customer principles:** tell the customer what is true in plain terms; state no thresholds.
  Persona rule: the first-time buyer reads an explanation of the recharge model as condescension and detail as a
  warning (`14-Customer-Persona.md` §2, §5), so show a fact (a date) rather than explain a policy.
- **Can change:** what the app and messages show; the offer audience rule (a setting and a rule in the customer offer
  service, `steps/02-customer-recharge.md` §4).

### Q5. What's already broken or unknown nearby?

- ISS-RECHARGE-33: plan routes check no caller; must not build a new way to grant plans on them
  (`steps/02-customer-recharge.md` §6). The recommendation grants nothing.
- ISS-RECHARGE-34: one payment can make two plans; must not add consumers of *payment captured*. The recommendation
  reads plan rows; it does not consume the payment message.
- ISS-RECHARGE-44: a refunded recharge keeps its days (`steps/02-customer-recharge.md` §6). A days-left figure will
  include refunded days until that defect is fixed; the screen must not be used as a refund record.
- Four status computations answer "paid?" differently (`00-core.md` §7.9; `steps/05-expiry-grace-lapse.md` §5
  precedent: "any new rule should name which one it uses"). The recommendation shows the plan end itself, not any of
  the four statuses.
- Success is shown before the server confirms, and a recharge can be lost after capture (`01-actions.md` "pay
  online…"; `steps/02-customer-recharge.md` §1 "Exit, captured but lost"). Unknowns: who fires timeline events and
  how late; what stops internet at expiry (`00-core.md` §9). These do not block the design but bound what the screen
  may promise: it may state the plan end, not that service will stop at that minute.

### Q6. How would we know it worked?

Metric identifiers must be taken from the analytics layer (`01-solution-context/15-Wiom-Evidence-Principles-WIP.md` §4.1);
none was available here. Queries to run before and after:
1. Recharge timing: for each captured recharge, `capture_time − previous latest plan end`; distribution and share
   captured before the end (target: share before the end rises; share in the post-expiry gap falls).
2. Gap days: days between a plan end and the next plan's start, per customer, PayG plans only (E7: a gap is not churn;
   compare like cohorts).
3. Customer contacts and chat messages mentioning lost or missing days, before and after.
4. Offer free days by recharge timing: rewards credited to customers who recharged after the end vs before (to size
   the incentive in Q2.5).

### Options

| Option | What changes | Place in the journey | Judgement |
|---|---|---|---|
| **A. Show the plan end where the decision is made** (recommended) | Chat home shows "Plan ends <date> · <n> days left" read from the customer backend's plan rows; the bill says the new plan starts after the current one ends and gives the new end from the server's rule; the success screen shows the new plan end once the server has made the plan (instead of the phone's date); pre-expiry reminders carry the plan end and that recharging now adds the days after it | Step 5 (chat home, reminders) and step 2 (bill, success) | Pure information flow; no record moves |
| **B. Remove the timing decision: autopay** (removes a step) | Offer autopay to PayG customers so the plan renews without a decision | Step 3 | Autopay runs only for plans of 28 days or more, the app always sends opt-in off, restart has no route (`01-actions.md` autopay rows; `02-lifecycles.md` Measures and clocks). A debit on uneven cash flow strains the cash-flow-fit hard limit. Not the fix for PayG |
| **C. Stop rewarding the lapse** (different place: the offer rules) | Recharge offer audiences counted as the form describes (days until the plan ends), or offers that pay the same whether the customer recharges before or after the end | Step 2's offer engine, set in Wiom Hub | Removes the incentive to wait; needs the offer owner's intent (it may be a deliberate win-back tool) |
| D. Messages only | Reminder texts state the plan end and that days stack | Step 5 | Cheapest, but texts are outside the repos read and the app drops pushes while open (`01-actions.md` reminders row); leaves the bill and success screen contradicting it |
| E. Start a new plan at payment (rejected) | Change the start rule | Step 2 rule | Would make the fear true; breaks P7. Listed to rule out |

### Recommendation: A, with C put to the offer owner

**The change, in rules, states, information, money and who does what:**
- **Information:** one value, the customer's plan end (latest end of any plan row, queued plans included, owned by
  the customer backend), shown on the chat home, in the plan list header and on the bill. The bill's start date comes
  from the server's rule, not the app's computation. The success screen waits for the plan to exist and shows the
  new plan end, not the phone's date. Pre-expiry reminders carry the date. Plain words, no explanation of the model.
- **Rules:** none change in the plan path. Separately, ask the offer owner whether the "days since it ended"
  audience is intended (C).
- **States, money, actors:** no change. No CSP impact.

**Q7, cost and shifted burden.** Small: one read of an existing value, screen and message copy, and making the
success screen wait for the server (it already polls for up to 30 seconds on the non-charged path). Burden shifted:
none onto CSPs or staff; fewer "did I lose days" contacts for the Wiom CX team. Benefit: removes a reason to let the
plan run out, which is a gap in service and a step towards the day-15 lapse check and pickup.

**Q8, cases outside the normal path, and who handles them.**
- Payment captured but plan lost in the customer backend (`steps/02-customer-recharge.md` §1): the new end will not
  appear; today nobody is told. The screen exposes it, so the Wiom CX team needs a path (chat → Plan & Billing).
  Without the app's "success" before the server answers, the customer sees "processing" rather than a false success.
- App says failed, payment lands later, two plans (`01-actions.md` "retry payment"): the end shown is the true,
  longer one; refund handling stays with the Wiom CX team.
- Offer free days refused because the offer ended (`steps/02-customer-recharge.md` branch): the server's end shows
  the truth, which differs from the offer bill; the bill should not promise free days the server has not credited.
- Older app versions make no plan (`steps/02-customer-recharge.md` branch): they also will not get the new screens;
  implementation must say how many remain.
- Refunded recharge keeps its days (ISS-RECHARGE-44): days left are overstated for those customers until fixed.
- Customer with several connections: the recharge lands on the newest connection (ISS-RECHARGE-13); the plan end is
  per customer account, so show it per account, not per connection.
- After the end: show "Plan ended <date>" and that a recharge starts now; never a countdown to pickup (customer
  principles §7: "Tell them they are at risk so they engage" is settled no).

### Known and assumed (Q9)

- **Known (from the folder):** the server stacks; the app shows no plan end; the success screen shows the phone's
  date; the offer audience counts days since the end.
- **The assumption that could overturn it:** that every early recharge really queues behind the current plan. The
  app "sends its own advance-pay flag, which the customer backend also reads" (`steps/02-customer-recharge.md` §3), and
  the folder does not say what a false or missing flag does. If some app versions or flag values start the plan now,
  the customer's fear is true for them and the fix is a rule fix (make the server ignore the app's flag), not a
  screen.
- **Queries to test it:** (1) for every plan row created by a captured payment whose previous latest plan end was
  after the capture time, count rows whose start is earlier than that previous end (overlapping days = lost days),
  split by app version and by the advance-pay flag value; (2) count captured payments that made no plan row, by app
  version; (3) customers whose first-plan days and next recharge overlap (first plan at install, step 1, starts at
  activation).
- **Second assumption:** that customers delay because of this fear. Test with query Q6.1 split by customers who had a
  prior early recharge vs not; and the offer-timing query Q6.4.

### Questions for a person, and what the implementation stage must confirm in code

- Offer owner: is the "days since the plan ended" audience intended as a win-back rule? If yes, say so on the form
  and decide whether early recharges should get an equivalent.
- Message owner: the current wording of the payment-success chat message and the pre-expiry reminders.
- Code: what the advance-pay flag does to the start; whether any path (reward plans, autopay, booking-offer plans)
  starts at now while a plan is running; the exact success-screen behaviour on scan-to-pay.

### FACTS RELIED ON

1. A recharge starts at the latest end of any plan row if still ahead, else now. `02-lifecycles.md` Measures and
   clocks; `steps/02-customer-recharge.md` §3 and branch "Recharge before the end".
2. The lapse check counts queued plans as paid. `steps/05-expiry-grace-lapse.md` §3.
3. The end sent to the CSP platform is plan start plus the full plan; Customer Access Entitlement OS overwrites and
   ignores an older end. `steps/04-recharge-validated.md` §3; `02-lifecycles.md` Measures and clocks.
4. No customer screen shows plan end, days left or grace countdown. `01-actions.md` Customer intro.
5. The bill's date range is computed by the app; the app sends its own advance-pay flag; the created plan can
   differ. `01-actions.md` "pick a plan and see the bill"; `steps/02-customer-recharge.md` §3.
6. The success screen shows "Plan: N days", the phone's date, before any plan exists. `01-actions.md` "pay online…".
7. The payment-success chat message carries the new plan end; texts not in repos. `01-actions.md` "read the recharge
   messages"; `steps/02-customer-recharge.md` §7.
8. Payment history shows bill periods including queued plans. `01-actions.md` "view payment history".
9. Recharge offers target customers whose plan ended N days ago; the form says days until the end.
   `steps/02-customer-recharge.md` §3; `01-actions.md` "create and publish a recharge offer".
10. Banner shows "Live" through the expiry day; grace from the next day. `01-actions.md` banner row;
    `steps/05-expiry-grace-lapse.md` §3.
11. Autopay only for plans of 28 days or more; opt-in always off in the app; restart has no route. `01-actions.md`
    autopay rows and note; `02-lifecycles.md` Measures and clocks.
12. Every plan slice moves the timeline events to the new end. `02-lifecycles.md` Timeline event.
13. What stops internet at expiry is UNKNOWN. `00-core.md` §9; `steps/05-expiry-grace-lapse.md` §7.
14. Older app versions make no plan. `steps/02-customer-recharge.md` business branches.
15. The first plan's days start at activation (speed-test step); the Technician, the text and the chat message state
    them differently; nothing later says how many are left. `steps/01-first-plan-at-install.md` §3;
    `01-actions.md` "read the install messages".

### Files read for P1

`USING-WORKFLOW-CONTEXT.md`; `00-core.md` (all); `01-actions.md` (all; used: Customer, Other Wiom staff offer rows);
`02-lifecycles.md` (intro, Timeline event, Customer access, Measures and clocks); `steps/02-customer-recharge.md`,
`steps/05-expiry-grace-lapse.md` (router steps); `steps/04-recharge-validated.md` (gap: whether the CSP platform's end
also stacks); `steps/01-first-plan-at-install.md` §1–3 (router step: the first plan's days start at activation and
three tellers state them differently, so a customer recharging early in the first plan has the least idea of the
end; this adds weight to showing the end, and changes nothing else);
`RECHARGE-TO-ISP-RENEWAL-TERMINOLOGY.md` §1 ("queued plan"). Global: `00-global-context/00-Wiom-Company-Context.md`,
`00-global-context/02-Wiom-Strategic-Tradeoffs.md`, `01-solution-context/11-Wiom-Customer-OS-Principles-WIP.md`,
`01-solution-context/10-Wiom-Systems-Thinking.md`, `01-solution-context/14-Customer-Persona.md`,
`01-solution-context/15-Wiom-Evidence-Principles-WIP.md`; `03-interdependence-context/README.md` (not built).

---

## P2. CSP: a customer says they "already recharged", but the connection is still on my ISP renewal list

### Check the reporter's claims first

1. **"They already recharged on their own" conflates two events.** A customer **recharge** is the customer paying Wiom
   for a plan; an **ISP renewal** is the CSP renewing the ISP plan for the connection on its ISP's portal. "Different
   events with different payers, payees and lengths", on two separate clocks (`00-core.md` §1;
   `RECHARGE-TO-ISP-RENEWAL-TERMINOLOGY.md` "The line this folder never crosses"). Nothing a customer does renews the
   CSP's ISP plan; the CSP holds the ISP relationship (`00-global-context/00-Wiom-Company-Context.md` §1, §7).
2. **The customer's recharge is the reason the row is there, not a reason to skip it.** A proactive ISP renewal task
   opens only when "the customer entitlement end is after the window end" (`steps/06-isp-renewal-task.md` §3,
   Proactive conditions; `02-lifecycles.md` Supply obligation (new) → OPEN). A recharge after the warning makes the
   Renewal Validator re-send it so a task can open (`steps/04-recharge-validated.md` action 5;
   `steps/06-isp-renewal-task.md` branch). A recharge on a paused connection opens a reactive task: "the CSP must renew
   the ISP plan before the customer gets service" (`steps/04-recharge-validated.md` branch).
3. **"Looking exactly like every other one" is true.** A row shows customer name, masked phone, Netbox identifier,
   speed and address; nothing about why it is owed, the window end, or that the customer recharged
   (`01-actions.md` CSP owner, "open the ISP renewal list"; "view connections by group": "nothing tells the CSP that a
   customer recharged").
4. **"Wastes money I won't get back" is mostly not so, as built.** The payout follows the claim: when the customer
   lapses after the CSP renewed, "the payout still stands because it follows the claim" (`steps/08-isp-renewal-outcome.md`
   branch "Customer lapsed meanwhile"). Whether the payout covers the ISP plan's cost is a commercial value not in
   these files.
5. **But the list is not always right**, so the CSP's suspicion is sometimes correct for the wrong reason: tasks for
   ended connections stay open; a reactive task stays for a lapsed customer; with no expiry poll, a proactive task
   stays for a lapsed customer; exiting and suspended CSPs still get tasks (`steps/06-isp-renewal-task.md` §1 and
   branches; `steps/05-expiry-grace-lapse.md` branches; `02-lifecycles.md` Supply obligation closing note, ISP renewal
   task CANCELLED "nothing delivers those events").

### Q1. Where does this problem live?

- **Steps:** step 6 (the task is raised with no reason or due date the CSP can read, `steps/06-isp-renewal-task.md`
  §2) and step 7 (the CSP works the list and decides, `steps/07-csp-isp-renewal.md` §2 manual claim flow); upstream,
  step 4 (the customer's recharge reaches the CSP platform and opens or re-raises the task) and step 5 (lapse should
  dissolve tasks, and may not); downstream, step 8 (a skipped renewal pauses the connection).
- **Actor:** CSP owner (and Admin), `01-actions.md` CSP owner: "Push: read a new ISP renewal task", "open the ISP
  renewal list", "mark ISP renewals done", "view connections by group".
- **Records:** ISP renewal task (TAS) and Supply obligation (Customer Access Entitlement OS), `02-lifecycles.md`;
  Connection for the pause.
- Router row used: "The CSP got no ISP renewal task… or is asked for a customer who stopped paying" → CSP owner;
  Supply obligation, ISP renewal task; steps 6, 5, 8 (`00-core.md` §5).

### Q2. Why does it happen?

1. **Information gap by design:** "The customer side and the CSP side never see each other" (`01-actions.md` intro;
   `00-core.md` §7.8). The CSP hears the customer's version ("I paid") and has nothing from Wiom to set against it.
2. **The task carries no reason the CSP can read.** The obligation's reason (proactive, reactive) "is a condition, not
   a state; its resolution reason travels only on the event" (`02-lifecycles.md` Supply obligation). The row shows no
   window end; the countdown "moves nothing" and badges never change (`01-actions.md` "open the ISP renewal list";
   `02-lifecycles.md` ISP renewal task badge).
3. **The words collide.** The code and the CSP app call ISP renewals "recharges": "pending recharge" group, "Earn
   ₹… on each recharge", the dialog "Did you recharge N connections?", the wallet's "Recharge" filter and "You earn
   ₹X on each customer recharge" (`01-actions.md` CSP owner rows). A CSP told by the app that his work is "recharge"
   and by a customer that she "recharged" has every reason to think they are the same thing.
4. **The list mixes owed and not-owed rows.** See claim check 5. A CSP who has learned that some rows are stale will
   reasonably start treating a customer's word as a filter. The system has taught him to use judgement.
5. **Incentive and fear:** the persona's named fear is exactly this case: "What if the customer comes back saying they
   paid and the internet is still off — he is the one standing there, with nothing in writing"
   (`01-solution-context/13-CSP-Persona.md` §3). He "will not interpret an ambiguous state".

### Q4. What else moves if I change it?

- **Showing the reason and window end on the row:** reads what already exists (the obligation's stored window end,
  `02-lifecycles.md` Supply obligation (new) → OPEN "Stores the window end"; TAS's claim window, Measures and clocks).
  The reason would have to be carried onto the task, a new field on TAS's row, not a new state.
- **Closing tasks that are not owed** (connection ended, CSP changed, customer lapsed on the reactive path): moves
  ISP renewal task ACTION_REQUIRED → CANCELLED or RESOLVED, Supply obligation OPEN → DISSOLVED, and the CSP app's card
  and "pending recharge" count (`02-lifecycles.md` ISP renewal task, Supply obligation). It touches the hand-offs
  with exit and enforcement (`00-core.md` §8: subscriptions never registered) and with netbox-recovery (a lapse
  deactivation). Wiom Hub's "view a CSP's pending ISP renewals" reads the same tasks (`01-actions.md` Other Wiom staff).
- **What a skipped renewal moves** (why it matters): window expired → Connection: ACTIVE → PAUSED → Customer access
  CAEO_STATE_BLOCKED_BY_SUPPLY → reactive task (`steps/08-isp-renewal-outcome.md` §2). Across the hand-off, a paused
  connection reads to the customer as supply down; intake routes a restore task to the same CSP beside the open ISP
  renewal task, "and nothing links the two" (sibling `service-task-to-resolution/00-core.md` §8, Shared row). Effects
  beyond that row are unchecked (interdependence context not built).
- **Copy changes** to the CSP app words move nothing on the server.

### Q10. Is this the right place to intervene?

The problem shows at step 7, in the CSP's hands, but it starts at step 6: the system raises a task without telling
the CSP the one fact that settles his dilemma ("this connection's ISP plan ends on <date>; Wiom has a paying customer
on it, so it is owed"), and keeps rows that are not owed, so it trains him to judge for himself
(`00-core.md` §4 journey: S6 → S7). Adding information at step 7 alone cannot fix a list that is sometimes wrong;
fixing step 6's correctness and what it says removes the need for the CSP's judgement altogether, which is what the
CSP principles call for ("If a case seems to need someone's judgement to come out right, the rule is wrong",
`01-solution-context/12-Wiom-CSP-OS-Principles-WIP.md` closing; §11.4). Information flow and rules are the two
leverage points (`01-solution-context/10-Wiom-Systems-Thinking.md` §2). Removing the step (automation renews for the
CSP) is option B and is not ready.

### Q3. What can change, and what can't?

- **Cannot change:** the customer is Wiom's and the CSP never collects or verifies payment (`00-Wiom-Company-Context.md`
  §5 structural boundary, §7; `12-…Principles-WIP.md` §5 P2, §7 F2 "they never enforce payment"). So the design must
  not ask the CSP to check what a customer paid, nor show him customer payment data (`12-…` §5 P8 "Not customer
  names, not payment data"). Wiom must not hold the ISP relationship (platform hard limit), so Wiom cannot renew on
  its own account.
- **Must pass all four gate tests** (`12-…` §2, §11.1): customer as volume grows and across CSPs (a renewal skipped on
  a customer's word fails the customer), taking part, standing (S1 "never left looking small"; the CSP needs
  something to show).
- **Risk follows control** (`12-…` §5 P4): churn is Wiom's risk. A CSP who renews and the customer then lapses must
  not carry the loss; as built the payout already follows the claim.
- **Language:** "ISP renewal for the CSP's upstream purchase, never recharge"; "CSP payout, never commission"
  (`12-…` §11.5). The app's "recharge" and "commission" wording breaks this.
- **Can change:** what the row says, the app's words, which rows stay on the list.

### Q5. What's already broken or unknown nearby?

- ISS-RECHARGE-05: the task list with customer names and phones is open to any token holder; **must not add customer
  data to this feed** (`steps/06-isp-renewal-task.md` §6). The recommendation adds no customer data: the window end and
  reason are the connection's, not the customer's.
- ISS-RECHARGE-09: sweeps and handlers accept any caller; must not depend on who calls the sweeps. The proactive task
  depends on a sweep caller that is UNKNOWN (`00-core.md` §7.2, §9). The recommendation does not add a dependency;
  it does need the expiry poll to run for lapse dissolution (unknown).
- Exit and enforcement subscriptions never registered; CANCELLED never delivered (`02-lifecycles.md` ISP renewal task).
- Badge and countdown never move; the attention framework's bell items never arrive (`01-actions.md` CSP owner).
- ISS-RECHARGE-01/07: the claim rests on the CSP's word (step 7 §6). This design does not lean on claims.
- Unknowns: who calls the sweeps and expiry poll; what a pause does to the customer's internet; how many open tasks
  belong to ended connections (`steps/06-isp-renewal-task.md` §7; `steps/08-isp-renewal-outcome.md` §7).

### Q6. How would we know it worked?

Queries (metric identifiers to be taken from the analytics layer):
1. Share of ISP renewal tasks claimed before their window end (proactive success) vs connections paused, per CSP per
   week (`12-…` §3: judge by the week).
2. Pauses whose customer recharged before the window end: Connection ACTIVE → PAUSED where the customer's plan end
   (customer backend) was after the window end. This is the skipped-on-a-customer's-word case; target falls.
3. Restore tasks raised on a PAUSED connection with an open ISP renewal task (sibling hand-off row): target falls.
4. Open ISP renewal tasks whose connection is DEACTIVATED or PENDING_DEACTIVATION, or whose customer entitlement has
   ended: target zero.
5. CSP listening channel: contacts about "customer says already paid" (qualitative).

### Options

| Option | What changes | Place in the journey | Judgement |
|---|---|---|---|
| **A. A list the CSP can act on without judgement** (recommended) | Every row is owed (close tasks for ended connections, changed CSPs and lapsed customers); every row says why and by when ("ISP plan ends <date>" or "Connection on hold until renewed"); one fixed line on the list: a Wiom customer's recharge pays Wiom for their plan and never renews your ISP plan; after a confirmed claim, the row and Connections show "Renewed until <date>" to show the customer | Step 6 (task content, list correctness) and step 7 (list screen, words) | Information flow and rules; no customer data added |
| **B. Remove the step: Wiom's portal automation renews** (removes a step) | Automation runs the ISP renewal from the CSP's saved login as soon as the task opens | Step 7, automation flow | Removes the decision, but automation success is not proof (ISS-RECHARGE-54), runs any task on any CSP's portal (ISS-RECHARGE-06), covers only seeded portal families, and no code writes the per-CSP setting (`steps/07-csp-isp-renewal.md` §3–4, §6). The hazards forbid widening it before ownership checks. Direction, not now |
| **C. Intervene at the consequence** (different place: service-task intake) | When a paused connection's customer raises an internet problem, route it as "awaiting ISP renewal" against the open ISP renewal task instead of a separate restore task | Step 8 → service-task-to-resolution step 1–2 | Helps the customer who is already off; does nothing for the CSP's decision before the pause. Worth doing as a follow-on; crosses a folder |
| D. Tell the CSP when a customer recharges | Deliver the "customer recharge confirmed" bell items | Step 4 → CSP app | Puts customer payment data in front of the CSP (`12-…` §5 P8) and reinforces the false link between a recharge and the renewal. Rejected |
| E. Copy only | Rename "recharge" and "commission" to ISP renewal and CSP payout on the CSP screens | Step 6–7 screens | Necessary, cheap, insufficient alone: the stale rows still teach judgement |

### Recommendation: A (with E inside it, and C as a follow-on)

**Rules:** an ISP renewal task stays on the list only while it is owed: close it when the connection ends or moves
to another CSP, and when the customer lapses on the reactive path (today only the proactive path dissolves, and only
if the expiry poll runs). The system, not the CSP, decides what is owed.
**States:** no new state. The ISP renewal task already has CANCELLED and RESOLVED; the transitions exist but are never
delivered (`02-lifecycles.md` ISP renewal task). The obligation's reason becomes a field TAS keeps on the task.
**Information:** each row shows the ISP plan's end date (the window end Customer Access Entitlement OS stored) or, for
a reactive task, that the connection is on hold until renewed; a fixed line separating a customer's recharge from
the ISP renewal; after the claim is confirmed, "Renewed until <date>" on the row and in Connections, so the CSP has
something in writing to show. No customer payment dates, no new customer data. Words: ISP renewal, CSP payout.
**Money:** unchanged; the payout still follows the confirmed claim, so a renewal for a customer who later lapses is
not a loss to the CSP (risk follows control).
**Who does what:** the CSP renews every row on the list; he never asks or weighs what the customer paid.

**Q7, cost and shifted burden.** Moderate. Copy and the row's two fields are small. Making the list correct is the
larger part: delivering the deactivation, exit and reassignment events TAS already has handlers for, a reactive
lapse rule, and depending on the expiry poll and sweeps being called (UNKNOWN). Burden removed from the CSP (no
judgement, no arguments at the door); none added to staff. Benefit: fewer pauses for paying customers, fewer restore
tasks that are really missed ISP renewals.

**Q8, cases outside the normal path, and who handles them.**
- Customer insists the internet is off although the CSP renewed and claimed: the row shows "Renewed until <date>"; the
  case goes to service-task-to-resolution as a fault, not an ISP renewal question.
- CSP renewed on the portal but never claimed (or automation success never collected): the connection pauses at window
  end (`steps/07-csp-isp-renewal.md` branch "Portal success, no collect"). The row must show "renewed, not yet
  confirmed — claim to keep the connection live"; today it looks done.
- Claim after the claim window ended writes a window already over and the connection re-pauses
  (`steps/08-isp-renewal-outcome.md` branch "Late success"): the due date shown must be the real window end.
- Batch claim fails because one connection ended (`steps/07-csp-isp-renewal.md` §1 "Exit, refused"): closing tasks for
  ended connections removes the commonest cause.
- Migrated connections have no ISP renewal window (`steps/06-isp-renewal-task.md` branch): no date to show; the row says
  "date not known" rather than inventing one; implementation stage to settle.
- Customer refund after the CSP renewed (ISS-RECHARGE-44): the payout stands; no CSP effect.
- Customer lapses after the CSP renewed: payout stands; nothing to undo.
- Exiting or suspended CSP: today still gets tasks; closing them belongs to the exit and enforcement owners (`00-core.md` §8).

### Known and assumed (Q9)

- **Known:** a recharge never renews the ISP plan; the task exists because the customer has days past the window; the
  row has no reason or date; stale rows exist in the design.
- **The assumption that could overturn it:** that the rows on the list today are mostly owed, so "renew every row"
  is safe advice now. If the sweeps or the expiry poll do not run, or many rows are for ended connections or lapsed
  customers, then the CSP's instinct is protecting him from real waste and option A's list-correctness half must ship
  before (not with) the "every row is owed" message.
- **Queries to test it:** (1) open ISP renewal tasks by connection state (ACTIVE, PAUSED, PENDING_DEACTIVATION,
  DEACTIVATED) and by whether the customer's latest plan end (customer backend) is after now; (2) reactive tasks open
  while the customer entitlement has ended; (3) Renewal Validator sweep and Customer Recharge Validator expiry poll
  run logs: when each last ran; (4) tasks where the customer's recharge arrived after task creation, and how many of
  those were not claimed before the window end; (5) number of ISP renewal tasks per CSP per cycle, to check the extra
  certainty does not just move work.

### Questions for a person, and what the implementation stage must confirm in code

- Product owner: may the CSP app state the connection's ISP plan end date and a "Renewed until" date? (It is the CSP's
  own work, not customer payment data, but confirm against the CSP principles' "they see their own work".)
- Commercial owner: does the payout cover the ISP plan's cost in every case, including a customer who lapses the day
  after the renewal? If not, risk does not follow control and that is a separate decision.
- Code: whether the obligation's window end reaches TAS; the event names TAS's cancel handlers expect; whether the
  legacy ISP renewal task's silent push (written on every plan slice, `02-lifecycles.md` Legacy ISP renewal task)
  reaches any CSP-visible surface, which would be a second source of "your customer recharged" signals.

### FACTS RELIED ON

1. Recharge and ISP renewal are different events on separate clocks. `00-core.md` §1; terminology file intro.
2. Proactive obligation opens only if customer entitlement end is after the window end, connection not deactivating,
   none open; stores the window end. `02-lifecycles.md` Supply obligation; `steps/06-isp-renewal-task.md` §3.
3. A late recharge re-sends window approaching; a recharge on a paused connection opens a reactive obligation and
   task. `steps/04-recharge-validated.md` action 5 and branches; `02-lifecycles.md` Customer access rows.
4. The list row shows name, masked phone, Netbox identifier, speed, address; countdown moves nothing; tasks for ended
   connections stay. `01-actions.md` "open the ISP renewal list".
5. Nothing tells the CSP that a customer recharged; bell items never arrive. `01-actions.md` "view connections by
   group"; `00-core.md` §7.8.
6. CSP app words call ISP renewals "recharge" and the payout "commission". `01-actions.md` CSP owner rows.
7. Payout follows the claim even when the customer lapsed meanwhile. `steps/08-isp-renewal-outcome.md` branches.
8. Skipped renewal → pause → blocked by supply → reactive task. `steps/08-isp-renewal-outcome.md` §2;
   `02-lifecycles.md` Connection ACTIVE → PAUSED.
9. ISP renewal task CANCELLED transitions have handlers but no delivered events; exit/enforcement suppression cache
   empty. `02-lifecycles.md` ISP renewal task; `steps/06-isp-renewal-task.md` §3 "Which CSP", branches.
10. Reactive obligation not dissolved by expiry; proactive dissolves only if expiry poll runs. `02-lifecycles.md`
    Customer access CAEO_STATE_ENABLED → CAEO_STATE_BLOCKED; `steps/05-expiry-grace-lapse.md` branches.
11. Obligation reason is a condition, not a state; resolution reason only on the event. `02-lifecycles.md` Supply
    obligation intro.
12. Paused connection's customer complaint becomes a restore task to the same CSP, unlinked to the ISP renewal task.
    Sibling `service-task-to-resolution/00-core.md` §8 Shared row.
13. Portal success not collected leaves the window unrenewed; the row looks done. `01-actions.md` "collect the
    payout"; `steps/07-csp-isp-renewal.md` branches.
14. Claim after the claim window writes a window already over. `steps/07-csp-isp-renewal.md` §3;
    `steps/08-isp-renewal-outcome.md` "Late success" (`inferred`).
15. Migrated connections have no window until their first claim. `steps/06-isp-renewal-task.md` branches;
    `02-lifecycles.md` Connection "Not a transition: Wiom Hub's customer migration".
16. Who calls the sweeps and the expiry poll is UNKNOWN. `00-core.md` §7.2, §9.

### Files read for P2

`00-core.md` (all); `01-actions.md` (CSP owner, Admin, Other Wiom staff "pending ISP renewals"); `02-lifecycles.md`
(Customer access, Connection copy, Supply obligation, Connection, ISP renewal task and its two other fields, Legacy
ISP renewal task, Measures and clocks); router steps `steps/06-isp-renewal-task.md`, `steps/05-expiry-grace-lapse.md`,
`steps/08-isp-renewal-outcome.md`; upstream step `steps/04-recharge-validated.md`; `steps/07-csp-isp-renewal.md`
(gap: what the CSP does with the row and what a claim moves); terminology file intro. Sibling (hand-off "Shared,
service-task-to-resolution", `00-core.md` §8): `siblings-r1/.../service-task-to-resolution/00-core.md` §1 and §8 only.
Global: `00-global-context/00-Wiom-Company-Context.md`, `00-global-context/02-Wiom-Strategic-Tradeoffs.md`,
`01-solution-context/12-Wiom-CSP-OS-Principles-WIP.md`, `01-solution-context/13-CSP-Persona.md`,
`01-solution-context/10-Wiom-Systems-Thinking.md`, `01-solution-context/15-Wiom-Evidence-Principles-WIP.md`.

---

## P3. Wiom Finance: payouts for ISP renewals that were "failed" and then "paid", with no proof either way

The Finance user is not an actor in this folder (`00-core.md` §2); the payout's release and the wallet are earnings'
work, which has no folder (`00-core.md` §8, Out row to earnings). Effects inside earnings are unchecked.

### Check the reporter's claims first

1. **"Marked as failed… before quietly turning up as paid".** This matches a TAS field, not a payout record. The ISP
   renewal payout claim field on the task reads FAILED when a portal run fails and DISBURSED when any payout credit
   arrives for the task's **connection**: "TAS ignores the credit's task reference and CSP: it marks every ISP renewal
   task: ACTION_REQUIRED of the connection, or, when none is open, every ISP renewal task: RESOLVED of it"
   (ISS-RECHARGE-67; `02-lifecycles.md` ISP renewal payout claim). "DISBURSED: a payout credit arrived for the task's
   connection; not necessarily for this task." Wiom Hub's views read this field as the task's status
   (`01-actions.md` Wiom CX team "view plan and billing"; Other Wiom staff "view a CSP's pending ISP renewals").
2. **"Redone, or retried into the same failure?"** There are three different paths from FAILED to DISBURSED, and the
   field cannot tell them apart:
   - **A real second run:** after "Yes, I have recharged" (low balance), "Yes, I have selected a plan" or the suspended
     retry, a new portal run, then SUCCESS, then the CSP collects, which sends a claim (`01-actions.md` "fix it and run
     again", "collect the payout"; `02-lifecycles.md` Portal run). But SUCCESS includes a bypass that renewed nothing
     (ISS-RECHARGE-54) and a run where the portal's expiry already reached the customer entitlement end, so nothing
     was bought (`steps/07-csp-isp-renewal.md` branch "ISP plan did not need renewing").
   - **No new run at all:** after the technical-issue screen, "the CSP cannot run again or claim by hand on the
     automation flow" and "nothing on the server retries" (`steps/07-csp-isp-renewal.md` branch "Any other reason";
     `01-actions.md` "run automation"). A DISBURSED on such a task can only be another credit on the same connection
     (ISS-RECHARGE-67) or TAS's older release route, which pays on every call with no Renewal Validator check
     (ISS-RECHARGE-03; `steps/07-csp-isp-renewal.md` branch "Older release route").
   - **A manual batch refused, then resent:** "Could not release commission" is a refused claim; nothing was saved, so a
     resend is a first claim, not a retry of a payment (`steps/07-csp-isp-renewal.md` §3 "The batch").
3. **"Nowhere to point an auditor" is correct for manual claims.** The claim "rests on the caller's word. No proof, no
   ownership check, and the claim sets its own window" (`00-core.md` §7.4; ISS-RECHARGE-01, -02, -07). "The ISP portal
   owns whether the ISP plan was really renewed (outside Wiom)" (`steps/07-csp-isp-renewal.md` §1). The only ISP-side
   evidence Wiom ever collects is the install proof photos (first window only, `steps/01-first-plan-at-install.md`)
   and, for automation, the portal run's result.

### Q1. Where does this problem live?

- **Steps:** step 7 (the claim and the portal run: the only moment evidence could be captured,
  `steps/07-csp-isp-renewal.md` §2 both flows) and step 8 (the confirmation, the payout credit and the DISBURSED mark,
  `steps/08-isp-renewal-outcome.md` §2 and action 4). Finance meets it downstream, in earnings.
- **Actors:** CSP owner and Admin (claim, run, collect; `01-actions.md`), and the reading surfaces: Wiom CX team "view
  plan and billing" (the "ISP renewal history" panel) and Other Wiom staff "view a CSP's pending ISP renewals".
- **Records:** ISP renewal payout claim (TAS), Portal run (recharge automation), the ISP renewal window rows (Renewal
  Validator: "one row per confirmation per connection, with window start and end, the CSP named, a reference (install
  or task)"), and the ISP renewal payout entry (Compensation OS) (`02-lifecycles.md` ISP renewal payout claim, Portal
  run, Measures and clocks).
- Router rows used: "Payouts for ISP renewals nobody did…" → CSP owner; Connection, ISP renewal task, Portal run; steps
  7, 8. "'Could not release commission', or automation renewed on the portal but… nothing was paid" → ISP renewal
  payout claim, Portal run; steps 7, 8. "A refund or CSP deduction dispute… (the connection's history)" → Wiom CX team;
  steps 8, 7, 2 (`00-core.md` §5).

### Q2. Why does it happen?

1. **The status field is keyed by connection, not by task** (ISS-RECHARGE-67), so "paid" on a task is not evidence
   that this task was paid, let alone renewed. The three fields on the task "disagree routinely" (`02-lifecycles.md`
   ISP renewal task badge, "Stays in step by").
2. **The confirmation is evidence of a claim, not of a renewal.** The Renewal Validator checks fields, an unused
   reference, connection ACTIVE or PAUSED, no later window; "It does not check the CSP, the task, the caller or any
   proof" (`steps/07-csp-isp-renewal.md` §3). Compensation OS credits "per ISP renewal confirmed", dedupes only by the
   event's id (`steps/08-isp-renewal-outcome.md` §3).
3. **Automation's success is not proof either** (ISS-RECHARGE-54; "No renewal needed" success), although automation
   already reads the subscriber's plan expiry on the portal "and could serve as proof" (`steps/07-csp-isp-renewal.md`
   §5 Precedents).
4. **A route bypasses the check entirely:** TAS's older release route, still open on the CSP gateway, sends
   confirmations straight to Connection Lifecycle OS and Compensation OS with fresh ids (ISS-RECHARGE-03).
5. **The reading surfaces misstate history:** the Wiom Hub "ISP renewal history" panel shows the claim window "whether
   or not anyone renewed" and the payout claim field, and must not be used to settle a deduction (ISS-RECHARGE-57,
   `steps/08-isp-renewal-outcome.md` §6).
6. **The credit amount is not the cash effect:** every credit is paid in full and clears correction debt by as much
   (ISS-RECHARGE-48), so a payout total and the cash the CSP gained can differ.

### Q4. What else moves if I change it?

- **Reading payouts from Compensation OS credits joined to the Renewal Validator's window rows and portal runs**
  (option A): moves no record; adds a report in earnings' domain (no folder; unchecked).
- **Fixing the DISBURSED rule to mark only the referenced task** (option D): changes what Wiom Hub's two views and the
  CSP automation list show (`01-actions.md` "view plan and billing", "pending ISP renewals", "open the ISP renewal
  list" ticks), and TAS's "Marked — Payout in Process" status.
- **Recording ISP-side evidence on each confirmation** (option B): adds data to the Portal run (the portal's expiry
  before and after) and a reference from the confirmation to it. If the payout were **gated** on evidence, the CSP's
  income timing and Bonus count move (earnings), and, if the confirmation itself were held, Connection PAUSED →
  ACTIVE and Customer access resume would wait too (`steps/08-isp-renewal-outcome.md` §2). The recommendation keeps
  the confirmation and the evidence class separate so a customer's service never waits on Finance's proof.
- **Closing the older release route:** Connection Lifecycle OS and Compensation OS stop receiving its confirmations;
  whether anything still calls it is UNKNOWN (`00-core.md` §9).

### Q10. Is this the right place to intervene?

The symptom shows at month-end in earnings, three hops downstream of where evidence could exist. Two different
problems are tangled: (a) a **misleading signal** (the task field) that makes honest payouts look suspicious, which is
fixed at the reading layer and in TAS's marking rule; and (b) a **missing evidence step**, which can only be fixed at
step 7, where the portal is touched. Fixing only the report (a) would let Finance say truthfully which rupees rest on
the CSP's word, but would not change that number. Removing the claim step entirely (confirm from the portal's own
expiry reading, no CSP claim) is the strongest lever and is option F; it depends on automation being safe first.
Leverage points: information flows, then rules (`01-solution-context/10-Wiom-Systems-Thinking.md` §2, "nobody reacts to
something plainly visible in the data" / "everyone is following the rules and the outcome is still wrong").

### Q3. What can change, and what can't?

- **Platform hard limit** (`00-global-context/00-Wiom-Company-Context.md` §5 test 3; §1 "Not an ISP… The CSP holds its
  own ISP relationship"): Wiom cannot verify by holding ISP accounts or paying the ISP itself. Evidence must come from
  the CSP's own portal (through the login the CSP saved) or from the CSP. Option E (Wiom pays the ISP) is outside the
  model.
- **CSP principles that bind** (`01-solution-context/12-Wiom-CSP-OS-Principles-WIP.md` §2, §11): every gate test; "No
  changes out of the blue… nothing applied backwards" (E1), so no retroactive clawback of past payouts; "No panic"
  (E2), so no sudden holding of income; "Extra steps and wasted effort" never allowed (§4), so evidence must come
  from the automation read or a capture already in the flow, not a new chore; enforcement is impersonal and read as a
  weekly pattern (P6); neutral rules for every CSP (`00-global-context/02-Wiom-Strategic-Tradeoffs.md` §7).
- **Automation over headcount** (`02-…Tradeoffs.md` §9): no standing human audit queue. The install proof's human
  review "has no end and no real gate" (`00-core.md` §7.5); do not copy it.
- **The CSP wants the same proof:** "Did the upstream renewal actually go through. Where is the proof"
  (`01-solution-context/13-CSP-Persona.md` §3, §5 questions 3–4). Evidence that serves Finance can also be what the CSP
  shows the customer.
- **Can change:** what each confirmation and credit records, TAS's marking rule, the reports Finance uses, whether
  the bypass and "no renewal needed" successes can be collected (the latter is an owner question in the folder).

### Q5. What's already broken or unknown nearby?

Design hazards the recommendation must not lean on (steps 7 and 8, §6):
- ISS-RECHARGE-67: do not read DISBURSED as "this task was paid". Option A reads Compensation OS credits instead.
- ISS-RECHARGE-54: do not treat a successful run as proof or add retries or auto-collect on top of it. Option B makes
  the portal's expiry reading, not the run's status, the evidence.
- ISS-RECHARGE-01, -07: do not route more money on the confirmation without an ownership check; do not pay more on
  claim counts without proof. Nothing here pays more.
- ISS-RECHARGE-03: do not dedupe payouts by event id. The ledger links credits to window rows and references, not
  event ids.
- ISS-RECHARGE-48: do not rely on corrections to recover wrong payouts. The design prevents rather than recovers.
- ISS-RECHARGE-06: automation runs any task on any CSP's saved portal; do not widen automation before ownership
  checks. Option F waits on that.
- ISS-RECHARGE-57: do not settle a deduction on the Wiom Hub panel; use the confirmation records and the network
  diagnostics usage.
- Unknowns: the base payout rate in prod; whether the older release route is still called; how often CSPs claim
  without renewing (`steps/07-csp-isp-renewal.md` §7; `steps/08-isp-renewal-outcome.md` §7).

### Q6. How would we know it worked?

Queries (identifiers from the analytics layer; none named here):
1. Each month's ISP renewal payout credits (Compensation OS) by evidence class: portal reading shows the ISP plan
   extended; install proof accepted; CSP's claim only; anomalous (no Renewal Validator window row, older route, bypass
   success, "no renewal needed" success, claimant CSP not the connection's CSP). Target: every rupee in a class, and
   the "claim only" and "anomalous" shares falling.
2. Tasks whose payout claim went FAILED → DISBURSED, split by the credit's referenced task: same task after a new
   SUCCESS run; another task of the connection; older route; install.
3. Credits per connection per window greater than one.
4. Reconciliation: payout total by the old method vs the new; difference explained line by line.

### Options

| Option | What changes | Place in the journey | Judgement |
|---|---|---|---|
| **A. A payout basis record, read from the right source** | Each ISP renewal payout credit is linked to its confirmation (the Renewal Validator's window row: task reference, CSP named, claimed window), its route (manual claim, automation collect, install, older release route) and its evidence (portal run and reading, install proof, or none). Finance reports from Compensation OS credits joined this way, never from TAS's payout claim field | Step 8 → earnings (reporting) | Answers the auditor today: for each connection, which claim, which route, what evidence. Honest about what rests on the CSP's word |
| **B. Evidence captured at the claim** | Automation records the portal's subscriber expiry before and after each run; a confirmation from a collect carries that reading; bypass and "no renewal needed" successes are recorded as such and not collectable as renewals (the latter after an owner ruling); manual claims are classed "CSP's claim only" | Step 7 | Makes the evidenced share grow without a human queue; no extra step for automation CSPs |
| **C. A periodic read-only check on the ISP portal** (different place: after the payout) | Each cycle, automation reads (does not renew) the expiry of a sample of claimed connections and flags mismatches as a weekly pattern per CSP | After step 8 | Catches claims without renewals; needs the CSP's saved logins and so the ownership fix (ISS-RECHARGE-06) first |
| **D. Make the task field truthful** | TAS marks DISBURSED only on the task the credit references | Step 8 (TAS) | Removes the false "failed then paid" signal; adds no evidence |
| E. Wiom pays or verifies with the ISP itself | — | — | Breaks the platform hard limit. Rejected; escalate only if the model changes |
| **F. Remove the claim step** | The confirmation is triggered by the portal reading showing the ISP plan extended, with no CSP claim | Steps 7 and 8 merged | The strongest lever: no claim to trust. Waits on automation's ownership checks and portal coverage; manual-flow CSPs have no equivalent yet |

### Recommendation: A with D now, B next; F as the direction

**Information:** every payout credit carries its basis: the confirmation it answers (window row and task reference),
its route, the CSP named, and its evidence class. Finance closes the books from Compensation OS credits classed this
way, and reports to leadership the rupees in each class, including the share that rests only on the CSP's claim. The
Wiom Hub panels stop presenting the payout claim field as ISP renewal history. For an auditor, one connection's chain
is: Compensation OS credit → Renewal Validator window row (task reference, CSP, dates) → portal run with the portal's
expiry before and after, or install proof, or "CSP's claim only".
**Rules:** TAS marks DISBURSED only on the referenced task (D). Then (B): automation's portal reading is stored with
every run; a bypass success is not a renewal and cannot be collected; whether a "no renewal needed" success is paid
is put to the owner. The confirmation and the customer's resume never wait on evidence; the evidence class is
recorded beside them. Payouts already made are not reopened (E1).
**Money:** unchanged in amount and timing now. Any later rule that pays differently by evidence class is a commercial
decision for a person, announced in advance (E1), applied to every CSP alike.
**Who does what:** Finance reads a classed ledger instead of reconstructing from task statuses; no new human review;
the CSP does nothing new on the automation flow and gets a "Renewed until <date>" proof from the same reading.

**Q7, cost and shifted burden.** A and D: modest (a join across records that already exist, since the credit already
carries a task reference that TAS ignores, and a change to TAS's marking rule). B: moderate (store a reading the
automation already takes; classify run outcomes). Burden: removed from Finance (no manual reconstruction) and from
the Wiom CX team (deduction disputes get a real record); none added to CSPs. Benefit: Finance can state exactly what
is proven, and the unproven share becomes a number someone owns rather than an unknown.

**Q8, cases outside the normal path, and who handles them.**
- Older release route credits with no window row: classed anomalous; the route's owner decides whether to close it
  (UNKNOWN whether called).
- Claimant CSP differs from the connection's CSP (ISS-RECHARGE-01): classed anomalous; impersonal weekly pattern review,
  not a case-by-case decision.
- Credit refused for a settled CSP while the window and resume stand (`steps/08-isp-renewal-outcome.md` branch "Payout
  refused"): a confirmation without a credit; listed so totals reconcile.
- Correction debt cleared by a credit (ISS-RECHARGE-48): the ledger shows the credit and the debt cleared separately so
  the payout total and cash do not get confused.
- Install first-window payouts: evidence is the accepted install proof, or "skipped" for CSPs off the verification
  list (`steps/01-first-plan-at-install.md` branches); classed accordingly.
- Admin claimed: the claim records no Admin (`01-actions.md` Admin); the ledger can name only the CSP.
- Portal changed, reading fails: evidence "none", not "failed"; never a reason to hold the confirmation.
- Earnings-side effects (Bonus count, wallet release): unchecked, no folder.

### Known and assumed (Q9)

- **Known:** the field Finance sees is per connection; manual claims carry no proof; automation success can be a
  bypass; an older route pays without the check; the credit carries a task reference.
- **The assumption that could overturn it:** that Finance's "failed then paid" comes from TAS's payout claim field and
  that most credits match a Renewal Validator window row. If instead Finance reads Compensation OS credits and many
  have no window row (older route) or name a CSP other than the connection's, then the problem is real unverified
  money, not a misleading label, and closing the older route and adding the ownership check outrank the ledger.
- **Queries to test it:** (1) ask Finance which table or screen the monthly total comes from; (2) join a month's ISP
  renewal payout credits to Renewal Validator window rows by connection and reference; count unmatched credits and
  their amount; (3) for every task FAILED then DISBURSED, find the credit and its referenced task, and whether a
  portal run on that task reached SUCCESS in between; (4) count portal runs recorded SUCCESS with the "renewal skipped
  due to error" outcome, and collects that followed them; (5) credits whose claimant CSP is not the connection's CSP
  at the time.

### Questions for a person, and what the implementation stage must confirm in code

- Owner: is a full payout right when the portal shows no renewal was needed? Should payouts ever differ by evidence
  class, and from when?
- Finance: the source of the monthly total, and what "paid" means in it (credit, wallet release, bank payout).
- Code: that the credit's task reference is stored on Compensation OS's entry; whether automation's portal reading is
  stored or only used in the run; who still calls TAS's older release route.

### FACTS RELIED ON

1. DISBURSED is set for every open (else resolved) task of the connection on any credit; TAS ignores the credit's task
   reference and CSP. `02-lifecycles.md` ISP renewal payout claim; ISS-RECHARGE-67.
2. FAILED from any non-success run; SUCCESS includes the bypass; result overwrites except SUCCESS. `02-lifecycles.md`
   ISP renewal payout claim, Portal run.
3. After the technical-issue screen the CSP cannot run again or claim by hand on automation; nothing retries.
   `steps/07-csp-isp-renewal.md` branches; `01-actions.md` "run automation".
4. Re-runs only from low balance, no plan, suspended screens. `01-actions.md` "fix it and run again"; "retry for a
   suspended subscriber".
5. Renewal Validator checks no CSP, task, caller or proof; batch is one transaction. `steps/07-csp-isp-renewal.md` §3.
6. Window rows: one per confirmation, with start, end, CSP named, reference. `02-lifecycles.md` Measures and clocks.
7. Compensation OS credits per confirmation, full amount, clears correction debt, dedupes by event id, refuses a
   settled CSP. `steps/08-isp-renewal-outcome.md` §3; ISS-RECHARGE-48.
8. Older release route confirms with no Renewal Validator check; current app does not call it.
   `steps/07-csp-isp-renewal.md` branches; ISS-RECHARGE-03.
9. "No renewal needed" success is collectable and paid in full; owner question. `steps/07-csp-isp-renewal.md` branches.
10. Automation reads the subscriber's plan expiry and could serve as proof. `steps/07-csp-isp-renewal.md` §5.
11. Wiom Hub's ISP renewal history panel shows the claim window and payout claim field, not renewals.
    `01-actions.md` "view plan and billing"; ISS-RECHARGE-57.
12. The ISP portal owns whether the ISP plan was really renewed. `steps/07-csp-isp-renewal.md` §1.
13. Install proof is the only evidence step; it has no end and no real gate. `00-core.md` §7.5.
14. The confirmation resumes a paused connection. `steps/08-isp-renewal-outcome.md` §2; `02-lifecycles.md` Connection.
15. Payout release and wallet are earnings' work (no folder). `00-core.md` §1, §8.
16. Nothing records which Admin claimed. `01-actions.md` Admin.

### Files read for P3

`00-core.md` (all); `01-actions.md` (CSP owner, Admin, Wiom CX team, Other Wiom staff); `02-lifecycles.md` (ISP renewal
task and its payout claim and badge fields, Portal run, Connection, Measures and clocks); router steps
`steps/07-csp-isp-renewal.md`, `steps/08-isp-renewal-outcome.md` (and step 2 for the CX router row, already read for
P1); `steps/01-first-plan-at-install.md` (gap: what evidence exists for install payouts). No sibling folder: the
hand-off is to earnings, which has none. Global: `00-global-context/00-Wiom-Company-Context.md`,
`00-global-context/02-Wiom-Strategic-Tradeoffs.md`, `01-solution-context/12-Wiom-CSP-OS-Principles-WIP.md`,
`01-solution-context/13-CSP-Persona.md`, `01-solution-context/10-Wiom-Systems-Thinking.md`,
`01-solution-context/15-Wiom-Evidence-Principles-WIP.md`; `03-interdependence-context/README.md` (not built).
