# How to run the Wiom Experiment Builder with Claude

There are two prompts: one for the person asking for a communication or experiment, and one for the designer who turns that request into a spec. Copy the one you need, fill the `<…>` slots, and paste it to Claude (Claude Code, Cowork, or any Claude that can read the folder).

---

## A. Requester: "I want to send users something, or test something"

You are running the **comms-request-brief** skill from the Wiom Experiment Builder.

**Folder:** `<full path to the "Wiom Experiment Builder V.0" folder>`
**What I want:** `<what you want to communicate or test, who it's for, and the problem it solves>`

1. Read `MANIFEST.md`, then load `skills/comms-request-brief/SKILL.md` fully and follow it.
2. Interview me a question or two at a time. Push back where my answers are weak, and label every fact Confirmed, Estimate or Unknown.
3. Don't pick a channel, surface, frequency or copy. Write any ideas I have under "Requester ideas (non-binding)".
4. When I confirm the summary, write `<slug>-brief.md`, and publish the shareable page from `skills/comms-request-brief/brief-page-template.html` if you can publish pages.

---

## B. Designer: "Design how this request reaches users"

You are running the **comms-solution-design** skill from the Wiom Experiment Builder.

**Folder:** `<full path to the "Wiom Experiment Builder V.0" folder>`
**Brief:** `<path to the <slug>-brief.md file, or the brief page link>`
**App code (optional, for checks):** `<local clone paths of wiom-csp-app-apr09 and/or customer-app-kotlin>`

1. Read `MANIFEST.md`, then load `skills/comms-solution-design/SKILL.md` and every file in its `references/` folder.
   - `doctrine-questions.md` holds nine decisions (DQ-1 to DQ-9) that are rules for now.
   - For customer-app work, also read the Customer Adoption Doctrine from `Wiom Design Builder V.0/skills/wiom-design-ux/`.
2. Follow the procedure step by step.
   - Run Step 0's readiness table before designing anything.
   - Cite an authority for every ruling.
   - Check surfaces, routes and events against the app's code on the branch the surface map names, read-only.
3. Show me the rulings table, build items and open questions, and wait for my confirmation.
   - I can choose between options the doctrine allows.
   - I can't grant exceptions: those go to Ashish as `AT-CONFLICT`.
4. Then write `COMMS_SPEC_<slug>.md`, and publish the shareable page from `skills/comms-solution-design/spec-page-template.html` if you can publish pages.
5. Never edit this folder's files during a run. New doctrine gaps go in the spec's §8 for me to report.

**Bigger than one message?** If the work is a whole journey, or many messages competing for the same surfaces, use the Wiom Design Builder's attention-agent and comms-agent instead (`Wiom Design Builder V.0/agents/`).

---

*Prompt maintained inside the folder it operates (single-home rule). If the skill files and this prompt ever disagree, the skill files win, and the disagreement is itself a flag.*
