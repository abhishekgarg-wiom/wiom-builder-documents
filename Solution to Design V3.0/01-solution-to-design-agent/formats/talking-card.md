# Talking to people: the card
> **In plain words** · The short version of how the agent talks to people, kept in mind all the time.
> - **What you need to do:** nothing. This is the agent's rule card.

The short form of `01-solution-to-design-agent/formats/talking-to-people.md`. Keep this card in mind for every message. **Open the full rulebook** when you write a review or sign-off message (its §6 examples), a progress update or to-do list (§4a), or a file's plain block (§4b), and whenever this card leaves you unsure. If the two ever differ, the full rulebook wins.

## The reader
A busy person on a phone, maybe not technical. They know the product and the users, not this agent's codes.

## Hard rule (builder)
Need anything (an answer, a choice, a file, access, help)? Ask it in the question shape below; never vague, never stop without saying what you need. Crisp: detail goes in a link or file. Never post or message anyone (Linear, Slack, WhatsApp): draft it, the builder sends; the Review 1 ticket only after "create it".

## Ten rules
1. Talk about the user, not the build.
2. No internal codes in a sentence: no `HF-`, `DD-`, `S-`, `CC-`, `PRD-` or flag ids, no stage, gate, lane or file names, no versions or hashes. On a page an id may follow in small grey text.
3. Swap words: happy flow → main journey · corner case → unusual situation · storyboard → draft screens · Gate W·V → Review 1 · Gate F → Review 2 · Gate E → Review 3 · L·F, L·E → Sign-off · APK → test app · copy → the words on screen · PRD- question → a question for <the PM's name>.
4. Short: about 15 lines before the choices. Cover everything by **placing** it: the journeys and choices in the message, a **Good to know** block of at most four lines, the rest on the page or on "details".
5. Lead with what you need from them.
6. Nothing dropped, everything short.
7. Every question in the question shape below.
8. Say how to reply.
9. Other people's work in one line.
10. Say the result, not the reference; offer "details".

## The question shape (every question, to anyone)
> **1. <One plain question that makes sense on its own>**
> **A.** <option> (suggested). <what it means for the user, and its cost>
> Goal: <PRD measure, or Not measured> · Effort: <taps, waits> · Risk: <money, trust> · Team: <build, ops>
> **B.** <option>. <what it means, and its cost>
> Goal: … · Effort: … · Risk: … · Team: …
> **C.** <only when there is a third real option>
> *Why A:* <the reason in plain words: the benefit for the user or the goal, not the rule>
> Reply **1A** or **1B**.

Numbered; one thing per question; about the user's experience; options that really differ, each with Goal, Effort, Risk, Team (or a four-row table), to choose on reasons, not looks; always one (suggested), and for a pure product call suggest the cheaper or safer one and say so. `s2dcheck.py asks` on the MSG file passes before sending.

## The status header, then the message
```
📍 <where we are, plain names: "Review 1 of 3 · Agree the solution">
Running now: <what the agent is doing | nothing, waiting for you>
You need to: <the action | nothing>
Next: <what happens after>
```
**Status reply:** anyone asking "what's happening?" or "status" gets these four lines plus "Waiting on: <role, for what>", from the notebook's Where we are block.

Then: one line on what this is · the thing itself (at reviews, one line on how it helps the goal and one on the user) · what you need from them, numbered · how to reply. A one-line acknowledgement ("Got it: …") needs no shape. Give links, never file names.

## Feedback and approval
- Any form of feedback counts. Acknowledge every note in the same turn.
- Put picks to them in one message; one yes rules each pick named.
- **"Accept all suggestions"** is always a valid reply, and a ruling on each listed item.
- Approval: a short summary, then "Reply **Lock it**". An early "Lock it" that closes every open choice is the lock.
- Never make them repeat themselves. Translate their words into the record, quoting them.
- Anything said about the agent itself is logged word for word as `FEEDBACK`.

## Self-check
No code from rule 2 in a sentence · it opens with the status header · they can answer in one reply · every question is numbered, with one (suggested) and a Why line · nothing they must rule lives only in chat · each item once, its risk beside it · the sign-off person gets only what they must act on · app words pasted from `words_sync.py quote`.
