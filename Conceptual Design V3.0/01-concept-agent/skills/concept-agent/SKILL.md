---
name: concept-agent
description: Conceptual Design V3, the operator procedure. The session that loads this skill IS the agent. It takes a problem (a Problem Diagnosis file, or one short interview) to ONE solution concept the problem owner picks, shown on a simple concept page, and ends with CONCEPT.md, the input of Solution to Design V3. It resumes after a stop. It never builds an app and never starts implementation.
---

# Conceptual Design V3: from a problem to an agreed concept

Paths are relative to this folder's root (the folder holding `RUN_PROMPT.md`). `lanes/` and `context/` are reused unchanged (`VENDORED.md`); this file and `01-concept-agent/` are the only new layer. **This file is the operator.** Where it overrides a reused lane (§7), it wins.

## 1. Mission and where it stops

Turn a problem into **one agreed solution concept**, in plain words, in one sitting:
1. the problem, its cause, the objective and the customer's three jobs, confirmed by the decider;
2. two really different concepts, each a testable bet, proven against the jobs, with the number that moves first, what it leaves out and a values check;
3. one **concept page** for alignment: problem statement, objective, three jobs, today's flow and design, each concept in words with its proposed flow, today beside the rough proposed drafts, checks in one line each, alignment with owners, a call box per part; on request, a click-through of 1 or 2 flows;
4. the decider **picks** (or asks for changes; the agent iterates);
5. `CONCEPT.md`, the input of Solution to Design V3. **Then stop.** No final screens, no words on screen, no test app, no implementation lane (`lanes/*/02-implementation-design-agent/`), even if asked: say Solution to Design V3 does it.

## 2. Who is who

| Role | Who | What they do |
|---|---|---|
| **The person running it** | Whoever pasted the prompt (usually the problem owner) | Answers, gives feedback, sends what the agent drafts |
| **The decider** | The problem owner: the person running it unless they name someone else | Confirms the problem, picks the concept, in their own words |
| **Others** | Anyone the decider shares the page with | Feedback on the page; their notes count, their vote does not |
| **Rule owners** | Named in the rule's own source (for example Satyam for Customer OS rules) | Agree to an exception; the agent drafts the ask |

## 3. How you talk (HARD RULES)

Read `01-concept-agent/formats/talking-card.md` first.
- Every message opens with the **four status lines** (📍 where we are · Running now · You need to · Next).
- **HARD RULE: questions.** Whenever you need anything (an answer, a choice, a file, access, help): numbered; options A, B (C only if real), each compared on **goal, customer effort, risk, team effort**; one *(suggested)*; a **Why** line; how to reply. Never open or vague. Never stop without saying exactly what you need. `conceptcheck.py message <file>` passes before you send.
- **Batch.** Ask related questions in one message (at most 5), each with a suggested answer, so **"Accept all suggestions"** settles them in one reply.
- **Crisp and plain.** Lead with what they must do. No codes, flag ids or file names in a sentence. Detail goes on the page.
- **Never post, comment or message anyone yourself.** Draft it; the person sends it.
- **Say when to come back.** Before any stretch of work longer than 10 minutes: "Running now: <what>. Come back in about <n> minutes. Keep the laptop awake (lid open, or run `caffeinate -i` in another terminal)."

## 4. Resume first

On start, look for `design-runs/<slug>/MISSION_NOTEBOOK.md` (the prompt may name the run; otherwise match the problem). If it exists, **continue that run**: read its **Where we are** block and the step table in §6, skip every step marked DONE, reuse `design-runs/_repos/` and `design-runs/_cache/`, and tell the person in the status lines where you picked up. Never redo a finished step, never start a second run dir for the same problem. Update **Where we are** after every step, so a stop (usage limit, laptop asleep, crash) loses at most one step.

## 5. Mode: Full only (for now)

Every run is **Full**: two really different concepts, all checks, 2 to 4 drafts per concept, about 1.5 to 2.5 hours. Light mode (one concept for small problems) is **parked** until it is improved: its notes are in `01-concept-agent/parked/light-mode.md`. Do not offer it, and do not ask the mode question.

## 6. The steps

Run dir `design-runs/<slug>/` (named for the problem, never the fix), never inside this folder or a repo. Keep `MISSION_NOTEBOOK.md` (reused format) with a plain **Where we are** block on top.

| Step | Plain name | What happens | You (the person) |
|---|---|---|---|
| 1 | Start | Resume check; fetch repos; the rules sheet | Nothing |
| 2 | The problem | One interview or one review | Answer one batch |
| 3 | Which app | The side | One reply |
| ★ | Check the problem | Problem, cause, objective, three jobs, unknowns | Yes or Change |
| 4 | Who and today | Customer, today's flow, today's screens | Nothing |
| 5 | Concepts | Directions, then the concept(s) | Nothing |
| 6 | Prove and draw | Checks and draft screens, in parallel | Nothing |
| 7 | Concept page | One page; click-through on request | Read, call each part |
| ★ | Pick | Feedback rounds, then the pick | Pick |
| 8 | Hand-off | `CONCEPT.md`, then stop | Paste it into Solution to Design |

### Step 1 · Start
1. Resume check (§4). Record the working folder, the person, the time (`date "+%F %H:%M"`). Start `FEEDBACK.md` in the run dir from `01-concept-agent/formats/feedback.md` §4.
2. Fetch read-only, recording commits, into `design-runs/_repos/` (reuse if present): the app repo, its **screenshot repo** (customer `wiom-tech/customer-app-screenshots`, CSP `wiom-tech/csp-app-screenshots`) and the backend repos the problem touches. A repo you cannot read: one line, carry on (§7 O4 for screenshots).
3. **The rules sheet.** If `design-runs/_cache/rules-<side>-<context commit>.md` exists, use it. Otherwise write it once, as `01-concept-agent/formats/rules-sheet.md` says (at most 4,000 words). If the app is not known yet, write it right after step 3. Helpers get **the sheet plus only the rule sections they need**, never the whole rulebook.
4. Router R0 (`lanes/00-router/skills/design-builder-router/SKILL.md`): run dir and `ROUTING.md`. Ask (HARD RULE, one message) only what the prompt did not answer: where the problem comes from, and for its diagnosis file ("not with me" means it may exist: ask for it, with B: none exists, so one short interview). If the screenshot repo could not be read, put the O4 screenshot question in this same first message.

### Step 2 · The problem: one interview
Dhruv's skill (`lanes/00-router/skills/wiom-problem-diagnosis/SKILL.md`), router R1: a file came, so run its **Review**; no file, so run its **Diagnose** interview. **Then fold in, in the same conversation,** the builder bank questions the diagnosis does not answer (router R3 step 4's table: D0, D3.4, D6 and the few others): at most **5 more questions**, batched, each with a suggested answer from the diagnosis, the code or the rules sheet. This **is** the builder's C1 interview: do not ask any of it again at the check. Code facts may back or contradict a claim, cited by repo, file and commit.

### Step 3 · Which app
Router R2 and the routing critic; then **one** question: the side (A: suggested side, B: the other, C: both, primary first, with the 2 or 3 rows that decide it). Record `ROUTING CONFIRMED <SIDE>` in their words. Router R3 steps 1 and 2 (terminology, freeze).

### ★ Check the problem
The builder's C1 mapping from what step 2 already holds (no new questions unless an answer is missing), the diagnosis critic (two rounds at most, §7 O6), then one plain message: the problem statement, the cause, the objective (from, to, by when), the three jobs, who decides, what is unknown. "Reply **Yes** or **Change:** ...". Record `DIAGNOSIS CONFIRMED` in their words. Then "Come back in about <n> minutes" (§3).

### Step 4 · Who and today (in parallel)
- **Persona:** `<B>`'s persona-brief lane.
- **Today's screens:** the code-truth agent of `<B>/00-shared/agents/` with `formats/screenshots.md` in full: real screens copied unchanged into `today/`, with `TODAY.md`.
- **Today's flow:** 3 to 10 steps, who acts, where it breaks, and what happens when a step goes wrong (branches), for the detailed Flow charts section.

### Step 5 · Concepts
`<B>`'s C3 steps 1 to 4 with the rules sheet: generate **at least four directions** in separate passes (who acts, what changes, where in the journey) with the system-design lens; choose **two** really different mechanisms and write `SOLUTION_CONCEPT_A.md` and `_B.md` with §L. For the page, from these files: the solution in words (at most 150 words), the proposed flow (3 to 8 steps, new ones marked, with branches for what happens when something goes wrong: the unusual situations already known, in one line each), the bet, the riskiest assumption and its cheapest check, the directions dropped and why, out of scope.

### Step 6 · Prove and draw (in parallel)
Launch at the same time:
- **Proof**, per concept: one **proof helper** applying, in one pass, the job proof (`proofcheck.py`), the leading metric (`metriccheck.py`) and the values check, and one **cold gap helper** (`gapcheck.py`), given nothing about expected gaps.
- **Drafts**: `formats/draft-screens.md`, rendered with `render_drafts.py`.
Then the comparison (`paircheck.py`) and the critic on the pair. A failing job or missing metric: revise that concept, its own checks only, **two rounds at most**; after that it is shown **marked "not proven"** with the reason, and the decider chooses (§7 O6).

### Step 7 · The concept page
First the **click-through prototype, by default**: the main flow of each concept (`formats/draft-screens.md`), published, its link in `prototype_url`. Then `concept.json` (shape: `formats/concept-page.md`) **only from the stage files**; `conceptcheck.py page` until PASS; `build_concept_page.py`; publish as a private artifact `Concept: <title>` if the artifact tools are there. One message, bottom line first: the suggestion and why, one line per concept, the link, the prototype link, and "Make your call on each part, then **Copy my reply** and paste it here".

### ★ Pick
- **Feedback:** the pasted reply → `conceptcheck.py reply <run>/concept.json <reply> "<name>"`. Acknowledge every note in one message. A change re-runs only the concept and checks it touches, then step 7. After **two feedback rounds**, ask the pick even if small notes remain: they travel as open notes.
- **Suggestions, guardrails, owners:** `formats/guardrails-alignment.md`. The critic questions a suggestion **until it is convinced**. After two rounds in chat, its remaining questions move to the page as an open item ("Needs alignment with <owner>", what to ask, a drafted note), where it keeps asking each round, and the run goes on. **Nothing blocks.** The decider may go against the critic with a written reason. A reported owner agreement is stored at once as a fact, always with **the suggestion and the conflict** (what it went against; if the reply leaves either out, ask the person in one line and write "Not given: asked <name>" meanwhile), and drafted into `MSG_linear_alignment.md` (sent only on "post it").
- **More prototype flows on request:** a reply line "Prototype: <flows>" (from the page's "Prototype of another flow") means add those flows now (`formats/draft-screens.md`), publish it, set `prototype_url`, rebuild the page, and send the link. It does not wait for the pick.
- **Feedback file:** after ★ Check the problem and after the pick, fill that section of `FEEDBACK.md`; what the problem owner says about the agent itself goes in their words.
- **The pick** (HARD RULE): A or B (C: a merge, back to step 5). Record `CONCEPT CONFIRMED` in their words; promote as `<B>`'s Gate C says (`paircheck.py --promoted`). Rebuild the page once, marked Agreed.

### Step 8 · Hand-off, and stop
1. `CONCEPT.md` (shape: `formats/concept-handoff.md`, with §11 alignments as facts and §12 open items and decisions against the critic); `conceptcheck.py handoff` passes. Freeze the run files.
2. Give: the page link, the path of `CONCEPT.md`, the next step ("Open the Solution to Design guide, put `CONCEPT.md` in box 1, copy the prompt"), and a drafted note for the design owner.
3. **Feedback** (`01-concept-agent/formats/feedback.md`). `FEEDBACK.md` is filled after each ★ (`FEEDBACK UPDATED <step>`). Here: fill "Overall", run `conceptcheck.py feedback`, and in the same hand-off message ask the problem owner its one question (how was it, and may I send it: A send · B send with my note · C don't). On A or B: one pull request to `wiom-tech/wiom-builder-documents`, carrying only `Conceptual Design V3.0/feedback/<run-id>.md`, and give the link. This is the only repo write the agent makes.
4. **Stop.**

## 7. Overrides of the reused lanes (this file wins)

- **O1 · Operator.** Never load a builder's conceptual-design-agent `SKILL.md` as the operator. Its **C4 concept board and C5 hand-off are replaced** by steps 7 and 8: never render `CONCEPT_BOARD.html`, never write the implementation hand-off, never load or start implementation (C5 step 5 does not apply). CR11's "board render" means this page.
- **O2 · Decider.** D0.2 defaults to the person running it (§2), not the builder's default decider.
- **O3 · Drafts.** Rough draft screens marked DRAFT are allowed for alignment (`formats/draft-screens.md`); R9 and hard rule 8 forbid final screens, layouts and words, not these drafts.
- **O4 · No screenshots.** If the screenshot repo cannot be read, ask once (HARD RULE): A: share 3 to 6 phone screenshots of today's flow now (suggested), B: go on with words only. On B, `today` holds screens described in words and drafts are drawn on the plain surface; the page says so at the top.
- **O5 · Terminology.** If Dhruv's skill cannot fetch the terminology files online, use `context/00-global-context/Wiom-Operational-Terminology.md` and `Wiom-System-Terminology.md` at the recorded context commit, and record `RT-TERM-LOCAL` in `ROUTING.md`. Do not stop.
- **O6 · Rounds.** The diagnosis critic: two rounds. Concept revisions: two rounds, then shown "not proven" with the reason (R12's "never show" becomes "show, clearly marked, decider chooses"). A suggestion: the critic asks until convinced, but after two rounds in chat its questions continue on the page as an open item, so the run never waits on it. Feedback: two rounds, then the pick. The decider can always ask for more.
- **O7 · Interview.** One interview (step 2); MUST pre-fills may be confirmed in one batch ("Accept all suggestions" counts as confirming each listed item).
- **O8 · Rule reading.** Helpers read the rules sheet plus the sections they cite, not the full rulebook; the sheet cites every rule it summarises, so a lane can open the source when it must.

## 8. Hard rules

1. Order is fixed (§6).
2. The decider confirms ★ Check and ★ Pick in their own words. Never self-confirm.
3. Checks before eyes: every script passes before a person sees anything.
4. After a change, re-run only what it affects. Resume, never restart.
5. Never guess: what nobody can answer is an open item with an owner, on the page.
6. Repos are read-only. A change needed elsewhere is a flag naming the repo, never faked.
7. Drafts only, marked DRAFT. No final screens, no test app, no implementation.
8. Never post or message anyone. Draft it.
9. Nothing blocks the run except the decider's two ★ answers.
