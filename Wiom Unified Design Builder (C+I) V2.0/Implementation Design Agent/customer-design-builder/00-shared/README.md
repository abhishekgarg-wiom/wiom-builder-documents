# 00-shared — the layer both agents use

**Status:** v1.0 DRAFT — awaiting Ashish Agrawal's lock. Written 2026-10-14.

Everything here is called by **both** the Conceptual Design Agent (`01-conceptual-design-agent/`) and the Implementation Design Agent (`02-implementation-design-agent/`). Each item lives here once and is never copied into `01` or `02` (one home per item).

## The partition rule

An item is shared only when the V1.0 procedures of **both** agents call it. Being named in the Lane Map does not count. Otherwise it lives with the one agent that calls it. So:

- `customer-persona-brief` sits in `01`, although the persona canon it reads is vendored beside it;
- `customer-insight-agent` and `customer-copy-audit-agent` sit in `01` — both are evidence lanes for the diagnosis;
- `customer-attention-agent`, `customer-comms-agent`, `customer-language-agent`, `customer-measurement-agent` and **the three customer lanes** (`payment-flows`, `recharge-understanding`, `belief-stabilization`) sit in `02`. They are barred before `CONCEPT CONFIRMED`, so the concept reads their **doctrines** here, never the lanes (`_build/DECISIONS.md` decision 14);
- `wiom-motion` and the DS pointer are used only by the implementation agent, so they sit in `02`.

## What is here, and who calls it

| Item | Path | Conceptual agent | Implementation agent |
|---|---|---|---|
| customer-code-truth-agent | `00-shared/agents/customer-code-truth-agent.md` | C1 evidence; C3 existing capabilities, concept-check pre-fills | feasibility, real chat states, event truth (on demand in any I-stage) |
| customer-wioms-way | `00-shared/agents/customer-wioms-way.md` | C3 concept values verdict → `CONCEPT_VALUES_CHECK.md` | I9 values scorecard → `WIOMS_WAY_SCORECARD.md`; W-10 gates ship |
| mission-notebook | `00-shared/skills/mission-notebook/SKILL.md` | C0 starts `MISSION_NOTEBOOK.md`; writes through C5 (§7 hand-off) | I0 reads §7; writes through Gate V |
| wiom-customer-ux | `00-shared/skills/wiom-customer-ux/` — the adoption doctrine (governing), UX philosophy, glossary + overlay proposal, chat copy guidelines, recharge belief model, writing playbook, design rules, workflow inventory + funnel doctrine | C2, C3 (the adoption doctrine on **every** run) | the I-lanes that load it (journey, hierarchy, ui-elements, copy, language, attention, comms, measurement, belief-stabilization, QA) |
| rulebook | `00-shared/rulebook/` — the Customer Boundary Map (`README.md`), `org-context/` (snapshot), `doctrines/` (this builder's four + the shared-locked pointer list) | the org-context layer throughout; C3 boundary check (concept §L), incl. the Customer OS gate; §5 term shortcut: the two terminology files, flag-only | every lane launch: the Boundary Map + notebook §3; language/copy/copy-audit: the terminology files, flag-only; wioms-way at I9: `00-Wiom-Company-Context.md` |

**Rulebook layout.** `README.md` (the Customer Boundary Map) · `org-context/` (the Wiom company, OS and workflow context — a verified snapshot of `wiom-tech/wiom-builder-documents` `context/` @ `f619a9f`, never edited here; provenance and re-sync in `org-context/SNAPSHOT.md`) · `doctrines/` (Payment Flows, Recharge Belief, Belief Stabilization, Customer Attention — all v0.1 DRAFT — plus `SHARED_LOCKED_DOCTRINES.md`).

**What the snapshot added that V.0 did not have.** V.0 reached the company context by pointer only. The snapshot brings in the **eight Customer OS specifications** (`org-context/02-os-context/02-customer-os/` — six LOCKED, Closure v3.0 and Recovery v3.0 headed DRAFT despite `locked` filenames), the **five code-read workflow models** (`org-context/04-workflow-context/`, with per-app interface readings citing the customer app's Kotlin `file:line`), the **tier table** that says how far each tier binds (owner ruling, 2026-10-13), and terminology at **v0.7**. That is the governance layer the customer builder was missing.

**Runtime isolation.** `~/.claude/agents/` and `~/.claude/skills/` hold V.0 versions of several lanes under the same names. Launch the V1.0 files as general-purpose subagents (conceptual-design-agent §2 says how), and read the V1.0 copies.

## How to change a shared item

1. **Find the owner and the lock in the item's own record**, never in this file. The Boundary Map quotes each rule source's status and lock line. Several sources are owned outside this folder: the living Google Docs are the source of truth for their captures; `org-context/` belongs to the builder-documents context owners, and its Customer OS specs to Satyam / Adit Goel; the Design System belongs to Abhishek Garg. Ashish Agrawal is the lock authority for design doctrine and for V1.0 itself.
2. **Do not edit carried or vendored canon in place.** Its owner changes it at the source, and the copy here is then replaced whole (`org-context/`: re-sync per its `SNAPSHOT.md`; vendored files: re-vendor per `_build/VENDORED.md`, then run `_build/check_vendored.sh`).
3. **A shared change touches both agents.** Check both procedures, and every lane in `01` and `02` that cites the item. Search for the item's name.
4. **Log it** in the root `CHANGELOG.md`: what changed, who ruled, and when (`date "+%F %H:%M"`). If a rule source was added, changed or re-graded, update its Boundary Map row. The row **quotes** the new status; it never upgrades it.
5. **Never change a live run's rules mid-run.** A run proposes changes in notebook §10 Learning. For runs past the affected stage, mark stages STALE (implementation-design-agent R5; problem-diagnosis R11). A boundary the confirmed concept relied on (notebook §3) sends the run back through the conceptual agent's amendment entry.
