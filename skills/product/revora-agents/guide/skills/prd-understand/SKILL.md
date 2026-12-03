---
name: prd-understand
description: Works out with the problem owner what the idea is, whether it is worth doing and how big it is, from plain product questions, code facts and data. Use when the Guide starts on a new idea, or the owner answers a question this skill asked.
---

# Understand, worth it and size

Step IDs: `understand`, `worth-it`, `size`. The options file records `understand`; the concept or change request records all three. In a chat run that writes no document, keep the evidence for the next document's `## Steps run`; the run state holds only the answered questions.

Inputs: the owner's message, the run state, the latest code facts if any.

On `guide:start`, first create `run-state.md`: Stage `chat`, Path and Side `not decided`, Linear issue `none`, Linear posts `none`, Latest all `none`, `Owner questions asked: 0`.

## Asking the owner

Every question follows `standards/owner-decisions.md#asking`. In this skill that means:
- Ask only owner-list items (`standards/owner-decisions.md#the-owner-list`) and facts only the owner holds. Here that is usually the goal and target number, and what they already tried or ruled out.
- Do not ask the core decisions here. They are asked once, at concept v1 (`prd-concept` skill, step `core-decisions`).
- Read code before asking anything the code can answer. "Which service sends the SMS?" is technical: find it. "Should the customer get an SMS or only see it in the app?" is a product choice.
- Before asking, read `Owner questions asked:`; stay within the budget in `standards/owner-decisions.md#asking`. Record each question as an open item (Kind `question`, For `owner`; Item starts `money:` or `rung:` for those), and add one to the count for each.
- An answer: Status `answered`, Item `owner, <date>: "<their words>"`. A question the reply leaves out becomes a flagged default (`standards/owner-decisions.md#defaults`), except money and rung. Never ask it again.

## Understand (`understand`)

1. Write the idea in one line: who has the problem, what goes wrong, what the owner wants built.
2. Map the owner's words to the two terminology files. If a word could mean two terms, pick the likelier from code facts, state it as an assumption the owner can correct ("I read <word> as <term>"), and use the official term. It is not a question.
3. Treat any statement about how the system works today as a claim. Check it in code facts (run `prd-read-code` if none covers it). The code fact wins: tell the owner plainly what the code shows, with the CF ID, and record the claim `owner, <date>: "...", contradicted by CF<n>` or `not checked`.

Evidence: `owner, <date>: "<words>"` and the idea line.

## Worth it (`worth-it`)

Do these yourself first.
1. **Already exists?** From code facts and the Repo Finder `flows.md` and `gaps.md`. If it exists in whole or part, tell the owner what exists and where they would see it, with the CF ID.
2. **Evidence the problem is real:** data you can query, and what the owner holds (`standards/evidence.md`). Read `15-Wiom-Evidence-Principles-WIP.md` for what counts.
3. **Measure:** propose M1 with a definition and a baseline from data. The target is the owner's: offer two or three levels and what each means.
4. **Strategy fit:** read `02-Wiom-Strategic-Tradeoffs.md` and, in `00-Wiom-Company-Context.md`, the purpose and direction, the bold model truths and the how-to-decide rules. Note any the idea may break, with the quote. If one may break, ask the owner once: change the idea to fit, or call it a deliberate strategy change for the product leader at Gate 1. These files are settled; do not argue with them.
5. **Tried or ruled out:** ask "What have you already tried or ruled out, and why?" The answer feeds the ladder.

**A weak idea.** If it already exists, or the data shows the problem is tiny or absent, say so plainly with the numbers and their source. Offer two choices: stop here, or go on with the weakness shown to the reviewers. If the owner stops, record their words and end the run state `Next: closed`. You never stop the idea yourself.

Evidence: CF IDs, queries and quotes used.

## Size (`size`)

1. From Metabase or the Wiom Analytics MCP: how many customers or CSPs the problem touches, how often, and the expected gain on M1. Count both sides of a flow where the problem spans them.
2. Cite every number as the Data line of `standards/evidence.md` says, and check each key number (M1 baseline, size) against a second query. In round 2 a first-pass measure was wrong three times because of a status-history table read without a current-row filter.
3. Weak or unsourced sizing is a Medium finding for the reviewers, not a stop. Write what you have and mark the gap `[OIn]`.
4. Re-run the queries when you write a document, so its numbers carry that run date. Never store numbers in the run state.
5. Tell the owner the size in one or two sentences with the source, so they can correct a wrong premise.

Evidence: query IDs or calls with run dates.

## Ask and wait

If the steps above need the owner, send one message, set `Waiting on: owner - prd-understand: <OI IDs>`, and end the run state `Next: wait`. On the reply, record the answers and go on to `prd-options`.
