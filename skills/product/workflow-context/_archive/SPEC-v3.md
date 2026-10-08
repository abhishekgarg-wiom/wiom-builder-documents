# workflow-context skill: specification v3

Status: **SUPERSEDED by `SPEC-v4.md` on 2026-10-03** (kept as history). Was approved 2026-10-02.

**Contents:** 1 Purpose · 2 The ten questions · 3 What the folder holds · 4 Folder layout · 5 Words and writing ·
6 How we build a folder · 7 Safeguards · 8 How we test a folder · 9 Refresh · 10 Interfaces to other context ·
11 Moving netbox-recovery to v3 · 12 Out of scope

## 1. Purpose

A workflow context folder tells an AI agent how one workflow works today, why it behaves as it does, and
where it can change. The agent has a problem statement and uses the folder to explore and choose a solution.
It does not use the folder to build one.

The agent gets these from elsewhere, so the folder must not repeat them:

| Comes from elsewhere | Holds |
|---|---|
| Global and solution context (`context/00-*`, `01-*`) | Company, strategy, principles, personas, terms, systems thinking, evidence rules |
| Other workflows' folders | How those workflows work inside |
| Interdependence context | How workflows connect: shared records, hand-offs, effects across workflows |
| Data (MCP) | Volumes, rates, times, live settings |
| Code (next stage) | Exact behaviour, copy, screens, links, routing, field and event names |

## 2. The ten questions

These ten questions are the standard. The agent must be able to answer each one for any problem in the
workflow. We test every folder against them (§8), and every section of the folder exists to serve one or more
of them.

| # | Question | What the folder must give the agent |
|---|---|---|
| Q1 | **Where does this problem live?** Which stage, actor and hand-off. | The journey: stages, decision points, actors, hand-offs, and the system that owns each truth |
| Q2 | **Why does it happen?** The rules, timers, incentives and data that produce the behaviour. | The mechanics, and the information flow: who learns what, and when, and what they never learn |
| Q3 | **What can change, and what can't?** Real limits, as against behaviour that just happens to be that way. | Intent from code: `deliberate`, `accidental` or `intent unknown`. The folder never says what is fixed; the global context sets real limits. |
| Q4 | **What else moves if I change it?** Links to other records, workflows and money. | Effects inside the workflow, and the interface table (§10) for effects across workflows |
| Q5 | **What's already broken or unknown nearby?** So the solution doesn't rest on it. | The issues list and the unknowns, by stage |
| Q6 | **How would we know it worked?** Where the outcome shows. | Observables: the business names of the states, events and outcomes that data can track |
| Q7 | **Is the benefit worth the total cost?** Count building it, running it, and the work it shifts onto other people, not just the visible gain. | Work and cost today, per actor; which system owns each truth a change would touch |
| Q8 | **What happens outside the normal case?** Exceptions, abuse, partial completion, clashing updates and failure recovery. Who handles the cases the solution can't resolve? | Per stage: exceptions, abuse that works today, half-done states, records that disagree, failure and recovery, and who handles what's left ("nobody" counts) |
| Q9 | **What do we know, and what are we assuming?** Separate observed facts, reported experience and inferred mechanisms. Which uncertain assumption could overturn the solution? | A label on every claim: `implemented`, `reported (source)` or `inferred`; and the unknowns, each with who or what can settle it |
| Q10 | **Is this the right place to intervene?** A problem may show at one hand-off but start upstream. Could removing the need for a step work better than improving it? | What feeds each stage and what depends on it, why each step exists, and where the same need is already met elsewhere (precedents) |

## 3. What the folder holds

The test for any fact: **would knowing it change the agent's answer to one of the ten questions?** If not,
leave it to the code.

| The folder holds | The code holds (next stage) |
|---|---|
| Stages, decision points, states and moves between them, in plain names | Class, file, API, table and field names. The one exception: each state's identifier, once, where we define it. |
| **Information flow:** what each actor sees or hears, when, what they can do, and where that differs from what the system knows | Exact copy, screen layout, navigation, links, deep links, push mechanics, routing |
| Rules, timers, checks, who may act | How the code implements a rule; error handling |
| Money: who pays whom, when, how much (with its source), and reversals | Ledger schemas, event payloads |
| Intent, from code | Commit history, except to date a decision |
| Exceptions, abuse, half-done states, clashing records, failure, who handles what's left | Retry and transaction internals, unless they change an outcome |
| Work and cost today per actor; who owns each truth | Effort estimates |
| Interfaces: what crosses to other workflows, which records they share, who owns them | How the other workflow works inside |
| Issues that change a decision; unknowns | Bugs in copy, routing or analytics (these go to `_maintainer/` for the builder) |
| Observables, as business names | Query text |

## 4. Folder layout

```
context/02-workflow-context/
  USING-WORKFLOW-CONTEXT.md        how the agent uses any folder; lists the ten questions
  <slug>/
    00-core.md                     always read · at most 4,000 words
    stages/NN-<stage>.md           read per problem · at most 2,000 words each · 5–9 stages
    issues.md                      issues that change decisions, by stage
    _maintainer/                   the agent never reads it; we never publish it
      sources.md                   each claim → its place in code, for checks and refresh
      builder-notes.md             bugs in copy, routing, analytics: for the next stage
      provenance.md                code refs read, runs, test record
```

We drop the separate evidence base. Agents write each card straight from code, with citations inline, and a
final step moves the citations to `sources.md`. 47% of v2's defects started in the evidence base, because
every later check trusted it.

### 00-core.md (serves all ten questions at summary level)

1. **Purpose and outcomes:** what the workflow is for; what working and failing look like for each actor.
   *(Q6)*
2. **Actors:** goal, what they gain or lose, what they can see and do, what work they carry. *(Q2, Q7)*
3. **Journey:** a diagram and one row per stage with entry, exit, decision points, who acts, and who owns the
   truth. Each row links to its card. *(Q1, Q10)*
4. **States that span stages:** plain name, with the identifier once. *(Q1)*
5. **What drives behaviour:** the 8–12 rules, timers, money flows and information gaps that explain most of
   what happens, each with its intent label. *(Q2, Q3)*
6. **Information gaps:** for each actor, the moments when what they're told differs from the truth, or when
   they're told nothing. *(Q2)*
7. **Interfaces:** the table in §10. *(Q4)*
8. **Issues by stage**, with the critical ones marked. *(Q5)*
9. **Unknowns, and where reality may differ:** each with who or what can settle it. Include production
   settings that may turn behaviour off, systems that run side by side, and cases nobody handles. *(Q9)*
10. **Levers:** the settings and rules a solution could change, and what each affects. *(Q3, Q7)*
11. **Observables:** business names only. *(Q6)*

### stages/NN-<stage>.md (ten headings, in this order)

1. **Boundary:** the entry and exit states, and what feeds the stage. *(Q1)*
2. **Normal path.** *(Q1)*
3. **Decision points and information flow:** one table,
   `Moment | Actor | Sees or hears | Can do | What the system knows | Mismatch`. *(Q2)*
4. **Rules, timers and money.** *(Q2, Q4)*
5. **Levers here:** `Setting or rule | Value and its source | Who can change it | Effect | Intent`. *(Q3)*
6. **Outside the normal case:** exceptions, abuse, half-done states, clashing records, failure and recovery,
   and who handles what's left. *(Q8)*
7. **Work and cost today:** effort and money per actor, Wiom Ops manual work, and who owns each truth. *(Q7)*
8. **Upstream and downstream:** what feeds the stage, why the step exists, what depends on it, interface
   touchpoints, and precedents elsewhere. *(Q4, Q10)*
9. **Issues here:** issue ids, one line each. *(Q5)*
10. **Known and assumed:** the labels that matter, and open questions. *(Q9)*

### issues.md

Each entry has four parts: **Symptom**, **Cause**, **Effect** (who loses what), and **Risk to a solution**
(what a solution touching it must account for).

We drop the word "landmine". Each issue instead takes a **severity** from the standard four-level scale:

| Severity | Meaning | What a solution must do |
|---|---|---|
| **Critical** | A trust or permission gap; money paid wrongly or twice; a record corrupted | Must not rely on, extend or expose it. The entry says so plainly. |
| **High** | The flow breaks, stalls, or misleads an actor | Must account for it |
| **Medium** | A real defect with a workaround, or a narrow reach | Should account for it |
| **Low** | A minor gap that still affects a decision | Listed in one table at the end |

Bugs that change no decision (copy, routing, analytics) go to `_maintainer/builder-notes.md`, not here.
Target: **Critical** only where the definition fits, about 20–25 for netbox-recovery rather than v2's 60
"landmines".

## 5. Words and writing

**Plain writing.** Every agent that writes or edits the folder follows these five rules:
1. **Use a short word, not a long one:** "use" not "utilise", "show" not "demonstrate", "about" not
   "approximately", "end" not "terminate", "need" not "require".
2. **Write in the active voice.** Name who acts: "TAS closes the task", not "the task is closed". If you
   can't name the actor, say so: "something (UNKNOWN) closes the task".
3. **Cut every word that adds nothing.**
4. **One idea per sentence.** Keep most sentences under 25 words.
5. **No jargon** where a plain word exists, apart from the terms in the terminology files.

**One name per thing, across every folder.** Three layers:

| Layer | Source | Covers |
|---|---|---|
| 1. Business terms | `context/00-global-context/Wiom-Operational-Terminology.md`, then `Wiom-System-Terminology.md` | Every word in prose |
| 2. Folder terms | `skills/product/workflow-context/VOCABULARY.md` (new) | Words every folder shares: stage, decision point, information flow, interface, lever, issue, severity, the labels, switch states, set phrasings |
| 3. Workflow terms | The core's state table | Plain names for this workflow's states, each with its identifier once |

**Writing rules:**
1. **Don't coin terms.** If layers 1 and 2 lack a term, propose it for the terminology file's UNRESOLVED list
   (its §10). The owner rules on it.
2. **Never use a deprecated or banned term** (the terminology file's §8) in prose. The lint flags them.
3. **Give an identifier once**, in backticks, where you define it. Never turn it into an ordinary word. If it
   clashes with a workflow word (`RECOVERED` means "customer kept the service"), explain it.
4. **Name the actor and the system** in every sentence about a change of state ("Asset Custody OS moves the
   Netbox to lost"). Never write "the system".
5. **Use the four switch states, and no others:**
   - *removed in code* (needs a release);
   - *build flag*;
   - *remote flag* (prod value UNKNOWN);
   - *off in prod config*.

   Never write a bare "switched off" or "disabled".
6. **Give every absolute its scope.** "Only", "never", "always", "no record" and "none" say where they hold.
7. **Give every value its source:** *code default*, *prod config* or *UNKNOWN*. Don't write in numbers that
   only data can give.
8. **Use the fixed labels.** For knowledge: `implemented`, `reported (source)`, `inferred`. For intent:
   `deliberate`, `accidental`, `intent unknown`. Never write that something is "fixed" or "required".
9. **Describe information, not screens.** Write "the CSP sees a ₹200 warning before choosing", not the copy or
   the layout.
10. **Give separate systems separate names.** Don't use near-synonyms ("the older flow" and "the legacy
    record").

**Lint script** (`scripts/lint-folder.sh`, mechanical, one tagged line per problem):
- `BUDGET:` word budgets
- `CODEREF:` code references
- `TERM:` deprecated or banned terms, read from the terminology file
- `SWITCH:` bare "switched off" or "disabled"
- `ABSOLUTE:` unscoped absolutes
- `PASSIVE:` likely passive voice
- `LONGWORD:` words from a long-word list ("utilise", "approximately", "terminate", "facilitate"…)
- `HEADING:` card headings
- `ISS:` cited ids that don't exist
- `SEVERITY:` severity marked differently across the core, the cards and `issues.md`
- `LINK:` broken links
- `LABEL:` invalid labels

The `ABSOLUTE:` and `PASSIVE:` checks are heuristics; an agent reviews each hit before changing anything.

## 6. How we build a folder (mode `generate`)

| # | Step | Model | May write |
|---|---|---|---|
| 1 | **Scope:** stages, decision points, interfaces. Starts from the inventory profile and code searches, and treats them as leads. | Opus | nothing (plan only) |
| 2 | **Read and write each stage**, one agent per stage. It answers the card headings from code: the stage's systems; each client app at information-flow level (what the actor sees and when, not how the app routes it); and sibling modules for precedents. It writes the card with inline citations, and lists the issues it finds. | Opus | its own card |
| 3 | **Check each stage**, one agent per stage. It checks (a) every claim against code; (b) **gaps**: does the card answer every heading for every decision point, actor and state in its boundary?; (c) the §5 rules. It returns a change set. | Opus | nothing |
| 4 | **Apply each change set** exactly as given, applying or rejecting each change with a reason. | Sonnet | its own card |
| 5 | **Issues:** merge duplicates, confirm each in code, set severity, write the entry. | Opus | `issues.md`, `builder-notes.md` |
| 6 | **Core:** write it from the cards and issues, then check it against the cards (labels, states, severities, unknowns). | Opus | `00-core.md` |
| 7 | **Lint:** run the script. A fixer edits only the lines it tags. | script + Sonnet | the tagged lines |
| 8 | **Move citations** to `sources.md`. | Haiku | the folder files, `sources.md` |
| 9 | **Test** (§8), with fixes through §7. | mixed | as §7 allows |
| 10 | **Record** the run. | Haiku | `provenance.md` only |

**Word budgets:** write to 1,800 words per card and 3,600 for the core, leaving 10% room under the hard caps
for fixes.

## 7. Safeguards

**Fixes. We never apply a grader's text.** In v2, revisers copied grader wording, changed only the section
named, and cut facts to fit the budget. That was the most dangerous fault we found.
1. **The grader reports a lead, not a fix.** It names the file, the section, what it thinks is true, and where
   in the code. It writes no replacement text.
2. **A fix agent (Opus) works it out again from the code.** It hasn't seen any wording the grader suggested. It
   reads the cited code and the code around it, and decides whether the folder is wrong; it may reject the
   lead. If the folder is wrong, it writes a change set: file, old sentence, new sentence, code location.
3. **The change set covers every place** the fact appears in the folder, found by search, not just the section
   the grader named.
4. **An applier (Sonnet) makes exactly those changes.** It may not add, cut or reword anything else.
5. **A second agent (Opus) checks each changed sentence against code** before the round ends. If a change
   fails, it reverts that change.
6. **Nobody cuts a fact to save space.** A fix removes a fact only when the code shows it is wrong. A separate
   step handles the budget. That step may drop only detail that changes no decision, and it lists every cut for
   a check.

**Who may write what.** Every agent's prompt names the files it may write; it may write nothing else.
- No agent edits the skill (`skills/product/workflow-context/**`), `PLAN-v2.md`, the index or the run log.
- Only the orchestrating session writes the run log, and never in the owner's name.
- After each run, the orchestrator checks `git status` and reverts any change outside the allowed paths.

We added this after the incident of 2026-10-02.

**Code.** Agents read read-only snapshots of the deployed branches (`scripts/snapshot.sh`). Nobody checks
out, stashes or resets a developer's working tree.

## 8. How we test a folder

**The test is the ten questions.** For each problem, the grader asks of each question in §2: *did the folder
give the agent what it needed to answer this, and was that correct?*

**Each round:**
1. An author who has never seen the folder writes **three problems**. They're problem statements in the voice
   of whoever would raise them. Across rounds, the mix rotates over customer, CSP (owner or Technician), Wiom
   Ops, money, reliability, and problems that cross into other workflows.
2. A solver answers each problem. It reads only `USING-WORKFLOW-CONTEXT.md`, the folder (not `_maintainer/`),
   the global context and the interdependence context, if it exists. It has no code and no data, and must
   answer all ten questions.
3. A grader with the code scores each question 0–3 on what the folder enabled:

| Score | Meaning |
|---|---|
| 3 | The folder gave everything needed, and it was right |
| 2 | Small gaps, or slips in detail that changes no decision |
| 1 | A fact that changes a decision was missing or wrong because of the folder |
| 0 | The folder misled the agent on this question |

The grader also gives two whole-folder checks:

| Check | Pass |
|---|---|
| **Accuracy** | No false belief, caused by the folder, about a fact that changes a decision |
| **Room to redesign** | The folder didn't make changeable behaviour look fixed |

**Grader duties:**
- Separate folder faults from solver faults. A solver's misreading doesn't count against the folder.
- Say what it searched before calling something missing.
- Check whether the folder already marks the fact `UNKNOWN`, since a marked unknown is not a gap.
- **Boundary rule:** don't count a missing fact that another workflow owns, as long as the interface table names
  that crossing. Do count a missing or wrong interface row.

**Pass:** every question scores at least 2 on all three problems, both checks pass, there are no Critical
folder faults, and the lint is clean.

**Stop:**
- after a pass;
- after 4 rounds;
- after two rounds with no gain;
- when only unknowns that need prod data remain.

All fixes go through §7. The record says which rounds we tested after their fixes, and which we didn't.

**Cost:** about 9 agents a round (1 author, 3 solvers, 3 graders, and fix and check), against 13 in v2.

## 9. Refresh (mode `refresh`)

1. Snapshot the code.
2. Diff each repo since the refs in `provenance.md`.
3. Use `sources.md` to find the cards the changed code affects.
4. Re-run steps 2–4 of §6 for those cards only, then steps 5–8.
5. Test one round.

We leave unchanged cards alone.

## 10. Interfaces to other context

The interdependence context comes from elsewhere, so each folder shows its edges in one standard table. Anyone
can then join the folders to build a cross-workflow view:

`Direction (in / out / shared) | Other workflow (inventory slug) | What crosses | Record and the system that owns it | Stage`

Names follow §5. The table never describes how the other workflow works inside. When the other workflow has
no folder yet, the row says so.

## 11. Moving netbox-recovery to v3

The current folder holds checked content in the v2 shape. We restructure it; we don't read the code again.
Per card:
- move copy, routing, links and analytics detail to `_maintainer/builder-notes.md`;
- add the decision-point and information-flow table;
- apply the §5 rules;
- fit 2,000 words.

Then:
1. Rebuild the core within 4,000 words, with the interface table.
2. Re-grade `issues.md` on the four-level severity scale, keeping only issues that change decisions.
3. Run the lint.
4. Test in rounds of three problems.

The v2 evidence base stays in `_maintainer/` as history. We stop maintaining it.

## 12. Out of scope

- How to build the solution, effort estimates, code design: that's the next stage.
- Facts other workflows own, beyond the interface table.
- Production values and how often things happen: data gives those.
- Changes to the global terms. The folder proposes them; the owner rules.
