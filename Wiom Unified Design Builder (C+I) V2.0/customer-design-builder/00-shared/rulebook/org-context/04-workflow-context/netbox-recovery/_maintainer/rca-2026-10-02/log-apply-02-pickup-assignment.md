I applied all 9 verifier corrections to `/Users/dmw/Claude/wiom-builder-documents/context/02-workflow-context/netbox-recovery/stages/02-02-pickup-assignment.md` in place. For the four "wrong"/"mislabelled-intent" items I independently verified the code myself (in the scratchpad checkout at `.../scratchpad/src/`) before writing anything — all four were clearly supported, so none were skipped. Final word count: 2,999 (`wc -w`), under the 3,000-word card budget; I had to compress ~125 words elsewhere in the card to stay under budget after adding the corrections.

**Changelog**

1. **§4 Roster — "wrong," verified in code.** Confirmed in `ExecutorAssignmentSheet.kt` (preferSelf gate) and `TaskDrilldownScreen.kt` (NBREC sheet call passes `preferSelf = false`), with roster composition confirmed ACTIVE-only/no-role-filter in `HomeFacadeService.java` and `HomeFeedService.java`. Rewrote the Roster bullet: roster is every active user regardless of role; the pickup sheet pre-selects the first non-caller member (falls back to self only if no one else exists), unlike install's self-first default.

2. **§5 "CSP id from the request path" — "mislabelled-intent," verified in code.** Confirmed in `NbrecController.java`: the class-level comment says cspId always comes from the JWT, but the per-endpoint comments and the `resolveCspId` helper's own comment say a path-supplied id takes precedence. Relabelled from `accidental` to `intent unknown (comments conflict)` and rewrote the code-signal cell to describe the conflict without naming the class/file.

3. **§3 CSP (Owner) "Sees" — "wrong," verified in code.** Confirmed in `TaskCard.kt`/`PickupCountdownLine.kt`: an un-started pickup row/card shows a live countdown to the deadline in place of the status line, flipping to an explicit overdue state. Rewrote the bullet so only address and phone are detail-only; the deadline now also appears on rows/cards pre-start.

4. **§6 "Removed Technician" — "wrong," verified in code.** Confirmed in `application.yml` (`ES_RESTORE_CANDIDATE_COMPLETED` → OWNER/MANAGER_PLUS/MANAGER/TECHNICIAN) and `InboundEventProcessingService.java` → `RecipientFanOutDispatcher.java` (role-based `fetchActiveUsers`, no executor filter); the config comment itself flags targeting the assigned technician as an open question. Rewrote: restore completion fans out to every active Technician/Owner/Admin, not just the assignee (an open question), while pickups have no equivalent notice at all.

5. **§4/§5 "Badges only" — "missing," applied (also checked code).** Added that both urgent/overdue timer handlers bump the task's attention (new "unseen" mark, refreshed attention time that lifts the pickup/group to the feed top and restarts closed-pickup retention) — the only resurfacing mechanism today. Updated the §5 table row accordingly.

6. **§4/§5 "Deadline drives nothing" — "misleading," applied.** Reworded: no server action/state change at the deadline (display-only, deliberate) but the deadline does drive display — overdue promotion on card/detail/row-countdown and the reward-hyphen. Relabelled the §5 row from "Deadline drives nothing" to "No server action at the deadline (display only)".

7. **§5 "Richer detail screen off" — "unsupported," applied.** Relabelled from `deliberate, temporary` to `deliberate (reversible)`; dropped "temporary," which the comment doesn't support.

8. **§4 parameter table — "over-constraining," applied (also checked code).** Confirmed `TasParameters.java` (`maxBatchInlineSize = 100`, `@ConfigurationProperties`, no yml entry found) and `application.yml` (`pickup-terminal-retention` read from an in-repo config file with an env-var fallback). Changed Inline group size's "Who can change it" from "Code" to "Environment"; changed Closed-pickup retention's Default from "code default" to "config default."

9. **§4 Grouping — "missing," applied.** Added one sentence resolving the member-order conflict in favour of the evidence base: within a group, members sort by newest attention time (ties by task id), with closed members interleaved rather than trailing.

**Budget compression** (to stay ≤3,000 words after the additions above): tightened wording throughout §1 intro, §3 (Technician), §4 (Snapshot/Assignment/Badges/Three clocks), §6 (No task/CSP exits/Abuse/Partial completion/Conflicting updates/Delegated to an Admin/Snapshot gaps/Assignment event/Removed Technician), and §7 (Wiom Ops/Who-owns-each-truth) — no facts were dropped, only redundant phrasing cut.

No corrections were skipped — all four code-dependent ("wrong"/"mislabelled-intent") items were clearly supported by the code I read.