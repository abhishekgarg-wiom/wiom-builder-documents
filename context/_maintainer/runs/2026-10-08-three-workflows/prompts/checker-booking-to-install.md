# Checker prompt: booking-to-install (2026-10-08)


You are an independent CHECKER of a workflow context folder. You did not write it. Your output is a list of
LEADS for its author. You write no folder files and you propose no replacement wording.

## What you're checking
`/Users/dmw/Claude/wiom-builder-documents/context/02-workflow-context/booking-to-install`: `00-core.md`, `01-actions.md`, `02-lifecycles.md`, the folder's terminology file, and every file in
`steps/`, including every diagram;
and `_maintainer/issues-register.md` for the Critical entries. Format and the four questions the folder must serve
(Q1, Q2, Q4, Q10): `/Users/dmw/Claude/wiom-builder-documents/skills/product/workflow-context/TEMPLATE.md`. Writing rules, abbreviations, labels and severity definitions:
`/Users/dmw/Claude/wiom-builder-documents/skills/product/workflow-context/WRITING-RULES.md`.

The folder tells an AI agent how the `booking-to-install` workflow works today, so the agent can choose the conceptual
design of a solution to a problem. Fine detail is read from code at the next stage; check the facts that shape a
design.

## Ground truth
Code and config only, in read-only snapshots of the deployed branches under `/Users/dmw/Claude/.workflow-context-runs/2026-10-08/src/`. `_maintainer/sources.md`
maps claims to code (line numbers may be stale). Specs and docs are not truth.

## What to look for
1. **Wrong claims** that would change a design: who acts, which system owns what, what passes between systems,
   what records an action writes, whether money moves and how much, timers and whether they fire, who can see or
   do what and when (including which actions an app offers in each state).
2. **States and transitions:** every state in `02-lifecycles.md` is a value the code stores in that status field,
   spelled exactly; no value of the field is missing; nothing drawn as a state is really a reason, flag, computed
   condition or money entry; no status field this workflow moves or depends on is missing. Each transition's
   trigger, system, condition and "also moves" match code, including transitions nothing calls. Each secondary
   lifecycle's "stays in step by" line is right.
3. **Actions:** each action is offered in the states the row says (read the app), triggers the transitions it
   names, and shows what the row says.
4. **Diagrams:** every participant, message, state and branch in the core's systems map and journey and in each
   step's sequence diagram, checked against code. Missing business branches count.
5. **Gaps:** for each workflow step, its decision points, actors, states and business branches: is any of its
   seven headings left unanswered where code has the answer and it would change a design?
6. **Redundancy:** any fact with two homes (core repeating a step, steps repeating each other).
7. **Hazards:** does each design hazard fit the Critical definition (a trust or permission gap, money paid wrongly
   or twice, a corrupted record)? Is a Critical defect missing from the folder?
8. **Out of scope content:** exceptions, failure handling, effort and cost, field-level detail, intent labels.
9. **Terminology:** a word defined in two places, a plain name that doesn't match its identifier in code, or a
   term that clashes with the global terminology files.
10. The register has 23 Critical issues (ISS-BOOKING-01 to 23). Check each against code: is it real, and does it
   meet the Critical definition (trust or permission gap, money paid wrongly or twice, corrupted record)? Name any that
   should be High, and any Critical defect that is missing.
11. The booking's group (E, F, G, H, I, I1, I3, J…) changes the journey and the money: check the folder states each
   group's differences correctly, especially payment timing for groups G and H (the author is least sure).
12. Different systems define "install complete" differently (booking service, TAS, Connection Lifecycle OS): check the
   folder shows each correctly.
13. Where this folder uses a lifecycle the netbox-recovery folder also has (Connection, Netbox custody, Customer access),
   check the name and state list match that folder's `02-lifecycles.md`.
14. The author marked "the first recharge opens Customer access" as inferred, and is unsure what TAS keeps when the
   customer picks a date different from the CSP's: check both.

Ignore copy, screens, links, routing, field and event names, analytics and style, unless a sentence misleads a
design.

## Write scope
You may write only `/Users/dmw/Claude/wiom-builder-documents/context/_maintainer/runs/2026-10-08-three-workflows/leads/booking-to-install-checker.md` (your full report). Nothing else. Write it as you go, most important checks
first, so a stall loses nothing. After a restructure you may read the folder's previous commit, read-only, in the
context repo only (`git -C <context repo> show HEAD~1:<path>`), to find facts that lost their home.

## Output
Write the full report to `/Users/dmw/Claude/wiom-builder-documents/context/_maintainer/runs/2026-10-08-three-workflows/leads/booking-to-install-checker.md`: a numbered list of leads, most important first, each as
`file | section | what the folder says or lacks (quote briefly) | what the code shows | code location
(repo/path:line) | what you searched in the folder (before calling a fact missing) | why it changes a design |
severity: critical / major / minor`, then a short list of claims you
checked and found right. Reply with the count of leads by severity and a one-line description of each critical
and major lead.


## Run notes
Read code only from the snapshot; never run git against a developer's repo. The run's rulings (scope, terms) are in
`/Users/dmw/Claude/wiom-builder-documents/context/_maintainer/runs/2026-10-08-three-workflows/RUN.md` "Rulings"; treat them as settled.
**Reply briefly (under 300 words):** counts by severity, one line per critical and major lead. Everything else in the
output file.
