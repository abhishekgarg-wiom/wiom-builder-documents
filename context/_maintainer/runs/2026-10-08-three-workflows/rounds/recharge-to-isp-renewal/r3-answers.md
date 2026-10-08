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
