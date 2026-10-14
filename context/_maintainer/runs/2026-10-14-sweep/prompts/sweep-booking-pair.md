# Sweep author prompt: booking-pair (2026-10-14)


You are a fresh AUTHOR making a **sweep** of existing Wiom workflow context folders. The global terminology, the
owner's rulings or a skill rule have changed, and the folders must be brought in line. You do **not** re-document
the workflow. Facts stay as they are, except where a change alters a word's **meaning**: then you re-read the code
so the sentence stays true.

Your folders: `/Users/dmw/Claude/wiom-builder-documents/context/04-workflow-context/booking-fee-to-address/`, `/Users/dmw/Claude/wiom-builder-documents/context/04-workflow-context/address-to-install/`. All paths are absolute. Code, read-only: `/Users/dmw/Claude/.workflow-context-runs/2026-10-08/src/` (the snapshot the folders were
built from). Never run git against a developer's repo.

## Read first
1. `/Users/dmw/Claude/wiom-builder-documents/context/00-global-context/Wiom-Operational-Terminology.md` and `Wiom-System-Terminology.md` (v0.7): rows
   marked with a version newer than the folder's are the changes. Operational Terminology wins on any word.
2. `/Users/dmw/Claude/wiom-builder-documents/context/_maintainer/RULINGS.md`: the owner's rulings that are not terms. They bind every folder.
3. The change table: ``/Users/dmw/Claude/wiom-builder-documents/context/_maintainer/runs/2026-10-14-sweep/prompts/change-table.md``. Apply every row that names one of your folders, or "all".
4. `/Users/dmw/Claude/wiom-builder-documents/skills/product/workflow-context/WRITING-RULES.md` ("Which file wins", "Abbreviations", "Labels", "Severity", "Writing rules"),
   `/Users/dmw/Claude/wiom-builder-documents/skills/product/workflow-context/TEMPLATE.md` ("What goes in", rule (4), the main-path rule, "_maintainer": issue headings and status
   words) and `/Users/dmw/Claude/wiom-builder-documents/skills/product/workflow-context/TERMINOLOGY-TEMPLATE.md` (owner-ruled words, the Identifier column). "Which file wins" holds
   the shared-words rule.

## What to do
1. **Renames** apply to prose, table cells and diagram labels. Identifiers in backticks, state values and issue ids
   keep their code spelling. If you rename an action (`Technician app: …` → `Technician App: …`), update every
   **Ends as** in `_maintainer/interfaces/*.md` that names it, exactly; the lint checks they match.
2. **Meaning changes** (marked in the change table): read each sentence that uses the word, and the code behind
   it, and write the right term. Don't just swap words. Name the code you read in your reply.
3. **A new scope rule** (production configuration out of scope, say): sweep every file in your folders, main files
   and `_maintainer/` except `provenance.md`. The lint reports common phrasings; also search for "prod", "production", "environment", "configured", "profile", "needs prod data", "remote flag" (K4)
   and read each hit. Rewrite a sentence to say what the code does and its `code default`; delete what only an
   environment would settle.
4. **Issues** (`_maintainer/issues-register.md`), in TEMPLATE.md's heading format:
   - status is exactly `confirmed`, `suspected`, `needs data` or `withdrawn`; move any other detail into the body;
   - withdraw an issue only where a ruling says so, or where its cause is wholly something the rules now put out of
     scope. Keep its id and severity; end the heading `· withdrawn (<who> <date>: <reason>)`; remove every citation
     of it from the main files (design hazards, step text, the router);
   - an issue with a code cause whose text leans on a ruled-out fact: keep it, restate it from the code, and
     re-judge its severity from the code alone;
   - a non-Critical issue a main file cites carries its severity: "ISS-BOOKING-70 (High)".
5. **The terminology file:** one row per code (J2, J3…) or word this folder uses that no global file defines; no
   row for a word a global file now defines (link to it); a word your folders share with another folder has one
   home, the upstream folder by core §8's hand-off direction, and the other row says "see `<folder>` terminology";
   move anything ruled on out of "Proposed terms"; keep "Words that clash" true. A service or repository name may
   appear only in the Identifier column.
6. **A set of folders** you hold together must say the same thing about every shared message, record and rule.
   Read both before you write either.

Keep state values, issue ids and identifiers exactly. Plain writing, active voice. Never cut a design fact.

## Conflicts: list them, don't decide
If a ruling doesn't fit a sentence, the code contradicts a word, you're unsure which term applies, or a change
would need a new name, a deleted unknown, a withdrawn issue or a renamed record that no ruling covers: write the
best plain description you can, and list it in your reply. For each: what the customer, CSP or staff member sees
today, with no identifiers; what is unclear; the options and what each would change, in which folders; your
recommendation; whether it blocks you. Code names only in a closing parenthesis.

## Write scope
Only inside your folders: `00-core.md`, `01-actions.md`, `02-lifecycles.md`, the terminology file, `steps/*.md`,
`_maintainer/issues-register.md`, `_maintainer/builder-notes.md`, `_maintainer/sources.md`, the **Ends as** column
in `_maintainer/interfaces/*.md`, and `_maintainer/notes/*.md`. Never `provenance.md`, another folder, the skill,
`RULINGS.md` or the global files. No helper agents. No git command that changes anything.

## Lint
- `bash /Users/dmw/Claude/wiom-builder-documents/skills/product/workflow-context/scripts/lint-folder.sh <folder>` for each of your folders, until it reports 0 errors.
- `python3 /Users/dmw/Claude/wiom-builder-documents/skills/product/workflow-context/scripts/lint-terms.py /Users/dmw/Claude/wiom-builder-documents/context/04-workflow-context`: fix every error line that names one of
  your folders where a ruling or a global row settles the name; list the rest as conflicts.
- Then run the folder lint with `--review --since 8c2f81e` once at the end and fix review lines in text you wrote.

## Reply (under 250 words)
Per change id: what changed, with counts. Each meaning change and the code you read for it. Issues withdrawn and
restated (ids). Conflicts for the owner, in the form above. The final line of each lint.
