# Service Task to Resolution · Lifecycles

**Status:** DRAFT · **As of:** 2026-10-14 · Read with `../USING-WORKFLOW-CONTEXT.md`.

The back-end view: each entity this workflow moves, each stored status field on it, its states (exactly as the
code stores them) and its transitions. Actions are in [01-actions.md](01-actions.md); steps join the two in time.

One customer problem is held in three records that nothing reconciles: the legacy service record (the customer
and the Wiom CX team see it), the service task (Support Resolution OS, the owner of the case) and the restore task
(TAS's copy, the one the CSP works). Each moves on its own events.

## Service task

### Service task · Support Resolution OS

The main lifecycle. One record per customer problem that reaches Support Resolution OS, holding the connection,
the CSP and the connection's zone (both from Connection Lifecycle OS at intake), the class and subtype, the executor,
the deadline, the escalation count and tier, the reopen lineage and two counts. The reopen count is one more than the
earlier task's along the lineage; Support Resolution OS sends it in the quality signal, and Quality OS does not read
it. The submission count starts at 1 and rises by one each time de-duplication returns this task for a new intake,
which for this workflow's classes only field intake reaches (below), so a legacy notice never raises it. No interface in the inventory shows either
count (the CSP gateway and Wiom Hub read neither). Nothing in the code read groups service tasks
by zone or by CSP. A reopen is a new service task linked to the earlier one, not a move of the old record. Its history: Support
Resolution OS keeps an escalation log and a verification log per task, and no interface in the inventory shows
either; Kapture and Wiom Hub show nothing of the service task.

**Read routes nothing calls.** Support Resolution OS already serves the service task for reading, each route
behind its own permission: one task by its id, or a list by connection (open tasks only), by status, by both, or
all. Each row carries the status, the escalation tier and count, the executor type and id, the deadline, the intake
and assignment times, the intake channel, the submission and reopen counts, the verification method and the
turnaround flag. A third route returns one assignment with its executor, first-response deadline and reassignment
count. Neither returns the escalation or verification log, and the list filters by neither CSP nor zone. Nothing in
the code read calls these routes: TAS's calls to Support Resolution OS and the legacy tickets service's intake call
are all writes.

| State | Meaning | End state? | Steps |
|---|---|---|---|
| INTAKE | Created, not yet classified; passed through inside the intake request | No | 2 |
| CLASSIFIED | Class and subtype set; passed through inside the same request | No | 2 |
| ASSIGNED | An executor (a CSP, or the platform) holds it | No | 2, 3, 4, 5 |
| ESCALATED | A timer escalated it; the executor does not change | No | 5 |
| PENDING_VERIFICATION | Waiting for the customer to confirm; nothing in the code read sets it | No | none |
| RESOLVED | Resolved; waits for the quality signal to be delivered | No | 4, 6 |
| CLOSED | Resolved and the quality signal delivered | Yes | 4, 7 |
| UNRESOLVABLE | Ended without a fix: connection deactivated, or the CSP's unresolved close | Yes | 4 |
| REDIRECTED | Not a CSP problem (the request class); no executor. A later title change can revive it | No | 2 |
| RECLASSIFIED_TO_PLATFORM | Passed through when a CSP moves the case to the platform; nothing in the code read calls it | No | none |

```mermaid
stateDiagram-v2
  [*] --> INTAKE : intake
  INTAKE --> CLASSIFIED : title maps to a problem
  INTAKE --> REDIRECTED : blank title, or unknown title in shadow mode
  REDIRECTED --> CLASSIFIED : title changed to a known problem
  CLASSIFIED --> ASSIGNED : executor chosen
  ASSIGNED --> ESCALATED : first response missed or deadline reached
  ESCALATED --> ESCALATED : deadline reached
  ESCALATED --> ASSIGNED : hand-off timer, same executor or platform
  ASSIGNED --> RESOLVED : system check, direct close, agent closure or swap commit
  ESCALATED --> RESOLVED : system check, direct close, agent closure or swap commit
  RESOLVED --> CLOSED : quality signal delivered
  ASSIGNED --> UNRESOLVABLE : connection deactivated or unresolved close
  ESCALATED --> UNRESOLVABLE : connection deactivated or unresolved close
  CLOSED --> RESOLVED : late swap commit
  UNRESOLVABLE --> RESOLVED : late swap commit
  ASSIGNED --> PENDING_VERIFICATION : task resolution, no caller
  PENDING_VERIFICATION --> RESOLVED : customer confirms or timeout
  PENDING_VERIFICATION --> ESCALATED : customer denies
  ASSIGNED --> RECLASSIFIED_TO_PLATFORM : reclassify, no caller
  RECLASSIFIED_TO_PLATFORM --> ASSIGNED : platform executor
```

| From → To | Trigger | System | Condition | Also moves | Step |
|---|---|---|---|---|---|
| (new) → INTAKE | The legacy tickets service's new-record or reopen notice (a record assigned to the CSP queue), or the newer record service's title change when no service task exists for the record | Support Resolution OS | The title maps to a known problem, or is blank. Support Resolution OS refuses an unknown title before it writes anything while shadow mode is off (its `code default`): no service task exists and the legacy tickets service only logs the refusal (ISS-SERVICE-26 (Medium)). The customer's latest connection in any state names a CSP (Connection Lifecycle OS). Skipped and the earlier task returned when: a task in CLASSIFIED, ASSIGNED, ESCALATED or REDIRECTED exists for the same record, so a reopen of a redirected record creates nothing; or, for field intake only, a live task for the same connection, class and subtype opened inside the de-duplication window, whose submission count then rises by one. A resolved or closed task for the same connection, class and subtype inside the reopen window makes this one a reopen, linked to the earlier task, with a reopen count one more than the earlier task's | — | 2, 7 |
| INTAKE → CLASSIFIED | Same request | Support Resolution OS | The title (or the problem type sent) maps to a service-issue, installation-defect or system-anomaly class. Of the three, the code read reaches only the service-issue class: no title in the title map or the seeded partner-category list maps to the other two, and no sender sends a problem type except for shifting, and the written reclass of a customer blocked by supply to the system-anomaly class never runs, because intake fixes the access state at enabled ([step 2](steps/02-service-task-created.md#3-rules-timers-and-money)) | Sets the deadline from intake (see Measures and clocks) | 2 |
| INTAKE → REDIRECTED | Same request | Support Resolution OS | The title is blank, so it maps to "other", the request class. With shadow mode on (a business branch of the title check), any unknown title also maps to "other". A blocked access state would redirect too, but intake fixes the state at enabled, so that branch never runs ([step 2](steps/02-service-task-created.md#3-rules-timers-and-money)) | No executor, no restore task; nothing tells anyone | 2 |
| REDIRECTED → CLASSIFIED | The newer record service's title change | Support Resolution OS | The new title maps to a problem; the deadline still counts from the first intake | Then CLASSIFIED → ASSIGNED as below | 2 |
| CLASSIFIED → ASSIGNED | Same request | Support Resolution OS | Service issue and installation defect go to the connection's CSP; system anomaly would go to the platform executor, but nothing in the code read produces that class (ISS-SERVICE-13 (High)). Support Resolution OS assigns the CSP whether or not it is exiting | Assignment: (new) → OPEN; for a CSP, Restore task: (new) → PENDING_ACCEPTANCE unless TAS refuses an exiting CSP (ISS-SERVICE-64 (High)); arms the first-response timer, the deadline timer and (for seven class and subtype pairs, CSP only) the TAT breach timer | 2 |
| ASSIGNED → ESCALATED | First-response timer, at intake plus the first-response window | Support Resolution OS | Still ASSIGNED and no first response stamped (the stamp never arrives from TAS). Needs the task scheduler (on by code default) | Tier 0; Assignment: OPEN → REASSIGNED; Restore task: PENDING_ACCEPTANCE, ACCEPTED, ASSIGNED_TECHNICIAN, IN_PROGRESS, AWAITING_VERIFICATION → CANCELLED with no replacement; arms the hand-off timer | 5 |
| ASSIGNED → ESCALATED | Deadline timer, at the deadline | Support Resolution OS | Escalation count below the maximum (code default 3); task scheduler as above | Tier 1; TAS bumps the restore task's unread count, or moves Restore task: AWAITING_VERIFICATION → IN_PROGRESS; arms the hand-off timer | 5 |
| ESCALATED → ESCALATED | Deadline timer, at the deadline | Support Resolution OS | As above, while still escalated from tier 0 | Tier 1, as above | 5 |
| ESCALATED → ASSIGNED | Hand-off timer, at escalation plus the hand-off window | Support Resolution OS | Below the hand-off limit (code default 3): the same executor, with no open assignment left | The same auto-reassignment as tier 0: Assignment: OPEN → REASSIGNED (when tier 0 was skipped) or REASSIGNED → REASSIGNED, count up; TAS gets a reassignment with no executor and cancels any live restore task of the CSP (Restore task: PENDING_ACCEPTANCE, ACCEPTED, ASSIGNED_TECHNICIAN, IN_PROGRESS, AWAITING_VERIFICATION → CANCELLED) | 5 |
| ESCALATED → ASSIGNED | Hand-off timer | Support Resolution OS | At the hand-off limit: the executor becomes the platform (the zone as placeholder). Each tier's hand-off fires once and only tiers 0 and 1 are armed, so with the code-default limit (3) the count reaches 3 only on the last hand-off, which takes the row above; takeover needs a limit set to 2 or less | Platform takeover: Assignment: (new) → OPEN for the platform; Restore task: PENDING_ACCEPTANCE, ACCEPTED, ASSIGNED_TECHNICIAN, IN_PROGRESS, AWAITING_VERIFICATION → CANCELLED (if one is still live); TAS creates nothing for the platform | 5 |
| ASSIGNED, ESCALATED → RESOLVED | The system check, from TAS's Resolve | Support Resolution OS | Not already RESOLVED, CLOSED, UNRESOLVABLE or REDIRECTED. Runs the connection check only for the no-internet subtypes; any result resolves: ISS-SERVICE-01 (Critical) | Turnaround flag from resolution time against the deadline; Restore task: AWAITING_VERIFICATION → COMPLETED with the check result; Assignment stays OPEN; the quality signal goes out | 4 |
| ASSIGNED, ESCALATED → RESOLVED | TAS's restore task completed | Support Resolution OS | Not already terminal (it usually is, from the system check) | Assignment: OPEN → RESOLVED; quality signal | 4 |
| ASSIGNED, ESCALATED → RESOLVED | TAS's direct close of a television-camera, adapter or recharge-expired task | Support Resolution OS | One of those three subtypes; not already terminal | Assignment: OPEN → RESOLVED; quality signal, which Quality OS excludes from scoring | 4 |
| ASSIGNED, ESCALATED → RESOLVED | Kapture closure from the newer record service | Support Resolution OS | Not terminal; resolution time is the closing time the caller sends (ISS-SERVICE-03 (Critical)) | Restore task: PENDING_ACCEPTANCE, ACCEPTED, ASSIGNED_TECHNICIAN, IN_PROGRESS, AWAITING_VERIFICATION → COMPLETED as the Wiom CX team's close; quality signal. When already terminal: a card-retirement request that TAS does not subscribe to | 4 |
| ASSIGNED, ESCALATED → RESOLVED | Asset Custody OS's swap committed | Support Resolution OS | No status guard | Swap mirror: REQUESTED → COMMITTED; Restore task completes; quality signal | 6 |
| CLOSED, UNRESOLVABLE → RESOLVED | Asset Custody OS's swap committed, late | Support Resolution OS | No status guard (ISS-SERVICE-04 (Critical)) | A second resolved event and quality signal; the record stays RESOLVED | 6 |
| RESOLVED → CLOSED | Delivery of the quality signal | Support Resolution OS | First delivery only | Quality OS writes or completes the resolution score row (platform-executor tasks excluded) | 4 |
| ASSIGNED, ESCALATED → UNRESOLVABLE | Delivery of an unresolvable quality signal | Support Resolution OS | Signal sent after Connection Lifecycle OS's connection deactivated, or TAS's unresolved close of a direct-close subtype with one of ten reasons | Assignment: OPEN → CLOSED_BY_ESCALATION; Restore task: PENDING_ACCEPTANCE, ACCEPTED, ASSIGNED_TECHNICIAN, IN_PROGRESS, AWAITING_VERIFICATION → CANCELLED; Quality OS writes the resolution score row with no resolution time. After a deactivation, long-open counts it as a breach 48 hours after classification unless the subtype is on Quality OS's exclusion list (ISS-SERVICE-66 (Critical)). An unresolved close is always one of the three subtypes on that list (`code default`), so its row counts in no metric (Measures and clocks) | 4 |
| ASSIGNED, ESCALATED → PENDING_VERIFICATION | The task-resolution route | Support Resolution OS | Nothing in the code read calls it | Arms a telemetry timer and a customer-verification timer, both on the task scheduler that also runs tier 0. The telemetry step is a stub that always records inconclusive; the customer prompt is a log line, so nothing reaches the customer | none |
| PENDING_VERIFICATION → RESOLVED | Customer confirms on the verification-response route, or the customer-verification timer | Support Resolution OS | Nothing calls the route. With no answer the timer resolves the task, recorded as customer unverified: silence counts as resolved | Assignment: OPEN → RESOLVED; quality signal | none |
| PENDING_VERIFICATION → ESCALATED | Customer denies on the verification-response route | Support Resolution OS | Nothing calls it. The tier goes up by one from where it stood, and Support Resolution OS arms an escalation check at the new tier after the intervention window (4 hours, `code default`). From tier 0 (no deadline escalation yet) the task reaches tier 1; only a task already at tier 1 reaches tier 2, the only path to tier 2 | At tier 1 TAS keeps the card: Restore task: AWAITING_VERIFICATION → IN_PROGRESS, or an unread bump; the tier-1 check then does nothing before the deadline. At tier 2 TAS cancels the card (Restore task: PENDING_ACCEPTANCE, ACCEPTED, ASSIGNED_TECHNICIAN, IN_PROGRESS, AWAITING_VERIFICATION → CANCELLED); when the tier-2 check fires below the maximum escalation count, Assignment: OPEN → CLOSED_BY_ESCALATION and Assignment: (new) → OPEN for the platform (the service task back to ASSIGNED) | none |
| ASSIGNED, ESCALATED → RECLASSIFIED_TO_PLATFORM | The reclassify route, with evidence, inside the reclassification window | Support Resolution OS | Nothing in the code read calls it | Assignment: OPEN → DIAGNOSED_NOT_CSP; cancels the TAT breach timer. Quality OS, on the reclassification event, clears an existing resolution score row's turnaround flag but keeps its empty resolution time and breach stamp, so a task a breach signal had already put in the metrics stays there as a miss and a long-open breach; a task with no row gets none (ISS-SERVICE-33 (Medium)) | none |
| RECLASSIFIED_TO_PLATFORM → ASSIGNED | Same request | Support Resolution OS | As above | Assignment: (new) → OPEN for the platform; Restore task: PENDING_ACCEPTANCE, ACCEPTED, ASSIGNED_TECHNICIAN, IN_PROGRESS, AWAITING_VERIFICATION → CANCELLED. The platform's later resolution reaches Quality OS as a platform-executor signal, which it skips | none |

Shifting records share this lifecycle (their class is stored as shifting, outside the class enum). They skip the
escalation to the platform and end UNRESOLVABLE directly: reached in other workflows.

### Assignment · Support Resolution OS

A second record per service task: one row per executor handed the case, with the first-response deadline, the
reassignment count, the diagnosis and any replacement recorded.

| State | Meaning | End state? | Steps |
|---|---|---|---|
| OPEN | The executor holds it | No | 2, 3, 4 |
| CLOSED_BY_ESCALATION | Closed by a tier 2 escalation, a connection deactivation or an unresolved close | Yes | 4 |
| DIAGNOSED_NOT_CSP | The CSP showed it is not its fault; nothing in the code read reaches it | Yes | none |
| RESOLVED | Closed with the case | Yes | 4 |
| REASSIGNED | Support Resolution OS took it off the executor at a first-response miss or a hand-off below the limit, naming no new executor | No | 5 |

| From → To | Trigger | System | Condition | Also moves | Step |
|---|---|---|---|---|---|
| (new) → OPEN | Service task: CLASSIFIED → ASSIGNED, a platform takeover, or a reclassification | Support Resolution OS | One per hand-over | — | 2, 5 |
| OPEN → REASSIGNED | First-response timer, or the hand-off timer when tier 0 was skipped (the deadline timer fired first) | Support Resolution OS | Reassignments below the hand-off limit | TAS cancels the CSP's restore task | 5 |
| REASSIGNED → REASSIGNED | Hand-off timer | Support Resolution OS | As above; the count rises | As above | 5 |
| OPEN → RESOLVED | TAS's restore task completed, TAS's direct close, or the customer-verification timer | Support Resolution OS | The service task was not yet terminal. The system check, the Kapture closure and the swap commit leave it OPEN | — | 4 |
| OPEN → CLOSED_BY_ESCALATION | Connection deactivated, an unresolved close, or a tier 2 escalation | Support Resolution OS | — | — | 4 |
| OPEN → DIAGNOSED_NOT_CSP | The reclassify route | Support Resolution OS | Nothing calls it | — | none |

**Stays in step by:** Support Resolution OS writes it in the same transaction as the service task. It can disagree:
a closed service task often keeps an OPEN assignment, and after a first-response miss the service task is ASSIGNED
with no open assignment.

### Swap mirror · Support Resolution OS

Support Resolution OS's copy of the Netbox swap state, kept on the service task. Only the task-resolution route,
which nothing calls, reads it to refuse a Resolve; the live Resolve path never reads it. The apps keep their own lock:
they show "continue swap" instead of Resolve while Asset Custody OS reports the swap live.

| State | Meaning | End state? | Steps |
|---|---|---|---|
| REQUESTED | A swap started | No | 6 |
| PROVISIONAL | Read as "in progress" but never written here | No | none |
| COMMITTED | The swap committed; the task was resolved | Yes | 6 |
| FAILED | The swap failed; the task stays open | No | 6 |

| From → To | Trigger | System | Condition | Also moves | Step |
|---|---|---|---|---|---|
| (new) → REQUESTED | CSP app or Technician App: confirm the swap | Support Resolution OS | A device pair saved by a gate check, passed or not; no actionable-state check here (ISS-SERVICE-05 (Critical)) | Asset Custody OS starts the swap: Netbox swap: (new) → REQUESTED | 6 |
| FAILED, COMMITTED → REQUESTED | A new confirm | Support Resolution OS | As above; after a commit the pair is still on the task, and Asset Custody OS refuses the request without sending a failure, so the mirror stays REQUESTED | As above | 6 |
| REQUESTED → COMMITTED | Asset Custody OS's swap committed | Support Resolution OS | — | Service task: ASSIGNED, ESCALATED → RESOLVED | 6 |
| REQUESTED → FAILED | Asset Custody OS's swap failed | Support Resolution OS | — | Clears the device pair and the resolution type | 6 |

**Stays in step by:** Asset Custody OS's committed and failed events. It skips PROVISIONAL, and it can disagree:
a guard refusal at Asset Custody OS sends no failure, so the mirror stays REQUESTED (a swap-timeout timer only logs,
and needs the task scheduler). Confirm then returns the stuck request, so the swap cannot restart; the apps, which
read Asset Custody OS, offer Resolve again.

## Restore task

### Restore task · TAS

TAS's copy of the service task, and the one the CSP works: one record per service task handed to a CSP, holding
the deadline (the service task's), the named Technician, the urgency, the check results, the resolver and the
unread count. Its state enum is shared with the shifting task family. Its history is TAS's timeline of the task's
events, which both apps' drilldowns show newest first; the drilldowns' block for a connection's earlier problems
stays empty, because the CSP gateway sends no entries for it. Each restore task is its own card: TAS's queue can
fold cards that share an incident key into one incident card, but nothing sets a restore task's incident key and no
sender creates the outage task family that card needs ([step 2](steps/02-service-task-created.md#5-upstream-downstream-and-interfaces)).

| State | Meaning | End state? | Steps |
|---|---|---|---|
| PENDING_ACCEPTANCE | New for the CSP | No | 2, 3 |
| ACCEPTED | The CSP accepted, or took the task back from a Technician | No | 3 |
| ASSIGNED_TECHNICIAN | Named to a Technician | No | 3 |
| IN_PROGRESS | Work started; no live app sends the start | No | 3 |
| AWAITING_VERIFICATION | Resolve tapped; waiting for Support Resolution OS | No | 4 |
| COMPLETED | Resolved | Yes | 4, 6 |
| CANCELLED | Taken away: reassignment, platform takeover, unresolvable, or reclassification | Yes | 4, 5 |

```mermaid
stateDiagram-v2
  [*] --> PENDING_ACCEPTANCE : service task assigned to a CSP
  PENDING_ACCEPTANCE --> ACCEPTED : accept
  PENDING_ACCEPTANCE --> ASSIGNED_TECHNICIAN : send to a team member
  ACCEPTED --> ASSIGNED_TECHNICIAN : send to a team member
  IN_PROGRESS --> ASSIGNED_TECHNICIAN : send to a team member
  ASSIGNED_TECHNICIAN --> ASSIGNED_TECHNICIAN : direct rename, no live caller
  ACCEPTED --> IN_PROGRESS : start work, no live caller
  ASSIGNED_TECHNICIAN --> IN_PROGRESS : start work, no live caller
  ASSIGNED_TECHNICIAN --> ACCEPTED : take back
  IN_PROGRESS --> ACCEPTED : take back
  PENDING_ACCEPTANCE --> AWAITING_VERIFICATION : Resolve
  ACCEPTED --> AWAITING_VERIFICATION : Resolve
  ASSIGNED_TECHNICIAN --> AWAITING_VERIFICATION : Resolve
  IN_PROGRESS --> AWAITING_VERIFICATION : Resolve
  AWAITING_VERIFICATION --> IN_PROGRESS : escalation after a failed check call
  AWAITING_VERIFICATION --> COMPLETED : service task resolved
  ACCEPTED --> COMPLETED : direct close or service task resolved
  ASSIGNED_TECHNICIAN --> COMPLETED : direct close or service task resolved
  IN_PROGRESS --> COMPLETED : direct close or service task resolved
  PENDING_ACCEPTANCE --> COMPLETED : service task resolved
  PENDING_ACCEPTANCE --> CANCELLED : reassignment, takeover or unresolvable
  ACCEPTED --> CANCELLED : reassignment, takeover or unresolvable
  ASSIGNED_TECHNICIAN --> CANCELLED : reassignment, takeover or unresolvable
  IN_PROGRESS --> CANCELLED : reassignment, takeover or unresolvable
  AWAITING_VERIFICATION --> CANCELLED : reassignment, takeover or unresolvable
```

| From → To | Trigger | System | Condition | Also moves | Step |
|---|---|---|---|---|---|
| (new) → PENDING_ACCEPTANCE | Support Resolution OS's task created | TAS | The executor is a CSP; the CSP is not exiting (an in-memory list, filled by exit-stage changes and lost on restart; an exiting CSP's service task stays ASSIGNED with no card, ISS-SERVICE-64 (High)); no live restore task for the same service task and CSP | Copies the deadline; arms the 30-minute nudge, urgent and overdue timers; the CSP owner and Admins get a push | 2 |
| PENDING_ACCEPTANCE → ACCEPTED | CSP app: send to team, picking self | TAS | The path CSP id (from the token) matches the task's CSP; no member check | The first-response stamp, which never leaves TAS; the CSP gets an "accepted" push; the 15-minute nudge | 3 |
| PENDING_ACCEPTANCE, ACCEPTED, IN_PROGRESS → ASSIGNED_TECHNICIAN | CSP app: send to team, picking a member (the app accepts first, then names the member) | TAS | As above | Names the Technician; the Technician and the CSP get pushes; the IVR service can repoint the IVR PIN to the Technician (wiring UNKNOWN) | 3 |
| ASSIGNED_TECHNICIAN → ASSIGNED_TECHNICIAN | A direct rename | TAS | No live app sends it: the CSP app takes the task back, then names the new member | As above | none |
| ACCEPTED, ASSIGNED_TECHNICIAN → IN_PROGRESS | A start-work action | TAS | No live app sends it | — | none |
| ASSIGNED_TECHNICIAN, IN_PROGRESS → ACCEPTED | CSP app: change the member or Resolve on a task named to a member | TAS | As above | Clears the Technician; the CSP gets a push, the Technician none; the IVR service can point the IVR PIN back to the CSP owner (wiring UNKNOWN, as for naming) | 3 |
| PENDING_ACCEPTANCE, ACCEPTED, ASSIGNED_TECHNICIAN, IN_PROGRESS → AWAITING_VERIFICATION | CSP app or Technician App: Resolve | TAS | As above | System check result: NOT_RUN → PENDING; records the resolver (owner, Technician or other); calls Support Resolution OS's system check in the same request, which resolves the service task | 4 |
| IN_PROGRESS → AWAITING_VERIFICATION | A customer-check action | TAS | No live app reaches it; the route TAS then calls does not exist, so the task waits for an outside event | Customer check result: NOT_RUN → PENDING | none |
| AWAITING_VERIFICATION → IN_PROGRESS | Any Support Resolution OS escalation below tier 2 while the task awaits verification | TAS | Reached only when the system-check call failed (TAS logs and drops the error), since a working call resolves the service task in the same request | Re-arms the urgency timers; the CSP gets a "verification denied" push | 5 |
| PENDING_ACCEPTANCE, ACCEPTED, ASSIGNED_TECHNICIAN, IN_PROGRESS, AWAITING_VERIFICATION → COMPLETED | Support Resolution OS's service task resolved | TAS | The first live restore task for the service task, whatever its CSP | Copies the check result; records the resolver (the Wiom CX team for an agent closure, which leaves the card unread); emits restore task completed (Support Resolution OS skips it when already resolved); the CSP and every Technician of the CSP get a push | 4, 6 |
| ACCEPTED, ASSIGNED_TECHNICIAN, IN_PROGRESS → COMPLETED | A direct close as resolved: no live app sends it for a restore task; the CSP gateway passes any action name through | TAS | Subtype television camera, adapter or recharge expired | Emits restore task completed, then the resolution | 4 |
| ACCEPTED, ASSIGNED_TECHNICIAN, IN_PROGRESS → CANCELLED | A direct close as unresolved, with one of ten reasons shared with Support Resolution OS: customer unreachable, customer not home, customer asked for another day, customer refused, connection inactive, infrastructure unavailable, maximum escalation reached, area not serviceable, Netbox not compatible, other; no live app sends it | TAS | As above | Service task: ASSIGNED, ESCALATED → UNRESOLVABLE | 4 |
| PENDING_ACCEPTANCE, ACCEPTED, ASSIGNED_TECHNICIAN, IN_PROGRESS, AWAITING_VERIFICATION → CANCELLED | Support Resolution OS's reassignment (tier 0, or a hand-off below the limit), platform takeover, tier 2 escalation, reclassification, or unresolvable quality signal | TAS | A reassignment creates a replacement only for a named CSP executor type, which Support Resolution OS never sends | Cancels all timers; no push to anyone | 4, 5 |

**Stays in step by:** Support Resolution OS's events. It can disagree: it may be COMPLETED while the service task
is UNRESOLVABLE (a late swap re-resolves only the service task), or CANCELLED while the service task is ASSIGNED
(after a reassignment); a title change updates its class and subtype in place.

### Restore urgency · TAS

| State | Meaning | End state? | Steps |
|---|---|---|---|
| NORMAL | No deadline crossing yet | No | 3 |
| URGENT | Within the urgent buffer before the deadline | No | 3 |
| OVERDUE | Past the deadline plus the Overdue Time Buffer | No | 3, 5 |

| From → To | Trigger | System | Condition | Also moves | Step |
|---|---|---|---|---|---|
| NORMAL → URGENT | Urgent timer, at the deadline less the urgent buffer | TAS | Restore task: PENDING_ACCEPTANCE, ACCEPTED, ASSIGNED_TECHNICIAN or IN_PROGRESS | A reason line and an unread-count bump; no event | 3 |
| NORMAL, URGENT → OVERDUE | Overdue timer, at the deadline plus the Overdue Time Buffer; or at once, with no buffer, when Restore task: AWAITING_VERIFICATION → IN_PROGRESS happens after the deadline | TAS | As above | As above | 3, 5 |

**Stays in step by:** TAS's own timers, on its restore scheduler (on by code default). Nothing writes NORMAL
again.

### System check result · TAS

| State | Meaning | End state? | Steps |
|---|---|---|---|
| NOT_RUN | No check asked, or the subtype is outside the connection check | No | 4 |
| PENDING | Resolve tapped | No | 4 |
| PASS | The connection check said yes, or a swap committed | Yes | 4, 6 |
| FAIL | The check said no with high confidence | Yes | 4 |
| UNAVAILABLE | No answer, a low-confidence no, or any value outside the list | Yes | 4 |
| TIMEOUT | Defined; nothing in the code read produces it | Yes | none |

| From → To | Trigger | System | Condition | Also moves | Step |
|---|---|---|---|---|---|
| (new) → NOT_RUN | Restore task created | TAS | — | — | 2 |
| NOT_RUN → PENDING | Resolve | TAS | — | — | 4 |
| PENDING → PASS | Service task resolved, carrying the result | TAS | No-internet subtypes with a yes, or a swap commit | Restore task completes either way | 4, 6 |
| PENDING → FAIL | As above | TAS | A high-confidence no | Restore task still completes (ISS-SERVICE-01 (Critical)) | 4 |
| PENDING → UNAVAILABLE | As above | TAS | No answer or a low-confidence no | As above | 4 |
| PENDING → NOT_RUN | As above | TAS | Subtype outside the connection check | As above | 4 |

**Stays in step by:** Support Resolution OS's resolved event. The result never gates the restore task.

### Customer check result · TAS

| State | Meaning | End state? | Steps |
|---|---|---|---|
| NOT_RUN | Never asked | No | 4 |
| PENDING | Asked; the route TAS calls does not exist | No | none |
| PASS | Customer confirmed; nothing in the code read reaches it | Yes | none |
| FAIL | Customer denied; nothing in the code read reaches it | Yes | none |

The enum also names TIMEOUT and UNAVAILABLE, which the database refuses for this field.

| From → To | Trigger | System | Condition | Also moves | Step |
|---|---|---|---|---|---|
| (new) → NOT_RUN | Restore task created | TAS | — | — | 2 |
| NOT_RUN → PENDING | A customer-check action | TAS | No live app reaches it | Restore task: IN_PROGRESS → AWAITING_VERIFICATION | none |
| PENDING → PASS | A verification callback | TAS | Nothing calls the callback | Would complete the restore task | none |
| PENDING → FAIL | A verification callback | TAS | Nothing calls the callback | Would return the restore task to IN_PROGRESS | none |

**Stays in step by:** nothing live. The customer is never asked.

## Legacy service record

### Legacy service record · legacy tickets service

The older record the customer and the Wiom CX team see, kept by the legacy tickets service and mirrored in Kapture. Its
record type is the service type for supply-down and recharge-done problems, and the others type for frequent disconnection and slow speed.
Records assigned to the CSP queue are sent to Support Resolution OS. Its resolution type is a condition, not a
state. Its history is in Kapture, where the legacy tickets service mirrors its status changes and adds system
comments, except the reopen comment, which stays in the legacy tickets service. The record keeps its legacy reopen
count, with the source and time of each reopen; the customer sees no more than the chat messages.

| State | Meaning | End state? | Steps |
|---|---|---|---|
| OPEN | Open, or reopened | No | 1, 2, 7 |
| RESOLVED | Resolved by the Wiom CX team in Kapture, or by another resolve path | No | 4, 7 |
| CLOSED | Closed by the customer's rating, a recharge, an auto-close or a bulk close | No | 7 |

```mermaid
stateDiagram-v2
  [*] --> OPEN : chat, Kapture or call
  OPEN --> RESOLVED : resolved in Kapture
  RESOLVED --> CLOSED : customer rates
  OPEN --> CLOSED : customer rates, recharge, auto-close or bulk close
  RESOLVED --> OPEN : reopen
  CLOSED --> OPEN : reopen
```

| From → To | Trigger | System | Condition | Also moves | Step |
|---|---|---|---|---|---|
| (new) → OPEN | Customer app chat: create the record (through the booking service), or any new Kapture record through the webhook: one the Wiom CX team creates, or the half-record the IVR service raises in Kapture for a helpline call | legacy tickets service | The create route has no one-open-record check. The webhook ignores only Kapture records raised from the CSP side and Kapture sub-records; it takes type and subtype from the Kapture disposition (others type when unknown) and may re-route the queue by title. A helpline half-record's title, folder and queue come from the IVR service's per-queue data (UNKNOWN), and it passes through the newer record service on its way to Kapture | When assigned to the CSP queue: the intake notice to Support Resolution OS (Service task: (new) → INTAKE), unless the duplicate check diverts it (below); a message with the turnaround time, a TAT breach check at 4 or 24 hours; the record is created in Kapture if it came from chat | 1, 2 |
| OPEN → RESOLVED | Wiom CX team resolves or disposes in Kapture (webhook), the agent status route, or the legacy resolve route | legacy tickets service | The legacy resolve route has no caller in the code read; no path from Support Resolution OS | The customer gets a "resolved" message; for service-type records the customer backend sends the apology quoting extra internet hours and may give a coupon, but adds no hours (ISS-SERVICE-23 (High)). Support Resolution OS is not told. For a record whose Kapture disposition is supply down or recharge done but internet not working, and whose Kapture status is not yet completed, the ping completion check below runs | 4 |
| RESOLVED, OPEN → CLOSED | Customer app: rate the resolution | legacy tickets service | The rating saved first. The close takes a record in any status but CLOSED, and the rating screen opens from any chat message carrying a record id, so a rating on a reopened (OPEN) record closes it while the reopen's service task lives on | Kapture is set completed | 7 |
| OPEN → CLOSED | The call-centre auto-close, 2 hours after the Kapture webhook created the record | legacy tickets service | Only a record the webhook created: one the Wiom CX team raised in Kapture, or a helpline half-record; never a chat record, which the legacy tickets service creates itself. The legacy tickets service arms it only when, at creation, the record sits in the call-centre queue with Kapture status new, open or unassigned and an existing-customer disposition. Two hours later the legacy tickets service reads Kapture again and closes only if all three still hold; a record moved to the CSP queue, or worked, in those 2 hours is left alone | Kapture set completed with a system remark; the customer is not told. No service task exists for such a record (only the CSP queue sends an intake notice), so nothing else notices. The customer's next contact finds no open record (`inferred`) and starts again | 1, 7 |
| OPEN → CLOSED | An admin bulk close, or an older recharge message whose sender is not in the snapshot (the customer backend's recharge message closes only pickup and cash-collection records) | legacy tickets service | — | — | 7 |
| RESOLVED, CLOSED → OPEN | Customer app chat: same issue (reopen), the direct reopen action, or the Wiom CX team reopens in Kapture | legacy tickets service | Not already OPEN; a 48-hour window from resolution applies to the chat source and to the default source, which the customer app's direct reopen gets because it sends none; Kapture reopens have no window | Priority set high; the legacy reopen count rises by one, with this reopen's source and time, and the legacy tickets service writes a system comment carrying the count, which it does not send to Kapture; Support Resolution OS gets an intake notice as call centre (Service task: (new) → INTAKE, a reopen when inside its own window); a customer message; Kapture reopened | 7 |

**Duplicate check.** When the Wiom CX team creates a record in the CSP queue or moves one there, the legacy tickets service
first looks for another OPEN record of the customer of the same type (or both internet problems) whose legacy CSP
task is still live in the legacy task service. If it finds one, it moves the new record to the duplicate queue and
sends no intake notice: no service task and no restore task. The legacy task service now creates no tasks,
so this fires only on older records whose tasks remain; whether a CSP-resolved record still has a
live legacy task is UNKNOWN. The chat create route runs no such check.

**Ping completion check.** After a supply-down or recharge-done record resolves, the legacy tickets service asks for
the Netbox's last ping time (router outage detection's device-status route, whose code is not in the snapshot) and
marks the Kapture status completed with a system remark when the Netbox has pinged. A resolve through Kapture
schedules the check for 2 hours later and takes a ping inside those 2 hours; failing that, it checks again 24 hours
later and takes a ping inside those 24 hours; failing that, nothing moves. The resolve message the legacy installation service
sends when an older CSP task resolves checks at once for a ping since the record was raised, then schedules the
2-hour check; shifting records skip it. A scheduled check skips a record that is OPEN again (reopened). The legacy record's
own state stays RESOLVED: only its Kapture status changes. Whether Kapture's completed status reaches the service task
depends on the newer record service ([core §9](00-core.md#9-unknowns-and-where-reality-may-differ)).

**Stays in step by:** nothing with the service task. The legacy tickets service and Kapture sync each other by webhooks and
updates; Support Resolution OS hears only creates and reopens from the legacy tickets service, and closures and title
changes from the newer record service. The two disagree for good after a CSP resolve.

## Chat session

### Chat session · booking service

The customer's in-chat problem flow, held as a short-lived record (60 minutes after the last update, code
default) per customer account. It is deleted, not ended in a state, when a gate stops the flow, a record is
created, the customer types free text, the flow restarts or the time runs out.

| State | Meaning | End state? | Steps |
|---|---|---|---|
| A | Plan-active gate | No | 1 |
| B | Open-record gate | No | 1 |
| C | Recently-resolved gate | No | 1 |
| C_ASK_SAME | Asked "same issue?" about a resolved record last updated in the last 48 hours | No | 1, 7 |
| D | Ping gate | No | 1 |
| D_ASK_NETBOX | Asked whether the Netbox is on | No | 1 |
| D_TROUBLESHOOT | Defined; never written | No | none |
| D_RECHECK | Defined; never written | No | none |
| E | Asked to pick the problem | No | 1 |
| E_TROUBLESHOOT | Defined; never written | No | none |
| E_RECHECK | Defined; never written | No | none |
| TICKET_CREATE | A record is being created or reopened | No | 1, 7 |
| COMPLETED | Defined; never saved (the session is deleted first) | Yes | none |
| KILLED | Defined; never written (a kill deletes the session) | Yes | none |

```mermaid
stateDiagram-v2
  [*] --> A : internet problem in chat
  A --> B : plan active
  B --> C : no open record found
  C --> C_ASK_SAME : resolved in the last 48 hours
  C --> D : none resolved recently
  D --> E : Netbox pinged recently
  D --> D_ASK_NETBOX : no recent ping or an error
  C_ASK_SAME --> TICKET_CREATE : same issue, reopen
  D_ASK_NETBOX --> TICKET_CREATE : create the record
  E --> TICKET_CREATE : create the record
```

| From → To | Trigger | System | Condition | Also moves | Step |
|---|---|---|---|---|---|
| (new) → A | Chat: an internet problem | booking service | The chat intent is internet issue; the customer state is active or inactive after expiry; app version at or above the gate (3042, code default) | — | 1 |
| A → B | Same request | booking service | Not inactive after expiry (else a recharge prompt and the session is deleted) | — | 1 |
| B → C | Same request | booking service | No open service-type or others-type record with an internet subtype among the legacy tickets service's latest (else the open-record message, the IVR PIN trigger, and the session is deleted) | — | 1 |
| C → C_ASK_SAME | Same request | booking service | A resolved service-type or others-type internet record whose last update is within 48 hours (code default). The booking service measures from the last update, the legacy tickets service's reopen from the resolution, so a record resolved earlier but touched since gets "same issue?" and then a refused reopen (ISS-SERVICE-63 (Medium)) | The "same issue?" message | 1, 7 |
| C → D | Same request | booking service | None | — | 1 |
| D → E | Same request | booking service | The Netbox's last ping within 10 minutes (code default) | The problem-choice message | 1 |
| D → D_ASK_NETBOX | Same request | booking service | No recent ping, or any error | The "is the Netbox on?" message | 1 |
| C_ASK_SAME → TICKET_CREATE | Customer app chat: same issue | booking service | Session alive | Legacy service record: RESOLVED, CLOSED → OPEN; the session is deleted | 7 |
| D_ASK_NETBOX, E → TICKET_CREATE | Customer app chat: create the record | booking service | Session alive; the app sends the problem it holds, supply down if none | Legacy service record: (new) → OPEN; the session is deleted | 1 |

## IVR PIN

### IVR PIN · IVR service

A pair of six-digit IVR PINs per restore task (one for the customer, one for the CSP side) that connects a call to the
other party without either number. The number a customer's IVR PIN reaches is the named Technician's, else the CSP
owner's.

| State | Meaning | End state? | Steps |
|---|---|---|---|
| ALLOCATED | In use for a task | No | 2, 3 |
| DEALLOCATED | Returned to the pool | Yes | none |

```mermaid
stateDiagram-v2
  [*] --> ALLOCATED : allocate for a restore task
  ALLOCATED --> DEALLOCATED : delete or recycle
```

| From → To | Trigger | System | Condition | Also moves | Step |
|---|---|---|---|---|---|
| (new) → ALLOCATED | The allocate route | IVR service | Caller UNKNOWN in the code read; a restore task reuses the pair already held for the same record | Marks the pair shown when the IVR connection flag is on (off by `code default`) or the CSP is in the test cohort. Only a shown pair is passed to the legacy tickets service and sent to the customer; a hidden IVR PIN reads back empty, so both apps dial the customer's own number | 2 |
| ALLOCATED → DEALLOCATED | The delete or recycle route | IVR service | No scheduled caller ("todo"); nothing frees an IVR PIN when a task completes | — | none |

The IVR service has a route that repoints the customer's IVR PIN, without changing its state, when a Technician is
named or taken back; whether TAS's events reach it is UNKNOWN (no subscription or caller in the code read). With the IVR
connection flag off (its `code default`), the IVR service also hands back the customer's own number instead of
bridging a CSP's masked call, unless the CSP is in the test cohort.

## Netbox swap

### Netbox swap · Asset Custody OS

The main lifecycle. One record per app swap of a customer's Netbox during a service task, holding both Netboxes,
the CSP, the service task, retries, the commit reason (verified, CSP override, automatic override) and the
attestation. On the CSP platform no other record holds an app swap's history: the commit writes no custody audit row
for either Netbox, and the CSP gateway builds the Netbox history the CSP app shows from that audit log alone
(ISS-SERVICE-24 (Medium)). No interface in the inventory shows the swap once the swap screens close. Wiom Hub's swap creates no record here: only the inventory system's swap
audit holds it, and Netbox custody never moves (Wiom Hub: swap the Netbox; ISS-SERVICE-65 (Critical)).

| State | Meaning | End state? | Steps |
|---|---|---|---|
| REQUESTED | Accepted for a swap; written and replaced within one request | No | 6 |
| PROVISIONAL | The Netbox remote service has moved the connection to the new Netbox; custody has not moved | No | 6 |
| COMMITTED | Custody moved; the service task resolves | Yes | 6 |
| FAILED | Ended without a swap | Yes | 6 |

```mermaid
stateDiagram-v2
  [*] --> REQUESTED : confirm the swap
  REQUESTED --> PROVISIONAL : remote swap succeeded
  REQUESTED --> FAILED : remote swap failed or deactivation
  PROVISIONAL --> COMMITTED : verified, CSP override or automatic override
  PROVISIONAL --> FAILED : deactivation started
```

| From → To | Trigger | System | Condition | Also moves | Step |
|---|---|---|---|---|---|
| (new) → REQUESTED | Support Resolution OS's swap request, after Swap mirror: (new) → REQUESTED | Asset Custody OS | No other swap live on either Netbox or the task; the old Netbox DEPLOYED on this connection; the new one CUSTODIED or IDLE; all three on the same CSP. A refusal creates no record and sends no failure | — | 6 |
| REQUESTED → PROVISIONAL | Same request: the Netbox remote service confirms the swap | Asset Custody OS | — | Arms the first liveness check and the automatic override at the exhaust cap, on the callback scheduler; what happens under its `code default` (off): [step 6](steps/06-netbox-swap.md#3-rules-timers-and-money) | 6 |
| REQUESTED → FAILED | Same request: the Netbox remote service refuses, or no answer | Asset Custody OS | — | Swap mirror: REQUESTED → FAILED | 6 |
| PROVISIONAL → COMMITTED | A liveness check (a recurring timer, or CSP app: retry) answers yes | Asset Custody OS | The connection pinged; it checks the connection, not the new Netbox | Netbox custody: DEPLOYED → RETRIEVAL_PENDING (old); Netbox custody: CUSTODIED, IDLE → DEPLOYED (new); Swap mirror: REQUESTED → COMMITTED; Service task: ASSIGNED, ESCALATED → RESOLVED; Quality OS updates the connection's Netbox type | 6 |
| PROVISIONAL → COMMITTED | CSP app or Technician App: self-attest | Asset Custody OS | At least three checks missed; the caller's CSP is stored, never compared (ISS-SERVICE-05 (Critical)) | As above, commit reason CSP override | 6 |
| PROVISIONAL → COMMITTED | Automatic override timer | Asset Custody OS | Still PROVISIONAL at the exhaust cap; no check | As above, commit reason automatic override | 6 |
| PROVISIONAL → FAILED | Connection Lifecycle OS's deactivation started (through custody) | Asset Custody OS | A swap live on either Netbox | Swap mirror: REQUESTED → FAILED; the remote mapping is not reversed | 6 |

### Swap check result · Asset Custody OS

The last liveness check on a provisional swap. The CSP sees "not verified" on any value but a yes.

| State | Meaning | End state? | Steps |
|---|---|---|---|
| PENDING | Defined; never stored (Support Resolution OS shows it after a retry) | No | none |
| CONFIRMED | The connection pinged | Yes | 6 |
| NOT_CONFIRMED | A high-confidence no | No | 6 |
| NO_DATA | Any other answer or an error | No | 6 |

| From → To | Trigger | System | Condition | Also moves | Step |
|---|---|---|---|---|---|
| (new) → CONFIRMED | First liveness check | Asset Custody OS | Yes | Netbox swap: PROVISIONAL → COMMITTED | 6 |
| (new) → NOT_CONFIRMED | First liveness check | Asset Custody OS | High-confidence no | Retry count up; next check at the recheck interval | 6 |
| (new) → NO_DATA | First liveness check | Asset Custody OS | Anything else | As above | 6 |
| NOT_CONFIRMED, NO_DATA → CONFIRMED | Timer check or CSP app: retry | Asset Custody OS | Yes; a CSP retry needs fewer than three retries | Netbox swap: PROVISIONAL → COMMITTED | 6 |
| NOT_CONFIRMED → NO_DATA | As above | Asset Custody OS | — | Retry count up | 6 |
| NO_DATA → NOT_CONFIRMED | As above | Asset Custody OS | — | Retry count up | 6 |

**Stays in step by:** written with the swap record. Checks after a commit or failure do nothing.

## Netbox

### Netbox custody · Asset Custody OS

The same lifecycle as in the Netbox recovery folder, its home. This workflow moves it only through a committed
app swap, and reacts to a deactivation start, which fails a swap first. Wiom Hub's swap changes the Netbox at the
home without moving this lifecycle, so after it custody names the wrong Netbox. When custody holds the new Netbox
IDLE and ever deployed, or CUSTODIED while the custodied carry-fee switch is on (off by `code default`), the carry-fee
run and its cap recall (netbox-recovery) treat the Netbox at the home as the CSP's stock ([step 6](steps/06-netbox-swap.md#3-rules-timers-and-money);
ISS-SERVICE-65 (Critical)).

| State | Meaning | End state? | Steps |
|---|---|---|---|
| PENDING_CSP_RECEIPT | Dispatched, not yet received by the CSP | No | reached in other workflows |
| CUSTODIED | Received by the CSP, never installed | No | 6 |
| DEPLOYED | Installed on a connection | No | 6 |
| IDLE | In the CSP's stock, not installed | No | 6 |
| CUSTOMER_RECOVERY_PENDING | Still at a home after a deactivation started | No | 6 |
| RETRIEVAL_PENDING | Going back to the warehouse (hand-back) | No | 6 |
| RECOVERY_HOLD | A lost Netbox found late | No | reached in other workflows |
| RETURNED | Back in the warehouse; ends the custody episode | Yes | reached in other workflows |
| DAMAGED | Classed damaged on return; only a warehouse return moves it on (netbox-recovery) | No | reached in other workflows |
| LOST | Declared lost | No | reached in other workflows |
| WRITTEN_OFF | Written off | No | reached in other workflows |
| WIOM_INVENTORY | Parked with Wiom between custody episodes | No | reached in other workflows |
| REASSIGNED | Passing between CSPs on a reallocation | No | reached in other workflows |

```mermaid
stateDiagram-v2
  DEPLOYED --> RETRIEVAL_PENDING : swap committed, old Netbox
  CUSTODIED --> DEPLOYED : swap committed, new Netbox
  IDLE --> DEPLOYED : swap committed, new Netbox
  DEPLOYED --> CUSTOMER_RECOVERY_PENDING : deactivation started
```

| From → To | Trigger | System | Condition | Also moves | Step |
|---|---|---|---|---|---|
| DEPLOYED → RETRIEVAL_PENDING | Netbox swap: PROVISIONAL → COMMITTED | Asset Custody OS | The old Netbox | Clears its connection and customer; starts the hand-back clock, whose loss and write-off sweeps then apply (netbox-recovery, step 8). Sets no retrieval reason, initiator or prior status, writes no audit row and emits no custody-changed event, so nothing in custody or the Netbox's history ties the hand-back to the swap or the visit (ISS-SERVICE-24 (Medium)) | 6 |
| CUSTODIED, IDLE → DEPLOYED | Netbox swap: PROVISIONAL → COMMITTED | Asset Custody OS | The new Netbox | Binds it to the connection and customer; clears the carry-fee flags but not the carry-fee state; no audit row or custody-changed event, as for the old Netbox | 6 |
| DEPLOYED → CUSTOMER_RECOVERY_PENDING | Connection Lifecycle OS's deactivation started | Asset Custody OS | The Netbox on that connection | Fails any live swap first: Netbox swap: REQUESTED, PROVISIONAL → FAILED; then the pickup (netbox-recovery) | 6 |

## Connection

### Connection · Connection Lifecycle OS

The same lifecycle as in the Netbox recovery folder. Intake reads the customer's latest connection in any state;
this workflow reacts to two moves and makes none. The rescue moves (PENDING_DEACTIVATION back to ACTIVE or PAUSED)
are in the Netbox recovery folder.

| State | Meaning | End state? | Steps |
|---|---|---|---|
| REQUESTED | Booked; not yet accepted by a CSP | No | reached in other workflows |
| PENDING_INSTALL | A CSP accepted; not yet installed | No | reached in other workflows |
| ACTIVE | Serving the customer | No | 2 |
| PAUSED | Held, for example with no ISP renewal window open | No | 2 |
| PENDING_DEACTIVATION | A deactivation has started | No | 2, 6 |
| DEACTIVATED | Ended | Yes | 4 |

```mermaid
stateDiagram-v2
  ACTIVE --> PENDING_DEACTIVATION : deactivation started
  PAUSED --> PENDING_DEACTIVATION : deactivation started
  PENDING_DEACTIVATION --> DEACTIVATED : return, reconfirm or other ending
  ACTIVE --> DEACTIVATED : return or reconfirm
  PAUSED --> DEACTIVATED : return or reconfirm
  REQUESTED --> DEACTIVATED : expiry, cancel or return
  PENDING_INSTALL --> DEACTIVATED : return or reconfirm
```

| From → To | Trigger | System | Condition | Also moves | Step |
|---|---|---|---|---|---|
| ACTIVE, PAUSED → PENDING_DEACTIVATION | A deactivation start (netbox-recovery, step 1) | Connection Lifecycle OS | — | Netbox custody: DEPLOYED → CUSTOMER_RECOVERY_PENDING, failing any live swap (Netbox swap: REQUESTED, PROVISIONAL → FAILED); service tasks do not move | 6 |
| PENDING_DEACTIVATION, ACTIVE, PAUSED, PENDING_INSTALL, REQUESTED → DEACTIVATED | A warehouse return; a custody reconfirm that names the connection (most name none: the link is cleared when recovery starts); an expired request or a cancel (from REQUESTED); a deactivation-complete event, which nothing in the snapshot sends (other workflows) | Connection Lifecycle OS | From ACTIVE, PAUSED or PENDING_INSTALL the move passes through PENDING_DEACTIVATION in one request | Every open service task on the connection: Service task: ASSIGNED, ESCALATED → UNRESOLVABLE (through the unresolvable signal); Assignment: OPEN → CLOSED_BY_ESCALATION. The paths that skip PENDING_DEACTIVATION fail no swap | 4 |

## Measures and clocks

**Deadline** (Support Resolution OS, copied to the restore task): intake (classification) plus the subtype's window.
No internet, recharge done but no internet, slow speed, frequent disconnection, optical power out of range,
television camera, adapter and recharge expired each take a configured window and clock basis (working or calendar
hours) with no code default. Installation defects take 24 calendar hours and any other
subtype 4 working hours (code defaults). Working hours are 11:00 to 21:00
India time, every day (code default). A reopen keeps its own deadline, but its resolution minutes count from the
first task's intake. Quality OS reads neither: it scores each task only on its own turnaround flag, computed against
its own deadline, and ignores the reopen flag, the lineage, the reopen count and those minutes, so a recurrence scores as a new fault.

**Within turnaround time** (Support Resolution OS): resolved at or before the deadline. Quality OS takes it as given.

**Resolution score row** (Quality OS): one row per service task, the only thing the two time metrics below read.
Two events create it: the quality signal, when Support Resolution OS resolves the task or turns it unresolvable,
and the TAT breach signal, written to create the row because it is the only event that arrives while a task is
still open. Support Resolution OS arms the breach timer only for seven class and subtype pairs with a CSP executor, on the
callback scheduler (off by `code default`). So under the code default, and for any subtype outside the seven pairs, a task
has no row while it stays open and counts in neither metric (ISS-SERVICE-62 (High)). The still-open-at-cycle-end
correction sets a flag on an existing row that no live metric reads, so it changes no score. The unresolvable signal
(connection deactivated, or an unresolved close) writes the row with no resolution time. Quality OS marks a row excluded
from scoring when its subtype is on its exclusion list: television camera, adapter and recharge expired (`code
default`), the same three subtypes the unresolved close and the direct close are limited to. So an unresolved close
never counts, and only a deactivation's row can. Quality OS keys the row by service task: any later signal for the task
rewrites it in place (a late swap commit, ISS-SERVICE-04 (Critical); Support Resolution OS's recompute of a missing
turnaround flag would too, but no code in the snapshot sends the event that asks for it). The reclassification event
edits it too: Quality OS clears its turnaround flag and an unread still-open flag, and nothing else (ISS-SERVICE-33 (Medium)).

**Resolution timeliness** (Quality OS): the share of a CSP's service-issue and installation-defect tasks within
turnaround time. It counts over resolved rows plus rows with no resolution time that a breach signal stamped in the
window: an open task counts only once a breach signal has made its row, and an unresolvable row only if one stamped it
first, as a miss. Passes at 80% with at least 10 due (code defaults). **Long-open** (Quality OS): rows opened at least
48 hours ago whose resolution time is empty or more than 48 hours after opening, on Quality OS's own wall clock from
classification rather than Support Resolution OS's deadline. It reads only the resolution time, never the outcome,
so a scored row a deactivation ended counts as a breach exactly like a task still open (ISS-SERVICE-66 (Critical));
a later resolution never removes a breach. Passes at 2 or fewer, judged only with at least 10 tasks in the window
(code defaults). **Customer rating**
(Quality OS): the average of up to 500 customer ratings from the last 12 months against a pass mark of 4.3 (`code
default`), counted from 25 ratings (code defaults); a customer's rating of a legacy record reaches it against the
customer's current CSP and latest connection, as often as anyone sends it (ISS-SERVICE-61 (Critical)).
Platform-executor tasks (never written) and excluded rows (above) count in neither of the first two.

**Quality verdict** (Quality OS): these are three of the four metrics in it. A metric short of data counts as
passing; four passing make the CSP compliant, three at risk, fewer non-compliant (code defaults), with in recovery
for a CSP coming back from either. Any verdict other than compliant or in recovery sets the evaluation cycle's tier
band to none, and Compensation OS pays no bonus on a tier band of none; it also pays only on its own configured set
of verdicts. So, once the verdict reaches Compensation OS (Bonus hand-off, below), one failing metric costs the
CSP the cycle's bonus. **When the verdict reads the rows:** Quality OS
takes a snapshot of every metric each day, from a run called from outside it. Each metric counts the rows inside its
own lookback, measured back from the moment of that snapshot: resolution timeliness and long-open each have a
configured lookback in days (no `code default`), not the cycle's dates. On the days configured for verdicts (no
`code default`) Quality OS takes the verdict from that day's snapshot and reports it for the cycle that ended the day
before (from the previous verdict day). A row written or rewritten before a verdict day's snapshot counts in that
cycle's verdict. **A verdict, once taken, is never re-taken:** Quality OS runs once per date (a second call that day
does nothing) and takes one verdict per CSP per date (Quality OS skips a repeat), and no route recomputes a past one. A row
changed after a verdict day can still count in a later verdict while it stays inside the lookback, so one row can
count in more than one cycle. Nothing locks a row, and no route rewrites a row on request.

**Bonus hand-off** (Compensation OS): Quality OS sends the cycle's verdict and tier band to Compensation OS only
while its cycle-closed emission switch is on (a remote flag, off by `code default`); while it is off, Quality OS
still stores the cycle but Compensation OS hears nothing and computes no CSP's Bonus from that cycle. When the
verdict arrives, Compensation OS keeps one Bonus per CSP per earning period: once a Bonus credit exists for the
period it ignores any later verdict for it, and it records a lost Bonus as a final zero entitlement. Nothing in the
code read reopens a cycle's Bonus. The CSP app's quality screen shows the latest daily snapshot, not the verdict a
verdict day took ([CSP owner](01-actions.md#csp-owner)).

**Customer-facing turnaround time** (legacy tickets service): 4 hours for service-type records, 24 for others-type (code), shown to the
customer and checked once for the TAT breach message. A reopen neither restarts it nor schedules a new check. It is
not the service task's deadline.

| Clock | Owner | Runs from | Moves | Value |
|---|---|---|---|---|
| First-response timer (tier 0) | Support Resolution OS | Classification | Service task: ASSIGNED → ESCALATED | First-response window, code default 4 hours; needs the task scheduler (on by code default) |
| Deadline timer (tier 1) | Support Resolution OS | Fires at the deadline | Service task: ASSIGNED, ESCALATED → ESCALATED | As the deadline; same scheduler |
| Hand-off timer | Support Resolution OS | Each escalation | Service task: ESCALATED → ASSIGNED | Hand-off window, code default 2 hours; limit code default 3 |
| Telemetry and customer-verification timers | Support Resolution OS | Service task: ASSIGNED, ESCALATED → PENDING_VERIFICATION | Service task: PENDING_VERIFICATION → RESOLVED on silence | Code defaults 24 and 48 hours; task scheduler; no caller reaches them |
| TAT breach timer | Support Resolution OS | Classification, seven class and subtype pairs, CSP executor | No state; a breach signal to Quality OS, which creates the open task's resolution score row | The deadline; needs the callback scheduler (off by code default) |
| De-duplication window | Support Resolution OS | Earlier intake | Skips field intake only | Code default 24 hours |
| Reopen window | Support Resolution OS | Earlier resolution | Links a reopen | 48 hours (code default) |
| Urgent and overdue timers | TAS | Creation; re-armed on Restore task: AWAITING_VERIFICATION → IN_PROGRESS | Restore urgency | Urgent buffer 1 hour and Overdue Time Buffer 0 (`code default`: the base config gives neither a fallback, so each takes TAS's own value). TAS reads both as durations with no unit, so a bare number an environment sets is milliseconds, not hours. TAS's restore scheduler (on by `code default`) |
| Nudges | TAS | Creation; first working state | Reason line only | 30 and 15 minutes (code defaults) |
| Deadline warning push | CSP notification service | Deadline less 30 minutes | No state | Code |
| Liveness check and override | Asset Custody OS | Provisional swap | Netbox swap | First check delay, recheck interval, retry count and exhaust cap are configured, with no code default in Asset Custody OS; Support Resolution OS tells the apps 10 minutes, three retries and 20 minutes (its code defaults). Needs Asset Custody OS's callback scheduler (off by code default) |
| Chat session life | booking service | Last update | Deletes the session | 60 minutes (code default) |
| Recently-resolved window | booking service and legacy tickets service | The record's last update (booking service gate); the resolution (legacy reopen) | Chat session: C → C_ASK_SAME; Legacy service record: RESOLVED, CLOSED → OPEN | 48 hours (code default) for the gate; the legacy fetch uses 2 days and the reopen 48 hours |
| Ping recency | booking service | Last ping | Chat session: D → E | 10 minutes (code default) |
