# Wiom Design Tokens — Full Reference

Source: Figma CA_Design-System (`T0klEs1aPBk7BOVZonc8JC`)

## Color Tokens

### Brand
| Token | Hex | Usage |
|-------|-----|-------|
| brand/600 | `#D9008D` | Primary CTA, links, active states |
| brand/300 | `#FFB2E4` | Light accent, outlines |
| brand/200 | `#FFCCED` | Lighter accent, backgrounds |
| brand/100 | `#FFE5F6` | Badge backgrounds, subtle tints |

### Brand Secondary
| Token | Hex | Usage |
|-------|-----|-------|
| brand/secondary | `#443152` | Dark purple accents, partner headers |

### Gold Gradient
| Stops | Usage |
|-------|-------|
| `#D5AF4A` → `#F2E983` → `#D5B14B` | Premium/gold elements |

### Neutral
| Token | Hex | Usage |
|-------|-----|-------|
| neutral/900 | `#161021` | Primary text, headings |
| neutral/800 | `#352D42` | Icon tint (action), secondary headings |
| neutral/700 | `#665E75` | Secondary text, labels |
| neutral/500 | `#A7A1B2` | Muted text, placeholders, disabled, icon (no-action) |
| neutral/300 | `#D7D3E0` | Input borders, dividers |
| neutral/200 | `#E8E4F0` | Backgrounds, outline borders, chat bg |
| neutral/100 | `#F1EDF7` | Subtle card backgrounds |
| neutral/black | `#161021` | Dark surfaces, dark bg |
| neutral/white | `#FAF9FC` | Surface white, card backgrounds |

### Positive (Success/Green)
| Token | Hex | Usage |
|-------|-----|-------|
| positive/600 | `#008043` | Success text, confirmed states |
| positive/300 | `#A5E5C6` | Light success accent, outlines |
| positive/200 | `#C9F0DD` | Success banner bg |
| positive/100 | `#E1FAED` | Subtle success background |

### Negative (Error/Red)
| Token | Hex | Usage |
|-------|-----|-------|
| negative/600 | `#D92130` | Error text, failure states |
| negative/300 | `#FFB3B9` | Light error accent, outlines |
| negative/200 | `#FFCCD0` | Error banner bg |
| negative/100 | `#FFE5E7` | Subtle error background |

### Warning (Orange)
| Token | Hex | Usage |
|-------|-----|-------|
| warning/700 | `#B85C00` | Dark warning text |
| warning/600 | `#FF8000` | Warning text, icons, backgrounds |
| warning/500 | `#FFAA00` | Warning accent |
| warning/200 | `#FFE6CC` | Warning banner background |

### Info (Purple)
| Token | Hex | Usage |
|-------|-----|-------|
| info/600 | `#6D17CE` | Info text, progress states |
| info/300 | `#D6B2FF` | Light info accent, outlines |
| info/200 | `#E4CCFF` | Info banner bg |
| info/100 | `#F1E5FF` | Subtle info background |

### Caution (Yellow)
| Token | Hex | Usage |
|-------|-----|-------|
| caution/800 | `#806000` | Caution text, icons |
| caution/500 | `#FFDA40` | Caution bg & outlines |
| caution/200 | `#FFF2BF` | Subtle caution background |

## Semantic Colors

### Text
| Semantic Name | Maps To | Hex |
|---------------|---------|-----|
| pri_text | neutral/900 | `#161021` |
| sec_text | neutral/700 | `#665E75` |
| hint_text | neutral/500 | `#A7A1B2` |
| positive_text | positive/600 | `#008043` |
| on_positive_text | neutral/white | `#FAF9FC` |
| negative_text | negative/600 | `#D92130` |
| on_negative_text | neutral/white | `#FAF9FC` |
| info_text | info/600 | `#6D17CE` |
| on_info_text | neutral/white | `#FAF9FC` |
| warning_text | warning/700 | `#B85C00` |
| on_warning_text | neutral/900 | `#161021` |
| caution_text | caution/800 | `#806000` |
| on_caution_text | neutral/900 | `#161021` |
| dark_fg | neutral/white | `#FAF9FC` |

### Background
| Semantic Name | Maps To | Hex |
|---------------|---------|-----|
| bg_surface | neutral/white | `#FAF9FC` |
| bg_neutral_pri | neutral/white | `#FAF9FC` |
| bg_neutral_sec | neutral/100 | `#F1EDF7` |
| bg_neutral_tertiary | neutral/200 | `#E8E4F0` |
| bg_neutral_disable | neutral/300 | `#D7D3E0` |
| bg_brand_pri | brand/100 | `#FFE5F6` |
| bg_brand_sec | brand/200 | `#FFCCED` |
| bg_brand_focus | brand/600 | `#D9008D` |
| bg_positive_pri | positive/100 | `#E1FAED` |
| bg_positive_sec | positive/200 | `#C9F0DD` |
| bg_positive_focus | positive/600 | `#008043` |
| bg_negative_pri | negative/100 | `#FFE5E7` |
| bg_negative_sec | negative/200 | `#FFCCD0` |
| bg_negative_focus | negative/600 | `#D92130` |
| bg_warning_pri | warning/200 | `#FFE6CC` |
| bg_warning_focus | warning/600 | `#FF8000` |
| bg_info_pri | info/100 | `#F1E5FF` |
| bg_info_sec | info/200 | `#E4CCFF` |
| bg_info_focus | info/600 | `#6D17CE` |
| bg_selection | brand/200 | `#FFCCED` |
| bg_dark | neutral/black | `#161021` |
| bg_partner_header | brand/secondary | `#443152` |

### Actions
| Semantic Name | Maps To | Hex |
|---------------|---------|-----|
| pri_cta_bg | brand/600 | `#D9008D` |
| pri_cta_fg | neutral/white | `#FAF9FC` |
| pri_cta_disable_bg | neutral/500 | `#A7A1B2` |
| sec_cta_bg | brand/100 | `#FFE5F6` |
| sec_cta_fg | brand/600 | `#D9008D` |
| link_label_fg | brand/600 | `#D9008D` |

### Icons
| Semantic Name | Maps To | Hex |
|---------------|---------|-----|
| icon_neutral_no_action | neutral/500 | `#A7A1B2` |
| icon_neutral_action | neutral/800 | `#352D42` |
| icon_white | neutral/white | `#FAF9FC` |
| icon_brand | brand/600 | `#D9008D` |
| icon_positive | positive/600 | `#008043` |
| icon_negative | negative/600 | `#E01E00` |
| icon_warning | warning/600 | `#FF7F00` |
| icon_info | info/600 | `#6D17CE` |

### Strokes
| Semantic Name | Maps To | Hex |
|---------------|---------|-----|
| stroke_neutral_pri | neutral/200 | `#E8E4F0` |
| stroke_neutral_sec | neutral/300 | `#D7D3E0` |
| stroke_neutral_focus | neutral/800 | `#352D42` |
| stroke_brand | brand/300 | `#FFB2E4` |
| stroke_brand_focus | brand/600 | `#D9008D` |
| stroke_positive | positive/300 | `#A5E5C6` |
| stroke_positive_focus | positive/600 | `#008043` |
| stroke_negative | negative/300 | `#FFBDB3` |
| stroke_negative_focus | negative/600 | `#E01E00` |
| stroke_info | info/300 | `#D6B2FF` |
| stroke_info_focus | info/600 | `#6D17CE` |
| stroke_warning_focus | warning/600 | `#FF7F00` |
| stroke_selection | brand/600 | `#D9008D` |

**Note:** Some semantic icon/stroke tokens use legacy hex values (`#E01E00`, `#FF7F00`, `#FFBDB3`) that differ from their primitive palette counterparts. This is intentional in the Figma design system.

## Shadow Tokens

| Name | Type | Color | Offset | Blur | Usage |
|------|------|-------|--------|------|-------|
| Elevation-DOWN/1dp | DROP_SHADOW | `#00000026` | (0, 1) | 3 | Cards, subtle elevation |
| Elevation-DOWN/2dp (Main) | DROP_SHADOW | `#00000026` | (0, 2) | 6 | Bottom sheets, default cards |
| Elevation-DOWN/4dp | DROP_SHADOW | `#00000026` | (0, 4) | 12 | Modals, floating elements |
| Elevation-UP/-2dp | DROP_SHADOW | `#00000026` | (0, -2) | 6 | Bottom-anchored elements |
| Elevation-UP/-4dp | DROP_SHADOW | `#00000026` | (0, -4) | 12 | Top-floating elements |
| Glow/pink-glow-4dp | DROP_SHADOW | `#D92B904D` | (0, 4) | 12 | Brand-highlighted elements |
| Glow/green-glow-4dp | DROP_SHADOW | `#1BBF5D4D` | (0, 4) | 12 | Success-highlighted elements |

## Stroke Tokens

| Name | Type | Width | Position |
|------|------|-------|----------|
| 1dp Inside | Solid | 1px | Inside |
| 2dp Inside | Solid | 2px | Inside |
| 4dp Inside | Solid | 4px | Inside |
| 1dp Outside | Solid | 1px | Outside |
| 2dp Outside | Solid | 2px | Outside |
| 1dp Bottom | Solid | 1px | Bottom only |
| 1dp Top | Solid | 1px | Top only |

## Spacing Tokens

| Token | Value | Usage |
|-------|-------|-------|
| space_4 | 4px | Tight gaps (icon-text) |
| space_8 | 8px | Small gaps (label-field) |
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

## Corner Radius Tokens

| Token | Value | Semantic Name | Usage |
|-------|-------|---------------|-------|
| 4dp | 4px | radius-below-24dp | Small chips, tags |
| 8dp | 8px | radius-below-40dp | Small cards, chips |
| 12dp | 12px | radius-inner-card | Input fields, inner cards |
| 16dp (Main) | 16px | radius-main-card | Cards, containers |
| 24dp | 24px | radius-large | Buttons, large cards |
| 888 | 888px | full | Pills, circular elements |

## Opacity Tokens

| Usage | Value |
|-------|-------|
| Overlay/scrim | 0.5 (`#352D42` at 50%) |
| Disabled elements | 0.38 |
| Hover highlight | 0.08 |
