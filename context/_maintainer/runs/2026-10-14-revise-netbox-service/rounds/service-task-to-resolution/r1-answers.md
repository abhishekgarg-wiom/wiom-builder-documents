# Round 1 answers: service-task-to-resolution

Solver run 2026-10-15. The problems file numbers them N1–N3; they are answered here as P1–P3 in that order.
Folder paths are relative to `context/04-workflow-context/service-task-to-resolution/` unless stated. "core" is
`00-core.md`, "actions" is `01-actions.md`, "lifecycles" is `02-lifecycles.md`, "SR OS" is
`02-os-context/01-csp-os/Support_Resolution_OS_v2.md`, "Quality OS" is `02-os-context/01-csp-os/Quality_OS_v2.md`.
No data access: every number below is a code default named by the folder or an OS default, never a live value.

---

## P1 · The same fault keeps coming back, and the customer can only ask for another short visit (N1)

### Checking the reporter's claims first

| Claim | What the folder shows |
|---|---|
| "The last person told me it was fixed" | No message tells the customer when a CSP or Technician resolves; only a Kapture closure sends "resolved" (actions, Customer: Messages: read updates; core §7.10). So "told it was fixed" came in person at the door, or from a Kapture closure. |
| "Each time a technician … does the same quick fix and leaves before I know if it will last" | Consistent. Resolve is allowed straight from PENDING_ACCEPTANCE and from ASSIGNED_TECHNICIAN with no start or diagnose step (lifecycles, Restore task; step 3 §3 "Not live in the apps"); the connection check runs only for the two no-internet subtypes and any answer resolves (step 4 §3, ISS-SERVICE-01 (Critical)); the customer-verification route has no caller, so the customer is never asked (lifecycles, Customer check result: "The customer is never asked"). |
| "I don't know how to ask for anything other than another short visit" | True. The customer's only moves are: report again in chat, "same issue" (only for a record updated within 48 hours, and refused if resolved more than 48 hours ago, ISS-SERVICE-63 (Medium)), a direct reopen button (48-hour window), the helpline, or "still facing the issue", which changes nothing (ISS-SERVICE-59 (Medium)) (actions, Customer rows; step 7 §2). No path asks for a different kind of help. |
| "I'm scared I'll be told to wait and see" | Partly what the chat does. After a CSP resolve the legacy record stays OPEN (ISS-SERVICE-16 (High)), so a new chat report hits the open-record gate and is shown the old record with a 4-hour turnaround time and a contact card; no new record and no new service task are created (step 1 §2 "Open record found"; step 7 §2 "CSP resolved, legacy record still OPEN"). That is a "wait" answer to a recurrence. |
| "Fourth time" with technicians "doing what the last three did" | The folder cannot confirm the count, but it shows the system cannot see it either: a recurrence outside 48 hours is a new, unlinked service task; inside 48 hours it is linked, but Quality OS ignores the link (lifecycles, Measures and clocks: "a recurrence scores as a new fault"); and the restore drilldown's block for a connection's earlier problems is always empty because the CSP gateway sends no entries (lifecycles, Restore task intro). The visiting Technician is not shown that this is a repeat. |

### Q1 · Where does this problem live?

- **Steps.** It shows at step 7 (the recurrence and its re-raise) but is produced at step 4 (Resolve and close: what counts as fixed) and step 3 (the visit: no diagnosis, no history). Upstream of step 3 is step 2, which creates each recurrence as a new task with its own deadline (step 2 §2, action 4).
- **Actors and actions.** Customer: *Customer app chat: report an internet problem*, *same issue*, *reopen the record*, *say it still does not work* (actions, Customer). Technician: *Technician App: Resolve* (actions, Technician). CSP owner: *CSP app: Resolved* (actions, CSP owner).
- **Records.** Service task (each recurrence a new task, reopen lineage only inside the 48-hour reopen window); Restore task; System check result (NOT_RUN for every subtype outside the two no-internet ones, and FAIL still completes the task); Customer check result (stays NOT_RUN); Legacy service record (stays OPEN after a CSP resolve); Chat session (B open-record gate, C_ASK_SAME) (lifecycles, those sections).

### Q2 · Why does it happen?

1. **Resolution is the CSP's word** (core §7.2). Service task: ASSIGNED, ESCALATED → RESOLVED on the system check with no gate; every close is recorded "system verified", customer outcome "not required" (step 4 §3; ISS-SERVICE-07). The quick fix and the real fix look identical to every record.
2. **The score pays for speed of closure, not durability** (core §7.7; lifecycles, Measures and clocks). Each service task is scored only on its own turnaround flag; a reopen gets its own deadline; Quality OS ignores the reopen flag and lineage. A quick fix that fails in three days can score as two on-time resolutions (step 7 §6, ISS-SERVICE-01 note).
3. **The Technician is pushed toward a fast close.** The Technician App's Resolve opens a screen promising "₹20 for every task completed within the defined time", which nothing pays (actions, Technician: Resolve; ISS-SERVICE-48 (High)). A fast close is what the screen rewards.
4. **No different treatment exists on the main path.** Diagnose (with four Netbox fault codes, none for wiring) is in TAS but no live app sends it (step 3 §3). The app Netbox swap sits behind a remote flag that is off by `code default` (step 6 §1). Reclassification to the platform has no caller (lifecycles, Service task: RECLASSIFIED_TO_PLATFORM). Escalation never reaches anyone who works it (step 5 §3). So a repeat can only become another identical restore task.
5. **Nobody sees the repeat.** The earlier-problems block is empty for CSP and Technician (lifecycles, Restore task); Kapture shows nothing of the service task (actions, Wiom CX team). The only repeat-fault count in the code read is the customer backend's per-plan-cycle count of service-type records, used only to pick apology buckets (step 7 §5 precedents).
6. **The customer's re-raise path is fragile and window-bound.** 48-hour reopen windows measured from different moments (ISS-SERVICE-63); the open-record gate after a CSP resolve; "still facing" does nothing (step 7 §2 branches).

### Q4 · What else moves if this changes?

- **Quality and money.** The quality signal and the turnaround flag feed resolution timeliness and long-open, which are part of the quality verdict that sets bonus eligibility in Compensation OS (core §8 row `quality-compliance-ladder`; step 4 §3). Holding a resolution open longer, or tying a recurrence to its earlier task, moves both metrics.
- **Escalation ladder.** Any task not resolved by the first-response window is escalated at tier 0 and its card cancelled, because first response never leaves TAS (step 5 §3; lifecycles, Service task: ASSIGNED → ESCALATED). Any design that keeps a task open longer collides with this.
- **Customer messages and compensation.** The legacy record, Kapture, and the customer backend's apology (hours promised, never applied, ISS-SERVICE-23 (High)) all follow the legacy record, not the service task (step 7 §3).
- **Netbox custody.** A repeat that is a Netbox fault ends in a swap; the app swap moves custody of two Netboxes and starts the old one's hand-back in netbox-recovery; a Wiom Hub swap moves no custody (ISS-SERVICE-65 (Critical)) (step 6 §3; core §8 netbox-recovery row).
- **ISP renewal.** A connection PAUSED for a missed ISP renewal reads to the customer as supply down and becomes a restore task for the same CSP, with nothing linking it to the open ISP renewal task (core §8; step 2 §3 "Customer access"); in recharge-to-isp-renewal, what the customer gets while PAUSED is UNKNOWN (that folder's step 8, "What the customer gets while paused", and its core §9). A repeat fault can be a repeated pause.
- **CSP workload** (links to P2): longer visits on repeats load the same technicians.
- Cross-folder effects checked: the hand-off rows to netbox-recovery and recharge-to-isp-renewal (this core §8; recharge-to-isp-renewal core §8 and §9). Not checked: earnings (no folder), outage-flow (no folder). The interdependence context is not built.

### Q10 · Is this the right place to intervene?

The symptom is at step 7, but step 7 only re-runs steps 2–4. The cause is two missing loops (10-Wiom-Systems-Thinking §4): a **balancing loop** that checks a fix held (the OS defines it, PENDING_VERIFICATION, but nothing calls it), and an **information flow** that tells the person at the door this is the fourth time. A third point, **rules**, is what the score pays for. Improving step 7 (an easier reopen) alone would bring the customer more identical visits faster. Removing the need for step 7 — the system, not the customer, notices the fault came back and keeps it on the same case — works better, and it has to be paired with a change at step 3 so the next visit is actually different.

### Options

1. **Remove a step: no fix is final until it holds** (merges step 7's reopen into step 4). For a repeat case, Resolve moves the service task to PENDING_VERIFICATION instead of RESOLVED; a watch period follows in which a no-ping reading or a customer report puts the same task back to ESCALATED on the same clock; the customer is asked once whether it is working. The customer never has to re-raise inside the watch. This is the OS's own verification model (SR OS §4.3, §7.7, §7.8) applied to repeats.
2. **Rules at intake: a repeat gets a different response.** Support Resolution OS marks a task as a repeat from the connection's own service-task history over a lookback longer than the reopen window, and routes it to the OS-allowed DIAGNOSTIC_CHECK response family instead of RESTORE (SR OS §7.4 layer 2). The restore task carries the history; Resolve needs a recorded diagnosis (including wiring and installation faults, which TAS lacks); a device diagnosis opens the swap.
3. **Different place: the score.** Quality OS reads the reopen lineage, as the OS says it should (`reopen_count` is "a repeat-failure signal", SR OS §7.3), so a fix that fails within the window is scored against the earlier resolution rather than counted as a fresh on-time one. Changes the CSP's incentive without changing the visit.
4. **Different place: before dispatch.** For a repeat, a Wiom-side remote check of the Netbox (Wiom Hub's network diagnostics already read ping, device data and a live speed test: actions, Wiom CX team) runs before a CSP is sent, to separate Netbox, upstream supply and home wiring faults.
5. **Front end only: a "this keeps happening" button** in chat that creates a linked case flagged repeat and tells the customer what will be different. Cheap, but it rests on the customer's act through routes that take no identity (ISS-SERVICE-09 (Critical)); not recommended alone.

### Recommendation: a repeat-fault path (options 2 and 1 together, for repeats only)

**Rules.**
- Support Resolution OS marks a service task as a **repeat** when the same connection had a service-issue task resolved within a lookback (a parameter; the number is for the owner, not stated here). Detection reads Support Resolution OS's own history on the connection, never a customer's reopen.
- A repeat takes the DIAGNOSTIC_CHECK response family. Its restore task cannot be resolved without a recorded diagnosis from a fixed list that includes wiring, installation and upstream supply as well as the four Netbox codes; a Netbox diagnosis offers the app swap (which needs the swap flag and Asset Custody OS's callback scheduler on: step 6 §4).
- Resolve on a repeat moves the service task to PENDING_VERIFICATION, not RESOLVED. It resolves only when the connection holds through a watch period (ping from router outage detection, since the telemetry step is a stub: lifecycles, Service task: PENDING_VERIFICATION row) and the customer has not said no. A no from the customer, or the fault returning in the watch, returns the same task to ESCALATED on its original clock (SR OS INV-SR-16, INV-SR-21). What silence means at the end of the watch is a decision for a person (see Questions).

**Information flow.**
- The CSP and Technician drilldowns show the connection's earlier problems, when each was closed, by whom and with what diagnosis (fills the empty earlier-problems block). Both apps show it: the Technician is the one at the door.
- The customer is told, unprompted, that this is being treated as a repeat, what the visit will check, and that Wiom will ask them whether it held. One question at the end of the watch, no form.
- The Technician App's ₹20-per-task screen is removed (it rewards speed and promises money nothing pays).

**Money.** No payout or charge per task is added. The repeat's resolution counts once, on the original clock, so a quick fix that fails is no longer scored twice as on time. Customer compensation for the outage (the children's missed classes) stays a separate question: the apology's hours are never applied today (ISS-SERVICE-23); this design must not promise any.

**Who does what.** The system detects and routes the repeat, watches the connection and asks the customer. The CSP or Technician diagnoses and fixes, and swaps the Netbox where the diagnosis says so. Nobody at Wiom handles a repeat by hand on the normal path.

**What else moves (Q4).** Repeat tasks stay open longer, so (a) they must not be cancelled by tier 0: the first-response event TAS already declares must reach Support Resolution OS before this ships (step 3 §3 "What first response means": only TAS's outbox listener is missing); (b) CSP resolution timeliness on repeats will look worse at first, which is the intended correction but lands on the CSP's verdict and bonus eligibility; (c) app swaps rise, raising old-Netbox hand-backs in netbox-recovery; (d) CSP workload rises on repeats (P2).

**Cost and shifted burden (Q7).** Build: medium — a repeat rule and a diagnosis gate in Support Resolution OS and TAS, a history block in both apps, wiring the existing PENDING_VERIFICATION path and the first-response event, a customer message pair. Run: low, all automated. Shifted burden: onto the CSP (longer, diagnosed visits on repeats; slower closes) and slightly onto the customer (one confirmation). Against 00-Wiom-Company-Context §6 ("service exceeds category expectations", "low downtime") and the governing rule that the customer wins a genuine conflict with the CSP (02-Wiom-Strategic-Tradeoffs, closing section), the CSP cost is named and accepted; it is limited to repeats, so the CSP gate's "taking part" test holds.

**Cases outside the normal path (Q8).**
- *Area outage or upstream supply* behind the repeat: no visit fixes it, and no outage gate exists (core §8 `outage-flow`). The diagnosis list must include upstream supply, and those tasks must not count against the CSP (Risk follows control, 12-CSP-OS-Principles §5 P4); routing them is the OS's zone override, which has no sender today (ISS-SERVICE-13 (High)).
- *Connection PAUSED for a missed ISP renewal*: the repeat is the CSP's own ISP renewal; link it to the open ISP renewal task rather than diagnosing a fault (recharge-to-isp-renewal core §8).
- *Netbox fault with the swap flag off*: the CSP can diagnose but not swap; a Wiom Hub swap leaves custody wrong (ISS-SERVICE-65). The swap flag and callback scheduler are prerequisites, or the case stalls.
- *Customer never answers the confirmation*: silence must not count as confirmed for repeats (see Questions); the watch reading decides.
- *Customer says no to keep getting visits*: the verification-response route takes any caller today (ISS-SERVICE-02 (Critical)); it needs an identity check and should weigh the ping reading.
- *CSP diagnoses "Netbox" to escape*: the OS already names a high reclassification rate per CSP as a gaming signal to Enforcement (SR OS §7.4); swap commits on self-attestation are not proof (ISS-SERVICE-05, ISS-SERVICE-07).
- *Connection deactivated during the watch*: Service task → UNRESOLVABLE as today (lifecycles, Connection row).
- *Exiting CSP*: no restore task is created at all (ISS-SERVICE-64 (High)); the repeat path inherits that gap.

**Issues it touches and how it avoids leaning on them (Q5).** ISS-SERVICE-01 and ISS-SERVICE-07: the design adds a gate rather than scoring on RESOLVED, and must record the true verification method. ISS-SERVICE-09: repeat detection uses Support Resolution OS's history, not customer reopens. ISS-SERVICE-16 and ISS-SERVICE-61: the confirmation question comes from the service task side and is not the rating, which credits the current CSP and counts every post. ISS-SERVICE-63 and ISS-SERVICE-59: the customer no longer needs the 48-hour reopen to reach a repeat. ISS-SERVICE-46 and ISS-SERVICE-65: the swap leg must not promise a Wiom hand-off, and Wiom Hub swaps must be brought into custody before repeats lean on swaps. Unknowns: the ping route (step 1 §7), the Connection Validation Service's check (step 4 §7), and which chat messages carry reopen buttons (core §9).

**Q3 · What can and can't change.** Cash-flow fit (00-Wiom-Company-Context §5 test 1): no cost to the customer; passes. Platform (test 3): the CSP still maintains the connection; Wiom checks its own Netbox; passes. Customer OS principles: "Response scales to verified harm" (11 §3 C2) — a fourth failure is verified harm and earns a different response; changing what counts as **resolved** is a change to "a kind of truth" (11 §9.3), but the OS already defines resolution as verified, not declared (SR OS §4.1 RESOLVED, §7.7), so this implements the OS; the code diverges from it (no caller of the task-resolution route), which this design flags rather than invents. CSP gate (12 §2): customer at volume and across CSPs improve; taking part holds; standing improves (the CSP is shown the history and can say "this has happened before, I checked X"). Owning OS (Support Resolution OS): DIAGNOSTIC_CHECK is an allowed response family (§7.4), so routing to it is configuration within the family (§1 governing principle, INV-SR-05); a new "repeat" subtype needs a registry update and product sign-off, not an amendment (§7.4 layer 3); using connection history as a classification input is new and needs the OS owner (INV-SR-02 requires determinism, which a fixed lookback keeps). Divergences flagged: the OS's reopen rule resumes the clock from the original intake and treats a reopen as the same complaint (§4.3 reopening rule), while the code creates a new task with its own deadline and Quality OS ignores lineage (lifecycles, Measures and clocks); the OS's verification model is unbuilt.

### Q6 · How would we know it worked?

- Repeat rate: share of connections with another service-issue task within 7, 14 and 30 days of a resolution, before and after.
- Durability: time from resolution to the next intake on the same connection.
- On repeats: share resolved with a recorded diagnosis, diagnosis mix, share confirmed by the customer, share returned to ESCALATED in the watch.
- Guard metrics: CSP resolution timeliness and long-open on repeats vs non-repeats; tier-0 cancellations of repeat cards (should be zero); app swaps and old-Netbox hand-backs.

### Known and assumed (Q9)

**Known (from the folder):** the system has no different treatment for a repeat, cannot see one beyond 48 hours, scores each recurrence as new, and lets the CSP close on its word.

**The assumption that could overturn it:** that most repeats are faults a better visit can find and fix at the home (wiring, Netbox), not upstream supply, area outages or ISP renewal pauses that no visit fixes. If repeats cluster by zone and time, or coincide with Connection PAUSED, the right intervention is option 4 plus the outage and ISP-renewal links, not a diagnosis gate on the CSP.

**Data queries** (identifiers from the terminology file where it gives them; others are descriptive):
1. From `complaints`: per connection, count service-issue tasks in rolling 30 days; distribution; share of connections with 3 or more.
2. For each resolved task, hours to the next intake on the same connection; share of recurrences beyond 48 hours (unlinked) vs inside (with `lineage_id`).
3. For connections with 3 or more tasks in 30 days: share of those intakes that fall within a window where 5 or more connections in the same zone had an intake (outage signature); share whose connection was PAUSED at intake (Connection Lifecycle OS state history).
4. Restore tasks on repeats: minutes from creation to Resolve, resolver (owner, Technician, other), System check result mix, subtype mix.
5. Intake channel of repeats (chat vs Kapture/call centre), to see how the customer actually reached a fourth visit given the open-record gate.
6. Repeats followed within 30 days by a Wiom Hub swap (inventory system swap audit) or an app swap (Netbox swap records).

### Questions for a person

- What does silence mean at the end of a repeat's watch period: confirmed, or decided by the ping reading alone? (The OS resolves on silence as TIMEOUT_AUTO_RESOLVED; for repeats that repeats today's failure.)
- Who owns compensation for the hours lost on a repeat (ISS-SERVICE-23; step 7 §5 says the owning folder is an open owner question)?
- Should upstream-supply repeats go to the platform executor, which has no work surface today (core §9)?

### What the implementation stage must confirm in code

- That TAS's first-response event can be wired without other side effects (step 3 §3), and the task scheduler's live setting.
- What the router outage detection ping route returns and how reliably (step 1 §7).
- The feed order and the gateway's earlier-problems field (lifecycles, Restore task).
- Whether the task-resolution and verification-response routes in Support Resolution OS work end to end once called (lifecycles, Service task: PENDING_VERIFICATION rows).

### FACTS RELIED ON

- No message tells the customer a CSP resolved; only Kapture closures send "resolved" — actions, Customer: Messages: read updates; core §7.10.
- Resolve allowed from PENDING_ACCEPTANCE, ACCEPTED, ASSIGNED_TECHNICIAN, IN_PROGRESS — step 4 §3; lifecycles, Restore task.
- Connection check runs only for two no-internet subtypes; any result resolves — step 4 §3; lifecycles, Service task row "ASSIGNED, ESCALATED → RESOLVED, system check"; ISS-SERVICE-01.
- Every close recorded "system verified", customer outcome "not required" — step 4 §3 Labels.
- Customer check never asked; customer-verification route has no caller; telemetry step is a stub; silence resolves — lifecycles, Customer check result; Service task PENDING_VERIFICATION rows; step 4 §2 branch "Customer verification".
- Diagnose, start work and customer check not sent by any live app; four Netbox fault codes, no wiring code — step 3 §3.
- Swap flag off by `code default`; Asset Custody OS callback scheduler off by `code default` — step 6 §1, §3, §4.
- Wiom Hub swap moves no custody — step 6 §1; ISS-SERVICE-65.
- Reclassification to platform has no caller — lifecycles, Service task.
- Reopen: new linked task inside 48 hours; own deadline; Quality OS ignores reopen flag and lineage — lifecycles, Measures and clocks; step 7 §3.
- Legacy reopen 48 hours from resolution; booking service gate from last update — lifecycles, Chat session C → C_ASK_SAME; ISS-SERVICE-63.
- "Still facing the issue" reopens nothing — actions, Customer; ISS-SERVICE-59.
- CSP resolve leaves the legacy record OPEN; a new chat report then finds the open record and creates nothing — step 7 §2 branch; step 1 §2 branch; ISS-SERVICE-16.
- Earlier-problems block is empty — lifecycles, Restore task intro.
- Technician App promises ₹20 per task on Resolve; nothing pays it — actions, Technician: Resolve; ISS-SERVICE-48.
- Only repeat-fault count in the code is the customer backend's per-plan-cycle count — step 7 §5.
- Tier 0 fires on any unresolved task at the first-response window and cancels the card; first response never leaves TAS — step 5 §3; step 3 §3.
- PAUSED connection becomes a restore task for the same CSP, unlinked to the ISP renewal task — core §8; step 2 §3.
- Apology hours never applied — step 7 §3; ISS-SERVICE-23.
- Quality signal and turnaround flag feed resolution timeliness and long-open; verdict sets bonus eligibility — core §7.7; lifecycles, Measures and clocks.
- No outage gate; system-anomaly class has no sender — core §8 `outage-flow`; step 2 §2; ISS-SERVICE-13.
- Exiting CSP gets no restore task — step 2 §2; ISS-SERVICE-64.
- SR OS: DIAGNOSTIC_CHECK allowed for SERVICE_ISSUE (§7.4); reopen rule resumes clock, `reopen_count` a repeat-failure signal (§4.3, §7.3); verification model (§7.7); resolution clock never resets (INV-SR-16); reopens are the same issue (INV-SR-21); high reclassification rate is a gaming signal (§7.4).

### Files read (P1)

- Guide: `context/04-workflow-context/USING-WORKFLOW-CONTEXT.md` (full).
- Folder: `00-core.md` (full); `01-actions.md` (full, read past the routed Customer, CSP owner and Technician sections); `02-lifecycles.md` (full); steps `04-resolve-and-close.md`, `03-csp-works-task.md`, `07-reopen-and-after.md` (router's steps), `01-problem-raised.md` (router's second row for reopens; also upstream of step 7's re-raise), `02-service-task-created.md` (gap: how a recurrence becomes a task), `06-netbox-swap.md` §1, §3–§7 (gap: whether a different treatment, the swap, exists); `SERVICE-TASK-TO-RESOLUTION-TERMINOLOGY.md` (searched lines only).
- Sibling (frozen copy): `recharge-to-isp-renewal/00-core.md` §1, §8, §9; `recharge-to-isp-renewal/steps/08-isp-renewal-outcome.md` (searched lines on PAUSED and supply only).
- Global: `00-Wiom-Company-Context.md`, `02-Wiom-Strategic-Tradeoffs.md`, `Wiom-System-Terminology.md` §2, `Wiom-Operational-Terminology.md` (searched lines only); `10-Wiom-Systems-Thinking.md`, `11-Wiom-Customer-OS-Principles-WIP.md` §2, §3, §9, `12-Wiom-CSP-OS-Principles-WIP.md` §2–§5, §10, §11, `13-CSP-Persona.md`, `14-Customer-Persona.md`, `15-Wiom-Evidence-Principles-WIP.md`.
- OS: `02-os-context/01-csp-os/Support_Resolution_OS_v2.md` (full).
- `03-interdependence-context/README.md` (placeholder: not built).

---
