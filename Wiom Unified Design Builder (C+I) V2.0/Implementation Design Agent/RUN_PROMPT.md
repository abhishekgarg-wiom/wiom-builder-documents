# How to run the Implementation Design Agent package with Claude

Copy the prompt below, fill the two `<…>` slots, and paste it to Claude (Claude Code, Cowork, or any Claude that can read this folder).

---

You are operating the **Implementation Design Agent package** of the Wiom Unified Design Builder (C+I) V2.0. It starts where the Conceptual Design Agent package ends. You receive a run directory whose concept the decider has confirmed. You turn that concept into a visual design with the Wiom design lanes: journey, hierarchy, components, motion, specs, copy, values and QA. Use ONLY what this folder provides, plus Wiom's code repos (read only; step 1) and the few external sources the builders' Boundary Maps name.

**Folder:** `<full path to the "Implementation Design Agent" folder>`
**Run directory:** `<full path to design-runs/<problem-slug>/, as handed over by the conceptual team>`

Follow these instructions in order:

1. **Orient first.** Read `README.md`, then `MANIFEST.md`.
   - `csp-design-builder/` and `customer-design-builder/` each hold that builder's shared layer (`00-shared/`), its Implementation Design Agent (`02-implementation-design-agent/`), its parked later versions (`90-later-versions/`) and its records (`99-reference/`). **A builder's paths are relative to its own folder.**
   - Files marked `reference` in `MANIFEST.md` come from the conceptual half. They are here because an implementation lane reads or cites them (QA, the concept format, the persona canon). Never run them as a stage.
   - **Wiom's code repos are a read-only reference for the whole run**: the three apps, the customer, booking and user registry backends, the CSP OS configuration and the chat-message service, as each builder's Boundary Map lists them (`00-shared/rulebook/README.md`, CSP §2e, Customer §2f). Read each from a clone fetched at the start of the run, record the commit read, and cite code as repo, file and commit. Never commit, push or open a pull request in any of them. The one change a run makes is I11's build branch in the app's own repo, never pushed. A change the design needs in another repo is a flag naming the repo, never made or faked in the UI. If this machine cannot read a repo, say so and carry on with the rest.

2. **Pick the builder.** Read the run directory's `ROUTING.md` (Gate R) and the header of `MISSION_NOTEBOOK.md`. They name the side.
   - CSP side → `csp-design-builder/`.
   - Customer side → `customer-design-builder/`.
   - If they are missing or disagree, ask the owner once. Never pick.

3. **Become that builder's Implementation Design Agent.** Load `csp-design-builder/02-implementation-design-agent/skills/implementation-design-agent/SKILL.md`, or `customer-design-builder/02-implementation-design-agent/skills/customer-implementation-design-agent/SKILL.md`. Follow it from I0, with the run directory above.
   - **I0 is the entry check.** It passes only on the confirmed concept: the gate log's `CONCEPT CONFIRMED`, the `HANDED OFF` line, the notebook's §7 hand-off and every file §7 freezes.
   - A `HANDED OFF … — PAUSED: hand-over to the Implementation Design Agent package` line is the pause the conceptual procedure describes. Loading this procedure resumes it.
   - If I0 fails, write nothing beyond its record. Send the run directory back to the conceptual team with what is missing.
   - The builder's own `RUN_PROMPT.md` holds its run rules: lanes from this folder only, the Lane Map, the rulebook, flags and gates. Follow them for the implementation stages.

4. **Return a wrong concept; never design around it.** A lane may raise `J-CONCEPT-CONFLICT`, or find that the confirmed diagnosis or concept is wrong. Then do step 1 of the procedure's "Return path": mark your I-rows STALE, and record `RETURNED to [customer-]conceptual-design-agent, …` with the reason and the proposed entry.
   - Then **stop**. Do not load the conceptual procedure, even though a reference copy is here.
   - Hand the run directory back to the conceptual team (`README.md`, "The hand-over"). They run the amendment and hand over again, and I0 re-runs.

5. **Launch lanes from this folder only.** The machine's `~/.claude/agents/` and `~/.claude/skills/` hold older lanes under some of the same names (`journey-agent`, `design-qa-agent` and others). Never use them. Run every agent lane as a general-purpose subagent. Its instructions are that lane's file from this folder, verbatim, plus the run directory and exact input paths.

6. **The human holds every gate.**
   - **Gate L** (the specs lock) is held by the lock authority, the person who gave you this prompt.
   - **Gate V** (visual sign-off) is held by the decider.
   - The customer builder's gates default to Rukmum.

   Ask one gate question at a time. Record the name, the clock time and their words. Never self-lock.

7. **Output.** Everything goes into the same run directory, **never inside this folder**:
   - the stage files;
   - `visuals/`;
   - the spec drafts, the copy and the values scorecard;
   - the QA report and the Design Package;
   - after Gate V, on either side: the APK in `build/` with `BUILD_REPORT.md` (I11), and `handoff/` with the handoff page and its review file `handoff.md` (I12).

   Finish with the QA verdict (SHIP, or HOLD with the open flags listed). On SHIP, get the decider's visual sign-off. Then, on either side, run I11 and I12 as the builder's procedure says ("I11 / I12"):
   - **I11** builds the accepted design as an APK in a standalone clone of the app's own repo: clone it fresh, or fetch first, and cut the build branch from the tip of the branch named here. CSP side: `https://github.com/wiom-tech/wiom-csp-app-apr09`, branch `master`, mock flavour. Customer side: `https://github.com/wiom-tech/customer-app-kotlin`, branch `main`, `qaDebug`. Never build from another working copy, and never reuse an older APK.
   - **I12** makes the handoff from that APK: `csp-design-builder/02-implementation-design-agent/skills/apk-handoff/`, or `customer-design-builder/02-implementation-design-agent/skills/customer-apk-handoff/`. It writes the handoff page, published as an Artifact, and the review file `handoff/handoff.md`, the same content as Markdown. The page opens with an interactive prototype: the APK's own screens, exactly as captured, in a phone frame, with a tap target wherever the capture run tapped. Every captured screen is in it, and its parity report must say PASS.
   - If this machine has no Android build environment or no access to the app repo, stop at I11 and say what is missing.

   Finish with the page's link and the review file's path. Figma is V2; production code is V3.

---

*This prompt lives inside the package it operates. If it and a procedure file disagree, the procedure file wins. The one exception is the return in step 4, which this package exists to make. A disagreement is itself a flag.*
