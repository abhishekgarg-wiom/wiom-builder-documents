# Proposal: workflow-context skill improvements before the next refresh (2026-10-14)

Sources: `skill-doctor.txt`, `LESSONS.md`, `review-coherence.md` (C1–C29), `review-lessons.md` (P1–P15). Findings
C1, C2 and the S1/CODEREF clash were re-checked by the orchestrator in the files. Nothing is applied yet.

## Owner decisions needed

| # | Decision | Options | Recommendation |
|---|---|---|---|
| D1 | How to bring netbox-recovery and service-task-to-resolution up to the current skill (P1) | **Revise** at new refs (fresh author, interface inventory, checker, cross-folder check, two test rounds; ~8–12M tokens each) or **refresh** (diff-only; ~2–3M each, but neither folder has an inventory and netbox never passed) | Revise. Netbox was built before the inventory and never passed; service passed under the old rubric only |
| D2 | Which code snapshot | Bring both to the 2026-10-08 snapshot the other three use, or move all five to a new snapshot | 2026-10-08 now (all five on one code base); a later run moves all five together |
| D3 | Code names in a folder's terminology file (C3, P11a; your S1 ruling) | (a) the Identifier column may hold a service name; (b) service names live only in System Terminology and `sources.md` | (a): it is what you asked for in S1 |
| D4 | Citing High issues in main files (P11b) | Allow any id written with its severity ("ISS-BOOKING-70, High") outside the design-hazards sections; or keep Critical-only | Allow: two of your requests became "a defect in the issues register" with no id |
| D5 | Issue status words (C7, P6) | `confirmed` / `suspected` / `needs data` (only a count or frequency settles its reach; never a production setting) / `withdrawn`; or drop `needs data` | Keep the four: netbox has 18 issues whose reach only data settles (two are Critical) |
| D6 | What "code default" means (C8, P9) | The value used when no environment sets one: the in-repo base config's fallback (`${X:6}` → 6) if any, else the source literal; profile files are production configuration | As stated; where the two differ, the folder gives the fallback and the builder notes the literal |
| D7 | The main path when a remote flag or experiment picks it (P2) | The code default's path is the main path and the others are business branches; you rule if that is wrong | As stated (rule (4) makes "what new cases do today" undecidable from code) |
| D8 | Words two folders share (P4) | One home (the upstream folder by the hand-off direction), the other links to it; or identical rows in both | One home: the booking pair's 15 duplicated rows become links and can't diverge |
| D9 | Netbox's old evidence files (`catalog.md`, `evidence-base.md`, `v2/`, `rca-2026-10-02/`; ~200 production-config lines) | Delete (git history keeps them) or move to `context/_maintainer/archive/` | Delete before any agent reads the folder |

## Changes that need no decision (recommended as a bundle)

**A. Fix what produces wrong output (about 1 hour)**
- C1/P11c: "Technician app" → "Technician App" in `prompts/interface-reader.md` and `scripts/interfaces.py` (every new run reintroduces the retired name).
- C2/P2: the checker's "timers and whether they fire" → "what arms them in code and whether any code calls them"; checker item 9 names rule (4). WRITING-RULES rule 12: "live sender" = a caller or sender exists in the code read.
- C4: banned words come from every "Banned:" and "Deprecated:" note and System §6, not only Operational §8; the lint reads them too.
- C5, C9, C12, C29: stale counts ("four" labels), the retired "no-abbreviation rule" line, the issue-prefix rule stated two ways, "which file wins" both ranking and refusing to rank, "lead" defined as a maintainer-only word.
- C11: the solver may read the one OS file in `02-os-context/` that owns the record (the context index says a design must keep it).
- C16: proposed terms no longer count as defined abbreviations; a section for workflow codes (J2, J3…) in the terminology template.
- P12: owner-ruled global words get no folder row (the template's own example breaks its rule).
- P7: a duration-unit check (script plus checker line): a bare number bound to a `Duration` is milliseconds. Found twice by hand; the second (Overdue Time Buffer) never reached the service folder.

**B. Lint (about 1–2 hours)**
- P10/C14: print errors plus a count per review tag; `--review --since <ref>` shows only lines an author changed (~1,200 review lines today, read by no one).
- C13: header lists PRODCONFIG; DUPLICATE described as the error it is; INVENTORY becomes an error once netbox and service have inventories.
- P2: PRODCONFIG also catches "needs prod data", "in prod", "production profile", and scans maintainer notes as review lines.
- P6: status words checked against D5's list; a withdrawn id cited in a main file is an error.
- P1.6: `_maintainer/` may hold only the allowed files and folders.

**C. Cost and clarity (about 2 hours)**
- C22/P13: description from ~118 to ~55 words (saves ~170 tokens every turn in every session); keeps the trigger phrases.
- C17–C20: `SKILL.md` from ~4,500 to ~1,900 words: the Lessons history and dated anecdotes go to `HISTORY.md` (never loaded), mode detail to `MODES.md`, the placeholder table to `prompts/PLACEHOLDERS.md`.
- C21: `SPEC.md` (stale in six places, still says "no abbreviations") archived.
- C23: the author prompt points to TEMPLATE and WRITING-RULES instead of restating them (~500 words less per launch).
- C27: snapshots live at `~/Claude/.workflow-context-runs/<date>/src/`, not the session scratchpad (the convention every run already used).
- P13: record the skill's commit in `RUN.md` and provenance (the installed skill is a symlink to whatever branch is checked out).

**D. New modes, prompts and records (about 3 hours)**
- C24/P3: a **sweep** mode (terminology refresh, rulings pass, new rule) with `prompts/sweep.md`, built from this week's run: change table, one fresh author per folder (one author for a paired set), conflicts file, cross-folder name check, meaning-change sentences re-checked, no test round unless a design fact changed. Folders record the terminology version they were checked against; the lint warns when the global file is newer.
- C25/P4: `prompts/cross-folder-checker.md` and a script: one identifier with different names in two folders is an error (~10 such splits today: the carry-fee wait, `CUSTOMER_TIMELINE_*`, `AWS_SCHEDULER_ENABLED`, `DEVICE_RESCUED`…); a "legacy … service" phrase System §9 doesn't name is an error.
- P5: `context/_maintainer/RULINGS.md`, one row per owner ruling that isn't a term (production configuration, B5, Q6, Q8, R1–R10), read by every author.
- P8: owner questions in one format: what the customer or CSP sees today, what is unclear, options with what each changes, a recommendation, blocking or not; code names only in a closing parenthesis. The orchestrator merges duplicates first.
- P14/P15: step 8 marks derived copies (the Design Builder rulebook's netbox copy) stale; a read-only fact-verifier role before any global-file row is written.

## After the skill changes
1. A short sweep to align the five folders with A–D: status words (Sonnet, mechanical), the ~10 name splits (owner picks names), the booking pair's shared rows to links, the Overdue Time Buffer unit fact into service.
2. Then the revise of netbox-recovery and service-task-to-resolution per D1–D2, with the open items as leads.

Effort: about 7–8 hours of skill edits (A–D), done by the orchestrator, with one consistency review agent at the end.
