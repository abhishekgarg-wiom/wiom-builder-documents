All 9 verifier corrections were checked against the code in the scratchpad (`customer-profile-service`, `customer-java`, `payments-service`, `wiom-hub`, `CustomerApp-KOTLIN`) before being applied. All 9 were clearly supported by the code — none were skipped.

File edited in place: `/Users/dmw/Claude/wiom-builder-documents/context/02-workflow-context/netbox-recovery/stages/07-07-customer-refund.md`
Final word count: 2997 (`wc -w`), within the 3,000 budget. Stayed in the workflow-context folder (v2 draft), not moved to v1, per the relayed instruction.

## Changelog

1. **§7 "wrong" (paid-time field)** — Verified in `SecurityDepositServiceImpl.java:1459-1463/1474-1477`: `completedAt` is set on the SUCCESSFUL branch and left untouched on the FAILED branch (no clearing); confirmed Hub hides it (`NetBoxReturnRequests.tsx` commented-out field). Rewrote the audit-trail line to say completion time is set on paid, not cleared on a later failure, and not shown on the Hub tab.

2. **§5 "mislabelled-intent" (₹500 cap row)** — Verified in `PayoutPolicy.java:6-24`: the comment calls the *existence* of a cap deliberate but calls the hard-coded-constant choice merely "worth knowing," out of scope. Split the single row into two: "A payout cap exists" (deliberate) and "The ₹500 value, and the hard-coded constant" (intent unknown).

3. **§5/§3 "misleading" (failed-lookup row)** — Verified in `CustomerServiceV2.java:1093-1105`: null/no-data response → returns true (detached); exception → returns false (attached), with the network-blip comment. Reworded the row to state both outcomes instead of only the error case, and added a new "returns nothing counts as detached" row labelled intent unknown (no comment covers it).

4. **§3 "missing" (Waiting-for-UPI deeplink gate)** — Verified in `ChatNavGraph.kt:238-246` (deeplink requires `depositAmount != 0 && pickupTicketExists && !upiExists`) and the ungated `enterUPIID` handler in `ChatViewModel.kt:2181-2183`. Added the conditional to the Waiting-for-UPI bullet and linked it to open question 5 (whether the gate still holds once picked).

5. **§5 "mislabelled-intent" (Failed shown as "Live")** — Verified `RenewalModels.kt:14` (enum declared), `CustomerStatusTest.kt` (unit-tested), and `ChatViewModel.kt:705-711` (no branch, falls to `NET_ACTIVE`). Replaced "falls into the default branch" with the stronger signal: declared and unit-tested, but no branch exists for it.

6. **§5 "mislabelled-intent" (Refund step re-runs on paid orders)** — Verified `SecurityDepositServiceImpl.java:79-81` (create skips on SUCCESSFUL) and `:889-897` (waiver refuses PROCESSING/SUCCESSFUL/FAILED) against `:338-382` (resolve sets PROCESSING unconditionally). Replaced "no status guard" with the sibling-paths contrast.

7. **§3 "misleading" (the waiver)** — Verified `NetBoxReturnRequests.tsx:540` (dialog disables submit without a reason) vs `WaiveLateFeeRequest.java` (no validation annotations) and no caller-identity check. Rewrote to say the Hub dialog requires a reason; the backend does not.

8. **§2/§3 "unsupported" (message text)** — Verified only workflow-trigger names exist (`router_pickup_resolved_upi_missing`, `router_pickup_ticket_resolved`, `triggerRefundCompletedWorkflow`); no template text in code. Replaced the quoted "add UPI"/"refund on its way"/"refund completed" copy with the named triggers and `(text UNKNOWN)`.

9. **§4 "code-reference" (parameter table)** — Removed the leaked identifiers `pick_up_charge`, `days_from_expiry_start`/`_end`, and `MAX_PAYOUT_AMOUNT`; replaced with plain names ("Pickup charge," "Late-fee tiers (start/end day of each tier)," "Payout cap").

**Budget compliance:** the corrections net-added words, so per "budgets are hard" I compressed elsewhere in the same file (tightened the §5 and §9 tables, §6 exception bullets, and several Experience/Mechanics sentences) without dropping any fact, label, or ISS id, to bring the file from a post-edit peak of 3,238 words back to 2,997.

Next step per the relayed request: once you've reviewed this, I can help promote it to v1, then update the `workflow-context` skill to capture this correction-application format for future context files.