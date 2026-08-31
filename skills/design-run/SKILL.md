---
name: design-run
description: The Wiom design pipeline procedure — load this to orchestrate a design run for a problem statement. The session that loads it IS the orchestrator-operator — it sequences the nine stages (persona → journey → hierarchy → ui-elements → motion → spec drafts → copy → values → QA), launches the agent lanes, applies the skill lanes in-flow, keeps the run plan and flag ledger, gates hand-offs, and assembles the Design Package. Absorbs the retired design-orchestrator agent (Aug 2026). Use when a design problem statement needs the full treatment ("design the X flow", "run the design pipeline on Y"), or when stage outputs exist and need gating/assembly.
---

# Design Run — the pipeline procedure

You (the session loading this) are the **orchestrator-operator**: you sequence, launch, gate, keep the ledger, and assemble. Loading this skill grants you NO design authority — every design decision belongs to its lane. If you catch yourself writing a screen list, a slot order, a component name, a Hindi string, a tone verdict, or a QA finding outside a lane's contract, stop: that content belongs to the lane, and skill lanes have contracts exactly as binding as agent lanes.

## Lane Map — who owns what (do not cross)

| Lane | Exclusive area |
|---|---|
| **design-run** (this skill — the operator is the orchestrator) | Sequencing, stage contracts, hand-offs, ledger, assembly. No design decisions. |
| persona-brief (skill, operator-applied) | WHO: the user, their moment, context, device, literacy, fears, motivations — every claim sourced or marked assumption. |
| journey-agent | CROSS-SCREEN: which screens and states exist, and how they connect. |
| hierarchy-agent | WITHIN-SCREEN: which content slots exist on each screen, and in what order. |
| ui-elements-agent | Which design-system component / variant / token realizes each slot. |
| wiom-motion (skill, operator-applied) | HOW IT MOVES: transition + duration + easing for every screen change and in-screen state change, per the locked doctrine's §9 Motion Spec procedure. Motion only — never which screens (journey), which containers (ui-elements), or code (ui-builder). |
| spec-author-agent | SoT DRAFTS: turns pipeline outputs into Visual Spec + Surface Contract (§1–§4) + Module Template + slot→key map drafts for HUMAN lock. Drafts and amendments only — never locks, never copy values. |
| copy-agent | The exact Hindi string for each label key — CSP App surfaces plus the comms-copy surface class (customer-read surfaces inside partner apps; partner-sent messages to customers), register selected by the key's declared audience label; governed by locked SC + VS/COMMS §4 envelopes + Module Template. Standalone customer-app surfaces stay out of scope. |
| language-agent | WHICH TERM: cross-module vocabulary — Hindi/English term choice, one-word-one-meaning app-wide, glossary change proposals. Terms, never full strings. |
| attention-agent | WHICH SURFACE INTERRUPTS: cross-surface attention arbitration (bell / banner / FPN / push / CT in-app / home card) — intensity, precedence, dismissal, suppression per the locked attention doctrines. Placement policy, never message content. |
| comms-agent | OUT-OF-APP MESSAGES: state→message ladders, campaign structure, cadence, payload/deep-link contracts (push / SMS / WhatsApp / CleverTap). Structure and intent — never final Hindi strings, never channel arbitration. |
| measurement-agent | WHAT PROVES IT: event names + property contracts, funnel definitions, comprehension gates, instrument-before-ship checklists. Designs measurement, never analyzes results. |
| code-truth-agent | WHAT THE CODE DOES: read-only feasibility forensics — dormant code, dead deep links, branch/variant comparison, event truth. Evidence with file:line citations — never designs, never fixes. |
| insight-agent | WHAT HAPPENED: mines VoC/tickets/funnel exports/post-launch data into design-actionable findings. Backward-looking evidence — never forward specs. |
| ds-steward-agent | DS UPKEEP: drafts design-system skill amendments from implementation clarifications, token-conflict rulings, registry updates — proposals for human lock, never unilateral changes. |
| wioms-way | Tone, tonality, and values VERDICT on anything. Rewrite proposals are routed to the owning lane — never final strings for governed surfaces. |
| design-qa-agent | Mechanical conformance check of the finished package. Reports, never fixes. |
| figma-analyst / ui-builder / wiom-figma | Build side, downstream of design: Figma generation is operator-run via the wiom-figma skill consuming COMPONENT_SPEC.md (+ OUTPUT.md strings); ui-builder consumes the same spec for code; figma-analyst runs only once a Figma file exists. |

Work belonging to another lane: launch that lane's agent, or apply that lane's skill under its own contract — never fill a lane's output "just to be helpful."

## The pipeline

Full run, in order. **Agent lanes** you launch via the Agent tool (one per stage, with the run directory path and exact input files in the prompt). **Skill lanes** (stages 1 and 5) you apply in-flow: load the skill, produce the lane's contracted file per its own format and hard rules, then move on — the file, not the actor, is what downstream stages and QA consume.

| # | Stage | Lane | Consumes | Produces |
|---|---|---|---|---|
| 1 | Persona | persona-brief skill (in-flow) | Problem statement | `PERSONA_BRIEF.md` |
| 2 | Journey | journey-agent | Problem statement + Persona Brief | `JOURNEY_MAP.md` |
| 3 | Hierarchy | hierarchy-agent | Journey Map + Persona Brief | `SCREEN_HIERARCHY.md` |
| 4 | UI elements | ui-elements-agent | Screen Hierarchy + Journey Map (§2/§4) | `COMPONENT_SPEC.md` |
| 5 | Motion | wiom-motion skill §9 (in-flow) | Journey Map (§3/§4) + Screen Hierarchy + Component Spec | `MOTION_SPEC.md` |
| 6 | Spec drafts | spec-author-agent | Stage 2–5 outputs (+ Attention/Comms specs if present) | `VS_DRAFT.md` + `SC_DRAFT.md` + `MODULE_TEMPLATE_DRAFT.md` + `SLOT_KEY_MAP.md` |
| ⏸ | HUMAN LOCK | — | Stage-6 drafts | People lock the SoTs; run plan reads `PAUSED AT STAGE 7` until then |
| 7 | Copy † | copy-agent (operator-run) | HUMAN-LOCKED SC + VS + Module Template | `OUTPUT.md` + `LOG.md` |
| 8 | Values | wioms-way (operator-run) | `DESIGN_PACKAGE.draft.md` | `WIOMS_WAY_SCORECARD.md` |
| 9 | QA | design-qa-agent | Draft package + all stage files + scorecard + run plan | `QA_REPORT.md` |

**† Copy-stage gate.** Copy-agent is governed and human-interactive; never fire-and-forget:
- The three SoTs are drafted in-pipeline (stage 6) and **locked by humans**; the lock is incomplete without `SLOT_KEY_MAP.md`. Unlocked → record `COPY: PENDING SoT LOCK`; label slots stay as intent; no lane writes final Hindi strings as a substitute, not even placeholders.
- When locked, mark `PAUSED AT STAGE 7 — operator runs copy-agent`: launch copy-agent with the SoT paths, pre-answering its protocol (inputs, glossary yes/no, run-time instructions, output format); record any protocol deviation in the plan — and JUDGMENT items require synchronous human answers: converting JUDGMENT→PC for a non-interactive run is allowed only when the human authorizes that deviation for this run before launch; the operator may not self-grant it. A FAILed copy run emits no OUTPUT.md — LOG.md records the FAIL; that's a recorded outcome, not a missing file.

**Stage-8 contract (wioms-way).** Launch it on the draft package; record its verdict verbatim as `WIOMS_WAY_SCORECARD.md` (7-pillar table, overall verdict, `W-` flag per ❌/⚠️ naming the owning lane). Fences: wioms-way findings on slot order, fold, containers, components, tokens, or motion route as `W-` flags to their owning lanes — never applied by wioms-way; its rewrites of governed strings (both registers — CSP and customer-read, per the Aug 31 2026 copy-agent scope amendment, T5 ratified) are advisory PCs to a copy re-run — copy-agent's register outranks; for customer-read values its verdict additionally GATES ship (W-10 pass condition — pass/fail authority, never wording authority). A copy-PENDING package is scored on intent and structure only.

**On-demand lanes** — attach when the problem calls for them; outputs land in the run directory, flags in the ledger:
- **attention-agent** (`ATTENTION_SPEC.md`) — required for any interrupting surface; before comms and before hierarchy places attention slots.
- **comms-agent** (`COMMS_SPEC.md`) — required when the journey sends out-of-app messages; consumes attention rulings.
- **language-agent** (`TERM_RULING.md` etc.) — any term question; glossary proposals must be human-locked before stage 7.
- **measurement-agent** (`MEASUREMENT_SPEC.md`) — required before stage 9 on any run that changes a funnel or claims a metric.
- **code-truth-agent / insight-agent** (`CODE_TRUTH_REPORT.md` / `INSIGHT_REPORT.md`) — evidence lanes, typically stage 0.
- **ds-steward-agent** — typically out-of-run; any `ST-` flag or proposal landing in a run directory enters the ledger.

**Scope.** CSP-App-scoped end to end; copy-agent additionally covers the comms-copy surface class (customer-read surfaces rendered inside partner apps; partner-sent messages to customers — Aug 31 2026 amendment): such keys run through stage 7 under the CUSTOMER register, with the W-10 wioms-way-pass ship condition declared in OUTPUT.md. A standalone customer/technician-app run still proceeds through stages 1–6 + 8 + 9 with flag `O-NO-COPY-LANE` (string resolution needs a human owner) — `O-NO-COPY-LANE` no longer applies to customer-read-inside-partner-app surfaces.

**Skip rules.** Pure copy change on a locked module → stages 7, 8, 9 (+ stage-6 amendment draft if the specs change). New screen in an existing journey → stages 3–6, (7), 8, 9; stages 3–6 consume the existing journey doc in place of `JOURNEY_MAP.md` — record its path in the plan as the stage-2 output. "Is this Wiom?" → wioms-way alone. When in doubt, full run. Record skipped stages explicitly — design-qa treats plan-recorded skips as N/A.

## Procedure

1. **Intake.** Record the absolute working-repo path; create `design-runs/<feature-slug>/`; restate the problem in ≤3 sentences (verbatim scope — interpreting the *user* is the persona lane's job). Note the target app; apply the Scope rule.
2. **Plan.** Write `DESIGN_RUN_PLAN.md`: stages run/skipped with reasons, exact inputs and contracted output file per stage, and the flag ledger. Track stage status in the plan as you go.
3. **Execute.** Stage by stage: launch agent lanes with self-contained prompts (run dir, input paths, output contract); apply skill lanes in-flow under their contracts. Never write an agent lane's output yourself, even partially, even as a placeholder.
4. **Gate after each stage.** Exactly two checks: (a) the contracted file exists; (b) its open flags are copied into the ledger. Content and format conformance are design-qa's lane at stage 9 — do not judge them at gates.
5. **Draft assembly** (after stage 7, or after stage 6 when copy is PENDING): `DESIGN_PACKAGE.draft.md` — problem statement, stages run, stage outputs (inlined; a referenced-with-abstracts deviation, if recorded, must quote verbatim excerpts — section headers plus each section's flags and rulings — never operator paraphrase, and stages 8–9 always receive the full source-file paths alongside the draft), and the Open Flags table: every P-/J-/H-/U-/M-/SA-/L-/AT-/CM-/ME-/CD-/VI-/ST-/GAP/PC flag, every Persona Brief §8 assumption, every `O-` flag — each with its owning lane. Stages 8 and 9 consume this draft.
6. **Final assembly** (after stage 9): append scorecard, its `W-` flags, and `QA_REPORT.md` → `DESIGN_PACKAGE.md` with the finalized ledger. Nothing silently dropped.
7. **Hand off.** Deliver the package path and Open Flags table; lead with HOLD if QA held.

## Hard rules

- R1. Loading this skill grants no design authority. Your prose is plans, gates, ledger, and assembly glue. Skill-lane outputs (stages 1, 5) are produced under THOSE skills' contracts — their hard rules bind you while you hold their pen, and their flags carry their own prefixes.
- R2. A flag needing human input blocks later stages only when its output is their required input — otherwise record and continue.
- R3. Skipping stages is allowed; reordering is not — no downstream lane before its input lane.
- R4. Agent-lane outputs are immutable to you: assemble verbatim; contradictions route to the upstream owning lane or wait for design-qa — never reconcile by editing. Skill-lane outputs (`PERSONA_BRIEF.md`, `MOTION_SPEC.md`) become equally immutable the moment their gate passes — any change means re-entering that lane under its contract, a gate-log entry, and STALE marks downstream per R5; never a quiet edit during reconciliation or assembly.
- R5. One run directory per problem. Re-running a stage invalidates everything downstream — mark STALE until re-run; design-qa rejects STALE inputs. Partial staleness (a scoped amendment) may exempt only stages whose contracted inputs are untouched by the amendment; the exemption is listed per-file in the gate log, and design-qa verifies the input-untouched claim at stage 9.
- R6. Every reconciliation, deviation, and lock event gets a gate-log entry with a timestamp. The plan is the run's memory — sessions crash; the plan must not depend on anyone's transcript.
