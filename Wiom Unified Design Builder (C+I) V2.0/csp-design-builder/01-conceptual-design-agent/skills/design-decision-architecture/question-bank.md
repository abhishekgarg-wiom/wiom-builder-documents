# Question bank — Design Decision Architecture (Document 2)

**Bank version:** v1.0 · 2026-10-14 · **Status:** Draft, awaiting the decider's confirmation. Built from locked Document 1 (`source/Document_1_Locked.md`) and Satyam's brief (`source/Document_2_Brief.md`).

This file is **the only place the questions live**. The skill reads it fresh on every run and asks what it says, in the order it gives. The critic (`decision-architecture-agent`, CRITIC mode) holds every answer to that question's *Good answer* and *Push back when*. To change what gets asked, change this file and note it in `CHANGELOG.md`.

## Contents

- How this file works
- **S · Setup** (Gate 0): S1, S1b, S2–S6
- **A · The architecture** (Gate A): A1–A9
- **W · The worked example** (Gate W): W1–W8
- **C · Close** (Gate F): C1–C4

---

## How this file works

Each question is one block. Its fields:

| Field | Meaning |
|---|---|
| **Ask** | The question, in plain words. Ask it this way or close to it |
| **Why** | What breaks in Document 2 if this goes unanswered. Say it when the user asks why |
| **Pre-load** | What to fetch or propose *before* asking, so the user corrects a concrete proposal rather than facing a blank page |
| **Good answer** | What a usable answer contains |
| **Push back when** | The tests that send the question back. Push back once, kindly, with the reason |
| **Doc section** | Where the answer lands in Document 2 (see `output-format.md`) |

**Statuses.** Each answer is recorded in `RUN_LOG.md` with one of these:

| Status | Meaning |
|---|---|
| `ANSWERED` | The user gave or confirmed an answer that passes *Good answer* |
| `OPEN` | Nobody in the room can answer. Record the gap, the owner needed, and the decision it affects. This is allowed; Document 1 says open items do not block the architecture |
| `N/A` | The question does not apply. Record why |
| `PROPOSED` | A Pre-load proposal the user has not confirmed yet. **No gate passes while any question is still PROPOSED** |

**Labels.** Every claim written into Document 2 also carries a label:

| Label | Meaning |
|---|---|
| **Settled** | Cited to a Locked or Final source |
| **Derived** | Reasoned from settled sources, and confirmed by the owner as the proposal |
| **Open** | Needs an upstream decision. Name the owner |

**Gates.** Gate 0 needs only the owner's confirmation; no critic runs at Gate 0. Gates A, W and F each need a CRITIC pass, then the decider's confirmation (S1 names the decider). If the decider is not in the conversation, the user may relay the confirmation. Record it as `relayed by <name>`, and the critic treats it as valid.

**Pace.** Ask one question per turn, or one tight group of questions that share a table (S1 with S1b, for example). Never ask a whole bank section at once.

---

## S · Setup — Gate 0

### S1 — Owner and decider
- **Ask:** Who owns this draft of Document 2, and who confirms it at each gate?
- **Why:** The brief named Dhruv as owner; Dhruv asked to pass it to Ashish. A draft with no confirmed owner has nobody to answer the Open items.
- **Pre-load:** The thread note in `source/Document_2_Brief.md`.
- **Good answer:** One named owner, any co-drafters, and the decider (by default Satyam, who commissioned it).
- **Push back when:** The owner is "the team" or "both"; or the user is not the owner and has not checked with them.
- **Doc section:** Status.

### S1b — Owner roster (asked once, up front)
- **Ask:** Before we start, who owns each of these? Leave any you don't know as "don't know"; I'll mark it OPEN.
  - Wiom's objective and the constitution (the founder, by name)
  - The Customer OS and the CSP OS
  - Commercial policy
  - Doctrines and the glossary: the Customer Adoption Doctrine, Recharge Belief, Payment Flows, the glossary lock
  - Data and baselines
  - Each customer lifecycle stage (discovery, onboarding, use, recharge, help, closure)
- **Why:** Almost every OPEN item needs an owner. Asking once here saves asking again in A2, A6, A7 and A8, and stops the critic from flagging the same missing owner four times.
- **Pre-load:** Routing already stated in the sheets, for example CXB-C108: doctrine conflicts go to Ashish; OS conflicts go to Satyam or Adit Goel. Propose those owners and ask the user to confirm them.
- **Good answer:** A name for each owner, or "don't know", which becomes OPEN. Later questions reuse this roster.
- **Doc section:** Accountability; Open items.

### S2 — Deadline, consumer, run folder
- **Ask:** When is the draft due, and who or what consumes it? Where should the working files go?
- **Why:** The brief ties it to the Solution agent going live, with the draft due before Friday 16 Oct 2026. The timebox sets how many Open items are acceptable.
- **Pre-load:** Propose the brief's date. Propose a run folder next to Document 1: `<Document 1 folder>/doc2-run-<YYYY-MM-DD>/`.
- **Good answer:** A date, the consumers (the decider, the Solution agent, the design team), and a folder.
- **Doc section:** Status; Work plan.

### S3 — Draft to continue or start fresh
- **Ask:** Is there an existing Document 2 draft to continue, such as the 14 Oct skeleton, or do we start fresh?
- **Pre-load:** The skeleton link in `references/sources.md` §5.
- **Good answer:** A link or file to continue, or "fresh".
- **Push back when:** The user wants to start fresh while an existing draft already carries comments from others. Ask whether those comments need carrying over.
- **Doc section:** none (it sets where you write).

### S4 — Sources in scope
- **Ask:** Do we use the Rules & Tradeoffs sheet as listed, plus the OS documents in the builders? Is there other evidence I should read: tickets, funnel data, research?
- **Why:** The brief says to use the rule sheet as input. Evidence about real users comes from outside the sheet.
- **Order:** ask S4 only after S1, S1b and S2 are answered, so the owner is known before any loading starts.
- **Pre-load:**
  - Export all four sheet tabs, including Open Questions (`references/sources.md` §4).
  - Report the row count for each tab.
  - Pull the builders.
  - Launch the agent in EVIDENCE mode on "inventory": status counts, overlaps and conflicts.
- **Also ask:** Is each key doctrine actually locked? List each with the status its file header gives:
  - Customer Adoption Doctrine
  - Recharge Belief Doctrine
  - Payment Flows Doctrine
  - Unified Attention Framework v1.5
  - CSP and Customer OS Principles
  
  Also ask where the L3.4 and L3.5 principle documents live. The sheet cites them, but no file in the builders matches.
- **Good answer:** The confirmed list of sources, and any extra evidence with its location. Each key doctrine's real status, confirmed by its owner where the file header disagrees with the sheet.
- **Push back when:** Counts differ from the last run and nobody knows why. Ask before you proceed.
- **Doc section:** Status (Inputs).

### S5 — The journey for the worked example
- **Ask:** Which complete customer journey should demonstrate the architecture? Where does it start and end?
- **Why:** The brief asks for one complete customer journey. A journey cut in half cannot show purpose, obligations or measurement.
- **Pre-load:** Offer at most four options from `04-workflow-context/`, recommended first:
  - Welcome Internet → First Recharge (recommended: the adoption goal, CX-12, and the densest rules)
  - Booking fee → address
  - Recharge → ISP renewal
  - Service task → resolution
- **Good answer:** One journey, with a start event, an end event and the customer it serves.
- **Push back when:** It is a CSP journey. The brief says customer, though a CSP journey can follow later. Also push back when it is a single screen.
- **Doc section:** Worked example.

### S6 — How the decider wants to review
- **Ask:** Should the draft be a shared doc people can comment on, a markdown file, or both? Should I post it to #ux-priorities when it is done?
- **Pre-load:** Recommend a shared Claude Doc, plus a `DOCUMENT_2.md` export for the Solution agent.
- **Good answer:** The format or formats, and whether to post. Posting needs a separate yes at the time.
- **Doc section:** none.

**Gate 0:** S1–S6 and S1b are ANSWERED or OPEN, and the owner confirms. No critic runs at Gate 0. A missing owner (S1) or journey (S5) blocks the gate.

---

## A · The architecture — Gate A

### A1 — Foundations: Wiom's objective and the constitutional truths
- **Ask:** Here is Wiom's objective and the constitutional truths, as I found them in the sources. Are these the right statements, and are they the current versions?
- **Why:** Document 1 §1 says every decision follows from these. If they are paraphrased instead of cited, nothing downstream can be called Settled.
- **Pre-load:**
  - Quote the objective from Document 1 §1 and `00-Wiom-Company-Context.md`.
  - EVIDENCE-mode search for "constitution" and "constitutional" across both builders and org-context.
  - List each truth with its file and section.
- **Good answer:** Each statement quoted, with file and section, and marked Settled. Missing ones are OPEN, with their owner (the founder).
- **Push back when:** A truth is written from memory. A truth is really a commercial policy, such as autopay or discounts.
- **Doc section:** The decision chain.

### A2 — Rule classes
- **Ask:** Do these five classes fit how authority really works here? Who can change each one?
  - foundational constraint
  - commercial policy
  - experience principle
  - implementation standard
  - process rule
- **Why:** Document 1 §2 found rules of different authority mixed together. Without classes, every sentence looks equally binding.
- **Pre-load:**
  - The five classes, each with a proposed change-owner.
  - An EVIDENCE-mode proposed class for each of the 85 Design Tradeoffs rows, grouped by Section.
  - Confirm the classes in batches by Section. Ask about the rows that are hard to place, not row by row.
- **Good answer:**
  - The classes confirmed or edited, each with a change-owner.
  - Every Design Tradeoffs row assigned to a class, or marked OPEN.
  - The Builder Rules defaulted by Layer and Category: Implementation → class 4; Process → class 5. Other Conceptual rows default to class 3 (experience principle), unless the row cites a commercial or OS source. Those rows are proposed as class 1 or 2 for the owner to confirm.
- **Push back when:** A class has no change-owner. A commercial policy is filed as a principle, which would make it unchangeable by accident.
- **Doc section:** Rule hierarchy.

### A3 — Governing principles
- **Ask:** Here are candidate principles, with the rules that follow from each. Which do you keep, merge, reword or drop? Is a principle missing?
- **Why:** The brief asks for "a small set of governing principles with sources and scope" and wants rules shown to follow from them. This is the core of the architecture.
- **Pre-load:**
  - P1–P8 from `references/sources.md` §5.
  - Re-run EVIDENCE mode to refresh which Design Tradeoffs rows and how many builder rows link to each principle.
  - Flag rows that fit no principle.
- **Good answer:**
  - 5–9 principles.
  - Each with: a one-line statement, scope (Both / CSP / Customer), source file and section with status, and the rule IDs that follow from it.
  - Each labelled Settled or Derived.
- **Push back when:**
  - There are more than 9 principles. They are then rules, not principles.
  - A principle has no source.
  - A principle is a restated commercial policy.
  - Two principles always point the same way. Merge them.
  - A principle no rule follows from.
- **Doc section:** Governing principles.

### A4 — Prioritisation basis
- **Ask:** When two barriers compete for design time, how should we compare them? Should we keep frequency, severity, recoverability and rights affected, and route each barrier to the core journey, an exception path, or upstream to the OS?
- **Why:** Document 1 §3 names prioritisation as the first gap: "the most visible request can become the objective."
- **Pre-load:** The four tests and three routes from the skeleton. Ask whether any data source already measures frequency and severity, for example tickets or call reasons.
- **Good answer:** Tests and routes confirmed, with the evidence source for each test. Any scale or threshold is set from data, or marked OPEN.
- **Push back when:** The user proposes a numeric threshold with no baseline. The brief says "do not invent a benchmark". Also push back when "founder asked" or "recent complaint" appears as a test.
- **Doc section:** Prioritisation basis.

### A5 — Experience expectations
- **Ask:** For customers and for CSPs, what must a person understand, decide, accomplish and verify, and what happens when it goes wrong? Is the customer app's governing purpose decided yet?
- **Why:** Document 1 §3: teams need clarity on what people must understand and accomplish. Open Question 6, the customer app's purpose, sits above this.
- **Pre-load:**
  - The skeleton's two-by-five table of expectations, seeded with rule IDs.
  - Open Question 6 from the sheet.
- **Good answer:**
  - Each cell states an expectation and cites its rules.
  - The customer app's purpose is either quoted, with the person who aligned on it, or marked OPEN, with owners "product + design + journey and OS owners; founder alignment" (Document 1, "What to do" item 3).
- **Push back when:** An expectation is a metric, such as "conversion goes up". An expectation is a feature, such as "show a banner". Coverage stops at acquisition without saying so.
- **Doc section:** Experience expectations.

### A6 — Trade-off precedence and the known conflicts
- **Ask:** When legitimate considerations conflict, which wins? Then take each conflict already found in the sheets: resolve it with a principle, or name who must decide it.
- **Why:** Document 1 §3 says detailed rules alone do not give the order of precedence.
- **Pre-load:**
  - The six-level precedence from `references/sources.md` §5.
  - Re-run EVIDENCE mode on "conflicts" to refresh the list, including any new conflict noted in the sheets' Notes column.
  - Show **all** conflicts in one table, each with its proposed handling: resolve via a principle, route to the owner from S1b, or not a real conflict. Ask the user to accept the table. Then use AskUserQuestion only on the 2–4 conflicts they contest. Never ask one turn per conflict; there can be 15 or more.
- **Good answer:**
  - The order confirmed.
  - Every conflict either resolved, with the principle that resolves it and the winning rule, or OPEN, with the decision owner and the decision it affects.
- **Push back when:**
  - A resolution changes a Locked doctrine without its owner.
  - "It depends", with no condition stated.
  - Rights are ranked below efficiency.
- **Also ask (Document 1 §4):** Which outcomes does design *solve for*, and which must it only *manage or protect*? Examples of the second kind are rights, CSP viability as a floor, and operating efficiency.
  - Propose a two-column split from the precedence order: levels 3–4 are solved for; levels 1, 2 and 5 are protected.
  - Ask the owner to confirm the split.
- **Doc section:** Trade-off principles.

### A7 — Measurement and benchmarks
- **Ask:** For an expectation, what observed outcome proves it was met? What must not get worse? Where do baselines come from today?
- **Why:** Document 1 §3: activity signals stand in for evidence of success. The brief: "Expectation comes before metric."
- **Pre-load:**
  - The six-step chain from the skeleton.
  - EVIDENCE mode on the builder rules with Category = Measurement: the Samajh Funnel, instrument-before-ship, CXB-I178.
- **Good answer:**
  - Success evidence kept separate from diagnostic signals.
  - Guardrails named.
  - A baseline source named for each.
  - Benchmarks only with a stated basis.
- **Push back when:**
  - Taps, time on screen or drop-off is offered as proof of success.
  - A benchmark is given without a baseline or a precedent.
- **Doc section:** Measurement and benchmarks.

### A8 — Accountability
- **Ask:** For each decision type, who proposes, who decides, who is consulted? Who are the journey owners for each lifecycle stage?
- **Why:** Document 1 §4: design, the journey owner and the OS owner have distinct responsibilities, but none is sealed off. An interface decision must never silently create policy.
- **Pre-load:**
  - The skeleton's decision-rights table.
  - The six customer lifecycle stages: discovery, onboarding, use, recharge, help and closure.
  - The CSP journeys from the workflow context.
- **Good answer:** The table confirmed. Each stage has a named owner, or is OPEN with who will name one.
- **Push back when:** Design is the decider on a change to a right or an OS state. Nobody owns the review after release.
- **Doc section:** Accountability.

### A9 — Labels check
- **Ask:** (Check, not a question.) Is every claim in sections 1–8 labelled Settled, Derived or Open?
- **Why:** The brief: "Distinguish what is settled, what you are deriving, and what needs an upstream decision."
- **Good answer:** No unlabelled claims. Each Settled claim has a citation.
- **Doc section:** all.

**Gate A:** A1–A8 are ANSWERED or OPEN, A9 passes, and CRITIC mode returns PASS (or PUSHBACK with every item recorded as a stance). Then the decider confirms principles, precedence and classes.

---

## W · The worked example — Gate W

Ask W1–W7 in order, one per turn, for the journey chosen in S5. Each answer must use the architecture from Gate A, by naming the principle, class, test or owner it relies on. Show the reasoning before any screen.

### W1 — Purpose
- **Ask:** What outcome does this journey owe the customer, and how does it contribute to Wiom's objective?
- **Pre-load:** The journey's rules from both Builder tabs (EVIDENCE mode, filtered by journey keywords), and the matching Design Tradeoffs rows.
- **Good answer:** One sentence of outcome, in the customer's terms. One sentence linking it to Wiom's objective. Principles cited.
- **Push back when:** The purpose is a business metric ("increase recharge rate"), or a screen ("a better recharge page").

### W2 — Customer context
- **Ask:** Who is using it, in what situation, with what knowledge and constraints? What here is evidence, and what is assumption?
- **Pre-load:** 14-Customer-Persona, `customer-personas.md`, and any evidence named in S4.
- **Good answer:** Each claim tagged `[EVIDENCE: source]` or `[ASSUMPTION]`.
- **Push back when:** The context is generic ("users want it simple"), or nothing in it is evidenced.

### W3 — Governing obligations
- **Ask:** Which current OS rights, promises, states and rules apply? Where is the interpretation unresolved?
- **Pre-load:** EVIDENCE mode over the Customer OS docs and the journey's workflow `00-core.md` and `02-lifecycles.md`. List each obligation with its file, section and status.
- **Good answer:** Each obligation is cited, with the status of its source. Unresolved interpretations are listed as OPEN, each with its owner.
- **Push back when:** An obligation is uncited. A Draft or WIP doctrine is treated as Settled.

### W4 — Expected experience
- **Ask:** What must the customer understand, decide, accomplish and verify? What happens when something goes wrong: a failed payment, expiry, a refund, being offline?
- **Pre-load:** The A5 expectations, narrowed to this journey; the failure branches in the workflow steps.
- **Good answer:** The four verbs plus at least two failure paths. Each item traces to a principle or an obligation.
- **Push back when:** Only the happy path is covered. Screens are described in place of expectations.

### W5 — Current barriers and priorities
- **Ask:** Where does today's experience fall short, what evidence shows it, and which barrier goes first?
- **Pre-load:**
  - Live violations the builders flag (`references/sources.md` §5).
  - The workflow `issues-register.md`.
  - Evidence from S4.
  - Score each barrier on the A4 tests.
- **Good answer:**
  - Barriers listed, each with evidence and an A4 score.
  - One chosen first, and why.
  - Each routed to the core journey, an exception path or upstream.
- **Push back when:**
  - A barrier has no evidence.
  - The order follows recency, not the A4 tests.
  - An OS gap is being patched in the UI.

### W6 — One real trade-off
- **Ask:** Pick one real trade-off in this journey. What are the options and the competing considerations? What do you propose, and which principle produces that decision? Does it belong in the core journey, an exception path or upstream in the OS?
- **Pre-load:** Candidates from the A6 conflicts that touch this journey, for example autopay or monthly-equivalent prices.
- **Good answer:** All of the following:
  - at least two options
  - the considerations on each side
  - the decision
  - the principle and precedence level that produce it
  - the placement, with frequency, severity, recoverability and rights affected
- **Push back when:**
  - The trade-off is hypothetical.
  - The decision cites no principle.
  - Placement is missing.
  - The decision quietly changes a commercial policy.

### W7 — Measurement and ownership
- **Ask:** What will show improvement, what must not deteriorate, how will we measure it, and who owns the decision and the result? What is the baseline, and what is the basis for any benchmark?
- **Pre-load:** The A7 chain applied to this journey; the A8 owners.
- **Good answer:**
  - One success measure: an observed outcome, not a diagnostic signal.
  - Guardrails.
  - Method.
  - Baseline with its date and denominator, or OPEN with the data owner.
  - Benchmark basis, or no benchmark.
  - Named owner of the decision and of the result.
- **Push back when:** The benchmark is invented. A diagnostic signal is the success measure. Nobody owns the result.

### W8 — Item 8 of the brief
- **Ask:** Item 8 of the brief is blank. Has the decider said what it should be?
- **Good answer:** Its content, quoted, or OPEN with owner Satyam.

**Gate W:** W1–W8 are ANSWERED or OPEN, and CRITIC returns PASS. Then the decider confirms the worked example.

---

## C · Close — Gate F

### C1 — Open items register
- **Ask:** (Compile, then confirm.) Here is every Open item, with its owner and the decision it affects. Is anything missing or wrongly owned?
- **Good answer:** One table: gap, owner needed, decision affected, and whether it blocks the example.

### C2 — One-page work plan
- **Ask:** What is the timebox, and what does each day deliver? What is the stop condition?
- **Why:** Document 1 §6: a named owner, a timebox, and a stop condition in case the method adds process without improving decisions or experiences.
- **Good answer:**
  - Dated steps.
  - A stop condition that can actually be observed. For example: "the architecture changed no real decision in the worked example".

### C3 — Length and order check
- **Ask:** (Check.) Is the architecture about 3–4 pages, with the worked example concise? Does the reasoning come before any screen?
- **Push back when:** The draft runs past about 5 pages, or a screen proposal appears before its reasoning.

### C4 — Hand-off
- **Ask:** Shall I export `DOCUMENT_2.md` for the Solution agent, and post the link in #ux-priorities?
- **Good answer:** An explicit yes or no for each. Draft any Slack post first and show it to the user before sending.

**Gate F:** C1–C3 pass, CRITIC FINAL returns PASS, and the decider confirms.
