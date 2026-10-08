# recharge-to-isp-renewal · round 3 · solver answers

Solver run 2026-10-08. Folder: `context/02-workflow-context/recharge-to-isp-renewal/`. Paths below are relative to
`context/`. "Core" = `02-workflow-context/recharge-to-isp-renewal/00-core.md`; "actions" = `01-actions.md`;
"lifecycles" = `02-lifecycles.md`; "step N" = `steps/0N-*.md`. No data access: every number needed is a query.
Interdependence context is a placeholder (`03-interdependence-context/README.md`): cross-workflow effects below come
from core §8 only and are **unchecked**.

---

## P1 · The Admin has no record of the ISP renewals they finished

**Router.** No row matches exactly. Closest: "Payouts for ISP renewals nobody did, or for another CSP's connection" →
Admin section, Connection and ISP renewal task lifecycles, steps 7 and 8; plus upstream step 6 (where the list the
Admin works from is made). Read: core in full; actions §CSP owner and §Admin; lifecycles §ISP renewal task (task,
payout claim, badge), §Portal run, §Connection, §Measures and clocks; steps 6, 7, 8 in full. Terminology grep for
claim, Admin, manual claim, collect.

**Checking the reporter's beliefs.**
- "Connections my owner has put me in charge of": the folder shows **no per-Admin assignment**. Tasks are per CSP
  (lifecycles §ISP renewal task: "one per supply obligation, shown in a batch per CSP"); the new-task push goes to
  Owner, Manager Plus and Manager alike (actions §CSP owner, "Push: read a new ISP renewal task"); no role check was
  found on the ISP renewal screens (actions §Admin, `inferred`). Any split between Admins is the owner's informal
  arrangement, invisible to the system. Assumption, to confirm.
- "It stopped showing as pending" is **not reliable evidence either way**, which is worse than the reporter thinks:
  a card drops when the task goes RESOLVED, and RESOLVED also means "customer expired" (step 8 §1, exit "customer
  gone", even when the CSP did renew); a manually claimed task can stay ACTION_REQUIRED with payout claim DISBURSED
  (lifecycles §ISP renewal task, "Stays in step by"); an automation success not collected stays pending although the
  portal was renewed (step 7 §2 branch "Portal success, no collect"); tasks for ended connections never leave
  (step 6 §2, "Connection ends with a task open").

### Q1 · Where does it live?
- **Step:** 7 (CSP renews and claims), with the record that should prove the work written in step 8 (confirmation and
  payout).
- **Actor:** Admin (Manager Plus or Manager), acting "as for the CSP owner" (actions §Admin).
- **Actions:** CSP app: mark ISP renewals done → tap the payout dialog's only button (manual flow); run automation →
  collect the payout (automation flow) (actions §CSP owner).
- **Records:** ISP renewal task with three status fields (lifecycles §ISP renewal task); the ISP renewal window row
  the claim writes, "one row per confirmation per connection, with window start and end, the CSP named, a reference"
  (lifecycles §Measures and clocks); the ISP renewal payout entry (Compensation OS). None of them, as described,
  names the person who sent the claim; the claim names "the CSP from its own session" (step 7 §2 actions, manual
  step 3). Whether the acting user is stored anywhere is not in the folder → UNKNOWN.

### Q2 · Why does it happen?
- **Information flow ends at the claim.** On a successful claim "nothing" is shown: the dialog closes, the list
  reloads, the app goes home (actions §CSP owner, "tap the payout dialog's only button"). The last thing the Admin
  sees is the promise dialog sent *before* the claim (same row).
- **The only list is a to-do list.** The CSP app's ISP renewal list and the Connections "pending recharge" group show
  open tasks only (actions §CSP owner, "open the ISP renewal list", "view connections by group"; step 6 §2). No
  closed-task view exists in the app; the two older Wiom Hub pages for ISP renewal tracking are removed in code
  (actions §Customer records user).
- **Earnings readout is not a ledger.** "Total earnings till today" is the app session's sum of collected amounts,
  not the wallet (actions §CSP owner, "collect the payout").
- **Confirmation goes to the owner, not the Admin who acted.** The payout-credited push goes to Owner and Manager Plus
  only (actions §Admin intro and §CSP owner, push row); a Manager never hears that a claim paid. The payout is
  credited to the CSP named in the claim, never the Admin (actions §Admin).
- **The shown amount is not the paid amount.** ₹300 is TAS's code default; Compensation OS pays its base rate, prod
  UNKNOWN (core §7.6; step 7 §3). So the Admin cannot reconcile "₹X promised" against the owner's wallet either.
- **Three status fields disagree routinely** (lifecycles §ISP renewal task, "Stays in step by"), so even TAS has no
  single "done" value to show.

### Q4 · What else moves if it changes?
- **TAS** (owner of the task and payout claim) and the **CSP gateway** (which serves the list; step 6 §2) would serve a
  closed-task read. The **Renewal Validator** owns the accepted windows; **Compensation OS** owns the payout entries
  (step 8 §1 "Who owns the truth").
- **Claim request:** recording the acting user changes the claim the CSP app sends (step 7 §2) and whatever stores it
  (Renewal Validator window row or TAS task). The batch is one transaction (step 7 §3), so a refused batch must be
  shown as refused for every row.
- **Notifications:** push roles are notification config (step 6 §4 "Push roles"); widening the payout push to the acting
  Admin touches the CSP notification service.
- **Other workflows (core §8, unchecked):** earnings (`installation-payout-credit`, `bonus-qualification-window`,
  `earnings-cycle-payout`) owns the wallet the owner reads; `bell-inbox` and `attention-ack` share the task badge and
  bell items, which "never arrive" for this family.

### Q10 · Is this the right place?
The symptom is a missing receipt after step 7, but it starts in step 7's information flow: the claim is the only act
and it leaves no artefact the person can point to. Upstream (step 6) there is no assignment to fix, because the
system never assigned connections to an Admin; building assignment would add a state nobody asked the system for.
Downstream (step 8) the payout entry exists but belongs to earnings and to the owner's wallet. Leverage point:
**information flows** (`01-solution-context/10-Wiom-Systems-Thinking.md` §4: "someone is behaving in a way that looks
irrational until you notice they cannot see the consequence"). Removing the need for proof altogether would mean the
owner and Admin reading the same truth, which is the same lever applied to both.

### Q3 · What can change, and what can't?
- **Can:** what the CSP app shows, push roles, what the claim records. P8 "They see their own work: enough to correct
  themselves and to trust the system is fair" (`12-Wiom-CSP-OS-Principles-WIP.md` §5) directly supports a closed-work
  view.
- **Can't:** show customer names, payment data or a comparison against other CSPs (same, P8); claim more than the
  system did (`13-CSP-Persona.md` §6 rule 2, "must never claim something the system has not actually done"); rank or
  grade (CSP principles §8, §10). Language: connections, ISP renewal, CSP payout (CSP principles §11 rule 5).
- **Platform test** (`00-Wiom-Company-Context.md` §5): passes; Wiom shows the CSP its own work, takes no ISP
  relationship.
- **Gate** (CSP principles §2): customer tests unaffected; "Standing": a screen the Admin can show the owner passes
  the screenshot test only if each label is true.

### Q5 · What is broken or unknown nearby?
- ISS-RECHARGE-05: the task list (customer names, phones) is open to any token holder; must not add customer data to
  that feed (step 6 §6, step 7 §6).
- ISS-RECHARGE-01, -02, -07: a confirmed ISP renewal is the CSP's word, not proof of renewal; the claim sets its own
  window (step 7 §6).
- ISS-RECHARGE-54: automation "success" can mean nothing was renewed (step 7 §6).
- ISS-RECHARGE-09: named permissions pass any token (step 7 §6), so a per-user view cannot rest on them.
- ISS-RECHARGE-03: the older release route confirms with no Renewal Validator record (step 7 §6, step 8 §6).
- Unknowns: how often CSPs claim without renewing (step 7 §7); which CSPs are on the automation flow (step 6 §7);
  base payout rate (step 8 §7); whether the acting user is stored (this answer).

### Q6 · How would we know it worked?
Name the metrics in the analytics layer before use; queries meanwhile:
- Weekly share of CSPs with ≥1 Admin login who open the closed-work view.
- Support contacts from CSPs tagged ISP renewal / payout dispute, per active CSP per week, before vs after.
- Claim batches refused for "reference already used" (a CSP re-claiming because it could not see it had claimed),
  per week.
- Automation runs at portal-run SUCCESS with no collect within 24 h, per week (should fall if the view flags them).

### Options
1. **Closed-work view ("Done this week") in the CSP app** — a second tab on the ISP renewal list showing the CSP's
   tasks closed in the last 7 days, each with a true outcome label and who sent the claim. Different place: none; it
   is the step-7 receipt.
2. **Merge mark-done, the promise dialog and the claim into one step that ends in a receipt.** Today the Admin marks,
   gets a promise, then sends the claim through a button labelled "Recharge Now" and sees nothing (actions §CSP
   owner). Replace with one confirm that sends the claim and shows, per connection, accepted or refused, with a
   receipt that persists and is pushed to the owner *and* the acting user. (Removes a step.)
3. **Intervene at step 8 / earnings:** per-connection payout lines in the wallet, with who claimed, pushed to the
   owner. The owner reads the money; the Admin points to the line. (Different place in the journey.)
4. **Intervene at step 6:** let the owner assign connections to an Admin; each Admin's list then shows "yours:
   pending / done". (Different place, upstream.)
5. **Proof-backed history:** each closed row carries the portal's read expiry (automation already reads it, step 7 §5
   precedents) or a photo as in the install proof (step 1). Answers "did it really happen", not just "who claimed".

### Recommendation: options 2 + 1 together — a receipt at the claim, and a closed-work view that reads it
**Rules, states, information, money, who does what:**
- The claim records the **acting app user** (from the CSP gateway session, not from a permission name) alongside the
  CSP. New fact, no new state.
- Marking done sends the claim directly; the result screen shows each connection as *claim accepted* or *refused,
  with the reason*, instead of a pre-send promise. The amount shown is what Compensation OS will pay, or no amount
  until the credit lands; never TAS's ₹300 constant.
- A **closed-work view** for the CSP's own app users (Owner and Admins) lists the last 7 days of the CSP's ISP renewal
  tasks that left the open list, each with one true label: *Claim accepted · payout credited ₹X* (Compensation OS
  credit arrived), *Claim accepted · payout pending*, *Renewed on portal · not collected* (automation success, still
  needs collect — a call to action, not a done item), *Closed — customer's plan ended, no claim* (task RESOLVED with
  reason customer expired and no claim), *Claim refused* (batch failure). Each row: connection identifier the CSP
  matches on the portal (PPPoE ID or Netbox identifier), time, the user who sent the claim. No customer phone, no
  payment data (P8; ISS-RECHARGE-05).
- Payout-credited push also goes to the user who sent the claim (today Manager gets none).
- Labels say "claimed", never "renewed": the system does not know the ISP plan was renewed (ISS-RECHARGE-01, -54).
- Money: unchanged.

**Q7 cost and shifted burden.** Small build: one read over records that already exist (TAS task + resolution reason,
Renewal Validator window, Compensation OS credit) plus one new field on the claim and a changed result screen. Running
cost negligible. Burden shifts *off* the owner and Admin (no reconciling from memory) and off support. Nothing new
lands on Wiom staff. Strain: the view must stay correct while the three task status fields disagree (lifecycles), so
the label rule must read the authoritative owner of each fact (Compensation OS for payout, Renewal Validator for
acceptance), not TAS's payout-claim field alone.

**Q8 cases outside the normal path, and who handles them.**
- Claim refused because one connection in the batch failed → every row shows refused; the result screen names the
  failing connection so the rest can be re-sent (Admin).
- Automation success never collected → shown as an action, not as done (Admin).
- Task closed because the customer stopped paying, after the CSP renewed on the portal → shown as closed with no
  payout; the CSP's portal spend is real and unpaid. That is a money policy question for a person, not this view
  (P4 "Risk follows control" — the customer's lapse is not the CSP's control).
- Claims made before this change, or through the older release route (ISS-RECHARGE-03) → no acting user; shown as
  "sent from this CSP's app".
- Two users claim the same connection → the Renewal Validator refuses the repeat reference (step 7 §3); the second
  user sees "already claimed by <user>".
- Admins sharing the owner's login → attribution impossible; view degrades to CSP-level history.
- Old app versions (persona §2) → no view; nothing breaks.
- Wiom Hub migration-inserted tasks (step 6 §2) → appear only if they close; label by resolution reason.

**Q4 what else moves.** CSP gateway (new read), TAS and/or Renewal Validator (acting-user field), CSP notification
service (push roles), earnings' wallet unaffected but now cross-checkable. Cross-workflow effects unchecked (no
interdependence context).

**Q5 issues touched and how it avoids leaning on them.** Does not add data to the open task feed (ISS-RECHARGE-05):
the view is a separate read scoped to the caller's CSP from the gateway session; the implementation stage must confirm
the session check is real and not a named permission (ISS-RECHARGE-09). Does not present claims as proof
(ISS-RECHARGE-01/-07/-54). Does not use TAS's payout-claim field as payout truth (it matches by connection only and
the install payout matches too, lifecycles §ISP renewal payout claim).

**Gate check (CSP principles §2).** Customer tests: no effect. Taking part: improves. Standing: passes only with
honest labels. Persona: answers the Admin's question order #3–#6 ("what will I have to tell the owner",
`13-CSP-Persona.md` §4–§5). The admin persona is provisional (persona §4 evidence note).

### Known and assumed (Q9)
- **Known (folder):** no closed-task view; success shows nothing; tasks leave the list for reasons other than the
  Admin's claim; the Manager gets no payout push.
- **Assumed, could overturn it:** that **each Admin logs in as a distinct user**, so a claim can be attributed to a
  person. If Admins use the owner's login (common in small businesses), attribution is impossible and the design
  shrinks to a CSP-level closed list, which helps the owner less.
- **Data queries:**
  1. Per CSP, count distinct app user ids by role (Owner, Manager Plus, Manager) with a CSP gateway session in the last
     30 days; share of CSPs with ≥1 Admin user.
  2. For claims to the Renewal Validator's batch confirm route in the last 30 days, whether request logs carry a user
     id distinct from the CSP id; share by role.
  3. ISP renewal tasks leaving ACTION_REQUIRED in the last 8 weeks, split by resolution reason (supply restored,
     customer expired) and by whether a claim preceded it.
  4. Count of tasks at ACTION_REQUIRED with payout claim DISBURSED; count at portal-run SUCCESS with no claim after
     24 h.

**Questions for a person.** Should the CSP be paid for an ISP renewal it did when the customer expired before the
claim? Is per-user attribution inside a CSP acceptable under P8 (it is the CSP's own staff, not a CSP-to-CSP
comparison)? **Implementation must confirm in code:** whether the claim or gateway already stores the acting user;
how the CSP gateway scopes a read to the caller's CSP.

### FACTS RELIED ON
1. Tasks are one per supply obligation, batched per CSP — lifecycles §ISP renewal task.
2. New-task push to Owner, Manager Plus, Manager; payout push to Owner and Manager Plus only — actions §CSP owner
   (push row), §Admin intro.
3. No role check found on ISP renewal screens (`inferred`) — actions §Admin.
4. Payout credited to the CSP named in the claim, never the Admin — actions §Admin.
5. On successful claim nothing is shown; the list reloads — actions §CSP owner; step 7 §2 diagram.
6. The promise dialog comes before the claim and is the only exit — actions §CSP owner.
7. "Total earnings till today" is a session sum — actions §CSP owner, "collect the payout".
8. ₹300 shown vs Compensation OS base rate (prod UNKNOWN) — core §7.6; step 7 §3.
9. RESOLVED covers supply restored and customer expired — lifecycles §ISP renewal task; step 8 §1.
10. ACTION_REQUIRED with DISBURSED occurs routinely — lifecycles §ISP renewal task, "Stays in step by".
11. Automation success without collect leaves the window unrenewed — step 7 §2 branches; actions §CSP owner.
12. Tasks for ended connections stay open — step 6 §2.
13. ISP renewal window row stores CSP and reference — lifecycles §Measures and clocks.
14. The claim names the CSP from the app session; the batch is one transaction — step 7 §2–§3.
15. Older Wiom Hub ISP renewal tracking pages removed in code — actions §Customer records user.
16. Hazards ISS-RECHARGE-01, -02, -03, -05, -06, -07, -09, -54 — step 6 §6, step 7 §6, step 8 §6.

### Files read for P1
`02-workflow-context/USING-WORKFLOW-CONTEXT.md`; core (all); actions §CSP owner, §Admin, §Customer records user;
lifecycles intro, §Connection, §ISP renewal task (three fields), §Portal run, §Measures and clocks; steps 06, 07, 08;
`RECHARGE-TO-ISP-RENEWAL-TERMINOLOGY.md` (grep); `03-interdependence-context/README.md`;
`00-global-context/00-Wiom-Company-Context.md`, `02-Wiom-Strategic-Tradeoffs.md`;
`01-solution-context/10-Wiom-Systems-Thinking.md`, `12-Wiom-CSP-OS-Principles-WIP.md`, `13-CSP-Persona.md`,
`15-Wiom-Evidence-Principles-WIP.md`.

---
## P2 · Extra internet days told as a paid recharge, no countdown, internet stopped without warning

**Router.** Two rows fit. "The plan's dates or days differ from what the bill, the Technician or the success screen
said" → Technician section, Reward lifecycle, steps 1 and 2. "Reminders went out at the wrong time, or a lapse fired
early" → Customer section, Timeline event and Customer status lifecycles, step 5. Read: actions §Customer and
§Technician; lifecycles §Customer status, §Timeline event, §Reward, §Measures and clocks (already read); steps 1, 2,
5 in full. Upstream of step 1 is booking-to-install (another workflow; core §8 only). Terminology grep for "extra
internet days" and the global terminology file for recharge, grace period, entitlement extension.

**Checking the reporter's beliefs.**
- "The CSP told me": the folder has the **Technician** play "N days of net starting now" from the Technician's app
  (actions §Technician). To the customer the Technician is the CSP; the number comes from the install task.
- "The message read like I had paid for a recharge": plausible on two paths. (a) The first plan is created through
  the customer backend as a first recharge with nothing to pay and publishes *recharge paid* with amount 0 (step 1 §2
  diagram, actions 3–4); the booking service then sends the free-days message, whose text is not in any repo read
  (core §9, "message texts"). (b) A **booking offer reward** is redeemed by the booking service after install and the
  customer backend creates a free plan that "runs actions 4 to 6" of step 2 (lifecycles §Reward; step 2 §2
  branches), and actions 5–6 send a **payment-success text and a payment-success chat message** (step 2 §2). Path (b)
  would literally tell the customer a payment succeeded. Which one this customer got is a data question; the folder
  supports both as `inferred`.
- "Nobody told me how many days were left": true by design. "Beyond [payment history and the bill] the app shows **no
  current plan end, days left or grace countdown**" (actions §Customer intro).
- "Today the internet just stopped": the folder **does not know what stops internet**. "The customer backend writes
  plan ends and tells the Netbox's session service only when a plan starts; no call at expiry was found" (step 5 §3);
  Customer Access Entitlement OS's block signal has no subscriber (core §7.7). So "the extra days ran out" is the
  reporter's belief, not established: it may equally be a supply or network fault.
- "How many free days was I supposed to get": the folder can answer the rule, not this customer's number: free 14-day
  plan, 2-day plan, the plan on the booking, or the location's first activation plan, by booking group (step 1 §3).
  The Technician's N can differ from it (actions §Technician: "N can differ from the first plan the booking service
  creates (14 days for some booking groups)").

### Q1 · Where does it live?
- **Steps:** 1 (first plan at install) is where the days and the story about them are set; 5 (expiry) is where it
  shows; 2 only through the reward plan's payment-success messages.
- **Actors and actions:** Technician — "Technician's app: play the PayG brief" (actions §Technician); Customer —
  "Messages: read reminders", "Chat: read the status banner", "view payment history" (actions §Customer).
- **Records:** the first plan's **plan rows** (customer backend; no status field, lifecycles §Measures and clocks);
  **Timeline event** (the reminders); **Reward** (booking offer); Customer status is not moved for short plans (the
  due chain runs only for plans of 28 days or more, lifecycles §Customer status; step 5 §4).

### Q2 · Why does it happen?
- **Three tellers of one fact, none reading the owner.** The plan length is owned by the customer backend's plan
  catalogue (step 1 §3: "The plan's length comes from the customer backend's plan catalogue, not the booking"); the
  Technician reads N from the install task (2 if missing); the booking service's free-days message and any reward
  plan's payment-success message are written by other services. Customer principle C1 "One fact, one owner" is
  broken in the telling (`11-Wiom-Customer-OS-Principles-WIP.md` §3).
- **The first plan is modelled as a recharge.** "Activate the first plan, nothing to pay, first recharge" and *recharge
  paid* amount 0 (step 1 §2). Anything downstream that keys off "a recharge happened" speaks to the customer as if they
  paid.
- **No end date is ever shown** (actions §Customer intro). The banner reads "Live" before and **on** the expiry day,
  "Net inactive" only from the day after (actions §Customer, banner row; step 5 §3). If service stops at the plan end,
  the banner still says Live for the rest of that day.
- **Reminders may not land.** They depend on an outside timeline executor (UNKNOWN, core §7.2, step 5 §7); pushes are
  dropped while the app is open (actions §Customer, reminders row); offsets are 2 and 1 days before, 4 hours before, at
  the end (lifecycles §Measures and clocks). For a 2-day first plan the "2 days before" reminder falls at or before
  activation (`inferred` from the offsets). The texts are unknown, so whether they name the end is unknown.
- **Days start before the customer is online.** "The plan's days start when the customer backend activates the plan,
  at the speed-test step. No code reads a first ping" (step 1 §3), before the Handshake.

### Q4 · What else moves if it changes?
- **Customer backend:** plan rows, timeline events (every plan slice reschedules them), payment-success text and chat
  message, the legacy first-recharge release for first plans of 30 days or less (step 1 §2 and §3; step 2 §2).
- **Booking service:** picks the first plan and sends the free-days message (step 1 §2); **customer offer service**
  for booking rewards (lifecycles §Reward).
- **Message orchestrator** templates; **customer app** chat home and banner.
- **Technician's app** brief: owned by booking-to-install (core §8 "In" row: the first plan request at the speed test).
- **CSP platform:** the first plan's *recharge paid* is already dropped by Customer Access Entitlement OS
  (ISS-RECHARGE-12, step 1 §1); no CSP-side change follows from a wording change. Changing *when* days start would move
  the day-15 lapse check and every reminder (step 5).
- **Other workflows (core §8, unchecked):** booking-to-install, `customer-acquisition-booking` (booking group picks the
  plan), PayG plan migration (its "free-trial carousel", actions §Customer "open plans" — a second thing a customer
  might call a trial), netbox-recovery (the day-15 lapse).

### Q10 · Is this the right place?
It shows at step 5 (service stops) but starts at step 1: the customer was told a number by a person reading a
different number from the system, then received machine messages that framed the days as paid, then got no
end date anywhere. Fixing step 5 reminders alone leaves the wrong story in place. The higher lever is the
**information flow** from the plan's owner to every surface (`10-Wiom-Systems-Thinking.md` §4, Information flows),
plus removing the human retelling of a number (a step the system can do itself). Also note: the comparer persona's
question 7 is exactly "Is the trial real — does it simply stop?" (`14-Customer-Persona.md` §4).

### Q3 · What can change, and what can't?
- **Turns on:** C1 "One fact, one owner" and P1 "Truth before convenience" (customer principles §3, §5). Settled: "Tell
  them they are at risk so they engage. No. Customers see what is happening and what to do about it" (§7) — showing
  the end date is "what is happening", not a risk label.
- **Changing what counts as a kind of truth** (e.g. making extra internet days a separate kind of thing from a
  recharge) is architectural and must go to a person (customer principles §9 rule 3).
- **Company tests** (`00-Wiom-Company-Context.md` §5): cash-flow fit is helped (a customer who knows the end date can
  plan the first recharge); platform test untouched.
- **Strategic tradeoff #3** says "After a first plan of about a month" (`02-Wiom-Strategic-Tradeoffs.md` §3), while the
  code gives 14 or 2 days for some booking groups (step 1 §3). That gap is for a person, not this answer.
- **CSP side:** P3 "A design must never require a CSP to quote, explain or defend a price" and S1 "never left looking
  small" (`12-Wiom-CSP-OS-Principles-WIP.md` §5, §7) favour taking the number out of the Technician's mouth.
- **Wording:** customer-facing term is "extra internet days" (folder terminology, owner ruling); "recharge" only for a
  customer paying; not "trial", "validity" or "plan" for the promise (`Wiom-Operational-Terminology.md`, Recharge and
  Customer entitlement rows).

### Q5 · What is broken or unknown nearby?
- ISS-RECHARGE-12: Customer access starts blocked with no entitlement after install (step 1 §6) — must not rely on the
  CSP platform knowing about the first plan.
- ISS-RECHARGE-33: first-plan and reward-plan routes check no caller (step 1 §6, step 2 §6) — must not grant days
  through them from a new interface.
- ISS-RECHARGE-34: a redelivered first-plan request makes a second plan (step 1 §6) — must not replay activation.
- ISS-RECHARGE-35: a reward plan on a lapsed account counts as a first recharge (step 2 §6) — must not key behaviour off
  the first-recharge flag.
- Unknowns: what stops internet (step 5 §7); the timeline executor (step 5 §7); message texts (core §9).

### Q6 · How would we know it worked?
Queries (metric identifiers to be taken from the analytics layer's own descriptions, evidence principles §4.1):
- Share of new installs whose first paid recharge lands **before** the first plan end (free→paid conversion on time),
  by booking group, before vs after.
- Customer chat or call contacts in the 72 hours around the first plan end whose intent is "internet stopped" or "how
  many days", per 100 installs.
- Share of new customers who open the plans page in the 48 hours before the first plan end.
- Mismatch rate: installs where the Technician brief's N ≠ first plan length (should go to zero).

### Options
1. **One source for the first plan's story (recommended core).** Every surface reads the created plan rows: the
   Technician's brief shows the created plan's days instead of the install task's N; the free-days message says "N
   extra internet days, free, until <date, time>"; zero-amount plans (first plan, booking reward plan) never send
   payment-success wording. Information-flow change.
2. **Remove a step: the Technician no longer states a number.** The brief says "your extra internet days and their end
   date are in the Wiom app"; the system message is the only teller. Removes the human retelling (and the S1 risk).
3. **Show the plan end in the app for every customer** — the chat home shows "Internet until <date>" and, in the last
   day, "Ends today at <time> · Recharge", from the customer backend's plan end. Different place: the steady state
   (step 5), and it serves every plan, not only the first.
4. **Start the days at the Handshake, not the speed test** (step 1 §3; customer principle P2 "Our delay does not consume
   what they paid for"). Different place in the journey, upstream. Moves every timer.
5. **Model extra internet days as their own kind of grant, not a recharge.** Architectural (customer principles §9.3);
   would touch *recharge paid*, the legacy first-recharge release and ISS-RECHARGE-35. Escalate, don't recommend now.

### Recommendation: 1 + 2 + 3
**Rules, states, information, money, who does what:**
- **Information:** the customer backend's plan end is the only source for days and end date. The booking service's
  free-days message, the Technician's brief and the app all read it. Zero-amount plans use an "extra internet days
  added" template, never payment-success. The chat home shows the plan end always and an "ends today" line on the last
  day; the last pre-expiry message is guaranteed to fall after activation for short first plans (offsets relative to
  plan length).
- **Who does what:** the Technician stops stating a number and points to the app (removes a step); nobody on the CSP
  side explains days or price (CSP P3).
- **States:** none added. **Money:** none moves. The legacy first-recharge release is untouched.

**Q7 cost and shifted burden.** Small to medium: template changes, one read on the chat home, a brief change in the
Technician's app (booking-to-install owns it), a reminder-offset rule for short plans. Running cost nil. Burden shifts
off the Technician and CSP (no quoting), off support (fewer "how many days" contacts). Strain: the chat home's
banner reads the server status once per chat start (actions §Customer) — the end date must come from the plan end,
not the status, or it inherits the four-computations problem (core §7.9).

**Q8 cases outside the normal path.**
- Customer had first plan **and** a booking reward plan stacked → app shows the combined end; message lists both.
- Customer recharges during extra internet days → the new plan queues behind; app shows the later end (step 2 §3
  start rule).
- Older customer app versions → no plan end shown; the message carries the date.
- Timeline executor late or absent → the app end date still informs; reminders are a second channel, not the only one.
- Internet stops **before** the plan end → this is a service fault, not expiry; the app showing "until <date>" makes
  it visibly so, and the customer goes to support (service-task-to-resolution, core §8 "Shared" row). Support handles.
- Plan end shown but internet keeps working after it (nothing found switches it off, step 5 §3) → the app says "ended"
  while service runs; acceptable, but the implementation stage must find what actually stops service before choosing
  the "ends at <time>" wording.
- Days lost between speed test and Handshake → small; option 4 left for a person if data shows long gaps.

**Q4 what else moves.** Booking service, customer backend templates and timeline offsets, message orchestrator,
customer app chat home, Technician's app (booking-to-install). Nothing on the CSP platform. Cross-workflow effects
unchecked.

**Q5 issues touched and avoided.** No new route grants days (ISS-RECHARGE-33); no replay of activation (-34); nothing
keyed off the first-recharge flag (-35); nothing relies on Customer access for the first plan (-12).

### Known and assumed (Q9)
- **Known:** the app shows no plan end; the banner says Live on the expiry day; the Technician's N can differ from the
  plan; reward plans send payment-success messages; days start at the speed test.
- **Assumed, could overturn it:** that **this customer's internet stopped because the first plan ended.** Nothing read
  switches internet at plan end. If service stopped while days remained, the problem is a service fault (possibly a
  supply issue) and the answer moves to service-task-to-resolution; the information fix still helps but is not the
  cure.
- **Data queries:**
  1. For customers installed in the last 60 days: first plan end time vs the time their Netbox sessions stopped (Netbox
     session logs); share stopping within ±1 hour of the plan end vs earlier vs not at all.
  2. Messages sent in the first 2 hours after install, by template id, per booking group — how many new customers got
     a payment-success template.
  3. Install task N vs created first plan length, per booking group (mismatch rate).
  4. Timeline events for first plans: scheduled vs fired, and delay, per offset; share of 2-day first plans whose
     pre-expiry reminders fired before activation.
  5. Booking offer rewards redeemed at install, share of installs.

**Questions for a person.** Should extra internet days stay modelled as a recharge? Is "first plan of about a month"
(strategic tradeoffs) still the policy, given 2- and 14-day first plans? **Implementation must confirm in code:** what
stops internet at plan end; the free-days and payment-success template texts; whether payment history lists the
first plan.

### FACTS RELIED ON
1. Technician's brief "N days of net starting now", N from install task (2 if missing), can differ from the first
   plan — actions §Technician.
2. First plan by booking group; length from the plan catalogue — step 1 §3.
3. First plan created as a first recharge with nothing to pay; *recharge paid* amount 0; free-days message by booking
   service — step 1 §2.
4. Booking offer reward redeemed after install creates a free plan that runs step 2 actions 4–6 — lifecycles §Reward;
   step 2 §2.
5. Step 2 actions 5–6 send payment-success text and chat message — step 2 §2.
6. App shows no plan end, days left or countdown — actions §Customer intro.
7. Banner "Live" through the expiry day, "Net inactive" from the next — actions §Customer; step 5 §3.
8. Reminder offsets 2 and 1 days, 4 hours before, at end, days 1, 2, 5, 8 after — lifecycles §Measures and clocks;
   step 5 §2.
9. Timeline executor UNKNOWN; pushes dropped while app open; texts UNKNOWN — step 5 §7; actions §Customer; core §9.
10. Days start at the speed-test activation, no first-ping logic — step 1 §3; lifecycles §Measures and clocks.
11. No call at expiry to the session service was found; block signal has no subscriber — step 5 §3; core §7.7.
12. Due chain only for plans ≥ 28 days — lifecycles §Customer status; step 5 §4.
13. ISS-RECHARGE-12, -33, -34, -35 — step 1 §6, step 2 §6.
14. PayG migration's free-trial carousel — actions §Customer, "open plans".

### Files read for P2
Actions §Customer, §Technician; lifecycles §Customer status, §Autopay mandate (passed over), §Timeline event, §Reward,
§Measures and clocks; steps 01, 02, 05; folder terminology (grep); `00-global-context/Wiom-Operational-Terminology.md`
(grep); `01-solution-context/11-Wiom-Customer-OS-Principles-WIP.md`, `14-Customer-Persona.md`; plus the global files
listed under P1.

---
## P3 · Refund dispute: customer says paid and no internet, CSP says ISP renewal done; Ops cannot see what happened

**Router.** Two rows fit. "The customer recharged but has no service" → Customer section, Customer access and
Connection lifecycles, steps 4 and 8. "A refunded recharge kept its days, or the refund never landed" → Customer
records user section, Recharge refund request and payout lifecycles, steps 2 and 4. Upstream of step 4 is step 2;
the CSP's side is step 7 (already read for P1). Read: actions §Customer records user, §Customer, §CSP owner;
lifecycles §Recharge refund request and payout, §Customer access, §Connection copy, §Supply obligation, §Connection,
§Legacy ISP renewal task, §ISP renewal task, §Portal run, §Measures and clocks; steps 2, 4, 7, 8. The "Wiom Ops user"
is the folder's **Customer records user** (Wiom Hub; team UNKNOWN, actions §Customer records user).

**Checking the reporter's beliefs.**
- "No one place": partly wrong. Wiom Hub's customer detail already shows "the active plan and its dates, bills,
  transactions, refund status and the connection's ISP renewal tasks from TAS" (actions §Customer records user, view
  plan and billing). What it lacks: whether the recharge reached the CSP platform, the connection's pause/resume, the
  ISP renewal window and claim, and the order of all of these.
- "The CSP says the ISP renewal was done": on the platform that means **a claim was accepted**, which rests on the
  CSP's word (step 7 §6, ISS-RECHARGE-01, -07); on automation, "success" can mean nothing was renewed
  (ISS-RECHARGE-54). The platform cannot confirm an ISP renewal happened.
- "Whether the recharge went through" has several meanings the folder separates: payment captured (legacy payment
  service), plan made (customer backend), recharge confirmed on the CSP platform (step 4). Each can fail alone
  (step 2 §1 "captured but lost"; step 4 §1 "lost").
- "Their internet never came back": **nothing read switches internet** (core §7.7); what a paused connection does to
  service is UNKNOWN (step 8 §3). So no record available today can prove the customer had or lacked service.
- "Deducting it from what the CSP is owed": the folder has **no refund-to-CSP deduction path**. The only recovery
  mechanism is Compensation OS's correction debt, which every new credit clears in full (ISS-RECHARGE-48, step 8 §6).

### Q1 · Where does it live?
- **Steps:** 4 (recharge reaches the CSP platform) and 8 (ISP renewal confirmed or window runs out), with 7 (the claim)
  and 2 (Wiom Hub refund, a branch of step 2).
- **Actor and actions:** Customer records user — "Wiom Hub: view plan and billing", "refund a recharge", "approve a
  refund request", "reject a refund request" (actions §Customer records user).
- **Records, by owner:** payment (legacy payment service, not in repos); plan rows (customer backend); expiry row
  (Customer Recharge Validator); Customer access with customer entitlement end and Supply obligation (Customer Access
  Entitlement OS); Connection with stored window end, pause reason and count (Connection Lifecycle OS); ISP renewal
  window rows with CSP and reference (Renewal Validator); ISP renewal task, payout claim, portal run (TAS, recharge
  automation); payout entry (Compensation OS); Recharge refund request and payout (customer backend). Lifecycles
  §Customer access, §Connection, §ISP renewal task, §Portal run, §Recharge refund request, §Measures and clocks.

### Q2 · Why does it happen?
- **Two sides that never see each other, and nothing reconciles them** (actions intro; core §7.3). The customer
  backend can hold a plan the CSP platform never received, or applied to the customer's newest connection in any state
  (step 4 §3 "Which connection").
- **The customer's no-service has several possible causes the folder names:** payment captured but plan lost (step 2
  §1); recharge dropped or on the wrong connection (step 4 §1); connection PAUSED for a missed ISP renewal, so the
  recharge moves Customer access to CAEO_STATE_BLOCKED_BY_SUPPLY and only opens a reactive task (step 4 §2 branches);
  the app showed "failed" and a retry made a second payment (step 2 §2); service switching is unknown (core §7.7).
- **The CSP's "done" has several meanings:** claim sent before renewing (the claim button is labelled "Recharge Now",
  actions §CSP owner); renewal on the portal never collected, so never confirmed (step 7 §2); a late claim writes a
  window already over and the next sweep re-pauses (step 8 §2 "Late success"); automation success that renewed nothing
  (ISS-RECHARGE-54).
- **Order is hard to recover:** the Renewal Validator "takes the claimed start as 'now'" (step 7 §3; ISS-RECHARGE-02);
  bridge deliveries carry a new event id each time (step 4 §2); sweeps and the expiry poll have unknown callers
  (core §7.2), so a "window expired" may be stamped late.
- **Wiom Hub shows one side.** The two older pages for ISP renewal proof and tracking are removed in code (actions
  §Customer records user).
- **The refund decision is coupled to the CSP question.** Ops is trying to settle "who is right" before refunding,
  which makes the customer wait on a fact the platform cannot establish.

### Q4 · What else moves if it changes?
- A timeline read touches every owner above: customer backend, Customer Recharge Validator, Customer Access
  Entitlement OS, Connection Lifecycle OS, Renewal Validator, TAS, recharge automation, Compensation OS, and the legacy
  payment service (outside the repos).
- A refund rule touches the Recharge refund request (which today does not end the plan or the customer entitlement,
  lifecycles §Recharge refund request) and the payment reversal on the CSP platform (*payment reversed* exists, "Nothing
  calls the reversal route", lifecycles §Customer access).
- A CSP deduction touches Compensation OS and earnings (core §8 "Out" row: `earnings-cycle-payout`,
  `csp-wallet-withdrawal`) — unchecked across workflows.
- service-task-to-resolution shares the paused connection (core §8 "Shared" row); netbox-recovery if the recharge was a
  rescue (step 4 §2).

### Q10 · Is this the right place?
The dispute shows at the Wiom Hub refund page but starts in three upstream places: step 4 (no reconciliation between
the customer backend and the CSP platform), step 7 (the claim carries no proof), and the unknown link between records
and actual service. Two things follow. First, the visibility gap is real and an **information-flow** fix (one
timeline) is cheap leverage (`10-Wiom-Systems-Thinking.md` §4). Second, the bigger lever is a **rule** change: stop
making the customer's remedy wait on the CSP question. The customer's remedy turns on evidence of harm to the
customer; the CSP's deduction turns on evidence of the CSP's fault. Today one person decides both from one case. The
systems-thinking file's governing line applies: repeated manual intervention marks a missing loop (§7, "The one that
governs the rest").

### Q3 · What can change, and what can't?
- **Customer side turns on** C4 "Attribution comes from evidence … Unknown defaults to treating the customer as
  blameless until it is resolved" and C2 "Response scales to verified harm" (customer principles §3); P7 "Value is never
  silently absorbed" (§5); obligations: financial (returned as money) vs restorative (entitlement extension) (§6). So
  the customer's remedy cannot wait on, or be reduced by, the CSP dispute.
- **CSP side turns on** P4 "Risk follows control", P6 "Enforcement is impersonal … never a single event; a breach of a
  primitive stops immediately" and §11 rule 4 "Where a design would need someone's discretion at run time to come out
  fair, report the rule as wrong" (`12-Wiom-CSP-OS-Principles-WIP.md`). An Ops person deciding case by case whether to
  deduct is exactly that discretion. E1 "No changes out of the blue" bars a surprise deduction.
- **Company:** the customer belongs to Wiom; Wiom handles billing and disputes (`00-Wiom-Company-Context.md` §7);
  strategic tradeoff #5 "Anything needing manual handling per customer breaks the arithmetic" and #9 automation
  (`02-Wiom-Strategic-Tradeoffs.md`).
- **Can't:** decide here a new money rule for CSP deductions — that is a commercial value and a P4 question for a
  person (CSP principles §11 rule 6).

### Q5 · What is broken or unknown nearby?
- ISS-RECHARGE-04: anyone with a gateway token can create a recharge confirmed (step 4 §6) — the timeline must take
  payment truth from the payment service, never from Customer access or a rescue.
- ISS-RECHARGE-01, -02, -07, -54: the claim and automation success are not proof of an ISP renewal (step 7 §6).
- ISS-RECHARGE-03: older release route confirmations arrive with fresh ids and no Renewal Validator record (step 8 §6).
- ISS-RECHARGE-48: corrections cannot recover a wrong payout (step 8 §6) — any CSP deduction must not lean on it.
- ISS-RECHARGE-09: named permissions pass any token (step 4 §6) — a new Hub read must use real access control.
- Unknowns: what stops/restores internet (step 4 §7, step 8 §7); how often recharges are dropped or misapplied
  (step 4 §7); what a Wiom Hub refund does to the plan and entitlement (core §9; step 2 §7); how often CSPs claim
  without renewing (step 7 §7).

### Q6 · How would we know it worked?
- Median time from refund request PENDING to APPROVED/REJECTED, before vs after.
- Share of refund requests decided by rule without a person.
- Repeat contacts from the same customer within 7 days of a refund decision.
- Counts surfaced by the timeline's mismatch flags (payment with no plan; plan with no recharge confirmed; recharge on a
  non-newest connection; connection PAUSED while the customer has days), per week — the base for fixing step 4.
- For CSP-side: count of claims later contradicted by portal evidence (needs option 3).

### Options
1. **One connection timeline in Wiom Hub** (read-only). Ordered by each owning system's receive time: payment captured
   → plan rows → recharge confirmed on the CSP platform (and on which connection) → Customer access changes → connection
   pause/resume → ISP renewal task opened/resolved → claim received (flow, claimed window, CSP named) and any portal run
   with its result → payout credit → refund request and payout. Each row labelled with what it proves ("claim
   accepted", not "ISP plan renewed"), and mismatch flags. Information-flow fix.
2. **Remove the decision step: decouple and automate the customer's remedy.** A governed rule decides the customer's
   remedy from the timeline and service evidence: payment with no plan, or a duplicate → financial, refunded
   automatically; plan made but service not delivered for a verified period → restorative (days back) or refund of the
   unused days per the governed rule; evidence of service → decline, with the evidence. Unknown → customer blameless
   (C4). The CSP question leaves the refund path entirely. (Removes the step where Ops adjudicates both.)
3. **Intervene at step 7 (different place, upstream):** the claim carries evidence — on the automation flow, the
   portal's read expiry from the run; on the manual flow, a portal screenshot as in the install proof (step 1). Then
   "the CSP says it was done" becomes checkable, and any CSP-side consequence can follow a rule.
4. **Intervene at step 4 (different place):** reconcile the customer backend's plans against recharge confirmed on the
   CSP platform and re-send or flag lost ones, so the commonest "paid, no service" cause is caught before the customer
   complains.
5. **Tell the customer** when service is held for an ISP renewal (connection paused) — "nothing tells the customer
   about the CSP's ISP renewal" (core §7.8). Reduces the dispute's confusion; does not answer Ops.

### Recommendation: 1 + 2 now; 3 and 4 as the follow-on that removes the cause
**Rules, states, information, money, who does what:**
- **Information:** the Wiom Hub connection timeline (option 1) is the case file. It reads each fact from its owner (C1),
  stamps the owner's receive time, and labels claims as claims.
- **Rule for the customer (option 2):** the customer's remedy is decided from the customer-side facts and service
  evidence only. Lost or duplicate payment → refund automatically (financial obligation). Recharge made but service
  absent for a verified span → the governed restorative rule (entitlement extension, or refund of unused days — which
  one is a person's call). No service evidence either way → customer blameless (C4), remedy granted. A refund also
  **ends the refunded days** on both sides (today nothing ends the plan or the customer entitlement; the CSP platform's
  *payment reversed* route exists with no caller) so value is decided once, not twice (P7).
- **Rule for the CSP:** no deduction from this path. A CSP consequence follows only from claim evidence (option 3) read
  as a weekly pattern (P6), stated in advance (E1), by rule, never by an Ops judgement in one case (CSP principles §11
  rule 4). Until option 3 exists, the timeline only records the claim; it does not accuse.
- **Who does what:** Ops handles only cases the rule cannot decide (missing data, abuse signals), and those are logged
  as rule gaps, not exceptions.
- **Money:** refunds from Wiom to the customer as today; no CSP money moves on this path.

**Q7 cost and shifted burden.** Option 1 is a medium read-side build joining about nine systems, one of them (legacy
payment service) outside the repos. Option 2 is a rule plus automation on the existing refund request; it needs a
service-evidence source (see Q9). Running cost low; Ops time per case falls sharply. Burden shifts onto Wiom (it pays
some remedies where the CSP may have been at fault and recovers nothing on this path) — consistent with "the system
carries what the system controls" (P4) and "the customer is the objective" (`02-Wiom-Strategic-Tradeoffs.md`, closing
section). The CSP no longer waits on a deduction decision.

**Q8 cases outside the normal path, and who handles them.**
- Payment captured, no plan (lost in customer backend) → automatic refund; timeline flag feeds option 4.
- Two payments after a "failed" screen → refund the duplicate automatically (step 2 §2).
- Recharge applied to the customer's newer booked or ended connection (step 4 §2) → flag; restore the days on the
  right connection or refund; engineering fixes the root (option 4).
- Recharge landed on a PAUSED connection → customer remedy by rule; the open reactive ISP renewal task stays the CSP's
  work (step 4 §2).
- CSP claimed after the claim window ended → the window is already over and the connection re-pauses (step 8 §2); the
  timeline shows both.
- Claim via the older release route (ISS-RECHARGE-03) → no Renewal Validator record; the timeline shows a confirmation
  with no claim, flagged.
- Refund approved while the plan keeps running (today) → both money and days; the rule ends the days.
- Refund payout stuck at INITIATED because nobody listed it (lifecycles §Recharge refund payout) → the rule's own poll,
  or the timeline read, must sync it.
- Customer claims no internet while service evidence shows use → decline with the evidence; a person reviews repeated
  claims as a pattern, not a single case (C2, P6 analogue).
- CSP in a settled posture or exiting → no effect on the customer remedy.

**Q4 what else moves.** Wiom Hub (new page), every owner's read API, customer backend refund rule, Customer Access
Entitlement OS's payment reversal (gets a caller), customer offer service only if a reward rode on the refunded
recharge. Earnings is deliberately untouched. Cross-workflow effects unchecked.

**Q5 issues touched and avoided.** Payment truth from the payment service, not Customer access (ISS-RECHARGE-04);
claims labelled as claims (-01, -02, -07, -54); no reliance on corrections to claw back (-48); no dedupe by event id
(-03); Hub read uses real access control, not named permissions (-09).

### Known and assumed (Q9)
- **Known:** the two sides do not reconcile; the claim is not proof; Hub shows plan, transactions, refunds and TAS
  tasks but not the CSP platform's view; the refund does not end the days; corrections cannot recover payouts.
- **Assumed, could overturn it:** that **a per-connection signal of actual service exists** (Netbox session or usage
  logs with timestamps). The folder says nothing read switches internet and the effect of a pause is unknown. Without
  that signal, the timeline shows records but cannot say whether the customer had internet, option 2's "verified harm"
  cannot be computed, and every case falls back to C4 (customer blameless) — still decidable for the customer, but with
  no protection against abuse.
- **Data queries:**
  1. Does a Netbox session or usage log exist per connection with timestamps (network owners)? For the last 90 days'
     refund requests, sessions in the 72 hours after the disputed recharge.
  2. For those refund requests: share with a recharge confirmed for the same payment reference on the CSP platform;
     share on a connection that was not the customer's only one; share where Connection was PAUSED at the recharge.
  3. Captured payments with no plan rows, per week (legacy payment service vs customer backend).
  4. Claims received after their task's claim window ended; claims on automation-flow CSPs with no portal run.
  5. Refund requests at INITIATED older than 7 days.

**Questions for a person.** Restorative days or money back when the customer's days could not be used? Should a CSP
ever bear a cost from a customer refund, and on what evidence? Which team owns the refund queue? **Implementation must
confirm in code:** what a Wiom Hub refund does to plan rows and the customer entitlement; whether Wiom Hub can read the
CSP platform's records with real access control; whether the claim stores its receive time apart from the claimed
start.

### FACTS RELIED ON
1. Wiom Hub customer detail shows plan, bills, transactions, refund status, TAS ISP renewal tasks — actions §Customer
   records user.
2. Older Hub ISP renewal proof and tracking pages removed — actions §Customer records user.
3. Refund approval does not end the plan or customer entitlement (UNKNOWN beyond) — actions §Customer records user;
   lifecycles §Recharge refund request.
4. Refund payout syncs only when the list is read — lifecycles §Recharge refund payout.
5. Captured-but-lost plans; retry after "failed" makes a second plan — step 2 §1–§2.
6. Recharge goes to the newest connection in any state; lost if no record, CLOSED or older end; no reconciliation —
   step 4 §1–§3; core §7.3.
7. Recharge on a PAUSED connection → CAEO_STATE_BLOCKED_BY_SUPPLY and a reactive obligation — step 4 §2; lifecycles
   §Customer access.
8. Nothing read switches internet; pause effect UNKNOWN — core §7.7; step 8 §3.
9. Claim checks no proof, CSP or caller; takes the claimed start as now; batch transaction — step 7 §3.
10. Claim button labelled "Recharge Now" — actions §CSP owner.
11. Late claim writes an expired window, re-pause — step 8 §2.
12. Automation success can renew nothing — step 7 §2; lifecycles §Portal run.
13. *Payment reversed* has no caller — lifecycles §Customer access.
14. Correction debt cleared in full by every credit — step 8 §3, §6.
15. Bridge deliveries carry new event ids — step 4 §2.
16. Nothing tells the customer about the CSP's ISP renewal — core §7.8; actions intro.
17. Hazards ISS-RECHARGE-01, -02, -03, -04, -07, -09, -48, -54 — steps 4, 7, 8 §6.

### Files read for P3
Actions §Customer records user, §Customer, §CSP owner; lifecycles §Recharge refund request and payout, §Customer
access, §Connection copy, §Supply obligation, §Connection, §Legacy ISP renewal task, §ISP renewal task, §Portal run,
§Measures and clocks; steps 02, 04, 07, 08; plus the global files listed under P1 and P2.

---

## All files read this run
- `02-workflow-context/USING-WORKFLOW-CONTEXT.md`
- `02-workflow-context/recharge-to-isp-renewal/00-core.md` (all), `01-actions.md` (all), `02-lifecycles.md` (all
  sections except §Customer security deposit order, §Netbox, §Install verification, §Proof
  review, §Dominance choice, §Prepaid month credit), `RECHARGE-TO-ISP-RENEWAL-TERMINOLOGY.md` (grep only)
- `steps/01`, `02`, `04`, `05`, `06`, `07`, `08` (not `03-autopay`: no problem touched autopay)
- `03-interdependence-context/README.md` (placeholder)
- `00-global-context/00-Wiom-Company-Context.md`, `02-Wiom-Strategic-Tradeoffs.md`, `Wiom-Operational-Terminology.md`
  (grep only)
- `01-solution-context/10-Wiom-Systems-Thinking.md`, `11-Wiom-Customer-OS-Principles-WIP.md`,
  `12-Wiom-CSP-OS-Principles-WIP.md`, `13-CSP-Persona.md`, `14-Customer-Persona.md`,
  `15-Wiom-Evidence-Principles-WIP.md`
