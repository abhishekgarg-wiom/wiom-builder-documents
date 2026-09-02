# Feature Delivery Workflow — spec `.md` → plan → implement → QA → signed-off report

> **What this document is.** The end-to-end lifecycle for delivering a feature in this repo,
> from the moment a PM hands you a markdown spec to the moment a QA report says it works.
> Four commands do the mechanical work; you do the thinking at two checkpoints.
>
> **Audience.** Anyone driving `/dev:plan` → `/dev:implement` → `/dev:run-test` in Claude Code.
>
> **Companion docs.** `CLAUDE.md` (quality gates, permit rules) · `docs/DEV-COMMANDS.md`
> (⚠️ stale — predates `/dev:run-test` and the per-service plan paths; this document supersedes it).

---

## The pipeline at a glance

```mermaid
flowchart TD
    S0["<b>0 · Intake</b><br/>feature .md from PM"] --> S1["<b>1 · /dev:plan</b><br/>draft plan, in memory"]
    S1 --> S2{"<b>2 · Triage</b><br/>Gap Analysis §14<br/>Open Questions §13"}
    S2 -->|"blockers found"| S3["<b>3 · Discuss</b><br/>resolve 🔴, answer<br/>architecture questions"]
    S3 --> S2
    S2 -->|"clean"| S4["<b>4 · say 'yes'</b><br/>3 files written"]
    S4 --> S5["<b>5 · /dev:implement</b><br/>phases 1-7, compile+test gates"]
    S5 --> S6["<b>6 · PR → qa</b><br/>review, merge into qa"]
    S6 --> S7["<b>7 · Deploy to QA</b><br/>Action, BRANCH=qa, ECS qa-cluster-2"]
    S7 --> S8["<b>8 · /dev:run-test</b><br/>unit + E2E + DB + Datadog"]
    S8 --> S9{"<b>9 · Report</b><br/>docs/os/&lt;feature&gt;-qa-report.html"}
    S9 -->|"✗ FAIL"| S5
    S9 -->|"⏸ GATED"| S3
    S9 -->|"✓ PASS"| DONE["<b>Signed off</b>"]
```

**The two checkpoints that need a human:** Stage 2–3 (before any file is written) and Stage 9
(before sign-off). Everything else is mechanical and self-healing.

---

## Stage 0 — Intake: is this spec plannable?

**Input:** a markdown file. Anywhere on disk — `os/`, `docs/os/`, `yaml-prd/`, or `~/Downloads`.

`/dev:plan` accepts any `.md`, but the quality of the plan is capped by the quality of the spec.
Before you run anything, check the spec answers these:

| Must contain | Why the planner needs it | If missing |
|---|---|---|
| A resolvable **service** — in the filename (`Compensation_OS_*`) or named in the body | Decides which `services/<folder>/` the plan targets | The planner scans the body, then asks you |
| **State transitions** with trigger + guard + resulting state | Becomes plan §3, the behavioural contract | Plan §3 is a stub; implementation invents behaviour |
| **Acceptance criteria** — `AC-*`, `B.R.*`, or Given/When/Then | Becomes the test-cases file `/dev:run-test` consumes | No QA suite is generated; Stage 8 has nothing to run |
| **Invariants** with stable IDs (`INV-XXX-NN`, `G1`, `R3`) | Becomes plan §12, the invariant→test map | Coverage is unmeasurable; the ≥90 % OS gate cannot be scored |
| **Event names** and **field names** exactly as they appear on the wire | Cross-service contract checks in plan §7 | Downstream consumer gaps go undetected |
| **Boundary statement** — what this spec does *not* own | Keeps sibling-service work out of scope | Plan over-reaches into services another spec owns |

**Amendments are first-class.** A spec that changes an existing behaviour should say so and name
its base spec. The plan then covers the delta only and marks the base as `✅ EXISTING`.

**Don't fix the spec yet.** Run the plan first — its Gap Analysis will tell you precisely which
holes actually matter against the live codebase, which is far more useful than guessing up front.

---

## Stage 1 — `/dev:plan`: produce a draft, write nothing

```
/dev:plan <path-to-spec.md> [more-specs.md ...] [feature-name]
/dev:plan --dry-run <path-to-spec.md>          # preview only, no plan-mode loop
/dev:plan help
```

**One input file = one service plan.** Pass several specs to plan a multi-service feature in one
pass; they are read independently and never merged. The optional last argument is the feature name
that groups them (kebab-case, derived from the filename if omitted).

### What it does, in order

| Step | Action | Why it matters to you |
|---|---|---|
| 0 | Parse args, resolve every path | A typo'd path fails here, not after 10 minutes of work |
| 1–2 | Read each spec in full; resolve service + Java package | Ask-before-guess if the filename doesn't map |
| 3 | Extract states, transitions, entities, enums, events, invariants, ambiguities | This is the raw material for §3–§5 |
| 3a | `ls` every planned file → `✅ EXISTING` / `⬜ NEW` | Prevents the implementer overwriting working code |
| **3b** | **Gap analysis against the live codebase** | **The blocker list you triage in Stage 2** |
| **3c** | **Reuse scan** — shared-libs, sibling services, migrations, event records | **Stops you rewriting code that already works** |
| 4 | Build the draft in memory and print it | Nothing is on disk yet |

### The six gap checks (Step 3b) — what each one catches

| Check | Looks for | Typical finding |
|---|---|---|
| 3b-1 Resolve-path completeness | Terminal-state writes that skip a spec-mandated field | `setStatus(RESOLVED)` without `within_tat` in the same transaction |
| 3b-2 Invariant → test coverage | Every `INV-*` / `G*` / `R*` with no test naming it | An invariant nothing asserts |
| 3b-3 Acceptance-criteria audit | ACs with no covering test, or needing a cross-service check | ACs that only a QA query can prove |
| 3b-4 Cross-service completeness | Downstream services that don't yet read a new field | A producer ships a field nobody consumes |
| 3b-5 Backfill safety | Batch caps, rate limits, past-due handling | An unbounded `UPDATE` that floods on deploy |
| — | (plus) emitter reality | The spec assumes an emitter was removed; grep shows it live |

### Where the plan mode boundary sits

`/dev:plan` **never writes a file** until you type `yes`. It also never writes Java, SQL, or YAML —
at any stage. Code is exclusively `/dev:implement`'s job. If you ask for a change, the draft is
revised in memory and reprinted. This loop is unlimited; use it.

**Done when:** a full draft plan is printed, with §13 Open Questions and §14 Gap Analysis populated.

---

## Stage 2 — Triage: read §14 and §13 before anything else

Read the plan bottom-up. **§14 Gap Analysis** and **§13 Open Questions** are where the planner tells
you what it found that the spec did not know.

### Severity rubric — what each level obliges you to do

| Severity | Definition | Your obligation | Can you proceed? |
|---|---|---|---|
| 🔴 **Critical** | The spec's stated outcome **cannot be met end-to-end** as things stand: a missing downstream consumer, an unguarded flood risk, a resolve path that skips a mandatory field, an emitter the spec assumes gone that is still live | Resolve, or explicitly de-scope in writing, before implementing | **No** — not without a recorded decision |
| 🟡 **Medium** | An invariant or AC has no test; a code path is half-implemented; the spec contradicts the code's actual derivation | Fold into this plan as a `⬜ NEW` test entry, or accept with a note | Yes, with the gap tracked |
| 🟢 **Low** | Cosmetic, stale metadata, a missing cross-reference | Note it; fix opportunistically | Yes |

### The four shapes a 🔴 usually takes, and the fix for each

| Shape | Example | Resolution |
|---|---|---|
| **Cross-service gap** — work belongs to a service this plan doesn't own | The CCS enforcement emitter is still live, so the DAS-side AC can never pass | Spawn a **sibling plan** for that service: `/dev:plan <its-spec.md> <same-feature-name>`. Both plans then appear in the same `feature-plan.md` and implement in dependency order. |
| **Dead code path** — the behaviour the spec relies on is unreachable | A handler gated on a string literal the producer never emits | File it, fix it in the owning service, and mark the dependent AC unit-test-only until it ships |
| **Missing consumer** — a new field nobody reads | A producer emits it; the downstream grep returns nothing | Add the consumer to this feature (sibling plan) or de-scope the field |
| **Unbounded write** — a backfill with no cap | A table-wide `UPDATE` with no pair list | Demand a bounded input (CSV / explicit id list) before the script is written |

### Turn every 🟡 into a plan row

A 🟡 that stays a paragraph gets forgotten. A 🟡 promoted to a `⬜ NEW` row in §10's file inventory
gets implemented, because `/dev:implement` works off that table. Say so explicitly:

> "Promote GAP-3 to two ⬜ NEW test classes in Phase 7 and add them to §12's invariant map."

**Done when:** every 🔴 has a named resolution, every 🟡 is either a plan row or an accepted note.

---

## Stage 3 — Discuss: architecture questions, then re-print

This is the highest-leverage stage in the pipeline and the only one with no command. You are in the
plan-mode loop; the plan is still in memory; changing it costs nothing.

### Question types worth raising here

| Type | Ask it like this | Why it must be settled pre-code |
|---|---|---|
| **Spec vs. code contradiction** | "AC-ELG-1 says the band lands on `ELIGIBLE_FULL`, but the derivation only yields that at `cycles >= P42`. Which is authoritative?" | The test will pin one reading; the wrong one ships a false green |
| **Field type ambiguity** | "Is `connection_id` a UUID or a String here?" | `CLAUDE.md` mandates confirming this **before** codegen — a wrong type is a migration to undo |
| **Ownership boundary** | "Does this plan own the fix, or does the sibling spec?" | Two plans prescribing the same line collide at implement time |
| **Reuse vs. rewrite** | "§11 flags `applyDerivedBand` as ✅ direct reuse — confirm we import rather than reimplement?" | The largest single source of avoidable code in this repo |
| **Test home** | "New cases into the existing nested test class, or a new file?" | Fixtures and naming stay consistent; reviewers find them |
| **Backfill input** | "Where does the bounded pair list come from?" | An unbounded backfill is a prod incident |
| **Migration numbering** | "Highest existing is `V23` — is `V24` free on both qa and prod lineages?" | qa and prod version lineages diverge; duplicate versions are invisible to git |

### How to drive the loop

- **Ask a question** → it is answered, then the plan is re-offered. Nothing is saved.
- **Request a change** → only the changed plan is reprinted, with a note on what moved.
- **Say "no"** without specifics → you'll be asked what to change. Nothing is guessed.
- **Say "yes"** → and only then, Stage 4.

### Record the decision, not just the outcome

Every resolution should land in the plan text itself — as a §2 key design decision, a §13 answered
question, or a §14 action column. A decision that lives only in chat scrollback is lost at the next
context reset. For service-build work, `CLAUDE.md` also requires an append to
`{output_folder}/docs/os/{service-name}-agent-decisions.md` — that file is the agent's memory across
sessions and is the **first thing to read when resuming**.

**Done when:** you can say "yes" without a mental caveat.

---

## Stage 4 — Confirm: three files are written

On `yes`, and only then:

| File | Purpose | Consumed by |
|---|---|---|
| `services/<service>/docs/plans/<feature>-plan.md` | The canonical service plan — architecture, gates, file inventory | `/dev:implement` (single mode) |
| `docs/plans/<feature>/feature-plan.md` | Feature overview: service list, dependency order, cross-feature deps | `/dev:implement` (feature mode) |
| `docs/plans/<feature>/<feature>-test-cases.md` | One AC block per spec criterion, with E2E checks and unit-test refs | `/dev:run-test` |

One service plan per service; the feature plan is created on first use and **appended** on later
runs, so adding a sibling service later does not clobber it.

The printed confirmation gives you the exact next command. Copy it.

---

## Stage 5 — `/dev:implement`: generate the code

```
/dev:implement docs/plans/<feature>/feature-plan.md                    # all services, dependency order
/dev:implement services/<service>/docs/plans/<feature>-plan.md         # one service
/dev:implement --dry-run <plan>                                        # full work list, writes nothing
```

### Mode selection

| Path you pass | Mode | Behaviour |
|---|---|---|
| `…/feature-plan.md` | **FEATURE** | Implements every service in the plan's dependency order — emitters before consumers. Each service is confirmed individually. |
| `services/<svc>/docs/plans/<feature>-plan.md` | **SINGLE** | One service only |
| Anything else `.md` | — | You are asked which it is |

### What happens, in order

1. **Reconcile against disk.** The plan's `✅`/`⬜` marks may be stale. Every path is re-`ls`'d and the
   work list rebuilt from the **live filesystem**: a `⬜ NEW` that now exists is skipped, never
   overwritten; a `✅ EXISTING` that has vanished is treated as new.
2. **Confirm the work list.** Nothing is written before you say "yes".
3. **Read the source spec.** All generated code is grounded in the spec — no invented state names,
   event names, or fields.
4. **Implement phases 1 → 7**, loading the matching skills per phase:

| Phase | Deliverable | Skills loaded |
|---|---|---|
| 1 — DB migrations | Flyway `V<N>__*.sql`, `ref_<enum>` tables | `database` |
| 2 — Domain model | state machine, guards, enums, event records | `domain`, `guards`, `coding-standards` |
| 3 — Persistence | JPA entities, repositories | `coding-standards` |
| 4 — Config & messaging | parameters, outbox, registry wiring, secrets | `config`, `routing-regisgtry`, `headers`, `aws-secrets` |
| 5 — Application layer | service interfaces + impls | `services`, `events`, `event-publisher` |
| 6 — API layer | controllers, auth, health | `auth`, `headers`, `health-check`, `validation` |
| 7 — Tests | unit + integration | `testing` |

### The gates — and what they refuse to let past

| Gate | Command | Self-heal | On exhaustion |
|---|---|---|---|
| **Compile**, after *every* phase | `mvn compile -f services/<svc>/pom.xml -q` | 5 attempts | Stop; remaining errors reported as unresolved blockers; later phases do **not** run |
| **Tests**, after all phases | `mvn test -f services/<svc>/pom.xml -q` | 3 attempts | Failing tests listed as unresolved blockers |
| **`@CheckPermission`**, per file, immediately | grep audit → update `permit-io-resources-actions.yaml`, `create_permit_resources.py`, and (for `RECEIVE`/`HANDLE_`/`PROCESS_`/`INGEST_` actions) `permit-io-producer-grants.yaml` + `PRODUCER_GRANTS` | — | **Never deferred.** Skipping it means every caller gets 403 in prod |
| **OS coverage** | `os-coverage` skill | — | ≥ 90 % of OS claims must be covered |

### Invariant rules applied to every generated file

- **No placeholders.** Zero `TODO`, stub bodies, or dummy returns — in production *or* test files.
- **No duplicate code.** Before writing a class, the implementer greps for an existing one. A match
  in the same service stops and asks *extend or replace*; a match in a sibling service asks
  *move to shared-libs or duplicate*. It never silently overwrites or forks.
- **Interface-first.** `*Service.java` is read before `*ServiceImpl.java` is written.
- **No YAML defaults on new feature variables.** `${VAR:default}` is forbidden for variables this
  feature introduces in new files — use bare `${VAR}` so the value resolves from the environment or
  Parameter Store. Boilerplate copied from a service template (`spring.datasource.*`, `server.port`)
  is exempt. Existing files are not touched beyond the plan's stated `MODIFY`.
- **Sequential.** One phase completes fully before the next starts; parallel slices collide on
  shared files.

### Read the output contract honestly

```
Files created: N   Files modified: M   Skipped (exist): N
Compile: PASS (N attempts)     Tests: PASS (N tests, N attempts)
Unresolved blockers: …
```

A run that ends with unresolved blockers is **not** done, no matter how many files it wrote. Fix or
explicitly accept each one before moving on — never deploy past a red gate.

**Done when:** compile PASS, tests PASS, permit-sync current, blocker list empty or consciously accepted.

---

## Stage 6 — PR into `qa`, then merge

Work happens on a feature branch. QA deploys are cut from the shared **`qa`** branch, so the code
must land there first.

```bash
git checkout -b fix/<short-slug>              # if not already on a branch
git add -A && git commit                      # message ends with the Co-Authored-By trailer
git push -u origin fix/<short-slug>

gh pr create --base qa --head fix/<short-slug> \
  --title "<type>(<service>): <what changed>" \
  --body  "<problem · fix · gates · plan path>"
```

### PR checklist

- [ ] `mvn test` green locally for every touched service
- [ ] Permit YAMLs + `create_permit_resources.py` updated if any `@CheckPermission` moved
- [ ] Plan file committed alongside the code — reviewers read the plan to review the diff
- [ ] Decision log appended and non-empty
- [ ] No `${VAR:default}` on new feature variables
- [ ] **Flyway version numbers checked against the `qa` lineage, not `main`**

> ### ⚠️ The `qa` / `main` Flyway trap
>
> `qa` and `main` carry **separate migration lineages**: the same DDL can be `V24__x.sql` on `main`
> and `V26__x.sql` on `qa`. Merging a `main`-based branch into `qa` can therefore introduce a
> **duplicate version number that git will not flag as a conflict** — the files have different
> names. Flyway then fails at boot, or worse, silently skips.
>
> Before merging, list the migrations on the target branch and confirm your version is unused:
>
> ```bash
> git fetch origin qa
> git ls-tree --name-only origin/qa -- \
>   services/<service>/src/main/resources/db/migration/ | sort -V | tail -5
> ```
>
> If your number is taken, renumber your file **on the branch targeting `qa`** before merging.

Get the PR reviewed and merged into `qa`. Only after the merge is the branch deployable.

**Done when:** the PR is merged into `qa` and CI is green.

---

## Stage 7 — Deploy to QA

Deployment is a **manual GitHub Action** — nothing auto-deploys on merge.

**Workflow:** `.github/workflows/deploy-to-qa-2.yml` → *Deploy to QA (qa-cluster-2)*

| Input | Value |
|---|---|
| `SERVICE_NAME` | the service folder, e.g. `csp-demand-allocation-service` (must be a choice in the workflow) |
| `BRANCH_NAME` | **`qa`** — the branch you just merged into |
| `ENVIRONMENT` | `qa` |

```bash
gh workflow run deploy-to-qa-2.yml \
  -f SERVICE_NAME=<service-folder> \
  -f BRANCH_NAME=qa \
  -f ENVIRONMENT=qa
gh run watch                       # follow to completion
```

### What the action does

Reads `deployment/config/qa-services.yml` for the service's CPU / memory / Dockerfile path → builds
the image → pushes to ECR (`<service>-ecs`) → updates the ECS task definition and deploys to cluster
`qa-cluster-2` in `ap-south-2`.

### Prerequisites — check these or the deploy boots and then fails

| Prerequisite | Why | How to check |
|---|---|---|
| Service present in `deployment/config/qa-services.yml` | The action exits with `Service not found` | `yq '.services \| keys' deployment/config/qa-services.yml` |
| Every **new** env variable set in the QA task definition / Parameter Store | New feature variables carry **no default** by rule, so an unset one fails startup | Diff the new `${VAR}` names against QA config |
| Flyway migrations valid on the `qa` lineage | `spring.flyway.enabled: true` — migrations run **on boot**. A bad or duplicate version takes the service down | See the trap box in Stage 6 |
| Multi-service features deployed in dependency order | Emitters before consumers, matching `feature-plan.md` | The plan's Implementation Order section |

### Verify it is actually up

```bash
curl -s https://<service-folder>-qa.i2e1agents.in/public/health
# expect exactly: service is up and running
```

If the response is anything else, stop — `/dev:run-test` will mark every E2E check
`⚠️ UNREACHABLE` and the report will be worthless.

**Done when:** health returns `service is up and running` and the deploy summary is green.

---

## Stage 8 — `/dev:run-test`: prove it on the deployed system

```
/dev:run-test docs/plans/<feature>/<feature>-test-cases.md
/dev:run-test --dry-run <file>      # shows every HTTP call, DB query and Datadog search first
```

### First: fill in the test-cases file

The generated file ships with placeholders. **This is the one manual edit in the whole pipeline.**

| Section | What you must supply |
|---|---|
| `## Tester:` | your name / email |
| `## Infrastructure` | QA base URL, auth mode — confirm the defaults |
| `## Test Data` | **real QA entity IDs** in place of every `<placeholder_id>` |
| `<table_name>` placeholders | the real table, if the planner could not resolve one |

**No seeding, ever.** `/dev:run-test` never writes to a database. Every check is a read-only
observation of existing QA state. So the IDs you supply must already be in the state the AC's
*Given* clause requires. To create that state, drive the real application actions — the app, the
API, or a real event — then point the test file at what you made.

### What the command does

1. Parses service, ACs, checks, and unit-test refs from the file.
2. `curl`s `/public/health`; if unreachable, every E2E check becomes `⚠️ UNREACHABLE` but unit tests
   still run.
3. Runs `mvn test -f services/<svc>/pom.xml -q` and matches each referenced TC against the output.
   A referenced TC with no match is flagged `⚠️ TC not found in output` — not silently passed.
4. Executes E2E checks: HTTP calls against QA, DB state via the `pg-*` MCP tools or `psql`, and log
   or span evidence from Datadog.
5. Scores every check and every AC.
6. Builds a chronological E2E timeline from the observed timestamps.
7. Writes a styled HTML report to `docs/os/<feature>-qa-report.html`.

### The scoring vocabulary — read it literally

| Check verdict | Meaning |
|---|---|
| `✅ PASS` | Confirmed by a cited DB value, HTTP status, or log line |
| `❌ FAIL` | **Contradicted** by evidence |
| `⏳ PENDING` | Needs a manual action — user interaction, app-team sign-off |
| `⏸ GATED` | Blocked on another feature that hasn't shipped |
| `⚠️ SKIPPED` | Infra unreachable, auth missing, or MCP tool unavailable |

| AC verdict | Meaning |
|---|---|
| `✓ Pass — E2E + Unit` | The strongest result: logic proven in isolation **and** on the deployed system |
| `✓ Pass — E2E` | All E2E checks pass |
| `✓ Unit` | No E2E checks existed; unit TCs pass. **Logic verified, system not.** |
| `⏳ Pending` / `⏸ Gated` | Something outside this run blocks proof |
| `✗ Fail` | At least one check was contradicted |

**Evidence or it didn't happen.** Every `PASS` cites the specific column value, status code, or log
line. A check that cannot be verified is marked accordingly — never silently green.

**Done when:** the report exists and every AC carries an honest verdict.

---

## Stage 9 — Read the report and close the loop

Open `docs/os/<feature>-qa-report.html`. It carries a scorecard, one card per AC, the E2E timeline,
the unit-test table, and a spec-coverage summary.

Route by what you find:

| Report says | Go to | Do this |
|---|---|---|
| `✗ Fail` on any AC | **Stage 5** | Fix the code, re-run `/dev:implement` or edit directly, re-PR to `qa`, redeploy, re-run |
| `⚠️ UNREACHABLE` / `SKIPPED` | **Stage 7** | The deploy or the MCP/Datadog access is the problem, not the code. Fix access and re-run — do not reinterpret it as a pass |
| `⏸ Gated` | **Stage 3** | A dependency hasn't shipped. This is usually a 🔴 from Stage 2 coming back — confirm it was a known, accepted gate, not a surprise |
| `⏳ Pending` | — | Chase the human action, then re-run just that AC |
| `✓ Unit` only, where an E2E check was expected | **Stage 2** | The AC had no observable check. Strengthen the test-cases file and re-run |
| All `✓ Pass — E2E + Unit` | **Sign-off** | Commit the report, link it on the PR, close the feature |

### Sign-off artifacts

A feature is delivered when all six exist and agree:

1. The source spec `.md`
2. `services/<service>/docs/plans/<feature>-plan.md` — with §14 gaps resolved or accepted
3. `docs/plans/<feature>/feature-plan.md`
4. `docs/plans/<feature>/<feature>-test-cases.md` — real IDs, not placeholders
5. The merged PR into `qa` (code + tests + permit YAMLs + migrations)
6. `docs/os/<feature>-qa-report.html` — no `✗`, no unexplained `⚠️`

---

## Worked example — `Set2_Capacity_DAS_Edge_PRD.md`

A real run of Stages 0–3, showing what triage actually looks like.

**Stage 0.** A PM drops `~/Downloads/Set2_Capacity_DAS_Edge_PRD.md` — a spec for the
`CSP_ZONE_ELIGIBILITY` edge from Capacity & Coverage (CCS) to Demand & Allocation (DAS).
The filename matches no service pattern, so the service is resolved from the body: the spec's own
boundary section says it documents the DAS *consumer* side and does **not** re-specify the CCS
emitters. Target: `services/csp-demand-allocation-service/`. Feature name:
`capacity-das-eligibility-edge`.

**Stage 1.** `/dev:plan /Users/…/Downloads/Set2_Capacity_DAS_Edge_PRD.md`

**Stage 2 — what the gap analysis surfaced.** The spec's own summary was that the DAS side needed
no change. Checked against the code, three of its premises did not hold:

| # | Sev | Finding | Evidence |
|---|---|---|---|
| GAP-1 | 🔴 | **The enforcement emitter is still live in CCS.** The spec's central guardrail — "no enforcement signal on the edge" — is false today | `csp-capacity-coverage-service/…/InboundEventProcessingServiceImpl.java:199,211,233` still emits on `SuspensionCause.ENFORCEMENT_POSTURE` and `RESTRICTION_TAPER` |
| GAP-2 | 🔴 | **The exit REVOKE is unreachable — dead literal.** CCS gates the revoke on `"COMPLETED"`/`"TERMINATED"`, but exit emits `S0…S6` | CCS `:274` vs. `ExitServiceImpl.java:722` + `ExitState` enum |
| GAP-3 | 🟡 | The edge has **no handler-level or bulk-level test anywhere** in the repo | zero grep hits for `handleCspZoneEligibilityBulk` across `services/*/src/test` |
| GAP-5 | 🟡 | An AC's stated outcome contradicts the actual derivation unless `consecutive_compliant_cycles >= P42` | `ExposureServiceImpl.java:313` |
| GAP-8 | 🟢 | The change the spec tags as "🔷 CHANGED" was **already implemented** on the current branch | commit `536c3dfec` |

**Stage 3 — the discussion that mattered.** Four architecture questions, none answerable from the
spec alone: which reading of the contradictory AC is authoritative; where the backfill's bounded
pair list comes from; whether the dead-literal fix is in scope for this release; and what happens to
`RESTRICTION_TAPER` after the emitter removal. Two 🔴s were routed to sibling plans in the owning
services rather than pulled into a DAS plan that cannot fix them.

**The payoff.** Reuse scan §11 found `applyDerivedBand` already does the whole job (`✅ direct
reuse`), and two prior migrations under `docs/migrations/` already established the backfill's
assertion pattern (`🔁 copy structure`). The plan therefore adds **zero production Java** — it is
tests plus a backfill script. Without Stages 2–3 the obvious move would have been to write a
"two-way `updateZoneEligibility`" that already existed, against a guardrail that was still false.

> **The lesson.** The spec is a statement of intent. The gap analysis is a statement of fact.
> Stages 2–3 are where you find out which parts of the intent are already true, already done, or
> not yet possible — and that is cheaper to learn before any file is written.

---

## Appendix A — Command reference

| Command | Writes | Gates | Output |
|---|---|---|---|
| `/dev:plan <spec.md>…` | plan `.md` only, after `yes` | none | 3 files (Stage 4 table) |
| `/dev:implement <plan.md>` | Java, SQL, YAML | compile ×5, test ×3, permit-sync, coverage ≥90 % | output contract |
| `/dev:run-test <test-cases.md>` | HTML report only — **never** the DB | none | `docs/os/<feature>-qa-report.html` |
| `/permit-sync` | permit YAMLs + python script | — | pairs added; then run the script with API keys |

Every command supports `help` / `-h` / `--help` and `--dry-run` / `-n`. **Use `--dry-run` freely** —
it is the cheapest way to see what a command is about to do.

---

## Appendix B — Where everything lives

```
<spec>.md                                                    # anywhere — os/, docs/os/, ~/Downloads
  │
  ├─► services/<service>/docs/plans/<feature>-plan.md         # canonical service plan
  ├─► docs/plans/<feature>/feature-plan.md                    # feature overview + dependency order
  └─► docs/plans/<feature>/<feature>-test-cases.md            # QA acceptance suite
        │
        ├─► services/<service>/src/main/…                     # code, from /dev:implement
        ├─► services/<service>/src/main/resources/db/migration/V<N>__*.sql
        ├─► services/<service>/src/test/…                     # tests, co-generated
        ├─► skills/permit-sync/*.yaml                          # permission source of truth
        ├─► docs/migrations/<date>-<slug>/                      # reviewed one-off backfill scripts
        ├─► docs/os/<service>-agent-decisions.md                # decision log — read first on resume
        └─► docs/os/<feature>-qa-report.html                    # from /dev:run-test
```

---

## Appendix C — Gate reference

| Gate | Where | Limit | Consequence of skipping |
|---|---|---|---|
| YAML parse / B-check | plan | 3 attempts | — |
| Missing-file audit | implement | 5 attempts | Plan and disk diverge |
| Compile | implement, per phase | 5 attempts | Later phases run on broken code |
| Tests | implement, after all phases | 3 attempts | Green build, red behaviour |
| Placeholder scan | implement | 3 attempts | `TODO` stubs reach prod |
| `@CheckPermission` sync | implement, per file | immediate | **403 for every caller in prod** |
| Producer grant (`RECEIVE`/`HANDLE_`/`PROCESS_`/`INGEST_`) | implement, per file | immediate | **403 for the producer dispatching events** |
| OS coverage | after tests | ≥ 90 % | Unverified spec claims |
| Flyway lineage check | PR to `qa` | manual | Duplicate version → boot failure |
| QA health | before run-test | manual | Every E2E check `⚠️ UNREACHABLE` |

**Never claim success while any gate is red.** Exhaust the self-heal attempts, then report what
remains as an unresolved blocker.

---

## Appendix D — Failure modes and where they bite

| Symptom | Root cause | Stage to fix it |
|---|---|---|
| Plan targets the wrong service | Filename matches no pattern and the body is ambiguous | 1 — confirm when asked |
| Implementer rewrites working code | Reuse scan §11 ignored, or `✅ EXISTING` mis-marked | 2 — promote reuse findings into §10 |
| Compile loops on the same error 5× | The plan asked for something the spec doesn't define | 3 — resolve the ambiguity, don't brute-force |
| 403 in QA on a new endpoint | Permit sync steps 2–4 skipped, or the python script never run against the QA env | 5 — run the sync, then the script with API keys |
| Service won't boot after deploy | A new `${VAR}` has no default (by rule) and isn't set in QA | 7 — set the variable |
| Flyway fails at boot | Duplicate version between the `qa` and `main` lineages | 6 — renumber before merging |
| Every E2E check `⚠️ UNREACHABLE` | Deploy didn't finish, or health isn't `service is up and running` | 7 — verify health first |
| All ACs `✓ Unit` only | The test-cases file has no observable E2E checks | 2 — strengthen the AC's `Then` clauses |
| `⚠️ TC not found in output` | The test method named in the AC doesn't exist or didn't run | 5 — write the test the plan promised |
| Work lost after a context reset | Decisions lived in chat, not in the plan or decision log | 3 — write decisions down as you make them |

---

## Appendix E — Rules of thumb

1. **Never skip Stages 2–3.** They are the only stages where changing your mind is free.
2. **`--dry-run` before every command** you haven't run on this feature yet.
3. **A 🔴 in another service's code is a sibling plan, not a workaround** in yours.
4. **Reuse beats rewrite.** Read §11 before accepting any `⬜ NEW` production file.
5. **Confirm field types before codegen** — UUID vs. String is a migration to undo, not an edit.
6. **Check the Flyway lineage on `qa`, not `main`,** before every merge.
7. **Deploy from `qa` only after the merge lands.** A branch deploy diverges from what QA tests.
8. **Read the report literally.** `✓ Unit` is not `✓ Pass — E2E`, and `⚠️ SKIPPED` is not a pass.
9. **Write the decision down** where the next session will find it: the plan, or the decision log.
10. **Report gates honestly.** A run with unresolved blockers is not a delivered feature.
