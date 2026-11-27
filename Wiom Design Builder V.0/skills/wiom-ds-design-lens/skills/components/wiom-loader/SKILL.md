---
name: wiom-loader
description: >
  Wiom Loader — five distinct loaders covering every wait scenario
  in the Wiom apps: inline / page-level spinners (`Spinner`),
  short-wait progress bars (`Linear`), chat typing indicators
  (`Dots`), content placeholders (`Skeleton`), and full-screen
  branded waits (`Brand`). 5 component sets · 20 ship variants
  total (Spinner 9 = 3 sizes × 3 colors · Linear 2 = Indeterminate /
  Determinate · Dots 3 = 3 colors · Skeleton 3 = Line / Card /
  ListItem · Brand 3 = Light / OnBrand / Overlay). Each loader is
  indicator-only — the message text, surface chrome, and tap
  affordance live on the parent. Reference for generating Jetpack
  Compose code with `WiomSpinner` / `WiomLinearProgress` /
  `WiomDots` / `WiomSkeleton` / `WiomBrandLoader` and for
  instancing the Figma component sets via MCP. Use this skill EVERY
  TIME you place a spinner, progress bar, typing indicator,
  skeleton placeholder, splash / brand loader, or any Figma frame
  involving a wait / loading state. Trigger on: loader, spinner,
  progress, loading, skeleton, shimmer, typing dots, splash screen,
  brand loader, instance of 2043:38 / 2048:8 / 2052:17 / 2053:28 /
  2061:26. Pairs with wiom-design-foundations (tokens), wiom-cta
  (Loading state uses Spinner sm), wiom-input-fields (trailing
  Spinner sm during validation), wiom-dialog (Loading dialog
  composes Spinner / Brand), wiom-progress-indicator (long-form
  determinate progress with milestones / KYC / install meters —
  Loader Linear is for short waits), and wiom-compose-layout-rules
  (Modifier discipline).
---

# Wiom Loader — 5 patterns for 5 moments

Built from Figma file `ZPErh7YU7omdbyy2o268Qo` (Wiom DS V2), component sets `2043:38` (Spinner), `2048:8` (Linear), `2052:17` (Dots), `2053:28` (Skeleton), `2061:26` (Brand), and the `wiom-design-foundations` token set.

**5 components · 20 ship variants · indicator-only — parents own the message + surface.**

| Loader | Set | Variants | Use for |
|---|---|---|---|
| `Spinner` | `2043:38` | 9 = 3 sizes × 3 colors | Inline waits in buttons / fields / cards / page-level |
| `Linear` | `2048:8` | 2 = Indeterminate / Determinate | Short progress with a known surface (snackbar-style, top-of-screen) |
| `Dots` | `2052:17` | 3 = 3 colors | Chat typing indicator (assistant / agent composing) |
| `Skeleton` | `2053:28` | 3 = Line / Card / ListItem | Content placeholders when layout is known but data isn't |
| `Brand` | `2061:26` | 3 = Light / OnBrand / Overlay | Full-screen branded waits — splash / blocking critical ops |

Each loader is **indicator-only**: it renders the wait visual and stops. Surrounding chrome — the dialog surface, the snackbar pill, the message text below the spinner, the chat-bubble shell behind the dots — lives on the parent component (`wiom-dialog` / `wiom-toast` / `wiom-cta` / chat host).

> **Linear vs Progress Indicator** — `Loader/Linear` is for **short waits** (≤ 5 s) with no milestones (a thin bar at the top of a snackbar / surface). `wiom-progress-indicator` is for **long-form determinate progress** with milestones, percentage labels, or step counters (KYC steps, upload meter). When in doubt, use the progress-indicator skill.

---

## 1. Figma — instancing the components

5 component sets, instanced separately. Strings are **case-sensitive**.

### Spinner — `2043:38` (9 ship variants)

| `Size` ↓ \ `Color` → | `brand` | `neutral` | `onColor` |
|---|---|---|---|
| `sm` (20 dp) | `2043:5` | `2043:9` | `2043:13` |
| `md` (32 dp) | `2043:16` | `2043:20` | `2043:24` |
| `lg` (48 dp) | `2043:27` | `2043:31` | `2043:35` |

Each variant is a circular spinner: a full-ring **track** (360°, light tone) + a **3/4-ring indicator** (270° arc, strong tone), both at the same inner radius. The `onColor` variants drop the track (white-on-brand reads cleanly without it).

### Linear — `2048:8` (2 ship variants)

| `Type` | Node | Behaviour |
|---|---|---|
| `Indeterminate` | `2048:2` | 40 % fill segment travels left → right at ~ 1.5 s loop · brand colour |
| `Determinate` | `2048:5` | Fill width animates from 0 % → caller's value · brand colour |

Container is 376 × 48 dp · `bg.default` · `radius-medium` (12 dp) · padding `24h × 22v`. Track is 328 × 4 dp · `bg.brand.subtle` · `radius-full`. Fill is `bg.brand` · `radius-full`. The container exists in Figma to show the loader on a card; in code the parent provides the surface — see §3.

### Dots — `2052:17` (3 ship variants)

| `Color` | Node | Use |
|---|---|---|
| `brand` | `2052:2` | Wiom assistant / bot composing — default |
| `neutral` | `2052:7` | Peer / human-agent typing — de-emphasised |
| `onColor` | `2052:12` | Inside a brand-filled chat bubble |

Anatomy: 3 dots (8 dp each, 4 dp gap, uniform opacity) inside a chat bubble (`radius-large 16 dp` with `radius-tiny 4 dp` on the bottom-left tail · padding `space-12` on all sides, Owner decision 27 Nov 2026, same on iOS (D42)).

### Skeleton — `2053:28` (3 ship variants)

| `Type` | Node | Anatomy |
|---|---|---|
| `Line` | `2053:2` | 3 stacked text-line bars (100 / 75 / 50 % of the width × 16 dp · `radius-tiny`) · padding 16 · gap 8 |
| `Card` | `2053:9` | 72 × 72 dp image block + 3 text-line bars (right; 100 / 75 / 50 %) · 328 wide · `radius-large` · no border · gap 16 |
| `ListItem` | `2053:19` | 40 dp avatar circle + 2 text bars (75 / 50 %) + trailing 40 × 16 dp meta · 328 × 64 dp · padding `16h × 12v` · gap 16 |

All placeholder blocks fill `bg.muted` (#E8E4F0).

> Skeleton values aligned with the shipped library and iOS skills, 26 Nov 2026: bars use width fractions (not fixed 280 / 200 / 160), Card has no border, ListItem trailing block is 40 dp, shimmer is a 1.2 s `bg.default` 55 % sweep (`WiomLoader.kt:200-277`, `:532-551`).

### Brand — `2061:26` (3 ship variants)

| `Style` | Node | Background | Wordmark | Infinity | Message |
|---|---|---|---|---|---|
| `Light` | `2061:2` | `bg.default` | `text.brand` | `icon.brand` | `text.subtle` |
| `OnBrand` | `2061:7` | `bg.brand` | `text.onBrand` | `icon.inverse` | `text.onBrand` |
| `Overlay` | `2061:13` | content + `overlay.scrim` (50 %) | (none) | `icon.inverse` | `text.onBrand` |

Frame is 360 × 720 dp (standard Wiom phone canvas) · `radius-xlarge` (24 dp) corners. Infinity glyph is the Wiom wordmark mark (128 × 53 dp · stroke-dash chase animation, see §5). Message is `type.body.md` centered below the mark.

### Code enum ↔ Figma variant string

| Kotlin | Figma value |
|---|---|
| `WiomSpinnerSize.{Sm, Md, Lg}` | `sm` / `md` / `lg` |
| `WiomSpinnerColor.{Brand, Neutral, OnColor}` | `brand` / `neutral` / `onColor` |
| `WiomLinearType.{Indeterminate, Determinate}` | `Indeterminate` / `Determinate` |
| `WiomDotsColor.{Brand, Neutral, OnColor}` | `brand` / `neutral` / `onColor` |
| `WiomSkeletonType.{Line, Card, ListItem}` | `Line` / `Card` / `ListItem` |
| `WiomBrandLoaderStyle.{Light, OnBrand, Overlay}` | `Light` / `OnBrand` / `Overlay` |

---

## 2. Anatomy

### Spinner — circular ring

```
┌─ 32 dp (md) ──┐
│               │       Track:     full 360° ring · stroke 3 dp · bg.brand.subtle
│   ╭───────╮   │       Indicator: 270° arc       · stroke 3 dp · bg.brand
│   │       │   │       Both share the same innerRadius (~ 0.81 of bounding box)
│   ╰───────╯   │       Rotation: clockwise · 1.0 s linear loop
│               │
└───────────────┘
```

| Size | Bounding box | Stroke thickness | innerRadius (% of box) |
|---|---|---|---|
| `Sm` | 20 × 20 dp | 2 dp | 0.80 |
| `Md` | 32 × 32 dp | 3 dp | 0.8125 |
| `Lg` | 48 × 48 dp | 4 dp | 0.833 |

Background is **transparent** at all sizes — the spinner floats on the parent surface. `OnColor` variant drops the track.

### Linear — short progress bar

```
┌───────────── 376 × 48 dp · bg.default · radius-medium ─────────────┐
│  [padding 24h · 22v]                                                │
│   ┌─────────────── track 328 × 4 dp · bg.brand.subtle ──────────┐  │
│   │■■■■■■■■■■■■■■■■■■■■■■■■                                    │  │
│   └────────────────────────────────────────────────────────────┘  │
│      ↑                              ↑
│     fill: bg.brand · radius-full · width = 40% (Indeterminate · animated travel)
│                                          or caller value (Determinate · static)
└────────────────────────────────────────────────────────────────────┘
```

The Figma container is illustrative — in code, the parent (snackbar / inline surface) supplies the surface chrome and the loader contributes only the 4 dp bar.

### Dots — typing indicator

```
┌─ 104 × 32 dp chat bubble · bg.subtle (brand/neutral) · bg.brand (onColor) ─┐
│  [padding 12h · 12v]                                                       │
│       ●  ●  ●        ← 3 dots · 8 dp each · 4 dp gap · uniform opacity     │
╰─                     ← bottom-left corner radius-tiny (4 dp) · tail        │
└─────────────────────────────────────────────────────────────────────────────┘
```

| Slot | Token |
|---|---|
| Bubble fill — Brand / Neutral | `bg.subtle` |
| Bubble fill — OnColor | `bg.brand` |
| Bubble radius | `radius-large` (16 dp) — except bottom-left = `radius-tiny` (4 dp) |
| Bubble padding | 12 h · 12 v (`space-12`) |
| Dot fill — Brand | `bg.brand` |
| Dot fill — Neutral | `text.subtle` |
| Dot fill — OnColor | `icon.inverse` |
| Dot animation | 3-dot bounce — phase-shifted by 150 ms each · `1.0 s` loop |

### Skeleton — content placeholder

```
Type=Line — text block placeholder
┌───── 312 × 96 dp · padding 16 · gap 8 ─────┐
│  ████████████████████████████████          │  100 % × 16 · radius-tiny
│  ██████████████████████                    │  75 % × 16
│  ████████████████                          │  50 % × 16
└─────────────────────────────────────────────┘

Type=Card — image + text
┌───── 328 × 104 dp · radius-large · no border · gap 16 ────────────────────┐
│  ┌──────┐  █████████████████████████████                                  │
│  │ 72×72│  ███████████████████████                                        │
│  │      │  █████████████████                                              │
│  └──────┘                                                                 │
└────────────────────────────────────────────────────────────────────────────┘

Type=ListItem — avatar + text + trailing
┌── 328 × 64 dp · padding 16h · 12v · gap 16 ──────────────────────────────┐
│  (40 dp)  █████████████████████              ████                         │
│  avatar   ████████████████                                                │
└────────────────────────────────────────────────────────────────────────────┘
```

| Slot | Token |
|---|---|
| Text-line bar fill | `bg.muted` (#E8E4F0) · `radius-tiny` (4 dp) |
| Image / avatar block fill | `bg.muted` |
| Image radius | `radius-medium` (12 dp) |
| Avatar radius | `radius-full` |
| Card container fill | `bg.default` · `radius-large` (16 dp) · no border |
| Shimmer animation | `bg.default` highlight at 55 % alpha sweeping over `bg.muted` · 1.2 s linear loop · left → right |

### Brand — full-screen splash / overlay

```
Style=Light                Style=OnBrand                Style=Overlay
┌─ 360×720 ─┐             ┌─ 360×720 ─┐                ┌─ 360×720 ─┐
│ bg.default│             │██bg.brand█│                │▒(content)▒│   overlay.scrim
│           │             │███████████│                │▒(behind)▒▒│   over content
│           │             │███████████│                │▒▒▒▒▒▒▒▒▒▒▒│
│   Wiom    │             │███Wiom████│                │           │
│    ∞      │  → splash   │████∞██████│  → branded     │     ∞     │  → blocking op
│           │             │███████████│     splash     │           │
│ Loading   │             │██Getting██│                │ Processing│
│ your      │             │███things██│                │ payment   │
│ dashboard…│             │███ready…██│                │ …         │
└───────────┘             └───────────┘                └───────────┘
```

| Slot | Light | OnBrand | Overlay |
|---|---|---|---|
| Background | `bg.default` | `bg.brand` | content + `overlay.scrim` (#161021 @ 50 %) |
| Wordmark "Wiom" | `type.heading.xl` · `text.brand` | `type.heading.xl` · `text.onBrand` | (none) |
| Infinity ∞ | 128 × 53 dp · `icon.brand` | 128 × 53 dp · `icon.inverse` | 128 × 53 dp · `icon.inverse` |
| Message | `type.body.md` · `text.subtle` | `type.body.md` · `text.onBrand` | `type.body.md` · `text.onBrand` |
| Frame radius | `radius-xlarge` (24 dp) — only when shown as a sheet · 0 when full-screen | same | same |

---

## 3. Surface contract — loaders are indicator-only

Every Wiom loader **renders the wait indicator and stops**. Message text, surface chrome (cards, snackbars, dialogs), tap targets, and dismiss affordances live on the parent component.

### What this means in code

- **No loader has a `message` parameter.** Pair text by stacking the loader and a `Text` composable in the parent's layout.
- **No loader has a `Modifier.background` / `Modifier.shadow` / `Modifier.border` baked in.** The parent surface owns those (per `wiom-dialog`, `wiom-toast`, `wiom-bottomsheet`, etc.).
- **No loader is tappable.** Loaders are display-only. Dismiss / cancel affordances belong to the surrounding surface (e.g. a `Cancel` CTA in a Loading Dialog).
- **Linear and Dots' Figma containers are illustrative.** In the Figma file, Linear ships inside a 376 × 48 dp `bg.default` card so it's visible on the canvas — but in code the host surface provides the chrome; the loader contributes the 4 dp bar.

### Animation ownership

| Loader | Animation | Owner |
|---|---|---|
| `Spinner` | Continuous clockwise rotation · 1.0 s linear loop | Loader composable (built-in `animateFloatAsState` / `infiniteTransition`) |
| `Linear` Indeterminate | 40 % fill segment travels L → R · 1.5 s loop | Loader composable (built-in) |
| `Linear` Determinate | Fill width animates from previous → caller value | Loader composable (built-in) |
| `Dots` | 3-dot bounce, 150 ms phase shift · 1.0 s loop | Loader composable (built-in) |
| `Skeleton` | `bg.default` 55 % shimmer sweep · 1.2 s loop · L → R | Loader composable (built-in) |
| `Brand` | Stroke-dash chase on the infinity glyph · 25 % visible · 75 % gap · 1.3 s linear loop · clockwise | Lottie `loader_infinity.json` (as shipped in both apps; Spinner Lg only if it fails to load) |

Loop timings (spinner 1.0 s, Linear 1.5 s, Dots 1.0 s with 150 ms stagger, shimmer 1.2 s) stay fixed component values, not motion tokens. **One indeterminate bar:** this loader's `Linear`; the progress package's indeterminate bar is retired (owner decision 27 Nov 2026, same on iOS, D58).

### Brand-loader stroke-dash chase — implementation note

A single 25 %-long stroke segment travels the closed infinity path with no visible restart and no pause at the crossover. In SVG (or the rendered Lottie):

- `<path>` declares `pathLength="100"` — normalises the dash pattern to the actual path length and guarantees a seamless loop.
- `stroke-dasharray: 25 75;` · `stroke-dashoffset: 0;` · animate offset `0 → -100` over `1.3 s linear` infinite.

**The animation file is `loader_infinity.json`** (res/raw in the Android app; the iOS app bundles the same file). Play it with `LottieAnimation(…, iterations = LottieConstants.IterateForever)` at **200 × 200 dp**, as the app does (the file is a 1920 × 1080 canvas with wide margins; never squeeze it to 128 × 53). Fall back to `WiomSpinner.Lg` only if it fails to load. The corrected file loops in 1.3 s and uses brand pink #D9008D: take it from `wiom-design-system-ios/assets/animations/loader_infinity.json` and swap it into the app's `res/raw` (owner decision 27 Nov 2026, same on iOS, D54). Owner decision 27 Nov 2026, same on iOS.

---

## 4. Picking the right loader

For Wiom users on budget Android (low-spec devices, intermittent connectivity, trust-heavy moments), the loader should match the wait's **duration, layout knowledge, outcome certainty,** and **trust weight**:

| Wait | Layout known? | Trust weight | Use |
|---|---|---|---|
| < 1 s · in a button / field / chip | — | Low | **Spinner Sm** (replaces label · `OnColor` on filled / `Brand` on outlined) |
| 1–3 s · section / card / dialog body | No | Low–Mid | **Spinner Md** (centered in the surface) |
| 1–3 s · list / card / content area | **Yes** | Low | **Skeleton** (`ListItem` × N for lists, `Card` for cards, `Line` for text) |
| 1–5 s · top of a snackbar / inline surface | — | Low | **Linear** (`Indeterminate` if no progress signal) |
| Determinate progress with a known % | — | Low | **Linear** (`Determinate`) — for **milestone / KYC / completion-meter** progress, use `wiom-progress-indicator` instead |
| Chat — assistant / agent composing | — | — | **Dots** (`Brand` for assistant, `Neutral` for human agent, `OnColor` inside brand bubble) |
| Cold start / app launch / post-login splash | — | — | **Brand** (`Light` or `OnBrand`) |
| Blocking critical operation > 3 s — payment, KYC upload, plan activation | — | **High (money / identity)** | **Brand Overlay** with a multi-line message (e.g. "Processing your payment…") |
| Outcome-bearing wait — needs Success / Error confirmation | — | High | **Brand Overlay** during wait → **Bottom Sheet Illustration** (Positive / Critical) on completion |

### Don't reach for a loader when

| Moment | Use instead |
|---|---|
| Empty list with no data ever | Empty state illustration (not Skeleton) |
| Form validation error | Field error state (`wiom-input-fields`) |
| Async background sync that's user-invisible | No loader at all — show stale-then-refresh inline |
| Long determinate progress with milestones (KYC steps, install meter) | `wiom-progress-indicator` — Loader Linear has no step counter |
| Non-essential acknowledgment of a finished wait ("Saved") | `wiom-toast` (don't keep a loader past completion) |

---

## 5. Tokens

All tokens are **element-first**. Don't reference raw hex.

### Spinner

| Slot | Brand | Neutral | OnColor |
|---|---|---|---|
| Track (full ring) | `bg.brand.subtle` (#FFE5F6) | `stroke.subtle` (#D7D3E0) | (no track) |
| Indicator (3/4 arc) | `bg.brand` (#D9008D) | `text.subtle` (#5C5570) | `icon.inverse` (#FAF9FC) |
| Background | transparent | transparent | transparent |

### Linear

| Slot | Token |
|---|---|
| Container fill (Figma) | `bg.default` (#FAF9FC) — illustrative; parent surface owns this in code |
| Container radius | `radius-medium` (12 dp) |
| Container padding | 24 h · 22 v |
| Track | 328 × 4 dp · `bg.brand.subtle` · `radius-full` |
| Fill | `bg.brand` · `radius-full` · width = 40 % (Indeterminate, animated) or caller's value (Determinate) |

### Dots

| Slot | Brand | Neutral | OnColor |
|---|---|---|---|
| Bubble fill | `bg.subtle` (#F1EDF7) | `bg.subtle` | `bg.brand` (#D9008D) |
| Bubble radius | `radius-large` 16 dp · bottom-left `radius-tiny` 4 dp | same | same |
| Bubble padding | 12 h · 12 v (`space-12`) | same | same |
<!-- Bubble padding is on the 4-dp grid (12 V, not 10 V). Older drafts said 10 V; corrected during V2 Android rebuild. -->

| Dot fill | `bg.brand` | `text.subtle` | `icon.inverse` |
| Dot size · gap · opacity | 8 dp · 4 dp · 1.0 — uniform | same | same |

### Skeleton

| Slot | Token |
|---|---|
| Text-line bar fill | `bg.muted` (#E8E4F0) |
| Text-line bar radius | `radius-tiny` (4 dp) |
| Image / avatar block fill | `bg.muted` |
| Image block radius | `radius-medium` (12 dp) |
| Avatar block radius | `radius-full` |
| Card container fill | `bg.default` |
| Card container radius | `radius-large` (16 dp) |
| Card container border | none |
| Shimmer | `bg.default` 55 % highlight sweep · 1.2 s linear loop |

### Brand

| Slot | Light | OnBrand | Overlay |
|---|---|---|---|
| Background | `bg.default` | `bg.brand` | content + `overlay.scrim` (#161021 @ 50 %) |
| Wordmark | `type.heading.xl` (32/44 Bold) · `text.brand` | `type.heading.xl` · `text.onBrand` (#FFFFFF) | (none) |
| Infinity glyph | 128 × 53 dp · `icon.brand` | 128 × 53 dp · `icon.inverse` | 128 × 53 dp · `icon.inverse` |
| Message | `type.body.md` (14/20) · `text.subtle` | `type.body.md` · `text.onBrand` | `type.body.md` · `text.onBrand` |
| Frame radius (when sheet-presented) | `radius-xlarge` (24 dp) | same | same |

---

## 6. Universal rules

1. **Loaders are indicator-only.** No `message` parameter, no surface chrome, no tap target, no dismiss. The parent component (dialog / toast / bottom sheet / chat host / button) owns those.
2. **Don't expose `Modifier.size` for Spinner / Dots.** Each variant has one bounding box; resizing distorts the indicator. Use the variant enum.
3. **Match loader to wait shape (per §4).** Layout-known waits → Skeleton; quick inline → Spinner Sm; chat → Dots; full-screen branded → Brand; short progress → Linear; long milestone progress → `wiom-progress-indicator`.
4. **`OnColor` only on dark / brand-filled surfaces.** White spinner on white reads as nothing; `OnColor` exists for filled CTAs, brand bubbles, and the `OnBrand` / `Overlay` Brand loaders.
5. **Brand `Overlay` is for blocking critical ops only.** Payment, KYC upload, plan activation, refund processing — moments where the user must wait for an outcome. Don't use `Overlay` for routine waits; that's `Spinner Md` / `Skeleton`.
6. **Don't keep a loader past completion.** When the wait ends in success, dismiss the loader and route to the outcome surface — `wiom-bottomsheet` Illustration (Positive / Critical) for trust-heavy outcomes, `wiom-toast` for non-essential acknowledgments. Loaders show *that the wait is happening*, not *what happened*.
7. **Skeleton mirrors the post-load layout.** A 3-row `ListItem` skeleton must show 3 rows of approximately the same dimensions as the real list rows. Don't show 5 skeleton rows if 3 is the real result count — that breaks expectation.
8. **Don't pair Spinner with Linear in the same wait.** Pick one indicator per surface; doubling them clutters the visual.
9. **Brand loader is reserved for branded moments.** Cold start / first launch / branded splash / blocking critical ops. Don't use it for routine 1–3 s waits.
10. **Tokens only — element-first.** No raw hex. No legacy `colors.*` namespaces; use `Wiom.bg.brand` / `Wiom.text.subtle` / `Wiom.bg.muted`.

---

## 7. Compose API + code

> _Engineering section — omitted from the design lens. Code ships to engineers in the `wiom-android` plugin (wiom-builder-documents `skills/code-generation/wiom-design-system/`)._

## 8. Recipes

### Button loading state

> _kotlin snippet omitted (design lens)._

### Inline field validation

> _kotlin snippet omitted (design lens)._

### Page-level wait with message

> _kotlin snippet omitted (design lens)._

### Transaction list (Skeleton ListItem × N)

> _kotlin snippet omitted (design lens)._

### Chat — assistant typing

> _kotlin snippet omitted (design lens)._

### Linear progress in a snackbar / inline surface

> _kotlin snippet omitted (design lens)._

### Cold start splash (Brand Light)

> _kotlin snippet omitted (design lens)._

### Blocking critical op — payment processing (Brand Overlay)

> _kotlin snippet omitted (design lens)._

---

## 9. Anti-patterns

(Universal rules in §6 cover the bans. Listed here are extras.)

- ❌ Material `CircularProgressIndicator` / `LinearProgressIndicator` directly — wrong tokens, wrong stroke, no Wiom motion contract.
- ❌ `Modifier.size(…)` to resize a Spinner / Dots indicator — pick a different size variant; the ones that ship are the contract.
- ❌ Adding a `message` parameter inside `WiomSpinner` / `WiomDots` — labels live in the parent's layout.
- ❌ Building Skeleton manually with `Box` + `Modifier.background(Wiom.bg.muted)` — always use `WiomSkeleton(type = …)`; you'll miss the shimmer animation.
- ❌ Skeleton row count that doesn't match the post-load result count — breaks user expectation.
- ❌ `Brand Overlay` for routine 1–3 s waits — use `Spinner Md` / `Skeleton`. Overlay is for blocking critical ops only.
- ❌ Keeping the loader visible past completion ("It's done but the spinner is still spinning") — dismiss + route to the outcome surface.
- ❌ Pairing Linear and Spinner on the same surface — pick one indicator.
- ❌ White spinner on white background (`OnColor` on `bg.default`) — `OnColor` is for dark / brand-filled surfaces only.
- ❌ Using Loader Linear for milestone progress (KYC steps, install meter) — use `wiom-progress-indicator`.

---

## 10. Figma traceability

File: `ZPErh7YU7omdbyy2o268Qo`. Loader canvas: `3069:6033` (Section 1).
Re-pull `get_variable_defs` on each component set if foundations token names ever change.

| Node | Component / variant |
|---|---|
| `2043:38` | Spinner component set — 9 ship variants |
| `2043:5 / :9 / :13` | Spinner · `sm` × `brand / neutral / onColor` |
| `2043:16 / :20 / :24` | Spinner · `md` × `brand / neutral / onColor` |
| `2043:27 / :31 / :35` | Spinner · `lg` × `brand / neutral / onColor` |
| `2048:8` | Linear component set — 2 ship variants |
| `2048:2 / :5` | Linear · `Indeterminate` / `Determinate` |
| `2052:17` | Dots component set — 3 ship variants |
| `2052:2 / :7 / :12` | Dots · `brand` / `neutral` / `onColor` |
| `2053:28` | Skeleton component set — 3 ship variants |
| `2053:2 / :9 / :19` | Skeleton · `Line` / `Card` / `ListItem` |
| `2061:26` | Brand component set — 3 ship variants |
| `2061:2 / :7 / :13` | Brand · `Light` / `OnBrand` / `Overlay` |
| `2068:48` | Infinity glyph (BOOLEAN_OPERATION Union, 22 × 9 base; 128 × 53 in Brand) |

**Description-vs-ship discrepancies** — if a stale doc says otherwise, trust ship values:

- The ship has **5 component sets · 20 variants total** (Spinner 9 + Linear 2 + Dots 3 + Skeleton 3 + Brand 3). Older skill drafts described a `Loader/Status` set ("Wait → Success → Error") with TBD node IDs — that set was aspirational and **never shipped**. Outcome confirmation is now owned by **`wiom-bottomsheet` Illustration** (Positive / Critical tone) — the loader runs during the wait, the bottom sheet renders the outcome.
- **Linear is NOT deprecated.** Older drafts marked it "deprecated; use Status." The V2 ship has Linear alive with two variants — `Indeterminate` and `Determinate`. Use it for short waits with no milestones; for KYC / install / milestone progress use `wiom-progress-indicator`.
- **Brand-loader animation is `loader_infinity.json`** (Lottie, as shipped in both apps). `WiomSpinner.Lg` is only the load-failure fallback. The Figma frame shows the static infinity glyph; motion is documented in §3.
- **`Loader/Linear` ships inside a 376 × 48 dp `bg.default` card** in the Figma file — that's illustrative only. In code the parent surface (snackbar / inline strip) provides the chrome; the loader contributes the 4 dp bar via `WiomLinearProgress`.

---

## See also

- `wiom-design-foundations` — token source. Especially: `bg.brand` / `bg.brand.subtle` / `bg.muted` / `bg.subtle` / `bg.default` / `overlay.scrim`, `text.subtle` / `text.brand` / `text.onBrand`, `icon.brand` / `icon.inverse`, `stroke.subtle`, `radius-tiny` / `radius-medium` / `radius-large` / `radius-xlarge` / `radius-full`, `type.heading.xl` / `type.body.md`.
- `wiom-cta` — `Loading` state composes `WiomSpinner.Sm` (`OnColor` on Primary fills, `Brand` on Secondary / Tertiary outlines).
- `wiom-input-fields` — `WiomSpinner.Sm` in the trailing slot during async validation.
- `wiom-dialog` — Loading dialog type composes `WiomSpinner.Md` or `WiomBrandLoader.Light` as its body.
- `wiom-bottomsheet` — outcome surface that takes over from a loader at completion (Illustration · Positive / Critical for trust-heavy moments).
- `wiom-toast` — non-essential post-wait acknowledgment. Don't keep a loader running past the wait — dismiss and toast (or sheet, for money moments).
- `wiom-progress-indicator` — long-form determinate progress with milestones, percentage labels, or step counters. Loader Linear is for short, simple waits; the progress-indicator skill is for KYC / install meters / multi-stage completion.
- `wiom-compose-layout-rules` — Modifier discipline; `infiniteRepeatable` for animation; no `Modifier.size` overrides on Spinner / Dots.
