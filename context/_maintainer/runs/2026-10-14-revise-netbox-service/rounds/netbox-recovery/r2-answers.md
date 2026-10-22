# Round 2 answers: netbox-recovery (2026-10-15)

Problems are in `r2-problems.md`, labelled N1 to N3 there; they are answered here as P1 (N1), P2 (N2) and P3 (N3).
Folder paths below are relative to `context/04-workflow-context/netbox-recovery/` unless named otherwise. The
interdependence context is not built (`03-interdependence-context/README.md`), so every cross-workflow effect
below comes from the core's §8 hand-offs table and is otherwise unchecked.

---

## P1. Customer: handed back the Netbox, no customer security deposit refund, no proof of return

### Checking the reporter's claims first

| Claim | What the folder says |
|---|---|
| "I handed back the Netbox" | Three recorded ways exist, and each ends differently for the refund: a CSP or Technician scan at the home (Pickup task: COMPLETED, Netbox custody: IDLE); a photo review a Wiom Ops user approves (same end); or the customer takes it to the CSP, who takes CSP app: accept a self-drop (Netbox custody: RETRIEVAL_PENDING, the task stays open, nothing is emitted until a warehouse return). A hand-over the CSP never records leaves custody at CUSTOMER_RECOVERY_PENDING (step 3 §1 exits table, §2 second diagram). Which one happened to this customer is unknown and decides the cause. |
| "weeks with no sign" | Consistent. Neither recovery path above releases the refund by itself: only a legacy close with resolution picked, or the picked route if TAS's event is routed to it (UNKNOWN), does (core §7.10; step 7 §1). |
| "nothing telling me whether it is being processed, rejected, or forgotten" | True. The app shows no amount or date; a refused payout request leaves no record at all; a failed payout tells nobody and the chat falls back to "net active" (01-actions, Customer: check the refund). |
| "I don't know who to ask" | Partly true. The chat exists but answers by customer state, not by any pickup record (01-actions, Customer: ask to cancel the pickup). The one human release door is the Wiom CX team resolving the legacy case as picked in Kapture, which sees only the legacy record (01-actions, Wiom CX team). Nothing routes the customer there. |
| "what I did wrong, if anything" | Three customer acts lose or stall the refund untold: any plan activation (a recharge, even a free bulk outage-compensation plan) closes the order whatever its status; a lapse order has no UPI ID until the customer adds one; three UPI ID entries silently re-add the pickup charge (01-actions, Customer: recharge, add or change the UPI ID). Two causes are not the customer's at all: a pickup started by a CSP exit, or a lapse with no deposit and no migrated status, opens no order to refund through (step 1 §1, "Records written, by door"). |
| "nothing I can point to that proves I returned it" | True. The scan sends a blank one-pixel image as proof (step 3 §3, Proof); the customer is sent nothing at hand-over; the older flow's 4-digit code is made up by the CSP's phone and checked by nothing (01-actions, CSP owner: work a pickup in the older pickup flow). |

### Q1. Where does this problem live?

- **Step:** step 7 (Deposit refund), at its release, with the cause one step upstream at the hand-over record in
  step 3 (Visit and scan) or step 8 (warehouse return) (core §4 journey: J3/J8 → J7 only through the
  "routing UNKNOWN" edge, and LEGCLOSE → J7).
- **Actor and action:** the Customer's "Customer app: check the refund" and "open the pickup summary"
  (01-actions, Customer); the release itself is done by the customer backend on a legacy close or a picked-route call.
- **Records:** Customer security deposit order (customer profile service), most likely still CREATED, or
  ROUTER_PICKED_BUT_NO_UPI, FAILED or CLOSED; Legacy pickup record (legacy tickets service), still OPEN; Pickup task
  (TAS) COMPLETED or still open; Netbox custody (Asset Custody OS) IDLE, RETRIEVAL_PENDING, RETURNED or still
  CUSTOMER_RECOVERY_PENDING (02-lifecycles, those four sections).

### Q2. Why does it happen?

1. **Two chains, and the refund listens to the wrong one.** One start writes four records and nothing compares
   them (core §7.1). The recovery fact is written on the CSP platform (Pickup task, Netbox custody); the release
   listens to the legacy chain. A CSP-platform recovery reaches the order only if the routing registry sends TAS's
   customer-addressed recovery event to the customer backend's picked route, and no subscription is in the code
   read (core §7.10, §9; step 7 §1; ISS-NBREC-27 (Critical)). Whether the legacy task service still closes records as
   picked is UNKNOWN (core §9). So a Netbox the CSP scanned can leave the order CREATED until someone in the Wiom CX
   team happens to close the Kapture case as picked.
2. **Self-drop emits nothing.** Accept a self-drop moves custody to RETRIEVAL_PENDING, pays nothing and leaves the
   task open until a warehouse return; until then nothing can release the refund (step 3 §2; step 7 §5, "Paths that
   emit nothing"; ISS-NBREC-09). Who collects from the CSP, and when, is UNKNOWN (step 8 §7).
3. **A release can fail silently.** A refused payout request (above the payout cap, a code constant, or at or below
   ₹0) or a payments-service outage writes FAILED, throws, and rolls back: the order still reads CREATED, nothing
   records the failure, and the customer backend has already removed and archived the account
   (02-lifecycles, Customer security deposit order: CREATED → PROCESSING; step 7 §2 business branches;
   ISS-NBREC-23, ISS-NBREC-24 (High)). A failed payout result goes to FAILED and ends there: no retry, no message
   (step 7 §3, Result).
4. **No UPI ID.** A lapse order has none; the release then parks in ROUTER_PICKED_BUT_NO_UPI with one message, and
   Wiom Hub shows that as "Not started" (step 7 §2; 01-actions, Wiom Hub user with customer permissions: see refund details).
5. **A plan closes the order whatever its status.** Only a payout already in flight still lands (core §7.10;
   02-lifecycles, → CLOSED row). Nothing tells the customer a refund owed is gone (01-actions, Customer: recharge).
6. **Information flow.** The customer is never told whether a CSP is coming or why a refund stalled (core §7.11).
   The app reads only the order's status and UPI ID flag, though the customer profile service already returns the
   full breakdown (step 7 §5 precedents). With the Netbox detached and no open order, the app says the refund is
   complete whether or not anything was paid (01-actions, Customer: check the refund).
7. **No evidence for the customer.** Proof is a blank image; no record or message gives the customer the date,
   Netbox or CSP of the hand-over (step 3 §3).

### Q4. What else moves if I change it?

- **Account-wide release effects.** Both doors run the same release: Customer status → REMOVED, archival 30
  minutes later (code default), autopay revoked, the Netbox freed in the Netbox remote service, all keyed on the
  whole account, not the returned Netbox's connection (02-lifecycles, Legacy pickup record OPEN → CLOSED picked;
  Customer status; ISS-NBREC-257). A new trigger that reuses the release inherits all of this unless the refund is
  split from removal.
- **CSP money (step 6).** No money link exists between steps 6 and 7 (core §4 note). Tying the refund to custody
  does not touch the CSP payout or Path B charge, but it means a custody move made on the caller's word
  (ISS-NBREC-18, -19, -20) would now also pay the customer.
- **Payments service.** Payouts are keyed per order: a second release pays nothing (ISS-NBREC-25), a new order pays
  again (ISS-NBREC-69) (step 7 §3).
- **Message orchestrator.** Every new customer message is a change there too (step 7 §5, Messages).
- **Wiom Hub.** The Net Box Return Requests tab reads the legacy chain for "CSP collected Net-box"
  (01-actions, Wiom Hub user with customer permissions).
- **Other workflows (core §8):** recharge-to-isp-renewal (every plan closes the order; a recharge closes that NAS
  ID's legacy record as retained); address-to-install (the deposit amount copied at install). Unchecked beyond §8.

### Q10. Is this the right place to intervene?

No, not at step 7 alone. The symptom shows at the refund, but it starts where the Netbox is handed over: the fact
"the Netbox is back" is recorded by Asset Custody OS, and the refund cannot see it (core §1, §4). Better refund
messages alone would describe a release that never comes. The levers that fit are **information flows** (the refund
system cannot see the recovery; the customer cannot see either) and **rules** (the release is keyed on the legacy
record, not on the record that owns the fact) (`10-Wiom-Systems-Thinking.md` §2, §4). The standing manual effort
(the Wiom CX team closing Kapture cases as picked) is the locator of the missing loop (`10` "The one that governs
the rest"). A step can be removed: once custody is the trigger, the legacy close as picked no longer needs to be a
release door. The folder's own precedent says a CSP-platform release trigger should settle the routing of TAS's
event and harden that door, not add a second one beside it (step 7 §5, Precedents).

### Q3. What can change, and what can't?

- **Hard limits** (`00-Wiom-Company-Context.md` §5): cash-flow fit leads, and returning the customer's own money
  promptly passes it; the platform test is untouched.
- **Settled positions** (`02-Wiom-Strategic-Tradeoffs.md` §2): the customer belongs to Wiom, so Wiom, not the CSP,
  owes the refund and its communication. §5 and §9: the fix must be automatic, not a per-customer manual step.
- **Customer OS principles** (`11-…` §3, §5, §6, §8): *one fact, one owner* (C1): whether the Netbox is back is
  custody's fact; the refund should consume it, not have the legacy record re-author it. *Value is never silently
  absorbed* (P7): a refund lost to a recharge, a rolled-back payout or an unrouted event is exactly this. §6: a
  customer security deposit is a Financial obligation, discharged as money. §8 names "Refunds stuck after the
  Netbox was collected" as this failure. §7 settled: "Write it off, we cannot reach them": No.
- **The OS that owns it:** System Terminology §2.2 gives the customer security deposit to the customer profile
  service, and §2.3 gives "closing a customer relationship: custody, refund, closure communication" to Customer
  Closure OS, read as the owning OS (`02-os-context/02-customer-os/wiom-cust-closure-os-v3.0-locked-20260622.md`).
  Its rules a design must keep: DEVICE_RECOVERED needs pickup proof (same Netbox, condition, a scan, photo or OTP
  confirmation) (§5.2); on DEVICE_RECOVERED the deposit refund is triggered automatically within an SLA, is
  re-queued on failure and flagged to Finance, never suppressed (§5.8, INV-EXIT-24, FM-EXIT-09); four
  customer-visible refund stages (§5.11, INV-EXIT-27); no write-off before automated retry, ops attempts and an
  alternative payout (§5.12, INV-EXIT-29); every exit gets multi-channel bookend messages (INV-EXIT-04, -13);
  a custody dispute defaults in the customer's favour when evidence is sparse (§10.2).
- **Divergences to flag (code breaks the OS):** the release keys on a legacy close, not on a custody outcome; a
  failed release is neither retried nor recorded; no stage is shown; a CSP-exit start opens no order at all; a plan
  activation after the Netbox is back still closes the order (the OS treats post-pickup as irreversible, §5.7 Zone 3).

### Q5. What's already broken or unknown nearby?

- **Hazards the design must not lean on** (step 7 §6, step 3 §6): ISS-NBREC-27 (Critical: the picked route acts on
  TAS's completion with a blank proof and no custody check; must not be routed without a customer-bound caller
  check, a custody-accepted check and connection scope); ISS-NBREC-38 (picked route checks no caller or proof);
  ISS-NBREC-267 (failure answered with a success status, no retry); ISS-NBREC-257 (account-wide effects);
  ISS-NBREC-69 (refund twice through a second order); ISS-NBREC-250 (refund routes check no caller);
  ISS-NBREC-72, -30, -255 (the self-drop flag is not the customer's choice); ISS-NBREC-18, -19, -41 (completion on the
  caller's word, blank proof); ISS-NBREC-21, -09 (self-drop accepted by identifier alone, task left open);
  ISS-NBREC-79 (a dropped warehouse hand-off). Also ISS-NBREC-23, -24, -25, -65, -86 (High) on the payout itself.
- **Unknowns** (core §9, step 7 §7): the registry's routing of TAS's event; whether the legacy task service is live;
  how many orders sit CREATED after a picked close (rolled-back releases); whether an archived customer can still
  add a UPI ID; whether late-fee step-ups land (ISS-NBREC-252).
- **How the recommendation avoids them:** it triggers on custody's acceptance, not TAS's completion; it scopes the
  release to the order of the connection whose Netbox came back and does not run account removal; it checks earlier
  payouts before paying; it adds a server-checked customer confirmation instead of trusting a blank proof.

### Q6. How would we know it worked?

No metric identifiers for these are known to me; the analytics layer's own descriptions must be checked first
(`15-…` §4 rule 1). Measures to define:
- share of Netboxes whose custody left CUSTOMER_RECOVERY_PENDING to IDLE or RETURNED whose order reached
  PROCESSING within the release SLA, and the age distribution of the rest;
- count and age of orders still CREATED or ROUTER_PICKED_BUT_NO_UPI where custody already reads recovered;
- recorded payout failures by reason (newly visible), and retries that succeeded;
- orders CLOSED by a plan activation after custody read recovered (should fall to zero);
- Kapture "resolve as picked" volume (should fall), and refund contacts in chat.

### Options

| # | Option | Where it acts | Kind |
|---|---|---|---|
| O1 | **Custody is the one release door.** When Netbox custody for a connection leaves CUSTOMER_RECOVERY_PENDING to IDLE or RETURNED, the order for that connection is released. The legacy close as picked stops being a release door; a Wiom CX close becomes a request that needs custody evidence or goes to dispute | Step 3/8 fact → step 7 | Removes a step (the legacy release) and merges two doors into one |
| O2 | **Harden and route the existing door.** Route TAS's customer-addressed recovery event to the picked route, but change the order so the release fires only after Asset Custody OS accepts; add a customer-bound caller check and connection scope; keep the legacy door beside it with a prior-release check | Step 7 | The precedent the folder names (step 7 §5) |
| O3 | **Hand-over receipt and customer confirmation.** At hand-over the customer gets a message with the Netbox, date and CSP; the older flow's 4-digit code becomes a code the server issues to the customer and checks when the CSP or Technician records the hand-over (precedent: the install doorstep code, step 3 §5) | Step 3, a different place in the journey | Information flow and evidence |
| O4 | **No silent refund failure.** Show the order's stage, amount and reason; record refused and failed payouts; retry (precedent: CSP wallet withdrawal's one retry on another rail, step 7 §5); a named queue for what remains; the Closure OS write-off protocol before anything is given up; a plan after the Netbox is back does not close the order | Step 7 | Rules and information flow |
| O5 | **Backlog sweep.** A one-off and then periodic job that finds orders not released where custody reads recovered, and releases or queues them | Step 7 | Remediation |

### Recommendation

**O1 delivered through O2's route, with O3's receipt and O4's no-silent-failure rule; O5 once for the backlog.**
As changes to rules, states, information and who does what:

- **Rule (release):** the customer's refund is released when, and only when, custody accepts that the Netbox of that
  connection is back (Netbox custody: CUSTOMER_RECOVERY_PENDING → IDLE or → RETURNED, or a self-drop the customer has
  confirmed, below). The trigger travels the existing TAS-event-to-picked-route path, re-ordered so it fires on
  custody's acceptance, bound to the connection's customer, scoped to that connection's order, and checked against
  earlier payouts for the customer. The release no longer removes or archives the account; that becomes a separate
  closure decision.
- **Rule (legacy door):** a legacy close as picked stops releasing on its own. A Wiom CX close becomes a request
  that either finds custody accepted (release) or opens a custody dispute.
- **State and evidence:** the hand-over gets a two-party confirmation: the CSP or Technician records the Netbox
  (scan, or photos a Wiom Ops user approves) and the customer's server-issued code. A confirmed self-drop counts as
  a recovery for the refund even while the Netbox waits in CSP stock, so the customer does not wait on Wiom's
  collection (Customer OS P4, cooperation over completion).
- **Information:** the customer is sent a receipt at hand-over (Netbox, date, CSP, refund amount and what can still
  change it) and sees the order's stage and amount in the app; any failure says what happened and what to do.
- **Money:** a refused or failed payout is recorded as a failure with a reason and retried; what still fails goes
  to a named queue and, only after the Closure OS phases, to a recorded write-off. A plan bought after custody
  accepted the return does not close a released order (it is a new episode).
- **Who does what:** CX stops being the release mechanism and handles disputes and the failure queue.

**Q7, cost and shifted burden.** Build is medium to large: a re-ordered and hardened release path across TAS,
Asset Custody OS and the customer backend; a server-issued code in the CSP app, Technician App and customer app;
payout failure recording and retry; message workflows; a queue. Running cost falls (fewer Kapture closes, fewer
refund contacts). Money paid out rises, but it is the customer's own money. The CSP gains no new step: the older
flow already asks for a 4-digit code; the change makes it real (CSP principles §4, "Extra steps" not allowed, is
respected). The Wiom CX team takes on disputes and the failure queue, which today nobody holds (core §7.11).

**Q8, cases outside the normal path.**
- The CSP takes the Netbox and never records it: no receipt, custody stays CUSTOMER_RECOVERY_PENDING, and the loss
  sweep would charge the CSP Path B. The customer's claim opens a custody dispute; under Closure OS §10.2 sparse
  evidence favours the customer. Owner needed: a named team (today none, core §7.11).
- The wrong Netbox is named after a Wiom Hub swap (ISS-SERVICE-65 (Critical, service-task-to-resolution)): the scan
  of the real one never matches. Same dispute path; the implementation stage must decide how custody is corrected.
- Refund above the payout cap, or at or below ₹0: a split or alternate rail, or a recorded "nothing owed" with the
  breakdown (P7: a decision, recorded).
- No UPI ID: reminders, then the Closure OS phases (automated, ops, alternative such as a Wiom credit) before any
  recorded write-off.
- Recharge before the hand-over: a legitimate rescue that closes the order; the customer is told the refund is
  cancelled because service continues.
- Two connections on one account: the release touches only the returned connection's order.
- A CSP-exit start (no order today): an order must be opened for those customers too; this crosses into P3 and the
  exit workflow (no folder), unchecked.
- Abuse: a CSP cannot fake the customer's code; a customer cannot fake the CSP's scan. A payment success later
  turned failure (ISS-NBREC-65) goes to the retry path.

### Known and assumed (Q9)

- **Known (from the folder):** the release doors, the rollback, the closing rule and the missing customer messages
  are code facts at the date read.
- **Assumed, and could overturn it:** that most stuck customers' Netboxes are already recorded as back on the CSP
  platform (task COMPLETED, custody IDLE or RETURNED) while their orders sit unreleased. If instead most stuck
  cases have custody still CUSTOMER_RECOVERY_PENDING (hand-over never recorded), or orders in FAILED,
  ROUTER_PICKED_BUT_NO_UPI or CLOSED, then moving the trigger helps few people and the receipt, dispute and payout
  parts carry the weight. A second assumption: the registry does not already route TAS's event; if it does, refunds
  are already released on unchecked completions and the urgent work is hardening, not wiring.
- **Data queries to test it** (tables named by role; their names are for the implementation stage):
  1. For every Netbox whose custody left CUSTOMER_RECOVERY_PENDING in the last 90 days, join its last connection to
     the customer's order: count by custody end state (IDLE, RETURNED, RETRIEVAL_PENDING via self-drop) × order
     status today, and days from the custody move to PROCESSING.
  2. Orders CREATED or ROUTER_PICKED_BUT_NO_UPI older than 14 days: custody state of the connection's Netbox,
     Pickup task state, legacy record state and resolution.
  3. Payment-service payout requests per order versus order status: requests refused (amount above the cap or at or
     below zero) whose order still reads CREATED.
  4. Orders CLOSED by a plan activation after custody read IDLE or RETURNED for that connection.
  5. The routing registry's route list for TAS's customer-addressed recovery event (configuration, not data).
  6. Kapture resolve-as-picked closes per week, and the lag from custody recovery to that close.

**Questions for a person:** Should a plan bought after the Netbox is back ever cancel the refund? Which team owns
custody disputes and the refund failure queue? Is the legacy task service still live? Should a confirmed self-drop
release the refund before the warehouse return?

**For the implementation stage to confirm in code:** the order of TAS's completion and custody's acceptance; how the
customer and order are found from a connection; the payout rails and the cap; whether archived accounts can receive
messages and add a UPI ID.

### FACTS RELIED ON

1. One start writes four records and nothing compares them. Core §7.1; step 1 §5 ("Two chains start here").
2. The refund has two release doors: legacy close as picked, and the picked route; routing of TAS's event there is UNKNOWN, no subscription in code. Core §7.10, §9; step 7 §1; 02-lifecycles, Customer security deposit order CREATED → PROCESSING.
3. TAS emits the customer-addressed recovery event on every move to Pickup task: COMPLETED, before custody acts. 02-lifecycles, Pickup task → COMPLETED row; step 3 §3 "Order of records".
4. Accept a self-drop: custody → RETRIEVAL_PENDING, no payout, task stays open, nothing emitted until a warehouse return; nothing checks the CSP holds it. 01-actions, CSP owner: accept a self-drop; step 3 §2; step 7 §5.
5. A refused payout request (above the cap, at or below ₹0) or an outage rolls back; order stays CREATED, nothing recorded; the account is still removed and archived. 02-lifecycles, CREATED → PROCESSING row; step 7 §2 business branches.
6. A failed payout result → FAILED, no retry, no message. 02-lifecycles PROCESSING → FAILED; step 7 §3 Result.
7. Any plan activation, including a bulk outage-compensation plan, closes the order whatever its status. 02-lifecycles → CLOSED row; 01-actions, Customer: recharge.
8. Release side effects are account-wide (REMOVED, archival, autopay, Netbox freed). 02-lifecycles, Legacy pickup record OPEN → CLOSED picked; Customer status.
9. The customer is never told whether a CSP is coming or why a refund stalled; the app shows no amount or date; with the Netbox detached and no order it says complete. Core §7.11; 01-actions, Customer: check the refund.
10. Scan proof is a blank one-pixel image; the older flow's 4-digit code is unchecked. Step 3 §3 Proof; 01-actions, CSP owner: scan the Netbox, work a pickup in the older pickup flow.
11. A CSP-exit start or a lapse with no deposit and not migrated opens no order. Step 1 §1; step 7 §1.
12. The Wiom CX team's Kapture resolve as picked releases; resolve as retained releases nothing; Kapture shows only the legacy record. 01-actions, Wiom CX team.
13. Wiom Hub shows ROUTER_PICKED_BUT_NO_UPI as "Not started"; "CSP collected Net-box" comes from the legacy chain. 01-actions, Wiom Hub user with customer permissions.
14. Payouts are keyed per order; a re-release pays nothing; a new order pays again. Step 7 §3.
15. Precedents: the customer profile service's by-customer route returns the full breakdown; wallet withdrawal retries once; a CSP-platform trigger should harden the existing TAS-event route. Step 7 §5.
16. Install tasks bind the acting Technician to a server-checked doorstep code; pickups have none. Step 3 §5 Precedents.
17. Nothing gives the Wiom Ops team a queue. Core §7.11.

### Files read for P1

`USING-WORKFLOW-CONTEXT.md`; `netbox-recovery/00-core.md` (all); `01-actions.md` (Customer, CSP owner, Wiom Ops
user, Wiom CX team, Wiom Hub user with customer permissions, Wiom Finance team, Collector and warehouse);
`02-lifecycles.md` (all sections); steps `07-customer-refund.md`, `08-after-recovery.md`, `03-field-recovery.md`
(the router's three) and `01-pickup-raised.md` (upstream of step 7, for which starts open an order);
`NETBOX-RECOVERY-TERMINOLOGY.md` (deposit wording only); `00-global-context/00-Wiom-Company-Context.md`,
`02-Wiom-Strategic-Tradeoffs.md`, `Wiom-System-Terminology.md` §2; `01-solution-context/10-Wiom-Systems-Thinking.md`
(§1–3, information flows, rules, §5–7), `11-Wiom-Customer-OS-Principles-WIP.md`, `15-Wiom-Evidence-Principles-WIP.md`;
`02-os-context/02-customer-os/wiom-cust-closure-os-v3.0-locked-20260622.md` (§1–§6.2, §10–§15);
`03-interdependence-context/README.md` (status only).

---

## P2. Wiom Ops team: the same Netbox reads differently in different places

### Checking the reporter's claims first

| Claim | What the folder says |
|---|---|
| "what we see doesn't agree with what we're told when we check the same device somewhere else" | Correct, and by design of the current build: one start writes four records that nothing compares (core §7.1); an inventory ledger keeps its own Netbox status beside custody, and the legacy chain keeps a third view (core §9). Wiom Hub alone shows four of them on four screens: Netbox Pickup Tickets (TAS), the older Pickup Tickets screen (legacy photo check), Asset Ledger (custody) and the customer detail's "CSP collected Net-box" (legacy chain) (01-actions, Wiom Ops user; Wiom Hub user with customer permissions). |
| "one account says a CSP still holds it; another says it's back with Wiom, or gone missing" | Each pairing has a named mechanism in the folder (the disagreement classes below). One pairing is not a contradiction at all: a third-party warehouse return makes custody read RETURNED while the custody episode closes as lost and the inventory system logs a loss against the CSP, so "back with Wiom" and "gone missing" are both recorded for the same Netbox (step 8 §3). |
| "writing off a Netbox a CSP still has" | Wiom Ops has no write-off action; write-off comes only from the write-off sweep or CSP exit (02-lifecycles, RETRIEVAL_PENDING → WRITTEN_OFF). What Ops can do is **mark lost** (a Path A charge on the holder, "This cannot be undone"), which reads custody state only and leaves an open pickup open (01-actions, Wiom Ops user: mark lost). |
| "chasing a CSP for one already settled" | Real, and worse than feared: the Blocked pickup correction reopens a LOST or WRITTEN_OFF Netbox into a new pickup for the same CSP without reversing the first charge (ISS-NBREC-11 (Critical)), so the CSP can pay twice (01-actions, Wiom Ops user: Blocked pickup correction; step 6 §6). |

### The disagreement classes (what each account shows, and which is true)

| # | What Ops sees in one place | What another place says | Mechanism (folder source) | What is physically true |
|---|---|---|---|---|
| D1 | Custody: CUSTOMER_RECOVERY_PENDING, RETRIEVAL_PENDING or LOST (CSP holds or lost) | Inventory system: received at the warehouse | A failed inventory → bridge → Asset Custody OS hand-off is logged and dropped (ISS-NBREC-79); a re-dispatched Netbox's second return of the same type is dropped (ISS-NBREC-245) (step 8 §6) | Back with Wiom. The loss or hand-back sweep can still charge the CSP |
| D2 | Custody: RETURNED | Inventory: a loss logged against the CSP; the episode closed as lost | Third-party return (step 8 §3, "Disposition and flags") | Back with Wiom, not returned by the CSP; whether the CSP owes anything is unset policy (step 6 §7) |
| D3 | Pickup list: open, CSP still to collect | Custody: RETRIEVAL_PENDING (self-drop accepted) or LOST (CSP or Ops mark lost) | TAS ignores these custody moves (02-lifecycles, Pickup task → FAILED row "ignores … every other custody move except RETURNED"; ISS-NBREC-09) | The CSP says it has it (unchecked, ISS-NBREC-21) or declared it lost; the pickup is stale |
| D4 | Custody: WRITTEN_OFF | Connection: ACTIVE; the customer still uses it | Exit retrieval at CSP exit: S5 sends DEPLOYED Netboxes to hand-back and then write-off (ISS-NBREC-188 (Critical); step 8 §3 Exit) | At the customer's home |
| D5 | Custody: Netbox X DEPLOYED on the connection; the pickup names X | Inventory system and Netbox remote service: Y is at the home, X back in CSP stock | Wiom Hub's change-device action goes through the inventory system and never reaches custody (ISS-SERVICE-65 (Critical, service-task-to-resolution); service-task-to-resolution 02-lifecycles, Netbox swap) | Y at the home, X with the CSP |
| D6 | Pickup list: CSP A | Asset Ledger: holder CSP B | The task goes to the connection's CSP, charges go to the recorded holder, nothing compares them (ISS-NBREC-254; step 1 §3 "Which CSP") | Unknown without a scan; most likely migration-era record split (`inferred`) |
| D7 | Customer detail: "CSP collected Net-box: yes"; older Pickup Tickets: approved | Custody: CUSTOMER_RECOVERY_PENDING; TAS pickup open | The legacy chain never follows TAS or custody (02-lifecycles, Legacy photo check "Stays in step by: nothing"; ISS-NBREC-259) | Unknown; the legacy chain's live state is UNKNOWN (core §9) |
| D8 | CSP app: "Closing down — their net-box needs to be picked up" | Custody: IDLE after a custody scan of a lost Netbox, or LOST | Connection: PENDING_DEACTIVATION outlasts a scan, a loss or a found Netbox (01-actions, CSP owner: open the Connections list) | With the CSP, or lost; not at the home |
| D9 | Pickup: open again | CSP due: SETTLED for the same Netbox | Blocked pickup correction with no reversal (ISS-NBREC-11) | Whatever it was; the CSP is charged and asked again |

### Q1. Where does this problem live?

- **Steps:** step 8 (Netbox back to Wiom: warehouse return, hand-back, write-off) and step 6 (CSP payout and
  charges), the router's pair for "the warehouse has the Netbox, but records show it out; a Netbox's history"
  (core §5); upstream, step 3 (where most custody moves are made on the caller's word).
- **Actors and actions:** the Wiom Ops user's "Wiom Hub: browse the Asset Ledger", "browse pickups", "mark lost",
  "Blocked pickup correction"; the Collector and warehouse's "Inventory system: log a return by CSP / by third
  party" (01-actions, those sections).
- **Records:** Netbox custody and its recorded holder (Asset Custody OS); Pickup task (TAS); the inventory system's
  own Netbox status and swap audit (not a lifecycle in the folder; core §9); Legacy pickup record and Legacy photo
  check; CSP due (Payment Settlement OS); Connection (Connection Lifecycle OS).

### Q2. Why does it happen?

1. **Many writers, no reconciliation.** Custody, TAS, the inventory system and the legacy chain each move on their
   own events (core §7.1, §9). TAS follows only recovery confirmations, rescues and the not-recovered loss
   (02-lifecycles, Pickup task); the legacy chain follows nothing (Legacy photo check, "Stays in step by").
2. **The warehouse return accepts everything and tells no one.** It is accepted from every state, flags
   anomalies and never rejects; no readable service reads the flags; only the returner type reaches custody, chosen
   per batch by warehouse staff; an unknown type counts as the CSP (step 8 §3; 02-lifecycles → RETURNED row).
3. **Hand-offs drop.** A failed inventory-to-custody message is logged and dropped (ISS-NBREC-79).
4. **Two Netbox-moving paths bypass custody:** Wiom Hub's swap (ISS-SERVICE-65) and, at exit, a fan-out that writes
   off Netboxes still at homes (ISS-NBREC-188).
5. **Timers and Hub actions read custody alone.** The hand-back sweep reads state and start date alone, so a slow
   collection counts against the CSP (step 8 §3); mark lost and the Blocked pickup correction check only custody
   state (01-actions, Wiom Ops user).
6. **Ops cannot see the other accounts together.** The Asset Ledger shows no anomaly flags, collection visits or
   dropped returns; Netbox Pickup Tickets shows no deadline, named member, customer or report-unable reason; no
   queue or alert exists (01-actions, Wiom Ops user: browse the Asset Ledger, browse pickups; core §7.11).
7. **Completion and found-again rest on the caller's word** (core §7.5; ISS-NBREC-18, -19, -20, -60, -87), so custody
   itself can be wrong in the CSP's favour or against it.

### Q4. What else moves if I change it?

- **CSP money (step 6):** which source wins decides Path A and Path B dues, their reversal (two routes, one of which
  takes the newest due for the Netbox, any CSP or kind: ISS-NBREC-16), and the recovery payout (a warehouse return
  of a Netbox still CUSTOMER_RECOVERY_PENDING pays the holder: step 8 §3 Money).
- **Ordering room:** a move to RETURNED, LOST or WRITTEN_OFF lowers the Outstanding Netbox Count and so changes the
  CSP's Netbox credit (02-lifecycles, Measures and clocks); the inventory system's eligible stock limit also rises on
  a by-CSP return (step 8 §3).
- **Carry fee** opens or closes with stock moves (02-lifecycles, Carry fee "Stays in step by").
- **The connection:** a warehouse return ends it, and each open service task becomes an unresolvable long-open
  breach against the CSP (ISS-SERVICE-66 (Critical, service-task-to-resolution); core §8).
- **The customer's refund:** a warehouse return completes an open pickup task, whose event may release the refund
  if routed (UNKNOWN) (step 8 §5).
- **Other workflows (core §8):** service-task-to-resolution (the swap and the service tasks a deactivation ends);
  `netbox-warehouse-return`, `device-loss-liability`, `exit-settlement`, `csp-exit-journey` (no folders). Unchecked
  beyond §8.

### Q10. Is this the right place to intervene?

Partly. The disagreements are manufactured upstream by writers that never tell each other (step 3's caller-word
completions, step 8's warehouse hand-off, the Wiom Hub swap, the exit fan-out); Ops sits at the end of every chain.
A better viewer alone cannot make the records agree. But the harm the reporter fears lands at Ops's decision
point (mark lost, Blocked pickup correction) and at the sweeps, so a rule there protects money at once while the
writers are fixed. The fitting levers are **information flows** (Ops cannot see the warehouse receipt, the task,
the flags and the custody record together) and **rules** (actions and timers act on custody state alone)
(`10-Wiom-Systems-Thinking.md` §2, §4). Ops "checking the device somewhere else" is repeated manual effort marking
the missing loop (`10`, "The one that governs the rest"). A step can be removed: the inventory system's own Netbox
status and the legacy chain's "collected" flag are second accounts of a fact custody owns; merging them into
custody removes most classes at the root.

### Q3. What can change, and what can't?

- **Hard limits:** none strained; the Netbox is Wiom's asset and the CSP its custodian
  (`00-Wiom-Company-Context.md` §1, §7). The financial truth "no Netbox left deployed without earning" (§4) argues
  for knowing where each one is.
- **Settled positions:** automation over headcount (`02-…` §9): the design must settle most cases by rule, not by
  an Ops judgement per Netbox; neutral rules over negotiated ones (§7): the same precedence for every CSP.
- **CSP principles** (`12-…` binding §11; reasoning §5): *risk follows control* (P4): a CSP must not pay for a Netbox
  the warehouse already has, or for Wiom's dropped message; *they see their own work* (P8); "if a case seems to need
  someone's judgement to come out right, the rule is wrong" (governing line): Ops choosing per Netbox which screen
  to believe is that signal. Gate test 4 (standing): a CSP chased for a Netbox it returned, or charged twice, fails it.
- **The OS that owns it:** Asset Custody OS owns Netbox, device custody, warehouse return and custody loss (System
  Terminology §2.1) (`02-os-context/01-csp-os/Asset_Custody_OS_v2.md`). Rules to keep: INV-ACO-01 single source of
  custody truth, no other OS may override or cache it; INV-ACO-02 forward-only, errors corrected by forward entries;
  INV-ACO-07 classification from field inspection only; INV-ACO-08 RETRIEVAL_PENDING → LOST only after the window,
  no manual override; INV-ACO-16 write-off fires at its window and nothing manual can delay or prevent it;
  INV-ACO-19 a swap is atomic; INV-ACO-REC-08 a pickup task does not auto-close. A pending (unapproved) amendment
  adds a Custody Reconciliation Service in which a correction is proposed and Asset Custody OS alone writes it,
  forward-only, gated on a custody-data audit (§4.4), which is the shape a design here should take.
- **Divergences to flag:** the inventory system's own status and the legacy "collected" flag are caches the OS
  forbids (INV-ACO-01); the Hub swap breaks INV-ACO-19's atomic swap; the exit fan-out writes off Netboxes still
  deployed; the OS's own pending amendment cites custody diverging from physical reality with no correction path.
- **Constraint this sets on the design:** because INV-ACO-08 and INV-ACO-16 forbid holding the sweeps by hand, a
  design must correct custody **before** a sweep reaches the Netbox (or reverse forward after it), not pause the
  timers.

### Q5. What's already broken or unknown nearby?

- **Hazards** (step 8 §6, step 6 §6, step 3 §6): ISS-NBREC-79 (must not treat custody as warehouse truth, or
  charge on timeout without checking warehouse returns); ISS-NBREC-245 (must not use warehouse returns as a trigger
  without a unique message id); ISS-NBREC-13 (third-party return pays the holder; gate on return type); ISS-NBREC-188
  (must not rely on custody for an exited CSP's Netboxes); ISS-NBREC-11 (Critical: any path out of LOST must request
  its reversal); ISS-NBREC-16 (refund lookups must filter CSP and kind); ISS-NBREC-60, -61, -20 (caller-named CSP is
  not proof of custody); ISS-NBREC-191 (a past holder can start or cancel a return); ISS-NBREC-55 (carry fee on a
  non-holder); ISS-NBREC-254 (task CSP is not the charged CSP); ISS-SERVICE-65 (Critical).
- **Unknowns:** who collects a Netbox and which returner type the warehouse logs for a Wiom agent (step 8 §7); the
  legacy task service's live state (core §9); policy on whether a third-party return clears a charge (step 6 §7).
- **How the recommendation avoids them:** it never reads a payout or a caller-named CSP as proof; it treats the
  warehouse receipt, not custody, as the answer to "is it at the warehouse"; it routes every correction through
  Asset Custody OS forward-only with a reversal request on every path out of LOST; it matches warehouse receipts by
  Netbox and custody episode, not by message type.

### Q6. How would we know it worked?

Measures to define (no metric identifiers known; check the analytics layer):
- count of Netboxes per disagreement class D1–D9, weekly, and its slope;
- loss dues (Path A, Path B) created after the Netbox's warehouse receipt date (should fall to zero);
- dues reversed by reconciliation, and dues parked in MANUAL_REVIEW_REQUIRED;
- open pickup tasks whose custody is not CUSTOMER_RECOVERY_PENDING (should fall to zero);
- Ops mark-lost and Blocked pickup corrections later reversed;
- CSP disputes about charges for returned Netboxes (a listening-channel signal).

### Options

| # | Option | Where it acts | Kind |
|---|---|---|---|
| O1 | **Reconcile before acting.** A per-Netbox comparison across custody, the pickup task, the inventory ledger (receipt, returner type, swap audit), the legacy record, CSP dues and exit stage, sorted into D1–D9 with a fixed rule for which source answers which question. Clear classes are corrected automatically as forward entries Asset Custody OS writes; the rest go to a queue. Ops's money-moving actions refuse a Netbox with an open disagreement | Step 8/6 decision point (Wiom Ops, sweeps) | Information flow and rules at a different place |
| O2 | **Fix each writer.** Durable warehouse-to-custody hand-off with a unique id per message; TAS closes the pickup on every custody exit from CUSTOMER_RECOVERY_PENDING (self-drop accepted, mark lost) with a reason; Wiom Hub's swap goes through Asset Custody OS; exit retrieval leaves deployed Netboxes on live connections alone; the Blocked pickup correction requests a reversal | Steps 3, 8 and the swap and exit hand-offs, upstream | Removes the causes, one class at a time |
| O3 | **One account.** The inventory system stops keeping its own Netbox status and becomes a writer into custody; the Hub customer detail reads "collected" from custody, not the legacy chain | Merges two records into one | Removes a step |
| O4 | **Physical check first.** Before mark lost, a Blocked pickup correction or chasing, Ops requires a warehouse scan or a CSP custody scan | Ops procedure | Manual |

### Recommendation

**O1 now, with O2's fixes ordered by how many Netboxes each class holds, and O3 as the end state.** O4 is rejected
as the main answer: it adds per-Netbox manual work (strategic tradeoff §9) and leaves the sweeps unguarded.

- **Rule (which source answers which question):**
  - *Is it at Wiom's warehouse?* The inventory system's receipt wins over any custody state saying it is out (D1).
    Custody is corrected forward to RETURNED from the receipt, and any loss due created after the receipt date gets
    a reversal request.
  - *Is the pickup still needed?* Custody's state wins over the task: a task open while custody reads
    RETRIEVAL_PENDING, LOST or RETURNED is closed with that reason (D3). This is a close on a custody event, not
    the timed auto-close INV-ACO-REC-08 forbids; a person should confirm that reading.
  - *Which Netbox is at the home?* A Hub swap in the inventory system's audit, later than custody's link, wins
    (D5); custody is corrected forward as a swap, and any pickup naming the removed Netbox is re-pointed.
  - *Is a Netbox written off at exit really gone?* Not while its connection is live (D4): held for the exit work in
    P3, never charged.
  - *Did the CSP collect it?* The legacy "collected" flag or an older-screen approval alone never settles it (D7);
    only custody or a warehouse receipt does.
  - *Who owes for a third-party return?* Held, uncharged, until a person sets the policy (D2; step 6 §7).
  - *Holder or task CSP?* Held for a scan; no charge to either until one exists (D6).
- **Rule (actions):** Wiom Hub's mark lost and Blocked pickup correction refuse a Netbox with an open disagreement
  and show why; the Blocked pickup correction always requests a reversal of the earlier due (D9).
- **Timing:** reconciliation runs before the loss, hand-back and write-off sweeps, so a corrected Netbox is no longer
  in the swept state; the sweeps themselves are not paused (INV-ACO-08, -16).
- **Information:** the Asset Ledger shows, per Netbox, each account side by side, the class, the verdict and its
  source. The CSP sees any reversal with its reason (CSP principle P8).
- **Who does what:** Asset Custody OS writes every correction; the reconciliation only proposes (the pending
  amendment's shape). Ops works only the held classes. The Wiom Finance team gets reversals that land in
  MANUAL_REVIEW_REQUIRED as a list, which today it never sees (01-actions, Wiom Finance team).

**Q7, cost and shifted burden.** Build: a join across five systems, the class rules, a correction route into Asset
Custody OS with audit fields, a Hub view, a queue. Medium. Running: a daily job; Ops time moves from ad hoc
cross-checking to a smaller queue of held classes; Finance gains a list. CSPs gain reversals and lose no steps.
O2's fixes then shrink the queue; until they land, classes D1, D3 and D9 keep arriving at the rate their writers
produce them.

**Q8, cases outside the normal path.**
- The inventory record itself is wrong (wrong Netbox logged, wrong returner type for a batch): automatic correction
  from the receipt would be wrong; sampled physical checks on corrected Netboxes catch it, and the custody record
  carries the correction's source so it can be reversed forward.
- A race: a CSP scan or a warehouse message lands while a correction is proposed; Asset Custody OS must refuse a
  correction whose starting state has moved (its stale-quote rule for mark lost is a precedent: 01-actions, Wiom Ops
  user: mark lost).
- A CSP claims a self-drop it never received (ISS-NBREC-21): custody says the CSP has it; only a scan or the
  customer's confirmation (P1's design) settles it. Held, not charged to the customer's CSP blindly.
- The Netbox was re-dispatched after its return: receipts must be matched by custody episode (ISS-NBREC-245).
- The CSP has exited and its Security Deposit is released: a reversal has no destination (ISS-NBREC-52; P3).
- DAMAGED Netboxes and RECOVERY_HOLD have no readable callers today (02-lifecycles); left to the implementation stage.
- Who handles the held classes: the Wiom Ops team, through the queue; the policy questions (D2) go to a person.

### Known and assumed (Q9)

- **Known:** each class's mechanism is a code fact in the folder at the date read.
- **Assumed, and could overturn it:** that most disagreements in Ops's batch fall into the mechanical classes a rule
  settles (D1, D3, D5, D9). If most are D6- or D7-type cases where no system knows where the Netbox is, reconciliation
  settles little and the weight falls on physical verification and a custody dispute path. A second assumption: that
  the inventory system's receipt is reliable enough to win; returner type is chosen per batch by warehouse staff
  (step 8 §4), so receipts may be better than types.
- **Data queries** (for the batch first, then the estate):
  1. Netboxes with an inventory warehouse receipt whose custody is not RETURNED, or became RETURNED after the
     receipt: custody state, holder, days between, and any CSP due created after the receipt date (D1).
  2. Open pickup tasks (PENDING_PICKUP, IN_PROGRESS, VERIFICATION_PENDING) whose custody is not
     CUSTOMER_RECOVERY_PENDING, by custody state (D3).
  3. Custody RETURNED with returner type third party: count, the inventory loss log against the CSP, and dues (D2).
  4. Custody WRITTEN_OFF by exit completion whose connection is ACTIVE or PAUSED (D4).
  5. Inventory swap-audit rows for Hub swaps where custody's DEPLOYED Netbox on that connection is the old one (D5).
  6. Pickup tasks whose CSP differs from custody's recorded holder (D6).
  7. Legacy records with "CSP collected" yes against custody CUSTOMER_RECOVERY_PENDING (D7).
  8. Blocked pickup corrections whose earlier due for the same Netbox is still PENDING or SETTLED (D9).

**Questions for a person:** Does a third-party return clear the CSP's charge? Is closing a stale pickup on a custody
event allowed under INV-ACO-REC-08? Who owns the held-class queue? Should the pending Custody Reconciliation Service
be the home for this, and is its custody-data audit done?

**For the implementation stage to confirm in code:** whether the inventory system exposes receipts per Netbox and
episode; whether Asset Custody OS has a route for forward corrections with audit fields; the order of the sweeps
and a daily reconciliation run; whether TAS can close a task on a custody event without a new subscription.

### FACTS RELIED ON

1. One start writes four records and nothing compares them; an inventory ledger keeps its own Netbox status; the legacy chain's live state is UNKNOWN. Core §7.1, §9.
2. Wiom Hub's four views and what each reads (Netbox Pickup Tickets, older Pickup Tickets, Asset Ledger, customer detail from the legacy chain). 01-actions, Wiom Ops user; Wiom Hub user with customer permissions.
3. The warehouse return is accepted from every state, flags anomalies, never rejects; flags unread; only returner type reaches custody; unknown counts as CSP. 02-lifecycles, → RETURNED row; step 8 §3.
4. A third-party return closes the episode as lost and logs a loss against the CSP. Step 8 §3; 01-actions, Collector and warehouse.
5. Failed inventory-to-custody hand-offs are dropped (ISS-NBREC-79); a second return of the same type is dropped (ISS-NBREC-245). Step 8 §6.
6. TAS ignores custody moves other than recovery confirmations, rescues, not-recovered loss and RETURNED; mark lost leaves an open task open. 02-lifecycles, Pickup task → FAILED row; Netbox custody → LOST (mark lost) rows.
7. Accept a self-drop leaves the task open and checks nothing about holding (ISS-NBREC-09, -21). 01-actions, CSP owner: accept a self-drop; step 3 §6.
8. Exit S5 fans out to deployed Netboxes then writes them off (ISS-NBREC-188). Step 8 §3; 02-lifecycles, DEPLOYED → RETRIEVAL_PENDING (exit).
9. Wiom Hub's change-device swap never reaches custody (ISS-SERVICE-65). 01-actions, Wiom Hub user: change the customer's Netbox; service-task-to-resolution 00-core §7.8, 02-lifecycles Netbox swap.
10. Task CSP and recorded holder can differ; charges go to the holder. Step 1 §3; ISS-NBREC-254.
11. The legacy photo check never follows TAS or custody; a Hub approval there moves no task or custody. 02-lifecycles, Legacy photo check; 01-actions, Wiom Ops user: approve on Pickup Tickets.
12. Connection: PENDING_DEACTIVATION outlasts scans, losses and found Netboxes; the Connections list claims a pickup is needed regardless. 01-actions, CSP owner: open the Connections list; 02-lifecycles, LOST → IDLE row.
13. Blocked pickup correction reopens LOST or WRITTEN_OFF with no reversal (ISS-NBREC-11). 01-actions, Wiom Ops user; step 6 §6.
14. Mark lost: Path A, "cannot be undone", reads state and a fresh quote only. 01-actions, Wiom Ops user: mark lost.
15. The hand-back sweep reads state and start date alone. Step 8 §3.
16. The Asset Ledger shows no anomaly flags or dropped returns; no queue or alert exists for Ops. 01-actions, Wiom Ops user: browse the Asset Ledger; core §7.11.
17. Warehouse return of a CUSTOMER_RECOVERY_PENDING Netbox pays the holder; warehouse return ends the connection and makes service tasks unresolvable. Step 8 §3; core §8 (restore-flow row).
18. Reversal routes: scan route takes the newest due for the Netbox, any CSP or kind (ISS-NBREC-16); MANUAL_REVIEW_REQUIRED has no tool. 02-lifecycles, CSP due; 01-actions, Wiom Finance team.
19. Outstanding Netbox Count and Netbox credit move with LOST, RETURNED, WRITTEN_OFF. 02-lifecycles, Measures and clocks.
20. Whether a third-party return should clear a charge is unset policy. Step 6 §7.

### Files read for P2

As for P1, plus: `steps/06-csp-money.md` (router pair with step 8); `03-field-recovery.md` as the step upstream of
step 8; from the frozen sibling copy, `service-task-to-resolution/00-core.md` (§1, §7–§9) and `02-lifecycles.md`
(Netbox swap, Swap check result, Netbox custody) for the Wiom Hub swap hand-off;
`01-solution-context/12-Wiom-CSP-OS-Principles-WIP.md`; `02-os-context/01-csp-os/Asset_Custody_OS_v2.md` (§1–§4.2,
§4.4, §7–§8).

---

## P3. CSP owner: leaving Wiom, with lapse pickups not yet collected

### Checking the reporter's claims first

| Claim | What the folder says |
|---|---|
| "I've told Wiom I'm leaving" | A voluntary exit. On the main path it sends no CSP-wide deactivation (Exit OS arms the reallocation timeout only when an environment sets it; empty `code default`), so the CSP's other customers keep service until CSP exit: S5 (step 1 §2 business branches; 02-lifecycles, Connection CSP-wide deactivation row). |
| "a few connections only lapsed recently and those Netboxes haven't been picked up" | These are day-15 lapse pickups: Connection: PENDING_DEACTIVATION stored as customer request, Netbox custody: CUSTOMER_RECOVERY_PENDING, a pickup task for this CSP (step 1 §2, §3). |
| "does every box have to come back before Wiom will let me go?" | No, in code and in the OS. The exit moves S4 → S5 on a timer or a Wiom Ops stage move, whatever the Netboxes say; at S5 exit retrieval **skips** Netboxes in CUSTOMER_RECOVERY_PENDING, LOST and WRITTEN_OFF (02-lifecycles, CSP exit S4 → S5; step 8 §3 Exit). Exit OS forbids partner obstruction from blocking progression (INV-EXO-06). |
| "what happens to my Security Deposit and what I still owe" | At S4 the wallet balance is paid out and collection runs stop for this CSP; at S5 the Security Deposit balance is released **without netting open dues** and the wallet is closed (step 6 §3 Exit; ISS-NBREC-52). A lapse pickup not done by its loss deadline still turns LOST and is priced as a ₹200 Path B charge with no exit check, and collection then finds nothing to take (step 6 §3 Exit). So the money is not held back for the Netboxes, but the dues are never settled either way. |
| "stuck in between — not able to work, not let go" | Real, for a different reason than the CSP thinks. S5 → S6 needs the Exit Netbox gate to pass, and nothing ever sends the custody confirmation it waits for; only a forced closure ends an exit, and Exit OS arms it only when an environment sets the absolute cap (empty `code default`). With no cap the exit stays at S5 indefinitely (02-lifecycles, CSP exit S5 → S6; Exit Netbox gate). |
| "money sitting somewhere I can't see or chase" | Partly true. The CSP gets one exit-stage push at S5; at exit its Netboxes read as plain returns while the write-off follows on the same event (01-actions, CSP owner: check the wallet and dues). How exit money reaches a bank account is UNKNOWN (step 6 §7). |

### Q1. Where does this problem live?

- **Steps:** step 8 (exit retrieval and write-off at CSP exit: S5), step 1 (the lapse start that created these
  pickups, and the exit door), step 6 (wallet payout at S4, Security Deposit release at S5, Path B pricing after)
  (core §5 router row "A CSP exits").
- **Actor and actions:** the CSP owner's "CSP app: open the pickup", "open the Netbox tab", "check the wallet and
  dues" (01-actions, CSP owner).
- **Records:** CSP exit (S0–S6) and Exit Netbox gate (Exit OS); Netbox custody (CUSTOMER_RECOVERY_PENDING, skipped
  at exit); Pickup task (TAS); CSP due (Payment Settlement OS); the wallet and Security Deposit (Payment Settlement
  OS) (02-lifecycles, those sections).

### Q2. Why does it happen?

1. **Exit and pickups do not know about each other.** Exit retrieval acts only on Netboxes with a legal move to
   RETRIEVAL_PENDING and skips CUSTOMER_RECOVERY_PENDING (02-lifecycles, DEPLOYED → RETRIEVAL_PENDING exit row;
   step 8 §3). The lapse pickups stay assigned to the exiting CSP; no code reassigns a connection or a Netbox in
   recovery to another CSP (core §8, CSP reassignment row), and the Blocked pickup correction needs the same CSP
   (02-lifecycles, LOST, WRITTEN_OFF → CUSTOMER_RECOVERY_PENDING). No Wiom team takes over (core §7.7).
2. **Money closes before custody does.** Wallet paid out at S4; Security Deposit released at S5 without netting;
   collection skips the CSP after S4; Path B priced later with no exit check (step 6 §3 Exit; ISS-NBREC-52).
3. **The exit cannot finish by its own gate.** The Exit Netbox gate needs a custody confirmation of the exit-release
   type that Asset Custody OS never sends; it reads PENDING even after every Netbox is written off
   (02-lifecycles, Exit Netbox gate). With no absolute cap set, S5 has no end; a bare-number cap is read as
   milliseconds (02-lifecycles, CSP exit S5 → S6).
4. **The exit's own write-off is indiscriminate.** At S5 every deployed Netbox goes to hand-back and is written off
   on *exit completed*, while those customers keep service (ISS-NBREC-188 (Critical); step 8 §3).
5. **Information.** The CSP is told one stage push; nothing lists its Netboxes by what will happen to each, or the
   net money; the recovery payout skips the exited-CSP check (step 6 §3, "No exit check on payouts"), so a pickup it
   finishes after S5 pays into a closed wallet (where it lands: UNKNOWN).
6. **Lapse pickups stay rescuable.** They are stored as customer requests (core §7.2), so a customer who recharges is
   rescued back onto the exiting CSP's connection (02-lifecycles, Connection PENDING_DEACTIVATION → ACTIVE).

### Q4. What else moves if I change it?

- **The lapsed customers.** Each has a customer security deposit order and a legacy record (step 1 §1); their refund
  waits on the release doors in P1. Whoever collects their Netbox after the CSP leaves decides whether it releases.
- **A third party's return pays the exiting CSP** while its custody still names it holder (ISS-NBREC-13; step 8 §3
  Money), with no exit check.
- **The CSP's other connections:** written off at S5 while live (ISS-NBREC-188); their later lapses find no
  DEPLOYED Netbox and start no pickup (step 1 §2, "No linked DEPLOYED Netbox").
- **Other workflows (core §8, and the sibling folders' §8):** a rescue that lands on the exiting CSP's connection
  opens ISP renewal work for it, and exiting CSPs still get ISP renewal tasks (recharge-to-isp-renewal 00-core §8,
  exit row); Support Resolution OS still assigns service tasks to an exiting CSP (service-task-to-resolution 00-core
  §8, exit row); `exit-settlement`, `csp-exit-journey`, `reconciliation-settlement` (no folders). Unchecked beyond §8.
- **Measures:** the Outstanding Netbox Count and Netbox credit of the exiting CSP, and whichever CSP or Wiom team
  takes the Netboxes over (02-lifecycles, Measures and clocks).

### Q10. Is this the right place to intervene?

The CSP's fear lands on the exit, but the problem sits at the hand-off between Exit OS and custody: nothing decides
who is responsible for a Netbox still at a home once its CSP can no longer act. Improving the exit screens alone
would describe a gap. The right place is **S4, the exit's point of no return** (Exit OS §4.5), where responsibility
for each Netbox should move according to where it physically is, with the money settled at S5 against that
decision. The levers are **rules** (who carries a Netbox at a home after S4; whether S5 nets dues) and
**information flows** (the CSP sees one push) (`10-Wiom-Systems-Thinking.md` §2, §4). A step can be removed: a Path B
charge on a CSP past S4 is uncollectable and outside its control, so it should not be raised at all. The reporter's
implied fix, making the exit wait for every Netbox, is the wrong place: it would hold the CSP in place for something
it no longer controls.

### Q3. What can change, and what can't?

- **Hard limits:** none strained. The customer stays Wiom's (`00-Wiom-Company-Context.md` §7), so the lapsed
  customers' refunds and Netboxes are Wiom's to finish, not the departing CSP's.
- **Settled positions** (`02-…`): neutral rules (§7), every exit treated the same; the customer is the objective
  ("The one that governs the rest"), so a design must not leave those customers' refunds stranded to tidy the CSP's
  exit.
- **CSP principles** (`12-…`): *leaving is clean* (P10: "No quiet fade, and nobody held in place"), broken by an exit
  stuck at S5; *risk follows control* (P4), broken by Path B charged after the CSP can no longer act; *they see their
  own work* (P8); *no changes out of the blue* (E1); gate test 4 (standing). §11 rule 4: if an exit needs someone's
  discretion to come out fair, the rule is wrong.
- **The OS that owns it:** Exit OS owns exit (System Terminology §2.1) (`02-os-context/01-csp-os/Exit_OS_v2.md`).
  Rules to keep: exit closes "within bounded time" (§1); S5 → S6 on custody resolved and settlement complete, or the
  absolute cap forcing closure (§4.11, INV-EXO-10, INV-EX-13); write-off satisfies the custody gate; unresolved money
  becomes a recoverable due, never blocks S6, and every completed exit carries an explicit financial status
  (INV-EX-14); partner obstruction cannot block progression (INV-EXO-06); base earnings protected through S5
  (INV-EXO-07); users are not left silent (INV-EXO-08); the CSP sees state declarations and the timeline (§3, P8).
  Asset Custody OS (read for P2) adds INV-ACO-REC-07: a Netbox leaving CUSTOMER_RECOVERY_PENDING to hand-back at exit
  is marked as never held by the CSP, and INV-ACO-11: the custody confirmation fires once every Netbox is terminal.
- **Divergences to flag:** with no cap set, S5 is unbounded; the Security Deposit is released before custody
  resolves and without netting, with no financial status or recoverable due recorded; the custody confirmation Exit
  OS gates on is never sent; Netboxes in CUSTOMER_RECOVERY_PENDING are skipped at exit instead of moved with the
  never-held mark; deployed Netboxes on live connections are written off. Whether exit should net open dues is
  unset policy in code (step 6 §7).

### Q5. What's already broken or unknown nearby?

- **Hazards:** ISS-NBREC-188 (Critical: must not rely on custody for an exited CSP's Netboxes, or extend the
  fan-out); ISS-NBREC-52 (must not treat a clean exit as settled debt, or add a charge assuming exit collects it);
  ISS-NBREC-81 (customer-side starts stored as customer requests; exit starts never rescuable); ISS-NBREC-13
  (third-party returns pay the holder); ISS-NBREC-55 (an internal-team recovery would open carry fee on a CSP that
  never held the Netbox: must not build "Wiom collects it" on that route until charging reads the flag);
  ISS-NBREC-254 (holder and task CSP can differ); ISS-NBREC-05 (report unable says "Wiom will handle it", and no
  team does) (step 8 §6, step 6 §6, step 1 §6, 01-actions CSP owner: report unable).
- **Unknowns:** how many exits sit at S5 (step 8 §7); how exit money reaches a bank account (step 6 §7); who collects
  Netboxes (step 8 §7); the production values of the absolute cap and the reallocation timeout (folder states code
  defaults only).
- **How the recommendation avoids them:** it does not extend the S5 fan-out; it moves only Netboxes in
  CUSTOMER_RECOVERY_PENDING, with the never-held mark charging must read (ISS-NBREC-55); it records open dues
  explicitly instead of assuming exit collected them; it gates any payout to an exited CSP on return type and exit
  stage.

### Q6. How would we know it worked?

Measures to define (no identifiers known; check the analytics layer):
- exits by stage and days in S5; share reaching S6 within the bounded window (should be all);
- for CSPs past S4, Netboxes still in CUSTOMER_RECOVERY_PENDING with the exiting CSP as holder (should be zero);
- Path B dues created on CSPs past S4 (should be zero), and open dues at S5 with a recorded treatment (should be all);
- recovery payouts credited to CSPs past S5 (should be zero, or explained);
- for the lapsed customers of exiting CSPs: Netboxes recovered and refunds released after the transfer.

### Options

| # | Option | Where it acts | Kind |
|---|---|---|---|
| O1 | **Exit statement and clean settlement.** At declaration, a per-Netbox statement: each Netbox, its state, what happens to it and when, and the money that follows; at S5 the Security Deposit is settled net of the dues the CSP controlled, with the exit's financial status and any residual recorded; S6 by a configured absolute cap or by the custody confirmation once every Netbox is terminal or transferred | Exit (S1, S5, S6) | Information and rules |
| O2 | **Transfer at the point of no return.** At S4, each Netbox still in CUSTOMER_RECOVERY_PENDING moves off the exiting CSP: to a Wiom-side retrieval marked never held by the CSP (INV-ACO-REC-07) or to a pickup for another CSP in the locality; the exiting CSP's task is cancelled with an exit reason and no Path B follows | Custody and pickup, a different place in the journey | Rules |
| O3 | **Stop raising what cannot be collected.** No Path B priced on a CSP past S4; no new pickup assigned to a CSP past S3 (lapse starts on its connections go to whoever takes the connection) | Step 6, step 1 | Removes a step |
| O4 | **The exit waits for every Netbox.** S5 → S6 only when every Netbox is back | Exit | The CSP's feared model |
| O5 | **Finish during notice.** Through S2 and S3 the CSP keeps working its pickups and is paid for each; S4 is the published cut-off | Steps 2–3 during exit | Rules and timing |

### Recommendation

**O5, then O2 at S4 with O3's removal, closed by O1.** O4 is rejected: it lets a Netbox the CSP cannot reach hold the
exit open, which Exit OS forbids (INV-EXO-06, bounded time) and CSP principle P10 rules out.

- **Rule (timing):** from declaration to S4 the CSP's pickups stay live and paid as normal (O5); S4 is the cut-off,
  told to the CSP at declaration.
- **Rule (transfer at S4):** every Netbox still at a home (CUSTOMER_RECOVERY_PENDING) leaves the exiting CSP's
  responsibility: its pickup is cancelled with an exit reason, custody records it as never held by that CSP, and its
  recovery passes to the party who takes over the connection or to a Wiom-side retrieval. No Path B is raised on the
  exiting CSP for it, now or later (O3). Netboxes the CSP actually holds (IDLE, CUSTODIED) still go to hand-back with
  its liability, as today.
- **Rule (money at S5):** the Security Deposit is settled net of the dues the CSP controlled (Path A for stock it did
  not hand back; Path B dues raised before S4); the remainder is paid, and any shortfall is recorded as a recoverable
  due or a recorded write-off, carried on the exit as its financial status (Exit OS INV-EX-14). A person must set the
  netting policy (step 6 §7).
- **Rule (closure):** S6 comes either from the custody confirmation, once every Netbox is terminal or transferred, or
  from a configured absolute cap; the exit can no longer sit at S5 indefinitely.
- **Information:** at declaration the CSP sees the whole rule and a per-Netbox list (what it can still earn by
  collecting before S4, what moves at S4, what it holds and must hand back); at S5 a money statement with each line
  tied to a Netbox; at S6 a closing notice. Language stays impersonal (CSP principles §10).
- **Customers:** the lapsed customers' refunds release when their Netboxes are recovered by whoever takes over (P1's
  design); a customer who recharges during the exit is a connection to move with the exit's reallocation, not one to
  rescue back onto the exiting CSP (the reallocation itself belongs to the exit workflow, no folder).

**Q7, cost and shifted burden.** Build: an S4 handler across Exit OS, Asset Custody OS and TAS (transfer, cancel
reason, never-held mark that charging reads); a Compensation OS and Payment Settlement OS guard on CSPs past S4; S5
netting and a recorded financial status; the exit statement in the CSP app; a production cap or the custody
confirmation. Medium to large. Shifted burden: **Wiom takes on collecting the transferred Netboxes**, or pays another
CSP to; who collects today is UNKNOWN (step 8 §7), so this is a real operating cost. Wiom also absorbs the Path B
charges it no longer raises after S4 (the CSP no longer controls those recoveries: P4). The CSP gains clarity and
a bounded exit; it loses nothing it could collect today.

**Q8, cases outside the normal path.**
- The CSP collects a transferred Netbox after S4 anyway: custody accepts the recovery (the Netbox is in its hands),
  it is sent to hand-back, and any payout is decided by a rule a person sets, since the wallet is closed at S5.
- A third party returns a transferred Netbox: the never-held mark keeps the payout off the exited CSP (ISS-NBREC-13).
- An integrity exit (B2): the CSP-wide deactivation at its start creates pickups for every connection, under an exit
  reason that the rescue refuses (step 1 §2); the same S4 transfer applies, with no notice period (Exit OS §4.4).
- A B1 or voluntary abort before S4: nothing has been transferred, so nothing to undo.
- The CSP keeps held stock and never hands it back: the hand-back sweep prices Path A after the Security Deposit is
  settled; the shortfall is a recorded recoverable due, not a silent one.
- A lost Netbox found later whose Path B was settled from a Security Deposit already released: the reversal has no
  source (ISS-NBREC-52); the recoverable-due ledger must carry the credit.
- The cap trap: a bare-number cap is read as milliseconds and would force closure at once (02-lifecycles, CSP exit).
- Who handles what is left: the exit's owner for stuck stages; the Wiom Finance team for recoverable dues (no tool
  today, 01-actions Wiom Finance team).

### Known and assumed (Q9)

- **Known:** the exit's stage moves, the skipped CUSTOMER_RECOVERY_PENDING Netboxes, the unnetted release, the gate
  that never passes and Path B priced with no exit check are code facts in the folder at the date read.
- **Assumed, and could overturn it:** that Wiom, or another CSP in the locality, can collect Netboxes from homes once
  the exiting CSP is gone. If no such collector exists, O2 only moves the limbo from the CSP's books to Wiom's while
  the Netboxes stay at homes and the customers' refunds stay unreleased; the better design would then keep the CSP
  paid to finish pickups through S5 with a hard deadline, and route the remainder to a recorded write-off with a
  customer refund path. A second assumption: that production sets no absolute cap. If one is set, exits do reach S6
  and the "stuck" part shrinks to the unnetted money and the open pickups.
- **Data queries:**
  1. Exits by stage and days in stage; exits that reached S6 and how (cap or gate).
  2. For CSPs at S3 or later: Netboxes by custody state, open pickup tasks by state, and pickups started after S1.
  3. CSP dues for CSPs at S4 or later: status, kind (Path A, Path B), created before or after S4, and any collection
     after S4.
  4. Recovery payouts credited to CSPs after S4 and after S5.
  5. Netboxes written off by exit completion whose connection is still ACTIVE or PAUSED.
  6. Rescues (Connection: PENDING_DEACTIVATION → ACTIVE or PAUSED) on connections of CSPs at S3 or later, and ISP
     renewal tasks created for those CSPs.
  7. Warehouse returns of Netboxes held by exited CSPs, by returner type.
  8. Production values of Exit OS's absolute cap and reallocation timeout (configuration).

**Questions for a person:** Should exit net open dues against the Security Deposit? Who collects Netboxes from homes
once a CSP has left? Should a CSP be paid for a recovery made after S4? Is the S4 cut-off the right one, or should
it be S3, when routing stops?

**For the implementation stage to confirm in code:** whether Exit OS's S4 move can drive custody and TAS; whether
charging reads a never-held mark; where a payout to a closed wallet lands; how exit money reaches a bank account.

### FACTS RELIED ON

1. A voluntary or system-viability exit sends no CSP-wide deactivation on the main path (reallocation timeout empty `code default`); an integrity exit start does. Step 1 §2, §4; 02-lifecycles, Connection CSP-wide deactivation row.
2. Lapse pickups are stored as customer requests, rescuable with no time limit; exit starts never are. Core §7.2; step 1 §6 (ISS-NBREC-81).
3. S3 → S4: wallet balance paid out; collection runs then skip the CSP. 02-lifecycles, CSP exit; step 6 §3 Exit.
4. S4 → S5: exit retrieval moves IDLE, CUSTODIED and DEPLOYED to RETRIEVAL_PENDING, skipping CUSTOMER_RECOVERY_PENDING, LOST and WRITTEN_OFF; the Security Deposit is released without netting; the wallet closes; *exit completed* writes off every RETRIEVAL_PENDING Netbox. 02-lifecycles, CSP exit S4 → S5, Netbox custody exit rows; step 8 §3 Exit.
5. S5 → S6: the gate cannot pass (nothing sends the exit-release custody confirmation); only a forced closure ends an exit, armed only when an environment sets the cap (empty `code default`); a bare number is read as milliseconds. 02-lifecycles, CSP exit S5 → S6, Exit Netbox gate.
6. Compensation OS prices a later Path B with no exit check; collection then finds nothing. Step 6 §3 Exit.
7. The recovery payout skips the exited-CSP check. Step 6 §3.
8. No code reassigns a connection or moves a Netbox in recovery to another CSP. Core §8 (CSP reassignment row).
9. The Blocked pickup correction needs the same customer and CSP. 02-lifecycles, LOST, WRITTEN_OFF → CUSTOMER_RECOVERY_PENDING.
10. Report unable promises Wiom will handle it; no team does. 01-actions, CSP owner: report unable; core §7.7.
11. Deployed Netboxes on live connections are written off at exit (ISS-NBREC-188). Step 8 §3, §6.
12. A third-party return of a CUSTOMER_RECOVERY_PENDING Netbox pays the holder (ISS-NBREC-13). Step 8 §3, §6.
13. The CSP sees one exit-stage push at S5; Netboxes read as plain returns while the write-off follows. 01-actions, CSP owner: check the wallet and dues.
14. How exit money reaches a bank account is UNKNOWN; whether exit should net open dues is unset. Step 6 §7.
15. Exiting CSPs still get ISP renewal tasks. recharge-to-isp-renewal 00-core §8 (exit row).
16. Support Resolution OS still assigns service tasks to an exiting CSP. service-task-to-resolution 00-core §8 (exit row).
17. A lapse or return start opens a customer security deposit order and a legacy record; a CSP-exit start opens neither. Step 1 §1.
18. Who collects Netboxes and how many exits sit at S5 are UNKNOWN. Step 8 §7.

### Files read for P3

As for P1 and P2, plus `02-os-context/01-csp-os/Exit_OS_v2.md` (all); from the frozen sibling copy,
`recharge-to-isp-renewal/00-core.md` §8 (located by searching it for exit; the hand-off table only).
