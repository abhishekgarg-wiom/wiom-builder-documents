# What the 2026-10-13/14 work taught about the workflow-context skill (evidence for the review)

Owner request, 2026-10-14: "Before we refresh folders, knowing what we know now, let's review the skill, run skill
doctor, and suggest improvements." Next up after the review: refresh netbox-recovery and service-task-to-resolution
(closed interface inventories, `SKILL.md` step 3b), the service folder's gaps, then new folders.

Earlier evidence (already turned into S1–S40): `../2026-10-09-skill-evolution/` (`diagnosis/DIAGNOSIS.md`,
`diagnosis/PROPOSAL.md`, `skill-improvements.md`, `RESULT.md`). This file adds what came after.

## Skill doctor and structure (2026-10-14)
- `/skill-doctor`: `workflow-context` costs ~260 tokens of listing per turn (the description, one of the longest
  user skills) and shows **0 invocations, never**: every run drove the skill by reading its files from an orchestrator
  and pasting pointer prompts, never through the Skill tool. The installed skill is a symlink
  (`~/.claude/skills/workflow-context` → the repo), so whatever branch the repo has checked out is the live skill.
- `claude plugin validate plugin`: passes; the 53 skill entries are symlinks it can't read, so the skill's own
  structure isn't validated by it.
- Sizes (words): SKILL.md 4478, WRITING-RULES 2827, TEMPLATE 2649, lint 2945, author prompt 1863, SPEC 1496,
  interfaces.py 1054, RUBRIC 931, checker 918; about 22,000 in all.

## The terminology pass (run `../2026-10-13-terminology-pass/`)
1. **Folders drift from terminology rulings.** Five PASSED folders held ~134 `TERM:` errors once the global files
   moved to v0.6, plus many renames the lint can't see. Fixing took three passes (v0.6 renames; v0.7 rulings; Q1–Q8),
   13 author runs, and 41 owner questions (`conflicts.md`). The pass is not mechanical: meaning changes (grace period
   vs access cut-off delay, entitlement extension, Booking Confirmed, plan validity) needed code re-reads. The skill
   has no "terminology refresh" mode; the run invented one (`prompts/common.md`, `rulings-*.md`, `conflicts.md`).
2. **Authors invent names when no ruling covers a case**, and siblings disagree: the carry-fee wait was "carry-fee
   grace" in netbox and "idle threshold" in service; network-policy unknowns were deleted in one folder and kept in
   another; "legacy rating/incentive/ISP integration service" were used before System §9 had them. Nothing checks
   cross-folder consistency.
3. **Paired folders must say the same thing** (the "booking confirmed" message row in both booking folders): it only
   worked by giving one author both folders.
4. **Owner questions came back in code language** ("what is the welcome journey and welcome call?"); the owner had to
   ask for explanations before ruling (S2 overdue setting, R3 grace status, A6).
5. **Abbreviation rule** was revised (2026-10-13): allowed where a terminology file defines it; the lint builds its
   allowlist from the terminology files.

## Production configuration (owner, 2026-10-14)
6. "Do not assume what timers are on or off in production config ... an implementation detail and not relevant ...
   not clearly apparent in code source." Added as `TEMPLATE.md` rule (4) plus a lint `PRODCONFIG` check, late: ~340
   statements across five folders were restated, 3 issues withdrawn, ~55 restated. Earlier skill versions *asked*
   for prod config (a `prod config` label, "off in prod config", "give the prod value or UNKNOWN"); graders and
   checkers raised leads on it.
7. **"Code default" is ambiguous**: IVR slot-call tries were Java default 4, in-repo config fallback `${X:6}` = 6,
   production profile 4. The folder now says 6. The skill doesn't define which layer "code default" means.
8. **Issue status vocabulary diverged**: the template lists "needs prod data / suspected"; service redefined it
   (suspected), netbox kept "needs prod data" for logs and counts, recharge used "confirmed in code; needs prod data".
   "Withdrawn" was invented ad hoc (heading suffix, keep id).
9. **The same code hazard appeared twice**: a unit-less number bound to a `Duration` is read as milliseconds
   (access cut-off delay `GRACE_WINDOW`, TAS `OVERDUE_GRACE_HOURS`). No checker heuristic for it.

## Lint friction
10. `CODEREF` rejects a repository name in a main file, so the owner's "note the code name in the terminology file"
    (S1) couldn't be done in the folder; it went to `sources.md` and the global file.
11. Only Critical issue ids may appear in main files, so an owner request to link a High issue (ISS-RECHARGE-29,
    ISS-BOOKING-70) became "a defect in the issues register" with no id.
12. Lint warnings (PASSIVE, ABSOLUTE, SIZE) are printed in the hundreds and ignored by everyone.

## Process patterns that worked (keep)
13. Run folder + `RUN.md` ledger + prompts saved as files + commit per folder + `git status` scope check + lint 0 as
    the gate. Fresh author per folder per pass: 1.5–12 minutes, 90–280k tokens each.
14. A separate read-only research agent to verify facts before they go into a global file (legacy §9 rows).

## Archives
15. Maintainer files keep large historical notes (netbox `evidence-base.md` ~580 production-config lines); the pass
    added a notice instead of rewriting. Derived copies of folders also exist outside `context/` (the "Wiom Design
    Builder" folders) and go stale.
