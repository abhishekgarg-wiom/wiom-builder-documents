# Wiom Library Text Styles

## Text Style Names

Use the `textStyleName` field in the JSON spec to apply Figma text styles. These are the exact names from the Wiom Design System library.

| Style Name | Font | Weight | Size/Line Height |
|------------|------|--------|------------------|
| `Title/T2_24_Bold` | Noto Sans | Display Bold | 24sp / 32 |
| `Title/T3_20_Regular` | Noto Sans | Display Regular | 20sp / 28 |
| `Title/T4_16_Regular` | Noto Sans | Display Regular | 16sp / 24 |
| `Body/B1_16_Bold` | Noto Sans | Display Bold | 16sp / 24 |
| `Body/B3_12_Regular` | Noto Sans | Display Regular | 12sp / 16 |
| `Label/L1_16_Bold` | Noto Sans | Display Bold | 16sp / 24 |
| `Label/L1_16_Regular` | Noto Sans | Display Regular | 16sp / 24 |
| `Label/L2_14_Semibold` | Noto Sans | Display SemiBold | 14sp / 20 |
| `Label/L3_12_Semibold` | Noto Sans | Display SemiBold | 12sp / 16 |

## Font Style Names — CRITICAL

Figma uses these exact `fontStyle` values. Getting this wrong causes silent font loading failure:

| ✅ Correct (use these) | ❌ Wrong (will fail) |
|------------------------|---------------------|
| `"Display Bold"` | `"Bold"` |
| `"Display Regular"` | `"Regular"` |
| `"Display SemiBold"` | `"SemiBold"` |

## Example: Text Node with Style + Variable

```json
{
  "type": "TEXT",
  "text": "OTP प्राप्त करें",
  "name": "CTA Text",
  "style": {
    "fontFamily": "Noto Sans",
    "fontStyle": "Display Bold",
    "fontSize": 16,
    "lineHeight": 24,
    "color": "#faf9fc",
    "colorVariable": "Colors/actions/pri_cta_fg",
    "textAlign": "CENTER",
    "textStyleName": "Label/L1_16_Bold"
  }
}
```

## How Text Style Resolution Works

The plugin discovers text styles from:
1. **Local text styles** — `figma.getLocalTextStyles()` in the current file
2. **Page scanning** — Scans ALL pages for text nodes that already have library styles applied, extracts their style IDs
3. **Library import** — Tries `getAvailableLibraryTextStylesAsync()` to import from team library

When both `textStyleName` and manual font properties are provided, the plugin tries the text style first. If found, it applies the style (which sets font, size, line height automatically). The manual properties serve as fallback.

## Allowed Font Weights (Wiom Scale)

Only these weights are used in the Wiom Design System:
- **Regular** (400) — `"Display Regular"`
- **SemiBold** (600) — `"Display SemiBold"`
- **Bold** (700) — `"Display Bold"`

No Medium (500), no ExtraBold, no Light.

## Allowed Font Sizes (Wiom Scale)

Only these sizes: **12, 14, 16, 20, 24, 32, 48** sp.
No ad-hoc sizes like 10, 11, 13, 15, 17, 18, 22 sp.
