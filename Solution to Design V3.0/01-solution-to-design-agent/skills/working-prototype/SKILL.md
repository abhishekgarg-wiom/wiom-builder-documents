---
name: working-prototype
description: The one prototype format of the Solution to Design agent, as a reusable kit - every channel's phone side by side (app, WhatsApp, lock screen, SMS), a panel where the viewer plays the other people, step and replay, solution notes, a flow chart tab, and five modes of the same page (first idea, review1 with A/B/C switches, review2 and review3 with the real captures, final with test mode). A run supplies data files; build.py makes one self-contained HTML file. Use at S1c, S4f, F9/E9 (the Review 2 and 3 page) and X1 (the prototype for everyone), or when asked to "build the working prototype", "republish the prototype in review2 mode", "make the everyone page".
---

# Working prototype kit: one format for every stage

Status: **v1.0 DRAFT** (2026-12-07, from the procedure owner's words: "we can keep using this format wherever it is possible in the whole process"; "for the review 1 we shall have reason/objective for the suggestion to choose so user can decide between the A/B/C based on objective rather than visual subjective thing"; "we can [add a] flow chart for the flow some where but dont change the existing look and all ... this chart can stay in the hand off also"). Built from the PLA-284 Review 1 and hand-over prototypes. Paths are relative to the root of `Solution to Design V3.0/`. Read this file only when you build or rebuild the page.

## 1. What it is

One HTML page, the same look at every stage: a top bar (title, the stage tag, the links to the review canvas and the built app screens when set, Flow chart, Test mode in final, Solution notes, Restart); the left panel (Choices, Case & stages, Simulator, Log; the open questions sit under Choices, or on their own tab when there are no choices); every channel's phone side by side on desktop, each with an on/off switch; a step bar under the phones (Back, Next step, Replay, Real app). Tablet: one phone with channel tabs, panels below. Phone (under 700 px): the phone full screen, panels behind a bottom bar. The viewer plays everyone except the customer from the **Simulator** (one card per person: the partner, payments, the system, time passing); the customer's own taps on a phone button move on when the next step names that tap.

| Mode | Stage | What changes |
|---|---|---|
| `first` | S1c, the quick first idea | From the PRD alone; draft lines; the open questions in their own tab and in the notes; choices as switches if any |
| `review1` | S4f, Review 1 | Draft lines; every open decision an A/B/C switch beside the phones that redraws them and jumps to the first screen it changes, the suggested one on, with its four rows and "Why <letter>"; the reviewer's reply (§1a) |
| `review2` | runs started before the 2026-12-10 update only (from the 2026-12-10 update, Review 2 is on the review canvas, `01-solution-to-design-agent/skills/review-canvas/SKILL.md`) | Built in the app: "See it in the real app" on each step (the capture of the pass-F APK), steps changed since the last review marked; the Decided list |
| `review3` | E9, Review 3 | As review2, with every unusual situation |
| `final` | X1, the prototype for everyone | Decisions fixed (Decided list), final words only, every situation, test mode (expected result, Pass / Fail / Note kept in the browser, progress, "Copy test report" naming the APK) |

**Moving between cases** (procedure owner, 2026-12-09: "navigation for each case and testing cases should be easy ... it switch the tab sometime i dont need it and it doesn't switch wherever i need it"). A case bar above the side tabs always says where you are (group, case n of all, step, how many seen) with Previous case / Next case. Back on a first step and Next on a last step cross into the previous and next case, in the list's order (also the arrow keys and the phone bar). **Case & stages** (procedure owner, 2026-12-10/11, modelled on the PLA-284 prototype's look): the cases as chips under their group, then **Jump to stage** with every case open, each case a small heading and its stages numbered with a grey line under each; a stage or case a choice changes carries a **Choice n** tag (pink, green once picked); any stage plays its case from there; the playing stage carries its note. The side tab never changes by itself: picking a case keeps the list open, its groups stay as you left them, the case playing is tagged and seen ones ticked. Only a button whose answer lives in another tab opens it (Test mode, a note's Show, a choice's Open). On one phone (tablet, phone) the channel stays put while it gets something at that step, else it moves to where the new message arrived.

### 1a. The reviewer's reply (review1, review2, review3)

The reviewer gives their input on the page itself (procedure owner, 2026-12-09, STA-128: "i want to choose anything between A/B or anything new i want to proposed"; "selecting a/b/c in the prototype artifact should redirect me to the updated screen"). `kit/feedback.js`:
- **A switch shows its change.** Flipping A, B or C plays the first step that option changes (the one on screen if it changed, else this case, else any case) and flashes the phones; a `no_screen` decision says so.
- **Your pick** under each switch: **Pick** the option on, or **Something new** with a box for their own idea (it can mix options). Unpicked choices are outlined pink, picked green.
- **Your note** under the playing stage in Case & stages, saved with the options on at that moment.
- **Your reply** (top bar, a bar under the left panel, Reply on phones): every choice, note and other note, "Take the suggestion for the rest", the answer (**Lock it** or **Not yet**; any change makes it Change), and **Copy my reply**. Its first line names the stage from the mode: "Review 1 reply", "Review 2 reply" or "Review 3 reply". Kept in the browser; nothing is sent. The builder pastes it in chat; phase 1 Gate W·V reads it (picks rule, "Something new" and notes are change notes).

The Flow chart tab is in every mode: an overview of all journeys (decisions as diamonds, labelled arrows, end states in bold boxes, the main path in brand colour), plus one chart per journey with its situations branching off the step they start from. Clicking a box plays that step on the phones. Inline SVG drawn from data, no library.

## 2. Files

`kit/` (never edit per run): `engine.js` (modes, words, choices, the player), `views.js` (the phones), `panel.js` (panels, notes, test mode), `chart.js` (flow chart), `main.js` (layout, events), `selftest.js`, `style.css` (Wiom tokens and the look), `shell.html`, `fonts/` (Noto Sans Latin and Devanagari, a Material Symbols Rounded subset), `build.py`. `example/` is a made-up example of every data file (a bill reminder); copy its shape, never its content.

A run keeps its data in `<run>/<app>/prototype/data/` (or `<run>/prototype-data/` before the app is known) and builds into the run folder.

## 3. The data contract

All files JSON, UTF-8. A string a person reads on a phone is one of: `"@key"` (a line of the words file), `"~text"` (today's app text, a stand-in), or plain text (a draft line). Plain text is fine in `first` and `review1`; in `final` it fails the build. Any object in a list may carry `"if": "DD-2=b"` (or `"DD-2=b|c, DD-3=a"`): it shows only when those options are on, which is how a switch redraws the phones.

**`page.json`**: `title`, `about` (one paragraph), `goal` (the PRD's measure, in plain words; it labels the goal row), `channels` (any of `app`, `wa`, `push`, `sms`), `groups` (`[{id, title}]`, the plain theme of each situation group), `rules` (lines every screen keeps), `standins`, `questions` (`[{q, who, meanwhile}]`, the open PRD questions), optional `clock`, `date`, `chat`, `whatsapp`, `sms_sender`, `max_messages` (default 3), `lang`, `code_regex`, `canvas_url` and `built_app_url` (below). Any web address in a line the page shows outside the phones (about, the brief, a case's who, when and ends, a caption, an expected result, a decision's rows and why, rules, questions, stand-ins) is drawn as a link that opens in a new tab; write the bare `https://...` address, never HTML. An empty value shows nothing; the kit never fills a gap with a dash.

**`cases.json`**: `{"cases": [...]}`, one per main journey (`"kind": "journey"`, the workflow's `HF-` id) and per unusual situation (the `CC-` id, `group`, and `"from": [journey id, step index]`, the step it branches off; optional `"trigger": {who, act}`, its button in the Simulator). Each has `title`, `who`, `when`, `ends` (plain) and `steps`. A step: `title`, `caption`, `expect` (what the screen should do, for test mode), `by` (`{who, act}` the event that brings it, and `tap` when it is the customer's tap on a button), the channel content, `shots` (capture ids, review2 on), `changed` (what changed since the last review, review2 and review3).
- `app`: `{"chat": [messages]}` adds to the chat and shows it; `{"screen": {...}}` shows a screen; plus optional `dialog` (`{icon, title, body: [], buttons: []}`) and `toast`.
- A draft screen **on a shipped-app capture**: `{"capture": "<capture id>", "alt", "over": [{x, y, w, h, "new": true, "clear": true, "blocks": [...]}]}`. The capture (from `--images <app>/baseline`, else `DATA/images/`, else `--captures`; embedded half size as WebP, in every mode) fills the phone; each `over` part sits on it at x, y, w, h (px of the 360 x 784 phone screen) on a plain card (`clear`: no card); `new` outlines it as new or changed with a "New" tag. Use it for every shipped screen the solution extends, as the storyboard draws it. An inline picture in a screen is the `img` block (`src`).
- A message: `{"text", "buttons": []}`, or `{"text", "user": true}` for what the customer types.
- A screen: `{"bar": title, "blocks": [...], "foot": [buttons]}`. Blocks (`type`): `h`, `h2`, `p`, `pl`, `card` (`rows: [[label, value]]`, `tone: "brand"`), `note` (`tone: pos|neu|warn|crit`, `icon`), `row` (`icon, title, sub, hl`), `badge`, `icon` (a big icon badge, `tone`), `btn` (`kind: pri|sec|ter`), `input` (`label, value, placeholder, help, error, state`), `list` (`items`), `img` (`src`, a capture), `skeleton`, `spinner`. These are the design system's parts drawn plainly; anything else is a stand-in, said so in `standins`.
- `wa`: messages; `push`: `{title, body}` (one per event); `sms`: messages. At most `max_messages` per event per channel.
- Icons: only `arrow_back attach_file bolt call call_end chat check check_circle chevron_right close description done_all error expand_more help help_outline home info lock mic mood notifications open_in_new percent person play_arrow power_settings_new receipt_long router schedule search send sms smartphone support_agent toggle_off toggle_on tune verified videocam visibility wifi` are in the font subset; the selftest fails an icon that falls back to its name.

**`brief.json`** (required in `review1`; shown whenever present): the designer's brief, what a designer must know before reviewing (procedure owner, 2026-12-10: "at the review 1 stage designer should be able to review the design ... problem objective jtbd functional, emotional and social should be there, flow chart of today etc"). `problem`, `objective` (`measure`, `today`, `target`), `customer`, `jobs` (`functional`, `emotional`, `social`, each "When …, I want …, so …"), `solution` (at most 150 words), `helps` (lines), `today_flow` (`steps` `[{l, who, pain}]`, at least one with `pain`, `end`, `branches` `[{at, if, l}]`), optional `today_screens` (`[{capture, name}]` from `--images`). Shape and checks: `kit/brief.py`. Written from the workflow's Review brief, parts 1 to 7 (and CONCEPT.md when the run started from it). The page shows it as **Before you review**: a top-bar button, the top of the notes (with "What you decide here"), opened once by itself on a reviewer's first visit in `review1`, and a **Today** tab first in the flow chart (where it breaks in red). The review canvas reads the same file.

**Links to the review canvas** (from the 2026-12-10 update): `page.json` `canvas_url` (the review canvas link: top bar **See all screens**, **Design canvas ↗** in `final`) and, per case in `cases.json`, `board` (its board's anchor, e.g. `em-main`: **On the canvas** in the case bar). Set them once the canvas is published, and rebuild. The page reads `case`, `step`, `reply`, `brief`, `ptab` from the link's `#` part too (`#case-<id>-step-<n>`, in every mode, `final` included), so the canvas's Play links open the right case at the right step.

**Three linked pages** (2026-12-11): `built_app_url` (the built app, every screen) adds **Built app screens ↗** after the canvas link and in the notes; `final` needs both links.

**`decisions.json`**: `{"decisions": [{id, q, sug, pick, why, opts: [{k, t, goal, effort, risk, team}]}]}`. Every option carries the four objective rows: **effect on the goal** (the PRD's measure), **customer effort** (taps, messages, waits), **risk** (money or trust), **team effort** (backend or ops). Where a value is not known: "Not measured.", never invented. `why` is the reason for the suggested option (shown as "Why A"). `pick` is the ruled option (needed in `final`; review1 shows `pick` or else `sug` on). A decision that changes no screen carries `"no_screen": true`. The rows come from the workflow's §6 and §0 part 8 (`01-solution-to-design-agent/formats/workflow-format.md`).

**`flowchart.json`**: `{"overview": {w, h, caption, nodes: [{id, x, y, t, l, go, happy}], edges: [[from, to, label, happy, [[x, y] bends]]]}}`. `t`: `start`, step (default), `dia` (a decision), `end`; `go: [case id, step index]` plays it; `happy: true` draws it in brand colour. Lay it out by hand, left to right, about 170 px a column. Per-journey charts are drawn from `cases.json`.

**Words**: `words.json` (`{key: text}`) for drafts, or `--words <app>/OUTPUT.md` once copy has written the final words (its key tables).

## 4. Build, check, look

```
python3 01-solution-to-design-agent/skills/working-prototype/kit/build.py check DATA --mode M [--words F] [--captures DIR] [--apk SHA]
python3 01-solution-to-design-agent/skills/working-prototype/kit/build.py build DATA OUT.html --mode M [--words F] [--captures DIR] [--images DIR] [--apk SHA]
python3 01-solution-to-design-agent/skills/working-prototype/kit/build.py selftest OUT.html [--width 500]
python3 01-solution-to-design-agent/skills/working-prototype/kit/build.py shots OUT.html <run>/_operator/scratch/shots --tag <mode> [--query "case=CC-4&qa=1"]
```

- **Clean screens** (`clean_screen`, the storyboard agent's step 3a): a heading at most 6 words, a line at most 12, at most 2 lines and 1 note under the heading, a card at most 2 new rows, at most 2 buttons, each with words, at most 30 new words on a screen (today's `~` words not counted; each A/B/C option on its own). A FAIL from `review1` on, a NOTE in `first`.
- **Chat buttons**: buttons only on the last message of an event (one step's chat or WhatsApp list; each A/B/C option on its own). **`final`** needs `brief.json`, `canvas_url` and `built_app_url`.
- `check` (run inside `build`) fails: in `review1`, a missing or incomplete `brief.json` (any field, any of the three jobs, today's flow with fewer than 3 steps or no step where it breaks); a decision missing a row, its reason, or a valid suggestion; a situation with no `from`; a words key not in the words file; a draft line in `final`; a code (`HF-`, `CC-`, `DD-`, `PRD-`, `S-n`) or an em dash anywhere a person reads; a chart arrow or box that points nowhere, or a journey missing from the overview; a capture named but not in `--captures` (review2 on), or a shipped-app capture a screen sits on that is not found; `final` with no APK, no `canvas_url` or no `built_app_url`; a `canvas_url` or `built_app_url` that is not an `https://` link.
- `selftest` runs `?selftest=1` in headless Chrome and walks every step of every case through the same code a tap uses, on every channel; in review1 it also plays every case under every option of every switch and fails a switch that redraws nothing. It checks the four rows on every decision, the charts (overview, one per journey, every situation on one, a click plays), the real captures and the APK (review2 on), test mode (final), a `#case-<id>-step-<n>` link opening that case and step, the top bar linking the canvas and the built app when set, every web address in the notes a link, no code, no em dash, every icon drawn, no sideways scroll. Run it at 1440 and at 500; fix every FAIL.
- `shots` at 1440 and 500 (Chrome's headless minimum), for the stage's mode, and look at the PNGs before publishing. Exit 3 means no Chrome: say so, never skip silently.
- URL options for a shot or a link: `case=<id>&step=<n>` (a claude.ai link uses `#case-<id>-step-<n>`, `#brief`, `#reply`, `#ptab-choices`; the page also follows one that arrives after it opens), `chart=overview` (or a journey id), `notes=1`, `reply=1`, `real=1`, `qa=1`, `ptab=choices`, `ph<channel>=0`.

## 5. One link per run

Publish the first build (S1c, or S4f when S1c was skipped) as an Artifact and republish **the same link** at each stage in the next mode: review1, then review3 at Gate E (Review 2 is on the review canvas, its own link), final at X1 (the everyone link). Each republish keeps the data and changes only what the stage changed. The engineering hand-over page and `prototype.html` keep their own URL (`01-solution-to-design-agent/skills/flow-prototype/SKILL.md`). A builder who wants the first idea kept beside Review 1 gets a second link, said in the message.

## 6. Rebuild only what changed

After a change, edit only the data the change touches and rebuild (seconds); recapture only the screens a rebuild of the APK can change (flow-prototype step 4b); re-run `selftest` (it is fast and whole by design). The page is never patched by hand, and the kit is never edited for one run: a kit fix is a procedure change.

## 7. When the kit cannot run

No Chrome for the selftest, or a capture set the data cannot describe: at X1, `app_prototype.py build --plain` stays the fallback for the everyone page (`01-solution-to-design-agent/skills/solution-to-design-agent/phases/phase-4-hand-over.md`), and the message says why.
