# [Feature Name] — [Subtitle: what it governs, in three words]

> **TEMPLATE v5.0.** Guidance sits in `> 📋` blocks. Worked examples sit under `✏️` headings, taken from the Pre-Expiry Recharge sample. Both are scaffolding: **delete every 📋 block and replace every ✏️ example before the PRD is finished.** Examples are excerpts — IDs they cite but do not show exist in the full sample. The finished PRD is the single source of truth: derived artefacts reference it and never override it. If one disagrees, this document wins and the artefact is regenerated.

| | | | |
|---|---|---|---|
| **Owner** — [PM name] | **Reviewer** — [Eng lead name] | **Status** — [Draft / In review / Signed off] | **Sign-off** — [Pending / Signed off · date] |
| **Version** — [vX.Y · date] | **Consulted — [domain]** — [name] | **Consulted — [domain]** — [name] | **Consulted — [domain]** — [name] |
| **Terminology source** — Wiom Operational Terminology · [date read, or "shared by PM" and date] · Wiom System Terminology · [date read, or "shared by PM" and date] | | | |

> 📋 **Header.** One row of accountability. Name consulted parties by domain (Payments, Support/Ops…), not internal system — unless the system exists and its owner must sign. Sign-off Pending blocks handoff: hand this document over only when no OPEN or TBD items remain. The Terminology source row records the date each global terminology file was read for this version of the PRD.
>
> **ID system** (IDs are unique across the document):
> Gn guardrails (§2) · Rn rules, lettered obligations (§3) · AC-Rn-m story acceptance criteria (§3) · Tn transitions (§5 state diagram) · C-nn parameters (§6). Cross-cutting acceptance criteria (§4) use these fixed prefixes only: AC-WF (workflow) · AC-FAIL (failure window) · AC-REG (regression) · AC-GRD (guardrail) · AC-BV (boundary value) · AC-RACE (race) · AC-DUP (duplicate trigger) · AC-CFG (configurability).
>
> **Reading contract** (short, and it holds everywhere):
> - Terms follow the Wiom global terminology files (Operational and System). §1 lists only terms those files do not cover.
> - The §5 diagram is the single statement of behaviour: states, transitions, checks and dispatch order. Side-effects live as lettered obligations in §3, and each diagram edge cites them.
> - Every fact has one home. Write each row so it stands alone: plain prose that carries its own meaning. Use IDs in Anchors and Verifies cells to trace — not as substitutes for saying the thing. Point elsewhere only for §1 terms and §6 numbers.
> - Every number lives once in §6. Exceptions: concrete example data in ACs; header version and dates.
> - Failure behaviour is an **envelope**: the customer-facing outcome the system guarantees by a §6 window's expiry — refund, notice, escalation — however recovery is attempted inside it. Recovery is the implementer's.
> - This document states **what and why**. The new solution's decomposition, schema, storage, retries and instrumentation belong to the implementer. Existing systems are different: their known schemas, code and contracts are facts, and ACs may cite them as observation points (§7).

#### ✏️ Worked example — header

| | | | |
|---|---|---|---|
| **Owner** — Saurabh (PM) | **Reviewer** — R. Iyer (Eng Lead) | **Status** — Signed off | **Sign-off** — Signed off · 13 Jul 2026 |
| **Version** — v2.1 · 13 Jul 2026 | **Consulted — Payments** — N. Rao | **Consulted — Support/Ops** — S. Kulkarni | **Consulted — Plan lifecycle** — V. Menon |
| **Terminology source** — Wiom Operational Terminology · 13 Jul 2026 · Wiom System Terminology · 13 Jul 2026 | | | |

---

## 1. Terminology Used

> 📋 Use the Wiom global terminology files as written, everywhere in this document. This section lists **only** terms those files do not cover: terms this feature coins, and existing systems named in §7 that the global files do not describe. One canonical definition each — other sections use the term plainly and rely on this definition, never restate it. Describe entities in prose — what each *is* and carries. Give each §7 system not in the global files a one-line scope. Write for a reader with zero context. If every term is already covered, write one line: "No terms beyond the Wiom global terminology."
>
> **Exclude:** any term already in the global files — never redefine or rename it, and never coin a term that clashes with one; attribute tables (describe what an entity carries in prose); self-explanatory terms.

| Term | Meaning | Owner (domain) |
|---|---|---|
| [Term] | [Definition.] | [domain, or —] |

#### ✏️ Worked example — §1

| Term | Meaning | Owner (domain) |
|---|---|---|
| Blending | Any change to the current active plan's end date, price or terms caused by a new recharge. Banned on every path (G1). | — |
| Queued Plan | A plan bought while the current plan is still active, held with its own price, duration and plan reference until the current plan ends. Carries the amount paid, the purchase time, and its scheduled start — the current plan's end instant, recomputed if that end moves. Terms are locked at purchase and honoured at activation. | Plan lifecycle |

*Both are coined by this feature.*

---

## 2. Objective & Guardrails

> 📋 One sentence: the customer outcome, not the feature. Then a **Boundary**: what this spec governs and what it leaves unchanged — regression ACs test the unchanged part. Then **Guardrails** (Gn): promises that hold on *every* path; rule-level negatives stay in §3. Each guardrail lists the rules and ACs that enforce it, and those ACs cite the Gn back — a guardrail that anchors no rule means an obligation has no story: write the rule first. Mark zero-tolerance guardrails **(zero tolerance)** in the table. §2 carries the objective, the boundary and the guardrails — nothing else; an undecided question is never a §2 note (see §5).
>
> **Include:** only promises that constrain every path. **Exclude:** feature descriptions dressed as objectives; business metrics and targets (they live with the PM, not in this document).

**Objective.** [One sentence: the customer outcome.]

**Boundary.** [What this spec governs; what it leaves unchanged; hard limits (§6 refs where numeric).]

### Guardrails — promises that hold on every path

| ID | Guardrail | One line | Anchors |
|---|---|---|---|
| G1 | **[Name]** | [The promise, one sentence.] | [Rn · AC ids] |

#### ✏️ Worked example — §2

**Objective.** A customer who recharges while their current plan is still active gets an automatic, gap-free transition to the next plan — the current plan untouched, both plans visible, and the money refunded in full if the new plan never starts.

**Boundary.** This spec governs recharges made **while the current plan is active**. Recharging after a plan expires (service off) follows the existing post-expiry experience, which this feature must leave unchanged (AC-REG-1). At most one Queued Plan exists per customer (C-03).

| ID | Guardrail | One line | Anchors |
|---|---|---|---|
| G1 | **No blending** (zero tolerance) | A recharge never changes the current plan's end date, price or terms. | R1 · AC-R1-1 |
| G2 | **No-gap switchover** | The new plan starts the instant the old one ends — automatic, no interruption. | R2 · AC-R2-1 |

---

## 3. Stories, Rules & Acceptance Criteria

> 📋 One block per story: the rule row (who wants what and why · MUST · MUST NOT), then that story's ACs directly beneath it. The MUST NOT column is mandatory — a rule without its negative space is half-specified. Letter multi-obligation cells (a)/(b)/(c); every obligation, counting each letter, needs at least one AC in the block. Give every customer-facing moment a §6 timing bound — notifications too. Where an obligation is the side-effect of a transition, name the Tn in the MUST cell ("On T3, …") and, where timed, its C-nn — this is the only home of side-effects; the §5 diagram cites them.
>
> **Writing ACs** (full rubric: `ac-evaluation.md` in the skill; the essentials):
> - One Given/When/Then per AC. *Given* = a system condition. *When* = the actor and the trigger. *Then* = an outcome a tester can observe and prove. Configured values cite §6 with the default in brackets: "within C-04 (5 s)".
> - One behaviour per AC. Several observable effects of that one behaviour may share the Then (a refund, its message, its escalation). Two behaviours may not.
> - Concrete data throughout: real amounts, dates, names and timings.
> - Banned words in ACs: fast, properly, gracefully, user-friendly, appropriate, correctly, seamless, robust, should handle, "etc." — the canonical list lives in `ac-evaluation.md`. If a quality matters, state its number.
> - Use terms exactly as the Wiom global terminology files and §1 define them.
> - **Existing systems** (schema or code known — see §7): write the Then as field-level assertions against those observation points; prose where a field would do is a failure. **New services**: write the Then in domain terms — the response, the stored fact, the visible effect — named per §1 and the global terminology; naming tables, classes or widgets for the new build is a failure, that design belongs to the implementer.
>
> **Exclude:** restated guardrails (cite the Gn); bare numbers (use §6); mechanisms — how the system meets an obligation is the implementer's.

### R1 — [Story name]

| ID | Story | MUST | MUST NOT |
|---|---|---|---|
| R1 | As a [specific user], [I want capability] so that [benefit]. | **(a)** [obligation]. **(b)** [obligation]. | [What must never happen under this rule.] |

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
| AC-R1-1 | **Given** a `subscriptions` row: plan ₹399/30-day, `end_at` = 2026-08-01T00:00, `status` = ACTIVE (schema in §7), **When** the customer buys a ₹499/30-day recharge on 25 Jul, **Then** that row is byte-for-byte unchanged, and a Queued Plan exists for ₹499 with scheduled start 2026-08-01T00:00. | R1 · G1 | Settled |

*The first assertion is field-level — the subscriptions service exists and its schema is known (§7). The second stays in domain terms — the queue is new, so its storage is the implementer's.*

---

## 4. Cross-cutting Acceptance Criteria

> 📋 ACs no single story owns, in fixed groups — create each group only where it applies:
>
> | Group | Covers | Required |
> |---|---|---|
> | AC-WF | end-to-end journeys chaining transitions — the happy path and the key unhappy ones | Always |
> | AC-FAIL | the customer-visible outcome at each §6 window's expiry | Always |
> | AC-REG | the §2 Boundary — what must stay unchanged | Always |
> | AC-GRD | at least one AC per guardrail, asserting it across paths | Always |
> | AC-BV | each limit's six edge cases: min, max, one below min, one above max, zero, empty | Where a limit exists |
> | AC-RACE | one per precedence line in §5 | Where precedence lines exist |
> | AC-DUP | the same trigger firing twice | Where a trigger can repeat |
> | AC-CFG | behaviour follows a changed configurable value | Where a §6 row is Configurable and customer-visible |
>
> State-change coverage: when §5 holds a state diagram, every Tn edge — and every trigger case covered only by a Not-possible line — has an AC here or in a §3 block. Permission-denied and invalid-input ACs belong in the owning §3 story block, not a new group. The same writing rules apply as §3.

| AC | Given / When / Then | Verifies | Status |
|---|---|---|---|
| AC-WF-1 | **Given** …, **When** …, **Then** …. | [ids] | [Settled / OPEN] |

#### ✏️ Worked example — §4

| AC | Given / When / Then | Verifies | Status |
|---|---|---|---|
| AC-WF-1 | **Given** the ₹499 Queued Plan from AC-R1-1, **When** the current plan ends at 1 Aug 00:00 and the customer opens the app at 09:00, **Then** the ₹499 plan is active with start 1 Aug 00:00, the switchover confirmation is visible, and no recharge prompt has appeared since 25 Jul. | T1 · T3 · G2 | Settled |
| AC-FAIL-1 | **Given** a ₹499 payment confirmed at 10:00:00, **When** no Queued Plan exists at 10:10:00 (C-08 expiry, 10 min), **Then** ₹499 has been refunded in full, the customer has an apology message, and the case has reached Support/Ops — no half-states. | T6 · C-08 | Settled |
| AC-BV-1 | **Given** the ₹499 Queued Plan scheduled for 1 Aug 00:00, **When** the customer cancels at 31 Jul 23:59, **Then** the cancel succeeds and ₹499 is refunded in full within C-05 (48 h). | R9a · T9 | Settled |

---

## 5. System Behaviour

> 📋 **One diagram — the single statement of behaviour.** No separate state table: two artefacts describing the same behaviour drift apart.
>
> **Which diagram.** Run the lifecycle test and write the result as the first line of this section:
> 1. **It persists** — a record outlives the request that created it.
> 2. **It has at least two named statuses** that a person or system acts on or asks about.
> 3. **Something later moves it** — at least one change is caused by a later event or by time, not by the same request.
>
> All three pass → a **state diagram** (Mermaid `stateDiagram-v2`). Any fails → a **decision flowchart** (Mermaid `flowchart`). Examples: a plan, an order, a case usually pass; a one-shot check or computation fails. Exception: if the statuses already exist in another system and this feature does not add or change them, use the decision flowchart, list that system in §7, and let ACs assert its fields. Never draw a state diagram for a feature that fails the test — that is fabricated structure, and the lint rejects it.
>
> **State diagram rules.** Name the entity and what creates it in one lifecycle line, with the neighbouring lifecycles that are out of scope. Every state is a node, terminals included, and is defined in §1 or the global terminology files. Every transition is an edge labelled `Tn · trigger [check] / R-letters` — the trigger, the check that must hold (omit `[check]` when there is none), and the §3 obligations that carry its side-effects. Show exits that leave this spec as edges to `[*]` labelled with the §2 Boundary they reach. Edge labels must not contain `:`, `;` or `#` — they break the diagram; write times as 00.00 or in words. Where one trigger can leave the same state along several edges, their checks must be mutually exclusive and together cover every case — this is how dispatch order is stated. Build the full state × trigger matrix — every state including terminals, every trigger including timers and notifications — and account for each pair with an edge or a line in **Not possible from here** under the diagram. Failure edges state envelopes, not mechanics. The diagram needs at least two real states and at least one Tn edge.
>
> **Decision flowchart rules.** For each trigger, the checks in evaluation order (diamond order encodes check order) and where each outcome routes. Every diamond has an edge for every outcome. Labels cite the Rn they route to; show the outside-this-spec exits (§2 Boundary).
>
> **Both.** Precedence lines for simultaneous events follow the diagram, each anchored to an AC-RACE. **An undecided behaviour is an edge (state diagram) or a diamond (flowchart) whose check is `[CLARIFY — …]`, plus an OPEN AC in the owning §3 block — never a prose note.** Anything open must live where a gate can find it. Redraw the diagram whenever behaviour changes.

**Lifecycle test:** persists [yes/no] · two or more named statuses [yes/no] · moved later [yes/no] → [state diagram / decision flowchart].

Lifecycle of a **[entity]** ([what creates it]). [Neighbouring lifecycles out of scope.]

```mermaid
stateDiagram-v2
    [*] --> StateA : T1 · [trigger] [[check]] / [R-letters]
    StateA --> StateB : T2 · [trigger] [[check]] / [R-letters]
    StateB --> [*] : leaves this spec — [§2 Boundary]
```

**Not possible from here:** [State] × [trigger] — [why].

**Precedence:** [One line per simultaneous-event case, with its AC-RACE.]

*For a feature that fails the lifecycle test, replace the state diagram with:*

```mermaid
flowchart TD
    A["[Trigger]"] --> B{"[First check]"}
    B -- "[true]" --> C["[Rn]"]
    B -- "[false]" --> D["[Rn, or: outside this spec — §2 Boundary]"]
```

#### ✏️ Worked example — §5

**Lifecycle test:** persists yes · two or more named statuses yes (Queued, OpsReview, Active) · moved later yes (the current plan ending) → state diagram.

Lifecycle of a **pre-expiry purchase** (the entity created by a recharge made while the current plan is active). The Active plan's own lifecycle — expiry, exit terms, pause — is outside this spec; it appears only where a Queued Plan is affected.

```mermaid
stateDiagram-v2
    [*] --> Queued : T1 · payment confirmed, current plan active [no ops case open, no Queued Plan] / R1, R2b, R3, R4a, R4b
    [*] --> OpsReview : T2 · payment confirmed, current plan active [no ops case open, Queued Plan already exists] / R5a, R5b, R5c
    OpsReview --> OpsReview : T10 · payment confirmed, a third recharge [ops case already open] / R5b, R5c
    Queued --> Active : T3 · current plan reaches its end / R2a
    Active --> [*] : hand-off to the Active plan's own lifecycle — §2 Boundary
```

*T1 and T2 leave the same start point on the same trigger, so their checks are mutually exclusive and cover every case — the same order a decision flowchart would show with diamonds (ops case open? then Queued Plan exists? then create). The test passes on the new pre-expiry purchase record; Active is the hand-off into the unchanged subscriptions lifecycle (§7). In the full sample, T3's confirmation to the customer rests on guardrail G5.*

**Not possible from here:** none shown in this excerpt — the full sample's state × trigger matrix carries them. The Active plan's own lifecycle is not a Not-possible line: it is an exit, drawn as the edge to `[*]` above.

**Precedence:** a recharge landing at the same instant the current plan ends resolves T3 first; the recharge is then dispatched fresh through the diagram (AC-RACE-1).

*A stateless feature — say, a one-shot eligibility check — fails the lifecycle test and uses the decision flowchart instead.*

---

## 6. Configurability

> 📋 The single home of every number in the feature — clocks, limits, thresholds, amounts. Each row is one of two kinds, and **the PM decides which, row by row** (the interview asks; do not guess):
> - **Fixed** — the value holds until this PRD changes. No range, no owner. This is the default.
> - **Configurable** — someone must be able to change it without a release. Needs range, owner, and the PM's stated reason. A Configurable row without a reason is over-specification; the lint flags it. If the PM did not state the range, write `[CLARIFY: range]` — a guessed range is still a guess.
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

## 7. Impacted Systems & References

> 📋 Every existing service or system this feature touches: the nature of the impact, the reference material the PM supplied (schema extract, code link, doc), and which ACs are grounded on it. This is where field-level ACs get their observation points, and where the impact of the change was checked against something real. Name each system as the global terminology files do; a system they do not cover gets a one-line scope in §1.
>
> **Include:** what must stay true in each impacted system. **Exclude:** design instructions to those systems — a reference is a fact to test against, not a change request. If an impacted system must itself change, that is its own rule in §3 or its own PRD.

| System / Service | Impact | Reference material | What was checked · ACs grounded on it |
|---|---|---|---|
| [name] | [reads / writes / triggers / must stay unchanged] | [schema extract, code link, doc] | [finding] · [AC ids] |

#### ✏️ Worked example — §7

| System / Service | Impact | Reference material | What was checked · ACs grounded on it |
|---|---|---|---|
| Subscriptions service | Current plan rows must stay unchanged by a recharge | Schema extract: `subscriptions` (id, plan_id, price, start_at, end_at, status) | Confirmed no auto-extend trigger exists on recharge today · AC-R1-1 |
| Payments | Must hold a payment without capturing it | Payments API doc v3, "auth-hold" | Hold + capture + release all supported; release SLA 24 h · AC-FAIL-6 |

---

## 8. Notes for System Capabilities

> 📋 What the platform must be able to do for this feature to exist, each capability mapped to the ids that need it. A rollup: the capability column may paraphrase §3/§5 but adds no new obligation; the Needed-by column is pointers only. Whether the capabilities are one system or several, and how they talk, is the implementer's design.

What the platform must be able to do for this feature to exist. Whether these are one system or several, and how they interact, is the implementer's design.

| Capability | Needed by |
|---|---|
| [Capability, with its §6 bounds.] | [T/R/G/C ids] |

#### ✏️ Worked example — §8

| Capability | Needed by |
|---|---|
| Hold a purchase as a Queued Plan — its own price, duration and plan reference — while the current plan runs untouched. | T1 · R1 · G1 |
| Hold a payment without capturing it, then capture, release or refund it. | T2 · R5b · §7 Payments |

---

## AI-generated content for review *(working drafts only — deleted at finalise)*

> 📋 Every value or decision the PM did not state appears here, matching an inline `⚠️ *AI GENERATED — review*` marker at its point of use. The PM confirms or corrects each row; the section and all markers are removed at finalise.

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
