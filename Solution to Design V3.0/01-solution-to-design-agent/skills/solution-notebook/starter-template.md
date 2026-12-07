# Solution notebook: the starter template
> **In plain words** · The empty notebook a run starts from.
> - **What you need to do:** nothing. The agent copies it at intake.

Part of `01-solution-to-design-agent/skills/solution-notebook/SKILL.md` (its §7). Read it only at S0, to start `MISSION_NOTEBOOK.md`, or to audit the header.

```markdown
# Mission Notebook — <slug>
> **Where we are** · <phase in plain words, e.g. "Phase 2 · Build the main journeys">
> - **Done:** <what's finished, in plain words>
> - **Next:** <what the agent does next>
> - **Running now:** <what the agent is doing> (or "nothing")
> - **Waiting on:** <who, for what> (or "nobody")

Folder:          Solution to Design V3.0 (<repo> @ <commit>, or the line in its `VERSION` file)
Run dir:         design-runs/<slug>/
Procedure:       <top version in CHANGELOG.md, e.g. v1.6> (the scorecard ties the run's numbers to it)
Builder:         <name> (holds Review 2 and the DD- rulings; signs the others too when an owner of the app)
Sign-off owners: <app>: <owners, from reference/sign-offs.md §1> · builder <is | is not> one (LOCK AUTHORITY line)
Review ticket:   <Linear id, assigned to <owner> | not yet>
PRD owner:       <name, from the PRD header>
PRD of record:   source/<file> <version> SHA-256 <first 12>
App(s):          <CSP | Customer | CSP + Customer> — app folder(s): <csp/ | customer/>
Base commit:     <app> <owner/repo @ commit> (S0; moves only on a RULING REPO-BASE line)
Context:         context/ @ <commit> (content hash <hash>), both apps (S0; override 9)
Standing:        DELEGATION <ts, scope | none> · STANDING LOCK <ts, app, pass | none>
Repos read:      <owner/repo @ commit>, … (the screenshot repos included)
Run branch:      s2d/<slug> in <standalone clone path>, cut from the base commit (local, never pushed)
Prototype:       <url per app, once published>
Of record:       <the confirmed workflow and locked storyboard files every later lane reads, by file name and version; rewritten when an amendment is confirmed>
Feedback:        FEEDBACK.md (this machine only; one pull request at the end, on the builder's OK)
Current stage:   <stage> · <status>

## §1 PRD of record
> "<objective>" — <file> <version> §<n>
> "<guardrails, or a pointer to them>" — …

**Linked tickets:** <each other ticket or document whose rules this solution may touch: id or link, what it covers; or none>

## §2 Success
> "<what the PRD says success is>" — … | the PRD names no measure

## §3 Boundary values
| ID | Value | Quote |
|---|---|---|

## §4 Stage plan and status
| Stage | App | Lane | Inputs | Output | Status |
|---|---|---|---|---|---|
| S0 Intake | — | operator | source/ | this notebook | RUNNING |
| S1 PRD trace | — | prd-reader-agent | source/ | PRD_TRACE.md | PENDING |
| Phase 2 · Build the main journeys | CSP | — | — | — | PENDING |
| … add a stage's own row when it starts (per app for S2, S3, F1–F10, E0–E12); a phase not yet reached stays one row … |

## §5 Gate log (append-only)
- <YYYY-MM-DD HH:MM> · STARTED by solution-to-design-agent — run dir … — builder … — PRD owner …

## §6 Flag ledger
| Flag | Raised by | Stage | Summary | Owner | Blocks | State |
|---|---|---|---|---|---|---|

## §7 Workflow of record
(pending Gate W·V)

## §8 Decisions index
| Decision | By | When | Words at |
|---|---|---|---|

## §9 Work completed
| Stage | Files | Notes |
|---|---|---|

## §10 Learning
(the operator's own notes for the learning helper; its findings are in LEARNINGS.md)
```
