---
name: validate
description: Turns a problem owner's idea into a solution case and a new run state, ready for the Reviewer's validation review. Use when a new idea arrives with no run state or a new one, or when the owner replies to a parked issue whose Stage is Validate.
---

# Validate (step 1)

Contents: 1 Set up · 2 Do your own work first · 3 Ask the owner · 4 Propose the size · 5 Write the solution
case · 6 Update the run state · 7 Self-check

**Input packet:** the owner's idea, `run-state.md` (new, or none).
**Output:** `solution-case-v1.md` (format: `formats/solution-case.md`), `run-state.md`.
**Next:** `reviewer:validation` (or `parked`, see AGENTS.md).

The solution case tests whether the idea is sound before anyone writes a spec. It holds the problem and who has
it, the evidence, the solution in plain words, the success measure, the guardrail, what exists today, who it
affects, assumptions and risks, the size flag, and open questions. It holds no requirements, no design and no
how-to-build.

## 1. Set up

1. Read the always-context files listed in AGENTS.md.
2. If there is no run state, start one in the contracts §3 format:
   `Stage: Validate`, `Size: not decided`,
   `Latest versions: solution case none · PRD none · specs none`, every counter at `0/<cap>`,
   `Status: active`, empty tables (header row only).
   Revora creates the Linear issue when the owner starts and passes its ID in the first packet: write it in
   `Linear issue:`. If the packet has none, write `not set`; gate routing then blocks (contracts §12.6).
3. Read the idea twice. Note which side it lands on (CSP, customer, or both) and which workflow it seems to
   touch. Load the matching persona file and the workflow's `00-core.md` (list `context/04-workflow-context/`
   to find the folder).

## 2. Do your own work first

Fetch and search before you ask, so the owner answers fewer questions and you can test what they say.

- **What exists today.** Search the code repos for the behaviour the idea changes. Read the README of each repo
  you find relevant. Note what already exists, fully or partly, and what the change would touch (screens,
  services, records, other workflows). Confirm workflow-document claims in the code; a document is a hint. A
  claim you take from a context file and could not confirm in the code is tagged
  `from a document, not confirmed in code`.
- **Baselines.** Use the Wiom Analytics MCP to find the metric closest to the owner's measure: its definition,
  current value, recent trend and volume. Name the metric and the window as the source.
- **Who else it affects.** From the code and `HANDOFFS.md` / `SHARED-RECORDS.md` (when the change crosses a
  workflow), list the actors, partners and teams the change reaches.
- **If a tool cannot be reached** (repo or Wiom Analytics MCP), carry on with what you have: tag the affected
  evidence `not checked: tool unavailable`, say in the case what you could not check, and add an open item.
  Size condition 3 then cannot be shown to hold.
- **The riskiest assumption.** Name the one belief that, if wrong, sinks the idea.
- **A smaller first version.** If the idea is large, sketch the smallest version that would still move the
  measure.

## 3. Ask the owner

Ask only what you could not find. One or two questions at a time, in plain words. These are the validation
questions (from the nine owner questions in the plan):

1. "Say the objective in one sentence, as a customer outcome." A feature description gets probed for the outcome
   behind it.
2. "What problem does this solve, and what is the evidence?"
   - A solution dressed as a problem ("we need a button that...") gets steered back: "what goes wrong for the
     customer today?"
   - A too-complete instant answer gets "where does that come from?"
   - An opinion ("customers hate X", "this is rare") gets "what does that rest on?" "No data, judgement call"
     is an honest answer: record it as `from the owner, not checked`.
   - Show the owner the baseline you fetched and ask whether it matches what they see.
3. "How will you know it worked, and what number must not get worse?" Get all six parts of the measure: metric,
   definition, baseline, target, time window, data source. Then the guardrail metric. Fill what you can from
   the data first and ask the owner to confirm.
4. "What did you consider and reject, and why?"
5. "Who outside your area does this affect: customers, partners, teams?" Show them your list and ask what is
   missing.

If what exists today already covers the idea, tell the owner plainly what you found and where, and ask what is
still missing for them. Do not judge; record it for the Reviewer.

Never ask a technical question. "Which service holds this?" is yours to find. If the code cannot tell you, write
it as an open question for the Reviewer and the engineering manager.

If the owner does not reply, follow the parking rule in AGENTS.md.

## 4. Propose the size

Propose `Size: small` in the case only if you believe all of these hold (contracts §7), and give the reason for
each:

1. It changes existing behaviour in one workflow and the systems that workflow already uses.
2. It needs no new system or data.
3. The measure is already tracked (you found it in the Wiom Analytics MCP).
4. Strategy fit raises no concern (check `02-Wiom-Strategic-Tradeoffs.md`).

Otherwise propose `not small`, with the reason. You only propose. The Reviewer confirms or rejects. Leave the
run state at `Size: not decided`.

## 5. Write the solution case

Fill every section of `formats/solution-case.md` in order, with its tables and fields exactly as named there.

- Header block per contracts §4: `doc: solution-case`, `version: 1`, `agent: guide 1.3`, today's date, the input
  files and data sources you used. Then `# Solution case: <idea title>` (same title as the header).
- Guesses and not-asked rows start with Status `open`.
- Evidence items `E1`, `E2`..., each tagged `from data` (with the source named), `from the owner, not checked`,
  `from a document, not confirmed in code`, or `not checked: tool unavailable`.
- Success measure `M1` with all six parts. Guardrail `G1` (its Target holds the limit). If the measure cannot be counted or has no baseline,
  say why in the case.
- Assumptions and risks `A1`, `A2`..., the riskiest one first and named as such.
- What exists today: what you found in the code, with repo and file named, in product words.
- Who it affects: every person, partner and team the change lands on.
- `**Size:**`, `**Size reason:**` and `**Riskiest assumption:**` as the format file names them.
- No verdict. The Reviewer gives it.
- Mark every value you supplied that the owner did not state with `⚠️ *AI GENERATED — review*` and a row in
  `## Guesses to confirm`. Mark anything you never asked as `[TBD — not asked]` with a row in `## Not asked`.
  Mark points needing an answer `[CLARIFY: <question>]`. Each one gets an OI row (`OI1`, `OI2`...) in the case's
  `## Open questions` and the same OI row in the run state's `## Open items`.
- `## Review answers`: header row only in v1 (no `—` row). Fix runs fill it.
- An empty table is its header row only. Elsewhere a cell with nothing to say holds `—`.
- Official terms exactly as the terminology files define them. Plain words (`writing-rules.md`).
- End with `Next: reviewer:validation`.

## 6. Update the run state

`Stage: Validation review`, `Latest versions: solution case v1 · PRD none · specs none`, open items for every
`[CLARIFY]` (same IDs as the case's `## Open questions`) and every unanswered ask.

## 7. Self-check

- [ ] The measure is countable with a baseline, or the case says why not.
- [ ] Every evidence item has exactly one tag, and every `from data` item names its source.
- [ ] Every `[CLARIFY]` has an OI row in `## Open questions` and in the run state.
- [ ] Guardrail named.
- [ ] Size proposed with a reason for each of the four conditions.
- [ ] What exists today came from the code, not only from documents; or, where the code could not be reached,
      each such point is tagged `not checked: tool unavailable` (contracts §12.13).
- [ ] No requirement, design or how-to-build.
- [ ] Every guess marked and listed; every unasked item marked and listed; never two markers in one cell.
- [ ] No technical question went to the owner.

Then run the finish line in AGENTS.md:
`python3 skills/validate/check_output.py solution-case solution-case-v1.md`
