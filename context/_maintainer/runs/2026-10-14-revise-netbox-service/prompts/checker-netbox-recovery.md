# Checker prompt: netbox-recovery (2026-10-14)


You are an independent CHECKER of a workflow context folder. You did not write it. Your output is a list of
LEADS for its author. You write no folder files and you propose no replacement wording.

## What you're checking
`/Users/dmw/Claude/wiom-builder-documents-revise/context/04-workflow-context/netbox-recovery`: `00-core.md`, `01-actions.md`, `02-lifecycles.md`, the folder's terminology file, and every file in
`steps/`, including every diagram;
and `_maintainer/issues-register.md` for the Critical entries. Format and the four questions the folder must serve
(Q1, Q2, Q4, Q10): `/Users/dmw/Claude/wiom-builder-documents-revise/skills/product/workflow-context/TEMPLATE.md`. Writing rules, abbreviations, labels and issue severities (Critical to
Low): `/Users/dmw/Claude/wiom-builder-documents-revise/skills/product/workflow-context/WRITING-RULES.md`. **Lead** severities (critical, major, minor), including the counterfactual a
major lead needs: `/Users/dmw/Claude/wiom-builder-documents-revise/skills/product/workflow-context/RUBRIC.md`, "What the grader does" step 3; use them for your leads. The owner's
rulings that are not terms: `/Users/dmw/Claude/wiom-builder-documents-revise/context/_maintainer/RULINGS.md`; a ruling is never a lead.

The folder tells an AI agent how the `netbox-recovery` workflow works today, so the agent can choose the conceptual
design of a solution to a problem. Fine detail is read from code at the next stage; check the facts that shape a
design.

## Ground truth
Code and config only, in read-only snapshots of the deployed branches under `/Users/dmw/Claude/.workflow-context-runs/2026-10-08/src/`. `_maintainer/sources.md`
maps claims to code (line numbers may be stale). Specs and docs are not truth.

## What to look for
1. **Wrong claims** that would change a design: who acts, which system owns what, what passes between systems,
   what records an action writes, whether money moves and how much, timers (what arms them in code, and whether
   any code calls them), who can see or do what and when (including which actions an app offers in each state).
   Each value has its source and its **unit as the binding code reads it** (WRITING-RULES.md rule 7): a Spring
   `Duration` given a bare number with no unit is read as milliseconds.
2. **Wiring and strong claims** (WRITING-RULES.md rules 12 and 6): every trigger, guard, transition and field the
   folder relies on has a live sender (one exists in the code read) and a reader that acts on it; every "always", "never", "only" and "no screen"
   claim holds in every state of the receiving record and every sub-status of an outcome a payout reads. Read both
   sides of each boundary.
3. **States and transitions:** every state in `02-lifecycles.md` is a value the code stores in that status field,
   spelled exactly; no value of the field is missing; nothing drawn as a state is really a reason, flag, computed
   condition or money entry; no status field this workflow moves or depends on is missing. Each transition's
   trigger, system, condition and "also moves" match code, including transitions nothing calls. Each secondary
   lifecycle's "stays in step by" line is right.
4. **The interface inventory and the actions.** Audit `_maintainer/interfaces/*.md` against the code tree, not
   just the folder's claims: look in each app's screens, sheets, dialogs and label files, Wiom Hub's pages and
   tabs, and the server code that decides what a screen shows, for interfaces of this workflow the inventory lacks,
   and for rows ended "not design-level" that change a design. Then check each action row: offered in the states it
   says, triggers what it names, shows what it says; every button's handler, dialog dismissal, defaults, ranges,
   polling ends; every message that says what the system did or will do, against what the server does. Read the
   apps yourself. Don't hand helpers lists of the folder's claims to mark true or false: that can't find what the
   folder leaves out.
5. **Diagrams:** every participant, message, state and branch in the core's systems map and journey and in each
   step's sequence diagram, checked against code. Missing business branches count.
6. **Gaps:** for each workflow step, its decision points, actors, states and business branches: is any of its
   seven headings left unanswered where code has the answer and it would change a design?
7. **Redundancy:** any fact with two homes (core repeating a step, steps repeating each other).
8. **Hazards:** does each design hazard fit the Critical definition (a trust or permission gap, money paid wrongly
   or twice, a corrupted record)? Is a Critical defect missing from the folder? Follow each register issue to the
   other records it changes: a defect that corrupts another record is Critical. Each issue a main file cites
   carries its severity and is not withdrawn; a register status of `confirmed` means both sides were read.
9. **Out of scope content:** what TEMPLATE.md's "What goes in" leaves out (mind its three exceptions), and intent
   labels. **Production configuration is out of scope (TEMPLATE.md rule (4)) and is never a lead:** what an
   environment or profile file sets, the live value of a remote flag, whether a timer or scheduler runs in
   production. Report a folder sentence that states one as out-of-scope content.
10. **Terminology:** a word defined in two places, a plain name that doesn't match its identifier in code, a
   term that clashes with the global terminology files, an abbreviation used against its usage rule (SD not
   qualified by its payer, say), or a service or repository name outside the terminology file's Identifier column.
- The refs moved from the 2026-10-01 provenance to the 2026-10-08 snapshot (`inventory/netbox-changed-since-provenance.txt` in the run folder): check that no claim still rests on the older code, especially in csp-os-yaml, the customer backend (archival now marks the record "Archive") and the customer app.
- Check the author's settled doubts on both sides: a Technician cannot report unable (and ISS-NBREC-208's withdrawal); the scan proof is a blank one-pixel image in both apps; no self-revert on a LOST Netbox in the CSP app; the live self-drop door; the customer's cancel ignoring the server's failure flag.
- Check the new issues ISS-NBREC-261 to 263 and the seam with service-task-to-resolution (the Netbox swap is service's; this folder links).
- Check the "Ends as" of a sample of 15 inventory rows across the apps and Wiom Hub against 01-actions.md.

Ignore wording, links, routing, field and event names, analytics and style, unless a sentence misleads a design.
What a screen offers or promises is not style.

## Write scope
You may write only `/Users/dmw/Claude/wiom-builder-documents-revise/context/_maintainer/runs/2026-10-14-revise-netbox-service/leads/checker-netbox-recovery.md` (your full report). Nothing else. Write it as you go, most important checks
first, so a stall loses nothing. After a restructure you may read the folder's previous commit, read-only, in the
context repo only (`git -C <context repo> show HEAD~1:<path>`), to find facts that lost their home.

## Output
Write the full report to `/Users/dmw/Claude/wiom-builder-documents-revise/context/_maintainer/runs/2026-10-14-revise-netbox-service/leads/checker-netbox-recovery.md`: a numbered list of leads, most important first, each as
`file | section | what the folder says or lacks (quote briefly) | what the code shows | code location
(repo/path:line) | what you searched in the folder (before calling a fact missing) | why it changes a design |
severity: critical / major / minor`, then a short list of claims you checked and found right, then **the app and
Wiom Hub files you opened**. Report any interface the inventory lacks as a lead (you don't edit the inventory). Carry every interface fact you
find into a lead; don't leave it in your notes. Reply with the count of leads by severity and a one-line description of each critical
and major lead.
