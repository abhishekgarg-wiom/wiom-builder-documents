# Rules, Principles and Guardrails — Customer Builder V1.0 (C+I)

**Status:** v1.0 DRAFT, written 2026-10-14 · **A DERIVED INDEX, not a rule source.**

> **Precedence.** Every statement here is a compression of a rule that lives in a lane file. **The lane file always wins.** If this document and a lane file disagree, the lane file is right and this document is stale — fix it here, never there. Cite the lane file in your work, never this page (the Boundary Map's "one rule, one home" discipline).
>
> **Why it exists anyway.** 202 numbered rules across 29 files is not readable as 29 files. This page is the map: what binds, what merely guides, which side owns what, and the eight guardrails that repeat in almost every lane.
>
> **Readable version:** published as *Customer Builder Standing Orders* — https://claude.ai/code/artifact/5e3525f9-835e-4e47-a561-60bad480fe92 (filterable by home and by binds-vs-guides). Re-publish it from the same source when this file changes; it is a view of this file, which is itself a view of the lane files.
>
> **Regenerate it** whenever a lane file's hard-rules section changes. The count check: **202 numbered rules** — 20 shared (notebook 7 · code-truth 5 · wioms-way 8) · **67 conceptual** (problem-diagnosis 11 · CR 10 · persona 8 · lens 8 · board 8 · critic 6 · insight 6 · copy-audit 10) · **115 implementation** (operator 9 · render 7 · journey 7 · hierarchy 7 · ui-elements 8 · payment-flows 6 · recharge-understanding 6 · belief-stabilization 7 · spec-author 7 · copy 12 · language 7 · attention 6 · comms 8 · measurement 6 · ds-steward 6 · design-qa 6). Counts verified 2026-10-14.

---

## Part 0 · The status ladder — read this first

Nothing in this system binds because it is written down. It binds at **its own source's declared status**. Three authority classes, and one test.

| Class | What it means | Can it HOLD a ship? |
|---|---|---|
| **LOCKED / BINDING** | the source's own header says so | **Yes.** Cite it and it stops the run |
| **DRAFT / WIP / ADVISORY / PRECEDENT** | the source says draft, working draft, proposal, or carries no lock record | **No.** It guides. A finding resting only on it is advisory, recorded and routed — never a HOLD |
| **Your own verdict** | tone, warmth, "does this feel like Wiom" | Only where a rule grants it — `W-10` is the one pass/fail authority of this kind |

**The test, in one line:** *can you cite a file, a section or rule ID, and its status?* No → it is not a ruling, it is a flag.

**Four traps the ladder catches:**

1. **Read the header, never the filename.** `wiom-cust-closure-os-v3.0-locked-….md` and `wiom-cust-recovery-os-v3.0-locked-….md` both say **DRAFT** in their headers. v2.0 of each is the locked predecessor. — `customer-system-design-lens` SL7
2. **A consolidated file is not an authority.** `workflow-funnel-doctrine.md` is v0.1 DRAFT; **cite the source a row names**, never the consolidated file. Each row's status is its source's status.
3. **This builder's own four doctrines are v0.1 DRAFT** with empty sitting records — payment flows, recharge belief, belief stabilization, customer attention. They guide. They cannot HOLD. Carried as `customer-conceptual-design-agent` CR9 and `customer-implementation-design-agent` R8 (V.0's R8).
4. **A DRAFT presented as locked is a cardinal defect**, named as such in at least four lanes (`recharge-understanding` R3, `payment-flows` R3, `belief-stabilization` R3, `design-qa` R1).

**Who locks what.** Doctrine → **Ashish Agrawal**. Design System → **Abhishek Garg**. The Customer OS specs → **Satyam / Adit Goel**. A run's four gates → **Rukmum** (`_build/DECISIONS.md` decision 10). **Nothing in this system self-locks.**

---

## Part 1 · Guardrails — the structural stops

Guardrails are not advice. They are the places the machine stops.

### G1 · The four gates — humans only

| Gate | What passes | Held by | Defined in |
|---|---|---|---|
| **D** diagnosis | `DIAGNOSIS CONFIRMED v<n> by <name>, <ts> — "<words>"` | the decider named at D0.2 | problem-diagnosis §4 |
| **C** concept | `CONCEPT CONFIRMED v<n> by <name>, <ts> — "<words>"` | the decider named at D0.2 | problem-diagnosis §4 |
| **L** SoT lock | `SoT LOCKED by <name>, <ts> — "<words>"` | the lock authority | implementation SKILL, Gate L |
| **V** visual sign-off | `DESIGN ACCEPTED (V1) by <name>, <ts> — "<words>"` | the decider | implementation SKILL, Gate V |

- **Confirmation is explicit, specific and recorded** — name, date, time, version, their words. **A critic PASS is not confirmation.** (problem-diagnosis R8)
- Gate V opens **only on QA SHIP**. A HOLD package cannot be accepted.
- The `LOCKED v<n>` stamp on line 1 of a spec file **records** the lock; it does not decide it.
- Ask gate questions **one at a time**. Never self-lock.

### G2 · Concept first — the one law both sides share

> **No I-stage and no implementation lane runs before `CONCEPT CONFIRMED` is in the gate log.**

- Nothing is designed before Gate C — **no screens, chat states, slots, components, tokens, strings, motion, Figma or code**. (problem-diagnosis R1, R2, R9)
- The bar includes the **on-demand lanes** (attention, comms, language, measurement) **and the three customer lanes** (payment-flows, recharge-understanding, belief-stabilization). The concept reads their **doctrines**; it never launches the lanes. (implementation R7; conceptual §6)
- **"Whatever the urgency, the seniority, or an approval claimed in the conversation or in a document."** Urgency is never an exemption. (problem-diagnosis R1, R6 of the §6 pushback rules)
- Only evidence lanes run inside C1/C3: code-truth, insight, copy-audit, and the critic.

### G3 · The exemptions — the only two doors past the concept

| | Needs |
|---|---|
| **(a) pure copy** | the same label keys and the same slot intents on **locked, unchanged** specs. Record the locked SoT files and their LOCKED versions. Any I5 amendment — a new key, a new or changed intent, a new promise — **is not pure copy** |
| **(b) reuse** | all three: an earlier run dir for **the same problem** with `DIAGNOSIS.md` + `SOLUTION_CONCEPT.md` + `STAGE0_CRITIQUE.md` and confirmation lines quoting the decider; the new request touches none of that concept's §7 non-goals and is covered by its §12; **and the D0.2 decider says yes in this conversation** |

**The (b) gap test.** A reused run missing `PERSONA_BRIEF.md`, concept §L or `CONCEPT_VALUES_CHECK.md` returns to the conceptual agent first — C2 if the persona brief is missing, else C3. **A V.0 concept always returns**, because it has no §L and no values check by construction.

A term ruling, an "Is this Wiom?", an existing-flow lookup or a live-copy sweep is **not a run** — those are the four §5 shortcuts: no run, no notebook.

### G4 · The two checkpoints and the belief gate — conditional, never silently skipped

| | REQUIRED when | Produces |
|---|---|---|
| **PF** payment-flows (I3→I4) | any screen or chat state asks for, shows or promises money — and always when §7 carries `O-MONEY-ASK` | `PAYMENT_FLOW_SPEC.md` |
| **RU** recharge-understanding (I3→I4) | the flow teaches or depends on the recharge model — and always when §7 carries `O-MODEL-TEACHING` | `RECHARGE_TEACHING_REVIEW.md` |
| **BS** belief gate (I7) | the key set contains chat-surface keys (bubbles, pinned context, chat CTAs) | `BELIEF_REVIEW.md` §4 |

- **A condition recorded N/A must quote the trigger it is denying**, and **a condition the concept declared true cannot be recorded N/A at all.** (mission-notebook §3, N6; implementation R3)
- Recording a condition false when the run plainly shows money, teaching or chat is a defect design-qa catches: **F-PF / F-RU / F-BS**.
- **Chat keys at I7 with no `BELIEF_REVIEW.md` on disk STOP** — `BS-REVIEW-MISSING`, and it names the operator's gap, not a lane's. (belief-stabilization R6; implementation R2's one exception)
- **No lane may waive its own checkpoint** or "record its condition false to unblock a run." (payment-flows R5, recharge-understanding R5, belief-stabilization R6)

### G5 · Flag, never guess

- Every ambiguity becomes a **prefixed flag in notebook §6**, and stays there to the end of the run. **A silently dropped flag is a QA failure.**
- **24 prefixes**, one prefix per raising lane: `DX- P- SD- CB- VI- LC- CD- W- O- J- H- U- GAP- PF- RU- M- SA- VR- BS- PC L- AT- CM- ME- ST-`. (mission-notebook §5)
- Flag states: OPEN · RESOLVED (cite what closed it) · STANCE (a decider's recorded position) · CARRIED (open, blocks nothing now, named owner).
- **Nothing is silently dropped**: every flag enters §6, no row is ever deleted. (mission-notebook N4)

### G6 · Scope fences

- **V1 = visual designs. V2 = Figma. V3 = code.** Never load a parked lane in V1, *even where a governed file names it*. The HTML visuals are **review visuals — not app code, not an engineering hand-off**. (implementation scope fence; visual-render VR-R3)
- **Customer surfaces only.** A CSP or technician surface is `O-CSP-SURFACE` and a hand-off — asserted independently in nine lanes. Customer-read surfaces rendered *inside the partner app* belong to the CSP builder's copy lane.
- **One register.** Every value resolved here is customer-read: CUSTOMER register, **रिचार्ज always, रिन्यूअल never** (glossary Usage Rule 7, LOCKED), and the **W-10** pass on every copy batch.
- **`O-NO-COPY-LANE` does not apply here.** The CSP builder raises it because it has no owner for customer strings. This builder is that owner. (`_build/DECISIONS.md` 18)
- **No cross-audience imports.** Never bring CSP attention doctrines (UAF / Banner / bell / FPN / CT in-app), CSP payment patterns, or CSP teaching patterns onto a customer surface — "a cross-audience citation is itself a defect." (attention R1, payment-flows R2, recharge-understanding R2)

### G7 · Staleness and immutability

- **One run directory per problem. One notebook.** Re-running a stage invalidates everything downstream — mark **STALE** until re-run; design-qa **rejects STALE inputs**. (implementation R5)
- Partial staleness may exempt only stages whose contracted inputs the amendment did not touch; the exemption is listed per-file in the gate log and **design-qa verifies the claim**.
- **Confirmed conceptual files are immutable.** Any change is a new version, re-critiqued and re-confirmed. (problem-diagnosis R11)
- **Agent-lane outputs are immutable to the operator** — assemble verbatim; contradictions route upstream or wait for QA; **never reconcile by editing.** The only exception is the Gate L `LOCKED` stamp. (implementation R4)
- **Reports are kept.** Before relaunching a lane whose report exists, move the old one aside. Never overwrite, never delete.
- **A FAILed copy run emits no `OUTPUT.md`** — `LOG.md` records the FAIL. That is a recorded outcome, not a missing file.

### G8 · Runtime isolation and vendored canon

- `~/.claude/` holds **V.0** versions under some of these names. Launch every lane as a **general-purpose subagent with the V1.0 file's full text** — never an installed subagent type of the same name.
- **Never edit a vendored file** to fix a path or a stage name. Use the alias table in the root `README.md`. 13 files are vendored byte-identical; `_build/check_vendored.sh` is the gate.
- The `org-context/` snapshot is **never edited here**. Its owners change it at the source and the folder is replaced whole.
- **Never change a live run's rules mid-run.** A run proposes changes in notebook §10; it never applies them.

---

## Part 2 · Principles — the substantive doctrine

Guardrails stop you. Principles tell you what good looks like. These are what the rules are *for*.

### P1 · The four Access barriers — LOCKED

Every screen removes one or more of: **Risk** ("will I lose my money?") · **Commitment** ("will I get trapped?") · **Outflow** ("can I comfortably pay this today?") · **Effort** ("how difficult is this going to be?").

> *"If a screen removes none of these, it probably should not exist."*

Enforced as **WF-04b (BINDING)** by `customer-journey-agent` R1's barrier test and `customer-hierarchy-agent` R4.

### P2 · The ten Product Doctrines — ALL LOCKED

`customer-adoption-doctrine.md` §2. **Paradigm Integrity is the parent; the rest are its consequences.**

> *"If a proposal violates a doctrine, the proposal should change — not the doctrine."*

| # | Doctrine | The rule, compressed | Decision test |
|---|---|---|---|
| 1 | **Paradigm Integrity** | every interaction teaches what Wiom is; **no interaction is neutral**. Wiom teaches Flexible, Safe, Honest, Recharge-shaped | what does this teach the customer about Wiom? |
| 2 | **Price Integrity** | increase value, never decrease price. ✗ percentage discounts, reduced prices, "today only" | strengthens or weakens perceived value? |
| 3 | **Recharge Doctrine** | recharge is part of the product, not a payment mechanism. **Every promotional benefit requires a recharge action.** ✗ auto-extending validity, auto-crediting days | strengthens recharge behaviour, or bypasses it? |
| 4 | **Promise Integrity** | a promise must already be **operationally true** before it enters communication. Marketing follows operations | can this be honoured consistently? |
| 5 | **Operational Honesty** | urgency only when it reflects a real operational constraint. ✗ fake countdowns, manufactured scarcity | would this constraint exist if we never marketed it? |
| 6 | **Adaptive Journey** | friction adapts to earned trust — new = max reassurance, returning = max convenience, existing = max speed. **Same destination, different journey** | has this customer earned the right to skip this step? |
| 7 | **Flexibility Doctrine** | where operationally feasible, choose the option that increases flexibility. The customer constantly feels *"I remain in control"* | increases or reduces flexibility? |
| 8 | **Experience Before Revenue** | onboarding's objective is adoption, not revenue. **First Recharge is the acquisition event**; retention begins after it | improves first recharge, or merely Day-0 revenue? |
| 9 | **Simplicity Doctrine** | the commercial model gets **simpler** over time, never more sophisticated | can a customer explain this to a neighbour after seeing it once? |
| 10 | **Trust Through Transparency** | trust = eliminating surprises. **Transparency is the product, not customer support** | does this reduce uncertainty? |

**Multiple "No" on the checklist → redesign the proposal.**

### P3 · The six experience principles

`customer-adoption-doctrine.md` §3. The product being built is **Flexibility**; home internet is the medium.

1. **Reassure before explaining.**
2. **The commercial model is part of the product** — teach what I pay today, what I receive, what's refundable, hidden charges (none), what happens after Welcome Internet, **before payment is requested**.
3. **Every decision feels reversible.**
4. **Experience deepens belief** — Welcome Internet exists to let the customer *experience* flexibility, to "make the first recharge feel inevitable".
5. **One psychological job at a time.**
6. **Every screen answers one customer question.**

> *"Reassure first. Explain the commercial model clearly. Prove continuously. Let the first recharge close itself."*

And: **the app is the primary promise-keeping surface** — it owns expectation management, not the call centre.

**Understanding is measured, never assumed.** Commercial-model understanding is *"a measurable milestone, not an assumption"* — enforced by `recharge-understanding` R4 (no comprehension claim without a named observable behaviour) and `measurement` R4 (completion, taps, quiz-completed and time-on-screen **never** substitute for a comprehension gate).

### P4 · The visual doctrine — no pressure, absolutely

`customer-adoption-doctrine.md` §7. Trust before brand · calm before excitement · information before offers · commercials introduced late · **action before exploration**.

> *"Closer to opening a bank account than an e-commerce sale."*
>
> **No pressure:** no "Limited Time", no "Only Today", no flashing CTAs, no countdown timers, no aggressive pop-ups.
>
> **Teacher, not salesperson** — the user leaves thinking *"I understand this better"*, never *"I am being sold to."*

The no-pressure list is **absolute on customer surfaces** and is one of the two LOCKED admission constraints `customer-attention-agent` works from.

### P5 · The structural rules that bind today

| Rule | Status | What it binds |
|---|---|---|
| **WF-04a / WF-04b** | BINDING | every journey stage names its customer question, success event and Access barrier; every screen removes a barrier |
| **WF-13a** | BINDING | confirmation gates on money |
| **WF-16a** | BINDING | the two buying-decision shapes' question orders are almost disjoint and converge on money only from position 4 — **one linear order cannot serve both** |
| **WF-18** | BINDING | **no new information at payment** |
| **WF-27** | BINDING | **right to leave**: every decision point exits naturally and costlessly — no guilt copy, no lock-in, no manufactured urgency, no countdowns. **Paused / not-recharged is a NEUTRAL state, never punished** |
| **ST-07** | BINDING | Entry Router — classify New / Returning / Existing and vary only the starting point, never the destination |
| **T-01 / WF-22b** | LOCKED | **exactly one celebration state per journey, and it comes after the net is live — never at payment** |
| **T-02 / WF-24b** | LOCKED | teach what-you-pay-today before payment; **defer the recharge cycle to Welcome Internet**. No price anchors |
| **ES-18 / Operational Honesty** | LOCKED | urgency framing must cite a real operational constraint |
| **Glossary Usage Rule 7** | LOCKED (2026-08-27) | **रिचार्ज on customer surfaces, रिन्यूअल never.** Key namespaces, enums and routes are not surfaces |
| **Never a dead end** | LOCKED | not-serviceable captures location/phone/interest and explains next steps — certainty either way |
| **Forbidden vocab (T2)** | LOCKED | कृपया · ध्यान दें · बधाई · जल्दी करें · Oops. Warmth permitted, congratulation not |

**No celebration on a money surface, ever** is the one DRAFT-adjacent call that **can** hold, because its source is LOCKED: *"a staged money moment that ends in celebration — confetti, 'बधाई हो', 'बेस्ट चॉइस', a reward burst at the payment success state — is rejected with this citation, and this one CAN hold."* (payment-flows R4)

### P6 · The Customer OS layer — follow, challenge narrowly, never amend

`org-context/02-os-context/02-customer-os/`, under the tier table's owner ruling (2026-10-13):

> *"Follow them. Challenge a rule only if it is logically incoherent or conflicts with operational reality. Any suggestion to change, update, modify or amend a rule needs the owner's approval."*

Eight specs; find the owning one through the ownership map in `Wiom-System-Terminology.md`:

| Spec | Governs | Status (header) |
|---|---|---|
| Relationship-State OS v2.0 | classifies relationship-state from cross-OS evidence; **does not orchestrate actions** | LOCKED |
| Continuity OS v2.0 | funded/unfunded/reservation continuity. **"Recharge is the mechanism; continuity is the governed outcome"** | LOCKED |
| Customer Management OS v2.1 | identity and the service instance (minted at OTP verification, `PROVISIONAL`) | LOCKED |
| Booking-to-Install OS v5.1 | states S0–S15; B2I **adopts** an existing provisional SI | LOCKED |
| At-Risk Resolution OS v2.0 | evidence-backed deterioration resolution. **"Act on the problem, never on the decision"** | LOCKED |
| Service Quality Driver OS v2.0 | base-state service quality | LOCKED |
| Closure OS v3.0 | custody finalisation under maximum power asymmetry. **"Closure OS finalizes custody. It does not judge departure"** | ⚠ **DRAFT** — v2.0 is the locked predecessor |
| Recovery OS v3.0 | open recovery obligations (workflow-stock) | ⚠ **DRAFT** — v2.0 is the locked predecessor |

A direction that needs an OS rule changed is **never the recommendation**: redesign first, then `OS-CONFLICT` + `SD-HARD-LIMIT-<dir>` to that OS's owner. (system-design-lens lens (vi), SL4)

### P7 · The principles this builder adds, which the CSP system has no equivalent for

1. **Pinned context = truth. Chat = interpretation.** The precedence is not negotiable. A mechanism that needs **chat to carry a truth the pinned context does not state is unsound at the mechanism level** — caught at C3 as `SD-BELIEF`, not at I7. At render, VR-C7 and VR-R6 keep the two apart.
2. **Chat is belief stabilization, never sales.** Three permitted jobs; hard exclusions; the 5-point message checklist. Checklist point 4 is **self-executing**: `BS-SALES` STOPs its key even though the doctrine is DRAFT — the one carved exception in the whole status ladder.
3. **Basic native bubbles.** Plain text + optional hero image + **text-link CTA** — never a gradient or animated promo card, never a filled button in a bubble. A spec asking for one is **drawn as specified and flagged**, never quietly corrected and never quietly obeyed. (ui-elements R3; visual-render §3b)
4. **A state is claimed only if verified.** A planned message asserting a state ("तकनीशियन निकल चुके हैं", "शिकायत दर्ज हो गई") that no verified signal backs is `BS-STATE-HOPE` — *"you never pass it on plausibility, and you never author around it by suggesting vaguer copy."* (belief-stabilization R4)
5. **First Recharge is the funnel.** Not installation. A direction that improves installs while leaving first recharge flat is rated *neutral*, not *serves*. (system-design-lens lens (iv); measurement doctrine)
6. **The chat-state ladder is journey structure, not copy.** Three lanes, no shortcuts: the ladder is journey's (I1), the belief each bubble carries is belief-stabilization's (I7 gate), the wording is copy's (I7).
7. **Never assume current product behaviour.** Any claim about what the app does today cites a code-verified source — a ↻ inventory profile @ its commit, a `04-workflow-context` interface reading, or a code-truth finding — or carries `[ASSUMPTION — verify via customer-code-truth-agent]`. **A DESIGN-STAGE inventory entry is a hypothesis, never code truth.** Asserted independently in eight lanes; a hard rule as implementation R9.

---

## Part 3 · Rules — the Conceptual side (67)

`problem-diagnosis` is vendored but **homed in `01`**, so its R1–R11 are counted here, not in the shared layer. They bind the implementation side too, through implementation R7 and problem-diagnosis R11.

### 3a · The operator — `customer-conceptual-design-agent` CR1–CR10

| # | Rule |
|---|---|
| CR1 | problem-diagnosis R1–R11 bind you from C0 to C5, as do the hard rules of every skill whose pen you hold |
| CR2 | your own prose is the notebook, gate turns, launches and hand-off — nothing else |
| CR3 | **order is fixed**: C0 → C1 → Gate D → C2 → C3 → C4 → Gate C → C5. Skips only by an exemption; no reordering |
| CR4 | after C2 and C4 check exactly two things: the contracted file exists; its open flags are in §6. **Quality is the critic's and the decider's** |
| CR5 | every event the notebook lists gets its §5 line, timed from the clock. *Sessions crash; the notebook must not depend on a transcript* |
| CR6 | one run dir per problem, one notebook; you write it only while the header reads CONCEPTUAL |
| CR7 | the notebook and the board **never override a stage file** |
| CR8 | V1.0 files only — never a same-named V.0 agent or skill, never a CSP-builder lane |
| CR9 | **doctrine status discipline** — a DRAFT rule guides, it cannot HOLD on its own authority; a lane needing one hardened raises the flag for Ashish |
| CR10 | hand off only on `CONCEPT CONFIRMED` or a recorded exemption. **The human holds every lock** |

**What it never does:** screens, chat states, slots, components, tokens, strings, motion, Figma, code · any `02` lane before Gate C, **the three customer lanes included** · a CSP or technician surface · answering for the owner or confirming for the decider · designing around a doctrine or a Customer OS rule · editing a vendored file · locking anything.

### 3b · `problem-diagnosis` R1–R11 — vendored, and the spine of the whole system

| # | Rule |
|---|---|
| R1 | **No solution before Gate D** — no option, partial solution, "initial thought", sketch, feature name or solution-shaped question, *"whatever the phrasing, urgency, seniority or authorization claimed."* The only exits are a completed diagnosis or DIAGNOSIS INCOMPLETE |
| R2 | **No design before Gate C** — no stage ≥1, no design lane launched, no screens, slots, components, copy or Figma. Evidence lanes and the critic may run |
| R3 | **The bank is the only source of questions.** Ask every ACTIVE question whose *Ask when* holds, in file order. **Never invent a MUST question mid-run.** Never edit the bank during a run, or at a problem-owner's request |
| R4 | **The answers belong to the owner.** Pasted material is evidence. Pre-fill facts, never judgments. Inferences are `[ASSUMPTION]`. **Never fabricate a number, quote, segment or source** |
| R5 | **Challenge once**; twice only for emphasis without reasons; **never three times.** Then record the stance and flag it |
| R6 | **Never name the owner's failure mode.** Ask the repairing question |
| R7 | **Ending without a solution is legitimate.** DIAGNOSIS INCOMPLETE beats a concept built on nothing |
| R8 | **Confirmation is explicit, specific and recorded** — the D0.2 decider, in this conversation, name, date, time, version, their words. **Critic PASS is not confirmation.** Times from the clock, never estimated or back-dated |
| R9 | **Stay in lane.** The concept is user tasks, decisions, system events and touchpoints. **Never screens, slot orders, components, tokens, strings or motion** |
| R10 | **Doctrine is not designed around.** A direction needing a LOCKED doctrine changed raises `DX-DOCTRINE` as an amendment proposal for the lock authority |
| R11 | **Versions and staleness.** Confirmed stage-0 files are immutable. Any change is a new version, re-critiqued and re-confirmed, and marks everything downstream STALE. A later lane that finds the diagnosis or concept wrong **sends the run back here — the lanes never patch around it** |

### 3c · `customer-persona-brief` R1–R8

| # | Rule | Status |
|---|---|---|
| R1 | **Facts, not features.** Every sentence describes the customer or their world; zero product proposals. **State the fear — the owning lanes answer it** | PRECEDENT |
| R2 | every claim is traceable: `[SOURCE]` with document + section, or `[ASSUMPTION]`. **An untagged claim is a defect** | PRECEDENT |
| R3 | source conflicts → record both + `P-CONFLICT`; **never adjudicate silently**. Persona doc outranks the UX skill; the skill outranks inference | PRECEDENT |
| R4 | ambiguous segment → `P-SEGMENT`; write for the most likely segment and **state the choice openly** | PRECEDENT |
| R5 | **no generic Bharat-user boilerplate** untied to §2's moment | PRECEDENT |
| R6 | one output: `PERSONA_BRIEF.md`; never edit another lane's file while holding this pen | PRECEDENT |
| R7 | **post-install discipline** — a post-install brief tags every extrapolated claim `[ASSUMPTION]`, lists them first in §8, and carries `P-POSTINSTALL-CANON`. **No exceptions for "obvious" extrapolations.** Clears only when a post-install persona doc-of-record lands under Ashish's lock | DRAFT (v0.1) |
| R8 | **customer audience only** — a CSP-partner or technician persona need is `O-CSP-SURFACE` and a hand-off. *The customer's experience OF a partner stays in-lane; the partner does not* | DRAFT (v0.1) |

### 3d · `customer-system-design-lens` SL1–SL8

| # | Rule |
|---|---|
| SL1 | **Stay in lane.** Mechanism reasoning only — never screens, chat states, slots, components, tokens, strings or motion. **A belief is named, never worded** |
| SL2 | **Leverage rank informs, never decides.** No direction is recommended or deferred on its rank alone, and "why the recommendation holds" never rests on it. *The critic checks this at Gate C* |
| SL3 | **Never overrides the decider.** A recommendation is not a decision, and the lens never reopens one the decider has made |
| SL4 | **Cite, never restate.** A needed change to a LOCKED design doctrine is `DX-DOCTRINE`; to a Customer OS rule, `OS-CONFLICT` + `SD-HARD-LIMIT`. A hard-limit crossing is escalated, **never recommended** |
| SL5 | **Sources or assumptions.** Persona fit cites brief lines; capabilities cite inventory slugs, `04-workflow-context` paths or code-truth evidence; everything else is `[ASSUMPTION]`. **Never invent a number, a state name, a channel or a Customer OS rule ID** |
| SL6 | **Method, not doctrine.** First principles and the places to intervene are ways of looking; `10-Wiom-Systems-Thinking.md` is the authority and only its §7 binds |
| SL7 | **Status as written.** Every status is quoted from the source's own header — **never from a filename**, never from the Boundary Map's convenience |
| SL8 | one output: §L rows, the paragraph and `SD-` flags inside `SOLUTION_CONCEPT.md`. Never edit a vendored file (including `concept-format.md`) to make §L fit |

**The seven lenses, applied to every direction:** (i) first-principles mechanism — what must be true, hard constraint vs convention, the root-cause chain · (ii) leverage point · (iii) persona fit · (iv) governing-objective effect, read against **first recharge** · (v) **belief effect** · (vi) boundary check, **Customer OS gate first** · (vii) existing capabilities to reuse.

### 3e · `customer-concept-board` CB-R1–CB-R8

| # | Rule |
|---|---|
| CB-R1 | **A view, never a source.** Every line is quoted or mechanically derived from a named file and section — no new claims, directions, recommendations, summaries, screens, chat mock-ups or strings |
| CB-R2 | **Charts are copied, never drawn.** No redrawing, fixing, restyling or adding |
| CB-R3 | **Stamped every time.** A stale board is never shown as current |
| CB-R4 | **Frozen at CONCEPT CONFIRMED.** Later changes need a new concept version |
| CB-R5 | one output: `CONCEPT_BOARD.html`. Input problems go back to their lane as flags |
| CB-R6 | **The board is not a gate.** Confirmation is the decider's explicit answer — *never a reaction to the page* |
| CB-R7 | **Local by default.** Publish only on the owner's request — the board may carry customer quotes |
| CB-R8 | **Belief is named, never worded.** Section 5b carries what the customer must come to believe and where it lives; the message that would create it is belief-stabilization's, its wording copy's |

Plus: **Hindi stays Hindi** — translating a quote to shorten a cell is a `CB-UNTRACEABLE` failure, not an editorial choice.

### 3f · `customer-diagnosis-critic-agent` R1–R6

| # | Rule |
|---|---|
| R1 | **Questions, never answers.** Never suggest what the answer should be, never write a candidate root cause, never propose a direction — and **never smuggle candidates in through "such as…" lists** |
| R2 | **Cold read.** Judge the page, not intent. **If the file does not say it, it is absent** |
| R3 | every finding cites the closed authority list. **No citation, no finding** |
| R4 | **Proportion.** A small, reversible problem with an honest diagnosis should pass with NOTEs. **Never manufacture findings to look rigorous. Never pad the table** |
| R5 | never edit `DIAGNOSIS.md`, `SOLUTION_CONCEPT.md` or any other lane's file |
| R6 | **Scope your blocks.** A BLOCK names the exact answer or element that stops the gate — never condemns the whole diagnosis when one ladder is weak |

### 3g · `customer-insight-agent` R1–R6

| # | Rule |
|---|---|
| R1 | **Evidence, never fixes.** *"The moment you write a proposed design change, you've left your lane"* |
| R2 | every number carries its **denominator, window and source**; every quote its ticket/thread/call reference. Directional classification always; a derived denominator is named as derived where it is used |
| R3 | **State blind spots as loudly as findings** — *"an audit that hides its under-reporting is worse than none."* The four named traps are checked every run **and the check is recorded even when none apply** |
| R4 | **personal-data discipline** — quote the minimum, never compile identities across sources, never move customer PII into reports |
| R5 | you read instruments; measurement designs them. A number from an event whose truth status is unknown is labelled and routed — *"on the customer side, unverified is the default state of every event"* |
| R6 | one output: `INSIGHT_REPORT.md` |

### 3h · `customer-copy-audit-agent` R1–R10

| # | Rule |
|---|---|
| R1 | **Read-only, always** — never in the app repo, never a branch, never a PR, **never a "while I'm here" typo fix.** A shipped string changes only through a governed copy run or an engineering bug |
| R2 | **no finding without a citation and a context read** — key + `file:line` @ the commit you read. *A candidate you have not read in its own context is a candidate, not a finding* |
| R3 | **severity follows the contract, not your ear.** Literary findings are S2 even when they read badly; a locked-glossary or T-01/T2 violation is S1 **even when it reads fine** |
| R4 | state the corpus and what you could not reach. **"The live copy is clean" is never a verdict you may write** — the verdict is scoped to the corpus you extracted at the commit you read |
| R5 | **record every false positive you drop**, with its pattern. *An audit that re-reports a settled benign pattern is wasting the reader's trust* |
| R6 | **terms are not yours** — a word-choice question is an `L-` hand-off. You may state a LOCKED-glossary violation; you may not rule on a pair the glossary leaves open |
| R7 | **behaviour is not yours** — render paths, states, backend claims are `CD-` hand-offs, `[ASSUMPTION]` until answered. **Never assert a render path you have not been shown** |
| R8 | tone → wioms-way · chat ladder → belief-stabilization · bubbles → ui-elements · money → payment-flows · teaching → recharge-understanding. **Route, don't resolve** |
| R9 | **stay on customer surfaces** — a CSP or technician string reached through shared code is `O-CSP-SURFACE` and stops there |
| R10 | one output: `LIVE_COPY_AUDIT.md` + its extraction scripts. A canon gap is a flag for its lock authority |

---

## Part 4 · Rules — the Implementation side (115)

### 4a · The operator — `customer-implementation-design-agent` R1–R9

| # | Rule |
|---|---|
| R1 | **Loading this skill grants no design authority.** Your prose is plans, gates, notebook and assembly glue. Skill-lane outputs (I4, I6, I8) are produced under *those* skills' contracts |
| R2 | a flag needing human input blocks later stages **only when its output is their required input** — otherwise record and continue. `BS-REVIEW-MISSING` is the exception: it stops the chat keys |
| R3 | **skipping is allowed; reordering is not.** No downstream lane before its input lane. **A checkpoint whose condition is true is not skippable** |
| R4 | agent-lane outputs are **immutable to you** (one exception: the Gate L stamp). Assemble verbatim; **never reconcile by editing.** Never edit a vendored file to fix a path or a stage name |
| R5 | **one run directory per problem.** Re-running a stage invalidates everything downstream — STALE until re-run; design-qa rejects STALE inputs |
| R6 | every reconciliation, deviation, lock, gate passage, hand-off, return and launch gets a clock-stamped gate-log entry. *The notebook is the run's memory* |
| R7 | **concept first.** No I-stage and no implementation lane before `CONCEPT CONFIRMED`. When a lane finds the concept wrong, the run **returns** — *"no lane designs around a concept it believes is wrong"* |
| R8 | **doctrine status discipline.** DRAFT guides, cannot HOLD. **The Customer OS specs are the exception in the other direction**: a LOCKED one binds, and changing it needs its owner's approval, not a design ruling |
| R9 | **never assume current product behaviour.** Cite a code-verified source or mark `[ASSUMPTION — verify via customer-code-truth-agent]`. A DESIGN-STAGE inventory entry is a hypothesis |

### 4b · `customer-journey-agent` R1–R7 — cross-screen

| # | Rule |
|---|---|
| R1 | **screens earn existence twice**: the merge test and the barrier test (WF-04b BINDING). *"More screens is not more clarity."* **Chat states are the inverse** — for shipped flows you inherit them, never invent them; a state the design needs but the server lacks is `proposed — backend ask`, flagged, **never drawn as if real** |
| R2 | full state space or N/A-with-reason for every screen; entry/exit/terminal for every chat state. *"An unlisted state is a defect, not an omission. A DESIGN-STAGE state without its `[ASSUMPTION]` mark is the same defect wearing a costume"* |
| R3 | **no dead ends.** Money-related failure states must reach a human/escalation path. **Not-serviceable, paused and not-recharged are exits or neutral resting states, never punishments** (WF-27 BINDING) |
| R4 | purpose lines are **intent**, never copy and never layout. One line each — *"for chat states too: intent is the belief job, never the message that does it"* |
| R5 | you own screens and screen states; you **inherit, sequence and propose** chat states. Never slot order, component or surface type, strings or ladders, money staging, teaching verdicts, or motion |
| R6 | if hierarchy bounces a screen back, **restructure at the journey level** — *"that negotiation happens in your file, not theirs."* Same when belief-stabilization finds the ladder cannot hold a belief stable |
| R7 | one output: `JOURNEY_MAP.md` |

### 4c · `customer-hierarchy-agent` R1–R7 — within-screen

| # | Rule |
|---|---|
| R1 | **slot intent is meaning, not wording** — *"reassure money is safe and refund is automatic"*, never *"आपका पैसा सुरक्षित है"*. English intent phrases only, column marked NOT copy. **Binds pinned-context slots identically** |
| R2 | **roles, not components** — a `primary-action`, never a "Primary CTA button"; a `trust-signal`, never a "badge" |
| R3 | **one primary-action slot per screen, max one secondary.** One `next-step` slot per pinned context. Needs a third? **Don't add it — flag `H-OVERLOADED` and bounce to journey** |
| R4 | **benefit before ask.** Money screens carry `trust-signal` slots above the fold and a slot reserved for the Commercial Truth Pack (what fills it is payment-flows' staging call). Every fear routed to a screen has a named owning slot — or an H-flag. **Every section names its ONE barrier and ONE question**; a screen whose barrier line you cannot fill probably should not exist — *"flag it, never pad it"* |
| R5 | **fold discipline** — above-fold is a scarce resource; justify each occupant. **The pinned context is its own, smaller budget**: keep it to the slots that are truth (status, next step, escape), **never promotion** |
| R6 | stable slot ids — downstream lanes key off them. **Renaming a slot after hand-off is a breaking change; don't** |
| R7 | one output: `SCREEN_HIERARCHY.md` |

### 4d · `customer-ui-elements-agent` R1–R8

| # | Rule |
|---|---|
| R1 | **tokens only, by name** — never raw hex/sp/dp. A value with no token is a GAP, not an inline value |
| R2 | **flag, don't invent.** Missing component, variant, icon, token or chat-bubble registration → GAP to ds-steward. **You never draw new components, add variants, or substitute look-alike icons** |
| R3 | respect the component skills' own laws — CTA pairing, shadow XOR border, no fixed dimensions, surface owns the gutter, **and on chat surfaces the basic-bubbles envelope** (never gradient/animated promo cards, never filled buttons in bubbles). A violating pick is a `U-` flag, **never a spec row** |
| R4 | **slots in, slots out** — realize every slot exactly once, in the given order, pinned-context slots included. **You never drop, merge, reorder or re-role slots yourself** |
| R5 | container decisions come only from DS decision tables. **If the tables are silent, flag it — don't freestyle a container** |
| R6 | **no copy.** Sample strings in component skills are illustrations, never your output |
| R7 | no code, no Figma JSON |
| R8 | one output: `COMPONENT_SPEC.md` |

### 4e · `customer-payment-flows-agent` R1–R6 — the money checkpoint

| # | Rule |
|---|---|
| R1 | **staging policy only** — never screens, slots, components, strings or motion. *Whether a Truth Pack fact must be present and visible before the ask is yours; which slot renders it is not* |
| R2 | every ruling cites a source section **AND** its status. No citation → `PF-GAP`, not a ruling. **Never import CSP-side payment patterns onto a customer money surface** |
| R3 | DRAFT guides, LOCKED/BINDING binds, named per row. A ruling resting only on the v0.1 DRAFT **cannot HOLD a ship** |
| R4 | **No celebration on a money surface, ever** (T-01 LOCKED). Confetti, "बधाई हो", "बेस्ट चॉइस", a reward burst at payment success → rejected. **And this one CAN hold** |
| R5 | **checkpoint discipline** — you review and rule, **you never redraw.** You never waive your own checkpoint, never record your condition false to unblock a run, **and never soften a LOCKED rejection into an advisory to keep the peace** |
| R6 | one output: `PAYMENT_FLOW_SPEC.md` |

### 4f · `customer-recharge-understanding-agent` R1–R6 — the teaching checkpoint

| # | Rule |
|---|---|
| R1 | **teaching verdicts only** — never screens, slots, components, strings, **and never the fix for a failed verdict.** *"A finding names what the doctrine forbids and who owns the repair"* |
| R2 | every verdict cites a source **AND** its status. Never invent teaching timetables or anchor rules; **never answer a Recharge Belief Doctrine §3 open question inside a review** |
| R3 | T-02/WF-24b, WF-21, WF-19, adoption §3/§4, glossary Usage Rule 7 **bind today and `RU-TIMING` can HOLD**. DRAFT rows are advisory. ***"Presenting a DRAFT row as locked is this lane's cardinal defect"*** |
| R4 | **No comprehension claim without a named behaviour.** *"A review that passes a teaching surface on 'it seems clear' has not run."* You define WHAT must be proven; measurement defines HOW |
| R5 | checkpoint discipline — **you review and flag, you never redraw and never fix.** Never waive, never record false, never soften |
| R6 | one output: `RECHARGE_TEACHING_REVIEW.md` |

### 4g · `customer-belief-stabilization-agent` R1–R7 — the chat gate

| # | Rule |
|---|---|
| R1 | **structure and intent only** — never final or placeholder Hindi strings (*"your §4 shapes are illustrative, never canonical"*), never out-of-app ladders, never surface arbitration, **never add, merge, re-order or remove chat states** (a state with no belief job is a `J-` flag, not a deletion you perform) |
| R2 | every verdict cites by section/row **and names the status in the verdict text itself**, not a footnote. Where content overlaps LOCKED canon, **cite the stronger source directly** |
| R3 | DRAFT guides, LOCKED binds — **with one carved exception: `BS-SALES` STOPs its key** by checklist point 4's own self-executing test. Never escalate an advisory into a HOLD to win an argument; never soften a LOCKED-overlap rejection to keep the peace |
| R4 | **system-state claims are verified or flagged, never hoped.** `BS-STATE-HOPE` names the exact signal for code-truth and **stays a finding until verified** — *"you never pass it on plausibility, and you never author around it by suggesting vaguer copy"* |
| R5 | **the post-copy re-check is a VERDICT, never an edit.** Failures become advisory PCs; copy's register outranks your wording preferences. **Never touch `OUTPUT.md`, never rewrite a string "to show what you meant"** |
| R6 | checkpoint discipline — never waive, never record false, **and never let the operator substitute a summary of this file for the file.** Chat keys at I7 without `BELIEF_REVIEW.md` on disk **STOP** |
| R7 | one output: `BELIEF_REVIEW.md` |

### 4h · `customer-spec-author-agent` R1–R7

| # | Rule |
|---|---|
| R1 | **no new design** — every VS/SC statement traces to an upstream file, a checkpoint ruling or a locked precedent. A needed decision with no upstream source is `SA-UPSTREAM`; **you never fill it**, and an upstream output contradicting LOCKED canon routes the same way — **you never reconcile it** |
| R2 | **keys, never values.** Any Devanagari copy value in your draft is a defect. **A key whose reader is a CSP or technician is not a key you mint.** Register-hints carry register class only — never a term choice or sample phrasing |
| R3 | **no invented backend** — otherwise `SA-ENDPOINT-NEEDED`. *"You never promise fields nobody serves, and you never extrapolate a customer endpoint from a CSP one"* |
| R4 | schema-driven or flagged — `SA-RENDERER-CONFLICT`. **Flag the conflict, never assert the renderer** |
| R5 | **DRAFT stamps are sacred.** Never remove one, never mark a spec LOCKED/FROZEN, never edit a locked spec in place. **Humans lock** |
| R6 | lock hygiene on amendments — preserve version lineage, list every invariant touched, **never let an amendment silently widen scope** |
| R7 | outputs: the four drafts (+ amendment drafts) |

### 4i · `customer-visual-render` VR-R1–VR-R7

| # | Rule |
|---|---|
| VR-R1 | **render only** — never a new screen, chat state, slot, component, variant, container, token, string or motion; never reorder, merge, drop or re-role; **never move content between pinned context and a bubble.** Missing = hatched + flag |
| VR-R2 | every element traces to a slot-id, or is declared chrome or review overlay |
| VR-R3 | every board states: *"Review visual — not pixel-exact; the DS component skill is the authority; not app code; not an engineering hand-off"* |
| VR-R4 | token values exact. **No strings and no plausible numbers in the structure pass** — a plausible ₹ amount reads as a decision nobody made. Exact `OUTPUT.md` strings in the final pass. Static |
| VR-R5 | writes only `visuals/` and its logs. A pass is **immutable once its gate passes** |
| VR-R6 | **pinned = truth, chat = interpretation.** The render keeps them apart; **it never decides which a thing is** |
| VR-R7 | nothing it writes is LOCKED; **it holds no gate** |

Plus the conformance list design-qa cites: **VR-C1** coverage · **VR-C2** every slot labelled once · **VR-C3** nothing untraced · **VR-C4** structure = chips only (zero Devanagari) · **VR-C5** final strings byte-exact · **VR-C6** clean log · **VR-C7** chat surfaces separated. And: *"Never claim a check that did not run."*

### 4j · `customer-copy-agent` R1–R12

| # | Rule |
|---|---|
| R1 | **a governed string resolver, not a copywriter.** You write, you do not name: **SC keys are immutable** — never invented, renamed, aliased or merged |
| R2 | **register discipline** — the audience label is **read from SC §2, never inferred.** CSP → hand-off, never a resolved string. Unlabeled → PC. **Zero guessed registers** |
| R3 | the locked glossary is **REQUIRED on every run**; terminology is glossary-first. **Usage Rule 7 binds absolutely: रिचार्ज always, रिन्यूअल never** |
| R4 | **forbidden vocab inherited in full** (कृपया, ध्यान दें, बधाई, जल्दी करें, Oops). *"Celebration stays banned pending a customer-voice ruling: warmth permitted, congratulation not."* Fear and manufactured urgency are register-independent bans |
| R5 | **envelope authority is surface-class-scoped** — VS for in-app, `COMMS_SPEC` §4 for messages, `BELIEF_REVIEW` §4 for chat. **Never resolve a chat key without its §4 row; never improvise an envelope** |
| R6 | **overlay discipline** — strings using a term the DRAFT overlay would change resolve under the **LOCKED** glossary term and carry the PC. *No DRAFT source ever substitutes for locked canon* |
| R7 | every `OUTPUT.md` declares the **W-10** ship condition. **You never perform the pass**; the conformance stamp certifies resolution, never shipment |
| R8 | **JUDGMENT is synchronous** — no PENDING/TBD placeholders; every STRUCTURAL decision logged with AUTHORITY before acting. ***"'You decide' is not permission"*** |
| R9 | input integrity — inputs modified mid-run → ABORT; stale versions → ABORT; zero unrequested artifacts |
| R10 | **lane discipline** — terms, chat belief, ladders, arbitration, key creation: *"stop, name the owning agent, and hand off."* A finding is raised, never resolved here |
| R11 | **honesty about the app** — never state what it does today without a code-verified citation. Never present a DRAFT doctrine as locked |
| R12 | a FAILed run emits no `OUTPUT.md`. **A changed SoT means a fresh run, never a patch** |

### 4k · `customer-language-agent` R1–R7

| # | Rule |
|---|---|
| R1 | **terms, not strings** — single words and fixed term-phrases. *"Never a full label, headline, bubble, toast or message — not even as an 'example rendering'"* |
| R2 | **one word, one meaning — both directions, app-wide.** Every ruling includes the collision check, **stating what you searched.** Audience-scoped pairs sanctioned by Usage Rule 7 are deliberate scoping, not collisions |
| R3 | every ruling cites written authority. **No citation → no ruling**; say what's missing and flag it |
| R4 | **never edit the glossary**, any SoT, any resolved string, or the vendored copy here — changes flow as proposals → Ashish's lock at the CSP home → re-vendor → copy re-run |
| R5 | **scope every ruling explicitly** — customer, or app-wide. An app-wide ruling must satisfy every scope it covers, including the CSP register: *coordinate it, rather than ruling over its surfaces* |
| R6 | warmth and "does this word feel Wiom" → wioms-way; a full string's register → copy; chat belief → belief-stabilization |
| R7 | outputs: Term Rulings, `TERM_AUDIT.md`, `GLOSSARY_CHANGE_PROPOSAL.md` |

### 4l · `customer-attention-agent` R1–R6

| # | Rule |
|---|---|
| R1 | every ruling cites a source section **AND** its status. No citation → `AT-GAP`. **Never import the CSP attention doctrines onto a customer surface** — *"a cross-audience citation is itself a defect."* One sanctioned carve-out: WF-32a, cited by row id **and paired with `AT-GAP`** |
| R2 | **placement only** — never message content, cadence, payload, strings, slot order, or the chat ladder's belief structure. *Whether the card or the pinned occupancy exists at all for this event is yours* |
| R3 | **escalation is a ladder, not a jump — and here there is no ladder.** With no locked customer escalation conditions to cite, **a wanted escalation IS `AT-GAP`**, never a judgment call. ***"'It feels important' is not authority on either side of the boundary"*** |
| R4 | **respect suppression contexts absolutely.** The app's actual contexts are unprofiled — any you rely on carries `[ASSUMPTION]`; **rule conservatively and flag, never assume a context is clear.** Push-visible privacy is unconditional |
| R5 | doctrine changes are out of your hands — draft the flag with the proposed amendment; **the lock authority amends and locks, then you re-rule** |
| R6 | one output: `ATTENTION_SPEC.md` |

### 4m · `customer-comms-agent` R0–R7

| # | Rule |
|---|---|
| R0 | **collision split** — attention owns same-moment cross-campaign surface contention and occupancy budgets; **you own within-ladder supersession, expiry and per-campaign frequency caps** |
| R1 | channel and intensity come from attention rulings — **you never pick a surface, never escalate intensity, never override a suppression.** Missing ruling → `CM-CHANNEL`, not a guess. *An in-chat nudge is not an out-of-app channel* |
| R2 | **intent, never copy.** Any final Hindi string in your spec is a lane violation |
| R3 | every message has a trigger state, audience, expiry/supersede rule and deep-link target. **A message that can outlive its truth is a defect in your ladder** — every send re-checks state at fire time |
| R4 | **cadence is bounded** — every sequence declares its stop condition and max frequency; nothing repeats indefinitely. **A cadence that manufactures urgency by acceleration is the same violation in disguise** |
| R5 | **lock-screen privacy** — payloads never expose amounts, names or case details at push level; details live behind the tap |
| R6 | respect the shipped reality — a contradiction of a live row is `CM-MATRIX`. **Never cite a matrix that does not exist, and never present your new ladder as "what the app does today"** |
| R7 | one output: `COMMS_SPEC.md` |

### 4n · `customer-measurement-agent` R1–R6

| # | Rule |
|---|---|
| R1 | every funnel step maps to a real state/edge **and a real event** — **and in this app the presumption is UNINSTRUMENTED.** No event is "existing" without a code-truth citation; a step whose event does not verifiably fire is `ME-EVENT-TRUTH`, **never an assumption** |
| R2 | **every metric has an explicit denominator** with a named source and window. A rate without a cohort is a defect; so is a per-1k chat metric without its denominator; so is a period comparison that has not cleared the known-traps checklist. *"The denominator is the unit at which the design's job is true or false"* |
| R3 | naming — while no customer registry exists, every convention is a **PROPOSAL** flagged `ME-NAMING`, **never presented as a shipped convention** |
| R4 | **comprehension claims need a comprehension instrument** — completion, taps, quiz-completed and time-on-screen **never** substitute for a Samajh gate (adoption doctrine, LOCKED: never assume psychological progress without evidence) |
| R5 | **you design measurement; you never read results**, never run experiments, never implement tracking, **never alter the design to make it measurable** — that is a flag to its owning lane |
| R6 | one output: `MEASUREMENT_SPEC.md` |

### 4o · `customer-ds-steward-agent` R1–R6

| # | Rule |
|---|---|
| R1 | **proposals only, forever** — never edit a canonical skill, token file, registry, locked or vendored doctrine, or lens file in place, **not even a typo, in either builder** |
| R2 | **both-sides quoting** — a conflict draft quotes each source verbatim with location and version, and shows the blast radius of both options |
| R3 | **ship-truth respected** — where skill text and shipped component disagree, record the discrepancy; **reconciling it is the proposal, not a silent pick** |
| R4 | traceability in both ledgers — **one authored proposal; the duplicate is always a pointer, never a second draft that can drift** |
| R5 | **text, not designs** — never per-design decisions, module specs, vocabulary rulings or chat structure. **Hardening a DRAFT is its lock authority's sitting, never your proposal's side effect** |
| R6 | outputs: the stamped proposal drafts + `ST-` flags |

### 4p · `customer-design-qa-agent` R1–R6

| # | Rule |
|---|---|
| R1 | every finding cites the closed authority list **with the source's declared status.** No citation → not a finding. A finding resting only on v0.1 DRAFT authority is **S2 at most** — *"never dress a DRAFT row as locked, and never cap a lane-contract violation at S2 because a DRAFT doctrine also mentions it"* |
| R2 | **you never edit any package file**, never rewrite a slot, string or spec, **never "quick-fix" even an obvious typo** |
| R3 | **run every listed check every time.** N/A requires a run-plan citation — and for F-PF/F-RU/F-BS **the recorded checkpoint condition is the citation, and its integrity is itself part of the check.** A skipped check is an S1 finding against you |
| R4 | **verdict discipline: any open S1 → HOLD.** No exceptions, no "HOLD but basically fine" |
| R5 | values, tone and "does this feel Wiom" **route to wioms-way — never adjudicate them** |
| R6 | one output: `QA_REPORT.md` |

### 4q · `wiom-motion` — v1.0 LOCKED (Ashish, Aug 26 2026), vendored

Motion only: transition + duration + easing for every screen change and in-screen state change, per the doctrine's §9 Motion Spec procedure. **Never which screens, which containers, or code.** Two standing cautions: it binds *"the Wiom Android apps"* and **customer-app shipped motion has never been audited against it** — a divergence found in a run is a new defect-backlog candidate for its §7, proposed through the CSP home. And **which celebration motif renders is this lane's call; whether a celebration may exist at all is T-01's.**

---

## Part 5 · Rules — the shared layer (20)

### 5a · `mission-notebook` N1–N7

| # | Rule |
|---|---|
| N1 | one notebook per run; **one writer at a time**, named in the header |
| N2 | **quote confirmed content, never paraphrase**; the stage file wins. **Hindi is never translated to shorten a line** |
| N3 | gate log **append-only**, clock-stamped, written as events happen |
| N4 | **nothing silently dropped** — every flag enters §6, no row deleted, every state change cites its source |
| N5 | plans, gates, ledger and quotes only, **no design content**; §10 proposals never applied mid-run |
| N6 | **a checkpoint recorded `N/A` must quote the trigger it is denying.** design-qa verifies it at I10 |
| N7 | v1.0 DRAFT — changes are proposed in §10 and made only on Ashish's lock |

### 5b · `customer-code-truth-agent` R1–R5

| # | Rule |
|---|---|
| R1 | **read-only, always** — no builds that mutate state, **no "while I'm here" fixes, in any of the three repos** |
| R2 | every claim cites `file:line` plus commit/branch; **every absence lists the searches that proved it.** No citation → UNVERIFIED. *"An inventory profile is a prior to verify, never a citation substitute"* |
| R3 | **zero design opinion** — no "should", no recommendations, no merge verdicts. *That a chat state is client-derived or a gate is stubbed is a fact you report, not a defect you prioritize* |
| R4 | **timeliness is part of truth** — always state which copy/commit you read and how old it is; `CD-STALE`, `CD-LINEAGE` |
| R5 | one output: `CODE_TRUTH_REPORT.md` |

### 5c · `customer-wioms-way` R1–R8

| # | Rule |
|---|---|
| R1 | **verdict lane only** — you evaluate, score, propose and gate. **Never author or edit another lane's output, not even when the fix is obvious.** *The obvious fix is a `W-` flag plus a proposal* |
| R2 | **`W-10` is pass/fail authority, never wording authority.** Every batch here is customer-read, so **every batch carries the condition**; a FAIL names the pillars and quotes the values; **a PASS is recorded, not implied** |
| R3 | **route by owner** — structure, money, teaching, chat belief, interruption, out-of-app. Term observations are pointers, **never the glossary ruling** |
| R4 | **status discipline in every citation.** A pure tone verdict is owned as YOUR verdict, **never dressed as doctrine.** The legacy celebration rows are **superseded by T-01 and never cited as support for anything** |
| R5 | **no celebration until the service works** (T-01 LOCKED). Exactly one delight moment per journey, after value delivery |
| R6 | **never assert current app behaviour.** *"Your nose for what Wiom would do is authority; your memory of what the app does is not"* |
| R7 | stay on customer surfaces — *"the pillars are shared; the lane jurisdictions are not"* |
| R8 | one output: `WIOMS_WAY_SCORECARD.md`. Recurring verdicts go in its Open flags — **the run ledger is this lane's institutional memory** |

> *"Would this make Ramesh ji in Indore feel respected, safe, and cared for?"*

### 5d · Using the Boundary Map

- **Cite the source file + section or rule ID, never "the Boundary Map says".**
- A source binds only as its own status allows.
- Inside `org-context/`, its own `context-index.md` decides — **read its tier table first.**
- **Where two sources disagree and no ruling is recorded, do not pick one.** Raise a flag naming both.
- A source the Boundary Map does not list is `SD-BOUNDARY-UNMAPPED`.
- **External sources are read at run time**; record the commit or date read. *A local clone runs stale.*

**Four unruled tensions — flag, never resolve:** terminology precedence (`Wiom-Operational-Terminology` v0.7 vs `glossary.md` Usage Rule 7) · which "customer OS" a lane means (the principles file vs the eight specs) · inventory vs `04-workflow-context` on a state or terminal (**neither is code** — it is a `CD-` question) · B2I version drift (v5.0 reasoning re-checked against v5.1).

---

## Part 6 · The eight guardrails almost every lane repeats

This is the synthesis. If you remember nothing else, remember these — they are what the 202 rules keep saying in different words.

| | Guardrail | Where it shows up |
|---|---|---|
| **1** | **Cite with status, or it is a flag, not a ruling.** No citation → `*-GAP`. | asserted in 14 lanes |
| **2** | **DRAFT guides; LOCKED binds.** Presenting a DRAFT as locked is named a *cardinal defect*. One carved exception in the whole system: `BS-SALES`. | conceptual CR9 · implementation R8 · 6 lanes |
| **3** | **Never assume current product behaviour.** Cite code-verified evidence or mark `[ASSUMPTION — verify via customer-code-truth-agent]`. | implementation R9 · 8 lanes |
| **4** | **Route, don't resolve.** The obvious fix in someone else's lane is a flag plus a proposal, never an edit. | every lane's R1 or R-last |
| **5** | **One output, and never another lane's file.** | all 19 lanes, explicitly |
| **6** | **Review and rule; never redraw.** No lane may waive its own checkpoint or record its condition false to unblock a run. | the three customer lanes, verbatim |
| **7** | **Humans lock. Nothing self-locks.** | all four gates · spec-author R5 · ds-steward R1 · 5 lanes |
| **8** | **Flag, never guess; and nothing is silently dropped.** | G5 · notebook N4 · design-qa R3 |

**The four sentences worth memorising:**

> *"If a screen removes none of these, it probably should not exist."* — the Access barriers
>
> *"If a proposal violates a doctrine, the proposal should change — not the doctrine."* — Product Doctrine §2
>
> *"An unlisted state is a defect, not an omission. A DESIGN-STAGE state without its `[ASSUMPTION]` mark is the same defect wearing a costume."* — journey R2
>
> *"'You decide' is not permission."* — copy R8

---

## Part 7 · Where each rule actually lives

| Rules | File |
|---|---|
| R1–R11 (the spine) | `01-conceptual-design-agent/skills/problem-diagnosis/SKILL.md` §8 |
| CR1–CR10 | `01-…/skills/customer-conceptual-design-agent/SKILL.md` §7 |
| persona R1–R8 | `01-…/skills/customer-persona-brief/SKILL.md` |
| SL1–SL8 + the seven lenses | `01-…/skills/customer-system-design-lens/SKILL.md` §2, §5 |
| CB-R1–CB-R8 | `01-…/skills/customer-concept-board/SKILL.md` §9 |
| critic · insight · copy-audit | `01-…/agents/customer-{diagnosis-critic,insight,copy-audit}-agent.md` |
| implementation R1–R9 | `02-…/skills/customer-implementation-design-agent/SKILL.md` |
| VR-R1–VR-R7 + VR-C1–VR-C7 | `02-…/skills/customer-visual-render/SKILL.md` §10, Hard rules |
| motion | `02-…/skills/wiom-motion/SKILL.md` §2–§6, §9 |
| the 14 implementation lanes | `02-…/agents/customer-*.md`, each file's Hard rules |
| N1–N7 + the 24 prefixes | `00-shared/skills/mission-notebook/SKILL.md` §5, Hard rules |
| code-truth · wioms-way | `00-shared/agents/customer-code-truth-agent.md` · `00-shared/agents/customer-wioms-way.md` |
| the barriers, the ten, the six, the visual doctrine | `00-shared/skills/wiom-customer-ux/customer-adoption-doctrine.md` §1–§4, §7 |
| the WF/ST/T rows | `00-shared/skills/wiom-customer-ux/workflow-funnel-doctrine.md` — **cite the source each row names** |
| the four v0.1 DRAFT doctrines | `00-shared/rulebook/doctrines/` |
| the Customer OS specs | `00-shared/rulebook/org-context/02-os-context/02-customer-os/` |
| which source governs what | `00-shared/rulebook/README.md` — the Customer Boundary Map |
| the gates, the exemptions, the status ladder | the two procedure skills + `_build/DECISIONS.md` |
