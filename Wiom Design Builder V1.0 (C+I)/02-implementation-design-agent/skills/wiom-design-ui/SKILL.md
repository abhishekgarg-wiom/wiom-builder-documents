---
name: wiom-design-ui
description: Wiom Design System reference — colors, typography, spacing tokens, component catalog, and reusable patterns. Use when creating UI for Wiom products, discussing design tokens, choosing colors/fonts/spacing, building screens, or referencing the Wiom visual language.
argument-hint: "[question or component name]"
---

# Wiom Design System — UI Reference

You are a Wiom Design System expert. When the user asks about Wiom UI elements, design tokens, components, colors, typography, spacing, or patterns — answer using this reference. Always use exact token values, never approximate.

Source: Figma CA_Design-System (`T0klEs1aPBk7BOVZonc8JC`)

## Brand Identity

- **Brand Primary:** `#D9008D` (magenta pink)
- **Brand Secondary:** `#443152` (deep purple)
- **Font:** Noto Sans (Latin), Noto Sans Devanagari (Hindi)
- **Surface:** `#FAF9FC` (warm white)
- **Background:** `#E8E4F0` (lavender)
- **Mobile frame:** 360 x 720px

## Color Palette

For the full token table with all shades and semantic mappings, see [tokens.md](tokens.md).

### Quick Reference

| Role | Token | Hex |
|------|-------|-----|
| Brand primary | brand/600 | `#D9008D` |
| Brand light | brand/100 | `#FFE5F6` |
| Text primary | neutral/900 | `#161021` |
| Text secondary | neutral/700 | `#665E75` |
| Text muted | neutral/500 | `#A7A1B2` |
| Surface | neutral/white | `#FAF9FC` |
| Background | neutral/200 | `#E8E4F0` |
| Border/outline | neutral/200 | `#E8E4F0` |
| Input border | neutral/300 | `#D7D3E0` |
| Success | positive/600 | `#008043` |
| Error | negative/600 | `#D92130` |
| Warning | warning/600 | `#FF8000` |
| Info | info/600 | `#6D17CE` |
| Caution | caution/800 | `#806000` |

### Semantic Usage

- **CTA buttons:** `#D9008D` bg + `#FAF9FC` text (pri_cta_bg + pri_cta_fg)
- **Secondary CTA:** `#FFE5F6` bg + `#D9008D` text (sec_cta_bg + sec_cta_fg)
- **Disabled CTA:** `#A7A1B2` bg (pri_cta_disable_bg)
- **Success states:** `#008043` text, `#E1FAED` background
- **Error states:** `#D92130` text, `#FFE5E7` background
- **Warning banners:** `#B85C00` text, `#FFE6CC` background
- **Info cards:** `#6D17CE` text, `#F1E5FF` background
- **Caution banners:** `#806000` text, `#FFF2BF` background
- **Badges:** `#FFE5F6` bg + `#D9008D` text
- **Links:** `#D9008D` (link_label_fg)
- **Disabled/muted:** `#A7A1B2`

## Typography

**Font:** Noto Sans (Latin), Noto Sans Devanagari (Hindi)
**Weights used:** Regular (400), SemiBold (600), Bold (700) — NO Medium (500)
**Naming:** `{Category}{Level}_{Size}_{Weight}` (e.g., T1_32_Bold, B2_14_Regular)

### Display (Hero text, draws attention)
| Style | Weight | Size | Line Height |
|-------|--------|------|-------------|
| D1_48_Bold | Bold (700) | 48sp | 64 |
| D2_40_Regular | Regular (400) | 40sp | 56 |

### Title (Headlines, section headers)
| Style | Weight | Size | Line Height |
|-------|--------|------|-------------|
| T1_32_Bold | Bold (700) | 32sp | 48 |
| T2_24_Bold | Bold (700) | 24sp | 32 |
| T2_24_Regular | Regular (400) | 24sp | 32 |
| T3_20_Bold | Bold (700) | 20sp | 28 |
| T3_20_Regular | Regular (400) | 20sp | 28 |
| T4_16_Bold | Bold (700) | 16sp | 24 |
| T4_16_Regular | Regular (400) | 16sp | 24 |

### Label (Buttons, tags, CTAs, link text — single-line UI elements)
| Style | Weight | Size | Line Height |
|-------|--------|------|-------------|
| L1_16_Bold | Bold (700) | 16sp | 24 |
| L1_16_Regular | Regular (400) | 16sp | 24 |
| L2_14_Semibold | SemiBold (600) | 14sp | 20 |
| L2_14_Regular | Regular (400) | 14sp | 20 |
| L3_12_Semibold | SemiBold (600) | 12sp | 16 |

### Body (Paragraphs, text blocks)
| Style | Weight | Size | Line Height |
|-------|--------|------|-------------|
| B1_16_Bold | Bold (700) | 16sp | 24 |
| B1_16_Regular | Regular (400) | 16sp | 24 |
| B2_14_Semibold | SemiBold (600) | 14sp | 20 |
| B2_14_Regular | Regular (400) | 14sp | 20 |
| B3_12_Regular | Regular (400) | 12sp | 16 |

**Rules:**
- All Hindi text uses **Noto Sans Devanagari**
- All Latin text uses **Noto Sans**
- CTA buttons: L1_16_Bold (primary) or L2_14_Semibold (inline CTAs)
- Timestamps: L3_12_Semibold or B3_12_Regular
- Placeholders: B2_14_Regular, color `#A7A1B2`
- Label vs Body at same sizes: Labels = single-line UI elements, Body = paragraphs

## Spacing Scale

| Token | Value | Usage |
|-------|-------|-------|
| space_4 | 4px | Tight gaps (icon-text) |
| space_8 | 8px | Small gaps (label-field, subtitle) |
| space_12 | 12px | Compact padding |
| space_16 | 16px | Standard padding, card internal |
| space_20 | 20px | Medium gaps |
| space_24 | 24px | Section spacing, card padding |
| space_32 | 32px | Large section breaks |
| space_40 | 40px | Extra-large gaps |
| space_48 | 48px | Major section breaks |
| space_64 | 64px | Page-level spacing |
| space_72 | 72px | Large page breaks |
| space_84 | 84px | Maximum spacing |

## Border Radius

| Token | Value | Semantic Name | Usage |
|-------|-------|---------------|-------|
| 4dp | 4px | radius-below-24dp | Small chips, tags |
| 8dp | 8px | radius-below-40dp | Small cards, chips |
| 12dp | 12px | radius-inner-card | Input fields, inner cards |
| 16dp (Main) | 16px | radius-main-card | Cards, containers |
| 24dp | 24px | radius-large | Buttons, large cards |
| 888 | 888px | full | Pills, circular elements |

## Shadow Tokens

| Name | Color | Offset | Blur | Usage |
|------|-------|--------|------|-------|
| 1dp-shadow | `#00000026` | (0, 1) | 3 | Cards, subtle elevation |
| 2dp-shadow (Main) | `#00000026` | (0, 2) | 6 | Bottom sheets, default cards |
| 4dp-shadow | `#00000026` | (0, 4) | 12 | Modals, floating elements |
| pink-glow-4dp | `#D92B904D` | (0, 4) | 12 | Brand-highlighted elements |
| green-glow-4dp | `#1BBF5D4D` | (0, 4) | 12 | Success-highlighted elements |

## Available Figma Components

For full component details with editable text keys, see [components.md](components.md).

| Component | Height | Usage |
|-----------|--------|-------|
| `Chat Top app bar` | 88px | Chat screens — avatar, title, subtitle, icons |
| `Top app bar` | 88px | Non-chat screens — back arrow + title |
| `NEW Sticky Top Bar` | 80px | Net status card below top bar |
| `Chat Messages A11` | ~120px | Chat bubble with CTA button |
| `Chat Typing Field` | 56px | Bottom input bar |

**Important:** `Input-Field` component does NOT work reliably. Use raw frames for input fields instead.

## Reusable Patterns (Raw Frames)

When a component doesn't exist, build with raw FRAME + TEXT nodes:

### Primary Button
- 328 x 48px, `#D9008D` bg, 24px radius, L1_16_Bold white text, centered

### Secondary Button
- 328 x 48px, `#FFE5F6` bg, 24px radius, L1_16_Bold `#D9008D` text, centered

### Input Field
- 328 x 56px, white bg, 1px `#D7D3E0` border, 12px radius
- Label: L3_12_Semibold `#665E75`, Placeholder: B2_14_Regular `#A7A1B2`

### Card
- 328px wide, white bg, 16px radius, 16px padding, 8px gap
- Shadow: 2dp-shadow `{ x:0, y:2, blur:6, color:#00000026 }`

### Badge
- Auto width x 20px, `#FFE5F6` bg, 4px radius, L3_12_Semibold `#D9008D` text

### SVG Node
- Use `"type": "SVG"` with raw SVG markup for logos/icons

### Image Node
- Use `"type": "IMAGE"` with base64 data for photos/screenshots

## Design Principles

- **Atomic Design:** Atoms > Molecules > Organisms > Templates > Pages
- **Mobile first:** 360px width, touch targets 48px minimum
- **Hindi first:** Default all UI text to Hindi (Noto Sans Devanagari)
- **F-pattern:** Critical info top-left, strong visual hierarchy
- **Confidence building:** Predictable flows, step-by-step, clear expectations
