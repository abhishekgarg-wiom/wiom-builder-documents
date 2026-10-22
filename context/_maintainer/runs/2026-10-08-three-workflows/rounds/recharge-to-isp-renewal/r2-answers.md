# recharge-to-isp-renewal · round 2 answers

Solving agent, 2026-10-08. Each problem treated independently. Abbreviations used below for files:
`core` = `02-workflow-context/recharge-to-isp-renewal/00-core.md`; `actions` = `01-actions.md`; `life` =
`02-lifecycles.md`; `step N` = `steps/0N-*.md`; `term` = `RECHARGE-TO-ISP-RENEWAL-TERMINOLOGY.md`; `OPTERM` =
`00-global-context/Wiom-Operational-Terminology.md`; `00-CC` = `00-Wiom-Company-Context.md`; `02-ST` =
`02-Wiom-Strategic-Tradeoffs.md`; `10-ST` = `10-Wiom-Systems-Thinking.md`; `11-CUS` / `12-CSP` = the Customer / CSP
OS principles; `13-P` / `14-P` = the CSP / Customer personas; `15-EV` = evidence principles.

Interdependence context (`03-interdependence-context/README.md`) is **not built**; every cross-workflow effect below
is taken from core §8 and is **unchecked**.

---

## P1 · CSP: three automation runs failed with an unclear error card, one "about a balance"

### Router used
No router row matches exactly. Nearest rows (core §5): "Automation renewed on the portal but the connection still
paused, or no payout" (CSP owner · Portal run, ISP renewal payout claim · steps 7, 8) and "One CSP's automation
spent another CSP's ISP wallet" (CSP owner · Portal run · step 7). Read: actions §CSP owner; life §Portal run, §ISP
renewal payout claim, §ISP renewal task, §Measures and clocks; step 7 (where it shows), step 6 (upstream), step 8
(what an unrecovered failure leads to). Terminology lookups for "wallet" and the portal-run reasons (term; OPTERM).

### Checking the reporter's claims against the folder
| Claim | What the folder says |
|---|---|
| "I ran a batch of ISP renewals through my saved ISP portal login" | Automation runs **one connection at a time**; the app polls each run for 2 minutes (step 7 §3 "Automation"). Only the manual claim flow batches (step 7 §2). So "a batch" is three or more separate Portal runs, each with its own outcome. |
| "nothing more than an error card" | The app has five failure screens keyed off the run's sub-status: low ISP wallet balance (with how many customer recharges are stuck on that ISP), customer not found on this portal, subscriber suspended, no plan selected, technical issue (actions §CSP owner, "run automation"). The Portal run has ~30 sub-statuses (life §Portal run; term "portal run reasons", including `INVALID_CREDENTIALS`, `USER_NOT_ACTIVE`, `PLAN_NOT_AVAILABLE`). No screen for "login failed" is listed, so ~25 reasons collapse into these five, most likely into "technical issue" (`inferred`; implementation must confirm the mapping). |
| "one just mentions a balance, but I can see money sitting in my Wallet" | The balance on the failure screen is the **ISP portal wallet** at the CSP's ISP (`INSUFFICIENT_WALLET_BALANCE`, term), which the CSP funds outside Wiom (step 7 §3 Money; core §7.6). The CSP app's **Wallet** is, canonically, "the CSP's in-app wallet holding Wiom earnings" (OPTERM "Wallet"; "balance" is a banned word there). Two different wallets share one word on the same app. The Wallet money cannot pay the ISP. |
| "I didn't touch my ISP portal password" | The folder does not say whether a saved login can go stale on the ISP side (portal password expiry, session lock, captcha). A login failure is a PARTNER_ACTION_REQUIRED reason (life §Portal run) with no screen of its own (actions). UNKNOWN whether any of the three were login failures. |
| "I don't know if trying again will fix it or make things worse" | Retry is allowed from FAILED (life §ISP renewal payout claim: UNCLAIMED, FAILED → IN_PROGRESS). The folder records that "ISP plan did not need renewing → the run reports success" (step 7 §2 branches), which suggests a retry after a half-finished renewal would not renew twice, but whether the portal script reads the expiry **before** paying is not stated (step 7 §5 precedents only says automation "reads the subscriber's plan expiry"). UNKNOWN: whether a retry can double-spend the ISP portal wallet. |
| "customers I already told were sorted" | Nothing tells the customer about the CSP's ISP renewal (core §7.8; actions intro). What the customer actually loses if the ISP plan lapses is outside the code read (step 8 §3 "What the customer gets while paused: UNKNOWN"). |

### Q1 · Where does it live?
- **Step 7, automation flow** (step 7 §2 sequence diagram, "failure → reason screen").
- **Actor and action:** CSP owner (or Admin), `CSP app: run automation on a connection` and the follow-ups `CSP app: fix it
  and run again` / `retry for a suspended subscriber` (actions §CSP owner).
- **Records:** `Portal run: PROCESSING → PARTNER_ACTION_REQUIRED` (balance, login, portal details) or `→
  SYSTEM_ACTION_REQUIRED` (page changed, browser/network) or `→ FAILED`, each driving `ISP renewal payout claim:
  IN_PROGRESS → FAILED` (life §Portal run). The ISP renewal task stays `ACTION_REQUIRED` (life §ISP renewal task).
- **Where the symptom is born:** the translation from the run's sub-status (~30 reasons, a reason "not a state",
  life §Portal run) into five screens, and the word "wallet" on the balance screen.

### Q2 · Why does it happen?
1. **Lossy information flow.** ~30 sub-statuses map onto five screens; login failure has no screen; the technical-issue
   screen also shows when the 2-minute poll runs out, so a slow but successful run can look like a failure (actions,
   "run automation" — differs-from-truth column).
2. **One word, two wallets.** The balance screen speaks of an ISP wallet while the app's canonical "Wallet" holds Wiom
   earnings (OPTERM "Wallet"). `13-P` §3: "one word must keep one meaning everywhere it appears"; the CSP reads "see,
   recognise, act".
3. **Promises that nothing keeps.** The technical-issue screen says "once the issue is resolved, the recharge will be
   done and your earnings will be credited", but **nothing retries the run** (actions, "run automation"). The no-plan
   tick says "and recharged" but only starts another run (actions, "fix it and run again").
4. **No retry semantics shown.** The CSP is not told whether the portal was charged, whether the ISP plan's expiry moved,
   or whether a retry is safe. The run records a result, but the app shows only the reason screen (step 7 §2).
5. **The CSP spoke to the customer before the system confirmed.** Even a success screen confirms nothing until the CSP
   collects (step 7 §2 "Portal success, no collect"; actions "collect the payout"). Nothing gives the CSP anything to
   show a customer (`13-P` §3 fears: "Did the upstream renewal actually go through. Where is the proof").
6. **Upstream:** the batch arrives with no pre-run view of what the portal needs (step 6 §2: the task carries no
   portal or balance information; step 6 §1 "What feeds it" has nothing from recharge automation).

### Q3 · What can change, and what can't?
- **Cannot:** Wiom paying the ISP or holding the ISP relationship (`00-CC` §1 "Not an ISP"; §5 test 3 is a hard limit;
  `02-ST` §1). So "let the CSP pay the ISP from the Wiom Wallet" would make Wiom the payer to the ISP: an escalation,
  not a recommendation. The CSP does not collect from customers (`00-CC` §7).
- **Cannot under `12-CSP` §2/§11:** a design that leaves the CSP confused or looking small in front of a customer
  (gate test 4 "Standing"; constraints E3, S1; §4 "Never allowed: confusion and unclear rules").
- **Can:** what the app shows, which reason maps to which screen, whether Wiom retries Wiom-side failures, whether the
  run checks the portal before paying, whether a pre-run check is shown. All are engineering levers (step 7 §4
  "Supported portals", "Flow per CSP"; actions).
- **Settled:** `12-CSP` P4 "Risk follows control": a page change or browser fault on Wiom's automation is Wiom's to fix,
  not the CSP's; a low ISP portal wallet is the CSP's (he controls it).

### Q4 · What else moves if I change it?
- Portal run and ISP renewal payout claim states (life §Portal run, §ISP renewal payout claim); the claim on collect goes
  to the Renewal Validator and on to Connection Lifecycle OS, Customer Access Entitlement OS, TAS and Compensation OS
  (step 8 §2). Anything that makes runs succeed more often raises confirmations and therefore payouts and Bonus counts
  (core §8, out to `earnings-cycle-payout`, `bonus-qualification-window`: unchecked).
- A run that is never fixed leads to the window running out: `Connection: ACTIVE → PAUSED`, `Customer access →
  CAEO_STATE_BLOCKED_BY_SUPPLY`, a reactive task (step 8 §2 "window ran out"), and a paused connection reads as a supply
  fault to service-task-to-resolution (core §8 "Shared").
- Recharge automation's link of connection to portal ("Links the connection to that portal if it has none yet", life
  §Portal run) — a "change portal" path touches it.

### Q5 · What is already broken or unknown nearby?
- **ISS-RECHARGE-06** (step 7 §6): automation runs any task on any CSP's saved portal; the login is found by portal id
  alone (life §Portal run). Must not widen automation (e.g. Wiom-initiated retries, auto-runs) before an ownership
  check. Also a rival explanation for "the balance is wrong": the run may have used a portal not the CSP's (to rule out
  in data).
- **ISS-RECHARGE-01 / -02 / -07** (step 7 §6): the claim trusts the caller and sets its own window. A design must not
  lean on a confirmed ISP renewal as proof the holding CSP renewed.
- **ISS-RECHARGE-05** (step 6 §6): the task list is open to any token holder; must not add customer data or portal
  balances to it.
- **A run can start on a RESOLVED or CANCELLED task** (step 7 §2 branches; life §ISP renewal payout claim).
- Unknowns: how many CSPs use automation and which portals (step 7 §7); whether the portal script is idempotent;
  whether connections really pause in prod (step 8 §7).

### Q6 · How would we know it worked?
- Share of Portal runs ending `SUCCESS` on the first attempt, and within 24 h of the task, by sub-status and portal.
- Repeat-run count per task before success, and the distribution of the gap between failure and next run (should fall).
- Share of `SYSTEM_ACTION_REQUIRED` runs that later reach SUCCESS without the CSP re-running (today ~0 by design).
- Share of ISP renewal tasks whose window ends with no confirmation after a failed run (should fall).
- CSP support contacts tagged automation failure (if the analytics layer has them; metric identifier to be found via
  `list_metrics`, not invented).

### Q7 · Is the benefit worth the total cost?
See recommendation.

### Q8 · What happens outside the normal case?
See recommendation.

### Q9 · Known and assumed
See "Known and assumed".

### Q10 · Is this the right place to intervene?
The failure shows at step 7, but two causes start upstream: the CSP starts a run without knowing whether the portal can
pay (step 6 hands the task over with no portal or balance information), and the CSP tells customers before anything is
confirmed (step 7 success ≠ confirmation, step 8). Using `10-ST` §2, the fitting entries are **"someone acts against
their own interest… information flows"** (the CSP retries blindly or tells the customer too early because he cannot see
the run's true outcome) and **balancing loops** (nothing pulls a Wiom-side failure back: no retry, `10-ST` §4
"the loop was removed rather than weakened"). A rules change (Wiom pays the ISP) crosses a hard limit and is out
(`10-ST` §5). So: intervene at the information flow of step 7 first, add the missing balancing loop for Wiom-side
failures, and move the balance check one step earlier.

### Options
**Option A · Say the truth per reason, and make retry safe (information flow at step 7).**
Map every sub-status to one of four plain outcomes, each with one action: (1) **ISP portal needs money** — name the
portal ("ISP: Portal N"), never call it "Wallet", show how many runs are waiting on it (already counted, actions);
(2) **ISP portal login needs updating** — the existing "save an ISP portal login" path; (3) **portal says this
subscriber/plan needs you** — suspended, not found, no plan; (4) **Wiom's problem** — say nothing is needed from the CSP
and that Wiom will try again. For each failed run, show whether the ISP plan's expiry on the portal moved (the run
already reads it, step 7 §5) — "not charged, not renewed, safe to try again" or "renewed, collect".

**Option B · Merge run and collect (removes a step).**
On portal success, with the expiry the run read from the portal as evidence, the platform sends the claim itself; the
"Collect your share" tap disappears. Removes the "renewed but never collected → paused" branch (step 7 §2). Does not by
itself fix the failure screens.

**Option C · Pre-run portal check at task arrival (different place: step 6 → 7 hand-off).**
When the CSP opens the ISP renewal list (actions "open the ISP renewal list"), recharge automation checks each of the
CSP's saved portals once: login still valid, and portal balance against the plans the waiting connections need. The
list says, per portal, "ready" or "add money on Portal N before you start" or "log in again". Failures 1 and 2 above
are caught before any run and before the CSP tells a customer.

**Option D · Wiom pays the ISP from the CSP's Wallet (rules).** Rejected: makes Wiom a payer in the ISP relationship
(`00-CC` §5 test 3, hard limit). Recorded as an escalation only if a person wants to reopen it.

### Recommendation: Option A, with Option C's login-and-balance check as its second stage
**What changes (rules, states, information flow, who does what):**
- **Information flow.** Four outcome screens as above, one action each; the word "Wallet" reserved for the Wiom Wallet
  (OPTERM); the ISP portal named on the balance screen. Per-connection outcome kept on the list so a run of several
  connections reads as "2 renewed, 1 waiting on Portal N money, 1 Wiom is retrying".
- **Retry semantics.** Before paying on the portal, the run reads the subscriber's current ISP plan expiry; if already
  renewed, it reports `RENEWAL_NOT_REQUIRED` → success (existing behaviour, step 7 §2) — so a retry never pays twice.
  The screen shows that this check exists ("we check the portal first; you won't be charged twice").
- **Balancing loop for Wiom-side failures.** `SYSTEM_ACTION_REQUIRED` runs are re-run by Wiom, for the same CSP, task and
  portal only, a bounded number of times, and then routed to the people who maintain the portal scripts. The CSP is
  told the truth: "Wiom is fixing this; your connection is listed; no action needed". This makes the existing promise on
  the technical-issue screen true (actions) — `12-CSP` P4 (risk follows control).
- **Stage 2 (Option C):** login-validity and balance check when the list opens, so the two CSP-side reasons surface
  before he starts.
- **Not changed:** the claim, payout amount, or who pays the ISP. Option B is deferred until ownership checks close
  ISS-RECHARGE-06/01 (see Q5).

**Total cost and shifted burden (Q7).** Build: a mapping table (sub-status → outcome), copy, a per-connection result
list, a bounded Wiom-side retry queue, and a pre-run expiry read (may exist). Run: Wiom carries the retries and the
portal-script upkeep it already owes (`12-CSP` P4). Burden removed from the CSP: guessing, repeat runs, support calls
(`13-P` §3 "Will not… interpret an ambiguous state… call support to confirm routine money movement"). Burden added to
Wiom: a queue of system failures someone must clear; that queue is the signal `10-ST` (governing line) says to read.
Worth it: the alternative is a CSP who stops using automation and falls back to manual claims, which pay on his word
(ISS-RECHARGE-07).

**Cases outside the normal path (Q8).**
- Portal charged but the run errored before reading the result: the pre-pay expiry read on retry catches it; if the
  portal cannot report expiry, show "we could not confirm; check Portal N before trying again" rather than "safe".
- Login failure caused by the ISP (captcha, forced reset): outcome 2; the CSP re-saves the login.
- Balance in the ISP portal wallet that is enough for some runs but not all: per-connection outcome; the pre-run check
  says how many can go through.
- A run on a RESOLVED or CANCELLED task (step 7 §2): the retry loop must skip tasks no longer ACTION_REQUIRED.
- Admin running it (actions §Admin): outcome screens are the same; the money question for the Admin is "what to tell
  the owner" (`13-P` §5) — the balance screen names the portal so he can pass it on.
- 2-minute poll timeout while the run is still working: show "still working; we'll tell you", not "technical issue".
- Wiom-side failures that stay failed after retries: the window may run out and pause the connection (step 8); the
  CSP must be told in time to renew on the portal by hand and claim.
- Abuse: Wiom-initiated retries must only reuse the same CSP's login for its own task (ISS-RECHARGE-06).

**What else moves (Q4).** More confirmations on time → fewer pauses and reactive tasks (step 8), more payout credits and
Bonus counts (earnings, unchecked), fewer paused connections reaching service-task-to-resolution (core §8, unchecked).

**Issues it touches and how it avoids leaning on them (Q5).** It does not add a claim path (ISS-RECHARGE-01/02/07
untouched); Wiom retries are constrained to the CSP's own login for its own task, and should wait for or include the
ownership check (ISS-RECHARGE-06); no portal balances or customer data on the open task list (ISS-RECHARGE-05).

### Known and assumed (Q9)
- **Known:** the sub-statuses, the five screens, no retry, the two meanings of wallet, success ≠ confirmation.
- **The assumption that could overturn it:** that the three failures were **CSP-side and correctly reported**
  (low ISP portal balance, stale login). If instead the run picked the wrong saved login (ISS-RECHARGE-06) or the
  portal script misread the page and called it "balance", better wording would tell a CSP to top up a wallet that is
  already full — and the fix belongs in recharge automation's ownership and parsing, not the screen.
- **Data queries:**
  1. For this CSP's three runs: Portal run state, sub-status, portal id, and whether that portal id's saved login
     belongs to this CSP; the task's state at run time.
  2. Across all Portal runs, last 60 days: count by state × sub-status × portal; share of `INSUFFICIENT_WALLET_BALANCE`
     followed within 24 h by a SUCCESS on the same portal with no CSP-reported top-up (a sign of misreporting).
  3. Runs where the portal id's owner ≠ the CSP on the task.
  4. For FAILED/SYSTEM_ACTION_REQUIRED runs later retried: was the subscriber's expiry on the portal already moved
     before the retry (double-pay risk)? Needs the run's read of expiry, if stored.
  5. Time from first failed run to window end; share ending in `Connection: ACTIVE → PAUSED`.

### Questions for a person; what implementation must confirm in code
- Person: which team owns portal-script failures, and is a Wiom-side retry queue acceptable operationally?
- Code: the sub-status → screen mapping in the CSP app; whether the portal script reads expiry before paying; what the
  balance screen's actual copy says; whether the portal id used comes from the CSP's own saved list.

### FACTS RELIED ON
1. Automation runs one connection at a time; the app polls 2 minutes — step 7 §3 "Automation".
2. Five failure screens: low ISP wallet balance (with stuck count), customer not found, subscriber suspended, no plan,
   technical issue (also on timeout) — actions §CSP owner "run automation".
3. Technical-issue screen promises earnings later, but nothing retries — actions §CSP owner "run automation".
4. "Fix it and run again" starts a new run; the no-plan tick says "and recharged" but only runs — actions §CSP owner.
5. Portal run states and the ~30 sub-statuses as reasons, not states — life §Portal run; term "portal run reasons".
6. Every non-success run moves the payout claim to FAILED; FAILED can run again — life §ISP renewal payout claim.
7. Login found by portal id alone; ISS-RECHARGE-06 — life §Portal run; step 7 §6.
8. Portal success confirms nothing until collect; unclaimed → pause at window end — step 7 §2 branches; actions
   "collect the payout".
9. "ISP plan did not need renewing → success" — step 7 §2 branches.
10. Automation reads the subscriber's plan expiry — step 7 §5 Precedents.
11. The CSP pays the ISP from its own portal wallet — step 7 §3 Money; core §7.6.
12. "Wallet" = the CSP's in-app wallet of Wiom earnings; "balance" banned — OPTERM "Wallet".
13. Nothing tells the customer about the CSP's ISP renewal — core §7.8.
14. What a pause does to service is UNKNOWN — step 8 §3, §7.
15. Missed window → PAUSED, BLOCKED_BY_SUPPLY, reactive task — step 8 §2.
16. A run can start on a resolved/cancelled task — step 7 §2; life §ISP renewal payout claim.
17. Task list open to any token holder (ISS-RECHARGE-05) — step 6 §6.

### Files read for P1
`USING-WORKFLOW-CONTEXT.md`; core (full); actions (full, used §CSP owner, §Admin); life §ISP renewal task, §ISP renewal
payout claim, §ISP renewal task badge, §Portal run, §Legacy ISP renewal task, §Prepaid month credit, §Measures and
clocks; step 7 (where it shows); step 6 (upstream, to check whether anything about portals reaches the CSP before the
run); step 8 (what an unrecovered failure does); term (grep: wallet, portal run reasons); OPTERM (grep: Wallet,
recharge/ISP renewal); `00-CC`; `02-ST`; `10-ST`; `12-CSP`; `13-P`; `15-EV`; `03-interdependence-context/README.md`.

---

## P2 · Finance: recharge revenue does not reconcile with ISP renewal payouts

### Router used
Rows (core §5): "Payouts for ISP renewals nobody did, or for another CSP's connection" (Admin · Connection, ISP renewal
task · steps 7, 8); "The CSP was told ₹300 but the wallet shows something else" (CSP owner · ISP renewal payout claim ·
7, 8); "A refunded recharge kept its days, or the refund never landed" (Customer records user · Recharge refund request,
refund payout · 2, 4). Finance is not an actor in this folder (core §2), so I used the money-side rows. Read: actions
§Admin, §CSP owner, §Customer records user; life §Recharge refund request/payout, §Customer access, §Connection copy,
§Supply obligation, §Connection, §ISP renewal task, §ISP renewal payout claim, §Prepaid month credit, §Measures and
clocks; steps 7, 8 (where payouts are made), step 4 (upstream: where a paid recharge reaches the CSP platform), step 2
(where the customer is charged), step 1 (opened for a specific gap: the install payout and the legacy first-recharge
release are a second money path that a payout report may count against the same connection).

### Checking the reporter's claims against the folder
| Claim | What the folder says |
|---|---|
| Recharge revenue "doesn't match" what the payout report says Wiom owes for ISP renewals | **They are not supposed to match one-to-one.** A recharge and an ISP renewal are different events with different payer, payee and length (core §1; OPTERM line 102, "highest-cost error"). The customer pays for PayG plans of a few days; the CSP renews a ~30-day ISP plan; the CSP's earning is "a fixed earning per customer cycle that does not move with what that customer pays" (`00-CC` §7; `02-ST` §3). Several recharges fall in one window; a window can have zero recharges and still be owed (customer days left when the task opened). The comparable unit is **connection × ISP renewal window**, not recharge × payout. |
| "The same connection's recharge appears to count toward a CSP's payout twice" | Payouts do not follow recharges (step 2 §3 Money: "No CSP money moves on a customer recharge… except the legacy first-recharge release"). But the folder shows several real ways one connection-period gets two credits (Q2). |
| "A customer was clearly charged but no ISP renewal payout shows up for that connection" | Expected in some cases by design (no ISP renewal owed or done yet), and a defect in others (Q2). |
| "The gap moves depending on which day we pull the report" | Consistent with the folder: the two sides are booked on different clocks (Q2 point 4). |

### Q1 · Where does it live?
Not in one step: in the **missing join** between two money paths that the folder says nothing reconciles (core §7.3;
step 4 §5 Precedents: "none on the CSP platform reconciles with the customer backend").
- **Customer money** is booked at step 2 (legacy payment service → customer backend plan rows; Recharge refund request
  / payout in Wiom Hub) — actions §Customer "pay", §Customer records user "refund".
- **CSP money** is booked at step 8 (Compensation OS ISP renewal payout entry per *ISP renewal confirmed*) and step 1
  (install payout; Prepaid month credit; legacy first-recharge release) — step 8 §3; step 1 §3.
- **The bridge** is step 4 (*recharge paid* → Customer Recharge Validator → Customer Access Entitlement OS), which can
  drop or misdirect a recharge (step 4 §1 "Exit, lost").
- **The claim that triggers a payout** is step 7 (CSP owner / Admin, `CSP app: tap the payout dialog's only button`,
  `collect the payout`).
- Records: plan rows (no status), `Recharge refund request`, `Recharge refund payout`, ISP renewal window rows
  (Renewal Validator, no status), ISP renewal payout entry (Compensation OS), `ISP renewal task` and `ISP renewal
  payout claim` (TAS), `Prepaid month credit`.

### Q2 · Why does it happen?
**1. Over-payment: one connection-period paid more than once**
- **Late claim → window already over → repaused → a new reactive task → a second claim.** The claim sends back the
  claim window fixed at task creation, not one running from the claim; "a claim after the claim window's end writes a
  window already over, which the next expired sweep pauses again" (step 7 §3; step 8 branches "Late success",
  `inferred`, needs sweeps). The new task has a new reference, so the reference check passes; Compensation OS pays
  each confirmation (step 8 §3). One real ISP renewal can be paid twice.
- **TAS's older release route** pays on every call with fresh event ids, reaching Connection Lifecycle OS and
  Compensation OS with no Renewal Validator check; Compensation dedupes **only by event id** (ISS-RECHARGE-03; step 7
  §2 branches; step 8 §3, §6).
- **Claims rest on the caller's word** — no proof, no ownership check; the payout goes to the CSP named in the claim
  (ISS-RECHARGE-01/-02/-07; step 7 §3, §6; actions §Admin). Includes claims without renewing.
- **Legacy first-recharge release** for a first plan ≤ 30 days, beside Compensation OS's install payout for the same
  first window (step 1 §2–3); a reward plan on a lapsed account counts as a first recharge and sends the release again
  (ISS-RECHARGE-35, step 2 §6); a redelivered first-plan request makes a second release (ISS-RECHARGE-34, step 1 §6).
  Whether the release still pays is UNKNOWN (core §9; step 1 §7).
- **Paid for a customer who has gone**: on the reactive path the task stays open after the customer lapses, and "the
  payout still stands because it follows the claim" (step 8 branches "Customer lapsed meanwhile"; life §Supply
  obligation: "nothing moves a reactive one when the customer lapses: the CSP keeps being asked").
- **Corrections don't net**: every credit pays in full and clears correction debt by as much (ISS-RECHARGE-48, step 8
  §3), so a debit raised to recover an over-payment is forgiven by the next credit.

**2. Customer charged, no ISP renewal payout for that connection**
- **No ISP renewal owed or asked:** customer days end before the window → no proactive task, and no reactive task at
  the pause (step 6 §2 branches; step 8 branches "No customer entitlement left at the pause"); the window sweeps have
  no scheduler in code, so without the unknown outside caller no task is ever raised (core §7.2; step 6 §1).
- **The recharge never reached the CSP platform** or landed on the customer's newest connection in any state; the
  first plan always arrives before the access record (ISS-RECHARGE-12); no dead-letter queue (step 4 §1, §3, §4).
- **CSP did the work but no confirmation:** automation success never collected; one failing connection refuses the
  whole manual batch (step 7 §1, §3).
- **Payout refused** for a CSP in a settled posture (step 8 branches).
- **Customer charged with no plan made:** older app versions make no plan; the customer backend can fail making the
  plan and acknowledge anyway; a retry after a "failed" screen makes a second transaction and a second plan; one
  payment message delivered twice makes two plans (step 2 §1, §2 branches, §3; ISS-RECHARGE-34).

**3. Revenue overstated on the customer side**
- An approved refund ends neither the plan nor the customer entitlement (life §Recharge refund request, UNKNOWN);
  the refund payout moves to SUCCESS only when someone opens the Wiom Hub list (life §Recharge refund payout "Stays in
  step by"); refunded rows are hidden from the customer's history (actions §Customer "view payment history").

**4. Why the gap moves with the pull date**
- Customer revenue is booked at capture and queues plans ahead (step 2 §3 start rule). CSP payouts are booked at
  confirmation, which comes when the CSP claims — before, at or long after the window — and the window recorded is
  the task's, not the claim's (step 7 §3). Prepaid month credits are paid at the bonus cycle close (life §Prepaid month
  credit). Refund payouts sync only when listed. A report cut on any day catches each side at a different point.
- **Two different payout numbers exist.** TAS shows ₹300 (code default); Compensation OS pays its base rate, prod
  UNKNOWN (core §7.6; step 7 §3). TAS's ISP renewal payout claim: DISBURSED is matched to a task by connection only
  and the install payout matches too (life §ISP renewal payout claim). A "payout report" built from TAS (count of
  DISBURSED × ₹300) is a reported figure, not the Compensation OS ledger (`15-EV` E1).

### Q3 · What can change, and what can't?
- **Can't:** tie the CSP payout to what the customer paid (`00-CC` §7; `12-CSP` §6.3 "CSP payout does not move because
  a customer price moved"; `12-CSP` §8 "They want a higher, variable payment… moves risk onto someone who does not
  control it"). So "make payouts equal recharge revenue" is the wrong target, and leadership should be told so.
- **Can't:** apply a correction backwards to honest CSPs without notice (`12-CSP` E1 "nothing applied backwards"; P4
  "risk follows control" — an over-payment caused by Wiom's own window and route defects is Wiom's to absorb). Claims
  made without renewing are bad faith and fall under P6 ("a breach… stops immediately"). Where the two can't be told
  apart, that is a person's decision (`12-CSP` §11.1).
- **Can't:** recover via correction debits while ISS-RECHARGE-48 stands.
- **Can:** the reconciliation itself, Compensation OS's duplicate rule, closing older routes, the claim window rule,
  the bridge's retries (step 4 §4, step 7 §4, step 8 §4: engineering levers).
- **Settled:** neutral rules — any rule (e.g. one payout per connection per window) applies to every CSP (`02-ST` §7).

### Q4 · What else moves if I change it?
- **Payout and Bonus** (core §8 out: `installation-payout-credit`, `bonus-qualification-window`, `earnings-cycle-payout`,
  `csp-wallet-withdrawal`): a once-per-window rule lowers some CSPs' credits and Bonus counts; unchecked.
- **Connection state:** the claim window rule decides when the connection pauses again (step 8 §3) and therefore when
  reactive tasks arise (step 6) and when a paused connection looks like a fault to service-task-to-resolution (core §8).
- **Customer access and supply obligations** follow confirmations (step 8 §2).
- **netbox-recovery** reads recharge-driven rescues (step 4); changing the bridge changes rescues (core §8, unchecked).
- **TAS** task and payout-claim fields, which Wiom Hub shows to the customer records user (actions §Customer records
  user "view plan and billing").

### Q5 · What is already broken or unknown nearby?
Design hazards: ISS-RECHARGE-01, -02, -03, -07 (step 7 §6); ISS-RECHARGE-48, -08, -09 (step 8 §6); ISS-RECHARGE-04
(anyone with a gateway token can create a recharge confirmed — must not treat Customer access as proof of payment,
step 4 §6); ISS-RECHARGE-12, -34, -35, -33 (steps 1, 2 §6). Unknowns: prod base payout rate; whether the legacy release
and TAS's older route still pay; who calls the sweeps; which queue carries captured payments and whether both do
(double plans); what a refund does to the plan (core §9).

### Q6 · How would we know it worked?
- Share of connection-windows (Renewal Validator window rows) in each reconciliation class (see recommendation), weekly;
  "unexplained" should approach zero and stay there across pull dates.
- Count of connections with >1 ISP renewal payout entry whose window periods overlap or sit within one 30-day period.
- Payout entries with no matching Renewal Validator window (older route or legacy release).
- Paid recharges (payment captured) with no *recharge confirmed* on the CSP platform within N hours.
- The same figure pulled on two dates for a closed month: should be identical once the month is closed.

### Q10 · Is this the right place to intervene?
The problem shows in Finance's report but starts in three upstream places: the claim's self-set window (step 7 → 8),
the extra money routes (older release route, legacy release; steps 1, 7), and the unreconciled bridge (step 4).
`10-ST` §2: "two sources disagree" is first an **information flow** problem (no join, no canonical ledger) and then a
**balancing loop** problem (nothing pulls a duplicate payout or a dropped recharge back; corrections are forgiven,
ISS-RECHARGE-48). Changing payout rules first, before the join exists, would be acting without a reading. Removing a
step (the extra money routes) is better than reconciling them forever.

### Options
**Option A · A reconciliation ledger keyed by connection × ISP renewal window (information flow; changes no money).**
For each Renewal Validator window row: the CSP named, the reference (install / task), the payout entries in
Compensation OS that cite it, the customer's paid days that overlap it (customer backend plan rows from payments), and
the confirmation's lateness against the claim window. Classify every row: *owed and paid once* · *paid, no customer days
in window* · *paid twice for one period* · *paid with no window* (older route / legacy release) · *customer paid, no
confirmation — no task raised* · *task raised, not claimed* · *recharge not on CSP platform* · *refunded, days kept*.
Close each month on a fixed date and freeze it. Gives Finance one number per class instead of one unreconcilable gap.

**Option B · Merge the money routes into one (removes a step).** Close TAS's older release route and the legacy
first-recharge release, so every CSP credit for an ISP renewal or install comes only from the Renewal Validator's
*ISP renewal confirmed* via Compensation OS; retire the customer backend's legacy ISP renewal task row and its ISP
coverage flag, which nothing on the CSP platform reads (step 2 §3; life §Legacy ISP renewal task).

**Option C · Once per window, at the source (rules at step 7 → 8).** The claim's window runs from the later of the
claim and the old window end (not the task's fixed claim window), so a late claim does not create a window already
over; Compensation OS pays at most one ISP renewal payout per connection per window period, not per event id.

**Option D · Close the bridge gap (different place: step 4).** A dead-letter and a daily match of customer-backend paid
plans against Customer Recharge Validator expiry rows, re-sending missing recharges and flagging wrong-connection ones.

**Option E · Tie payout to recharge revenue.** Rejected: breaks `00-CC` §7 and `12-CSP` §6.3/§8.

### Recommendation: Option A now, then Options B and C as its first two fixes
**What changes.**
- **Information flow (A).** A reconciliation per connection × window with the classes above, owned by the money side
  (Finance with Compensation OS data), monthly close on a fixed date. Leadership gets: total owed (windows with customer
  days and a confirmation), total paid, and the over/under split by class — a number they can stand behind because
  each row says why. It also tells leadership that payouts are not meant to equal recharge revenue.
- **Rules (B, C).** Every CSP credit for ISP renewal or install flows from one route; one payout per connection per
  window period; the claim's window no longer goes stale. Both are neutral rules for every CSP (`02-ST` §7).
- **Who does what.** Finance reads classes instead of chasing rows; engineering owns B and C; a person decides what
  to do about past over-payments (see Q8).
- **Not changed:** what a CSP earns per confirmed ISP renewal; Option D waits until A shows how big "recharge not on
  CSP platform" is.

**Total cost and shifted burden (Q7).** A: a data model joining four systems (customer backend, Renewal Validator,
Compensation OS, TAS) — moderate, read-only, reversible. B: removing routes — small if nothing still calls them
(UNKNOWN; core §9). C: a rule change in the Renewal Validator and Compensation OS — moderate, touches every claim.
Burden shifted: away from Finance's manual matching; onto engineering and a person deciding on historical
over-payments. CSPs who were paid twice for one period lose that second credit going forward — "less money on the
table" is allowed friction (`12-CSP` §4) if announced in advance (E1).

**Cases outside the normal path (Q8).**
- Past over-payments: clawing back is a retroactive change and correction debits are forgiven by ISS-RECHARGE-48 — take
  to a person; do not settle in the design.
- Dominance-pilot windows of 90/120 days with Prepaid month credits: the ledger must treat a long window as several
  months, paid at bonus cycle close (life §Prepaid month credit; step 1 §3).
- Install windows (reference = install): the install payout matches TAS's DISBURSED by connection only; key on the
  Compensation OS entry's window reference, not TAS's field.
- Connections reassigned between CSPs mid-window, or migrated from Wiom Hub with tasks in any state (actions §Customer
  records user "migrate").
- Recharges on the wrong (newest) connection: the ledger shows days on a connection the customer no longer uses.
- Refunded recharges where days were kept, and refunds whose payout status was never synced.
- Claims that came through the gateway with any token (ISS-RECHARGE-09) — the ledger cannot prove who renewed; it can
  only flag mismatches with the connection's holding CSP.

**What else moves (Q4)** — see Q4 above; Bonus counts are the most sensitive and are unchecked across workflows.

**Issues it touches and how it avoids leaning on them (Q5).** A does not treat a confirmation as proof that the
holding CSP renewed (ISS-RECHARGE-01): it flags "CSP named ≠ CSP holding the connection". It does not dedupe by event
id (ISS-RECHARGE-03): it keys on connection × window period. It does not count on corrections to recover money
(ISS-RECHARGE-48). It does not treat Customer access as proof of payment (ISS-RECHARGE-04): customer days come from
payment-backed plan rows, not CAEO.

### Known and assumed (Q9)
- **Known:** payouts don't follow recharges by design; several double-pay routes and several no-pay routes exist in
  code; two payout figures (₹300 shown, base rate paid) exist.
- **The assumption that could overturn it:** that Finance's "payout report" is the **Compensation OS ledger**. If it is
  a reported view (e.g. TAS DISBURSED × ₹300, or including the legacy incentive service), much of the gap and its
  day-to-day movement is measurement, not money (`15-EV` E1, E5), and the first fix is the report, not the rules.
  Second-order: whether the sweeps run in prod (they create the late-claim double payout).
- **Data queries:**
  1. Source and definition of the payout report; compare its monthly total with the sum of Compensation OS ISP renewal
     payout entries (base payout credits) for the same month.
  2. Per connection, last 6 months: count of payout entries per 30-day period; list connections with two entries whose
     Renewal Validator windows overlap or sit within 30 days of each other, and the claim time vs the claim window end.
  3. Payout entries with no Renewal Validator window reference (older route); calls to TAS's older release route and
     to the legacy first-recharge release in the last 90 days.
  4. Captured payments (legacy payment service) vs customer backend plan rows vs Customer Recharge Validator expiry
     rows, per payment reference; count each kind of gap.
  5. For windows with no confirmation: did the customer have days past the window end when it opened? Was a task
     raised? Was it claimed? (Customer Access Entitlement OS obligations, TAS tasks.)
  6. Approved refunds: plan rows and customer entitlement end after approval; refund payouts still INITIATED.
  7. Same month's figure pulled on two dates: which class moved.

### Questions for a person; what implementation must confirm in code
- Person: what to do about historical double payouts; who owns the monthly close; whether CSPs are told about the
  once-per-window rule ahead of time (`12-CSP` E1).
- Code: whether Compensation OS can key on the window reference; what the older release route and legacy release
  still do; whether the claim-window fix changes any CSP-facing promise.

### FACTS RELIED ON
1. Recharge and ISP renewal are separate events, payers, payees, lengths — core §1; OPTERM "highest-cost error".
2. No CSP money moves on a customer recharge except the legacy first-recharge release — step 2 §3 Money.
3. CSP earning is fixed per cycle, not tied to what the customer paid — `00-CC` §7; `02-ST` §3; `12-CSP` §6.3.
4. Nothing reconciles the customer side with the CSP platform — core §7.3; step 4 §5.
5. Claim window fixed at task creation; late claim writes a window already over; next sweep repauses — step 7 §3;
   step 8 branches "Late success" (`inferred`).
6. Reference uniqueness is the Renewal Validator's only repeat guard; no CSP, task or proof check — step 7 §3.
7. Compensation OS pays per *ISP renewal confirmed*, dedupes only by event id, pays in full and forgives correction
   debt — step 8 §3; ISS-RECHARGE-48.
8. TAS's older release route pays on every call with fresh ids — step 7 §2 branches; ISS-RECHARGE-03.
9. Payout follows the CSP named in the claim — step 8 §2 action 4; actions §Admin.
10. Legacy first-recharge release for first plans ≤ 30 days; consumer not read; reward plan on a lapsed account
    counts as a first recharge — step 1 §3; step 2 §6 ISS-RECHARGE-35.
11. Reactive task stays open after customer lapses; payout stands — step 8 branches; life §Supply obligation.
12. No proactive task when customer days end before the window; no reactive task without days — step 6 §2; step 8.
13. Sweeps have no scheduler in code — core §7.2; step 6 §1.
14. Recharge can be dropped, go to newest connection in any state, arrive before the access record — step 4 §1, §3;
    step 1 §1 ISS-RECHARGE-12.
15. One payment can make two plans; retry after "failed" makes a second transaction — step 2 §2–3.
16. Approved refund doesn't end plan or customer entitlement (UNKNOWN); refund payout syncs only when listed — life
    §Recharge refund request / payout.
17. TAS shows ₹300; Compensation pays base rate, prod UNKNOWN — core §7.6; step 7 §3.
18. TAS's DISBURSED matched by connection only; install payout matches too — life §ISP renewal payout claim.
19. Prepaid month credits paid at bonus cycle close — life §Prepaid month credit.
20. Settled-posture CSP payout refused with an error — step 8 branches.

### Files read for P2
In addition to those listed for P1: step 4 (upstream bridge), step 2 (where the customer is charged), step 1 (for the
install payout and legacy release, as a second money path); life §Customer status, §Autopay mandate, §Timeline event,
§Recharge refund request and payout, §Customer access, §Connection copy, §Supply obligation, §Connection.

---

## P3 · Customer: autopay silently did not run, internet stopped with no warning

### Router used
Row (core §5): "Autopay was stopped but still debits, or restart fails" (Customer · Autopay mandate · step 3) — closest,
though the symptom is the opposite (no debit at all). Second row: "Reminders went out at the wrong time, or a lapse
fired early" (Customer · Timeline event, Customer status · step 5), because the day-24 timeline event is what starts
the debit and "no warning" is a reminder question. Third: "The customer recharged but has no service" (Customer access,
Connection · 4, 8), opened for one specific gap: whether "internet stopped" could be a supply-side pause rather than a
plan end. Read: actions §Customer; life §Autopay mandate, §Timeline event, §Customer status, §Customer access,
§Connection, §Measures and clocks; step 3 (where it shows), step 5 (the timeline that drives it and the lapse that
follows), step 2 (upstream: the payment path that creates a mandate and the manual recharge the customer would now
use), step 8 (the supply-side pause, for the alternative explanation). Terminology: day-24 event, autopay debit,
pre-expiry messages, `cusSubs`/`wgSubs`.

### Checking the reporter's claims against the folder
| Claim | What the folder says |
|---|---|
| "I set up autopay months ago" | The current app cannot set up autopay: every payment sends the opt-in off; mandates come from an older client or another caller (actions §Customer, last line; life §Autopay mandate (new) → ACTIVE; step 3 §1). Consistent with a mandate made months ago. |
| "my recharge happens on its own before my plan runs out" | Only for plans of 28 days or more on the version-two offering: the day-24 event schedules a debit 37 hours before the end (step 3 §1, §3; life §Measures and clocks "Autopay debit"). PayG plans (under 28 days) never autopay (step 3 branches). |
| "bank app shows no payment pending, declined or made" | Consistent with **no debit ever presented**. The folder gives several ways that happens (Q2). A failed debit would show as declined; a debit refunded as a duplicate would show as made and refunded (step 3 branches). |
| "internet just stopped with no warning" | Pre-expiry messages go out 2 and 1 days before, 4 hours before and at the end, for any plan longer than 2 days (step 5 §2; term "pre-expiry messages") — **if** the outside timeline executor fires them (core §9, UNKNOWN). For autopay customers the day-24 event schedules the debit **instead of** the due reminder (step 5 branches "Autopay customer"; life §Customer status). What actually stops internet is UNKNOWN (step 5 §1, §3). |
| "turn autopay back on myself" | Not possible: "Customer app: restart autopay → Nothing: no route answers it → An error"; and the payment cannot carry the opt-in (actions §Customer). |
| "pay for a new recharge right now" | Possible: a manual recharge after the end starts the plan now (step 2 §3 start rule). |
| "or just wait" | Waiting fixes nothing if no debit was ever scheduled: retries follow only a **failed** debit (step 3 §3). At the day-15 lapse check, netbox recovery starts (step 5 §2). |

### Q1 · Where does it live?
- **Step 3 (autopay debit)**, at its entry gate: the day-24 event (`CUSTOMER_TIMELINE_T24`) must fire, find `Autopay
  mandate: ACTIVE`, a plan of 28+ days and the version-two offering, then schedule the debit; then the legacy payment
  service must notify and debit (step 3 §2 diagram, first note and first three messages).
- **Records:** `Autopay mandate` (customer backend copy; gateway owns the truth — step 3 §1); `Timeline event` for the
  day-24 event and the autopay debit (life §Timeline event); plan rows (no status).
- **Actor:** the customer, whose only interfaces are the AutoPay row (stop), restart (dead) and payment (actions
  §Customer). The automated actors are the outside timeline executor and the legacy payment service.
- **Where the customer feels it:** step 5 — plan end passes, banner shows "Live" on the expiry day and "Net inactive"
  from the day after (actions §Customer "read the status banner").

### Q2 · Why does it happen?
Ways a mandate customer gets **no debit attempt at all**, each from the folder:
1. **Mandate no longer ACTIVE in the customer backend:** the gateway reported revoked, paused (stored as REVOKED) or
   expired; a pickup revoked it; a recharge while a cancel was queued revoked it (life §Autopay mandate ACTIVE →
   REVOKED/EXPIRED). An open route can write any mandate status (ISS-RECHARGE-33, step 3 §6). Nothing tells the customer
   when the mandate ends (no message is listed on these transitions; actions §Customer has no such row).
2. **Plan ineligible this cycle:** the plan now running is under 28 days or not on the version-two offering, so there
   is no day-24 event (step 3 §1, branches). A reward free plan, a migration coupon, the free-trial carousel or a manual
   short recharge in between could change the last plan (step 2 §2 branches; actions §Customer "open plans"
   — PayG migration "assigns a coupon"). Whether the debit eligibility reads the last plan slice or the offering is for
   code to confirm.
3. **Day-24 event never fired:** the executor is outside the repos read, firing UNKNOWN (core §7.2, §9; life §Timeline
   event). Every plan slice cancels and reschedules the account's events (life §Timeline event ACTIVE → INACTIVE).
4. **Pre-debit notification failed:** the debit is "notify and debit"; a notification failure retries after an hour, up
   to three times (step 3 §3; term `AUTOPAY_NOTIFICATION_FAILURE`). What happens after the third failure is not stated;
   if the debit is then never presented, the bank shows nothing (`inferred`).
5. **PayG migration job:** a daily job acts on expired-autopay customers; on by code default, prod UNKNOWN (step 3 §5,
   §7). What it does to the plan or mandate is not described.

Why **no warning**:
6. Autopay customers skip the due reminder (the day-24 event schedules the debit and the day-7 lapse event instead —
   step 5 branches; life §Customer status). The generic pre-expiry messages depend on the same executor (3). Message
   texts are UNKNOWN — they may tell an autopay customer nothing is needed (actions §Customer "read reminders"). Pushes
   are dropped while the app is open (same row).
7. **The app shows no plan end, days left or autopay status/next debit date** (actions §Customer intro; the AutoPay row
   offers only stop). A stored customer status lags the truth (life §Customer status).
8. The failure path (failure text and messages) exists only for a **failed** debit (step 3 §2 "debit failed"); a debit
   that was never attempted has no message path at all.

Alternative explanation for "internet stopped" (step 8 opened for this): if the customer's plan still had days, a
missed ISP renewal can pause the connection (`Connection: ACTIVE → PAUSED`, `Customer access →
CAEO_STATE_BLOCKED_BY_SUPPLY`, step 8 §2). The autopay debit is due only 37 hours before the plan end, so before then a
bank app with nothing on it is normal. What a pause does to service is UNKNOWN (step 8 §3) and nothing tells the
customer about the CSP's ISP renewal (core §7.8).

### Q3 · What can change, and what can't?
- **Hard limit, cash-flow fit** (`00-CC` §5 test 1): any fix must not make the customer pay more or earlier than they
  chose; PayG remains the default (`02-ST` §3). Autopay is the customer's own opt-in; "Preserve opt-in choice"
  (`00-CC` §4).
- **`11-CUS` C1 One fact, one owner:** the payment gateway owns the mandate (step 3 §1); the customer backend's copy
  may interpret it, never redefine it. **C3 States say what is true now:** a copy reading ACTIVE while the gateway says
  otherwise breaks it. **§7 settled:** "Customers see what is happening and what to do about it" (allowed) vs "tell them
  they are at risk so they engage" (banned) — so the message states the fact and the action, not a risk label.
  **§8:** "Customers are surprised at exit — silence, not exit, is the failure."
- **`11-CUS` §9.3:** adding a new kind of mandate state (e.g. a real PAUSED) would be an architectural change → escalate.
  Recording an outcome of each scheduled debit is not a new kind of customer truth.
- **Can change:** reminder routing for autopay customers, the in-app display of plan end and autopay state, a mandate
  sync with the gateway, the restart route, whether new mandates can be created (step 3 §4 levers: "Mandate setup in
  the app — always off in the current app; Engineering, by app release").
- **A person decides** whether Wiom is keeping autopay at all (the app can't create mandates; a daily job migrates
  expired-autopay customers to PayG — step 3 §4, §5). That is a product position, not settled in the files read.

### Q4 · What else moves if I change it?
- A debit, when it happens, makes plan rows, moves every timeline event and sends *recharge paid* to the CSP platform
  (step 3 §2; step 4) → Customer access, the Renewal Validator's view of the customer entitlement, and whether the CSP
  is asked for an ISP renewal (step 6 proactive condition: customer entitlement end after the window end).
- The day-15 lapse check → netbox-recovery pickup and the deposit order (core §8 out to netbox-recovery; step 5),
  unchecked across workflows. A pickup revokes the mandate (life §Autopay mandate).
- Messages through the message orchestrator (core §3).
- Payment: autopay discount and coupons in the debit amount (step 3 §2 action 2); a double charge if a late debit
  lands after a manual recharge ("nothing interlocks", step 3 branches).

### Q5 · What is already broken or unknown nearby?
Hazards: ISS-RECHARGE-33 (an open route writes any mandate status; the timeline route checks no caller — must not treat
Autopay mandate as the gateway's truth, must not add money to timeline events without a caller check; steps 3, 5 §6);
ISS-RECHARGE-34 (a debit can also arrive as a recharge message and make a second plan — must not add a second autopay
intake, step 3 §6); ISS-RECHARGE-09 (the expiry poll route needs no token, step 5 §6). Also: "stop autopay" shows
success on a failure (actions); restart has no route; the queued-cancel event is never scheduled (term); plan ends of
autopay plans round to 11:30, shortening by up to ~12 hours (step 3 §3). Unknowns: executor; who still makes mandates
and how many exist; source text on autopay debits; the migration job (step 3 §7; step 5 §7).

### Q6 · How would we know it worked?
- Among customers with `Autopay mandate: ACTIVE` and a plan of 28+ days ending in the period: share with a debit
  attempt recorded; share with no attempt, split by reason (mandate state, plan ineligible, day-24 not fired,
  notification failed).
- Share of those with no attempt who received a "no autopay this time" message before the plan end, and the time from
  that message to a manual recharge.
- Lapses (day-15 lapse check firing) among mandate customers, per cycle — should fall.
- Mandate state mismatches between the customer backend copy and the gateway (daily sync count).
- Double charges (a debit plus a manual recharge in the same cycle) — must not rise.

### Q10 · Is this the right place to intervene?
The symptom shows at step 5 (internet stops, no warning), the failure is at step 3's gate, and the root is an
**information flow** gap (`10-ST` §2 "nobody reacts to something plainly visible in the data"): when the system already
knows, at the day-24 event, that no debit will happen, nothing tells the customer, and autopay customers are taken off
the reminder chain that would. A second lens is the missing **balancing loop** (`10-ST` §4): a mandate that ends at the
gateway is never reconciled or announced. Improving debit retries (a parameter) would not help a debit that was never
attempted. Removing autopay is a real option (Option B) given the app cannot create mandates, but it is a product
position for a person.

### Options
**Option A · Every autopay cycle ends in a told outcome (information flow at step 3 → 5).** At the day-24 decision the
customer backend records, per mandate customer, one of: debit scheduled / not scheduled (and why) / notification
failed / debit failed after retries. Any outcome other than "debited" puts the customer back on the ordinary pre-expiry
and due reminders, with a specific message ("Autopay will not renew your plan this time. Your plan ends on <date>.
Recharge to keep your internet." + recharge button), sent before the plan end. The app shows the plan end and, for
mandate customers, "Autopay on — next debit around <date>" or "Autopay is off".

**Option B · Retire autopay into PayG (removes a step).** Since no new mandates can be created and PayG plans never
autopay, move remaining mandate customers to the manual recharge path with full reminders, announce it, and stop
scheduling debits. Removes step 3 and its silent-failure modes; loses a convenience customers chose and the autopay
discount.

**Option C · Mandate truth from its owner (different place: the mandate lifecycle, not the debit).** A daily sync with
the payment gateway so the customer backend's copy matches the gateway's state; on any change away from ACTIVE, tell
the customer the same day what happened and what to do. Prevents the surprise days or weeks before the plan end.

**Option D · Hold service until the debit is attempted.** Extend days for autopay customers whose debit was never
attempted. Rejected as the main fix: grants unpaid days by default (courtesy as compensation, `11-CUS` P8), service
stop mechanism UNKNOWN, and it hides the failure.

### Recommendation: Option A, with Option C's gateway sync as its input; Option B escalated as a product question
**What changes.**
- **Information flow.** A told outcome for every autopay cycle, before the plan end, routed through the existing
  message orchestrator; autopay customers fall back onto the standard reminder chain whenever the debit is not
  confirmed. The app shows plan end and autopay state. The words describe what is happening and what to do — no risk
  label (`11-CUS` §7).
- **Rules.** "No confirmed debit by <lead time> → reminders as for a manual customer." A debit outcome is recorded per
  cycle (an event outcome, not a new mandate state — no architectural change).
- **Mandate truth (C).** The gateway's state is read daily; the customer backend copy follows it (`11-CUS` C1/C3); a
  revoked or expired mandate is announced when it happens.
- **Who does what.** The system tells the customer; the customer recharges by hand if needed; CX handles only those who
  call. No change to what the customer pays.
- **For this customer now:** the truthful answer is "Recharge now; autopay cannot be restarted in the app today; we will
  tell you before your plan ends if autopay is not going to run." Restarting autopay needs the restart route and opt-in,
  which depend on the Option B decision.

**Total cost and shifted burden (Q7).** Build: an outcome record at the day-24 decision, a fallback into existing
reminder events, message copy, two app fields, a daily gateway sync. Moderate; mostly reuses the existing timeline and
message orchestrator. Run: some more messages; a sync job. Burden removed from the customer (surprise outage, guessing)
and from CX (calls). Burden added: the timeline executor must actually fire — if it does not (core §9), this
fix inherits that weakness, so the outcome check should also run off the plan end, not only off the day-24 event.
Cash-flow fit holds: nothing charges earlier or more.

**Cases outside the normal path (Q8).**
- **Late debit after a manual recharge:** nothing interlocks today (step 3 branches); the duplicate refund only applies
  when the end is more than 20 days away. The design must cancel the scheduled debit when a manual recharge covers the
  cycle, or refund the second charge (a financial obligation, `11-CUS` §6).
- **Executor doesn't fire at all:** no day-24 decision, no message — the fallback must also key off the plan end
  (pre-expiry messages) and be monitored.
- **Gateway revokes after the debit was scheduled:** the debit fails → existing failure path; make sure it also triggers
  the told outcome.
- **Customer past day 15:** recharge rescues the connection (step 4); netbox-recovery owns the rest.
- **Internet stopped while the plan still had days (supply-side pause):** not an autopay problem; the customer is told
  nothing today (core §7.8). Route to service-task-to-resolution; out of scope for this fix.
- **Old app versions / pushes dropped while the app is open:** chat message as well as push.
- **Abuse:** the open mandate route (ISS-RECHARGE-33) can set ACTIVE falsely; the sync with the gateway corrects it.

**What else moves (Q4)** — more on-time recharges → fewer lapses and pickups (netbox-recovery, unchecked), more
customer entitlement past the ISP renewal window → more proactive ISP renewal tasks for CSPs (step 6).

**Issues it touches and how it avoids leaning on them (Q5).** It treats the gateway, not the customer backend copy, as
the mandate truth (ISS-RECHARGE-33); it adds no new autopay intake and no money to timeline events (ISS-RECHARGE-33/-34);
it does not rely on the expiry poll (ISS-RECHARGE-09).

### Known and assumed (Q9)
- **Known:** autopay runs only for 28+ day plans with an ACTIVE mandate on the version-two offering, off the day-24
  event; no message path exists for a debit never attempted; autopay customers skip the due reminder; restart has no
  route; the app cannot create mandates.
- **The assumption that could overturn it:** that **the customer's plan had actually ended** when the internet stopped.
  If the plan still had days, no debit was due yet (it runs 37 hours before the end), and the stop is a supply-side
  pause or a network fault — a different problem (step 8; service-task-to-resolution). Second: that the cause is
  Wiom-side and not the bank or gateway ending the mandate — that changes only which reason the message gives, not the
  design.
- **Data queries:**
  1. This customer: plan rows (latest end, slice lengths, offering version), Autopay mandate state and its last change
     with source, Timeline event rows for `CUSTOMER_TIMELINE_T24` and `CUSTOMER_START_AUTOPAY_PROCESS` this cycle and
     whether they fired, autopay results (`CUSTOMER_AUTOPAY_EVENTS`, `AUTOPAY_NOTIFICATION_FAILURE`), messages sent
     around the end; Connection state and Customer access at the time internet stopped; the ISP renewal window end.
  2. Across mandate customers, last 3 months: for each plan end, was a debit attempted? Split no-attempt cases by
     mandate state, plan length/offering, day-24 fired, notification failure.
  3. Mandate copy vs gateway state for all ACTIVE mandates (mismatch count).
  4. Mandate customers whose last plan was under 28 days, and what produced that plan (reward, migration, manual).
  5. Whether the PayG migration job ran in prod and what it changed.
  6. Lapses (day-15 lapse check) among mandate customers vs manual customers.

### Questions for a person; what implementation must confirm in code
- Person: is autopay being kept (and so should restart and opt-in be rebuilt), or retired into PayG (Option B)?
- Code: what happens after the third notification failure; whether eligibility reads the last slice or the offering;
  what the reminder texts say to autopay customers; what the migration job changes.

### FACTS RELIED ON
1. Autopay only for plans ≥28 days, version-two offering, mandate ACTIVE, off the day-24 event, 37 h before end — step
   3 §1, §3; life §Measures and clocks.
2. Current app always sends the opt-in off; mandates come from an older client or another caller — actions §Customer;
   life §Autopay mandate; step 3 §1.
3. Restart autopay has no route; error shown — actions §Customer; life §Timeline event.
4. Mandate ACTIVE → REVOKED/EXPIRED by customer, queued cancel + recharge, gateway, pickup — life §Autopay mandate.
5. Open route writes any mandate status (ISS-RECHARGE-33) — step 3 §6.
6. Notification failures retry hourly ×3; debit failures daily ×3 while unpaid — step 3 §3.
7. Failure text and messages only on a failed debit — step 3 §2.
8. Autopay customers: day-24 schedules debit and day-7 lapse event instead of the due reminder — step 5 branches; life
   §Customer status.
9. Pre-expiry messages 2 and 1 days, 4 h, at end — step 5 §2; term.
10. Timeline executor outside the repos; firing UNKNOWN — core §7.2, §9; life §Timeline event.
11. Pushes dropped while app open; message texts UNKNOWN — actions §Customer "read reminders".
12. App shows no plan end, days left or countdown — actions §Customer intro.
13. Banner "Live" on expiry day, "Net inactive" after — actions §Customer.
14. Manual recharge after the end starts now — step 2 §3.
15. Day-15 lapse check starts netbox recovery — step 5 §2.
16. Manual recharge and active mandate don't interlock; duplicate refund only if end >20 days away — step 3 branches.
17. Autopay plan ends round to 11:30 — step 3 §3.
18. What stops internet is UNKNOWN — step 5 §1, §3.
19. Missed ISP renewal can pause the connection; customer not told — step 8 §2; core §7.8.
20. PayG migration daily job for expired-autopay customers, prod UNKNOWN — step 3 §5, §7.

### Files read for P3
In addition to those listed for P1 and P2: step 3 (where it shows), step 5 (the timeline and lapse that drive it),
`11-CUS`, `14-P`; terminology rows for the timeline events and autopay (lines 20–45, 156). Step 8 was already read; I
reused it for the supply-side alternative.

---

## Files read (all problems)
- `context/02-workflow-context/USING-WORKFLOW-CONTEXT.md`
- `recharge-to-isp-renewal/00-core.md` (full), `01-actions.md` (full), `02-lifecycles.md` (§Customer status through
  §Measures and clocks, except §Reward, §Customer security deposit order, §Netbox, §Install verification, §Proof review,
  §Dominance choice), `RECHARGE-TO-ISP-RENEWAL-TERMINOLOGY.md` (grep and lines 20–45)
- Steps: 01, 02, 03, 04, 05, 06, 07, 08
- `00-global-context/00-Wiom-Company-Context.md`, `02-Wiom-Strategic-Tradeoffs.md`, `Wiom-Operational-Terminology.md`
  (grep only)
- `01-solution-context/10-Wiom-Systems-Thinking.md`, `11-Wiom-Customer-OS-Principles-WIP.md`,
  `12-Wiom-CSP-OS-Principles-WIP.md`, `13-CSP-Persona.md`, `14-Customer-Persona.md`, `15-Wiom-Evidence-Principles-WIP.md`
- `03-interdependence-context/README.md` (not built)
- Not opened: any `_maintainer/` in the workflow folder, any code, `_archive`, r1 files.
