# How it works, in plain words

You give the agent a problem. It comes back with ways to solve it, proven and shown on one page. You pick, and it hands that to Solution to Design.

**How long:** about 1.5 to 2.5 hours, most of it running on its own.

**If it stops** (usage limit, laptop asleep): paste the same prompt again. It continues from the last finished step. Keep the laptop awake while it works (lid open, or `caffeinate -i` in another terminal).

**Who decides:** the problem owner (usually you). You can share the page with anyone for feedback; only your words pick the concept.

**Every message** opens with four lines: 📍 where we are, what is running, what you need to do, what comes next. Ask "what's happening?" any time. **Every question** is numbered, with options A and B (C only if real) compared on goal, customer effort, risk and team effort, one marked suggested, and a Why line. Reply **Accept all suggestions** whenever you agree.

## The steps

| Step | What happens | You | Time |
|---|---|---|---|
| 1. Start | Saves your input, fetches the app code and screenshots (read only) | Paste the prompt | 5 min |
| 2. The problem | One interview: reviews your diagnosis file, or asks a few batched questions to make one | Answer one batch | 10 to 30 min |
| 3. Which app | Names the customer or partner app from the diagnosis | One reply | 1 min |
| ★ Check the problem | The problem, cause, goal and what is unknown, on one screen | Reply **Yes** or **Change:** | 5 min |
| 4. Who and today | The customer, and today's app from its real screenshots | Nothing | 15 min |
| 5. Two concepts | Two different ways to solve it, each a bet with its riskiest guess | Nothing | 20 min |
| 6. Prove them | Does it do the job, the number that moves first, what it leaves out, the Wiom way, an independent check | Nothing | 30 min |
| 7. The concept page | One page, 10 minutes to read | Read it, make your call on each part, **Copy my reply** | 10 min |
| ★ Pick the concept | Your feedback changes only what it touches; then you pick | Pick A or B | depends |
| 8. Hand-off | `CONCEPT.md` and the next step for Solution to Design | Paste it into the Solution to Design guide | 5 min |

## The concept page
1. **The problem**: the problem statement, the key numbers, who has it, what goes wrong, why, the objective, all three jobs to be done, what is unknown, what is out of scope.
2. **Today**: today's flow chart (where it breaks in red) and today's design (real screens).
3. **Two ways to solve it**: for each, the idea, the solution in words, the bet, the proposed flow chart (new steps in pink), good and watch-out points, what is needed outside the app, the riskiest guess and its cheapest check, and five checks in one line each.
★ **Flow charts**: today and each concept as a real flow chart, from Start to Done: a box per step with who does it, and a diamond wherever something can go wrong, with what happens then.
4. **Today vs proposed design**: each key screen today, beside its rough proposed draft.
5. **Prototype** (always there): a click-through of each concept's main flow, to share with stakeholders. More flows on request.
6. **Alignment**: for each agreement with an owner, the suggestion, the conflict (the rule or concern it went against) and what was agreed, kept as facts; suggestions the critic is questioning, each with who to align with and what to do next. Never blocking.
7. **Compare and pick**: the four-point table, the suggestion and why, other choices, and your reply in steps, with why it matters and what happens after you copy it.

## Suggestions and owners
Anyone can suggest a different solution or a change. The critic checks it against the problem, the guardrails and today's rules, and asks as many clear questions as it needs until it is convinced. Where a rule's owner must agree (for example Satyam for Customer OS rules), it names them from the rule itself, says what to ask and drafts the note; the work goes on meanwhile. When you say "I got alignment with <owner>", it is stored as a fact with who said it, when, their words and a link, and carried into the hand-off and a drafted Linear comment. You can always go against the critic with a written reason.

Words a newcomer may not know are underlined with dots: point at one to see what it means.

## Feedback on the agent
After each checkpoint the agent notes in `FEEDBACK.md`, in the run folder, what that step taught about the agent: rounds and why, unclear questions, corrections, waits, and what you said about the agent. At the end it asks you once how it went and whether to send it. With your OK it opens one pull request to the agent's repo, carrying only that file (no names, no customer data). The same loop as Solution to Design V3.

## What it never does
- Designs screens, writes the words on screen, or builds an app.
- Posts on Linear, Slack or WhatsApp, or messages anyone. It drafts; you send.
- Picks the concept for you, or treats someone else's "yes" as yours.
- Changes any code repo. It only reads them. Its one write is the feedback pull request, with your OK.
