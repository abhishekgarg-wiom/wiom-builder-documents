# Standard PRD validation checks

Version 0.1 · 28 Nov 2026 · Draft for Dhruv

**What this is.** The checks engineering teams run on a PRD before they build, pulled from their two validation prompts and written as pass/fail tests. Use it to improve the Reviewer's `prd-review` skill in `revora-v3/`.

**Objective assumed** (not yet confirmed by Dhruv): a PRD from the agent workflow should pass engineering validation on the first round, because the Reviewer already catches what engineers would flag. If that holds, success = zero Critical or High gaps when engineering runs its prompts on a Reviewer-passed PRD.

**Not in this file.** Checks against OS rules. Those are in `02-os-checks.md`.

Contents: 1 Sources · 2 Five things to decide first · 3 Severity · 4 Check list · 5 The checks · 6 How to judge a gap · 7 Where I tightened the sources · 8 Left out on purpose

## 1. Sources

| Code | File | What it is |
| --- | --- | --- |
| S1 | `prd-validation-prompt.md` | General validator. Reads a Linear issue and its PRD. Checks story and acceptance criteria (AC) against each other, and the PRD for internal conflicts. |
| S2 | `Customer-OS-PRD-Validation.md` (`pva-v3`) | Customers-os validator. Twelve dimensions (V1 to V12), deep checks on flows and AC, a severity model, and OS checks. Only its non-OS parts are here. |

**v3 coverage** compares each check with the Reviewer's skills (`validation-review`, `prd-review`, `handoff-check`) and the PRD format (`formats/prd.md`):
- **Covered**: a Reviewer check already tests this at PRD review.
- **Partly**: tested in part, or only later (for example at the handoff check, after the PRD is final).
- **New**: nothing in v3 tests this.

## 2. Five things to decide first

These change the Reviewer more than any single check.

1. **The v3 PRD has no acceptance criteria.** Both engineering prompts centre on AC. S1 checks nothing else. In v3, requirements (`R1`, `R2`) must be pass/fail testable, and test cases (`TC`) only appear in the coding spec at step 9. So engineering will flag "no AC" on every v3 PRD (Critical in S2). Options: (A) add an AC section to the PRD, written with the owner, and run checks PV-11 to PV-21 on it; or (B) treat each requirement as its own AC and apply those checks to requirements. I lean to A: engineers read the PRD, not the coding spec, and the spec arrives too late to fix product gaps.
2. **The v3 PRD has no flows or diagrams.** S2 checks them in full on every run (PV-22 to PV-26). Adding them means a new PRD section and a Guide step.
3. **Only behaviour gaps block (S2).** v3 also blocks on a missing or untracked measure, a broken marker rule and a trace break. Engineering would cap those at Medium. That is fine, since v3 serves a different gate, but the Reviewer should label which blockers are behaviour gaps so the two results line up.
4. **Severity has four levels in both prompts, two in v3.** See section 3.
5. **Engineering keeps gap IDs stable across runs (S2).** v3 restarts IDs each review and matches by content. Not worth changing unless engineering will read Reviewer output directly.

## 3. Severity

| Engineering (S1 words / S2 level) | Means | v3 level |
| --- | --- | --- |
| Blocker / Critical | A builder would build the wrong thing on a core path, or the PRD has no AC | blocker |
| High | A builder would have to guess about behaviour | blocker |
| Medium | Missing detail that does not change behaviour on a core path | suggestion |
| Low | Wording, numbering, labels | suggestion |

**Core path** (S2): any path that touches money, service state, the CSP, a device, or what the customer sees.

## 4. Check list

| ID | Check | Highest severity | v3 coverage |
| --- | --- | --- | --- |
| PV-01 | Required sections present | Critical | Partly |
| PV-02 | Every item has a unique ID | Low | Covered |
| PV-03 | Matches the approved brief and decisions | High | Covered |
| PV-04 | Decisions made outside the PRD are written into it | High | Partly |
| PV-05 | Each line has one meaning | High | Covered |
| PV-06 | No vague words; numbers and limits given | High | Covered |
| PV-07 | Each term, value and unit means the same everywhere | High | Partly |
| PV-08 | States outcomes, not how to build | High | Partly |
| PV-09 | Every code or short name is defined | Low | New |
| PV-10 | No internal conflicts | Critical | Partly |
| PV-11 | AC exist | Critical | New |
| PV-12 | Each AC is testable | High | Partly |
| PV-13 | Each AC is specific | High | Partly |
| PV-14 | Each AC is correct | Critical | New |
| PV-15 | Each AC tests one behaviour | Medium | New |
| PV-16 | Each AC traces to a story or requirement | Medium | Partly |
| PV-17 | Story promises are all covered | High | Partly |
| PV-18 | Every rule has a "followed" and a "broken" AC | High | New |
| PV-19 | Every limit tested at and just past the edge | Medium | Partly |
| PV-20 | Every failure path and flow branch has an AC | High | Partly |
| PV-21 | No AC asks for what the story does not | Medium | Partly |
| PV-22 | Complex flows have a diagram | High | New |
| PV-23 | Diagram matches the text | High | New |
| PV-24 | Every change of state has a trigger; every timer a start and end | High | Partly |
| PV-25 | Every path ends in a named end state | Critical | Partly |
| PV-26 | Failure paths shown in flows | Medium | New |
| PV-27 | Edge cases covered | Critical | Partly |
| PV-28 | Every affected surface named, including old app versions | Medium | Partly |
| PV-29 | Non-functional needs stated | Medium | New |
| PV-30 | Data and migration stated | Medium | Partly |
| PV-31 | Dependencies and owners named | Medium | Partly |
| PV-32 | "Decide before build" items listed | Medium | New |

Count: 32 checks. Covered 4, Partly 18, New 10.

## 5. The checks

Each check gives: what it checks, pass, fail and severity, source, and v3 coverage with what to add.

### A. Structure and match

**PV-01 Required sections present**
- Checks: the PRD has a problem, goals, non-goals (out of scope), users, user stories, requirements, AC, success measures and rollout.
- Pass: each section exists and is not empty.
- Fail: a story, requirement, rule, flow or AC section is missing (Critical). A measure or rollout section is missing (Medium).
- Source: S2 V1.
- v3: Partly. The format check enforces every PRD heading except AC and flows, which the format lacks (see section 2).

**PV-02 Every item has a unique ID**
- Checks: each story, requirement, rule and AC has an ID, used once.
- Pass: every item has an ID; no ID repeats; every ID cited elsewhere exists.
- Fail: an item has no ID, an ID repeats, or a cited ID does not exist (Low).
- Source: S2 §5.2 step 1.
- v3: Covered (`prd-review` clarity, "IDs"). Add rules and AC once they exist.

**PV-03 Matches the approved brief and decisions**
- Checks: the PRD covers everything in the ticket summary (v3: the approved solution case), and conflicts with no resolved decision.
- Pass: each point in the brief maps to a story or requirement; no requirement contradicts a logged decision; open blockers are listed as open items.
- Fail: a brief point has no story or requirement, or a requirement contradicts a decision (High).
- Source: S2 V4.
- v3: Covered (`prd-review` check 4, case match). S2 also checks asks from teams whose services call this workflow (`consumer-feedback/`). v3 has no such input. Add only if those asks get written down somewhere.

**PV-04 Decisions made outside the PRD are written into it**
- Checks: a decision found in a comment, the handoff or the decisions log also appears in the requirements or AC.
- Pass: every decision that changes behaviour sits in a requirement or AC.
- Fail: a decision sits only outside the requirements. Record as "Decided, not yet in the PRD"; keep the original severity; ask for the PRD update, not the question again (High).
- Source: S2 §5.3.
- v3: Partly. `prd-review` 1b catches a decisions-log entry not in the requirements. It does not look at gate comments or owner replies. Add both.

### B. Clarity

**PV-05 Each line has one meaning**
- Checks: each requirement and AC can be read one way only.
- Pass: a second reader would build the same thing.
- Fail: you can write two different readings. Name both (High).
- Source: S1 "clear and unambiguous"; S2 V2.
- v3: Covered (`prd-review` clarity, "One meaning").

**PV-06 No vague words; numbers and limits given**
- Checks: no unmeasured words, and every limit has a number and a unit.
- Pass: no "fast", "smooth", "easy", "etc.", "as needed", "some", "soon" without a number; every limit, window and count has a value and unit.
- Fail: any such word with no number, or a limit with no value (High).
- Source: S2 V2.
- v3: Covered (`prd-review` clarity, "Testable"). Add "etc." and "as needed" to its word list.

**PV-07 Each term, value and unit means the same everywhere**
- Checks: each role, entity, status, number, threshold, unit and boundary is the same in every section.
- Pass: list each such item with every place it appears; all match.
- Fail: one item has two values or meanings, for example "48 hours" in a requirement and "2 days" in the failure table (High). Quote both places.
- Source: S1 "shared values and terms".
- v3: Partly. Clarity checks terms against the terminology files, not against the PRD's own other sections. Add the internal pass.

**PV-08 States outcomes, not how to build**
- Checks: each requirement and AC says what the customer sees, what the partner gets, the end state and by when. It does not say how.
- Pass: every path, failures included, has an observable outcome.
- Fail: a line names code, tables, endpoints or screen layout (High if it fixes a design choice, else Low). Or a line leaves the outcome to engineering, such as "tech will design it" (High). That closes nothing.
- Source: S2 §5.2 "behaviour, not implementation"; §5.3 "outcome, not mechanism".
- v3: Partly. Clarity catches how-to-build. But 1b sorts some gaps as "engineering question" and makes them suggestions. Add: an engineering question that leaves an outcome unstated stays a product blocker.

**PV-09 Every code or short name is defined**
- Checks: each code, short form or label (for example `P10`) has a meaning in the PRD or the terminology files.
- Pass: every code is defined.
- Fail: a code has no definition (Low).
- Source: S2 §5.4.
- v3: New.

### C. Internal conflicts

**PV-10 No internal conflicts**
- Checks four pairs: AC against AC; story against AC; story against itself; any section against any other (requirements, failure behaviour, rollout, data changes).
- Pass: no two statements require things that cannot both be true.
- Fail: two statements clash on a rule, value, limit, role, state or order of steps. Name both, say what each says and why both cannot hold (Critical if on a core path, else High).
- Source: S1 "internal conflicts"; S2 V3.
- v3: Partly. The gap finder and 1b catch some conflicts, but nothing compares pairs on purpose. Add a pass that checks each pair.

### D. Acceptance criteria

All of these depend on the decision in section 2, point 1.

**PV-11 AC exist**
- Pass: every requirement has at least one AC in the PRD.
- Fail: the PRD has no AC (Critical).
- Source: S1 (whole prompt); S2 §5.2.
- v3: New.

**PV-12 Each AC is testable**
- Pass: each AC names a starting state, an action and a result someone can observe.
- Fail: any of the three is missing, or the result cannot be seen or measured (High).
- Source: S1 "objectively testable"; S2 §5.2.
- v3: Partly (clarity checks requirements are pass/fail).

**PV-13 Each AC is specific**
- Pass: each AC gives exact values, states, messages and times.
- Fail: the AC says "an error shows", "within a short time" or similar (High).
- Source: S1 "complete enough to build and test"; S2 §5.2.
- v3: Partly.

**PV-14 Each AC is correct**
- Pass: each AC agrees with its requirement, the rules, the flows and logged decisions.
- Fail: it contradicts any of them. This makes it wrong, not weak (Critical on a core path, else High). Quote it, say what is wrong. The Reviewer does not propose new wording (v3 rule); engineering's S2 does.
- Source: S2 §5.2.
- v3: New.

**PV-15 Each AC tests one behaviour**
- Pass: one action, one result per AC.
- Fail: an AC bundles two behaviours. Ask to split it (Medium).
- Source: S2 §5.2.
- v3: New.

**PV-16 Each AC traces to a story or requirement**
- Pass: each AC names the requirement it tests, and that requirement exists.
- Fail: an AC names none, or a wrong one (Medium).
- Source: S2 §5.2.
- v3: Partly. Done for coding-spec test cases at the handoff check, not for the PRD.

**PV-17 Story promises are all covered**
- Pass: each story has a requirement, and each requirement has an AC.
- Fail: a story or requirement has no AC (High).
- Source: S1 "the story's promises must be covered by AC"; S2 §5.2 coverage.
- v3: Partly. IDs check that every requirement sits in a story; nothing checks the other way.

**PV-18 Every rule has a "followed" and a "broken" AC**
- Checks: business rules, limits, guardrails and constraints.
- Pass: each rule has one AC for when it holds and one for when someone breaks it.
- Fail: either is missing (High).
- Source: S2 §5.2.
- v3: New.

**PV-19 Every limit tested at and just past the edge**
- Pass: each number, limit and window has an AC at the limit and one just past it.
- Fail: either is missing (Medium on a secondary path; High on a core path).
- Source: S2 §5.2.
- v3: Partly. The handoff check demands these edge cases in the coding spec, after the PRD is final. Move it to PRD review.

**PV-20 Every failure path and flow branch has an AC**
- Pass: each failure, each branch and each change of state in a flow has an AC.
- Fail: a core failure path has no AC (High); a secondary one (Medium).
- Source: S2 §5.1, §5.2.
- v3: Partly. The PRD's `## Failure behaviour` table lists failures; nothing checks each has a test.

**PV-21 No AC asks for what the story does not**
- Pass: each AC asks only for behaviour the story or a requirement states.
- Fail: an AC adds behaviour no story or requirement holds (Medium), or behaviour against a story (treat as PV-10).
- Source: S1 "AC must not require behaviour absent from the story"; S2 "orphan AC".
- v3: Partly. Case match catches scope beyond the approved case, not beyond the PRD's own stories.

### E. Flows and diagrams

**PV-22 Complex flows have a diagram**
- A flow needs one when it has any of: 3 or more steps or branches; more than one actor or system; an entity changing status; timers, windows or retries; data moving between systems; rules on combined conditions.
- Pass: each such flow has a diagram, or a numbered list detailed enough to stand in for one.
- Fail: a flow with several actors, a status change or money has no diagram and the text is unclear (High). Diagram missing but text clear (Medium). The core flow is not defined at all (Critical).
- Source: S2 §5.1.
- v3: New. The PRD format has no flow section.

**PV-23 Diagram matches the text**
- Pass: every step, actor, branch, name and number in the diagram matches the text, with nothing extra.
- Fail: the diagram contradicts the text, the rules or the AC (High). Only labels differ (Low).
- Source: S2 §5.1.
- v3: New.

**PV-24 Every change of state has a trigger; every timer a start and end**
- Pass: each change of state names what causes it; each timer names when it starts and when it stops.
- Fail: either is missing (High).
- Source: S2 §5.1.
- v3: Partly. Clarity demands a time limit and outcome on every wait, but not a start event or a trigger for each change.

**PV-25 Every path ends in a named end state**
- Pass: every path, failures included, ends in a named state. None ends in "unknown".
- Fail: a money or device path has no end state (Critical); another path (High).
- Source: S2 §5.1.
- v3: Partly (clarity, "unbounded waits").

**PV-26 Failure paths shown in flows**
- Pass: each flow shows timeout, failure, duplicate, offline and partner-down paths where they can happen.
- Fail: a flow omits a failure path the text covers (Medium) or that nothing covers (see PV-27).
- Source: S2 §5.1.
- v3: New.

### F. Edge cases

**PV-27 Edge cases covered**
- Checks each requirement against this list: errors; retries; timeouts; offline; two actions at once; the same action twice; payment failure and refund; partner outage; empty, first-time and at-limit states; who may not do it and what happens when they try; what must never happen.
- Pass: for each case that can happen, the PRD states the outcome. A case that cannot happen needs no line.
- Fail: a case that can happen has no stated outcome (Critical on a money or device path, High on another core path, Medium otherwise).
- Source: S2 V7; v3 persona sweep.
- v3: Partly. The 1b persona sweep covers failure, permission, two at once, twice, must-never-happen. Add timeouts, offline, payment failure and refund, partner outage, and empty, first-time and at-limit states.

### G. Impact and engineering detail

These are Medium at most in S2: they never block alone. v3 treats an unnamed affected area as a blocker, which is stricter; keep it.

**PV-28 Every affected surface named, including old app versions**
- Checks: backend, customer app, partner app, web, router firmware, CSP and ISP partners, data, billing, support. (S2's list is for customers-os; use the systems the change touches.)
- Pass: each affected surface is named and its change described; old app and firmware versions still in use have a stated behaviour.
- Fail: a surface is missing (v3: blocker), or old versions are not covered (Medium).
- Source: S2 V6.
- v3: Partly. "What else could break" finds affected areas in code. Add the old-version test.

**PV-29 Non-functional needs stated**
- Checks: scale, response times, security, personal data and how long it is kept, audit trail, monitoring, feature flag, rollback.
- Pass: each need that the change affects has a stated target or a reason it does not apply.
- Fail: a need the change affects is silent (Medium).
- Source: S2 V8.
- v3: New. The PRD has `## Rollout` and `## Engineering view` but no check reads them for this.

**PV-30 Data and migration stated**
- Pass: new data, changes to existing records, events and reporting each have a line in `## Data changes`, or "none".
- Fail: the change creates or alters data and the PRD is silent on existing records (Medium).
- Source: S2 V9.
- v3: Partly. The section exists; no check reads it.

**PV-31 Dependencies and owners named**
- Pass: each team, partner and outside service the change needs is named, and each open decision has an owner.
- Fail: one is missing (Medium).
- Source: S2 V10.
- v3: Partly (`## Who it affects`, open items "For").

**PV-32 "Decide before build" items listed**
- Checks: Medium items that need a named person's decision before coding starts, such as an outside capability nobody has confirmed, an exception to a rule, or money owed to customers.
- Pass: each one is listed apart, with an owner and a date.
- Fail: such an item is buried among suggestions (Medium).
- Source: S2 §5.3.
- v3: New. Fits as a column or tag on suggestions.

## 6. How to judge a gap

These rules apply across all checks.

| # | Rule | Source | v3 |
| --- | --- | --- | --- |
| J1 | **Behaviour test.** Before marking Critical or High, ask: would a builder have to guess, or build the wrong thing, about what the customer, a partner or the system does? If not, cap at Medium (Low for wording). | S2 §5.3 | Partly: v3 blocker rule is broader (section 2, point 3) |
| J2 | **Search before you say "missing".** Search the whole PRD for the term and its synonyms. Quote the closest text and say why it falls short. If it is there, drop or narrow the gap. | S2 §5.3 | New |
| J3 | **Check everything.** Review every story and every AC; do not stop at the first gap. | S1 | Covered (each check runs in full) |
| J4 | **Evidence or no gap.** Every gap cites where it is (or "missing") and its evidence. Never invent requirements or fix the PRD. | S1, S2 §5.4 | Covered (`AGENTS.md` §6) |
| J5 | **Each gap carries:** a plain title; where (both items, for a conflict); what is wrong; why it matters; severity; one decision question, as "Option A or Option B?" where possible. | S1, S2 §5.4 | Partly: v3 has no "why it matters" and asks for "what a fix must achieve", not a decision question. Add both. |
| J6 | **Readable without the PRD.** A teammate who has not read the PRD can act on each gap without asking. | S1, S2 §5.4 | Partly (`writing-rules.md`) |

## 7. Where I tightened the sources

Places the prompts were vague, and how the checks above make them testable. Challenge these.

- S1 "complete enough to build and test" did not say what complete means. PV-12 and PV-13 spell it out: starting state, action, observable result, exact values.
- S1 "only one reasonable interpretation" had no test. PV-05 makes it: you can write two readings, or you cannot.
- S1 "shared values and terms" is turned into a listing pass in PV-07, so the agent compares every place a value appears.
- S2 V8 lists non-functional needs with no rule for when a PRD must state one. PV-29 asks only for needs the change affects, with a target or a reason it does not apply. Still loose: "affects" needs judgement. A tighter rule would need engineering to name thresholds.
- S2 V6's surface list is specific to customers-os. PV-28 generalises it to the systems the change touches.
- S2 caps "every affected surface named" at Medium. v3 makes it a blocker. I kept v3's level because unnamed areas are what break in production.

## 8. Left out on purpose

These parts of S2 are run mechanics, not checks on the PRD. v3 handles them its own way.

- Run only when the ticket is in Todo; skip if nothing changed (fingerprint). v3: Revora routing, and "reviewed twice at one version" blocks.
- Check the handoff file is in sync with the ticket. v3 has no handoff file.
- Commit the report to git, move the Linear status, reassign. v3: Revora and the Guide do this.
- Times in IST; redact personal data. Worth adding the redaction rule to `AGENTS.md`.
