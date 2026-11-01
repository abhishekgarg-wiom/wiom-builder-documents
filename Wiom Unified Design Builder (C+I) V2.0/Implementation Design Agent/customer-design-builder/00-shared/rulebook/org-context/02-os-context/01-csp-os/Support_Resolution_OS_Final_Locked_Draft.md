# Support & Resolution OS — v1.6.1 (Locked) + Amendments Merged
### Draft for human review and locking — prepared by Agent 12.12 (rerun 2026-09-10)

> **What this document is:** the current locked Support Resolution OS doc (v1.6.1, LOCKED
> April 14, 2026), merged with every amendment found in `working_amendments/` that Agent
> 2.12 confirmed belongs to this OS, presented in the doc's own original 13-section house
> format + Open Items — not a review report. Every place where the locked text and an
> amendment don't cleanly combine, or where this agent cannot determine the right call from
> source content alone, is marked inline with **[FOR HUMAN REVIEW — see #N]** and listed at
> the end. Nothing ambiguous has been silently resolved, and no OSTF-rubric scoring or
> verdict language is used anywhere in this document — this is a mechanical merge only.
>
> **Rerun note:** this replaces the prior version of this draft, which carried a disclosed
> verbatim-prose gap across seven of thirteen sections because Agent 1.12's earlier pass had
> only recorded state names, invariant counts, and open-item labels for this OS — not the
> underlying section prose. Agent 1.12 has since re-read the locked file in full (973 lines,
> re-fetched 2026-09-10) and this draft now reproduces the real section content throughout.
> That resolves the old item #2 (verbatim-prose gap) and item #7 (inferred pending-marker
> convention placeholder) from the prior draft's review list. One new item surfaced on this
> pass: an internal version-reference inconsistency inside the locked doc itself (see #6
> below).
>
> **Sources:** Agent 1.12 (locked-doc read, re-read 2026-09-10, full depth pass) and Agent
> 2.12 (amendment mapping, 2026-09-07, content-verified). This agent does not re-read source
> repos itself and does not use Agent 4.12's review at all, per the Part A design (Agent
> 12.N depends only on Agent 1.N + Agent 2.N).

---

## Document header (as in the locked file)

**Version / Lock Date:** v1.6.1, LOCKED April 14, 2026 (Draft Date March 15, 2026). Wave 3.

**Locked doc's own title:** "Support & Resolution OS" — the canonical name used everywhere
else in this project is "Support Resolution OS" (no ampersand). **[FOR HUMAN REVIEW — see
#1]**

**Depends on (as stated in the doc's own header):** Connection Lifecycle OS **v1.5**,
Quality OS v1.12, Demand & Allocation OS v1.7, Enforcement OS v1.9, CAEO v1.2. **The doc's
own §6 body cites Connection Lifecycle OS as v1.7 throughout** — the header and body
versions disagree within the locked source itself. **[FOR HUMAN REVIEW — see #6]**

**Depended on by:** Quality OS v1.12 (Service Resolution domain, via
`COMPLAINT_RESOLUTION_SIGNAL`).

**Service name:** the Support & Resolution Service is abbreviated **SRS** (distinct from
CLS, Connection Lifecycle Service) — sole authoritative emitter of every event in §7.2.

---

## §1 Objective

**Problem it solves:** service issues enter via multiple ungoverned channels (app, call
center, telemetry, field, social) with no single deterministic system for intake,
classification, routing, closure. Named structural failures: (1) incomplete service truth —
complaints via unmonitored channels never enter the system, so Quality OS measures an
incomplete picture; (2) inconsistent classification — human triage discretion produces
different outcomes for identical complaints, distorting the measurement baseline; (3)
corrupted downstream signals — Quality OS's Service Resolution domain depends on resolution
signals; a false SLA baseline propagates into Compensation OS bonus calc and D&A OS routing
exposure.

**Outputs produced:** (1) Complaint Record — canonical governed record of every service
issue; (2) Classification Output — primary class + secondary subtype per complaint; (3) Task
or Informational Resolution — deterministic execution output; (4) Resolution Tracking State
— lifecycle state from intake to closure; (5) `COMPLAINT_RESOLUTION_SIGNAL` — terminal
output to Quality OS for every complaint that produces service-resolution truth.

**Governing principle:** "Engineering may configure within an OS-allowed response family.
Engineering may not change the response family itself without OS amendment." Service truth
completeness is non-negotiable — every degradation/outage, customer-reported or
system-detected, must enter the governed pipeline.

**One-line lock:** *"Support & Resolution OS exists to convert service problems into
governed resolution outcomes and reliable service-truth signals."*

**Explicitly NOT governed:** customer requests (plan change/name update/shifting/upgrade —
Request Handling flow spec), informational queries (same spec), CSP behaviour complaints
(Enforcement OS territory, v1 exclusion), SLA state calculation (Quality OS, from
`COMPLAINT_RESOLUTION_SIGNAL` + telemetry), connection state lifecycle (CL OS), CSP
compensation (Compensation OS), definition of quality failure (Quality OS).

*No pending amendment touches §1.*

---

## §2 Scope & Boundary

**2.1 In scope — sole structural authority for:** multi-channel intake; three-layer
classification engine (raw input → primary class → secondary subtype); complaint-to-task
translation; task routing (CSP vs platform); resolution lifecycle (timers, escalation,
customer comms states); resolution signal emission.

**2.2 Complaint types in scope (v1):**
- `SERVICE_ISSUE` — customer-reported connectivity loss/degraded performance/intermittent
  connectivity. Emits Quality OS signal.
- `INSTALLATION_DEFECT` — customer-reported installation quality/incompleteness. Emits
  signal.
- `SYSTEM_ANOMALY` — system-detected network anomaly/outage via telemetry, no customer
  report required. Emits signal.

**2.3 Out of scope (v1):** customer requests (plan change/shifting/name update) → Request
Handling flow spec, no service-resolution truth produced; informational queries
(billing/plan questions) → Request Handling flow spec, no task/no SLA signal; CSP behaviour
complaints → Enforcement OS v1.9 (integrity signal).

**2.4 Intake channels (v1):** Customer app (direct API event), Call center (ops-logged via
admin interface), System telemetry (automated event), Social escalation (ops-logged), Field
escalation (ops-logged). Channel is preserved in the complaint payload for truth.
**Invariant:** every intake channel terminates in the classification pipeline — no channel
bypasses classification; ops-logged entries follow identical classification rules as
automated entries ("Ops may log — ops does not classify").

**2.5 Explicit non-authority:** does not define connection state (CL OS authority — a
RESTORE task this OS creates causes CL OS to receive `RESTORATION_COMPLETE`, which CL OS
processes, not this OS); does not route CSP allocation (D&A OS authority — this OS routes a
task to a *named* CSP, it does not decide future allocation); does not calculate SLA scores
(Quality OS decides what `COMPLAINT_RESOLUTION_SIGNAL` means for SLA); does not determine
compensation; does not trigger enforcement (Enforcement OS does not read from SR OS
directly — Quality OS mediates; resolution signals reach Enforcement only via Quality OS
pattern detection — **B-SR-6**); does not govern request handling (separate flow spec).

**2.6 Executor model:** two executor types — **CSP** (physical intervention at
connection/device level: no internet, slow internet, intermittent drops, installation
defect) and **Platform** (system-side intervention in Wiom infra: software bug, billing
platform anomaly, network configuration error). Executor determination is deterministic,
produced by the Complaint-to-Task Translation Engine from primary class + secondary subtype
— no human discretion. **Invariant:** SERVICE_ISSUE/NO_INTERNET always routes to CSP unless
the system detects a platform-wide outage (SYSTEM_ANOMALY overrides individual SERVICE_ISSUE
routing). Routing exceptions are OS-defined, not ops-defined.

**If the pending v1.7 Eligibility Gate Correction amendment locks:** connection status is
reclassified here from an eligibility gate to a classification-context input (the same
structural role CAEO signals already play in §7.4); the eligibility-gating role itself moves
to a new Tier-2 `EXITED_FINAL` event sourced from Customer Exit OS v1.1, carrying an
`open_obligations` guard (new secondary subtype `OBLIGATION_POST_EXIT`) that keeps a
complaint open past `EXITED_FINAL` if it has a pending refund or custody dispute. This would
also add Customer Exit OS v1.1 as a new upstream dependency not currently listed in the
document header. **[PENDING — v1.7 Eligibility Gate Correction; architect sign-off received,
4 other lock conditions open] [FOR HUMAN REVIEW — see #4, #5]**

*No amendment touches §2.2–2.4. v1.7 explicitly confirms it does not touch 2.5 or the
executor-model mechanics of 2.6 beyond the eligibility-gate role of connection status.*

---

## §3 Primitives Implemented

**Constitutional:**
- **P1 — System-Led Demand:** classification, task creation, routing are all system-defined;
  no human decides complaint type or handler.
- **P2 — Customer Ownership Centralized:** the customer complaint lifecycle is system-owned
  end to end; no complaint falls through an ungoverned channel.
- **P4 — Risk Centralization:** the system absorbs routing/escalation complexity; CSPs
  receive deterministic tasks, they do not negotiate what kind of issue it is or whose
  responsibility.
- **P6 — Pattern-Based Enforcement:** this OS emits resolution signals Quality OS uses for
  pattern detection; individual complaints are signals, patterns drive enforcement — this OS
  never triggers enforcement itself.
- **P8 — Role-Appropriate Visibility:** CSP sees task type/timer/escalation state only — not
  source channel, customer contact details, or internal taxonomy. Customer sees status, not
  internal routing decisions.
- **P9 — Feedback Without Bargaining:** `COMPLAINT_RESOLUTION_SIGNAL` is a system fact, not a
  negotiation — CSP cannot dispute whether a complaint was resolved.

**Economic:**
- **E3 — No Invisible Starvation:** every complaint emits state-change events; no complaint
  silently closes — Quality OS always receives resolved/escalated/timed-out.

*No amendment touches §3.*

---

## §4 States & Transitions

### 4.1 The 10 states (canonical, one at a time)

| State | Structural meaning | Terminal? |
|---|---|---|
| **INTAKE** | Complaint received from channel, not yet classified. Complaint resolution clock starts here. | No |
| **CLASSIFIED** | Primary class + secondary subtype assigned; awaiting translation to execution path. | No |
| **ASSIGNED** | Execution path determined, task created, executor assigned and acknowledged, work underway. First-response SLA applies (P_SR_RESPONSE_WINDOW) — a liveness proof distinct from resolution SLA (P91/P92). | No |
| **ESCALATED** | Escalation intervention triggered — timer threshold crossed or explicit escalation condition. | No |
| **PENDING_VERIFICATION** | Executor confirmed resolution; awaiting telemetry confirmation or customer verification. | No |
| **RESOLVED** | Resolution confirmed — by telemetry, customer confirmation, or timeout auto-resolution. | No |
| **CLOSED** | `COMPLAINT_RESOLUTION_SIGNAL` emitted to Quality OS. | **Yes** |
| **UNRESOLVABLE** | Cannot be resolved; signal emitted with resolution_outcome=UNRESOLVABLE + unresolvable_reason. | **Yes** |
| **REDIRECTED** | Classified as REQUEST — handed to Request Handling flow; no signal emitted; record retained in analytics. | **Yes** |
| **RECLASSIFIED_TO_PLATFORM** | Intermediate transfer state (new in v1.3/B-SR-1). CSP diagnosed router fault (Wiom-owned hardware), system confirmed via device diagnostics/replacement confirmation/system-verifiable signal. Immediately creates platform ownership, closes CSP ownership. Not a holding state — transitions straight to ASSIGNED with executor_type=PLATFORM. | No |

**Dual clock model** (INV-SR-16): every complaint carries two independent clocks. (1)
**Complaint resolution clock** — starts at INTAKE, runs continuously to CLOSED/UNRESOLVABLE,
never resets (not on escalation, not on tier change) — this is the measurement clock Quality
OS reads. (2) **Escalation intervention timer** — starts fresh per escalation tier,
operational control only, governed by P93. Rationale: a single resettable clock would let
CSP supervisors game SLA by triggering escalation to reset the clock before the window
closes.

**If the pending v1.7 Eligibility Gate Correction amendment locks**, two structural changes
land here: the proactive intake gate requiring `connection.status == ACTIVE` before a
complaint may enter INTAKE is **removed**; and the reactive `CL_CONNECTION_DEACTIVATED →
UNRESOLVABLE` transition (see §4.3 table, rows for INTAKE/CLASSIFIED/PENDING_VERIFICATION)
is **removed from every open state** (INTAKE, CLASSIFIED, ASSIGNED, ESCALATED,
PENDING_VERIFICATION) — not a narrow fix to one row, a full removal of a transition class
keyed to a Tier-3 (connection-status) signal. Both are replaced by a single new gate keyed
to the new `EXITED_FINAL` event (Customer Exit OS v1.1; see §7), carrying the
`open_obligations` guard described in §2. **[PENDING — v1.7; architect sign-off received, 4
other lock conditions open — see #5]**

### 4.2 Transition map (narrative)

```
INTAKE [clock starts]
  -> CLASSIFIED (classification engine, deterministic)
CLASSIFIED -> REDIRECTED (primary_class = REQUEST; retained for analytics)
CLASSIFIED -> ASSIGNED (translation engine, deterministic; allowed response family exists)
ASSIGNED -> ESCALATED when:
   clock >= P91/P92, OR P_SR_RESPONSE_WINDOW elapsed without action
   Tier 0: first response missed -> FIRST_RESPONSE_MISSED emitted
   Tier 1: CSP supervisor notified, escalation timer (P93) starts
   Tier 2: platform takes ownership, escalation timer resets
   Auto-handoff: if P_SR_RESPONSE_WINDOW + P_SR_ESCALATION_WINDOW elapse with no action
      -> ASSIGNED under new executor (B-SR-3)
ASSIGNED/ESCALATED -> PENDING_VERIFICATION (executor confirms resolution)
   Step 1: telemetry check (P98) -> confirmed -> RESOLVED (SYSTEM_VERIFIED), no customer prompt
           inconclusive -> Step 2
   Step 2: customer verification prompt (P97) -> confirms -> RESOLVED (CUSTOMER_CONFIRMED)
                                                 denies -> ESCALATED (clock continues)
                                                 no response -> RESOLVED (TIMEOUT_AUTO_RESOLVED)
RESOLVED -> CLOSED (COMPLAINT_RESOLUTION_SIGNAL emitted)
ASSIGNED/ESCALATED -> RECLASSIFIED_TO_PLATFORM (router fault confirmed, within P_SR_RECLASS_WINDOW)
RECLASSIFIED_TO_PLATFORM -> ASSIGNED (executor_type=PLATFORM) [B-SR-1]
INTAKE / CLASSIFIED / ASSIGNED / PENDING_VERIFICATION -> UNRESOLVABLE on CONNECTION_INACTIVE
   or explicit unresolvable condition, or (from ESCALATED) P95 escalation count exhausted
```

**Verification model is sequential, not parallel** — telemetry check always runs first
(P98); customer prompt (P97) only fires if telemetry is inconclusive. This eliminates race
conditions between verification paths (only one path is ever active).

### 4.3 Full transition table — trigger / guard / output

| Transition | Trigger | Guard | Output |
|---|---|---|---|
| INTAKE -> CLASSIFIED | Classification engine runs | primary_class in {SERVICE_ISSUE, INSTALLATION_DEFECT, SYSTEM_ANOMALY, REQUEST}. REQUEST is an intake routing label, not a complaint class — no task, no signal. | complaint record updated with primary_class, secondary_subtype, classification_timestamp |
| CLASSIFIED -> REDIRECTED | primary_class = REQUEST | complaint in CLASSIFIED | record closed outcome=REDIRECTED, handed to RH-SPEC-01, retained in analytics, no signal |
| CLASSIFIED -> ASSIGNED | Translation engine runs | primary_class in {SERVICE_ISSUE, INSTALLATION_DEFECT, SYSTEM_ANOMALY}; allowed response family exists | task created (executor_type, task_type, zone_id, complaint_id); executor acknowledges; clock already running from INTAKE |
| ASSIGNED -> ESCALATED (Tier 0) | P_SR_RESPONSE_WINDOW elapsed, no logged CSP action | current_state=ASSIGNED, no first response in window | FIRST_RESPONSE_MISSED emitted; escalation_count += 1; state -> ESCALATED |
| ASSIGNED -> ESCALATED (Tier 1) | clock >= P91 or P92 | current_state=ASSIGNED; elapsed >= P91 (SERVICE_ISSUE/SYSTEM_ANOMALY) or P92 (INSTALLATION_DEFECT) | CSP supervisor notified; escalation timer starts at P93; resolution clock continues uninterrupted |
| ESCALATED -> ESCALATED (Tier 2) | escalation timer >= P93 after Tier 1 | escalation_tier=1; timer elapsed >= P93 | Platform takes ownership; CSP task closed (CLOSED_BY_ESCALATION); new platform task created; escalation_tier=2; timer resets |
| Auto-handoff | P_SR_RESPONSE_WINDOW + P_SR_ESCALATION_WINDOW elapsed, no action after escalation | no response from escalated CSP | If alternate CSP exists: TASK_AUTO_REASSIGNED, fresh SLA, back to ASSIGNED under new CSP (B-SR-3). Else: PLATFORM_TAKEOVER_INITIATED, back to ASSIGNED with executor_type=PLATFORM. Original CSP keeps the miss. |
| ESCALATED/ASSIGNED -> PENDING_VERIFICATION | Executor confirms resolution | confirmation received via any path | verification_started_at recorded; sequential verification begins |
| PENDING_VERIFICATION -> RESOLVED | Telemetry confirms active flow | within P98 | resolution_outcome=RESOLVED, verification_method=SYSTEM_VERIFIED, resolved_at, verification_latency recorded |
| PENDING_VERIFICATION -> RESOLVED | Customer confirms | within P97 | verification_method=CUSTOMER_CONFIRMED |
| PENDING_VERIFICATION -> RESOLVED | P97 timeout, no response | telemetry inconclusive, no customer reply | verification_method=TIMEOUT_AUTO_RESOLVED, customer_verification_outcome=CUSTOMER_UNVERIFIED |
| PENDING_VERIFICATION -> ESCALATED | Customer denies | denial within P97 | re-enters ESCALATED, escalation_tier incremented, clock continues, escalation timer restarts |
| RESOLVED -> CLOSED | Signal delivered | confirmed delivery to Quality OS | closed_timestamp recorded |
| ASSIGNED/ESCALATED -> RECLASSIFIED_TO_PLATFORM | CSP diagnoses router fault (Wiom-owned hardware); system confirms via diagnostics/replacement/verifiable signal | within P_SR_RECLASS_WINDOW of original ASSIGNED; CSP self-declaration alone insufficient | COMPLAINT_RECLASSIFIED_TO_PLATFORM emitted; CSP task closes DIAGNOSED_NOT_CSP; platform task opens; Quality OS correction (same-window: remove from CSP set; window closed: credit next window, forward-effective per DA-08) |
| RECLASSIFIED_TO_PLATFORM -> ASSIGNED | Reclassification processing complete | platform task created | executor_type=PLATFORM; clock continues uninterrupted [B-SR-1] |
| ASSIGNED -> UNRESOLVABLE | Explicit unresolvable condition | condition met | signal emitted, resolution_outcome=UNRESOLVABLE + reason |
| ESCALATED -> UNRESOLVABLE | Escalation count exhausted | escalation_count >= P95 | reason=MAX_ESCALATION_REACHED |
| PENDING_VERIFICATION -> UNRESOLVABLE | Connection deactivated during verification | CL_CONNECTION_DEACTIVATED received | reason=CONNECTION_INACTIVE — **[PENDING — v1.7 removes this row entirely; see above]** |
| CLASSIFIED -> UNRESOLVABLE | Connection deactivated while CLASSIFIED | CL_CONNECTION_DEACTIVATED received in CLASSIFIED | reason=CONNECTION_INACTIVE [B-SR-2] — **[PENDING — v1.7 removes this row entirely]** |
| INTAKE -> UNRESOLVABLE | Connection deactivated pre-classification | CL_CONNECTION_DEACTIVATED received in INTAKE | reason=CONNECTION_INACTIVE — **[PENDING — v1.7 removes this row entirely]** |

**Reopening rule:** within **P_SR_REOPEN_WINDOW** (48h) from resolution timestamp, a repeat
report on the same connection_id + same primary_class attaches to the original complaint
lineage (same complaint_id or lineage_id link) — no fresh SLA baseline, resolution clock
resumes from original intake, counts as failed/unstable resolution not a new complaint,
is_reopen=true, reopen_count incremented. **Similarity criteria (deterministic):** same
connection_id AND same primary_class AND (same secondary_subtype OR same CAEO access
context at time of complaint) — if primary_class differs it's always a new complaint
regardless of window. Outside the window: new complaint, new SLA clock, independent.
*Confirmed untouched by both pending amendments.*

**Resolution-vs-escalation precedence:** when TASK_RESOLUTION_SUBMITTED and
ESCALATION_TIMER_FIRED occur within **P_SR_TIE_WINDOW** (<=1 second) of each other for the
same complaint, resolution is processed first and wins; escalation is suppressed if state is
already {RESOLVED_PENDING_VERIFICATION, RESOLVED}; if escalation processed first due to
delivery-order skew, resolution overrides and provisional escalation side-effects are
reverted. Consistent with CL OS §7.5 precedence model. *Confirmed untouched by both pending
amendments.*

### 4.4 Resolution types — DEVICE_REPLACED (Device Swap amendment, v1.6 — already merged)

Applies when a CSP diagnoses a device fault during a RESTORE task and resolves by replacing
the device. Eligible task types: RESTORE (primary), may extend to DIAGNOSTIC_CHECK in
future. Prerequisite: complaint in ASSIGNED or ESCALATED, task active.

Resolution flow (11 steps): complaint exists (INTAKE->CLASSIFIED->ASSIGNED/ESCALATED) ->
RESTORE task created (executor=CSP) -> CSP diagnoses fault=DEVICE -> CSP selects
DEVICE_REPLACED -> CSP selects replacement device from own inventory (via app) -> SR OS
validates preconditions (guards G6-G11, see §7.9) -> SR OS emits `DEVICE_SWAP` to Custody OS
-> Custody OS executes atomic swap, emits `DEVICE_SWAP_COMPLETED` -> SR OS receives it,
marks resolution action complete -> verification proceeds per §7.7
(SYSTEM_VERIFIED/CUSTOMER_CONFIRMED/TIMEOUT) -> complaint -> RESOLVED.

This content, together with §5's `P_SWAP_COMPLETION_TIMEOUT`, §7.2's `DEVICE_SWAP` event,
§7.9's guards, §8's INV-SR-NEW-1/2, and §12.5's failure modes, is already fully live in the
v1.6.1 locked text (confirmed by Agent 2.12 against the source, byte-for-byte match) — no
further action needed on any of it.

---

## §5 Parameters & Thresholds (SPR-registered)

All parameters must be registered in SPR before backend build begins — no hardcoding.
**Threshold comparator policy (BDN-GLOBAL-01):** all SR OS thresholds default inclusive at
the compliance boundary — resolution at exactly P91/P92 is within SLA (`<=`).
P_SR_TIE_WINDOW is evaluated as timestamp difference `<=` P_SR_TIE_WINDOW.

| Parameter | Name | Description | Tier | Default |
|---|---|---|---|---|
| **P89** | classification_timeout | Max time for classification engine to classify after intake | Operational | 5 minutes |
| **P90** | task_creation_timeout | Max time between CLASSIFIED and ASSIGNED | Operational | 10 minutes |
| **P91** | resolution_sla_window_standard (`SR_TAT_SERVICE_ISSUE_OR_ANOMALY`) | Time to resolve SERVICE_ISSUE/SYSTEM_ANOMALY from ASSIGNED before Tier 1 | Calibration | 4 hours — **calendar vs. working hours not specified in the locked text.** **[FOR HUMAN REVIEW — see #3]** |
| **P92** | resolution_sla_window_installation (`SR_TAT_INSTALLATION_DEFECT`) | Time to resolve INSTALLATION_DEFECT from ASSIGNED before Tier 1 (longer — site visit scheduling) | Calibration | 24 hours (calendar, per the pending v1.6.2 amendment's compatibility table) |
| **P93** | escalation_intervention_window | Time per escalation tier before next tier triggers | Calibration | 2 hours |
| **P94** | intake_dedup_window | Window in which duplicate submissions (same customer + connection_id + primary_class + secondary_subtype) collapse into one record | Operational | 15 minutes |
| **P95** | max_escalation_count | Max escalation tiers before UNRESOLVABLE | Calibration | 2 |
| **P96** | customer_communication_delay | Min delay between system-triggered customer comms | Operational | 30 minutes |
| **P97** | customer_verification_timeout | Window for customer to confirm/deny resolution before auto-RESOLVED (CUSTOMER_UNVERIFIED) | Calibration | 2 hours |
| **P98** | telemetry_confirmation_window | Window for telemetry to confirm active data flow after executor resolution confirmation; if inconclusive, customer prompt is sent | Operational | 15 minutes |
| **P99** | max_contact_attempts | Max attempts to contact customer before UNRESOLVABLE/CUSTOMER_UNREACHABLE | Calibration | 3 |
| **P100** | max_routing_retry_attempts | Max routing retries before escalating a routing failure to ESCALATED | Operational | 3 |
| **P_SR_TIE_WINDOW** | tie_break_window | Max timestamp diff treated as simultaneous for resolution vs escalation | Operational | <= 1 second |
| **P_SR_RECLASS_WINDOW** | reclassification_window | Max time from ASSIGNED to reclassify SERVICE_ISSUE->SYSTEM_ANOMALY (router fault); after expiry attribution is final | Operational | 48 hours (B-SR-4) |
| **P_SR_REOPEN_WINDOW** | reopen_lineage_window | Time from resolution within which a repeat report is a reopen not a new complaint | Operational | 48 hours (B-SR-4) |
| **P_SR_RESPONSE_WINDOW** | first_response_sla | Time from ASSIGNED for CSP to take any logged action (accept/ack/start/contact) — liveness, not resolution | Operational | 1 hour (S1-3, v1.4 — corrected down from an earlier 48h default-pattern error that broke Tier 0/Tier 1 ordering) |
| **P_SR_ESCALATION_WINDOW** | escalation_handoff_window | Time after FIRST_RESPONSE_MISSED before auto-reassignment/platform takeover | Operational | 48 hours (B-SR-4) |
| **P_SR_MAX_HANDOFF_COUNT** | max_auto_reassignment_attempts | Max auto-reassignment attempts before platform takeover is mandatory | Operational | 2 |
| **P_SWAP_COMPLETION_TIMEOUT** | T_swap_completion_wait | Max time SRS waits for DEVICE_SWAP_COMPLETED from ACS after emitting DEVICE_SWAP; if exceeded -> ops flag | Operational | 120 seconds |
| **P_SR_EXIT_CONFIRMATION_WINDOW** | — | Interim fallback window covering the case where the Customer Exit OS cross-cluster bridge is not yet ready when v1.7 locks | Operational | 25 days — **[PENDING — v1.7, not yet in the locked table]** |

Notes preserved from the doc: OS-local keys (e.g. `classification_timeout`) are shorthand —
code must use SPR canonical P-numbers (P89-P100, P153-P157, P173). P94 dedup applies only to
identical primary_class + secondary_subtype + connection_id — different subtype (e.g. "slow
internet" vs "intermittent drops" on the same connection) always creates a separate record,
preserving complaint-intensity signal. Verification sequence: P98 (telemetry, Step 1) never
overlaps P97 (customer, Step 2) — Step 2 only starts if Step 1 is inconclusive.

**If the pending v1.6.2 amendment locks** (SPR ownership confirmation, companion to Quality
OS v1.16.3 and SPR v1.22): P91 and P92 are formally confirmed as SR-OS-owned canonical SPR
entries that Quality OS's M3 cohort definition (v1.16.3 §5.1a.M3) reads rather than
duplicates (drift-prevention rationale). The amendment's own compatibility table shows the
locked v1.6.1 values are already numerically aligned with Quality OS's expectation — it is a
documentation/ownership confirmation, not a value change — but it also proposes the
canonical working-window definition for P91 named above (05:30–15:30 IST, 10h/day, Mon–Sat,
excluding Sunday and gazetted holidays), which would resolve the ambiguity flagged at P91
above. **[PENDING — v1.6.2 SPR Ownership Confirmation, status: pending review] [FOR HUMAN
REVIEW — see #3]**

---

## §6 Wave Assignment & Dependencies

**Wave 3.** Depends on CL OS, D&A OS, Quality OS, Enforcement OS (all Wave 1/2, locked) —
cannot fully build until those are operational, though drafting/review ran in parallel with
Wave 1/2 build. Backend build begins after Gate 1 (backbone operational) and after this OS
locks.

**Upstream:**
- **CL OS v1.7:** connection_id, connection state (ACTIVE/PAUSED/DEACTIVATED) for routing
  and UNRESOLVABLE triggers. **This body reference (v1.7) conflicts with the document
  header's own "Connection Lifecycle OS v1.5" dependency line — an internal inconsistency in
  the locked source, not introduced by this merge.** **[FOR HUMAN REVIEW — see #6]**
- **D&A OS v1.7:** indirect only — SRS reads csp_id from the CLS connection record
  (populated after D&A OS emits ALLOCATION_ACCEPTED); SRS does not query D&A OS directly
  (closes OI-SR-02).
- **Quality OS v1.12:** Service Resolution domain consumes `COMPLAINT_RESOLUTION_SIGNAL`.
- **Enforcement OS v1.9:** no direct dependency — Quality OS mediates entirely; the only
  path is signal -> Quality OS -> Enforcement OS (B-SR-6).
- **CAEO v1.2:** `CAEO_ACCESS_STATE_CHANGED` (resolved access state ENABLED/BLOCKED/
  BLOCKED_BY_SUPPLY) — mandatory classification input; SR OS classification engine retains
  sole authority over final categorization.

**Downstream:** Quality OS v1.12 (signal per closed complaint); CL OS v1.7
(`RESTORATION_TASK_CREATED`); D&A OS v1.7 (`COMPLAINT_TASK_ASSIGNED`, both v2-deferred per
§7.2).

**Explicit non-dependencies:** no dependency on Compensation OS (Quality OS mediates any
compensation effect) or Payment OS; no dependency on Exit OS in the current locked text (but
receives `CL_CONNECTION_DEACTIVATED` as an UNRESOLVABLE trigger).

**If the pending v1.7 Eligibility Gate Correction amendment locks:** Customer Exit OS v1.1
becomes a new upstream dependency (the new eligibility gate sources `EXITED_FINAL` from that
OS), superseding the "no dependency on Exit OS" line above. **[PENDING — v1.7] [FOR HUMAN
REVIEW — see #4]**

---

## §7 Interface Contract

### 7.1 Inbound events

| Event | Source | Purpose |
|---|---|---|
| ~~COMPLAINT_SUBMITTED~~ / ~~COMPLAINT_LOGGED_BY_OPS~~ / ~~TELEMETRY_ANOMALY_DETECTED~~ / ~~RESTORATION_CONFIRMED~~ | (removed v1.5, D2) | These were external inputs, not ESR events — removed from the inbound contract. |
| `CL_CONNECTION_DEACTIVATED` | CL OS | Triggers UNRESOLVABLE for open complaints on that connection — **[PENDING — v1.7 removes this event's role as the eligibility/closure trigger entirely, replacing it with `EXITED_FINAL` from Customer Exit OS; see §4]** |
| `REALLOCATION_INITIATED` | D&A OS | CSP reassignment — updates task routing if CSP changes (renamed from ALLOCATION_UPDATED, D5) |
| `CAEO_ACCESS_STATE_CHANGED` | CAES | Resolved access state — mandatory classification context, not sole classifier |
| `DEVICE_SWAP_COMPLETED` | Asset Custody OS v1.11 | Triggers swap completion flow (FM-SR-SWAP-03) and state update |
| `EXITED_FINAL` | Customer Exit OS v1.1 | **[PENDING — v1.7]** New eligibility/closure gate input, replacing `CL_CONNECTION_DEACTIVATED`'s current role; carries the `open_obligations` guard for `OBLIGATION_POST_EXIT`-subtyped complaints. |

### 7.2 Outbound events (SRS is sole authoritative emitter)

- `COMPLAINT_RECEIVED` — INTAKE entered -> RMS, Ops dashboard. payload: complaint_id,
  connection_id, zone_id, channel, received_at, customer_id. partition_key=connection_id.
- `COMPLAINT_CLASSIFIED` — CLASSIFIED entered -> RMS. Enforcement OS is explicitly NOT a
  consumer (acts only on Quality OS patterns).
- `COMPLAINT_TASK_CREATED` — projection layer only (non-required), v1. **AMD-SR-03:** CL OS
  and D&A OS are NOT v1 consumers (no defined v1 inbound contract); split into
  `RESTORATION_TASK_CREATED` (CL OS) and `COMPLAINT_TASK_ASSIGNED` (D&A OS), both deferred
  to v2. Event name preserved for ESR compatibility; corresponds to ASSIGNED transition.
- `COMPLAINT_ESCALATED` — ESCALATED entered -> RMS, Ops.
- `COMPLAINT_RESOLVED` — RESOLVED entered -> RMS.
- `COMPLAINT_RESOLUTION_SIGNAL` — CLOSED or UNRESOLVABLE entered -> Quality OS (see full
  schema §7.3 below).
- `COMPLAINT_RECLASSIFIED_TO_PLATFORM` — reclassification after router-fault diagnosis ->
  Quality OS.
- `FIRST_RESPONSE_MISSED` — Quality OS only (advisory pattern signal). **AMD-SR-01:**
  Enforcement OS is NOT a consumer per INV-SR-18 — a single miss is not an enforcement
  trigger, only repeated misses build a pattern Quality OS evaluates.
- `TASK_AUTO_REASSIGNED` / `PLATFORM_TAKEOVER_INITIATED` -> RMS, Ops.
- `SRS_HEALTHY_WINDOW_CONFIRMED` — **AMD-SR-02** — pipeline health gate signal to Quality OS
  at close of each evaluation window. entity_scope=system, partition_key=event_id. payload:
  window_start, window_end (ISO-8601 UTC), healthy (bool), confirmation_method (string).
- `RESTORATION_TASK_CREATED` / `COMPLAINT_TASK_ASSIGNED` — v2-deferred, not in v1 scope;
  neither CL OS nor D&A OS has a v1 inbound contract for these.
- `DEVICE_SWAP` -> Custody OS (ACS), on DEVICE_REPLACED resolution — triggers atomic swap.
  Already merged (v1.6, Device Swap amendment) — no further action needed.

**Partition key rule:** all complaint events use partition_key=connection_id (lifecycle
ordering, consistent with Architecture Reference v1.1.4 EC-06 / Trigger Ownership Rule).
**Entity key clarification:** complaint_id = record identity; connection_id = ordering key —
distinct purposes, must not be conflated.

**Extended reads-from:** CL OS connection-state query (on DEVICE_REPLACED resolution, for
guard G6 — verify ACTIVE); Custody OS `DEVICE_SWAP_COMPLETED` (on swap completion, to
proceed to verification).

### 7.3 COMPLAINT_RESOLUTION_SIGNAL — authoritative schema (locked, no field add/remove without amendment)

Emitter: SRS. partition_key: connection_id. entity_scope: complaint.

```
COMPLAINT_RESOLUTION_SIGNAL {
  complaint_id, connection_id, zone_id (string — corrected from UUID per ESR v2.26 §1.1),
  csp_id (null if platform-resolved),
  primary_class: SERVICE_ISSUE | INSTALLATION_DEFECT | SYSTEM_ANOMALY,
  secondary_subtype (governed registry string),
  resolution_outcome: RESOLVED | UNRESOLVABLE,
  unresolvable_reason: CUSTOMER_UNREACHABLE | CONNECTION_INACTIVE |
    INFRASTRUCTURE_UNAVAILABLE | MAX_ESCALATION_REACHED | null if RESOLVED,
  verification_method: SYSTEM_VERIFIED | CUSTOMER_CONFIRMED | TIMEOUT_AUTO_RESOLVED |
    null if UNRESOLVABLE,
  customer_verification_outcome: CUSTOMER_CONFIRMED | CUSTOMER_DENIED | CUSTOMER_UNVERIFIED |
    NOT_REQUIRED | null if UNRESOLVABLE,
  complaint_resolution_minutes (INTAKE -> RESOLVED, continuous clock),
  escalation_count, verification_latency_minutes,
  intake_channel: CUSTOMER_APP | CALL_CENTER | TELEMETRY | SOCIAL | FIELD,
  executor_type: CSP | PLATFORM,
  classified_at, resolved_at (null if never resolved), closed_at,
  lineage_id (root complaint_id if reopened, nullable), is_reopen, reopen_count
}
```

**If v1.7 locks:** `unresolvable_reason` gains a new value, `SERVICE_INSTANCE_CLOSED`; the
existing `CONNECTION_INACTIVE` value is **deprecated but retained** (for historical records)
rather than removed. **[PENDING — v1.7]**

**Quality OS policy note (v1):** all RESOLVED outcomes treated equally regardless of
verification_method in v1 — the field is preserved for analytics/future policy,
differentiation is Quality OS's call, not this OS's. `reopen_count` is consumed by Quality
OS as a repeat-failure signal in the SERVICE_RESOLUTION domain.

### 7.4 Classification engine — governed rules

**Three layers:** (1) raw input/problem type (customer mental model, plain language) -> (2)
primary classification (OS-defined taxonomy, no engineering discretion) -> (3) secondary
subtype (governed, extensible registry — new subtype needs registry update + product
sign-off, not an OS amendment).

Layer 1 examples: "No internet"/"Slow internet"/"Intermittent drops"/"Frequent
disconnection" -> SERVICE_ISSUE; "Incomplete installation"/"Poor signal after installation"
-> INSTALLATION_DEFECT; "Telemetry threshold breach"/"Network outage detected" ->
SYSTEM_ANOMALY (system-detected, no customer report needed); "Plan change"/"Shifting"/"Name
update" -> REQUEST -> REDIRECTED.

Layer 2 — allowed response families: SERVICE_ISSUE -> {RESTORE, DIAGNOSTIC_CHECK};
INSTALLATION_DEFECT -> {INSTALLATION_REVIEW}; SYSTEM_ANOMALY -> {RESTORE, DIAGNOSTIC_CHECK};
REQUEST -> REDIRECTED, no task. **Invariant:** no primary class may produce a response
family not listed without an OS amendment.

Layer 3 secondary subtypes (v0.3): SERVICE_ISSUE -> NO_INTERNET, SLOW_INTERNET,
INTERMITTENT_DROPS, FREQUENT_DISCONNECTION, DROPS_IN_SPECIFIC_AREA; INSTALLATION_DEFECT ->
INCOMPLETE_INSTALLATION, POOR_SIGNAL_QUALITY, DEVICE_NOT_CONFIGURED, CABLE_ISSUE;
SYSTEM_ANOMALY -> NETWORK_OUTAGE, TELEMETRY_THRESHOLD_BREACH, PLATFORM_DEGRADATION,
SUPPLY_BLOCKED (added v1.4, SR-F1, mechanical fix — was referenced by CAEO logic but missing
from the table). **If v1.7 locks**, this registry additionally gains `OBLIGATION_POST_EXIT`
under a to-be-determined primary class for post-exit obligation tracking. **[PENDING —
v1.7]**

**CAEO access state as deterministic classification input (B-SR-5, Cluster 9):** IF
CAEO=BLOCKED THEN route to REDIRECTED (recharge prompt) — "no internet" from a blocked
customer is a recharge issue, not a service issue, no CSP task. IF CAEO=BLOCKED_BY_SUPPLY
THEN suppress CSP task creation — classified SYSTEM_ANOMALY/SUPPLY_BLOCKED, routed to
platform. IF CAEO=ENABLED THEN normal service-domain classification applies. SR OS
classification engine retains sole authority over final category — CAEO is one input among
several, never overriding. **v1.7 explicitly confirms it does not touch CAEO's role here** —
connection status moves to this same structural role (classification-context input)
alongside CAEO, it does not replace or alter CAEO's mechanics.

**Post-diagnosis reclassification:** classification is deterministic at intake (INV-SR-02),
but ground truth discovered at diagnosis may require reclassification — allowed ONLY for a
Wiom-owned-hardware router fault confirmed by device diagnostics/replacement/system-
verifiable signal, within P_SR_RECLASS_WINDOW; CSP cannot self-declare without evidence.
This does not violate INV-SR-02 — it's a correction with new information, not discretionary
reclassification. Pattern tracking: high reclass rate per zone = device-quality signal to
ops; high reclass rate per CSP = potential gaming signal to Enforcement (blaming router for
own failures).

**Diagnosis fault types (extended, v1.6 — already merged):** `DEVICE_HARDWARE` (physical
malfunction — LED, ports, power) -> DEVICE_REPLACED, ESCALATE_TO_PLATFORM;
`DEVICE_SOFTWARE` (firmware/config fault) -> DEVICE_REPLACED, REMOTE_FIX (future);
`DEVICE_CONNECTIVITY` (device-side, optical/cable) -> DEVICE_REPLACED, CABLE_REPLACED,
ESCALATE_TO_PLATFORM. These extend, not replace, the existing registry (NETWORK_ISSUE,
CUSTOMER_SIDE, etc.).

### 7.5 Complaint-to-task translation rules (OS invariant)

Classification determines *what* the complaint is; translation determines *what the system
does with it* — kept as two separate operations (INV-SR-14).

**Default executor:** SERVICE_ISSUE -> CSP; INSTALLATION_DEFECT -> CSP always, no override;
SYSTEM_ANOMALY -> Platform always, no override.

**Zone-level override:** `SERVICE_ISSUE + active SYSTEM_ANOMALY on same zone_id -> PLATFORM
executor`. Rationale: a CSP cannot resolve a platform-side outage; routing to CSP anyway
would create an uncompletable task and unfairly penalize the CSP's Quality OS measurement.

**Request redirect rule (OS invariant):** primary_class=REQUEST -> record closed
outcome=REDIRECTED -> redirect payload to Request Handling flow (RH-SPEC-01) -> no task ->
no signal. Rationale: without this rule REQUEST complaints would stall in CLASSIFIED forever
(no allowed response family exists for REQUEST).

**Platform executor = Wiom Network Operations Layer** (v0.5) — maps to NOC/router
management system/infra team as determined by OI-SR-05; the OS defines the executor type,
operational routing within that domain is an implementation decision. Platform tasks never
enter the CSP App — they enter the internal Wiom operations interface.

*Confirmed untouched by both pending amendments.*

### 7.6 Escalation rules (OS invariant)

Escalation is system-triggered only — no human may trigger or suppress it. Escalation stays
within the *serving CSP's* accountability chain first, then goes to platform — it never
reassigns to a *different* CSP (would violate P7 No Territory Entitlement and CSP ownership
boundaries; another CSP cannot repair infrastructure it doesn't own).

| Tier | Trigger | Action |
|---|---|---|
| Tier 0 (first response) | P_SR_RESPONSE_WINDOW elapsed, no logged action | FIRST_RESPONSE_MISSED emitted, escalation_count+=1, -> ESCALATED |
| Tier 1 | P91/P92 elapsed without RESOLVED | Supervisor within same CSP notified; task stays with same CSP; timer resets per P93 |
| Tier 2 | P93 elapsed after Tier 1 | Platform (Wiom NOL) takes ownership; CSP task CLOSED_BY_ESCALATION; new platform task created |
| Auto-handoff | P_SR_RESPONSE_WINDOW + P_SR_ESCALATION_WINDOW elapsed, no action | Alternate CSP exists -> TASK_AUTO_REASSIGNED, fresh SLA (B-SR-3). No alternate -> PLATFORM_TAKEOVER_INITIATED. Original CSP keeps the miss. |
| UNRESOLVABLE | P95 exhausted, or explicit unresolvable condition | Signal emitted, no further escalation |

**Reassignment rules:** reassignment resets response SLA for the new CSP (fresh
P_SR_RESPONSE_WINDOW); original CSP permanently keeps the FIRST_RESPONSE_MISSED (feeds
Quality OS); single owner at a time, clean transfer, no parallel ownership. **Reassignment
loop cap:** bounded by P_SR_MAX_HANDOFF_COUNT (2) or availability exhaustion, whichever
first — after that, PLATFORM_TAKEOVER_INITIATED is mandatory (no infinite ping-pong between
weak CSPs). FIRST_RESPONSE_MISSED is a pattern signal, not single-event punishment —
Enforcement OS does not subscribe to it directly (INV-SR-18/AMD-SR-01); Quality OS evaluates
the pattern of repeated misses. Notification cadence (nudges/push/SMS) is execution-layer UX
(BSN-12), not OS governance.

**UNRESOLVABLE categories (each must carry an explicit reason — not a catch-all):**
`CUSTOMER_UNREACHABLE` (executor can't reach customer after P99 attempts),
`CONNECTION_INACTIVE` (CL_CONNECTION_DEACTIVATED received pre-resolution — **[PENDING —
v1.7 replaces this trigger with the new `EXITED_FINAL`-based mechanism; see §4]**),
`INFRASTRUCTURE_UNAVAILABLE` (physical infra destroyed/inaccessible, confirmed by platform
executor), `MAX_ESCALATION_REACHED` (P95 exhausted with no resolution).

*v1.7 explicitly confirms it does not touch the escalation model (Tier 0-2, auto-handoff,
reassignment caps) itself — only the CONNECTION_INACTIVE trigger path.*

### 7.7 Customer verification model

Sequential: telemetry check (Step 1, P98 window, queries `ACTIVE_DATA_FLOW(connection_id)`)
runs first; if confirmed -> RESOLVED(SYSTEM_VERIFIED), stop, no customer prompt. If
inconclusive -> Step 2, customer prompt (P97 window): confirms -> RESOLVED
(CUSTOMER_CONFIRMED); denies -> re-escalates to ESCALATED, clock continues; no response
within P97 -> RESOLVED(TIMEOUT_AUTO_RESOLVED, CUSTOMER_UNVERIFIED). Only one path active at
a time — no race conditions. **Dependency (SA-SR-06):** if telemetry isn't queryable per
connection_id in v1, Step 1 always returns inconclusive and Step 2 governs entirely.

**Verification after swap** (v1.6, already merged): after `DEVICE_SWAP_COMPLETED`, SR OS
marks the resolution action complete and runs the *same* §7.7 verification (SYSTEM_VERIFIED
preferred for swap, CUSTOMER_CONFIRMED, or TIMEOUT_AUTO_RESOLVED) — no new events; existing
`COMPLAINT_RESOLVED` and `COMPLAINT_RESOLUTION_SIGNAL` carry it. DEVICE_REPLACED is a
resolution *type*, not a separate outcome.

*Confirmed untouched by both pending amendments.*

### 7.8 Customer communication states (system-triggered, no human trigger)

INTAKE->CLASSIFIED: "We've received your complaint and are working on it."
CLASSIFIED->ASSIGNED: "A technician has been assigned and will resolve your issue."
ASSIGNED->ESCALATED: "We're giving your case priority attention."
->PENDING_VERIFICATION (telemetry inconclusive): "Your technician has marked this resolved.
Did that fix the issue? [Yes/No]" PENDING_VERIFICATION->RESOLVED (any method): "Your service
issue has been resolved. Contact us if the problem persists." ->UNRESOLVABLE: "We were
unable to resolve your issue. A Wiom team member will contact you." ->REDIRECTED: "Your
request has been received and is being processed separately." Content is
product-configurable; trigger events are OS-defined.

*Confirmed untouched by both pending amendments.*

### 7.9 DEVICE_SWAP emission (v1.6 Device Swap amendment — already merged)

**Guards G6-G11 (all must pass, SR OS's own checks):** G6 connection ACTIVE (query CL OS);
G7 complaint open (ASSIGNED/ESCALATED); G8 diagnosis complete; G9 diagnosis result is a
device fault (DEVICE_HARDWARE/DEVICE_SOFTWARE/DEVICE_CONNECTIVITY); G10 replacement device
specified (new_device_id from CSP App); G11 resolution type = DEVICE_REPLACED explicitly
selected. If any guard fails: no DEVICE_SWAP emitted, CSP shown reason, complaint state
unchanged. **G6 remains a Tier-3 physical-operation guard on the device-swap flow — a
distinct concept from the eligibility gate that v1.7 changes; the two do not interact** (per
Agent 2.12's finding).

**What SRS does NOT validate — Custody OS's job (G1-G5):** G1 old device DEPLOYED; G2 new
device CUSTODIED/IDLE; G3 same CSP; G4 old device has binding; G5 binding matches
connection_id. Clean separation: SRS validates business context, Custody validates device
state, neither duplicates the other.

**DEVICE_SWAP payload:** old_device_id, new_device_id, connection_id, csp_id, complaint_id,
swap_reason (FAULTY_DEVICE from diagnosis / UPGRADE future), initiated_at (ISO-8601 UTC).

---

## §8 Invariants — full text (INV-SR-01 through 22, plus NEW-1/2)

| ID | Invariant | Rationale (short) |
|---|---|---|
| **INV-SR-01** | Every complaint entering any intake channel must enter the classification pipeline; no channel bypasses classification. | Bypass = complaints vanish from the measurement baseline. |
| **INV-SR-02** | Classification is deterministic — identical raw input always produces identical primary class; no human triage discretion. | Human discretion corrupts Quality OS signals. |
| **INV-SR-03** | Every classified complaint produces exactly one output (task or informational resolution) — no silent drop. | Silent drops are invisible failures. |
| **INV-SR-04** | Every closed/unresolvable complaint emits exactly one `COMPLAINT_RESOLUTION_SIGNAL`. | A missing signal reads as a resolved complaint to Quality OS — distorts measurement. |
| **INV-SR-05** | Engineering may configure within an OS-allowed response family; may not change the family itself without OS amendment. | Prevents discretion leaks at the engineering layer. |
| **INV-SR-06** | Escalation is system-triggered only; no human triggers or suppresses it. | P6 requires objective escalation triggers. |
| **INV-SR-07** | Executor assignment is deterministic — identical class+subtype+zone state always yields identical executor; no human discretion. | Prevents CSP disputes and corrupted executor-level measurement. |
| **INV-SR-08** | A zone-active SYSTEM_ANOMALY overrides SERVICE_ISSUE executor assignment to Platform for all complaints in that zone, applied in the Translation Engine (not classification). zone_id must be present on every record/signal. | Protects CSP Quality score from out-of-control events; zone_id lets Quality OS audit override correctness. |
| **INV-SR-09** | Every record preserves its intake channel — classification normalizes, it does not erase channel truth. | Needed for root-cause and channel-quality analysis. |
| **INV-SR-10** | Complaint records are independent — multiple complaints on one connection are separate records; complaint intensity (count) is preserved. | Collapsing hides pattern severity. |
| **INV-SR-11** | Within P94, duplicate submissions (same customer + connection_id + primary_class + secondary_subtype) collapse to one record with submission_count incremented; different class/subtype always creates a new record; after P94 a new record is created regardless. | Preserves intensity signal — different subtypes are structurally different complaints. |
| **INV-SR-12** | `COMPLAINT_RESOLUTION_SIGNAL` schema is locked — no field add/remove without OS amendment. | Quality OS parses this signal; silent schema drift breaks downstream measurement. |
| **INV-SR-13** | Platform-resolved complaints must not affect CSP SLA score in Quality OS; `executor_type=PLATFORM` in the signal is authoritative and Quality OS must exclude these from CSP-level SLA calc. | Protects CSP economics from platform failures (P4). |
| **INV-SR-14** | Problem type determines path; executor domain determines owner — two separate layers, must never be conflated. | Prevents architectural drift merging classification and executor-assignment logic. |
| **INV-SR-15** | TIMEOUT_AUTO_RESOLVED is a structurally valid RESOLVED outcome, flagged CUSTOMER_UNVERIFIED; Quality OS decides weighting (v1: equal weight to all RESOLVED). | Keeps resolution *policy* in Quality OS — this OS governs facts only. |
| **INV-SR-16** | Complaint resolution clock starts at INTAKE, runs continuously to CLOSED/UNRESOLVABLE, never resets on escalation/tier change; escalation intervention timer (P93) is a separate per-tier clock — must be two distinct timer objects in engineering. | A single resettable clock creates SLA-clock-reset gaming risk for CSP supervisors. |
| **INV-SR-17** | REDIRECTED records are retained in analytics, no signal emitted, must NOT appear in Quality OS Service Resolution domain calculations — available only for intake-quality/volume/intent analysis. | Preserves analytical value without corrupting service-quality measurement. |
| **INV-SR-18** | Enforcement OS must not subscribe directly to any event this OS emits; it acts only on Quality OS-detected patterns. Only valid path: signal -> Quality OS pattern detection -> Enforcement OS. Direct subscription bypasses pattern detection and violates P6. | UNRESOLVABLE outcomes / high escalation counts / repeats are signals, not enforcement triggers by themselves. |
| **INV-SR-19** | At the SLA boundary, resolution preempts escalation for the same complaint — scheduling races do not decide SLA outcome; resolution at/before deadline is within SLA (BDN-GLOBAL-01, inclusive boundary). | Prevents false escalations from timing races. |
| **INV-SR-20** | Reclassification from CSP-attributed to platform-owned requires system-verifiable evidence — CSP self-declaration alone insufficient; time-bounded by P_SR_RECLASS_WINDOW, after which attribution is final/immutable. | Prevents gaming while protecting CSPs from genuine router faults. |
| **INV-SR-21** | Reopens within P_SR_REOPEN_WINDOW are the same issue — no new SLA clock; after the window, new complaints. Reopens strengthen Quality/Enforcement signals as repeat-failure patterns, not duplicate SLA counts. | Prevents SLA gaming via premature closure + re-intake. |
| **INV-SR-22** | Non-response to an assigned task triggers automated escalation within P_SR_RESPONSE_WINDOW — no manual calling, no indefinite ASSIGNED, every stage has a timer, system owns escalation. | Eliminates ghost assignments (CSP never acknowledges). |
| **INV-SR-NEW-1** | DEVICE_SWAP may only be emitted when all of guards G6-G11 pass; SRS must never emit it without a completed diagnosis confirming a device fault. | (Device Swap amendment, v1.6 — no rationale column given in source; already merged.) |
| **INV-SR-NEW-2** | Every DEVICE_SWAP emitted by SRS must carry a valid complaint_id that is in ASSIGNED or ESCALATED state — a swap without complaint context is structurally impossible. | (Same, v1.6; already merged.) |

**Numbering note (already present in the locked doc):** the "NEW-1/2" naming (instead of
continuing the sequence as INV-SR-23/24) is a fact from the document itself.

**If the pending v1.7 Eligibility Gate Correction amendment locks**, it adds:
- **INV-SR-23 (proposed)** — eligibility is decided at the Tier-2 service-instance layer
  (Customer Exit OS `EXITED_FINAL`), not Tier-3 connection status.
- **INV-SR-24 (proposed)** — obligation-scoped post-exit complaints (`OBLIGATION_POST_EXIT`)
  are protected from premature closure.

These proposed numbers land directly on the sequence gap left open by INV-SR-NEW-1/2. If
NEW-1/2 are ever renumbered to close that gap, they would collide with v1.7's proposed
INV-SR-23/24 — this needs one coordinated numbering decision, not two independent ones.
**[PENDING — v1.7] [FOR HUMAN REVIEW — see #2]**

---

## §9 Trade-offs (5 named decisions)

1. **Independent complaints vs. collapsing (Option B chosen):** every complaint is a
   separate record. Accepted cost: noisier dataset, Quality OS must reason about count not
   just presence. Rationale: intensity signal (5 complaints/week vs 1) is not recoverable if
   collapsed.
2. **Multiple intake channels vs. single surface:** multiple channels, one unified
   classification pipeline. Accepted cost: channel quality varies (call-center entries less
   accurate than app). Channel is preserved in payload so Quality OS/analytics can reason
   about source quality.
3. **CSP behaviour complaints excluded from v1:** accepted cost — a complaint about a CSP
   (e.g. "never showed up") may initially misclassify as INSTALLATION_DEFECT and route back
   to the CSP who is the subject. Mitigation: escalation chain surfaces these (a CSP who is
   the subject won't resolve it) -> platform ops -> Enforcement OS acts on patterns. Full
   classification is a v2 item.
4. **Differentiated resolution SLA (P91 vs P92):** SERVICE_ISSUE window shorter than
   INSTALLATION_DEFECT. Accepted cost: operational complexity of two timer tracks.
   Rationale: installation defects need a physical site-visit scheduling lead time; a shared
   window would produce false escalations on installation cases.
5. **Subtype collapse within dedup window (P94):** subtypes under the same primary class
   collapse by design within P94; subtype retained as metadata, not a new record. Gives up
   subtype-level granularity within the window; gains avoidance of inflated ticket
   volume/fragmented ownership/double-counting. Guardrails: subtype change doesn't create a
   new ticket within P94 (but is an allowed append-only metadata update); Quality/Enforcement
   count one complaint per window. **Flip trigger:** if >20% of complaints show a subtype
   change within P94, the dedup key may need refinement.

*No amendment touches §9.*

---

## §10 Structural Assumptions (SA-SR-01 through 07)

- **SA-SR-01:** CSP App can receive/confirm complaint tasks through the same interface as
  installation tasks. Risk if wrong: task routing breaks. Mitigation: validate against CSP
  App design system before build spec lock.
- **SA-SR-02:** telemetry pipeline can emit `TELEMETRY_ANOMALY_DETECTED` in a format this
  OS's intake layer can consume. Risk: SYSTEM_ANOMALY intake breaks. Mitigation: engineering
  validates format against §7.1 before build.
- **SA-SR-03:** Quality OS Service Resolution domain is designed to consume the §7.3 signal
  as specified. Risk: measurement breaks if format mismatched. Mitigation: validate QS v1.12
  interface contract against §7.3 before lock.
- **SA-SR-04:** D&A OS can provide current CSP assignment for a connection_id at
  task-creation time. Risk: task routing can't identify the correct executor. Mitigation:
  check D&A OS §7 contract before build.
- **SA-SR-05:** platform-detected SYSTEM_ANOMALY events are reliable enough to use as
  executor override triggers. Risk: false positives mis-route SERVICE_ISSUE to Platform.
  Mitigation: monitor false-positive rate in beta; P94 dedup reduces noise.
- **SA-SR-06:** telemetry is queryable per connection_id at resolution time, able to confirm
  active data flow within P98. Risk: if not, Step 1 always inconclusive, Step 2 governs
  entirely, SYSTEM_VERIFIED resolutions stay at zero until confirmed. Mitigation:
  engineering validates telemetry query capability before build spec lock.
- **SA-SR-07:** SYSTEM_ANOMALY scope is zone-level in v1 (connection-level/city-level out of
  scope). Risk: if anomalies actually occur at connection or city level, the zone-level
  override (§7.5) won't trigger for those cases. Mitigation: anomaly scope hierarchy is a v2
  item — zone level sufficient given current telemetry infra.

*No amendment touches §10.*

---

## §11 Feedback Loops (3 named loops)

1. **Primary — Service Resolution Truth:** customer/telemetry report -> SR OS
   classifies+tasks -> CSP/Platform resolves -> signal -> Quality OS updates Service
   Resolution domain score -> Compensation OS adjusts bonus eligibility -> D&A OS adjusts
   routing exposure -> CSP economics reflect resolution quality. Breaks if any complaint
   skips classification or closes without a signal — produces a false baseline that
   corrupts downstream compensation/routing decisions.
2. **Escalation Feedback Loop:** not resolved within P91/P92 -> ESCALATED (Tier 0 miss ->
   Tier 1 supervisor -> Tier 2 platform -> auto-handoff if still unresponsive) -> if resolved
   after escalation, signal carries escalation_count>0 -> Quality OS sees resolution_time +
   escalation_count -> Enforcement OS pattern detection receives it -> repeated high
   escalation_count becomes a capability-intervention pattern signal.
3. **System Anomaly Detection Loop:** telemetry detects zone anomaly -> SYSTEM_ANOMALY
   complaint auto-created -> Platform assigned -> SERVICE_ISSUE complaints on same zone
   route to Platform (INV-SR-08) -> CSP score protected -> Platform resolves -> signal with
   executor_type=PLATFORM -> Quality OS excludes from CSP score.

*No amendment touches §11.*

---

## §12 Failure Modes & Rollback

- **12.1 Classification engine failure:** detected when INTAKE > P89 without transitioning.
  Response: ops alert, complaint stays in INTAKE (never silently closes), ops may re-submit
  (classification rules still apply — ops cannot manually assign class), after 3 failed
  re-submissions flag CLASSIFICATION_FAILED for engineering. Preserves INV-SR-01/02.
- **12.2 Task routing failure:** detected when CLASSIFIED > P90 without transitioning.
  Response: ops alert; for CSP routing check D&A OS assignment (must assign before task
  creation); for platform routing retry up to P100; after max attempts escalate directly to
  ESCALATED with escalation_reason=ROUTING_FAILURE.
- **12.3 Resolution signal emission failure:** detected as RESOLVED with
  signal_emitted=false. Response: signal queued in dead-letter queue, retried on bus
  recovery, never dropped — complaint stays in RESOLVED until confirmed delivered. Preserves
  INV-SR-04.
- **12.4 Rollback:** not permitted on CLOSED/UNRESOLVABLE (signal already sent — reversing
  would corrupt Quality OS baseline). Permitted on ASSIGNED if executor assignment was wrong
  — returns to CLASSIFIED, translation engine re-runs, new task created. Rollback reason
  must be logged (ops_id, timestamp, reason code); high rollback frequency signals the
  translation engine needs recalibration.
- **12.5 Device Swap failure modes (v1.6, already merged):** **FM-SR-SWAP-01** CL OS query
  fails (can't verify ACTIVE) — no DEVICE_SWAP emitted, CSP told to retry, complaint
  unchanged (conservative: no emit without G6). **FM-SR-SWAP-02** Custody OS rejects (G1-G5
  fail) — SRS gets rejection, CSP shown specific reason, complaint unchanged, CSP can retry
  with a different device or escalate. **FM-SR-SWAP-03** `DEVICE_SWAP_COMPLETED` not
  received within P_SWAP_COMPLETION_TIMEOUT (120s) — flagged for ops, complaint stays open,
  no auto-resolve.

*Neither pending amendment (v1.7, v1.6.2) touches §12.*

---

## §13 Version History (confirms Device Swap amendment already merged)

v1.0 (Mar 15, 2026, LOCKED) — initial: 9 states, 18 invariants, 12 SPR params (P89-P100),
full 13-section OSTF, three-layer classification, sequential verification, dual clock,
PENDING_VERIFICATION state, REQUEST redirect, SRS abbreviation.

v1.1 (Mar 19) — resolution/escalation SLA-boundary precedence (INV-SR-19, P_SR_TIE_WINDOW);
subtype collapse trade-off (§9.5); router-fault reclassification (RECLASSIFIED_TO_PLATFORM
state, P_SR_RECLASS_WINDOW, INV-SR-20); reopen lineage (P_SR_REOPEN_WINDOW, INV-SR-21);
auto-escalation (Tier 0, auto-handoff, P_SR_RESPONSE_WINDOW/P_SR_ESCALATION_WINDOW/
P_SR_MAX_HANDOFF_COUNT, INV-SR-22); CAEO classification input; BDN-GLOBAL-01 threshold
policy.

v1.2 (Mar 23) — **AMD-SR-01** FIRST_RESPONSE_MISSED consumer corrected to Quality-OS-only
(Enforcement OS removed, not a direct consumer per INV-SR-18); **AMD-SR-02**
SRS_HEALTHY_WINDOW_CONFIRMED added; RESTORATION_TASK_CREATED / COMPLAINT_TASK_ASSIGNED
marked v2-deferred; **AMD-SR-03** COMPLAINT_TASK_CREATED consumers corrected to "projection
layer (non-required)" — CL OS/D&A OS removed as v1 consumers.

v1.3 (Apr 6) — reconciliation pass, 6 decisions: **B-SR-1** RECLASSIFIED_TO_PLATFORM
outbound transition defined explicitly; **B-SR-2** CLASSIFIED->UNRESOLVABLE on
CL_CONNECTION_DEACTIVATED added; **B-SR-3** auto-handoff resulting state clarified (returns
to ASSIGNED under new executor); **B-SR-4** four parameters set to a deterministic 48h
default (P_SR_RECLASS_WINDOW/P_SR_REOPEN_WINDOW/P_SR_RESPONSE_WINDOW/
P_SR_ESCALATION_WINDOW, replacing ranges); **B-SR-5** CAEO classification made deterministic
(IF-THEN rules replacing "may" language); **B-SR-6** clarified Enforcement OS does not read
from SR OS directly.

v1.4 (Apr 6) — Round 3, 2 changes: **S1-3** P_SR_RESPONSE_WINDOW corrected 48h -> 1 hour (the
B-SR-4 48h default had broken Tier 0/Tier 1 ordering — Tier 0 must fire before Tier 1's P91
at 4h); **SR-F1** SUPPLY_BLOCKED added to the Secondary Subtype Registry table (was already
referenced by CAEO logic but missing from the governed table).

v1.5 (Apr 8) — §7.1 D2 external-input removal (COMPLAINT_SUBMITTED, COMPLAINT_LOGGED_BY_OPS,
TELEMETRY_ANOMALY_DETECTED, RESTORATION_CONFIRMED); ALLOCATION_UPDATED renamed
REALLOCATION_INITIATED (D5); COMPLAINT_TASK_ASSIGNED deferred to v2; RC-08/RC-09 pass.

**v1.6 (Apr 14) — Device Swap amendment, fully merged into this locked body:** §4.4 added
(DEVICE_REPLACED resolution type + 11-step flow); §5 P_SWAP_COMPLETION_TIMEOUT (120s) added;
§7.2 DEVICE_SWAP outbound event added (Custody OS/ACS), reads-from extended (CL OS
connection query for G6, Custody OS DEVICE_SWAP_COMPLETED); §7.4 Layer 3 diagnosis fault
types extended (DEVICE_HARDWARE/SOFTWARE/CONNECTIVITY); §7.7 "Verification After Swap"
subsection added; §7.9 added in full (guards G6-G11, G1-G5 separation, DEVICE_SWAP payload);
§8 INV-SR-NEW-1/NEW-2 added; §12.5 added (FM-SR-SWAP-01/02/03).

v1.6.1 (2026-04-14) — OS Reconciliation fix phase: event payload schema corrections (ESR
v2.27 authoritative), cross-OS event registrations, parameter fixes, version-reference
sweep, type standardizations (e.g. zone_id UUID->string per ESR v2.26). **Note: despite this
version's own name including "version-reference sweep," the header-vs-§6-body CL OS
version disagreement (v1.5 vs v1.7) survived this pass — see #6.** See SESSION_SUMMARY.md
(not re-fetched by Agent 1.12 — out of that agent's single-file scope).

**v1.6.2 (SPR Ownership Confirmation) — pending review, dated 2026-05-15.** Not yet
reflected in the locked body above except where marked **[PENDING]** inline (§5). Companion
to Quality OS v1.16.3 and SPR v1.22.

**v1.7 (Eligibility Gate Correction) — pending, dated 2026-06-09.** Architect sign-off
received; four other lock conditions still open (engineering data pull, Quality OS owner
acknowledgment, Customer Exit OS ESR consumer registration, cross-cluster bridge readiness).
Not yet reflected in the locked body above except where marked **[PENDING]** inline (§2, §3,
§4, §5, §6, §7, §8). **[FOR HUMAN REVIEW — see #5]**

---

## Open Items (13 total, OI-SR-01 through 13) — status preserved

**Lock blockers (2, both CLOSED):**
- **OI-SR-01** — CLOSED (Mar 23, 2026). SD1 (Mukul) verified QS build spec §5 field-by-field;
  3 missing fields (lineage_id, is_reopen, reopen_count) added to QS §5; all 8 signal fields
  confirmed.
- **OI-SR-10** — CLOSED (Mar 23, 2026). All SRS events (incl. v1.2) registered in ESR v2.17
  (LOCKED); AMD-SR-01 + AMD-SR-03 consumer corrections applied to ESR.

**Build blockers (6, open — mostly engineering-validation tasks, not design gaps):**
- **OI-SR-03** — Validate CSP App task interface for complaint tasks (same interface as
  installation tasks). Owner: SD1 + App design lead.
- **OI-SR-04** — Validate telemetry pipeline format (TELEMETRY_ANOMALY_DETECTED vs §7.1).
  Owner: Engineering + infra.
- **OI-SR-05** — Define platform executor operationally (exact NOL system/interface/
  receiver). Owner: Product lead.
- **OI-SR-08** — Confirm telemetry queryable per connection_id (SA-SR-06); if unavailable,
  explicit fallback needed in build spec. Owner: Engineering + infra.
- **OI-SR-09** — Confirm dual-clock implementation as two distinct timer objects. Owner:
  SD1.
- **OI-SR-11** — Add SRS as service 12 in engineering scaffold, owning ComplaintStateStore.
  Owner: SD1.

**Post-lock tracked (5; 2 CLOSED, 3 still open):**
- **OI-SR-02** — CLOSED. SRS reads csp_id from CLS connection record; D&A OS query not
  required.
- **OI-SR-06** — CLOSED. SRS subscribes to existing RESTORATION_CONFIRMED bus event; no new
  event.
- **OI-SR-07** — OPEN. Define exact REQUEST redirect payload to Request Handling flow
  (RH-SPEC-01 confirmed in tracker). Owner: Product lead.
- **OI-SR-12** — OPEN. Confirm CUSTOMER_COMPLAINT_VIEW / OPS_COMPLAINT_VIEW scope for v1 RMS
  — needed before RMS build if customer app/ops dashboard surfaces complaint data. Owner:
  Product lead.
- **OI-SR-13** — OPEN. Confirm SRS abbreviation accepted across engineering docs/scaffold.
  Owner: SD1.

*No amendment touches the Open Items list itself.*

---

## Pending amendments not yet reflected in the locked body (summary)

For a single point of reference, both amendments Agent 2.12 confirmed as pending (not
merged) are marked **[PENDING]** inline above, at every section they touch:

1. **v1.7 — Eligibility Gate Correction** (dated 2026-06-09; architect sign-off received,
   four other lock conditions open): §2 (new Customer Exit OS v1.1 dependency), §3/§4
   (removes the `connection.status`-gated intake gate and the `CL_CONNECTION_DEACTIVATED →
   UNRESOLVABLE` transition class, replaces both with an `EXITED_FINAL`-keyed gate and
   `open_obligations` guard), §5 (new `P_SR_EXIT_CONFIRMATION_WINDOW`, 25 days), §6 (new
   upstream dependency), §7 (new inbound event `EXITED_FINAL`, new `unresolvable_reason`
   value `SERVICE_INSTANCE_CLOSED`, new secondary subtype `OBLIGATION_POST_EXIT`), §8 (new
   INV-SR-23/24, proposed). Explicitly does **not** touch CAEO's role, the escalation model,
   the schema fields beyond the one new enum value, the customer verification model, the
   DEVICE_SWAP guards, the classification engine's three layers, resolution types, the
   P89-P100 SPR parameters, the communication states, the reopen rule, or dedup logic.
2. **v1.6.2 — SPR Ownership Confirmation** (dated 2026-05-15, pending review, companion to
   Quality OS v1.16.3 / SPR v1.22): §5 only — confirms P91/P92 as SR-OS-owned canonical SPR
   entries Quality OS reads rather than duplicates, and proposes the working-window
   definition for P91 that would resolve the ambiguity in item #4 below. Not a structural,
   state-machine, or schema change.

**Already-merged amendment (no action needed):** the Device Swap amendment (v1.6) is fully
incorporated into the v1.6.1 locked text — confirmed field-by-field against source by Agent
2.12 — and requires no further inline marking beyond what already exists natively in the
locked doc (§4.4, §5, §7.2, §7.9, §8, §12.5, §13).

---

## For human review (every item this agent could not resolve from source content alone)

1. **Document title.** The locked doc's own title is "Support & Resolution OS" (with
   ampersand), but the canonical name used everywhere else in this project is "Support
   Resolution OS" (no ampersand). This draft keeps the doc's own self-declared title in its
   H1 for internal consistency with locked content, but the next locked version should
   settle which name is authoritative going forward. — header / naming
2. **Invariant-numbering collision risk.** The already-merged Device Swap invariants were
   named `INV-SR-NEW-1`/`INV-SR-NEW-2` instead of continuing the sequence as
   `INV-SR-23`/`INV-SR-24` at merge time. The pending v1.7 amendment now independently
   proposes new invariants numbered `INV-SR-23` and `INV-SR-24`. If NEW-1/NEW-2 are ever
   renumbered to fill the gap in the sequence, they would collide with v1.7's proposed
   numbers. This needs a single coordinated numbering decision, not two independent ones. —
   §8
3. **P91 working-hours ambiguity.** The locked v1.6.1 text states P91
   (`SR_TAT_SERVICE_ISSUE_OR_ANOMALY`) as "4 hours" without specifying calendar vs. working
   hours — a real gap in the locked doc itself. The pending v1.6.2 amendment proposes a
   specific working-window definition (05:30–15:30 IST, 10h/day, Mon–Sat, excluding Sunday
   and gazetted holidays), but that amendment is not locked, so the ambiguity is currently
   unresolved either way. — §5
4. **New dependency pending.** If v1.7 locks, Customer Exit OS v1.1 becomes a new upstream
   dependency (via the new `EXITED_FINAL` event) that is not yet listed in the document
   header's Dependencies line or in §6. This should be added at the same time v1.7 locks,
   not left implicit. — header, §2, §6
5. **v1.7's four open lock conditions.** Beyond architect sign-off (already received), v1.7
   has four other lock conditions — engineering data pull, Quality OS owner acknowledgment,
   Customer Exit OS ESR consumer registration, and cross-cluster bridge readiness — none of
   which are confirmed resolved from Agent 1.12's or Agent 2.12's content. Their status
   needs a direct check before v1.7 can lock. — §13
6. **CL OS version citation inconsistency inside the locked doc itself (new finding this
   rerun).** The locked v1.6.1 document's own header lists "Connection Lifecycle OS v1.5" as
   a dependency, while §6 of the same document's body cites "CL OS v1.7" throughout, for the
   same dependency relationship. This is an internal inconsistency in the source document,
   not something introduced by this merge or by either pending amendment — Agent 2.12's
   amendment mapping does not address or resolve it (the pending v1.7 SR-OS amendment is
   unrelated to the CL OS versioning question; the two "v1.7"s name different OSs and are
   not the same fact). v1.6.1's own version-history entry claims a "version-reference sweep"
   was done and did not catch this. Needs a direct check against the CL OS's own locked
   version to determine which citation (v1.5 or v1.7) is correct, and a correction applied
   at the next lock. — header, §6

*(Six items total this rerun, down from seven previously. The prior draft's item #2
(verbatim-prose gap) and item #7 (inferred pending-marker convention) are now resolved —
full section prose is reproduced above and the PENDING-marker style is used consistently —
and have been dropped from this list. The prior draft's items #1, #3, #4, #5, #6 carry
forward here as #1–#5 respectively, and one genuinely new item, the CL OS header/body
version conflict, is added as #6.)*
