# History of the workflow-context skill

Why the rules are as they are. **Not needed to run the skill**, and no prompt points agents here. When a rule
changes, add the reason here, not in the rule. Run records with full evidence are in
`context/_maintainer/runs/`.

**Contents:** [Lessons](#lessons) · [Reasons behind SKILL.md rules](#reasons-behind-skillmd-rules) ·
[Anecdotes in the prompts and rule files](#anecdotes-in-the-prompts-and-rule-files) · [Changes](#changes)

## Lessons

Moved from `SKILL.md` on 2026-10-14, unchanged.

From the skill-evolution rerun, 2026-10-09 to 10.
- After the changes, the three folders that had never passed each passed their first round (also under the old
  rubric), and the checkers' first leads fell from 1/6/18 and 1/8/15 to 0/1/10, 1/1/12 and 0/3/9. No round lead was
  about an interface missing from the inventory; the one major was a misread presenter on a row the author had.
  What remains is understanding: where a screen's value really comes from.
- Readers wrote rows in three layouts until one was fixed; a seed list missed a whole wizard (use
  `--expand-modules` where an app has one), and "Not read" lists needed follow-up readers.

From the three-folder run, 2026-10-08 to 09 (one passed, two stopped without a pass).
- **State lists held; wiring and interfaces did not.** Every state list survived every round. Of 57 critical and
  major leads (diagnosed from the agents' transcripts, `context/_maintainer/runs/2026-10-09-skill-evolution/`),
  65% were in code an agent had already read and then misread (18), left out (13) or lost in a helper's reply (6);
  13 were in code nobody opened, mostly app screens, label files, Wiom Hub tabs and the server code that decides
  what a screen shows. Hence the wiring rule, the state-space rule and the closed interface inventory.
- **Pasted helper replies lose facts.** Authors pasted 150k–185k characters of replies and wrote 13–17 files in
  about 20 minutes; right facts were dropped and wrong ones copied. Helpers now write pointer rows to files.
- **The skill's own exclusions hid a critical:** "no copy" and "failure handling stays out" parked the failure
  screen whose message ("escalated to the Wiom ops team") was a round's critical. Messages that say what the system
  did, and what an actor is told on failure, are now in.
- **Tests can put errors in.** A grader's one-sided claim, written in by a fix pass, became a later round's
  critical. Fixes re-derive both sides; the orchestrator re-reads every changed critical or major claim.
- A first draft followed a legacy path because experiments and remote config weren't read. Scout which path new
  cases take before the author starts.
- Authors that delegated reading to helper agents wrote facts they had not seen. The author opens the code itself.
- A single passing round is a sample: netbox-recovery alternated fail, pass, fail, pass under one rule. A folder is
  PASSED after two passing rounds, with regression problems.
- Shared defects across folders (a correction balance forgiven; a first plan's confirmation dropped before the
  access record exists) were found twice, once in each folder. The cross-folder check aligns them; a folder cites
  another folder's Critical id where it bites.

From netbox-recovery, 2026-10-01 to 07.
- One author plus independent checking beats many small agents: a 353-agent run cost ten times more and drifted.
  A separate evidence base caused 47% of defects; the author reads code directly.
- Every failing test lead has been a missing interface or a missing fact in what an actor sees: a missed screen, a
  second approval tool, a sheet's amount. The author lists every interface before writing the actions file.
  (That list lived in the author's reply and was not kept up on 2026-10-08; it is now the closed interface
  inventory, a file the lint and the checker read.)
- State lists written from memory drift from code: the folder's first state lists missed values the code has
  (PROOF_SUBMITTED, PENDING_CSP_RECEIPT, WIOM_INVENTORY) and drew reasons and a computed status as states. States
  are now copied from the field's definition and lint-checked.
- Word budgets forced good facts out; the inclusion test and one home per fact work better. Intent labels,
  exceptions, cost and observables added bulk without helping a design.
- Solvers read too much when nothing routes them; the router and the question-to-source map cut the load.
- A problem that states its own cause tests nothing; problem authors describe only what people see.
- If every detail counts, testing never converges. Test design-level facts and leave detail to the code.

## Reasons behind SKILL.md rules

Cut from `SKILL.md` on 2026-10-14; each rule stays there without its story.

| Rule | What happened |
|---|---|
| Don't use the Workflow tool | It relays the user's message to every subagent as outranking its task, which twice led agents to edit the skill and log decisions the owner never made. |
| Agent budget: about 12 running, readers launched by you, authors at most two helpers | On 2026-10-08 three authors fanning out hit the 20-agent cap: five of one author's eight helpers never ran, the author covered their slices with a few greps and never said so, and all four of that folder's critical leads sat there. |
| Cost | Observed before the interface inventory: 5.8M with three rounds; 6.8M and 8.7M for two folders that stopped without a pass. |
| A folder may cover a journey of several slugs | `booking-to-install` covered ten inventory slugs before it was split. |
| Compare local clones with GitHub | 10 of 19 local clones lagged on 2026-10-08. |
| Scout output is leads, not conclusions | On 2026-10-08 authors repeated scouts' wrong conclusions ("hand-off exhaustion moves the task to the platform") and framings (a legacy main path, "install proof"). |
| Find the main path before the author starts | On 2026-10-08 only four booking groups were assigned to new bookings; the author's first draft followed a legacy one. Since 2026-10-14 the `code default`'s path is the main path, because what an environment sets is out of scope (rule (4)). |
| The closed interface inventory | 28 of 29 failing round leads on 2026-10-08 came from screens and presenters nobody had listed. |
| Write leads as leads, never "settle: X is true" | On 2026-10-08 a checker's one-sided claim relayed as "settle the UNKNOWN" became a round 4 critical after three verifiers passed it. |
| Spot-check yourself; agents' reports are not evidence | The orchestrator's confirmations held in every round on 2026-10-08; agents' self-reports didn't: fix replies said "I read the cited code" when their transcripts show they hadn't. |
| Cross-folder check before round 1 | On 2026-10-08 it ran after the last round, too late: its seam leads had already failed rounds. |
| Snapshots outside the session scratchpad | The scratchpad dies with the session; the terminology pass a week later needed the 2026-10-08 snapshot and used `~/Claude/.workflow-context-runs/2026-10-08/src/`, which became the rule. |
| Pin the skill's commit | The installed skill is a symlink to the repo. Rule (4) changed in the middle of the 2026-10-13 terminology pass and forced a third part; provenance did not say which rules built a folder. |
| Owner questions in the actor's words | In the terminology pass, R3, A6 and S2 came back as "explain first" because they were written in code language, costing a ruling cycle. |
| The sweep mode | The 2026-10-13/14 terminology pass fitted no mode: three parts, 13 author runs, 41 owner questions, and an invented `common.md`, `rulings-*.md` and `conflicts.md`. |
| Folders built before the current skill are revised, not refreshed | netbox-recovery was built from a v1 evidence base, restructured five times and never passed under the current rubric; its `_maintainer/` held about 200 production-configuration lines in old evidence files. |
| The duration unit check | A bare number bound to a `Duration` is read as milliseconds. Found twice by hand (`GRACE_WINDOW`, TAS `OVERDUE_GRACE_HOURS`); the second reached an owner question but never the service folder. |
| Fact verifier role | During the terminology pass a separate read-only agent confirmed the legacy-system rows before they went into System Terminology §9. |

## Anecdotes in the prompts and rule files

The text as it stood on 2026-10-14, kept here because the rule edits of that day may cut it.

| File | Anecdote |
|---|---|
| `prompts/author.md` | "Most wrong facts on 2026-10-08 were one-sided: a guard on a route nothing calls, a field nobody reads, an amount computed and never used." |
| `prompts/author.md` | "A refused helper covered by a few greps cost one folder all four of its critical leads." |
| `prompts/author.md` | "An author's unresolved doubts predicted half of a checker's major leads." |
| `prompts/author.md`, `TEMPLATE.md` | "A failure screen's message parked in builder notes was a test's critical lead." |
| `prompts/author-fix.md` | "Late resumed passes on 2026-10-08 shrank to 2–4 minutes of patching the quoted sentence." |
| `prompts/author-fix.md` | "A relayed claim nobody re-derived became a later round's critical." |
| `prompts/checker.md` | Handing helpers lists of the folder's claims to mark true or false "on 2026-10-08 … missed every app lead the rounds then found." |
| `prompts/grader.md` | "A one-sided grader claim once became a later round's critical after a fix pass copied it." |
| `RUBRIC.md` | "A single round is a sample: netbox-recovery alternated fail, pass, fail, pass under one rule." |
| `scripts/interfaces.py` | `--expand-modules`: "a 2026-10-09 run missed 23 install-wizard screens without this." |

## Changes

- **2026-10-01:** first design approved (`_archive/SPEC-v3.md`, then v4).
- **2026-10-09/10:** skill evolution: interface inventory, six roles, revise mode, two-round pass
  (`context/_maintainer/runs/2026-10-09-skill-evolution/`).
- **2026-10-13:** abbreviation rule revised: allowed where a terminology file defines them.
- **2026-10-14:** production configuration ruled out of scope (`TEMPLATE.md` rule (4)).
- **2026-10-14:** skill review (`context/_maintainer/runs/2026-10-14-skill-review/`): `SKILL.md` cut from about 4,500
  to about 2,100 words; modes moved to `MODES.md`, placeholders to `prompts/PLACEHOLDERS.md`, history here; `SPEC.md`
  archived as `_archive/SPEC-v5.md` (stale in six places); sweep mode, cross-folder name check, duration unit check,
  rulings ledger, fact verifier, owner question format, skill commit pinning.
