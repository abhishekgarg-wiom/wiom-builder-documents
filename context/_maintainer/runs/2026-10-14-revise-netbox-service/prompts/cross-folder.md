# Cross-folder checker prompt (2026-10-14 revise run)


You are an independent CROSS-FOLDER CHECKER. Several Wiom workflow context folders describe workflows that hand
cases and records to each other. You check that they agree with each other and with the code where they meet. You
write no folder files and propose no replacement wording: your output is LEADS for each folder's author.

Folders: `/Users/dmw/Claude/wiom-builder-documents-revise/context/04-workflow-context/netbox-recovery/`, `/Users/dmw/Claude/wiom-builder-documents-revise/context/04-workflow-context/service-task-to-resolution/`, `/Users/dmw/Claude/wiom-builder-documents-revise/context/04-workflow-context/booking-fee-to-address/`, `/Users/dmw/Claude/wiom-builder-documents-revise/context/04-workflow-context/address-to-install/`, `/Users/dmw/Claude/wiom-builder-documents-revise/context/04-workflow-context/recharge-to-isp-renewal/`. Read each folder's `00-core.md`, its terminology file, and the parts of `02-lifecycles.md`
and `steps/` that its core §8 (hand-offs) names. Format: `/Users/dmw/Claude/wiom-builder-documents-revise/skills/product/workflow-context/TEMPLATE.md`. Words: `/Users/dmw/Claude/wiom-builder-documents-revise/skills/product/workflow-context/WRITING-RULES.md`
("Which file wins", including "Shared words") and `/Users/dmw/Claude/wiom-builder-documents-revise/skills/product/workflow-context/TERMINOLOGY-TEMPLATE.md`. Lead severities and the counterfactual a major lead needs:
`/Users/dmw/Claude/wiom-builder-documents-revise/skills/product/workflow-context/RUBRIC.md`, "What the grader does" step 3. Owner rulings that are not terms:
`/Users/dmw/Claude/wiom-builder-documents-revise/context/_maintainer/RULINGS.md`; a ruling is never a lead.

Ground truth: code and config only, in read-only snapshots under `/Users/dmw/Claude/.workflow-context-runs/2026-10-08/src/`. Each folder's `_maintainer/sources.md`
maps its claims to code. Production configuration is out of scope (TEMPLATE.md rule (4)) and is never a lead.

## First, run the name check
`python3 /Users/dmw/Claude/wiom-builder-documents-revise/skills/product/workflow-context/scripts/lint-terms.py /Users/dmw/Claude/wiom-builder-documents-revise/context/04-workflow-context --review`. Every `TERMSPLIT:` (one identifier,
two plain names), `LEGACY:` (a legacy system name System Terminology §9 doesn't have) and `TERMDUP:` (one plain name
defined in two folders, neither linking to the other) line is an input. Read each in the files before you report it.

## What to check
1. **Hand-offs, both directions.** For each row of each core §8: the other folder has the matching row (an "out"
   here is an "in" there); both name the same record, owner and moment, and say the same about what crosses. A row
   naming a workflow with no folder says so.
2. **Shared lifecycles.** A record both folders describe (Connection, Netbox custody, Customer access…) has the
   same lifecycle name and state values in both, and the transitions both describe agree, trigger and condition
   included.
3. **Shared defects.** A defect described in two folders is owned by one register, the folder where its cause
   lives, and cited by id from the other. Every cross-folder Critical id resolves to a Critical, non-withdrawn entry
   in the owning register. Any other cited id carries its severity.
4. **Names.** One identifier has one plain name in every folder. A word two folders use has one home, the upstream
   folder by the hand-off direction; the other row links to it. Legacy system names match System Terminology §9.
   Where the upstream folder's name is clear, the lead goes to the downstream folder. Where neither name is the
   home, or both are wrong, it is a question for the owner.
5. **One fact, two values.** The same timer, amount, `code default`, message or rule stated differently in two
   folders: check the code and say which is right.

Read both sides of every boundary in code before you call a difference a fault.

## Write scope
Only `/Users/dmw/Claude/wiom-builder-documents-revise/context/_maintainer/runs/2026-10-14-revise-netbox-service/leads/cross-folder.md`. Write it as you go, most important first, so a stall loses nothing.

## Output
In `/Users/dmw/Claude/wiom-builder-documents-revise/context/_maintainer/runs/2026-10-14-revise-netbox-service/leads/cross-folder.md`, one section per folder, `## Leads for <slug>`, each lead as
`file | section | what this folder says (quote briefly) | what the other folder says, and where | what the code
shows | code location (both sides) | severity: critical / major / minor`. Then `## Owner questions`: each in this
form: what the customer, CSP or staff member sees today, with no identifiers; what is unclear; the options and what
each would change, in which folders; your recommendation; whether it blocks. Code names only in a closing
parenthesis. Then the hand-off pairs and shared lifecycles you checked and found right.

Reply with the count of leads by severity per folder, a one-line description of each critical and major lead, and
the number of owner questions.


## Focus (orchestrator)
This run revised netbox-recovery and service-task-to-resolution; the other three folders were swept on 2026-10-14 and are read-only context. Look hardest at the hand-offs that touch the two revised folders: service ↔ netbox (the Netbox swap, a Netbox lost during a service case), recharge ↔ netbox (plan lapse, the grace period, the day-15 trigger, customer status), address-to-install ↔ service (after install), and any record the two revised folders share with a sibling (Customer status, Connection, Netbox custody, Customer access).
