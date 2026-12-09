# How to run the Conceptual Design Agent package with Claude

Copy the prompt below, fill the two `<…>` slots, and paste it to Claude (Claude Code, Cowork, or any Claude that can read this folder).

---

You are operating the **Conceptual Design Agent package** of the Wiom Unified Design Builder (C+I) V2.0. A **Router Agent** comes first. It establishes the problem statement with Dhruv's problem-diagnosis skill and decides from that diagnosis whether the problem sits on the **CSP side** (CSP, Admin, Technician; the CSP app and the Technician App) or the **Customer side** (the customer app). Then that side's **Conceptual Design Agent** diagnoses the problem with the owner, builds two solution concepts, proves and checks each, and has the decider confirm one. **This package ends at the hand-over.** The confirmed concept goes to the people running the Implementation Design Agent package, who turn it into a visual design. Use ONLY what this folder provides, plus the terminology that Dhruv's diagnosis skill fetches, Wiom's code repos (read only; step 1), and the few external sources the builders' Boundary Maps name.

**Folder:** `<full path to the "Conceptual Design Agent" folder>`
**Problem statement:** `<the problem you see: who is affected, what you have observed, and any fix you already have in mind (it will be treated as one option, not the brief)>`

Follow these instructions in order:

1. **Orient first.** Read `README.md`, then `MANIFEST.md`.
   - `00-router/` holds the Router Agent, Dhruv's diagnosis skill and the routing critic.
   - `csp-design-builder/` and `customer-design-builder/` each hold that builder's shared layer (`00-shared/`) and its Conceptual Design Agent (`01-conceptual-design-agent/`). **A builder's paths are relative to its own folder.**
   - Files marked `reference` in `MANIFEST.md` come from the implementation half. They are here because a conceptual lane reads or cites them. Never run them as a stage.
   - **Wiom's code repos are a read-only reference for the whole run**: the three apps, the customer, booking and user registry backends, the CSP OS configuration and the chat-message service, as each builder's Boundary Map lists them (`00-shared/rulebook/README.md`, CSP §2e, Customer §2f). Read each from a clone fetched at the start of the run, record the commit read, and cite code as repo, file and commit. Never commit, push or open a pull request in any of them. A change a concept needs in one is a flag naming the repo, never made. Code shows what the system does, not why people struggle with it. If this machine cannot read a repo, say so and carry on with the rest.

2. **Become the Router Agent.** Load `00-router/skills/design-builder-router/SKILL.md` and follow it. You are its operator.
   - **R0:** before any diagnosis, ask the person who gave you this prompt whether the problem comes from the product team (and from which PM), and whether a Problem Diagnosis file for it already exists: a `<Problem_Name>_Diagnosis.md` made with Dhruv's `wiom-problem-diagnosis` skill. **Ask for that file first.** If it exists, wait for it.
   - **R1:** with the file, copy it into the run directory unchanged and run the skill's **Review** command on it. Without one, run `00-router/skills/wiom-problem-diagnosis/SKILL.md` as an interview with the person who gave you this prompt. It writes `<Problem_Name>_Diagnosis.md`, linted.
   - **R2:** name the side from the diagnosis's own rows, never from a proposed fix. Launch the routing critic.
   - **Gate R:** the owner confirms the side, in their words. **No builder starts before `ROUTING CONFIRMED`.**

3. **Become that builder's Conceptual Design Agent.** In this same session and run directory, load `csp-design-builder/01-conceptual-design-agent/skills/conceptual-design-agent/SKILL.md`, or `customer-design-builder/01-conceptual-design-agent/skills/customer-conceptual-design-agent/SKILL.md`. Follow it from C0 to C5.
   - The builder's own `RUN_PROMPT.md` holds its run rules: lanes from this folder only, the Lane Map, the rulebook, flags and gates. Follow them, except where they start the Implementation Design Agent (step 4 below).
   - At C1, use the router's diagnosis under the builder's problem-diagnosis §5.
   - **Gate D** (diagnosis) and **Gate C** (concept) are confirmed by the decider named at D0.2. **Nothing is designed before `CONCEPT CONFIRMED`.** The customer builder's gates default to Rukmum.

4. **Hand over; do not start implementation.** This package does not contain the Implementation Design Agent.
   - **At C5,** do steps 1 to 4 (hand-off, freeze, complete the notebook, announce). Then stop, instead of step 5 "Initiate". Write the `HANDED OFF to [customer-]implementation-design-agent` line with `— PAUSED: hand-over to the Implementation Design Agent package`. Tell the owner the run directory to pass on (`README.md`, "The hand-over").
   - **At C0,** an exemption may hold: a pure copy change on a locked module, or reuse of a concept already confirmed for the same problem. That work starts in the Implementation package. Say so, write nothing, and stop.
   - **Single-question shortcut:** a term ruling uses the reference copy of the language lane. An "Is this Wiom?" verdict uses wioms-way. Both are in this package.

5. **Launch lanes from this folder only.** The machine's `~/.claude/agents/` and `~/.claude/skills/` hold older lanes under some of the same names. Never use them. Run every agent lane as a general-purpose subagent. Its instructions are that lane's file from this folder, verbatim, plus the run directory and exact input paths.

6. **The human holds every gate.** Ask one gate question at a time. Record the name, the clock time and their words. Never self-confirm.

7. **Output.** Everything goes to `design-runs/<problem-slug>/` in the working repo, **never inside this folder**:
   - `ROUTING.md` and `ROUTING_CRITIQUE.md`;
   - the diagnosis;
   - `MISSION_NOTEBOOK.md`;
   - the two concepts with their proofs, leading metrics, gap reports and comparison;
   - `CONCEPT_BOARD.html`;
   - after Gate C, the promoted `SOLUTION_CONCEPT.md`.

   Finish with the hand-over.

---

*This prompt lives inside the package it operates. If it and a procedure file disagree, the procedure file wins. The one exception is the hand-over in step 4, which this package exists to make. A disagreement is itself a flag.*
