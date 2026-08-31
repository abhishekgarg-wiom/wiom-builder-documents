# Attention Spec — renewal-success-share

Answers `J-ATTN-UNRULED` from `JOURNEY_MAP.md` §9. Scope: cross-surface attention arbitration
for this journey's entry points and events — which surface (if any) may interrupt, at what
intensity, with what precedence/dismissal/suppression. Nothing here decides message content or
cadence (comms-agent), strings (copy pipeline), or within-screen order (hierarchy-agent).

## Doctrine base (loaded and cited below)

| Doc | Version / status | Path |
|---|---|---|
| UAF — Unified Attention Framework | v1.3 + Amendments v1.4, v1.5 (= v1.5 current) | `/Users/wiom/wiom-csp-app-release-03/docs/features/attention-framework/Unified_Attention_Framework_v1_3.md` (+ `Amendment_v1_4.md`, `Amendment_v1_5.md`) |
| BSN — bell/push backend contract | 2026-04-27, companion to UAF | `wiom-csp-app-jul28/docs/BACKEND_SUPPORT_NOTIFICATIONS.md` |
| Banner Spec | v1.1 LOCKED | `wiom-csp-app-jul28/docs/Banner_System_Spec_v1_1_LOCKED.md` |
| Constitution | v2.1 (queue ordering §2, urgency §4, notification philosophy §5) | `wiom-csp-app-jul28/docs/features/foundation/Constitution_v2.1.md` |
| CT in-app plan | Approved, Phase 1.5 | `wiom-csp-app-jul28/docs/CT_INAPP_PLAN.md` |
| ED — Escalation Doctrine | v1.1 LOCKED (+ Policy Spec v0.1 **Draft — blocked on §0**) | Google Doc `1QQqvljEHbsdiHul3mJ2t9bfSDaMZnGPiqGYyfMA1wyc` (verified readable 2026-08-27) |
| Bell build state | v1 mock/debug only, gated off prod | `wiom-csp-app-jul28/docs/features/bell/FEATURE_STATUS.md` |

**Intensity vocabulary note (AT-NOTE-1).** The locked, citable intensity ladder is UAF §7 as
amended by v1.4 Change 2–3: **Level 1** (feed only) / **2a** (push, silent) / **2b** (push +
sound) / **Level 3 matrix** (provisioned, not active). The A0–A5 ladder is the Escalation *plan*
layer; ED v1.1 ("Attention State Space") locks only that the state space exists — "the doctrine
defines the existence of the state space, not its occupancy" — and its Policy Spec v0.1 is an
unlocked draft. Per hard rule R1 I therefore rule intensity in UAF Level terms; no A0–A5 value
can be cited as locked. This is a vocabulary constraint, not a gap in event coverage.

---

## Rulings

| # | event/message | surface | intensity (UAF ladder) | precedence | dismissal | suppression | authority |
|---|---|---|---|---|---|---|---|
| R-1 | **E2 — cold re-entry via Home batch card** (RECHARGE Batch Block) | Home feed **Batch Block card** — confirmed as the sole entry surface; existing, unchanged by this run | **Level 1** (feed only — ambient queue presence; no push, no sound; E2 is a re-entry path, not a new event) | Queue **Level 3 of 7**, deterministic server order: below L0 high restore / L1 outage / L2 standard restore; above L4 active install / L5 NetBox / L6 offers. **No suppression rule targets Level 3** — the only suppression in doctrine hits L6 (during L0/L1) — and it is explicitly never suppressed by install ("continuity outranks growth") | **Not dismissible.** Card is a queue entity: appears/disappears with server truth (rows pending ⇄ confirmed/withdrawn). Persists through abandon — this is the journey's "always re-enterable" guarantee | None. No context suppresses the card | Constitution v2.1 §2 (queue levels table, Batch Block = renewal/recharge at Level 3) + §4 (urgency L180–186; hard suppression rules L199–203); UAF §5a (Home feed = execution attention), §6 ("act as work now → Home feed"), §7 Level 1, §11 (feed items appearing/disappearing is the feed's nature) |
| R-2 | **Success event — "batch confirmed, रसीद ready"** | **In-flow only**: `renewal-success` screen (owning surface) + batch-card decrement + earnings-ledger entry. **No interrupting surface**: bell ✗, banner ✗, push ✗, CT in-app ✗ (per-surface reasoning below) | **Level 1.** The commission credit rides the existing ledger treatment — UAF v1.4 §8a: "Wallet credit/debit → Level 1, feed only" | n/a — owns no contested slot. `renewal-success` is the owning surface per UAF §2/§6 tie-break (immediate execution on a task → task surface owns it); all other surfaces may at most link, never duplicate | In-flow exit rules are the journey's (§3); nothing to dismiss on attention surfaces | n/a | UAF §2 (no-duplication; one owning surface), §5b ("Bell does NOT contain task work"), §5c (push = bridge for backgrounded app; this event fires foreground, CSP watching), §6; UAF v1.4 §8a (wallet row + closed-table rule: "No scenario gets a notification behavior not listed here"); Constitution §5 (never-notify: congratulatory; mechanical-truth informing satisfied by the in-flow surface — "one notification per state change" is met by the screen); Banner Spec §1+§2 (below); CT plan §1 (campaign tooling, not transactional truth) |
| R-3 | **E3 — re-entry to a recent acknowledgement** ("recent रसीद") | **Bell item** (lightweight record, routing only) deep-linking to `renewal-success` **re-entry mode**. This is the one home-adjacent surface doctrine admits. **Not a Home feed card** (→ AT-GAP-1) and not inside the batch card (card ceases to exist at pendingCount 0 — bell survives batch completion) | Bell entry + badge increment. Push ceiling: **at most Level 2a** (silent), and only for the unseen-success case (EC-2 — app died before `renewal-success` rendered), per §8a row "Task status update (routine) → 2a". Whether/when such a push actually sends is **comms-agent's ladder**, not ruled here | Bell has **no priority reordering** — latest first, always (UAF §5b: priority governs entry, not position). Grouping: same event_type within 1h → one grouped item ("3 रिचार्ज confirm" shape) | Tap → mark read → route. Read item persists greyed until state resolves or **7 days** (UAF §5b persistence) — this doctrinal window is what scopes E3 to "recent/same-day" without inventing an expiry | None required. (Bell is in-app; CT-plan suppression contexts don't apply to bell) | UAF §6 row 4 — the exact admission clause: "Bell may carry lightweight record **ONLY if it helps persistence/retrieval**" — E3 is definitionally a persistence/retrieval need; UAF §5b (bell = noticing + routing; every item deep-links to owning surface); BSN §1.4 (TASK_EVENT enters bell "only if persistence/retrieval helps"), §1.5 (lifecycle: 50 cap, 1h grouping, 7-day read persistence), §1.1 (item shape incl. `deep_link` — payload draft is spec-author/comms lane) |
| R-4 | **confirm-failed / confirm-unknown** (money-failure), CSP leaves app before resolving | **No escalated attention surface.** The standing feed truth is the recovery: unconfirmed rows keep the Batch Block card alive (R-1, never suppressed) → E2 re-entry → reload shows server truth. The one sub-case that earns anything: confirm-unknown-that-actually-registered resolves via the **R-3 bell item** (rows gone + bell routes to रसीद). Banner ✗, push ✗, bell-for-failure ✗ | **Level 1** (ambient feed truth only). No intensity above the event's class can be ruled: escalation "is never justified merely because time has passed" (ED P4) and every path needs terminal authority (ED P5) — none exists (→ AT-GAP-2) | Feed precedence as R-1. Nothing new competes | As R-1: clears on server truth | R4 hard rule noted: since no push/CT is granted, no suppressed-context defect is possible | ED v1.1: Principle 3 (silence is a decision), Principle 4 (progressive, value-justified), Principle 5 + Governance ("no escalation path may exist without a truthful terminal authority"), Escalation Tests 2 (evidence) and 4 (completion — "if ignored, what real authority changes the outcome?"); ED Policy Spec v0.1: **Draft, blocked on §0** — Renewal is a listed task class (§3, "service continuity maintained") but has no attention curve, no states, no terminal authority; Banner Spec §2 (no authority → banner doesn't exist — see removal test RT-2); UAF §2 (a bell/banner failure item would duplicate what the batch card already truthfully shows), v1.4 §8a closed-table rule |

### Per-surface reasoning for R-2's four rejections

- **Bell** — UAF §5b: "Bell does NOT contain: Task work (that's Home feed)." The success is the
  terminal state of task work the CSP is executing, on-screen. The §6-row-4 retrieval exception
  is E3's, ruled separately (R-3) — it is a later retrieval record, not an interrupt at the
  success moment.
- **Banner** — wrong surface class by definition: Banner Spec §1, "Cards = something changed —
  act on this. Banner = something is structurally true." A success is a change event, not a
  standing structural truth. Also fails §2's authority rule and the removal test (RT-1 below).
  Not in the closed §4 taxonomy; admission would require a LOCKED-spec amendment + guard pass.
- **Push** — UAF §5c: push is a delivery bridge "for getting attention when app is backgrounded";
  this event fires with the app foregrounded and the CSP watching the processing state. §8a has
  no row for it, and §8a's rule forbids un-tabled behaviors. Constitution §5 forbids the
  congratulatory frame, and the mechanical-truth duty is discharged by the in-flow screen.
- **CT in-app** — CT plan §1/§3: a marketing/CRM campaign surface with a HOME-only allowlist.
  A transactional success is not campaign material; mechanically it could not render mid-flow
  anyway (HomeScreen not STARTED). No admission.

---

## Collisions

| Slot | Contention | Resolution |
|---|---|---|
| Home feed | RECHARGE batch card vs other queue entities (restore, outage, installs, NetBox) | No arbitration needed by this run: Constitution v2.1 §2 deterministic server ordering resolves it. Level 3 yields *position* to L0–L2 but is never removed (no suppression rule targets L3). Loser's fallback: none needed — the card is ambient, not interruptive. |
| Banner slot | This run rules in **zero** banners. Pre-existing occupancy: `BATCH_LARGE` (P5, INFO, dismissible) may already fire when batch count > threshold — Banner Spec §4.3. Unchanged by this run | If `BATCH_LARGE` is co-active with higher banners, Banner Spec §3 precedence + "+N more" governs. No new contention introduced. |
| Bell | R-3 item vs inbox volume | BSN §1.5: 1-hour same-event grouping + 50-item cap. Expected volume (per-batch, per-day) is far under budget → no AT-BUDGET. |
| Push | None granted by this spec. Journey map notes any future comms push into this module lands on E2's path | A future renewal-due campaign push is comms-agent's ladder to structure, but its *admission* requires a new ruling here first — and resolving AT-CONFLICT-1 (below), since UAF §8a currently has no batch-block row to authorize it. |
| CT in-app | Any CT campaign (e.g. `page_name=RECHARGE_CUSTOMER_LIST`, a wired route per CT plan §7) vs this journey's screens | Structurally impossible collision: HOME-only allowlist (CT plan §3) means CT in-apps never render over `recharge-customer-list` / `renewal-success` / processing. Suppression contexts (OTP, camera, force-update, FPN — CT plan §5 step 6) unaffected by this run. |
| Same-moment cross-campaign | No other campaign in this event inventory | Within-ladder timing/expiry for the E3 bell/push sub-case is comms-agent's; deferral verdicts here (R-3 "unseen-success only" ceiling) hand timing back to comms. |

---

## Removal tests

Banners ruled in: **none.** The two candidates that arose were rejected; the guard test result
is recorded so the rejection is auditable (Banner Spec §2):

| # | Candidate banner | Removal test: "Remove it — is information lost that isn't already in the feed/chips?" | Verdict |
|---|---|---|---|
| RT-1 | "Batch confirmed / रसीद ready" success banner | **Nothing lost.** Success is fully visible on `renewal-success` (owning surface), reflected in the batch card's decrement, and in the earnings ledger. A banner would duplicate (UAF §2) and misclassify a change-event as a structural truth (Banner Spec §1) | Correctly rejected — does not earn the banner |
| RT-2 | "पिछला confirm fail हुआ" money-failure banner | **Nothing lost.** Unconfirmed rows remain in the batch card (server truth) — the actionable state is already in the feed. The extra nuance ("your last attempt errored") is transient client state with **no deriving authority** — not Runtime (offline/stale/partial only), not an OS state read, not TAS queue_projection — so under §2 "if you can't point to the authority → the banner doesn't exist" | Correctly rejected — does not earn the banner |

---

## Open flags

| Flag | What | Proposed handling | Routed to |
|---|---|---|---|
| **AT-GAP-1** | **E3 as a Home feed card has no doctrine.** Constitution v2.1 §2 locks 7 queue levels over 3 entity types; a "recently confirmed — share रसीद" retrieval affordance is none of them, and admitting a new Home entity class requires a Queue Ordering / Constitution amendment. The bell (R-3) is the surface doctrine *does* admit — ruled in on that basis | If humans want a Home card instead of / alongside bell, amend Queue Ordering v2 first, then re-rule. Until then E3's home surface = bell only | Human lock via spec-author; orchestrator (pairs with journey flag J-BACKEND-RECENT) |
| **AT-GAP-2** | **Money-failure escalation has no locked policy.** ED Policy Spec v0.1 is Draft blocked on §0: Renewal is a named task class but has no attention curve (§4), no attention states (§5), no terminal authority (§1) — and ED Governance forbids any escalation path without one. So no push/banner escalation for confirm-failed/confirm-unknown can be ruled today; doctrine-correct behavior is silence + standing feed truth (R-4) | When the Escalation Policy Spec completes §0/§1 and admits a Renewal curve, re-rule R-4. Converges with journey flag J-ESCALATION-TARGET (in-app human path — orchestrator) | Orchestrator + human owners of ED Policy Spec |
| **AT-CONFLICT-1** | **Constitution §5 vs UAF v1.4 §8a on batch-block notifications.** Constitution §5 "What gets notified (actionable work)" includes "Batch block update — renewals due today… work volume awareness"; UAF v1.4 §8a — declared "the single reference for engineering… no scenario gets a notification behavior not listed" — has **no batch-block row**. Dormant for this run (no push ruled in anywhere), but it blocks any future renewal-due push admission | Humans reconcile: either add a batch-block row to §8a (with level) or scope Constitution §5's line to feed-presence only. Not adjudicated here | Human lock (UAF owner + Constitution owner), drafted via spec-author |
| **AT-NOTE-1** (non-blocking) | Intensity ruled in UAF Level vocabulary, not A0–A5 — the A0–A5 ladder is the unlocked Escalation plan layer (see Doctrine base note) | Becomes moot if/when the Escalation Policy Spec locks a concrete ladder | — |
| **AT-NOTE-2** (non-blocking, dependency) | R-3's bell surface is **mock/debug-only today** — bell v1 is gated off prod builds (`docs/features/bell/FEATURE_STATUS.md`), and admission/`deep_link` are backend-owned (BSN §1.4/§1.6). The E3 bell ruling is placement authority, not shipability: it depends on bell go-live + the J-BACKEND-RECENT contract | Sequencing fact for orchestrator; bell item payload/deep-link draft = spec-author + comms | Orchestrator |

---

*Resolves journey flag J-ATTN-UNRULED. Every ruling above cites locked doctrine; the three
things no doctrine covers are flagged, not ruled. This spec adds zero interrupting surfaces:
the journey's attention story is one ambient batch card (already shipped, Level 3 continuity,
never suppressed), one bell retrieval record, and disciplined silence everywhere else.*
