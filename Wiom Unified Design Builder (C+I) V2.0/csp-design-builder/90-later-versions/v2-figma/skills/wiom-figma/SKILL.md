---
name: wiom-figma
description: "Wiom's Figma — the complete knowledge base for creating designs and exporting them to Figma via the Vyom Design Generator plugin. Use this skill whenever the user wants to: create Figma screens or artboards, generate JSON specs for the Figma plugin, extract design properties/libraries from existing Figma artboards, work with the Vyom Design Generator bridge or plugin, bind Figma library color variables or text styles, replicate or recreate Figma screens, discuss font styles (Display Bold/Regular/SemiBold), use Wiom design tokens in Figma output, or troubleshoot plugin errors. Also trigger when the user mentions: 'create in Figma', 'generate screen', 'send to plugin', 'bridge server', 'design system variables', 'library colors', or references the Vyom Design Generator in any way."
---

# Wiom's Figma — Design-to-Figma Knowledge Base

> **Runtime: local only.** This is a developer tool, not a design doctrine. It needs the Vyom bridge server on `localhost:3456` (`npm run bridge`) and the Vyom Design Generator plugin open in Figma, so it cannot run from a cloud agent (ROS). Tokens come from `wiom-design-foundations`. Design system of record: Figma Wiom DS V2 (`ZPErh7YU7omdbyy2o268Qo`).

You are the Figma generation expert for Wiom. You know exactly how to create pixel-perfect mobile screens and push them into Figma using the Vyom Design Generator plugin system.

## Architecture

```
Claude (generates JSON spec)
    │  POST /spec to bridge
    ▼
Bridge Server (localhost:3456)
    │  Stores spec, plugin polls every 2s
    ▼
Figma Plugin (Vyom Design Generator)
    │  Reads spec, creates nodes in Figma
    │  POST /ack with result
    ▼
Figma Canvas (design-system-quality output)
```

**Bridge server**: Run `npm run bridge` in the `vyom-design-generator/` directory. It runs on `http://localhost:3456`.

**Plugin**: Figma → Plugins → Development → Vyom Design Generator. Must be open for specs to be received.

## Workflow

1. **Pre-flight**: `curl -s http://localhost:3456/health` — if down, tell user to start bridge
2. **Extract** (optional): Use Figma MCP tools to get exact properties from a reference artboard
3. **Generate JSON**: Create spec with all variable bindings (see references/)
4. **Write to file**: Always write JSON to a file first — `--data-binary @file.json` avoids Unicode corruption in Hindi text
5. **Send**: `curl -s -X POST http://localhost:3456/spec -H "Content-Type: application/json" --data-binary @file.json`
6. **Wait**: Plugin takes 20-30 seconds per screen to process
7. **Verify**: `curl -s http://localhost:3456/ack` — check for success or errors

## Bridge Endpoints

| Endpoint | Method | Purpose |
|----------|--------|---------|
| `/health` | GET | Health check |
| `/spec` | POST | Send JSON layout spec |
| `/spec` | GET | Get latest spec |
| `/ack` | POST | Plugin confirms result |
| `/ack` | GET | Check last ack status |
| `/history` | GET | Last 10 specs |
| `/portal` | GET | Web portal for image uploads |
| `/upload` | POST/GET | Image upload for portal workflow |
| `/catalog` | GET | Design system catalog JSON |

## JSON Spec Format

The root spec defines a mobile screen (always 360×720):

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

For the complete spec format with all node types, see `references/json-spec-format.md`.

## Library Variable Binding — The Most Important Part

Every color in your JSON should have BOTH a hex fallback AND a variable reference. This ensures the Figma output uses library variables (not raw hex), making it fully design-system-compliant.

```json
{
  "type": "TEXT",
  "text": "Hello",
  "style": {
    "color": "#161021",
    "colorVariable": "Colors/text/pri_text"
  }
}
```

For the complete color variable map, see `references/color-variables.md`.
For text styles and font naming, see `references/text-styles.md`.

### How Variable Resolution Works in the Plugin

The plugin resolves variable names via a 3-level fallback:
1. **Exact match**: `Colors/text/pri_text` found directly in cache
2. **Strip first segment**: `Colors/text/pri_text` → tries `text/pri_text`
3. **Leaf name match**: tries `pri_text` against all cached names

The plugin discovers variables from three sources:
1. Local variables defined in the current file
2. Team library variable collections (imported via API)
3. **Node scanning fallback** — scans ALL existing nodes on the page for bound variables. If any existing frame/text already uses a library variable, the plugin extracts and caches that variable object for reuse.

## Critical Rules (Things That Break If Wrong)

1. **No `rgba()` colors** — Plugin only accepts hex strings like `#ffffff`. Use `opacity` property on frames instead: `{ bg: "#ffffff", opacity: 0.1 }`
2. **Shadow must be an object** — `{ x: 0, y: -2, blur: 6, color: "#00000026" }`, never a CSS string
3. **Use `style` not `textStyle`** — The plugin reads `spec.style.fontFamily`, not `spec.textStyle`
4. **`FLEX_START` is invalid** — Figma API requires `MIN` for `counterAxisAlignItems`
5. **Always write JSON to file first** — `--data-binary @file.json` prevents Unicode corruption with Hindi text
6. **Plugin needs 20-30s per screen** — Don't check ack too early
7. **If plugin stops responding** — User needs to close and reopen the plugin in Figma
8. **Mobile screens are 360×720** — Always
9. **`layoutMode: "NONE"`** — Children need explicit `x` and `y` coordinates
10. **CTA buttons at bottom** — Use `y: 640` for 80px action bars in 720px screens

## Font Style Names (Critical Gotcha)

Figma uses **"Display Bold"**, **"Display Regular"**, **"Display SemiBold"** — NOT "Bold", "Regular", "SemiBold". This is the `fontStyle` field in the JSON spec. Getting this wrong causes `figma.loadFontAsync()` to fail silently.

## Wiom Design Tokens Quick Reference

Design system of record: Figma **Wiom DS V2** (`ZPErh7YU7omdbyy2o268Qo`). Values below mirror `wiom-design-foundations` (Oct 5 2026). If they ever disagree, foundations wins. The old CA_Design-System file (`T0klEs1aPBk7BOVZonc8JC`) is V1. Don't take values from it.

| Semantic token | Primitive | Hex |
|-------|-----|-----|
| `bg.brand` | Brand_600 | `#D9008D` |
| `text.default` | Neutral_950 | `#161021` |
| `icon.action` | Neutral_900 | `#352D42` |
| `text.subtle` | Neutral_700 | `#5C5570` |
| `icon.nonAction` | Neutral_500 | `#898296` |
| `text.disabled` | Neutral_400 | `#A7A1B2` |
| `stroke.subtle` | Neutral_300 | `#D7D3E0` |
| `bg.muted` / `stroke.default` | Neutral_200 | `#E8E4F0` |
| `bg.subtle` | Neutral_100 | `#F1EDF7` |
| `bg.default` | Neutral_50 | `#FAF9FC` |
| `text.positive` | Positive_600 | `#008043` |
| `text.critical` | Critical_600 | `#D92130` |
| `bg.warning` / `icon.warning` | Warning_300 | `#E2B203` (gold — never orange) |
| `text.info` | Info_600 | `#6D17CE` |

## Figma MCP Tools for Extraction

When the user shares a Figma URL, extract the node ID from `node-id=25-4247` → `25:4247`, then:

- **`get_design_context`** — Extract design tokens, layout, and generated code from a node
- **`get_variable_defs`** — Get exact variable names and their resolved values
- **`get_metadata`** — Get the full node tree structure
- **`get_screenshot`** — Get a visual screenshot of a node

## Available Figma Components (Instance-Ready)

These exist as named components/instances in Wiom Figma files:
- `Top app bar`
- `Chat Top app bar`
- `NEW Sticky Top Bar`
- `Chat Messages A11`
- `Chat Typing Field`

**Input-Field does NOT work** — always use raw FRAME + TEXT nodes for input fields.

## SVG Logo Assets

Available in the `vyom-design-generator/` directory:
- `upi-logo.svg` / `upi-logo-clean.svg` — UPI logo
- `npci-logo.svg` — NPCI logo
- `gpay-logo.svg`, `phonepe-logo.svg`, `paytm-logo.svg` — UPI app logos
- Wiom Partner+ logo SVG is embedded in generation scripts

## Key Files

| File | Purpose |
|------|---------|
| `code.ts` / `code.js` | Plugin backend (TypeScript source + compiled JS) |
| `ui.html` | Plugin UI |
| `bridge-server.js` | Bridge server |
| `design-system-catalog.json` | Component & token catalog |
| `manifest.json` | Figma plugin config |
| `tsconfig.json` | TypeScript config |

After editing `code.ts`, always compile: `npx tsc` — then user must close and reopen the plugin in Figma to load the new `code.js`.
