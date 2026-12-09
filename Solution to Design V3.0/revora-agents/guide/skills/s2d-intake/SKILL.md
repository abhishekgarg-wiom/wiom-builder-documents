---
name: s2d-intake
description: Starts a Solution to Design run from a PRD or from Conceptual Design V3's CONCEPT.md, setting up the run folder, the notebook, the run state and the app's base commit, and parks a problem that has no decided solution yet. Use when a designer, a PM or a problem owner hands the Design Guide a PRD, a CONCEPT.md or a problem, and the run folder has no notebook yet.
---

# Intake (S0)

Procedure: §7 "S0 — intake" and "The base commit", §10 (two apps), §2 (who holds what), `reference/sign-offs.md` §1 (the owners), `reference/feedback.md` §1. Read them before you start. For a `CONCEPT.md` or a problem: contracts RV-24, `Conceptual Design V3.0/README.md` and `Conceptual Design V3.0/01-concept-agent/formats/concept-handoff.md`.
Notebook: the solution-notebook skill, §7 "Starter template" and §4 gate-log lines.
Run state: `formats/run-state.md`. Handoff note: `formats/handoff-note.md`.

## Input

- The PRD and its companions (engineering note, change log, ops PRD), as files. A link or a Linear issue: fetch the file with your tools, or ask for it. Never retype a PRD.
- From the Product workflow, when it is the source: `prd-vN.md`, `plain-summary-vN.md`, `design-brief-vN.md`, `coding-spec-vN.md`, `run-state.md` (Product's). These are all companions.
- Or `CONCEPT.md`, the hand-off of Conceptual Design V3 ("the PRD with the solution decided"), with the concept run's files it lists in §10 when they came with it. It is the PRD of record (contracts RV-24).
- Who started the run (the Revora user), and a Linear issue ID if there is one.

## Steps

0. **What came in** (contracts RV-24). A PRD, or a `CONCEPT.md` whose header has "Agreed by" with the decider's words: go on. A problem with no decided solution (a symptom, a metric that moved, a diagnosis file, an idea with no PRD and no `CONCEPT.md`): design nothing. Ask the starter one question in the question shape (contracts RV-21), with the status header: "1. This run builds a solution that is already decided, and none is yet. How do you want to go on? **A** (suggested): run Conceptual Design V3 first (its guide page `Conceptual Design V3.0/guide/index.html`, or `RUN_PROMPT.md`, in Claude Code; about 1.5 to 2.5 hours with the problem owner), then start this run again with its `CONCEPT.md`. **B**: hand in the PRD or the decided solution now." Compare A and B on goal, customer effort, risk and team effort; "Why A:" the concept is agreed by its problem owner before anything is designed. Write only a handoff note under this skill in `design-runs/<slug>/` (the slug names the problem): the question in `## Questions for a person`, `stages: S0`, and `Next: parked`. Write no notebook and no `run-state.md` yet (the app is not known), so the format check runs on the note alone. A reply with a PRD or a `CONCEPT.md` is a new start (no `MISSION_NOTEBOOK.md`): step 1 in the same folder.
1. **Slug.** Short, names the PRD (`csp-availability-r1`). The run folder is `design-runs/<slug>/`, never inside `<docs>`.
2. **Source.** Copy the PRD and every companion into `source/`, unchanged. Compute each file's SHA-256. One `SOURCE` line each. Product's run state goes in `source/` too, renamed `product-run-state.md`, so it never clashes with yours.
3. **People** (contracts RV-11). The builder is the designer who started the run; when a PM started it, ask the PM once which designer is the builder. A PM is never the builder. The PRD owner is the PRD header's owner; ask the starter once if the PRD names nobody. From `CONCEPT.md`: the problem owner in its "Agreed by" line.
4. **App.** Name the app(s) from the PRD's actors (procedure §7 S0 step 3): CSP owner, Admin, technician → CSP side; customer → customer side. Write the `APP` line with the PRD rows it rests on. From `CONCEPT.md`: its "App" line, checked against the screens its §4 names; a mismatch is asked once. Technician App screens: ask the builder for the repo and branch; never guess. A PRD with no app surface: say so to the starter, ask once whether an app change is part of the answer, and on no end `Next: blocked: PRD names no app surface` (procedure §1).
5. **Base commit.** For each app, read the tip of its branch (CSP `wiom-tech/wiom-csp-app-apr09` `master`, never `main`; customer `wiom-tech/customer-app-kotlin` `main`). That commit is the app's base commit for the whole run: `REPO <owner/repo> @ <commit> (base, <app>)`.
6. **Linear.** If the starter gave an issue ID, write it into the run state. If not, ask the starter once; on no answer, `Linear issue: not set` and carry on (contracts §11). A missing Linear issue never parks the run.
7. **Notebook.** Start `MISSION_NOTEBOOK.md` from the starter template. Fill the header, §1 (the PRD's objective and guardrails, quoted), §2 (success, quoted, or "the PRD names no measure"), §4 (one row per stage, all PENDING, S0 DONE). Log `STARTED`, every `SOURCE`, `APP`, `REPO` line. From `CONCEPT.md` (contracts RV-24): §1 from its §1 (the problem and the goal) and §6 (rules it must keep), §2 from its §1 goal and §7 (the number that moves first, with its counter-metric), each quoted with its section; log `SOURCE CONCEPT.md — agreed by <name>, <date> — "<words>"`; one `DIRECTION` line per §11 alignment, quoting the owner's words, who reported it, when and the link (settled: never ask it again); its drafts and click-through are noted in §1 as rough drafts, a hint for S4, never the storyboard.
8. **Owners** (contracts §1, RV-18). For each app, log `LOCK AUTHORITY <CSP|Customer> owners <names> — builder <is | is not> an owner — per sign-offs.md §1`: customer, Rukmum Vatsalya and Abhishek Garg; CSP (and the Technician App), Vikash Singh, Saad Beg and Saurav Keshari. Any one of them signs Review 1, both sign-offs and Review 3; Ashish Agrawal signs anything. Fill the notebook header's `Sign-off owners:` line the same way.
9. **Feedback file** (contracts RV-22). Start `FEEDBACK.md` in the run folder from `01-solution-to-design-agent/skills/solution-notebook/feedback-template.md`. It stays in the run folder: never attached, never published.
10. **Run state.** Write `run-state.md`: Pass `front`, Stage `S0`, the base commit(s), every version `none`, counters `0/2`, Status `active`. `App:` the app(s), `now:` the first named, `order: n/a` until Gate W·V rules it. Then one `Owners <app>:` line per app, in the `App:` line's order, as step 8 named them (`Owners csp: Vikash Singh, Saad Beg, Saurav Keshari · builder is not an owner`).
11. Go straight on to `skills/s2d-prd-trace/SKILL.md` in the same run. Its handoff note routes; this skill writes no note of its own unless it stops.

## If the builder does not answer

An ask in step 3 (who the builder is) or step 4 (which app, or the Technician App's repo) with no reply by the end of the run: mark the open item `asked, no reply (1)`, write what you have, and end with a handoff note under this skill, `Next: parked`. The second time with no reply, set `Status: parked`.

## Self-check

- [ ] A problem with no decided solution was parked with the RV-24 question; nothing designed.
- [ ] Every source file is in `source/`, unchanged, with its SHA-256 in a `SOURCE` line.
- [ ] From `CONCEPT.md`: PRD owner and app from its header; every §11 alignment a `DIRECTION` line.
- [ ] Builder and PRD owner named; the builder is a designer.
- [ ] Each app named with the PRD rows it rests on, or the question asked.
- [ ] Each app has a base commit line; no repo written to.
- [ ] Each app has a `LOCK AUTHORITY` line and an `Owners <app>:` line naming its owners and whether the builder is one.
- [ ] `FEEDBACK.md` started from the template.
- [ ] The notebook follows the starter template; §1 and §2 are quotes with their source.
- [ ] `run-state.md` passes `python3 skills/s2d-intake/check_output.py run-state <run>/run-state.md`.
