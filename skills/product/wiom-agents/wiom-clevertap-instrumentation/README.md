# wiom-clevertap-instrumentation

A Claude Code skill for CleverTap events in Wiom's **CSP**, **Technician** and **Customer**
apps. It turns requirements into an event spec engineering can build from, checks every new
event against one shared rulebook, and can audit and test the events already shipped.

Existing events are accepted as they are. The rules apply to what is defined from now on.

## Who it's for

| Role | Use it to |
|---|---|
| **PM** | Turn a PRD or feature idea into events that answer the questions you want measured: drop-off per step, time per step, failure reasons |
| **Designer** | Share Figma frames and see which moments on each screen get tracked, and why some don't |
| **Developer** | Check an event before coding it (_"is `otp_resend_clicked` with `attempt_number` OK?"_) and get the exact firing moment and must-have properties |

## What it does

| Action | You give it | You get |
|---|---|---|
| **Instrument** | App + area, then requirements as a Figma link or frames, a PRD, or plain English; confirm the codebase | A requirements CSV with each event graded 🔴 / 🟡 / 🟢 |
| **Quick check** | One event name and its properties | A grade, a fix per issue, and a compliant name if needed |
| **Audit** | App repo (+ previous release, + optional CleverTap schema export) | Catalog of the events and user properties a version sends, diff vs the previous release, the sender of every event, and a 🔴 / 🟡 / 🟢 grade per triggered event |
| **Verify** | The spec or changed events, + a build | PASS / FAIL / NOT_RUN per event: code check, unit tests, a Maestro run on an emulator, live data |

### Instrument: input and output

**Input**
1. App and area: CSP / Technician / Customer, plus the module or flow (e.g. Customer → booking)
2. Requirements: Figma, a PRD, or a plain-English description of the workflow
3. Codebase: it names the repo and branch it will use, and you confirm
4. Optional: the latest CleverTap schema export, so it checks against the project's real
   event list and budget

There is no long interview. Anything the requirements leave open comes back as an open
question in the output.

**Output**
- `ct_spec_<feature>.csv`: one row per moment in the flow, in order, with:
  - the decision: no event / already covered / reuse / new value / new event
  - the event name and a plain-language instruction for the developer
  - properties, each with a type and allowed values, plus the must-haves
  - *fires when* and *do not fire when*
  - priority (P0 / P1 / P2) and the question the event answers
- `ct_spec_<feature>_lint.csv`: a 🔴 / 🟡 / 🟢 grade per event, with a fix for each issue
- `expected_stream_<feature>.json`: the expected event sequence, which Verify uses
- A short summary: new names, budget impact, open questions

## Objectives and rules

**Objectives:**
- every event answers a question
- numbers stay comparable across releases and redesigns
- we stay inside CleverTap's limits
- the data can be trusted

Key rules (full list with severities and checks in [`rules.md`](wiom-clevertap-instrumentation/rules.md)):
- **Reuse first.** A new event only when no existing event plus a property covers the moment.
- **Must-haves:**
  - the app's context keys: `module` + `screen` (CSP / Technician), or `flow` + `page_name` (Customer)
  - `execution_id` for task events
  - `entry_source` for "opened" events
  - result events fire only after the server confirms, and have a failure path
- **Naming:** snake_case and the app's own house style, no `_v2` / `_new` suffixes, no
  near-duplicates of existing names.
- **Continuity:** a redesign keeps the old event name and adds `flow_version`.
- **Limits:**
  - 512 events per CleverTap project; CSP and Technician share one project
  - above 85% of that, a new name must say why nothing existing fits
  - Customer app events must also fit Firebase's limits
- **Data quality:**
  - no placeholder values
  - events fire at the moment their name says
  - sensitive values need a stated reason
  - card numbers and CVV need explicit sign-off

**Grades:** 🔴 not handed over until fixed · 🟡 allowed with a written reason · 🟢 good to go.

## Files

| File | Purpose |
|---|---|
| [`SKILL.md`](wiom-clevertap-instrumentation/SKILL.md) | Intake and the actions, step by step |
| [`rules.md`](wiom-clevertap-instrumentation/rules.md) | The rulebook: ID, severity and a mechanical check per rule |
| [`app_profiles.md`](wiom-clevertap-instrumentation/app_profiles.md) | Per-app tracker facts: what's auto-attached, context keys, naming style, CleverTap project |
| [`naming_playbook.md`](wiom-clevertap-instrumentation/naming_playbook.md) | Reuse-first decision patterns |
| [`templates.md`](wiom-clevertap-instrumentation/templates.md) | Exact columns of every output file |
| [`verify.md`](wiom-clevertap-instrumentation/verify.md) | The four verify tiers |
| [`scripts/`](wiom-clevertap-instrumentation/scripts) | Node.js: catalog, version diff, schema reconcile, grading, spec checker, logcat check |

## Install

Requires [Claude Code](https://claude.com/claude-code) and Node.js.

Copy or symlink the unpacked skill folder into `~/.claude/skills/`:

```
ln -s <this repo>/skills/product/wiom-agents/wiom-clevertap-instrumentation/wiom-clevertap-instrumentation  ~/.claude/skills/wiom-clevertap-instrumentation
```

Or unpack the archive: `unzip wiom-clevertap-instrumentation.skill -d ~/.claude/skills/`.

Restart Claude Code, then ask, for example:
- _"I want to define events for the booking flow"_
- _"Is `otp_resend_clicked` with `attempt_number` an OK event?"_
- _"Audit CleverTap events for the CSP app"_
- _"Verify the restore events fire"_
