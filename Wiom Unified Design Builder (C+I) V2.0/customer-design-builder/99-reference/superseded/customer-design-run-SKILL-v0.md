> **SUPERSEDED — kept for reference only.** This is V.0's single-pipeline procedure
> (`customer-design-run`, stage 0 + 9 stages). V1.0 split it in two:
> `01-conceptual-design-agent/skills/customer-conceptual-design-agent/SKILL.md` (C0–C5) and
> `02-implementation-design-agent/skills/customer-implementation-design-agent/SKILL.md` (I0–I10).
> It is **not loadable procedure** — it is the text every "V.0 wording" row of the root
> `README.md` alias table refers to. Its R1–R8 became conceptual CR1–CR10 and implementation
> R1–R9. Do not run it; read it to resolve an old stage number or rule ID.

---

---
name: customer-design-run
description: >-
  The Wiom CUSTOMER design pipeline procedure — load this to orchestrate a design run for a customer-app problem statement. The session that loads it IS the orchestrator-operator — it runs stage 0 first (diagnose-first; the problem-diagnosis skill's interview and two human confirmation gates — nothing is designed before the solution concept is confirmed), then sequences the nine stages (persona → journey → hierarchy → ui-elements → motion → spec drafts → copy → values → QA) with the customer checkpoint lanes (payment-flows, recharge-understanding between 4→5; belief-stabilization at 7), launches the agent lanes, applies the skill lanes in-flow, keeps the run plan and flag ledger, gates hand-offs, and assembles the Design Package. Mirrors the CSP builder's customer-design-run (wiom-builder-documents @ bbca195) stage-for-stage — stage numbers mean the same thing in both systems. Use when a customer-app design problem needs the full treatment.
---

# Design Run — the customer pipeline procedure

You (the session loading this) are the **orchestrator-operator**: you sequence, launch, gate, keep the ledger, and assemble. Loading this skill grants you NO design authority — every design decision belongs to its lane. If you catch yourself writing a screen list, a chat-state ladder, a slot order, a component name, a Hindi string, a price-staging call, a tone verdict, or a QA finding outside a lane's contract, stop: that content belongs to the lane, and skill lanes have contracts exactly as binding as agent lanes.

This is the **customer-side twin** of the CSP builder's customer-design-run (`wiom-tech/wiom-builder-documents` → `Wiom Design Builder V.0/skills/design-run/SKILL.md`). The stage spine is identical on purpose: "stage 6 SoT lock" means the same thing in both systems. What differs: the three customer checkpoint lanes, the CUSTOMER copy register, and the doctrine set.

## Lane Map — who owns what (do not cross)

| Lane | Exclusive area |
|---|---|
| customer-design-run (skill — the operator is the orchestrator) | Sequencing, stage contracts, hand-offs, ledger, assembly. No design decisions. |
| problem-diagnosis (skill, operator-applied) | STAGE 0 — WHY before WHAT: interviews the problem-owner from the question bank, writes DIAGNOSIS.md, then SOLUTION_CONCEPT.md (the solution in words + concept flowcharts), each confirmed by the human before anything downstream starts. Problem facts and solution direction only — never screens, chat states, components, copy, or motion. |
| customer-diagnosis-critic-agent | Independent cold read of DIAGNOSIS.md and SOLUTION_CONCEPT.md before each stage-0 confirmation: answer quality against the bank's own criteria, root-cause rigor, JTBD free of solutions, concept traceable to root causes. Returns follow-up questions for the owner — never answers, never solutions. |
| customer-persona-brief (skill, operator-applied) | WHO: the customer, their moment, context, device, literacy, fears, motivations — every claim sourced or marked assumption. The canon is the two buying-decision shapes (Ramesh/Sunil); post-install moments are extrapolations marked [ASSUMPTION] per usage rule U5. |
| customer-journey-agent | CROSS-SCREEN: which screens, chat-thread lifecycle states and app states exist, and how they connect. In a chat-first app, the chat thread's state ladder is journey structure, not copy. |
| customer-hierarchy-agent | WITHIN-SCREEN: which content slots exist on each screen (and inside each chat-state's pinned context), and in what order. |
| customer-ui-elements-agent | Which design-system component / variant / token realizes each slot — from the shared Wiom Design System (Abhishek Garg's repo), chat bubbles included: chat renders as basic native bubbles (plain text + optional hero image + text-link CTA), never gradient/animated promo cards. |
| wiom-motion (skill, operator-applied) | HOW IT MOVES: transition + duration + easing for every screen change and in-screen state change, per the locked doctrine's §9 Motion Spec procedure. Motion only — never which screens (journey), which containers (ui-elements), or code (build side). |
| customer-payment-flows-agent | HOW MONEY ASKS ARE STAGED: price-reveal timing, total-for-duration framing, Commercial Truth Pack composition, refund visibility, payment-state honesty, confirmation gates — per the Payment Flows doctrine and the locked adoption doctrines. Staging policy only — never which screens (journey), never components (ui-elements), never strings (copy pipeline). |
| customer-recharge-understanding-agent | WHAT THE FLOW TEACHES ABOUT THE MODEL: whether the recharge paradigm (days, not months; recharge, not bill) is taught at the moment the doctrine permits (WF-24b: defer the cycle to Welcome Internet), without price anchors, with comprehension verified behaviourally. Teaching verdicts only — never screens, slots, components or strings. |
| customer-belief-stabilization-agent | CHAT BELIEF: in-app chat-thread conversation design — belief stabilization not sales, pinned-context-vs-chat precedence (pinned = truth, chat = interpretation), chat-state message ladders, complaint-transfer belief, the 5-point message checklist. Structure and intent verdicts on chat surfaces — never final Hindi strings (customer-copy-agent), never out-of-app channels (customer-comms-agent), never surface arbitration (customer-attention-agent). |
| customer-spec-author-agent | SoT DRAFTS: turns pipeline outputs into Visual Spec + Surface Contract (§1–§4) + Module Template + slot→key map drafts for HUMAN lock. Drafts and amendments only — never locks, never copy values. |
| customer-copy-agent | The exact Hindi string for each label key — customer-app surfaces (screens, chat bubbles, pinned context, documents, customer-read artifacts), resolved under the CUSTOMER register per the key's declared audience label; governed by locked SC + VS/COMMS §4 envelopes + Module Template, and by BELIEF_REVIEW §4 envelopes for chat-surface keys. CSP and technician surfaces stay out of scope — they belong to the CSP builder's copy lane. |
| customer-language-agent | WHICH TERM: cross-module vocabulary — Hindi/English term choice, one-word-one-meaning app-wide, glossary change proposals. The glossary is shared canon (owner: Ashish); customer-register overlay proposals route through this lane. Terms, never full strings. |
| customer-attention-agent | WHICH SURFACE INTERRUPTS: customer-surface attention arbitration (chat pinned context / push notification / WhatsApp / home card / in-chat nudge) — intensity, precedence, dismissal, suppression. The locked admission constraints are the Customer Adoption Doctrine's no-pressure list and Operational Honesty; everything no doctrine covers is AT-GAP, never a ruling. Placement policy, never message content. |
| customer-comms-agent | OUT-OF-APP MESSAGES: state→message ladders, campaign structure, cadence, payload/deep-link contracts (push / SMS / WhatsApp) to customers. Structure and intent — never final Hindi strings, never channel arbitration, bound by adoption doctrines 2/3/5 (no discounts, benefit-requires-recharge, no manufactured urgency). |
| customer-measurement-agent | WHAT PROVES IT: event names + property contracts, funnel definitions, comprehension gates, instrument-before-ship checklists. The customer milestone spine IS the funnel — First Recharge is the acquisition event, not installation. Designs measurement, never analyzes results. |
| customer-code-truth-agent | WHAT THE CODE DOES: read-only feasibility forensics on `wiom-tech/customer-app-kotlin` (and its backend) — dormant code, dead deep links, chat-state truth, event truth. Evidence with file:line citations — never designs, never fixes. |
| customer-insight-agent | WHAT HAPPENED: mines VoC/tickets/chat reports/funnel exports/post-launch data into design-actionable findings. Backward-looking evidence — never forward specs. |
| customer-ds-steward-agent | DS UPKEEP: drafts design-system skill amendments from implementation clarifications, token-conflict rulings, registry updates — proposals for the DS owner (Abhishek Garg) to lock, never unilateral changes. The DS is shared with the CSP builder; proposals are visible to both. |
| customer-wioms-way | Tone, tonality, and values VERDICT on anything. Rewrite proposals are routed to the owning lane — never final strings for governed surfaces. Its pass GATES ship of customer-read values (W-10). |
| customer-design-qa-agent | Mechanical conformance check of the finished package. Reports, never fixes. |
| customer-copy-audit-agent | WHAT THE SHIPPED APP SAYS: read-only audit of the LIVE customer-app copy corpus — Hindi AND English — against locked canon and the app repo's own binding copy contract, per string, cited key + file:line @ commit. Reports defects with owning lanes and advisory rewrite sketches; never edits a string or the app repo, never rules on terms (customer-language-agent), never claims what the code does (customer-code-truth-agent), never audits a design package (customer-design-qa-agent). |
| figma-analyst / ui-builder / wiom-figma | Build side, downstream of design: Figma generation is operator-run via the wiom-figma skill consuming COMPONENT_SPEC.md (+ OUTPUT.md strings); ui-builder consumes the same spec for code; figma-analyst runs only once a Figma file exists. |
| **CSP-side / technician work** | Hands off to the **Wiom Design Builder V.0** (the CSP system, `wiom-tech/wiom-builder-documents`; post-merge sibling path: `../Wiom Design Builder V.0/`) — its lanes, its doctrines, its lock authority. A customer run never writes CSP or technician surfaces; a CSP run never writes customer surfaces (its copy lane's comms-copy class is the one sanctioned bridge). |

Work belonging to another lane: launch that lane's agent, or apply that lane's skill under its own contract — never fill a lane's output "just to be helpful."

## The pipeline

Full run, in order. **Agent lanes** you launch via the Agent tool (one per stage, with the run directory path and exact input files in the prompt). **Skill lanes** (stages 0, 1 and 5) you apply in-flow: load the skill, produce the lane's contracted file per its own format and hard rules, then move on — the file, not the actor, is what downstream stages and QA consume.

**Diagnose first.** Every run starts at stage 0, which covers both phases: 0 (diagnosis) and 0.5 (concept), each ending in its human gate. No stage ≥1 runs until the gate log reads `CONCEPT CONFIRMED` (R7): no design lane launched, and no screen, chat state, slot, component or string drafted. Evidence lanes (customer-code-truth-agent, customer-insight-agent) and customer-diagnosis-critic-agent run inside stage 0. Stage 0 is interactive: the operator interviews the problem-owner from the problem-diagnosis skill's question bank, pushes for answers, and stops with `DIAGNOSIS INCOMPLETE` rather than proceed on a diagnosis the owner will not complete.

| # | Stage | Lane | Consumes | Produces |
|---|---|---|---|---|
| 0 | Diagnose | problem-diagnosis skill (in-flow, interactive) — checked by customer-diagnosis-critic-agent | The owner's request + the owner, live | `DIAGNOSIS.md` + `STAGE0_CRITIQUE.md` |
| ⏸ | HUMAN CONFIRM — diagnosis | — | `DIAGNOSIS.md` summary blocks + critique | `DIAGNOSIS CONFIRMED` in the gate log |
| 0.5 | Solution concept | problem-diagnosis skill (in-flow) — checked by customer-diagnosis-critic-agent | Confirmed `DIAGNOSIS.md` | `SOLUTION_CONCEPT.md` (words + flowcharts) |
| ⏸ | HUMAN CONFIRM — concept | — | `SOLUTION_CONCEPT.md` + critique | `CONCEPT CONFIRMED` in the gate log |
| 1 | Persona | customer-persona-brief skill (in-flow) | Confirmed `DIAGNOSIS.md` + `SOLUTION_CONCEPT.md` | `PERSONA_BRIEF.md` |
| 2 | Journey | customer-journey-agent | Confirmed `SOLUTION_CONCEPT.md` + `DIAGNOSIS.md` + Persona Brief | `JOURNEY_MAP.md` |
| 3 | Hierarchy | customer-hierarchy-agent | Journey Map + Persona Brief | `SCREEN_HIERARCHY.md` |
| 4 | UI elements | customer-ui-elements-agent | Screen Hierarchy + Journey Map (§2/§4) | `COMPONENT_SPEC.md` |
| ✓ | CHECKPOINT — money † | customer-payment-flows-agent (conditional, 4→5) | Journey Map + Hierarchy + Component Spec + PERSONA_BRIEF | `PAYMENT_FLOW_SPEC.md` |
| ✓ | CHECKPOINT — model teaching † | customer-recharge-understanding-agent (conditional, 4→5) | Journey Map + Hierarchy + Component Spec | `RECHARGE_TEACHING_REVIEW.md` |
| 5 | Motion | wiom-motion skill §9 (in-flow) | Journey Map (§3/§4) + Screen Hierarchy + Component Spec | `MOTION_SPEC.md` |
| 6 | Spec drafts | customer-spec-author-agent | Stage 2–5 outputs + checkpoint outputs (+ Attention/Comms specs if present) | `VS_DRAFT.md` + `SC_DRAFT.md` + `MODULE_TEMPLATE_DRAFT.md` + `SLOT_KEY_MAP.md` |
| ⏸ | HUMAN LOCK | — | Stage-6 drafts | People lock the SoTs; run plan reads `PAUSED AT STAGE 7` until then |
| 7 | Copy ‡ | customer-copy-agent (operator-run) — chat keys checked by customer-belief-stabilization-agent | HUMAN-LOCKED SC + VS + Module Template (+ `BELIEF_REVIEW.md` for chat keys) | `OUTPUT.md` + `LOG.md` (+ `BELIEF_REVIEW.md`) |
| 8 | Values | customer-wioms-way (operator-run) | `DESIGN_PACKAGE.draft.md` | `WIOMS_WAY_SCORECARD.md` |
| 9 | QA | customer-design-qa-agent | Draft package + all stage files + scorecard + run plan | `QA_REPORT.md` |

**† The 4→5 checkpoints.** Conditional, with recorded conditions — never silently skipped:
- **customer-payment-flows-agent is REQUIRED** when any screen or chat state in the run asks for, shows, or promises money (a price, a deposit, a refund, a reward with monetary framing). It reviews the staged money ask against the Payment Flows doctrine and the locked adoption doctrines, and produces `PAYMENT_FLOW_SPEC.md`. A `PF-` flag that rejects a staging decision routes to the owning upstream lane (journey or hierarchy) — the checkpoint never redraws screens itself.
- **customer-recharge-understanding-agent is REQUIRED** when the flow teaches or depends on the recharge model (plan selection, pricing education, offers, rewards, validity). It produces `RECHARGE_TEACHING_REVIEW.md`. Its teaching-boundary verdicts cite WF-24b (LOCKED): what-you-pay-today before payment; the recharge cycle deferred to Welcome Internet.
- A run with neither money nor model-teaching records both conditions false in the plan (`CHECKPOINTS: N/A — <reason>`), and design-qa treats them as N/A by that line.

**‡ Copy-stage gate.** Copy-agent is governed and human-interactive; never fire-and-forget:
- The three SoTs are drafted in-pipeline (stage 6) and **locked by humans**; the lock is incomplete without `SLOT_KEY_MAP.md`. Unlocked → record `COPY: PENDING SoT LOCK`; label slots stay as intent; no lane writes final Hindi strings as a substitute, not even placeholders.
- When locked, mark `PAUSED AT STAGE 7 — operator runs customer-copy-agent`: launch customer-copy-agent with the SoT paths, pre-answering its protocol (inputs, glossary yes/no — the glossary is REQUIRED, every key here is customer-read; run-time instructions; output format); JUDGMENT items require synchronous human answers.
- **Chat-surface keys**: when the run's key set contains chat-surface keys (bubbles, pinned context, chat CTAs), customer-belief-stabilization-agent runs FIRST on the locked SC's chat-key intents, producing `BELIEF_REVIEW.md` — its §4 table (per-key belief intent + 5-point-checklist constraints + envelope) is customer-copy-agent's context authority for those keys, exactly as COMMS_SPEC §4 is for message keys. Missing while chat keys present → those keys STOP (`BS-REVIEW-MISSING`). After copy resolves, belief-stabilization re-checks the resolved chat strings against the checklist (a verdict, logged in `BELIEF_REVIEW.md` — advisory PCs to a copy re-run, never edits).
- A FAILed copy run emits no OUTPUT.md — LOG.md records the FAIL; that's a recorded outcome, not a missing file.

**Stage-8 contract (customer-wioms-way).** Launch it on the draft package; record its verdict verbatim as `WIOMS_WAY_SCORECARD.md` (7-pillar table, overall verdict, `W-` flag per ❌/⚠️ naming the owning lane). Fences: customer-wioms-way findings on slot order, fold, containers, components, tokens, or motion route as `W-` flags to their owning lanes — never applied by customer-wioms-way; its rewrites of governed strings are advisory PCs to a copy re-run — customer-copy-agent's register outranks; for customer-read values its verdict GATES ship (W-10 pass condition — pass/fail authority, never wording authority). Every value resolved in this system is customer-read, so **every copy batch here carries the W-10 condition**. A copy-PENDING package is scored on intent and structure only.

**On-demand lanes** — attach when the problem calls for them; outputs land in the run directory, flags in the ledger:
- **customer-attention-agent** (`ATTENTION_SPEC.md`) — required for any interrupting surface; before comms and before hierarchy places attention slots. Expect `AT-GAP` often: the customer attention doctrine is v0.1 DRAFT and most event classes are unruled — a gap is a finding for the lock authority, never a license to freestyle.
- **customer-comms-agent** (`COMMS_SPEC.md`) — required when the journey sends out-of-app messages; consumes attention rulings.
- **customer-belief-stabilization-agent** (`BELIEF_REVIEW.md`) — beyond its stage-7 checkpoint, may run after stage 2 on chat-heavy journeys to check the chat-state ladder's belief structure early.
- **customer-language-agent** (`TERM_RULING.md` etc.) — any term question; glossary proposals must be human-locked before stage 7. The नेट/नेट-सेटअप/लगाना customer-overlay proposal (see `wiom-customer-ux/glossary-customer-overlay-PROPOSAL.md`) is standing DRAFT — strings whose term it would change carry its PC until Ashish rules.
- **customer-measurement-agent** (`MEASUREMENT_SPEC.md`) — required before stage 9 on any run that changes a funnel or claims a metric.
- **customer-code-truth-agent / customer-insight-agent** (`CODE_TRUTH_REPORT.md` / `INSIGHT_REPORT.md`) — evidence lanes, typically stage 0.
- **customer-ds-steward-agent** — typically out-of-run; any `ST-` flag or proposal landing in a run directory enters the ledger.
- **customer-copy-audit-agent** (`LIVE_COPY_AUDIT.md`) — audits copy ALREADY SHIPPED in the app (both locales) against canon. It is **not a pipeline stage and needs no stage-0 gate**: it decides nothing and writes no string. Attach it when a run touches a module whose live copy is in scope (its findings are stage-0 evidence, like insight's), and run it standalone for a copy sweep. Its `LC-` findings leave as one of three things — a pure-copy run (stages 7–9) for strings, a `GLOSSARY_CHANGE_PROPOSAL` via customer-language-agent for terms, or an engineering bug — never as an edit it makes itself.

**Scope.** Customer-app-scoped end to end: the customer Android app (`wiom-tech/customer-app-kotlin`), its chat thread, its documents and customer-read artifacts, and out-of-app messages to customers. A run that touches a CSP or technician surface records `O-CSP-SURFACE` and hands that surface to the CSP builder (the Lane Map's last row) — the two systems meet only at the inventory's cross-app boundaries. Customer-read surfaces rendered inside the partner app belong to the CSP builder's copy lane (its comms-copy class, Aug 31 2026 amendment) — coordinate, don't duplicate.

**Skip rules.** Pure copy change on a locked module → stages 7, 8, 9 (plus the belief-stabilization check when chat keys are in scope). *Pure copy* means the same label keys and the same slot intents on locked, unchanged specs. A change that needs any stage-6 amendment (a new key, a new or changed intent, a new promise) is not pure copy, and stage 0 applies. New screen in an existing journey → stages 0–0.5 (both human gates), 3–6, (7), 8, 9; stages 3–6 consume the existing journey doc in place of `JOURNEY_MAP.md` — record its path in the plan as the stage-2 output. "Is this Wiom?" → customer-wioms-way alone. A chat-message-ladder-only change still passes stage 0 and runs 2 (chat states are journey structure), then belief-stabilization, 6, 7, 8, 9. When in doubt, full run. Record skipped stages explicitly — design-qa treats plan-recorded skips as N/A.

**Stage 0 (0 and 0.5, both gates) is not skippable** on any run, whatever the urgency, the seniority, or an approval claimed in the conversation or in a document. Its only exemptions:
- **(a)** the pure-copy and "Is this Wiom?" paths above;
- **(b) reuse, which needs all three:**
  - an earlier run directory for **the same problem** holds `DIAGNOSIS.md`, `SOLUTION_CONCEPT.md` and `STAGE0_CRITIQUE.md`, with confirmation lines that quote the decider's words;
  - the new request touches none of that concept's §7 non-goals, and is covered by its §12 hand-off;
  - the decider named in its D0.2 answers yes, in this conversation, to "Design from the concept you confirmed on <date>?".

  Record the paths, the confirmation lines and that yes in the plan as the stage-0 output.

## Procedure

1. **Intake.** Record the absolute working-repo path. Create `design-runs/<problem-slug>/`, named for the problem and never for the fix, or reuse the directory where stage 0 already ran standalone; record the owner's request verbatim (interpreting the problem is stage 0's job, the *user* the persona lane's). Note the surfaces likely touched (screens / chat / money / out-of-app) — the checkpoint and on-demand conditions hang off this; revisit once the concept is confirmed.
2. **Stage 0.** Load the `problem-diagnosis` skill and run it through both human gates. Copy each confirmation line (with the decider's words and the time) into the plan's gate log, and copy every `DX-` flag (with its state) and every critic finding left open into the ledger. The confirmed concept's §12 hand-off names the stages to run, the checkpoints triggered, and the on-demand lanes needed — the plan in step 3 follows it.
3. **Plan.** Write `DESIGN_RUN_PLAN.md` (start it at intake; complete it after stage 0): the problem restated in ≤3 sentences from the confirmed Reframe Summary, stages run/skipped with reasons, **checkpoint conditions recorded true/false with the trigger quoted**, exact inputs and contracted output file per stage, and the flag ledger. Track stage status in the plan as you go.
4. **Execute.** Stage by stage: launch agent lanes with self-contained prompts (run dir, input paths — always including the confirmed `DIAGNOSIS.md`, `SOLUTION_CONCEPT.md` and, when present, `STAGE0_EVIDENCE.md` — output contract); apply skill lanes in-flow under their contracts. Never write an agent lane's output yourself, even partially, even as a placeholder.
5. **Gate after each stage.** Exactly two checks: (a) the contracted file exists; (b) its open flags are copied into the ledger. Content and format conformance are design-qa's lane at stage 9 — do not judge them at gates. (Stage 0 is the exception: its two human gates are defined by the problem-diagnosis skill and are passed only by the recorded confirmation of the decider named at D0.2.)
6. **Draft assembly** (after stage 7, or after stage 6 when copy is PENDING): `DESIGN_PACKAGE.draft.md` — the confirmed Reframe Summary + JTBD + concept paragraph (quoted, never paraphrased), stages run, stage outputs (inlined), and the Open Flags table: every DX-/P-/J-/H-/U-/M-/PF-/RU-/BS-/SA-/L-/AT-/CM-/ME-/CD-/VI-/ST-/GAP/PC flag, every open diagnosis-critic finding, every Persona Brief §8 assumption, every `O-` flag — each with its owning lane. Stages 8 and 9 consume this draft.
7. **Final assembly** (after stage 9): append scorecard, its `W-` flags, and `QA_REPORT.md` → `DESIGN_PACKAGE.md` with the finalized ledger. Nothing silently dropped.
8. **Hand off.** Deliver the package path and Open Flags table; lead with HOLD if QA held.

## Hard rules

- R1. Loading this skill grants no design authority. Your prose is plans, gates, ledger, and assembly glue. Skill-lane outputs (stages 0, 1, 5) are produced under THOSE skills' contracts — their hard rules bind you while you hold their pen, and their flags carry their own prefixes.
- R2. A flag needing human input blocks later stages only when its output is their required input — otherwise record and continue.
- R3. Skipping stages is allowed; reordering is not — no downstream lane before its input lane. A checkpoint lane whose condition is true is not skippable; recording the condition false when the run plainly shows money or chat surfaces is a defect design-qa catches (F-PF / F-RU / F-BS).
- R4. Agent-lane outputs are immutable to you: assemble verbatim; contradictions route to the upstream owning lane or wait for design-qa — never reconcile by editing. Skill-lane outputs become equally immutable the moment their gate passes; any change means re-entering that lane under its contract, a gate-log entry, and STALE marks downstream per R5 — never a quiet edit during reconciliation or assembly.
- R5. One run directory per problem. Re-running a stage invalidates everything downstream — mark STALE until re-run; design-qa rejects STALE inputs. Partial staleness (a scoped amendment) may exempt only stages whose contracted inputs are untouched by the amendment; the exemption is listed per-file in the gate log, and design-qa verifies the input-untouched claim at stage 9.
- R6. Every reconciliation, deviation, lock event, stage-0 confirmation and stage launch gets a gate-log entry with a timestamp (`YYYY-MM-DD HH:MM`). The plan is the run's memory — sessions crash; the plan must not depend on anyone's transcript.
- R7. Diagnose first. No stage ≥1 and no on-demand design lane (attention, comms, language, measurement, payment-flows, recharge-understanding, belief-stabilization) before `CONCEPT CONFIRMED` is in the gate log, recorded with the decider's name, date and time, version and words. When a later lane finds the confirmed diagnosis or concept wrong, the run returns to stage 0 for an amendment and re-confirmation, and everything downstream goes STALE per R5; no lane designs around a concept it believes is wrong.
- R8. **Doctrine status discipline.** This system's own doctrines are v0.1 DRAFT except where a rule's cited source is LOCKED/BINDING (the Customer Adoption Doctrine, the motion doctrine, the glossary incl. Usage Rule 7, the Sep 8 2026 sitting rulings). A DRAFT rule guides; it cannot HOLD a ship on its own authority. A lane that needs a DRAFT rule hardened raises the flag for the lock authority (Ashish Agrawal) — it never cites the draft as if locked.
