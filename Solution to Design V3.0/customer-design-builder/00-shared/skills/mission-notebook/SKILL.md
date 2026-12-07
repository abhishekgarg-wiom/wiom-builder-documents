---
name: mission-notebook
description: Shared format used by customer-conceptual-design-agent and customer-implementation-design-agent for MISSION_NOTEBOOK.md, each customer design run's one notebook (successor of V.0's DESIGN_RUN_PLAN.md) — sections, writers, gate-log lines, flag ledger, the 24 flag prefixes, statuses, starter template. Load it to start, resume, hand off or audit a notebook. A format; it grants no design authority.
---

# Mission Notebook — format and conventions

Status: **v1.0 DRAFT — awaiting Ashish Agrawal's lock** (written 2026-10-14). Paths are relative to the Wiom Customer Design Builder V1.0 (C+I) folder root.

Each run's one notebook is `design-runs/<problem-slug>/MISSION_NOTEBOOK.md`. It replaces V.0's `DESIGN_RUN_PLAN.md` and adds the objective, boundary-value, hand-off and learning sections. It holds:

| Item | Section |
|---|---|
| Objective and accepted problem | §1 |
| Evidence and decisions | §8 index (verbatim words in §5 or the stage file's own section) |
| Desired outcome and success measures | §2 |
| Boundary values and open questions | §3 + §6 |
| Work completed and learning | §9 + §10 |

Plus header, §4 stage plan, §5 gate log, §6 flag ledger, §7 hand-off. The notebook indexes and quotes; **stage files are the source**: on any disagreement the stage file wins and a RECONCILED entry records it.

Cited: problem-diagnosis = `01-conceptual-design-agent/skills/problem-diagnosis/SKILL.md` (its formats sit beside it) · conceptual-design-agent = `01-conceptual-design-agent/skills/customer-conceptual-design-agent/SKILL.md` · implementation-design-agent = `02-implementation-design-agent/skills/customer-implementation-design-agent/SKILL.md` · design-qa = `02-implementation-design-agent/agents/customer-design-qa-agent.md`.

## 1. Who writes what, and when

**Single writer**: the agent currently running, named in the header's *Current agent*. The pen passes at C5 (the conceptual agent writes §7 and HANDED OFF, then sets *Current agent* to IMPLEMENTATION) and passes back on RETURNED. The other agent's sections are read-only: if one is wrong, take the return path (implementation-design-agent R7), never an edit.

| Section | Written by | When |
|---|---|---|
| Header | conceptual (C0) — incl. the *Org context* snapshot commit, fixed for the run; *Current agent/stage*: whoever runs | at every change; a pause shows its PAUSED line |
| §1, §2, §3 | conceptual | `pending Gate D` at C0; §S quotes and the governing objective at Gate D; concept quotes at Gate C |
| §4 | C-rows, Gates D/C: conceptual (C0) · I-rows, checkpoint rows, Gates L/V: implementation (I0) | as each stage moves |
| §5, §6, §8, §9, §10 | whoever is running | as events happen; §5 append-only; §6 rows never deleted |
| §7 | conceptual | at C5; frozen at HANDED OFF until a RETURNED entry; a re-hand-off rewrites it and keeps the superseded §7 verbatim under `§7 (superseded <ts>)`; read at I0 |

**No hand-off.** On a concept-stage exemption (implementation-design-agent (a)/(b)) the implementation agent starts the notebook at I0: §7 holds the EXEMPTION entry; §1–§3 quote the earlier run's confirmed files (b) or read `n/a — exemption (a)`.

**Who holds each gate.** All four gates are held by **Rukmum** on customer runs (`_build/DECISIONS.md` v1.0 decision 11): Gates D, C and V as the decider named at D0.2, Gate L as the lock authority. Ashish Agrawal remains the lock authority for **doctrine**, not for a run's gates. A run whose D0.2 answer names someone else records that name here and that person holds D, C and V.

## 2. Quote, never paraphrase

§1, §2, §3 and §7 carry confirmed content: copy it word for word, with its source — `> "<text>" — DIAGNOSIS.md v2 §S1`. Too long? Point to the section; never summarise. Human decisions keep the words exactly as first recorded (problem-diagnosis §4). A quote from an unconfirmed file is marked `DRAFT v<n>.r<k>`. **Hindi stays Hindi** — never translate a quoted customer word, a chat string or a glossary term into English to make a line shorter.

## 3. Stage statuses (§4)

Gate and checkpoint rows sit in stage order.

| Status | Meaning |
|---|---|
| PENDING | not started |
| RUNNING | LAUNCHED or APPLIED is logged; the stage gate has not passed |
| DONE | stage gate passed: file exists, flags in §6 (implementation-design-agent, gate after each stage). A gate row: only once its gate-log line exists |
| SKIPPED — <rule> | not run; skip rule or exemption named. design-qa treats it as N/A |
| N/A — <condition false, trigger quoted> | a checkpoint whose condition is recorded false (implementation-design-agent, the I3→I4 checkpoints). design-qa checks the claim at I10 (F-PF / F-RU / F-BS) |
| STALE | an input changed after it ran; re-run before anything consumes it |
| PAUSED | waiting on a human: a gate answer, Gate L, or a decider's pause at C5 |

## 4. Gate log (§5) — line formats

One line per entry, never edited: `- <YYYY-MM-DD HH:MM> · <entry>`. The leading stamp is when the line was written, from the clock (`date "+%F %H:%M"`; problem-diagnosis R8); a time inside an entry is when the human acted, copied from where it was first recorded. `<ts>` in any procedure = `<YYYY-MM-DD HH:MM>`. Events needing an entry: implementation-design-agent R6, plus every type below.

```
STARTED by customer-conceptual-design-agent — run dir <path>
LAUNCHED <lane> (<stage>) from `<V1.0 file>` — in: <files> — out: <file>
APPLIED <skill> (<stage>) — out: <file> <version>
<stage> DONE — <file> present; <n> flags → §6
CRITIC <DIAGNOSIS|CONCEPT> mode on v<n> — PASS | PUSHBACK (<k>) | BLOCK | CANNOT CHECK [— IN-SESSION, not independent]
DIAGNOSIS CONFIRMED v<n> by <name>, <YYYY-MM-DD HH:MM> — "<words>"
DIAGNOSIS INCOMPLETE — <what is missing>; run stopped (problem-diagnosis §6)
CONCEPT CONFIRMED v<n> by <name>, <YYYY-MM-DD HH:MM> — "<words>"
HANDED OFF to customer-implementation-design-agent, <YYYY-MM-DD HH:MM> [— PAUSED at the decider's request: "<words>"]
EXEMPTION (<a|b>) — <(a): locked SoT files + their LOCKED versions | (b): paths · confirmation lines · decider's yes: "<words>">
IMPLEMENTATION STARTED from hand-off <hand-off time>, <YYYY-MM-DD HH:MM>
CHECKPOINTS — payment-flows: <REQUIRED | N/A — "<trigger quoted>"> · recharge-understanding: <REQUIRED | N/A — "<trigger quoted>">
BELIEF GATE — chat keys <present: <n> | none>; BELIEF_REVIEW.md <path | not required>
PAUSED AT I7 — awaiting SoT lock (Gate L)
SoT LOCKED by <name>, <YYYY-MM-DD HH:MM> — "<words>" — <files + versions>
COPY: PENDING SoT LOCK
PAUSED AT I7 — operator runs customer-copy-agent
DESIGN ACCEPTED (V1) by <name>, <YYYY-MM-DD HH:MM> — "<words>" — DESIGN_PACKAGE.md
DESIGN ACCEPTED (V1, COPY PENDING) by <name>, <YYYY-MM-DD HH:MM> — "<words>" — DESIGN_PACKAGE.md
BUILT APK <file> (<package> <versionName>, SHA-256 <first 12>) from <app repo> branch <branch> @ <commit>, cut from <base branch> @ <commit>, <YYYY-MM-DD HH:MM> — BUILD_REPORT.md
PAUSED AT I11 — no Android build environment: <what is missing>
HANDOFF PUBLISHED <url>, <YYYY-MM-DD HH:MM> — from APK <SHA-256 first 12>; parity <PASS|FAIL>; blocked screens: <ids or none>; review file handoff/handoff.md
RETURNED to customer-conceptual-design-agent, <YYYY-MM-DD HH:MM> — <reason; flag ID> — proposed entry <C1|C2|C3|C5>
AMENDMENT ENTRY <C1|C2|C3|C5> by customer-conceptual-design-agent, <YYYY-MM-DD HH:MM> — <reason>
RULING <flag or item> by <name>, <YYYY-MM-DD HH:MM> — "<words>"
STALE <stages> — cause: <entry time, or file + version> [— scoped; exempt: <stage> (inputs untouched: <files>)]
SKIPPED <stage> — <skip rule>
DEVIATION — <what differs from which contract> — authorised by <name>: "<words>" | operator-recorded
RECONCILED — <what disagreed> → <how settled>; files changed: <none | list>
RESUMED by <agent> at <stage> — last entry read: <time>
OS-CONFLICT <flag ID> — <Customer OS file §<n>> vs <what the design needs> — owner: <Satyam | Adit Goel>; carried, not resolved
```

A human gate passes only on its line carrying the words of the person who holds it (§1, "Who holds each gate"). The AMENDMENT ENTRY line, not the RETURNED proposal, is the actual entry. A COPY PENDING acceptance (copy in scope, and Gate L — on the pure-copy path, the `EXEMPTION (a)` entry naming the locked SoT versions — or I7 not DONE) is not a V2 start point.

## 5. Flag ledger (§6)

`| Flag | Raised by | Stage | Summary | Owner lane | Blocks | State |`

- **Enters:** every flag in each stage file, at its stage gate; every `DX-` flag with its state (problem-diagnosis §9); each open critic finding as `<MODE> critique v<n> #<k> (<check>)`; each PERSONA_BRIEF §8 assumption listed for confirmation as `P-A<n>`; every `W-` (`CONCEPT_VALUES_CHECK.md`, `WIOMS_WAY_SCORECARD.md`); design-qa findings at the I10 stage gate, whatever the verdict, keyed `QA<run>-<id>` (run = 1 + the number of earlier QA reports; each S1 OPEN, Blocks = Gate V, owner = the finding's owner agent). At a re-run's I10 gate the operator closes each earlier S1 row as RESOLVED when the new report passes that finding's check, citing the new report's check line.
- **Blocks:** the stage or gate whose required input it holds, else `—` (implementation-design-agent R2; Gates D, C: problem-diagnosis §4).
- **State:** OPEN (needs action) · RESOLVED (cite the file + section or §5 entry that closed it) · STANCE (a decider held a position, recorded verbatim) · CARRIED (open, blocks nothing now, travels on with a named owner — across the hand-off, into the package's Open Flags, or to a later version).

**Prefix registry — 24 prefixes, plus 2 PROPOSED (`JP-`, `CG-`, 2026-10-26).** One prefix, one raising lane; meanings live in that lane's file. V.0 had 21 (the CSP 17 + `PF-` `RU-` `BS-` `LC-`); V1.0 adds `SD-`, `CB-`, `VR-`.

| Prefix | Raised by | Home | Stage |
|---|---|---|---|
| `DX-` | problem-diagnosis (diagnosis-format §7) | 01 | C1, C3 |
| `P-` | customer-persona-brief | 01 | C2 |
| `SD-` | customer-system-design-lens (new in V1.0; codes: its §4). Owner: the conceptual lanes (a C3 amendment), except `SD-BOUNDARY-UNMAPPED` → the Boundary Map owner (`00-shared/rulebook/README.md`) | 01 | C3 |
| `CB-` | customer-concept-board (new in V1.0; codes and owner per code: its §7) | 01 | C4 |
| `JP-` | customer-jtbd-proof — **PROPOSED, awaiting lock** (new 2026-10-26; codes and owner per code: its §8) | 01 | C3 |
| `LM-` | customer-leading-metric-proof — **PROPOSED, awaiting lock** (new 2026-10-26; codes and owner per code: its §8) | 01 | C3 |
| `CG-` | customer-concept-gap-finder — **PROPOSED, awaiting lock** (new 2026-10-26; the gap IDs `CG-<X><n>` are the flags, plus `CG-STALE`; owner: the concept's lane (C3), Blocks = Gate C for an open CRITICAL gap: its §7) | 01 | C3 |
| `VI-` | customer-insight-agent | 01 | C1, C3 |
| `LC-` | customer-copy-audit-agent — findings on SHIPPED copy. Leaves as a pure-copy run, a glossary proposal via customer-language-agent, or an engineering bug; never as an edit the lane makes | 01 | C1, C3, standalone |
| `CD-` | customer-code-truth-agent | 00 | C1, C3, I-stages |
| `W-` | customer-wioms-way; owned by the lane it names — conceptual at C3, implementation at I9. `W-10` is the customer-read ship condition | 00 | C3, I9 |
| `O-` | operator — whichever agent runs (e.g. `O-MODEL-TEACHING`, `O-EARLY-WORDING`, `O-CSP-SURFACE`) | 01, 02 | any |
| `J-` | customer-journey-agent (`J-CONCEPT-CONFLICT` starts the return path) | 02 | I1 |
| `H-` | customer-hierarchy-agent | 02 | I2 |
| `U-`, `GAP-` | customer-ui-elements-agent (GAP → customer-ds-steward-agent) | 02 | I3 |
| `PF-` | customer-payment-flows-agent | 02 | I3→I4 checkpoint |
| `RU-` | customer-recharge-understanding-agent | 02 | I3→I4 checkpoint |
| `M-` | wiom-motion §9 (`M-OPEN-<id>`, `M-GAP`, `M-CONFLICT`) | 02 | I4 |
| `SA-` | customer-spec-author-agent | 02 | I5 |
| `VR-` | customer-visual-render (new in V1.0; codes and owner lane per code: its §11) | 02 | I6, I8 |
| `BS-` | customer-belief-stabilization-agent (`BS-REVIEW-MISSING` stops chat keys) | 02 | I1 (early), I7 |
| `PC` | customer-copy-agent PC Requests; customer-wioms-way advisory rewrites for a copy re-run; the lock authority answers | 02 | I7, I9 |
| `L-` · `AT-` · `CM-` · `ME-` | customer-language · attention · comms · measurement agents | 02 | on demand |
| `ST-` | customer-ds-steward-agent | 02 | on demand, out of run |

Note: `DB-<n>` are wiom-motion §7 defect-backlog IDs cited in MOTION_SPEC rows — not flags; not ledgered. A new prefix is proposed in §10 and added here only by lock. A row marked **PROPOSED** is a draft for that lock and not yet in force: until it is locked, the operator still records the proposal in notebook §10 the first time the prefix is raised.

## 6. Staleness and crash-safety

- **STALE** rules: implementation-design-agent R5 and problem-diagnosis R11. Mark both the §4 status and a STALE entry. Each agent marks its own rows: on RETURNED the implementation agent marks its I-rows STALE before handing back; a new concept version makes C4 STALE until concept-board re-renders.
- **Crash-safety:** implementation-design-agent R6 (V.0 `customer-design-run` R6) holds for the whole notebook, from C0. A new session reads the header, §4 and the last §5 entry, logs RESUMED, and continues.

## 7. Starter template

```markdown
# Mission Notebook — <problem-slug>

Builder:        Wiom Customer Design Builder V1.0 (C+I)
Org context:    snapshot @ <commit, from 00-shared/rulebook/org-context/SNAPSHOT.md>   <!-- the commit this run reads; it never changes mid-run -->
Run dir:        <absolute path>/design-runs/<problem-slug>/
Owner request:  "<verbatim, as brought>"
Decider (D0.2): <name | pending>   <!-- default on customer runs: Rukmum -->
Lock authority: Rukmum (Gate L)    <!-- doctrine lock authority is Ashish Agrawal, not a run gate -->
Target app:     customer app (`wiom-tech/customer-app-kotlin`) | pending concept §12
Current agent:  CONCEPTUAL   <!-- CONCEPTUAL | IMPLEMENTATION -->
Current stage:  C0

## §1 Objective and accepted problem
Governing objective: pending Gate D   <!-- company: > "<quote>" — 00-shared/rulebook/org-context/organisation/WIOM_ORG_CONTEXT.md §3 · parent, decider's words (§9): > "<words>" — <source> | O-OBJECTIVE in §6 -->
Accepted problem: pending Gate D   <!-- > "<S1>" — DIAGNOSIS.md v<n> §S1 · > "<S2>" — §S2 -->

## §2 Desired outcome and success measures
pending Gate D   <!-- > "<S3>" — DIAGNOSIS.md v<n> §S3 · at Gate C: > "<§8>" — SOLUTION_CONCEPT.md v<n> §8 -->

## §3 Boundary values
- Guardrails, what must not get worse (DIAGNOSIS §S3): pending Gate D
- LOCKED doctrines and Customer OS rules in force (concept §3 Doctrine fit + §L, as cited): pending Gate C
- Non-goals (concept §7): pending Gate C
- Doctrine amendments pending (DX-DOCTRINE in §6): none
- Customer OS conflicts carried (OS-CONFLICT in §6): none

## §4 Stage plan and status
<!-- Consumes / Produces: from the running agent's stage table, with this run's exact paths -->
| Stage | Lane | Consumes | Produces | Status | Output path |
|---|---|---|---|---|---|
| C0 Intake | customer-conceptual-design-agent | | | DONE | MISSION_NOTEBOOK.md |
| C1 Diagnose | problem-diagnosis (A) + evidence lanes + critic | | | PENDING | |
| Gate D | decider (D0.2) | | | PENDING | §5 |
| C2 Persona | customer-persona-brief | | | PENDING | |
| C3 System design — two concepts | problem-diagnosis (B) via two-concepts.md + customer-system-design-lens + customer-wioms-way (per concept) + customer-jtbd-proof + customer-leading-metric-proof + customer-concept-gap-finder (cold) + critic | | | PENDING | |
| C4 Concept board | customer-concept-board | | | PENDING | |
| Gate C | decider (D0.2) | | | PENDING | §5 |
| C5 Hand-off | customer-conceptual-design-agent | | | PENDING | §7 |
<!-- I0 appends rows I0–I3, the two I3→I4 checkpoints, I4–I6, Gate L, I7–I10, Gate V, I11, I12 from implementation-design-agent's table, statuses per §3; on-demand lanes get a row where they run -->

## §5 Gate log (append-only)
- <YYYY-MM-DD HH:MM> · STARTED by customer-conceptual-design-agent — run dir <path>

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
Target app and scope rule (concept §12): > "<quote>"
Surfaces touched: screens <y/n> · chat states <y/n> · money ask <y/n> · model teaching <y/n> · out-of-app messages <y/n>   <!-- sets the I3→I4 checkpoint and belief-gate conditions; revisited at I0 -->
I-stages: run <IDs> · skip <ID — rule> · on-demand lanes <lane — why> (concept §12)
Persona check points: PERSONA_BRIEF §2 moment > "<quote>" · §5 fears > "<quote>"
Belief intent (O-MODEL-TEACHING / O-EARLY-WORDING, if raised): > "<what the customer must come to believe — intent, no strings>"
Open flags carried: <§6 IDs, state CARRIED>
-->

## §8 Evidence and decisions index
| Ref | One line | Verbatim words / detail in |
|---|---|---|

## §9 Work completed
| Stage | File | Version / time |
|---|---|---|

## §10 Learning
<!-- - <YYYY-MM-DD HH:MM> · <what the run taught about the builder> → proposal for <bank | doctrine | lane owner | Boundary Map> -->
```

## Hard rules

- **N1.** One notebook per run; one writer at a time, named in the header.
- **N2.** Quote confirmed content, never paraphrase; the stage file wins. Hindi is never translated to shorten a line.
- **N3.** Gate log append-only, clock-stamped, written as events happen.
- **N4.** Nothing silently dropped: every flag enters §6, no row deleted, every state change cites its source.
- **N5.** Plans, gates, ledger and quotes only, no design content; §10 proposals never applied mid-run (bank: problem-diagnosis R3).
- **N6.** A checkpoint recorded `N/A` must quote the trigger it is denying (§3). design-qa verifies it at I10.
- **N7.** v1.0 DRAFT: changes are proposed in §10 and made only on Ashish Agrawal's lock.
