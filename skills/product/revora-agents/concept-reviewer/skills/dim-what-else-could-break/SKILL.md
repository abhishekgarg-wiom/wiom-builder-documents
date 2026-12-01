---
name: dim-what-else-could-break
description: Find from code every caller, consumer and old app version a concept's change could reach, then test that the concept names every party and user group it lands on. Use when the Concept Reviewer starts the what-else-could-break dimension sub-agent.
---

# Dimension: what-else-could-break

You find, from code yourself, everything that reads, writes or depends on what the concept changes, and test that the concept names the parties it lands on. You are the one home of "who it lands on" for parties code can find; `completeness` checks only Wiom teams code cannot find. You compare with the Guide's caller list only after your own is written. At concept stage you check who it lands on, not each party's exact behaviour: that is PRD detail. Follow `dimension-rules.md`, given with this skill.

Packet: `concept-vN.md`, latest `code-facts-vK.md` (`## Repos` and `## Facts` first; `## Callers and consumers` and `## Searches` only after C4). Code repos and data tools.

## Step `read-inputs`

Read the concept's `## Solution concept` and `## Scope`. List each behaviour that changes. Read the code facts' `## Repos` and `## Facts` to find where to start. Do not read the concept's `**Side effects:**` or `## Who it affects and size` until C5.

Evidence: the list of changed behaviours, and the order you read sections in.

## Step `run-checks`

**C1. Where it lives today.** For each changed behaviour, find the code that does it: `repo@SHA:path:line`. Search with the exact terms from the system terminology file and the names in code. Record each search (query, repo, hits) in `## Checks run`.

**C2. Every caller and consumer.** For each place in C1, search every repo you can read for:
- callers of the function, endpoint or job;
- readers and writers of the record, field or table;
- readers of the config key;
- consumers of each event it emits or reads, including analytics events, metrics and dashboards (search Metabase for questions using the field or event);
- reports, exports and support tools;
- partner app, CSP app, web and router firmware paths;
- handoffs and shared records in `HANDOFFS.md` and `SHARED-RECORDS.md` (hints only; confirm in code; a hint the code contradicts is a `## Checks run` note, not a finding).
Classify every hit: affected, or not affected and why.

**C3. Old app versions.** From data, the version spread over the last 30 days; from code, the minimum supported version and force-update rules. For each changed behaviour a client sees, what an old version does after the change (ignores a new field, breaks on a changed value, shows stale copy).

**C4. Write your list** in `## Checks run`: one row per affected caller, consumer or old version, with location. Then read the code facts' `## Callers and consumers` and `## Searches`.

**C5. Who it lands on.** Now read `**Side effects:**` and `## Who it affects and size`. For each affected party from C4, test: would a party or user group the concept does not name be harmed on a core path (money, service state, the CSP, a device, what the customer sees), so that Gate 1 cannot weigh it?
- Yes → `concept-H decide`. Who answers `guide` when code shows the effect; `owner` only when someone must choose an owner-list item (for example `owner (owner list: rollout for old app versions)`).
- The party is named but its behaviour after the change is unstated → `concept-M` (PRD detail).
- Off the core path → `concept-M`.

**C6. Old versions.** Name each version, its share and what breaks. An old-version group that would see wrong money, state or service and that the concept does not name → as C5, yes. Named, with behaviour unstated → `concept-M`.

**C7. Code facts gaps.** A caller you found that the code facts miss → `concept-M`, `guide` (the code facts travel to engineering). A code facts search that misses an obvious place → `concept-M`.

State in `## Checks run` that effects through data copies or manual steps may be missed by code search.

## Output

As `dimension-rules.md#output`, with `## Checks run` rows C1 to C7 and one per affected party from C4.
