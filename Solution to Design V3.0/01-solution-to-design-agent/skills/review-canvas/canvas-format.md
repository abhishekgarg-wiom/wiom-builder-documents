# Canvas format (Design canvas artifact type)
> **In plain words** · The file rules the review canvas follows (files, screen frames, flow arrows).
> - **What you need to do:** nothing. This is a reference for the agent building the canvas.

Output folder: `<run>/<app>/review-canvas/src/project/` (built), `<run>/<app>/review-canvas/flat/project/` (published). `kit/build.py` and `kit/flatten.py` write both; this file is the contract they follow.

## Files
- `project/canvas.json`:
  `{"v":3,"createdOnFiles":{"v":1,"at":"<UTC now>"},"title":"<slug or feature>: all screens","launch":{"view":"canvas"},"pages":[...],"boards":{...},"order":[...],"notes":{},"designSystems":[]}`
  - `boards`: one entry per artboard file, keyed by its path under `project/`: `{"x","y","w","h","title","page"}` in CSS px (frames 40 to 8000 px; 120 px between frames). `order` = the same paths. The first artboard is `Main.dc.html`.
  - `pages`: `[{"id","name"}]`, ids `[A-Za-z0-9_-]{1,40}`, at most 40. Use pages to group cases (one page per main journey, one for the overview, one for Messages).
  - `notes` optional: `{"<id>":{"x","y","text","w","fill":"pink","size":"m","page":"<id>"}}` (stickies).
- One `.dc.html` per artboard. Path segments start with a letter/digit/_, then letters, digits, `.`, `-`; ends `.dc.html`; unique stems.

## One artboard: exact skeleton (each rule fails silently if broken)
```html
<!doctype html>
<html lang="hi">
<head>
<meta charset="utf-8">
<title>Short name</title>
<script src="./support.js"></script>
</head>
<body>
<x-dc>
<helmet>
<style>
body{margin:0}
</style>
</helmet>
<div style="position: relative; width: 2400px; height: 1400px; ...">
  ... content ...
</div>
</x-dc>
<script type="text/x-dc" data-dc-script data-props='{"$preview":{"width":2400,"height":1400}}'>
class Component extends DCLogic {
renderVals() { return {}; }
}
</script>
</body>
</html>
```
Rules: keep the `support.js` line exactly; close every element, quote every attribute; root fixed at the frame's w x h and equal to `$preview`; inline `style` for everything (helmet only for body margin, font `<link>` to Google Fonts css2, `a` colours); no `{{expressions}}` (no holes needed at all: write literal markup); never script-built UI; no iframes; icons are inline stroke SVG or Material Symbols Rounded via Google Fonts `<link>` (never emoji); images only from `/_blob/<id>` urls the operator gives (you may not upload: if a real screenshot is needed as a picture, list it in `ASSETS_NEEDED.md` with its local path and put the placeholder token `__ASSET:<filename>__` as the `src`; the operator uploads and substitutes). Text contrast 4.5:1. Real `<button>`/`<input>` elements inside the phone mockups (static is fine).

## Diagrams on a canvas (flow arrows): exact rules
(verbatim from the type's diagrams.md)

Build a diagram from separate elements, never as one `<svg>`. Everything sits in ONE host, a `<div>` with `position: relative` and a px `width` and `height`, each element placed in it by inline `position: absolute; left; top` in px. When the diagram is the whole artboard, the host IS the artboard's root element and the title is one more placed element; keep every element 64px inside the root's edges.

Write every element out as literal markup. File order is paint order: background bands first, then every arrow, then cards (here: phone screens), then labels.

- Card: a `<div>` with inline width, height, box-sizing: border-box. (Here the "cards" are phone frames 360x800 holding the screen; they may contain child divs since they are screens, not diagram labels.)
- Arrow: one small `<svg>` per STRAIGHT segment. The svg spans the arrow from tail to TIP; the path stops 2 stroke-widths short of the tip, under the head. Each arrow carries its own `<defs>`, its marker id unique in the file (`dc-arrow-head-filled-1`, `-2`, ...). Give each `role="img"` and an `aria-label` saying what it joins and when. On a bent arrow, name the segment with the head and give the others `aria-hidden="true"`.
- Bent arrow: chain of straight segments, head on the last only.
- One to many (branch, e.g. "save" > on its way / refused / name taken): a line out of the parent to the middle of the gap, a line across there, then an arrow into each child.
- Label on an arrow ("taps ठीक है", "refused", "after 30 min"): its own small `<div>`, `font-size: 13px; line-height: 16px`, 8px or more clear of lines and cards: above a line at y its top is y-28, below it y+12; beside a vertical line at x its left is x+12. Width just over the text, text-align center.
- Arrows leave the middle of a card edge; tip stops 1px short of the target edge middle. Horizontal/vertical segments only, through gaps, never across a card. Gaps 96px+ where a line runs, wider where a label sits (label width + 16).

Numbers: for a segment with left/top end (x,y), length n, head h = 2*stroke-width (4 at stroke-width 2), 0 without head:
- horizontal: `left: x; top: y-4`, `width="n" height="8"`, path `M 0 4 L n-h 4` pointing right, `M n 4 L h 4` pointing left
- vertical: `left: x-4; top: y`, `width="8" height="n"`, path `M 4 0 L 4 n-h` pointing down, `M 4 n L 4 h` pointing up
`width`/`height` attributes, `viewBox` and style width/height carry the same two numbers.

Example arrow (copy every attribute):
```html
<svg role="img" aria-label="From Change password to Change requested, on save" width="159" height="8" viewBox="0 0 159 8" preserveAspectRatio="none" style="position: absolute; left: 264px; top: 156px; width: 159px; height: 8px; overflow: visible; fill: none; stroke: #8a8378; stroke-width: 2; stroke-linecap: round; stroke-linejoin: round"><defs><marker id="dc-arrow-head-filled-1" orient="auto" markerWidth="5" markerHeight="5" refX="2" refY="2" overflow="visible"><path d="M0 0 L4 2 L0 4 Z" fill="#8a8378" stroke="none" style="stroke: none; fill: #8a8378; fill: context-stroke"/></marker></defs><path d="M 0 4 L 155 4" marker-end="url(#dc-arrow-head-filled-1)"></path></svg>
```
