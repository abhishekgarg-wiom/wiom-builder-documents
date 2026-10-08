# Interdependence context: TO DO

**Status: NOT BUILT. Placeholder only.** Agents must not rely on this folder. It holds no facts yet.
Until it exists, an agent working on a problem that crosses workflows uses each workflow folder's hand-offs
table (`00-core.md` §8) and says that the cross-workflow effects are unchecked.

## What it will hold

How Wiom's workflows connect, so an agent can see what else moves when it changes one workflow:
- **Shared records:** each record more than one workflow reads or writes (for example the connection, the
  Netbox custody record, the CSP wallet), the system that owns it, and which workflows read or write it.
- **Hand-offs:** where one workflow's output starts or stops another (for example a connection moving to pending
  deactivation starts Netbox recovery; a CSP exit raises pickups).
- **Effects across workflows:** what a change in one workflow does to others (for example a recharge cancels a
  pickup and closes a refund order).
- **Conflicts:** where two workflows write the same record with different rules, or where no workflow owns a
  case.

It will not describe how any one workflow works inside. Each workflow's folder does that.

## How to build it

1. **Wait for enough workflow folders.** Each folder built with the `workflow-context` skill has a hand-offs
   table in a fixed shape (`TEMPLATE.md`, core §8): `Direction | Other workflow | What crosses | Record and owner |
   Step`. Each folder's `02-lifecycles.md` also gives the states of shared records, under their code values, so
   lifecycles of one record seen from several workflows can be joined too.
2. **Join the tables.** Match `out` rows in one folder to `in` rows in another, and group `shared` rows by
   record. Rows that don't match are gaps: a hand-off one side records and the other doesn't.
3. **Check each joined edge against code**, using the same safeguards as the workflow folders (leads, not fixes;
   agents re-derive from code).
4. **Write one file per shared record and one per hand-off**, plus an index. Use the same words and writing
   rules as the workflow folders (`skills/product/workflow-context/WRITING-RULES.md`, and each folder's
   terminology file).
5. **Test it** with problems that cross workflows, scored on Q4 ("What else moves if I change it?") of the ten
   questions.

## To decide

- Who owns this context, and when to build it (after how many workflow folders).
- Whether it lives here as a fourth tier, or inside `02-workflow-context/`.
- Whether to extend the `workflow-context` skill with a `join` mode, or write a separate skill.

Recorded 2026-10-02. How to build it, with the other context still needed: `context/_maintainer/NEXT-STEPS.md`.
