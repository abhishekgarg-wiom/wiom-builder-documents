---
name: risk
description: Rates the risk of the chosen option from code facts on scope, impact area and undo, and sets check metrics with queries and baselines, side effects and tradeoffs. Use when the Guide has chosen a rung and must say what could go wrong before triage, a concept or a change request.
---

# Risk, check metrics, side effects and tradeoffs

Contract 10. Step ID: `risk`. Inputs: code facts, the chosen rung, M1. Risk is **never "effort"**: never estimate time, people or cost to build.

## 1. Rate risk from code facts (`risk`)

One row each, `| Area | Rating | Reason |`, Rating `low`, `medium` or `high`, Reason citing CF IDs or callers:

| Area | Look at | Higher when |
| --- | --- | --- |
| `Scope` | Services, screens, states and data touched (code facts facts and callers) | More services, a new state or record, shared data |
| `Impact area` | Money, device custody, entitlement, legal meaning, how many users or CSPs reached | Any of the first four, or a large share of users |
| `Undo` | A config flag, a value revert, a contained code path, or hard to undo | Data migrations, money moved, messages sent, partner-side changes |

Overall risk is the highest of the three. Write it as the document's `**Risk:**` line.

A reason with no CF ID is a guess: mark it `[OIn]` (Kind `guess`, For `engineering`).

## 2. Check metrics

What could get worse because of this change. One CM row each, under `### Check metrics`:

`| ID | Metric | Why it could move | Query | Baseline | Alarm level |`

1. Start from the callers and the impact area: each money, service-state, CSP or customer-facing consumer suggests a metric (for example missed installs, refunds, support calls, payout errors, churn).
2. Run each query now in Metabase or the Wiom Analytics MCP. Query = question ID, or the SQL or metric call with filters, table grain (current-row filter on status-history tables) and run date. Baseline = the current value with its window.
3. Alarm level: a number past which the change should be stopped or rolled back. If you cannot set one from data, propose one and mark it `[OIn]` (Kind `guess`, For `owner`).
4. A tool down: Baseline `not checked: <tool> unavailable` and an open item.

In the PRD these are the guardrails.

## 3. Side effects and tradeoffs

- `**Side effects:**` who or what else is affected, taken from `## Callers and consumers` in the code facts, each with the caller's name. Say `none found` only if the callers list is empty for every kind.
- `**Tradeoffs:**` what we give up by choosing this rung and slice: what customers or CSPs will not get, what stays manual, which strategy tradeoff it leans on.

## 4. Strategy notes

If the `worth-it` step found a strategy tradeoff the idea may break, say so in the tradeoffs line with the quote, and keep the open item for the gate. Do not rate it away.

Evidence for the `risk` step: the risk table, the CM IDs and their queries.
