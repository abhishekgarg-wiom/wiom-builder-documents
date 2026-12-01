# Format: code facts

Written by the Guide's `read-code` skill, from its sub-agents. Saved as `code-facts-vN.md`. The only Guide document that cites code. Every claim is a CF row with `repo@SHA:path:line`. Engineering and the coding agent receive it with the PRD or change request.

| Section | What goes in it |
| --- | --- |
| Repos | Each repo read: name, commit SHA, why (from the Repo Finder index or found while reading). |
| Searches | Every search run: query, repo, hits, how each hit was classified. Needed for the small-change bar. |
| Facts | CF1 and on: what the code does today, with its location. |
| Callers and consumers | Every service, job, event, metric, report and app version that reads or depends on what the idea touches. |
| Suspected bugs | Anything in code or data that may be causing the problem (rung O0). `None found` with the searches that were run, if none. |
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
## Suspected bugs => | Bug | Evidence | Location | Could cause the problem because |
steps:
- repo-pick
- search
- read
- callers
- bugs
- check
```
