# Derive mode: from ticket to spec rows

## 1. Reading the ticket

**Linear** (Linear MCP tools):
- `get_issue <ID>`: title, description, attachments. PRDs are usually uploaded markdown inside
  the description (`uploads.linear.app/...?signature=...`). The signed link expires in about
  five minutes. Download it in the same turn you read the issue.
- `list_comments <ID>`, ordered by `createdAt`, all pages (`hasNextPage`). Read to the end:
  - **A revised PRD attached in a comment replaces the description's PRD.** Use the newest
    version and say which one in the PR.
  - **Developer questions and PM answers.** Developers often post numbered questions (Q1…Q9)
    and the PM answers by number. Pair them. An answer overrides the PRD text it answers.
  - Ignore bot comments (build-ready, unit-test reports), and treat a "testing done, start UAT"
    comment as a sign you're late, not as a requirement.
- Linked documents (`get_document`) and project docs when the description points to them.

**GitHub issues**: `gh issue view <n> --repo <owner/repo> --comments`. Same pairing rules.

**Nothing readable**: ask the developer to paste the PRD or attach it. Never derive from the
code alone; the code shows what was built, not what Product wants to measure.

## 2. Analytics clauses

Search the PRD and the thread for: `event`, `analytics`, `CleverTap`, `CT`, `track`, `measure`,
`metric`, `funnel`, `entry_source`, `as today`, `mark`, `KPI`, `success metric`. Then
classify each hit:

| Clause kind | Example | What it does to the spec |
|---|---|---|
| **Ban** | "no new analytics event is added" | No `NEW_EVENT` row. `NEW_ENUM` / `NEW_PROPERTY` on an existing event is still allowed unless banned too |
| **Preserve** | "events today's drilldown sends fire as today" | `CONTINUITY` rows for those events; the check proves nothing was removed vs base |
| **Require** | "mark the drilldown-opened event as opened by the launch reminder, on no other opening" | A row per requirement, with its negative ("Do Not Fire When") as a test |
| **Measure** | "success: % of accepted bookings assigned within 2h" | The questions for §3. Each needs a row that answers it, or a note on why it can't |
| **Answer** | "Q9: yes, add entry_source = launch_reminder" | Same as Require; cite the comment |

Cite every row's clause in `Source` (`PRD R3i`, `AC-REG-2`, `comment 25 Nov Q9`).
No clause at all: the rulebook defaults decide (drop-off per step, time between steps,
failure reasons for every outcome), with `Source = rulebook default`.

## 3. Moments → rows

Use the PM skill's instrument steps, narrowed to the branch's scope:

1. **Questions** (B1): from Measure clauses and ACs; else the defaults. No event without a
   question (CT-X8).
2. **Moments** (B2): from the design frames and `scope.md`: each new or changed screen,
   sheet, CTA, API result, error state and branch outcome on the branch.
3. **Catalog** (B3): `ct_catalog.js` on the branch. This is the reuse pool.
4. **Continuity** (B4): a changed moment keeps its event name (CT-V1).
5. **Decide** (B5): `naming_playbook.md` §0 order, through the clauses in §2.
6. **Specify** (B6): properties with types, must-haves, Fires When / Do Not Fire When, failure
   path, a one-line Instruction. Columns are in `spec_contract.md`.
7. **Lint** (B7): `ct_lint_spec.js`, no Red row.
8. **Coverage** (B8): every question answered, or listed as unanswerable with the reason
   (often a backend field).

**Credit the developer.** For each row, read the branch first. If the code already meets the
row (e.g. the developer added the mark after a PM answer), the row is `ALREADY_DONE` with
`file:line`. The agent only writes what's missing.

**Attribution by join, not by new keys.** If a later event can be tied to the marked opening
by `execution_id` (or the flow's id), don't add an origin key to it. Say in the PR how to read
it.

## 4. Suggestions (PR only, never code)

- Something useful that a Ban clause rules out.
- A gap outside the branch's scope.
- An existing event that breaks a rule (existing events are accepted as they are).
- A constant placed outside the app's constants objects, when it works.

## Worked example: GROW-241 (CSP technician assignment reminder)

- Branch `feature/GROW-241-tech-assignment-reminder` → Linear GROW-241.
- Description PRD v0.1; **revised PRD v0.2 in a comment (25 Nov)**, which is the one used.
- Clauses: B4 Ban ("no new analytics event"), B4 Preserve ("fire as today"), R3i + AC-R3-8 +
  AC-REG-2 Require (mark drilldown-opened on reminder openings only), comment Q9 Answer
  (`entry_source = launch_reminder` on `install_candidate_opened`).
- Design: no Figma link; PRD B1 says the drilldown, team list and success screen are unchanged.
  The agent asks the developer to confirm "no design change".
- Scope: 2 new hosts (`LaunchReminderHomeHost`, `LaunchReminderDrilldownHost`), 7 API calls,
  2 analytics lines (the developer's `entry_source` wiring).
- Rows: 01 `install_candidate_opened` + `launch_reminder` (ALREADY_DONE); 02 card tap keeps
  `home_card` (ALREADY_DONE); 03 `technician_assigned` unchanged, attributed by `execution_id`
  join (ALREADY_DONE); 04 sequence start/skip/back-out (NO_EVENT, Ban); 05 already-assigned
  refusal (NO_EVENT, Ban; suggestion to the PM).
- Check: PASS vs `origin/development`, nothing unplanned. Gap found: no unit test pins R3i /
  AC-R3-8. The agent adds the test.
