# **LOCKED — v1.1 · Amendment Bundle 1 applied by the operator on the lock authority's sitting ruling (§11), Aug 31 2026**

# CSP App — Renewal Success & Share Visual Spec (v1.1)

**Date:** 2026-08-27 · drafted by spec-author-agent for HUMAN lock
**Surface:** `renewal-success` full screen (5 states) + `recharge-customer-list` delta states (confirm decision sheet · processing dialog · confirm-failed sheet · confirm-unknown dialog)
**Status:** **LOCKED v1.0** (line-1 stamp, Aug 27 2026) → **v1.1 — this bundle's lock ratified at sitting §11, Aug 31 2026; applied**. Stage 7 is complete — strings of record live in `OUTPUT.md` (A1, 19:20); this spec still carries **no strings**, every text position resolving via `SLOT_KEY_MAP.md` → SC §2.
**Companion SoTs:** `SC_DRAFT.md` · `MODULE_TEMPLATE_DRAFT.md` · `SLOT_KEY_MAP.md` (all this run dir, all DRAFT).
**Amends alongside:** `ISP_Recharge_Visual_Spec_v1.1_LOCKED.md` remains the locked authority for the untouched list states; `ISP_Recharge_Visual_Spec_v1.1_Amendment_1_DRAFT.md` (this run dir) carries the three deltas to it. This spec owns only the NEW surface and the NEW states.
**Upstream (verbatim inputs, none re-decided here):** `JOURNEY_MAP.md` (screens/states/edges), `SCREEN_HIERARCHY.md` (slots/order), `COMPONENT_SPEC.md` (containers/components/tokens/limits), `MOTION_SPEC.md` (T-/S-/N- rows), `ATTENTION_SPEC.md` (R-1…R-4), `COMMS_SPEC.md` (M1 ladder), `CODE_TRUTH_REPORT.md`.

---

## §0 — Governance declarations

> **Label discipline:** Every visible string resolves through a registered label key (`SC_DRAFT.md` §2) or a server-composed display field (`SC_DRAFT.md` §1). Zero hardcoded strings. Slot→key traceability is `SLOT_KEY_MAP.md`; design-qa's F-C check runs on it.

> **Token discipline:** Every color, spacing, radius, type, and icon value in this spec is a named token or a component-skill ship value carried verbatim from `COMPONENT_SPEC.md`. Zero raw dp/hex/sp originate in this document.

> **Logic discipline / schema-driven rendering:** The server decides content, claims, CTA set, and exit variant (SC §1.2 `ctas`, INV-R2). The client contributes only the three declared platform mechanisms (share-intent launch + fallback; resume-vs-cold-start handling; timeout classification) — Journey §7 J-CLIENT-LOGIC, bounded by SC INV-R4. The existing module's client-side state machine is inherited non-conformance, **not expanded** (Journey §7).

> **Server-flag CTA visibility discipline:** CTAs render from server-declared blocks; an unavailable CTA is **absent, not disabled** (wallet-SC house precedent). The exit CTA's variant (continue / done / home) is server-decided; the client never derives it (SC INV-R2).

> **Truth discipline:** No success claim renders pre-release (SC INV-T1); the commission line renders only server-asserted fields (INV-T2); the रसीद asserts past-tense facts only (INV-T3); customer-paid amount and commission follow the privacy rules of INV-T4.

> **State-driven rendering:** States below are exactly Journey Map §4's state space — no additions, no renames. N/A states (loading/error/empty/blocked/offline on `renewal-success`) are N/A with Journey §4's reasons and render nothing.

---

## §1 — Purpose

The CSP returns from performing a customer's plan renewal on the third-party ISP portal (manual STANDARD_FLOW), confirms collected cash for the batch, and — on the Wiom-side record succeeding — lands on a terminal surface that (a) absorbs the retired success dialog's confirmation intent and (b) does the one job no surface has ever done: put a shareable per-customer acknowledgement (ruled term: रसीद) in the customer's hand (Journey §2 merge test; CODE_TRUTH rows 14, 19). AUTO_RECHARGE_FLOW is out of scope (Journey scope ruling; J-AUTO-ACK).

## §2 — Entry points

| # | Entry | Trigger | Lands on | Authority |
|---|---|---|---|---|
| E1 | Warm return from portal app-switch | OS recents | `recharge-customer-list` as left | Journey E1; MOTION T1 (`motion.instant`, OS-owned) |
| E2 | Cold re-entry | Home batch card (Level-3, never suppressed) → optional `recharge-education` pass-through → list | Journey E2; ATTENTION R-1; MOTION T2–T4 |
| E3 | Recent-acknowledgement retrieval | **Bell item** (the one admitted surface — ATTENTION R-3; not a Home card, AT-GAP-1) → deep link → `renewal-success` re-entry mode | Journey E3; SC §1.3/§1.5; gated on SA-ENDPOINT-NEEDED-1 + bell go-live (AT-NOTE-2) |
| — | M2 silent push (unseen success only) lands on the same E3 route | COMMS M2; SC BA-EV.2 | | |

No drawer/tab/deep-link entry otherwise (VS v1.1 §2 unchanged).

## §3 — Navigation & route contract

- NEW destination in the recharge graph: `recharge_success` (naming per shipped `RechargeRoutes` convention), arg `confirm_batch_id` (optional `entry_source`). Reached (a) from processing on release success carrying the in-hand §1.2 payload, (b) via deep link `recharge_success?confirm_batch_id=…` resolving through SC §1.3.
- **Route guard:** expired/unknown `confirm_batch_id` → land on `recharge_customer_list` (SC INV-C8; COMMS safe-landing).
- Back from `renewal-success` → Home (module rule VS v1.1 R-07 extended; Journey §3). Back during processing: no edge (Journey §3; MOTION T24 — no motion event).
- Flow graph, edge motions, and dismissal wiring are Journey §3 + MOTION §1 rows T1–T24 verbatim; this spec adds no edge.

## §4 — `renewal-success` (full screen)

**Container:** full screen, pushed route; `bg.default`; scrolling content column (units in a lazy list for n>1) + StickyCtaBar; screen gutter `space-16` (COMPONENT containers row — wiom-bottomsheet §4/§6.15 money-receipt rule). **No top bar** (COMPONENT chrome note; open flag U-5). No attention surface renders here (ATTENTION R-2; MOTION N-11).

### §4.1 State: default — "success (unshared)"

Slot order and fold priorities are Hierarchy's, verbatim; realization is COMPONENT_SPEC's, verbatim.

| # | Slot (SLOT_KEY_MAP row) | Realization | Tokens | Notes |
|---|---|---|---|---|
| 1 | `renewal-success.headline` | text, page-title class | `type.heading.lg` · `text.default` | wraps ≤2 lines; carries `{count}` |
| 2 | `renewal-success.commission-status` | trust-marker row: leading check glyph + text | `ic_check_circle_rounded` @ `icon.sm` · `icon.positive` (per server `tone`; neutral tone → `icon.nonAction`, static — MOTION N-10) · text `type.body.lg` · `text.default` · row gap `space-8` | renders SC §1.2 `commission` block only (INV-T2); no container fill |
| 3 | `renewal-success.share-benefit` | text microcopy | `type.body.md` · `text.subtle` | gap `space-16` to first unit |
| 4 | `renewal-success.receipt-card` | GAP-1 interim: foundations Card, money-surface exception | `bg.default` + `shadow.md` + `stroke-small` × `stroke.subtle` · `radius-large` · padding `space-16` · field stack per COMPONENT (identity `type.title.sm`; amount label `type.body.sm`/`text.subtle` + value `type.heading.md`; reference; date-time `type.body.sm`/`text.subtle`) · label→value `space-4` · field→field `space-12` | Hierarchy field stack unchanged (identity → amount → reference → date-time, ≤5 fields). **Contracted (W-3, Amendment 1):** the artifact image carries the full COMMS A1–A7 content set — Wiom brand mark + artifact title (`recharge.receipt.title`, A1), issuer (`recharge.receipt.issuer` + SC §1.2 `csp.name_display`, A6), conditional validity (`recharge.receipt.label.validity` + `receipts[].validity`, A7, only when server-asserted) — **whichever CM-ARTIFACT-MECH mechanism wins** (content parity is the contract); chrome elements are never interactive; amount stays IMAGE-ONLY and commission stays off every customer-facing surface (INV-T4 unchanged). **RATIFIED placement with lane concurrence recorded (sitting §11 Q4, hierarchy/ui-elements/comms):** chrome — not card slots — with mark + title above the field stack, issuer below it, validity in chrome. Chrome realization (component/tokens/layout) = ui-elements-agent under narrowed SA-UPSTREAM-2. **Render dependency:** chrome key values are owned per CH-13's ratified branch (Branch A — copy-agent, CUSTOMER register) and are unwritten — the chrome cannot render before those values exist (W-10 condition). Capture-boundary rules (no interactive children, opaque fill) unchanged. |
| 5 | `renewal-success.receipt-reference` | field inside card: label + full id | label `type.body.sm` · `text.subtle` · value `type.body.lg` · `text.default` | **id never truncated — wraps, never ellipsizes** (SC INV-C3) |
| 6 | `renewal-success.receipt-share-action` | wiom-cta, per-unit single-Primary ladder: first unshared unit `Primary`, other unshared `Secondary`; full-width in unit; leading `ic_share_rounded` (GAP-2 interim) | per wiom-cta §4.1/§4.2 state tables · icon @ `icon.sm` | fires M1 WhatsApp direct intent (COMMS §1.2); ladder is data-driven, U-1 carried |
| 7 | `renewal-success.batch-context` | text in StickyCtaBar, centered above CTA | `type.body.md` · `text.subtle` · gap to CTA `space-8` | renders `pending_count` via its key **only when `pending_count ≥ 1`; slot absent at 0** (PC-COPY-3 (A) ratified — data-driven visibility, INV-T2 class; the DONE exit variant carries the finished story alone) |
| 8 | `renewal-success.exit-action` | wiom-cta `Secondary`, full-width in StickyCtaBar | wiom-cta §4.2 | server-decided variant (SC `ctas.exit`); always visible without scrolling; U-2 carried |

Layout rhythm (COMPONENT verbatim): root Column, gutter `space-16`; headline→commission `space-8`; →benefit `space-16`; →unit 1 `space-16`; unit→unit `space-16`; within unit `space-12` ([card] → [shared-status, shared only] → [share action]). Bar: gutter `space-16`, top `space-16`/bottom `space-12` + safe area, `bg.default`, top border `stroke.subtle`, `shadow.none`.

**Motion:** arrival = MOTION T9 (dialog `motion.micro` out + page cross-fade `motion.page`/`ease.standard`) with S-1 confirmation motif — ring `motion.emphasis`/`ease.enter` then check, hosted on the commission-status glyph at rendered size (M-GAP-2 interim), plays once, never gates content; cards ride the page fade, no per-card entrance/stagger (S-4). Celebration is forbidden here (A6.4; M-CONFLICT-1 — never inherit the shipped confetti).

### §4.2 State: success (per-customer shared)

Delta only (Hierarchy 4a): shared unit gains `renewal-success.receipt-share-status` — wiom-badge Label `Small`/`Positive`/`Tinted` (`bg.positive.subtle` + `text.positive`, `type.label.sm`) + trailing timestamp `type.body.sm`/`text.subtle`, row gap `space-8`, positioned above the unit's share action, **outside** the capture card. That unit's share action demotes to `Tertiary` (re-send, wiom-cta §4.3); ladder Primary moves to the next unshared unit; all-shared ⇒ no unit Primary remains, exit stays Secondary. Unit keeps its list position (no reshuffle — SC INV-R5).

**Motion:** S-2 — status row reveal-on-condition `spring.settle` enter with required exit pair; CTA variant change = color/content crossfade in place; no reorder motion (N-8), no number rolls.

### §4.3 State: share-unavailable (scoped to the failed unit)

No new surface (COMPONENT containers): in-place unit substitution — `renewal-success.share-fallback-status` (leading `ic_info_rounded` @ `icon.sm` · `icon.info` + text `type.body.md`/`text.default`, row gap `space-8`, no container fill) first in the unit's reading order, then `renewal-success.share-fallback-action` (wiom-cta, inherits the replaced action's ladder type, leading `ic_content_copy_rounded` @ `icon.sm`) replacing the share action. Fallback = clipboard copy of the composed text form (COMMS M1b; shipped precedent cited there, CD-STALE applies). Post-copy: `wiom-toast` Type `Success`/Informational — `bg.default`, `radius-small`, `shadow.lg`, `ic_check_circle_rounded` @ `icon.positive`, message `type.body.lg`/`text.default`, key `recharge.share.copied.toast` (value owner CM-STRINGS). Toast gutter conflict U-3 carried; toast is action feedback, not an attention surface (U-6, SC INV-A3).

**Motion:** S-3 — status reveal `spring.settle` with exit pair; CTA content swap `motion.instant` (N-6); toast motion is component-owned (`wiom-toast` §11 — build to the skill, shipped divergence DB-3 never copied).

### §4.4 State: artifact-degraded (partial)

Zero on-screen delta — identical slots, order, tokens (Hierarchy: "identical hierarchy is the point"; MOTION N-9). Share payload drops the image and sends the text form (COMMS M1a). No degradation-notice element exists, by design.

### §4.5 State: re-entry mode (E3)

Same slots/positions as default with Hierarchy's deltas verbatim: headline uses the re-entry key (recency anchor via server `confirmed_at_display`); commission-status renders **only when** SC §1.3 returns the block (H-REENTRY-CLAIMS — server-driven visibility, never inferred); batch-context **absent**; exit single HOME variant. Data = the recent set (SC §1.3); share loop identical; shared-status from client-local persistence (SC §1.3 note).

**Motion:** arrival T5 page cross-fade; **no success motif** (N-5 — record, not news); check glyph (when present) renders static.

### §4.6 N/A states

loading / error / empty / blocked / offline — N/A with Journey §4's recorded reasons (no owned fetch; guarded upstream; offline tolerated — WhatsApp queues sends). SC INV-R1 is the structural guarantee.

## §5 — `recharge-customer-list` delta states

`loading` / `error (list fetch)` / `empty` / `loaded` are **inherited unchanged from the LOCKED VS v1.1** (Hierarchy scope ruling 1) — named here for design-qa matching only (state names verbatim per Journey §4 — QA-4 fix; Hierarchy's own sub-section title remains hierarchy-agent's to fix in its file).

### §5.1 State: confirm decision — `wiom-bottomsheet` Modal (`Is Modal = true`; `Half` when content fits, else `Expanded` with roster as internal scroll)

Sheet booleans + dismissal wiring per COMPONENT (handle/scrim/back all → the one cancel edge, selections kept — VS v1.1 T6; MOTION T7 single exit motion).

| Slot | Realization | Tokens / limits |
|---|---|---|
| `confirm-headline` | sheet Header title | `type.heading.md` · `text.default` · header padding per component ship · divider `stroke.subtle` |
| `confirm-roster` | wiom-list-item per selected customer + total row (n>1): `Type Default`, non-interactive, `Has Trailing Meta = true`, no chevron | identity `type.body.lg`/`text.default` · meta `type.body.sm`/`text.subtle` · rows 0-gap, no dividers, edge-to-edge; internal scroll region capped so consequence + actions stay visible (named-reason cap, computed at build — COMPONENT); identity `maxLines = 1` ships → SA-IDENTITY-BOUND; GAP-3 meta-emphasis carried |
| `confirm-consequence` | text between roster and action bar, outside the scroll region | `type.body.md` · `text.subtle` · h-padding `space-16` · gap above `space-16` |
| `confirm-commit-action` / `confirm-cancel-action` | wiom-cta Button Group, side-by-side: `Secondary` left + `Primary` right, `weight(1f)` | wiom-cta §4.1/§4.2; content→bar gap `space-48`; bar `px-16 · pb-16 · pt-0`, group gap per ship |

**Motion:** T6 sheet up + scrim (`motion.surface`/`ease.standard`); cancel T7; confirm T8 (sheet exit + Loading dialog `motion.micro` in; sequential-replacement gap M-GAP-1 carried — each surface strictly per its own §4 row, no bespoke choreography).

### §5.2 State: processing — `wiom-dialog` `Type = Loading`, non-cancellable (`cancel = null`, `backDismissible = false`)

One slot (`processing-status`) realized across the component's Title + Body props — the two-key mapping (`recharge.processing.title` / `recharge.processing.body`) is declared in COMPONENT and made in SC §2.4. Spinner = wiom-loader `Spinner · md · brand` inside the dialog header container (ship values). Dialog surface `bg.default` · `radius-xlarge` · `shadow.xl` + platform scrim · padding `space-24` · title `type.heading.md`/`text.default` · body `type.body.md`/`text.subtle`, centered. Zero CTAs (correct and component-sanctioned). Covers the whole calculate+release chain as ONE state (M-1). Back-press: no edge, no motion (MOTION T24/N-4).

**Motion:** enter/exit `motion.micro` (D-2; shipped platform fade is defect DB-2 — build to doctrine); spinner loop is wiom-loader-internal (MOTION §3).

### §5.3 State: confirm-failed — `wiom-bottomsheet` `Size = Illustration` Modal, tone `Critical`

| Slot | Realization | Tokens |
|---|---|---|
| `fail-headline` | Illustration block: wiom-icon-badge Lg `ic_error_rounded`, tone Critical + heading | badge `bg.critical.subtle` + `icon.critical` · heading `type.heading.md`/`text.default` · block padding + badge→text gap per component ship |
| `fail-safety` → `fail-cause` | two body paragraphs via slot-based Compose content (GAP-4 Figma parity carried), safety first | `type.body.md` · `text.subtle` · heading→body `space-12` · paragraph gap `space-8` |
| `fail-retry-action` / `fail-dismiss-action` | Button Group side-by-side: `Secondary` left + `Primary` right | wiom-cta §4.1/§4.2 |
| `fail-help` | wiom-cta `Tertiary`, inline in content (NOT the action bar), hugs, centered | wiom-cta §4.3; destination = the shipped feature/support surface (PC gate item 12; code-truth verifies the route pre-build — CD-STALE rider) |

Dismissal (CTA/handle/scrim/back) = the single dismiss→loaded edge, **selections kept** (EC-3; SC INV-C6). **Motion:** T10 in, T12 retry (sheet exit + Loading in), T13 dismiss.

### §5.4 State: confirm-unknown — `wiom-dialog` `Type = Alert`, **back-parity per wiom-dialog §3: system back routes to the recheck action's onClick (back mirrors recheck — RATIFIED at sitting §11, Q2)**, header icon-badge tone `info`

| Slot | Realization | Tokens |
|---|---|---|
| `unknown-headline` | Alert title + icon-badge `md`, tone `info`, glyph `ic_sync_rounded` | badge `bg.info.subtle` + `icon.info` · title `type.heading.md`/`text.default` · dialog padding `space-24` · header→text `space-16` |
| `unknown-safety` | Alert body | `type.body.md` · `text.subtle` · title→body `space-8` |
| `unknown-recheck-action` | wiom-cta `Primary`, **Stacked**, full-width (stacked chosen to permit a 4–5-word label) | wiom-cta §4.1 · main→buttons `space-48` |
| `unknown-help` | wiom-cta `Tertiary`, stacked below | wiom-cta §4.3; same resolved destination (gate item 12) |

Tone `info`, never critical/warning — the state must read as checking, not failure (H-7). No dismiss edge exists (Journey §4) and none is created: system back fires recheck, exactly as the recheck CTA does (wiom-dialog §3 back-parity — the compliant alternative U-4 itself names, RATIFIED at sitting §11, Q2). QA-2/U-4 close at this ratification. **Motion:** T11 in (`motion.micro` out/in), T15 recheck → dialog fades, list loading per S-5/S-6.

## §6 — Motion (consumed by reference)

This spec adds no motion of its own. Build implements `MOTION_SPEC.md` rows by id: transitions T1–T24, state changes S-1–S-8, no-motion declarations N-1–N-11, component-internal deferrals §3 (toast/loader — build to the component skills, never to the shipped divergences DB-1/DB-2/DB-3/DB-5/DB-6). Open motion flags M-CONFLICT-1, M-GAP-1, M-GAP-2, M-DEP-1 ride with it.

## §7 — Copy hand-off: length limits (carried verbatim from COMPONENT_SPEC hand-off — hard limits, source values)

| slot-id | surface type | hard limit from the chosen component |
|---|---|---|
| renewal-success.headline | full-screen page header (`type.heading.lg`) | envelope 40–50 chars incl. count; wraps ≤2 lines; no component truncation. Re-entry variant: 40 cp literal + `{when}`; **`{when}` hard-bound ≤16 chars** by SC §1.2/§1.3 (Amendment 1 CH-01) — envelope 40–50 holds by contract, not by luck |
| renewal-success.commission-status | inline trust-marker text (`type.body.lg`) | ≤50 chars + amount; server display-ready fields only |
| renewal-success.share-benefit | inline microcopy (`type.body.md`) | ≤50 chars |
| renewal-success.receipt-card | card field labels + values | ≤5 fields; labels sentence case, `type.body.sm`; content must read standalone at customer baseline (~10 s) — co-audience is the customer |
| renewal-success.receipt-reference | card field: label + verbatim id | label ≤20 chars; **id never truncated/abbreviated — realization wraps, never ellipsizes** |
| renewal-success.receipt-share-action | per-unit CTA (Primary/Secondary/Tertiary ladder) | short CTA 2–3 words; CTA text never wraps/truncates/shrinks (wiom-cta rule 7) |
| renewal-success.receipt-share-status | badge label + meta timestamp | badge = short state term only (~2 words); when-shared rides the meta text (`type.body.sm`) — two keys, one slot. meta `{when}`: client-local share-moment stamp (Q1 answered (b) at sitting §11 — FORM-only bind; formatter question routed to the gate-item-13 backend brief); the FORM bind (≤16 cp · Hindi-rendered · quotable aloud) applies |
| renewal-success.batch-context | sticky-bar microcopy | ≤50 chars incl. count; single line preferred |
| renewal-success.exit-action | sticky-bar CTA (Secondary, full-width) | descriptive CTA ≤4–5 words; never wraps; two server-decided label variants (continue/done) + re-entry home-only variant |
| renewal-success.share-fallback-status | in-unit status row (`type.body.md`) | ≤80 chars; no-blame, not-a-money-event framing |
| renewal-success.share-fallback-action | in-unit CTA (inherited ladder type) | short CTA 2–3 words |
| (comms S7, not a hierarchy slot) | toast message (`type.body.lg`) | single line preferred (~40 chars before wrap); string owned by comms CM-STRINGS, never copy-agent |
| recharge-customer-list.confirm-headline | bottom-sheet Header Title (`type.heading.md`) | 30–40 chars incl. count token. A1 string of record sits at exactly 40/40 — zero headroom recorded (LOG D-A1.8); scope-only intent per SC §2.3 (Amendment 1 CH-05) |
| recharge-customer-list.confirm-roster | list-item Primary (identity) + Trailing Meta (amount) | **row primary ships `maxLines = 1`** — long identities will ellipsize; bound in the contract (SA-IDENTITY-BOUND) or GAP-3-adjacent variant ask |
| recharge-customer-list.confirm-consequence | sheet inline body (`type.body.md`) | 80–100 chars; no penalty vocabulary (wioms-way sensitive) |
| confirm-commit-action / confirm-cancel-action | side-by-side sheet CTAs | **≤14 Hindi chars each** (side-by-side hard cap, wiom-cta §6) |
| recharge-customer-list.processing-status | Loading-dialog Title + Body | one slot → two keys (Title 30–40; Body carries the expectation cue, ≤50) |
| recharge-customer-list.fail-headline | Illustration-sheet Heading (`type.heading.md`) | 30–40 chars; no blame |
| fail-safety / fail-cause | sheet body paragraphs (`type.body.md`) | 80–100 chars each; safety paragraph first |
| fail-retry-action / fail-dismiss-action | side-by-side sheet CTAs | ≤14 Hindi chars each |
| fail-help / unknown-help | Tertiary text CTA | 2–3 words |
| recharge-customer-list.unknown-headline | Dialog Alert Title (`type.heading.md`) | 30–40 chars; forbidden frame: failure vocabulary |
| recharge-customer-list.unknown-safety | Dialog Alert Body (`type.body.md`) | 80–100 chars |
| recharge-customer-list.unknown-recheck-action | Dialog stacked Primary (full-width) | 2–3 words; descriptive 4–5 allowed (stacked layout chosen to permit it) |

## §8 — What this spec does NOT define

- Final strings in any language (they live in `OUTPUT.md`, value-owned per SC §2; the §2.2 keys' value owner per CH-13's ratified branch — W-10 pass condition rides).
- Backend endpoint shapes beyond the drafted contract (four SA-ENDPOINT-NEEDED items in SC).
- The help route's code-level wiring (design-level destination resolved, gate item 12; code-truth verifies pre-build), the artifact chrome's realization + mechanism (SA-UPSTREAM-2, narrowed; placement per Q4), the E3-as-Home-card question (AT-GAP-1), the money-failure escalation curve (AT-GAP-2).
- The artifact production mechanism (CM-ARTIFACT-MECH: client render-to-bitmap vs backend pre-rendered URL) — either satisfies this spec; the text form must always remain shareable (COMMS).
- AUTO_RECHARGE_FLOW convergence (J-AUTO-ACK), durable receipt history (J-HISTORY), partial success (J-PARTIAL / INV-C9).

## §9 — Open flags carried

SA-ENDPOINT-NEEDED-1…4, SA-UPSTREAM-1…2, SA-IDENTITY-BOUND, SA-COPY-OWNER (all defined in SC_DRAFT) · U-1…U-6 + GAP-1…4 (COMPONENT) · M-CONFLICT-1, M-GAP-1/2, M-DEP-1 (MOTION) · AT-GAP-1/2, AT-CONFLICT-1, AT-NOTE-2 (ATTENTION) · CM-ROUTE, CM-SEEN-ACK, CM-ARTIFACT-MECH, CM-DISPUTE, CM-STRINGS (COMMS) · ME-EVENT-TRUTH-1/2/3, ME-DENOMINATOR-1, ME-SEEN-ACK-TRANSPORT (MEASUREMENT) · H-RESELECT, H-REENTRY-CLAIMS, H-HELP-DEST (Hierarchy) · J-* per Journey §9 · L-2/L-3 glossary lock · CD-STALE (re-verify every file:line anchor before build).

---

*End VS_DRAFT — renewal-success-share — LOCKED v1.1 lineage (line-1 stamp governs); ui-builder/wiom-figma consume alongside COMPONENT_SPEC.md and OUTPUT.md (A1).*

---

**Amendment 1 applied (Aug 31 2026):** SoT Amendment Bundle 1 (`SOT_AMENDMENT_BUNDLE_1_DRAFT.md`) applied in place by the operator per the lock sitting record (`DESIGN_RUN_PLAN.md` §11) — v1.0 → v1.1. Diffs landed in this file: CH-C1 (Q1 = FORM-only, option b), CH-C2, CH-C3 (Q4 RATIFIED — chrome placement, concurrences recorded), CH-C4, CH-C5, CH-C6 (Q2 RATIFIED — back mirrors recheck), CH-C7, CH-C8. Prior line-1 stamp: LOCKED v1.0, Ashish Agrawal, Aug 27 2026 (A-5 supersession confirmed in the same lock).
