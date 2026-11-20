# Question bank — Wiom Problem Diagnosis

**Bank version:** v1.0 · 2026-09-24 · **Owner:** Ashish Agrawal (Solution Design) · **Status:** D1–D5 from the org template (Final v1606). **Proposed, pending the bank owner's confirmation:** D0, D1.5, D3.4–D3.6, D6, section K, and the folded hints inside D1–D5 (marked *fold* in each Origin). See `CHANGELOG.md`.

This file is **the only place questions live.** The problem-diagnosis skill reads it fresh at every run and asks what it says, in the order it says. The critic holds every answer to the question's own *Good answer* and *Push back when*. To change what gets asked, change this file. Nothing else needs editing.

## Contents

- How this file works: fields · gates · conditions · statuses
- How to change this bank
- **Stage DIAGNOSE — the interview (before Gate D)**
  - D0 · Before we start — D0.1–D0.2 *(added)*
  - D1 · The issue itself — D1.1–D1.4 *(template)*, D1.5 *(added)*
  - D2 · The user impact — D2.1–D2.5 *(template)*
  - D3 · Root cause exploration — D3.1–D3.3 *(template)*, D3.4–D3.6 *(added)*
  - D4 · Problem reframing — D4.1–D4.4 *(template)* + the Reframe Summary synthesis
  - D5 · Desired outcome — D5.1–D5.6 *(template)* + the JTBD and Success synthesis
  - D6 · Scope, limits and guardrails — D6.1–D6.9 *(added)*
- **Stage CONCEPT — checks run during Phase B (before Gate C)**
  - K · Concept checks — K1–K7 *(added)*
- Retired questions

---

## How this file works

**Each question is one block.** Its heading line carries **ID — short name · Gate · Ask when · Status**, then:

| Field | Meaning |
|---|---|
| **Ask** *(required)* | The question as it is said to the owner. D1–D5 keep the template's wording; a deliberate divergence is recorded in the Origin and the CHANGELOG |
| *Why we ask* *(required)* | One line of coaching, said when the question is new to the owner or the answer is likely to be thin |
| *Good answer* *(required)* | What a complete answer looks like, with the template's example where it has one |
| *Push back when* *(required)* | The tests a weak answer fails. They trigger the challenge protocol (SKILL §6: once, twice only for emphasis) and are what the critic checks |
| *Pre-fill* *(optional)* | An agent or document the operator reads **before** asking, so the owner confirms facts rather than writes from scratch. Pre-fill states facts only, never the owner's judgments. Marked **(slow — start at intake)** when the lane run would stall the interview if started only when the question is reached, so the operator launches it at the start (SKILL §5) |
| *Feeds* *(required)* | Where the answer is used: summary block, concept section, downstream lane |
| *Evidence* *(required for added questions)* | The incident or rule that earned the question its place. With no incident, write `Owner judgment — <one line why>`, to be reviewed after five runs |
| *Origin* *(required)* | `Template v1606 §n`, or `Added <date> (proposed)` / `(confirmed)`. Questions the bank owner adds directly are `(confirmed)`. Folded hints are marked `fold <date> (proposed)` |

**Gates** — how hard the operator pushes:

| Gate | Meaning |
|---|---|
| **MUST** | No solution without a real answer. Only ANSWERED, or N/A when its condition is recorded false (never on `always`). Refused → DIAGNOSIS INCOMPLETE |
| **SHOULD** | An answer, or the four-part UNKNOWN: belief · how to find out · by when · could it flip the solution. Refused even that → WAIVED, and the concept carries the risk |
| **CAN** | Optional. May be SKIPPED |

**Ask when** — the conditions. The operator records each in the DIAGNOSIS header under *Conditions in force* as soon as answers settle it. When unsure, ask.

| Condition | True when |
|---|---|
| `always` | Every run |
| `tickets` | The problem is drawn from tickets, complaints, call notes or other user feedback |
| `actor-choice` | The problem is a choice or action by a CSP owner, admin, technician or ops team, or fixing it needs someone other than the person who feels it to act |
| `stuck` | Something gets stuck, late, ignored or misunderstood, or a past attempt needed follow-up calls |
| `state-claim` | The problem involves a status (arrived, called, paid, done, late), money, a deadline, or something another person did |
| `visibility` | The problem involves money, earnings, scores, someone's contact details, or rules that decide who sees what or when |
| `multi-actor` | More than one of customer / CSP / technician / ops is involved |
| `irreversible` | Money is involved, the user's action can't be undone, or the user can get stuck with no way forward |
| `promise` *(concept)* | The draft concept tells the user a fact, amount, time, rule or reassurance |
| `csp-effort` *(concept)* | The draft concept changes a CSP's or technician's money, steps or things to track |
| `live-change` *(concept)* | The draft concept changes a live workflow or adds a screen to one |

New conditions may be added here. Keep them observable, so any operator would reach the same true/false.

**Status**:
- **ACTIVE** — asked at every run where its condition holds.
- **PARKED** — kept but not asked. Use this to trial a removal.
- **RETIRED** — never asked. The block stays **where it is**, so old diagnoses still resolve its ID.

**Order.** The operator asks in **file order**. IDs are labels, not positions: a question added mid-section keeps the next unused ID and still sits where it belongs in the conversation.

## How to change this bank

**Who may change it.** The bank owner (today Ashish Agrawal), or someone they approve in the CHANGELOG *Who* column. Never during a run you are operating, and never at a problem-owner's request mid-interview. Log such requests in that run's DIAGNOSIS §Q instead. A change applies from the next diagnosis version; a confirmed diagnosis is never made STALE by a bank change.

1. **Add** a question as a new block where it belongs in the conversation. Give it the next ID **never used** in that section, retired ones included.
2. **Fill every required field** (see the field table). Give **MUST** only if a solution genuinely cannot be written without the answer. Prefer a condition over `always`, and a pre-fill over asking from scratch. A question that assumes a fix exists belongs in section K, never in the interview.
3. **Add a condition** if the question needs one. Add a row to the conditions table, above the *(concept)* rows. Write its *True when* so two operators would judge it the same way, and make sure some earlier question's answer settles it.
4. **Change** a question by editing it in place. If its meaning changes, retire it and add a new ID, so old diagnoses keep their meaning. For a **template question (D1–D5)**, keep the template's wording in Origin (`Template v1606 §n · reworded <date>: "<original>"`), and name who approved the divergence in the CHANGELOG. If you retire a template question, also strike its tip from the section intro.
5. **Remove** a question by setting it to PARKED (to trial the removal) or RETIRED, adding a line `*Retired <date> — <reason>*` under its heading, and listing its ID in *Retired questions* at the end. Never delete or move the block.
6. **Check it.** Run `python3 bankcheck.py` in this folder, or ask Claude to. It checks IDs, gates, conditions, statuses and required fields, and exits non-zero on any problem.
7. **Record it.** Bump the bank version at the top, update the Status line and the Contents ranges, and add a row to `CHANGELOG.md`: what changed, why, the evidence, who.
8. **Mirror it**, or ask Claude to "mirror the problem-diagnosis change and open the PR". The change goes (on the maintainer's machine) from the runtime `problem-diagnosis/` to `Wiom Unified Design Builder (C+I) V2.0/csp-design-builder/01-conceptual-design-agent/skills/problem-diagnosis/`, then to a PR on `wiom-tech/wiom-builder-documents`, then to ROS.

---

# Stage DIAGNOSE — the interview (before Gate D)

## D0 · Before we start

*Added 2026-09-24 (proposed). Asked first, before template section 1, so the owner's own fix and the decision-maker are on the table before anything else.*

#### D0.1 — A fix in mind? · MUST · always · ACTIVE
**Ask:** "Before we start — do you already have a fix in mind? Say it in one line, or say 'no'. We'll treat it as one option and compare it with others; you won't have to invent the others."
- *Why we ask:* A fix the requester already holds quietly becomes the brief unless it is named at the start. Named, it becomes one direction in Phase B and has to earn its place.
- *Good answer:* The fix in one line, or "no fix in mind yet". Both are complete answers.
- *Push back when:* the answers in D1 only make sense if this fix exists. Go back to D1 once and ask what was seen, not what should be built.
- *Feeds:* DIAGNOSIS §0 (requested solution — a hypothesis) · concept §3 (must appear as a direction) · *Evidence:* product chain `agents.md` intake ("preserve the requester's words, including any proposed … fix"); IVR `objective_brief.md` §1 (contact framing rejected once named); charter interview P1.20 · *Origin:* Added 2026-09-24 (proposed)

#### D0.2 — Who decides, and may we test? · MUST · always · ACTIVE
**Ask:** "Who gives the final yes on this — one named person, not a team? And is this design-only for now, or may we test with real users?"
- *Why we ask:* The concept can only commit to changes someone can approve. Explore, test and implement are different permissions.
- *Good answer:* A named person and "design only", "pilot allowed with sign-off from X", or "may test".
- *Push back when:* the answer names a team rather than a person, or says "everyone agrees".
- *Feeds:* the confirmation authority (SKILL §4) · K3 approvals · concept §12 · *Evidence:* `agents.md` intake "Decision" row and "Explore, test, and implement are different permissions"; IVR `objective_brief.md` §8 ("Test, NOT authorised"); Satyam Gate 0 field 4.10 · *Origin:* Added 2026-09-24 (proposed)

## D1 · The issue itself

*Template §1. It must be a user's issue, not an internal team-efficiency issue.*
*Tip: focus on objective, measurable observations rather than interpretations or assumed causes.*

#### D1.1 — Observable symptoms · MUST · always · ACTIVE
**Ask:** "What observable symptoms indicate there's a problem?"
- *Why we ask:* Everything after this is built on what was actually seen. A symptom that is really an interpretation ("they're confused") sends the whole diagnosis after the wrong thing.
- *Good answer:* Something seen or counted, with a number or a count of instances where one exists. *Template example:* "User drop-off rate has increased from 15% to 35% at the onboarding stage."
- *Push back when:*
  - it is an interpretation or feeling ("CSPs don't understand X");
  - it is a cause ("because the button is hidden");
  - it is a solution ("we need a reminder");
  - it is an internal-team metric with no user behind it. Ask: *"Whose experience is worse because of this?"*
  - a number is given without its exact name and source, what it counts (who is in and out), and its window. Also ask whether anything changed in *how it is counted* around when it moved (evidence principles E1, E2, E5, E6 in `context/01-solution-context/15-Wiom-Evidence-Principles-WIP.md`).
- *Pre-fill:* insight-agent over tickets/VoC/funnel exports, if the owner points at them · *Feeds:* S1 [observable issue] · critic DC-D2 · *Origin:* Template v1606 §1 · fold 2026-09-24 (proposed)

#### D1.2 — When and where · MUST · always · ACTIVE
**Ask:** "When and where exactly does this problem occur?"
- *Why we ask:* The where locates the failing step in the journey. The when (since a release? always? only at month-end?) separates a changed thing from a long-standing one.
- *Good answer:* The step or moment in the user's journey, plus when it started or whether it always happened, plus where it is worse (device, city, cohort). *Template example:* "Started three weeks ago after our latest update; happens consistently across all device types but is worse on mobile." It also covers:
  - **what sets the moment off**: is the person already inside the task, or pulled in by a notification, a customer's call, someone at the door? How often does it happen to one person in a day?
  - **whether they are usually in the app when it happens**, and what is lost if they only find out at their next open (attention doctrine UAF v1.5 §5c);
  - **the existing flow and step**, named by its slug in `workflow-inventory.md`, and which versions of that flow are in or out (for example manual vs auto renewal).
- *Push back when:*
  - it names a screen but not the moment in the user's task;
  - "always" is asserted with no way of knowing;
  - a booking, install, service or pickup problem names only one person. Ask whose step in the customer → CSP → technician chain actually breaks. (IVR installs: completion was 91–98% once someone arrived, so the breaking step was arrival, not the install wizard.)
- *Pre-fill:* the flow slug, its states and its versions from `wiom-design-ux/workflow-inventory.md` — the owner confirms · *Feeds:* S1 [specific scenario] · design hand-off (workflow and state) · journey-agent · *Origin:* Template v1606 §1 · folds 2026-09-24 (proposed)

#### D1.3 — Trend · SHOULD · always · ACTIVE
**Ask:** "Has it worsened, improved, or stayed the same over time?"
- *Why we ask:* A recent change points at something that changed and might be undone. A flat, long-standing failure needs a structural fix.
- *Good answer:* A direction with the period it covers, and the source. Or: **"this is a need we have never served"**, in which case there is no before-number to invent. That makes the problem one of three types: a number that recently got worse (find what changed), something that has always been broken (a structural fix), or an unmet need (discovery, not a baseline).
- *Push back when:* a direction is given with no period or source, or a trend is invented for a need that was never served.
- *Feeds:* D3 ladder · concept §3 (a recent change suggests undoing something) · *Origin:* Template v1606 §1 · fold 2026-09-24 (proposed)

#### D1.4 — If solved · MUST · always · ACTIVE
**Ask:** "What would happen if this user's issue were solved? What's the functional or strategic goal you're chasing?"
- *Why we ask:* It names the prize, and it tests that the prize is the user's and not only ours.
- *Good answer:* What changes for the user, and what that is worth to Wiom, sized if possible. *Template example (business half only — pair it with the user half):* "We could improve conversion by 20%, representing about $120K in monthly revenue." A Wiom answer that passes: "The CSP knows when his money lands without calling anyone; payout-timing tickets halve."
- *Push back when:*
  - the goal is only an internal number, with no change for a user;
  - the goal is a feature shipped ("the pop-up is live").
- *Feeds:* D5 · S3 · *Origin:* Template v1606 §1

#### D1.5 — Your verdict on the cases · MUST · tickets · ACTIVE
**Ask:** "We sorted the cases behind this problem into: a real problem · people misreading something that works · not an issue · a feature request — and marked which are already being fixed elsewhere. Correct the ones marked 'unsure', skim a few from each group, and tell us if any group is wrong."
- *Why we ask:* The owner's own triage can overturn which sub-problems deserve a solution at all. In the September Understanding autopsy it did: 48 of 72 tickets were "not picking", and only 14 had any work.
- *Good answer:* Each case or cluster carries a verdict and a pick status (live · with product/tech · not yet picked · not picking).
- *Push back when:*
  - the owner rules per theme without looking at a single case;
  - "they are all real";
  - nobody can say which cases are already being fixed elsewhere.
- *Pre-fill (slow — start at intake):* insight-agent pre-sorts every case with a suggested verdict and a one-line reason — the owner corrects it, never starts from blank · *Feeds:* D1.1 · D2 · the scope in D6.1 · *Evidence:* memory `understanding-autopsy-sep.md` (the first autopsy treated payout-timing and stale metrics as design themes; the owner's per-ticket triage overturned it); `bug-ledger-ux-triage.md` (8 of 45 "not design") · *Origin:* Added 2026-09-24 (proposed)

## D2 · The user impact

*Template §2. Tip: use actual user quotes whenever possible, and distinguish between what users say and what you interpret.*

#### D2.1 — Which user · MUST · always · ACTIVE
**Ask:** "Who is the user getting impacted — Verma Parivar (the customer), Annu Bhaiya (the CSP), Rohit (the technician) or someone else?"
- *Why we ask:* It chooses the persona canon, the app, the copy register and the doctrines that bind the solution.
- *Good answer:* One primary user type, named. If several are involved, say who feels the problem and who has to act (D3.4 goes deeper). Two more parts where they apply:
  - **CSP:** who is actually holding the phone at that moment — the owner, the admin, or a technician on the owner's phone — and does that person use the CSP app at the moment the problem happens? Technicians cannot log into the CSP app.
  - **Customer:** is the person using the app also the one who books, pays, is home for the visit, and owns the house? If not, name the others.
- *Push back when:*
  - the answer is "everyone" or "all users";
  - it names a Wiom team rather than a user.
- *Note:* Wiom's canonical terms are Customer · CSP · Technician. "Rohit" is deprecated (Wiom-Operational-Terminology v0.2). Record the canonical term.
- *Feeds:* persona-brief audience · design-run scope rule · *Origin:* Template v1606 §2 · folds 2026-09-24 (proposed)

#### D2.2 — Which segment · MUST · always · ACTIVE
**Ask:** "Which specific user segment(s) are affected by this issue?"
- *Why we ask:* A problem that hits a slice of users hides inside averages. The segment decides where the root-cause ladder is run.
- *Good answer:* The segment defined by something known before the problem happens: tenure, city, role (CSP owner vs admin), plan, new vs returning. *Template example:* "New users under 30 years old are most affected (68% drop-off vs. 22% for other age groups)."
- *Push back when:*
  - the segment is defined by the outcome itself ("the users who dropped off");
  - no segment is given.
- *Feeds:* D3 per-segment ladders · persona-brief · *Origin:* Template v1606 §2

#### D2.3 — Share of the base · SHOULD · always · ACTIVE
**Ask:** "What percentage of your user base does this represent?"
- *Why we ask:* Size decides how much change is worth making, and whether a cheap fix for a small group beats a big one.
- *Good answer:* A share or count, with its source and window. *Template example:* "…representing 45% of our new user base."
- *Push back when:* the number has no source, or the share of what is unclear.
- *Pre-fill:* insight-agent, or the owner's dashboard · *Feeds:* S4 · D6.1 (sizing what is left out) · *Origin:* Template v1606 §2

#### D2.4 — In their own words · SHOULD · always · ACTIVE
**Ask:** "How do these users (each sub-segment) describe the problem in their own words?"
- *Why we ask:* The user's words show what they think is happening. That is often not what we think, and it is what the design must speak to.
- *Good answer:* Real quotes in the user's language, with where they came from (ticket, call, visit), kept apart from the owner's interpretation. Each quote is marked **heard first-hand** or **relayed** (via the owner, ops, a BDO or a ticket), because the persona docs record no first-hand technician voice and almost none for admins. Underline the words users use for *the thing* and *the action*. They go to language-agent, whose other sources (the glossary, Trends and shipped strings) carry no field voice. *Template example:* "The process takes too long and I'm not sure if I'm doing it right."
- *Push back when:*
  - a paraphrase is presented as a quote;
  - the "quote" is really the owner's summary.
  Ask where it was heard.
- *Pre-fill:* insight-agent over tickets and VoC · *Feeds:* persona-brief §4–§6 · language-agent (user's words for the thing) · *Origin:* Template v1606 §2 · folds 2026-09-24 (proposed)

#### D2.5 — Emotions, behaviours, workarounds · SHOULD · always · ACTIVE
**Ask:** "What emotions, behaviors, and workarounds does this trigger in them? Answer each for every sub user segment."
- *Why we ask:* Workarounds show what users do instead, which is often the design brief in disguise. Emotions show what the design must calm.
- *Good answer:* One row per segment, with emotions, observed behaviours, and what they do instead (including doing nothing). *Template example:* "Emotions: frustration and confusion. Behaviors: multiple restart attempts before abandoning." **When money, paid days, credits or payouts are involved**, also say what the user loses today, and whether anyone actually decided they should lose it (Customer OS: value must never disappear without a decision). If the answer skips this, ask it in the section's one follow-up; it is not a push-back on its own.
- *Push back when:*
  - it gives emotions only, with no behaviour;
  - D2.2 named several segments, and this gives one generic row for all of them.
- *Feeds:* persona-brief §5 fears · journey escape paths · *Origin:* Template v1606 §2 · fold 2026-09-24 (proposed)

## D3 · Root cause exploration

*Template §3. Do this for each sub-segment (the top one or two in full; see SKILL §5).*
*Template tips:*
1. *At each level, write down two competing causes, and identify which is more likely and why.*
2. *Look for systemic causes rather than blaming individuals or teams or lack of solutions. Focus on process breakdowns rather than personal failures.*
3. *Stop when the root cause is beyond your control.*

#### D3.1 — The why-ladder · MUST · always · ACTIVE
**Ask:** "Why do you believe this problem occurred — why did the user face the problem? And why did that happen? Keep going, up to five levels, for each sub-segment. At each level, give me two competing causes and tell me which is more likely, and why."
- *Why we ask:* The first answer to "why" is usually a restated symptom. Each level down gets closer to something a change can remove. Two causes per level stop us marrying the first idea.
- *Good answer:* The diagnosis-format ladder table for each segment. It shows two competing causes per level, the more likely one and why, and ends where the cause is **beyond our control** (template tip 3). A ladder may also **pause where the evidence runs out**, which is a bank addition, not a template stop rule: it is recorded as PAUSED, with a §U entry and the test that would let it continue.
- *Push back when:*
  - one cause per level (ask: "What else could produce this same pattern?");
  - a cause is a person or team to blame (tip 2) — ask what in the process let it happen;
  - a level ends in "there is no feature for X" or "lack of a solution" (tip 2), which is a smuggled solution — ask what the user can't do, not what we haven't built;
  - the "root cause" just restates the symptom (ask: "If this vanished tomorrow, would the symptom go away?");
  - the symptom is an **absence** (people not calling, recharging, accepting, responding) and no competing cause considers that they **do it outside the app** (own phone, cash, face to face) or that the reporting path is broken (evidence principle E4: silence is a reading, or a broken pipe);
  - a cause points at a person's behaviour and nobody has asked **who pays or gets blamed** when it goes wrong, and **whether they can control it** (CSP OS P4: risk follows control).
- *Before stopping,* classify the root cause. Is the user missing **a rule they need to learn once**, making **a slip that recurs on individual jobs**, or facing **a situation that stays true for days**? (UAF v1.5 §4 lifetime classes: each is handled completely differently.) **For a customer**, also tag it with the one access barrier it creates — Risk, Commitment, Outflow or Effort — and say whether the customer is new, returning or existing (`customer-adoption-doctrine.md` §1, §4).
- *Feeds:* S1 [core reason] + [upstream breakdown] · Phase B traceability · attention-agent (lifetime class) · critic DC-D5 · *Origin:* Template v1606 §3 · folds 2026-09-24 (proposed)

#### D3.2 — Evidence for each cause · MUST · always · ACTIVE
**Ask:** "What hard evidence or data supports each possible cause?"
- *Why we ask:* A cause without evidence is a hypothesis. It can still drive a solution, but only if everyone knows it is one and knows how it will be tested.
- *Good answer:* Per cause, the evidence and its class (SAW / DATA / REPORTED / BELIEF), with counts. If the chosen root cause rests only on BELIEF, it is labelled a hypothesis, and D3.3 plus the Reframe's "validate by" name the test.
- *Push back when:*
  - evidence is "everyone knows", with no instance;
  - the evidence supports a different cause than the one chosen;
  - a number has no source.
- *Pre-fill:* insight-agent (tickets, funnels) · code-truth-agent (what the app actually does) · the owner's own runs of `/wiom-rca` · *Feeds:* S4 · critic DC-D6 · *Origin:* Template v1606 §3 tip 1

#### D3.3 — What would disprove it · MUST · always · ACTIVE
**Ask:** "What would you need to disprove your current belief?" *(Asked for the final root cause; per level only where it is cheap.)*
- *Why we ask:* A belief that nothing could disprove is not a diagnosis. The answer becomes the Reframe's "we can validate this by", and often the first thing to test.
- *Good answer:* A concrete observation or test whose result would change the owner's mind, and where to look for it.
- *Push back when:* "nothing would", or it restates the belief ("if the data showed it wasn't the cause").
- *Feeds:* S1 [validate by] · concept §8 leading signal · *Origin:* Template v1606 §3 tip 1

#### D3.4 — Whose behaviour has to change · MUST · actor-choice · ACTIVE
**Ask:** "Who has to do something differently for this to get better — and is that the same person who feels the problem? When they make that choice today: what do they see, what makes their current choice sensible to them (money, a score, a penalty, or just effort), who can change that rule, and when do they — or anyone who could fix it — find out it went wrong? 'Don't know' is fine for any part."
- *Why we ask:* Many Wiom problems show up on one person but break at someone else's step. When the person who must act, and what they are paid or scored on, go unnamed, concepts fall back on reminders and training that change nothing. They can also push work at someone Wiom may not push: technicians are pull-only, and only their CSP may push them.
- *Good answer:* "The technician must reach the door on the promised day. He sees a 9am count, is paid per install by the CSP, learns nothing if he misses. The CSP sees no-shows only via complaints. Delay Count penalises maintenance; owned by X."
- *Push back when:*
  - "they need to be reminded / trained";
  - "they don't understand", without checking what the rules pay for;
  - blame on character;
  - a rule with no owner;
  - the signal is already visible to them, yet more information is being proposed.
- *Feeds:* concept §3 mechanism · §4 per-actor steps · attention/comms lanes (who may be reached) · *Evidence:* Satyam Gate 0 field 4b and Gate 1 C1; charter interview P3.4 (CK56, CK64); `10-Wiom-Systems-Thinking.md` §4 Rules and Information flows; `INSIGHT_RELIABILITY_VS_SPEED.md` F4 (BUG-56); Technician Positioning v1.2 (pull-only) · *Origin:* Added 2026-09-24 (proposed)

#### D3.5 — Who fixes it by hand today · SHOULD · stuck · ACTIVE
**Ask:** "Today, when this goes wrong or nobody acts, what actually ends up fixing it — an ops or support call, the CSP chasing a technician, a WhatsApp follow-up, the customer complaining, a special exception, or nothing? We'll draft this from tickets and call logs; you correct it and say whether a fix would still need that person."
- *Why we ask:* Repeated manual effort shows exactly where the system fails to correct itself. The right concept often formalises the path that already works. And a reminder ladder is worthless if its last step reaches nobody who can change the outcome.
- *Good answer:* The real paths with rough shares, who can change the outcome, and whether it is recorded: "About 60% fixed when zonal ops calls the partner after 2 days (logged in a sheet, not the task), 30% when the customer calls support, 10% never."
- *Push back when:*
  - "ops will handle it" or "the call centre will explain" is offered as part of the fix;
  - exceptions for named CSPs or customers;
  - "nobody, it just fails", without checking the records.
- *Pre-fill:* insight-agent over tickets, portal threads and call notes · *Feeds:* concept §3 (formalise vs automate) · escalation doctrine gate · *Evidence:* `ESCALATION_S0_MEASUREMENT_BRIEF.md` Q3 ("What actually resolves stuck tasks today?"); `ESCALATION_POLICY_SPEC_v0.2_DRAFT.md` §1 (dial-out as the "forbidden imposter"); `12-Wiom-CSP-OS-Principles-WIP.md` §1, §3 · *Origin:* Added 2026-09-24 (proposed)

#### D3.6 — What Wiom's system knows for sure · MUST · state-claim · ACTIVE
**Ask:** "We've listed the facts this problem depends on (for example: technician arrived, customer called, money released, task late) and marked where each comes from: Wiom's server · only the app screen · outside Wiom (partner portal, cash, a phone call, another app) · not recorded at all. Anything wrong or missing? Which of them are ever missing or late, and how often?"
- *Why we ask:* A solution can only show or promise what Wiom's system actually records. Every banner, push or card must trace to a state the server owns; the app may not decide event truth. The renewal run drafted a "money is safe" reassurance for a renewal that happens on a third-party portal, and it had to be struck at the values gate.
- *Good answer:* Each fact marked with its source: "Arrival: not recorded for delegated tasks. Customer call: IVR logs not joined to the task. Money released: yes, in the release response." Plus which facts are sometimes missing or late, and how often. *What the user may be told then is decided in Phase B (concept check K2), not here.*
- *Push back when:*
  - "the app shows it" or "the app can work it out";
  - "the technician marks it", unchecked;
  - a status is assumed to exist;
  - an analytics event is used as a trigger;
  - the fallback reveals more than the normal path.
- *Pre-fill (slow — start at intake):* code-truth-agent (what the app and API actually carry) + `workflow-inventory.md` state owners (S)/(C) · *Feeds:* concept §4, §5.3 · journey §7 renderer notes · *Evidence:* UAF v1.5 §18 ("never let the client decide event truth"); `Banner_System_Spec_v1_1_LOCKED.md` §2; `03-Wiom-Platform-Overview.md` §7; renewal `CODE_TRUTH_REPORT.md`; `csp-app-arrival-plan.md` CH-3 (may say "अभी शुरू नहीं किया", never "नहीं पहुँचे") · *Origin:* Added 2026-09-24 (proposed)

## D4 · Problem reframing: question your assumptions

*Template §4. Tip: have someone from a different department read your reframed problem statement and see if it makes sense to them.*

#### D4.1 — To an outsider · SHOULD · always · ACTIVE
**Ask:** "How would you explain this to someone completely outside your team or industry?"
- *Why we ask:* If it can't be said without Wiom vocabulary, the understanding is borrowed from the vocabulary.
- *Good answer:* Two or three sentences a relative could follow.
- *Push back when:* it relies on internal terms, metric names or acronyms.
- *Feeds:* S1 wording · concept §1 · *Origin:* Template v1606 §4

#### D4.2 — Assumptions · MUST · always · ACTIVE
**Ask:** "What assumptions might you be making (about the user, behavior, incentives, systems)?"
- *Why we ask:* Every diagnosis rests on some. Named ones can be tested; unnamed ones become the design's blind spot.
- *Good answer:* At least one assumption per category that applies (user · behaviour · incentives · systems), each with how you'd check it. Also name:
  - **limits you are treating as fixed**, and whether each is a real rule or just how it has always been done;
  - **company decisions not yet made** that this depends on (for example reliability vs install speed, an open doctrine thread), with who decides, and whether to wait or proceed on a labelled guess.
- *Push back when:* "none", or only assumptions about other teams.
- *Feeds:* §U register · concept §9 · *Origin:* Template v1606 §4 · folds 2026-09-24 (proposed)

#### D4.3 — The 10x simpler framing · SHOULD · always · ACTIVE
**Ask:** "What might be the 10x simpler or radically different framing of this issue?"
- *Why we ask:* It gives Phase B its simplest direction, which the concept must consider. Sometimes it is the right one.
- *Good answer:* A genuinely different framing of the problem, not a smaller version of the same fix.
- *Push back when:* the answer is a solution ("just send an SMS") rather than a framing. Ask what the problem would look like if that were true.
- *Feeds:* concept §3 simplest direction · *Origin:* Template v1606 §4

#### D4.4 — Outside read · CAN · always · ACTIVE
**Ask** *(at the gate — in the Gate D turn, with the summary blocks; no reframe exists earlier)*: "Before you confirm: could someone from a different department read this reframe? Did it make sense to them?"
- *Why we ask:* It is the template's own test of a reframe.
- *Good answer:* Who read it and what they said, or "not yet".
- *Push back when:* never — this is optional.
- *Feeds:* S4 · *Origin:* Template v1606 §4 tip — question wording added; asked at the gate

> **Synthesis — Problem Reframe Summary (S1), not a question.** Once D1–D3 and D4.1–D4.3 are answered, draft it in the template's structure; it is shown in the Gate D turn, where corrections are taken. The decider (D0.2) confirms it at Gate D.
> "**[USER]** is trying to **[achieve X]**, but is struggling because **[observable issue]**. We believe the root cause is **[this core reason]**, which occurs due to **[upstream breakdown]**. This creates **[emotional/behavioral impact]**, and shows up most when **[specific scenario]**. We can validate this by **[test or observation]**."

## D5 · Desired outcome: define what success looks like

*Template §5. JTBD is the user's goal, not the implementation.*

#### D5.1 — If the reframed problem is resolved · SHOULD · always · ACTIVE
**Ask:** "What are you hoping to achieve if this problem (reframed as above) is resolved?"
- *Why we ask:* It checks the reframe still points at the prize from D1.4. Reframes sometimes move the goal quietly.
- *Good answer:* The user outcome and the business outcome, in a sentence each.
- *Push back when:* it differs from D1.4 with no reason given.
- *Feeds:* S3 · *Origin:* Template v1606 §5

#### D5.2 — If the RCA is right and the original issue eases · SHOULD · always · ACTIVE
**Ask:** "What are you hoping to achieve if your RCA is correct and the issue where you started is resolved (to some extent)?"
- *Why we ask:* It connects the root cause back to the original symptom. If fixing the cause wouldn't move the symptom, the ladder is wrong.
- *Good answer:* How much the D1.1 symptom should move, and in which direction.
- *Push back when:* the answer can't connect the root cause back to D1.1.
- *Feeds:* S3 · concept §8 · *Origin:* Template v1606 §5

#### D5.3 — Job-To-Be-Done · MUST · always · ACTIVE
**Ask:** "What is the functional, emotional and social Job-To-Be-Done? Say each as: When I [situation], I want to [desired action or outcome], so I can [benefit or goal]."
- *Why we ask:* The JTBD is what the solution must serve, and it must be free of any solution so that every direction in Phase B can be judged against it.
- *Good answer:* A functional JTBD in the structure, plus emotional and social ones (or the reason one doesn't apply). The emotional and social ones are marked *pending vetting by Divi's team*. *Template example — Problem + Root Cause:* "Partners drop off within 5 days **because** they are confused about how to recharge and onboard users." → *JTBD (goal, not solution):* "I want to be confident in doing my first 3 recharges, so I don't feel lost or embarrassed in front of customers." In this bank's full structure, add the situation: "**When I** am doing my first recharges in front of a customer, …"
- *Push back when:*
  - the JTBD names a feature or surface ("I want a notification so that…");
  - it is Wiom's goal in the user's mouth ("I want to recharge on time so Wiom's revenue…");
  - the situation is missing.
- *Feeds:* S2 · Phase B traceability · critic DC-D8 · *Origin:* Template v1606 §5

#### D5.4 — Impact metric · MUST · always · ACTIVE
**Ask:** "How will you know it's solved (JTBD)? What's the impact metric?"
- *Why we ask:* Without a number agreed now, success gets defined after launch by whatever moved.
- *Good answer:* One metric that counts an outcome the user gets (not an activity we did), with its definition and baseline — or UNKNOWN baseline with who will pull it. Say **whether it is recorded today**, where, and its last value. Only 24 of 65 workflows are instrumented (`workflow-inventory.md`).
- *Push back when:*
  - the metric counts our activity ("screens shipped", "pushes sent");
  - it cannot be tied to the JTBD;
  - it has no definition;
  - it is really a number someone is pushing the owner on (installs, opt-ins, revenue this month) and chasing it could push users into a choice they regret or hurt their first recharge. Ask which number they are actually judged on (Customer adoption doctrine 8: experience before revenue).
- *Pre-fill:* `workflow-inventory.md` funnel column + code-truth-agent (is it recorded, does the event fire) · insight-agent or the owner's dashboard (its last value) · *Feeds:* S3 · concept §8 · measurement-agent · *Origin:* Template v1606 §5 · folds 2026-09-24 (proposed)

#### D5.5 — Benchmarks · SHOULD · always · ACTIVE
**Ask:** "Define the benchmark for this JTBD's success using the Industry Best, an Aspirational Target, and the Top Quartile of Past Wiom Performance."
- *Why we ask:* Three reference points stop the target being picked from the air, and show how ambitious it is.
- *Good answer:* A value (or UNKNOWN with a plan) for each of the three, with its source.
- *Push back when:* one number is offered as all three, or no source is given.
- *Pre-fill:* insight-agent for past Wiom top quartile · *Feeds:* S3 · *Origin:* Template v1606 §5

#### D5.6 — Which benchmark, and why · SHOULD · always · ACTIVE
**Ask:** "Which one will you use, and why? (recommendation)"
- *Why we ask:* The choice sets the target, and the reason tells us whether it is a promise or a stretch.
- *Good answer:* One benchmark chosen, with the reason it fits this problem and this team.
- *Push back when:* the choice has no reason.
- *Feeds:* S3 · concept §8 · *Origin:* Template v1606 §5

> **Synthesis — JTBD statement (S2) and Success (S3), not questions.** Draft S2 after D5 and S3 after D6 (it includes the D6.5 guardrails), in the diagnosis-format structure. Read them back and take corrections. The decider (D0.2) confirms them at Gate D.

## D6 · Scope, limits and guardrails

*Added 2026-09-24 (proposed). Asked after the desired outcome, so the edges are drawn around a problem we already understand.*

#### D6.1 — What's in, what's out · MUST · always · ACTIVE
**Ask:** "What does this cover, and what is it deliberately leaving out? App(s): ___ · Journey stretch: from ___ to ___ · Which users: ___ · Left out, one line each on why: ___. (We'll estimate how big each left-out part is; if one is bigger than what we're fixing, we'll check with you before going on.)"
- *Why we ask:* If scope moves after a solution is written, the work is redone. The call-first nudge was built as one 2-hour pop-up on 9 Sep and re-asked as a whole install-day system on 16 Sep. Exclusions also decide which lanes run: the copy lane covers only the CSP app plus customer-read surfaces inside partner apps.
- *Good answer:* "In: CSP app, from booking reaching the partner to technician assigned, 99 IVR CSPs. Out: pre-assignment timeouts (~939/month, owned by Allocation), non-IVR CSPs, customer app, auto-renewal (separate run)."
- *Push back when:*
  - "whatever fixes it" or "everything";
  - no app named;
  - an exclusion with no reason;
  - the excluded part is bigger than the included one and unowned;
  - everything is "phase 2" with no owner.
- *Pre-fill:* insight-agent sizes the left-out parts after the owner draws the line · *Feeds:* concept §7 non-goals · design-run scope rule · journey-agent bounds · *Evidence:* IVR `objective_brief.md` §3 (939/month excluded vs 561 in scope, never settled — `solution_spec.md` §6 O5); memory `call-first-nudge.md`; `ivr-install-arrival-plan.md` ("scope locked to CSP app only"); `agents.md` intake "Scope" · *Origin:* Added 2026-09-24 (proposed)

#### D6.2 — Would perfect screens fix it? · MUST · always · ACTIVE
**Ask:** "Imagine every screen and every word in the app were perfect. Would this problem still happen — yes, partly, or no? Here's what we think sits outside the app, each with a suggested owner: [pre-filled list]. Fix anything we got wrong. 'Don't know who owns it yet' is fine for now."
- *Why we ask:* It decides whether a design run should happen at all, and which causes sit with other teams. 38% of September's Understanding tickets closed "not a bug / by design". The call-first nudge was blocked by a call gate nobody in design owned.
- *Good answer:* Yes / partly / no, then each outside part with who owns it: "Partly — the call button stays off until the slot is confirmed, which is a backend rule owned by product/backend; the rest happens in the app."
- *Push back when:*
  - "users are confused, so better UI", with no check of whether the app does the wrong thing;
  - "it's all in the app" for a handoff, money, allocation or field problem;
  - owners named only as "tech" or "ops".
- *Pre-fill:* the operator drafts the outside-the-app list from D3, with code-truth-agent where the app's behaviour is in question · *Feeds:* `DX-NOT-DESIGN` · concept §3 non-app direction · K4 · *Evidence:* memory `understanding-autopsy-sep.md` (T9 process/not-design; 27 of 72 by design); `bug-ledger-ux-triage.md` (8 not design, 5 outside the app); `call-first-nudge.md` ("opening this gate is the blocker for the whole nudge"); `03-Wiom-Platform-Overview.md` §1, §5 · *Origin:* Added 2026-09-24 (proposed)

#### D6.3 — Already tried, built or removed · MUST · always · ACTIVE
**Ask:** "We checked the code, past design runs and campaign notes. Here is what has already been tried, built, switched off or removed for this — with dates and what happened to the number afterwards: [pre-filled list, each marked confirmed or unconfirmed]. Anything wrong or missing? Which of these decisions must the new solution NOT undo? And is anything else running on the same users right now?"
- *Why we ask:* A concept that reinvents a deleted screen reopens a settled decision without knowing it. One that leans on a dormant feature builds on a skeleton. Overlapping changes on the same users make the result unreadable.
- *Good answer:* A dated list with source and result: "CommissionReleasedScreen removed 14 Apr (only added a tap). Auto-reassign on timeout removed 3 Aug by product — don't bring back. Round-1 video converted 26%; the leak was the 45s gate." For a genuinely new surface: "checked — nothing found", confirmed.
- *Push back when:*
  - "nothing tried, it's new" with no check;
  - "it didn't work", without what moved;
  - a feature called "existing" from docs or Figma only;
  - a removal named with no reason or decider.
- *Pre-fill (slow — start at intake):* code-truth-agent (dormant, deleted and switched-off code) + insight-agent (campaign results) + past run directories · *Feeds:* concept §3 (don't repeat a failed mechanism) · §11 · *Evidence:* renewal `CODE_TRUTH_REPORT.md` (CommissionReleasedScreen deleted 2026-04-14; portal link dormant); IVR `solution_spec.md` §3 (auto-reroute removed 2026-08-03); memory `bonus-seva-round2.md`; `csp-escalation-plan.md` (escalation skeleton built but unwired) · *Origin:* Added 2026-09-24 (proposed)

#### D6.4 — Delivery limits · SHOULD · always · ACTIVE
**Ask:** "Two limits before we design. (1) Can we get backend help for this — who, and roughly when? (2) Does it need to go live without an app update, or can it wait for the next release? If you don't know, we'll assume no new backend work and the next app release."
- *Why we ask:* The CSP app renders what the server sends. In the renewal run, four backend asks surfaced only at the spec stage, after the design was built on them. These limits bound which directions Phase B may recommend. What each channel can carry is checked later, in K4.
- *Good answer:* "No app release before 20 Oct, so only server-side or ops changes are possible this month; Ravi's team can add one field in sprint N." Or "exploration only".
- *Push back when:*
  - "backend will handle it", with no owner or timeline;
  - a field assumed to exist from a doc, mock or Figma.
- *Feeds:* concept §3 effort column · K4 · *Evidence:* renewal `DESIGN_RUN_PLAN.md` rows 65–68 (SA-ENDPOINT-NEEDED-1..4, routed only at gate item 13); `CT_INAPP_PLAN.md` §3 (Home-only allowlist); memory `call-first-nudge.md` (6 backend asks, no owner) · *Origin:* Added 2026-09-24 (proposed)

#### D6.5 — What must not get worse · MUST · always · ACTIVE
**Ask:** "While we fix this, what must NOT get worse — for the customer, the CSP, the technician or Wiom? Pick one to three (we've listed likely ones from past work; tick, edit or add). And is there anything you'd refuse to trade away even if the main number went up?"
- *Why we ask:* The template defines success but never harm. A fix tuned to one number can move the failure somewhere else or shift work onto partners. Guardrails named now rule out options before they're drawn, and give measurement and QA something concrete to check.
- *Good answer:* One to three counter-measures plus the non-numeric lines: "Batch time +30s max; support calls on this topic must not rise; no extra CSP calls; customer numbers stay masked; no ranking shown." Numeric stop-lines are proposed later by measurement-agent (after the journey exists) and confirmed by the decider (D0.2) then.
- *Push back when:*
  - "nothing should get worse";
  - the target metric restated as a guardrail;
  - every limit protects the business and none protects the CSP, technician or customer.
- *Feeds:* S3 · concept §8 · measurement-agent · design-qa · *Evidence:* renewal `MEASUREMENT_SPEC.md` §1 S4 ("≤ baseline + 30s"); IVR `objective_brief.md` §4 (cancellations must not rise; numbers masked); charter interview P2.5, P2.12; `objective_agent_instructions.md` §4 · *Origin:* Added 2026-09-24 (proposed)

#### D6.6 — Deadline and decider · SHOULD · always · ACTIVE
**Ask:** "By when does this need to be live, and what's driving that date? Who will decide whether to keep, change or roll it back, and roughly when?"
- *Why we ask:* The deadline decides whether a settings change or a new capability is realistic. A named decider and date stop results being read too early or never. How long outcomes take to settle is analysis, not a guess — the concept proposes it.
- *Good answer:* "Live before the Diwali peak, by 15 Oct. Ashish decides keep/tune/roll back at day 14."
- *Push back when:* "ASAP", or a date with no reason; no decider.
- *Feeds:* concept §8 read date · §3 effort · *Evidence:* IVR `objective_brief.md` §11 (maturity guessed at 2–4 weeks vs measured 3–5 days — would have delayed every readout ~5×); renewal `MEASUREMENT_SPEC.md` §1; `agents.md` intake "horizon, urgency" · *Origin:* Added 2026-09-24 (proposed)

#### D6.7 — Hidden rules and who must not see · MUST · visibility · ACTIVE
**Ask:** "Here's who we think must NOT see or act on this, and why: [pre-filled — e.g. admin: no withdraw button; technician: no earnings or scores; CSP: the customer's number stays masked]. And here are the rules that decide who is affected or when, which must never show on screen: [pre-filled — e.g. a 2-hour window, a reliability score, self vs delegated]. Confirm, correct, or add anything specific to this problem."
- *Why we ask:* Several of Wiom's most expensive design reversals were about leaving something out: the reliability chip was refused, the 2-hour window must never be shown, admins get absent controls rather than disabled ones.
- *Good answer:* People and the thing kept from each, with the reason, plus the hidden rules: "Admin: no withdraw. The CSP never sees the 2-hour window or reliability — targeting only. Customer number: masked call only."
- *Push back when:*
  - "no restrictions" on money, performance, targeting or another person's details;
  - restrictions described as "disabled" rather than absent;
  - "show them the deadline so they hurry".
- *Pre-fill:* persona docs (`csp-personas.md` conflict table, `technician-personas.md`) + code-truth-agent · *Feeds:* concept §7 · journey · hierarchy · copy · *Evidence:* `csp-personas.md` ("never show Vikas a dead control"); memory `ivr-install-arrival-plan.md` (self/delegate an invisible targeting key; reliability chip refused); `call-first-nudge.md` ruling 1 (never tell the CSP about the 2-hour window) · *Origin:* Added 2026-09-24 (proposed)

#### D6.8 — Handoffs to another app or team · SHOULD · multi-actor · ACTIVE
**Ask:** "Does another app or team own a step in this today — the customer app, the technician app, ops? We've drafted what reaches them now, by when, and what happens when it doesn't. Please correct it, and tell us who owns the other side, and whether changing their side is in scope."
- *Why we ask:* Wiom's cross-actor workflows stop at the repo boundary. A design written against one app can miss that the other half is unbuilt or owned by another team. Rules belong on the handoff: what must arrive, by when, and what happens when it doesn't.
- *Good answer:* "Today the CSP proposes a slot and the customer app shows it within a few minutes; if the customer never confirms, nothing happens and nobody is told. Customer app owned by <team>; their side is out of scope."
- *Push back when:*
  - the other side is assumed to "already handle it";
  - nobody owns the other app;
  - the doesn't-arrive case is missing.
- *Pre-fill:* `workflow-inventory.md` §8 F9/F13/F14 + code-truth-agent · *Feeds:* concept §4, §5.3, §12 · journey · *Evidence:* `workflow-inventory.md` §8 F9 ("rules should be written about the HANDOFF CONTRACT"), F13 (customer client hard-codes a slot date) · *Origin:* Added 2026-09-24 (proposed)

#### D6.9 — When they're stuck, who can fix it · MUST · irreversible · ACTIVE
**Ask:** "If this goes wrong and the user is stuck — especially with money — which team or person can actually change the outcome, and what can they change (reverse, re-trigger, refund)? How does the user reach them today? We've checked whether that route works. If nobody can fix it, just say so."
- *Why we ask:* Every money-related failure must reach a human path, and "मदद मिलेगी?" must always have an answer. In the renewal run the help destination had no owner until the last lock item, and the support module it pointed at turned out to be dial-only.
- *Good answer:* "Partner support line, dial-out only, 9–7; can re-trigger a failed batch." Or "Nobody can fix a failed release today — manual ops ticket."
- *Push back when:*
  - "support", with no idea what support can do;
  - a team with no power over the outcome;
  - a route that exists only as a TODO or a plan;
  - "add a help button" with no destination.
- *Pre-fill (slow — start at intake):* code-truth-agent (which help routes the app actually has) · *Feeds:* journey R3 (no dead ends) · concept §4 · *Evidence:* renewal `DESIGN_RUN_PLAN.md` rows 24 J-ESCALATION-TARGET, 29 AT-GAP-2, 136 CT-BUILD-3 (SupportHomeScreen single ACTION_DIAL); `journey-agent.md` R3; `wiom-design-ux` trust table · *Origin:* Added 2026-09-24 (proposed)

---

# Stage CONCEPT — checks run during Phase B (before Gate C)

## K · Concept checks — asked during Phase B, before Gate C

*Added 2026-09-24 (proposed). **Stage: CONCEPT.** These are not interview questions. They can only be answered once a draft concept exists, and asking them earlier would be solution-shaped (SKILL R1).*

*How they run:*
1. The operator runs each applicable check against the **draft** concept and pre-fills the result.
2. The results go into `SOLUTION_CONCEPT.md` §K.
3. The decider is asked **only the decisions**, before the CONCEPT critique runs (SKILL §7 step 6: one at a time where a decision can change the direction, up to three routine ones per turn).

*A check with nothing to decide is shown as a line ("checked: none found") and asks nothing.*

#### K1 — Settled decisions it would cross · MUST · always · ACTIVE
**Check, then ask on hits:** "We checked the recommended direction against things Wiom has already decided never to do. It touches: [list, or 'none found']. For each: do we design around it, or do you want to take a case to [its owner] — and what has changed since it was decided?"
- *Why:* When a proposal breaks a doctrine, the proposal changes, not the doctrine. Crossings caught late cost whole passes: a false transfer promise and a confetti overlay were caught only at stages 8–9 of the renewal run, and the reliability chip was refused.
- *Check against:* `customer-adoption-doctrine.md` §2 and §7 (price integrity, recharge doctrine, operational honesty, the no-pressure list); `02-Wiom-Strategic-Tradeoffs.md`; `12-Wiom-CSP-OS-Principles-WIP.md` §8 settled questions; `00-Wiom-Company-Context.md` §5; Technician Positioning v1.2; the attention doctrines.
- *Push back when:* the crossing is shrunk ("just a pilot", "only 20%", "only for good CSPs"), or a reopening has no "what changed" and no owner.
- *Feeds:* concept §3 doctrine-fit column · `DX-DOCTRINE` · *Evidence:* renewal `DESIGN_RUN_PLAN.md` (false transfer promise and ConfettiOverlay caught only at stages 8–9); memory `ivr-install-arrival-plan.md` (reliability chip refused); `02-Wiom-Strategic-Tradeoffs.md` intro ("take that to a person rather than settling it in a document") · *Origin:* Added 2026-09-24 (proposed)

#### K2 — Facts and promises it states · MUST · promise · ACTIVE
**Check, then ask:** "The concept tells the user these facts or promises: [list — amounts, times, refunds, rules, 'don't worry' lines]. For each, we've marked whether it is true every time today and where it is officially written. Confirm, or name the ops/finance person who can. Anything not true every time will not be said. Where a fact the concept relies on can be missing or late (D3.6), what may the user be told then?"
- *Why:* Under Promise Integrity (locked), a promise may appear only if it is already true in operations. The ₹750 offer's credit time was unconfirmed; the renewal "money is safe" line was false.
- *Push back when:* "usually" or "should be" is treated as guaranteed; an SLA is quoted from policy rather than performance; money timing has no owner; two sources disagree and neither is picked.
- *Feeds:* concept §4, §9 · copy-agent · wioms-way · *Evidence:* `customer-adoption-doctrine.md` doctrine 4; memory `csp-750-offer-faq.md`; renewal `DESIGN_RUN_PLAN.md` row 108 W-13 · *Origin:* Added 2026-09-24 (proposed)

#### K3 — Who approves each change · MUST · always · ACTIVE
**Check, then ask:** "The recommended direction pulls these kinds of change: [ ] screens and words · [ ] timing and reminders · [ ] what information is shown · [ ] rules or payouts · [ ] ops process · [ ] backend · [ ] another app. [Name from D0.2] can approve: ___. For the rest, who owns them, and must they agree before we design?"
- *Why:* A concept that commits to a change nobody in the room can approve stalls after design. Anything outside the decider's reach is marked "needs another owner", not quietly designed in.
- *Push back when:* "everything is open"; "only UI" while the root cause sits in backend, ops or money.
- *Feeds:* concept §10, §12 · *Evidence:* `agents.md` intake "Decision"; IVR `solution_spec.md` §4 S3 (allocation handed to its owner); `11-Wiom-Customer-OS-Principles-WIP.md` §4 ("reach for the setting first") · *Origin:* Added 2026-09-24 (proposed)

#### K4 — What it needs from other teams and channels · SHOULD · always · ACTIVE
**Check, then show:** "To work, the concept needs: [new backend fields or statuses · other-app handoffs · channels (push, bell, SMS/WhatsApp, deep links, help routes) — each marked 'works today' or 'not live']. Anything here you can't get? If a channel isn't live, may we ship without it, or does the concept wait?"
- *Why:* Several channels the pipeline likes to lean on are not live: the bell is debug-only, pushes to logged-out partners are dropped, some external links land on Home, and the help surface is dial-only. CleverTap in-apps are Home-only, so anything placed elsewhere must ship native.
- *Push back when:* "backend will add it" with no owner; a channel assumed live from a doc or mock; the concept relies on a not-live channel and nobody has decided whether to wait.
- *Pre-fill:* code-truth-agent · D6.4 · D6.8 · *Feeds:* concept §12 · spec-author (SA-ENDPOINT-NEEDED) · *Evidence:* renewal `DESIGN_RUN_PLAN.md` rows 32 AT-NOTE-2 (bell debug-only), 134–136; memory `call-first-nudge.md` · *Origin:* Added 2026-09-24 (proposed)

#### K5 — Who else it reaches · SHOULD · always · ACTIVE
**Check, then ask:** "Besides the main user, who will see or receive something from this concept — a customer reading the CSP's screen, family on WhatsApp, a forwarded screenshot, a lock screen? And when it ships, who else will it land on (support, field ops, CSP owners, technicians, a backend team), and who would be surprised if nobody told them?"
- *Why:* A second reader changes tone, trust markers, what may be printed, and which copy register owns the strings (CSP vs CUSTOMER). A change that surprises support comes back as tickets and workarounds.
- *Push back when:* "only the CSP sees it" for anything shared, forwarded or shown to a customer in person; "nobody else is affected" when support or ops handle the same topic today.
- *Feeds:* concept §4, §12 · copy-agent audience labels · *Evidence:* renewal `DESIGN_RUN_PLAN.md` row 4 P-SEGMENT (customer as co-audience), CM-STRINGS; `copy-agent.md` R22; charter interview P4.11 (CK72) · *Origin:* Added 2026-09-24 (proposed)

#### K6 — The CSP's week · SHOULD · csp-effort · ACTIVE
**Check, then ask:** "For a CSP, here is what this concept changes in a normal week: money coming in, money spent first, time or steps, things to keep track of: [pre-filled]. After the change, is working with Wiom still clearly better than running their own cable business?"
- *Why:* On the CSP side, the tests are met or missed, not traded off. Taking part must beat the CSP's real alternative, and it is judged by the week.
- *Push back when:* the week gets heavier (more steps, money spent first, more to track) with no offsetting gain named; "it's only one more tap" for something repeated many times a day.
- *Feeds:* concept §9 risks · *Evidence:* `12-Wiom-CSP-OS-Principles-WIP.md` §2 gate test 3, §3 ("judge by the week") · *Origin:* Added 2026-09-24 (proposed)

#### K7 — Switching it off, and piloting · SHOULD · live-change · ACTIVE
**Check, then ask:** "If this turns out wrong after launch, here's how it would be switched off: [pre-filled — flag, server string, release]. May we try it with a small group first? What must stay unchanged for everyone else?"
- *Why:* How easily a change can be undone decides how bold the concept may be. A server-driven state or string can be switched off without a release; a new client screen spends part of a 2–3-a-year release budget. Experiments go to ~5% within a week, but only for reversible, non-trust-violating changes.
- *Push back when:* no switch-off path other than a new release, for a change that could harm trust or money; a pilot proposed for a change that is not reversible.
- *Pre-fill:* code-truth-agent (existing flags and stop paths) · *Feeds:* concept §9, §12 · measurement-agent · *Evidence:* doctrine FN-25 (experiment gate), WF-41 (release budget); Satyam Gate 1 filter F4 (reversibility) · *Origin:* Added 2026-09-24 (proposed)

---

## Retired questions

*An index only. Retired blocks stay where they are. List each retired ID here with its date and reason.*

| ID | Retired | Reason |
|---|---|---|
