# Consistency fixes after the four parts (2026-10-14)

Skill = `skills/product/workflow-context/`. Line numbers are after the fix.

- SKILL.md:91 · main-path rule restated in full → pointer to `TEMPLATE.md`, "Main path" · TEMPLATE says it is the rule's one home.
- SKILL.md:155 · "run the lint's TERM check over" context-index rows → check by hand against "Which file wins" · lint-folder.sh only reads a folder, so the instruction couldn't be followed.
- SKILL.md:160 · `OPEN-ITEMS.md` → `context/_maintainer/OPEN-ITEMS.md` · no path given; PLACEHOLDERS gives the real one.
- SKILL.md:206 · Restructure "When" → the lint's `LAYOUT: … old layout left behind` lines · LAYOUT now also fires for extra `_maintainer/` entries, which a revise cleans, not a restructure.
- MODES.md:41 · dropped "`leads/` where the folder already uses it" from allowed `_maintainer/` entries · lint and TEMPLATE don't allow it, and no folder has one (checked), so contract 15's condition never applies.
- MODES.md:47 · "the folder's `OPEN-ITEMS.md` entries" → entries in `context/_maintainer/OPEN-ITEMS.md` · read as a per-folder file that doesn't exist.
- MODES.md:69 · Restructure trigger narrowed as in SKILL.md:206, `_maintainer/` LAYOUT lines sent to Revise item 2 · same reason.
- TEMPLATE.md:49 · "All other defects (register)" → adds "a main file may cite one by id with its severity" · contract 2; the table read as "never in main files".
- TEMPLATE.md:128 · core §7 now says it holds design hazards, Critical ids only · WRITING-RULES "Severity", the lint's HAZARD check and the guide all treat core §7 as a hazards section; TEMPLATE didn't, so an author citing a High id there would fail the lint.
- TEMPLATE.md:234 · withdrawn heading given as one full example (status last, after the step, with its reason) · "ends `· withdrawn (…)`" left open whether the status slot stays; this form fits the contract wording and the lint.
- RUBRIC.md:82 · earlier problems kept "in scratch" → `<run>/prior-problems.txt` (SKILL step 7) · two locations for one file.
- prompts/checker.md:61 · item 10 adds an abbreviation used against its usage rule (SD without its payer) · WRITING-RULES says "the checker checks this"; the checker prompt didn't ask.
- prompts/author.md:82 · main-path bullet restated the rule → applies TEMPLATE's rule by pointer · one home.
- USING-WORKFLOW-CONTEXT.md:82 · Q5 source now includes core §7 hazards and issues cited with severity, and core §9 unknowns · it said other defects are only for implementation, against the guide's own step 4 and contract 2.
- scripts/lint-folder.sh:30, scripts/lint-terms.py:21 · headers list the `LINT:` line (bad `--since` ref, exit 2) and the last line · emitted but undocumented in the tag lists.

Checked and consistent (no change): every `{{PLACEHOLDER}}` is defined in PLACEHOLDERS.md or the prompt's header; every
`SKILL.md` step number and `MODES.md#…`/`SKILL.md#…` anchor resolves; lint flags `--partial --review --since
--require-inventory` and lint-terms `--review --since` exist as cited; lint-folder's error/review/warning tag lists
match what it emits (DUPLICATE and PRODCONFIG errors; PRODNOTE, SIZE, PASSIVE, LONGWORD, ABSOLUTE, FIXED review;
INVENTORY either; VERSION warning; COUNT summary); status words, citing with severity, code names in the Identifier
column, `code default`, live, shared words, sweep, snapshot location and owner-question format agree everywhere; no
live file still says "needs prod data", "Technician app" (except sweep.md's rename example), "no abbreviations" or
NEXT-STEPS for open items.

For the owner: `context/_maintainer/RULINGS.md` (outside this review's edit scope) reuses ids R2, R3 and R5 for
different rulings from two runs; a row citing "R3" is ambiguous.
