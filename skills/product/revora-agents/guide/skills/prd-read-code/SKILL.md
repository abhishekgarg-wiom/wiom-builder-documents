---
name: prd-read-code
description: Reads the code an idea touches through sub-agents and writes the code facts file, with every repo, search, fact, caller and suspected bug pinned to a commit. Use when the Guide needs to know what the system does today, who depends on it, whether a bug may cause the problem, or whether a reviewer's or owner's claim about the code holds.
---

# Read code

Output: `code-facts-vN.md` (format `formats/code-facts.md`), last line `Next: none`. Step IDs: `repo-pick`, `search`, `read`, `callers`, `bugs`, `check`. The options, concept, change request or PRD then records the `read-code` step with evidence `code-facts-vN.md`.

N: 1 for the first file; a new version each time facts are added or changed. Keep CF IDs stable: carry every earlier row and add new ones after the highest ID. A fact that turned out wrong keeps its ID, corrected, with `(corrected in vN)`.

Only this file cites code. Every claim follows `standards/evidence.md` (Code line): `repo@SHA:path:line` at code that runs, never an API description, comment, README or spec. In round 2 a swagger file was cited as a code fact and was wrong.

## Pick repos (`repo-pick`)

1. Read the four repo index files in this skill folder (`repo-index.md`, `word-index.md`, `flows.md`, `gaps.md`). They are a copy dated 27 Nov 2026; if one looks out of date against the code, trust the code and say so in code facts. Do not call the Repo Finder agent.
2. Map the owner's words and the official terms to index words, then to repos and flows. Note any known gap from `gaps.md`.
3. Take the commit SHA of each repo's default branch at read time. Every fact from that repo uses it.
4. Add repos you find while reading. Say why in `Why`: `Repo Finder: <entry>` or `found while reading: <CF or caller>`.

Evidence: `## Repos`.

## Search with sub-agents (`search`)

Start one sub-agent per repo, or per question when a repo is large. Give each this brief:

> Read only repo `<repo>` at `<SHA>`. Cite only code that runs, never API descriptions, comments, READMEs or specs. Question: `<what the idea touches, in code words from the index>`. Trace today's path the change will reuse, end to end: each step it passes through and each value it reads, not only the files the change would edit. Search for: the feature's names, config keys, event names, API fields, analytics and metric names, report and job names. For every search return the query, the hit count and each hit classified ("reads it", "writes it", "test only", "name clash, unrelated", "dead code"). Return facts as `fact | repo@SHA:path:line`. Return every caller and consumer. Return a bug only if it may cause the problem or sits on the path the change runs through; say which. Read no other repo and no documents repo. Say what you could not read and why.

Then:
1. Merge the returns into `## Searches`, every hit classified. Classify any left over yourself or re-ask.
2. Search other repos that could consume the same thing (shared config, events, analytics). The small-change bar depends on this.

Evidence: `## Searches`.

## Read (`read`)

1. One behaviour per CF row, in plain words, with its location.
2. Read both sides of every flow: customer and CSP, caller and called. A fact about one side is not a fact about the other.
3. Read what the next steps need: what exists already, what a cheap fix could touch, what is shared, today's behaviour, and the records that exist today in each state the idea touches (for `prd-specify`, step `existing-records`).
4. A claim to check (the owner's, or a reviewer finding the Guide will act on) gets a CF row that confirms or contradicts it. In round 2 a reviewer said one thing in v2 and the opposite in v3; the Guide followed v2 without checking and was wrong.
5. **Today's path.** Trace, end to end, the existing path the change will reuse or run through: each step, service, job and value it passes, in order, including what happens today on failure. One CF row per step, starting `Today's path:`. Why: in C5 the Guide learned late that today's service-failure path is a Rs 0 recharge, and two rounds went into working around it; in C3 it missed today's note on the same path.
6. On the small path, when the touched repo has no `CODEOWNERS`, read its commit history (read only) for the team of the most frequent recent committers to the touched paths, and record it as a CF row for the change request's `**Code owner:**`.
7. In this codebase single config values are often dead or overridden. Confirm the value is read on the live path before relying on it.

Evidence: CF IDs.

## Callers and consumers (`callers`)

List everything that reads or depends on what the idea changes. Things that only sit nearby keep today's behaviour and are not listed (`standards/prd-standard.md#bugs-and-todays-behaviour`). Check each kind, and write `none found: <searches>` if empty:
- services and jobs that read the same config value or record
- events and their subscribers
- analytics events, metrics, dashboards and reports, including figures users already see
- partner app, customer app and web screens
- old app versions in use that read or show what changes: minimum supported version, force-update rule, how those versions behave
- billing, support tools and data exports

Evidence: `## Callers and consumers`.

## Suspected bugs (`bugs`)

Write down only bugs that matter to the change (`standards/prd-standard.md#bugs-and-todays-behaviour`). Why: in C2 to C5 bugs and quirks with no bearing on the change became findings, then rules, then AC.
1. Kind `causes the problem`: code that could cause the owner's problem: wrong conditions, stale caches, swallowed errors, timeouts, retries that give up, wrong defaults, a config that is off. Use data too: error rates, funnel drops, failed jobs, cited per `standards/evidence.md`. These feed rung O0.
2. Kind `on the change's path`: a bug or quirk in code the new behaviour reads, writes or depends on (from `Today's path` rows). Say in Why it matters what the change would do with it.
3. Any other bug: leave it out. No list, no open item.
4. One row per bug. If none, write `None found` under the table with the searches and queries run.

Evidence: `## Suspected bugs`.

## Not checked

Everything you could not read: a repo with no access, an old build not available, a tool down (`not checked: <tool> unavailable`). Each one that matters to the idea also becomes an open item in the run state.

## Write and check (`check`)

1. Header per `contract#every-output`: `doc: code-facts`, `agent: guide <version from the AGENTS.md header>`.
2. `# Code facts: <idea title>`, then the sections in format order, `## Steps run` with the six rows, `## Files read`, last line `Next: none`.
3. Run `check_output.py code-facts code-facts-vN.md --agent guide`. Fix until exit 0, at most two fixes (`contract#formats-and-check`). Update `Latest:` in the run state.
