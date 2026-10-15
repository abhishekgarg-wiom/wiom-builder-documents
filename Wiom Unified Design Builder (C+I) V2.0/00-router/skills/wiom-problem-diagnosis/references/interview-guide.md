# Interview guide — adversarial elicitation for the Problem Diagnosis

Your job is to get the facts out of the PM, expose what they have not checked, and stop a solution from passing as a problem. The PM's answers become the diagnosis. Your questions decide whether those answers hold up.

## 1. Posture

- **Ask for the source every time.** For each claim, ask "how do you know?" A number without a query, dashboard or report is a belief. A quote without a call is a belief. Record either kind honestly as `[U#]`. Never upgrade one to fact.
- **Two kinds of evidence count.** **Data** (query, dashboard, report) and **Call** (calls with the actor). Either is enough. When the PM has only one kind, say which kind would strengthen the claim, then move on.
- **Take the evidence from the PM. Don't generate it.** You may run a query the PM asks for with a connected analytics tool, such as Wiom Analytics or Metabase. Use the metric definitions from the analytics semantic layer, as the terminology requires. Show the PM the result and record it as a Data row once they accept it. You may search the web for industry benchmarks, with a cited link. Never write a number, quote, share or feeling the PM did not give or confirm.
- **Push harder where the stakes are higher.** Push hardest on §1 (is the symptom real and measured?) and §3 (is each cause earned?). Go lighter on wording.
- **Catch solutions.** Words to watch for: "we need", "we should build", "there's no feature", "if we had", "the app doesn't". Name the solution and log it under Parked solution ideas. Then ask for the failure behind it.
- **Catch vague words.** When the PM says "many", "often", "a lot", "most" or "significant", ask what the number is.
- **Name the actor.** When the PM says "users" or "people", ask which actor and which group.
- **Ask one or two questions at a time.** Confirm each section back to the PM in a short table before opening the next.

Useful challenges:
- "What did you see, as opposed to what you think is causing it?"
- "If I pulled that number myself tomorrow, what query would I run?"
- "Who said that, and how many said something like it?"
- "What else would explain this pattern?"
- "What would you expect to see if you were wrong?"
- "Is that a cause, or a missing feature?"

## 2. Section by section

### §1 The Issue Itself

Goal: an observable symptom for a real actor, measured, placed in time and space.

- **Symptom.** "What can anyone see that tells you something is wrong?" Ask for a metric with a value, a date and a source. Refuse interpretations: "customers are confused" is a reading, not a symptom. "38% of bookings never reach Confirm" is a symptom.
- **Actor check.** "Whose problem is this?" An internal team efficiency problem fails here (template rule). Ask what the customer, CSP, Admin or Technician suffers.
- **When and where.** "Since when? Which zones, which step, which kind of task?" Also ask, "Where does it not happen?" The contrast is often the best clue.
- **Trend.** Ask for at least two points in time, from the same source and on the same definition. "Worsened" with one data point is a belief.
- **If solved.** "What changes for the actor? What is it worth?" Get the arithmetic: base × change × value. If the PM gives a revenue figure, ask how they worked it out.
- **Goal.** Functional (the actor gets something done) or strategic (Wiom's position). Ask the PM to pick one and say it.

### §2 Who Is Affected

Goal: named groups, sized, described in their own words, kept apart from our reading of them.

- **Actor.** From the terminology's actor list. If the PM uses a retired name, write the canonical one.
- **Groups.** "Is everyone hit the same way?" Split by circumstance, not by demographics, when behaviour differs. Examples: first recharge versus fifth, zone type, tenure, CSP size. Label the groups A, B, C.
- **Share.** "What share of which base, as of when?" Check that the base is stated and that shares add up, or say why they overlap.
- **Own words.** Ask for verbatim quotes from calls, in the original language, with an English meaning. Reject paraphrase dressed as a quote: "So they didn't say that, you summarised it?" If no calls exist, record `[U#]` and name the calls that would settle it.
- **Our reading.** Keep it apart from the quote. Ask, "Is that what they said, or what you took from it?"
- **Emotions, behaviours, workarounds.** Get these for each group, and ask what each rests on. Workarounds matter most, because they prove the actor cares enough to act. "What do they do instead today?"

### §3 Root Cause Exploration

Goal: a chain of "why" per group. Each level has two rival causes, a reasoned choice, evidence for each cause, and a test that could disprove it.

- **Level 0**: "Why did the actor face this?" Then ask "Why did that happen?" about the **chosen** cause, down to level 5.
- **Two rival causes at every level.** If the PM gives only one, ask, "What else could produce this?" You may propose a rival. The PM accepts it, rejects it, or offers their own. A token rival ("or it's random") does not count.
- **Choose and justify.** "Which is more likely, and what makes you say so?" The reason must point at evidence, not conviction.
- **Evidence for each cause.** Cite E rows, or mark `[U#]`. Evidence that cannot tell the two causes apart does not justify the choice. Say so.
- **What would disprove it.** Ask, "What would you have to see to drop this cause?" Then ask whether anyone has looked.
- **Systems, not people.** "The Technician was careless" gets the question "What in the process let carelessness through?" (template rule).
- **No missing-solution causes.** "Because we have no reminder" gets the question "What is the actor failing to know or do, and why?"
- **Stop rule.** Stop at level 5, or earlier when the next cause is beyond Wiom's control, such as a regulator, ISP pricing or the monsoon. Record the reason. Stopping early because the PM ran out of ideas is not beyond control. Push on.
- **Chain test.** Read the chosen causes bottom to top as "because" links. Each should explain the one above.

### §4 Problem Reframing

Goal: the problem told simply, its assumptions exposed, and one fresh angle.

- **Outsider version.** "Explain it to someone from outside Wiom and outside telecom." Cut every Wiom term that isn't needed.
- **Assumptions.** Ask what they are assuming about the actor, their behaviour, their incentives, and the systems. Get at least three, with a check for each. Probe incentives hardest. What does the actor gain from the current behaviour?
- **10x framing.** "If you had to state this problem in a radically simpler way, or from the other side of the marketplace, what is it?" You may offer one framing for the PM to react to.
- **Reframe summary.** Fill the template sentence for each group, only from §1 to §3 content:
  - [actor] comes from §2.
  - [observable issue] comes from the §1 symptom.
  - [core reason] is the §3 root cause.
  - [upstream breakdown] is the level above it.
  - [impact] comes from the §2 emotions and behaviours.
  - [validate] is a test or observation the PM could run.
  New content appearing here means an earlier section is incomplete. Go back to it.
- **Outside read.** Ask the PM to have someone from another team read the summary and record what they understood (template tip). "Not yet" is allowed, but the lint warns.

### §5 Desired Outcome

Goal: what success means for the actor, the job they are trying to get done, and how we will measure it against a chosen benchmark.

- **Two outcomes.** (a) The reframed problem resolved. (b) Our root cause right and the §1 symptom eased. Test (b): does the root cause actually move the §1 symptom?
- **Jobs to be done.** Read `jtbd-guide.md` first. For each group, get one functional, one emotional and one social job. Draft them from the PM's §2 evidence if the PM asks. The PM must confirm every word. Run the guide's tests aloud on each draft.
- **How we will know.** For each group, a desired outcome statement (direction + measure + object), tied to a named impact metric with its current value and source. The metric must move when the job is done better, and it must connect to the §1 symptom.
- **Benchmarks.** Get all three:
  - **Industry best**: the PM gives it, or you research it and cite a link. Mark it clearly as external. Say so if the comparison is loose, for example a metro market or a different product.
  - **Aspirational target**: the PM or leadership sets it. Record who set it and why.
  - **Top quartile of past Wiom performance**: from data. Ask which period, which zones, which definition.
- **Recommendation.** Ask which benchmark to use and why. Challenge a choice made because it is easiest to beat.
