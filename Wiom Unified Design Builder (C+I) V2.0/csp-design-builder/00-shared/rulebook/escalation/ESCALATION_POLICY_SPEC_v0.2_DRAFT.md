# Escalation Policy Specification v0.2 — DRAFT

**Status: v0.2 — D-0…D-6 LOCKED by Ashish Agrawal at the Aug 31 2026 sitting (ledger in §14). Everything in §§1, 3–13 below the pre-staged vocabulary remains §0-gated NON-LOCKABLE scaffolding — pre-staging itself blessed under D-0.** The v0.1 gate reads, verbatim: *"Nothing below this section may be written until this section is truthfully complete."* This draft pre-stages content below §1 as explicitly NON-LOCKABLE scaffolding (the same posture the Plan v0.2 artifact took); whether pre-staging is consistent with the gate's intent is itself the FIRST decision — **D-0** — for the doctrine owner.
Depends on: Escalation Doctrine v1.1 (LOCKED — the 5 principles, the two state spaces, terminal-authority requirement, attention capital, the 5 tests). Drafted Aug 31 2026 from a fresh doctrine capture + a shipped-mechanics audit of `wiom-csp-app-jul28` (all file:line anchors verified; CD-STALE note: re-verify before build).

**What v0.2 adds over v0.1:** v0.1 was empty scaffolding blocked on §0. v0.2 (a) turns §0 into a runnable pull with named queries and owners, (b) pre-stages every §0-independent section so the spec completes within days of the data landing, (c) inventories the shipped time mechanics as the evidence base §7/§8 numbers must derive from, and (d) carries the Plan-v0.2 curves as a clearly-marked non-lockable annex. **The only decisions this draft asks Ashish to lock now are D-0…D-6 (§14) — all §0-independent, and D-0 governs whether the rest may be taken now or must wait for the §0/§1 sitting.**

---

## 0. Pre-work — the data pull, operationalized (BLOCKS EVERYTHING BELOW §1)

Doctrine's own words: *"The terminal authority is not a question to be designed in a room. It is a fact about how Wiom operates today, currently unwritten."* The pull answers three questions, per task class, over the last 30–60 days:

| Q | Question | Concrete query (where the data lives) |
|---|---|---|
| Q1 | How often do tasks actually cross their thresholds? | Server-side state-transition logs — the flips are SERVER-owned (NBREC: EventBridge timers, URGENT at 120h / OVERDUE at 168h per `sc_netbox_recovery.md:104`; the intensity field is server-sent on every card — wire name TODAY is `timer_state`, SC v3.0 renames to `threshold_state` (`HomeApiService.kt:733`); the §0 Q1 query must use the wire name; RENEWAL_DUE→OVERDUE exists only as server reason labels, zero client code). Client analytics CANNOT answer Q1 — no event fires on a threshold flip, and tracking is CleverTap-only. Pull = backend transition tables: per class, count of NORMAL→URGENT, URGENT→OVERDUE, dwell-time distributions. |
| Q2 | What happens after expiry? | Post-OVERDUE outcome distribution per class: resolved-by-CSP / resolved-by-ops / resolved-by-customer-complaint / never-resolved, with time-to-resolution. Backend task tables + ops records. |
| Q3 | What actually resolves stuck tasks today? | The candidate terminal authorities to TEST against the data (not assume): (a) the support dial-out (`SupportHomeScreen.kt:64` — a phone call to a person; the renewal run routed help here), (b) informal ops action (the doctrine's third branch: *"that informal path is the terminal authority. Formalise it rather than inventing a new one"*), (c) ops-executed recharge (the Plan's A5 for renewal — currently NOT BUILT), (d) FPN→install-ops for install candidates. |

**Owner:** Analytics for Q1; Analytics + Customer Servicing for Q2; Customer Servicing for Q3 (per v0.1's per-question assignments; *"Analytics owns the pull"* is its closing shorthand). Suggested host: the Builder-Mode measurement stream — the pull doubles as a measurement-agent job spec. **Deliverable:** the Q1–Q3 answer table + a declared interpretation-gate branch (below). **D-4 asks Ashish to assign the owner and the window now.**

**Interpretation gate (doctrine-mandated, three branches):** rare expiry → a two-rung system and most of §§3–10 is over-build; resolves-only-on-complaint → escalate THAT finding — a nudge ladder is the wrong instrument; resolves-via-informal-ops → formalise the informal path as the terminal authority.

## 0.5 What already ships (the evidence base — audited Aug 31)

The app already runs a primitive, server-driven attention system. Any curve we lock must be derivable from — or deliberately supersede — these:

- **Three deadline fields on the feed card** (`HomeApiService.kt:749-756`): `deadline_at` (restore + pickup SLA), `p74_deadline_at` (install timeout: PENDING_INSTALL + 72h), `p41_deadline_at` (slot proposal) — all absolute server ISO-8601; the client only counts down (*"never derives"*).
- **Server-owned intensity**: NORMAL/URGENT/OVERDUE sent per card (wire field `timer_state`); accent border server-sent, explicitly NOT derived (INV-HF-08). One client-side exception: the schedule-row computes <4h URGENT locally (`IstFormatter.kt:130-148`) — a candidate defect against server-ownership discipline.
- **Two post-deadline behaviors ship today**: pickup shows a red OVERDUE state; P74/slot countdowns silently vanish at zero (`TaskCard.kt:299-338`). Inconsistent — a D-item below.
- **Escalation-relevant suppressions already ship**: countdown suppressed once work starts (`PickupCountdownLine.kt:63-77` — attention follows responsibility, exactly Doctrine Principle "Bidirectional"); the P15 self-correction window deliberately HIDES its countdown (*"it turns the visibility window into a threat timer and breaks the pull model"* — OS §6.3); server `auto_dismiss` + `dismiss_after_seconds` (INV-H-14).
- **Attention-acks — one already ships**: `POST /home/tasks/{id}/attention/ack`, fired on drilldown open (`HomeApiService.kt:121`, `HomeViewModel.kt:2718`) — the shipped instance of the *"no attention-ack"* transition evidence the Plan's states require. The renewal run's T+5 seen-ack is LOCKED CONTRACT, backend-pending (SC v1.2 §1.4, SA-ENDPOINT-NEEDED-2) — it extends the mechanic; it has not shipped. Foreground telemetry otherwise does not exist (Plan gap E0.4): G1/G4/G5-style gates are blind today.
- **No client scheduling at all**: zero WorkManager/AlarmManager in main source — all time mechanics are foreground tickers, server flags, or FCM. This is a FEATURE: escalation stays server-decided, matching the schema-driven law.
- **Bell**: 7-day read persistence is a backend rule (`BACKEND_SUPPORT_NOTIFICATIONS.md:123`); client renders verbatim. **FPN**: triggers are 100% payload/server decisions (`FpnPayload.kt`), no client timing.
- **Known defects in the trigger path** (routed, not designed around): CT pushes carry `deadline_at` into PendingRoute (`MainActivity.kt:317-325`) but HomeScreen drops it at hand-off (`HomeScreen.kt:203` — `openPage()` called without it); external App-Link `/recharge/customers` falls to Home; `pn_delivered` fires only on the CleverTap path — the BSN path is analytically invisible (measurement dependency for §13).
- **Shipped time budgets** usable as derivation anchors: 120h/168h (NBREC), 72h (P74), 48h (NetBox delivery reminder, client-persisted `startedAt`), 1200s exhaust-cap self-confirm escape (`NetBoxSwapViewModel.kt:356-391` — a shipped "stuck user" escalation!), 298s+120s install budgets.

## 1. Current terminal authority — TEMPLATE (v0.1 gate: nothing below §1 may be WRITTEN until §0 completes — pre-staging here rides D-0)

Per class: authority identity · what it can actually change · how it is reached · evidence from §0 Q3. New fact on record: the renewal run locked "help" destinations to the support module — a **dial-out to a person**. Whether a phone call is a *terminal authority* (can change the outcome) or *repeated communication* (doctrine's forbidden imposter) is precisely a §0 Q3 question — do dialed calls resolve tasks?

## 2. Constraints (pre-staged; ratify as D-3)

1. Constitution §5 never-notify rows — v2.2 on `origin/main` (merged via wiom-csp-app-apr09 PR #602, Aug 27; includes congratulatory and the new cancellation-affordances row). NOTE: stale local clones still show v2.1 — always read origin/main. 2. **AT-CONFLICT-1**: Constitution §5 admits batch-block notifications; UAF §8a has no row — MUST be reconciled before any renewal-due push exists (any renewal curve's ES2+ steps are blocked on it). 3. UAF push discipline: one push, no repeat; the single sanctioned T−15 repeat belongs to the restore/service SLA row alone. 4. Attention capital (doctrine-locked concept; parameters §7). 5. Escalation never on elapsed time alone (Principle 4) — every A-transition needs evidence the current level failed. 6. Silence is a decision (Principle 3) — curves must declare their silent branches, as the renewal run's failure states did. 7. Register: no fear, no urgency language at any intensity — intensity climbs through *surface*, never through *tone* (Wiom's Way + copy-agent register).

## 3. Task classes (wire truth → policy classes)

App renders task families INSTALL, RESTORE, NETBOX_PICKUP (NBREC rides this family), NETBOX_RETURN, SHIFTING (`TaskDrilldownScreen.kt:176-180`) + batch families RECHARGE, NETBOX_RETURN (`BatchBlockCard.kt:81`). Policy classes per v0.1 §3: Install · Complaint · Recovery · **Renewal** ("Service continuity maintained"). Mapping table pre-staged in this draft; rollout order = §0 volume and failure data, *"not by convenience."*

## 4–5. Attention states — adopt the Plan-v0.2 vocabulary (D-1, with a rename)

The six states (Plan v0.2, proposal): ES0 ambient card → ES1 surfaced urgency (amber, no push) → ES2 delivered nudge (silent push) → ES3 audible alert (one push, sound) → ES4 overlay (one sanctioned cell) → ES5 authority transfer. **D-1 proposes renaming A0–A5 → ES0–ES5**: UAF v1.5 already uses A1–A5 for the five belief-break events — two unrelated vocabularies one letter apart is a documented conflation risk. Transitions on evidence only: no attention-ack / seen-but-no-action / backgrounded-past-threshold; the drilldown attention-ack is the shipped instance of that evidence class (the T+5 seen-ack, locked but backend-pending, extends it), and E0.4 (foreground telemetry) is the named prerequisite for the rest.

## 6. Channel catalogue (pre-staged): ES-state ↔ UAF level ↔ shipped mechanic — feed card L1 / amber threshold_state / 2a silent push / 2b sound (no repeat) / L3 overlay cell (v1: exactly one — customer-paid-recharge-pending 3b-ND) / §11 transfer. WhatsApp and phone rows carried from v0.1 as §0-gated.

## 7–8. Parameters & timing — EVIDENCE SLOTS ONLY

Every number carries a derivation-basis column; *"a parameter without a basis is folklore within two quarters."* The only currently-defensible anchors are the shipped budgets in §0.5. **No value in these sections is proposed in this draft.** They fill from §0.

## 9–13. Eligibility · bidirectional escalation · authority-transfer contract · governance · metrics — templates carried from v0.1, with §11 carries a CANDIDATE row (non-lockable): renewal's ES5 candidate = ops-executed recharge, which **must be built and §0-confirmed before any renewal overlay activates** (Plan Open decision 4). The authority's identity lands only in §1; §11 only ever holds the transfer contract for whatever §1 names. §13 metrics inherit the measurement discipline: escalation events must actually fire (the `pn_delivered` CT-only gap makes BSN-path escalations invisible today — instrument before any curve ships).

## Annex A — proposed curves (PRE-§0, NON-LOCKABLE, carried from Plan v0.2 so they are not lost)

Renewal (verbatim in substance): expiry ≤48h → ES0→ES1 surface truth; ≥1 expiring today + CSP not in app by mid-morning → ES2 one grouped silent push; expired-yesterday + surfaced + no action → ES3 one audible, budget-capped; customer-paid-recharge-pending → ES4 overlay (3b-ND), 5-min timeout; timeout → ES5 transfer to ops-executed recharge. Install/Recovery/Complaint sketches are NOT reproduced here — they live in Plan v0.2 §§5.1/5.2/5.4 (artifact 15763651-d4fa-4e74-94cb-05ab821a5899), carried by reference so nothing is lost. **The doctrine's gate stands: these become §4/§8 content only after §0, and lock only at a sitting.**

## 14. Sitting record — D-0…D-6 LOCKED (Ashish Agrawal, Aug 31 2026, via chat; operator recorded)

| D | Decision | Recommendation |
|---|---|---|
| D-0 | **LOCKED: pre-staging BLESSED** — scaffolding below §1 may exist as clearly-marked non-lockable draft; numbers and curves still wait for §0 | — |
| D-1 | **LOCKED: ES0–ES5 ADOPTED** as the architectural vocabulary, renamed from A0–A5 (UAF belief-break collision killed); production occupancy per class stays evidence-gated; the Plan artifact's A-references now carry a rename note | — |
| D-2 | **LOCKED: channel catalogue ADOPTED** (§6 mapping as drafted; WhatsApp/phone rows stay §0-gated) | — |
| D-3 | **LOCKED: all seven §2 constraints RATIFIED**; AT-CONFLICT-1 is a tracked prerequisite for any renewal-class ES2+ step | — |
| D-4 | **LOCKED: pull ASSIGNED** — Analytics (Q1), Analytics + Customer Servicing (Q2), Customer Servicing (Q3); **60-day window**; hosted as a Builder-Mode measurement brief; deadline **Sep 14 2026** (default two weeks — Ashish may tighten) | — |
| D-5 | **LOCKED: all four Q3 candidates DECLARED** — support dial-out, informal ops action, ops-executed recharge (not built), FPN→install-ops; §0 tests each against 60 days of resolution data | — |
| D-6 | **LOCKED: OVERDUE-state-everywhere is the ES1 standard** — a passed deadline stays visible as a state, never disappears. Defect backlog: **ESC-DB-1** — install P74 + slot countdowns silently vanish at zero (`TaskCard.kt:299-338`); engineering brings them to the OVERDUE-state standard | — |

**Also recorded at the sitting:** the Access-Adoption frame is CONFIRMED operative (old category-teacher philosophy = history); the reliability-vs-speed margin thread is routed to insight-agent for VoC evidence first, decision owner Ashish.

**Consumption once locked:** attention-agent enforces curves as citable policy; comms-agent turns curve steps into message ladders; measurement-agent owns §13 instrumentation + the §0 pull spec; design-qa cites the locked spec. **Audience scope (updated Aug 31 from the doctrine doc's technician tab):**
- **CSP** — the subject of this spec.
- **TECHNICIAN — no escalation policy may exist, by locked design.** Technician Positioning & Interaction Principles v1.2 (LOCKED, same Google Doc) rules: Wiom holds no authority over the technician, so an escalation path to him "cannot terminate anywhere real"; ALL accountability communication goes to the CSP; Wiom-originated push to technicians is prohibited (§12 matrix ✗). The only sanctioned technician "triggers" are CSP-originated: Work Delivery (assignment/reassignment/cancellation) and Delegated Automation (CSP-configured standing instructions — visible, modifiable, disableable, under a BINDING CSP-controlled volume ceiling per technician). Pull execution information inside an open task is always allowed and consumes no Attention Capital. Every technician-facing feature passes the §13 four-question gate. Known accepted gap: execution blockers route to the CSP only — Wiom-caused blockers generate no inward attention until the CSP escalates manually; the remedy is the **Execution Blocker Policy**, whose owner and date the doc asks Dhruv (Systems Owner) to name — still open.
- **CUSTOMER** — no escalation policy yet; any future one is bound by the Customer Adoption Doctrine's no-pressure rules (no manufactured urgency, no countdowns — Operational Honesty, doctrine 5) and its milestone spine. Separately named future work.
