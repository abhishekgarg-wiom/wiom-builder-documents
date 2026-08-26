---
name: wiom-motion
description: Wiom Motion Doctrine (v0.1 DRAFT) — transition and animation rules for the Wiom Android apps. Motion tokens (durations, easings), page-to-page transition rules, surface enter/exit (bottom sheet, dialog, toast, overlay), in-screen idioms (expand/collapse, reveal, success motif), loop specs by reference to wiom-loader, anti-patterns for budget devices, and the open divergence table awaiting human lock. Use when specifying, reviewing, or implementing any transition or animation in a Wiom app, or when the motion-agent runs.
---

# Wiom Motion Doctrine — v0.1 DRAFT

**Status:** draft for human lock. §2–§6 codify what the shipped CSP App and existing design-system specs already do; §7 lists every open decision (D-) and gap (G-) — those are NOT rules yet. Agents consuming this doctrine treat D-/G- items as flags to raise, never as rules to apply.

**Grounding:** audit of `wiom-csp-app-jul28` (Aug 26, 2026) + the only pre-existing written motion specs: `wiom-toast` SKILL §11, `wiom-loader` SKILL §2–§3 (Animation ownership), `wiom-progress-indicator` animation-ownership section. Section numbers refer to the DS repo's `origin/main` — the local clone's working tree is stale and numbers its sections differently.

## 1. Principles

1. **Motion states meaning, never decoration.** A transition exists to say "where did this come from / what changed." If removing the motion loses no meaning, remove the motion.
2. **Calm by default.** Wiom users are often mid-task under pressure (customer standing in front of the partner). Motion never adds urgency; nothing pulses, bounces, or celebrates except where a spec says so.
3. **Cheap transforms only.** Budget Tier-3 devices: animate alpha, translate, scale, rotate. Never blur, never `animateContentSize` on long lists, never layout-thrashing animations.
4. **One motif per meaning.** The same meaning (expand, success, loading) always moves the same way, app-wide.
5. **Component-internal motion lives in the component's own skill.** `wiom-toast` §11 (including the toast's enter/exit slide and its 2 s / 8 s / persistent timers), `wiom-loader` §2–§3 (Animation ownership — the internal loops only), and `wiom-progress-indicator` remain authoritative for their components. Where this doctrine restates one of those specs (e.g. the §4 toast row) the restatement is a **non-normative mirror — always cite the component skill, never the mirror**. This doctrine governs everything the component skills don't: pages, sheets, dialogs, overlays, steps, in-screen idioms, and how loading states arrive/resolve (the loader skills spec only the loops themselves).

## 2. Motion tokens

Durations (from shipped usage):

| Token | Value | Use | Evidence |
|---|---|---|---|
| `motion.instant` | 0 ms | Deliberate no-motion (data refresh in place) | schema-driven re-render |
| `motion.micro` | 200 ms | Chevron rotation, icon state, small color/alpha ticks | 11 call sites, `tween(200)` (DrilldownBlock.kt:61 et al.) |
| `motion.surface` | 300 ms | Surface enter/exit (toast, sheet; dialog pending D-2), color crossfades | wiom-toast §11; M3 sheet default; progress color 300 ms |
| `motion.emphasis` | 450–600 ms | Progress fill, draw-on rings, success staging — applies per segment to the dominant stroke; staged sequences may compose emphasis + surface segments (e.g. DeliveryConfirmed ring 450 ms + check 300 ms ≈ 750 ms total) | progress fill 600 ms; DeliveryConfirmedScreen.kt:117-126 |
| `motion.page` | 700 ms today (library default) | Page-to-page cross-fade | nav-compose 2.9.0 default — see D-1 |

Easings:

| Token | Value | Use |
|---|---|---|
| `ease.standard` | `FastOutSlowInEasing` | Default for one-shot tweens (Compose default) |
| `ease.enter` | `LinearOutSlowInEasing` (EaseOut family) | Things arriving |
| `ease.exit` | `FastOutLinearInEasing` (EaseIn family) | Things leaving |
| `ease.linear` | `LinearEasing` | Loops ONLY (loader, shimmer, scan-line) — never one-shot |
| `spring.settle` | `spring(stiffness = StiffnessMediumLow)` | The de-facto enter/exit spring behind every unparameterised `AnimatedVisibility` in the app |

Rule: a motion with no token is a gap — flag it (`M-GAP`), don't inline a new value.

## 3. Page-to-page transitions

**Shipped reality (documented, not chosen):** every one of the ~120 NavHost destinations (21 in AppNavGraph.kt + the feature nav-graph extensions wired into the same NavHost) uses the nav-compose default symmetric cross-fade, `fadeIn/fadeOut(tween(700))`; back-pop is identical; there is no directionality anywhere. The window background is tinted `#FFFAF9FC` specifically so this cross-fade doesn't flash white (themes.xml:3-6) — the one place the app acknowledges its own page motion.

Rules:
- R3.1 Page transitions are **cross-fade only** — no slides, no shared-axis. Rationale: the CSP App is a schema-driven renderer; hierarchy is carried by containers (sheet/dialog vs page), not by directional motion. Cheap on budget devices, and it matches everything shipped.
- R3.2 Back-pop uses the same cross-fade as forward. System back and predictive back inherit it.
- R3.3 Once D-1 locks, NavHost transitions must be **explicit** (tokens passed), never left to a library default — a library upgrade must not silently change the app's page motion again.
- R3.4 Full-screen overlays drawn above the NavHost (e.g. the FPN overlay) enter/exit with a `motion.surface` fade — never instant (G-1 records today's instant mount).

## 4. Surface enter/exit

| Surface | Motion | Authority |
|---|---|---|
| Bottom sheet | Slide up from bottom + scrim fade, ~300 ms `ease.standard` settle (M3 default, now codified as `motion.surface`) | shipped M3 default; wiom-bottomsheet has no motion section (G-4 closes into this row) |
| Dialog | Platform default fade today; target: `motion.micro`–`motion.surface` fade, scrim with it | D-2 |
| Toast | Slide in from bottom 300 ms `EaseOut`, slide out 300 ms `EaseIn`; timers 2 s / 8 s / persistent — **non-normative mirror of wiom-toast §11: always cite §11, never this row** (note §11's EaseOut/EaseIn are different curves from this doctrine's ease.enter/ease.exit tokens — reconciling that is inside D-3's scope) | wiom-toast §11, pending D-3. App's WiomToast.kt uses default springs instead — divergence D-3 |
| Sheet-over-sheet / dialog-over-sheet | Top surface animates per its own row; the surface below does not move | stacking allowed by wiom-dialog §3, motion previously unspecified |

## 5. In-screen idioms (the house style, codified)

- **Expand/collapse** (accordions, drilldowns): chevron rotates 0→180° in `motion.micro` `ease.standard`; body reveals with `AnimatedVisibility` expand/shrink on `spring.settle`. This is the app's most repeated idiom — keep it exactly.
- **Reveal-on-condition** (CTA appears when a gate passes): fade + slide/expand on `spring.settle`. Every reveal MUST define its exit pair — enter-only `AnimatedVisibility` is a defect (shipped examples exist; see G-5).
- **Step change inside one route** (wizard steps that aren't nav destinations): directional `AnimatedContent` — forward: `slideInHorizontally { it/3 } + fadeIn` with `slideOutHorizontally { -it/3 } + fadeOut`, mirrored for back (the shipped BookingCancelConfirmSheet pattern). Today most step swaps are instant — G-2.
- **Value/color state change** (selected, confirmed): `animateColorAsState` on its default spring; numbers do not roll — no counter animation exists outside wiom-progress-indicator's Circular centre-% count-up, which is component-internal (§1.5); adding one elsewhere is a D, not a default.
- **Success motif:** OPEN — two vocabularies shipped (bouncy spring circle+check vs sequential tween ring+check ≈750 ms). One must be canonized: D-4.
- **Loading:** the loops themselves defer to `wiom-loader` §2–§3 (spinner 1 s linear, skeleton shimmer 1.5 s linear sweep, brand loop 1.3 s linear, dots 1 s keyframes) — internal loop animation only. How a loading state *arrives* and how skeleton→content *resolves* is NOT specced anywhere — G-7. App's 1.2 s shimmer diverges from the loader spec — D-5.

## 6. Anti-patterns (hard rules)

- A6.1 No per-screen motion invention. Tokens/idioms above or a flag — never a bespoke duration/easing inline.
- A6.2 No infinite animation on determinate states (from wiom-progress-indicator: fills are caller-driven tweens).
- A6.3 `ease.linear` only in loops; loops only in loaders/scanners — content never loops.
- A6.4 No celebratory motion on money/commit surfaces beyond the canonical success motif; motion never delays showing a receipt or confirmation.
- A6.5 Motion must degrade gracefully when Android's "Remove animations" accessibility setting is on — meaning must survive with all animations off.
- A6.6 No motion on list reorders/feed refreshes by default (`motion.instant` is the schema-driven-renderer default for data changes in place).

## 7. Open decisions & gaps — for human lock (NOT rules)

This table lists the open items known from the Aug 26 audit; it is a living ledger, not a proof of completeness — new shipped counterexamples become new rows.

| ID | Item | Options |
|---|---|---|
| D-1 | Page cross-fade duration: keep shipped 700 ms default vs adopt `motion.surface` 300 ms explicit | Recommend 300 ms explicit (700 ms reads as lag) |
| D-2 | Dialog enter/exit: codify fade duration (micro vs surface) | Recommend `motion.micro` fade in, `motion.micro` out |
| D-3 | Toast: app default-springs vs spec 300 ms EaseOut/EaseIn | Fix app to spec, or amend §11 to `spring.settle` |
| D-4 | Canonical success motif: bouncy spring vs tween sequence | Pick one; the other becomes a defect |
| D-5 | Skeleton shimmer: app 1.2 s default-eased vs loader-spec 1.5 s linear | Align one way |
| G-1 | FPN overlay mounts instantly | Apply R3.4 fade once locked |
| G-2 | In-route wizard steps swap instantly (e.g. 12-step pickup flow) | Apply §5 step-change idiom once locked |
| G-3 | Wallet "ShimmerCard" is static grey blocks, no shimmer | Implement per wiom-loader skeleton or rename |
| G-5 | Enter-only reveals with undesigned exits (gated CTAs) | Add exit pairs per §5 |
| G-6 | WarningDot (WarningDot.kt:37-46) runs an infinite 2 s alpha pulse on a content status dot — violates §1.2 and A6.3 as shipped | Remove the pulse, or carve an explicit SLA-urgency-dot exception into A6.3 |
| G-7 | Loading enter/exit unowned: loader skills spec only the loops; how loading arrives and skeleton→content resolves is unspecified | Propose skeleton→content = `motion.surface` cross-fade; lock or amend |
| G-8 | Figma prototype motion parity (toast §11's "Match Smart Animate" mandate) has no owner in the pipeline | Declare the wiom-figma operator path a consumer of MOTION_SPEC.md for prototype motion, or scope prototypes out of v0.1 |

Closed items ledger: G-4 — bottom-sheet enter/exit motion unspecified in wiom-bottomsheet — CLOSED into the §4 bottom-sheet row (M3 default codified as `motion.surface`).

## 8. Consumption

The **motion-agent** specs motion for design runs from this doctrine: tokens and idioms from §2–§6 are citable rules; §7 items are raised as `M-` flags, never applied. Implementers (`ui-builder`) and reviewers (`design-qa-agent`) cite this file by section; the wiom-figma operator path consumes `MOTION_SPEC.md` for prototype motion parity once G-8 locks. Component-internal motion is cited from the component's own skill (§1.5 precedence) — never from this doctrine's mirrors.
