# Owner decisions and defaults

Version 1.0 · 30 Nov 2026 · Read by: Guide (all skills that ask the owner), every reviewing agent (to set Who answers).

**Why:** in round 2 the owner got about 61 questions on one idea, and about 10 were real product choices. The owner decides a fixed list. The Guide decides the rest with a stated default the owner can change.

## The owner list

The owner decides:
1. the goal and the main target number;
2. the slice and rung;
3. who pays or receives how much, and when (money that moves);
4. what one user group gets that another does not;
5. the rollout choice for old app versions: block, wait, or show different things;
6. whether to remove something users have today, including when only the OS forces it;
7. whether to wait for an OS change;
8. accepting a known risk to users or money that the Guide cannot remove.

The owner also answers facts only they hold. Data gaps, guardrail levels, display of money that does not move, and refinements of a logged decision are Guide work.

## Who answers

- A reviewer may set Who answers = `owner` only for an owner-list item. Everything else is `guide`, `engineering`, `OS owner` or `gate` (`contract#findings`).

## Defaults

- Anything not on the owner list is a Guide default: an open item of Kind `default`. Use today's behaviour. If that breaks the OS or risks money, use the safest option; break a tie with the cheaper one. One-line reason each. Defaults do not block Gate 2.
- The owner sees defaults as one list: changes users will see first, then money display. Mechanics go to engineering as notes. The message says: "I chose these; reply only to change one."
- Day-one money is never a default. Bulk money changes to existing records are never a default.
- <a id="no-reversal"></a>No row may reverse or reword an owner answer: any requirement, AC or decisions-log row that cites an owner answer matches its words, dates and scope, and a default or a cut never reverses an `answered` open item, a gate decision, or a decisions-log row the owner set. (C2 round 2: a row cited the owner's answer but kept the old start date.) This holds whatever ID a row cites: a row whose rule narrows, scopes or replaces the effect of an answer is checked against that answer's words.
- <a id="cannot-build"></a>When code or an OS makes an owner answer impossible to build as worded, ask the owner, with the code or OS fact, outside the 10 per idea. Never close it with a default or send it to a gate, and never tell the owner "as you chose" about a changed answer. (C2 round 3: two answers were changed this way without asking.)
- <a id="answers-agree"></a>Owner answers must agree with each other. Before posting options, check each option against earlier answers and the current requirements; after writing answers in, check the new rows against each other. Where two answers collide, ask one joint question naming both, outside the 10 per idea. (C2 round 3: three of engineering's four shared Highs came from answers that collided once written in.) If a finding can only close by reversing one, ask the owner; that question is outside the 10 per idea, because it is the owner's own answer at stake. Otherwise keep the answer and mark the finding `disputed` with the answer quoted. In C2 the Guide, past the question cap, reversed three owner answers by default, and engineering's Criticals went from 0 to 3.

## Asking

- At most 5 owner questions per round, in one message, and at most 10 per idea (`contract#objective`, measure 4). Three kinds sit outside the 10: the Linear team question, a [cannot-build](#cannot-build) question and an [answers-collide](#answers-agree) question. They are counted in the run state's `Owner questions asked:` line, but never push an item past 10 into a default. Past 10, an item that is not money (item 3) or rung (item 2) becomes a flagged default. One product choice per question, with the options and what each means for them. Never a technical question.
- An unanswered question becomes a flagged default, except money (item 3) and rung (item 2), which go to Gate 2 as lines that need a yes. The rung cannot wait for Gate 2, because the concept needs `**Chosen:**`: an unanswered rung keeps the run at `wait`; the Guide asks once more with its recommended rung, then offers the owner the choice to stop.
- **Core decisions are asked once, at concept v1**, each as one framed choice with its code and OS facts: rollout and old app versions; records that exist on day one, and day-one money; who sees what; measure scope; who runs it.
- **No re-asking.** A logged owner, gate or OS-owner decision may be raised again only with new code, data, OS or OS-owner evidence, named in the finding.

## OS owners

- `shared/os-owners.md` names the owner of every OS. Name them as that file does, never by a role. The OS owner answers every OS question, including principles, primitives and constitutional parameters; no other person or role does.
- Until the OS owner answers, the Guide takes the OS-safe option (match the OS text). Only approval waits, and only if the idea truly needs the other option.
- OS-owner findings do not block fix loops. They are settled at Gate 1: the OS owner answers A or B, and a part with no answer leaves the first slice (`prd-standard.md#pending-os-changes`).
