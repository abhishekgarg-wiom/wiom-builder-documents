# SOLUTION_WORKFLOW.md format

Status: v1.0 DRAFT, awaiting Ashish Agrawal's lock. Written by solution-workflow-agent at S4; checked by `checks/s2dcheck.py workflow`; critiqued by solution-critic-agent (WORKFLOW mode); shown by solution-workflow-board; confirmed by the builder at Gate W·V. Once confirmed it is the **workflow of record**: the reused lanes read it where their files say "the confirmed concept".

Contents: 1 Header · 2 Sections §0–§10 · 3 IDs · 4 What the workflow may and may not say · 5 Versions

## 1. Header

```
# Solution Workflow — <slug>

Status: DRAFT v<n>.r<k> | CONFIRMED v<n> by <name>, <YYYY-MM-DD HH:MM>
PRD of record: source/<file> <version> SHA-256 <first 12> · Trace: PRD_TRACE.md v<n> · Apps: <CSP | Customer | CSP + Customer> · Builder: <name>
Built on: <app>/CODE_TRUTH_REPORT.md <ts> · <app>/SHIPPED_BASELINE.md <ts> (CSP only) · <app>/PERSONA_BRIEF.md <ts>, for each app
```

`v<n>.r<k>`: `n` moves when content changes; `k` when only a record changes (a ruling recorded, a critic answer noted).

## 2. Sections

| § | Heading | What it holds |
|---|---|---|
| §0 | The solution in one paragraph | What the app will let each user do, in the PRD's terms, citing the PRD's objective. No new rule |
| §1 | Who acts | `| Actor | App | What they can do in this solution | PRD ids |` |
| §2 | What the user can be in | The states as the app's user meets them, as one `stateDiagram-v2` mermaid block drawn from the PRD's own lifecycle (or from its rules, when it has no diagram), then `| State | What the user should understand in it (intent, never copy) | PRD ids |` |
| §3 | Happy flows | One `### HF-<n> · <name>` block per happy flow (below) |
| §4 | Corner cases known now | `| CC-<n> | Class | From | Trigger | PRD says | Outcome |` (classes: `corner-cases-format.md` §3). The full scan comes at E0; this is what the PRD already names (its refusals, races, duplicates, failures, boundaries) |
| §5 | Screens and surfaces | `| S-<n> | Name | App | New or extends | Flows | Entry points |`. Name is descriptive ("status screen"), never copy. "Extends" names the shipped screen and its `SHIPPED_BASELINE.md` row (customer side: its `CODE_TRUTH_REPORT.md` finding, since that builder has no baseline). Push, SMS, WhatsApp and in-app messages are surfaces too. Mark each surface that asks for, shows or promises money, teaches the recharge model, or is a chat state: the customer checkpoints are set from these marks at Gate W·V |
| §6 | Design decisions for the builder | One `### DD-<n> · <question>` block per choice the PRD leaves open (below) |
| §7 | Questions for the PRD owner | `| PRD-<n> | Question | Owner | Blocks | Meanwhile |` (carried from the trace's §2, plus new ones). Meanwhile says what the build will do until answered, or "blocked" |
| §8 | Trace map | `| PRD id | Covered by | Note |`: one row per app-facing trace row. Covered by lists `HF-`, `CC-` and `S-` ids, or reads `OUT — <reason>` |
| §9 | Out of scope | `| What | Why (PRD id or boundary) | Who owns it |`: what this run will not design (another app, the ops tool, backend rules, later releases) |
| §10 | Build notes | For F8 and E8: the mock data each happy flow needs to run end to end; the scenarios each known corner case needs; every server contract the app assumes (each a flag for backend) |
| §F | Flags | `SW-` flags, one per line, each with its owner. Those owned by the builder are shown on the Gate W·V page and asked at Gate W·V |
| §G | Revision log | `v<n>.r<k> — <ts> — <what changed and why>` |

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
