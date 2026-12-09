# Draft screens: today vs proposed
> **In plain words** · How the agent draws the rough proposed screens shown beside today's real ones. Rough on purpose: Solution to Design draws the real ones.

At step 6b, for each concept, draw the **2 to 4 key screens** where it changes today's app most (the ones a problem owner must see to understand it). Nothing else.

- **One file per screen:** `<run>/drafts/<concept>-<n>.html`, 360 × 780, linking `01-concept-agent/formats/draft-kit.css` by absolute path. Start from today's screen when one exists: put it as the `.base` background (`today/<id>.png`), then `.fade` only the part that changes and draw the change on top with the kit's classes. A screen that does not exist today is drawn on the plain surface.
- **Wiom design system only:** the kit's tokens and parts (top bar, strip, card, bubble, button, chip, row, badge, sheet). The rules in the side's `design-rules.md` (`lanes/<builder>/00-shared/skills/wiom-*-ux/`) hold. No new colours, fonts or icons; an icon is a short word in grey if needed.
- **Words:** Hindi where the app speaks Hindi, kept short, taken from today's app where it already says it. Mark it rough: final words are Solution to Design's.
- **Mark what is new** with the class `new` (a dashed pink outline). Keep `.draft-tag` (DRAFT) on every screen.
- **Render:** `python3 01-concept-agent/checks/render_drafts.py <run>` writes `drafts/<name>.png` beside each file (a PNG of 720 × 1560).
- **On the page:** each concept's `drafts` list pairs a draft with the today screen it changes: `{"draft": "drafts/A-1.png", "today": "chat-home" | null, "caption": "<=6 words", "note": "<=15 words: what changed and why"}`.

## The click-through prototype (by default)
At step 7, always build it before the page: the **main flow of each concept** (one flow per concept, about 15 minutes). More flows only when someone asks ("Prototype: <flows>" in a reply); add them to the same `prototype.json` and republish at the same link.
- Draw any extra draft screens the flow needs, the same way.
- Write `<run>/prototype.json`: `{"flows": [{"name": "<=6 words", "concept": "A", "steps": [{"img": "drafts/A-1.png" | "today/<id>.png", "caption": "<=8 words", "tap": [x1, y1, x2, y2] in the image's pixels | null}]}]}`. A step's `tap` box leads to the next step; the last step has none.
- `python3 01-concept-agent/checks/build_prototype.py <run>/prototype.json` makes `PROTOTYPE.html` (a phone to tap through, Next and Back, a flow picker). Publish it beside the concept page and add its link to `concept.json` as `prototype_url`.
