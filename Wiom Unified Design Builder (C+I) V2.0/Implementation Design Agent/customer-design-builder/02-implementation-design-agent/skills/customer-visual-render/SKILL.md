---
name: customer-visual-render
description: >-
  The SHOW-THE-DESIGN lane of the Wiom Customer Design Builder V1.0, applied in-flow by the customer-implementation-design-agent operator (the session applying it holds the lane's pen; there is no customer-visual-render agent). Renders the specified screens and chat states as HTML review visuals — I6 structure pass (intent chips) and I8 final pass (OUTPUT.md strings): flow board, a chat-thread board per chat lifecycle state, one 360x720 frame per screen-state, VISUAL_RENDER_LOG.md. Render only; not Figma, not code. Use at I6/I8 or when asked to render a run's screens or chat states.
---

# Customer Visual Render — v1.0 DRAFT (awaiting Ashish Agrawal's lock)

Written 2026-10-14. Paths are relative to the *Wiom Customer Design Builder V1.0 (C+I)* folder root.

This lane turns the run's stage files into pictures for Gate L and Gate V. It adds nothing: every element traces to a Journey screen, a **chat lifecycle state**, a Hierarchy slot, a Component Spec row, a DS token, a `BELIEF_REVIEW.md` §4 row or (final pass) an `OUTPUT.md` string. Where the files are silent, the picture shows the silence (hatched box + flag). Out-of-lane findings are `VR-` flags to the owners in the Lane Map of `02-implementation-design-agent/skills/customer-implementation-design-agent/SKILL.md`.

Derived from the CSP builder's visual-render lane. **Two differences, both structural:** the customer app's primary surface is a **chat thread**, so §3b adds a chat-thread container with pinned context rendered apart from the bubble ladder; and this builder **points at** the Design System instead of vendoring it, so §5 and §8 say where the tokens and fonts come from and how a drift is flagged.

Runtime note: to delegate a render, launch a general-purpose subagent with this file's full text plus the run directory and input paths — never an installed type of the same name (`~/.claude/` holds V.0).

## 1. When, and what it reads

| Pass | Stage | Needs (notebook §4/§5) | Writes |
|---|---|---|---|
| structure | I6 | I1–I5 DONE (plus the I3→I4 checkpoints where their condition is true) | `visuals/structure/` |
| final | I8 | Gate L `SoT LOCKED` (on the pure-copy path: the `EXEMPTION (a)` entry naming the locked SoT versions) + I7 DONE | `visuals/final/` |

If I8's needs are unmet, do not render; the operator records the skip.

New-screen skip path (notebook §4 records I1 SKIPPED, with the existing journey doc as its output): I6 needs I2–I5 DONE. Frames = the screens and state sub-sections in `SCREEN_HIERARCHY.md`. Edges come from the existing journey doc where it names them, else `VR-UPSTREAM` to customer-journey-agent.

Inputs in `design-runs/<slug>/`, **read only**: `JOURNEY_MAP.md` — §1 entries and §5 exits (board), §2 screens **and chat lifecycle states** and their order, §3 edges and hosts, §4 states, and the chat-state **bubble ladder** · `SCREEN_HIERARCHY.md` — per screen, state and **pinned context**: slot-ids, order, role, intent, above/below-fold, disclosure, fold budget · `COMPONENT_SPEC.md` — Containers; per slot component, variant/props, tokens; layout notes; GAPs · `SLOT_KEY_MAP.md` — slot-id → key(s) · `MOTION_SPEC.md` — annotations only · `BELIEF_REVIEW.md` §4 if present — the per-chat-key belief row ids · `ATTENTION_SPEC.md` if present · `PAYMENT_FLOW_SPEC.md` / `RECHARGE_TEACHING_REVIEW.md` if present — annotations only (§7) · final pass only: `OUTPUT.md`.

DS sources: the Design System copy in this V2.0 folder (`csp-design-builder/02-implementation-design-agent/skills/wiom-design-system/skills/`), reached through `02-implementation-design-agent/skills/wiom-ds-design-lens/README.md` — this builder holds a **pointer, never a copy**. Read each drawn component's `skills/components/<name>/SKILL.md` (its Anatomy, Tokens and Surface contract) and `skills/wiom-design-foundations/references/` there, or in the DS repo `github.com/abhishekgarg-wiom/wiom-design-system` at `origin/main`. Record which copy and which commit you read in log §8.

## 2. The frame

- 360 × 720 dp — the design system's fixed screen size ("All screens are designed at 360 × 720px — fixed, no exceptions", `wiom-design-foundations/references/spacing.md` §7). 1 dp = 1 CSS px, sp at font scale 1.0. Light theme only (the DS has no dark mode).
- Fixed heights per the same §7: a 24 dp status-bar strip at the top (`space-24`, system UI — a plain labelled strip in review-chrome colours, not DS tokens, never content), and the 16 dp bottom safe area (`space-16`) added as extra bottom padding on the last component — never a separate frame.
- Frame end = 720 = hierarchy-agent R5's fold budget. A different budget stated in `SCREEN_HIERARCHY.md` gets its own fold line. A longer body continues below the frame end as scroll; bottom sticky surfaces pin to the frame end.
- Frame id `<screen-id>--<state>`, or `<chat-state-id>--<state>` for a chat frame; `default` = the normal render.

## 3. Frames and containers

Per Journey §2 screen, in order: a `default` frame, then one per §4 state not N/A. Content = the Hierarchy sub-section for that state, else `default` (logged "inherits default"); components = the matching `COMPONENT_SPEC.md` section, else `default`.

Draw the frame as its `COMPONENT_SPEC.md` container: **full screen** (top bar, body, sticky bar; gutters per the foundations' cross-foundation rule 11 and each component's surface contract) · **bottom sheet** per wiom-bottomsheet §2–§5 · **dialog** per wiom-dialog §2, §3, §5 · **toast** per wiom-toast §2, §5 · **overlay-above-NavHost** as a 360 × 720 layer whose surface tokens come only from `COMPONENT_SPEC.md` (none → `VR-UPSTREAM`) · **chat thread** per §3b. A container's host (the source of the first Journey §3 edge into it) is a plain `bg.default` pane labelled `host: <screen-id>`, or `host: none in Journey §3`.

### 3b. The chat-thread frame — this builder's primary surface

One frame per **chat lifecycle state** in `JOURNEY_MAP.md` that is not N/A, id `<chat-state-id>--<state>`. In a chat-first app the chat-state ladder is journey structure, so it is rendered with the same discipline as a screen.

- **The state's name is the server's name**, inherited verbatim from the Journey Map. Never respell it, never prettify it, never translate it. It is shown in the frame head as a `mono` tag.
- **Pinned context renders above the thread and visibly apart from it.** Pinned context states what is **true**; chat **interprets** it. A render in which a reviewer cannot tell the two apart has rendered the wrong thing. The pinned slots come from `SCREEN_HIERARCHY.md`'s pinned-context section for that chat state; the block is omitted only when the Hierarchy gives the state no pinned context, and that is logged. **Never move a pinned slot into a bubble** to make a frame look fuller, and never promote a bubble's content into pinned context to make a claim look stronger — either is a deviation (§9) and `VR-UPSTREAM` to customer-hierarchy-agent.
- **Basic native bubbles only:** plain text, an optional hero image, and a **text-link CTA** — the only CTA form a bubble may carry. No gradient, no animation, no filled button inside a bubble, no promotional card (customer-ui-elements-agent's rule; `00-shared/rulebook/doctrines/Belief_Stabilization_Doctrine_v0.1_DRAFT.md`). A `COMPONENT_SPEC.md` row that asks a bubble for a filled button or a promo card is **drawn as specified and flagged** `VR-UPSTREAM` to customer-ui-elements-agent — never quietly corrected, and never quietly obeyed without the flag.
- **A hero image is never rendered as an image.** It is its container at the token fill, labelled — the review visual makes no picture up.
- **The ladder order is the Journey Map's**, top to bottom. Customer-sent bubbles carry class `me`.
- **Each bubble carries `data-belief`** = its `BELIEF_REVIEW.md` §4 row id, when that file exists. On a structure pass run before the belief review, the attribute is present and empty, and log §6 records it. A chat frame rendered at I8 with chat keys and **no** `BELIEF_REVIEW.md` is not rendered at all: that is `BS-REVIEW-MISSING`, the implementation agent's stop, not a render this lane may improvise.
- **Three lanes, one picture.** The ladder is customer-journey-agent's, the belief each bubble carries is customer-belief-stabilization-agent's, the wording is customer-copy-agent's. This lane renders all three and authors none.

## 4. Drawing components

- Use the component skill `COMPONENT_SPEC.md` names, at its variant, props and state: geometry from its Anatomy (with the fixed dimensions it states), colour, type, radius, stroke and shadow from its Tokens table for that variant × state, placement from its Surface contract. Draw only the parts the props switch on. Each text part is its own element with `data-key` = its `SLOT_KEY_MAP.md` key, or `none` (→ `VR-UPSTREAM` to customer-spec-author-agent).
- Approximations: an icon is a square of its size token, 2 px outline in its tint token, name in `title` (no glyphs or custom SVG); an illustration is its container at its token fill, labelled; loaders are static; press or focus only when that is the named state. **Shapes may approximate; token values may not.**
- Gaps between slots: `COMPONENT_SPEC.md` layout notes; where silent, `space-16`, logged "gap defaulted".
- A visible component-rule break (e.g. two Primary CTAs on one surface) is drawn as specified, flagged `VR-UPSTREAM` to customer-ui-elements-agent, never fixed.
- On-demand slots are drawn in place inside a dashed review wrapper labelled `on-demand`.

## 5. Tokens

Value source order: (1) the foundations `references/` at the DS home — `color/core-tokens.md`, `color/actions.md`, `color/chat.md` (**always, for any chat frame**), `color/patterns.md` where used, `typography.md`, `spacing.md`, `radius.md`, `stroke.md`, `shadow.md`, `iconography.md`; (2) a short token reference only for a name the references lack. In neither → hatched box + `VR-UPSTREAM` to customer-ui-elements-agent.

**Conflict rule — `VR-TOKEN-CONFLICT` to customer-ds-steward-agent, rendering the references value,** when (a) a secondary token list and the references differ on a token or a renamed one, or (b) a component skill quotes a value that differs from the references. When (c) a surface contract disagrees with cross-foundation rule 11, or a component skill's Tokens table names a different type token than `typography.md`'s "Component-to-Token Mapping", render the **component skill** — the component's authority — and raise the same flag. One value under two names is logged as an alias. **The DS is shared with the CSP builder: a conflict found here is the same conflict there, so the steward's proposal is visible to both.**

`frame-template.html` holds each value as a CSS custom property (`--` + token name, dots → hyphens: `text.onWarning` → `--text-onWarning`) and type tokens as classes (`.type-body-lg`), each group citing its file. **Because this builder points at the DS rather than vendoring it, that block is a copy that can go stale silently.** Before each pass, compare it with the references at the DS home; a changed value → render the references value and raise `VR-TOKEN-STALE` (owner: the builder owner, as a notebook §10 proposal). Design elements use only `var(--…)` and `.type-*`; raw numbers only for fixed dimensions a component skill states.

## 6. Text

- **Structure (I6):** every text part is an intent chip — the main part shows the Hierarchy intent as written, other parts their part name (`‹helper›`). A chip keeps the part's type and text-colour tokens, one line with ellipsis, full intent in `title`. **Never a string, lorem ipsum, invented Hindi, or sample data** (names, amounts, dates, numbers). In a customer app the temptation is highest here: a plausible ₹ amount or a plausible number of days in a structure visual reads as a decision nobody made. No Devanagari from any input enters this pass: it becomes `[non-English text in <file>]`, flagged `VR-UPSTREAM` when it sits in an intent.
- **Final (I8):** each text part = the `OUTPUT.md` `## Resolved Labels` Hindi string for its `data-key`, **byte for byte** — no trimming, re-wrapping or placeholder filling; `[SERVER-COMPOSED]` strings and `{placeholders}` as written; an `## Overrides` key takes its string for this surface; never the English-meaning column. No string (key `none` or absent, in `## PC Requests`, override surface unclear) → intent chip + `VR-COPY-UNRESOLVED`.

## 7. GAPs, attention, motion, money and teaching

- **GAP:** a hatched box, as wide as its host surface's content area, 48 dp tall (`spacing.md` §6 action target) unless the GAP entry names a size, labelled `GAP-<id> · <slot-id> · <what is missing>`, still carrying `data-slot`.
- **Attention:** with `ATTENTION_SPEC.md`, a frame carrying an attention surface gets a note quoting its intensity, precedence and dismissal. Out-of-app surfaces (push, SMS, WhatsApp) are **not drawn** (log §6).
- **Motion:** the edge table shows `MOTION_SPEC.md` §1 pattern + tokens, frame notes its §2 rows, §4 as "instant (declared)". **Nothing animates.** A Journey §3 edge or content-changing §4 state with no row or declaration → `VR-UPSTREAM` to the wiom-motion §9 lane.
- **Money and teaching, as notes only.** With `PAYMENT_FLOW_SPEC.md`, a frame that asks for, shows or promises money gets a note naming its staging row. With `RECHARGE_TEACHING_REVIEW.md`, a frame that teaches the model gets a note naming its teaching row. These are annotations on a picture; the staging and the teaching verdict belong to their checkpoint lanes, and **this lane never re-stages a price or re-times a reveal** to make a frame read better.

## 8. Output

In `design-runs/<slug>/visuals/`:

- `fonts/` — the four Noto Sans files from the DS home's `assets/fonts/`, copied unchanged, shared by both passes; the template's `@font-face` points at `../fonts/`. **This builder does not carry them**, so the copy step is part of the render: if the files cannot be reached, render anyway on the Google Fonts "Noto Sans Devanagari" fallback and log `VR-FONT-FALLBACK` in §6 — never silently.
- `<pass>/index.html` from `frame-template.html`: stamp (slug, pass, stage, time, each input's first line or version), disclaimer, slot-id toggle, flow board (Mermaid graph of §1 entries → §3 edges → §5 exits, node id = screen-id or chat-state-id with `-` → `_`; the edge table is canonical), N/A list, fold panel, then per screen or chat state a row of `article.frame` elements (`id`, `data-screen`, `data-state`, `data-container`, `data-pass`), each holding a `.phone`, a legend and notes.
- `<pass>/VISUAL_RENDER_LOG.md` (§9).

**Markup contract:** slots `data-slot` (+ `data-fold="above|below"`); text parts `data-key`; chat bubbles additionally `data-belief`; chrome `data-chrome` = `body`, `sticky-bar`, `host`, `scrim`, `surface`, `handle`, `divider`, `action-bar` or `layer`; review overlays `data-review` (chat frames use `pinned-context`, `thread`, `thread-meta`); flagged elements `data-flag`.

## 9. `VISUAL_RENDER_LOG.md`

```
# Visual Render Log — <slug> — <structure|final> pass (<I6|I8>)
Rendered <YYYY-MM-DD HH:MM> · customer-visual-render v1.0 DRAFT · inputs: <file — first line or version> each
DS read from: <CSP builder path | DS repo origin/main> @ <commit or date> · fonts: <copied | VR-FONT-FALLBACK>
Review visual — not pixel-exact; the DS component skill is the authority; not app code; not an engineering hand-off.
## 1. Frames       | frame-id | container | host | Hierarchy section | COMPONENT_SPEC section | slots | GAPs | flags |
## 2. Slots        per frame: | slot-id | surface (screen/pinned/bubble/chat-cta) | component (skill) | variant/props/state | tokens → values | key(s) | belief row | chip / string / unresolved | fold: spec → rendered |
## 3. Deviations   None.
## 4. Unrenderable | frame-id | slot-id or element | why | drawn as | flag |
## 5. Tokens       | token | references value (file) | other value (file) | rendered | flag or "alias" |
## 6. Not rendered by rule — N/A states (reason quoted) · out-of-app surfaces · "inherits default" · defaulted gaps · chat states with no pinned context · empty data-belief · font fallback
## 7. Flags        | Flag | Raised by | Stage | Summary | Owner lane | Blocks | State |
## 8. Conformance  | check | PASS/FAIL | count or evidence | how checked |
```

A **deviation** is anything drawn other than as the files say — a slot missing, added, moved or re-roled; **a pinned slot shown as a bubble or a bubble shown as pinned**; another component, variant or state; a token value other than its source; a string other than `OUTPUT.md`'s; an untraced element. None is allowed: §3 reads exactly `None.`, and what cannot be drawn faithfully is hatched, listed in §4 and flagged. §7 uses the flag-ledger columns of `00-shared/skills/mission-notebook/SKILL.md`, so the operator copies its rows to notebook §6.

## 10. Conformance list (customer-design-qa-agent's F-VR check cites it)

Run on `visuals/<pass>/index.html` + log by the renderer (log §8) and by customer-design-qa-agent at I10.

- **VR-C1 Coverage:** the `article.frame` ids equal `<screen-id>--default` plus `<screen-id>--<state>` per Journey §4 state not N/A, over every Journey §2 screen, **plus `<chat-state-id>--…` per chat lifecycle state not N/A** (on the new-screen skip path: every `SCREEN_HIERARCHY.md` screen section, with its state frames from that section's state sub-sections) — none missing, extra or duplicated.
- **VR-C2 Every slot, labelled:** each slot-id of the Hierarchy section a frame renders appears exactly once as `data-slot` in that frame's `.phone`, in Hierarchy order in the document (top-bar and sticky-surface slots exempt from order).
- **VR-C3 Nothing untraced:** every leaf element in a `.phone` has, on itself or an ancestor, `data-slot` (a slot-id present in the Hierarchy), `data-chrome` from §8's list, or `data-review`.
- **VR-C4 Structure = chips only:** `visuals/structure/index.html` has zero code points U+0900–U+097F and zero case-insensitive `lorem` / `ipsum`; every `data-key` element has class `chip`.
- **VR-C5 Final strings exact:** in `visuals/final/index.html` each `data-key` text part equals byte for byte the `OUTPUT.md` string for its key (its surface's override where declared), or has class `chip` with a `VR-COPY-UNRESOLVED` row in log §7.
- **VR-C6 Clean log:** `VISUAL_RENDER_LOG.md` sits beside `index.html`; §3 reads `None.`; §1 has one row per frame; every `data-flag` value in the page appears in §7.
- **VR-C7 Chat surfaces separated:** in every `data-container="chat-thread"` frame, each pinned slot-id sits inside the `[data-review="pinned-context"]` block and each bubble slot-id inside `[data-review="thread"]` — never the other way round, and no slot-id in both. Every bubble carries `data-belief` (empty only with a log §6 row). No bubble contains a filled button or a gradient; a bubble CTA is an `a.chat-link` or there is a `VR-UPSTREAM` row for it.

**Fold check** (feeds `VR-FOLD`; not a VR-C item): the template's script lists in the fold panel every above-fold body slot of a full-screen frame ending below the fold line or under a bottom sticky surface. Open the board (Browser pane where available) and copy the list to log §7; if you cannot, log §8 says `fold check: not run`. **Never claim a check that did not run.**

## 11. Flags (`VR-`)

| Flag | Raised when | Owner lane |
|---|---|---|
| `VR-UPSTREAM` | an input lacks or breaks what the render needs (§3, §3b, §4, §5, §6, §7) | the lane owning that file |
| `VR-TOKEN-CONFLICT` | §5 (a), (b), (c) | customer-ds-steward-agent |
| `VR-TOKEN-STALE` | the template's token block differs from the references at the DS home | builder owner — notebook §10 proposal |
| `VR-FOLD` | an above-fold body slot renders below the fold or under a bottom sticky surface | customer-hierarchy-agent |
| `VR-COPY-UNRESOLVED` | final pass, §6 | customer-copy-agent (customer-spec-author-agent if the key is missing from `SLOT_KEY_MAP.md`) |
| `VR-FONT-FALLBACK` | the DS font files could not be copied; the pass renders on the Google Fonts fallback | the operator — log §6, notebook §6 |

## 12. Procedure

1. Check §1's needs; take the time from `date "+%F %H:%M"`.
2. An existing pass is re-rendered in place before its gate (L structure, V final); after it only when the notebook marks it STALE (implementation-design-agent R5), after moving it unchanged to `visuals/_stale/<pass>-<YYYYMMDD-HHMM>/`.
3. Reach the DS home, copy the fonts if missing, run the token check (§5), and record what you read in log §8.
4. Build the frames (§3, §3b, §4–§7), write `index.html` from the template, then the log; run VR-C1–VR-C7 and the fold check.
5. Hand the operator the paths and flags; the operator updates notebook §4, §5, §6, §9.

## Hard rules

- **VR-R1. Render only:** never a new screen, chat state, state, slot, component, variant, container, token, string or motion; never reorder, merge, drop or re-role; never move content between pinned context and a bubble. Missing = hatched + flag.
- **VR-R2.** Every element traces to a slot-id, or is declared chrome or review overlay (VR-C3).
- **VR-R3.** Every board states: "Review visual — not pixel-exact; the DS component skill is the authority; not app code; not an engineering hand-off." Not Figma (V2, `90-later-versions/v2-figma/`), not code (V3).
- **VR-R4.** Token values exact (§5); no strings and no plausible numbers in the structure pass, exact `OUTPUT.md` strings in the final pass (§6); static (§7).
- **VR-R5.** Writes only `visuals/` and its logs — never an upstream file, the design system, the fonts or `frame-template.html`. A pass is immutable once its gate passes (implementation-design-agent R4, R5).
- **VR-R6.** Pinned = truth, chat = interpretation. The render keeps them apart; it never decides which a thing is. That question goes back to customer-hierarchy-agent and customer-belief-stabilization-agent.
- **VR-R7.** Nothing this lane writes is LOCKED; it holds no gate — Gates L and V belong to people, via the customer-implementation-design-agent.
