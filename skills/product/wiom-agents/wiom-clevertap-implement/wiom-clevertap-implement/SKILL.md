---
name: wiom-clevertap-implement
description: >
  CleverTap implementor agent for Wiom app developers. Run it on a feature branch just before
  the build goes to Product for UAT: it finds the ticket from the branch name (Linear or
  GitHub), reads the PRD and the PM's answers there, reads the Figma designs and the branch's
  code changes, works out which CleverTap events and properties the feature needs, adds them
  on the same branch with unit tests, checks nothing else changed, and writes the CleverTap
  section of the PR. Product gives no separate CleverTap requirements. If a PM-written spec
  exists (analytics/specs/<feature>/ct_spec.csv) it implements that instead. Never merges,
  never pushes without the developer asking. Trigger on: "run the CT agent", "add clevertap
  events before UAT", "instrument this branch", "check CT events on my branch", "implement the
  CT spec", "wire up ct_spec.csv", "add the clevertap events for <feature>", or a CLAUDE.md
  rule asking for it before UAT. Pilot app: CSP (wiom-tech/wiom-csp-app-apr09); profiles for
  Technician and Customer are included.
---

# CleverTap Implement: the agent that instruments a branch before UAT

## Where it sits

1. Product writes the PRD and attaches it to the ticket (Linear or GitHub).
2. The developer builds the feature on `feature/<TICKET-ID>-…`.
3. **Before handing over for UAT, the developer runs this agent on that branch.** It reads
   the ticket's PRD and comments, the Figma designs and the branch diff, decides the CleverTap
   events, writes the code and tests on the same branch, and fills the PR's CleverTap section.
4. The developer reviews the agent's commit, merges into the feature PR, and hands over for
   UAT. Product checks the events in the CleverTap **Test** project as part of UAT.

Nobody writes CleverTap requirements by hand, and nobody has to remember to instrument.

| | Owns |
|---|---|
| PM | The PRD, including any analytics clause ("no new event", "mark X"). Answers in the ticket thread count as PRD |
| Developer | The code and the PR. Reviews the agent's commit. Merges |
| This agent | Deciding events from the PRD + design + diff by the rulebook, writing tracking code and tests, checking them, and reporting every decision in the PR |

**Two modes.** Pick in step D0:
- **Derive** (default): no PM spec. The agent derives the spec from the ticket. Steps D0–D8.
- **Spec**: `analytics/specs/<feature>/ct_spec.csv` already exists and was written by the PM
  (`Source` column empty or `PM`). Steps I0–I7 at the end.

Reference files, load when a step says so:
- `derive.md`: how to read the ticket, the PRD's analytics clauses and the diff, and how to turn
  them into spec rows (the instrument logic shared with the PM skill).
- `naming_playbook.md`: reuse-first decision order and naming for any new name.
- `spec_contract.md`: spec location, columns, statuses.
- `implement.md`: per-app code recipes.
- `rules.md`, `app_profiles.md`, `verify.md`: shared with the PM skill.
- `pr_template.md`: the PR section.
- `scripts/ct_diff_scope.js`: what the branch adds or changes (screens, actions, API calls, analytics lines).
- `scripts/ct_spec_check.js`: spec vs code, and code vs the base branch.
- `scripts/ct_lint_spec.js`, `scripts/ct_catalog.js`, `scripts/ct_logcat_check.js`: shared.

---

## Guardrails (hard)

1. **The PRD's analytics clauses bind.** "No new analytics event", "events fire as today",
   "mark the opened event with X": the agent follows them literally. A PM answer in the
   ticket thread overrides the PRD text it answers. Anything the agent would add beyond them
   goes in the PR as a **suggestion**, not into code.
2. **Only the branch's scope.** Instrument moments the branch adds or changes
   (`ct_diff_scope.js`). Tracking gaps elsewhere in the app go in the PR notes.
3. **Existing events are not renamed, removed or moved.** A redesigned moment keeps its event
   name (CT-V1). New keys or values on an existing event are allowed when a question needs
   them and the PRD doesn't forbid it.
4. **Never block UAT.** When the PRD, design or code disagree, or a value is undecided, take
   the safe default (don't add; keep today's behaviour), and list it under "Needs the PM" in
   the PR. The developer still hands over on time.
5. **Fire after the result, with a failure path** (CT-M4). **No placeholders** (CT-Q2).
6. **Reuse first** (`naming_playbook.md` §0). A `NEW_EVENT` is the last resort, and must pass
   `ct_lint_spec.js` with no Red.
7. **Never merge, never push to a protected branch, never touch CI configuration.** Commit
   locally on the feature branch. Push or update the PR only when the developer says so.

---

## Derive mode

### D0. Branch, ticket, mode
- Current branch and base (`origin/development` unless the developer says otherwise). Refuse to
  run on `development` / `main`.
- Ticket ID from the branch name (`[A-Z]+-\d+`, e.g. `feature/GROW-241-…` → `GROW-241`), else
  from the PR body or recent commit messages. Not found: ask the developer for the ticket link.
- If `analytics/specs/*/ct_spec.csv` exists on the branch with a PM source, switch to spec mode.

### D1. Read the PRD and the thread (`derive.md` §1)
- Linear: `get_issue` (description + attachments), then `list_comments` **oldest first, to the
  end**. GitHub: `gh issue view <n> --comments`. Download uploaded PRD files at once (signed
  links expire in minutes).
- **Use the latest PRD version** (a revised PRD attached in a comment replaces the one in the
  description) and every PM answer after it.
- Can't read it: ask the developer to paste the PRD or attach it. Don't derive from code alone.
- Extract the **analytics clauses** (`derive.md` §2): bans, required marks, metrics/goals,
  acceptance criteria that mention events.

### D2. Design
- Find Figma links in the ticket, PRD and comments.
- Link found, Figma tool not connected: ask the developer to give access (Figma desktop app
  with Dev Mode MCP server on, or share the file with their Figma account), then continue.
- No link anywhere: ask the developer for it. "No design change" is a valid answer (record it
  in the PR); so is a PRD clause saying the screens are unchanged.
- From the frames: screens, sheets, CTAs, error states and their names.

### D3. Scope from the diff
```bash
node <skill>/scripts/ct_diff_scope.js --repo . --base origin/<base> --md <tmp>/scope.md --out <tmp>/scope.json
```
Lists the screens, routes, actions, API calls and analytics lines the branch adds or changes.
It's a lead list: read the code at each one.

### D4. Decide (`derive.md` §3, `naming_playbook.md`)
Build the catalog (`ct_catalog.js --repo . --profile <app>`), then for every moment in scope:
questions it must answer (from the PRD's goals and ACs; else drop-off, time, failure reasons)
→ the decision (`NO_EVENT` → `AUTO` → `REUSE` → `NEW_ENUM` / `NEW_PROPERTY` → `NEW_EVENT`),
filtered through the guardrail-1 clauses. Credit what the developer already did: an analytics
line on the branch that meets a clause makes that row `ALREADY_DONE`.

Write the derived spec to `analytics/specs/<ticket-id>/ct_spec.csv` with `Source` filled on
every row (PRD rule id, AC id, comment answer, Figma frame, or `rulebook default`). Run
`ct_lint_spec.js`; no Red row may stay.

### D5. Implement the `IMPLEMENT` rows
`implement.md` for the app. Constants in the app's constants objects, the track call at the
row's moment with the failure path, `// CT spec <ID>` comment at each new callsite.

### D6. Tests
For each implemented or required-by-PRD row without a test: success fires once with its
properties; failure doesn't fire the success event; the PRD's "not on other openings" style
clauses as a negative test. Run with Gradle if a JDK is present; otherwise NOT_RUN in the PR.

### D7. Check
```bash
node <skill>/scripts/ct_spec_check.js --repo . --profile <app> --spec analytics/specs/<ticket-id>/ct_spec.csv --base origin/<base> --out-status analytics/specs/<ticket-id>/ct_spec.csv --pr-md <tmp>/ct_pr_section.md
```
PASS required: every row done, nothing unplanned or removed vs base.

### D8. Hand over
- One local commit on the feature branch: code, tests, the derived spec
  (`ct: CleverTap events for <TICKET-ID>`).
- PR section from `pr_template.md`: what was decided and why (with sources), what was already
  done by the developer, defaults taken, **Needs the PM**, **Suggestions not applied**, and the
  UAT line (which events Product should see in the CleverTap Test project, with which values).
- Tell the developer in a few lines; ask before pushing or editing the PR.

---

## Spec mode (a PM-written spec exists)

**I0. Locate.** `analytics/specs/<feature>/ct_spec.csv`; app profile and recipe; feature branch
and base.
**I1. Ready?** `ct_lint_spec.js` on the spec. Any Red: stop, the PM fixes it. Fill missing
`Spec ID`s.
**I2. Classify** every row against the code: `SKIP` · `ALREADY_DONE` · `IMPLEMENT` ·
`CONFLICT: <why>` (code or a newer decision disagrees, e.g. a cap on new names, a later PRD on
the same moment) · `BLOCKED: <question>` (or `IMPLEMENT; BLOCKED(<key>): …`). Show the table to
the developer. Over a third `CONFLICT`: stop, the spec is stale.
**I3–I5.** As D5–D7.
**I6. Hand over.** As D8, with `CONFLICT` / `BLOCKED` rows under "Needs the PM".
**I7. QA build (optional).** Tier 3 of `verify.md` against `expected_stream.json`.

---

## Don'ts

- Don't add an event a PRD clause forbids, even a useful one. Suggest it.
- Don't work from an old PRD version when a newer one sits in the comments.
- Don't instrument outside the branch's scope; don't fix unrelated tracking bugs.
- Don't send placeholder values; don't fire outcomes on tap.
- Don't hold up UAT for a PM question: default safely and list it.
- Don't merge, and don't push or edit the PR without the developer asking.
