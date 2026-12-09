# Suggestions, guardrails and alignment
> **In plain words** · What the agent does when someone suggests a solution or a change, how it questions it, and how an owner's agreement is kept as a fact. It never blocks: it always says what to do next.

## When someone suggests something
Anyone's suggestion (the problem owner's, a stakeholder's, a "we already decided X") is a proposal, never a given.
1. **Check it** against: the confirmed problem and goal; the guardrails in the diagnosis (D6); the rules it touches (the OS rules in `context/02-os-context/`, the doctrines in the builder's `00-shared/rulebook/doctrines/`, the Boundary Map `00-shared/rulebook/README.md`); and today's app (the code truth).
2. **Launch the critic** on it (the diagnosis critic in CONCEPT mode, with this file). If it is convinced, the suggestion goes into the concept (the affected checks re-run).
3. **If it is not convinced, it asks.** Each question names the concern, the evidence or the rule (file, section, its owner from the file's own header), and is in the HARD RULE shape, for example:
   > **1. Deleting the account at once goes against the Customer OS closure rule (owner: Satyam). Which is true?**
   > **A.** Satyam has agreed to this exception (suggested if you have his words). Share his words or a link; I store it as a fact.
   > **B.** Keep the rule: I change the concept to fit it.
   > **C.** Not asked yet: I draft a short note for you to send to Satyam, and we carry on meanwhile.
   > Goal / Customer effort / Risk / Team effort per option · *Why* · Reply **1A**, **1B** or **1C**.
   The critic asks **until it is convinced**, one short message per round. After two rounds in chat, its remaining questions move to the page as an open item (it keeps asking there each round), so the run never waits on it.
4. **Never blocks.** While an owner's answer is pending, the run goes on with the concept as it stands; the item shows on the page as **Needs alignment with <owner>**, with what to ask and the drafted note. The pick can happen with items pending; they travel to Solution to Design as open items with their owner.
5. **The decider can overrule** the critic: they go ahead with a written reason. It is recorded as **Decided against the critic's concern**, with the concern and the reason, on the page and in the hand-off.

## Who to ask
Name the owner **from the rule's own source**, never from memory: the OS file's header, the doctrine's owner, the Boundary Map's owners line (for example Satyam for Customer OS architecture, Ashish Agrawal for design doctrine). If no source names one, say so and ask the decider who owns it (HARD RULE shape).

## Alignment is a fact
When someone says they have an owner's agreement ("I got alignment with Nishit on X"), store it at once in `concept.json` → `alignments`:
`{"suggestion": "<what was proposed>", "conflict": "<the rule or concern it went against>", "what": "<what was agreed, <=20 words>", "rule": "<rule and source, or empty>", "owner": "Nishit", "reported_by": "<who said it>", "when": "<date>", "words": "<their words, quoted>", "link": "<Slack/Linear link or empty>"}`.
- Always the suggestion, the conflict and what was agreed, so a reader sees why the agreement was needed. If the person did not say, ask in one line; meanwhile write "Not given: asked <name>".
- It is a **fact** from then on: the critic and every later step treat it as settled, and do not re-ask it.
- It shows on the page (Alignment), goes into `CONCEPT.md` §11 and so into Solution to Design, and into a **drafted** Linear comment `MSG_linear_alignment.md` for the review ticket (posted only on the person's "post it").
- No link is fine: the page shows "no link". If the owner later says otherwise, record that as a new fact; never delete the old one.

Open challenges live in `concept.json` → `challenges`: `{"id": "G1", "suggestion": "<=20 words", "by": "...", "concern": "<=25 words", "rule": "<source>", "owner": "...", "next": "<=20 words: what to do to get alignment", "status": "open | aligned | changed | decided_against", "reason": "<decider's reason when decided_against>"}`.
