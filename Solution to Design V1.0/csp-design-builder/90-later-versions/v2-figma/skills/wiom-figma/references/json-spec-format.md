# JSON Spec Format — Complete Reference

## Root Spec

```json
{
  "name": "Screen Name",
  "width": 360,
  "height": 720,
  "background": "#faf9fc",
  "bgVariable": "Colors/background/bg_surface",
  "children": [...]
}
```

## Node Type 1: FRAME

Frames are the building blocks — containers with optional background, border, auto-layout, and children.

```json
{
  "type": "FRAME",
  "name": "Card Container",
  "x": 16,
  "y": 100,
  "width": 328,
  "height": 48,
  "frameStyle": {
    "background": "#faf9fc",
    "bgVariable": "Colors/background/bg_neutral_pri",
    "borderColor": "#d7d3e0",
    "borderVariable": "Colors/stroke/stroke_neutral_sec",
    "borderWidth": 1,
    "cornerRadius": 12,
    "layoutMode": "HORIZONTAL",
    "padding": [12, 16, 12, 16],
    "gap": 8,
    "alignItems": "CENTER",
    "justifyContent": "CENTER",
    "shadow": { "x": 0, "y": -2, "blur": 6, "color": "#00000026" },
    "opacity": 1.0,
    "primaryAxisSizing": "FIXED",
    "counterAxisSizing": "FIXED"
  },
  "children": [...]
}
```

### frameStyle Properties

| Property | Type | Values | Notes |
|----------|------|--------|-------|
| `background` | string | Hex color | Fallback if variable not found |
| `bgVariable` | string | Variable name | Library variable reference |
| `borderColor` | string | Hex color | |
| `borderVariable` | string | Variable name | |
| `borderWidth` | number | pixels | |
| `cornerRadius` | number | pixels | 8, 12, 16 from design system |
| `layoutMode` | string | `"NONE"`, `"HORIZONTAL"`, `"VERTICAL"` | |
| `padding` | array | `[top, right, bottom, left]` | |
| `gap` | number | pixels | Space between children |
| `alignItems` | string | `"MIN"`, `"CENTER"`, `"MAX"` | Cross-axis. Never use `FLEX_START` |
| `justifyContent` | string | `"MIN"`, `"CENTER"`, `"MAX"`, `"SPACE_BETWEEN"` | Main-axis |
| `shadow` | object | `{ x, y, blur, color }` | Must be object, not string |
| `opacity` | number | 0–1 | |
| `primaryAxisSizing` | string | `"FIXED"`, `"HUG"` (`"AUTO"`) | Main-axis sizing |
| `counterAxisSizing` | string | `"FIXED"`, `"HUG"` (`"AUTO"`) | Cross-axis sizing |

### Layout Mode Guide

- **`"NONE"`** — No auto-layout. Children need explicit `x` and `y` coordinates.
- **`"HORIZONTAL"`** — Children laid out left to right. Like CSS `flex-direction: row`.
- **`"VERTICAL"`** — Children laid out top to bottom. Like CSS `flex-direction: column`.

### Sizing Guide

- **`"HUG"`** — Frame shrinks to fit its children (auto-size)
- **`"FIXED"`** — Frame stays at its explicit `width`/`height`

## Node Type 2: TEXT

```json
{
  "type": "TEXT",
  "text": "फोन नंबर डालें",
  "name": "Label",
  "x": 16,
  "y": 200,
  "width": 328,
  "height": 24,
  "style": {
    "fontFamily": "Noto Sans",
    "fontStyle": "Display Regular",
    "fontSize": 16,
    "lineHeight": 24,
    "color": "#161021",
    "colorVariable": "Colors/text/pri_text",
    "textAlign": "LEFT",
    "textStyleName": "Title/T4_16_Regular"
  }
}
```

### style Properties

| Property | Type | Values |
|----------|------|--------|
| `fontFamily` | string | `"Noto Sans"`, `"Roboto"` |
| `fontStyle` | string | `"Display Bold"`, `"Display Regular"`, `"Display SemiBold"` |
| `fontSize` | number | 12, 14, 16, 20, 24, 32, 48 |
| `lineHeight` | number | pixels |
| `color` | string | Hex color (fallback) |
| `colorVariable` | string | Library variable name |
| `textAlign` | string | `"LEFT"`, `"CENTER"`, `"RIGHT"` |
| `textStyleName` | string | Library text style name (e.g., `"Title/T2_24_Bold"`) |

## Node Type 3: SVG

```json
{
  "type": "SVG",
  "name": "Phone Icon",
  "svg": "<svg viewBox=\"0 0 24 24\" fill=\"#a7a1b2\"><path d=\"...\"/></svg>",
  "width": 24,
  "height": 24,
  "x": 16,
  "y": 12
}
```

Uses `figma.createNodeFromSvg()`. SVG must be a valid XML string. Supports resize via width/height.

## Node Type 4: IMAGE

```json
{
  "type": "IMAGE",
  "name": "Photo",
  "imageBase64": "iVBORw0KGgo...",
  "width": 200,
  "height": 200,
  "x": 80,
  "y": 100
}
```

Creates a rectangle with an image fill using `figma.createImage()`.

## Node Type 5: Component Instance

```json
{
  "component": "Top app bar",
  "x": 0,
  "y": 0,
  "textOverrides": {
    "Header Title": "लॉगिन"
  }
}
```

Finds a component by name using a fallback chain: Component → ComponentSet → Fuzzy → Instance → Frame. Text overrides match by the current text content of text nodes within the instance.

## Complete Screen Example

```json
{
  "name": "Login - Phone Input",
  "width": 360,
  "height": 720,
  "background": "#faf9fc",
  "bgVariable": "Colors/background/bg_surface",
  "children": [
    {
      "component": "Top app bar",
      "x": 0,
      "y": 0,
      "textOverrides": { "Header Title": "लॉगिन" }
    },
    {
      "type": "FRAME",
      "name": "Content",
      "x": 16,
      "y": 72,
      "width": 328,
      "frameStyle": {
        "layoutMode": "VERTICAL",
        "gap": 24,
        "primaryAxisSizing": "HUG",
        "counterAxisSizing": "FIXED"
      },
      "children": [
        {
          "type": "TEXT",
          "text": "फोन नंबर डालें",
          "style": {
            "fontFamily": "Noto Sans",
            "fontStyle": "Display Bold",
            "fontSize": 24,
            "lineHeight": 32,
            "color": "#161021",
            "colorVariable": "Colors/text/pri_text",
            "textStyleName": "Title/T2_24_Bold"
          }
        },
        {
          "type": "FRAME",
          "name": "Input Field",
          "width": 328,
          "height": 48,
          "frameStyle": {
            "background": "#faf9fc",
            "bgVariable": "Colors/background/bg_neutral_pri",
            "borderColor": "#d7d3e0",
            "borderVariable": "Colors/stroke/stroke_neutral_sec",
            "borderWidth": 1,
            "cornerRadius": 12,
            "layoutMode": "HORIZONTAL",
            "padding": [12, 16, 12, 16],
            "gap": 12,
            "alignItems": "CENTER",
            "primaryAxisSizing": "FIXED",
            "counterAxisSizing": "FIXED"
          },
          "children": [
            {
              "type": "TEXT",
              "text": "9876543210",
              "style": {
                "fontFamily": "Noto Sans",
                "fontStyle": "Display Bold",
                "fontSize": 16,
                "lineHeight": 24,
                "color": "#161021",
                "colorVariable": "Colors/text/pri_text",
                "textStyleName": "Body/B1_16_Bold"
              }
            }
          ]
        }
      ]
    },
    {
      "type": "FRAME",
      "name": "Bottom Action",
      "y": 640,
      "width": 360,
      "height": 80,
      "frameStyle": {
        "background": "#faf9fc",
        "bgVariable": "Colors/background/bg_neutral_pri",
        "layoutMode": "VERTICAL",
        "padding": [16, 16, 16, 16],
        "alignItems": "CENTER",
        "shadow": { "x": 0, "y": -2, "blur": 6, "color": "#00000026" },
        "primaryAxisSizing": "FIXED",
        "counterAxisSizing": "FIXED"
      },
      "children": [
        {
          "type": "FRAME",
          "name": "CTA Button",
          "width": 328,
          "height": 48,
          "frameStyle": {
            "background": "#d9008d",
            "bgVariable": "Colors/actions/pri_cta_bg",
            "cornerRadius": 16,
            "layoutMode": "HORIZONTAL",
            "alignItems": "CENTER",
            "justifyContent": "CENTER",
            "primaryAxisSizing": "FIXED",
            "counterAxisSizing": "FIXED"
          },
          "children": [
            {
              "type": "TEXT",
              "text": "OTP प्राप्त करें",
              "style": {
                "fontFamily": "Noto Sans",
                "fontStyle": "Display Bold",
                "fontSize": 16,
                "lineHeight": 24,
                "color": "#faf9fc",
                "colorVariable": "Colors/actions/pri_cta_fg",
                "textStyleName": "Label/L1_16_Bold",
                "textAlign": "CENTER"
              }
            }
          ]
        }
      ]
    }
  ]
}
```
