# Shared workflow interdependence map

**Status: DRAFT — source-derived navigation, awaiting domain review and code validation.** Built 22 October 2026 from five workflow folders at repo revision `2a5d166` (their As of dates are 9–14 October). This is not a complete organisation dependency map, new policy, or proof of live behaviour. Use it to find affected neighbours, then read the cited source sections and owning OS rules. No edge was independently re-derived from application code in this pass.

## Start here

- [Hand-offs and effects](HANDOFFS.md): the main connections, reciprocal documentation and checks before a change.
- [Shared records](SHARED-RECORDS.md): owners, participating workflows and concepts that must not be conflated.
- [Gaps and validation](GAPS.md): absent counterpart folders, uncertain wiring and how to close each gap.
- [Source snapshot and complete hand-off inventory](sources.json): hashes/dates plus all 67 source hand-off rows, including external/no-op rows. These are source statements, not independently verified facts.

The [context index](../context-index.md) governs precedence. OS specifications are governance; workflow descriptions are implementation evidence at their source dates. Inferred relationships and UNKNOWN remain hypotheses/unknowns. If a source changes, recheck the affected edges rather than assuming this map is current. The repository test detects source drift; refreshing hashes alone does not validate a map.

## Overview

Arrows are documented interactions, not guaranteed production delivery. Labels aggregate several mechanisms: read the hand-off entry before relying on an arrow.

```mermaid
flowchart LR
  B[Booking fee to address] -->|request and date| I[Address to install]
  I -->|cancel and booking-fee refund| B
  B -->|first plan and payment reference| R[Recharge to ISP renewal]
  I -->|first plan and activation| R
  I -->|post-install problem intake| S[Service task to resolution]
  B -->|cancelled accepted connection| N[Netbox recovery]
  I -->|custody and deposit amount| N
  R -->|lapse or rescue| N
  N -->|paused rescue opens ISP renewal| R
  R <-->|plan gate and supply fault| S
  S <-->|swap custody and deactivation| N
```

## Use it during a problem or concept

Find the changed record and its owner in SHARED-RECORDS. Follow its hand-offs in both directions, including an upstream cause and affected downstream neighbours. Read the linked core and router-selected lifecycle/step detail. Record what was actually checked, what the proposed change would affect and the remaining uncertainty. Duplicate actions, money effects and competing task families need explicit consideration.

A reciprocal mention means both folders describe the relationship; it does not establish identical conditions, reliable event delivery or transactional consistency. No connection between two folders is not evidence of independence. Owner approval is required to change governing rules; this map grants none.

## Ownership and distribution

Domain review owner: to be confirmed by Dhruv/Mukul with the relevant system owners. This draft is available in the repo/Builder read surface, but `serve/publish.txt` still excludes this tier from the legacy context server until review. No automatic claim of publication or live verification. Maintain this shared tier rather than copying it into every stage or design builder.
