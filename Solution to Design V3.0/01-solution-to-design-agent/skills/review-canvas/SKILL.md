---
name: review-canvas
description: S4f and F9 of the Solution to Design agent - the Review 1 and Review 2 screen canvas. Every main-journey screen and every known unusual situation, rebuilt in HTML from the app's screenshot repo (the S2 baseline) with Wiom design-system parts and copy's final words, laid out one case per board on a Design canvas artifact with labelled flow arrows, and every part that is new or changed against today's app framed in orange. Decision cards (A/B/C that swap the screen) and a "Your reply" board make the same reply as the working prototype. No app build. Use at S4f beside the working prototype, at F9, for the Review 1 and 2 change rounds, at X1 to sync the hand-over canvas to the accepted APK, or when asked to "build the review canvas", "redraw the screens canvas", "republish the canvas".
---

# Review canvas: Reviews 1 and 2 on every screen, without a build

> **In plain words** · How the agent draws every screen of the main journeys and the known unusual situations on one canvas for Review 2, without building the test app.
> - **What you need to do:** nothing. This is the agent's instruction file for this step.

Status: **v1.1** (2026-12-10). Ruled by Abhishek Garg, procedure owner, during the STA-128 run: "lets skip the APK part in phase 2 that is very time taken process"; "craft a canvas with all the screen how it will looks that will be enough"; "should exactly look like the real app like design and this can have flow arrow what button will open what can cases defined as the heading and then below the screens ... we can create mutiple arrows from one screen with mentioning the cases"; "this screen and similar screen becomes very text heavy ... looks more like wireframes instead of final UI, the UI should be clean and easy for customer to understand"; "highlight all the changed we done in the existing wherever there are changes"; and "whatever changes i'm asking to do in the 2nd phase note down all the changes and we need to make this norm in the s2d/v3 agent". v1.1 (same day, the procedure owner's added scope): a numbered "What changed" note under every screen, decision cards and the reply board, the canvas at Review 1 too, navigation, the copy-length lint, and changed-only builds. Paths are relative to the root of `Solution to Design V3.0/`. Read this file only when you build or rebuild the canvas.

## 1. What it is

One Design canvas artifact per run and app, one link from Review 1 (S4f, draft words, beside the working prototype) to Review 2 (F9, final words), republished at each change round. The **Overview** board opens with **Before you review**, the designer's brief, so a designer who gets only the link understands the task (procedure owner, 2026-12-10): the problem, the objective (measure, today, target), who the customer is, the three jobs (functional, emotional, social), today's journey as a flow chart (red where it breaks, what happens when a step goes wrong below it), today's screens unchanged, the solution in words, how it helps, and **What you decide here** (each choice, linked to its card, and how to reply). It comes from the spec's `"brief"`, the same `brief.json` the working prototype reads (`skills/working-prototype/kit/brief.py`), plus `"today_screens"` drawn by the run's screen functions. The build fails at Review 1 and 2 without it.

**The canvas is the one link a reviewer gets; the prototype plays it** (procedure owner, 2026-12-10, chose "Canvas home + Play"). The spec's `"prototype_url"` (the working prototype, published first) is required at Reviews 1 and 2: every journey and case board carries **Play this journey** (its `"case"` id opens the prototype at that case, `#case-<id>`), the Overview carries **Open the prototype**, and the decision cards, the brief's What you decide here and Your reply carry **Give your input in the prototype**. Input is easiest in the prototype (its Your reply works anywhere); on the canvas, boards take clicks and typing only in **Play**, and the cards say so. The prototype's page.json carries `"canvas_url"` (top bar: **See all screens**) and each case its `"board"` (the case bar: **On the canvas**), rebuilt once the canvas is published. Pages: **Overview** (every journey and its cases, each a link to its board, and the **Your reply** board), one page per **main journey** (its main-path boards, then one board per unusual situation already known), and **Messages** (every push, WhatsApp and chat message per moment). Each board is one case:

1. **Heading**: the case's name, in plain words.
2. **When this happens** and **What the customer gets**: one line each.
3. **The legend line**: "Orange dashed frame = new or changed against today's app. Everything without it is today's app as it is."
4. **The screens**, 360x800 in a phone frame, left to right, each with a caption (its name, and one small line).
5. **What changed**, under every screen: each change against today's app, numbered as its orange tag ("NEW 1 · how long the change takes"), or "Today's screen, no change".
5a. **A note under each screen, inside the board** (procedure owner, 2026-12-10: "add note below each artboard that what is change and what needs to be done in the developement", "below each screen", "notes should be inside the artboard below the screens"): drawn on the artboard right under its screen (`Board.sticky`), never as loose canvas notes: **What changed** (each numbered change from the screen's marks, orange; "No change: today's screen", grey) and **What to build** (the screen's own `"dev"` lines). The board's `"dev"` lines (backend, messages, tracking: the server states and events, the messages and their channels, the analytics, each one plain line from the workflow's system steps and the code-truth report) are one blue note at the board's foot, "Across this case". Each board's name is a big bold title above the board on the canvas (`canvas.json` note `t-<board>`, `kind: title1`), and each screen's name sits above its frame in big type; codes read as words (HF-1 "Happy flow 1", CC-1 "Corner case 1"). The build fails at Reviews 1 and 2 without `"dev"`.
6. **Navigation** at the top right: Overview, previous case, next case.
7. **Arrows** between screens, each labelled with the tap or event that opens the next screen ("taps सेव करें", "after 30 min", "same moment"). **One screen may branch** into several arrows, each naming its case ("accepted", "refused", "no answer in 10 s"). A branch that is its own case ends on a dashed **"see case"** card pointing to that board.

**Play any screen** (procedure owner, 2026-12-10: "click any screen ... land on that prototype directly through canvas"): every screen links to the working prototype at its case and step (`?case=<id>&step=<n>#case-<id>-step-<n>`: claude.ai drops the `#` part for a plain page, so the case goes in both parts; the screen's `"step"`, default its place on the board), shown as **Play from here** under it; in Play mode the whole screen is the link.

**The Design choices page** (procedure owner, 2026-12-10: "a page where design choice are required and add the reasons like goals etc everything in the note so i can make the visual choice"): one board per choice, its options' screens side by side, and a note under each option inside the board: its goal, customer effort, risk and team effort (the suggested one green), and one beside them with why the suggestion and how to answer. The overview's What you decide here links there.

**Decision cards** (interactive boards) sit beside the case they change: the question, an A/B/C pill per option with the suggested one marked, the four rows (effect on the goal, customer effort, risk, team effort) with the shown option highlighted, the "Why" line, "Something new" and a note box; tapping a pill picks it and swaps the phone to that option's screen. The **Your reply** board (Overview page) lists every choice with its pills, "Take the suggestion for the rest", other notes, the answer (Lock it, Change, Not yet) and **Copy my reply**. Its text has the working prototype's shape (`skills/working-prototype/kit/feedback.js`, `replyText`), so gate intake reads either. Picks made on the cards reach it through the viewer's browser ("Read my picks from the cards"); it also works alone. Notes on a screen are canvas comments: the agent reads every comment at each review turn.

It is drawn, not built: Review 2 checks that the main journeys look and move as the builder locked them. The first app build is E8, and the first captures are E9 (Review 3).

## 2. Screens look like the real app, final UI

- **Rebuilt from the screenshot repo.** Each shipped screen is redrawn from its `<app>/baseline/` capture (override 16): same order, same parts, same words, same colours. A `CODE ONLY` screen is drawn from its code rows and the kit. Never a grey box or a placeholder.
- **Built once** (2026-12-11): from the real screenshots plus DS parts (`screens.py`), reused for Reviews 1, 2 and the hand-over. Later stages edit the same functions and spec rows, never redraw from scratch.
- **Design-system parts and tokens only** (`kit/parts.py`: top bar, button, field, note, badge, Lg icon badge, list rows, loader, keyboard, chat, lock screen and notifications). Icons are Material Symbols Rounded by name. Light theme.
- **Final words.** Main-journey screens carry copy's `OUTPUT.md` words. Unusual-situation screens carry copy's draft lines, said as drafts on the board (they become final at Review 3). No English placeholder left on a screen.
- **Clean, not a wireframe** (procedure owner, 2026-12-10). A result or wait screen is one big round picture (icon badge Lg, `hero()`), one heading, one short line, at most a 2-row card, one button (`status_screen()`). A consequence above a button is one quiet line with a small icon, not a note box. Never a stack of grey or coloured notes; never the same point said twice on one screen. A message (push, WhatsApp, chat) says what happened and what to do, in one or two short sentences.
- **Every event message goes on three channels**: the app's push, WhatsApp and the app's chat (procedure owner, 2026-12-10), unless a ruling for this run says otherwise for some customers (then the Messages page shows that group apart).

## 3. What changed is framed, numbered and listed

Every part that is new or changed against today's app gets a review mark (not part of the design), numbered per screen:
- `hl(x, y, w, h, "NEW", slot="<slot id>")` or `"CHANGED"` (a reason may follow: "CHANGED: READ-ONLY") around the part;
- `new_screen("NEW SCREEN · replaces today's '<x>'", slot=...)` around a whole new screen;
- each new chat bubble and each new notification carries its NEW tag (`chat(..., new=True)`, `notif(..., new=True)`).

Each mark names its `slot` in `SCREEN_HIERARCHY.md` (the spec's `"hierarchy"`); the build takes the slot's intent as the note under the screen, so the note is never hand-written. `what=` is only for a part with no slot (a message, at S4f before the hierarchy exists: then the storyboard's own words for the change). A mark with neither fails the build. A screen with no mark is today's screen ("Today's screen, no change"); today's parts on a path (the loader, a shipped list) stay unframed.

**Copy-length lint.** New words are checked as they are drawn (`parts.LIMITS`): a heading at most 6 words, a supporting line at most 12, a card at most 2 rows. The build fails a screen over a limit unless the screen is marked `"shipped_words": true` (today's words, kept as they are). Words come from copy; a line over the limit goes back to copy as a note, never shortened by the canvas.

## 4. Build it

1. Write the run's `screens.py` in `<app>/review-canvas/` on `kit/parts.py` (see `example/screens.py`): one function per screen and state, same arguments = same markup.
2. Point the spec's `"brief"` at `<app>/prototype/data/brief.json` (write it first if the prototype has not) and list today's screens in `"today_screens"`.
3. Write `spec.json` (format in `kit/build.py`'s header; see `example/spec.json`): the stage, the hierarchy files, pages, the overview groups (each case with its board path), per board its heading, when, gets, screens (column, row, function), link cards and flows (`to`, `branch`, `down`), and the decisions (`id`, the board it sits beside, question, suggestion, why, and per option its four rows and the screen function that draws it). Decisions come from the workflow's §6 and §0 part 8, the same as the working prototype's `decisions.json`.
4. `python3 01-solution-to-design-agent/skills/review-canvas/kit/build.py <app>/review-canvas/spec.json <app>/review-canvas/src` (the spec check first; then the change notes and the lint). Only boards whose content changed are rewritten; it prints and writes them to `src/changed.txt`.
5. `python3 .../kit/flatten.py <app>/review-canvas/src <app>/review-canvas/flat`: every board at the project root, because on the Design canvas type a board in a subfolder may not load `./support.js`. Writes `flat/changed.txt`: the served paths to publish.
6. `bash .../kit/render_png.sh <app>/review-canvas/flat <app>/review-canvas/png --changed`, then look at those PNGs before publishing (text cut off, a frame over a part it should not cover, a missing arrow label). Decision and reply boards render their logic only on the canvas: `node kit/dc_logic_test.js <card> <reply>` checks it (the kit test runs it). No Chrome: say so.
7. Publish with the Design canvas type: the first time, create from the type and send every file; after that, **patch mode with only the files in `flat/changed.txt`** on the same artifact (`canvas.json` only when it is listed; then read the live `canvas.json` first and keep every board, page and note people added on the canvas, changing only the build's own entries). Set `canvas_url` in the spec after the first publish and rebuild, so navigation opens boards by `#artboard-`. Log `REVIEW CANVAS PUBLISHED <url> (version <id>), <n> boards; changed: <boards>`.

**Fast rounds.** A change touches only its screens: edit those functions or spec rows, run steps 4 to 7; unchanged boards are not rewritten, rendered or sent, and only the changed boards are looked at again (R15).

`canvas-format.md` holds the type's file rules the kit follows (board skeleton, arrow numbers). Read it only to change the kit.

## 5. Reviews 1 and 2, and the values check

- **Review 1 (S4f)**: built beside the working prototype from `storyboard.json` with the draft words, `"stage": "Review 1"`, a decision card per open `DD-` decision. Both links go in the Review 1 message; the same questions are on both; a reply from either counts.
- **F10** reads the PNGs from step 5 (`<app>/review-canvas/png/`), not app captures; its header says "drawn screens, no build".
- **Gate F** sends the canvas link, one line per journey on where to start, and says what the orange frame means. The builder's yes is logged `HAPPY FLOWS ALIGNED by <name>, <ts> — "<words>" — <app> — canvas <version> — <HF ids>`.
- **Gate F** uses the same canvas link as Review 1, republished with the final words and the change notes; the working prototype is rebuilt from the same data with the final words, so input can be given there too.
- **Reading a reply**: a pasted Copy my reply (canvas or prototype) is read item by item; every canvas comment is read (read-all-comments) and logged as a change note.
- **A change asked at a review**: edit only the screens and boards it touches and follow "Fast rounds". The run notebook records the builder's words and what changed.

- **Hand-over (X1, phase 4)**: first sync every screen's words, buttons, states and icons to the accepted APK ("Fast rounds"), log `CANVAS SYNCED to APK <12> <version>; changed: <boards>`. Spec `prototype_url` (final everyone link) and `built_app_url`: the kit adds "Built app, every screen ↗" after Play and builds Play links as `?case=<id>&step=<n>#case-<id>-step-<n>`; never hand-write board links (a bare link opens the first page). Local try-out: `kit/dc_harness.js` as `support.js`, `#dc-harness-test`.

## 6. Never

- Never for one run: edit the kit. A kit fix is a procedure change.
- Never a screen drawn from nothing when the screenshot repo has it; never a capture shown as "the app" (there is no build yet).
- Never dark theme: every page the agent publishes is light (`color-scheme: light`, white background, dark text).
- Never codes in what a person reads on the board, except the case ids in the small tags above a heading.
