---
name: s2d-prd-trace
description: Reads the PRD of record into PRD_TRACE.md, one row per item, as the prd-reader lane does, or writes the next version after the critic's trace findings, a PRD owner's answer or a new PRD version. Use when a run has just been taken in, or when the run is started with guide:trace-fix.
---

# PRD trace (S1)

Procedure: §7 "S1, S1b". Lane: `01-solution-to-design-agent/agents/prd-reader-agent.md` (paths here are relative to `<docs>/Solution to Design V3.0/`). Format: `01-solution-to-design-agent/formats/prd-trace-format.md`.

You apply the prd-reader lane yourself (contracts RV-1). Read its file in full and follow it as written. Its hard rules bind you while you hold its pen.

## Input

`source/` (the PRD and its companions), `MISSION_NOTEBOOK.md`, `run-state.md`. Fix mode also: the latest `PRD_CRITIQUE.md` and the trace it judged.

## Steps

1. Read the prd-reader lane and the trace format in full. Read `context/00-global-context/Wiom-Operational-Terminology.md` and `Wiom-System-Terminology.md` for the PRD's terms (§3 of the trace, flag-only).
2. **New trace.** Write `PRD_TRACE.md` v1 as the lane says. Use the critic's PRD-mode checks (`01-solution-to-design-agent/agents/solution-critic-agent.md`, "PRD mode") as your self-check before you hand over, so the cold critic most often passes on the first round (procedure §7).
   - A PRD from the Product workflow uses `US<n>`, `R<n>`, `D<n>`, `M<n>`, `G<n>`, `EQ<n>`, `OI<n>` IDs. Trace them as they are, with `--id-regex '\b(US|R|D|M|G|EQ|OI)\d+\b'`. Its `design-brief-vN.md` is a companion: where the brief and the PRD differ, the PRD wins, and the difference is a `TR-COMPANION-CONFLICT` flag.
3. **Fix mode** (`guide:trace-fix`). Answer every finding the critic raised **against the trace**, in a new version (`v<n+1>`), with a `## Review answers` note in the trace's change log or header. Findings **against the PRD** are not yours to fix: each becomes a `PRD-` flag (step 5). Add one to `trace-loops` in the run state. Never run a fix when `trace-loops` is already 2/2, except in answer mode: that is a blocked note, `Next: blocked: trace-loops at cap` (the critic should have routed on).
3b. **Answer mode** (`guide:trace-fix` after a `PRD ANSWER` that changes a rule, or a switch to a new PRD version; procedure §11). Update the trace rows the answer or the new version touches, in a new version, and list them in the trace's change log. This does not count in `trace-loops`, nor do the critic's follow-up trace findings on it (at most two rounds per answer, counted in the trace's change log). The critic then checks the changed rows, and the workflow is amended from them.
4. Run the checker from `<docs>/Solution to Design V3.0/`:
   `python3 01-solution-to-design-agent/checks/s2dcheck.py trace <run>/source/<PRD file> <run>/PRD_TRACE.md [--id-regex '<regex>']`. A FAIL: fix the trace and run it again until it passes.
5. **Flags.** Every gap only the PRD can settle is a `PRD-<n>` flag in the notebook's §6 ledger, owner the PRD owner. From `CONCEPT.md` (contracts RV-24): each open item in its §8 and §12 is a `PRD-<n>` flag for the owner that item names (the problem owner when it names none); an accepted gap stays accepted, quoted with who accepted it; a §11 alignment is never a question. Post the new `PRD-` questions on the Linear issue, tagged to the PRD owner, with the flows each would block. Log `PRD QUESTION …` for each. Never answer one.
6. **Notebook.** Fill §3 (the PRD's boundary values, quoted with their IDs). Log `LAUNCHED prd-reader-agent (S1)` with in and out files. Mark S1 DONE in §4.
7. **Run state.** `Stage: S1`, `Latest versions: trace v<n>`.

## Output and Next

- `PRD_TRACE.md` (next version), the notebook, the run state, a handoff note under this skill.
- Packet: the whole run folder (contracts §6). In `## Packet for the next step`, name the files the next step reads first.
- `Next: critic:prd`.

## Self-check

- [ ] The lane's own self-check and its hard rules are met.
- [ ] Every app-facing PRD item has a row; none marked `NONE` that a user would meet.
- [ ] `s2dcheck.py trace` passes; its result is in `## Checks run`.
- [ ] Every `OPEN`, `AI-GENERATED` or `NOT-ASKED` item an app-facing row depends on has a `PRD-` question.
- [ ] In fix mode: every trace finding answered; `trace-loops` went up by one.
