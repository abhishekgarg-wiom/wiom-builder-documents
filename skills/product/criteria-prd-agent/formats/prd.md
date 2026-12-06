# PRD format

Written for the engineering and design agents first, and for the owner's Gate 2 check second. Plain English. Within the size cap in `done-list.md`. Number only stories (S), requirements (R), acceptance criteria (AC), flows (FL) and values (V).

```
# <Idea name>: PRD

**Approved at Gate 1:** <date, link> · **Decisions:** see ledger D-list
**For the owner (Gate 2):** <3 lines: does it still solve your problem; the defaults to confirm>

## Problem and goal
Two short paragraphs, from the Gate 1 page. Success measure and check metrics.

## Scope
In scope (first slice). Out of scope. Later.

## Users and stories
S1 ... As <who>, I <do>, so that <outcome>.

## Requirements
| R | Requirement (outcome, not how to build) | Traces to | Notes |
Traces to: a Gate 1 section, a D or an A.

## Values
| V | Term or value | Meaning, unit | Code record it maps to (repo@commit:path) |
Each term used in requirements and AC once here, with one meaning.

## Flows and states
Mermaid diagram per complex flow, with failure, timeout, duplicate and offline paths. State table: state, how you enter, how you leave, what the user sees. Every timer: start, limit, outcome at the limit.

## Acceptance criteria
| AC | R | Given | When | Then (exact values, states, messages) |
Essential cases only (see done-list terms).

## Edge cases
| Case | Outcome (what the user sees, end state, by when) | AC |
Include "must never happen" rows.

## Surfaces and old versions
Each app, service, team and old app version reached, and what each does after the change.

## Rollout, data and non-functional needs
Who gets it first, how to switch it off, data changes, events for the measure, scale, timing of messages to users, security, personal data, monitoring, dependencies with owners. "None: reason" where it does not apply.

## Decide before build
| Item | Who | By when |

## Design brief
For the design agent: each screen, state and message the PRD asks for (empty, loading, error, first-time, at-limit, offline, old version where they apply), copy in every language users need, and what must not change.

## Evidence
Code locations and saved queries the PRD relies on.
```
