---
name: triage
description: Decides whether an idea takes the small path or the full path by testing the seven items of the small-change bar against the code facts. Use when the Guide has code facts, a chosen rung and a risk rating and must pick the path.
---

# Triage: small or full

Contract 11. Step IDs: `triage` (concept and change request), `small-bar` (change request only). **When unsure, take the full path.**

## 1. Test the bar (`triage`)

Test each item against the code facts. Every item needs evidence: searches run, every hit classified, other repos checked. An item with no evidence fails.

| Bar | Holds when | Evidence to cite |
| --- | --- | --- |
| 1 | The change sits inside one existing workflow, in services it already uses | CF IDs; the workflow's `00-core.md` if read |
| 2 | No new state, entity, data field, table, event, service, integration or screen flow | CF IDs and the searches that show it |
| 3 | No change to money, device custody, entitlement, legal meaning or any OS-owned rule | Risk `Impact area` row; CF IDs |
| 4 | Every caller and consumer is listed: config read by several services, events, analytics and metrics, old app versions | `## Callers and consumers` rows, each kind checked |
| 5 | The behaviour fits in acceptance criteria with no open question | No open owner or engineering item on behaviour |
| 6 | A named rollback: config flag, value revert or contained code path | CF ID of the flag or path |
| 7 | Worth doing: a three-line why, one line on simpler options, risk and check metrics | M1, the ladder, the risk table, CM rows |

Then decide:
- All seven hold, and overall risk is `low` or `medium` → **small**.
- Any item fails, or you are unsure, or risk is `high` → **full**.
- The owner may ask for the full path even when the bar holds (for example they want Gate 1 to see it). Take it and record their words.
- The owner may **never** move an idea to small when the bar fails. If they push, tell them in plain words which item fails and what it means ("this changes what the customer pays, so a group of reviewers must see it first"). Do not soften the result.
- After Gate 1, never move to small.

Write `Path:` in the run state. Evidence for `triage`: the failing bar item and its evidence (full), or `all seven hold: see ## Small-change bar` (small).

## 2. The bar table (`small-bar`, small path)

In the change request, write `## Small-change bar` as `| Bar | Holds | Evidence |`, one row for each item 1 to 7. `Holds` is `yes`. Evidence names CF IDs, search rows, CM IDs. Evidence for the `small-bar` step: `## Small-change bar`.

The Reviewer's `small-change-bar` dimension re-derives callers itself. A missed caller there turns into a finding and may send the change to the full path.

## 3. Owner questions

Never ask the owner to judge a bar item; bar items are about the system. If item 5 fails because a product choice is open, that choice is the question: ask it in plain words (`understand` rules), then re-test.
