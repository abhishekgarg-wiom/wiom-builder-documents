# Format: code facts

Written by the Guide's `prd-read-code` skill, from its sub-agents. Saved as `code-facts-vN.md`. The only Guide document that cites code. Every claim is a CF row with `repo@SHA:path:line`. Engineering and the coding agent receive it with the PRD or change request.

| Section | What goes in it |
| --- | --- |
| Repos | Each repo read: name, commit SHA, why (from the Repo Finder index or found while reading). |
| Searches | Every search run: query, repo, hits, how each hit was classified. Needed for the small-change bar. |
| Facts | CF1 and on: what the code does today, with its location. Rows that trace today's path start `Today's path:`. |
| Callers and consumers | Every service, job, event, metric, report and app version that reads or depends on what the idea touches. |
| Suspected bugs | Only bugs that matter to the change: Kind `causes the problem` (feeds rung O0) or `on the change's path` (the new behaviour reads, writes or depends on that code). Other bugs are not written down. `None found` with the searches that were run, if none. |
| Not checked | What could not be read, and why. |

```format
headings:
- ## Repos
- ## Searches
- ## Facts
- ## Callers and consumers
- ## Suspected bugs
- ## Not checked
tables:
## Repos => | Repo | SHA | Why |
## Searches => | Query | Repo | Hits | Classified as |
## Facts => | ID | Fact | Location |
## Callers and consumers => | Caller | Kind | What it reads or does | Location |
## Suspected bugs => | Bug | Kind | Evidence | Location | Why it matters |
steps:
- repo-pick
- search
- read
- callers
- bugs
- check
```
