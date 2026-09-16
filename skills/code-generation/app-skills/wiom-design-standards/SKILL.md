---
name: wiom-design-standards
description: Wiom's design system for the CSP App — design tokens (colors, typography, spacing, radius), component appearance rules, brand guardrails, and accessibility requirements for budget Android in sunlight. Load alongside any UI, Compose, or Figma work. Use when building or reviewing a screen, picking a color/type/spacing value, implementing a Figma design, or asking "what should this look like".
allowed-tools: Read, Write, Edit, Bash, Glob, Grep
---

# Wiom Design Standards

The design half of building a screen. The tech skills (`android-generating-ui`, `android-rendering`,
`android-creating-screens`) own *how* to build; this skill owns *what it looks like*.

**Load this alongside:**

| Doing | Also load |
|---|---|
| Building a composable or screen | `android-generating-ui` |
| Implementing a Figma design | `figma-design-to-code` (hard prerequisite before `get_design_context`) |
| Building a task/wallet/queue surface | `android-rendering` |
| A Tier 3 screen with no design source | `android-creating-screens` |

---

## The one rule

**Never write a raw value in UI code.** No hex colors, no `.sp` font sizes, no `N.dp` spacing or
radius. Always a named token.

```kotlin
// ❌ NEVER
Text(color = Color(0xFF161021), fontSize = 16.sp)
Column(Modifier.padding(16.dp))
RoundedCornerShape(16.dp)

// ✅ ALWAYS
Text(color = WiomColors.textPrimary, style = WiomTextStyle.body)
Column(Modifier.padding(WiomSpacing.lg))
RoundedCornerShape(WiomRadius.large)
```

Exception: `1.dp` borders.

**Source of truth:** `core/common/src/main/java/com/wiom/csp/core/common/theme/WiomTokens.kt`.
If a token name is not in that file, the code does not compile. Verified by
`tools/verify-skills.sh` check 6.

---

## Token Assignment Rule (MANDATORY)

Before assigning any typography, color, or spacing to a composable — **look it up, don't decide**:

1. Check Component Registry §1 (tokens) for the exact token
2. Check the drilldown visual hierarchy table (Assurance Strip spec §4) for the level:

| Level | Use | Color |
|---|---|---|
| Section header → H1 | `WiomTextStyle.batchCount` (16sp/700) | `WiomColors.textPrimary` |
| Primary value → V1 | `WiomTextStyle.body` (14sp/400) | `WiomColors.textPrimary` |
| Context / threshold → V2 | `WiomTextStyle.bodySmall` (12sp/400) | `WiomColors.textSecondary` |
| Gap / hint → V3 | `WiomTextStyle.bodySmall` (12sp/400) | a state colour (`statePositive` / `stateNegative` / `textWarning`) or `textHint` |

3. **Never invent a style.** If no token fits, flag it as a spec gap — ask the user.

**Why this exists:** an agent used `cardIdentity` (14sp/600) + `textSecondary` for section headers
instead of the defined H1 token `batchCount` (16sp/700) + `textPrimary`. The hierarchy table was
clear; the agent invented a style instead of looking it up.

---

## Color Tokens

### Text
| Token | When to use |
|-------|------------|
| `WiomColors.textPrimary` | Primary body, headings |
| `WiomColors.textSecondary` | Subtitles, metadata |
| `WiomColors.textHint` | Placeholders, disabled text. Decorative only — never critical info |
| `WiomColors.statePositive` | Success messages |
| `WiomColors.stateNegative` | Error messages |
| `WiomColors.textWarning` | Warning text on a light background |
| `WiomColors.textOnWarning` | Text sitting on a warning-tinted surface |
| `WiomColors.textInverse` | Text on dark backgrounds |
| `WiomColors.textOnBrand` | Text on a brand/CTA background |

### Background
| Token | When to use |
|-------|------------|
| `WiomColors.bgScreen` | Screen background (`Scaffold containerColor`) |
| `WiomColors.bgSurface` | Cards, sheets |
| `WiomColors.bgNeutralSec` | Secondary sections (one step darker, makes white cards pop) |
| `WiomColors.bgSecondary` | Tertiary backgrounds |
| `WiomColors.bgBrandTint` | Brand-tinted areas |
| `WiomColors.brandSelection` | Selected item background |
| `WiomColors.bgPositive` | Success light container |
| `WiomColors.bgNegative` | Error light container |
| `WiomColors.bgWarning` / `bgWarningPri` | Warning light container |
| `WiomColors.bgInfo` | Informational container |
| `WiomColors.bgDisabled` | Disabled state |
| `WiomColors.dialogBg` | Bottom sheets / action sheets |

### Action / CTA
| Token | When to use |
|-------|------------|
| `WiomColors.brandPrimary` | Primary button background; also inline text links |
| `WiomColors.textOnBrand` | Primary button text |
| `WiomColors.brandPrimaryPressed` | Primary CTA pressed state |
| `WiomColors.brandTint` | Secondary button background |
| `WiomColors.brandPrimary` | Secondary button text (brand on tint) |

### Border / Stroke
| Token | When to use |
|-------|------------|
| `WiomColors.strokePrimary` | Default card border, dividers |
| `WiomColors.strokeSecondary` | Alternative borders, disabled |
| `WiomColors.strokeFocus` | Focused input border |
| `WiomColors.strokeBrand` | Selected/active border |
| `WiomColors.strokeCritical` | Error border |
| `WiomColors.inputFieldBorder` | Input field default border |

---

## Typography

| UI Element | Style |
|------------|-------|
| Screen / AppBar title | `WiomTextStyle.headerTitle` |
| Section heading (large / small) | `WiomTextStyle.headingLg` / `headingSm` |
| Card title / identity line | `WiomTextStyle.cardIdentity` |
| Title (small / large) | `WiomTextStyle.titleSm` / `titleLg` |
| Button text | `WiomTextStyle.cta` / `ctaSecondary` |
| Body paragraph | `WiomTextStyle.body` |
| Description / subtitle | `WiomTextStyle.bodySmall` |
| Body (medium / large) | `WiomTextStyle.bodyMd` / `bodyLg` |
| Label | `WiomTextStyle.labelMd` / `labelSm` |
| Small caption / metadata | `WiomTextStyle.metaXs` |
| Chip value / label / state | `WiomTextStyle.chipValue` / `chipLabel` / `chipState` |
| Price / amount (hero) | `WiomTextStyle.heroAmount` |
| Timer text | `WiomTextStyle.reasonTimer` / `reasonTimerOverdue` |
| Banner / batch / menu | `WiomTextStyle.bannerText` / `batchCount` / `batchRow` / `menuItem` |

Most-used here: `bodySmall` (452), `body` (354), `titleSm` (134), `bodyMd` (113), `bodyLg` (112),
`cardIdentity` (107). Prefer these before reaching for a rarer style.

Weights, sizes, and line heights live in `WiomTokens.kt` — read them there rather than duplicating
values, so the two cannot drift.

**Typography rules** (Brand Guardrails):
- Noto Sans Devanagari only. No web fonts, no custom fonts — APK size matters on 16GB devices.
- Hindi is always primary. English is a fallback shown only if the Hindi string is missing.
- **No ALL CAPS in Hindi** — Devanagari has no uppercase, and ALL CAPS English CTAs read as
  aggressive. Sentence case: "Claim" / "स्वीकार करें".
- 3 weights only: 400 Regular, 600 SemiBold, 700 Bold. No 300, no 500, no 800/900.
- No italic, no underline (except links), no strikethrough, no extra letter-spacing.

---

## Spacing

| Constant | Value | Use For |
|----------|-------|---------|
| `WiomSpacing.xxs` | 4dp | Tightest gap (2dp is illegal — promoted to 4) |
| `WiomSpacing.xs` | 4dp | Icon-to-text, tight inline |
| `WiomSpacing.sm` | 8dp | Between cards, chip internal |
| `WiomSpacing.md` | 12dp | Card content padding |
| `WiomSpacing.lg` | 16dp | **Standard** — screen horizontal margin |
| `WiomSpacing.xl` | 16dp | Strip horizontal padding (20 is illegal — demoted to 16) |
| `WiomSpacing.xxl` | 24dp | Section gap |
| `WiomSpacing.huge` | 32dp | Major section break |
| `WiomSpacing.cardPadding` | 16dp | Cards use 16 on all sides |
| `WiomSpacing.sheetContentToCta` | 48dp | Overlay content → CTA gap |

Most-used: `lg` (925), `sm` (758), `md` (626), `xs` (345).

Prefer `Arrangement.spacedBy()` over individual `Spacer()`.

---

## Corner Radius

| Constant | Value | Context |
|----------|-------|---------|
| `WiomRadius.tiny` | 4dp | Badge corner |
| `WiomRadius.chip` | 8dp | Assurance chips |
| `WiomRadius.card` | 12dp | Legacy cards (older screens) |
| `WiomRadius.large` | 16dp | Cards, banners, main containers — migration target |
| `WiomRadius.cta` | 16dp | CTA buttons |
| `WiomRadius.dialog` | 24dp | Bottom sheets, action sheets (top corners only) |
| — | — | Avatars → `CircleShape` |

**No pill-shaped buttons.** CTA radius is 16dp — not 24dp, not pill.

---

## Screen Layout

- Scaffold `containerColor` → `WiomColors.bgScreen`. Cards on top use `WiomColors.bgSurface`.
- Screen horizontal padding → `WiomSpacing.lg`
- Top app bar → always `WiomTopAppBar()`, never custom

## Shadows

- `1dp-shadow`: `rgba(0,0,0,0.15)` offset(0,1) blur 3px
- `4dp-shadow`: `rgba(0,0,0,0.15)` offset(0,4) blur 12px

Drop shadows are forbidden everywhere except the menu drawer — use tonal elevation instead
(see Visual Don'ts).

---

## Icons

| Rule | Detail |
|---|---|
| Flat only | No 3D, no gradients, no shadows on icons |
| Single-weight outline | Material Symbols Outlined, 400 weight, rounded terminals |
| Sizes | 24dp standard · 20dp compact · 18dp inline · 48dp header. **No other sizes.** |
| Color | `textPrimary` or `textSecondary` only — never brand, state, or accent. Exception: notification bell badge uses `stateNegative`. |
| No emoji as icons | Emoji (☰, 🔔, ⚠️) are prototype placeholders only |
| No custom icons | Use the set; nearest match if missing. Custom icon design is a v2 luxury. |

---

## Component Appearance

Shared components are specified in
`docs/features/foundation/CSP_App_Component_Registry_v1_1.md` §2. Use the shared component —
never build your own header, CTA, card container, or banner.

§2.1 Header · §2.1.2 Drawer Module Header · §2.2 Primary CTA · §2.3 Secondary CTA (filled, not
text-only) · §2.4 Card Container · §2.5 Banner · §2.6 Toast · §2.7 ACTION_SHEET Container ·
§2.8 Type Icons · §2.9 StateIcon · §2.10 Empty States · §2.11 Drilldown Types · §2.12 Update Badge ·
§2.13 Timeline Highlight · §2.14 Navigate Chevron · §2.15 Expand Disclosure · §2.16 Ripple & State
Layers · §2.17 SectionHeader · §2.18 Text Link Convention · §2.19 Drilldown Internal Layout

---

## Accessibility — built for sunlight and budget devices

### Contrast
Verified pairs (Registry §3.1, sunlight-adjusted ×0.7):

| Pair | Sunlight | Threshold | Verdict |
|---|---|---|---|
| `textPrimary` on `bgSurface` | 12.7:1 | 4.5:1 | PASS |
| `textSecondary` on `bgSurface` | 5.0:1 | 4.5:1 | PASS |
| `stateNegative` on `bgSurface` | 4.0:1 | 3.0:1 (large) | PASS |
| `textOnBrand` on `brandPrimary` | 3.4:1 | 3.0:1 (large) | PASS |
| `brandPrimary` on `brandTint` | 2.9:1 | 3.0:1 (large) | **BORDERLINE** — border compensates |

`textHint` is 1.8:1 — decorative only, **never** for information the CSP needs.

### Devanagari
- +4dp line-height headroom over the Latin equivalent (Registry §3.2)
- Letter-spacing 0.3–0.4sp on text ≤12sp (Registry §3.3)

### "Never color alone"
Every status indicator pairs **color + text label**. No information is carried by color alone —
this is both an accessibility requirement and a sunlight-legibility one.

### Screen reader
Content descriptions come from label keys (`[a11y.menuOpen]`, `[a11y.notifications]`), never
hardcoded strings. Task card is a 2-stop focus: identity line, then context+urgency line.

---

## Visual Don'ts (non-negotiable)

| Don't | Why |
|---|---|
| No 3D icons or elements | Dated; GPU cost on budget devices |
| No gradients on surfaces | Visual noise on 5-inch screens — solid colors only |
| No drop shadows (except menu drawer) | Tonal elevation; budget GPU constraint |
| No pill-shaped buttons | CTA radius is 16dp |
| No skeleton screens in brand color | Shimmer uses neutral grey |
| No animated transitions beyond fade | No slide-in, bounce, or parallax — budget CPU |
| No decorative dividers | Separate with spacing; if needed, 1dp subtle. No colored or thick dividers. |
| No badge stacking | One badge per element (Constitution non-additive rule) |
| No gamification visuals | No stars, trophies, streaks, progress bars, leaderboards (Constitution §11) |
| No illustrations | Empty states are text-only. Error states are text + retry. APK size matters. |

---

## Who decides what

| Decision | Authority |
|---|---|
| New color token | Founder approval |
| Icon set change | Founder approval |
| New illustration | Founder approval |
| Font weight added | Founder approval |
| Typography size/spacing within spec bounds | UX agent |
| Component layout within spec bounds | UX agent |
| Hindi copy | Copy agent |
| Anything on the card surface | UX agent + founder sign-off |

**Never invent a design choice.** If a pattern is not in the Registry or the Figma design, ask —
do not improvise. (`docs/CLAUDE.md` Design Decision Rule.)

---

## ⚠ Open question — hex values are NOT settled

This skill lists token **names**, not hex **values**. `WiomTokens.kt` is what ships and is
authoritative for both. Documents that restate a value go stale silently — that is exactly how
`state.positive` kept publishing Material green 800 for five months after the code was corrected.

For the live list of any document contradicting the code, run:

```bash
tools/verify-tokens.sh --report
```

It is generated from the code on every run, so it cannot go stale the way a table here would. It
should print `none` — the 2026-09-15 audit cleared the backlog, and pre-build gate Check 12 fails
the build if drift returns. If it prints anything, that is new drift, not history.

What the audit found, for context on why this rule exists: 19 stale values across 11 documents —
the Component Registry, Brand Guardrails, and the Home / Install / NetBox / Restore / Wallet /
Recharge / Assurance specs. It was systematic rather than sloppy: Wiom's own brand and neutral
values were used throughout, but the semantic/state values were left as stock Material placeholders
and never replaced.

`text.secondary` is the one token with **three** live values, two of which ship in the same APK —
`WiomColors.textSecondary` (Compose) and `wiom_neutral_700` in `app/src/main/res/values/colors.xml`
(the XML permission flow). Raw Wiom neutral/700 fails WCAG AA in sunlight (4.3:1), which is why a
darkened variant exists at all. Pending the design-team ruling.

A third source exists and has not been inspected: the published variables in the Figma file
`W2Z3B5xfFO3UibJSzkyHn2` ("PA — Dev → January 2026 Onwards") — which is what Figma MCP actually
reads when generating designs.

**Until the design team names the authoritative source: do not "fix" code to match a document, and
do not restate hex values in any skill.** Use token names and let `WiomTokens.kt` resolve them.

### Chat component tokens — unreconciled

Relocated here from `android-generating-ui`, unchanged. Sourced from "CA_Design-System Figma", a
**fourth** token source that has never been reconciled with the three above. Treat as suspect and
confirm before use:

- Chat primary bg: `#FFFFFF` · secondary bg: `#F5F6F7` · tertiary bg: `#EBEDF0`
- Chat bubble radius: `16.dp` (main card), `12.dp` (inner card)
- Chat CTA: `252×44dp`, radius `12.dp`, bg `#EBEDF0`
- Chat typing field: `360×72dp`, input radius `24.dp`
- Message container width: `336dp` (within 360dp screen)

---

## Source documents

| Document | Owns |
|---|---|
| `core/common/.../theme/WiomTokens.kt` | Token names and shipped values |
| `docs/features/foundation/CSP_App_Component_Registry_v1_1.md` | §1 token sheet · §2 components · §3 accessibility · §4 accent borders |
| `docs/features/foundation/Brand_Guardrails_v1.1.md` | Icons, typography, illustration, visual don'ts, logo, authority |
| `docs/features/foundation/Constitution_v2.1.md` | §7 task card · §8 drilldown · §12 UX guardrails |
