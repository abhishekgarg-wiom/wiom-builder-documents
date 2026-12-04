# Phase 4 · Hand over and learn
> **In plain words** · How the agent hands the work to engineering, asks for feedback, scores the run and learns from it.
> - **What you need to do:** nothing. This is the agent's instruction file for this phase.

Part of the Solution to Design procedure (`01-solution-to-design-agent/skills/solution-to-design-agent/SKILL.md`), §9: X1 and X2. The core file still binds; section and rule numbers (§4, R10…) point into it.

**X1 starts as a draft.** When the Gate E APK is sent to the builder, run X1 on it into `<run>/_speculative/X1/` while they review; on `SOLUTION ACCEPTED` for that same APK, promote it and publish. A rebuild throws the draft away.

**X1.** Apply apk-handoff (CSP) or customer-apk-handoff (customer) to the accepted APK, H0–H7, with **the full section set** (screens, APK vs spec, component, web page and copy, tokens, code, lifecycle, gaps, checklist, questions), the PRD, and `PASS_E.md` as comparison only. The prototype stays at the top. Its code section names the base commit and the result of the drift check before X1; after a "keep" ruling, it lists the changed files the merge will meet. Publish to the **same URL** the passes used, so reviewers keep one link; the review file `handoff/handoff.md` is written by the same build. Record `HANDOFF PUBLISHED …`.

**`SOLUTION_PACKAGE.md`**, assembled after X1 (apk-handoff H7's "link it from the package" means this file). The final package: the PRD of record (version, SHA-256), the confirmed workflow and every ruling (quoted), the gate lines of W, L·F, F, L·E and E, links to every stage file and to `pass-F/`, the APK (path, SHA-256, branch, commit), the base commit it was cut from and the last drift check (its `REPO MOVED` line, with the changed files the run had read, or "not moved"), `BUILD_REPORT.F.md` and `BUILD_REPORT.E.md`, the page link and the review file, QA, values and coverage, and the open flags table with owners. Nothing silently dropped.

**Languages.** When copy wrote only Hindi in this run, the handoff's English section says so in one line ("Hindi only in this phase, by the builder's ruling") instead of failing; the English pass comes with the English copy.

**Hand off.** Give the builder the page link, the review file path, the APK path and the open flags. **One message per owner who must act before release:** for each owner in the open-flags table with an item that must be done before release (the server team, the word-list owner, the PM, the design-system owner, any other), draft one plain message holding only their items, each with what to do and why; the builder's message links them ("<n> messages for other teams, ready to forward: <link>"). In the builder's message, ask one optional question, in plain words: "One last thing, optional: what was the hardest, slowest or most confusing part of working with me?" Log any answer as `FEEDBACK`. Close with notebook §9 and §10 (your own notes for the learning helper).

A small ruled change after the hand-off may be made by the operator's pen (phase 2), then republished to the same URL.

When X1's captures are done, shut the emulator down (`emu.sh down <run>/_operator/scratch/emu.log`).

**X2 — learn.** Run `python3 01-solution-to-design-agent/checks/s2dcheck.py score <run>/MISSION_NOTEBOOK.md --out <run>/RUN_SCORE.md` (log `RUN SCORED`), then launch learning-agent (`learning-agent.md`) with the run dir and the ledger. It writes `LEARNINGS.md`, updates `01-solution-to-design-agent/learning/LEDGER.md`, and drafts at most three proposals; log `LEARNED <n> learnings, <k> proposals — LEARNINGS.md`. Tell the builder in two plain lines what the run taught and that the procedure owner will see the proposals; the builder has nothing to do. The proposals are never applied by the run: the procedure owner decides, and an approved one comes back as a pull request, then a change on trial. When a run stops before X1 (abandoned, or paused for good), run X2 on what exists: a stopped run often teaches the most.
