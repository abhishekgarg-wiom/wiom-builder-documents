---
name: s2d-intake
description: Starts a Solution to Design run from a PRD, setting up the run folder, the notebook, the run state and the app's base commit. Use when a designer or a PM hands the Design Guide a PRD whose solution is already decided and the run folder has no notebook yet.
---

# Intake (S0)

Procedure: §7 "S0 — intake" and "The base commit", §10 (two apps), §2 (who holds what), `reference/sign-offs.md` §1 (the owners), `reference/feedback.md` §1. Read them before you start.
Notebook: the solution-notebook skill, §7 "Starter template" and §4 gate-log lines.
Run state: `formats/run-state.md`. Handoff note: `formats/handoff-note.md`.

## Input

- The PRD and its companions (engineering note, change log, ops PRD), as files. A link or a Linear issue: fetch the file with your tools, or ask for it. Never retype a PRD.
- From the Product workflow, when it is the source: `prd-vN.md`, `plain-summary-vN.md`, `design-brief-vN.md`, `coding-spec-vN.md`, `run-state.md` (Product's). These are all companions.
- Who started the run (the Revora user), and a Linear issue ID if there is one.

## Steps

1. **Slug.** Short, names the PRD (`csp-availability-r1`). The run folder is `design-runs/<slug>/`, never inside `<docs>`.
2. **Source.** Copy the PRD and every companion into `source/`, unchanged. Compute each file's SHA-256. One `SOURCE` line each. Product's run state goes in `source/` too, renamed `product-run-state.md`, so it never clashes with yours.
3. **People** (contracts RV-11). The builder is the designer who started the run; when a PM started it, ask the PM once which designer is the builder. A PM is never the builder. The PRD owner is the PRD header's owner; ask the starter once if the PRD names nobody.
4. **App.** Name the app(s) from the PRD's actors (procedure §7 S0 step 3): CSP owner, Admin, technician → CSP side; customer → customer side. Write the `APP` line with the PRD rows it rests on. Technician App screens: ask the builder for the repo and branch; never guess. A PRD with no app surface: say so to the starter, ask once whether an app change is part of the answer, and on no end `Next: blocked: PRD names no app surface` (procedure §1).
5. **Base commit.** For each app, read the tip of its branch (CSP `wiom-tech/wiom-csp-app-apr09` `master`, never `main`; customer `wiom-tech/customer-app-kotlin` `main`). That commit is the app's base commit for the whole run: `REPO <owner/repo> @ <commit> (base, <app>)`.
6. **Linear.** If the starter gave an issue ID, write it into the run state. If not, ask the starter once; on no answer, `Linear issue: not set` and carry on (contracts §11). A missing Linear issue never parks the run.
7. **Notebook.** Start `MISSION_NOTEBOOK.md` from the starter template. Fill the header, §1 (the PRD's objective and guardrails, quoted), §2 (success, quoted, or "the PRD names no measure"), §4 (one row per stage, all PENDING, S0 DONE). Log `STARTED`, every `SOURCE`, `APP`, `REPO` line.
8. **Owners** (contracts §1, RV-18). For each app, log `LOCK AUTHORITY <CSP|Customer> owners <names> — builder <is | is not> an owner — per sign-offs.md §1`: customer, Rukmum Vatsalya and Abhishek Garg; CSP (and the Technician App), Vikash Singh, Saad Beg and Saurav Keshari. Any one of them signs Review 1, both sign-offs and Review 3; Ashish Agrawal signs anything. Fill the notebook header's `Sign-off owners:` line the same way.
9. **Feedback file** (contracts RV-22). Start `FEEDBACK.md` in the run folder from `01-solution-to-design-agent/skills/solution-notebook/feedback-template.md`. It stays in the run folder: never attached, never published.
10. **Run state.** Write `run-state.md`: Pass `front`, Stage `S0`, the base commit(s), every version `none`, counters `0/2`, Status `active`. `App:` the app(s), `now:` the first named, `order: n/a` until Gate W·V rules it. Then one `Owners <app>:` line per app, in the `App:` line's order, as step 8 named them (`Owners csp: Vikash Singh, Saad Beg, Saurav Keshari · builder is not an owner`).
11. Go straight on to `skills/s2d-prd-trace/SKILL.md` in the same run. Its handoff note routes; this skill writes no note of its own unless it stops.

## If the builder does not answer

An ask in step 3 (who the builder is) or step 4 (which app, or the Technician App's repo) with no reply by the end of the run: mark the open item `asked, no reply (1)`, write what you have, and end with a handoff note under this skill, `Next: parked`. The second time with no reply, set `Status: parked`.

## Self-check

- [ ] Every source file is in `source/`, unchanged, with its SHA-256 in a `SOURCE` line.
- [ ] Builder and PRD owner named; the builder is a designer.
- [ ] Each app named with the PRD rows it rests on, or the question asked.
- [ ] Each app has a base commit line; no repo written to.
- [ ] Each app has a `LOCK AUTHORITY` line and an `Owners <app>:` line naming its owners and whether the builder is one.
- [ ] `FEEDBACK.md` started from the template.
- [ ] The notebook follows the starter template; §1 and §2 are quotes with their source.
- [ ] `run-state.md` passes `python3 skills/s2d-intake/check_output.py run-state <run>/run-state.md`.
