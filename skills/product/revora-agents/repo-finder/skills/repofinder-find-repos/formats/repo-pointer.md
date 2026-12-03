# Format: repo-pointer.md

The one output file. Keep the headings, their order and the table columns exactly as below. `check_output.py` checks them.

```markdown
# Repo pointer

agent: repo-finder 1.0 · index date: 27 Nov 2026
Input: <linear ticket | document | question> · <ticket id, document name, or "question">
Ask: <one plain line on what the input wants to change or know>

## Main repo

| Repo | Folder | Why | Confidence |
| --- | --- | --- | --- |
| <repo> | <folder or -> | <one line: which words or flow step matched> | <high, medium or low> |

## Other repos to explore

| Repo | Folder | Role | Why | Confidence |
| --- | --- | --- | --- | --- |
| <repo> | <folder or -> | <role> | <one line> | <high, medium or low> |

## Not in index

- <service or area named in the input with no repo here, and the repo that calls it> | none

## Open question

- <one question for the caller when a word has more than one meaning, or the input is too vague> | none

## Index warnings

- <repo>: last checked <date>, may be out of date | <repo>: <status note such as "legacy" or "being replaced by X"> | none

Next: return to caller
```

## Rules

- **Main repo**: exactly one row. If nothing in the index fits, write `none` in Repo, `-` in Folder, `no match in index` in Why, and `low` in Confidence, and fill "Not in index".
- **Folder**: for `csp-os-yaml`, always a folder from the folder table in `repo-index.md` (for example `services/csp-tas-service`). For `genie-serviceability`, `apps/promise-maker` where it fits. Otherwise `-`.
- **Other repos**: 0 to 8 rows, most useful first. Do not repeat the main repo with the same folder. Other `csp-os-yaml` folders may appear as separate rows.
- **Role**: one of `same flow` (another step in the journey), `upstream` (sends data or calls into the main repo, or holds data a report reads), `downstream` (receives from the main repo), `entry point` (app or gateway the user goes through), `old copy`, `new copy`, `data` (reports), `other meaning` (the input's word could mean this instead), `related` (owns another part of the same thing, or a sister app such as the iPhone app).
- **Confidence**:
  - `high`: an input word matches this repo's search words or a word-index row, and no other repo claims the same thing.
  - `medium`: matched through a flow, a "Works with" link, or two repos could own it.
  - `low`: a guess from the area alone.
- **Why**: one line, plain words, naming the matched word or flow. No answer to the question, no opinion on the idea.
- **Index warnings**: add a line for every named repo last checked before 28 Sep 2026, and for every named repo whose status says legacy, replacing, being replaced, being built to replace it, or early build. Add the `csp-os-yaml` spec note and the `flows.md` date note as `SKILL.md` steps 5 and 8 say.
- Empty sections hold the single line `- none`.
- The last line is always `Next: return to caller`.
