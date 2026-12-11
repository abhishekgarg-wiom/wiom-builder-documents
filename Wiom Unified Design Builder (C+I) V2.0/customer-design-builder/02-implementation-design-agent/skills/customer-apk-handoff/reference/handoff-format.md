# handoff.json and the flow file

Two files drive a handoff. The **flow file** tells `capture.py` how to walk the APK. **`handoff.json`** holds what a person has to write: sources, differences, gaps, checklist, questions. Everything the prototype shows comes from the capture folder that the flow file produces.

`examples/diwali-2026/` holds a complete pair.

## Flow file (input to `capture.py run`)

```json
{
  "package": "com.wiom.csp.mock",
  "steps": [
    {"id": "reset", "capture": false, "before": [
      {"shell": "pm clear com.wiom.csp.mock"},
      {"shell": "monkey -p com.wiom.csp.mock -c android.intent.category.LAUNCHER 1"}, {"wait": 7},
      {"permissions": {"notifications": "Allow", "location": "While using the app"}},
      {"tap": {"text": "🐛"}, "then_wait": 10}
    ]},
    {"id": "fpn", "title": "FPN overlay", "file": "FpnOverlay.kt", "after_wait": 1},
    {"id": "browser", "title": "Offer page, in Chrome", "from": "fpn",
     "tap": {"text": "₹200 एक्स्ट्रा कमाई हर इंस्टालेशन पर"}, "after_wait": 9,
     "code": "DiwaliSupplementBanner.clickable → startActivity(Intent(ACTION_VIEW, …))"},
    {"id": "fpn_back", "from": "browser", "key": "BACK", "same_as": "fpn", "code": "Back leaves Chrome."}
  ]
}
```

| Field | Meaning |
|---|---|
| `id` | Screen id. It becomes `<id>.png` and `<id>.xml` |
| `title`, `file`, `note` | Shown in the prototype's screen list and the capture record |
| `from` | The screen this step starts on. It makes a link `from → id`. With `tap`, the link is a tap target in the prototype, where the tapped element was; with `key: BACK`, it is what the prototype's Back button does |
| `tap` | Selector of the element tapped on `from`: `text`, `text_contains`, `desc`, `desc_contains`, `resource_id`, `bounds` ([x1,y1,x2,y2] px, for screens that cannot be dumped), `xy`, `index` |
| `key` | `BACK`, `HOME`, `ENTER` or a keycode, in place of a tap |
| `same_as` | The step lands on a screen already captured. The link is recorded, no new capture is taken |
| `before`, `after` | Actions: `wait`, `tap`, `key`, `swipe`, `shell` (adb shell command), `permissions` (phrase → button) |
| `capture: false` | A setup step: run its actions, record nothing |
| `code`, `prd` | What the code does on this transition, and any PRD conflict. Shown in the prototype's log |

`capture.py run FLOW OUT --from <id>` resumes at a step and keeps what is already in `OUT/flow.json`.

**Blocked screens** are added to `OUT/flow.json` by hand, after the run, under `"blocked"`: `{"id", "title", "file", "reason"}`. The reason names what stopped the capture and quotes the log line that shows it.

## handoff.json (input to `build_handoff.py`)

Paths are relative to `handoff.json`.

```json
{
  "capture": "apk-capture",
  "truth": "apk-truth/APK_TRUTH.json",
  "page": {
    "title": "…", "brand": "…", "eyebrow": "…", "headline": "HTML, <em>accent</em> allowed", "lede": "…",
    "meta": [["Prepared", "3 Nov 2026"]],
    "sources": [{"k": "PRD · owner", "t": "Title", "d": "version, date"}],
    "facts": [{"html": "<b>₹200</b> per support", "ref": "C-27"}],
    "status": [{"tone": "ok|warn|bad", "title": "…", "items": ["…"]}],
    "proto_intro": "…", "footer": ["…"],
    "kind": "built-app", "ticket": "STA-128", "links": {"everyone": "https://…", "canvas": "https://…"}
  },
  "prototype": {
    "start": "fpn",
    "groups": {"CC-4": {"title": "Not applied in 30 minutes", "theme": "late"}},
    "themes": {"late": "Called off, or applied late"},
    "order": ["fpn", "browser"],
    "measure": {"fpn": {"text_contains": "₹200 एक्स्ट्रा", "label": "DiwaliSupplementBanner"}},
    "compare": {"fpn": {"img": "src/spec_fpn.png", "label": "the spec screenshot"}},
    "live": {"browser": {"page": "offer", "top_dp": 106}},
    "pages": {"offer": {"file": "src/offer.html", "hooks": [
      {"selector": ".close-btn", "log": "what the code does", "prd": "", "toast": "what the user sees"},
      {"selector": ".cta-btn", "go": "browser_cta", "log": "…"}
    ]}}
  },
  "sections": [ … ]
}
```

- **kind, ticket, links** (S2D hand-over, 2026-12-11): `kind: "built-app"` makes this the hand-over page "the built app, every screen": the title becomes `<ticket> <brand>: the built app, every screen`, the page opens with an "Also see" strip linking `links.everyone` and `links.canvas`, and the build stops without both links. Other pages: links optional.
- **groups, themes** name the screen list's groups: each flow's plain title and theme, and each theme's title in list order. Left out, groups show the code only.
- **start** is the screen the prototype opens on. Left out, it is the first captured screen. **order** is the prototype's screen list, and the gallery's order. Left out, it is every captured screen in capture order. When given, it must hold every captured screen: the parity report fails on one left out, and the build stops on a name that was not captured.
- **measure** finds the UI-dump node whose text contains `text_contains`, takes its smallest clickable container as the component, and measures in dp: its size, its sides, and the gap to the nearest dumped element above and below. Compose merges plain containers out of the UI tree, so a gap is to the nearest *dumped* element. Say so when you quote it, and give the spacer from the code beside it.
- **compare** lays another image over a capture, with an opacity slider. Use it for the spec's or builder's screenshot of the same screen.
- **live** runs a web page (the same file the APK opens) on top of its capture, from `top_dp` down, so its own controls work. **hooks** intercept clicks on a selector: log what the APK's code does, show a toast, or `go` to a captured screen. Tap targets inside a live area are hidden while the live page runs.

### Sections

Each section has `id`, `kind`, `eyebrow`, `title`, optional `nav` (short name for the top bar), `intro` and `note` (HTML).

| kind | Fields | Renders |
|---|---|---|
| `screens` | none | Gallery of every capture, and the capture record with measurements and blocked screens |
| `table` | `columns`, `rows` (HTML cells) | A table: APK vs spec, copy checks, any list |
| `kv` | `cards: [{title, items: [[key, html]]}]` | Definition cards: component anatomy, behaviour |
| `tokens` | `colors`, `type`, `spacing`: `[[token, used for]]`, optional `extra` | Values looked up in `APK_TRUTH.json`. A token the APK lacks shows "Not in APK" |
| `code` | `tabs: [{t, src, meta, code}]` | Tabbed code with copy. Mark each tab's source: APK (from the decompile), spec, PRD |
| `mermaid` | `code`, optional `table` | A diagram (rendered by the Artifact viewer) and an optional table |
| `gaps` | `columns` (after #, severity), `rows: [[sev, …cells]]`, `prefix` | Severity-filtered gap register. `sev`: `b` blocker, `h` high, `m` medium, `l` low, `q` question |
| `checklist` | `groups: [[title, [[text, status]]]]` | Tickable list; `status` is `ok`, `fail`, `blocked` or `open` in the APK |
| `questions` | `items: [[question, who]]` | Numbered open questions with their owner |
| `html` | `html` | Anything else, as written |

The standard order is: screens, APK vs spec, component, web page and copy, tokens, code, lifecycle, gaps, checklist, questions.

## What the build writes

`build_handoff.py handoff.json OUT/handoff.html [page link]` writes three files into `OUT/`:

| File | Is |
|---|---|
| `handoff.html` | The page. It opens with the interactive prototype: a phone frame of the APK's captures, with a tap target for each recorded tap. In S2D (`kind: "built-app"`) it is published as "the built app, every screen"; the tech hand-over is `handoff.md`, never a page |
| `handoff.html.parity.md` | The page against the APK: every captured screen shown as its capture and present in the prototype, every blocked screen listed with its reason, every link a recorded tap. Its Prototype lines give the screen it opens on, the number of tap targets, and which screens are reached by tapping from the first screen. Must say PASS |
| `handoff.md` | The review file: the page's header, sources, sections, gaps, checklist and questions as Markdown, with a link to each capture. For reading and commenting where the page cannot be opened |

The page link is optional and changes only the review file, which then names the published page. Pass it on the rebuild that follows publishing. HTML in `handoff.json` cells is turned into Markdown (`<b>`, `<code>`, links); other tags are dropped, so keep cell content readable without them.
