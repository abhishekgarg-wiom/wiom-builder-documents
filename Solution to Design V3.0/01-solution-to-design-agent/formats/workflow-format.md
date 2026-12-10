# SOLUTION_WORKFLOW.md format

Status: v1.0 DRAFT, awaiting Ashish Agrawal's lock. Written by solution-workflow-agent at S4; checked by `checks/s2dcheck.py workflow`; critiqued by solution-critic-agent (WORKFLOW mode); shown by solution-workflow-board; confirmed by the builder at Gate W·V. Once confirmed it is the **workflow of record**: the reused lanes read it where their files say "the confirmed concept".

Contents: 1 Header · 2 Sections §0–§10 (§0 Review brief) · 3 IDs · 4 What the workflow may and may not say · 5 Versions

## 1. Header

```
# Solution Workflow — <slug>

Status: DRAFT v<n>.r<k> | CONFIRMED v<n> by <name>, <YYYY-MM-DD HH:MM>
PRD of record: source/<file> <version> SHA-256 <first 12> · Trace: PRD_TRACE.md v<n> · Apps: <CSP | Customer | CSP + Customer> · Builder: <name>
Built on: <app>/CODE_TRUTH_REPORT.md <ts> · <app>/SHIPPED_BASELINE.md <ts> · <app>/PERSONA_BRIEF.md <ts>, for each app
```

`v<n>.r<k>`: `n` moves when content changes; `k` when only a record changes (a ruling recorded, a critic answer noted).

## 2. Sections

| § | Heading | What it holds |
|---|---|---|
| §0 | Review brief | The Review 1 write-up designers and PMs decide from, in plain words: one opening paragraph (the solution), then ten parts (below). No new rule |
| §1 | Who acts | `| Actor | App | What they can do in this solution | PRD ids |` |
| §2 | What the user can be in | The states as the app's user meets them, as one `stateDiagram-v2` mermaid block drawn from the PRD's own lifecycle (or from its rules, when it has no diagram), then `| State | What the user should understand in it (intent, never copy) | PRD ids |` |
| §3 | Happy flows | One `### HF-<n> · <name>` block per happy flow (below) |
| §4 | Corner cases known now | `| CC-<n> | Class | From | Trigger | PRD says | Outcome |` (classes: `corner-cases-format.md` §3). The full scan comes at E0; this is what the PRD already names (its refusals, races, duplicates, failures, boundaries) |
| §5 | Screens and surfaces | `| S-<n> | Name | App | New or extends | Flows | Entry points |`. Name is descriptive ("status screen"), never copy. "Extends" names the shipped screen and its `SHIPPED_BASELINE.md` section, on both sides. Push, SMS, WhatsApp and in-app messages are surfaces too. Mark each surface that asks for, shows or promises money, teaches the recharge model, or is a chat state: the customer checkpoints are set from these marks at Gate W·V |
| §6 | Design decisions for the builder | One `### DD-<n> · <question>` block per choice the PRD leaves open (below) |
| §7 | Questions for the PRD owner | `| PRD-<n> | Question | Owner | Blocks | Meanwhile |` (carried from the trace's §2, plus new ones). Meanwhile says what the build will do until answered, or "blocked" |
| §8 | Trace map | `| PRD id | Covered by | Note |`: one row per app-facing trace row. Covered by lists `HF-`, `CC-` and `S-` ids, or reads `OUT — <reason>` |
| §9 | Out of scope | `| What | Why (PRD id or boundary) | Who owns it |`: what this run will not design (another app, the ops tool, backend rules, later releases) |
| §10 | Build notes | For E8 (the one build; F8a's plumbing reads it too): the mock data each happy flow needs to run end to end; the scenarios each known corner case needs; every server contract the app assumes (each a flag for backend) |
| §F | Flags | `SW-` flags, one per line, each with its owner. Those owned by the builder are shown on the Gate W·V page and asked at Gate W·V |
| §G | Revision log | `v<n>.r<k> — <ts> — <what changed and why>` |

**§0 Review brief.** Parts 1 to 7 are also written as `brief.json` for the Review 1 prototype and canvas (`skills/working-prototype/kit/brief.py`), so the review links carry them. The page opens with it; everything else is folded under "Details for the team". A designer reads it in about 10 minutes. Write it last, from the PRD, the trace, `PERSONA_BRIEF.md`, the code-truth report and shipped baseline, and §1–§9. Open with one paragraph: what the app will let the user do. Then these `###` parts, in this order (numbering optional; `s2dcheck.py workflow` requires all ten):

| Part | Holds |
|---|---|
| `### 1. The problem` | What goes wrong today, for the customer and for Wiom, with any number the PRD gives |
| `### 2. The objective` | What success looks like: the measure and today's baseline |
| `### 3. Who the customer is` | Who, their situation, language, device, what they know or worry about (persona brief) |
| `### 4. Jobs to be done` | Functional, emotional and social, one line each: "When …, I want …, so I can / so I feel …" |
| `### 5. Today's journey` | The steps as lived today (who acts, where it breaks, what happens when a step goes wrong: this becomes today's flow chart), today's screens (image lines, below; the captures in `<app>/baseline/`, where the run has them) |
| `### 6. The new journey` | The steps, the draft screens (image lines, below), what changes from today |
| `### 7. How it helps` | Against each job and the objective's measure; who else benefits (partner, support, ops) |
| `### 8. Decisions for you` | Each open decision as a question with options and its four-row comparison (format below), then `**Decided already**` and one line each |
| `### 9. Risks and open items` | Each with the person who owns it (a `| Risk or open item | Who owns it |` table) |
| `### 10. Links` | The working prototype (the sign-off surface), the draft screens, "Technical details: below on this page" |

Plain-words rules: no internal codes (`DD-`, `HF-`, `CC-`, `PRD-`, `S-`, `X-n-n`, `SOL-`; the checker fails on them), no § references, no lane or flag names, no em dashes; people by name and role; Hindi copy only where a decision is about the words. Image paths are relative to the run folder; the page embeds them. An image line, one per screen (several on one line form a row):

```
![Today: the plans page, nothing about the pickup](<app>/baseline/plans.png)
```

A good job line:

> **Functional:** When my plan has ended and I don't want Wiom any more, I want the net-box picked up from my home, so I can get my ₹300 back without going anywhere.

Each decision (`s2dcheck.py asks` checks this shape; it is the same in messages to the builder):

```
**1. <the question, in one line>?**
**A.** <option>: what it means for the user (suggested)
**B.** <option>: …
*Why A:* <one line, from the persona, today's app or a past decision>

| | A | B |
|---|---|---|
| Effect on the goal | <on the PRD's measure, or "Not measured"> | … |
| Customer effort | <taps, messages, waits> | … |
| Risk | <money or trust> | … |
| Team effort | <backend or ops> | … |
```

**Choose on reasons, not looks** (procedure owner, 2026-12-07): every option of every open decision carries these four rows, so the builder decides on objective grounds, not on which screen looks nicer. Where a value is not known, write "Not measured"; never invent a number. `s2dcheck.py workflow` fails a decision missing a row or a cell. §6 carries the same table for each decision, and the working prototype shows them beside each switch (`01-solution-to-design-agent/skills/working-prototype/SKILL.md`).

Exactly one option carries "(suggested)", and the `Why` letter is that option. Every open `DD-` item in §6 is one question here; §6 keeps the full option text and its sources.

**A happy flow block:**

~~~
### HF-<n> · <name>

| App | Actor | Starts from | Ends in | PRD ids |
|---|---|---|---|---|
| CSP | CSP owner, Admin | <entry point: push, home card, drawer row> | <state> | R3a, R4a, R4c, T5 |

Steps
1. <actor> — <what they do or what happens> — S-<n>
2. app — <what the app shows or asks, as intent> — S-<n>
…

```mermaid
flowchart TD
  …
```
~~~

A happy flow is the path a user takes when everything goes as the PRD intends: the main way each story is done. Each app-facing PRD story has at least one happy flow in its trace-map row, or the row reads `OUT — <reason>`; the checker enforces it.

**A design decision block:**

```
### DD-<n> · <the question, in one line>

Why open: "<the PRD's words that leave it open>" — <PRD id>, or "the PRD is silent on how; it fixes only what" — <PRD id>
Options:
- (a) <option> — <what it means for the user and the build>
- (b) <option> — …
Compare: the four-row table of §0 part 8 (goal, customer effort, risk, team effort; "Not measured" when unknown)
Recommendation: (<letter>) — <why, citing the persona brief, the baseline or a doctrine>
PRD ids: <ids>
Ruling: pending   (always: the builder's ruling lives in the gate log and notebook §7, which every lane receives; this file is never edited to record it)
```

Typical decisions: where the feature enters the app (home card, drawer, new tab), whether a step is a screen or a sheet, the order of two steps the PRD leaves unordered, what the user sees while the server confirms. Not a decision: anything the PRD settles. If the PRD settles it, it is followed.

## 3. IDs

`HF-<n>`, `CC-<n>`, `S-<n>`, `DD-<n>`, `PRD-<n>`: numbered from 1 in each run, never reused. A removed item keeps its ID with `(removed in v<n>)`. `CC-` and `PRD-` numbers are one series per run, handed out by the operator (solution-notebook §5): start from the numbers your launch gives.

## 4. What the workflow may and may not say

- **May:** the flows, their order, their entry points, the screens at name level, which states the user meets, which shipped screens are extended, the open choices, the questions.
- **May not:** a slot order, a component, a colour, a Hindi or English string, a motion, a rule the PRD does not make. A state the user meets that the PRD never names is a `PRD-` question, not a state.
- **Every step cites.** Each step and each state traces to a PRD id, a shipped screen in the baseline, or a `DD-` item. A step with none of the three is an invention (`SW-UNTRACED`), and the critic blocks it.

## 5. Versions

The file is edited only by solution-workflow-agent, with one exception: on the builder's recorded yes at Gate W·V the operator writes its `Status:` line as `CONFIRMED v<n> by <name>, <ts>`. After Gate W·V it is frozen at the confirmed version. An amendment (a PRD answer, a new PRD version, a gate change that departs from it) is a new version by the same agent, critiqued and confirmed again; the old file is kept as `SOLUTION_WORKFLOW.<YYYYMMDD-HHMM>.md`.
