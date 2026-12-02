# Repo Finder (Revora agent)

Names the main code repo, and other repos worth exploring, for a Linear ticket, a document or a question. It only points; it never answers or judges. Version 1.0, index date 27 Nov 2026. The index does not update itself.

## Set up in Revora

| Part | What to do |
| --- | --- |
| Prompts | Paste `AGENTS.md` |
| Skills | Upload the `skills/repofinder-find-repos/` folder with all its files |
| Tools | Linear, read only |
| Repos | None. This agent works from its index only |
| Context files | None beyond the skill folder |

## Files

- `AGENTS.md`: the prompt.
- `skills/repofinder-find-repos/SKILL.md`: the steps.
- `skills/repofinder-find-repos/repo-index.md`, `word-index.md`, `flows.md`, `gaps.md`: the index.
- `skills/repofinder-find-repos/formats/repo-pointer.md`: the output shape. `check_output.py` checks it.
- `tests/`: 15 test inputs, expected answers and two test runs (`results.md`).

## Updating the index

Edit the four index files, change the index date in `AGENTS.md`, `formats/repo-pointer.md` and each index file, and move the 60-day cut-off (`28 Sep 2026` in `SKILL.md`, `gaps.md` and `formats/repo-pointer.md`, `OLD_BEFORE` in `check_output.py`) to 60 days before the new date. Re-run the tests.
