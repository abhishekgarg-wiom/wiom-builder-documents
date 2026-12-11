---
name: apk-handoff
description: >-
  Builds the engineering handoff page for a solution that exists as an APK, from the APK itself, so the page and the build cannot disagree.
  Captures every screen of the running APK on an Android emulator (screenshots plus UI dumps), reads the build's facts from its manifest
  and a jadx decompile (activities, label keys, Wiom tokens, URLs, intents), and assembles one page with an interactive prototype made of
  those captures (tap targets where the APK's tapped elements were, live web pages on top of their captures, measured spacing), the
  spec-vs-APK differences, component anatomy, copy checks, tokens, code, the PRD lifecycle, PRD gaps, a checklist with each item's status
  in the APK, and open questions. The same build writes a Markdown review file with the page's content, for review where the page
  cannot be opened. A screen the capture cannot reach is listed as blocked with its reason, never drawn by hand.
  Stage I12 of the Implementation Design Agent, after I11 builds the APK; also runs on its own when someone hands over an APK
  ("make a handoff page for this APK", "document what this build does", "artifact from the APK", "no gap between APK and artifact").
---

# APK handoff — the handoff page, made from the APK

Status: **v1.0 DRAFT — awaiting Ashish Agrawal's lock** (written 2026-11-03; review file and the prototype check added 2026-11-13). Paths are relative to this skill's folder.

The handoff page is what engineering builds from, so it has to show the build, not the plan. A page drawn from the spec drifts from the APK the moment the two differ, and nobody can tell which one is wrong. This skill removes the drawing step: every screen on the page is a capture of the APK, every value is read out of the APK, and the spec appears only as a comparison.

**The page opens with an interactive prototype.** It is a phone frame that shows the APK's own screens, exactly as captured, with a tap target wherever the capture run tapped the APK, Android Back, and a list of every screen. A reviewer taps through it the way the app works and sees what the build does at each step. Everything below the prototype is reference.

## When it runs

- **I12, inside an implementation run.** After I11 has built the accepted design as an APK (`implementation-design-agent/SKILL.md`, I11), apply this skill in the same run directory. Output goes to `handoff/` in the run directory. The APK is the one I11 built from the app repo that procedure names; `BUILD_REPORT.md` gives its repo, branch and commit.
- **On its own,** when someone hands over an APK: a builder's mock build, a teammate's branch build, a release candidate. There is no run directory and no gate; work in a folder next to the APK's other materials (spec, PRD) and say so. It documents what exists and decides nothing, so it needs no confirmed concept. If what it finds changes the design, that is a finding for the design's owner, not something to fix here.

## What it needs

- **The APK** (debug or mock flavour), and the **PRD** it answers. Any builder spec, HTML or screenshots that came with it are comparison material.
- **A machine with the Android SDK** (`adb`, `emulator`, `build-tools/aapt2`, an AVD whose size matches the screenshots you will compare against) and **jadx** (`brew install jadx`). The kit's scripts are Python 3 with no extra packages. Images are converted with `sips` on macOS; elsewhere the PNGs are embedded as they are.
- **No build environment?** Stop and tell the person what is missing. Never fall back to a page drawn from the spec and call it a handoff.

## The kit (`kit/`)

| File | Does |
|---|---|
| `apk_truth.py` | `APK_TRUTH.json` and `.md`: identity (package, version, SHA-256), activities, permissions, label keys (and with `--baseline`, the keys added or changed), Wiom tokens decoded from the decompiled theme, and for each `--grep` word the files, constants and intents that mention it |
| `capture.py` | Drives the APK on the emulator from a flow file and writes one PNG and one UI dump per screen, plus `flow.json` with every transition and the bounds of the element tapped. `nodes` lists what is on screen now, so you can write the next step |
| `build_handoff.py` | Turns `handoff.json` + the capture folder + the truth file into one self-contained HTML page, and writes `<page>.parity.md` and the review file `<page name>.md` (for `handoff.html`, `handoff.md`): the page's content as Markdown |
| `template.html` | The page: prototype engine and section renderers. All content comes from `handoff.json`; never edit the template for one run |

`reference/handoff-format.md` describes `handoff.json` and the flow file. `examples/diwali-2026/` is a complete worked run: Vikash's Diwali ₹200 banner build against Mukul's PRD v0.7.1.

## Procedure

**H0 — Intake.** Record the APK file, its SHA-256 and where it came from (inside a run: the app repo, branch and commit in `BUILD_REPORT.md`); the PRD and its version; every comparison file (spec, HTML, screenshots) and who made it. Ask which device size the screenshots came from if they came with any.

**H1 — Truth.** Run `apk_truth.py APK OUT/apk-truth --grep <the new component and screen names, the URLs it opens>`. Read `APK_TRUTH.md`. From the decompile, note for each new or changed composable: its call sites and the spacers around them, the values it uses, what a tap starts (explicit activity, `ACTION_VIEW`, deep link), and every constant (URLs, flags). Cite decompiled code as `Class.java:<line>`. Those are jadx line numbers, never the source's.

**H2 — Capture.** Boot the emulator so the AVD is not changed: `emulator -avd <AVD> -read-only -no-snapshot-save`. Install the APK (`adb install -r`). If the AVD has no room, uninstall other apps in that session only; `-read-only` brings them back. Then write the flow file a few steps at a time, using `capture.py nodes` to find each element, and run it with `capture.py run FLOW OUT/capture`:
- Capture every screen and sheet the solution adds or changes, every state the PRD names for it, and every place a new element leads (a web page, another app), including what happens when that place's own controls are used.
- **Capture the moves, not only the screens.** Wherever the APK goes from one captured screen to another by a tap or by Back, write that move as a step with `from` and `tap` (or `key`). Each tap becomes a tap target in the prototype, so the prototype can be walked the way the APK is. A screen reached only by setup opens from the prototype's screen list.
- Answer system permission prompts with the narrowest choice the flow can live with (`{"permissions": {...}}`). Choose the app's own in-app agreements only when the person has said you may; otherwise dismiss them (Back) or record the screen as blocked.
- Turn off the network (`cmd connectivity airplane-mode enable`) when a mock build calls live services that break the flow. Capture web pages first, while the network is on.
- When a screen cannot be reached, record it under `"blocked"` in `flow.json` with what stopped it and the log line that shows it. Never draw it. The reason is itself a finding about the build.
- Screens that never go idle (endless animations) cannot be dumped; tap them with `{"bounds": […]}` from an earlier dump of the same layout.

**H3 — Compare.** For each comparison file, list where it and the APK differ: placement, spacing (measured from the UI dump against the spec's dp values and the code's spacers), copy, behaviour on tap and close, tokens, mock data that betrays another build. Each row says what the spec says, what the APK does, and how you know.

**H4 — PRD.** Map what the APK does against the PRD: visibility and gating, copy promises against the rule's condition, dates, amounts held as data, what the user sees in each lifecycle state, payment wording, terminology bans. Each gap gets a severity (blocker, high, medium, low, question), the PRD rule or AC id, what the APK does, and the change.

**H5 — Write `handoff.json`.** Per `reference/handoff-format.md`: page header and sources, prototype settings (the screen it opens on, the order of its screen list with every captured screen in it, the component to measure, compare overlays, live pages and their hooks), then the sections. Use the standard section set, in this order: screens, APK vs spec, component, web page and copy, tokens, code, lifecycle, gaps, checklist, questions. Every checklist item carries its status in the APK (`ok`, `fail`, `blocked`, `open`). Write for engineers: plain sentences, exact values, no claims the captures or the decompile don't back.

**H6 — Build and check.** `build_handoff.py handoff.json OUT/handoff.html`. It refuses to build when a link, a section or the prototype's settings name a screen that was not captured. Then open the page once in a browser and walk the prototype from its first screen: click every tap target, run each live page's hooks, press Back, toggle layout bounds, measure and compare, and check phone width for horizontal scroll. `handoff.html.parity.md` must say **PASS**; it fails when a captured screen is left out of the prototype. Read its Prototype lines too: the number of tap targets, and which screens are reached by tapping from the first screen. A screen the APK reaches by a tap, but the prototype opens only from its list, means a move was not captured: go back to H2. The build also writes the **review file**, `handoff.md`, beside the page: the header, sources, every section, the gaps, the checklist and the questions as Markdown, with a link to each capture. Read it once: it is what a reviewer sees when the page cannot be opened.

**H7 — Hand over the file.** Do not publish the page as an Artifact (procedure owner, 2026-12-11: "the handover for tech will always be in the .md format not artifact format"). Build it locally (its parity checks still run), then attach `handoff.md` to the ticket's Resources as `<ticket>_tech_handoff.md`; every link inside it must open for engineering (the everyone prototype, the review canvas and the built app page). Inside a run, record `HANDOFF PUBLISHED <links and file>, <ts>` in the notebook's gate log and link the file from `DESIGN_PACKAGE.md`. Before telling the person a page needs sharing, check its read mode first.

## Hard rules

- H-R1. **The APK is the source.** The page opens with the interactive prototype, and every captured screen is in it. Every screen in the prototype is a capture, every tap target is a recorded tap, and every value about the build comes from the decompile or a dump. The spec and builder screenshots appear only as comparison overlays and in the APK-vs-spec section, labelled as such.
- H-R2. **Blocked, not drawn.** A screen you cannot capture is listed with its reason. Never mock it up in HTML, never reuse a screenshot from another build in its place.
- H-R3. **The page decides nothing.** Differences and gaps are findings with an owner. A design change goes back to its owning lane (inside a run) or to the person who owns the design (standalone).
- H-R4. **Leave the machine as you found it.** Read-only emulator, no installs on the person's own devices, no permanent settings. Use test data the build ships with. Never enter real credentials. Never accept terms or agreements on the person's behalf without asking.
- H-R5. **Rebuild, don't patch.** When the APK changes, re-run H1–H6 and attach the new `handoff.md` in place of the old one. Never hand-edit the built page or the review file: both come from `handoff.json`, so a change goes there.
