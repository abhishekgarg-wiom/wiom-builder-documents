---
name: understand
description: Works out with the problem owner what the idea is, whether it is worth doing, and how big it is, using plain product questions and data. Use when the Guide starts on a new idea, or the owner answers a question the understand step asked.
---

# Understand, worth-it and size

Step IDs this skill gives: `understand`, `worth-it`, `size`. They appear in the `## Steps run` of the concept or change request this idea becomes. In a chat run that writes no document, the evidence goes in your reply and the run state.

Inputs: the owner's message, the run state, the latest code facts if any. Context: the always files in AGENTS.md; the persona file for the side once Side is known.

Rules for every question you ask:
- Plain words, short. One product choice per question, with the options and what each means for the owner (contract 17).
- **Never a technical question.** "Which service sends the SMS?" is technical: find it in code. "Should the customer get an SMS or only see it in the app?" is a product choice.
- At most three questions in one message. Ask only what the code, the data and the owner's earlier answers cannot tell you. Never ask the same thing twice.
- Record each question as an open item in the run state (Kind `question`, For `owner`, Status `open`). When answered, set Status `answered` and put the owner's words in the Item: `owner, <date>: "<words>"`.

## 1. Understand (`understand`)

1. Write the idea in one line: who has the problem, what goes wrong, what the owner wants built.
2. Pull out, from the owner's words: the problem, who has it, the owner's solution, the result they want.
3. Map the owner's words to official terms in `Wiom-Operational-Terminology.md` and `Wiom-System-Terminology.md`. If a word could mean two terms, ask "do you mean <term>?" once, then use that term.
4. Side: work out whether it lands on CSPs, customers or both. Ask only if the words leave it open. Write `Side:` in the run state and read the persona file for that side.
5. If the owner states how the system works today ("the app already stores the slot"), treat it as a claim. Check it against the code facts (run `read-code` if none cover it). The code fact wins; tell the owner plainly what the code shows.

Evidence: `owner, <date>: "<words>"`. Output: the idea line and Side in the run state.

## 2. Worth it (`worth-it`)

Four checks, then one owner question. Do the checks yourself first.

1. **Already exists?** From the code facts (`Already exists` candidates, config values, existing features) and the Repo Finder `flows.md` and `gaps.md`. If it already exists in whole or part, tell the owner what exists and where it shows up in the product, in plain words, with the CF ID.
2. **Evidence.** What shows the problem is real: data you can query (support tickets, funnel drops, error rates, complaints), and what the owner holds. Owner evidence is tagged `owner, <date>: "...", not checked` until data backs it. Read `15-Wiom-Evidence-Principles-WIP.md` for what counts. Check the purpose and how-to-decide rules (sections 2 and 5 of `00-Wiom-Company-Context.md`) in step 4 too.
3. **Measure.** Propose M1: the one number that moves if the idea works, with a definition and a current baseline from data. The target is the owner's choice: ask for it, offering two or three levels and what each means.
4. **Strategy fit.** Read every `##` section of `02-Wiom-Strategic-Tradeoffs.md`, and in `00-Wiom-Company-Context.md` the purpose and direction (section 2), the bold model truths (section 4) and the how-to-decide rules (section 5). Note any the idea may break, with the quote. If one may break, tell the owner plainly and ask: change the idea to fit, or call it a deliberate strategy change, which goes to the product leader at Gate 1. These files are settled decisions: do not argue with them.
5. **Cheaper fixes.** Ask the owner: "What have you already tried or ruled out, and why?" Their answer feeds the options ladder. Record it as an answered open item.

**A weak idea.** If it already exists, or the data shows the problem is tiny or not there, say so plainly with the numbers and their source. Offer two choices: stop here, or go on with the weakness shown to the reviewers. If the owner stops, record their words and end the run state `Next: closed`. You never stop the idea yourself.

Evidence: the CF IDs, queries and quotes used. Output: E rows and the M1 draft for the document; the strategy notes for the risk and ladder steps.

## 3. Size (`size`)

1. From Metabase or the Wiom Analytics MCP, find: how many customers or CSPs the problem touches, how often, and the expected gain on M1.
2. Every number cites its source (contract 14): the Metabase question ID, or the SQL or metric call, its filters, the table grain (one row per what; a status-history or event-log table needs a current-row filter) and the run date. Data older than 30 days is tagged `stale`. Sanity-check each key number (M1 baseline, size) against a second source or query, and count both sides of a flow (customer and CSP) where the problem spans them. A number the owner gave is `owner: <what they said>, not checked`.
3. If a tool is down: `not checked: <tool> unavailable` and an open item. Never a guessed number passed as fact.
4. Weak or unsourced sizing is a Medium finding for the reviewers, not a stop. Write what you have and mark the gap `[OIn]`.
5. Re-run the queries when you write the document so its numbers carry that run date. Do not store numbers in the run state.
6. Show the owner the size in one or two sentences with the source, so they can correct a wrong premise.

Evidence: the query IDs or calls with run dates. Output: the `Who it affects and size` (or `Size`) rows and M1 baseline.

## 4. Ask and wait

If any check above needs the owner, send one message with at most three questions, set `Waiting on: owner — understand: <OI IDs>`, and write the run state ending `Next: wait`. On the next `guide:input`, record the answers and carry on with the idea chain (AGENTS.md).

If the owner answers with something technical, or a guess about the system, thank them, check it against code, and never ask them to settle it.
