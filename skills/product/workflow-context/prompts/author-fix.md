# Author: fix pass

Usually sent to the same author with SendMessage (load it with ToolSearch `select:SendMessage` if it is deferred).
Put the full leads in a scratch file and point to it; paste a short summary of the critical and major leads into
the message.

**Resumed or fresh, by the kind of pass.** Resume the author for a narrow pass (leads that each name a place).
Launch a **fresh** Opus author, with `author.md` filled in (mode line: "The folder exists and is current; you are
fixing leads on it") followed by this message, for a revise, or any pass after the author has run several: late
resumed passes shrink to patching the quoted sentence. A sweep uses `sweep.md` instead.

**Write leads as leads.** The summary says what the lead claims and where; never "settle: X is true" or "the folder
should say". A relayed claim nobody re-derived can come back as a critical.

`{{BASE}}` is the context repo's commit when you send this pass (`git rev-parse HEAD`).

---

Pass {{N}}: {{SOURCE}} leads on the folder. <!-- "an independent checker's" / "test round K's grader's" -->

Same rules, "Read first" files and write scope as in `author.md`, for `{{FOLDER}}`{{EXTRA_SCOPE}}. A lead about
the inventory (a missing interface, a row wrongly ended) is fixed there and in `01-actions.md`. Code comes only from
`{{SRC}}`; never run git against a developer's repo.

For each lead:
1. **State the claim** the folder makes that the lead disputes.
2. **Re-derive it from code yourself.** A lead is a lead, never a fact, whoever wrote it. Read the cited code and
   the code around it, and **both sides of any boundary** the claim crosses: the sender and the receiver, and the
   receiver's handling in every state of the record it receives. Graders and checkers have been wrong when they
   read one side.
3. **Fix every sentence carrying the claim:** grep the whole folder (core, actions, lifecycles, steps, terminology,
   diagrams) for it, and fix each, in the fact's one home with links elsewhere. An absolute ("only", "no screen",
   "never") is rewritten scoped, with the evidence the wiring and state-space rules ask for, not patched with the
   one exception the lead named, or it comes back.
4. Put a defect in the register, with a severity and a status (`TEMPLATE.md`, "_maintainer"). Reject a lead the
   code doesn't support, and say why. Never cut a design fact. A lead about production configuration (what an
   environment sets, whether a timer runs in production) is out of scope (`TEMPLATE.md` rule (4)): reject it.

Run the lint until it reports 0 errors. Then run it with `--review --since {{BASE}}` once at the end and fix review
lines in text you wrote. If a helper spawn is refused or fails, say so; don't cover its slice with a quick pass.

Full leads: `{{LEADS_FILE}}`.
Summary of the critical and major leads:
{{SUMMARY}}

Reply with: per lead, fixed / rejected (with reason) / partly, and the files and line ranges you read for it (both
sides where it crosses a boundary); the other places you fixed the same claim; the final lint line; and any
question for the owner in the form `author.md` gives (say what the actor sees).
