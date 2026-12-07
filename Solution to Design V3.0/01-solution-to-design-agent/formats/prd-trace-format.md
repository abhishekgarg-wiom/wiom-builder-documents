# PRD_TRACE.md format

Status: v1.0 DRAFT, awaiting Ashish Agrawal's lock. Written by prd-reader-agent at S1; checked by `checks/s2dcheck.py trace`; read by every later stage.

Contents: 1 Purpose · 2 Header · 3 §1 Trace table · 4 Which IDs the PRD has · 5 §2–§4 and §G · 6 Example rows

## 1. Purpose

The trace is the PRD, item by item, in one table every lane can cite. It adds only three things the PRD does not say in one place: who each item is for, which app it lands in, and what that app's user would meet. It never says how: no screen, no slot, no copy.

## 2. Header

```
# PRD Trace — <slug>

Status: v<n> · Source: source/<file> <version> SHA-256 <first 12> · Companions: <files, or none> · Read: <YYYY-MM-DD HH:MM, from `date`> · Reader: prd-reader-agent
IDs: <total> · App-facing: <n> · Open: <n>
```

## 3. §1 Trace table

`## §1 Trace`, then one table with exactly these columns, one row per PRD item, in the PRD's order:

`| ID | Kind | Section | What it says | Actor | App | Shows | Status |`

| Column | Values |
|---|---|
| ID | The PRD's own ID, exactly as it is written there (§4). For a PRD with no IDs: `X-<section number>-<n>`, and raise `TR-NO-IDS` |
| Kind | `STORY` · `MUST` · `MUST-NOT` · `AC` · `GUARDRAIL` · `BOUNDARY` · `CONFIG` · `TRANSITION` · `STATE` · `TERM` · `TRADEOFF` · `OPEN` · `NOT-ASKED` · `OVERRIDE` · `OTHER` |
| Section | The PRD section it sits in (`§3 R4`, `§5`, `§6`) |
| What it says | At most 30 words, the PRD's own words where possible. Never a design, never an interpretation the PRD does not make |
| Actor | Who acts or is affected, in the PRD's terms (`CSP owner`, `Admin`, `ops user`, `engine`) |
| App | `CSP` · `Customer` · `Technician` · `Hub` · `Backend` · `—`; two apps joined with `+` (`CSP+Customer`) |
| Shows | What that app's user would meet: `SEES` (a state or fact) · `DOES` (acts or answers) · `TOLD` (a push, SMS, WhatsApp or in-app message reaches them) · `REFUSED` (their action is refused and they need to know why) · `WAITS` (something changes with time that they notice) · `NONE` (no app surface: backend, engine, ops tool) |
| Status | `SETTLED` · `OPEN` (an open question, or a `[CLARIFY]`) · `AI-GENERATED` (the PRD marks it unconfirmed) |

**App-facing** means: App names `CSP`, `Customer` or `Technician`, and Shows is not `NONE`. Every app-facing row must later be placed in the workflow's trace map (`workflow-format.md` §8). A row the reader cannot classify is still written, with `Shows` its best reading and a `TR-UNSURE` flag naming the row.

## 4. Which IDs the PRD has

The Wiom PRD format (the sample is CSP Availability R1 v1.1) gives IDs in these places. `s2dcheck.py ids <PRD>` lists what it finds, so the reader starts from the same list the checker uses.

| Where in the PRD | ID written in the trace |
|---|---|
| A story row in a rules table (`| R4 | As a … | **(a)** … | **(i)** … |`) | `R4` (Kind `STORY`), each MUST item `R4a`, `R4b` … (Kind `MUST`), each MUST NOT item `R4 MUST NOT (i)` … (Kind `MUST-NOT`) |
| Acceptance criteria rows | `AC-R4-1`, `AC-RACE-2` … as written (Kind `AC`) |
| Guardrails, boundaries, configurability, trade-offs | `G1`, `B1`, `C-01`, `T-1` as written |
| State-diagram transitions (`Available --> Paused : T2 · …`) | `T2` (Kind `TRANSITION`) |
| The open-questions table (numbered rows) | `OQ-<n>` (Kind `OPEN`) |
| The "Not asked" table | `NA-<n>`, in row order (Kind `NOT-ASKED`) |
| Terminology rows | not traced as IDs; listed in §3 |

A PRD in another format: use its own IDs when it has them (pass `--id-regex` to the checker), else `X-` IDs per paragraph or table row, and raise `TR-NO-IDS` so the builder knows the trace is the reader's cut.

A companion adopted as the solution of record (a decided-solution page, adopted on the PRD's or its owner's words, quoted in §4): trace it as the PRD, its rows `SOL-<section>-<n>` (Section: "solution page §n"), items found only in its prototype `SOL-P-<n>`, every such id listed under `TR-ID-EXTRA` so the checker accepts it. Where it and the PRD differ, the row follows the adopted page and §4 lists the difference as `TR-COMPANION-CONFLICT`.

## 5. §2–§4 and §G

- `## §2 Questions for the PRD owner`: `| PRD-<n> | Where (IDs) | Question | Why the design needs it | Blocks | Suggested meanwhile |`. Every `OPEN`, `AI-GENERATED` and `NOT-ASKED` row that an app-facing item depends on gets one, plus any gap the reader sees (two rules in conflict, a state with no exit, a value the app must show that the PRD never gives). `Blocks` names the IDs that cannot be designed without the answer, or `—`. `Suggested meanwhile` is the guess the design shows until the answer comes, in one line, never empty, so the critic checks it against the org's rules in the same pass (S1b).
- `## §3 Terms the app will show`: `| Term | PRD meaning | PRD owner of the term | In the glossary? |` for each PRD term an app user would read. Flag-only context for language and copy; the trace never chooses a Hindi word.
- `## §4 Companions`: one line per companion file (engineering note, change log, ops PRD): what it adds to an app-facing item, and every contradiction with the PRD as `TR-COMPANION-CONFLICT` (the PRD is the source of record; the conflict is a `PRD-` question). Then one line per linked ticket or document (another team's ticket, an older PRD) whose rules an app-facing row touches: `Linked <id>: <the shared rule>`, so X1 can list what must change there.
- `## §F Flags`: `TR-` flags, one per line.
- `## §G Revision log`: `v<n> — <ts> — <what changed>`.

## 6. Example rows

From the sample PRD (CSP Availability R1 v1.1), for shape only:

| ID | Kind | Section | What it says | Actor | App | Shows | Status |
|---|---|---|---|---|---|---|---|
| R4a | MUST | §3 R4 | While Paused, put one question to the owner and every Admin: confirm the pause, or change it. | CSP owner, Admin | CSP | DOES | SETTLED |
| R4 MUST NOT (ii) | MUST-NOT | §3 R4 | Accept a confirm with no end, or an end more than C-05 after the confirm. | CSP owner, Admin | CSP | REFUSED | SETTLED |
| R1a | MUST | §3 R1 | On a request from the ops panel, pause one CSP with a reason from the C-01 ops list. | ops user | Hub | NONE | SETTLED |
| T12 | TRANSITION | §5 | An Unavailable that has an end reaches it: back to Available. | CSP | CSP | WAITS | SETTLED |
| NA-4 | NOT-ASKED | Not asked | How the CSP app reads accepted tasks, and who reassigns them. | Fulfilment OS owner | CSP | SEES | OPEN |
