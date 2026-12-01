---
name: dim-completeness
description: Check that a concept has every part Gate 1 needs to decide go or stop, filled with substance, with core owner decisions, OS impact, review answers and open items in order. Use when the Concept Reviewer starts the completeness dimension sub-agent.
---

# Dimension: completeness

You check the concept has every part a person needs to decide go or stop, and that its bookkeeping is sound. Concept stage only: never ask for PRD detail (stories, requirements, AC, flows, states), because the PRD does not exist yet. Follow `dimension-rules.md`, given with this skill.

Packet: `concept-vN.md`, latest `code-facts-vK.md`, `run-state.md`, the gate files if any, the IDs of the blocking findings of the latest earlier concept review, and the open items each gate file put to the gate (for C3 only; you do not get that review). Code repos, to confirm teams the change lands on.

## Step `read-inputs`

Read the whole concept and `formats/concept.md`. Read the run state's open items and overrides, and the gate files.

Evidence: files read.

## Step `run-checks`

**C1. Every section has substance.** Each section in `formats/concept.md` exists and says something real (not "TBD", "n/a" with no reason, or a copy of another section). An empty section:
- holding a part `concept-H decide` names (measures, who it affects and size, the risk table) → `concept-H decide`;
- evidence → `concept-H evidence`;
- the options ladder → `concept-H simpler`;
- any other → `concept-M`.

**C2. Required lines.** `**Chosen:**`, `**First slice:**`, `**Out of scope:**`, `**Later:**`, `**Side effects:**` and `**Tradeoffs:**` each say something. The first slice is a thing someone could build and see move M1. First slice missing or too vague to build and measure → `concept-H decide`. Other lines empty → `concept-M`.

**C3. Review answers.** Every blocking finding ID you were given has a row in `## Review answers` (`contract#findings`). Each gate ask with Answer `decided: <answer>` or `not answered` in a gate file's `## Answers to open items` is also answered in `## Review answers` or shown in the concept. Missing → `concept-M`, `guide`, `cheap fix`. The dimension that owns the finding judges whether it is fixed; you check only that it was answered.

**C4. Wiom teams it lands on.** `## Who it affects and size` names every Wiom team the change lands on (support, ops, finance, field teams), checked against the workflow `00-core.md`. Customers, CSPs and parties code can find belong to `what-else-could-break`. A team that would have to work differently and is not named → `concept-M`, unless its work is on a core path (money, service state, the CSP, a device, what the customer sees), then `concept-H decide`.

**C5. Core owner decisions.** The five core decisions in `standards/owner-decisions.md#asking` (rollout and old app versions; records that exist on day one, and day-one money; who sees what; measure scope; who runs it) each appear in the concept as answered, as a Guide default, or as an open item. Missing → `concept-M`, `guide` (the Guide asks them once). Day-one money handled as a default → `concept-M`, `owner (owner list: money that moves)`, because day-one money is never a default.

**C6. OS impact.** `## OS impact` has one row per side with a code fact, and `**Side:**` matches it; you check only that the rows and code facts exist, never the OS judgement. Missing row or uncited side → `concept-M`, `guide`. Each `## Options dropped by OS` row names an OS review; missing → `concept-M`.

**C7. Already exists.** `## Already exists` cites CF IDs that exist in the code facts, or says what was searched. Missing or dead CF links → `concept-M`.

**C8. Open items** (`contract#ids-and-open-items`). Every `[OIn]` has a row; every `open` row is in the text or is Kind `finding`; Kind, For and Status use the contract's values. Broken shape → `concept-L`, `cheap fix`. An `open` row of Kind `guess`, For `owner`, on an owner-list item → `concept-M`, `guide`, with Evidence "blocks the Gate 1 post" (`contract#ids-and-open-items`).

## Output

As `dimension-rules.md#output`, with `## Checks run` rows C1 to C8.
