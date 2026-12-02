# PRD standard

Version 1.5 · 2 Dec 2026 · Read by: Guide (`prd-specify`, `prd-concept`, `prd-resolve-findings`), PRD Validator. Owner: workflow owner.

**What this is.** The one standard a PRD and a change request are written to and checked against. The Guide writes to it and walks it before asking for review. The PRD Validator checks against it, in a fresh context. Nothing else grades a PRD inside the workflow.

**Goal.** When the Validator passes a PRD with zero Critical and zero High findings in two fresh runs, and the OS reviews in scope have no open conflict, engineering's own validation also finds zero Critical and zero High (`contract#objective`).

**Where it came from.** Engineering's `01-standard-prd-checks.md` (PV-01 to PV-32) merged with our former PRD review dimensions, de-duplicated; engineering's rule won every conflict. The trace from each source rule to a check, and the conflicts settled, are in `revora-v4/redesign/prd-review-list.md`. OS rule checks are not here: they belong to the OS agents.

## What a PRD holds

The PRD says why and what, never how to build. It cites no code; code facts travel beside it.

Sections, in order (exact headings in `formats/prd.md`): Problem and why now; Who it affects and size; Goals, measures and guardrails; Options considered; Scope, out of scope and later; Risk, check metrics, side effects and tradeoffs; User stories; Requirements; Acceptance criteria; Flows; States and lifecycle; Edge cases and failure behaviour; Values, units and terms; Affected surfaces and dependencies; Existing records on day one; Data and reporting; Rollout and non-functional needs; Decisions log; Engineering questions; Carry into solutioning; Open items and overrides; Review answers.

- **Size line** in the header: `**Size:** <words> words · <n> AC`. It is for information; there is no growth limit.
- **Acceptance criteria** table: `| ID | Requirement | Kind | Given | When | Then |`. Kind is `normal`, `rule held`, `rule broken`, `at limit`, `past limit`, `failure` or `branch`.
- **Flows and states:** Mermaid only.
- **Engineering questions** carry `Decide before build: yes | no`; a `yes` row names who decides and by when. They never block.
- **Carry into solutioning:** Medium and Low findings the Guide chose not to fix, each with its finding ID and one line. Engineering reads them; they do not block.
- **Design brief:** written alongside the PRD. Each item cites R, US or AC IDs and says what each screen or message must do, not how it looks.

## One home for each rule

Why: in C3 and C5 a fix changed a rule in one place and left the old wording where it was restated, and the next review found a new blocker each time.

- Each rule, limit and must/never statement is written in full once, in one R row: its home. Each value, unit, window and term is written once, in one V row.
- A case's outcome has its home in its `## Edge cases and failure behaviour` row; a status change has its home in the transitions table. Where a rule or value decides a case's outcome, the edge row cites it (`as R5`) and adds only what is particular to the case.
- Everywhere else (flows and their diagram nodes, states, edge rows, surfaces, existing records, rollout, data, decisions log, design brief items and states) cites the home by ID (`R4`, `V2`) and adds only what is particular to that place. It never rewords the rule.
- An R row or AC that uses a value writes the number with its ID, `24 hours (V3)`, so one search for the ID finds every use.
- A diagram node or design brief item that needs a number writes it with its ID (`2 days before the end (V9)`). In the phase 1 test a diagram node and the brief kept an old limit after a fix.
- An AC states exact results (V11). It is a test of a rule, not a second home for it: its Requirement column names the home.
- Decisions-log rows and open-item rows (defaults above all) give the reason and cite the home by ID; they never restate the rule or the number. In the re-test a fix changed a value in its V row and left the old value in an edge row, a decisions-log row and a default row, and the next round found it each time.
- **One meaning for each state.** When a term or state has a name in an OS and a different record in code (an OS state, a status field, a ticket), its V row names the one record builders read to decide it, and what each other record means for it. In the re-test "closure open" pointed to three records that disagree for one case, and both engineering graders rated it High.

## Bugs and today's behaviour

Why: in C2 to C5 about 6 of 15 engineering Critical or High gaps came from today's system (old app builds, legacy paths, existing quirks), not from the change.

- A bug or quirk in code belongs in the PRD only if it causes the problem, or the change runs through it (the new behaviour reads, writes or depends on that code). Then the PRD says in one line whether it is kept or fixed, and why. Fix it only if the change breaks without the fix.
- Everything the change does not touch keeps today's behaviour. The PRD need not state it, and the Validator raises no finding on it. This includes old app versions and surfaces that do not read or show what the change alters.
- Old app versions that do read what changes get one line per version group in `### Affected surfaces`: what they show after the change.

## Essential AC

Why: the old rule (a pass and a fail AC for every rule, limit, failure path and branch) grew PRD c from 36 to 58 AC with the same 12 rules, and every extra AC was one more place for a rule to drift.

An AC is **essential** if building it wrong would do one of these:
1. give a wrong amount of money to anyone;
2. block, or wrongly give, service, access or a device;
3. lose or corrupt a record;
4. break the main path of the change for its users;
5. fail in a way users meet often: at least weekly at today's volume, or about 1 in 100 attempts or more (a guess to tune with use).
6. break a branch that a common user action starts during the change's window: a recharge, refund, cancel, transfer, closure or device pickup (in the phase 1 tests both engineering graders asked for the recharge, closure, pickup and transfer AC the Guide had cut).

An AC is **optional**, and is cut, if it only tests: a rare case that needs two unlikely things at once; how something looks or reads; something another AC already tests; behaviour the change does not touch; or an internal step no user or partner sees.

- Every rule on the main path has one essential `rule held` AC. It gets a `rule broken`, `at limit` or `past limit` AC only when that AC is essential.
- Every essential AC names the rule it tests in its Requirement column. One AC may test one rule across a small table of inputs (at limit, past limit, empty) in its Given and Then.
- A case that can happen still needs a stated outcome (V15). It needs an AC only when that AC is essential.

## Pending OS changes

A part of the slice that waits on a change to an OS rule is settled with the OS owner before Gate 1: the OS owner answers option A (match the OS) or option B (the OS will be amended). A part with no OS-owner answer at Gate 1 leaves the first slice.

- Option B keeps the part in the slice. The PRD names the amendment as a dependency (`### Dependencies`, Owner: the OS owner by name, from `shared/os-owners.md`) and is written as if the amendment is in.
- The open item for a B answer keeps Status `open`, For `OS owner`, and its Item starts `B agreed <date>:`, then the amendment. It moves to `confirmed` only when the OS file has changed.
- OS-owner findings that only restate the pending amendment do not start a review round. Once a PRD round has no other blocking finding, the Guide posts Gate 2 with the amendment listed as a blocking dependency. Gate 2 may approve the PRD; the run reaches `approved` only once the amendment is merged (`blocked: waiting on OS change` until then).
- Why: in the phase 1 test the core of the idea waited on an amendment the OS owners had agreed to. Cutting it would have emptied the PRD, and three review rounds ran against a finding no PRD change could close.

## How to run the checks

1. **Fresh context.** Run with no memory of how the PRD was written. In the autopsy, every review run inside the writer's context said "ready", and engineering then found up to 10 Critical or High gaps. A review that is not fresh does not count.
2. **Run the items in order.** Items V01 and V02 build the lists (stories, requirements, AC, rules, limits, flows, states, values, terms, decisions) that later items use. Each item names what it owns, so the same gap is raised once, under the first item that owns it.
3. **Change request.** Run X0 first. If the change still fits the small path, run only the checks marked "CR: y". If not, the result is `full-path` (or `simpler-option`) and no other check runs.
4. **Judging rules for every item** (E: J1 to J6, plus one of ours):
   - J1 Behaviour test and two builds (`standards/severity.md#tb10`) before Critical or High; write Build A, Build B and Seen in the finding.
   - J2 Search before you say "missing". Search the whole document for the term and its synonyms. Quote the closest text and say why it falls short. If it is there, drop or narrow the finding.
   - J3 Check everything. Every story, requirement and AC. Never stop at the first gap.
   - J4 Evidence or no finding. Every finding cites where it is (or "missing") and its proof: a quote, `repo@SHA:path:line`, or a query with filters and run date. Never invent a requirement.
   - J5 Each finding carries: a plain title; where (both places for a conflict); what is wrong; why it matters; severity and the severity rule that fired (`standards/severity.md`); one decision question, as "A or B?" where possible. For a wrong or untestable AC, you may add proposed wording, marked "proposal, not a decision".
   - J6 A teammate who has not read the PRD can act on each finding. Every code gets its meaning in brackets the first time in each finding: `P10 (24-hour pending-payment window)`.
   - J7 (ours) "Does not apply" needs proof. Say why the case cannot happen, from the document or from code.
5. **Code is evidence, not the subject.** The Validator reads code to find what the PRD leaves out or gets wrong. It never reviews the code's design (P2 scope rule). Findings are always about the PRD.
6. **No personal data or secrets** in any finding. Write `[redacted]` (P1).
7. **Scope of findings.** Raise no finding on behaviour the change does not touch (`#bugs-and-todays-behaviour`), and never ask for an optional AC (`#essential-ac`).
8. **Overridden items.** If the run state marks a finding as overridden by the owner, still report it, with Status `overridden` and the reason. It does not block: a gate decided it. Engineering does not read our overrides and may raise the gap again, so the gate sees it.

## The checks

<a id="which-check-owns-a-gap"></a>**Which check owns a gap** (so runs a and b file it the same way): a path or state with no named end state belongs to V14; a case that can happen with no stated outcome belongs to V15; V06 owns only an outcome left unstated where no state or edge case applies. On a change request, an unlisted caller fails X0 item 4 (`full-path`); V16 runs only when X0 holds. Two values, units or meanings for one thing → V07 (its K2 clause applies when the two give different money, device or customer-told results). Two statements that cannot both hold, where the clash is not a value or term mismatch → V08. One line with two readings → V05. An AC whose start, action or result is missing or vague → V11; an AC that contradicts its own requirement → V12; a diagram that contradicts the text → V13. For V13, the Guide writes Mermaid (`formats/prd.md`); the Validator also accepts a numbered list detailed enough to stand in for a diagram, as engineering does.


18 checks plus one routing step. "Code: y" means the check needs code reading. "CR: y" means it also runs on a small change request. Severity guidance points to the rules in `standards/severity.md` (K = Critical rules, H = High rules, M = Medium caps, L = Low).

### Step 0. Routing (change request only)

<a id="x0"></a>**X0. The change still fits the small path**
- Check: re-derive, from code yourself, the seven small-change bar items in `standards/small-change-bar.md` (one workflow, nothing new, no money or custody or entitlement or legal meaning or OS rule, every caller listed, behaviour fits in AC with no open question, a real rollback, worth doing with risk not high). Then one more: is there a simpler option, or does something that exists already do this (a bug fix, a config value, an existing feature)? Search code and config yourself. The Concept Reviewer does not run on the small path, so this is the only check of it.
- How to judge: any bar item fails, or you are unsure, or risk is high on scope, impact area or undo → the result is `full-path`. Write which bar item failed, with your search and the location. Bar item 3 and item 7 are judged as `standards/small-change-bar.md` says (OS part by the OS agents; item 7 by presence and agreement with code).
- Simpler option: a workable option on a lower rung of the ladder than the change (`standards/smallest-change.md#the-ladder`) that the change request's own M1 reasoning applies to unchanged → the result is `simpler-option`, with the option and its evidence. If the run state or decisions log shows the owner already kept the change over that option, record it in the X0 row and do not return `simpler-option` for it again, unless you name new evidence (`contract#findings`, re-raising).
- Severity: none. This is a routing result, not a finding. A failed bar means the short list cannot catch what a builder needs (flows, states, reach), so the document goes to the full path.
- Code: y · CR: y (only) · Sources: D small-change-bar C1–C8; D risk-check-metrics C1–C4 (rating only); D simpler-option (Dhruv, 30 Nov).

### Group 1. Shape and inventory

<a id="v01"></a>**V01. Every required section is there and filled**
- Check: the document has every section its format needs, in order, none empty. For a PRD: problem, goals, out of scope, users, stories, requirements, AC, flows (or a reasoned "none needed"), states, edge cases, values, surfaces, data, rollout and non-functional needs, measures.
- How to judge: a section with only "TBD", or "n/a" with no reason, counts as empty. A PRD that is missing or cannot be read is one finding.
- Severity: story, requirement, AC, core flow, states or edge-case section missing or empty, or no PRD at all → K1. Measure or rollout section missing → M.
- Code: n · CR: y (the change request's own sections) · Sources: E PV-01; D completeness C1; P1 V1, P1 §3 "PRD missing".

<a id="v02"></a>**V02. Every item has an ID, and every code is defined**
- Check: list every story, requirement, rule (business rules, guardrails, limits, rulings, and owner overrides that change behaviour), AC, flow, state, value and decision. Each has an ID used once; every cited ID exists; every code or short form is defined in the document or the terminology files.
- How to judge: give unnumbered items a temporary ID (`R?1`, `AC?1`) so later items can cite them. Keep the full inventory: V08 to V15 use it.
- Severity: L.
- Code: n · CR: n · Sources: E PV-02, PV-09; D requirement-ac-quality C1, C5; P1 §5.2 step 1, §5.4 codes.

### Group 2. Matches what was agreed

<a id="v03"></a>**V03. Matches the approved concept, its scope, its decisions and real consumer asks**
- Check: every point of the approved concept (problem, each measure, each part of the first slice and the solution) maps to a story or requirement. No requirement contradicts a logged decision, a gate decision or an answered open item. Nothing past the first slice, nothing the concept puts out of scope or later, and no higher rung than the one chosen, unless a gate decision is recorded. Values carried from the concept (baselines, targets, limits, windows) are the same, or a decision row says who changed them. Every open blocker the PRD knows of is listed as an open item. Where a consumer-feedback file exists for this workflow, or for a service that calls it, each ask is met or answered.
- How to judge: one row per concept point. Out-of-scope and gate rulings count as decisions. A consumer ask the PRD leaves open is a finding only if the PRD is still open on that choice (customers-os precedence: an accepted PRD rule wins).
- Severity: a concept point with no story or requirement, or a requirement that contradicts a decision, scope ruling or carried value → apply J1: if a builder would build the wrong thing on a core path → K2; would build something not agreed or must guess → H7. Missing consumer ask with no behaviour impact → M. Scope added past the slice because an OS review asked for it, with the behaviour fully stated → M, Who answers `gate`.
- Code: n · CR: n · Sources: E PV-03; D completeness C2, consistency C6, scope-bound C1–C4 and C6; P1 V4.

<a id="v04"></a>**V04. Decisions made outside the requirements are written into them**
- Check: list every decision found outside the requirements and AC: the decisions log, answered open items, gate files, owner answers, review answers. Each one that changes behaviour sits in a requirement or AC.
- Also check every open item of Kind `default`, every cut, every decisions-log row that replaces an earlier one, and every R, AC or D that cites an owner answer, against the answer's source text (the owner's post or chat message in the packet, not the run state's summary): dates, start points and scope words must match, and none may reverse one (`standards/owner-decisions.md#no-reversal`). Also compare owner-answer rows with each other: two answers that cannot both hold are a V08 conflict, Who answers `owner`. A default or gate item that changes an answer because code cannot build it is a reversal (`#cannot-build`). A finding the latest version closed counts as closed only if its fix reverses nothing.
- A decision the PRD body states (Scope, Values, Flows) is in the PRD: a missing R or AC for it belongs to V09 or V10, not here.
- How to judge: title the finding "Decided, not yet in the PRD"; a reversal is titled "Reverses an owner answer" and quotes both. Ask for the PRD update, not the question again. Keep the severity the gap would have without the decision.
- Severity: a builder reading only the requirements and AC would build the old behaviour → H7 (K2 if that wrong build is on a money or device path). A default, cut or replacing row that reverses an owner answer → H7 (K2 on a money or device path). Otherwise M.
- Code: n · CR: n · Sources: E PV-04; D consistency C5; P1 §5.3 "decisions outside the PRD".

### Group 3. Each line is clear

<a id="v05"></a>**V05. Each line reads one way, with numbers, units and defined boundaries**
- Check: each requirement and AC can be read one way only. No vague word ("fast", "smooth", "easy", "etc.", "as needed", "some", "soon", "quickly", "relevant", "appropriate") without a number. Every limit, window and count has a value and unit. Every period, window, day or record an item belongs to is defined, and "previous", "current", "today" have one meaning.
- How to judge: try to write two readings a builder could act on. If you can, name both. Test especially: who exactly gets or sees it; "once" against "until dismissed"; ordering, caps and how ties break; which records a term covers. Trace in code every term defined as "existing", "as today", "unchanged" or by an engineering question to every place that decides it: each caller of the guard, and each job or scheduler that applies it (`code-reading.md#terms`). Two places that can disagree is two readings, even when one enum looks like the answer (C1: "install under way" had a lifecycle state and a separate refund check). A state word used as a boundary ("installed", "not installed", "ended") must map to one named state. A term whose V row names no single record to read, where code holds two or more that can disagree, is two readings (`#one-home-for-each-rule`, one meaning for each state).
- Severity: two readings, a missing number or an undefined boundary that passes TB10 on a main path → H1. A term whose code places disagree and decide which people, bookings or amounts are affected → H1. A field, term or list that a main-path rule depends on, left undefined (what the server sends, which deductions count, which money a shared label names) → H1, even where it looks like copy or a secondary detail: engineering rated these High on b in every round. A value taken by name from another PRD, an OS or live config → M, listed as decide before build (engineering rated the WF-03 retry window Medium in 3 of 3 runs). An open list or term on a secondary path (`severity.md#tb2`) → M. A reading the requirements and AC rule out → L.
- Code: y (term to code mapping) · CR: y · Sources: E PV-05, PV-06; D requirement-ac-quality C2, C3; D consistency C1e; P2 "clear and unambiguous"; A e G-003.

<a id="v06"></a>**V06. Every path states its outcome, not how to build it**
- Check: each requirement and AC says what the customer sees, what the partner gets, the end state, and by when. Every user action (tap, link, button, notification) says what it opens or where it leads. Nothing that a user sees is handed to engineering or left as an open question.
- How to judge: read the engineering questions and open items too. An engineering question that decides something a user sees (which screen, which amount, which window) is an unstated outcome. So is any core-path term whose meaning waits on a decide-before-build question, whatever the code shows today. "Tech will design it" closes nothing. A line that names code, tables, endpoints or layout is a separate, smaller issue. Check in code that a named destination exists today.
- Severity: an outcome left unstated or handed to engineering → H1. A line that fixes a design choice → H1 (engineering's PV-08; it wins over P1's Medium cap); a line that only names a mechanism → L.
- Code: y · CR: y · Sources: E PV-08; D requirement-ac-quality C4, completeness C9 (substance), C10; P1 §5.3 "outcome, not mechanism"; A e G-003.

<a id="v07"></a>**V07. Each value, term, role, state and unit means the same everywhere**
- Check: list every role, entity, status, number, threshold, unit, window and boundary, with every place it appears (stories, requirements, AC, flows, states, edge cases, values table, rollout, data, measures). All places match. Each values-table term is used in every AC with the same meaning, no wider and no narrower. Role and state names map to one role or state in the code and terminology files.
- How to judge: quote both places. A synonym with the same meaning is wording. One word for two things, or two values for one thing, is a real finding. Also list each rule or value written out in full outside its home (`#one-home-for-each-rule`) without its ID, in edge rows, decisions-log rows, open-item rows and diagram nodes too: same meaning → L, cheap fix "cite R<n> instead"; different meaning → as below.
- Severity: two values or meanings that change behaviour on a main path → H1 (K2 if the two values would give different money, device or customer-told results). A PRD name that maps to no code state, where the PRD's own definition fixes the behaviour → M (mapping is solutioning, TB9). A name that maps to two code states that behave differently for the customer or CSP → V05, H1. A label set missing kinds → M (copy). Same meaning, different word → L.
- Code: y (role and state names) · CR: n · Sources: E PV-07; D consistency C1, C1b, C3, C7; D flows-states C6; P1 §5.2; P2 "shared values and terms".

### Group 4. No conflicts

<a id="v08"></a>**V08. No two statements clash**
- Check: compare on purpose, pair by pair: AC with AC; story with AC; story with story; and every section with every other (requirements, flows, states, edge cases, values, surfaces, rollout, data, non-functional needs, decisions log, worked examples). Two statements that cannot both be true on a rule, value, limit, role, state or order of steps is a conflict. Worked examples must add up (an amount that is not count × rate is a conflict).
- How to judge: name both items, what each says, and why both cannot hold. Give extra care to rules added in the latest version: check each new or changed rule against every older rule and every owner answer (the autopsy found 7 of 23 Highs were made by fixes). Then run the overlap pass: for every pair of rules with a condition (if, when, unless, on failure, while offline, on old versions) that act on the same figure, screen, message or state, ask whether both conditions can be true at once and whether the outcomes differ. Failure and fallback rules always form their own group (for example "refresh fails" with "one source fails", "saved data" with "partial failure"). For worked examples, list every AC that carries a money figure and its sum. Record how many pairs you compared in each group. Two AC that cannot both pass on one input on a main path are a conflict (K2), even when the cause looks like wording (C4: an AC read as "made time" failed the renewal case another AC required, and engineering rated it High while we rated it Medium). A per-AC mismatch with its own requirement belongs to V12; a diagram mismatch belongs to V13.
- Severity: before K2, name the moment both statements apply and the two results (TB10). If their triggers can never be true at the same moment, so they apply one after another (a loading rule, then a failure rule), it is not a conflict: at most an unstated outcome (V06). If any one moment can meet both triggers (a refresh where one source fails on a phone with saved figures), it is a conflict even when each rule reads fine alone (C1: R18 against R19, missed under the looser wording). In the `checks` evidence, write for every failure and fallback pair the moment you tested and why it does or does not meet both triggers. If one side is an AC or worked example that fixes the exact result and the other is a general rule that result fits, there is one build: L. A conflict on a main path → K2; a money worked example that does not add up stays K2. A conflict on a secondary path (`severity.md#tb2`) → M (engineering rated all six such clashes Medium in C1 and C2). Off the core path, changing what a customer or CSP sees → H5. A decisions-log row a later requirement replaced, or an AC whose test setup cannot happen, while the requirements and other AC are clear → M (C1: engineering rated these Low or Medium). A rollout step that waits on a measure over a window it cannot read → M.
- Code: n · CR: y · Sources: E PV-10; D consistency C4, C1d, C8; D edge-cases C6; P1 V3; P2 internal conflicts; A b G-004, b G-020, b G-023, e G-001.

### Group 5. Acceptance criteria

<a id="v09"></a>**V09. Every story, requirement and promise has AC**
- Check: each story has a requirement; each requirement has at least one AC; each promise a story makes is kept by its requirements and tested; each item a requirement lists (each kind, line, role, case) is exercised by some AC where that AC is essential (`#essential-ac`).
- How to judge: build the coverage matrix from the V02 inventory: story → requirements → AC. An AC cited that does not test the promise counts as none.
- Severity: no AC in the document → K1. A story or requirement with no AC → H2. One listed item left out of every AC, where that AC would be essential → M.
- Code: n · CR: y (each behaviour row in a change request counts as a promise) · Sources: E PV-11, PV-17; D requirement-ac-quality C6, C12; P1 §5.2 coverage; P2 "story's promises covered".

<a id="v10"></a>**V10. Every rule has its essential AC, and no AC is optional**
- Check: list every business rule, guardrail, constraint, and every statement anywhere with "must", "never", "only", "always" or "at most". Each rule on the main path has one AC where it holds. Then, for each limit, failure path, branch, change of state and edge-case row, decide whether its AC is essential (`#essential-ac`): if essential, it has an AC that tests that outcome; if optional, it has none. Also list every AC in the PRD that is optional.
- How to judge: one row per rule, per limit, per failure path, with `essential` or `optional` and which of the six tests made it essential. Search the whole document for rule words, not only requirements and AC. Check that the cited AC really tests the case (in the autopsy an edge check passed on an AC that tested something else). Optional AC go in one Low finding titled "Optional AC to cut", listing their IDs and why each is optional.
- Severity: a rule, limit, failure path or branch whose outcome is stated nowhere goes to V06, V14 or V15, not here. With the outcome stated: no held AC for a rule on a main path → H2; a missing essential AC on a money or device path → H2; any other missing essential AC → M; an AC cited for a case on a money or device path that tests something else → H2. Optional AC → L. Most are one-line fixes; mark them cheap fix (`standards/severity.md#tb7`).
- Code: n · CR: y · Sources: E PV-18, PV-19, PV-20 (narrowed to essential AC, Dhruv 1 Dec 2026); D requirement-ac-quality C12b, C13, C14, C15; D edge-cases C3; P1 §5.1 "every branch has an AC", §5.2 "negative paths".

<a id="v11"></a>**V11. Each AC is testable, specific, single and traced**
- Check: each AC has a starting state, one action and one result the system produces that someone can observe, with exact values, states, messages and times (for a message, where it shows and for how long). It tests one behaviour. It names a requirement that exists.
- How to judge: "an error shows", "within a short time", "updates correctly" are not specific. A result that describes a person or a process step ("is raised to the lead") instead of what the system does is not observable.
- Severity: missing start, action or observable result, or not specific → H2 when the AC is the only test of a main-path outcome (money, state, what the customer or CSP is shown). An AC vague about an internal step, a tool or a delivery time, whose Given other AC fix, or that tests a copy review → M. Bundles two behaviours → M. No requirement, or the wrong one → M.
- Code: n · CR: y · Sources: E PV-12, PV-13, PV-15, PV-16; D requirement-ac-quality C7, C8, C10, C11; P1 §5.2; P2 "complete enough to build and test", "objectively testable".

<a id="v12"></a>**V12. Each AC matches its requirement and stays inside the story**
- Check: compare each AC with its own requirement word by word: same people, same limit, same timing ("within 15 minutes" is not "at once"), same scope (the AC set for a requirement covers the same people, items and conditions). Where the AC claims today's behaviour, it matches the code. No AC asks for behaviour no story or requirement states, and failure behaviour that lives only in AC counts as extra.
- How to judge: a contradiction makes the AC wrong, not weak. Quote both. You may propose wording, marked as a proposal.
- Severity: AC contradicts its requirement, a rule, a flow or a decision on a main path → K2; on a secondary path (`severity.md#tb2`) → M; off the core path → H5. AC asks for behaviour no story holds → M; behaviour against a story → V08.
- Code: y (today's behaviour) · CR: y · Sources: E PV-14, PV-21; D requirement-ac-quality C9, C16; D consistency C1c; P1 §5.2 "correct", "orphan"; P2 "not absent from or contrary to the story".

### Group 6. Flows and states

<a id="v13"></a>**V13. Flows that need a diagram have one, it matches the text, and it shows failure paths**
- Check: list every flow the text describes, with or without a diagram. A flow needs a diagram when it has 3 or more steps or branches, more than one actor or system, a status change, a timer, window or retry, data moving between systems, or rules on combined conditions. Each diagram matches the requirements, AC, rules and values exactly, with nothing extra. Each flow shows timeout, failure, duplicate, offline and partner-down paths where they can happen, with a failure branch at each point a system or data source is read.
- How to judge: a diagram can be Mermaid, an image, or a numbered list detailed enough to stand in for one. Walk each failure and rerun branch in the diagram side by side with the AC that tests it: same guard, same end state. When asking for a diagram, say which kind (flowchart, sequence, state), what it must show and what it must answer.
- Severity: core flow not defined at all → K1. A flow with several actors, a status change or money, no diagram and unclear text, or a diagram that contradicts the text, rules or AC → H3. Diagram missing but text clear; a failure path the text covers but the diagram omits → M. Labels only → L. Two diagrams that disagree where the requirements and AC decide the case, or defer it to an OS lifecycle → M. A failure path nothing covers goes to V15.
- Code: n · CR: n · Sources: E PV-22, PV-23, PV-26; D flows-states C1, C2, C2b, C5; P1 V11 §5.1.

<a id="v14"></a>**V14. Every state change has a trigger, every timer a start and end, every path a named end state**
- Check: each change of state names what causes it. Each timer names when it starts, when it stops and what happens when it runs out. Every path, failures included, ends in a named state. A state the text calls final is never changed by a later rule. A new state has a way in and a way out. State names for existing states match the code. For each state in a money lifecycle (refund, payout, charge), failure and final states included, the PRD says both what the customer or partner sees and what they are told.
- How to judge: "unknown", "pending" with no exit, or a dead end counts as no end state. Check in code which states exist today and what moves between them.
- Severity: a money or device path with no end state → K3. Any other path with no end state, a change with no trigger, a timer with no start or end, a final state changed later, a new state with no way in or out → H4. A money-lifecycle state with no stated screen or no stated message → H4. Rollout and flag switches with no exit are M unless a user sees a different outcome (E1 wording fix 2).
- Code: y · CR: n · Sources: E PV-24, PV-25; D flows-states C3, C4, C6; P1 §5.1; A b G-001, b G-003, e G-005.

### Group 7. Cases and reach (code needed)

<a id="v15"></a>**V15. Every edge case that can happen has a stated outcome**
- Check: for each requirement, go through this list: errors; retries and reruns after a partial failure; timeouts; offline (fresh, and with saved data); two actions at once; the same action twice; payment failure and refund; partner outage; each service or data source this depends on being down or slow, at each point it is read; empty, first-time and at-limit states; every party who can start the action (the customer, a support or CX team acting for them, the CSP, the system, an admin tool), found in code, each with its outcome; one person holding two roles; who may not do it and what happens when they try; what must never happen (double charge, service cut while paid, device marked returned when not).
- How to judge: only cases on the parts the change touches (`#bugs-and-todays-behaviour`). Decide from code and data whether each case can happen (a network call can time out, a button can be tapped twice). A case that cannot happen needs proof (J7). Never rule out an outage without naming every outside service the requirement needs. The outcome must say what the customer or partner sees, the end state, and by when. Search the edge table, AC, flows and requirements before calling it missing (J2).
- Severity: no outcome on a money or device path → K4. On another core path → H6. Otherwise M. "What must never happen" missing on a core path → H6.
- Code: y · CR: y · Sources: E PV-27; D edge-cases C1, C2, C5; P1 V7.

<a id="v16"></a>**V16. Every surface, caller and old app version the change reaches has stated behaviour**
- Check: from code, find yourself everything that reads, writes or depends on what changes: callers of each function, endpoint or job; readers and writers of each record or field; readers of each config key; consumers of each event, metric, dashboard and report; partner app, CSP app, web, router firmware, billing, ISP and other outside partners, and support tools. Find old app and firmware versions still in use (version spread over the last 30 days, minimum supported version) and what each does after the change. Then check the PRD names each affected surface and states what each party sees after the change. Do this for every rule the latest version added or changed, even when its finding is closed.
- How to judge: only parties and versions that read, write or show what the change alters; the rest keep today's behaviour and raise nothing (`#bugs-and-todays-behaviour`). Write your own list before reading the code facts' caller list. Two quiet cases count too: a figure users already see that changes meaning, period or source; and a code path that skips a step the PRD says "always" happens (E1 tripwires, b G-010 and e G-014). Say that effects through data copies or manual steps may be missed.
- Severity: a party or old version would see different behaviour on a core path and the PRD states no outcome → H6 (K4 if the party would see wrong money or wrong device state). A requirement the code shows cannot hold for that party as written → K2 if it clashes with another statement, else H6. An old version whose outcome the PRD states but code shows may not hold → M, listed as decide before build (engineering rated b's built-in Bonus rates Medium in 3 of 3 runs), unless it would show a wrong amount owed or charged. An old version given two outcomes → V08. An old version where the PRD says nothing about what a money card or failure screen shows after a server change → H6. A surface not named, or old-version behaviour unstated but harmless → M (P1 caps listing gaps at Medium).
- Code: y · CR: y · Sources: E PV-28; D what-else-could-break C1–C7; D completeness C4; D edge-cases C4; D risk-check-metrics C5; P1 V6; A b G-008.

### Group 8. Engineering detail

<a id="v17"></a>**V17. Non-functional needs, data, dependencies and "decide before build" items are stated**
- Check: scale, response time, security, personal data and how long it is kept, audit, monitoring, feature flag and rollback each have a target or "does not apply: reason". A rollout plan says who gets it first and how it widens. New data, changes to existing records, events and reports each have a line or "none". Each team, partner and outside service the change needs is named with an owner. Items needing a named person's decision before coding (an outside capability nobody has confirmed, an exception to a rule, money owed to customers) are listed apart, with a person and a date. Every open decision anywhere in the PRD has an owner. Copy in every language users need has text or an open item.
- How to judge: only needs the change affects. Check in code whether existing records are touched. A monitoring alarm that would fire on a normal day is a finding.
- Severity: M at most (P1 caps engineering, dependency and governance topics). Exception by J1: if the gap leaves what a user or partner gets undefined on a core path (for example a bulk money migration with two different timings), raise it under the item that owns the behaviour (V06, V08 or V15), not here.
- Code: y (existing records, outside services) · CR: n · Sources: E PV-29, PV-30, PV-31, PV-32; D completeness C5–C8, C10 (copy); P1 V8, V9, V10, §5.3 "decide before build".

### Group 9. Design brief (PRD only)

<a id="v18"></a>**V18. The design brief asks for what the PRD asks for**
- Check: the brief names the same PRD version. Every user-facing AC, message and state in the PRD has a brief item, including empty, loading, error, first-time, at-limit, offline and old-version states where the PRD has them. Copy the PRD fixes matches word for word. No brief item asks for behaviour no requirement or AC states. "Must not change" agrees with the requirements.
- How to judge: one row per user-facing PRD item missing from the brief. A missing state belongs here once, not also under V15.
- Severity: use J1 with "designer" in place of "builder". Wrong PRD version, a user-facing item missing on a core path, copy that differs, behaviour the PRD lacks, or a must-not-change contradiction → H1 (design would build the wrong thing or guess). Otherwise M.
- Code: n · CR: n · Sources: D brief-matches-prd C1, C3, C4, C5, C7, C8; D scope-bound C5.
