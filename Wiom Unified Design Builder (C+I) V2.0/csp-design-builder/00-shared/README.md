# 00-shared — the layer both agents use

**Status:** v1.0 DRAFT — awaiting Ashish Agrawal's lock.

Everything here is called by **both** the Conceptual Design Agent (`01-conceptual-design-agent/`) and the Implementation Design Agent (`02-implementation-design-agent/`). Each item lives here once and is never copied into `01` or `02` (one home per item).

## The partition rule

An item is shared only when the V1.0 procedures of **both** agents call it. Being named in the Lane Map does not count. Otherwise it lives with the one agent that calls it. So persona-brief sits in `01`, although the persona canon it reads is shared. attention-agent, comms-agent, language-agent and measurement-agent sit in `02`. They are barred before `CONCEPT CONFIRMED`, so the concept reads their doctrines here, never the lanes. The design system, wiom-design-ui and wiom-motion are used only by the implementation agent, so they sit in `02`.

## What is here, and who calls it

| Item | Path | Conceptual agent | Implementation agent |
|---|---|---|---|
| code-truth-agent | `00-shared/agents/code-truth-agent.md` | C1 evidence; C3 existing capabilities, concept-check pre-fills | feasibility, real journey states, event truth (on demand in any I-stage) |
| wioms-way | `00-shared/agents/wioms-way.md` | C3 concept values verdict → `CONCEPT_VALUES_CHECK.md` | I9 values scorecard → `WIOMS_WAY_SCORECARD.md` |
| mission-notebook | `00-shared/skills/mission-notebook/SKILL.md` | C0 starts `MISSION_NOTEBOOK.md`; writes through C5 (§7 hand-off) | I0 reads §7; writes through Gate V |
| wiom-design-ux | `00-shared/skills/wiom-design-ux/` (UX philosophy, glossary, customer adoption doctrine, writing and design rules, workflow doctrine + inventory) | C2, C3 (read always: problem-diagnosis §7 step 1) | the I-lanes that load it (journey, hierarchy, copy, language, attention, comms, measurement, QA) |
| rulebook | `00-shared/rulebook/` (Boundary Map, org-context, personas, attention, escalation) | the org-context layer throughout (conceptual-design-agent §1); C2 persona canon; C3 boundary check (concept §L); §5 term shortcut: the two terminology files, flag-only | every lane launch: the Boundary Map + notebook §3; copy-agent and language-agent: `Wiom-Operational-Terminology.md` + `Wiom-System-Terminology.md`, flag-only; wioms-way at I9: `00-Wiom-Company-Context.md` (all: implementation-design-agent, "Launching lanes"); copy-agent also reads `csp-personas.md` (its own file) |

**Rulebook layout.** `README.md` (the Boundary Map) · `org-context/` (the Wiom company and OS context: a verified snapshot of `wiom-tech/wiom-builder-documents` `context/` at `df0c678a`, never edited here; provenance and re-sync in `00-shared/rulebook/org-context/SNAPSHOT.md`) · `wiom-context/personas/` · `attention/` · `escalation/`.

**Runtime isolation.** `~/.claude/agents/` and `~/.claude/skills/` hold the V.0 versions of code-truth-agent, wioms-way and wiom-design-ux under the same names. Launch the V1.0 files as general-purpose subagents (conceptual-design-agent §2 says how), and read the V1.0 copies.

## How the guide's three context layers map here

| Guide layer | Where it lives in V1.0 |
|---|---|
| 1. Shared Wiom context: belief, strategy, objectives, boundaries | Boundary Map Layer 1 (`00-shared/rulebook/README.md`): `00-shared/rulebook/org-context/organisation/` and `00-shared/rulebook/org-context/00-global-context/`, read in the order and precedence its `context-index.md` sets; plus the UX philosophy (`00-shared/skills/wiom-design-ux/SKILL.md`) |
| 2. Relevant system knowledge: customer, CSP, technician; OS rules; app architecture; code and data | Boundary Map Layer 2: `00-shared/rulebook/org-context/01-solution-context/` (Customer and CSP OS principles, personas, evidence) and `00-shared/rulebook/org-context/02-workflow-context/`; the personas, attention and escalation folders; the adoption doctrine, workflow doctrine and inventory, and glossary in `00-shared/skills/wiom-design-ux/`; code-truth-agent for what the code does |
| 3. The current stage guide | Not here. The stage guides are the two agents' procedures: `01-conceptual-design-agent/skills/conceptual-design-agent/SKILL.md` and `02-implementation-design-agent/skills/implementation-design-agent/SKILL.md` |
| "One mission notebook" | `00-shared/skills/mission-notebook/SKILL.md`, the one file that travels between the agents |

## How to change a shared item

1. **Find the owner and the lock in the item's own record**, never in this file. The Boundary Map quotes each rule source's status and lock line. Some sources are owned outside this folder. The living Google Docs stay the source of truth for their captures, `org-context/` belongs to the builder-documents context owners, the vendored design system belongs to its owner, and Product owns the belief-break list (UAF §22.1). Ashish Agrawal is the lock authority for design doctrine and for V1.0 itself.
2. **Do not edit carried doctrine in place.** Its owner changes it at the source. The copy here is then replaced whole (`org-context/`: re-sync per its `SNAPSHOT.md`).
3. **A shared change touches both agents.** Check both procedures, and every lane in `01` and `02` that cites the item. Search for the item's name.
4. **Log it** in the root `CHANGELOG.md`: what changed, who ruled, and when (`date "+%F %H:%M"`). If a rule source was added, changed or re-graded, update its Boundary Map row. The row quotes the new status; it never upgrades it.
5. **Never change a live run's rules mid-run.** A run proposes changes in notebook §10 Learning. For runs past the affected stage, mark stages STALE under mission-notebook §6. That section cites implementation-design-agent R5 and problem-diagnosis R11. A boundary the confirmed concept relied on (notebook §3) sends the run back through the conceptual agent's amendment entry (conceptual-design-agent §4).
