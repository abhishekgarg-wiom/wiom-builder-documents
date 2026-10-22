# Prompt placeholders

How the orchestrator fills each prompt's `{{…}}`. Every path is absolute. `<repo>` is `wiom-builder-documents`;
`<run>` is the run folder and `<snapshots>` the snapshot folder (`SKILL.md`, step 0). A prompt's own header may
define a placeholder not listed here (`sweep.md`, `cross-folder-checker.md`); a name listed here means the same in
every prompt.

| Placeholder | Fill with |
|---|---|
| `{{SKILL}}` | `<repo>/skills/product/workflow-context` |
| `{{CTX}}` | `<repo>/context` |
| `{{FOLDER}}` | `<repo>/context/04-workflow-context/<slug>` |
| `{{SLUG}}`, `{{SLUG_UPPER}}` | the slug, and the slug in capitals (`RESTORE-FLOW`) |
| `{{ONE_LINE_DESCRIPTION}}` | the canonical-terms description from `SKILL.md` step 2.2 |
| `{{SRC}}`, `{{SHAS}}` | `<snapshots>/src`, and the `name sha ref` lines `snapshot.sh` printed |
| `{{BASE}}` | the context repo's commit when you launch the agent (`git -C <repo> rev-parse HEAD`), for the lint's `--since` |
| `{{MODE_LINE}}`, `{{OLD_FILES}}`, `{{CHANGED}}`, `{{EXTRA_SCOPE}}` | from the comment in `author.md` for the mode; `{{EXTRA_SCOPE}}` is empty except in restructure and a split |
| `{{OLD_LEADS}}` | revise: the earlier run's leads and grade files, and the folder's entries in `<repo>/context/_maintainer/OPEN-ITEMS.md`; for a folder built before the current skill, also the changed-file list since its provenance refs (`MODES.md#revise`) |
| `{{OLD_FOLDER}}`, `{{NEW_FOLDERS}}`, `{{SPLIT_POINT}}`, `{{ID_RULE}}` | a split: the old folder's path; the new folders' paths; the moment the case crosses from one to the other, in the owner's words; which issue prefix this folder uses (the old one, or a new one with "formerly ISS-…" for moved issues) |
| `{{WORKFLOW_HINTS}}` | the profile's path and slug, seed terms, the repos and why, your sketch of the workflow steps, the main-path finding (step 2.6), the issue id prefix, and every line `duration-bindings.py` printed (step 3) |
| `{{EXTRA_QUESTIONS}}` | extra numbered checks for the checker (a recent change to verify, a claim carried without proof); empty if none |
| `{{OUT_FILE}}`, `{{LEADS_FILE}}`, `{{PROBLEMS_FILE}}`, `{{ANSWERS_FILE}}`, `{{PRIOR_PROBLEMS_FILE}}` | files under `<run>` as in `SKILL.md` steps 5–7 (`leads/`, `rounds/`, `prior-problems.txt`) |
| `{{MIX}}`, `{{COUNT}}` | the new problems' voices and situations by `RUBRIC.md`'s "Problem mix" rule, and how many new problems to write (three less the regression problems) |
| `{{INTERFACE}}`, `{{CANDIDATES_FILE}}`, `{{SECTION}}` | for an interface reader: the interface's file name (`csp-app`), the `interfaces.py` output file, and the section heading to read |
| `{{SIBLINGS}}` | for the solver and the grader: the scratch path of the sibling folders extracted at the round's commit, and the sha; "no sibling folders" when there are none |
| `{{INVENTORY_PROFILES}}` | the profiles JSON path from `SKILL.md` step 1 |
| `{{N}}`, `{{SOURCE}}`, `{{SUMMARY}}` | the fix pass number, whose leads they are, and one line per critical and major lead |
