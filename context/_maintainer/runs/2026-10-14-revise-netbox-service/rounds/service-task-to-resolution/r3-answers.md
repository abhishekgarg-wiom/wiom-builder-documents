# Round 3 answers · service-task-to-resolution

Solver: round 3, 2026-10-15. Problems from `r3-problems.md`: N1, N2 and N3 there are answered here as P1, P2 and P3.
Sources are cited by file and section. "Folder" means `context/04-workflow-context/service-task-to-resolution/`.
Sibling folders were read from the frozen copies for this round. The interdependence context is not built
(`03-interdependence-context/README.md`), so every cross-workflow effect below is checked only against the hand-off
tables and the sibling files named, and is otherwise unchecked.

---

## P1 · The same service task across many connections in one zone, worked house by house

### Checking the reporter's claims

| Claim (Admin) | What the folder says | Verdict |
|---|---|---|
| Each one is raised and worked as its own thing | Every customer raises a record; no gate reads an area outage (step 1 §2, "Outage hand-off → none"). Intake makes one service task per record. De-duplication covers only field intake, and only for the same connection, class and subtype (step 2 §3), so nothing groups tasks across connections | True |
| "I only ever see them one at a time" | The CSP app's feed is one list across every task family, ordered by the most recent attention (01-actions, CSP owner, "open the restore task"). The drilldown's block for a connection's earlier problems stays empty because the CSP gateway sends no entries (02-lifecycles, Restore task, intro). The quality screen shows counts and never names a task (01-actions, "see the quality status") | True |
| Nobody above may have noticed the pattern | Router outage detection finds multi-connection outages and sends customers a WhatsApp notice, but no gate reads it (step 1 §2). No title and no sender produce the system-anomaly class (step 2 §3; ISS-SERVICE-13 (High)). The Kapture panel shows nothing of the service task and no code sets an outage flag on it (01-actions, Wiom CX team, closing note). The CSP is told of no escalation, breach or reassignment (core §7.10) | True as far as the code shows. Whether a Wiom team watches router outage detection's output by hand is not in the folder |
| It will keep coming back to the same houses | Resolve closes the task on the CSP's word, whatever the connection check says, and checks only two subtypes (core §7.2; step 4 §3). The diagnosis action, with its fault codes, is not live in either app and has no wiring or infrastructure fault code (step 3 §3). So no cause is recorded at any close. A return within 48 hours of resolution is a reopen; after that it is a new task (step 7 §3) | Plausible and structurally favoured; the rate is a data question |
| The team carries the blame long after a visit is marked resolved | Quality OS scores each task on its own turnaround flag and ignores the reopen flag and lineage, so a recurrence scores as a new fault (02-lifecycles, Measures and clocks, "Deadline"). A long-open breach is never removed by a later resolution, and one row can count in more than one verdict while inside the lookback (same section, "Long-open", "Quality verdict"). But under the code defaults an open task gets no row (TAT breach timer off, ISS-SERVICE-62 (High)) and no verdict reaches Compensation OS (cycle-closed emission switch off) (same section, "Bonus hand-off") | Partly true. The scoring mechanism does count each house separately and keeps breaches; whether it costs money today depends on two live settings the folder cannot state |

### Q1 · Where does it live?

- **Steps.** It starts at step 1 (each customer's own record, no area gate) and step 2 (one service task and one
  restore task per record, nothing linking connections), shows at step 3 (the Admin works one card at a time) and is
  sealed at step 4 (a close records no cause) and step 7 (a recurrence after 48 hours is a fresh task; a reopen is
  a new task scored on its own) (core §4 journey; step 1 §1–2; step 2 §1–2; step 3 §1–2; step 4 §3; step 7 §3).
- **Actor and action.** The Admin, acting as the CSP owner (01-actions, Admin): CSP app: open the restore task, and
  CSP app: see the quality status. Also the Wiom CX team's Kapture view, which shows no area state (01-actions, Wiom
  CX team).
- **Records.** Service task (Support Resolution OS): (new) → INTAKE → CLASSIFIED → ASSIGNED, one per record; the
  system-anomaly branch CLASSIFIED → ASSIGNED (platform) has no sender (02-lifecycles, Service task, rows for INTAKE →
  CLASSIFIED and CLASSIFIED → ASSIGNED). Restore task (TAS): (new) → PENDING_ACCEPTANCE per service task. Resolution
  score row (Quality OS), one per service task (02-lifecycles, Measures and clocks).

### Q2 · Why does it happen?

1. **No area signal enters the case.** The OS-specified path (a telemetry system anomaly at zone level that pulls
   every service issue in the zone to the platform) exists only on paper: no title maps to the system-anomaly class
   and the only intake sender sends a problem type only for shifting (step 2 §3, "Class from title"). Router outage
   detection's knowledge stops at a WhatsApp notice (step 1 §2; core §8, `outage-flow` row).
2. **Nothing groups across connections.** The only duplicate guards are the chat's open-record and same-issue gates,
   per customer (step 1 §5, Precedents), and Support Resolution OS's de-duplication, per connection and field intake
   only (step 2 §3). Call-centre intake, which is every legacy notice, is not checked at all.
3. **No cause is captured.** Diagnosis exists in TAS but no live app sends it, and its four codes are Netbox faults
   only (step 3 §3, "Not live in the apps"). Resolve needs no visit and no passing check (step 4 §3; core §7.2). So
   when ten houses share a cut cable or an upstream fault, ten closes say nothing about it, and the eleventh call
   starts from zero.
4. **What each side sees.** The CSP sees cards ordered by recent attention, counts on a quality screen, an empty
   earlier-problems block, and no escalation (01-actions, CSP owner; 02-lifecycles, Restore task). The Wiom CX team
   sees Kapture records with no service-task state and no outage flag. The customer is never told an area outage is
   known (01-actions, Customer, "report an internet problem", last column). Nobody is shown the pattern.
5. **Scoring counts houses, not faults.** Each task is scored on its own deadline; reopens and recurrences score as
   new faults; long-open reads only resolution time (02-lifecycles, Measures and clocks). The customer rating goes to
   whichever CSP holds the customer now, as often as posted (ISS-SERVICE-61 (Critical)). This is the "blame" the
   Admin fears; its money effect is gated by live settings (Q9).
6. **The ladder makes it worse when it runs.** Tier 0 fires on any task unresolved in the first-response window
   (first response never reaches Support Resolution OS), and auto-reassignment cancels the card and names nobody
   (core §7.4; step 5 §3). In a burst of same-day tasks, cards can vanish showing "Reassigned" with no one else
   holding them (01-actions, CSP owner, "open the restore task", last column).

### Q4 · What else moves if this changes?

- **Service task and assignment** (Support Resolution OS): any link or grouping lives here; reopen lineage already
  exists on the record (02-lifecycles, Service task, intro).
- **Restore task** (TAS): one card per service task today; its state enum is shared with the shifting family, which
  shares the intake (02-lifecycles, Restore task; core §8 `shifting-flow` row).
- **Quality OS rows and the verdict**, and through the tier band the Bonus at Compensation OS, once the emission switch
  is on (core §8, quality row; 02-lifecycles, Bonus hand-off).
- **Customer-side counts.** The customer backend counts service-type legacy records per plan cycle to pick
  single-record or repeat compensation buckets and to decide an apology coupon (step 7 §3, "Compensation"). Changing
  how many legacy records an outage produces changes what customers are offered.
- **Chat gates** (booking service) and the open-record message, if the customer side is touched (step 1 §3).
- **Staff's bulk outage-compensation plan** (free plan days, tied to no record). In the netbox-recovery folder, such
  a plan also closes the open customer security deposit order and runs the rescue like a recharge (netbox-recovery
  core §8, recharge-to-isp-renewal row). Any design that compensates an area through it moves those too.
- **Netbox swaps.** A CSP who believes each house's Netbox is at fault may swap them; a Wiom Hub swap leaves custody
  wrong (step 6 §1, ISS-SERVICE-65 (Critical)).
- **Other workflows:** `outage-flow` has no folder, so nothing about outage detection's own behaviour is checked here.

### Q10 · Is this the right place to intervene?

The symptom shows at step 3 but starts upstream: at steps 1 and 2, where an area-level fault has no way into the case,
and at step 4, where no cause is written. Intervening at step 3 alone (a better list) helps the Admin see but leaves
N visits for one fault. The stronger move removes the need for N separate house cases when one cause explains them.
In systems terms (10-Wiom-Systems-Thinking §2, §4):
- **Balancing loop.** The OS specifies a loop (telemetry detects a zone anomaly, the zone's complaints route away from
  the CSP, the platform resolves, the CSP's score is protected: Support_Resolution_OS_v2 §11, loop 3). In the built
  system the loop is missing: no sender. Restoring a missing loop is an information or rules question.
- **Information flows.** The pattern is visible in data (many same-subtype tasks, one zone, a few days) and nobody
  who acts is shown it.
- **Rules.** Quality OS's rule (each task scored alone, lineage ignored) pays for treating houses separately.

### Q3 · What can change, and what can't?

- **Hard limits** (00-Wiom-Company-Context §5, §7; 02-Wiom-Strategic-Tradeoffs §1). The platform test: Wiom does not
  own or repair the last-mile wiring or hold the ISP relationship. An area fault in the CSP's own wiring or upstream ISP
  link stays the CSP's to fix; the design must not move that work to a Wiom team. Cash-flow fit: no customer price
  moves. Structural boundary: unaffected.
- **Settled positions.** Neutral rules (Tradeoffs §7): one clustering and attribution rule for every CSP, no case-by-case
  calls. Automation over headcount (§9): detection and attribution must be system-made; people only for exceptions.
- **CSP principles** (12-Wiom-CSP-OS-Principles-WIP §5, §7, §11). Risk follows control (P4): the CSP carries uptime of
  its own infrastructure; it must not carry a Wiom-side fault. Enforcement is impersonal and read as a weekly pattern,
  never a single event (P6): one area event read as N separate failures breaks this. They see their own work (P8).
  Less to keep track of (E3). Never left looking small (S1): the CSP is the one at each door.
- **Customer principles** (11-Wiom-Customer-OS-Principles-WIP §3, §5, §9). Attribution comes from evidence (C4);
  response scales to verified harm (C2); seeing is not acting (P11).
- **Owning OS: Support Resolution OS** (`02-os-context/01-csp-os/Support_Resolution_OS_v2.md`), which owns the
  service task and escalation (System Terminology §2.1). Rules the design keeps:
  - INV-SR-10 and trade-off 1 (§8, §9): complaints stay separate records and their count is preserved; a design may
    link, never collapse.
  - INV-SR-08 and §7.5 zone override: an active zone system anomaly routes the zone's service issues to the platform
    and protects the CSP's score; INV-SR-13: platform-resolved complaints are excluded from the CSP's score.
  - INV-SR-20: moving attribution from the CSP to the platform needs system-verifiable evidence, inside a window;
    INV-SR-02/07: classification and executor are deterministic, no human triage.
  - INV-SR-21: reopens inside the window are the same issue with no new clock.
  - §7.5: the platform executor is the Wiom Network Operations Layer; its operational receiver is OI-SR-05, open.
- **Where the code breaks the OS** (flag for the implementation stage): the zone override and loop 3 have no sender
  (step 2 §3); the platform executor has no work surface (ISS-SERVICE-13); a reopen gets its own deadline and Quality OS
  ignores lineage, against INV-SR-21 (02-lifecycles, Measures and clocks); escalation never reassigns to an alternate
  CSP, against §7.6's auto-handoff (step 5 §3).
- **A tension in the OS itself.** §7.5 treats every detected zone anomaly as platform-side ("a CSP cannot resolve a
  platform-side outage"). An area fault in the CSP's own wiring or upstream ISP link is not platform-side, and the
  platform cannot repair it without crossing the platform limit. The OS has no rule for a CSP-side area fault. This is
  a question for the OS owner, not something to settle here.

### Q5 · What's already broken or unknown nearby?

Design hazards, and how the recommendation avoids leaning on each:
- **ISS-SERVICE-13** (platform executor has no surface, the task reads ASSIGNED): do not route linked tasks to the
  platform until a named team has a queue. The recommendation builds the minimum queue first, and until then keeps
  every task with the CSP.
- **ISS-SERVICE-01 / ISS-SERVICE-07** (Resolve on the CSP's word; every close labelled system verified): the area case
  must not close its linked tasks on the CSP's Resolve; each house closes only on its own connection check.
- **ISS-SERVICE-33** (the reclassify route keeps an existing breach on the CSP): do not use reclassification as the
  quality correction; the scoring rule reads the area link directly.
- **ISS-SERVICE-66** (a deactivation's unresolvable end counts as long-open): do not end linked tasks unresolvable.
- **ISS-SERVICE-62** (open tasks have no quality row under the code default): any "blame" measure built from rows is
  incomplete; the success metrics below use task data, not quality rows alone.
- **ISS-SERVICE-02** (intake and timer routes accept any caller): the area signal from router outage detection must
  reach Support Resolution OS on an authenticated route, or anyone could suppress tasks by faking an outage.
- **ISS-SERVICE-61** (ratings credited to the current CSP, counted per post): do not use ratings in attribution.
- **ISS-SERVICE-64** (an exiting CSP gets no restore task): an area case for an exiting CSP still reaches nobody.

Unknowns that touch it: who works a platform task (core §9); which team uses Wiom Hub's network diagnostics (core §9);
which service serves the ping gate (step 1 §7); what the newer record service sends (core §9); router outage
detection's own accuracy (not in the folder; Support_Resolution_OS_v2 SA-SR-05 names the same risk).

### Options

| # | Option | Kind | What changes | Main weakness |
|---|---|---|---|---|
| 1 | **Linked area case.** Support Resolution OS links same-zone, same-class tasks that fall inside an area window, or inside an active outage from router outage detection, into one area case. The CSP gets one area card listing the affected connections and fixes the cause once; each linked house closes only when its own connection check passes. Attribution of the area case by system evidence decides scoring | Merges N house cases into one case of work, keeping N records | Rules, records, one new CSP card, a Wiom-side queue | Most build; rests on cluster detection being right |
| 2 | **Outage gate in chat.** Step 1 reads router outage detection's active outages before the record is created and tells the customer "a known fault in your area is being fixed"; the record is still created (count kept) but marked to the area | Intervenes upstream, at the customer's intake | Booking service gate, message | Helps the customer and volume; the CSP still gets N cards, and nobody is named to fix the cause |
| 3 | **Show the pattern only.** A cluster banner on the CSP feed ("6 connections near X, same problem, since Tuesday") and in a Wiom-side list, plus filling the drilldown's empty earlier-problems block with the connection's past tasks | Information flow only | CSP gateway reads, CSP app, a Wiom list | Cheapest; changes no work and no scoring, so the N visits and the N scores stay |
| 4 | **Score faults, not houses.** Quality OS reads the reopen lineage (as INV-SR-21 says) and an area link, counting a linked group once in timeliness and long-open, and excludes groups the evidence attributes to Wiom (INV-SR-13) | Rules only, at Quality OS | Quality OS rule | Fixes the blame, not the repeat visits; needs a link to exist first |
| 5 | **Cause at the close.** Make a cause pick required at Resolve, with area and wiring codes added to the four Netbox codes | Information at step 4 | TAS action, both apps | Gives evidence for clusters and repeats; adds a step for the CSP and rests on the CSP's word |

**Removes or merges a step:** option 1. **Different place in the journey:** option 2 (step 1) and option 5 (step 4).

### Recommendation · Option 1, the linked area case, built in three stages

**Rules and states.**
1. *Detect* (system only). Support Resolution OS opens an **area case** for a zone when either (a) router outage
   detection reports an active multi-connection outage for that zone over an authenticated route, or (b) the count of
   same-class service tasks in the zone inside the area window reaches the area threshold. Both values are settings
   (customer principles §4), not written here. No person opens or closes an area case by hand.
2. *Link, never collapse.* Every service task in the zone and class that arrives while the area case is open, and the
   open ones that triggered it, carry the area case's identifier. Each stays its own service task with its own intake
   time and count (INV-SR-10).
3. *One card for the work.* TAS shows the CSP one area card listing the linked connections; the per-house restore
   cards stay but read "part of the area fault". The CSP resolves the cause once on the area card.
4. *Each house closes on its own check.* Resolving the area card asks the connection check for every linked house;
   houses that pass resolve; houses that fail come off the link and stay ordinary tasks with their clock from their own
   intake (this avoids ISS-SERVICE-01 at the area level).
5. *Attribution by evidence* (C4, INV-SR-20). If the evidence that opened the case is Wiom-side (router outage
   detection's signal shows a platform or Netbox fault, or many Netboxes on one zone fail in a way the CSP cannot
   cause), the area case goes to the Wiom-side queue (stage 3) and, per INV-SR-08/13, its linked tasks leave the CSP's
   score. If the evidence is CSP-side, or unknown, the work stays with the CSP. Unknown attribution defaults to "not
   counted against anyone until settled" for scoring, and to "the CSP works it" for work, so nothing waits for a ruling.
6. *Score the fault once.* Quality OS counts a CSP-attributed area case once in timeliness and long-open, measured from
   the first linked intake to the area resolution, and reads reopen lineage as the same fault (INV-SR-21).

**Information flow.** The Admin and owner see the area card and the list of connections; the quality screen shows the
area case as one line. The Wiom CX team's view, and the customer's open-record message, say an area fault is known.
Nothing names another CSP or compares CSPs (CSP principles P8, language lock §10).

**Money.** No new payout or charge. Only the quality rows change, so the Bonus effect moves only once the verdict reaches
Compensation OS.

**Who does what.** The CSP fixes CSP-side area faults (unchanged in kind, fewer visits). A Wiom network operations team,
named by the owner (OI-SR-05), takes Wiom-side area cases from a queue. The Wiom CX team answers customers from the area
state instead of logging each house blind.

**Stages.** Stage 1: link plus visibility (option 3 rides on the link; low cost, gives the data to size the rest).
Stage 2: the area card and per-house closure by check. Stage 3: attribution, the Wiom-side queue and the scoring rule.
Each stage stands alone if the next is not built.

**Total cost and shifted burden (Q7).** Build: medium to high: a link field and detection in Support Resolution OS, a
new card type in TAS and the CSP app, an authenticated feed from router outage detection, a Quality OS rule, and (stage
3) a Wiom-side queue. Running: low on the CSP side (fewer visits, one card); new and real on the Wiom side for Wiom-side
cases, which today nobody works at all, so it is work moved from "lost" to "owned", not from the CSP to Wiom. The
customer gains a truthful message. The CSP gives up nothing it is owed. Judgement: worth it if clusters are a material
share of service tasks (Q9); if not, stage 1 alone is the right size.

**Cases outside the normal path (Q8).**
- *Coincidence, not one cause*: a house with its own fault inside an area window is linked by mistake. Closure by its own
  check catches it: it fails, comes off the link, and its clock runs from its own intake. Who handles: the CSP.
- *Two CSPs in one zone* (at least two per locality, Tradeoffs §6): one area case per CSP, plus a zone view for the
  Wiom side when both show it at once (a strong Wiom-side sign).
- *The area resolves but houses do not*: they become ordinary tasks; the area case closes with a count of houses split
  off, which feeds the repeat measure.
- *Paused or plan-expired connections inside the zone*: excluded from the link; they are an ISP renewal or a recharge
  case (core §8, recharge rows).
- *Exiting CSP*: no restore card, so no area card either (ISS-SERVICE-64); the Wiom-side queue must list these until the
  exit issue is fixed.
- *Gaming*: a CSP cannot open, join or attribute an area case; only system evidence does. Watch for clusters raised by
  a CSP's own unresolved work (repeat rate per CSP), as the OS already names (§7.4, pattern tracking).
- *A faked outage signal*: closed by the authenticated route (ISS-SERVICE-02).
- *Customer compensation*: an area case gives evidence for the bulk outage-compensation plan, but applying it moves the
  deposit order and the rescue (Q4); left to the owner of that route (step 7 §5).

**What else moves (Q4)** is listed above; the cross-workflow ones (outage detection, the bulk outage-compensation plan's
effects in netbox-recovery and recharge-to-isp-renewal) are unchecked beyond the hand-off rows.

**How it avoids the nearby issues (Q5):** listed above; in short it never routes to the platform without a queue,
never closes a house on the CSP's word, never uses reclassification or unresolvable ends for scoring, and takes the area
signal only on an authenticated route.

**Escalate to a person:** the OS treats every detected zone anomaly as platform-side; a CSP-side area fault needs an OS
rule (Q3). Naming the Wiom network operations receiver is OI-SR-05.

### Q6 · How would we know it worked?

No data access in this round; the queries I would run (table and metric identifiers to be confirmed against the
analytics layer before running, 15-Wiom-Evidence-Principles-WIP §4):
- **Cluster share (baseline, decides scope).** Service tasks per zone per day by class and subtype over 90 days; share
  of tasks that fall in a zone-day with at least k same-subtype tasks, for several k; repeat per connection within 7,
  14 and 30 days of a resolution.
- **Overlap with known outages.** Join router outage detection's multi-connection outage events (zone, start, end) to
  service tasks by zone and intake time; share of tasks raised inside a known outage.
- **Fix quality in clusters.** For tasks in clusters vs outside, the system check result at Resolve (PASS, FAIL,
  UNAVAILABLE, NOT_RUN) and the share resolved with no check.
- **After the change.** Visits per area case (restore cards worked) vs houses linked; time to internet back per house
  (intake to passing check); share of linked houses split off; repeat rate per connection 30 days after an area close;
  customers raising more than one record inside one area case; long-open breaches and timeliness misses per CSP from
  area-linked tasks before and after.
- **Live settings** (decide whether "blame" costs money today): the TAT breach timer's callback scheduler setting and
  the cycle-closed emission switch in each environment.

### Q9 · Known and assumed

- **Known (from the folder):** no area signal enters intake; nothing groups across connections; no cause is recorded;
  scoring counts each task and ignores lineage; the CSP sees counts, not tasks.
- **Assumed:** that a material share of service tasks arrive in same-cause area clusters rather than independent faults
  that happen to coincide, and that router outage detection's outage events are accurate enough to act on.
- **The assumption that could overturn it:** if clusters are rare, or are mostly the CSP's own repeat closes rather than
  one area cause, the area case does little and option 5 (cause at the close) plus option 4 (score lineage as one) is
  the better spend. The first two queries under Q6 test it.
- **Second assumption:** that the breach timer and emission switch are on in production. If both are off, the Admin's
  "blame" has no money effect today, and stage 3's scoring change drops in priority behind stages 1 and 2.

### Questions for a person, and what the implementation stage must confirm

- Owner: who is the Wiom network operations receiver for platform tasks (OI-SR-05; core §9)?
- OS owner: how should the OS treat an area fault in the CSP's own wiring or upstream ISP link, which §7.5 does not
  cover?
- Owner: which team uses Wiom Hub's network diagnostics (core §9)? That team may already be the natural Wiom-side queue.
- Implementation: what router outage detection emits per outage (zone, connections, cause fields) and whether it can
  call Support Resolution OS on an authenticated route; whether the connection check works for every subtype that would
  be linked (today it runs only for two: step 4 §3); how TAS's shared state enum for restore and shifting takes an area
  card.

### FACTS RELIED ON (P1)

1. No gate reads an outage; router outage detection only sends customers a WhatsApp notice: folder `steps/01-problem-raised.md` §2 (business branches, "Outage hand-off"); `00-core.md` §8 (`outage-flow` row).
2. No title or sender produces the system-anomaly class; the platform executor is unreachable and has no surface: `steps/02-service-task-created.md` §3 ("Class from title"); `01-actions.md` (Platform executor); ISS-SERVICE-13 cited there.
3. De-duplication covers field intake only; call-centre intake is not checked: `steps/02-service-task-created.md` §3; `02-lifecycles.md` (Service task, (new) → INTAKE row; clocks table, "De-duplication window").
4. The CSP feed is one list ordered by recent attention; the quality screen shows counts only: `01-actions.md` (CSP owner: "open the restore task", "see the quality status").
5. The earlier-problems block in the drilldown stays empty: `02-lifecycles.md` (Restore task, intro).
6. Kapture shows nothing of the service task and no outage flag: `01-actions.md` (Wiom CX team, closing paragraph).
7. Resolve closes on the CSP's word; the check runs for two subtypes only: `00-core.md` §7.2; `steps/04-resolve-and-close.md` §3.
8. Diagnosis is not live and has only four Netbox fault codes: `steps/03-csp-works-task.md` §3 ("Not live in the apps").
9. Reopen window 48 hours; a reopen is a new task with its own deadline; Quality OS ignores lineage: `steps/07-reopen-and-after.md` §3; `02-lifecycles.md` (Measures and clocks, "Deadline").
10. Long-open reads only resolution time; a breach is never removed; rows can count in several verdicts; verdicts are never re-taken: `02-lifecycles.md` (Measures and clocks, "Long-open", "Quality verdict").
11. Under the code default open tasks have no row (breach timer off) and no verdict reaches Compensation OS (emission switch off): `02-lifecycles.md` (Measures and clocks, "Resolution score row", "Bonus hand-off"); `steps/05-escalation.md` §3 ("Money").
12. Ratings credit the customer's current CSP, counted per post: `steps/07-reopen-and-after.md` §3; ISS-SERVICE-61.
13. Tier 0 fires on any unresolved task; auto-reassignment cancels the card and names nobody; the CSP is not told: `00-core.md` §7.4; `steps/05-escalation.md` §3.
14. Customer-backend compensation counts service-type records per plan cycle: `steps/07-reopen-and-after.md` §3 ("Compensation").
15. The bulk outage-compensation plan also closes the deposit order and runs the rescue: netbox-recovery `00-core.md` §8 (recharge-to-isp-renewal row).
16. A Wiom Hub swap leaves custody on the removed Netbox: `steps/06-netbox-swap.md` §1; ISS-SERVICE-65.
17. An exiting CSP gets no restore task: `steps/02-service-task-created.md` (business branches); ISS-SERVICE-64.
18. Support Resolution OS rules: INV-SR-08, -10, -13, -20, -21; §7.5 zone override; §11 loop 3; OI-SR-05; SA-SR-05: `02-os-context/01-csp-os/Support_Resolution_OS_v2.md` §7.5, §8, §10, §11, Open Items.

### Files read (P1)

- `context/04-workflow-context/USING-WORKFLOW-CONTEXT.md`
- Folder: `00-core.md` (in full); `01-actions.md` (Customer, CSP owner, Admin, Wiom CX team, Platform executor); `02-lifecycles.md` (Service task, Assignment, Restore task, Legacy service record, Chat session, Measures and clocks); steps 2 and 1 (router), 4 and 5 and 7 (router rows on quality and reopen), 3 (for the diagnosis gap: whether a cause is recorded).
- Step 6, for the Wiom Hub swap effect named in Q4 (gap: whether house-by-house swaps move custody).
- Sibling: netbox-recovery `00-core.md` (for the bulk outage-compensation plan's other effects).
- `00-global-context/00-Wiom-Company-Context.md`, `02-Wiom-Strategic-Tradeoffs.md`, `Wiom-System-Terminology.md` §2.
- `01-solution-context/10-Wiom-Systems-Thinking.md`, `11-Wiom-Customer-OS-Principles-WIP.md` (§3–5, §9), `12-Wiom-CSP-OS-Principles-WIP.md` (§2–11), `13-CSP-Persona.md`, `15-Wiom-Evidence-Principles-WIP.md`.
- OS: `02-os-context/01-csp-os/Support_Resolution_OS_v2.md` (§1–3, §7.4–§12, Open Items).
- `03-interdependence-context/README.md` (not built).

---

## P2 · The CSP owner cannot tell what service work costs or earns

### Checking the reporter's claims

| Claim (CSP owner) | What the folders say | Verdict |
|---|---|---|
| Each service task cost or earned something, task by task | No payout or charge exists per service task (step 3 §3; step 4 §3, "Money"; core §7.7). The CSP's earning on a connection comes from elsewhere: a fixed earning per customer cycle (00-Wiom-Company-Context §7) paid as the ISP renewal payout per confirmed ISP renewal, which also counts towards the Bonus (recharge-to-isp-renewal core §2, §7.6) | False as a direct link. Service work moves money only indirectly (below) |
| Some weeks the wallet shows less than expected, without saying why | A recovery payout credit first settles carry-fee overflow dues, then the rest is credited, then loss excess is taken from it (netbox-recovery step 6 §2 and §3, action 3). Path A and Path B dues collect only on collection dates after a cool-off. Deduction pushes come one per path with amounts. The missing-Netbox and pickup charge lists show amount and date per Netbox but lack the cause, the pickup and a per-row date (netbox-recovery step 6 §5, "Telling the CSP before collection"). ISP renewal payout credits also clear any correction debt by as much (recharge-to-isp-renewal core §7.6) | True: a credit can land smaller than expected, netted, with no cause named |
| "I can't match any one entry back to the house it came from" | Restore task screens show no earnings or quality impact (01-actions, CSP owner, "open the restore task", last column). Money rows are keyed by Netbox and path, not by connection or task (netbox-recovery step 6 §5). After the swap screens close, no interface shows an app swap's history (02-lifecycles, Netbox swap, intro). The quality screen names no task (01-actions, "see the quality status") | True |
| "I don't know whether I'm losing money on service work" | Three indirect paths exist; each is real and none is shown per task (Q2) | The doubt is justified; the folder cannot say which way it nets for a CSP: that is a data question |

### Q1 · Where does it live?

- **Steps.** The money effects start at step 4 (resolution sets the turnaround flag and the quality row), step 5
  (breaches and stalled tasks), step 6 (a Netbox swap moves custody of two Netboxes and starts the old one's hand-back
  clock; a Wiom Hub swap moves nothing) and step 7 (the rating), and land in the CSP's wallet and Security Deposit,
  which belong to earnings (no folder) and to netbox-recovery step 6 (core §8, quality row; step 6 §3; netbox-recovery
  core §8, `netbox-swap` row).
- **Actor and actions.** The CSP owner (and the Admin, who acts for the owner's money): CSP app: open the restore task;
  CSP app: see older work; CSP app: see the quality status; the wallet and deduction pushes (01-actions, CSP owner,
  Admin).
- **Records.** Resolution score row → quality verdict → tier band → Bonus (Quality OS, Compensation OS: 02-lifecycles,
  Measures and clocks). Netbox custody: DEPLOYED → RETRIEVAL_PENDING for the old Netbox on a committed swap, and
  RETRIEVAL_PENDING → LOST at the hand-back window, which prices Path A (netbox-recovery 02-lifecycles, Netbox custody
  rows). Carry fee (Asset Custody OS). CSP due: (new) → PENDING → SETTLED (Payment Settlement OS; netbox-recovery
  02-lifecycles, CSP due).

### Q2 · Why does it happen?

The three indirect paths from service work to money, and why none can be matched to a house:

1. **Quality to Bonus, all or nothing, late and unexplained.** Resolution timeliness, long-open and customer rating are
   three of four metrics; one failing metric sets the tier band to none and loses the cycle's Bonus (02-lifecycles,
   Measures and clocks, "Quality verdict"). A verdict is taken once from a daily snapshot and is final; a row can count
   in more than one verdict while inside the lookback. The quality screen shows the latest daily snapshot's counts, not
   the verdict and never the tasks (01-actions, "see the quality status"). Tasks a connection deactivation ended count
   as long-open breaches the CSP could not have closed (ISS-SERVICE-66 (Critical)). Ratings credit whoever holds the
   customer now (ISS-SERVICE-61 (Critical)). So the CSP experiences a missing Bonus as one unexplained absence. Under the
   code default the verdict never reaches Compensation OS at all (emission switch off), in which case no Bonus is
   computed from quality (02-lifecycles, "Bonus hand-off").
2. **An app swap starts a Netbox clock the CSP cannot see from the task.** A committed swap moves the old Netbox to
   RETRIEVAL_PENDING and starts its hand-back clock; past the hand-back window the sweep marks it LOST and Compensation
   OS prices Path A, an age-band price with a ₹300 floor, taken from the wallet on a collection date (step 6 §3,
   "Custody", "Money"; netbox-recovery step 6 §3; netbox-recovery 02-lifecycles, RETRIEVAL_PENDING → LOST). The sweep
   reads state and start date alone, so a slow collection counts against the CSP, and a Netbox already at the
   warehouse can still time out (ISS-NBREC-79; netbox-recovery step 8 §3, §6). The swap also leaves the new Netbox's
   carry-fee value in place (step 6 §3). The swap's history is invisible once its screens close. The app swap's entry
   is a remote flag, off by `code default` (step 6 §1), so whether this path runs in production is unknown.
3. **A Wiom Hub swap leaves custody naming the wrong Netbox.** On the main path Wiom Hub's swap is the only swap; custody
   keeps the removed Netbox DEPLOYED on the connection and the new one in the CSP's stock (step 6 §1, ISS-SERVICE-65
   (Critical)). A later deactivation sends the removed Netbox into recovery, so the pickup names a Netbox that is not at
   the home (netbox-recovery 02-lifecycles, DEPLOYED → CUSTOMER_RECOVERY_PENDING). A report unable or the loss sweep
   then charges Path B, ₹200 from the Security Deposit (netbox-recovery core §7.7, step 6 §3). *Inferred, to confirm in
   code:* the new Netbox, recorded in stock while it serves a home, can sit in the carry-fee lifecycle, which charges
   Netboxes "still in stock", and at the cap a recall would put it in hand-back and later Path A (netbox-recovery
   02-lifecycles, Carry fee rows; step 6 §3). The CSP did not choose this swap; staff did.
4. **Delay and netting hide all three.** Charges collect on collection dates after cool-offs, carry-fee overflow and loss
   excess are taken out of incoming credits, and the CSP is told per path, not per cause (netbox-recovery step 6 §2–3).
   By the time the number dips, the visit that caused it is weeks old, and nothing on either side names it.
5. **What the CSP is told points the wrong way.** The Technician App promises ₹20 per resolved task that nothing pays
   (ISS-SERVICE-48 (High); 01-actions, Technician), and the restore screens say nothing about money, so the owner has
   reason to think per-task money exists and no way to see that it doesn't.

### Q4 · What else moves if this changes?

- **Payment Settlement OS:** wallet and deposit ledger entries, CSP dues, deduction pushes, the CSP's transaction history
  (Payment_Settlement_OS_v4 §4.4, Appendix A).
- **Compensation OS:** Bonus decisions, Path A and Path B pricing, carry fee; it is where a cause has to be attached to
  each instruction (Payment_Settlement_OS_v4, "Financial Instruction Model").
- **Asset Custody OS:** custody moves, the hand-back clock, carry fee; the app swap record already holds the service
  task (02-lifecycles, Netbox swap, intro).
- **Quality OS:** rows, snapshots and verdicts; the CSP gateway reads its latest snapshot for the quality screen.
- **TAS and the CSP gateway:** the restore drilldown and the older-work archive, where a per-task money line would sit.
- **Inventory system:** Wiom Hub's swap, if its custody gap is closed (step 6 §2, second diagram).
- **Other workflows:** netbox-recovery (dues, reversals, carry fee, pickups that name a Netbox: core §8 `netbox-swap`
  and `device-loss-liability` rows); recharge-to-isp-renewal (ISP renewal payout credits share the same wallet and the
  same netting: core §7.6); earnings (no folder: Bonus and payout display). Effects beyond these hand-off rows are
  unchecked.

### Q10 · Is this the right place to intervene?

The symptom shows in the wallet, outside this folder. It starts in three places: the quality rule (an all-or-nothing
Bonus explained only by counts), step 6 (a swap that starts a money clock the task never mentions, and a Hub swap that
leaves custody wrong), and the wallet's netting. Intervening only in the wallet view would explain charges, including
wrong ones, without removing any. Intervening only at the source would remove wrong charges but leave the CSP blind to
the right ones. In systems terms (10-Wiom-Systems-Thinking §2, §4): **information flows** (the CSP behaves as if
service work pays per task because it cannot see the consequence), **delays** (the consequence lands weeks after the
action, netted into an unrelated credit), and **rules** (a charge from a staff-made Hub swap lands on the CSP, against
risk follows control). The need the CSP has, to reconcile by memory, can be removed outright if every money movement
names its cause where it is created.

### Q3 · What can change, and what can't?

- **Hard limits** (00-Wiom-Company-Context §5, §7): not touched. No customer price changes; the platform boundary and
  the structural boundary (the CSP does not collect payment) are unaffected.
- **Settled positions.** A per-task, variable payment for service work is closed: the CSP's earning is fixed per
  customer cycle (00-Wiom-Company-Context §7; Tradeoffs §3), and "they want a higher, variable payment: not as asked"
  (12-Wiom-CSP-OS-Principles-WIP §8). "Show them a monthly dashboard so they feel calm: no" (same §8): the design must
  explain each money movement where it happens, not add a calming summary.
- **CSP principles** (12 §5, §7, §11). Risk follows control (P4): a charge caused by a staff-made Hub swap breaks it.
  They see their own work (P8): enough to correct themselves and trust the system is fair, without comparison. No
  changes out of the blue (E1), no panic (E2), less to keep track of (E3). Gate test 4, standing: every screen must be
  shareable without embarrassment. Persona (13-CSP-Persona §6.2): answer the money fear before he goes looking, and never
  claim what the system has not done.
- **Owning OS: Payment Settlement OS** (`02-os-context/01-csp-os/Payment_Settlement_OS_v4.md`), owner of the wallet and
  Security Deposit (System Terminology §2.1). Rules the design keeps:
  - "Payment OS moves money. It does not decide money" (§1): the cause is decided upstream and travels with the
    instruction; Payment Settlement OS records and shows it. The instruction model already records a reason code for
    audit (§4, "Financial Instruction Model"); the design extends that to a cause reference the CSP can read.
  - Transparency (F4) and no discretionary deductions (E2) (§3); liability line items and transaction history at the CSP
    dashboard's second level (Appendix A).
  - No credited entry is reversed; corrections are new forward-effective entries (§12, rollback protocol); no
    retroactive clawback (§8).
- **Where the code breaks or runs ahead of the OS** (flag): Path B is taken from the Security Deposit in code
  (netbox-recovery step 6 §3), which in the OS is the pending, unmerged SD Amendment 3 (§4.4). The deposit-side
  dashboard line for it is an open item (Appendix A, #12).

### Q5 · What's already broken or unknown nearby?

- **ISS-SERVICE-65 (Critical)** Hub swap leaves custody wrong: the companion change closes it; until then a cause line
  for such a charge will name the wrong Netbox.
- **ISS-SERVICE-42 (Critical)** a failed swap after the provisional step leaves custody wrong: cause lines must read
  from custody and the swap record together, never custody alone.
- **ISS-SERVICE-06** "device replaced" is written before any check: the money line must take the swap from the Netbox
  swap record, not from the service task's resolution type.
- **ISS-SERVICE-04 (Critical)** a late swap commit re-resolves a task: per-task quality lines must read the latest row.
- **ISS-SERVICE-66 (Critical)** deactivation ends count as long-open breaches: the per-task quality line must say so
  plainly rather than present them as the CSP's lateness.
- **ISS-SERVICE-61 (Critical)** ratings: no per-task rating line, since a rating cannot be tied to a task
  (ISS-SERVICE-41 (Low)).
- **ISS-SERVICE-48 (High)** the ₹20 promise: retire it in the same release, or the money line contradicts it.
- **ISS-NBREC-79, ISS-NBREC-16, ISS-NBREC-11** (netbox-recovery): timeouts on returned Netboxes, reversal lookups that
  refund the newest due of any CSP, a reopen with no reversal. The cause reference makes a precise reversal possible;
  the design must not rely on today's lookups.
- **Unknowns:** whether the emission switch and the app swap flag are on in production (02-lifecycles, Bonus hand-off;
  step 6 §1); who holds the change-device permission (step 6 §7); collection dates and cool-offs (netbox-recovery step
  6 §4, no `code default`).

### Options

| # | Option | Kind | What changes | Main weakness |
|---|---|---|---|---|
| 1 | **Every money line names its cause; every task names its money.** Each wallet, deposit and due entry carries the Netbox, the connection and the record that started it (a service task, a swap, a pickup, a carry-fee spell, an ISP renewal). Each restore task (drilldown and older-work archive) carries one money line: no payout for the task; how it counted in quality; and, for a swap, the old Netbox's return-by date and what happens if it is late | Information flow, at the points where money is created and shown | Cause references from Compensation OS and Asset Custody OS; ledger display; restore drilldown | Shows wrong charges as faithfully as right ones |
| 2 | **Remove the charges service work should not create** (merge the two swaps). Wiom Hub's swap goes through Asset Custody OS so custody follows the Netbox; the hand-back sweep checks warehouse returns before charging; a committed swap clears the new Netbox's carry-fee value | Removes a step's side effect; rules at the source | Inventory system to Asset Custody OS route; sweep rule; carry-fee rule | Leaves right charges as unexplained as today |
| 3 | **Quality names its tasks.** The quality screen lists which tasks were late or long-open, marks those a deactivation ended, and says whether the cycle's Bonus is at stake; Quality OS stops counting deactivation ends as long-open | Different place in the journey: the quality and earnings surface | Quality OS rule; CSP gateway read; quality screen | Explains the Bonus only; Netbox charges stay unmatched |
| 4 | **A per-task service payout** | Rules | Compensation OS | Rejected: reverses a settled position (Q3), and pays on the CSP's own Resolve, which closes with no real check (ISS-SERVICE-01) |
| 5 | **A weekly money statement** grouping credits and debits by cause | Different place: a separate summary | New statement | Close to the settled "dashboard so they feel calm"; adds a thing to read instead of answering at the entry |

**Removes or merges a step:** option 2. **Different place in the journey:** option 3 (and 5).

### Recommendation · Option 1, with option 2's Wiom Hub swap fix as its required companion

Option 1 alone would put a charge for a Netbox the CSP can prove it removed in front of the CSP, with no way to contest
it (no CSP-platform code writes the disputed state: netbox-recovery step 6 §3). That fails the standing test. So the
recommendation ships the cause lines together with closing the Hub swap custody gap.

**Rules.**
1. *Every money instruction carries its cause.* Compensation OS and Asset Custody OS attach to each credit, debit and due
   a cause reference: the Netbox, the connection, and the originating record (service task, Netbox swap, pickup task,
   carry-fee spell, ISP renewal). Payment Settlement OS records it with the entry and shows it; it still decides nothing
   (OS §1).
2. *Each service task states its money.* The restore drilldown and the older-work archive show: "No payout for this
   task" (always true today); how it counted in quality (within time, late, long-open, not counted, ended by a
   deactivation); and for a committed swap, the old Netbox, its return-by date and the price if it is not back.
3. *Wiom Hub's swap moves custody.* The inventory system's swap goes through Asset Custody OS like an app swap's commit,
   so the removed Netbox enters hand-back and the new one is deployed on the connection. Its hand-back clock starts when
   the CSP holds the old Netbox, which needs the staff swap to name the CSP's collection; until that exists, a Hub-swap
   hand-back is not charged on timeout alone (ISS-NBREC-79).
4. *A charge whose cause cannot be named is held, not collected,* and shown as "cause not recorded" for the Wiom Finance
   team to settle (risk follows control: the CSP does not pay for Wiom's missing record).

**Information flow.** The owner and Admin see, at each wallet entry, the house (by connection, not by customer name:
CSP principles P8, language lock §10) and the record behind it; at each task, its money line. Pushes name the cause.
Nothing compares CSPs.

**Money.** No amount changes; only wrong charges from Hub swaps stop, and uncaused charges wait.

**Who does what.** The CSP does nothing new. Staff using Wiom Hub's swap now trigger a custody move (and, where the CSP
collects the old Netbox, a hand-back). The Wiom Finance team gets a short list of uncaused charges instead of disputes
it has no tool for.

**Total cost and shifted burden (Q7).** Build: medium. Cause fields along the instruction path (Compensation OS, Asset
Custody OS, Payment Settlement OS), two display surfaces in the CSP app, a Quality OS per-task read for the money line,
and one route from the inventory system to Asset Custody OS. Running: low; fewer money calls and disputes. Burden moves
off the CSP's memory onto the system's records, and a little onto Wiom staff making Hub swaps. Judgement: worth it; it
is the cheapest change that lets the CSP answer "am I losing money on service work" from the screen.

**Cases outside the normal path (Q8).**
- *Old charges with no cause recorded* (before the change): shown as "cause not recorded"; not re-collected or reversed
  automatically (forward-only corrections, OS §12).
- *A Bonus not decided* because the emission switch is off: the money line says the Bonus was not decided for that
  cycle, rather than implying it was lost.
- *A swap that failed after the provisional step* (ISS-SERVICE-42): the money line reads the swap record and says
  custody may be wrong; held like an uncaused charge.
- *A late swap commit* re-resolving a closed task (ISS-SERVICE-04): the quality line shows the latest row.
- *Tasks cancelled by auto-reassignment or held by nobody*: the line says "not worked by you; counted / not counted".
- *Exited CSP* with dues still rolling (ISS-NBREC-270): the cause line goes to the owner's last channel; collection
  rules are unchanged here.
- *Disputes*: the CSP will now see wrong charges. A listening channel is compulsory (CSP principles P9), and the Help
  page's "Report a problem" is outside the code read (01-actions, "open Help from the task"): the implementation stage
  must give a report a path that names the entry. Who handles it: the Wiom Finance team, which has no tool today.
- *Abuse*: a cause line is information, not a lever: reversals still come only from system evidence (custody scan,
  warehouse return), never from a CSP's claim.
- *The Technician's ₹20 promise*: retired in the same release, or the owner's team keeps expecting per-task money.

**What else moves (Q4)** and **how it avoids the nearby issues (Q5)** are above: it reads swaps from the swap record
(not the resolution type), quality from the latest row, and never relies on today's reversal lookups.

### Q6 · How would we know it worked?

Queries I would run (identifiers to confirm against the analytics layer):
- **Baseline, which causes make the dips.** Wallet ledger entries per CSP per week by entry type (base payout, Bonus
  credit, carry fee, liability auto-adjust, Netbox security deduction); CSP dues by loss reason and path; share of
  credits that landed netted (credit amount below the instruction amount).
- **Swap-origin charges.** Netboxes that entered RETRIEVAL_PENDING through a committed swap; how many reached LOST by the
  hand-back sweep; Path A amounts; how many of those later show a warehouse return.
- **Hub swaps.** Inventory swap audit rows joined to custody state of both Netboxes afterwards; later pickups that named
  the removed Netbox; Path B charges and carry-fee charges on those Netboxes.
- **Bonus.** Per CSP per cycle: verdict, failing metric, whether the verdict reached Compensation OS (emission switch),
  and how many long-open breaches came from deactivation ends.
- **After the change.** Share of ledger entries with a cause reference (target: all new ones); money-related contacts
  from CSPs; uncaused charges held; wrong-Netbox pickups after Hub swaps (target: none).

### Q9 · Known and assumed

- **Known:** no per-task money; three indirect paths; netting and delay; no per-task view; Hub swaps leave custody wrong.
- **Assumed:** that service-linked causes (swaps, Hub swaps, the Bonus) make a meaningful part of the dips the CSP feels.
- **The assumption that could overturn it:** if the dips are almost all non-service (carry fee on ordinary stock, ISP
  renewal correction debts, ordinary pickup losses), the per-task money line will nearly always read "no money" and the
  Hub swap companion will rarely matter. The cause line on every ledger entry would still answer the CSP's question, so
  the recommendation shrinks to that half. The baseline queries above test it.
- **Second:** that the app swap flag and the emission switch are on. If both are off, path 1 (Bonus) and path 2 (app swap)
  move no money today, and Hub swaps are the only service-linked charge.

### Questions for a person, and what the implementation stage must confirm

- Owner: is the emission switch on in production, and is the app swap flag on for any CSP?
- Owner: which staff team holds Wiom Hub's change-device permission, and who collects the removed Netbox after a Hub swap?
- Wiom Finance team: the route for a CSP's report on a specific entry, and who settles uncaused charges.
- Implementation: whether the carry-fee lifecycle in fact charges a Hub-swapped Netbox that custody still records in
  stock (inferred above); whether Compensation OS's instructions can carry a cause reference end to end; how the CSP
  gateway can expose the tasks behind a quality count without exposing customer data (ISS-SERVICE-08, ISS-SERVICE-10).

### FACTS RELIED ON (P2)

1. No payout or charge per service task; money flows only through quality: folder `steps/03-csp-works-task.md` §3; `steps/04-resolve-and-close.md` §3; `00-core.md` §7.7.
2. The CSP's earning is fixed per customer cycle: `00-global-context/00-Wiom-Company-Context.md` §7; the ISP renewal payout per confirmation counts towards the Bonus: recharge-to-isp-renewal `00-core.md` §2, §7.6.
3. Credits clear correction debt: recharge-to-isp-renewal `00-core.md` §7.6.
4. One failing metric loses the cycle's Bonus; verdicts are final; rows can count in more than one verdict; under the code default the verdict is not sent: `02-lifecycles.md` (Measures and clocks, "Quality verdict", "Bonus hand-off").
5. The quality screen shows counts, never tasks; deactivation ends are in the breached count: `01-actions.md` (CSP owner, "see the quality status"); ISS-SERVICE-66.
6. Restore screens show no earnings or quality impact: `01-actions.md` (CSP owner, "open the restore task").
7. A committed swap moves the old Netbox to RETRIEVAL_PENDING and starts the hand-back clock; the carry-fee value is left on the new one: `steps/06-netbox-swap.md` §3; netbox-recovery `02-lifecycles.md` (Netbox custody, DEPLOYED → RETRIEVAL_PENDING; Carry fee, "Stays in step by").
8. Hand-back sweep → LOST → Path A, reading state and start date alone: netbox-recovery `02-lifecycles.md` (RETRIEVAL_PENDING → LOST); `steps/08-after-recovery.md` §3; ISS-NBREC-79.
9. Path A from the wallet with a ₹300 floor; Path B ₹200 from the Security Deposit; collection on collection dates after cool-off; credits settle carry-fee overflow first and lose loss excess: netbox-recovery `steps/06-csp-money.md` §2, §3.
10. Money lists show amount and date per Netbox but no cause, pickup or per-row date: netbox-recovery `steps/06-csp-money.md` §5.
11. App swap entry is a remote flag, off by `code default`; Wiom Hub's swap is the only swap on the main path and moves no custody: `steps/06-netbox-swap.md` §1; ISS-SERVICE-65.
12. A later deactivation sends the removed Netbox into recovery: netbox-recovery `02-lifecycles.md` (DEPLOYED → CUSTOMER_RECOVERY_PENDING); report unable is an immediate ₹200: netbox-recovery `00-core.md` §7.7.
13. Carry fee charges Netboxes still in stock; cap recall sends them to hand-back: netbox-recovery `02-lifecycles.md` (Carry fee rows). (Applying this to a Hub-swapped Netbox is my inference.)
14. No interface shows an app swap's history after the screens close; the swap record holds the service task: `02-lifecycles.md` (Netbox swap, intro).
15. The Technician App promises ₹20 per task that nothing pays: `01-actions.md` (Technician, "Resolve"); ISS-SERVICE-48.
16. No CSP-platform code writes the disputed state for a due: netbox-recovery `steps/06-csp-money.md` §3 ("Dispute and review").
17. Payment Settlement OS: moves money, does not decide it; reason code recorded for audit; F4, E2; forward-only corrections; Appendix A; SD Amendment 3 pending: `02-os-context/01-csp-os/Payment_Settlement_OS_v4.md` §1, §3, §4.4, "Financial Instruction Model", §12, Appendix A.

### Files read (P2)

- Folder: `00-core.md`; `01-actions.md` (CSP owner, Admin, Technician); `02-lifecycles.md` (Netbox swap, Netbox custody, Measures and clocks); steps 4, 5, 7 (router row on quality and Bonus); step 6 (gap: which service work moves Netbox money); step 3 (money line).
- Sibling netbox-recovery: `00-core.md`; `02-lifecycles.md` (Netbox custody, Carry fee, CSP due, Measures and clocks); `steps/06-csp-money.md` and `steps/08-after-recovery.md` (router rows "charged for a Netbox it returned, never held" and "past payouts and deductions").
- Sibling recharge-to-isp-renewal: `00-core.md` (money and wallet sharing).
- Global: `00-Wiom-Company-Context.md`, `02-Wiom-Strategic-Tradeoffs.md`, `Wiom-System-Terminology.md` §2; `10-Wiom-Systems-Thinking.md`, `12-Wiom-CSP-OS-Principles-WIP.md`, `13-CSP-Persona.md`, `15-Wiom-Evidence-Principles-WIP.md`.
- OS: `02-os-context/01-csp-os/Payment_Settlement_OS_v4.md` (in full).

---

## P3 · Internet cut on the day of a recharge; a visit booked; afraid of paying twice

### Checking the reporter's claims

| Claim (customer) | What the folders say | Verdict |
|---|---|---|
| The internet started cutting out on the day I paid | The folders cannot confirm the field fact. They do show a mechanism that ties a supply cut to the day of a recharge: a recharge on an enabled record refreshes the customer entitlement, and if an ISP renewal window has ended with no expiry sent (the window sweeps have no caller), the Renewal Validator sends *ISP renewal window expired* at once and Connection Lifecycle OS pauses the connection the same day (recharge-to-isp-renewal step 4 §2, action 5, the "blind window"; core §7.2). A recharge on a connection already PAUSED moves Customer access to CAEO_STATE_BLOCKED_BY_SUPPLY and opens a reactive supply obligation: the CSP must renew the ISP plan before the customer gets service (step 4, business branches). What a pause does to the customer's internet is UNKNOWN (recharge-to-isp-renewal core §7.7, §9; step 8 §3, §7) | Plausible; a supply-side cause is a live hypothesis, not a fact |
| A visit has been set up for the connection | Intake takes the customer's newest connection in any state, treats access as enabled, and assigns a restore task to the CSP; a connection PAUSED for a missed ISP renewal becomes a restore task for the same CSP that holds the open ISP renewal task, with nothing linking the two (step 2 §3, "Customer access"; core §7.5, §8 shared recharge-to-isp-renewal row) | True: the system sends the CSP whatever the cause |
| Nobody said whether the visit can fix it or whether it's the recharge | At record creation the customer gets a confirmation with a 4- or 24-hour turnaround time; nothing says who will come, when, or what kind of problem it is (01-actions, Customer, "create the record"). Nothing tells the customer about the CSP's ISP renewal (recharge-to-isp-renewal core §7.8). The CSP's restore card carries a "visit anyway" notice only for the recharge-expired subtype, keyed by problem type, not plan or connection state (recharge-to-isp-renewal core §8, out-row to service-task-to-resolution) | True |
| "I already paid for these days once; will I pay again?" | Plan days start at activation, not at first ping (recharge-to-isp-renewal 02-lifecycles, Measures and clocks, "Plan rows"). A new plan starts at the current plan end or now (recharge step 2 §3). No path in the code read applies the extra hours the apology quotes (step 7 §3, ISS-SERVICE-23 (High)). The folder's Customer access lifecycle has no extension transition (recharge 02-lifecycles, Customer access). The only compensation route is staff's bulk outage-compensation plan, tied to no record (step 7 §5); a plan refund needs the Wiom CX team and leaves the refunded days on both sides (recharge step 2, "Plan refund") | The fear is founded: the paid days keep running through the outage, and nothing automatic gives them back |

### Q1 · Where does it live?

- **Steps.** It shows at step 1 (the chat lets a paid customer through to create a record) and step 2 (intake routes a
  restore task to the CSP without reading the connection's supply state), and reaches step 3 (the CSP visits) (core §4;
  step 1 §2; step 2 §3; step 3 §1). It starts in recharge-to-isp-renewal step 4 (the recharge reveals an expired ISP
  renewal window or meets a paused connection) and step 8 (the pause and the reactive obligation), and ends, for the
  customer's money, in this folder's step 7 (compensation that never lands).
- **Actor and actions.** The customer: Customer app chat: report an internet problem, then create the record; Messages:
  read updates (01-actions, Customer). On the other side, the CSP owner: CSP app: open the restore task (no supply state
  shown), beside the ISP renewal card in the same feed.
- **Records.** Service task: (new) → INTAKE → CLASSIFIED → ASSIGNED; Restore task: (new) → PENDING_ACCEPTANCE (02-lifecycles,
  Service task, Restore task). Connection: ACTIVE → PAUSED; Customer access: CAEO_STATE_ENABLED or CAEO_STATE_BLOCKED →
  CAEO_STATE_BLOCKED_BY_SUPPLY; Supply obligation: (new) → OPEN (reactive) and an ISP renewal task in TAS
  (recharge-to-isp-renewal 02-lifecycles, Connection, Customer access, Supply obligation). Plan rows (customer backend)
  and the customer entitlement end (Customer Access Entitlement OS), which run on regardless.

### Q2 · Why does it happen?

1. **Intake does not read supply.** Support Resolution OS takes the newest connection in any state and treats access
   as enabled; only the chat's plan-expired gate filters, and a customer who has just paid passes it (core §7.5; step 2
   §3; step 1 §3). So a supply-side cut and a field fault produce the same restore task.
2. **The two CSP tasks are not linked.** The CSP gets a restore card and, for a paused connection with customer days,
   an ISP renewal card, one list, nothing joining them (step 2 §3; 01-actions, CSP owner, "open the restore task": the
   feed is one list across families). The CSP may visit a house whose fix is an ISP renewal on its own portal. The
   visiting Technician sees even less (ISS-SERVICE-57 (Medium)).
3. **The ISP renewal clocks may not tick.** The window sweeps' scheduler is removed and nothing in the code read calls
   the sweeps or the expiry poll (recharge-to-isp-renewal core §7.2), so expired windows are found late, often by a
   recharge. A customer with no days at the window's end gets no proactive ISP renewal task at all (step 8, "No customer
   entitlement left at the pause"). So the customer who returns and pays can be the one who triggers the pause.
4. **Nobody tells the customer what kind of problem it is.** Record messages carry a turnaround time only; nothing
   names a supply interruption, the CSP's ISP renewal, or a visit (01-actions, Customer, "create the record",
   "Messages: read updates"; recharge-to-isp-renewal core §7.8).
5. **Paid days are not protected.** Days run from activation; the apology's hours are not applied; the plan refund is
   manual and leaves the days in place (above). Courtesy is offered where something may be owed (an apology coupon:
   step 7 §3).
6. **Built is not the same as working.** Whether anything acts on access state to change service is UNKNOWN (recharge
   step 4 §7; core §9): the whole supply chain of states may describe the cut without causing it, or describe it wrongly.

### Q4 · What else moves if this changes?

- **Support Resolution OS intake** (service task, its subtype and executor) and **TAS** (whether a restore task is
  created; how the ISP renewal task is shown).
- **Customer Access Entitlement OS**: access state as an intake input, and the customer entitlement end if days are
  extended; its *customer entitlement refreshed* to the Renewal Validator, which can re-send window approaching and so
  open proactive obligations (recharge step 4 §2).
- **Customer backend plan rows and timeline events**: the plan end the customer sees, reminders, the day-15 lapse check
  (which runs from the plan end and starts a pickup: recharge 02-lifecycles, clocks), the autopay debit timing (37 hours
  before the end), recharge-offer audiences (days since plan end) (recharge step 2 §3, 02-lifecycles clocks).
- **netbox-recovery**: a later plan end moves the lapse check, so the pickup start moves with it. Granting days through
  the bulk outage-compensation plan instead would close the deposit order and run the rescue (netbox-recovery core §8;
  recharge step 2, "Free outage-compensation plan").
- **Quality OS**: fewer restore tasks for supply cuts; ISP renewal work is not in the four quality metrics in the folder.
- **Compensation OS**: none from extending days, if the extension is access fairness, not billing (CAEO OS INV-CAEO-10).
- **Legacy service record and the customer-backend compensation counts** (step 7 §3) if fewer service records are made.
- Effects beyond the hand-off rows in this folder and recharge-to-isp-renewal are unchecked.

### Q10 · Is this the right place to intervene?

The visit is the symptom of a routing decision taken at step 2 without the one fact that matters here: is supply down
on the CSP's ISP side? The cause sits upstream in recharge-to-isp-renewal (an ISP renewal window found late, a pause
on the day of the recharge). Two places beat improving the visit: intake (step 2), where the visit can be removed
outright for a supply cut, and the ISP renewal clocks (recharge-to-isp-renewal steps 6 and 8), where the blind window
can be removed. The second belongs to the other folder. In systems terms (10-Wiom-Systems-Thinking §2, §4):
**information flows** (intake, customer and CSP each lack the supply fact), **rules** (the paid days run through a cut
nobody caused the customer), and a **missing balancing loop** (the window sweeps that would ask the CSP to renew before
the customer is cut).

### Q3 · What can change, and what can't?

- **Hard limits** (00-Wiom-Company-Context §5, §7). Cash-flow fit leads: a design that makes this customer pay twice for
  the same days fails it; one that protects the days passes. Platform: the ISP renewal stays the CSP's act on its own
  portal; Wiom does not take over the ISP relationship. Structural boundary: the CSP does not collect or price anything
  here.
- **Settled positions.** Pay-as-you-go: Wiom carries revenue volatility (Tradeoffs §3); the customer belongs to Wiom,
  who holds the front line of support (§2). Automation over headcount (§9): the day protection must be system-made, not
  a Wiom CX team refund.
- **Customer principles** (11 §3, §5, §9). Our delay does not consume what they paid for (P2) is the principle this
  turns on; response scales to verified harm (C2), so days come back by measured no-service time, not by complaint;
  courtesy is not compensation (P8), so an apology coupon does not discharge the days; one fact, one owner (C1) for the
  plan end; value is never silently absorbed (P7).
- **Owning OS: Customer Access Entitlement OS** (`02-os-context/01-csp-os/Customer_Access_Entitlement_OS_v2.md`), owner
  of customer entitlement and access (System Terminology §2.2). Rules the design keeps:
  - It is the single authority for resolved access, and Support Resolution OS must consume it as a mandatory
    classification input (§1, §8 writes-to, INV-CAEO-01). Support Resolution OS's own spec says a BLOCKED_BY_SUPPLY
    customer gets no CSP restore task (Support_Resolution_OS_v2 §7.4, read for P1).
  - CAEO_STATE_BLOCKED_BY_SUPPLY keeps the entitlement clock running and counts disruption; T7 extends the entitlement
    by verified supply-disruption time above P_CAEO_EXTENSION_THRESHOLD; no manual path; not a billing event (§3, §5
    lever 3, §6 T7, INV-CAEO-06, -07, -09, -10). The app shows "service interrupted", not "recharge needed" (§3, §10).
  - A BLOCKED customer on an ACTIVE connection never touches CSP quality (INV-CAEO-04).
  - It never writes back to Connection Lifecycle OS (INV-CAEO-02).
- **Where the code breaks the OS** (flag): intake treats access as enabled, against Support Resolution OS §7.4 and
  CAEO §8 (step 2 §3); the folder's Customer access lifecycle has no T7 extension and no service in the repos read acts
  on access state (recharge 02-lifecycles, Customer access, intro); the "service interrupted" message is not sent
  (recharge core §7.8).
- **Open with a person:** the pending, unmerged v1.6 amendment proposes removing T7 entirely as a "domain boundary
  correction" (CAEO OS §5). If it passes, day protection needs another owner (the customer-side Recovery OS, which owns
  "restorative orchestration after a service failure", System Terminology §2.3, is the evident candidate; I did not read
  it). Also: the plan end the customer sees lives in the customer backend's plan rows, while the entitlement end lives
  in Customer Access Entitlement OS and is overwritten, never stacked (recharge 02-lifecycles, Measures and clocks): two
  stores of one fact (C1). Which one an extension writes is an owner decision.

### Q5 · What's already broken or unknown nearby?

- **Unknown, and load-bearing:** what a pause does to the customer's internet, and what stops or restores it
  (recharge core §9; step 8 §7). The design uses supply evidence for routing, so it must also check the Netbox's ping or
  data use, not the state alone.
- **ISS-RECHARGE-13** (a recharge lands on the newest connection in any state): the supply check must read the live
  connection.
- **ISS-RECHARGE-04, -09, -33** (anyone with a token can create a recharge confirmed; the customer backend's plan routes
  check no caller): the extension must not be grantable through those routes.
- **ISS-RECHARGE-01, -03** (an ISP renewal confirmation can name any CSP, and older routes confirm with fresh ids): a
  renewal claim is not proof the customer's internet is back; close the customer's case on a ping or data check.
- **ISS-RECHARGE-08** (bulk obligation route): not reused.
- **ISS-SERVICE-23 (High)** (apology hours never applied): the design replaces the quoted hours with the applied days,
  or the two contradict each other.
- **ISS-SERVICE-01 (Critical)** (Resolve on the CSP's word): a restore task kept for a field fault still closes this way;
  the day protection must end on a check, not on RESOLVED.
- **ISS-SERVICE-02** (intake accepts any caller): an intake that can suppress a visit must not be callable by anyone.
- **ISS-SERVICE-30, -63** (open-record and recently-resolved gates miss records or mis-time the window): the customer may
  raise the same cut twice; the link to the supply case must catch it.
- **ISS-SERVICE-57 (Medium)** (the Technician sees no recharge or kit notice): if a visit does go ahead, the supply fact
  must reach the Technician too.
- **Unknowns:** the timeline executor and the window-sweep caller (recharge core §7.2, §9); what the newer record service
  sends (core §9).

### Options

| # | Option | Kind | What changes | Main weakness |
|---|---|---|---|---|
| 1 | **Supply-aware intake.** At intake, Support Resolution OS reads Customer access, the connection and the ISP renewal window. When supply is down (CAEO_STATE_BLOCKED_BY_SUPPLY, or a window ended with no ISP renewal confirmed) and the Netbox's own reading agrees, it creates no restore visit: it links the customer's record to the open supply obligation, and that obligation's ISP renewal card says a paying customer is waiting. A field fault still gets a visit | Removes a step (the visit) for supply cuts; merges the two CSP tasks into one | Intake rule, link, ISP renewal card | Rests on the supply states matching what the customer feels |
| 2 | **Make the ISP renewal clocks tick.** Give the window sweeps and expiry poll a caller, so the CSP is asked before the window ends and recharges stop revealing expired windows | Different place: recharge-to-isp-renewal steps 6 and 8 | Scheduler for existing sweeps | Lapsed customers still get a gap on return (no proactive task without customer days); owned by the other folder |
| 3 | **Tell both sides.** The customer's record message says what kind of problem it is ("service interrupted on the supply side" or "a visit is needed") and that paid days are protected; the CSP's restore card shows the connection's paused state and links the ISP renewal card; the Technician sees the same | Information flow only | Messages, CSP gateway, both apps | Visit still goes out for supply cuts; days still not protected |
| 4 | **Protect paid days.** Extend the customer's plan end by verified no-service time: supply disruption measured as CAEO's spec already defines (T7), and, for field faults, the time from intake to a passing connection check while the Netbox showed no data | Rules and money (days, not money) | Customer backend plan end and Customer Access Entitlement OS entitlement end | Needs the one-owner decision for the plan end; T7's future is open (Q3) |
| 5 | **Remote check before a visit.** For a no-internet report within a window after a recharge, run the Netbox ping, data use and supply state first (Wiom Hub's network diagnostics already read ping and run speed tests: step 6 §5) | Different place: step 1/2; removes visits for non-field causes | Booking service or Support Resolution OS check | Diagnoses, but on its own neither routes the fix nor protects the days |

**Removes or merges a step:** option 1. **Different place in the journey:** option 2 (upstream, other folder) and option 5.

### Recommendation · Options 1 and 4 together, "supply-aware intake with protected days", carrying option 3's messages

**Rules and states.**
1. *Read supply at intake.* Support Resolution OS asks for the customer's live connection (not the newest in any
   state), its Customer access state, and whether its ISP renewal window has ended unconfirmed. It also reads the
   Netbox's latest ping or data use.
2. *Route by cause.* Supply down and the Netbox reading agrees (no data, or reaching the Netbox but no upstream): no
   restore visit. The service task is created (the count is kept), classified as a supply block, and linked to the open
   supply obligation; if none is open, one is opened, as CAEO's spec requires on entry to blocked by supply. Anything
   else: a normal restore task, as today. No person decides the route.
3. *One CSP card.* The ISP renewal card for that connection shows "a paying customer has reported no internet". The
   restore card, if one exists, shows the connection's supply state and links to the ISP renewal card. The fix stays the
   CSP's ISP renewal.
4. *Close on evidence, not on a claim.* The customer's case closes when the connection is ACTIVE again and the Netbox
   shows data, not on the CSP's ISP renewal claim alone (ISS-RECHARGE-01) or on RESOLVED (ISS-SERVICE-01).
5. *Days come back automatically.* The verified no-service time (the blocked-by-supply interval, or intake to passing
   check for a field fault, above a threshold set as a setting) is added to the customer's plan end, once, and shown to
   the customer with the new end date. It is not money and not a refund (INV-CAEO-10), and it is not the apology coupon.
   It replaces the hours the apology quotes today (ISS-SERVICE-23). It is applied through an extension, never through a
   new plan activation, so it does not close a deposit order or run a rescue (Q4).

**Information flow.** The customer is told, in plain words, which kind of problem it is, that no visit is needed when
it's supply side (or who is coming when it's not), and that the days lost will be added back; then the new end date.
The CSP sees one card that says why it matters now. The Technician, if sent, sees the same supply line. The customer is
never shown the CSP's ISP renewal internals (CAEO OS §10).

**Money.** No money moves to or from anyone. Wiom gives back days it already sold, which is the cost of pay-as-you-go
volatility Wiom chose to carry (Tradeoffs §3).

**Who does what.** The CSP renews the ISP plan, as it must already, and makes fewer wasted visits. The system extends
days. The Wiom CX team stops hand-refunding outage days. Someone must own reactive obligations the CSP does not act on:
CAEO's spec says it does not escalate (§0), and the ISP renewal card's urgency ladder never moves (recharge core §8,
attention row). That owner is a question for a person.

**Total cost and shifted burden (Q7).** Build: medium. One intake read and routing rule in Support Resolution OS, a link
to the supply obligation and a line on TAS's ISP renewal card, customer messages, an extension write in the customer
backend and Customer Access Entitlement OS, and a ping or data read at intake. Running: low; fewer visits, fewer refund
requests. Burden moves from the customer (who today absorbs the days) and the CSP (wasted visits) onto Wiom's revenue,
for verified no-service days only. Judgement: worth it; it also removes supply-caused restore tasks from the CSP's
quality rows, which today count against the CSP for a task it could not have fixed by a visit.

**Cases outside the normal path (Q8).**
- *Supply states say paused but the Netbox shows data*: the states are wrong or a pause doesn't cut service; route as a
  normal restore task, and log the mismatch (it answers the UNKNOWN).
- *Supply looks fine but the Netbox shows nothing*: a field fault or a dropped recharge (recharge step 4, "lost"); a
  visit, and the customer told so. A recharge that never reached the CSP platform (ISS-RECHARGE-21) needs its own
  reconciliation; flag it to the recharge owner rather than visiting.
- *The CSP never renews*: the reactive obligation stays open with no escalation; the customer's days keep accruing back,
  but the customer has no internet. Needs an owner and a ladder (question below).
- *The customer's days run out during the cut*: the extension is applied before the end, so the lapse check moves with
  the plan end and no pickup starts for a customer who paid.
- *Several reports for one cut*: linked to the same obligation; one extension, not one per report.
- *Two connections* (the newest is a fresh booking): the live connection is read, not the newest (ISS-RECHARGE-13).
- *Abuse*: days come back only from system-measured no-service time; a customer cannot get days by reporting, and no
  plan route without a caller check can grant them (ISS-RECHARGE-33).
- *A recharge-expired customer* (no paid days): unchanged; the chat's plan-expired gate sends them to recharge.
- *A visit already booked when the supply case is found*: the restore task is cancelled with a reason the CSP is shown,
  not silently (unlike today's cancellations: 01-actions, "Pushes: read updates").

**What else moves (Q4)** is above; the plan-end effects on reminders, autopay, the lapse check and offers are the ones
the implementation stage must walk.

**How it avoids the nearby issues (Q5):** routes on live connection plus the Netbox's own reading, closes on evidence,
extends days through no unchecked route and never through a new plan, and replaces the unapplied apology hours.

### Q6 · How would we know it worked?

Queries I would run (identifiers to confirm against the analytics layer):
- **Baseline, how common the pattern is.** Service tasks raised within 24 and 48 hours after a captured recharge, as a
  share of all service tasks; for those, at intake: Connection state, Customer access state, whether an ISP renewal
  window had ended unconfirmed, whether an ISP renewal task was open for the same connection.
- **Settle the unknown.** For connections while PAUSED vs ACTIVE, the Netbox's daily data use (the data the Wiom Hub
  network diagnostics read; recharge core §9 notes it is already visible per connection): does a pause mean no service?
- **Blind windows.** Pauses whose window expiry was sent within minutes of a *customer entitlement refreshed* (the
  recharge revealing an expired window).
- **Cost to the customer today.** Hours from intake to the first data seen again; customers who recharged again before
  their case closed; plan refund requests citing no internet.
- **After the change.** Restore visits avoided; time from report to service back for supply cuts; extensions applied
  and their size; repeat reports per cut; re-recharges during a cut (target: none forced by the cut).

### Q9 · Known and assumed

- **Known:** intake does not read supply; the two CSP tasks are unlinked; the customer is not told the cause; paid days
  are not protected; recharges can reveal an expired window and pause the connection the same day.
- **Assumed:** that recharge-day cuts are often supply-side (an ISP plan not renewed in time) and that the supply states
  (PAUSED, blocked by supply) match what the customer actually experiences.
- **The assumption that could overturn it:** if a pause has no effect on service and recharge-day cuts are mostly field
  faults or coincidence, option 1 removes almost no visits and the design shrinks to options 3 and 4 (tell the customer,
  protect the days). The "settle the unknown" and baseline queries test it.
- **Second:** that T7-style extension survives. If the v1.6 amendment removes it, the days rule needs a new owner
  before it can be built.

### Questions for a person, and what the implementation stage must confirm

- Owner: does the pending v1.6 amendment (remove T7) stand? If so, which system owns giving back verified no-service
  days (Recovery OS?).
- Owner: which store is the customer's plan end, the customer backend's plan rows or Customer Access Entitlement OS's
  entitlement end, for the purpose of an extension (one fact, one owner)?
- Owner: who acts when a CSP does not renew the ISP plan while a paying customer waits?
- Network owners: what does a PAUSED connection do to the customer's internet, and what restores it?
- Implementation: whether Support Resolution OS can read Customer access and the Renewal Validator's window at intake
  on authenticated routes; how intake gets the live connection rather than the newest; where the Netbox's ping and data
  use can be read at intake (step 1 §7: the ping route's service is unknown).

### FACTS RELIED ON (P3)

1. Intake takes the newest connection in any state and treats access as enabled; a paused connection becomes a restore task beside the open ISP renewal task, unlinked: folder `steps/02-service-task-created.md` §3; `00-core.md` §7.5, §8 (recharge-to-isp-renewal shared row).
2. The chat's plan-expired gate is the only filter; a paid customer passes: `steps/01-problem-raised.md` §3; `02-lifecycles.md` (Chat session, A → B).
3. Record messages give a turnaround time only, no who or when: `01-actions.md` (Customer, "create the record", "Messages: read updates").
4. "Visit anyway" is shown only for the recharge-expired subtype, keyed by problem type, CSP app only: recharge-to-isp-renewal `00-core.md` §8 (out-row to service-task-to-resolution); `steps/03-csp-works-task.md` §3; ISS-SERVICE-57.
5. A recharge can reveal an expired window and the connection is paused at once (blind window): recharge-to-isp-renewal `steps/04-recharge-validated.md` §2, action 5.
6. A recharge on a paused connection blocks access by supply and opens a reactive obligation; the CSP must renew before service: recharge-to-isp-renewal `steps/04-recharge-validated.md` (business branches); `02-lifecycles.md` (Customer access, CAEO_STATE_BLOCKED → CAEO_STATE_BLOCKED_BY_SUPPLY).
7. No customer days at a window's end means no task; the connection waits paused for the next recharge: recharge-to-isp-renewal `steps/08-isp-renewal-outcome.md` (business branches).
8. The sweeps and expiry poll have no caller in the code read: recharge-to-isp-renewal `00-core.md` §7.2.
9. Nothing read switches internet on access state; what a pause does is UNKNOWN: recharge-to-isp-renewal `00-core.md` §7.7, §9; `steps/08-isp-renewal-outcome.md` §3, §7; `02-lifecycles.md` (Customer access, intro).
10. Plan days start at activation, not first ping; the entitlement end is overwritten, never stacked; a new plan starts at the current end or now: recharge-to-isp-renewal `02-lifecycles.md` (Measures and clocks); `steps/02-customer-recharge.md` §3.
11. No path applies the apology's quoted hours; the only compensation route is the bulk outage-compensation plan: folder `steps/07-reopen-and-after.md` §3, §5; ISS-SERVICE-23.
12. A plan refund is raised and decided by the Wiom CX team and changes no plan row: recharge-to-isp-renewal `steps/02-customer-recharge.md` (business branches, "Plan refund").
13. The bulk outage-compensation plan runs a plan activation that closes the deposit order and can rescue: recharge-to-isp-renewal `steps/02-customer-recharge.md` (business branches); netbox-recovery `00-core.md` §8.
14. A later plan end moves reminders, the day-15 lapse check and the autopay debit: recharge-to-isp-renewal `02-lifecycles.md` (clocks table).
15. The ISP renewal claim rests on the caller's word: recharge-to-isp-renewal `00-core.md` §7.4.
16. The ISP renewal card's urgency ladder never moves: recharge-to-isp-renewal `00-core.md` §8 (`threshold-attention-ladder` row).
17. Resolve closes on the CSP's word: folder `00-core.md` §7.2.
18. Customer Access Entitlement OS: single access authority; mandatory input to Support Resolution OS; blocked by supply keeps the clock running; T7 extension by verified disruption; not billing; no CSP quality effect for blocked customers; customer messages; v1.6 proposes removing T7: `02-os-context/01-csp-os/Customer_Access_Entitlement_OS_v2.md` §0–§3, §5, §6, §8, §9, §10. Support Resolution OS §7.4 (blocked by supply suppresses a CSP task), read for P1.

### Files read (P3)

- Folder: `00-core.md`; `01-actions.md` (Customer, CSP owner, Technician); `02-lifecycles.md` (Service task, Restore task, Chat session, Connection, Measures and clocks); steps 2, 1, 3 (router row on lapsed plans, missed ISP renewals and expired recharges); step 7 (gap: whether paid days or compensation come back).
- Sibling recharge-to-isp-renewal: `00-core.md`; `02-lifecycles.md` (Customer access, Connection copy, Supply obligation, Connection, Measures and clocks); `steps/02-customer-recharge.md`, `steps/04-recharge-validated.md`, `steps/08-isp-renewal-outcome.md` (router row "the customer paid, yet … the recharge has no service").
- Sibling netbox-recovery: `00-core.md` (bulk outage-compensation plan effects).
- Global: `00-Wiom-Company-Context.md`, `02-Wiom-Strategic-Tradeoffs.md`, `Wiom-System-Terminology.md` §2; `10-Wiom-Systems-Thinking.md`, `11-Wiom-Customer-OS-Principles-WIP.md`, `14-Customer-Persona.md`, `15-Wiom-Evidence-Principles-WIP.md`.
- OS: `02-os-context/01-csp-os/Customer_Access_Entitlement_OS_v2.md` (§0–§13); Support Resolution OS §7.4 (already read for P1).
