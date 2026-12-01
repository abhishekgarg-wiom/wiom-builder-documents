# Storyboard kit: parts and tokens

Status: **v1.0 DRAFT, awaiting Ashish Agrawal's lock** (written 2026-11-26). Read by storyboard-agent (S4d) to draw screens, and by ui-elements (F3) as the first guess for each slot's component under override 8. Paths are relative to the root of `Solution to Design V2.0/`.

Contents: 1 What the kit is · 2 Screens · 3 Parts · 4 Tokens · 5 What the kit does not have

## 1. What the kit is

`storyboard.html` beside this file draws phone screens (360 × 800, the design system's preview frame) from the parts below, with the copied design system's own values. Every part names the design-system component it stands for, so a storyboard screen reads as the component the build will use. It is a **sketch for a decision**, not a spec: sizes and colours are the design system's, but a part never claims a variant, state or token the components lane has not chosen. ui-elements decides the real component at F3 and may replace the kit's guess, under its own rules.

The design system: `csp-design-builder/02-implementation-design-agent/skills/wiom-design-system/skills/` (components under `components/`, values under `wiom-design-foundations/references/`).

## 2. Screens

A screen in `storyboard.json` is one of four kinds (format: `01-solution-to-design-agent/formats/storyboard-format.md` §3).

| Kind | What it draws | Stands for |
|---|---|---|
| kit screen (`top_bar`, `progress`, `body`, `bottom`) | status bar, top bar, progress, the body's parts top to bottom, a bottom button bar | a new screen: `wiom-top-bar` (Small, 64 dp, `type.title.lg`), `wiom-progress-indicator` (linear, Sm 4 dp), `wiom-cta` in the action bar |
| capture screen (`capture` + `inserts` / `overlays`) | a shipped screen's S2 capture, cut at each insert's `y` with the new parts placed there, or new parts laid over it at `x, y, w, h` | a shipped screen extended. New parts are outlined in blue and labelled NEW |
| sheet (`sheet.over`) | another screen under a scrim, with a bottom sheet: handle, title, divider, lines, button group | `wiom-bottomsheet` (top corners `radius-xlarge`, header `type.heading.md`) |
| push (`surface: "push"`) | the Android notification shade with the app's notification | an Android push; the shade is the system's, not Wiom's |

## 3. Parts

| `type` | Fields | Stands for (component, tokens) |
|---|---|---|
| `title` | `text`, `size` lg (default) or md | page title `type.heading.lg` 24/32 Bold; md `type.heading.md` 20/28 Bold |
| `text` | `text`, `style` body (default), subtle, small | `type.body.lg` 16/24 `text.default`; subtle `type.body.md` 14/20 `text.subtle`; small `type.body.sm` 12/16 `text.subtle` |
| `link` | `text` | `wiom-cta` Tertiary, `type.label.lg`, `text.brand` |
| `card` | `parts` | card container: `bg` white (Gray_50), `stroke.default`, `radius-large` 16, padding `space-16` |
| `status` | `tone`, `text`, `size` md or lg | a status line: 8 dp dot (`radius-full`) in the tone's colour + `type.label.md`; lg 12 dp dot + `type.heading.md`. Warning shows the warning glyph (`icon.warning`) instead of a dot |
| `badge` | `tone`, `text` | `wiom-badge` Small: `radius-tiny` 4, padding 4 × 8, `type.label.sm`, the tone's `bg.*.subtle` / `text.*` pair |
| `note` | `tone`, `text` | an inline notice: the tone's `bg.*.subtle`, `radius-medium` 12, `type.body.md` |
| `list` | `items` [{`title`, `meta`, `chevron`, `key`, `when`}] | `wiom-list-item` Default: primary `type.body.lg`, secondary `type.body.sm` `text.subtle`, trailing 20 dp `chevron_right` `icon.brand`, 48 dp min height, in a card group |
| `radios` | `items` [{`text`, `on`}] | `wiom-list-item` Radio rows with `wiom-selection-controls` Radio (24 dp, `stroke.strong`; selected `bg.brand` with a 10 dp dot) |
| `choices` | `items` [{`text`, `on`, `chevron`}] | a selectable option card: `stroke.subtle`, `radius-medium`; selected `stroke` 2 dp `bg.brand` on `bg.brand.subtle` (Brand_100); trailing radio or chevron |
| `field` | `label`, `value` | `wiom-input-fields`, read only: label `type.label.md` `text.subtle`, value box `bg.subtle`, `radius-medium` |
| `row` | `title`, `sub`, `aside` | a card's head row: `type.title.sm` 16/24 Bold, sub `type.body.md` `text.subtle`, aside `type.body.sm` |
| `notice` | `title`, `body`, `time`, `unread` | a bell-inbox row: unread dot `bg.brand`, `type.title.sm`, `type.body.md`, time `type.body.sm` `icon.nonAction` |
| `summary` | `label`, `status` {`tone`, `text`}, `chevron` | a compact summary row in a card: label `type.body.sm`, a status line, a chevron |
| `tile` | `label`, `status` | a small tile laid over a shipped tile: label `type.body.md`, a status line |
| `header` | `title`, `sub`, `badge` | text laid over a shipped header band; the band's colour comes from the capture (overlay `bg`) |
| `door` | `text` | an inline link row: `type.label.md` `text.brand` + chevron, inside a card |
| `buttons` | `items` [{`text`, `kind`, `key`}] | `wiom-cta`: Primary (`bg.brand`, `text.onBrand`), Secondary (2 dp `stroke.brand`, `text.brand`), Tertiary; 48 dp, `radius-large`, `type.label.lg` |
| `gap` | `h` | vertical space in px, on the 4 px grid |

Every part, list item and button may carry:
- `key`: a name a step's `tap` points at; that element gets the pink tap ring in the strips and is the tap target in the tap-through.
- `when`: `{"DD-<n>": "<letter>"}` or a list of letters: the part shows only under those picks. This is how one screen carries every option of a decision.

`tone` is one of `positive`, `warning`, `info`, `critical`, `neutral`, `brand`.

## 4. Tokens

The kit's colours, from `wiom-design-foundations/references/color/primitives.md`. Nothing else is used on an app screen, except an overlay's `bg` read from the capture it sits on (a shipped surface the design system does not list, such as a header band) and the Android shade of a push.

| Kit variable | Value | Design-system token |
|---|---|---|
| `--w-brand` | #D9008D | Brand_600: `bg.brand`, `text.brand`, `icon.brand` |
| `--w-brand-subtle` | #FFE5F6 | Brand_100: `bg.brand.subtle` |
| `--w-bg` | #FAF9FC | Neutral_50: `bg.default` |
| `--w-bg-subtle` | #F1EDF7 | Neutral_100: `bg.subtle` |
| `--w-bg-muted`, `--w-stroke` | #E8E4F0 | Neutral_200: `bg.muted`, `stroke.default` |
| `--w-stroke-subtle` | #D7D3E0 | Neutral_300: `stroke.subtle` |
| `--w-stroke-strong` | #473F55 | Neutral_800: `stroke.strong` |
| `--w-text-subtle` | #5C5570 | Neutral_700: `text.subtle` |
| `--w-icon-na` | #898296 | Neutral_500: `icon.nonAction` |
| `--w-text` | #161021 | Neutral_950: `text.default` |
| `--w-white` | #FFFFFF | Gray_50: `text.on*`, card surface |
| `--w-pos`, `--w-pos-subtle` | #008043, #E1FAED | Positive_600 `text.positive`; Positive_100 `bg.positive.subtle` |
| `--w-warn`, `--w-warn-subtle`, `--w-on-warn` | #E2B203, #FFE9A1, #372902 | Warning_300 `icon.warning`; Warning_100 `bg.warning.subtle`; Warning_900 `text.onWarning` |
| `--w-info`, `--w-info-subtle` | #6D17CE, #F1E5FF | Info_600 `text.info`; Info_100 `bg.info.subtle` |
| `--w-crit`, `--w-crit-subtle` | #D92130, #FFE5E7 | Critical_600 `text.critical`; Critical_100 `bg.critical.subtle` |

Type: Noto Sans (`typography.md`), with Noto Sans Devanagari for Hindi on the web; sizes and weights as in §3. Radius: `radius.md` (4, 8, 12, 16, 24, full). Spacing: `spacing.md` (4, 8, 12, 16, 24).

## 5. What the kit does not have

A screen that needs a component the kit lacks (a dialog, a toast, tabs, a loader, an input being typed in, a chat state) is drawn with the closest part and raises `SB-PART-MISSING <step id> — <component>` in `STORYBOARD.md`'s flags; the page shows it as drawn. Adding a part to the kit is a change to this folder (a new kit version through a pull request), never a one-off in a run.
