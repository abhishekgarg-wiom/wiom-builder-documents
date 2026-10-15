# Escalation §0 Measurement Brief — Builder-Mode data pull

**Purpose:** unblocks §0 of Escalation Policy Spec v0.2 (§0 blocks everything below §1 of that spec). This brief is the executable form of the pull; an owner can run it without reading the full spec.
**Owners (per D-4):** Q1 — Analytics · Q2 — Analytics + Customer Servicing · Q3 — Customer Servicing.
**Window:** 60 days immediately preceding the pull date. **Deadline:** Sep 14 2026 (default two weeks; Ashish may tighten).
**Host:** Builder-Mode measurement stream. **Authority:** D-4, sitting ruling locked Aug 31 2026 by Ashish Agrawal (spec §14).
**Scope note:** no new app-side analytics events are named here. The client registry (AnalyticsTracker.kt) cannot answer Q1 — no event fires on a threshold flip, and tracking is CleverTap-only (spec §0 Q1 row). Every source below is backend or ops data, marked per row.
**Task classes (report every table per class):** wire families INSTALL / RESTORE / NETBOX_PICKUP (NBREC rides this) / NETBOX_RETURN / SHIFTING + batch RECHARGE, NETBOX_RETURN (spec §3); roll up to policy classes Install · Complaint · Recovery · Renewal.
**Builder-Mode discipline:** record the incoming mix — every rate row carries its cohort count, and tasks still open at pull date are reported as a `censored` bucket, never dropped.

---

## Q1 — "How often do tasks actually cross their thresholds?"

**What answers it:** per class, counts and rates of NORMAL→URGENT and URGENT→OVERDUE transitions, plus dwell-time distributions in each state.
**Source (backend, not app analytics):** server-side state-transition logs. The flips are SERVER-owned — NBREC via EventBridge timers, URGENT at 120h / OVERDUE at 168h (`sc_netbox_recovery.md:104`); the intensity field is server-sent on every card, wire name TODAY `timer_state` (SC v3.0 renames to `threshold_state`, `HomeApiService.kt:733`) — **query the wire name**. RENEWAL_DUE→OVERDUE exists only as server reason labels, zero client code (all citations: spec §0 Q1 row, §0.5).
**Denominator:** all tasks of the class CREATED in the 60-day window (right-censor open tasks into `censored`).

| class | tasks created (denominator) | →URGENT count / rate | →OVERDUE count / rate | dwell NORMAL p50/p90 | dwell URGENT p50/p90 | censored |

**Done:** table filled for every class, or a per-class row explicitly marked "transition log does not exist" (that is a finding — see ME-1 — not a blank).

## Q2 — "What happens after expiry?"

**What answers it:** post-OVERDUE outcome distribution per class with time-to-resolution.
**Source (backend + ops, not app analytics):** backend task tables + ops records (spec §0 Q2 row). Outcome buckets are the four the spec declares: resolved-by-CSP / resolved-by-ops / resolved-by-customer-complaint / never-resolved.
**Denominator:** all tasks that ENTERED OVERDUE in the window (this cohort feeds Q3).

| class | entered OVERDUE (denominator) | resolved-by-CSP | resolved-by-ops | resolved-by-customer-complaint | never-resolved | censored | time-to-resolution p50/p90 |

**Done:** table filled per class, buckets sum to the denominator, and the resolved-by-ops / by-complaint rows carry enough record linkage for Q3 attribution.

## Q3 — "What actually resolves stuck tasks today?" (D-5 test set)

The four candidate terminal authorities are DECLARED (D-5) — they are tested against the Q2 resolution data, never assumed. The doctrine test throughout: a **terminal authority** can change the outcome; **repeated communication** is the forbidden imposter (spec §1 note). For each candidate, from the Q2 OVERDUE cohort: how many resolutions are attributable to its action, and did the action change state or merely re-communicate?

| candidate | source (all ops/servicing records, not app analytics) | qualifies if | disqualified if |
|---|---|---|---|
| (a) Support dial-out (`SupportHomeScreen.kt:64` — a phone call to a person; the renewal run routed help here) | servicing call logs joined to task ids | dialed calls are followed by resolution at a material rate — the call's counterparty acts | calls repeat on the same task without state change — communication, not authority |
| (b) Informal ops action (doctrine's third branch: *"that informal path is the terminal authority. Formalise it rather than inventing a new one"*) | ops intervention records (manual actions, group hand-offs) | a repeatable informal path accounts for a material share of resolved-by-ops | interventions are one-off / unattributable — but an EMPTY record is a finding (ME-4), not a zero |
| (c) Ops-executed recharge — **NOT BUILT** (Plan's A5 for renewal) | Q2 Renewal-class resolved-by-ops rows: manual recharge-equivalent actions executed today | manual equivalents already resolve stuck renewals — the mechanism deserves building | no manual equivalent exists → record "no evidence possible; candidate stays build-gated" (spec §9–13: must be built and §0-confirmed before any renewal overlay activates) |
| (d) FPN→install-ops (FPN triggers are 100% payload/server decisions, `FpnPayload.kt`, spec §0.5) | FPN send records + install-ops ticket outcomes, Install class | install-ops action after the FPN hand-off resolves the task | FPN fires but resolution correlates with something else, or nothing |

**Done:** one verdict row per candidate per relevant class — QUALIFIES / DISQUALIFIED / NO-EVIDENCE — each citing its resolution counts against the Q2 denominator.

## Interpretation gate (declared branch is part of the deliverable)

The answer table alone does not complete §0. The owners' hand-back must declare which doctrine branch the data lands in (spec §0): **rare expiry** → two-rung system, most of §§3–10 is over-build · **resolves-only-on-complaint** → escalate THAT finding — a nudge ladder is the wrong instrument · **resolves-via-informal-ops** → formalise the informal path as the terminal authority.

## Instrument gaps (routed to the backend brief — not absorbed here)

| flag | gap | route |
|---|---|---|
| ME-1 (ME-EVENT-TRUTH, backend) | Q1 is answerable ONLY if the backend persists `timer_state` transition timestamps, not just current state per card. Confirm transition tables exist per class before Sep 14; any class without them goes in the Q1 "does not exist" row. Query the wire name `timer_state`, not the SC v3.0 rename. | backend brief; owner Analytics |
| ME-2 (SA-ENDPOINT-NEEDED-2) | The T+5 seen-ack endpoint is LOCKED CONTRACT but backend-pending (SC v1.2 §1.4). The only shipped attention-ack is drilldown-open `POST /home/tasks/{id}/attention/ack` (`HomeApiService.kt:121`, `HomeViewModel.kt:2718`). Until built, "seen-but-no-action" evidence for any future ES-transition is blind (spec §0.5, E0.4). | backend brief; not a §0 blocker, but a named prerequisite before any curve ships |

## Open flags

- **ME-3 (ME-DENOMINATOR):** "stuck task" has no operational definition. This brief uses "entered OVERDUE in-window" as the working cohort; the real cut should be ruled from Q1 dwell distributions at the interpretation sitting. Owner: Ashish.
- **ME-4:** informal ops actions may be unrecorded; absence of records is itself the Q3(b) finding and must be reported as such, never as "zero interventions." Owner: Customer Servicing.
- **ME-5:** dial-out call-log ↔ task-id joinability is unverified; if calls cannot be joined to tasks, Q3(a) is undecidable and says so. Owner: Customer Servicing.
- **ME-6 (already routed, spec §9–13):** `pn_delivered` fires only on the CleverTap path — BSN-path escalations are analytically invisible; §13 metrics dependency, instrument before any curve ships. Not a §0 blocker.
