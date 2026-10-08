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
