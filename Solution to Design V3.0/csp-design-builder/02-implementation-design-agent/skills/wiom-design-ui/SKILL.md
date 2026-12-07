---
name: wiom-design-ui
description: Wiom Figma build-side companion — the Vyom Design Generator plugin's component catalog (Chat Top app bar, Top app bar, NEW Sticky Top Bar, Chat Messages A11, Chat Typing Field), how to place them on the 360 × 720 canvas, and legacy screen templates (empty state, information form, onboarding, homepage). Holds NO token values — every colour, type style, spacing, radius and shadow comes from wiom-design-foundations, and every component spec from the wiom-<component> skills. Use when building a Wiom screen in Figma through the plugin, or when asked which plugin components exist.
argument-hint: "[question or component name]"
---

# Wiom Design UI — Figma build companion

**Design system of record:** Figma **Wiom DS V2** (`ZPErh7YU7omdbyy2o268Qo`).
The old CA_Design-System file (`T0klEs1aPBk7BOVZonc8JC`) is V1 and must not be used as a token source.

> **This skill carries no tokens (Oct 5 2026).** Its V1 colour, typography, spacing, radius and shadow tables and its raw-frame button/input/card/badge recipes were removed because they contradicted DS V2 (orange warning, `#A7A1B2` neutral, 24 dp button radius, "no Medium weight", `space_20`, glow shadows). For any value, load:
> - **Tokens** → `wiom-design-foundations` (colour, `type.*`, `space-*`, `radius-*`, `stroke.*`, `shadow.*`, `overlay.scrim`)
> - **Components** → `wiom-cta`, `wiom-input-fields`, `wiom-list-item`, `wiom-dialog`, `wiom-bottomsheet`, `wiom-toast`, `wiom-top-bar`, `wiom-navigation-bar`, `wiom-badge`, `wiom-icon-badge`, `wiom-selection-controls`, `wiom-tabs-filters`, `wiom-pagination`, `wiom-loader`, `wiom-progress-indicator`
> - **Legacy names** (`T1_32_Bold`, `B2_14_Regular`, `negative/600` …) → foundations `references/typography.md` §Legacy Token Migration and `references/color.md`

## Brand identity

- **Brand primary:** `Brand_600` #D9008D · **Brand deep:** `Brand_900` #443152
- **Font:** Noto Sans (Latin), Noto Sans Devanagari (Hindi)
- **Mobile frame:** 360 × 720 dp

## Vyom plugin components

These are real component instances the Vyom Design Generator plugin can create. Full editable-text keys in [components.md](components.md).

| Component | Height | Usage |
|-----------|--------|-------|
| `Chat Top app bar` | 88px | Chat screens — avatar, title, subtitle, icons |
| `Top app bar` | 88px | Non-chat screens — back arrow + title |
| `NEW Sticky Top Bar` | 80px | Net status card below top bar |
| `Chat Messages A11` | ~120px | Chat bubble with CTA button |
| `Chat Typing Field` | 56px | Bottom input bar |

**Important:** the plugin's `Input-Field` component does NOT work reliably. Build input fields as frames to the `wiom-input-fields` spec instead.

## Building what the plugin doesn't have

When a component isn't in the plugin, build a FRAME + TEXT node **to the matching `wiom-<component>` skill's spec**, with every value taken from foundations. Never copy a hex, size or radius from memory or from an old screen.

- **SVG node:** use `"type": "SVG"` with raw SVG markup for logos/icons
- **Image node:** use `"type": "IMAGE"` with base64 data for photos/screenshots

## Design principles

- **Atomic design:** Atoms > Molecules > Organisms > Templates > Pages
- **Mobile first:** 360 dp width, touch targets 48 dp minimum
- **Hindi first:** default all UI text to Hindi (Noto Sans Devanagari)
- **F-pattern:** critical info top-left, strong visual hierarchy
- **Confidence building:** predictable flows, step-by-step, clear expectations
