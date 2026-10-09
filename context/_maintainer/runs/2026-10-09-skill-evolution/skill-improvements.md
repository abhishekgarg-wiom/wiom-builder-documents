# Skill improvements applied in this run

Continues `../2026-10-08-three-workflows/skill-improvements.md` (S1–S11). Each row comes from `diagnosis/PROPOSAL.md`
(row id in brackets), approved by the owner on 2026-10-09. Applied to `skills/product/workflow-context/` on
2026-10-09.

| # | Proposal row | Change | Files | Status |
|---|---|---|---|---|
| S12 | A1 | `scripts/interfaces.py`: lists candidate screens, sheets, dialogs, label files, experiment assignment, Wiom Hub menu entries and pages, and server presenters holding the workflow's seeds | new script; SKILL.md files table, step 3b | applied |
| S13 | A2 | New role, interface reader (Sonnet), one per interface, writes pointer rows to `_maintainer/interfaces/<interface>.md`; the author opens the lines behind every row it uses. Named "interface", not "surface", to keep WRITING-RULES' folder terms | new `prompts/interface-reader.md`; SKILL.md roles table, step 3b; TEMPLATE.md layout and _maintainer; WRITING-RULES folder terms | applied |
| S14 | A3 | The inventory is closed: the author ends every row as `action: <Interface: action>` or `not design-level: <reason>`; lint `INVENTORY:`. Replaces author.md's "put the interface list in your reply" | author.md; TEMPLATE.md (01-actions, checklist); lint-folder.sh | applied |
| S15 | A4 | The scout hands over leads: conclusions marked unverified; the author re-derives them | SKILL.md step 2.5 | applied |
| S16 | B1 | Wiring rule: every trigger, guard, transition and field names its live sender or caller and its reader | author.md; checker.md item 2; WRITING-RULES rule 12; TEMPLATE.md sources and checklist | applied |
| S17 | B2 (with B3) | Strong claims cover the whole state space: handler × state tables; every sub-status of an outcome a payout reads; negatives name the inventory rows searched or are UNKNOWN | author.md; author-fix.md; checker.md item 2; WRITING-RULES rule 6 | applied |
| S18 | C1 | Exclusions reconciled with the promise check everywhere: messages saying what the system did or will do, what an actor is told on failure and who holds the case, and races that drop or corrupt a record stay in | TEMPLATE.md inclusion table; WRITING-RULES rule 9 and folder terms; RUBRIC.md attribution; author.md; checker.md items 8–9 | applied |
| S19 | C2 | Helpers: at most two, sliced by end-to-end flow, writing `_maintainer/notes/<flow>.md` pointer notes; no nesting; replies not pasted; a refused spawn stops the slice (F2) | author.md; TEMPLATE.md layout | applied |
| S20 | C3 | The author resolves its "least sure" list in code before replying, or leaves UNKNOWN naming the file | author.md | applied |
| S21 | C4 | Lint `ONEHOME:`: a ₹ figure in the core (outside §8 hand-offs) must also be in a step, actions or lifecycles file | lint-folder.sh | applied |
| S22 | C5 | Terminology file gains "Owner-ruled terms" (term, meaning, never use it for) | TERMINOLOGY-TEMPLATE.md | applied |
| S23 | D1 | A lead is a lead: fix prompts never say "settle"; fixers state the claim, re-derive both sides of any boundary, fix every sentence carrying it, rewrite absolutes scoped; replies list the code read per lead | author-fix.md; SKILL.md step 6 | applied |
| S24 | D2 | The orchestrator re-reads every changed claim behind a critical or major lead, both sides (replaces the dropped fix-reviewer role) | SKILL.md check 6 | applied |
| S25 | D3 | Resumed author for narrow passes; fresh author for a sweep, a revise, or after several passes | author-fix.md; SKILL.md roles table | applied |
| S26 | E1, E2 | The checker audits the interface inventory against the code tree, applies wiring and state-space checks, follows defects to the records they change, lists the app files it opened; no claim-list helpers | checker.md items 2, 4, 8 and output | applied |
| S27 | F1, F2 | Agent budget (20 per session; keep about 12 running; authors run at most two helpers; helpers none); refused or failed spawns are relaunched, never covered by a quick pass | SKILL.md "Agent budget", check 7; author.md | applied |
| S28 | F3 | Cross-folder check (step 6b) runs before round 1 | SKILL.md steps 6 and "Several folders at once" | applied |
| S29 | F4 | Lessons corrected: "state lists held; wiring and interfaces did not", with this run's diagnosis | SKILL.md Lessons | applied |
| S30 | G1, G2, G3 | Critical means a design hazard; major needs a counterfactual; an inference against UNKNOWN is not a lead; sibling-folder facts don't count against the folder | RUBRIC.md; grader.md | applied |
| S31 | G4 | Regression problems from round 2; a folder is PASSED after two passing rounds; stop rule replaced (two rounds failing only on interfaces missing from the inventory → inventory pass) | RUBRIC.md; SKILL.md step 7 | applied |
| S32 | G5 | The mix names actor and situation only; one worry per problem; named tools must exist in the global files or profile | RUBRIC.md; problem-author.md; SKILL.md step 7 and placeholders | applied |
| S33 | G6 | Solvers may read sibling folders across the core's hand-offs, frozen at a commit; global files only as the guide names per question | solver.md; grader.md; RUBRIC.md roles; USING-WORKFLOW-CONTEXT.md | applied |
| S34 | G7, G8 | Graders read both sides of cross-service claims, re-open helpers' claims, carry the condition of earlier confirmations, name false premises; the Q-score table is replaced by the facts-checked table | grader.md; RUBRIC.md | applied |
| S35 | (rerun) | New "revise" mode (fresh author, rebuild actions from the inventory, re-check wiring and state space; may split a folder) | SKILL.md Modes; author.md mode comment | applied |
