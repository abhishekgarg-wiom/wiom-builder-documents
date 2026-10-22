# Fix pass 2: recharge-to-isp-renewal (2026-10-10)


Pass 2 (round 1 leads and the owner's answers): test round 1's grader's and the owner's leads on the folder. 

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

Full leads: `/Users/dmw/Claude/wiom-builder-documents/context/_maintainer/runs/2026-10-09-skill-evolution/rounds/recharge-to-isp-renewal/r1-grade.md`.
Summary of the critical and major leads:
- Round 1 grade (0 critical / 0 major / 3 minor), `rounds/recharge-to-isp-renewal/r1-grade.md`:
  - P1-L1: the app's advance-pay flag changes only the pending amount, not the plan's start.
  - P1-L2: recharge offers can reach customers who still have days (signed days since the end; nothing refuses negative windows).
  - P3-L1 (precedent missed): each portal run stores the portal's expiry before and after, plus renewed and not-required flags, and TAS keeps the latest run's status and sub-status on the task.
- Owner answers (`/Users/dmw/Claude/wiom-builder-documents/context/_maintainer/runs/2026-10-09-skill-evolution/owner-questions.md`), to apply:
  - R8: **not a defect.** Traced by the orchestrator: the run itself pays nothing; after any successful run, "renewal not required" included, the CSP's Collect (`RechargeAutomationInProgressScreen.kt:386-401` → `AgenticViewModel.releaseCommission` → `recharge/csp-app-confirmed/batch`) sends the same claim as a manual "mark done", the gateway passes it to the Renewal Validator and Compensation OS pays; nothing checks the sub-status. The owner ruled the payout is per window covered, so a window the CSP's existing ISP plan already covers is paid. Remove ISS-RECHARGE-68 as a defect (keep the id, status "withdrawn: owner ruled not a defect, 2026-10-10") and state the rule in step 7 as how it works.
  - R9: ISS-RECHARGE-57 is High (out of the design hazards). R10: ISS-RECHARGE-44 is High (out of the design hazards). ISS-69 stays Critical.
  - R2: the Wiom Ops team works "Enable CSPs" and "Dominance Opt-In". R1: keep Install verification here (no change).
  - R6: refunding the pay-at-install groups' install-day first-plan payment belongs to `address-to-install`; link to it from your refund rows and §8.

Reply with: per lead, fixed / rejected (with reason) / partly, and the files and line ranges you read for it (both
sides where it crosses a boundary); the other places you fixed the same claim; the final lint line.


Owner answers are rulings: apply them; don't re-litigate them. No helper agents. Don't edit any other folder.
