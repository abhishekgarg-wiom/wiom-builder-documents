# service-task-to-resolution · round 2 · solver answers

Solver: solving agent, 2026-10-08. Folder: `context/02-workflow-context/service-task-to-resolution/` (DRAFT,
as of 2026-10-08). Interdependence context is **not built** (`03-interdependence-context/README.md`): every
effect across workflows below comes from core §8 only and is **unchecked**. No data access: data questions are
written as queries.

Reading order: guide → core (full) → router rows → `01-actions.md` (Customer, CSP owner, Technician, Wiom CX user,
Platform executor: read in full, 168 lines) → `02-lifecycles.md` (Service task, Assignment, Swap mirror, Restore
task, Restore urgency, System check result, Customer check result, Legacy service record, Netbox swap, Swap check
result, Netbox custody, Connection, Measures and clocks; skipped Chat session and Calling code) → steps → global
files for Q3/Q7/Q9/Q10.

---

## P1 · Technician waiting on a swap with no verdict, nothing to hand the customer

### Router used
Rows "A Netbox swap stuck in progress, and the CSP cannot resolve" and "A swap committed but the new Netbox does
not work, or self-attestation abuse" (core §5): actor CSP owner (and Technician, whose swap actions are "as for
the CSP owner"), lifecycles Swap mirror, Netbox swap, Swap check result; step 6. Added: step 3 (upstream: the
swap entry), step 4 (a committed swap is a resolution: its tail) and step 7 (the gap: what reaches the customer
afterwards; the customer's "calls back later" is a step 7 event). Read all four.

### Reporter's claims checked against the folder
| Claim | Folder says | Verdict |
|---|---|---|
| "The app has me waiting without telling me whether the new one is working" | After confirm: a 10-minute countdown, then status polled every 5 s; the first liveness check runs at 10 minutes, then every 5 minutes; any result but a yes shows "not verified" (01-actions CSP owner: confirm the swap; 02-lifecycles Swap check result; step 6 §2 action 4) | **True.** The app has nothing to show for the first 10 minutes because no check has run |
| "Whether the new one is actually working" | The check asks whether **the connection** pinged, not the new Netbox (step 6 §3 Liveness check; 01-actions retry row) | Partly: even a "verified" result is about the connection, not the device |
| "If this still isn't confirmed by the time I leave…" | At 20 minutes a still-PROVISIONAL swap commits anyway (automatic override) with no check; after three misses the CSP/Technician can self-attest; both resolve the service task and are recorded as system verified (step 6 §1 exits, §2 branches; ISS-SERVICE-07) | The swap **will** be recorded as done and the task resolved whether or not it works; leaving does not stop that |
| "Does that come back to me or to the CSP?" | Technician: "Nothing recorded" gained or lost (core §2). Quality OS scores the CSP through the quality verdict (core §7.7). Self-attestation stores the caller's CSP and never compares it (ISS-SERVICE-05). Bonus is CSP-only (Operational Terminology, Bonus) | Nothing in the code read lands on the Technician; any consequence lands on the CSP, and only through quality |
| "Nothing to hand the customer as proof" | The customer is never told the CSP resolved; the legacy record stays OPEN after a CSP-side resolution; no rating link; no swap message to anyone (core §7.10; 01-actions Customer: messages; step 4 §2 note; CSP pushes: "No push for … a swap") | **True.** No artefact of the swap reaches the customer or the Wiom CX team's Kapture view |

### Q1 · Where does it live?
- **Step 6 (Netbox swap), between Netbox swap: REQUESTED → PROVISIONAL and PROVISIONAL → COMMITTED** (step 6 §2
  diagram; 02-lifecycles Netbox swap).
- **Actor:** Technician, using "Technician's app: Netbox swap steps", which behave "as for the CSP owner"
  (01-actions Technician). Actions: CSP app: confirm the swap → countdown; retry the check; self-attest
  (01-actions CSP owner).
- **Records:** Netbox swap and Swap check result (Asset Custody OS); Swap mirror and Service task (Support
  Resolution OS); then the Legacy service record, which does not move (step 4 §1).
- **The second half lives in step 4/7:** what the customer is told (nothing) after the swap's commit resolves the
  task (step 4 §2; step 7 §1 branch "CSP resolved, legacy record still OPEN").

### Q2 · Why does it happen?
1. **Timer design, not a bug.** The first liveness check is armed at PROVISIONAL for 10 minutes, then every 5;
   the override at 20 minutes (prod config; 02-lifecycles Measures and clocks, "Liveness check and override"). The
   app can only count down; it has no result to show.
2. **The check measures the wrong thing for the Technician's question.** It reads the connection's ping, not the
   new Netbox (step 6 §3). A "not verified" can mean ping data not yet in (NO_DATA = "any other answer or an
   error", 02-lifecycles Swap check result), a dead upstream line, or a dead Netbox; the app shows all three the
   same.
3. **The escape is built in.** Three missed checks (which the CSP can force with retries) open self-attestation;
   20 minutes commits anyway. So "confirmed" in the system does not mean confirmed (step 6 §2 branches; ISS-SERVICE-07).
4. **A swap is a resolution** (core §7.8): commit resolves the service task immediately (02-lifecycles Service
   task: ASSIGNED, ESCALATED → RESOLVED on swap committed, "No status guard").
5. **Information gaps on both sides** (core §7.10): no swap push, no customer message on a CSP-side resolution, the
   legacy record stays OPEN, and Kapture shows none of the service-task state (01-actions Wiom CX user, panel
   note). So nothing exists that the customer could later point to, and the Wiom CX team could not see a swap
   happened.
6. **Accountability is undefined at the person level**: Technician gains/loses nothing (core §2); the override
   actor is not trustworthy (ISS-SERVICE-05: "must not treat the override actor as accountable").

### Q3 · What can change, and what can't?
- **Can change:** timer settings (deploy settings, step 6 §4); whether a swap is itself a resolution (code change,
  step 6 §4 "Swap resolves the task"); what the apps and customer are told (app release, messages).
- **Can't / binding:**
  - Customer OS principles §9 binds; the decision turns on **C3 States say what is true now** and the settled
    question **"The ticket is closed, so it is fixed. No. Closure by any operational actor is not evidence of
    restoration. Sustained healthy readings are."** (11 §7). Today a self-attested or automatic commit records
    "resolved, system verified": that fails C3.
  - Settled: **"Auto-confirm … if they do not reply. No."** (11 §7) — silence must not become resolution, which
    rules out simply keeping the 20-minute override as a resolution.
  - CSP OS gate (12 §2, §11.1): test 4 **Standing** and constraint **S1 "Never left looking small"** — the
    Technician (acting for the CSP) standing in front of the customer with nothing to say is exactly S1. CSP
    persona §6.2 / "the one that governs": give him something to say and something to show; must never claim
    something the system has not done.
  - Company context §5: tests 1 and 3 not strained; test 5 (automation) favours a system check over a person's
    word; Strategic tradeoff 2: the customer belongs to Wiom, so the proof the customer receives should come from
    Wiom, not from the CSP (and not be a CSP-written note).
  - The Technician is a CSP worker, not Wiom's (Operational Terminology structural rule): a design must not make
    the Technician personally accountable to Wiom; accountability goes to the CSP.

### Q4 · What else moves if I change it?
- **Custody of two Netboxes** moves at commit: old → RETRIEVAL_PENDING (hand-back clock starts, netbox-recovery
  loss/write-off rules), new → DEPLOYED (02-lifecycles Netbox custody; step 6 §3 Custody). Any change to *when*
  commit happens moves the hand-back clock — netbox-recovery, unchecked (core §8 Shared row).
- **Quality OS:** the commit sends the quality signal with the turnaround flag and updates the connection's
  Netbox type (02-lifecycles Netbox swap, PROVISIONAL → COMMITTED "Also moves"). Delaying resolution moves the
  CSP's resolution timeliness and long-open (core §7.7).
- **TAS:** restore task COMPLETED, push to the CSP and every Technician (step 4 §2).
- **Legacy record / customer:** nothing moves today; adding a customer message is a new link from Support
  Resolution OS (or Asset Custody OS) to the legacy system or message orchestrator, which does not exist (step 4
  §4 "Resolution message to the legacy system: None today").
- **Customer compensation** follows the legacy record, not the service task (step 7 §3) — untouched unless the
  legacy record is moved.
- Cross-workflow: netbox-recovery (hand-back, deactivation mid-swap), netbox-stock-order / carry-fee
  (new Netbox), quality-compliance-ladder / bonus (core §8). **Unchecked.**

### Q5 · What's already broken or unknown nearby?
- Hazards (step 6 §6): **ISS-SERVICE-05** (no ownership checks; override actor not accountable),
  **ISS-SERVICE-04** (a late commit re-resolves closed/unresolvable tasks and resends the quality signal),
  **ISS-SERVICE-06** ("device replaced" written before checks), **ISS-SERVICE-42** (custody wrong after a failed
  post-provisional swap), **ISS-SERVICE-07** (overrides recorded as system verified). Step 4 §6:
  **ISS-SERVICE-01** (resolution on the CSP's word).
- Unknowns: swap flag prod value (step 6 §7); how often the automatic override commits against verified commits
  (step 6 §7); what the connection check service checks and how often it answers (step 4 §7); whether anything
  tells the legacy record when a CSP resolves (core §9).
- **How the recommendation avoids leaning on them:** it never reads the commit reason, the "device replaced"
  resolution type or the override actor as evidence (avoids -05/-06/-07); it takes the resolution evidence from a
  positive connection reading only; it does not depend on the service task's status after a swap being reliable
  (-04) — the customer message is keyed to the swap record, sent once per swap; it does not touch custody timing
  (-42 stays as is).

### Q10 · Is this the right place to intervene?
- The symptom shows at step 6's wait, but the root is **step 4's rule "a swap is a resolution" plus "resolution is
  the CSP's word"** (core §7.2, §7.8) and **core §7.10's information gap**. Improving the wait (faster checks)
  only shortens the time the Technician is uncertain; it does not answer "what if it never confirms" or "what do I
  hand the customer".
- Removing a step works better here: **remove the Technician's need to be present for verification**. The
  Technician's job ends when the physical swap and the remote mapping succeed (PROVISIONAL); verification is the
  system's job and the customer is told the result by Wiom.
- Leverage points (10 §2): "someone acts against their own interest / nobody reacts to what is visible" →
  **Information flows** (who sees the swap and its result) and **Rules** (what counts as resolved). Not a
  parameter problem: shrinking 10/20 minutes leaves the same structure.

### Options
| # | Option | Kind | What changes | Weakness |
|---|---|---|---|---|
| A | **Faster, clearer wait** | Parameter + information | Shorter first-check delay and cadence (deploy settings, step 6 §4); app shows plainly what is being checked, the next check time, and that 20 minutes commits anyway | Still no proof for the customer; override still records "resolved, verified" (C3 fails); does not answer "what if it never confirms" |
| B | **Split "swap done" from "internet back" (recommended)** | Removes a step (Technician on-site verification wait) and changes the rule "a swap is a resolution" | The Technician's swap ends at a successful remote swap; the service task resolves only on a positive connection reading; overrides no longer resolve; Wiom tells the customer and the CSP the outcome | Needs a resolution check owned by the system after the swap; a task can stay open longer (CSP quality exposure) |
| C | **Customer confirms after close** (different place: step 7) | Information flow at step 7 | After any swap-driven resolution, Wiom messages the customer "Netbox replaced at <time>; working?" with a one-tap reopen tied to the service task; the message itself is the customer's proof | Leaves C3 failing (task still resolved on override); depends on the customer replying; the reopen path today goes through the legacy record, which stays OPEN after a CSP resolve (step 7 §1) |
| D | **On-site pre-check before swap** (different place: step 3) | Rule | Require a reading on the old Netbox before a swap is allowed, so swaps happen only where the Netbox is the fault | Doesn't address the Technician's wait or proof; adds a step |

### Recommendation: B, with C's customer message as its information half
**Rules and states (conceptual, not code):**
1. **The Technician's part ends at "swap done".** When the remote router service has moved the connection to
   the new Netbox (Netbox swap: REQUESTED → PROVISIONAL), the app tells the Technician in plain words: *"Netbox
   swapped. Wiom is now checking the internet; the CSP and the customer will be told. You can leave."* No
   countdown to stand through, and no self-attest button presented as a step he must take.
2. **A swap is no longer a resolution by itself.** The service task resolves on the swap only when a liveness
   check answers yes (today's *verified* commit). Self-attestation and the automatic override may still commit
   custody (the device really was swapped — keeps netbox-recovery's hand-back unchanged), but they **do not
   resolve the service task** and are not recorded as verified. This is a rule change in Support Resolution OS
   (step 6 §4 "Swap resolves the task"), not a new state on the swap.
3. **Checks keep running after the Technician leaves**, on the system's clock, until a yes or the end of a
   verification window (a setting; value to be set by the owner, not here). A yes → service task resolved, with
   the turnaround time taken from the **system-recorded swap time** (PROVISIONAL), so check latency is not charged
   to the CSP (CSP OS P4 "Risk follows control"). This time is recorded by Asset Custody OS, not supplied by a
   caller, so it does not extend ISS-SERVICE-03's external-time path.
4. **No yes by the window's end** → the task stays open with the CSP, its card reading *"Netbox swapped — internet
   not confirmed"*; the CSP gets a push (none exists for swaps today, 01-actions CSP owner pushes). Silence never
   resolves (11 §7).
5. **Wiom tells the customer** at two moments: at swap done (*"Your Netbox was replaced at <time> by <CSP>; we are
   checking your internet"*) and at the outcome (*"Your internet is back"* or *"We could not confirm your internet
   yet; <CSP> still has your request"*). This message, keyed to the swap record, is the customer's proof; it also
   gives the Wiom CX team something to see (today Kapture shows nothing of the swap, 01-actions Wiom CX panel note).
   Whether it is written to the legacy record (which would also unlock the rating link and compensation, step 7)
   is a decision for a person — see questions.
6. **Who carries it, said plainly to the Technician:** nothing is recorded against the Technician; the task stays
   the CSP's. (Today that is already true, core §2; the app just never says it.)

**Q7 · Total cost and shifted burden.** Build: a rule change in Support Resolution OS (stop override-commits
resolving), a post-swap check continuation (Asset Custody OS today stops checking after commit: "Checks after a
commit or failure do nothing", 02-lifecycles Swap check result — so either Asset Custody keeps checking post-commit
for resolution purposes, or Support Resolution OS runs its connection check, which exists for the no-internet
subtypes, step 4 §3), app copy for both apps, one CSP push, a customer message path that does not exist today.
Moderate. Running cost: automated, no people (passes company test 5; tradeoff 9). **Shifted burden:** the
Technician's idle on-site wait goes away; some CSPs will see more tasks staying open (the ones that today
override-commit on a dead connection) — that is honest exposure, but it moves quality risk onto the CSP for
connections that don't ping for reasons outside the CSP's control (customer switches the Netbox off; upstream
ping-data gaps). The window and NO_DATA handling must stop that (P4). Wiom CX may get fewer "still down" calls
with no record behind them.

**Q8 · Outside the normal path, and who handles it.**
- *Customer powers the Netbox off after the Technician leaves* → NO_DATA, not NOT_CONFIRMED; must not be scored
  as a failed fix. Handling: CSP keeps the task; the customer message asks them to keep it on; who adjudicates
  NO_DATA at window end is a question for a person.
- *Upstream/ISP line is the fault, not the Netbox* → no ping, task stays open with the CSP, which is right: the
  line is the CSP's domain (12 P4 second paragraph).
- *Remote swap fails* → unchanged: Netbox swap: REQUESTED → FAILED, back to step 3 (step 6 §1). The Technician is
  told "swap failed, task still with <CSP>" (ties to P3).
- *Deactivation starts mid-swap* → unchanged; ISS-SERVICE-42 untouched; the customer message must not be sent on a
  FAILED swap.
- *Abuse: swapping a working Netbox to close tasks* → no longer resolves without a reading; fewer incentives to
  self-attest. Ownership gaps (ISS-SERVICE-05) remain for implementation.
- *Late commit after the task closed some other way* (ISS-SERVICE-04) → the customer message is keyed to the swap
  and sent once; it must not reopen or re-resolve.
- *Asset Custody refuses the request* (mirror stuck REQUESTED, step 6 §2 branch) → no swap done, so no "you can
  leave" screen; the app must say the swap did not start.

### Known and assumed (Q9)
- **Known (folder):** timers, commit reasons, the check reads the connection, no customer message, no swap push,
  overrides recorded as verified.
- **Assumed — the one that could overturn B:** *that the connection-ping reading is a timely and reliable signal
  that service is back.* If ping data is often missing or late (NO_DATA common on working connections), gating
  resolution on it leaves many genuinely fixed tasks open and charges the CSP for a measurement gap — then A + C
  (better information, customer confirmation) is the better design and the rule change waits for a better signal.
- **Also assumed:** the swap flag is on in prod at least for some CSPs (unknown, step 6 §7; the reporter's
  experience suggests yes).
- **Data queries** (no metric identifiers exist in the folder; the implementation stage names them per evidence
  rule 15 §4.1):
  1. Swap records by commit reason (`VL_VALIDATED`, `CSP_OVERRIDE`, `AUTO_OVERRIDE`), weekly, by CSP: share of
     overrides. (Settles step 6 §7 unknown.)
  2. For PROVISIONAL swaps: distribution of time to first CONFIRMED; share of swaps whose checks are NO_DATA vs
     NOT_CONFIRMED before commit.
  3. For override-committed swaps: did the connection ping in the 1/6/24 hours after commit? (Override on a
     working connection vs a dead one.)
  4. Reopens (new service task linked as a reopen, 02-lifecycles Service task (new) → INTAKE) within the reopen
     window, by the prior task's commit reason.
  5. Legacy records still OPEN N days after a swap-resolved service task (step 7 §7 unknown).
  6. Kapture/helpline contacts for the same connection within 48 hours of a swap.
- **How we'd know it worked (Q6):** override share of resolutions falls to near zero; reopen rate after
  swap-resolved tasks falls; median time a Technician spends between confirm and leaving falls; customer contacts
  after a swap with no record fall; CSP long-open on swap tasks does not rise for connections that later ping.

### Questions for a person
1. Should the swap's customer message also resolve the **legacy record** (unlocking rating and compensation), or
   stay a message only? That joins two records nothing reconciles today (core §7.1) — architectural (11 §9.3).
2. What happens to a swap task with NO_DATA at the end of the verification window — and who decides?
3. Is the Technician's app copy owned by the CSP side or Wiom? (The Technician works for the CSP.)

### What the implementation stage must confirm in code
- Whether Asset Custody OS can keep checking after commit, or Support Resolution OS's connection check should run
  post-swap; the swap flag's live value; how the apps render PROVISIONAL today; the commit-reason field; whether
  removing override-resolution breaks netbox-recovery's hand-back start (custody still commits — confirm).

### FACTS RELIED ON (P1)
| Fact | Source |
|---|---|
| First liveness check at 10 min, then every 5; three retries; override at 20 min (prod config) | 02-lifecycles Measures and clocks; Netbox swap REQUESTED → PROVISIONAL |
| App shows countdown, polls every 5 s; "not verified" on any value but yes | 01-actions CSP owner: confirm the swap; 02-lifecycles Swap check result |
| The check reads the connection's ping, not the new Netbox | step 6 §3; 01-actions retry row |
| Self-attest after three misses or 20 min; caller's CSP stored, never compared | 01-actions self-attest; 02-lifecycles Netbox swap; ISS-SERVICE-05 |
| Automatic override commits with no check | step 6 §2 branches |
| Overrides recorded as system verified | step 6 §6 ISS-SERVICE-07; step 4 §3 Labels |
| Commit resolves the service task, no status guard; quality signal sent | 02-lifecycles Service task ASSIGNED, ESCALATED → RESOLVED (swap committed) |
| Custody moves only at commit (old RETRIEVAL_PENDING, new DEPLOYED) | step 6 §3; 02-lifecycles Netbox custody |
| Checks after commit or failure do nothing | 02-lifecycles Swap check result, "Stays in step by" |
| No push for a swap; no customer message on CSP resolve; legacy record stays OPEN | 01-actions CSP owner Pushes, Customer Messages; step 4 §2 |
| Kapture shows nothing of service/restore task | 01-actions Wiom CX user panel note |
| Technician gains/loses nothing recorded; money only via CSP quality | core §2, §7.7 |
| Remote swap fail → FAILED, back to step 3; Asset Custody refusal leaves mirror REQUESTED | step 6 §1, §2 branches; 02-lifecycles Swap mirror |
| Support Resolution OS connection check runs only for two no-internet subtypes | step 4 §3 |
| Resolution message to legacy system: none today | step 4 §4 |
| Swap flag prod value UNKNOWN | step 6 §4, §7 |

### Files read (P1)
Guide; core (full); 01-actions (full); 02-lifecycles (sections listed above); steps 03, 04, 06, 07; global:
00-Wiom-Company-Context, 02-Wiom-Strategic-Tradeoffs, 10-Wiom-Systems-Thinking, 11-Customer-OS-Principles,
12-CSP-OS-Principles, 13-CSP-Persona, 14-Customer-Persona, 15-Evidence-Principles; Wiom-Operational-Terminology
(grep: Technician, Bonus, Entitlement extension, Wiom Ops user); folder terminology (grep: swap, scheduler terms).

---

## P2 · CSP scored on turnaround time it says it never had (customer unreachable)

### Router used
Row "A CSP's quality verdict, breach count or bonus moved by service tasks" (core §5): actor CSP owner, lifecycle
Service task, steps 4 and 5. Added: step 3 (upstream: where contact with the customer happens), step 2 (where the
deadline is set and the breach timer armed — needed to answer "when does the clock start"), step 7 (the
reporter's entitlement-extension question; router row "The customer was promised extra days" points there).
Measures and clocks in 02-lifecycles for the quality metrics.

### Reporter's claims checked against the folder
| Claim | Folder says | Verdict |
|---|---|---|
| Missed TAT "between being assigned to me and getting resolved" | The deadline runs from intake/classification plus the subtype's window; CLASSIFIED → ASSIGNED happens in the same request, so in practice assignment time (02-lifecycles Service task (new) → INTAKE … CLASSIFIED → ASSIGNED; Measures and clocks "Deadline"). 4 **working** hours (11:00–21:00 India time) for no-internet subtypes, 24 calendar hours for most others (prod config) | Broadly **true** |
| "Nobody at the house would answer for the visit slot" | No visit slot exists in this workflow. The customer is never told who is coming or when (core §7.10; 01-actions Customer, create the record "Nothing says who will come or when"). Contact is the CSP's own phone call (masked only when the IVR flag is on — off in prod config except a test cohort — else the direct number) (01-actions CSP owner: call the customer; step 3 §3 Calls) | The "slot" is arranged informally by the CSP; the system knows nothing of it |
| "Nobody has shown me which contact attempts were counted before the clock ran out" | **No contact attempt counts for anything.** No state, pause or exception exists for an unreachable customer; the clock is intake + window and stops only at resolution (02-lifecycles Service task table; Measures and clocks). Even TAS's first-response stamp never leaves TAS (step 3 §3) | **None were counted — there is nothing to count them into.** |
| "My quality tier band dropped and my bonus is smaller" | A breach sends a TAT breach signal to Quality OS at the deadline (step 5 §3); resolution timeliness (share within turnaround time over resolved plus open-breached) and long-open (unresolved at 48 h) are two of the four metrics in the quality verdict, which sets bonus eligibility (02-lifecycles Measures and clocks; core §7.7). The CSP sees no earnings or quality impact on the task (01-actions CSP owner: open the restore task) | Mechanism **true**; the folder does not describe tier bands themselves (Operational Terminology: bonus tied to the quality tier band; band names not recorded, §10 item 7) |
| "If an entitlement extension went out because of the delay, does that cost sit against me?" | No payout or charge per service task; money flows only through quality (core §7.7; step 4 §3). Customer compensation follows the **legacy record**, not the service task; the customer backend's plan-extension call is commented out (adds no days); the legacy system has its own extension path, prod use UNKNOWN (step 7 §3, §7). A CSP's Resolve does not move the legacy record, so compensation only fires on a Kapture-resolved record (step 4 §1) | **No direct cost against the CSP in the code read.** Indirect: a Kapture-resolved record brings a rating link, and the rating feeds the CSP's customer-rating metric (step 7 §3) |

### Q1 · Where does it live?
- **Step 3 (CSP works the task)**, actions *CSP app: call the customer* / *Technician's app: call the customer*
  (01-actions CSP owner, Technician) — the contact that the system does not see.
- **Step 5 §3 TAT breach signal** and **step 4 turnaround flag**, on the **Service task** (Support Resolution OS)
  — the deadline set at step 2 and judged at step 4/5.
- **Quality OS's resolution ledger** (step 4 §2, `QO->>QO: resolution ledger row`), feeding the quality verdict →
  bonus eligibility (Compensation OS), outside this folder (core §8 Out row: quality-compliance-ladder,
  bonus-qualification-window, earnings-cycle-payout).
- Information side: *CSP app: open the restore task* shows no quality impact (01-actions CSP owner).

### Q2 · Why does it happen?
1. **One clock, no exceptions.** The deadline is fixed at classification; nothing pauses it. The only states are
   ASSIGNED/ESCALATED → RESOLVED/UNRESOLVABLE (02-lifecycles Service task). There is no "waiting on customer"
   concept, and the only verification-with-customer path (PENDING_VERIFICATION) has no caller (step 4 §2 branch
   "Customer verification").
2. **Customer availability is never established by the system.** The customer is not told who is coming or when
   (core §7.10), so the CSP has to find the customer by phone. The system does not record those calls unless they
   go through the IVR service (flag off in prod config); the customer's raw number reaches the apps anyway
   (ISS-SERVICE-10), so direct calls leave no trace.
3. **Breach is final at the deadline.** The breach signal goes once, at the deadline, if the task is still open
   with a CSP executor (step 5 §3); an open-breached task already counts in the timeliness denominator
   (02-lifecycles Measures and clocks), and past 48 hours it also counts as long-open.
4. **Information flow to the CSP is absent.** No push for a breach (01-actions CSP owner: Pushes), no quality impact
   on the card. The CSP learns of it only as a moved verdict/bonus.
5. **The rule can't distinguish "slow CSP" from "unreachable customer"** — and the existing escape that could
   (TAS's unresolved close with ten reasons → UNRESOLVABLE) exists only for three direct-close subtypes and no live
   app sends it (step 4 §2 branches; 02-lifecycles Restore task → CANCELLED, direct close as unresolved).

### Q3 · What can change, and what can't?
- **CSP OS principles (12 §11 binds):** this turns on **P4 "Risk follows control"** — "A CSP carries what they
  control — … a quick response. A design that moves exposure onto a CSP for something they cannot influence has
  broken this". Customer availability is not in the CSP's control. And **P8 "They see their own work"** — the CSP
  must see enough to correct themselves and trust the system is fair. Gate test 4 **Standing** / E1: a verdict
  that moves with no visible cause fails.
- **Customer OS principles (11 §9 binds):** **C4 "Attribution comes from evidence"** — "a person's judgement alone
  cannot create attribution. Unknown defaults to treating the customer as blameless". So the CSP's word "the
  customer didn't answer" cannot by itself stop the clock. **11 §6 "Check what we owed first"**: we never told the
  customer who was coming or when; their non-answer may be a response to something we didn't do.
- **Settled:** "Auto-confirm the slot if they do not reply. No." (11 §7); "One bad outage, cut their work now. No…
  patterns are read weekly" (12 §8; P6). **Settled: "This one is good, can we make an exception. No."** (12 §8) —
  so no case-by-case Ops waiver of breaches; if fairness needs discretion, the rule is wrong (12 §11.4).
- **Hard limits:** company tests 1 and 3 untouched. Tradeoff 7 (neutral rules) — any fix applies to every CSP.
  Tradeoff 9 — no manual review queue for disputed breaches.
- **Architectural:** a new state or clock-pause condition on the service task is a change to "what counts as a
  state" → escalate (11 §4, §9.3). The pause threshold is a setting (11 §4); state none here.

### Q4 · What else moves if I change it?
- **Quality OS:** turnaround flag and breach signal feed resolution timeliness and long-open (core §8 Out row) →
  quality verdict → bonus eligibility in Compensation OS. Changing the clock changes every CSP's verdict inputs.
  Cross-workflow, **unchecked**.
- **The TAT breach timer** runs on the callback scheduler (on in prod) and fires once at the deadline (step 5 §3,
  02-lifecycles Measures and clocks); a pause would need it re-armed. The escalation timers on the task scheduler
  (off in prod config) would also need to honour a pause if ever turned on.
- **Restore task** deadline is a copy (02-lifecycles Restore task (new) → PENDING_ACCEPTANCE "Copies the
  deadline"); urgency timers and the 30-minute warning push key off it (Measures and clocks). They must follow.
- **Customer side:** the customer-facing turnaround time on the legacy record is separate (4/24 h, Measures and
  clocks) and drives the TAT breach message and compensation hours (step 7 §3). Pausing the service-task clock does
  not move the legacy clock — the two records are unreconciled (core §7.1).
- **Customer compensation:** follows legacy record creation-to-resolution hours (step 7 §3); not tied to the CSP.
- **IVR service:** any design using system-logged calls depends on the IVR connection flag (off in prod config) and
  on calling-code allocation (caller UNKNOWN, step 2 §7).

### Q5 · What's already broken or unknown nearby?
- **ISS-SERVICE-01** (resolution on the CSP's word; must not pay, reward or score on RESOLVED without a real gate,
  step 4 §6) — any pause on the CSP's word repeats this.
- **ISS-SERVICE-03** (Kapture closure scores on a caller-supplied time; must not extend the external-time path).
- **ISS-SERVICE-10** (raw customer number reaches apps; must not assume masked calling hides numbers) — so call logs
  cover only calls the CSP chooses to route through IVR.
- **ISS-SERVICE-02** (timer routes accept any caller; must not depend on escalation timers being genuine).
- **ISS-SERVICE-08** (gateway's restore reads trust a path CSP id).
- Unknowns: live first-response/deadline settings; IVR cohort size (step 3 §7); restore urgency timers in prod
  (step 3 §7); which compensation path runs in prod (step 7 §7).
- **How the recommendation avoids them:** evidence for the pause comes only from system-originated contact (Wiom's
  own message to the customer and its delivery/response), not from the CSP's assertion (-01) and not from any
  caller-supplied time (-03); it does not depend on masked calling being the only channel (-10); it does not rely
  on the task scheduler (-02), only on the callback scheduler that is on.

### Q10 · Is this the right place to intervene?
- The symptom shows at step 4/5 (the score), but the cause is **upstream, at step 2/3: nobody establishes when the
  customer can be visited**, so the CSP carries the search. Fixing the score (waivers, disputes) treats the
  symptom and needs discretion (12 §11.4 says that marks a wrong rule).
- Better: **remove the CSP's need to find the customer** by having Wiom ask the customer when the task is created
  (core §7.10's gap "the customer is never told who is coming, when"), and let the customer's own answer — or their
  silence to Wiom's message — set the clock fairly.
- Leverage (10 §2): "Everyone is following the rules and the outcome is still wrong" → **Rules** (what the clock
  measures) and **Information flows** (customer told who/when; CSP sees what was scored).

### Options
| # | Option | Kind | What changes | Weakness |
|---|---|---|---|---|
| A | **Show the CSP what was scored** | Information | Each restore task shows its deadline, whether it was within turnaround time, and that it counts in the quality verdict; plus a breach push | Fair visibility, but the rule is still unfair (P4) |
| B | **CSP-declared "customer unreachable" with call evidence** | Rule at step 3/4 | CSP marks unreachable; masked-call logs required; clock pauses | Evidence only from IVR (off in prod); CSP's word otherwise (ISS-SERVICE-01; C4); invites gaming |
| C | **Wiom fixes the visit window with the customer (recommended)** | Different place (step 2/3) + rule | At task creation Wiom tells the customer who will come and asks for a window; the deadline counts against the customer's chosen window, and pauses while a Wiom message to the customer goes unanswered | New state/condition (architectural); needs a customer messaging path from Support Resolution OS |
| D | **Remove TAT from quality for service tasks; score on reopens/ratings** | Removes a step (the breach signal) | Quality reads fix outcomes, not time | Throws away a real speed signal customers care about; reopens today are scored as new faults (02-lifecycles Measures and clocks) |
| E | **Ops review of disputed breaches** | People | Manual waiver | Fails 12 §8 "make an exception — No", 12 §11.4, tradeoff 9 |

### Recommendation: C, with A as its information half
**Rules, states, information, money (conceptual):**
1. **Wiom contacts the customer at service-task creation** (customer app chat/push — the existing message channel
   of the customer side, 01-actions Customer: Messages): *"<CSP> will fix your internet. When can someone visit?"*
   with a small set of windows, today included. This closes the core §7.10 gap and makes availability a fact Wiom
   owns (C1 one owner).
2. **The turnaround clock counts against the customer's chosen window**: if the customer picks a later window, the
   deadline runs from that window's start (risk follows control, P4; the customer's choice carries its own
   consequence, 11 P3 — they are not penalised either, they just get the time they chose).
3. **"Waiting on the customer" condition**: while Wiom's message is unanswered, and after a second Wiom attempt, the
   clock is paused and the task is shown to the CSP as *"Waiting for the customer to choose a time"*. Evidence is
   Wiom's own sent/unanswered record — not the CSP's word (avoids ISS-SERVICE-01; satisfies C4: the customer is not
   blamed; the CSP is not charged; the case is simply waiting). Pause has a cap (a setting, not set here); at the
   cap, the case closes cleanly as unresolvable-for-now with the customer told, or goes to a named Wiom owner —
   **a person decides which** (11 §7 "Write it off, we cannot reach them — No… exhaust the automated attempt, the
   manual attempt and an alternative route first").
4. **CSP contact attempts:** masked calls (where the IVR flag allows) are shown on the task timeline as evidence for
   the CSP, but **do not by themselves pause the clock** — they are the CSP's attempts, not attribution.
5. **The CSP sees, per task** (A): the deadline, the window the customer chose, any pause and why, and whether the
   task counted as within turnaround time. Plain words, no ranks or bands (12 §10). A breach push replaces silence.
6. **Money:** no change to how the quality verdict sets bonus eligibility; only the inputs become fair. Tell the CSP
   plainly that customer compensation is not charged to them (true per code read: core §7.7, step 7 §3). Whether
   compensation hours should exclude the customer's own waiting period is a customer-side question (11 C2/P2) for a
   person — the two clocks are on different records.

**Q7 · Total cost and shifted burden.** Build: a customer message and reply path tied to the service task (does not
exist: Support Resolution OS sends nothing to the customer today); a pause condition on the service task and its
copies (restore task deadline, breach timer, urgency timers); CSP app copy; one push. Significant — it's a new
condition on the main lifecycle, so architectural review (11 §9.3). Running: automated. **Shifted burden:** from
the CSP (chasing by phone, carrying the breach) to the system (asking the customer) and to the customer (one tap to
pick a time — low, and it answers their own question "who is coming, when", 14 §4 Q4). Wiom Ops/CX: none if the cap
rule closes cleanly; some if a person-owned queue is chosen at the cap.

**Q8 · Outside the normal path, and who handles it.**
- *Customer has no app / old app version below the chat gate* (01-actions Customer, report row) → message falls
  back to SMS/IVR; if none reaches them, the pause is not evidenced — clock runs (customer blameless, C4), CSP
  exposure remains; name it.
- *Customer picks a window, then isn't home* → the CSP's at-door evidence (masked call at the window, location)
  is the CSP's claim; a second Wiom message re-asks; no automatic pause on the CSP's word.
- *Gaming:* a CSP who tells the customer to ignore Wiom's message to buy time → pause is capped and the customer's
  silence is visible weekly (12 P6 pattern reading).
- *Area outage* (core §8 outage-flow: no gate reads an outage) → many customers asked for windows for a fault no
  visit fixes; out of scope, flag it.
- *Reopens* get their own deadline (step 7 §3) → same rule applies per task.
- *Platform-executor tasks* are excluded from timeliness already (Measures and clocks).

### Known and assumed (Q9)
- **Known:** no pause exists; contact attempts are not recorded outside IVR; breach and long-open feed the verdict;
  no per-task money; compensation follows the legacy record.
- **Assumed — the one that could overturn C:** *that customer unavailability is a material share of this CSP's
  (and CSPs' generally) breaches.* If breaches are mostly tasks the CSP opened late or never touched, the clock is
  fair and the right answer is A only (visibility), with no new state. The reporter's claim is one CSP's account
  (evidence principles 15 §4.4: separate observation from explanation).
- **Data queries:**
  1. For this CSP's breached service tasks this cycle: intake time, restore-task first action time (TAS's
     first-response stamp, step 3 §3), resolver, resolution time, and any IVR call logs per task (IVR service data).
  2. Estate-wide: share of breached tasks where the first CSP action came within the first part of the window vs
     late — "slow to start" vs "started, then stuck".
  3. Breached tasks with ≥1 masked call before the deadline that went unanswered (IVR call disposition), among the
     IVR cohort.
  4. Customer chat/Kapture contacts during the open period of breached tasks (was the customer reachable by Wiom
     while "unreachable" to the CSP?).
  5. Legacy records with a compensation/apology for the same customer within the cycle, joined to the CSP (to
     confirm no CSP charge in prod).
  6. This CSP's resolution-timeliness and long-open inputs over the last cycles, weekly (12 P6; 15 §3 check the
     denominator first — "at least N due" means a low-volume CSP can flip on three tasks).
- **How we'd know it worked (Q6):** share of breaches on tasks with an unanswered Wiom availability message
  (should go to near zero as paused); CSP disputes/support contacts about breaches fall; customer-reported "nobody
  came" falls; median intake-to-visit time does not rise.

### Questions for a person
1. Is a "waiting on the customer" pause on the service-task clock acceptable as a new kind of state? (Architectural,
   11 §9.3.)
2. At the pause cap: close cleanly as unresolvable with the customer told, or hand to a named Wiom owner?
3. Should compensation hours (legacy record) exclude a customer-chosen later window?
4. What does the CSP see about the quality tier band? (Band names unrecorded, Operational Terminology §10 item 7.)

### What the implementation stage must confirm in code
- Quality OS's exact metric definitions and whether it reads the breach signal or recomputes; the live pass marks;
  whether UNRESOLVABLE tasks are scored; whether TAS's ten unresolved-close reasons include customer-unreachable
  (a possible precedent); the customer messaging path from Support Resolution OS; IVR call-log availability.

### FACTS RELIED ON (P2)
| Fact | Source |
|---|---|
| Deadline = classification + subtype window; 4 working hours (11:00–21:00) for no-internet, 24 h for most others | 02-lifecycles Measures and clocks "Deadline"; step 2 §3 |
| CLASSIFIED → ASSIGNED in the same request; timers armed then | 02-lifecycles Service task; step 2 §2 |
| No pause/waiting state; PENDING_VERIFICATION has no caller | 02-lifecycles Service task table; step 4 §2 branches |
| TAT breach signal once at deadline, seven pairs, CSP executor; callback scheduler on in prod | step 5 §3; 02-lifecycles Measures and clocks |
| Timeliness = within-TAT over resolved + open-breached; long-open at 48 h; 2 of 4 verdict metrics; verdict → bonus eligibility | 02-lifecycles Measures and clocks; core §7.7 |
| Customer never told who is coming or when | core §7.10; 01-actions Customer create row |
| Masked call only when IVR flag on (off in prod config) and code exists, else direct number | 01-actions CSP owner: call the customer; step 3 §3, §4 |
| Raw customer number reaches apps | step 3 §6 ISS-SERVICE-10 |
| First-response stamp never leaves TAS | step 3 §3 |
| No breach push; no quality impact shown on the task | 01-actions CSP owner: Pushes, open the restore task |
| No per-task payout or charge | core §7.7; step 4 §3 |
| Compensation follows the legacy record; plan extension commented out; legacy extension path prod UNKNOWN | step 7 §3, §4, §7 |
| CSP Resolve doesn't move the legacy record; rating only after legacy resolve; rating feeds customer-rating metric | step 4 §1; step 7 §3; 01-actions Customer rate row |
| Unresolved close with ten reasons only for direct-close subtypes; no live app sends it | step 4 §2; 02-lifecycles Restore task |
| Restore task copies the deadline; urgency/nudge/warning timers key off it | 02-lifecycles Restore task (new) row; Measures and clocks |
| Platform-executor tasks excluded from timeliness and long-open | 02-lifecycles Measures and clocks |

### Files read (P2)
As P1, plus steps 02 and 05 (router), and step 07 for compensation; Operational Terminology rows Bonus, Entitlement
extension, Turnaround time, TAT breach, §10 item 7.

---
