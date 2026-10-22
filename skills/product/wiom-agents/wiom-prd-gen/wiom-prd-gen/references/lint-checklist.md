# Lint Checklist — quality gate for a Wiom PRD (Template v6)

Run every check. **Structural checks** (L1–L17) are mechanical: verify by searching and cross-referencing, not by impression. **Judgement checks** (J1–J7) need reading and reasoning. The AC checks are the deepest part: the ACs are the final check for code built from this PRD, so an AC gap is a hole in the definition of done.

Run the script first — `python3 -I <this skill's folder>/scripts/check_prd.py …` (SKILL.md, "The check script") — and paste its summary into the report. Each script check (S1–S17) names the lint check it serves, and each lint check below names the script checks that do its mechanical part. Where no code runner exists, run the same checks by hand, say so in the report, and treat it as a warning at finalise. When phased, run the structural checks on the master and on each phase PRD, and L15 on the set.

## Report format

Open with the verdict: **Ready for sign-off** / **Not ready — N errors, M warnings**. Then the script summary, then:

| # | Check | Severity | Location | Issue | Suggested fix |
|---|---|---|---|---|---|

When §5 holds a state diagram, add the full state × trigger grid (L6) after the findings table.

Severity: **error** (blocks sign-off) · **warning** (fix or consciously override) · **info**. Fix mechanical findings directly where the correction is clear; put judgement findings to the PM as questions with tradeoffs. Re-run until clean or overridden.

## Structural checks

- **L1 — Template adherence.** All Template v6 sections present, in order (§1 Terminology Used first), with its table shapes — plus the appendix sections (`## AI-generated content for review`, `## Not asked`, `## Overrides`) where a working draft requires them, in that order. §7 Phases & test plan is present only when phased, in the master and P1. No Impacted Systems section, no System Capabilities section, and no notes or log section inside a PRD. The Read with, Designs and Phase header rows are allowed. Phase PRDs follow the P1 or Pk shape. Any other heading, paragraph or block Template v6 does not define is a violation: record it in `## Overrides` or remove it. §5 holds exactly one diagram and no state table (see L6). No 📋 or ✏️ content left in the output. Script S16 checks the section order, §7, leftover 📋 or ✏️, and that the rule and AC tables can be read (a §3 with no readable rule row or AC row is an error).
- **L2 — Marker discipline.** The marker is a **literal string match**: `⚠️ *AI GENERATED — review*`, exact and unmodified — a marker with a qualifier inside it is a missing marker. Every marker has a row in `## AI-generated content for review`, and every row has a marker; a decision used in N places has N markers and one row. Every `[TBD — not asked]` has a `## Not asked` row, and every such row has its `[TBD — not asked]`. A marker and a `[TBD — not asked]` never share a cell. All of this applies to every phase PRD. The engineering note and the change log carry no markers. Script S14 counts markers against AI-generated rows and `[TBD — not asked]` against Not-asked rows, flags near-miss marker strings ("AI-GENERATED", "AI generated - review"), flags a marker and a TBD in one cell, and (with `--note` / `--changelog`) finds markers in those files; it cannot tell which row a marker belongs to, so match them by reading. At sign-off: zero markers, both sections removed (S14 with `--final`), and `AI GENERATED`, `⚠️`, `[CLARIFY`, `OPEN` and `TBD` appear nowhere (S12 with `--final`).
- **L3 — ID integrity.** IDs unique; every cited G/B/R/T/C/AC id exists; every `Rn MUST NOT (i)` citation resolves to a numbered item. Story ACs use `AC-Rn-m` and sit in their story's block, under the Rn heading. Cross-cutting ACs use only the fixed prefixes (AC-WF · AC-FAIL · AC-REG · AC-GRD · AC-BV · AC-RACE · AC-DUP · AC-CFG) — no invented groups. Every AC's Status is Settled or OPEN. In a phased set, every cited ID resolves somewhere in the set, and IDs match the master. No text anywhere cites a removed AC (script S1–S3; prefixes, place under Rn and Status: S15).
- **L4 — Guardrail traceability.** Every guardrail anchors at least one rule and one AC, and those ACs cite the Gn back. Anchored ACs may be rule-level; J5 judges whether they cover every path. A guardrail that anchors no rule means an obligation has no story — error: write the rule. Zero-tolerance guardrails are marked and each has its own AC-GRD. Phased: for each phase that holds an obligation of an anchored rule, at least one AC in that phase cites the Gn (script S5).
- **L5 — Obligation coverage.** Every lettered MUST and every MUST NOT item has at least one AC whose Verifies cites it (in any block). Phased: at least one such AC in the obligation's own phase. More than one AC on an obligation, none of which is a named branch or keep-list case: info (over-coverage) — resolve it in the duplicate pass (script S4).
- **L6 — Behaviour diagram.** §5 opens with the lifecycle-test line and holds one diagram of the kind the test decides; a separate state table is an error.
  - *Lifecycle test* (rules in template §5, "Which diagram"). A state diagram where the test fails — or with fewer than two real states, or no Tn edges — is a made-up lifecycle: error, replace it with a decision flowchart. A decision flowchart where the test passes is an error too.
  - *State diagram — lifecycle line.* It names the entity, what creates it, and the neighbouring lifecycles out of scope. Every state is defined in §1 or the global terminology files.
  - *State diagram — the grid.* Build the full state × trigger grid **in the lint report**: every state including end states, every trigger including timers and notifications. Account for each pair as one of:
    - an edge (Tn);
    - an exit to `[*]`;
    - a pair a cited Rn, `Rn MUST NOT`, Gn or Bn rules out — check the citation really rules it out; one that does not is an error;
    - a Not-possible line.

    The PRD lists only Not-possible lines, under the fixed opening line (script S7 checks the line). A listed line that a rule already rules out: warning (cut it). A pair with none of these: error.
  - *State diagram — edges.* Every edge carries `Tn · trigger [check] / R-letters` (`[check]` left out only where there is none). Every cited R-letter exists. Every §3 obligation that names a Tn is cited by that edge and, where timed, cites its C-nn. Exits that leave this spec are edges to `[*]` labelled with the Bn they reach. No edge label contains `:`, `;` or `#` (S7). Edges leaving one state on the same trigger have checks that never overlap and leave no case out.
  - *State diagram — coverage.* Every Tn edge — and every trigger case covered only by a Not-possible line — is verified by at least one AC, in a §3 block or §4 (script S6). A state diagram needs at least two real states and at least one Tn edge.
  - *State diagram — phased.* Later-phase edges and side-effects carry their phase mark, and the diagram exists only in P1 and the master. A pair ruled out only by a later-phase rule is not ruled out in P1 (J7).
  - *Decision flowchart.* Every diamond has an edge for **every** outcome of its question; every route lands on an Rn or a Boundary exit (Bn); labels cite ids. A decision flowchart carries no Tn ids, and no Tn appears anywhere in the document (S6).
  - *Both.* Every precedence line has its AC-RACE. An undecided behaviour sits as an edge (state diagram) or diamond (flowchart) whose check is `[CLARIFY — …]`, plus an OPEN AC — a prose note is an error.
- **L7 — AC case coverage.** Each required case is verified by at least one AC, rule-level or group:
  1. the happy path end to end (in practice almost always an AC-WF, since rule-level ACs test one step);
  2. each unhappy journey the PM names;
  3. the customer-visible outcome at each §6 window's expiry;
  4. each Boundary item (Bn) — every Bn cited by at least one AC (script S5);
  5. each guardrail across the paths it can break on;
  6. where they apply: each limit's six edge cases — min, max, one below min, one above max, zero, empty — plus at the limit or instant and one past (AC-BV), each precedence line (AC-RACE), each repeatable trigger (AC-DUP), each Configurable customer-visible row's change **and** each range refusal and cross-parameter refusal (AC-CFG).

  Case 6 always gets its own AC (the keep-list). No empty group. A group AC that repeats a rule-level AC is a duplicate (L9).
- **L8 — Number discipline.** Every number lives once in §6; elsewhere numbers appear only as §6 references, concrete AC example data, or header dates. Every §6 row is Fixed or Configurable; a Configurable row without range, owner and a PM-stated reason is asking for more than needed — warning. Window-interaction notes present where windows nest. No setting, field or code name in a §6 row (script S9). Phased: each C-nn defined once, in the earliest phase that uses it.
- **L9 — AC quality and duplicates.** Run `ac-evaluation.md` on the full set. The lint cannot pass unless every AC scores Ready. Run the duplicate pass (`ac-evaluation.md` Part 2) on the full set; every script candidate pair (S10) is resolved — merged, pointed, or kept with a keep-list or branch reason. Existing-system ACs name exact facts in product words, and each has an observation-map row in the engineering note. ACs for new services stay in domain terms from §1 and the global terminology.
- **L10 — Terminology.** Check the whole document against the Wiom global terminology files read fresh in Step 0. Step 0 was a real read (not empty; title and version found) or the PM shared the file. Error: a synonym used in place of an official term; an official term redefined or renamed in §1; a coined term that clashes with an official one; a term listed in §1 that the global files already cover; a term used in a rule, AC or diagram that is defined neither in the global files, nor in §1, nor in a document listed as Required reading in the Read with row (the engineering note does not count; in a later phase PRD, P1 also counts). The header's Terminology source row records the date and the version of each file read in this session's Step 0 (or "shared by PM", the version and the date).
- **L11 — Engineering note.** Required when the PRD names an existing system in a rule, AC, Bn or diagram. Every such system has a note row with its role, reference, date and what the impact check found; every existing-system observation point in an AC has an observation-map row; the note gives no design instruction — a reference is a fact to test against; the header's Read with row names the note. No code, setting, field, path or endpoint name in any rule, AC or §6 row of the PRD (script S9 flags likely names; judge each hit; S13 with `--note`).
- **L12 — One definition per term in §1.** Each coined term defined once, and none clashes with an official term; sections use terms plainly without restating definitions; each Wiom term not in the global files has one line and no rule content. Where §1 has no terms, it carries the line "No terms beyond the Wiom global terminology."
- **L13 — Size.** Python `len()` characters per file (script S8). Above 25,000, or several teams with cross-dependencies: info — offer Step B. Above 30,000 for an unphased PRD or a phase PRD: warning — split, or record an override. The master of a phased set is exempt.
- **L14 — Header gate.** Owner, reviewer, consulted domains, version, status, sign-off and terminology source (dates and versions) present; sign-off state consistent with L2. Read with, Phase (phase PRDs) and Designs (if used) rows well formed. `[TBD — not asked]` in any header cell: warning on a Draft, error at finalise. Script S17 checks that each of those cells is there and filled, that the Terminology source names both files with a version each, and — with `--final` — that no `[placeholder]` brackets are left.
- **L15 — Phase set** (only when phased). Script S11 and S12, plus reading:
  - every AC in exactly one phase PRD; every AC and rule row identical to the master's;
  - each AC in the earliest phase where everything it checks exists;
  - rule letters split by phase, never reworded; a split rule's later blocks open "Rn, continued";
  - P1 holds all terms, all Bn, all guardrails, the full diagram with phase marks, all Not-possible and precedence lines, and §7 (S11 checks the Bn, guardrails, diagram and §7);
  - each Pk opens with Needs and a one-line objective, and names P1 in Read with;
  - cohort features (who else it can touch): each phase has an AC per system it touches proving outsiders see today's behaviour, and one whole-population regression AC exists;
  - no interim behaviour: no "until Phase N ships", "until P2", "interim" or "Final behaviour" text, and no OPEN AC that exists only to cover a gap between phases — error;
  - change log part B's AC-to-phase map matches the files.
- **L16 — Change log.** Present once the first draft was presented. Has part A, part B (if phased) and part C (if Step C ran). A's size table matches current counts (script S8 with `--changelog`). Every cut or merge since the last version is listed. No other notes or log file exists for this PRD.
- **L17 — Gaps closed** (finalise only). The latest Step C run covers the current version of every document; every finding has a kind and an outcome; no product decision is open.

## Judgement checks

- **J1 — Scenario sweep.** If §5 holds a state diagram, walk it as a machine: per state, what else can reach or leave it; per trigger, what if it fires twice, late, or at a boundary instant. If it holds a decision flowchart, sweep its triggers the same way. Any reachable, unwritten scenario is a finding. Spend real effort here.
- **J2 — Unbounded moments.** Every point where money is held, service is unclear, the customer waits uninformed, or a customer-facing message is due must sit inside a §6 window with a stated customer-visible outcome. **Both directions:** if switching something off has a window, switching it back on has one too, with its own failure envelope. Gaps *between* windows count — sequential windows as much as nested ones — and an interaction note that says "not applicable" for the pair that actually interacts is a warning, not a pass.
- **J3 — How-leakage.** For the new build: no schema, storage, retries, inter-system sequencing or class/table/widget names anywhere. No names of existing systems' code, fields, settings or endpoints in the PRD; those belong in the engineering note. Existing-system facts appear only as observation points named in product words, never as design instructions. Script S9 flags likely names; judge each hit.
- **J4 — Whole-set AC pass.** Part 2 of `ac-evaluation.md`: missing negative paths, missing edges, contradictions, unstated assumptions, out-of-scope tests. Propose the missing ACs; do not just note their absence.
- **J5 — Objective coherence.** §2 reads as a customer outcome with a real boundary; each guardrail holds against every path in §5, and where its anchors are rule-level ACs, check they cover every path where it could break — if not, add an AC-GRD. **Walk each guardrail against every engineering-note reference:** where the feature moves a fact another system reads (a date that drives a charge), test the guardrail at the extremes of the move, not only at rest — a reference the feature shifts can fire inside a guardrail's window. No business metrics or targets in the document; no rule merely restates a guardrail.
- **J6 — Plain writing and each row standing alone.** No attribute tables in §1 — entities are described in prose. The prose — in the PRD and in the engineering note — follows the writing rules in SKILL.md ("Write plainly"). And each row stands alone: flag chains of section pointers where plain words would do. Rewrite the worst offenders; do not just complain.
- **J7 — Phase safety** (only when phased). Walk P1's diagram with every later-phase edge and side-effect removed. Per state and trigger: is any user stranded (waiting with no outcome and no window), any record left wrong, or any pair possible that only a later-phase rule rules out? Each finding moves the guarding rule letter into P1, or goes to the PM — and a PM decision to keep it later is recorded in Overrides.

## Overrides

Where the PM consciously overrides a rule, move the finding from the report into the PRD's **`## Overrides`** section:

| Rule overridden | What was done instead | Rationale | Approved by |
|---|---|---|---|

The lint passes with recorded overrides; it fails silent violations. On re-lint, verify each override still matches the document — a drifted override is a fresh finding.
