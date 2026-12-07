# Storyboard format: `storyboard.json`, `STORYBOARD.md`, `STORYBOARD_REVIEW.md`

Status: v1.0 DRAFT, awaiting Ashish Agrawal's lock (written 2026-11-26). Written by storyboard-agent at S4d; built into a page by the solution-storyboard skill's kit (`build_storyboard.py`); checked against the workflow by `checks/s2dcheck.py storyboard`; reviewed and locked by the builder at Gate W·V. Once locked, it stands beside the confirmed workflow as the reference pass F formalises (procedure override 8).

Contents: 1 Files · 2 Top level · 3 Screens, parts, flows and decisions · 4 Versions and the lock · 5 The review read back · 6 Checks · 7 What a storyboard may and may not say · 8 The quick first idea: `first_idea.json`

## 1. Files

All in the run dir, beside `SOLUTION_WORKFLOW.md`. One storyboard per run; with two apps, each flow and screen names its app's captures, and the top-level `app` reads `CSP + Customer`.

| File | Written by | What it is |
|---|---|---|
| `storyboard.json` | storyboard-agent | **The source.** Screens, flows, decisions, draft strings |
| `STORYBOARD.md` | `build_storyboard.py`, from the JSON | The readable listing the pass-F lanes read: decisions, each flow's steps, each screen's parts in order with its draft strings, flags, changes. Never edited by hand |
| `STORYBOARD.html` | `build_storyboard.py` | The Gate W·V page, published as an Artifact (one URL for the run) |
| `storyboard/png/<step id>.png` | `build_storyboard.py --png`, after the lock | Each step's screen alone, under the locked picks, for the Gate F comparison |
| `STORYBOARD_REVIEW.md` | the operator, from the page's store | What the builder marked on the page, read back verbatim (§5) |

Kept versions: before a new version, the old JSON and listing are moved to `storyboard.<YYYYMMDD-HHMM>.json` and `STORYBOARD.<YYYYMMDD-HHMM>.md`; never overwritten.

## 2. Top level

```json
{
  "format": "storyboard/1",
  "slug": "<run slug>",
  "title": "<the PRD's own name for the feature>",
  "version": "v<n>",
  "status": "DRAFT v<n>"  |  "LOCKED v<n> by <name>, <YYYY-MM-DD HH:MM>",
  "workflow": "v<n>.r<k>",            // the workflow version it draws
  "app": "CSP" | "Customer" | "CSP + Customer",
  "builder": "<name>",
  "copy": "draft",                     // every string is a draft until F7
  "summary": "<workflow §0, in plain words for the page: what changes for the user, no ids, no § references>",
  "facts": ["<optional chips, plain words: \"3 main journeys\", never \"happy flows\" or ids>"],
  "links": {"workflow_page": "https://claude.ai/artifact/…"},
  "images": {"<image id>": "<path under the run dir, e.g. csp/baseline/home-1.png>"},
  "states": [{"id": "<state as in workflow §2>", "label": "<draft string>", "tone": "<tone>", "intent": "<workflow §2 intent, verbatim>"}],
  "screens": {"<screen id>": { … }},
  "decisions": [ … ],
  "flows": [ … ],
  "picks": {"DD-<n>": "<letter>"},      // written only with the LOCKED status, from the RULING lines
  "flags": [{"id": "SB-<CODE>", "step": "<step id>", "text": "<plain words: what is not drawn yet and why>", "owner": "<a person, or \"the agent\">"}],
  "changes": [{"version": "v<n>", "step": "<step id>", "what": "<plain words, no ids>", "why": "<the review note quoted, or the reason in plain words>"}]
}
```

## 3. Screens, parts, flows and decisions

**A screen** (`screens.<id>`, id in lowercase with hyphens) has a `name` (descriptive, never copy), a `tag` and one kind:

| `tag` | Meaning | Kind allowed |
|---|---|---|
| `new` | a screen or surface the workflow's §5 marks New | kit screen, sheet or push; never a capture |
| `extends` | a shipped screen with a new part | a capture with `inserts` and/or `overlays`; or, where no screenshot run shows the screen (`CODE ONLY` in the baseline), a kit screen with `"no_capture": "<reason>"` |
| `shipped` | a shipped screen the flow passes through unchanged | a capture with nothing added, or `no_capture` |

- **Kit screen:** `top_bar` {`title`, `back`}, `progress` [step, of], `body` [parts], `bottom` [buttons], `time`.
- **Capture:** `capture` (an `images` id: a screenshot in `<app>/baseline/`, copied from the app's screenshot repo), `bg` (the screen's background, #RRGGBB, read from the capture), `inserts` [{`y`, `bg`, `parts`, `when`}]: the capture is cut at `y` (CSS px on the 360-wide screen) and the parts are placed there; the capture continues below. `overlays` [{`x`, `y`, `w`, `h`, `bg`, `parts`, `when`}]: parts laid over the capture, for a new part that replaces a shipped one in place.
- **Sheet:** `sheet` {`over`: a screen id, `title`, `lines`, `parts`, `buttons`}.
- **Push:** `"surface": "push"`, `push` {`time`, `date`, `items` [{`app`, `time`, `title`, `body`, `key`, `dim`}]}; a `dim` item is another app's notification, for context.
- `tap`: the default key a step on this screen taps (a step may name its own).

**Parts** are listed, with the design-system component each stands for, in `01-solution-to-design-agent/skills/solution-storyboard/kit/PARTS.md`. Any part, list item or button may carry `key` (a tap target) and `when` (`{"DD-<n>": "a"}` or `{"DD-<n>": ["a", "b"]}`: shown only under those picks).

**A flow** is `{"id": "HF-<n>", "title": "<workflow §3 name>", "ends": "<from where to where>", "steps": [ … ]}`, one per happy flow of the workflow, in its order. A step is one of:
- a screen step: `{"id": "hf<n>-<name>", "screen": "<screen id>", "s": ["S-<n>", …], "tap": "<key>", "cap": "<what the user meets>", "act": "<what they do>", "door": true, "when": {…}}`. `door` marks another way in (drawn dashed, skipped by the tap-through). `cap` and `act` are plain words about the user, never copy; `**bold**` may quote a draft label.
- an event: `{"id": "hf<n>-<name>", "event": {"icon": "hub" | "server" | "person" | "clock", "head": "…", "text": "…"}}`, for what happens outside the app (ops in Wiom Hub, the server answering, time passing).

Step ids start with their flow's number (`hf2-…`) and are unique in the run: they are the review keys on the page, and flow-prototype names its capture steps after them so Gate F can pair the APK's screen with the storyboard's.

**A decision** is one per `DD-` in the workflow's §6, in its order:
- a board: `{"id": "DD-<n>", "question": "<workflow §6, in plain words>", "why": "<why it is open, in plain words for a non-technical reader: no ids, no status names, no § references; at most two sentences>", "rec": "<the workflow's recommendation letter>", "because": "<why the suggested option helps the user or the goal, one plain sentence, from the workflow's reason>", "options": [{"k": "a", "name": "<the workflow's option, shortened>", "notes": ["<what it means for the user>", "<what it costs>"], "effect": "<what it does to the flows: one more step in HF-2…>", "show": ["<screen id>", …]}]}`. Option letters are the workflow's. `because` is shown on the page as "Why we suggest (<letter>)": every suggestion says why (`talking-to-people.md` §2a).
- no board, when the options look the same on a screen (an order of server steps, a rule the user never sees): `{"id": "DD-<n>", "question": "…", "why": "…", "rec": "<letter>", "board": false, "no_board": "<why there is nothing to see>"}`. The builder rules on it in chat.

Every screen that differs by a decision carries the difference with `when`, so one storyboard holds every option and the page redraws the flows as the builder picks.

## 4. Versions and the lock

- `v<n>` moves with every change round. `changes` lists what each version changed, per step, with the reason quoted (a review note, a `RULING`, a critic finding).
- `status` is `DRAFT v<n>` until Gate W·V. On the builder's recorded yes, the operator writes `"status": "LOCKED v<n> by <name>, <ts>"` and `"picks"` from the `RULING DD-` lines, then rebuilds (the one edit the operator makes to this file, as with a `LOCKED` stamp: procedure R4). The page then reads as locked: picks and reviews are closed.
- After the lock the file is frozen for the run. A departure a pass-F lane needs is a `-DEPARTS-SB` flag and a `RULING`, listed in `PASS_F.md`; the storyboard is not redrawn to match the build.

## 5. The review read back: `STORYBOARD_REVIEW.md`

The page saves the builder's marks in its own store: `reviews/<step id>` {`verdict` ok | change, `comment`, `sb` (the version seen), `picks` (the picks it was seen with), `by`, `at`}, `decisions/DD-<n>` {`pick`, `sb`, `by`, `at`}, `lock/v<n>` {`locked`, `sb`, `workflow`, `picks`, `screens`, `ok`, `changes`, `by`, `at`}. The operator reads them with the Artifact data tool before every Gate W·V turn and writes:

```
# Storyboard review — <slug>

Read: <YYYY-MM-DD HH:MM> · Page: <url> · Storyboard <version> · Workflow <version>

## Screens
| Step | Verdict | Note (verbatim) | Seen on | Picks seen with | At |

## Picks
| DD | Pick | Seen on | At | Confirmed in chat |

## Lock
<the lock document's fields, or "not locked on the page">
```

Notes are quoted exactly, never summarised. The "Confirmed in chat" column is filled only from a `RULING` line. An earlier read is kept as `STORYBOARD_REVIEW.<YYYYMMDD-HHMM>.md` before a new one is written.

## 6. Checks

`python3 01-solution-to-design-agent/skills/solution-storyboard/kit/build_storyboard.py <run>/storyboard.json` checks the structure (every part, screen, step, key, `when`, image and decision is well formed) and builds. `python3 01-solution-to-design-agent/checks/s2dcheck.py storyboard <run>/SOLUTION_WORKFLOW.md <run>/storyboard.json` checks it against the workflow: the same version, every happy flow of the app drawn and no other, every §5 screen of those flows shown, every shipped screen drawn on its capture (or `no_capture` with a reason), every `DD-` present with the workflow's letters and recommendation.

## 7. What a storyboard may and may not say

- **May:** which screens each happy flow passes through and in what order, what is on each screen top to bottom as kit parts, where a new part sits on a shipped screen, what the user taps, draft strings, each decision drawn as options.
- **May not:** a flow, step, state or screen the workflow does not have (a gap is `SB-UNTRACED` and goes back to the workflow agent); a corner case (pass E); a final string (F7 writes them; a draft string is reference only, flag-only like the PRD's own terms); a motion; a component variant or token beyond the kit's parts (F3 decides).

## 8. The quick first idea: `first_idea.json`

Written by storyboard-agent at S1c (first-idea mode), from the PRD alone, and built by the same kit into `FIRST_IDEA.html` (the clickable page) and `FIRST_IDEA.md` (its listing, read by the workflow and storyboard agents). Its purpose: let the builder **experience** what the PRD asks for, and see every case it must cover and every gap it leaves, before today's app can bias the idea. It binds nothing and is never locked.

It is a storyboard file (§2, §3) with these differences:

| Field | In a first idea |
|---|---|
| `format` | `"first-idea/1"` |
| `status` | `"FIRST IDEA v<n>"`; never locked, never picks |
| `copy` | always `"draft"` |
| `workflow` | none (there is no workflow yet) |
| `images` | empty: every screen is drawn from the kit, `tag` `new` or `extends` (a screen the PRD changes), never on a capture |
| `problem`, `task` | one plain sentence each: what is wrong for the user today, and what the PRD asks us to do, in the PRD's terms |
| `goal` | `{"what", "target"}`: the outcome the PRD wants to move and its target, if it gives one |
| `users` | `[{"who", "moment"}]`: who meets this, and in what moment (from the PRD; no persona research yet) |
| `flows` | `HF-<n>` for each main journey, then `UC-<n>` for each unusual case the PRD names (refusals, no network, expiry, a second try…). Step ids start `hf<n>-` / `uc<n>-`. Each screen step lists `prd`, the `PRD_TRACE.md` ids it shows, instead of `s` |
| `cases` | `[{"case", "gets", "prd", "flow" or "q"}]`: **every** situation the PRD needs the solution to handle, what the user should get, the trace ids (`[]` when the PRD is silent), and the journey that plays it (`flow`) or the open question it waits on (`q`). Every flow is pointed at by at least one case |
| `questions` | `[{"id": "PRD-<n>", "text", "why", "who", "guess", "big"}]`: what the PRD (or its problem diagnosis) does not answer, with the person who can, and the guess the prototype shows meanwhile. Ids are the `PRD-` ids of `PRD_TRACE.md` §2 and `PRD_CRITIQUE.md`, or new ones from the operator's series. `big: true` on the **at most 5** that would change the solution most: the page shows those and folds the rest (with none marked, it shows the first 5). Cases beyond the first 8 fold too, so a non-technical reader meets a short page first |
| `decisions` | where the solution could go more than one way (at most three), drawn as boards; ids are `FD-<n>` (first-idea directions; `DD-` numbers belong to the workflow); each with `because`, why the suggested option helps the user or the goal; `"board": false` with `no_board` as in §3 when nothing differs on a screen |
| `next` | what the run will check next in today's app, one line each |

`build_storyboard.py` checks all of the above (a case that points nowhere, a silent case with no question, a journey no case needs, a capture, a step that cites no PRD id: each a FAIL) and writes `FIRST_IDEA.html` and `FIRST_IDEA.md`. The page has no review store: no OK, notes, picks or lock. The builder replies in chat, if at all.

**May:** draw the PRD's journeys and cases as plainly as the kit allows; show a guess where the PRD is silent, marked as waiting on its question. **May not:** read or draw today's app; claim a component, a final string or a rule the PRD does not make; leave out a case because it is hard to draw (draw it with the closest parts, or point it at its question).

