# Motion Spec — renewal-success-share

Stage: motion (HOW IT MOVES). Scope: transition + duration + easing for every screen change and
in-screen state change, from the wiom-motion doctrine v1.0 (LOCKED, Aug 26 2026). Transitions are
inherited from `JOURNEY_MAP.md` §3, states from §4, containers/components from
`COMPONENT_SPEC.md` — none are changed here. Tokens and named idioms only; no raw values except
where a token's own definition is quoted.

Doctrine: `wiom-motion` SKILL v1.0 (installed, `~/.claude/skills/wiom-motion/SKILL.md`). §7 has
**no OPEN items** — every citation below is a locked rule. Per R4, rules are specced even where
shipped code diverges; the relevant defect-backlog items (DB-1 pages, DB-2 dialogs, DB-3 toast,
DB-5/DB-6 loader) are cited so build never copies the shipped divergence.

Coverage notes:
- `SCREEN_HIERARCHY.md` declares every slot `disclosure = always` — **no on-demand disclosure
  slots exist in this run**, so no reveal idiom is triggered by disclosure; reveals below are
  state-driven (share status, fallback status) only.
- The success moment here is a **commission/money confirmation** → confirmation motif per D-4;
  celebration is forbidden on this surface (A6.4). See §2 S-1 and flag M-CONFLICT-1.

---

## 1. Transitions (from Journey Map §3)

Every §3 edge appears exactly once, including back/escape edges. "Page cross-fade" = symmetric
cross-fade, back-pop identical, explicit in code (R3.3; shipped 700 ms library default is DB-1).

| # | edge (from → to) | container change | motion pattern | tokens | authority |
|---|---|---|---|---|---|
| T1 | E1: portal app-switch return → `recharge-customer-list` | none — same back-stack entry (VS R-09) | none in-app; OS recents animation owns the switch | `motion.instant` | §2 `motion.instant` (deliberate no-motion); §4 decl. N-1 |
| T2 | E2: `home` → `recharge-education` (frequency gate fired) | page → page | cross-fade | `motion.page` (300 ms), `ease.standard` | §3 R3.1/R3.2 (D-1; shipped default = DB-1) |
| T3 | E2: `recharge-education` → `recharge-customer-list` | page → page | cross-fade | `motion.page`, `ease.standard` | §3 R3.1/R3.2 |
| T4 | E2: `home` → `recharge-customer-list` (gate not fired) | page → page | cross-fade | `motion.page`, `ease.standard` | §3 R3.1/R3.2 |
| T5 | E3: recently-confirmed affordance (bell item) → `renewal-success` (re-entry mode) | page → page | cross-fade; **no success motif on arrival** (§4 decl. N-5) | `motion.page`, `ease.standard` | §3 R3.1/R3.2; D-4 scoping |
| T6 | list loaded: select + CTA → confirm decision | page → modal bottom sheet (Half/Expanded) | sheet slides up from bottom + scrim fade in, settle | `motion.surface` (300 ms), `ease.standard` | §4 bottom-sheet row (G-4) |
| T7 | confirm decision: cancel → loaded (CTA, handle, scrim tap, back — all wired to this one edge per COMPONENT_SPEC) | sheet dismiss | sheet slides down + scrim fade out — one exit motion for every dismiss affordance | `motion.surface` | §4 bottom-sheet row |
| T8 | confirm decision: confirm → processing | sheet → Dialog·Loading | sheet exits per its row; dialog fades in per its row (sequential modal replacement — see M-GAP-1) | `motion.surface` (sheet) + `motion.micro` (dialog, 200 ms) | §4 bottom-sheet row; §4 dialog row (D-2; shipped platform fade = DB-2) |
| T9 | processing → `renewal-success` (release success) | Dialog·Loading exit + page → page | dialog fades out; page cross-fade; confirmation motif fires on arrival (§2 S-1) — motif never gates content | `motion.micro` (dialog) + `motion.page`, `ease.standard` | §4 dialog row (D-2/DB-2); §3 R3.2 (DB-1); §5 success / A6.4 |
| T10 | processing → confirm-failed | Dialog·Loading → Illustration sheet (Critical) | dialog fades out; sheet slides up + scrim fade in (M-GAP-1) | `motion.micro` + `motion.surface`, `ease.standard` | §4 dialog row (D-2); §4 bottom-sheet row |
| T11 | processing → confirm-unknown | Dialog·Loading → Dialog·Alert | outgoing dialog fades out; Alert fades in | `motion.micro` out + `motion.micro` in (M-GAP-1) | §4 dialog row (D-2/DB-2) |
| T12 | confirm-failed: retry → processing | Illustration sheet → Dialog·Loading | sheet exits per its row; dialog fades in | `motion.surface` + `motion.micro` | §4 bottom-sheet row; §4 dialog row (D-2) |
| T13 | confirm-failed: dismiss → loaded (CTA, handle, scrim, back — one edge, EC-3 selections kept) | sheet dismiss | sheet slides down + scrim fade out | `motion.surface` | §4 bottom-sheet row |
| T14 | confirm-failed: help → escalation path | sheet exit + destination container unresolved (J-ESCALATION-TARGET) | sheet exits per its row; destination animates per its own container rule — cross-fade if page, §4 row if surface. Finalize on target resolution (M-DEP-1) | `motion.surface` + destination's token | §4 bottom-sheet row; §3 R3.2 or §4 per container |
| T15 | confirm-unknown: recheck → list reload | Dialog·Alert dismiss (explicit CTA only; `backDismissible = false`) | dialog fades out; list loading per §2 L-1/L-2 | `motion.micro` | §4 dialog row (D-2) |
| T16 | confirm-unknown: help → escalation path | dialog dismiss + unresolved destination | dialog fades out; destination per its own container rule (M-DEP-1) | `motion.micro` + destination's token | §4 dialog row (D-2) |
| T17 | `recharge-customer-list`: system/header back → `home` | page pop | cross-fade, identical to forward (back-pop symmetric; predictive back inherits) | `motion.page`, `ease.standard` | §3 R3.2 |
| T18 | `renewal-success`: share → WhatsApp → return (loop) | app-switch out/in | none in-app; OS owns both switches. On-resume unit state change → §2 S-2 | `motion.instant` (in-app side) | §2 `motion.instant`; §4 decl. N-2 |
| T19 | `renewal-success`: share-unavailable → fallback path → success | none — in-place unit substitution on the full screen (COMPONENT_SPEC containers); post-copy toast is component-owned | in-screen state change → §2 S-3; toast → §3 deferral | — | §2/§3 of this spec |
| T20 | `renewal-success`: continue (pendingCount > 0) → `recharge-customer-list` (reloaded) | page → page | cross-fade; reload loading per §2 L-1/L-2 | `motion.page`, `ease.standard` | §3 R3.2 |
| T21 | `renewal-success`: done (pendingCount == 0) → `home` | page → page | cross-fade | `motion.page`, `ease.standard` | §3 R3.2 |
| T22 | `renewal-success`: system back → `home` | page pop | cross-fade, identical to forward | `motion.page`, `ease.standard` | §3 R3.2 |
| T23 | `recharge-education`: back → `home` | page pop | cross-fade | `motion.page`, `ease.standard` | §3 R3.2 |
| T24 | processing: back-press | no edge exists (uninterruptible per Journey §3; `backDismissible = false`) | no motion event of any kind | — | §4 decl. N-4 |

No overlay-above-NavHost surface exists in this run (COMPONENT_SPEC containers note) — R3.4/G-1
has no application here; recorded so its absence is deliberate.

## 2. State changes (from Journey Map §4 + Hierarchy)

| # | screen-id.state or slot-id | change | idiom | tokens | authority |
|---|---|---|---|---|---|
| S-1 | `renewal-success` arrival from processing (success unshared) | success motif — classified **confirmation motif** (money/commission confirmation; celebration forbidden here) | ring draws on, check follows — the calm sequence, never bouncy. Host: the `commission-status` check glyph (`ic_check_circle_rounded`, the screen's only success mark per COMPONENT_SPEC) at its rendered size — see M-GAP-2. Plays **once**, only on this edge; never gates content — रसीद cards and all slots render with the page cross-fade in parallel. Animations-off: glyph renders in final state, meaning intact | ring `motion.emphasis` (450 ms segment) `ease.enter`; check 300 ms segment; ≈750 ms total (staged composition per §2 `motion.emphasis` definition) | §5 success — confirmation motif (D-4); A6.4; A6.5 |
| S-2 | `renewal-success.receipt-share-status` + unit CTA (unshared → per-customer shared, on resume from the share intent) | shared unit gains status row (badge + timestamp); its CTA demotes to Tertiary; next unshared unit's CTA promotes per the single-Primary ladder | status row: reveal-on-condition — fade + expand on enter, **required exit pair** fade + shrink (fires if the schema ever reverts the unit); CTA variant changes: value/color state change, `animateColorAsState` default spring — a color/content crossfade in place, no size or position change. Unit keeps its list position — no reorder motion (N-8). No number rolls anywhere (§5 value/color rule) | `spring.settle` (enter + exit); color spring per §5 | §5 reveal-on-condition (G-5; enter-only = DB-9 class); §5 value/color change |
| S-3 | `renewal-success` share-unavailable (scoped to the failed unit) | fallback-status row appears; fallback CTA substitutes the share CTA (same ladder position) | status row: reveal-on-condition — fade + expand, with exit pair fade + shrink on state clear (G-5); CTA content swap: `motion.instant` (§4 decl. N-6) — the revealed status row carries the meaning, the swap itself states nothing extra | `spring.settle`; `motion.instant` | §5 reveal-on-condition (G-5); §2 `motion.instant`; §1 principle 1 |
| S-4 | `renewal-success.receipt-card` render (all states, incl. artifact-degraded text form) | रसीद card(s) appear | none beyond the page cross-fade they ride — **no per-card entrance, no stagger, no scroll-triggered motion** for units 2..n; motion never delays showing a receipt | rides `motion.page` (T9/T5); otherwise `motion.instant` | A6.4; A6.6; A6.1 |
| S-5 | `recharge-customer-list` loading ENTRY (E2 entry, T15 recheck reload, T20 continue reload) | skeleton appears | skeleton enters instantly — never delay showing that work started. Shimmer loop itself → §3 deferral | `motion.instant` | §5 loading (G-7) |
| S-6 | `recharge-customer-list` loading → terminal render (loaded / error / empty) | skeleton resolves to content | skeleton→content cross-fade | `motion.surface` (300 ms) | §5 loading (G-7) |
| S-7 | `recharge-customer-list` loaded: row select/deselect (inherited state; motion doctrine applies app-wide) | selection state on a row | value/color state change — `animateColorAsState` on its default spring; nothing else moves | color spring per §5 | §5 value/color change |
| S-8 | `recharge-customer-list.processing-status` while processing | waiting feedback | spinner loop — component-internal, → §3 deferral (wiom-loader). The dialog's own enter/exit is T8–T11 | — | §3 of this spec; doctrine §1.5 |

## 3. Component-internal motion — deferred

The ONLY place component-owned motion appears in this spec; listed, never respecified, cited from
the component's own skill (doctrine §1.5 precedence — never the doctrine's non-normative
mirrors). Source: no installed `wiom-*` component skills at project/user level (per
COMPONENT_SPEC) → read from the design-system repo @ `origin/main`, never the stale local
working tree.

| component (instance in this run) | authority |
|---|---|
| `wiom-toast` — M1b post-copy toast (Type=Success, Informational): enter/exit slide and its auto-dismiss timer are the toast's own | `wiom-toast` §11. Build note per R4: shipped `WiomToast.kt` default-spring slide is defect DB-3 — build to §11, never to shipped |
| `wiom-loader` — Dialog·Loading spinner (Spinner · md · brand) internal loop; list skeleton shimmer loop (inherited loading state) | `wiom-loader` §2–§3 (Animation ownership — internal loops only). Build note per R4: shipped 1.2 s shimmer = DB-5, static wallet ShimmerCard = DB-6 — the loader skill's spec stands (D-5) |
| `wiom-progress-indicator` | not in play — no instance in COMPONENT_SPEC; listed to record the absence is checked |

## 4. No-motion declarations

Deliberate `motion.instant` / no-motion — declared so silence is a decision, not an omission.

| # | change | why no motion | authority |
|---|---|---|---|
| N-1 | E1 portal app-switch return | OS recents animation owns the switch; app resumes the same back-stack entry unchanged | §2 `motion.instant`; §1 principle 1 |
| N-2 | WhatsApp share loop — app-switch out and return | OS-owned both ways; the in-app consequence animates as S-2 on resume | §2 `motion.instant` |
| N-3 | E2 cold start: launcher → `home` | app startup, outside the doctrine's transition scope; no in-app transition token applies | doctrine scope (§1.5 — pages/surfaces/idioms) |
| N-4 | Back-press during processing | no dismissal edge exists (`backDismissible = false`); a motion response would imply an escape the journey forbids | Journey §3; §1 principle 1 |
| N-5 | `renewal-success` re-entry mode arrival (E3) | **not a success moment** — the record moment already happened; replaying the confirmation motif would be decoration. Check glyph (when server returns commission fields) renders static, final state | D-4 scoping; §1 principle 1 |
| N-6 | share → fallback CTA content swap (S-3) | meaning is carried by the revealed status row; the swap states nothing | §2 `motion.instant`; §1 principle 1 |
| N-7 | Schema/data refresh in place; rows absent after recheck reload (registered elsewhere / EC-5) | no removal animation, no list-change motion — schema-driven re-render default | A6.6 |
| N-8 | Unit/list order on `renewal-success` and the roster | order never changes by design (no reshuffle on share — hierarchy); therefore no reorder motion ever | A6.6; hierarchy rule |
| N-9 | artifact-degraded entry | no visual delta exists (identical hierarchy is the point) — nothing to animate | Journey §4; hierarchy |
| N-10 | `commission-status` non-positive server tone | neutral glyph renders static; the confirmation motif is scoped to the positive confirmation only | D-4; §1 principle 1 |
| N-11 | No status-dot pulse, no loops outside §3's loaders, no attention-surface motion on `renewal-success` | no SLA-critical dot exists in this run (A6.3 exception unused); ATTENTION_SPEC R-2 gives the success moment zero interrupting surfaces — the only motion on the screen is S-1/S-2/S-3 | A6.3; ATTENTION_SPEC R-2 |

## 5. Open flags

No doctrine §7 item is marked OPEN → no `M-OPEN` flags exist for this run.

| Flag | What | Routed to |
|---|---|---|
| M-CONFLICT-1 | **Shipped confetti vs locked doctrine.** The shipped automation flow's success uses a ConfettiOverlay GIF + SuccessBottomBar (`RechargeAutomationInProgressScreen.kt:85, 345-357, 364-416, 1084-1103`, `R.raw.recharge_success_confetti` — CODE_TRUTH row 15) — a celebration motif on a money/commission surface, violating A6.4/D-4. No §7 defect-backlog item covers it (DB-4 covers only the NetBox scan-success). This run's success is specced as the confirmation motif (S-1) and must not inherit the confetti pattern; the automation flow itself is out of this run's scope (Journey J-AUTO-ACK) | ds-steward-agent (new §7 defect-backlog entry proposal) + orchestrator (rides the J-AUTO-ACK follow-up run) |
| M-GAP-1 | **Sequential modal replacement is unruled.** The doctrine rules each surface's enter/exit and rules *stacking* (§4 sheet-over-sheet row) but not one modal *replacing* another (T8 sheet→dialog, T10/T12 dialog↔sheet, T11 dialog→dialog): scrim continuity and enter/exit overlap have no token or pattern. Interim spec above = each surface strictly per its own §4 row (produces a double scrim fade); no bespoke choreography invented (A6.1) | ds-steward-agent (wiom-motion doctrine addition candidate) |
| M-GAP-2 | **Confirmation-motif host on a full-screen success page.** §5 defines the motif (ring + check) but not its canonical host when the screen's realized anatomy has no dedicated success mark — this screen's only check glyph is the 20 dp `commission-status` trust-marker (COMPONENT_SPEC), and the doctrine's grounding precedent (`DeliveryConfirmedScreen`) stages a dedicated ring. Interim spec (S-1) = motif on that glyph at rendered size. If a dedicated success mark is wanted, that is a hierarchy slot + ui-elements realization amendment — not this lane's call | ds-steward-agent (doctrine clarification: canonical motif host); hierarchy-agent + ui-elements-agent awareness |
| M-DEP-1 | **Escalation-edge motion pends the target.** T14/T16 destinations are unresolved (J-ESCALATION-TARGET). No motion gap exists — R3.1/R3.2 covers a page destination and §4 covers any surface — but the concrete row finalizes only when the target's container is known | orchestrator (rides J-ESCALATION-TARGET) |

---

Consumption: `ui-builder` implements by row citation; `design-qa-agent` matches T-/S-/N- ids
against Journey §3/§4; the wiom-figma operator path consumes this file for prototype motion
parity (doctrine G-8).
