---
name: mission-notebook
description: Shared format used by conceptual-design-agent and implementation-design-agent for MISSION_NOTEBOOK.md, each design run's one notebook (successor of V.0's DESIGN_RUN_PLAN.md) — sections, writers, gate-log lines, flag ledger, prefixes, statuses, starter template. Load it to start, resume, hand off or audit a notebook. A format; it grants no design authority.
---

# Mission Notebook — format and conventions

Status: v1.0 DRAFT — awaiting Ashish Agrawal's lock.

The guide's "One mission notebook — travels through every step" is `design-runs/<problem-slug>/MISSION_NOTEBOOK.md`. It holds the five things the guide lists:

| Guide item | Section |
|---|---|
| Objective and accepted problem | §1 |
| Evidence and decisions | §8 index (verbatim words in §5 or the stage file's §G) |
| Desired outcome and success measures | §2 |
| Boundary values and open questions | §3 + §6 |
| Work completed and learning | §9 + §10 |

Plus header, §4 stage plan, §5 gate log, §6 flag ledger, §7 hand-off. The notebook indexes and quotes; **stage files are the source**: on any disagreement the stage file wins and a RECONCILED entry records it.

Cited: problem-diagnosis = `01-conceptual-design-agent/skills/problem-diagnosis/SKILL.md` (its formats sit beside it) · implementation-design-agent = `02-implementation-design-agent/skills/implementation-design-agent/SKILL.md` · design-qa = `02-implementation-design-agent/agents/design-qa-agent.md`. V.0 precedent for shape: `99-reference/evidence/renewal-success-share/DESIGN_RUN_PLAN.md`.

## 1. Who writes what, and when

**Single writer**: the agent currently running, named in the header's *Current agent*. The pen passes at C5 (the conceptual agent writes §7 and HANDED OFF, then sets *Current agent* to IMPLEMENTATION) and passes back on RETURNED. The other agent's sections are read-only: if one is wrong, take the return path (implementation-design-agent R7), never an edit.

| Section | Written by | When |
|---|---|---|
| Header | conceptual (C0) — incl. the *Org context* snapshot commit, fixed for the run; *Current agent/stage*: whoever runs | at every change; a pause shows its PAUSED line |
| §1, §2, §3 | conceptual | `pending Gate D` at C0; §S quotes and the governing objective at Gate D; concept quotes at Gate C |
| §4 | C-rows, Gates D/C: conceptual (C0) · I-rows, Gates L/V: implementation (I0) | as each stage moves |
| §5, §6, §8, §9, §10 | whoever is running | as events happen; §5 append-only; §6 rows never deleted |
| §7 | conceptual | at C5; frozen at HANDED OFF until a RETURNED entry; a re-hand-off rewrites it and keeps the superseded §7 verbatim under `§7 (superseded <ts>)`; read at I0 |

**No hand-off.** On a stage-0 exemption (implementation-design-agent (a)/(b)) the implementation agent starts the notebook at I0: §7 holds the EXEMPTION entry; §1–§3 quote the earlier run's confirmed files (b) or read `n/a — exemption (a)`.

## 2. Quote, never paraphrase

§1, §2, §3 and §7 carry confirmed content: copy it word for word, with its source — `> "<text>" — DIAGNOSIS.md v2 §S1`. Too long? Point to the section; never summarise. Human decisions keep the words exactly as first recorded (problem-diagnosis §4). A quote from an unconfirmed file is marked `DRAFT v<n>.r<k>`.

## 3. Stage statuses (§4)

Gate rows sit in stage order.

| Status | Meaning |
|---|---|
| PENDING | not started |
| RUNNING | LAUNCHED or APPLIED is logged; the stage gate has not passed |
| DONE | stage gate passed: file exists, flags in §6 (implementation-design-agent, gate after each stage). A gate row: only once its gate-log line exists |
| SKIPPED — <rule> | not run; skip rule or exemption named. design-qa treats it as N/A |
| STALE | an input changed after it ran; re-run before anything consumes it |
| PAUSED | waiting on a human: a gate answer, Gate L, or a decider's pause at C5 |

## 4. Gate log (§5) — line formats

One line per entry, never edited: `- <YYYY-MM-DD HH:MM> · <entry>`. The leading stamp is when the line was written, from the clock (`date "+%F %H:%M"`; problem-diagnosis R8); a time inside an entry is when the human acted, copied from where it was first recorded. `<ts>` in any procedure = `<YYYY-MM-DD HH:MM>`. Events needing an entry: implementation-design-agent R6, plus every type below.

```
STARTED by conceptual-design-agent — run dir <path>
LAUNCHED <lane> (<stage>) from `<V1.0 file>` — in: <files> — out: <file>
APPLIED <skill> (<stage>) — out: <file> <version>
<stage> DONE — <file> present; <n> flags → §6
CRITIC <DIAGNOSIS|CONCEPT> mode on v<n> — PASS | PUSHBACK (<k>) | BLOCK | CANNOT CHECK [— IN-SESSION, not independent]
DIAGNOSIS CONFIRMED v<n> by <name>, <YYYY-MM-DD HH:MM> — "<words>"
DIAGNOSIS INCOMPLETE — <what is missing>; run stopped (problem-diagnosis §6)
CONCEPT CONFIRMED v<n> by <name>, <YYYY-MM-DD HH:MM> — "<words>"
HANDED OFF to implementation-design-agent, <YYYY-MM-DD HH:MM> [— PAUSED at the decider's request: "<words>"]
EXEMPTION (<a|b>) — <(a): locked SoT files + their LOCKED versions | (b): paths · confirmation lines · decider's yes: "<words>">
IMPLEMENTATION STARTED from hand-off <hand-off time>, <YYYY-MM-DD HH:MM>
PAUSED AT I7 — awaiting SoT lock (Gate L)
SoT LOCKED by <name>, <YYYY-MM-DD HH:MM> — "<words>" — <files + versions>
COPY: PENDING SoT LOCK
PAUSED AT I7 — operator runs copy-agent
DESIGN ACCEPTED (V1) by <name>, <YYYY-MM-DD HH:MM> — "<words>" — DESIGN_PACKAGE.md
DESIGN ACCEPTED (V1, COPY PENDING) by <name>, <YYYY-MM-DD HH:MM> — "<words>" — DESIGN_PACKAGE.md
BUILT APK <file> (<package> <versionName>, SHA-256 <first 12>) from <app repo> branch <branch> @ <commit>, cut from <base branch> @ <commit>, <YYYY-MM-DD HH:MM> — BUILD_REPORT.md
PAUSED AT I11 — no Android build environment: <what is missing>
HANDOFF PUBLISHED <url>, <YYYY-MM-DD HH:MM> — from APK <SHA-256 first 12>; parity <PASS|FAIL>; blocked screens: <ids or none>; review file handoff/handoff.md
RETURNED to conceptual-design-agent, <YYYY-MM-DD HH:MM> — <reason; flag ID> — proposed entry <C1|C2|C3|C5>
AMENDMENT ENTRY <C1|C2|C3|C5> by conceptual-design-agent, <YYYY-MM-DD HH:MM> — <reason>
RULING <flag or item> by <name>, <YYYY-MM-DD HH:MM> — "<words>"
STALE <stages> — cause: <entry time, or file + version> [— scoped; exempt: <stage> (inputs untouched: <files>)]
SKIPPED <stage> — <skip rule>
DEVIATION — <what differs from which contract> — authorised by <name>: "<words>" | operator-recorded
RECONCILED — <what disagreed> → <how settled>; files changed: <none | list>
RESUMED by <agent> at <stage> — last entry read: <time>
```

A human gate passes only on its line carrying the words of the person who holds it: Gates D, C and V the D0.2 decider; Gate L the lock authority (Gates D, C: problem-diagnosis §4; Gates L, V: implementation-design-agent). The AMENDMENT ENTRY line, not the RETURNED proposal, is the actual entry. A COPY PENDING acceptance (copy in scope, and Gate L — on the pure-copy path, the `EXEMPTION (a)` entry naming the locked SoT versions — or I7 not DONE) is not a V2 start point.

## 5. Flag ledger (§6)

`| Flag | Raised by | Stage | Summary | Owner lane | Blocks | State |`

- **Enters:** every flag in each stage file, at its stage gate; every `DX-` flag with its state (problem-diagnosis §9); each open critic finding as `<MODE> critique v<n> #<k> (<check>)`; each PERSONA_BRIEF §8 assumption listed for confirmation as `P-A<n>`; every `W-` (`CONCEPT_VALUES_CHECK.md`, `WIOMS_WAY_SCORECARD.md`); design-qa findings at the I10 stage gate, whatever the verdict, keyed `QA<run>-<id>` (run = 1 + the number of earlier QA reports; each S1 OPEN, Blocks = Gate V, owner = the finding's owner agent). At a re-run's I10 gate the operator closes each earlier S1 row as RESOLVED when the new report passes that finding's check, citing the new report's check line. design-qa X5 checks this.
- **Blocks:** the stage or gate whose required input it holds, else `—` (implementation-design-agent R2; Gates D, C: problem-diagnosis §4).
- **State:** OPEN (needs action) · RESOLVED (cite the file + section or §5 entry that closed it) · STANCE (a decider held a position, recorded verbatim) · CARRIED (open, blocks nothing now, travels on with a named owner — across the hand-off, into the package's Open Flags, or to a later version).

**Prefix registry.** One prefix, one raising lane; meanings live in that lane's file.

| Prefix | Raised by | Home | Stage |
|---|---|---|---|
| `DX-` | problem-diagnosis (diagnosis-format §7) | 01 | C1, C3 |
| `P-` | persona-brief | 01 | C2 |
| `SD-` | system-design-lens (new in V1.0; codes: its §4). Owner: the conceptual lanes (a C3 amendment), except `SD-BOUNDARY-UNMAPPED` → the Boundary Map owner (`00-shared/rulebook/README.md`) | 01 | C3 |
| `JP-` | jtbd-proof — **PROPOSED, awaiting lock** (new 2026-10-26; codes and owner per code: its §8) | 01 | C3 |
| `LM-` | leading-metric-proof — **PROPOSED, awaiting lock** (new 2026-10-26; codes and owner per code: its §8) | 01 | C3 |
| `CG-` | concept-gap-finder — **PROPOSED, awaiting lock** (new 2026-10-26; the gap IDs `CG-<X><n>` are the flags, plus `CG-STALE`; owner: the concept's lane (C3), Blocks = Gate C for an open CRITICAL gap: its §7) | 01 | C3 |
| `CB-` | concept-board (new in V1.0; codes and owner per code: its §7) | 01 | C4 |
| `VI-` | insight-agent | 01 | C1, C3 |
| `CD-` | code-truth-agent | 00 | C1, C3, I-stages |
| `W-` | wioms-way; owned by the lane it names — conceptual at C3, implementation at I9 | 00 | C3, I9 |
| `O-` | operator — whichever agent runs (e.g. `O-NO-COPY-LANE`) | 01, 02 | any |
| `J-` | journey-agent (`J-CONCEPT-CONFLICT` starts the return path) | 02 | I1 |
| `H-` | hierarchy-agent | 02 | I2 |
| `U-`, `GAP-` | ui-elements-agent (GAP → ds-steward-agent) | 02 | I3 |
| `M-` | wiom-motion §9 (`M-OPEN-<id>`, `M-GAP`, `M-CONFLICT`) | 02 | I4 |
| `SA-` | spec-author-agent | 02 | I5 |
| `VR-` | visual-render (new in V1.0; codes and owner lane per code: its §11) | 02 | I6, I8 |
| `PC` | copy-agent PC Requests; wioms-way advisory rewrites for a copy re-run; the lock authority answers | 02 | I7, I9 |
| `L-` · `AT-` · `CM-` · `ME-` | language · attention · comms · measurement agents | 02 | on demand |
| `ST-` | ds-steward-agent | 02 | on demand, out of run |

Note: `DB-<n>` are wiom-motion §7 defect-backlog IDs cited in MOTION_SPEC rows — not flags; not ledgered.

A new prefix is proposed in §10 and added here only by lock. A row marked **PROPOSED** is a draft for that lock and not yet in force: until it is locked, the operator still records the proposal in notebook §10 the first time the prefix is raised.

## 6. Staleness and crash-safety

- **STALE** rules: implementation-design-agent R5 and problem-diagnosis R11. Mark both the §4 status and a STALE entry. Each agent marks its own rows: on RETURNED the implementation agent marks its I-rows STALE before handing back; a new concept version makes C4 STALE until concept-board re-renders.
- **Crash-safety:** implementation-design-agent R6 (V.0 design-run R6) holds for the whole notebook, from C0. A new session reads the header, §4 and the last §5 entry, logs RESUMED, and continues.

## 7. Starter template

```markdown
# Mission Notebook — <problem-slug>

Builder:        Wiom Builder (Concept+Implementation) V1.0
Org context:    repo context/ @ <commit the run reads: the Wiom Builder case block's commit, or `git rev-parse HEAD` of the checkout; see 00-shared/rulebook/ORG-CONTEXT.md>   <!-- it never changes mid-run -->
Run dir:        <absolute path>/design-runs/<problem-slug>/
Owner request:  "<verbatim, as brought>"
Decider (D0.2): <name | pending>
Target app(s):  <app | pending concept §12>
Current agent:  CONCEPTUAL   <!-- CONCEPTUAL | IMPLEMENTATION -->
Current stage:  C0

## §1 Objective and accepted problem
Governing objective: pending Gate D   <!-- company: > "<quote>" — ../../../context/organisation/WIOM_ORG_CONTEXT.md §3 · parent, decider's words (WIOM_ORG_CONTEXT.md §9): > "<words>" — <source> | O-OBJECTIVE in §6 -->
Accepted problem: pending Gate D   <!-- > "<S1>" — DIAGNOSIS.md v<n> §S1 · > "<S2>" — §S2 -->

## §2 Desired outcome and success measures
pending Gate D   <!-- > "<S3>" — DIAGNOSIS.md v<n> §S3 · at Gate C: > "<§8>" — SOLUTION_CONCEPT.md v<n> §8 -->

## §3 Boundary values
- Guardrails, what must not get worse (DIAGNOSIS §S3): pending Gate D
- LOCKED doctrines in force (concept §3 Doctrine fit + §L, as cited): pending Gate C
- Non-goals (concept §7): pending Gate C
- Doctrine amendments pending (DX-DOCTRINE in §6): none

## §4 Stage plan and status
<!-- Consumes / Produces: from the running agent's stage table, with this run's exact paths -->
| Stage | Lane | Consumes | Produces | Status | Output path |
|---|---|---|---|---|---|
| C0 Intake | conceptual-design-agent | | | DONE | MISSION_NOTEBOOK.md |
| C1 Diagnose | problem-diagnosis (A) + evidence lanes + critic | | | PENDING | |
| Gate D | decider (D0.2) | | | PENDING | §5 |
| C2 Persona | persona-brief | | | PENDING | |
| C3 System design — two concepts | problem-diagnosis (B) + system-design-lens + wioms-way (per concept) + jtbd-proof + leading-metric-proof + concept-gap-finder (cold) + critic | | | PENDING | |
| C4 Concept board | concept-board | | | PENDING | |
| Gate C | decider (D0.2) | | | PENDING | §5 |
| C5 Hand-off | conceptual-design-agent | | | PENDING | §7 |
<!-- I0 appends rows I0–I6, Gate L, I7–I10, Gate V from implementation-design-agent's table, statuses per §7; on-demand lanes get a row where they run -->

## §5 Gate log (append-only)
- <YYYY-MM-DD HH:MM> · STARTED by conceptual-design-agent — run dir <path>

## §6 Flag ledger
| Flag | Raised by | Stage | Summary | Owner lane | Blocks | State |
|---|---|---|---|---|---|---|

## §7 Concept hand-off
pending C5
<!-- frozen at HANDED OFF
Status: HANDED OFF <YYYY-MM-DD HH:MM> — CONCEPT CONFIRMED v<n> by <name>
Confirmed files (frozen): DIAGNOSIS.md v<n> · SOLUTION_CONCEPT.md v<n> · STAGE0_CRITIQUE.md · PERSONA_BRIEF.md · STAGE0_EVIDENCE.md (if any) · CONCEPT_VALUES_CHECK.md · CONCEPT_BOARD.html (concept v<n>) · the pair it was chosen from (frozen record): SOLUTION_CONCEPT_A.md · SOLUTION_CONCEPT_B.md · CONCEPT_COMPARISON.md · JTBD_PROOF_<X>.md · LEADING_METRICS_<X>.md · CONCEPT_GAPS_<X>.md · CONCEPT_VALUES_CHECK_<X>.md
Chosen direction: Concept <X> — <name> (direction <#>) — > "<concept §1>"
Concept elements (concept §6; owner lane per concept-format §6): | CE | Element | Realised in | Owner lane |
Non-goals (concept §7): > "<quote>"
Boundary values: > "<concept §L row, chosen direction>" + guardrails in §3
Success measures (concept §8): > "<quote>"
Target app(s) and scope rule (concept §12): > "<quote>"
I-stages: run <IDs> · skip <ID — rule> · on-demand lanes <lane — why> (concept §12)
Persona check points: PERSONA_BRIEF §2 moment > "<quote>" · §5 fears > "<quote>"
Open flags carried: <§6 IDs, state CARRIED>
-->

## §8 Evidence and decisions index
| Ref | One line | Verbatim words / detail in |
|---|---|---|

## §9 Work completed
| Stage | File | Version / time |
|---|---|---|

## §10 Learning
<!-- - <YYYY-MM-DD HH:MM> · <what the run taught about the builder> → proposal for <bank | doctrine | lane owner> -->
```

## Hard rules

- N1. One notebook per run; one writer at a time, named in the header.
- N2. Quote confirmed content, never paraphrase; the stage file wins.
- N3. Gate log append-only, clock-stamped, written as events happen.
- N4. Nothing silently dropped: every flag enters §6, no row deleted, every state change cites its source.
- N5. Plans, gates, ledger and quotes only, no design content; §10 proposals never applied mid-run (bank: problem-diagnosis R3).
- N6. v1.0 DRAFT: changes are proposed in §10 and made only on Ashish Agrawal's lock.
