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

## P2 · A CSP with more service work than hands, guessing which house comes first (N2)

### Checking the reporter's claims first

| Claim | What the folder shows |
|---|---|
| "The list looks the same for every one of them" | Partly wrong. Each feed card's line reads "Send to team", "Fix the issue by …" or overdue; the drilldown shows the deadline; TAS marks a card URGENT at the deadline less the urgent buffer and OVERDUE at the deadline plus the Overdue Time Buffer (1 hour and 0, `code default`); a deadline warning push comes 30 minutes before (actions, CSP owner: open the restore task, Pushes; lifecycles, Restore urgency; Measures and clocks). What is true: the folder records no ordering of the feed (UNKNOWN), the urgent mark arrives only in the last hour, the Technician App's countdown text arrives empty (actions, Technician: open the restore task), the screen does not refresh while open, and no quality impact is shown on any card. |
| "Nothing telling me which is closest to breaching the turnaround time between being assigned and resolved" | The leg is right: the deadline is set at classification, in the same request that assigns the CSP (step 2 §2), so "Fix the issue by …" is exactly the breach time. But windows and clock basis differ by subtype (working hours 11:00–21:00 or calendar hours), so the order in which tasks arrived is not the order in which they breach (lifecycles, Measures and clocks: Deadline). The answer is on each card; it is not put in order for him. |
| "Whichever one I guess wrong is the one that ends up costing me" | Half right, and the folder shows a worse cost he cannot see. A task resolved after its deadline counts against resolution timeliness (passes at 80% with at least 10 due), and one resolved more than 48 hours after classification counts in long-open (passes at 2 or fewer) (`code default`s; lifecycles, Measures and clocks). But under the code default a task that stays open costs him nothing until it resolves (the breach signal's scheduler is off; ISS-SERVICE-62 (High)). And at the first-response window (4 hours, `code default`) every task he has not yet resolved is escalated and its card cancelled, because his accept never reaches Support Resolution OS; the card then reads "Reassigned" and the drilldown "Issue resolved", and nobody else holds the case (step 5 §3; actions, CSP owner: open the restore task; ISS-SERVICE-14 (High), ISS-SERVICE-18 (High)). For a CSP who is behind, the houses he has not reached are being taken off his list and given to nobody. |
| "I'm not behind because I'm slow — I just don't have enough hands for how much is landing on us" | The folder cannot measure his team, but it shows several ways the system adds work that is not his fault: no gate reads an area outage, so each customer in an outage raises a record (core §8 `outage-flow`); a connection PAUSED for a missed ISP renewal arrives as a restore task (core §8); a false resolution comes back as a new task (P1); a helpline or Wiom CX record can duplicate a chat record because the chat create route has no one-open-record check and call-centre intake is not de-duplicated (lifecycles, Legacy service record (new) → OPEN; step 2 §3 De-duplication). |

### Q1 · Where does this problem live?

- **Step 3, CSP works the task**, at the moment the CSP owner or an Admin decides whom to send where (step 3 §2 actions 1–2). Upstream is step 2, which sets each deadline and lets the volume in; alongside is step 5, whose ladder takes cards away.
- **Actors and actions.** CSP owner and Admin: *CSP app: open the restore task*, *see older work*, *send to team, picking a member*, *change the member* (actions, CSP owner; Admin acts as the owner). Technician: *Technician App: open the restore task*.
- **Records.** Restore task and Restore urgency (TAS); the service task's deadline and Assignment (Support Resolution OS) (lifecycles, those sections).

### Q2 · Why does it happen?

1. **The urgency signal comes too late to plan a day.** NORMAL → URGENT only an hour before the deadline and OVERDUE at the deadline itself; once marked, nothing writes NORMAL again; TAS reads both buffers as unitless durations, so a bare number an environment sets is milliseconds (step 3 §3 Urgency; lifecycles, Restore urgency). An owner planning at 9 a.m. sees almost every card as NORMAL.
2. **The deadline is on each card but not in order, and is missing for the Technician** (actions, CSP owner and Technician rows). The owner-operator "will not hunt through navigation for work that should have been put in front of him" and reads by "see, recognise, act" (13-CSP-Persona §3). Comparing a dozen "Fix by" lines across subtypes with working-hour clocks is exactly the interpreting he will not do.
3. **He is never told what the system does to his late tasks.** No push for an escalation, a breach, a reassignment or a cancellation (ISS-SERVICE-20 (High)); a cancelled card reads as resolved (ISS-SERVICE-18). He cannot see that his backlog is being emptied by the ladder, or that those customers now have nobody.
4. **The ladder punishes being behind by removing work, not by helping.** Tier 0 fires on every unresolved task at the first-response window, because TAS never sends the first-response stamp (step 3 §3 "What first response means": both ends are built; only TAS's outbox listener is missing); auto-reassignment names no new executor (step 5 §3).
5. **Inflow the CSP does not control** (Q1 table, last row; core §7.5, §8).
6. **No money per task, and no quality picture shown** (step 3 §3 Money; actions, CSP owner: "No earnings or quality impact is shown"). His fear is real but aimed at a cost he cannot see.

### Q4 · What else moves if this changes?

- **TAS's shared task machinery.** Delegation, urgent and overdue marks and unread counts are shared with pickup and install tasks (core §8 rows `task-delegation`, `threshold-attention-ladder`, `attention-ack`, `technician-work-delivery`); an ordering or time-left change in the restore drilldown and feed should not change those families unasked.
- **The Unified Attention Framework's overdue banner** runs beside the ladder and does not talk to it (step 5 §5 precedents).
- **Support Resolution OS's ladder.** Wiring first response stops tier 0 cancelling accepted cards. Tasks that today vanish and cost the CSP nothing will instead stay, and if resolved late will count against resolution timeliness and long-open. The CSP's measured quality can fall even as customers are better served; this must be said to the CSP plainly, ahead of time (12-CSP-OS-Principles §7 E1, "No changes out of the blue").
- **Quality OS and Compensation OS** through the verdict and bonus eligibility (core §8 `quality-compliance-ladder` row).
- **Customers and the Wiom CX team.** Fewer cases orphaned after tier 0, so fewer Kapture closures of cases nobody worked.
- Cross-folder: none of the five folders' hand-offs carries CSP work ordering; earnings and allocation have no folder. Effects on install task workload (the same technicians) are unchecked; the interdependence context is not built.

### Q10 · Is this the right place to intervene?

Two problems sit in one complaint. **Guessing the order** is an information-flow problem at step 3 (10-Wiom-Systems-Thinking §4, Information flows: "someone is behaving in a way that looks irrational until you notice they cannot see the consequence"), cheap to fix. **Not enough hands** is not a step-3 problem: it is inflow from steps 1–2 that the system fails to filter (outages, pauses, repeats, duplicates) and a balancing loop at step 5 that removes work instead of getting it done (Balancing loops: "the correction arrives too late or too weakly"). Ordering the list helps him choose; it adds no hands. Removing the choosing step entirely (the system proposes the order) is possible, but the bigger leverage is upstream inflow, and that needs data first.

### Options

1. **Information at step 3: order the work and show time left.** Overdue first, then by deadline, in both apps; every card shows the clock time it must be fixed by and, within the day, time left; the Technician's countdown is filled.
2. **Remove a step: the system proposes the order.** TAS proposes the next task for each Technician by deadline and then distance (address and map are already on the task); the CSP confirms or changes it. Merges "open, compare, decide" into one confirm.
3. **Different place, upstream: stop avoidable work reaching the CSP.** Group an area outage into one platform-side case (the OS's zone override, INV-SR-08) instead of one restore task per home; link a PAUSED-for-ISP-renewal task to the open ISP renewal task instead of sending a visit; add a one-open-record guard across chat and Kapture records.
4. **Different place, step 5: make the ladder hold work, not drop it.** Wire TAS's first-response event; stop auto-reassignment cancelling a card when it names nobody; tell the CSP when a task escalates.
5. **Different place, allocation: protect service capacity.** When a CSP's open service work exceeds what its team clears, the same neutral rule slows new install allocation to it (Demand Allocation OS, Capacity Coverage OS).

### Recommendation: option 1, built with option 4's first-response wiring; option 3 next if the data says the surge is avoidable

**Rules.**
- TAS orders a CSP's open restore tasks: overdue first, then by deadline, in the CSP app feed and in each Technician's feed. Cards older than the older-work window that are still open stay in this ordered list, not only in the older-work archive (actions, CSP owner: see older work: "a stale card is still owed").
- TAS's first-response event reaches Support Resolution OS when the CSP accepts or names a member, so tier 0 fires only on tasks nobody has touched (the OS's intent: SR OS INV-SR-22). The deadline (tier 1) still escalates a task that is touched but not fixed.

**Information flow.**
- Every card, in both apps, shows "Fix by <clock time>" and, on the day, the hours left; overdue cards say so. The time is the service task's deadline, already copied to the restore task (lifecycles, Restore task).
- One plain, fixed line tells the CSP what a late fix means (it counts as late; after 48 hours it counts as long open), in words that pass the screenshot test: no ranks, percentiles or comparisons (12-CSP-OS-Principles §10). Wording belongs to the design lane.
- The CSP is told when a task escalates, in the app, without blame (SR OS §3 P8 already says the CSP sees "task type/timer/escalation state").

**Money.** None added. Name the shift: tasks that today disappear at tier 0 and cost nothing will stay and can count as late.

**Who does what.** The CSP still decides who goes where; the system puts the work in breach order and keeps it on his list. No Wiom person intervenes.

**What else moves (Q4).** Above; the main one is the CSP's measured timeliness, which may drop at first because the ladder stops hiding late work.

**Cost and shifted burden (Q7).** Build: low for ordering and time-left (data already on the restore task); low to medium for the first-response wiring (both ends exist; the listener and its tests are the work), plus an escalation notice. Run: none. Burden shifts onto the CSP's measured quality (honest, not new work) and off the customer, whose case stops vanishing. This matches the company test that "operations run on systems, not people" (00-Wiom-Company-Context §6) and the CSP principle "Less to keep track of, not more" (12 §7 E3).

**Cases outside the normal path (Q8).**
- *Working-hour deadlines* jump overnight; a countdown misleads, which is why the card shows the clock time and counts hours only within the day.
- *Direct-close subtypes* (television camera, adapter, recharge expired) are excluded from scoring (step 4 §3) but still have customers; ordering by deadline treats them the same, which is right for the customer.
- *Tasks in AWAITING_VERIFICATION or with a live swap* ("Continue NetBox swap" replaces Resolve) are not new work; they sort below open work or show their own state (actions, CSP owner: leave or continue the swap).
- *A CSP who accepts everything at once* to avoid tier 0 gains nothing past the deadline: tier 1 still fires. First response is liveness, not a fix.
- *Exiting CSP*: has no cards at all (ISS-SERVICE-64); nothing here helps those customers.
- *Solo CSP with no team*: the order still helps; the team sheet is not needed.
- *Area outage flood*: ordering a hundred identical cards does not help; that is option 3.
- *Task scheduler off in production*: then tier 0 never fires and the wiring changes nothing today, but is still needed before anyone turns it on.

**Issues it touches and how it avoids leaning on them (Q5).** ISS-SERVICE-14 (first response never sent) is fixed, not leaned on. ISS-SERVICE-18 and ISS-SERVICE-20: the escalation notice and keeping cards on the list stop the CSP reading a cancelled card as resolved; the cancel-with-no-holder rule itself (step 5 §3) needs its own fix and this design must not rely on cancelled cards being anyone's. ISS-SERVICE-08: ordering by member does not limit who can act on a task, and must not be presented as if it did. ISS-SERVICE-62: an open task still costs nothing in Quality OS under the code default; the consequence line must not claim otherwise. ISS-SERVICE-02: the timer routes accept any caller; nothing here depends on timer genuineness. Unknowns: TAS's live urgency buffer values and units (step 3 §3), and the feed's current order.

**Q3 · What can and can't change.** Company tests: cash-flow fit not touched; platform passes; automation passes (00-Wiom-Company-Context §5). CSP gate (12 §2): customer at volume and across CSPs improve (fewer orphaned cases); taking part holds; standing holds — the list is his own work, no comparison (12 §5 P8 "They see their own work"). "No changes out of the blue" (12 §7 E1) binds the rollout: the CSP must be told before late tasks start counting where they used to vanish. Owning OS for the deadline, first response and escalation is Support Resolution OS (System Terminology §2.1); TAS, which owns the restore task's order, has no OS file. Divergences flagged: the OS's tier 0 emits FIRST_RESPONSE_MISSED and escalates but does not cancel the CSP's task (SR OS §7.6), while the code cancels it with no new holder; the OS's first-response window is 1 hour against the code's 4-hour default (SR OS §5 P_SR_RESPONSE_WINDOW; lifecycles, clocks table); the OS itself contradicts itself on whether escalation can move a task to a different CSP (§7.6 text "never reassigns to a different CSP" vs its own auto-handoff row "Alternate CSP exists → TASK_AUTO_REASSIGNED"). Option 5 changes allocation and needs Demand Allocation OS's owner; neutral rules (02-Wiom-Strategic-Tradeoffs §7) allow it only as one rule for every CSP.

### Q6 · How would we know it worked?

- Per CSP, the share of restore tasks resolved within turnaround time, and the rank agreement between deadline order and resolution order (do they now work in breach order).
- Tier-0 cancellations of accepted tasks (should fall to zero once first response is wired); service tasks left ASSIGNED with no live restore task.
- Long-open count per CSP; time from deadline to resolution for late tasks.
- Customer side: share of intakes whose case is closed only by a Kapture closure or never.

### Known and assumed (Q9)

**Known:** deadlines exist per card but are not ordered or shown to the Technician; the ladder removes unresolved cards at the first-response window under the code default; several inflows are not the CSP's doing.

**The assumption that could overturn it:** that this CSP's backlog is a sequencing problem on a roughly steady inflow. If the week's surge is an area outage, a run of ISP renewal pauses or a wave of repeats, ordering the list does almost nothing and option 3 (or option 5) is the real answer. A second assumption: that the task scheduler runs in production; if it does not, cards are not vanishing and the first-response wiring is preparation rather than relief.

**Data queries.**
1. Per CSP per day: new restore tasks vs restore tasks resolved; open count at day end; team members named on tasks.
2. Of a CSP's new tasks in a surge week: share in a zone-and-hour cluster with 5 or more other intakes (outage signature); share on connections PAUSED at intake; share that are reopens or repeats within 30 days (P1); share with another open record for the same customer (duplicate).
3. Restore tasks CANCELLED by reassignment, and Assignment REASSIGNED rows, per CSP per week (tier-0 and hand-off cancellations), and how those service tasks ended (Kapture closure, deactivation, never).
4. For resolved tasks: rank correlation between deadline order and resolution order within each CSP's day.
5. Minutes from the URGENT mark to the deadline on resolved-late tasks (does the mark come too late to act on).
6. Install tasks named to the same Technicians on the same days (competing load).

### Questions for a person

- When a CSP cannot reach a customer in time, should the case stay with that CSP, move to another CSP, or go to the platform? The OS contradicts itself (above) and the platform has no work surface (core §9).
- Should new install allocation slow for a CSP with a service backlog (option 5)?
- Is Support Resolution OS's task scheduler on in production, and what first-response window is set?

### What the implementation stage must confirm in code

- The feed's current sort order and whether ordering can change for restore tasks alone.
- The live urgent and overdue buffer values and their units (step 3 §3).
- That wiring TAS's first-response listener has no side effects on other task families that share the outbox.
- Where the Technician App's deadline countdown text is meant to come from (actions, Technician).

### FACTS RELIED ON

- Feed card line reads "Send to team", "Fix the issue by …" or overdue; drilldown shows the deadline; no earnings or quality impact shown; screen does not refresh — actions, CSP owner: open the restore task.
- Older-work window 7 days; stale cards still owed — actions, CSP owner: see older work.
- Technician countdown text arrives empty — actions, Technician: open the restore task.
- URGENT at deadline less 1 hour, OVERDUE at deadline plus 0 (`code default`); unitless durations; nothing writes NORMAL again — step 3 §3; lifecycles, Restore urgency; clocks table.
- Deadline warning push 30 minutes before — lifecycles, clocks table.
- Deadline set at classification in the same request as assignment; windows and clock basis per subtype; working hours 11:00–21:00 — step 2 §2; lifecycles, Measures and clocks.
- Resolution timeliness passes at 80% with at least 10 due; long-open at 2 or fewer over 48 hours from classification — lifecycles, Measures and clocks.
- Open tasks have no resolution score row under the code default (callback scheduler off) — lifecycles, Measures and clocks; step 5 §3 Money; ISS-SERVICE-62.
- First response never leaves TAS; both ends built, listener missing — step 3 §3.
- Tier 0 at the first-response window (4 hours, `code default`) escalates and cancels the card with no replacement — step 5 §3; lifecycles, Service task ASSIGNED → ESCALATED.
- Cancelled card reads "Reassigned" / "Issue resolved"; no push for escalation, breach, reassignment, cancellation — actions, CSP owner; ISS-SERVICE-18; ISS-SERVICE-20.
- No outage gate; PAUSED connection arrives as a restore task; chat create route has no one-open-record check; call-centre intake not de-duplicated — core §8; lifecycles, Legacy service record; step 2 §3.
- Delegation, marks and unread counts shared with other task families — core §8.
- UAF overdue banner runs beside the ladder — step 5 §5.
- Exiting CSP gets no restore task — step 2 §2; ISS-SERVICE-64.
- Direct-close subtypes excluded from scoring — step 4 §3.
- SR OS: CSP sees task type, timer and escalation state (§3 P8); INV-SR-22; tier 0 escalates without cancelling (§7.6); P_SR_RESPONSE_WINDOW 1 hour (§5); auto-handoff row vs "never reassigns to a different CSP" (§7.6).

### Files read (P2)

- As for P1 (same session). For P2 the router's nearest rows (quality and bonus: steps 4, 5, 7; escalation without the CSP knowing: steps 5, 3) and the CSP owner section of `01-actions.md` were the working set; steps `03-csp-works-task.md`, `05-escalation.md`, `04-resolve-and-close.md` and `02-service-task-created.md` (upstream of step 3) carried the answer. No step file beyond P1's was opened.
- OS: `Support_Resolution_OS_v2.md` (the owner of the service task's deadline, first response and escalation; TAS, which owns the restore task's order, has no OS file).
- Global, specifically for P2: `13-CSP-Persona.md` §3, §5, §6; `12-Wiom-CSP-OS-Principles-WIP.md` §2, §5, §7, §10, §11; `10-Wiom-Systems-Thinking.md` §4.

---

## P3 · Late service tasks the Ops user believes were the customer's doing, and whether a correction can still reach this cycle's Bonus (N3)

### Checking the reporter's claims first

| Claim | What the folder and the owning OS show |
|---|---|
| "CSPs whose quality tier band has dropped … because of service tasks that breached the turnaround time" | Likely two things conflated. Service tasks feed the **quality verdict** through resolution timeliness, long-open and the customer rating, and the verdict sets bonus eligibility (lifecycles, Measures and clocks; core §7.7). The **tier band** (VG, GOOD, BASIC, NO_PAYOUT) is, in Quality OS's pending amendment, built only from two telemetry metrics and "explicitly walled off from the verdict/eligibility logic" by a founder-approved decision (Quality OS §5). Operational Terminology defines Bonus as tied to both quality compliance and the tier band. So a late service task can shrink Bonus through the verdict; it should not move the tier band, and a tier band drop has another cause. The folder holds nothing on the tier band in code (UNKNOWN). |
| "Breached the turnaround time between being assigned and resolved" | The leg is right (deadline set at classification, in the request that assigns the CSP: step 2 §2). But under the code default the breach signal never fires (callback scheduler off), so these tasks count only because they were *resolved* after their deadline (resolution timeliness) or more than 48 hours after classification (long-open) (lifecycles, Measures and clocks; ISS-SERVICE-62 (High)). |
| "I can see the delay was the customer not answering" | The platform holds no record of that on the main path. Both apps dial the customer's own number, because masked calls (which the IVR service can log) reach only CSPs in the test cohort while the IVR connection flag is off by `code default` (actions, CSP owner: call the customer; step 3 §3 Calls). The only reasons that name the customer — customer unreachable, customer not home, customer asked for another day — belong to TAS's unresolved close, which no live app sends and which applies only to three direct-close subtypes (lifecycles, Restore task: CANCELLED row). The customer is never asked anything (lifecycles, Customer check result). Whatever the Ops user sees sits outside the records the score reads; its source is UNKNOWN. |
| "I want these corrected before this cycle's standing is finalised" | No interface corrects a service task or its resolution score row: Wiom Hub has no service-task page and Kapture shows nothing of the service task (actions, Wiom CX team intro). The only outside path that moves a task's resolution time is a Kapture closure carrying a caller-supplied closing time, and only on a task still open (lifecycles, Service task: Kapture closure row; ISS-SERVICE-03 (Critical)). Closed tasks cannot be rolled back (SR OS §12.4). Quality OS marks every verdict-cycle transition "Human Role: None" (Quality OS §7). |
| "Does fixing the record now reach this cycle's Bonus, or only the next?" | Not answerable from code: the folder stops at the hand-off to Quality OS and Compensation OS (core §8, `quality-compliance-ladder`, `bonus-qualification-window`: no folder). The OS's only defined correction — a router fault reclassified to the platform — removes the task from the CSP's set while the window is open and, once it has closed, "credit[s] next window, forward-effective" (SR OS §4.3, RECLASSIFIED_TO_PLATFORM row), and nothing in the code calls even that (lifecycles, Service task). So: no route exists today; by the OS's own precedent a correction after the window closes is forward-only. |

### Q1 · Where does this problem live?

- **Where it shows:** the hand-off out of this workflow to Quality OS and Compensation OS (core §8 `quality-compliance-ladder` row): the resolution score row's within-turnaround-time flag and the 48-hour long-open count.
- **Where it is produced:** step 3, CSP works the task, where the CSP or Technician tries to reach the customer and nothing records the attempt (actions, CSP owner and Technician: call the customer); and step 4, where the turnaround flag is computed from resolution time against the deadline with no notion of the customer's part (step 4 §3 Turnaround flag).
- **Actors.** CSP owner, Admin, Technician (calls); Customer (did not answer); the Wiom Ops user, who has no interface in this workflow (core §2 lists no Wiom Ops actor; the Wiom CX team has Kapture only).
- **Records.** Service task (turnaround flag; unresolvable reason), Restore task (unresolved close reasons, not live), IVR PIN (masked calls), resolution score row (Quality OS), CSP entitlement (Compensation OS) (lifecycles; core §8).

### Q2 · Why does it happen?

1. **The score has no way to know the customer's part, because nothing records it.** Calls go direct on the main path; the reason codes that would say "customer unreachable" are not reachable from the apps; the customer check is never run (Q1).
2. **The clock does not stop for the customer, by design.** The OS's resolution clock runs from intake to close and "never resets" (SR OS INV-SR-16); its one customer-side exit is CUSTOMER_UNREACHABLE after a set number of contact attempts (SR OS §5 P99, §7.6), which the code does not build (step 4 §1: the unresolved close has "no live app").
3. **Quality OS takes the turnaround flag as given** (lifecycles, Measures and clocks: "Within turnaround time … Quality OS takes it as given").
4. **There is no correction surface, on purpose.** The OS gives no human a role in the verdict (Quality OS §7) and forbids rolling back a closed task (SR OS §12.4). The Ops user is trying to fix by judgement what the system cannot record as evidence.

### Q4 · What else moves if this changes?

- **The verdict feeds more than Bonus.** Quality OS's verdict is consumed by Compensation OS and Allocation OS (Quality OS §1), so a change to how late tasks count also moves allocation, not only Bonus.
- **The customer.** Ending a task as customer-unreachable ends the customer's case: the OS's message for UNRESOLVABLE promises "A Wiom team member will contact you" (SR OS §7.8), and no Wiom actor exists to do so (core §2, Platform executor). The customer's way back is a reopen, which the legacy tickets service refuses after 48 hours (step 7 §3).
- **The card.** An UNRESOLVABLE task cancels the restore task; the CSP's drilldown shows a cancelled task as resolved (step 4 §2 branch; ISS-SERVICE-18 (High)).
- **The IVR service.** Making call attempts evidence means masked calls for every CSP, which also stops raw numbers going out (ISS-SERVICE-10 (Critical)), but depends on who allocates IVR PINs for restore tasks, which is UNKNOWN (step 3 §7).
- **Patterns.** A rising customer-unreachable rate per CSP becomes a Quality OS pattern; Enforcement acts only through Quality OS (SR OS INV-SR-18).
- Cross-folder: none of the sibling folders' hand-offs carries quality scoring; earnings has no folder. Effects on Compensation OS and Allocation OS are unchecked; the interdependence context is not built.

### Q10 · Is this the right place to intervene?

The Ops user wants to intervene at the very end — the cycle's standing — by hand, case by case. The fault starts at step 3: the system cannot record that a customer did not answer, so the score cannot know. A manual correction at the end is the signature the systems-thinking file names: "when people have to keep intervening for something to work, read it as information about the system" (10-Wiom-Systems-Thinking, closing section); the CSP principles say the same more sharply: "where a design would need someone's discretion at run time to come out fair, report the rule as wrong" (12-CSP-OS-Principles §11.4). The leverage point is an **information flow** (record the attempt as evidence where it happens) feeding a **rule** the OS already has (CUSTOMER_UNREACHABLE). Removing the chase altogether — the customer picks when the visit happens — is the deeper option but changes what the deadline means.

### Options

1. **An Ops correction route (what was asked for).** Ops submits evidence on a closed task; Quality OS applies a correction, forward-effective after the window closes, as the reclassification precedent does. Keeps judgement with a person; needs a new surface, identity checks (ISS-SERVICE-02 (Critical)), and a rule for what counts as evidence. Not recommended (Q10).
2. **Evidence at the source, and the OS's own exit.** Every CSP and Technician call to the customer goes through masked calling, so the IVR service logs each attempt. After the OS's set number of unanswered attempts (P99), spaced and of a minimum ring time, the restore task offers "couldn't reach the customer"; the service task ends UNRESOLVABLE with reason CUSTOMER_UNREACHABLE (already in the locked signal schema, SR OS §7.3); the customer is told and given one tap to bring the case back. Quality OS decides how the reason counts.
3. **Remove a step: the customer picks the visit window at intake.** The chase disappears; the deadline is measured against a time the customer chose. Changes the meaning of the deadline and the resolution clock (SR OS INV-SR-16, §5 P91), so it is an OS amendment.
4. **Different place: Quality OS excludes evidenced customer delay.** The task stays open; Quality OS leaves out of resolution timeliness any task with logged unanswered attempts before its deadline. Keeps the customer's case alive, but the signal carries no contact-attempt field and its schema is locked (SR OS INV-SR-12), so it needs an amendment to two OSs.
5. **Communicate the truth now.** Tell Ops that no route corrects this cycle, and that nothing should be said to CSPs about corrections. Costs nothing.

### Recommendation: option 5 now; option 2 as the system change

**Now.** No correction can be promised for the current cycle: there is no route, the OS gives no human a role in the verdict, and its only correction precedent is forward-effective once a window has closed. The Ops user should tell CSPs nothing about these cases being corrected. If a person decides affected CSPs deserve relief, it has to be one rule applied to every CSP the same way and forward-only (12-CSP-OS-Principles §7 E1, "nothing applied backwards, no bending case by case"; 02-Wiom-Strategic-Tradeoffs §7), not a set of hand-picked cases.

**System change (option 2).**
- **Rules.** A restore task records each call attempt the system itself observed (masked call through the IVR service: who called, when, how long it rang, answered or not). After the OS's set number of unanswered attempts (P99; the number is the owner's), spaced apart and inside working hours, the CSP and Technician can end the task as "couldn't reach the customer". The service task moves to UNRESOLVABLE with reason CUSTOMER_UNREACHABLE. An attempt the app merely reports does not count.
- **Information flow.** The customer is told plainly that the visit could not go ahead because nobody answered, with one tap to bring it back, which creates a linked case with the history and is not refused by the 48-hour window. The CSP sees the attempts on the task. Ops sees the same record, so "I can see" becomes evidence anyone can check.
- **Money.** Nothing per task. How a CUSTOMER_UNREACHABLE task counts in resolution timeliness and long-open is Quality OS's decision (SR OS §1 "definition of quality failure (Quality OS)"); the design assumes it does not count as a late resolution, and that must be confirmed (Questions).
- **Who does what.** The CSP calls through the app; the system counts; the customer chooses to bring the case back. No Ops case review.

**What else moves (Q4).** Masked calling for every CSP (IVR connection flag on; IVR PIN allocation for restore tasks wired); the UNRESOLVABLE path, which cancels the card; the customer's way back; Quality OS's treatment of the reason; Allocation OS through the verdict.

**Cost and shifted burden (Q7).** Build: medium — call-attempt evidence on the restore task, the CUSTOMER_UNREACHABLE action and its gate, the customer message and the way back, plus turning on masked calling estate-wide. Run: low and automated; it removes the Ops user's manual review. Burden shifts onto the customer (they must answer, or tap to bring the case back) and onto the CSP (calls must go through the app to count). Against the company test of self-service and automation (00-Wiom-Company-Context §5 test 5, §6) it gains; against "Risk follows control" (12-CSP-OS-Principles §5 P4) it removes a risk the CSP did not control.

**Cases outside the normal path (Q8).**
- *Customer asks for another day* (they answered, but not now): neither the OS nor this design has a reschedule; a reschedule changes the deadline, which is a decision for a person (option 3).
- *Wrong or stale customer number*: every attempt fails through no one's fault; the way back must reach the customer by another channel (app message).
- *CSP farms attempts* (calls at night, one ring): spacing, working hours and minimum ring time in the gate; a high unreachable rate per CSP is a pattern for Quality OS, the same way the OS treats reclassification rates (SR OS §7.4).
- *Customer in an area outage*: the phone still works; unrelated, but the outage itself is a platform case (P1, P2).
- *Task already late before the first attempt*: attempts after the deadline do not excuse the lateness; only attempts before it count.
- *Customer brings the case back after 48 hours*: today's legacy reopen refuses it (step 7 §3); the way back must create a linked case instead.
- *Kapture closure on the same task*: still scores on a caller-supplied time (ISS-SERVICE-03); this design must not route corrections through Kapture.
- *Test cohort today*: the only CSPs whose calls are already logged; usable now to size the problem (Q9).

**Issues it touches and how it avoids leaning on them (Q5).** ISS-SERVICE-03 (Critical): no correction goes through a Kapture closing time. ISS-SERVICE-02 and ISS-SERVICE-08 (Critical): the unreachable end must check that the caller is the task's CSP and that the attempts are system-observed, not posted. ISS-SERVICE-10 (Critical): turning masked calling on everywhere is required; it must not be assumed done. ISS-SERVICE-18 (High): a task ended unreachable must not show the CSP "Issue resolved". ISS-SERVICE-62 (High): open tasks still count nothing under the code default; this design does not depend on that. Unknowns: who allocates IVR PINs for restore tasks and whether naming a Technician repoints them (step 3 §7); how Quality OS counts UNRESOLVABLE rows (not in the folder).

**Q3 · What can and can't change.** Owning OS: **Quality OS** owns the quality verdict, the evaluation cycle and the tier band (System Terminology §2.1); it gives no human a role in the verdict (§7) and its parameters P01–P18 are undefined placeholders (§6), so even its own windows and cut-offs are not settled in the OS text; it cannot be finalised in isolation from Enforcement OS and Compensation OS (§14). A manual, per-case correction of a cycle's standing fails this OS outright. The service task's end belongs to Support Resolution OS, read for P1: CUSTOMER_UNREACHABLE after P99 attempts is already in its locked text and signal schema (§5, §7.3, §7.6), so option 2 builds what the OS describes; the code diverges by never reaching that end. Customer OS principle "Attribution comes from evidence" (11 §3 C4): an Ops user's observation can contribute evidence but cannot by itself create attribution, and unknown defaults to the customer being blameless — so the evidence must be system-observed attempts, and the customer must keep an easy way back. CSP gate (12 §2): customers across CSPs — holds if the way back works; taking part — improves; standing — improves (the CSP can show the attempts). Changing what the deadline measures (option 3) or adding a signal field (option 4) changes "a kind of truth" (11 §9.3) and needs a person and an OS amendment.

### Q6 · How would we know it worked?

- Share of late-resolved service tasks with system-logged unanswered attempts before the deadline (sizes the problem; should become the share ended CUSTOMER_UNREACHABLE).
- CUSTOMER_UNREACHABLE rate per CSP per week (gaming watch) and per zone.
- Share of CUSTOMER_UNREACHABLE cases the customer brings back within 7 days, and how they end.
- CSP resolution timeliness pass rate before and after, split by CSPs with high and low unreachable rates.
- Ops requests for manual corrections (should go to zero).

### Known and assumed (Q9)

**Known:** no record of customer non-answer exists on the main path; no correction route exists; the OS forbids human roles in the verdict and its one correction precedent is forward-only after a window closes; the tier band, per the pending OS text, is not moved by service tasks.

**The assumption that could overturn it:** that customer non-answer is a material share of late resolutions and that system call logs can show it. If it is rare, the Ops user's cases are anecdotes and the design is not worth its cost; if call logs cannot be had for restore tasks (IVR PIN allocation unwired), option 2 has no evidence to stand on and only option 3 remains.

**Data queries.**
1. Test cohort (IVR PINs shown): join the IVR service's call logs to restore tasks; for tasks resolved late (`resolved_within_tat` false in `complaint_resolution_ledger`), count CSP-to-customer calls before the deadline and how many went unanswered; compare with on-time tasks.
2. For the CSPs the Ops user names: their late tasks this cycle, intake channel, subtype, minutes late, resolver, and whatever evidence source the Ops user used (to learn where "I can see" comes from).
3. Quality OS: the evaluation cycle's close time and the `EVALUATION_CYCLE_CLOSED` events for the last cycles; whether any `complaint_resolution_ledger` row changed after its cycle closed and whether the verdict was recomputed (does the code have any late-correction behaviour at all).
4. For the same CSPs: the tier band history and its telemetry inputs this cycle, to separate a tier band drop from a verdict change.
5. Distribution of how far past the deadline late tasks resolve, split by working-hour and calendar-hour subtypes (to check the late tasks are not a clock-basis artefact).

### Questions for a person

- How should Quality OS count a task ended CUSTOMER_UNREACHABLE: excluded from resolution timeliness and long-open, or counted?
- What is the evaluation cycle's cut-off, and is there any window after it in which a correction still counts? (The OS leaves its parameters undefined.)
- Is any relief for this cycle's affected CSPs wanted? If so, it must be one rule for all CSPs and forward-only.
- Should a customer who answers but asks for another day be able to move the deadline (option 3)?
- Is the tier band live in code, and from what inputs?

### What the implementation stage must confirm in code

- Quality OS's cycle close, verdict computation and any recompute after close.
- How Quality OS scores an UNRESOLVABLE signal today (folder: the unresolvable signal creates the row; its weight is not stated).
- Who allocates IVR PINs for restore tasks, and whether the IVR service's call logs carry ring time and answer state.
- That TAS's unresolved close can be opened to all restore subtypes without breaking the three direct-close subtypes' exclusion from scoring.

### FACTS RELIED ON

- Resolution timeliness, long-open and customer rating are three of four verdict metrics; the verdict sets bonus eligibility in Compensation OS — lifecycles, Measures and clocks; core §7.7.
- Breach signal off by `code default`; an open task has no row; a task counts only once resolved — lifecycles, Measures and clocks; step 5 §3; ISS-SERVICE-62.
- Long-open runs on Quality OS's own 48-hour clock from classification — lifecycles, Measures and clocks; core §8.
- Deadline set at classification in the same request as assignment — step 2 §2.
- Turnaround flag: resolved at or before the deadline; Quality OS takes it as given — step 4 §3; lifecycles, Measures and clocks.
- Both apps dial the customer's own number on the main path; masked calls only in the test cohort; IVR connection flag off by `code default` — actions, CSP owner: call the customer; step 3 §3 Calls; lifecycles, IVR PIN.
- Unresolved close reasons (customer unreachable, not home, another day …) exist only for three direct-close subtypes and no live app sends them — lifecycles, Restore task CANCELLED row; step 4 §1.
- Customer check never asked — lifecycles, Customer check result.
- Wiom Hub has no service-task page; Kapture shows nothing of the service task — actions, Wiom CX team.
- Kapture closure resolves an open task at a caller-supplied time — lifecycles, Service task Kapture closure row; ISS-SERVICE-03.
- UNRESOLVABLE cancels the restore task; cancelled tasks show as resolved — lifecycles, Service task ASSIGNED, ESCALATED → UNRESOLVABLE; step 4 §2; ISS-SERVICE-18.
- Legacy reopen refused after 48 hours — step 7 §3.
- IVR PIN allocation caller UNKNOWN — step 3 §7.
- Quality OS: verdict consumed by Compensation OS and Allocation OS (§1); tier band from two telemetry metrics, walled off from the verdict, pending (§5); Human Role: None on every transition (§7); P01–P18 undefined (§6); cannot be finalised in isolation (§14).
- SR OS: CUSTOMER_UNREACHABLE after P99 attempts (§5, §7.6) in the locked signal schema (§7.3, INV-SR-12); clock never resets (INV-SR-16); no rollback on CLOSED (§12.4); reclassification correction forward-effective after a window closes (§4.3); UNRESOLVABLE customer message (§7.8); Quality OS defines quality failure (§1).
- Operational Terminology: Bonus is tied to quality compliance and the quality tier band.

### Files read (P3)

- As for P1 (same session). The router row for "a CSP's quality verdict, breach count, customer rating or bonus moved by service tasks" names the CSP owner section, the Service task lifecycle and steps 4, 5, 7, all read for P1–P2; step 3 (upstream of 4, and where calls happen) also read. No further step file opened.
- OS: `02-os-context/01-csp-os/Quality_OS_v2.md` (full), the owner of the quality verdict, evaluation cycle and tier band; `Support_Resolution_OS_v2.md` facts reused from P1.
- Global, specifically for P3: `Wiom-System-Terminology.md` §2.1; `Wiom-Operational-Terminology.md` (Bonus and TAT entries only); `11-Wiom-Customer-OS-Principles-WIP.md` §3 C4, §9; `12-Wiom-CSP-OS-Principles-WIP.md` §5 P4, §7 E1, §11; `10-Wiom-Systems-Thinking.md` closing section; `15-Wiom-Evidence-Principles-WIP.md` §4.
