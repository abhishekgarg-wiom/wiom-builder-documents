# [Feature Name] — [Subtitle: what it governs, in three words]

> **TEMPLATE v6.0.** Guidance sits in `> 📋` blocks. Worked examples sit under `✏️` headings, taken from a Pre-Expiry Recharge PRD. Both are only there to help you write: **delete every 📋 block and replace every ✏️ example before the PRD is finished.** The examples are cut short, so some cite IDs (such as R9, T6 or C-04) whose rows are not shown here. The finished PRD is the single source of truth: files made from it point back to it and never change it. If one disagrees, this document wins and that file is made again. When phased, the master is the source; phase PRDs are made from it and never edited by hand without the same change in the master.
>
> **Contents.** Header · 1. Terminology Used · 2. Objective & Guardrails · 3. Stories, Rules & Acceptance Criteria · 4. Cross-cutting Acceptance Criteria · 5. System Behaviour · 6. Configurability · 7. Phases & test plan (phased only) · AI-generated content for review · Not asked · Overrides · If the PRD is split — phase PRD shapes.

| | | | |
|---|---|---|---|
| **Owner** — [PM name] | **Reviewer** — [Eng lead name] | **Status** — [Draft / In review / Signed off] | **Sign-off** — [Pending / Signed off · date] |
| **Version** — [vX.Y · date] | **Consulted — [domain]** — [name] | **Consulted — [domain]** — [name] | **Consulted — [domain]** — [name] |
| **Terminology source** — Wiom Operational Terminology · [version · date read, or "shared by PM", version and date] · Wiom System Terminology · [version · date read, or "shared by PM", version and date] | | | |
| **Read with** — [Engineering note: `<Feature_Name>_Engineering_Note.md`] · [P1: `<Feature_Name>_P1_PRD.md` — later phase PRDs only] · [Phase PRDs: `<Feature_Name>_P1_PRD.md`, `<Feature_Name>_P2_PRD.md` … — phased master only] · [Required reading: any document that defines Wiom terms used here] | | | |
| **Designs** *(optional)* — [app] · [design link] · [prototype link] — one entry per app. Where a design and this spec differ, this spec decides. | | | |
| **Phase** *(phase PRDs only)* — [k of n · derived from `<Feature_Name>_PRD.md` vX.Y — where they differ, the master wins] · [1: … · 2: …] | | | |

> 📋 **Header.** One row of accountability. Name consulted parties by domain (Payments, Support/Ops…), not internal system — unless the system exists and its owner must sign. Sign-off Pending blocks handoff: hand this document over only when no OPEN or TBD items remain. The Terminology source row records the date each global terminology file was read for this version of the PRD, and the file's version.
> - **Read with** names every file a reader needs beside this one: the engineering note (when the PRD touches existing systems), P1 (in a later phase PRD), the phase PRDs (in a phased master), and any required reading that defines Wiom terms this document uses. Leave the row out only when there is nothing to name.
> - **Designs** (optional) holds design and prototype links, one entry per app. Designs show screens and copy; this spec decides behaviour.
> - **Phase** appears only in phase PRDs: this file's phase and the count, the master file and version it was made from (where they differ, the master wins), and a few words per phase.
>
> **ID system** (IDs are unique across the document, and across the set when phased):
> Gn guardrails (§2) · Bn Boundary items (§2) · Rn rules, lettered obligations (§3) · AC-Rn-m story acceptance criteria (§3) · Tn transitions (§5 state diagram) · C-nn parameters (§6). A MUST NOT cell with more than one promise numbers them (i), (ii); cite one as `Rn MUST NOT (i)`. Cross-cutting acceptance criteria (§4) use these fixed prefixes only: AC-WF (workflow) · AC-FAIL (failure window) · AC-REG (regression) · AC-GRD (guardrail) · AC-BV (boundary value) · AC-RACE (race) · AC-DUP (duplicate trigger) · AC-CFG (configurability).
>
> **Reading contract** (short, and it holds everywhere):
> - Terms follow the Wiom global terminology files (Operational and System). §1 lists only terms those files do not cover.
> - The §5 diagram is the single statement of behaviour: states, transitions, checks and the order of checks. Side-effects live as lettered obligations in §3, and each diagram edge cites them.
> - Every fact has one home. Write each row so it stands alone: plain prose that carries its own meaning. Use IDs in Anchors and Verifies cells to trace — not as substitutes for saying the thing. Point elsewhere only for §1 terms and §6 numbers.
> - Every number lives once in §6. Exceptions: concrete example data in ACs; header version and dates.
> - When something fails, state what the customer is sure to get by the time a §6 window runs out — a refund, a notice, a hand-off to a person — however the system tries to recover inside that window. This promise is the **failure envelope**. How to recover is the implementer's call.
> - This document states what and why. The new build's design belongs to the implementer. Facts about existing systems — fields, codes, settings, today's behaviour — are in the engineering note, which maps each observation point named here to where it is read. No code, setting or field names appear in this document.

#### ✏️ Worked example — header

| | | | |
|---|---|---|---|
| **Owner** — Saurabh (PM) | **Reviewer** — R. Iyer (Eng Lead) | **Status** — Signed off | **Sign-off** — Signed off · 13 Jul 2026 |
| **Version** — v2.1 · 13 Jul 2026 | **Consulted — Payments** — N. Rao | **Consulted — Support/Ops** — S. Kulkarni | **Consulted — Plan lifecycle** — V. Menon |
| **Terminology source** — Wiom Operational Terminology · v0.7 · 13 Jul 2026 · Wiom System Terminology · v0.7 · 13 Jul 2026 | | | |
| **Read with** — Engineering note: `Pre_Expiry_Recharge_Engineering_Note.md` | | | |
| **Designs** — Customer app · [design](https://www.figma.com/design/…) · [prototype](https://www.figma.com/proto/…). Where a design and this spec differ, this spec decides. | | | |

---

## 1. Terminology Used

> 📋 Use the Wiom global terminology files as written, everywhere in this document. This section lists two kinds of term, in two parts:
> - **(a) Coined here** — terms this feature coins. One definition each, in prose: what each *is* and carries. Write for a reader with zero context.
> - **(b) Wiom terms not in the global files** — states, subtypes, tools, metrics and systems the global files do not define. One line each, no rule content, owner domain named. Leave a term out only if the global files define it, or a document listed as Required reading in the header's Read with row defines it. The engineering note does not count; in a later phase PRD, P1 also counts.
>
> Other sections use each term plainly and rely on this definition, never restate it. An official term is never re-meant: coin a new term instead. A non-global Wiom term the feature re-means goes under (a), with the words "differs from today's use". If nothing qualifies, write one line: "No terms beyond the Wiom global terminology."
>
> **Exclude:** any term already in the global files — never redefine or rename it, and never coin a term that clashes with one; attribute tables (describe what an entity carries in prose); rule content (it lives in §3).

### Coined here

| Term | Meaning | Owner (domain) |
|---|---|---|
| [Term] | [Definition.] | [domain, or —] |

### Wiom terms not in the global files

| Term | Meaning (one line) | Owner (domain) |
|---|---|---|
| [Term] | [One line.] | [domain] |

#### ✏️ Worked example — §1

**Coined here**

| Term | Meaning | Owner (domain) |
|---|---|---|
| Blending | Any change to the current active plan's end date, price or terms caused by a new recharge. Banned on every path (G1). | — |
| Queued Plan | A plan bought while the current plan is still active, held with its own price, duration and plan reference until the current plan ends. Carries the amount paid, the purchase time, and its scheduled start — the current plan's end instant, recomputed if that end moves. Terms are locked at purchase and honoured at activation. | Plan lifecycle |

**Wiom terms not in the global files**

| Term | Meaning (one line) | Owner (domain) |
|---|---|---|
| Subscriptions service | Holds each customer's current plan. | Plan lifecycle |

---

## 2. Objective & Guardrails

> 📋 One sentence: the customer outcome, not the feature. Then a **Boundary**: what this spec governs and what it leaves unchanged, as numbered items B1, B2 … — each "unchanged" item names what stays as it is. Each Bn is verified by an AC (usually AC-REG). For a cohort or rollout feature, one Bn states: "Users / partners outside the cohort see exactly today's behaviour." Then **Guardrails** (Gn): promises that hold on *every* path; rule-level negatives stay in §3. Each guardrail lists the rules and ACs that enforce it, and those ACs cite the Gn back — a guardrail that anchors no rule means an obligation has no story: write the rule first. Anchors may cite rule-level ACs; together they must cover every path in §5 where the guardrail could break. Mark zero-tolerance guardrails **(zero tolerance)** in the table; each has its own AC-GRD across paths. §2 carries the objective, the boundary and the guardrails — nothing else; an undecided question is never a §2 note (see §5).
>
> **Include:** only promises that constrain every path. **Exclude:** feature descriptions dressed as objectives; business metrics and targets (they live with the PM, not in this document).

**Objective.** [One sentence: the customer outcome.]

**Boundary.** [What this spec governs; hard limits (§6 refs where numeric).] It leaves unchanged:
- **B1** [What stays as it is — name it.]
- **B2** [What stays as it is — name it.]

### Guardrails — promises that hold on every path

| ID | Guardrail | One line | Anchors |
|---|---|---|---|
| G1 | **[Name]** | [The promise, one sentence.] | [Rn · AC ids] |

#### ✏️ Worked example — §2

**Objective.** A customer who recharges while their current plan is still active gets an automatic, gap-free transition to the next plan — the current plan untouched, both plans visible, and the money refunded in full if the new plan never starts.

**Boundary.** This spec governs recharges made **while the current plan is active**. At most one Queued Plan exists per customer (C-03). It leaves unchanged:
- **B1** Recharging after a plan expires (service off) follows the existing post-expiry experience, unchanged (AC-REG-1).
- **B2** The Active plan's own lifecycle — expiry, exit terms, pause — stays as it is; a Queued Plan meets it only at the hand-over (AC-REG-2).

| ID | Guardrail | One line | Anchors |
|---|---|---|---|
| G1 | **No blending** (zero tolerance) | A recharge never changes the current plan's end date, price or terms. | R1 · AC-R1-1 · AC-GRD-1 |
| G2 | **No-gap switchover** | The new plan starts the instant the old one ends — automatic, no interruption. | R2 · AC-R2-1 |

---

## 3. Stories, Rules & Acceptance Criteria

> 📋 One block per story: the rule row (who wants what and why · MUST · MUST NOT), then that story's ACs directly beneath it. The MUST NOT column is mandatory — a rule without its negative space is half-specified. Letter multi-obligation cells (a)/(b)/(c); when a MUST NOT cell holds more than one promise, number them (i), (ii); ACs cite `Rn MUST NOT (ii)`. Every obligation — each lettered MUST and each MUST NOT item — needs at least one AC that cites it. Give every customer-facing moment a §6 timing bound — notifications too. Where an obligation is the side-effect of a transition, name the Tn in the MUST cell ("On T3, …") and, where timed, its C-nn — this is the only home of side-effects; the §5 diagram cites them. The Story cell carries the rule's why; where it rests on today's behaviour, say so in product words.
>
> One AC per obligation by default, and merge two ACs that share the same Given and the same When: one AC, all the Thens, Verifies listing every obligation. When a second AC is allowed, and the keep-list of cases that are never cut, are in `ac-evaluation.md` Part 2.
>
> **Writing ACs** (full rubric: `ac-evaluation.md` in the skill; the essentials):
> - *Given* = a system condition. *When* = the actor and the trigger. *Then* = an outcome a tester can observe and prove. Configured values cite §6 with the default in brackets: "within C-04 (5 s)".
> - One Given and one When per AC. The Then may hold several assertions, each following from that When.
> - Concrete data throughout: real amounts, dates, names and timings.
> - No vague words: the banned list is in `ac-evaluation.md` (Part 1, dimension 2). If a quality matters, state its number.
> - Use terms exactly as the Wiom global terminology files and §1 define them.
> - **Existing systems:** name the exact fact a tester reads — the state, the stored value, the message, the status shown — in product words, with the expected values. The engineering note maps it to its field. Never write a table, field, code or setting name. **New services:** write the Then in domain terms — the response, the stored fact, the visible effect — named per §1 and the global terminology; naming tables, classes or widgets for the new build is a failure, that design belongs to the implementer.
>
> **Exclude:** restated guardrails (cite the Gn); bare numbers (use §6); mechanisms — how the system meets an obligation is the implementer's; code, setting and field names.

### R1 — [Story name]

| ID | Story | MUST | MUST NOT |
|---|---|---|---|
| R1 | As a [specific user], [I want capability] so that [benefit]. | **(a)** [obligation]. **(b)** [obligation]. | [What must never happen under this rule. Two or more promises: **(i)** … **(ii)** …] |

| AC | Given / When / Then | Verifies | Status |
|---|---|---|---|
| AC-R1-1 | **Given** [system condition with concrete data], **When** [actor + trigger], **Then** [observable outcome]. | R1a · [Gn] | [Settled / OPEN] |

#### ✏️ Worked example — §3

### R1 — Queue, never blend

| ID | Story | MUST | MUST NOT |
|---|---|---|---|
| R1 | As a customer with an active plan, when I recharge before it runs out, my current plan keeps running exactly as it was. | On T1, hold the new purchase as a Queued Plan with its own price and duration, until the current plan ends. | Change the current plan's end date, price or terms in any way. |

| AC | Given / When / Then | Verifies | Status |
|---|---|---|---|
| AC-R1-1 | **Given** the customer's current plan: ₹399 for 30 days, ends 2026-08-01T00:00, Active, **When** the customer buys a ₹499 / 30-day recharge on 25 Jul, **Then** the current plan is still the ₹399 / 30-day plan — price ₹399, duration 30 days, end 2026-08-01T00:00, status Active — and a Queued Plan exists for the ₹499 / 30-day plan with scheduled start 2026-08-01T00:00. | R1 · R1 MUST NOT · G1 | Settled |

*The engineering note maps "the current plan" to the subscriptions record; the Queued Plan is new, so its storage is the implementer's.*

---

## 4. Cross-cutting Acceptance Criteria

> 📋 ACs no single story owns, in fixed groups — only for cases no rule-level AC covers:
>
> | Group | Covers | Write a group AC when |
> |---|---|---|
> | AC-WF | end-to-end journeys: the happy path and named unhappy ones | no rule-level AC chains the journey (the happy path almost always needs one) |
> | AC-FAIL | the customer-visible outcome at each §6 window's expiry | no rule-level AC tests that expiry |
> | AC-REG | each Boundary item Bn; for cohort features, outsiders see today's behaviour | no rule-level AC tests that Bn |
> | AC-GRD | a guardrail across its paths | the rule-level anchors do not cover every path; always for zero tolerance |
> | AC-BV | each limit's six edge cases — min, max, one below min, one above max, zero, empty — plus at the limit or instant and one past | always, where a limit exists (keep-list) |
> | AC-RACE | one per precedence line | always, where a precedence line exists (keep-list) |
> | AC-DUP | the same trigger firing twice | always, where a trigger can repeat (keep-list) |
> | AC-CFG | behaviour follows a changed value; an out-of-range value is refused; a value breaking a cross-parameter rule ("C-05 longer than C-04") is refused | always, where a §6 row is Configurable and customer-visible, or has a range (keep-list) |
>
> Do not write an empty group. A group AC that repeats a rule-level AC is a duplicate: point to the rule-level AC instead. The keep-list rows always get their own AC. State-change coverage: when §5 holds a state diagram, every Tn edge — and every trigger case covered only by a Not-possible line — has an AC here or in a §3 block. Permission-denied and invalid-input ACs belong in the owning §3 story block, not a new group. The same writing rules apply as §3.

| AC | Given / When / Then | Verifies | Status |
|---|---|---|---|
| AC-WF-1 | **Given** …, **When** …, **Then** …. | [ids] | [Settled / OPEN] |

#### ✏️ Worked example — §4

| AC | Given / When / Then | Verifies | Status |
|---|---|---|---|
| AC-WF-1 | **Given** the ₹499 Queued Plan from AC-R1-1, **When** the current plan ends at 1 Aug 00:00 and the customer opens the app at 09:00, **Then** the ₹499 plan is active with start 1 Aug 00:00, the switchover confirmation is visible, and no recharge prompt has appeared since 25 Jul. | T1 · T3 · G2 | Settled |
| AC-FAIL-1 | **Given** a ₹499 payment confirmed at 10:00:00, **When** no Queued Plan exists at 10:10:00 (C-08 expiry, 10 min), **Then** ₹499 has been refunded in full, the customer has an apology message, and the case has reached Support/Ops — no half-states. | T6 · C-08 | Settled |
| AC-BV-1 | **Given** the ₹499 Queued Plan scheduled for 1 Aug 00:00, **When** the customer cancels at 31 Jul 23:59, **Then** the cancel succeeds and ₹499 is refunded in full within C-05 (48 h). | R9a · T9 | Settled |
| AC-CFG-1 | **Given** C-01 (expiry reminder offset) is 2 days, **When** a Product Ops user sets it to 6 days, **Then** the change is refused, C-01 stays 2 days, and the user sees that the allowed range is 1–5 days. | C-01 | Settled |

*AC-FAIL-1 is written only because no rule-level AC tests the C-08 expiry.*

---

## 5. System Behaviour

> 📋 **One diagram — the single statement of behaviour.** No separate state table: two descriptions of the same behaviour drift apart.
>
> **Which diagram.** Run the lifecycle test and write the result as the first line of this section:
> 1. **It persists** — a record outlives the request that created it.
> 2. **It has at least two named statuses** that a person or system acts on or asks about.
> 3. **Something later moves it** — at least one change is caused by a later event or by time, not by the same request.
>
> All three pass → a **state diagram** (Mermaid `stateDiagram-v2`). Any fails → a **decision flowchart** (Mermaid `flowchart`). Examples: a plan, an order, a case usually pass; a one-shot check or computation fails. Exception: if the statuses already exist in another system and this feature does not add or change them, use the decision flowchart, record that system in the engineering note, and let ACs name its facts in product words. Never draw a state diagram for a feature that fails the test: that is a made-up lifecycle, it sends the builder after states that do not exist, and the lint rejects it. This test is the one home of the lifecycle rule; the skill, the interview guide and the lint point here.
>
> **State diagram rules.** Name the entity and what creates it in one lifecycle line, with the neighbouring lifecycles that are out of scope. Every state is a node, end states included, and is defined in §1 or the global terminology files. Every transition is an edge labelled `Tn · trigger [check] / R-letters` — the trigger, the check that must hold (omit `[check]` when there is none), and the §3 obligations that carry its side-effects. Show exits that leave this spec as edges to `[*]` labelled with the Boundary item (Bn) they reach. Edge labels must not contain `:`, `;` or `#` — they break the diagram; write times as 00.00 or in words. Where one trigger can leave the same state along several edges, their checks must never overlap and must leave no case out — this is how the order of checks is stated. Build the full state × trigger grid while writing — every state including end states, every trigger including timers and notifications — and account for each pair as an edge, an exit, a pair a rule / guardrail / Boundary item rules out, or a Not-possible line. Write in the PRD only the last kind, under this opening line: *Every state × trigger pair not drawn above is ruled out by a rule, a guardrail or the Boundary. The pairs below are the only ones no rule rules out.* If no pair qualifies, write the opening line and "None." Failure edges state the failure envelope (what the customer gets), not how recovery works. The diagram needs at least two real states and at least one Tn edge.
>
> **Phase marks** (phased master and P1 only). A whole edge built in a later phase: append `· Pk` after the trigger — `T12 · M3 timer reaches C-08 · P3 [not yet counted] / R10d`. A later side-effect on an earlier edge: the R-letter carries its phase — `/ R1a, R1b, R8a (P2), R10b (P3)`.
>
> **Decision flowchart rules.** For each trigger, the checks in evaluation order (diamond order encodes check order) and where each outcome routes. Every diamond has an edge for every outcome. Labels cite the Rn they route to; show the outside-this-spec exits (Bn).
>
> **Both.** When two events can happen at the same instant, a precedence line after the diagram says which wins; each is anchored to an AC-RACE. **An undecided behaviour is an edge (state diagram) or a diamond (flowchart) whose check is `[CLARIFY — …]`, plus an OPEN AC in the owning §3 block — never a prose note.** Anything open must live where a gate can find it. Redraw the diagram whenever behaviour changes.

**Lifecycle test:** persists [yes/no] · two or more named statuses [yes/no] · moved later [yes/no] → [state diagram / decision flowchart].

Lifecycle of a **[entity]** ([what creates it]). [Neighbouring lifecycles out of scope.]

```mermaid
stateDiagram-v2
    [*] --> StateA : T1 · [trigger] [[check]] / [R-letters]
    StateA --> StateB : T2 · [trigger] [[check]] / [R-letters]
    StateB --> [*] : leaves this spec — [Bn]
```

**Not possible from here:** Every state × trigger pair not drawn above is ruled out by a rule, a guardrail or the Boundary. The pairs below are the only ones no rule rules out.
- [State] × [trigger] — [why, resting on no rule] ([AC id]).

**Precedence:** [One line per pair of events that can happen at the same instant — which wins — with its AC-RACE.]

*For a feature that fails the lifecycle test, replace the state diagram with:*

```mermaid
flowchart TD
    A["[Trigger]"] --> B{"[First check]"}
    B -- "[true]" --> C["[Rn]"]
    B -- "[false]" --> D["[Rn, or: outside this spec — Bn]"]
```

#### ✏️ Worked example — §5

**Lifecycle test:** persists yes · two or more named statuses yes (Queued, OpsReview, Active) · moved later yes (the current plan ending) → state diagram.

Lifecycle of a **pre-expiry purchase** (the entity created by a recharge made while the current plan is active). The Active plan's own lifecycle — expiry, exit terms, pause — is outside this spec (B2); it appears only where a Queued Plan is affected.

```mermaid
stateDiagram-v2
    [*] --> Queued : T1 · payment confirmed, current plan active [no ops case open, no Queued Plan] / R1, R2b, R3, R4a, R4b
    [*] --> OpsReview : T2 · payment confirmed, current plan active [no ops case open, Queued Plan already exists] / R5a, R5b, R5c
    OpsReview --> OpsReview : T10 · payment confirmed, a third recharge [ops case already open] / R5b, R5c
    Queued --> Active : T3 · current plan reaches its end / R2a
    Active --> [*] : hand-off to the Active plan's own lifecycle — B2
```

*T1 and T2 leave the same start point on the same trigger, so their checks never overlap and leave no case out — the same order a decision flowchart would show with diamonds (ops case open? then Queued Plan exists? then create). The test passes on the new pre-expiry purchase record; Active is the hand-off into the unchanged subscriptions lifecycle (B2).*

**Not possible from here:** Every state × trigger pair not drawn above is ruled out by a rule, a guardrail or the Boundary. The pairs below are the only ones no rule rules out.
- Queued × the queue-creation recovery window (C-08) runs out — C-08 ends the moment the Queued Plan exists, so it cannot run out once the purchase is Queued (AC-BV-2).

*A pair such as "Active × the customer cancels" is not listed: Boundary item B2 already rules it out. The Active plan's own lifecycle is not a Not-possible line either: it is an exit, drawn as the edge to `[*]` above.*

**Precedence:** when a recharge lands at the same instant the current plan ends, T3 wins; the recharge then goes through the diagram from the start (AC-RACE-1).

*A stateless feature — say, a one-shot eligibility check — fails the lifecycle test and uses the decision flowchart instead.*

---

## 6. Configurability

> 📋 The single home of every number in the feature — clocks, limits, thresholds, amounts. Each row is one of two kinds, and **the PM decides which, row by row** (the interview asks; do not guess):
> - **Fixed** — the value holds until this PRD changes. No range, no owner. This is the default.
> - **Configurable** — someone must be able to change it without a release. Needs range, owner, and the PM's stated reason. A Configurable row without a reason is asking for more than needed; the lint flags it. If the PM did not state the range, write `[CLARIFY: range]` — a guessed range is still a guess.
>
> Never name a setting, field or code. A value that already exists in another system is written as "today's value in <system>, unchanged by this spec"; its name is in the engineering note. A Configurable row with a range has a refusal AC (AC-CFG) for a value outside it; a cross-row rule ("must be longer than C-04") has its own refusal AC. Phased: each C-nn lives in the earliest phase that uses it.
>
> Where two windows interact (a deadline inside a longer window), add a note stating the customer-visible state between them.

| ID | Parameter | Value / Default | Kind | Range · Owner · Why configurable |
|---|---|---|---|---|
| C-01 | [Parameter and what it governs] | [value] | Fixed | — |
| C-02 | [Parameter and what it governs] | [default] | Configurable | [range] · [owner] · [reason] |

#### ✏️ Worked example — §6

| ID | Parameter | Value / Default | Kind | Range · Owner · Why configurable |
|---|---|---|---|---|
| C-03 | Max queued plans per customer | 1 | Fixed | — |
| C-01 | Expiry reminder offset before plan end | 2 days | Configurable | 1–5 days · Product Ops · reminder timing is tuned from response data, between releases |
| C-08 | Queue-creation recovery window: payment confirmed → Queued Plan exists or money refunded | 10 minutes | Fixed | — |

**Interaction note (C-04 × C-08):** between the C-04 deadline and C-08 expiry, the app shows the recharge as "received — being set up", with the amount and the promise that the plan will be queued or the money returned within 10 minutes.

---

## 7. Phases & test plan

> 📋 Present only when the PRD is split (see `phasing.md` in the skill), and only in the master and in P1.

**Release switch.** [What keeps the whole feature off for everyone until release, in product terms — for example "the rollout list (C-12) stays empty".] Nothing goes live between phases.

| Phase | One-line objective | Built by (system / team) | Rules and letters | Needs |
|---|---|---|---|---|
| P1 | [the complete, safe loop] | [team] | R1 (a)–(d), R2, R3 … | — |
| P2 | [one line] | [team] | R1 (e), R8 | P1 |

**Test gates.** Phase gate: the phase's own ACs pass, and every P1 AC passes again on the same build. Full feature test: every AC of every phase, together, end to end. Then release once.

**Who else it can touch** (cohort features): each phase's ACs include one per system it touches proving outsiders see today's behaviour: [AC ids per phase]. Whole-population regression: [AC id].

---

## AI-generated content for review *(working drafts only — deleted at finalise)*

> 📋 Every value or decision the PM did not state appears here, matching an inline `⚠️ *AI GENERATED — review*` marker at its point of use. The PM confirms or corrects each row; the section and all markers are removed at finalise. Phase PRDs carry only the markers and Not-asked rows for content they hold.

| Location (section · ID) | What was generated | Basis |
|---|---|---|
| [§ · id] | [the generated value or behaviour] | [default / industry norm / inference] |

## Not asked *(working drafts only — deleted at finalise)*

> 📋 Content the interview never covered: written `[TBD — not asked]` at its point of use and listed here. Distinct from AI-generated content — these are gaps, not guesses. The PM answers each row before finalise.

| Location (section · ID) | What was never asked |
|---|---|
| [§ · id] | [the missing question] |

## Overrides *(only if the PM consciously broke a template rule)*

> 📋 A recorded override passes the lint; a silent violation fails it. This section survives finalise.

| Rule overridden | What was done instead | Rationale | Approved by |
|---|---|---|---|
| [rule] | [what was done] | [why] | [name] |

---

> 📋 **If the PRD is split — phase PRD shapes.** See `phasing.md` in the skill for when and how to split.
>
> **P1:** full header (Phase row; Read with: the engineering note); §1 all terms; §2 the objective, all Bn, **all** guardrails; §3 the rule blocks and letters in P1, with their ACs; §4 P1's group ACs; §5 the full diagram with phase marks, all Not-possible and precedence lines; §6 the C-nn P1 uses; §7 Phases & test plan.
>
> **Pk (k ≥ 2):** header (Phase row; Read with: P1 and the engineering note); then three lines —
> - **Needs.** "P1 [and Pj if any] built; uses terms, guardrails and diagram from P1."
> - **Objective.** One line for this phase.
> - **Who else it can touch.** (cohort features) Outsiders see exactly today's behaviour on the systems this phase touches: [AC ids].
>
> Then §3 rule blocks, or "Rn, continued — (e), (f)" blocks (phasing.md section 5), with their ACs; §4 this phase's group ACs; §5 one paragraph naming the edges and side-effects this phase builds ("The diagram is in P1 §5. This phase builds edges T12, T15 and these side-effects: R8a on T1, R10b on T1 …"); §6 the C-nn first used here. No §1, no guardrail table, no diagram copy.
>
> Every row in a phase PRD is copied **word for word** from the master. If they ever differ, the master wins.
