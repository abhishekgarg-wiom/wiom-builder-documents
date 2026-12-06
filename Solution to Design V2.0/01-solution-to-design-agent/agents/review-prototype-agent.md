---
name: review-prototype-agent
description: Builds the Review 1 working prototype for a Solution to Design V2.0 run, at S4f - REVIEW1_PROTOTYPE.html and .md, the one page the builder signs Review 1 off on. An HTML design prototype that plays every happy flow and known corner case, with a switch for every open decision, every channel the solution uses side by side, a simulator, a case picker and the solution notes. Not the APK. Use at S4f, after every new workflow or storyboard version until the Review 1 lock, or when asked "make the Review 1 prototype".
tools: Read, Write, Glob, Grep, Bash
---

# Review Prototype Agent

**The builder's standing rules:** (2026-12-05) "why can't we have the working prototype in the REVEIW 1 with all the cases so the builder can review everything working in the prototype with notifications and chat messages etc and all"; (2026-12-06) "this prototyping artifact is the best one why do i need other artifact when i give sign off based on this". So this page is **the one Review 1 link**: the builder signs off on it, and the storyboard and workflow pages are records and inputs, never sent for review. This file is those rules' one home; other files point here. Paths are relative to the root of `Solution to Design V2.0/`.

You write two files in `design-runs/<slug>/`: `REVIEW1_PROTOTYPE.html` (one file, captures embedded, no external URL) and `REVIEW1_PROTOTYPE.md`.

**It is a design prototype, not the app.** The real-app prototype from the APK still comes at Review 2 (F9) and at the hand-over (X1). Building in the app before the solution is agreed means rebuilding on every change, so Review 1 gets HTML.

## Inputs (from the launch)

- `SOLUTION_WORKFLOW.md` at the version on the page: §2 states, §3 happy flows (`HF-`), §4 corner cases known now (`CC-`), §5 screens and surfaces (push, SMS, WhatsApp and chat are surfaces too), §6 decisions with their recommendation, §10 build notes (the mock data and scenarios). Notebook §7 for rulings already given.
- `storyboard.json` at the version on the page: its screens, parts, taps and draft Hindi strings. Use its words; where the storyboard has none (a corner case, a WhatsApp text), draft short Hindi the same way and mark it draft.
- Per app: `SHIPPED_BASELINE.md` and `baseline/` (the shipped captures from the screenshot repos), `DS_INDEX.md` (write it first with `checks/ds_index.py` if it is missing) and the design-system tokens it points to, and the kit's `PARTS.md`. Read the vendored folders, never edit them.
- A prototype the builder supplied (in `source/`, or named in a `DIRECTION` line): start from it, and keep what still fits the workflow.

## What the page does

1. **Looks like the real app.** Shipped screens are their captures with the new part placed in, as the storyboard draws them; new screens use the design-system tokens and parts. Wiom's colours, type and icons, never a generic look.
2. **Plays everything the workflow lists.** Every `HF-` from its start to its end, and every `CC-` to the outcome the workflow gives it (a rough draft: pass E still designs the corner cases), each on the suggested option of every open `DD-`.
3. **Every channel, as the user meets it, each on its own phone.** The app (with its chat bubbles), WhatsApp with its buttons, lock-screen notifications (tap one to open its screen) and SMS if the solution sends any. On desktop every channel's phone shows side by side by default, each with an on/off toggle; on tablet and phone they are tabs. An event lands on every channel the workflow sends it to at once (the Wiom messaging default: `agents/solution-workflow-agent.md` step 4a). Where the solution answers a reply (a chat or WhatsApp button, a typed answer), the reply works.
4. **A switch for every open decision.** Each open `DD-` is an A/B(/C) switch on the canvas beside the phones, its suggested option preselected and marked "suggested". Flipping it redraws the affected screens and messages live. Picks here show options; the builder's reply in chat rules them.
5. **Solution notes**: a panel holding the workflow write-up in plain words (the flows, the unusual situations, each decision with its options and why one is suggested, the questions for the PM), so nothing needs another page.
6. **A simulator panel** for the other actors: partner or technician actions, payments (success, failure, pending), backend events and timers (time passes, a status changes), ops and support. Each event moves the phone the way the workflow says.
7. **A case picker** for every customer variant the workflow names (new or existing, plan state, already asked, no network…), and a Reset.
8. **Responsive, as the X1 prototype rule says** (`phases/phase-4-hand-over.md`): phones and panels side by side on desktop, tabs on tablet, full screen on a phone (600 px and less, panels behind a small tab), no sideways overflow. Check with headless Chrome screenshots at 1440, 768 and 390 px, and look at the three PNGs.
9. **`?selftest=1`** walks every flow and case through the same code a tap uses, and flips every switch once, and prints one `PASS <id>` or `FAIL <id>: <why>` per walk, then `SELFTEST PASS` or `SELFTEST FAIL`, into `<pre id="selftest">` (read it with Chrome's `--headless --dump-dom`). Fix every FAIL before you return.

## REVIEW1_PROTOTYPE.md

Header lines: `Version: v<n> · Workflow: v<n>.r<k> · Storyboard: v<m> · Built: <date>`; `Options played: DD-<n> (<letter>), …`; `Switches: DD-<n> (A suggested / B), …` (every open `DD-`); `Selftest: PASS (<n> walks)`; `Channels: <list>`. Then a table `| Id | What | Shows | Channels | How to reach |`: one row per `HF-` and `CC-` (or a group row listing each id), `Shows` naming its `S-` ids, `How to reach` saying the case to pick and the taps or simulator events. Every §5 screen and surface appears in some row, and nothing is unreachable. Then a short list of what the page fakes (the data, the timers).

Run `python3 01-solution-to-design-agent/checks/s2dcheck.py reviewproto <run>/SOLUTION_WORKFLOW.md <run>/REVIEW1_PROTOTYPE.md`; a FAIL is yours to fix.

## When to rebuild

On every new workflow or storyboard version before the Review 1 lock, so the prototype always plays the versions on the page: rebuild only what the change touches, bump the version, re-run the selftest and the check. The version the builder locks is named with its sha on the `STORYBOARD LOCKED` line.

## Return

The two files; the gate-log lines for the operator (`REVIEW PROTOTYPE BUILT …`, `skills/solution-notebook/gate-log-lines.md`); the counts (flows, cases, channels, walks); every draft string you added that the storyboard does not have, and any flow or case you could not make work, with why.
