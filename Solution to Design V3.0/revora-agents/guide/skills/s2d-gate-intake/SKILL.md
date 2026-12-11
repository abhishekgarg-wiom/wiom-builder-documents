---
name: s2d-gate-intake
description: Records a person's reply after a gate, a spec lock, a parked run or a blocked step, word for word, stamps only what their words allow, asks any ruling still owed, and routes the run. Use when a person has replied in a Solution to Design run and the run is started with guide:gate.
---

# Gate intake: every reply from a person

Procedure: §7 "Gate W·V", "The base commit", "Gate L·F", "Gate F"; §8 "E0", "When the gate cannot be reached as things stand", "Gate E"; §11 (the PRD changes); §12 R4 and R10. Notebook: the solution-notebook skill §1 (§7 "superseded"), §4 (gate-log lines). Contracts §7 (the routing table), §8, RV-8, RV-11, RV-13, RV-16, RV-18 to RV-22. Who signs and a relayed yes: `reference/sign-offs.md` §1–§3. Feedback: `reference/feedback.md` §2. The storyboard: `skills/s2d-storyboard/SKILL.md` (change round and lock modes); the working prototype: `skills/s2d-workflow-page/SKILL.md` step 4.

## Input

The run folder (contracts §6): `run-state.md`, `MISSION_NOTEBOOK.md`, `FEEDBACK.md`, the latest wait (the gate turn `gate-<w|lock|f|e>-turn-<n>.md`, or the parked open item, or the blocked note), and the reply with its Revora name and time. While a wait an owner holds is open (W·V, L·F, L·E, E) and the Review 1 ticket exists: its comments since your last read.

## Steps

1. **Append** the notebook lines of every handoff note written after your own last note. Log `RESUMED at <stage>`, and run the base-commit drift check (procedure §7): `git fetch` the app repo and compare its branch tip with the base commit; log `REPO MOVED …` if it moved.
2. **Which wait.** The run state's `Stage` and `Status`, and the last `Next:` value: `gate-w`, `gate-lock`, `gate-f`, `gate-e`, `parked` or `blocked: <reason>`.
3. **Who may answer** (contracts §1, §7, RV-18): the builder for Review 1's picks and change notes, "create it", Gate F, and copy's JUDGMENT and PC items; **an owner of the app** (its `Owners` line, or Ashish Agrawal) for the yes at W·V, the locks at L·F and L·E, and the yes at E (the builder's own yes when they are an owner); the PRD owner for a `PRD-` question; for a block, the person the reason names, else the builder. An owner's yes comes in this chat under their Revora name, or as their comment on the Review 1 ticket (quote it with the comment's link), or relayed by someone with the owner's words quoted (`relayed by <name>`). "She's fine with it" with no words of hers is not a yes: ask the owner on the ticket. Log every owner's yes as `OWNER YES <Review 1 | Sign-off F | Sign-off E | Review 3> by <owner>, <ts> — "<words>" — via <chat | Linear <id> comment <url> | relayed by <name>>` before the gate line, on the same words. Ashish Agrawal's yes on a system or business call: `ORG ALIGNMENT by Ashish Agrawal, <ts> — "<words>" — <the call>`, never asked again. A reply from anyone else is recorded as a comment, never as the answer: ask the holder again and end with the same wait. The second such reply in a row: open item naming the holder, `Status: parked`, `Next: parked`.
4. **Record the words**, verbatim, with the name and the reply time (RV-8), in the notebook line format. Never paraphrase. Each ruling on a `DD-` item or a flag gets its own `RULING <id> by <name>, <ts> — "<words>"` line. "Accept all suggestions" is a ruling on every listed decision not picked otherwise, one `RULING` line each citing the same words. Anything said about the agent itself is logged word for word as `FEEDBACK`.
5. **Act on the wait**, as below. Every message you send opens with the status header and asks in the question shape (contracts RV-21).
6. **After each sign-off is recorded** (Review 1, Sign-off F, Review 2, Sign-off E, Review 3), fill that step's section of `FEEDBACK.md` (`reference/feedback.md` §2: rounds and why, unclear questions, corrections, waits, the step's `FEEDBACK` lines by role, one or two suggested changes; people by role, never by name; no customer data) and log `FEEDBACK UPDATED <step>` (contracts RV-22).

## Gate W·V (the wait `gate-w`)

The builder reviews the solution on the working prototype and answers in the reply (RV-16). Read the reply into `STORYBOARD_REVIEW.md` (format: `01-solution-to-design-agent/formats/storyboard-format.md` §5), quoting every note exactly; with no page store, the "Screens" rows come from the reply, by step id, and "Seen on" is the storyboard version the turn named. Keep the previous read as `STORYBOARD_REVIEW.<YYYYMMDD-HHMM>.md`. Log `STORYBOARD REVIEW READ v<m>, <ts> — …`. Then:

- **The Review 1 ticket** (RV-19). The builder's "create it", with the owner they picked: create the ticket in Linear from `_operator/scratch/MSG_review1_ticket.md`, in the PRD ticket's team, assigned to that owner, linked to the PRD ticket as related; log `REVIEW TICKET CREATED <id> for <owner> — OK by <builder>, <ts> "<words>" — PRD <id>`. No Linear access: give the builder the text to paste and log `REVIEW TICKET CREATED — not created: <why>`. Then `Next: gate-w` (the owner's yes is still owed), unless the same reply carries it. A new version published in a round goes on the same ticket as one comment saying what changed, shown to the builder first.
- **A pasted reply** (contracts RV-23; procedure `phase-1-understand.md`, "Rounds"). Text from **Copy my reply** (the working prototype's, or the review canvas's Your reply board: the same shape) is the pasting person's words: quote it whole in `STORYBOARD_REVIEW.md`, then read it item by item. A **Pick** is a pick (below). **Something new**, with their idea, and each **Your note** on a step are change notes: the note names the step and the options that were on, and is sorted as the next two bullets say. **Not picked yet** stays open and is asked again. **Take the suggestion for the rest** is "Accept all suggestions" for the choices not picked. The answer line is their answer: **Lock it** (as the builder's "Lock it", below), **Not yet** (rulings recorded, no gate), or **Change** (the change notes). Pasted by the builder, it is the builder's words: an owner's yes still needs the owner.
- **Picks.** Each pick in the reply (`DD-1 (c)`, "the chip", or a pasted **Pick**) is the builder's own words: log `RULING DD-<n> (<letter>) by <name>, <ts> — "<words>"`. A pick that is unclear (no letter, or two options named) is asked back once, quoting the options.
- **Change notes on screens** that keep the workflow's flows, steps and screens: one change round, all notes together: apply `skills/s2d-storyboard/SKILL.md` (change round), rebuild the pages and the working prototype from the changed data as `skills/s2d-workflow-page/SKILL.md` steps 3–5 say, write the next `gate-w-turn-<n>.md` saying what changed (the storyboard's "changed since" rows), and end `Next: gate-w`. Not counted in any loop: the builder decides when to stop.
- **A note that changes a flow, a step or a screen** of the workflow: an `O-` flag for the workflow lane, `SB-WORKFLOW-GAP` in the ledger, `Next: guide:workflow-fix` (amendment mode; the storyboard follows in that run).
- **First confirmation.** Before any stamp: every open critique finding left at the cap (contracts §8) and every builder-owned flag has a `RULING` line, every board has a ruled pick or the builder took its recommendation in words, and no change note is open. If not, ask what is left, one item per question, then the gate question again; on no answer, `Next: gate-w`. Then, on **an owner's yes** (the builder's own when they are an owner: the line ends `— builder is a <app> owner`) to a named workflow version and storyboard version: `OWNER YES Review 1 …`, then `WORKFLOW CONFIRMED v<n> by <name>, <ts> — "<words>"` and, in the same minute, `STORYBOARD LOCKED v<m> by <name>, <ts> — workflow v<n> — picks <DD-…> — prototype v<p> REVIEW1_PROTOTYPE.html sha <12> — page STORYBOARD.html v<m> — PNGs at F9 (RV-15)` (the same words lock the prototype they saw; sha from `s2dcheck.py sha`). A builder who is not an owner saying "Lock it" closes the picks and change notes, not the gate: record it, post the lock summary on the Review 1 ticket for the owner (shown to the builder first), and `Next: gate-w`. The prototype data travels to pass F: it stays in `prototype-data/`; and in the same run, before routing: the workflow's `Status:` line `CONFIRMED v<n> by <name>, <ts>`; the storyboard stamped (`skills/s2d-storyboard/SKILL.md`, lock: `status`, `picks`, rebuild, attach); notebook §7 filled with the confirmed version, the locked storyboard version with its picks, and every ruling, verbatim; `EXEMPTION (c) — PRD of record`; on the customer side the `CHECKPOINTS` and `BELIEF GATE` lines from the workflow's §5 surfaces (procedure §7, "Gate W·V"); `APP ORDER` with two apps. Run state: `Pass: F`; `App:` with `now:` the first app in `APP ORDER` (or the only app) and `order:` as ruled (`n/a` for one app); the `Owners` lines unchanged. `FEEDBACK UPDATED Review 1`. `Next: guide:design`.
- **An amendment mid-run** (the notebook already holds a `WORKFLOW CONFIRMED`). On a yes to the amended version: keep the old §7 verbatim under `§7 (superseded <ts>)`, write the new §7 with the amendment's rulings, stamp the workflow's `Status:` line and the storyboard's new version (`STORYBOARD LOCKED v<m>`, the redrawn screens), keep `EXEMPTION (c)` as it is, keep `Pass`. Every stage the amendment touches is STALE in §4. `Next: guide:design` (fix mode, narrowed to what the amendment touches).
- **A change to the workflow asked in words** (not a screen note): an `O-` flag for the workflow lane. `Next: guide:workflow-fix`. Not counted in `workflow-loops`.

## Spec lock (L·F, L·E)

- **Lock:** only on an owner's words (or a `STANDING LOCK` in their words): `OWNER YES Sign-off F|E …`, then write line 1 of each locked file as `LOCKED v<n> by <name>, <ts> — per gate log <ts>`, only for the files the owner locked (the four specs; the comms §4 hand-off and the glossary rows when they were in the sitting). Log `SoT LOCKED (pass F|E) …`. Copy's JUDGMENT and PC items need the builder's own answers (procedure §7, "Gate L·F"): if any is still open, ask the builder; if the builder is not the one replying, end `Next: gate-lock` with those items for the builder. Only when the locks and every JUDGMENT and PC answer are recorded: `FEEDBACK UPDATED Sign-off F|E`, `Next: guide:copy` (final mode).
- **Amend:** an `O-` flag per amended row for its owning lane. `Next: guide:design` (fix mode, narrowed to the amended rows).

## Gate F

A reply pasted from **Copy my reply** (the canvas's Your reply board or the working prototype's) is read as at W·V (contracts RV-23): its notes on steps are changes (below), its answer line is the builder's answer. On the builder's yes: `HAPPY FLOWS ALIGNED by <name>, <ts> — "<words>" — <app> — canvas v<n> — <HF ids>`, and `FEEDBACK UPDATED Review 2`. Then the **E0 snapshot**: copy every pass-F stage file, `OUTPUT.md` and the review canvas's `spec.json` and `png/` into `<app>/pass-F/` unchanged, and point `PASS_F.md`'s links there (procedure §8, "E0"). Give the next free `CC-` and `PRD-` numbers in the handoff note's `## Done`. Run state `Pass: E`. `Next: critic:corners`.

## Gate E

A reply pasted from the `review3` prototype's **Copy my reply** is read as at W·V (contracts RV-23): its notes on steps are changes (below), its answer line is the paster's answer, and an owner's yes still needs the owner. On **an owner's yes** (the builder's own when they are an owner): `OWNER YES Review 3 …`, then `SOLUTION ACCEPTED by <name>, <ts> — "<words>" — <app> — APK <12>`, or `SOLUTION ACCEPTED (COPY PENDING) …` when the gate turn said "with copy pending"; `FEEDBACK UPDATED Review 3`. The builder's yes alone, when they are not an owner, is recorded and the turn goes to the owner on the Review 1 ticket: `Next: gate-e`. Run state `Pass: handoff`, `Status: accepted` for this app. `Next: guide:canvas` (hand-over mode: the canvas made to match the accepted solution, contracts RV-25; it routes to `builder:handoff`).

## Changes asked at F or E

Each change becomes an `O-` flag for its owning lane (procedure §7, "Changes asked at Gate F"). `Next: guide:design` (fix mode, narrowed). A change that departs from the confirmed workflow: `Next: guide:workflow-fix` (procedure §11).

## A PRD owner's answer, or a new PRD version

- **An answer** to `PRD-<n>`: `PRD ANSWER PRD-<n> by <name>, <ts> — "<words>"`. If it confirms what the build already does meanwhile, close the flag and go back to the stage that waited (a pass-E HOLD on it: `Next: critic:check`; otherwise the step the run state's `Stage` names). If it changes a rule, the trace, the workflow and what follows go STALE where touched (procedure §11): `Next: guide:trace-fix` (answer mode).
- **A new PRD version:** copy it into `source/` beside the old one, log `PRD CHANGED …`, and ask the builder once: "Switch the run to v<new>?" On yes: `Next: guide:trace-fix` (answer mode). On no: record it and go back to the stage that waited.

## A blocked step

- **The reason is resolved** (a tool is back, a file added, an environment fixed): log `RESUMED`, and route to the step that blocked, by the blocked note's agent and skill (for example `builder:build`).
- **The app's branch moved** and changed files the run read: ask the builder, naming the files: "The app's `<branch>` has moved on since the run read it, and it changed <files>. Keep building on the commit the run read, or move the run to the new commit?" Record `RULING REPO-BASE <app> by <name>, <ts> — "<words>" — keep <base 12> | move to <commit 12>`, naming the tip it rules on.
  - Keep: `Next: builder:build` (pass E; in pass F, where nothing is built, the step that waited).
  - Move: log a new `REPO … (base, <app>)` line and update `Base commit` in the run state. Mark STALE in §4 every stage whose input the changed files touch (procedure §7). `Next: guide:design` (fix mode: base move).
- **Environment missing** (no SDK, emulator or jadx) and not fixed: log `PAUSED AT <stage> — <reason>`, keep the open item, `Status: parked`, `Next: parked`.

## A reply to a parked ask

The run state says `Status: parked`, and the reply answers the open item that parked it (who the builder is, which app, a HOLD-cap ruling, anything an in-chat ask waited on):
- Record it, set the open item done and `Status: active`, log `RESUMED at <stage>`.
- **Parked at S0 or S1** (intake waited): carry on in this same run with `skills/s2d-intake/SKILL.md` from the step that waited, then `skills/s2d-prd-trace/SKILL.md`, and route as they do (`Next: critic:prd`).
- **Parked at the HOLD cap** (contracts §8): each item's answer is (a) one more fix round (`RULING HOLD-EXTRA <id>`), (b) a ruling the procedure allows, or (c) leave it open. Any (a): `Next: guide:hold`. Any (b) and no (a): `Next: critic:check`. Only (c): stay parked, `Next: parked`.
- **Parked on a PRD owner**: as "A PRD owner's answer" below.
- Any other stage: apply that stage's skill in this same run and route as it does.

## A delegation

"Take all the decisions", "go with your recommendations": log `DEVIATION — <what> — authorised by <name>: "<words>"` (procedure R10). List the exact items it would cover, each with the recommended option, and ask the builder to say yes to that list. Their yes to the list is their own words on each item: log a `RULING` per item quoting it. The gate question is still asked on its own, and every later gate turn says in one line that the delegation exists and the builder's own words are still owed at the gate.

## Next

Any value in contracts §3. Run state: `Pass`, `Stage`, `Status`, open items settled.

## Self-check

- [ ] A pasted **Copy my reply** quoted whole and read item by item: picks ruled, "Something new" and step notes as change notes, "Not picked yet" still open.
- [ ] The reply came from the holder of this wait (an owner for W·V's yes, the locks and E); name, time and words recorded verbatim, with an `OWNER YES` line for an owner's yes.
- [ ] Ticket comments read while an owner's wait is open; a relayed yes only with the owner's words quoted.
- [ ] `FEEDBACK.md` updated after each sign-off recorded in this run.
- [ ] Every stamp is backed by a recorded line, and only the files named were stamped.
- [ ] No gate passed on a delegation, a document or silence; Gate W·V only with every open critique finding ruled, every board picked or its recommendation taken in words, and no change note open.
- [ ] Gate W·V: `STORYBOARD_REVIEW.md` quotes the reply; both confirmation lines written in the same minute, the lock line naming the prototype's sha; the storyboard stamped and rebuilt.
- [ ] An amendment kept the old §7 as superseded and kept `Pass`.
- [ ] Gate F: the `pass-F/` snapshot made before routing.
- [ ] A base move: new `REPO` line, run state updated, STALE stages marked.
