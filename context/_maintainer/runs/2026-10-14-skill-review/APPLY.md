# Applying the proposal (owner, 2026-10-14)

Owner approved bundles **A, B, C and D** of `PROPOSAL.md`, and decided: D1 **revise** netbox-recovery and
service-task-to-resolution; D2 the **2026-10-08 snapshot**; D3 code names of systems **may** go in the folder
terminology file's Identifier column. D4–D9 go as recommended (stated below). Detail for every change is in
`review-coherence.md` (C1–C29) and `review-lessons.md` (P1–P15); read the items your part names.

Skill: `/Users/dmw/Claude/wiom-builder-documents/skills/product/workflow-context/` (SKILL). Repo:
`/Users/dmw/Claude/wiom-builder-documents` (REPO).

## Decisions every part must apply identically (the contract)

1. **Issue status** (D5): exactly one of `confirmed` (both sides read in code), `suspected` (one side read, or
   reasoned), `needs data` (only a count or frequency settles its reach; never a production setting), `withdrawn`.
   Register heading layout: `### ISS-<PFX>-NN · <title> · <Severity> · <status> · step <NN-slug>`. A withdrawn issue
   keeps its id and severity; its heading ends `· withdrawn (<who> <date>: <reason>)`; no main file cites it.
2. **Citing issues in main files** (D4): Critical ids as design hazards in step §6 and core §7 (unchanged). Elsewhere
   in main files, any id may be cited **with its severity**: `ISS-BOOKING-70 (High)`.
3. **Code names** (D3): the folder terminology file's **Identifier** column may hold a service or repository name in
   backticks (e.g. `connection-validation-service`). Nowhere else in main files.
4. **code default** (D6): the value the service uses when no environment sets one: the in-repo base config's
   fallback (`${X:6}` → 6) where one exists, else the literal in the source. Profile files (`application-prod.*`,
   `-qa`) are production configuration (TEMPLATE rule (4)). Where the two differ, the folder states the fallback and
   the builder notes record the literal. Written in backticks: `code default`.
5. **Main path** (D7): where a remote flag or experiment picks the path, the code default's path is the main path;
   the others are business branches of the same decision point. If that looks wrong, it is an owner question.
6. **Live** (P2): "a caller or sender exists in the code read at the pinned refs"; whether it runs in production is
   out of scope.
7. **Shared words** (D8): a word two folders use has **one home**: the upstream folder by the core §8 hand-off
   direction. The other folder's terminology row says "see `<folder>` terminology" instead of a definition.
8. **Sweep mode** (C24/P3): the mode's name is **sweep**. Its home is `MODES.md#sweep` (part 1); its prompt is
   `prompts/sweep.md` (part 3). Folders record `Terminology: v0.7` (the global version they were checked against) in
   `provenance.md`; the lint warns when the global files' version is newer.
9. **Cross-folder check** (C25/P4): script `scripts/lint-terms.py <04-workflow-context dir>` (part 2) with error tags
   `TERMSPLIT` (one backticked identifier given different plain names in two folder terminology files) and `LEGACY`
   (a "legacy … service/registry/portal" phrase System Terminology §9 doesn't name), and review tag `TERMDUP` (one
   plain name defined in two folders, unless one row links to the other). Prompt `prompts/cross-folder-checker.md`
   (part 3). SKILL.md step 6b points at both (part 1).
10. **Duration units** (P7): script `scripts/duration-bindings.py <src dir>` (part 2): lists `Duration` bindings with
    no unit whose config value or fallback is a bare number (read as milliseconds). Rule text (part 3): WRITING-RULES
    "give every value its source and its unit as the binding code reads it". SKILL.md step 2 runs the script and
    feeds its list to the author's hints (part 1).
11. **Lint output** (P10/C14): default prints errors plus one count line per review tag; `--review` prints review
    lines; `--since <git ref>` limits review lines to lines changed since that ref; `--require-inventory` makes a
    missing `_maintainer/interfaces/` an error. Prompts say "run the lint with `--review --since <base>` once at the
    end and fix review lines in text you wrote".
12. **Rulings ledger** (P5): `REPO/context/_maintainer/RULINGS.md` (part 4). Author and sweep prompts list it in
    "Read first" (part 3).
13. **Owner questions** (P8): format: what the customer, CSP or staff member sees today (no identifiers); what is
    unclear; options with what each changes and in which folders; recommendation; blocking or not; code names only in
    a closing parenthesis. Home: SKILL.md (part 1); prompts ask authors to "say what the actor sees" (part 3).
14. **Snapshots** (C27): `~/Claude/.workflow-context-runs/<date>/src/` with `repos.txt`; recorded in provenance with
    the skill's commit sha (P13).
15. **Allowed `_maintainer/` entries** (P1.6): `issues-register.md`, `builder-notes.md`, `sources.md`,
    `provenance.md`, `interfaces/`, `notes/`, `leads/` (only if the folder already uses it, check). Anything else is a
    LAYOUT error.

## Parts and file ownership (edit only your files)

- **Part 1 (SKILL structure):** `SKILL.md`, new `MODES.md`, new `HISTORY.md`, new `prompts/PLACEHOLDERS.md`,
  `SPEC.md` → `_archive/SPEC-v5.md` (`git mv` is not allowed for you; use `mv`). Items: C17–C22, C26–C29 (SKILL.md
  parts), C9/C10 (SKILL.md side), C24 (MODES.md#sweep), P1.1–P1.5 (revise rule for folders built before the current
  skill, in MODES.md), P8, P13, P14, P15, contract 5, 8–10, 13, 14.
- **Part 2 (scripts):** `scripts/lint-folder.sh`, `scripts/interfaces.py`, new `scripts/lint-terms.py`, new
  `scripts/duration-bindings.py`. Items: C1 (interfaces.py), C3/D3, C4, C13, C14, C15, C16, C28 (interfaces.py), P2
  (PRODCONFIG), P6, P10, P11b/D4, P1.6, contract 1–3, 8 (version warning), 9–11, 15. Test both new scripts on the
  real folders and on `/Users/dmw/Claude/.workflow-context-runs/2026-10-08/src/` (GRACE_WINDOW and TAS
  OVERDUE_GRACE_HOURS must both be found).
- **Part 3 (rules and prompts):** `TEMPLATE.md`, `WRITING-RULES.md`, `RUBRIC.md`, `TERMINOLOGY-TEMPLATE.md`,
  `prompts/*.md` except `PLACEHOLDERS.md`, new `prompts/sweep.md`, new `prompts/cross-folder-checker.md`, and
  `REPO/context/04-workflow-context/USING-WORKFLOW-CONTEXT.md`. Items: C1 (prompt), C2, C3/D3, C4, C5, C6, C7/D5,
  C8/D6, C9/C10 (TEMPLATE/RUBRIC side), C11, C12, C13 (TEMPLATE checklist), C14 (prompt wording), C16 (template
  section for workflow codes), C18 (anecdotes in prompts, TEMPLATE, RUBRIC), C23, C24 (`sweep.md`), C25, C29
  (author.md, "lead"), P2, P7 (rule text), P11, P12, contract 1–8, 10–13. Base `sweep.md` on
  `REPO/context/_maintainer/runs/2026-10-13-terminology-pass/prompts/common.md` and the two `rulings-*.md`.
- **Part 4 (rulings ledger):** new `REPO/context/_maintainer/RULINGS.md` only. Seed from
  `runs/2026-10-13-terminology-pass/conflicts.md` (rulings that are not terms), `runs/2026-10-09-skill-evolution/`
  (`owner-questions.md` R1–R10, the scope rulings in `RUN.md`), `TERMINOLOGY-REVIEW.md` (non-term rulings only), and
  this file's D1–D9. One row per ruling: `Id | Date | Ruling (one line) | Scope | Applied in`. Term rulings are not
  repeated: one line pointing at the global terminology files.

## Rules for every part
- No git commands that change anything; the orchestrator commits. No helper agents.
- Keep each rule in one home (the duplication table in `review-coherence.md` §F); elsewhere point to it.
- Plain English, short sentences. Don't add dated anecdotes; a one-clause reason is fine.
- Reply in under 200 words: files changed with words before → after, items done, items skipped and why, anything
  the other parts must know.
