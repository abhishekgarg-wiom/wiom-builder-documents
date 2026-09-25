# Lint Checklist — quality gate for a Wiom PRD (Template v5)

Run every check. **Structural checks** (L1–L14) are mechanical: verify by searching and cross-referencing, not by impression. **Judgement checks** (J1–J6) need reading and reasoning. The AC checks are the deepest part: the ACs are the final check for code built from this PRD, so an AC gap is a hole in the definition of done.

## Report format

Open with the verdict: **Ready for sign-off** / **Not ready — N errors, M warnings**. Then:

| # | Check | Severity | Location | Issue | Suggested fix |
|---|---|---|---|---|---|

Severity: **error** (blocks sign-off) · **warning** (fix or consciously override) · **info**. Fix mechanical findings directly where the correction is clear; put judgement findings to the PM as questions with tradeoffs. Re-run until clean or overridden.

## Structural checks

- **L1 — Template adherence.** All Template v5 sections present, in order (§1 Terminology Used first), with its table shapes — plus the appendix sections (`## AI-generated content for review`, `## Not asked`, `## Overrides`) where a working draft requires them. Any heading, paragraph or block Template v5 does not define is a violation: record it in `## Overrides` or remove it. §5 holds exactly one diagram and no state table (see L6). No 📋 or ✏️ content left in the output.
- **L2 — Marker discipline.** The marker is a **literal string match**: `⚠️ *AI GENERATED — review*`, exact and unmodified — a marker with a qualifier inside it is a missing marker. Every marker has a row in `## AI-generated content for review`, and vice versa; a decision used in N places has N markers and one row. Every `[TBD — not asked]` has a `## Not asked` row, and vice versa. At sign-off: zero markers, both sections removed, and searches for `AI GENERATED`, `⚠️`, `[CLARIFY`, `OPEN` and `TBD` return nothing.
- **L3 — ID integrity.** IDs unique; every cited G/R/T/C/AC id exists. Story ACs use `AC-Rn-m` and sit in their story's block. Cross-cutting ACs use only the fixed prefixes (AC-WF · AC-FAIL · AC-REG · AC-GRD · AC-BV · AC-RACE · AC-DUP · AC-CFG) — no invented groups.
- **L4 — Guardrail traceability.** Every guardrail anchors at least one rule and one AC, and those ACs cite the Gn back. A guardrail that anchors no rule means an obligation has no story — error: write the rule. Zero-tolerance guardrails are marked.
- **L5 — Obligation coverage.** Every MUST and MUST NOT obligation — counting each lettered sub-obligation — has at least one AC in its story block.
- **L6 — Behaviour diagram.** §5 opens with the lifecycle-test line and holds one diagram of the kind the test decides; a separate state table is an error.
  - *Lifecycle test.* A state diagram requires all three answers yes (persists · two or more named statuses someone acts on · moved later) and statuses not owned by an existing system this feature leaves unchanged. A state diagram without that — or with fewer than two real states, or no Tn edges — is fabricated structure: error, replace it with a decision flowchart. A decision flowchart where the test passes is an error too.
  - *State diagram.* A lifecycle line names the entity, what creates it, and the neighbouring lifecycles out of scope. Every state is defined in §1 or the global terminology files. Build the full state × trigger matrix — every state including terminals, every trigger including timers and notifications — and confirm each pair has an edge or a line under **Not possible from here**. Every edge carries `Tn · trigger [check] / R-letters` (`[check]` omitted only where there is none); every cited R-letter exists; every §3 obligation that names a Tn is cited by that edge and, where timed, cites its C-nn. Exits that leave this spec are edges to `[*]` labelled with the §2 Boundary they reach. No edge label contains `:`, `;` or `#`. Edges leaving one state on the same trigger have mutually exclusive checks that together cover every case. Every Tn edge — and every trigger case covered only by a Not-possible line — is verified by at least one AC (§3 block or §4). A state diagram needs at least two real states and at least one Tn edge.
  - *Decision flowchart.* Every diamond has an edge for **every** outcome of its question; every route lands on an Rn or a Boundary exit; labels cite ids. A decision flowchart carries no Tn ids, and no Tn appears anywhere in the document.
  - *Both.* Every precedence line has its AC-RACE. An undecided behaviour sits as an edge (state diagram) or diamond (flowchart) whose check is `[CLARIFY — …]`, plus an OPEN AC — a prose note is an error.
- **L7 — AC group coverage.** AC-WF, AC-FAIL, AC-REG and AC-GRD groups exist and are non-empty. AC-BV, AC-RACE, AC-DUP, AC-CFG exist wherever their trigger does: a limit, a precedence line, a repeatable trigger, a Configurable customer-visible row.
- **L8 — Number discipline.** Every number lives once in §6; elsewhere numbers appear only as §6 references, concrete AC example data, or header dates. Every §6 row is Fixed or Configurable; a Configurable row without range, owner and a PM-stated reason is over-specification — warning. Window-interaction notes present where windows nest.
- **L9 — AC quality.** Run `ac-evaluation.md` on the full set. The lint cannot pass unless every AC scores Ready. Also check grounding: ACs with field-level assertions trace to a §7 reference; ACs for new services stay in domain terms from §1 and the global terminology.
- **L10 — Terminology.** Check the whole document against the Wiom global terminology files read fresh in Step 0. Error: a synonym used in place of an official term; an official term redefined or renamed in §1; a coined term that clashes with an official one; a term listed in §1 that the global files already cover. The header's Terminology source row records the date each file was read in this session's Step 0 (or "shared by PM" and the date).
- **L11 — Impacted systems.** Every §7 row states the impact, the reference, and what was checked. Every field-level AC assertion traces to a §7 row. No §7 row issues design instructions to another system — a reference is a fact to test against.
- **L12 — Terminology Used canon.** Each coined term defined once, and none clashes with an official term; sections use terms plainly without restating definitions; every §7 system the global files do not cover has a one-line scope in §1. Where §1 has no terms, it carries the line "No terms beyond the Wiom global terminology."
- **L13 — Capability rollup.** §8 adds no obligation not already anchored; Needed-by cells point only at existing ids.
- **L14 — Header gate.** Owner, reviewer, consulted domains, version, status, sign-off and terminology source present; sign-off state consistent with L2. `[TBD — not asked]` in any header cell: warning on a Draft, error at finalise.

## Judgement checks

- **J1 — Scenario sweep.** If §5 holds a state diagram, walk it as a machine: per state, what else can reach or leave it; per trigger, what if it fires twice, late, or at a boundary instant. If it holds a decision flowchart, sweep its triggers the same way. Any reachable, unwritten scenario is a finding. Spend real effort here.
- **J2 — Unbounded moments.** Every point where money is held, service is unclear, the customer waits uninformed, or a customer-facing message is due must sit inside a §6 window with a stated customer-visible outcome. **Both directions:** if switching something off has a window, switching it back on has one too, with its own failure envelope. Gaps *between* windows count — sequential windows as much as nested ones — and an interaction note that says "not applicable" for the pair that actually interacts is a warning, not a pass.
- **J3 — How-leakage.** For the new build: no schema, storage, retries, inter-system sequencing or class/table/widget names anywhere. Existing-system references are allowed only as §7-grounded observation points, never as design instructions.
- **J4 — Set-level AC pass.** Part 2 of `ac-evaluation.md`: missing negative paths, missing edges, contradictions, unstated assumptions, scope leak. Propose the missing ACs; do not just note their absence.
- **J5 — Objective coherence.** §2 reads as a customer outcome with a real boundary; each guardrail holds against every path in §5. **Walk each guardrail against every §7 reference:** where the feature moves a fact another system reads (a date that drives a charge), test the guardrail at the extremes of the move, not only at rest — a reference the feature shifts can fire inside a guardrail's window. No business metrics or targets in the document; no rule merely restates a guardrail.
- **J6 — Plain writing and self-containment.** No attribute tables in §1 — entities are described in prose. The prose follows the writing rules: no word you would not see in ordinary professional writing; no long word where a short one does; every cuttable word cut; active voice; no foreign, scientific or jargon term with an everyday equivalent — broken only to avoid saying something unclear. And each row stands alone: flag chains of section pointers where plain words would do. Rewrite the worst offenders; do not just complain.

## Overrides

Where the PM consciously overrides a rule, move the finding from the report into the PRD's **`## Overrides`** section:

| Rule overridden | What was done instead | Rationale | Approved by |
|---|---|---|---|

The lint passes with recorded overrides; it fails silent violations. On re-lint, verify each override still matches the document — a drifted override is a fresh finding.
