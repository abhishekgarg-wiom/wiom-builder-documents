# Fix pass 2: address-to-install (2026-10-10)


Pass 2 (round 1 leads and the owner's answers): test round 1's grader's and the owner's leads on the folder. 

Same rules and write scope as in `author.md` (ONLY `00-core.md`, `01-actions.md`, `02-lifecycles.md`,
`ADDRESS-TO-INSTALL-TERMINOLOGY.md`, `steps/*.md`, `_maintainer/issues-register.md`, `_maintainer/builder-notes.md`,
`_maintainer/sources.md`, the **Ends as** column and added rows in `_maintainer/interfaces/*.md`, and
`_maintainer/notes/*.md` in `/Users/dmw/Claude/wiom-builder-documents/context/02-workflow-context/address-to-install`; nothing else anywhere). A lead about the inventory (a
missing interface, a row wrongly ended) is fixed there and in `01-actions.md`. Code
comes only from `/Users/dmw/Claude/.workflow-context-runs/2026-10-08/src`; never run git against a developer's repo.

For each lead:
1. **State the claim** the folder makes that the lead disputes.
2. **Re-derive it from code yourself.** A lead is a lead, never a fact, whoever wrote it. Read the cited code and
   the code around it, and **both sides of any boundary** the claim crosses: the sender and the receiver, and the
   receiver's handling in every state of the record it receives. Graders and checkers have been wrong when they
   read one side.
3. **Fix every sentence carrying the claim:** grep the whole folder (core, actions, lifecycles, steps, terminology,
   diagrams) for it, and fix each, in the fact's one home with links elsewhere. An absolute ("only", "no screen",
   "never") is rewritten scoped, with the evidence the wiring and state-space rules ask for, not patched with the
   one exception the lead named; one such sentence came back in three rounds.
4. Put a defect in the register. Reject a lead the code doesn't support, and say why. Never cut a design fact.

Run the lint until it reports 0 errors. If a helper spawn is refused or fails, say so; don't cover its slice with
a quick pass.

Full leads: `/Users/dmw/Claude/wiom-builder-documents/context/_maintainer/runs/2026-10-09-skill-evolution/rounds/address-to-install/r1-grade.md`.
Summary of the critical and major leads:
- Round 1 grade (0 critical / 1 major / 6 minor), `rounds/address-to-install/r1-grade.md`:
  - Major P2-1 (orchestrator confirmed: the gateway lowercases the threshold to `overdue`, `csp-gateway-service/.../HomeFeedService.java:681-685`; the Technician's app matches only `"OVERDUE"`, `Technician-App/.../TaskFeedRepository.kt:79`, so it reads NORMAL): the lead claims the Technician's red "time has run out" banner appears only after the CSP reports the install failed, and that state shows no button; the gateway's overdue red never reaches the Technician's app. The folder only says the state "shows 'Overdue'", and its CSP-card row implies the Technician sees the CSP's red. Re-derive both sides (gateway value, app mapping, the banner's condition) and fix every sentence carrying it, including the inventory rows' Ends as.
  - Six minor leads in the file.
- Owner answers (`/Users/dmw/Claude/wiom-builder-documents/context/_maintainer/runs/2026-10-09-skill-evolution/owner-questions.md`), to apply:
  - R7: the Wiom CX team uses Booking Detail and Installation Journey.
  - R6: refunding the install-day first-plan payment stays in this folder; say so in §8 so recharge can link to it.
  - R3/R4 (for the hand-off wording only): the plan-at-booking group's payment is its first plan; J2 is an older group treated like G.

Reply with: per lead, fixed / rejected (with reason) / partly, and the files and line ranges you read for it (both
sides where it crosses a boundary); the other places you fixed the same claim; the final lint line.


Owner answers are rulings: apply them; don't re-litigate them. No helper agents. Don't edit any other folder.
