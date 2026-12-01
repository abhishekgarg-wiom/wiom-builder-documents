---
name: read-code
description: Reads the code that an idea touches through sub-agents and writes the code facts file, with every repo, search, fact, caller and suspected bug pinned to a commit. Use when the Guide needs to know what the system does today, who depends on it, or whether a bug may cause the problem.
---

# Read code

Output: `code-facts-vN.md` (format `formats/code-facts.md`), ending `Next: none` (the run state carries the run's Next). Step IDs: `repo-pick`, `search`, `read`, `callers`, `bugs`, `check`. The concept or change request then records the `read-code` step with evidence `code-facts-vN.md`.

N: 1 for the first file; a new version each time facts are added or changed. Keep CF IDs stable: carry every earlier CF row and add new ones after the highest ID. A fact that turned out wrong keeps its ID with the fact corrected and `(corrected in vN)`.

Only this file cites code. Every claim: `repo@SHA:path:line` pointing at **code that runs**: never an API description (swagger, OpenAPI), comment, README or spec (contract 14). Never a claim from memory or from a document alone; a document claim not checked in code is tagged `from a document, not confirmed in code`.

## 1. Pick repos (`repo-pick`)

1. Read the Repo Finder index files: `skills/product/revora-agents/repo-finder/skills/find-repos/repo-index.md`, `word-index.md`, `flows.md`, `gaps.md`. Do not call the Repo Finder agent.
2. Map the owner's words and the official terms to index words (`word-index.md`), then to repos (`repo-index.md`) and flows (`flows.md`). Note any known gap from `gaps.md`.
3. For each repo, get the commit SHA of the default branch at read time. All facts from that repo use that SHA.
4. Add repos you find while reading (a caller in another repo). Say why in the `Why` column: `Repo Finder: <index entry>` or `found while reading: <CF or caller>`.

Evidence: `## Repos`.

## 2. Search (`search`) with sub-agents

Start one sub-agent per repo, or per question when a repo is large. Give each this brief:

> Read only repo `<repo>` at `<SHA>`. Cite only code that runs, never API descriptions, comments, READMEs or specs. Question: `<what the idea touches, in code words you found in the index>`. Run searches for: the feature's names, config keys, event names, API fields, analytics and metric names, report and job names. For every search return: the query, the hit count, and each hit classified (for example "same feature, reads it", "writes it", "test only", "name clash, unrelated", "dead code"). Return facts as rows `fact | repo@SHA:path:line`. Return every caller and consumer. Return anything that looks like a bug on this path. Read no other repo and no documents repo. Say what you could not read and why.

Then:
1. Merge the returns into `## Searches`: one row per search, every hit classified. Unclassified hits are not allowed; classify them yourself or re-ask.
2. Search other repos that could consume the same thing (shared config, events, analytics), not just the ones you started with. The small-change bar depends on this.

Evidence: `## Searches`.

## 3. Read (`read`)

1. Turn what the code does today into CF rows: one behaviour per row, in plain words, with `repo@SHA:path:line`.
2. **Read both sides of every flow**: customer and CSP, caller and called. A fact about one side is not a fact about the other.
3. Read enough to answer what the Guide's next steps need: what exists already (worth-it), what a cheap fix could touch (ladder), what is shared (risk), today's behaviour (change request, PRD).
4. When the owner made a claim about the system, write a CF row that confirms or contradicts it.

Evidence: CF IDs.

## 4. Callers and consumers (`callers`)

List everything that reads or depends on what the idea touches. Check each kind and say `none found: <searches>` if empty:
- services and jobs that read the same config value or record
- events and their subscribers
- analytics events, metrics, dashboards and reports
- partner app, customer app and web screens
- old app versions still in use: the minimum supported version and force-update rule, and how older versions behave
- billing, support tools and data exports

Evidence: `## Callers and consumers`.

## 5. Suspected bugs (`bugs`), rung O0

1. Look on the path for code that could cause the owner's problem: wrong conditions, stale caches, swallowed errors, timeouts, retries that give up, wrong defaults, a config that is off.
2. Use data too: error rates, funnel drops, failed jobs, from Metabase or the Wiom Analytics MCP. Put the query (question ID or call, filters, table grain, run date) in the Evidence column. Confirm the grain first: a status-history or event-log table has one row per change, so filter to the current row. Data older than 30 days is tagged `stale`.
3. One row per suspected bug: what, evidence, location, and why it could cause the problem.
4. If none: write `None found` under the table with the searches and queries run.

Evidence: `## Suspected bugs`.

## 6. Not checked

Everything you could not read: a repo with no access, a build not available for an old version, a tool down (`not checked: <tool> unavailable`). Each one that matters to the idea also becomes an open item in the run state.

## 7. Write and check (`check`)

1. Header (contract 6): `doc: code-facts`, `agent: guide 2.1`, `inputs:` the files and messages used.
2. Title `# Code facts: <idea title>`, then the sections in format order.
3. `## Steps run` with the six rows; `## Files read` with the index files and any context file read.
4. Last line `Next: none`.
5. Run `check_output.py code-facts code-facts-vN.md --agent guide`. Fix until exit 0. Update `Latest:` in the run state.
