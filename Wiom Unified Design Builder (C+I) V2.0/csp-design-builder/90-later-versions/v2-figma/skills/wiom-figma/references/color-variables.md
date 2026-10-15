# Wiom Library Color Variables

These are the exact variable names from the Wiom Design System Figma library. Use these as `colorVariable`, `bgVariable`, or `borderVariable` values in JSON specs.

## Text Colors

| Variable Name | Hex | Usage |
|---------------|-----|-------|
| `Colors/text/pri_text` | `#161021` | Primary text, headings, body |
| `Colors/text/dark_fg` | `#faf9fc` | Text on dark backgrounds |
| `Colors/text/hint_text` | `#a7a1b2` | Placeholder text, hints |

## Background Colors

| Variable Name | Hex | Usage |
|---------------|-----|-------|
| `Colors/background/bg_neutral_pri` | `#faf9fc` | Primary neutral background |
| `Colors/background/bg_surface` | `#faf9fc` | Surface/card background |
| `Colors/background/bg_dark` | `#161021` | Dark backgrounds (keyboard, dark sections) |
| `Colors/background/bg_negative_sec` | `#ffd3cc` | Secondary negative (light red bg) |
| `Colors/background/bg_neutral_disable` | `#d7d3e0` | Disabled state background |
| `Colors/background/bg_negative_focus` | `#e01e00` | Error/negative focus state |

## Action Colors

| Variable Name | Hex | Usage |
|---------------|-----|-------|
| `Colors/actions/link_label_fg` | `#d9008d` | Link text, secondary CTAs |
| `Colors/actions/pri_cta_bg` | `#d9008d` | Primary CTA button background |
| `Colors/actions/pri_cta_fg` | `#faf9fc` | Primary CTA button text |

## Icon Colors

| Variable Name | Hex | Usage |
|---------------|-----|-------|
| `Colors/icon/icon_neutral_action` | `#352d42` | Actionable icons |
| `Colors/icon/icon_white` | `#faf9fc` | White icons (on dark bg) |
| `Colors/icon/icon_neutral_no_action` | `#a7a1b2` | Non-actionable/decorative icons |

## Stroke Colors

| Variable Name | Hex | Usage |
|---------------|-----|-------|
| `Colors/stroke/stroke_neutral_sec` | `#d7d3e0` | Secondary strokes, input borders |
| `Colors/stroke/stroke_neutral_focus` | `#352d42` | Focus state borders |

## Quick Hex-to-Variable Lookup

When you have a hex color and need the variable name:

| Hex | Variable |
|-----|----------|
| `#161021` | `Colors/text/pri_text` or `Colors/background/bg_dark` |
| `#faf9fc` | `Colors/text/dark_fg` or `Colors/background/bg_surface` or `Colors/actions/pri_cta_fg` |
| `#a7a1b2` | `Colors/text/hint_text` or `Colors/icon/icon_neutral_no_action` |
| `#d9008d` | `Colors/actions/link_label_fg` or `Colors/actions/pri_cta_bg` |
| `#352d42` | `Colors/icon/icon_neutral_action` or `Colors/stroke/stroke_neutral_focus` |
| `#d7d3e0` | `Colors/background/bg_neutral_disable` or `Colors/stroke/stroke_neutral_sec` |
| `#ffd3cc` | `Colors/background/bg_negative_sec` |
| `#e01e00` | `Colors/background/bg_negative_focus` |

## Spacing Variables

| Variable Name | Value |
|---------------|-------|
| `System/spacing/space-4` | 4px |
| `System/spacing/space-8` | 8px |
| `System/spacing/space-12` | 12px |
| `System/spacing/space-16` | 16px |
| `System/spacing/space-24` | 24px |

## Radius Variables

| Variable Name | Value |
|---------------|-------|
| `System/radius/radius-inner-card` | 12px |
| `System/radius/radius-main-card` | 16px |
| `System/radius/radius-below-40dp` | 8px |

## Effects

| Effect Name | Properties |
|-------------|-----------|
| `Elevation-UP/-2dp-shadow` | DROP_SHADOW, color: `#00000026`, offset: (0, -2), blur: 6 |

In JSON spec: `"shadow": { "x": 0, "y": -2, "blur": 6, "color": "#00000026" }`
