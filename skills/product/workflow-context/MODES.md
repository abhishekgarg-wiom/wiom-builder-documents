# Modes

Every mode but generate. Step numbers are `SKILL.md`'s procedure; `<run>` and `<snapshots>` are set in its step 0.

**Contents:** [Several folders at once](#several-folders-at-once) · [Revise](#revise) · [Split](#split) ·
[Restructure](#restructure) · [Refresh](#refresh) · [Sweep](#sweep)

## Several folders at once

One branch and one run folder `<run>` for all of them. The run folder holds:
- `RUN.md`, the ledger: a resume protocol at the top; the skill's commit (step 0); the owner's rulings; paths,
  including `<snapshots>`; a state table per folder (scouted, authored, checked, fixed, each round, passed or
  stopped, recorded); a dated event log; and one **Next action** line, updated after every event.
- `scout-<slug>.md`, `prompts/` (every filled prompt, saved as a file so an agent gets a short pointer prompt),
  `leads/`, `rounds/<slug>/`, `prior-problems-<slug>.txt`.
- Running logs: `owner-questions.md` (in the `SKILL.md#owner-questions` format, marked blocking or not),
  `updates-for-other-context.md` (changes owed to global, solution and interdependence context),
  `skill-improvements.md`.

All folders share one snapshot (`<snapshots>/repos.txt`, pinned by sha). Each folder moves through steps 3b–8 on its
own, pipelined rather than in lockstep, within the agent budget. Step 6b runs once every folder's checker leads are
fixed, before any folder's round 1. Commit after every agent step, push after each phase, and open a draft PR early.

**Resume:** read `RUN.md`; check `git log` and `git status`; confirm the snapshot prints `files=N` for every repo,
else rebuild it from `repos.txt`; relaunch any step with no output file as a fresh agent (agent ids don't survive a
new session; `author-fix.md` covers a fresh author); continue from **Next action**.

## Revise

For a current folder that failed testing, or after a skill change that alters how folders are built. Steps 0–3b,
then a **fresh** author with the revise mode line in `author.md`: it rebuilds `01-actions.md` from the interface
inventory and re-checks the whole folder against the wiring and state-space rules. Then the checker, fixes, step 6b
if siblings changed, and test rounds to PASSED.

**A folder built before the current skill is revised at new refs, never refreshed.** That is a folder with any of:
no `_maintainer/interfaces/`; a provenance with no skill commit; or no PASSED under the current `RUBRIC.md`. A
refresh changes only what the diff touches, so it would keep what the older skill got wrong. Before the author:
1. **Snapshot.** Ask the owner whether to bring the folder to the snapshot the other folders use, or to move every
   folder to a new one together. Ask again which CSP app branch to read (step 2.4).
2. **Clean `_maintainer/` before any agent reads it.** Allowed: `issues-register.md`, `builder-notes.md`,
   `sources.md`, `provenance.md`, `interfaces/` and `notes/` (`TEMPLATE.md`, "Layout"). `git rm` anything else
   (git history keeps it); the lint reports leftovers as `LAYOUT:` errors. Cut production-configuration lines from
   the notes you keep (`TEMPLATE.md` rule (4)), and fix stale paths in `provenance.md` yourself.
3. **Seed the inventory** from any earlier inventory of this folder (a past run's `interfaces/`), then run readers
   (step 3b) for every interface it doesn't cover.
4. **Hand the author its open items as leads** in `{{OLD_LEADS}}` (`prompts/PLACEHOLDERS.md`): the folder's
   entries in `context/_maintainer/OPEN-ITEMS.md`, earlier leads and grades, and the changed-file list since the
   provenance refs.
5. Lint with `--require-inventory`, and run two test rounds: PASSED needs two in a row (`RUBRIC.md`).

## Split

A revise into two or more new folders: one fresh author per new folder, in parallel. Each writes only its own new
folder (`{{EXTRA_SCOPE}}`) and reads the old one. A fact goes to the folder where it happens; a defect to the folder
where its cause lives, cited by id (with its severity) from the other. Issue ids are kept for life: one new folder
keeps the old prefix for the issues it takes; the others take a new prefix and map each moved issue as
"formerly ISS-…".

**Staging inventory:** in step 3b the readers write to the old folder's `_maintainer/interfaces/`. Each new folder's
author copies the rows its folder owns into its own inventory and ends them; you check every staging row landed in
exactly one new folder.

After all authors finish: check the staging inventory; lint each new folder (sibling citations resolve once all
registers exist); rename citations in sibling folders by the mapping; then `git rm` the old folder and update the
context index and the guide's folder table (step 8).

## Restructure

A folder in an older layout (the lint prints `LAYOUT: … old layout left behind`; a `LAYOUT:` line about
`_maintainer/` is cleaned as in [Revise](#revise), item 2). Steps 0–3b, then `author.md` with the restructure
mode line, `{{OLD_FILES}}` listing the old files and `{{EXTRA_SCOPE}}` allowing their removal. Then a checker (it
may read the folder's previous commit to find facts that lost their home), fixes, and test rounds to PASSED, because
the information moves.

## Refresh

Code has moved under a current folder. A folder built before the current skill is revised instead ([Revise](#revise)).
1. Snapshot at the new refs; run `duration-bindings.py` on it (step 3).
2. For each repo, list the changed files since the refs in `provenance.md` (`git diff --name-only <old>..<new>`).
3. Use `sources.md` to find what those files back: claims, states, transitions, actions, diagrams.
4. If nothing the folder relies on changed, record the new refs in provenance and stop.
5. If the diff adds or changes screens, sheets, dialogs, label files, Wiom Hub pages or presenters, re-run
   `interfaces.py` and a reader for each changed interface, so the inventory stays closed.
6. Send `author.md` with the refresh mode line and `{{CHANGED}}` (the changed files, and any new duration lines).
   The author updates `02-lifecycles.md`, `01-actions.md`, the inventory's Ends as, the steps, the register, the
   terminology file and the core wherever the diff touches them.
7. One checker pass on what changed, step 6b, then one test round (`RUBRIC.md`, "After a refresh").

## Sweep

A global terminology version, a set of owner rulings, or a new skill rule changes words or scope in folders that
already exist. Facts stay as they are, except where a ruling changes a word's **meaning**: then the sentence is
re-checked in code. A rulings pass is the same mode run again with a new change table.

A sweep is due when the lint warns that the global terminology files are newer than the `Terminology: v<N>` line in
a folder's provenance.

1. **Run folder** as in [Several folders at once](#several-folders-at-once), plus `conflicts.md`. Code: the snapshot
   the folders were built from (their provenance names it); no new snapshot.
2. **Count:** run `lint-folder.sh` on every folder and `lint-terms.py` on `04-workflow-context/`; record the counts
   per folder in `RUN.md`.
3. **Change table** in `<run>/prompts/`: `Id | Ruling or rename | Meaning change? | Folders`. Mark every meaning
   change, so authors re-read the code behind it.
4. **Authors:** one fresh Opus author per folder from `prompts/sweep.md`. Give one author every folder of a set that
   must say the same thing (a pair whose rows describe one message or record). Run your checks after each, and
   commit per folder.
5. **Conflicts:** authors list, never decide, anything with no ruling (a new name, a deleted unknown, a withdrawn
   issue, a renamed record). Collect them in `conflicts.md`, by folder plus a "shared across folders" section; merge
   duplicates; send them as owner questions (`SKILL.md#owner-questions`). Term rulings go to the global terminology
   files, other rulings to `context/_maintainer/RULINGS.md`; the next part of the sweep applies them.
6. **Cross-folder check:** `lint-terms.py` to 0 errors; the cross-folder checker (step 6b) when a hand-off's words
   changed.
7. **Meaning changes:** check every changed sentence against code yourself.
8. **Test rounds:** none unless a ruling changed a design fact (a design hazard, a state, a transition, a hand-off).
   Then one round per affected folder, as in a refresh. Otherwise PASSED stays PASSED.
9. **Record:** a provenance section per folder with the date, the skill's commit, the change table's path and
   `Terminology: v<N>`.
