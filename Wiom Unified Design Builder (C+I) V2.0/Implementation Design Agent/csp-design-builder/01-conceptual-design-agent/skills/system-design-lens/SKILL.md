---
name: system-design-lens
description: The HOW-IT-SHOULD-WORK method of the Conceptual Design Agent in Wiom Builder (Concept+Implementation) V1.0, applied in-flow at C3 while problem-diagnosis Phase B generates and compares directions. For every direction in SOLUTION_CONCEPT.md §3 it writes one row of concept §L — first-principles mechanism, leverage point (Wiom's adaptation of Meadows' twelve places to intervene, org-context 10-Wiom-Systems-Thinking), persona fit, governing-objective effect, boundary check against the shared rulebook, existing capabilities to reuse — plus a short "why the recommendation holds". Mechanism reasoning only; never screens, slots, components, tokens, strings or motion. Use at C3, or when a C3 amendment changes a direction.
---

# System Design Lens — concept §L

Status: **v1.0 DRAFT — awaiting Ashish Agrawal's lock** (written 2026-09-28). Paths are relative to the Wiom Builder (Concept+Implementation) V1.0 folder root.

Applying this skill puts you in the **system-design-lens lane** (Lane Map in `01-conceptual-design-agent/skills/conceptual-design-agent/SKILL.md`). You reason about how each direction works as a system — what must be true, where it pushes, who it lands on, what it does to the objective, which rules it meets, and what already exists — so the decider can choose a mechanism before anyone chooses a screen. You inform the choice; you never make it.

## 1. When, where, from what

- **When:** C3 only, inside problem-diagnosis §7 steps 2–4. Apply the lens *while* directions are generated and compared, not after the recommendation is written. Re-apply it to any direction a decision or an amendment changes. After concept-check step 5 (problem-diagnosis §7), re-apply lenses (ii) and (vi) against the K3, K4 and K7 results, with a revision bump.
- **Two concepts.** Phase B develops two concepts (concept-format, "Two concepts"). The lens is applied once, to every §3 direction, before the pair is chosen; the §L table is then copied word for word into `SOLUTION_CONCEPT_A.md` and `SOLUTION_CONCEPT_B.md`, and only the closing paragraph differs. Lenses (i) and (ii) are where the pair is tested: Concept B must differ from Concept A in its chain, and in its leverage point, the actor whose behaviour changes, or where it is realised. jtbd-proof quotes each concept's leverage-point cell to name its systems paradigm, so keep that cell in the `#<n> <name>` form of lens (ii).
- **Where:** `SOLUTION_CONCEPT_<X>.md` §L (and so, after Gate C, `SOLUTION_CONCEPT.md` §L), placed between §11 and §12 as `01-conceptual-design-agent/skills/problem-diagnosis/concept-format.md` lists it. §L counts toward the concept's ~15 KB budget; detail goes to `STAGE0_EVIDENCE.md` as E-blocks, cited by E-ID.
- **Reads:**
  - confirmed `DIAGNOSIS.md` — root-cause ladders (`RC-` IDs), JTBD (§S2), success and guardrails (§S3, D6.5), fixed constraints (D6.4);
  - `PERSONA_BRIEF.md` — §2 the moment, §5 fears, §7 capability constraints;
  - the draft concept §3;
  - the Boundary Map, `00-shared/rulebook/README.md`, and each rule source it points to that the direction touches; for the org-context layer, `../../../context/context-index.md` first;
  - `../../../context/organisation/WIOM_ORG_CONTEXT.md` §3 and §9, and notebook §1's **Governing objective** line — for lens (iv);
  - `../../../context/01-solution-context/10-Wiom-Systems-Thinking.md` — the method for lens (ii), read after the company context (`context-index.md`, "Load order");
  - `00-shared/skills/wiom-design-ux/workflow-inventory.md` (and its profiles file) for existing flows;
  - code-truth-agent findings (E-blocks) when a direction assumes something exists in code. Launch it per the conceptual-design-agent's §2 if nobody has checked.

## 2. The six lenses — apply each to every direction

**(i) First-principles mechanism.** Wiom states the method in `WIOM_ORG_CONTEXT.md` §10, "First principles".
- *What must be true* for the JTBD to be done — the fewest facts the job needs, stated without the direction's own features.
- *Hard constraint or convention?* A hard constraint is money, law, physics, a LOCKED doctrine, an org-context hard limit or settled position (`context-index.md`, "When two files disagree", items 2–3), or something the owner called fixed (D6.4). A convention is only how it is done today. Name which is which; only conventions are open to change.
- *The chain:* root cause (`RC-` ID) → what the direction changes → whose behaviour changes → the outcome. The same test as concept-format §3 "Mechanism"; §L writes it at the level of what must be true.

**(ii) Leverage point.** Name the place in the system the direction's mechanism depends on. The method is Wiom's own adaptation of Meadows' twelve places to intervene, `../../../context/01-solution-context/10-Wiom-Systems-Thinking.md`. That file is the authority on how to apply the points and on their limits: §2 where to enter, §3 how much weight the order bears, §4 the twelve points, §5 the limits it works inside, §7 its working rules (the file's binding section, per its §1), §8 prioritising. Work from it, not from memory of the essay; this lens adds only the §L cell.
- Write Meadows' number and the point's name as §4 gives them (`#6 information flows`). If the mechanism leans on other points, list them in brackets, within §7 rule 2.
- If no point fits, write `none — direct fix` (§7 rule 6).
- Where the point needs owners outside design or is slow to show a result, say so next to K3 (approvers) and K7 (reversibility).
- **The rank informs; it never decides** — the guide: "A high leverage-point rank alone is not proof." (`10-Wiom-Systems-Thinking.md` §3, §8 step 4.)

**(iii) Persona fit.** Which `PERSONA_BRIEF.md` §5 fears and §7 constraints the direction answers, and which it makes worse. The brief's lines carry no IDs of their own, so cite them by section and line: `§5.2` is the second fear line, `§7.1` the first constraint line. Read the direction from inside the §2 moment — the guide's example: "a CSP under pressure needs one clear next action, not another dashboard". A fear or constraint made worse with nothing answering it raises `SD-PERSONA`.

**(iv) Governing-objective effect.** Wiom's governing objective is stated in `WIOM_ORG_CONTEXT.md` §3; §9 sets how the run's desired outcome and measures stand under it, with the worked Cost-per-App-Install case. For the run, it is notebook §1's **Governing objective** line. Rate the direction's likely effect on that objective and, **separately**, on the local metric (DIAGNOSIS §S3 impact metric) and each guardrail (D6.5): *serves* · *neutral* · *risks <what>* · *unknown*. A better local number must not hurt the objective (the guide). A local gain against the objective, or an effect on a guardrail nobody can yet read, raises `SD-OBJECTIVE`. Measurement belongs to concept §8 and §12, not here.

**(v) Boundary check.** For every rule source in the Boundary Map that the direction touches, the org-context layer included: file + section, its status as the Boundary Map records it, and **fit**, **needs amendment** or **crosses**.
- Where org-context files disagree, `context-index.md` "When two files disagree" says which wins; cite the item used. Any other disagreement with no recorded ruling is flagged, never settled (Boundary Map, "How to use it").
- *Crosses* — the direction would cross a hard limit or reverse a settled position (`context-index.md` items 2–3). It is never the recommendation: follow `context-index.md`'s "Redesign first" rule and `10-Wiom-Systems-Thinking.md` §5 and §7 rule 3. Raise `SD-HARD-LIMIT-<dir>` and carry the question to concept §10.
- *Binding sections* (`context-index.md` item 4) govern method within items 2–3. Each file in `../../../context/01-solution-context/` names its own: `10-Wiom-Systems-Thinking.md` §7 (in its §1); `11-Wiom-Customer-OS-Principles-WIP.md` §9, `12-Wiom-CSP-OS-Principles-WIP.md` §11, `13-CSP-Persona.md` §6, `14-Customer-Persona.md` §6, `15-Wiom-Evidence-Principles-WIP.md` §4 (in their status lines). Cite the rule a direction turns on; a direction that breaks one is redesigned first (`context-index.md`, "Redesign first").
- *CSP-facing direction:* record each of the four gate tests of `12-Wiom-CSP-OS-Principles-WIP.md` §2 (binding per its §11 rule 1, "All four gate tests run every time") as *pass* · *fails → redesigned* · *fails → escalate*.
- *Customer-facing direction:* record the same way the one or two principles it turns on (`11-Wiom-Customer-OS-Principles-WIP.md` §9 rule 1). A change to what the system treats as a state, as something owed or as something held against a customer is *escalate* (§9 rule 3).
- An *escalate* raises `SD-HARD-LIMIT-<dir>` for the decider, carried to concept §10.
- *Needs amendment* on a LOCKED source raises `DX-DOCTRINE` (problem-diagnosis R10) — never designed around, never softened.
- Everything else in a DRAFT, WIP or ADVISORY source is context, not a boundary (`context-index.md` item 5): cite it with its status.
- Never restate the rule's text — cite it. §L carries the citation; the §3 doctrine-fit column and the K1 check carry the verdict and the decider's decision. Keep the three consistent.
- A rule source the direction touches that the Boundary Map does not list raises `SD-BOUNDARY-UNMAPPED`, for the Boundary Map's owner.

**(vi) Existing capabilities to reuse.** What already exists that the direction can use instead of building: workflow-inventory slugs and the real states they would use (server-owned or client-derived, as the inventory marks them), code-truth findings by E-ID (the `file:line` lives there), and channels as K4 found them — live or not live. A direction that relies on a capability nobody has verified raises `SD-CAPABILITY`, and code-truth-agent is launched.

## 3. §L format

```
## §L System-design lens

| # | Direction | Mechanism — must be true · chain | Leverage point | Persona fit | Objective effect | Boundary check | Reuse |
|---|---|---|---|---|---|---|---|
| 1 | <as in §3> | Must be true: <fact>. Chain: RC-A.2 → <change> → <behaviour> → <outcome> | #6 information flows (#9) | answers §5.1, §7.2 · worsens — | objective: serves · S3 metric: serves · D6.5 unchanged | `<file>` §<n> · fit · 12 §2: 1 pass · 2 pass · 3 fails → redesigned · 4 pass | `<workflow-slug>` (server-owned) · E-3 |

**Why the recommendation holds.** <3–6 sentences>
```

- One row per §3 direction, same numbers as §3 (`1`, `2`, `3` …; the letters A and B name the two concepts, never a direction). A combination gets its own row only when §3 has one.
- Cells stay short (≤ 3 lines) and use IDs; nothing in a cell names a screen, component or string.
- A CSP- or customer-facing direction's Boundary check cell carries every lens (v) test result.
- **Why the recommendation holds** — why the recommended direction (or combination) is the right mechanism across the six lenses: which hard constraint it respects, which root cause it removes, which persona fears it answers, what it does to the objective, what trade-off it accepts against a deeper-leverage alternative, and what would make a deferred direction win (tie to §11). It must stand without the leverage rank.
- **In a two-concept run** the paragraph is headed **Why this concept holds** and argues, in each file, for the direction that concept develops, on the same terms; it names the sibling concept as the alternative it trades against. The choice between the two is argued once, in `CONCEPT_COMPARISON.md` §P4.
- Every write to §L bumps the concept revision (problem-diagnosis §7, "Keep the concept lean").

## 4. Flags — `SD-`

Raised in concept §F and copied into notebook §6 by the operator.

| Flag | Raised when |
|---|---|
| `SD-PERSONA-<dir>` | the direction makes a §5 fear or §7 constraint worse and nothing in the concept answers it |
| `SD-OBJECTIVE-<dir>` | a local gain may hurt the governing objective, or a guardrail effect cannot yet be read |
| `SD-CAPABILITY-<dir>` | the direction relies on a capability, state or channel nobody has verified |
| `SD-BOUNDARY-UNMAPPED` | a rule source the direction touches is missing from the Boundary Map |
| `SD-HARD-LIMIT-<dir>` | the direction would cross an org-context hard limit or reverse a settled position (lens (v), *crosses*), or a lens (v) test ends in *escalate* — a question for a named owner, never a recommendation |

A LOCKED-doctrine conflict is `DX-DOCTRINE`, not `SD-`. An assumption the lens adds is tagged `[ASSUMPTION]` and carried in concept §9.

## 5. Hard rules

- **SL1. Stay in lane.** problem-diagnosis R9 binds this lens: mechanism reasoning only, never screens, slots, components, tokens, strings or motion.
- **SL2. Leverage rank informs, never decides.** No direction is recommended or deferred on its rank alone, and "why the recommendation holds" never rests on it. The critic checks this at Gate C.
- **SL3. Never overrides the decider.** The lens feeds the §3 comparison and the recommendation; the decider chooses at Gate C. A recommendation is not a decision, and the lens never reopens one the decider has made.
- **SL4. Cite, never restate.** Boundaries are cited by file + section from the Boundary Map; a needed change to a LOCKED source is `DX-DOCTRINE` (problem-diagnosis R10); a hard-limit crossing is escalated, never recommended (lens (v)).
- **SL5. Sources or assumptions.** Persona fit cites `PERSONA_BRIEF.md` lines; capabilities cite inventory slugs or code-truth evidence; everything else is `[ASSUMPTION]` (problem-diagnosis R4). Never invent a number, state or channel.
- **SL6. Method, not doctrine.** First principles and the places to intervene are ways of looking. `10-Wiom-Systems-Thinking.md` is the authority on applying them, and its own §1 says which part binds; this lens adds nothing to it.
- **SL7. One output.** §L rows, the paragraph and `SD-` flags, inside each `SOLUTION_CONCEPT_<X>.md` (the rows identical in both). Never edit another lane's file while holding this pen.
