# Note: improve the PRD workflow so PRDs pass engineering validation

28 Nov 2026 · For the PRD agent workflow thread (`revora-v3/`)

**Objective (confirmed by Dhruv, 28 Nov):** a PRD the Reviewer passes should pass engineering's validation first time.
**Measure:** zero Critical or High gaps when engineering runs its validation prompts on a Reviewer-passed PRD.

**Inputs.** Read these with this note, all in this folder:
- `01-standard-prd-checks.md`: 32 checks (PV-01 to PV-32) from engineering's prompts, each marked Covered, Partly or New against the Reviewer.
- `02-os-checks.md`: 12 OS checks (OS-01 to OS-12), compared with the CSP OS Governance Checker.
- `04-customer-os-copies-compared.md`: our Customer OS copy against engineering's.

Engineering's prompts: `prd-validation-prompt.md` (general) and `Customer-OS-PRD-Validation.md` (`pva-v3`, customers-os). Both were uploaded in the validation criteria thread.

Follow the usual update flow: archive first, edit `contracts.md`, then formats and `check_output.py` (with tests), then agent files, then `sync_copies.sh` and a PR. This note does not change any file.

## Changes, most important first

### 1. Add acceptance criteria to the PRD (fixes 11 checks)

Every v3 PRD fails engineering today: it has no acceptance criteria (AC), and engineering marks that Critical.

- **contracts.md:** add an AC ID (`AC1`, `AC2`, ...) to the ID list. Each AC belongs to one requirement.
- **formats/prd.md:** add `## Acceptance criteria`, table `| ID | Requirement | Given | When | Then |`. Update `check_output.py`: each requirement has at least one AC; each AC names a requirement that exists. Add tests.
- **Guide `specify` skill:** write AC with the owner, for each requirement. Cover: one AC when each rule holds and one when it is broken; each limit at the edge and just past it; each row of `## Failure behaviour`.
- **Reviewer `prd-review`:** add an AC check (or widen clarity) for PV-11 to PV-21. An AC is testable (starting state, action, result you can see), specific (exact values, messages, times), correct (agrees with its requirement, rules and decisions), one behaviour, and traced. Coverage both ways: every requirement has an AC; no AC asks for behaviour no story or requirement holds.
- **Spec Writer:** build test cases from the PRD's AC instead of from requirements alone. The handoff check then traces TC to AC.

### 2. Add flows to the PRD (fixes 5 checks)

Engineering checks flows and diagrams in full on every run (PV-22 to PV-26).

- **formats/prd.md:** add `## Flows`. A flow needs a Mermaid diagram (or a numbered list detailed enough) when it has 3 or more steps or branches, more than one actor or system, a status change, a timer or retry, data moving between systems, or rules on combined conditions.
- **Guide `specify`:** draw each such flow from what the owner said. Mark guesses with the usual marker.
- **Reviewer:** check the diagram matches the text; every status change has a trigger; every timer has a start and an end; every path ends in a named end state (Critical if money or a device has none); failure paths are shown; each branch has an AC.

### 3. Tighten the Reviewer's existing checks (fixes about 10 Partly checks)

Small edits to `prd-review/SKILL.md`:

| Add | Check | Where |
| --- | --- | --- |
| A pairwise conflict pass: AC against AC, story against AC, story against itself, any section against another | PV-10 | clarity, or a new "consistency" check |
| A list of every value, unit, role and status with every place it appears; flag any that differ | PV-07 | clarity |
| "etc." and "as needed" in the vague-word list | PV-06 | clarity |
| Edge cases missing from the persona sweep: timeouts, offline, payment failure and refund, partner outage, empty, first-time and at-limit states | PV-27 | 1b |
| An engineering question that leaves an outcome unstated stays a product blocker ("tech will design it" closes nothing) | PV-08 | 1b sort table |
| Decisions in gate comments or owner replies, not only the decisions log, must be in the requirements | PV-04 | 1b |
| Old app and firmware versions still in use have a stated behaviour | PV-28 | what else could break |
| Every code or short name is defined | PV-09 | clarity |
| Read `## Rollout`, `## Data changes`, `## Engineering view` for non-functional needs, migration and owners (suggestions only) | PV-29 to PV-31 | new light check, or what else could break |
| Tag suggestions that need a named person's decision before coding as "decide before build", with owner and date | PV-32 | findings table |

### 4. Change how the Reviewer judges and writes findings

- **Search before saying "missing"** (J2). Search the PRD for the term and synonyms; quote the closest text and say why it falls short.
- **Add two fields to each finding** (J5): "Why it matters" and a decision question ("Option A or Option B?"). Today a finding says only what a fix must achieve. Needs a column change in `formats/prd-review.md` and the check script.
- **Label behaviour blockers.** Engineering blocks only on behaviour gaps (would a builder guess or build the wrong thing?). v3 also blocks on measures, markers and traces. Keep v3's rules, but tag each blocker `behaviour` or `process`, so a Reviewer-passed PRD and engineering's result can be compared.
- **Severity map**, for comparing results: engineering Critical and High = v3 blocker; Medium and Low = v3 suggestion.

### 5. Fix the Customer OS source (OS Review)

- **No agent checks the Customer OS.** The OS Governance Checker reads only CSP OS files. Build a Customer OS Checker from the CSP one and run it for customer-side PRDs.
- **Use engineering's copy.** Our `context/02-os-context/02-customer-os/` holds June 2026 files; engineering reads `customers-os/os-specs/` (rulings to 28 Nov). State models differ in B2I, Customer Management, Continuity, Closure and RS. Our agents also never see engineering's invariants (INV-01 to INV-19) or approved exceptions. See `04-customer-os-copies-compared.md`. Needs the `context/` owner's approval (tier 02).
- **Add to OS Review** (both Checkers): record the OS version used (OS-01); check AC against the OS (OS-10); flag non-OS terms in the PRD (OS-08); test for a rebuilt capability, not only a second source of truth (OS-07); grade each finding so the Guide knows what blocks (OS-09 mapping).

## Not worth changing

- Stable gap IDs across runs. v3 matches by content; fine unless engineering reads Reviewer output directly.
- Engineering's run mechanics: Todo gate, fingerprint skip, git commits, Linear moves. Revora covers these.

## How to test the result

Take two or three PRDs the updated workflow produces. Run engineering's two prompts on them unchanged. The change worked if neither prompt returns a Critical or High gap. Any gap they do return is a check the Reviewer still lacks: add it to `01-standard-prd-checks.md` and the skill.
