# Fix pass 1: recharge-to-isp-renewal (2026-10-10)


Pass 1 (after the revise): an independent checker's leads on the folder. 

Same rules and write scope as in `author.md` (ONLY `00-core.md`, `01-actions.md`, `02-lifecycles.md`,
`RECHARGE-TO-ISP-RENEWAL-TERMINOLOGY.md`, `steps/*.md`, `_maintainer/issues-register.md`, `_maintainer/builder-notes.md`,
`_maintainer/sources.md`, the **Ends as** column and added rows in `_maintainer/interfaces/*.md`, and
`_maintainer/notes/*.md` in `/Users/dmw/Claude/wiom-builder-documents/context/02-workflow-context/recharge-to-isp-renewal`; nothing else anywhere). A lead about the inventory (a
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

Full leads: `/Users/dmw/Claude/wiom-builder-documents/context/_maintainer/runs/2026-10-09-skill-evolution/leads/recharge-to-isp-renewal-checker.md`.
Summary of the critical and major leads:
- Major (orchestrator confirmed the TAS side: `csp-tas-service/.../recharge/application/impl/InboundEventProcessingServiceImpl.java:426-445`): the lead claims Compensation OS's credit event sets DISBURSED on every open ISP renewal task of the connection, or, when none is open, on every RESOLVED one; the folder says a manual claim shows UNCLAIMED and a credit marks one task (`01-actions.md` Wiom CX "view plan and billing", `02-lifecycles.md` DISBURSED row, ISS-RECHARGE-57). Re-derive both sides (the sender's event and this handler in every state).
- Ten minor leads in the file, including two that ask for an owner ruling (a run that finds the plan already covers the days counts as success and is paid; ISS-RECHARGE-57's Critical rating): don't decide those, record them as questions in your reply.

Reply with: per lead, fixed / rejected (with reason) / partly, and the files and line ranges you read for it (both
sides where it crosses a boundary); the other places you fixed the same claim; the final lint line.
