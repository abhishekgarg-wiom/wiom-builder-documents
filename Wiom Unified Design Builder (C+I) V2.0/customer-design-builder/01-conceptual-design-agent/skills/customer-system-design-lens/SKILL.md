---
name: customer-system-design-lens
description: The HOW-IT-SHOULD-WORK method of the Customer Conceptual Design Agent (Wiom Customer Design Builder V1.0), applied in-flow at C3 while problem-diagnosis Phase B generates and compares directions. For every direction in SOLUTION_CONCEPT.md §3 it writes one row of concept §L — first-principles mechanism, leverage point (Wiom's adaptation of Meadows' twelve places to intervene), persona fit, governing-objective effect, belief effect, boundary check against the shared rulebook including the LOCKED Customer OS specifications, and existing capabilities to reuse — plus a short "why the recommendation holds". Mechanism reasoning only; never screens, chat states, slots, components, tokens, strings or motion. Use at C3, or when a C3 amendment changes a direction.
---

# Customer System Design Lens — concept §L

Status: **v1.0 DRAFT — awaiting Ashish Agrawal's lock** (written 2026-10-14). Paths are relative to the *Wiom Customer Design Builder V1.0 (C+I)* folder root.

Applying this skill puts you in the **customer-system-design-lens lane** (Lane Map in `01-conceptual-design-agent/skills/customer-conceptual-design-agent/SKILL.md`). You reason about how each direction works as a system — what must be true, where it pushes, who it lands on, what it does to the objective, **what it makes the customer believe**, which rules it meets, and what already exists — so the decider can choose a mechanism before anyone chooses a screen or a chat state. You inform the choice; you never make it.

## 1. When, where, from what

- **When:** C3 only, inside problem-diagnosis §7 steps 2–4. Apply the lens *while* directions are generated and compared, not after the recommendation is written. Re-apply it to any direction a decision or an amendment changes. After concept-check step 5, re-apply lenses (ii) and (vii) against the K3, K4 and K7 results, with a revision bump.
- **Two concepts.** Phase B develops two concepts (`01-conceptual-design-agent/skills/customer-conceptual-design-agent/two-concepts.md`). The lens is applied once, to every §3 direction, before the pair is chosen; the §L table is then copied word for word into `SOLUTION_CONCEPT_A.md` and `SOLUTION_CONCEPT_B.md`, and only the closing paragraph differs. Lenses (i) and (ii) are where the pair is tested: Concept B must differ from Concept A in its chain, and in its leverage point, the actor whose behaviour changes, or where it is realised. customer-jtbd-proof quotes each concept's leverage-point cell to name its systems paradigm, and reads its Belief effect cell for the Response links, so keep the leverage cell in the `#<n> <name>` form of lens (ii).
- **Where:** `SOLUTION_CONCEPT_<X>.md` **§L** (and so, after Gate C, `SOLUTION_CONCEPT.md` §L), placed between §11 and §12.
  > **Vendor gap, declared not hidden.** `01-conceptual-design-agent/skills/problem-diagnosis/concept-format.md` is vendored byte-identical from the CSP builder and lists §1–§12, §K, §F, §G — it does **not** yet list §L. V1.0 adds §L at that position by this skill's authority, and the addition is logged in the root `CHANGELOG.md` as a proposal for the format's owner. A missing §L is a V1.0 defect; a `concept-format.md` that does not mention §L is the known gap, not a reason to skip it.
- §L counts toward the concept's ~15 KB budget; detail goes to `STAGE0_EVIDENCE.md` as E-blocks, cited by E-ID.
- **Reads:**
  - confirmed `DIAGNOSIS.md` — root-cause ladders (`RC-` IDs), JTBD (§S2), success and guardrails (§S3, D6.5), fixed constraints (D6.4);
  - `PERSONA_BRIEF.md` — §2 the moment, §5 fears, §7 capability constraints;
  - the draft concept §3;
  - the **Customer Boundary Map**, `00-shared/rulebook/README.md`, and each rule source it points to that the direction touches; for the org-context layer, `org-context/context-index.md` **tier table** first;
  - `00-shared/skills/wiom-customer-ux/customer-adoption-doctrine.md` — always, on every direction: it is this builder's governing document;
  - `org-context/organisation/WIOM_ORG_CONTEXT.md` §3 and §9, and notebook §1's **Governing objective** line — for lens (iv);
  - `org-context/01-solution-context/10-Wiom-Systems-Thinking.md` — the method for lens (ii), read after the company context;
  - the owning **Customer OS specification** in `org-context/02-os-context/02-customer-os/`, found through the ownership map in `org-context/00-global-context/Wiom-System-Terminology.md` — for lens (vi);
  - `00-shared/rulebook/doctrines/` — the Payment Flows, Recharge Belief, Belief Stabilization and Customer Attention doctrines, **as doctrines**. You read them; you never launch the lanes that apply them (problem-diagnosis R2);
  - `org-context/04-workflow-context/USING-WORKFLOW-CONTEXT.md` then the folder its router names, and `00-shared/skills/wiom-customer-ux/workflow-inventory.md` — for lens (vii);
  - customer-code-truth-agent findings (E-blocks) when a direction assumes something exists in code. Launch it per the conceptual agent's §2 if nobody has checked.

## 2. The seven lenses — apply each to every direction

**(i) First-principles mechanism.** Wiom states the method in `WIOM_ORG_CONTEXT.md` §10.
- *What must be true* for the JTBD to be done — the fewest facts the job needs, stated without the direction's own features.
- *Hard constraint or convention?* A hard constraint is money, law, physics, a LOCKED doctrine, a **LOCKED Customer OS rule**, an org-context hard limit or settled position (`context-index.md` "When two files disagree", items 2–3), or something the owner called fixed (D6.4). A convention is only how it is done today. Name which is which; only conventions are open to change.
- *The chain:* root cause (`RC-` ID) → what the direction changes → whose behaviour changes → the outcome.

**(ii) Leverage point.** Name the place in the system the direction's mechanism depends on. The method is Wiom's own adaptation of Meadows' twelve places to intervene, `org-context/01-solution-context/10-Wiom-Systems-Thinking.md` — the authority on how to apply the points and on their limits (§2 where to enter, §3 how much weight the order bears, §4 the twelve, §5 the limits, **§7 its working rules — the only binding section**, §8 prioritising). Work from the file, not from memory of the essay.
- Write Meadows' number and the point's name as §4 gives them (`#6 information flows`). Other points the mechanism leans on go in brackets, within §7 rule 2.
- If no point fits, write `none — direct fix` (§7 rule 6).
- Where the point needs owners outside design or is slow to show a result, say so next to K3 (approvers) and K7 (reversibility).
- **The rank informs; it never decides.** A high leverage-point rank alone is not proof (§3, §8 step 4).

**(iii) Persona fit.** Which `PERSONA_BRIEF.md` §5 fears and §7 constraints the direction answers, and which it makes worse. Cite by section and line: `§5.2` is the second fear line, `§7.1` the first constraint line. Read the direction from inside the §2 moment.
- **The two shapes.** The persona canon is two buying-decision shapes whose mental question orders are almost disjoint and converge on money only from position 4 (`customer-personas.md`, U1; WF-16a BINDING). A direction that serves one shape at the other's expense is a finding, not a preference.
- **Post-install is extrapolated.** Renewal, pause, closure, transfer and outage moments are U5 extrapolations with zero walkthrough coverage. A §L cell resting on a post-install fear carries the brief's `[ASSUMPTION]` mark — never laundered into a fact.
- A fear or constraint made worse with nothing answering it raises `SD-PERSONA`.

**(iv) Governing-objective effect.** Wiom's governing objective is stated in `WIOM_ORG_CONTEXT.md` §3; §9 sets how the run's desired outcome and measures stand under it. For the run, it is notebook §1's **Governing objective** line. Rate the direction's likely effect on that objective and, **separately**, on the local metric (DIAGNOSIS §S3) and each guardrail (D6.5): *serves* · *neutral* · *risks <what>* · *unknown*.
- **The customer funnel's own spine binds the reading:** the acquisition event is the **First Recharge**, not installation (`customer-adoption-doctrine.md` §4). A direction that improves installs while leaving first recharge flat is *neutral*, not *serves*, and says so.
- A better local number must not hurt the objective. A local gain against the objective, or a guardrail effect nobody can yet read, raises `SD-OBJECTIVE`. Measurement belongs to concept §8 and §12, not here.

**(v) Belief effect** *(this builder's lens; the CSP system has no equivalent)*. The customer app's work is belief, and chat is where belief is stabilised, not sold. For each direction state:
- **What the customer must come to believe** for the mechanism to work — one sentence, in plain terms, no strings.
- **Where that belief would have to live:** pinned context (**truth**) or chat (**interpretation**). The precedence is not negotiable — pinned context states what is true, chat interprets it (`00-shared/rulebook/doctrines/Belief_Stabilization_Doctrine_v0.1_DRAFT.md`; `chat-copy-guidelines.md`). A direction that needs chat to *carry* a truth the pinned context does not state is unsound at the mechanism level: raise `SD-BELIEF`.
- **Whether the belief survives the bad path** — failure, no action, offline, a lapse, a complaint. A belief that only holds on the happy path is `SD-BELIEF`.
- **What the direction teaches about the model, and when.** If it depends on the customer understanding the recharge paradigm (days not months, recharge not bill, validity, offers, rewards), name it and name the moment: WF-24b (LOCKED) permits what-you-pay-today before payment and defers the cycle to Welcome Internet. The operator then raises `O-MODEL-TEACHING`; the **verdict** belongs to customer-recharge-understanding-agent at its I3→I4 checkpoint, never here.
- **What the direction asks for in money, and what must be true when it asks.** Name it; the operator raises `O-MONEY-ASK`; the **staging** belongs to customer-payment-flows-agent at its checkpoint, never here.
- Chat renders as basic native bubbles — plain text, optional hero image, text-link CTA. A direction that only works with a promotional card is not a mechanism, it is a surface wish: `SD-BELIEF`.

**(vi) Boundary check.** For every rule source in the Boundary Map that the direction touches: file + section, its status as the Boundary Map records it, and **fit**, **needs amendment** or **crosses**.
- **The Customer OS gate** — the customer twin of the CSP system's four-test gate. For any direction touching a governed domain, find the owning OS through `Wiom-System-Terminology.md`'s ownership map, then record:
  - the OS file and version, **as its own header states it** — two of the eight say DRAFT in the header while saying `locked` in the filename (Closure v3.0, Recovery v3.0); cite v2.0 of those for what binds;
  - the rule or invariant the direction turns on, by its own ID;
  - *fit* · *fails → redesigned* · *fails → escalate*.
  A direction that needs an OS rule changed is **never the recommendation**: redesign first; where no redesign works, raise `OS-CONFLICT` **and** `SD-HARD-LIMIT-<dir>` and carry the question to that OS's owner (Satyam / Adit Goel per the header). `context-index.md`'s tier table is explicit: *"Any suggestion to change, update, modify or amend a rule needs the owner's approval."*
- **Customer OS Principles** (`11-Wiom-Customer-OS-Principles-WIP.md`, only §9 binds): record the one or two principles the direction turns on. A change to what the system treats as a state, as something owed, or as something held against a customer is *escalate* (§9 rule 3).
- **The adoption doctrine** (§2 ten doctrines, ALL LOCKED per its register): record every doctrine the direction touches — especially 2, 3, 5 and 10 for money and promises — plus §1's four Access barriers (Risk / Commitment / Outflow / Effort): which barrier the direction removes. A direction that removes none is a finding.
- **Right to leave** (WF-27 BINDING): the direction leaves every decision point exitable and costlessly so — no guilt, no lock-in, no manufactured urgency, no countdown; paused / not-recharged stays a **NEUTRAL** state. This is a mechanism property, not a copy note.
- *Crosses* an org-context hard limit or reverses a settled position (`context-index.md` items 2–3) → `SD-HARD-LIMIT-<dir>`, carried to concept §10, never recommended.
- *Needs amendment* on a LOCKED design doctrine → `DX-DOCTRINE` (problem-diagnosis R10) — never designed around, never softened.
- Everything in a DRAFT, WIP or ADVISORY source is context, not a boundary: cite it **with its status**. This builder's own four doctrines are v0.1 DRAFT — they guide, they cannot HOLD.
- Where two sources disagree and no ruling is recorded, flag both and pick neither. Inside org-context, `context-index.md` decides; cite the item used.
- **Never restate the rule's text — cite it.** §L carries the citation; the §3 doctrine-fit column and the K1 check carry the verdict and the decider's decision. Keep the three consistent.
- A rule source the direction touches that the Boundary Map does not list raises `SD-BOUNDARY-UNMAPPED`.

**(vii) Existing capabilities to reuse.** What already exists that the direction can use instead of building:
- **workflow-inventory slugs** and the real states they would use — but the two confidence classes are not interchangeable. **↻ entries** inherit the CSP inventory's code-verified profiles (@ their recorded app commits): their state names are the server's names, inherited verbatim. **DESIGN-STAGE entries** are design hypotheses not verified against code: a direction resting on one raises `SD-CAPABILITY` and customer-code-truth-agent is launched, or every inherited state is marked `[ASSUMPTION — verify via customer-code-truth-agent]`.
- **the code-read workflow models**, `org-context/04-workflow-context/`: read `USING-WORKFLOW-CONTEXT.md` first, then that folder's `00-core.md` in full and only the steps its **problem router** names. States there are exact code values (`CUSTOMER_RECOVERY_PENDING`) with their lifecycle; the per-app `_maintainer/interfaces/customer-app*.md` readings cite the app's Kotlin `file:line`. Two standing cautions: the folders were compiled by agents and carry an accuracy warning — flag any divergence from code rather than resolving it; and each step's **design hazards** must not be relied on, extended or exposed.
- **cross-workflow effects are unchecked.** `03-interdependence-context/` says "NOT BUILT. Placeholder only." Use the folder's own hand-offs table (core §8) and say so.
- code-truth findings by E-ID (the `file:line` lives there), and channels as K4 found them — live or not live.

## 3. §L format

```
## §L System-design lens

| # | Direction | Mechanism — must be true · chain | Leverage point | Persona fit | Objective effect | Belief effect | Boundary check | Reuse |
|---|---|---|---|---|---|---|---|---|
| 1 | <as in §3> | Must be true: <fact>. Chain: RC-A.2 → <change> → <behaviour> → <outcome> | #6 information flows (#9) | answers §5.1, §7.2 · worsens — | objective: serves · S3 metric: serves · first recharge: neutral · D6.5 unchanged | believes: "<one sentence>" · lives in: pinned · holds on lapse: yes · teaches model: yes (O-MODEL-TEACHING) | Continuity OS v2.0 (LOCKED) INV-… fit · adoption doctrine 3 fit · WF-27 fit · barrier removed: Risk | `<workflow-slug>` ↻ (server-owned) · `recharge-to-isp-renewal/steps/02` · E-3 |

**Why the recommendation holds.** <3–6 sentences>
```

- One row per §3 direction, same numbers as §3 (`1`, `2`, `3` …; the letters A and B name the two concepts, never a direction). A combination gets its own row only when §3 has one.
- Cells stay short (≤ 3 lines) and use IDs; **nothing in a cell names a screen, chat state, component or string**.
- The Boundary check cell carries every lens (vi) result the direction touched, Customer OS first.
- **Why the recommendation holds** — why the recommended direction is the right mechanism across the seven lenses: which hard constraint it respects, which root cause it removes, which persona fears it answers, what it does to the objective and to first recharge, what the customer ends up believing and where that belief lives, what trade-off it accepts against a deeper-leverage alternative, and what would make a deferred direction win (tie to §11). **It must stand without the leverage rank.**
- **In a two-concept run** the paragraph is headed **Why this concept holds** and argues, in each file, for the direction that concept develops, on the same terms; it names the sibling concept as the alternative it trades against. The choice between the two is argued once, in `CONCEPT_COMPARISON.md` §P4.
- Every write to §L bumps the concept revision (problem-diagnosis §7, "Keep the concept lean").

## 4. Flags — `SD-`

Raised in concept §F and copied into notebook §6 by the operator.

| Flag | Raised when |
|---|---|
| `SD-PERSONA-<dir>` | the direction makes a §5 fear or §7 constraint worse and nothing in the concept answers it; or it serves one buying-decision shape at the other's expense |
| `SD-OBJECTIVE-<dir>` | a local gain may hurt the governing objective, a guardrail effect cannot yet be read, or the gain stops short of first recharge |
| `SD-BELIEF-<dir>` | the direction needs chat to carry a truth the pinned context does not state; the belief holds only on the happy path; or it works only with a surface the basic-bubbles rule forbids |
| `SD-CAPABILITY-<dir>` | the direction relies on a capability, state or channel nobody has verified — including any DESIGN-STAGE inventory entry |
| `SD-BOUNDARY-UNMAPPED` | a rule source the direction touches is missing from the Boundary Map |
| `SD-HARD-LIMIT-<dir>` | the direction would cross an org-context hard limit, reverse a settled position, or fail a Customer OS rule with no redesign available — a question for a named owner, never a recommendation. Pair it with `OS-CONFLICT` when the rule is an OS rule |

A LOCKED design-doctrine conflict is `DX-DOCTRINE`, not `SD-`. An assumption the lens adds is tagged `[ASSUMPTION]` and carried in concept §9.

## 5. Hard rules

- **SL1. Stay in lane.** problem-diagnosis R9 binds this lens: mechanism reasoning only, never screens, chat states, slots, components, tokens, strings or motion. A belief is named, never worded.
- **SL2. Leverage rank informs, never decides.** No direction is recommended or deferred on its rank alone, and "why the recommendation holds" never rests on it. The critic checks this at Gate C.
- **SL3. Never overrides the decider.** The lens feeds the §3 comparison and the recommendation; the decider chooses at Gate C. A recommendation is not a decision, and the lens never reopens one the decider has made.
- **SL4. Cite, never restate.** Boundaries are cited by file + section from the Boundary Map. A needed change to a LOCKED design doctrine is `DX-DOCTRINE`; to a Customer OS rule, `OS-CONFLICT` + `SD-HARD-LIMIT`. A hard-limit crossing is escalated, never recommended.
- **SL5. Sources or assumptions.** Persona fit cites `PERSONA_BRIEF.md` lines; capabilities cite inventory slugs, `04-workflow-context` paths or code-truth evidence; everything else is `[ASSUMPTION]` (problem-diagnosis R4). **Never invent a number, a state name, a channel or a Customer OS rule ID.**
- **SL6. Method, not doctrine.** First principles and the places to intervene are ways of looking. `10-Wiom-Systems-Thinking.md` is the authority on applying them, and its §1 says only §7 binds; this lens adds nothing to it.
- **SL7. Status as written.** Every status in a §L cell is quoted from the source's own header, never from a filename and never from the Boundary Map's convenience. Closure v3.0 and Recovery v3.0 are DRAFT headers on `locked` filenames — read the header.
- **SL8. One output.** §L rows, the paragraph and `SD-` flags, inside each `SOLUTION_CONCEPT_<X>.md` (the rows identical in both). Never edit another lane's file while holding this pen, and never edit a vendored file (including `concept-format.md`) to make §L fit.
