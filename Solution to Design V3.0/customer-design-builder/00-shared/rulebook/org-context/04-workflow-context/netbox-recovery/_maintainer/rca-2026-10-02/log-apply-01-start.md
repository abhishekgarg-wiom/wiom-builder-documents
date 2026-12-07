All six verifier corrections checked and applied in place to `/Users/dmw/Claude/wiom-builder-documents/context/02-workflow-context/netbox-recovery/stages/01-01-start.md`. Final word count: 2995 (budget ≤3,000, `wc -w`).

**Code verification (required for "wrong"/"mislabelled-intent" items):**
- Both items checked against `/private/tmp/claude-502/-Users-dmw-Claude-wiom-platform-map/65116cbb-dd9d-4701-903d-60e465fbe631/scratchpad/src/` and are clearly supported — none skipped.
  - **Ordering (§4, "wrong"):** confirmed in `customer-profile-service/.../SecurityDepositServiceImpl.java` (pickup call wrapped in try/catch, log-and-continue; deposit fetch throws uncaught `RuntimeException`; partner lookup uncaught) and `customer-java/.../RouterPickupService.java` (every call wrapped in try/catch). `csp-asset-custody-service/.../application.yml` confirmed outbox `max-retries`/`multiplier` config exists.
  - **Deliberate/accidental (§5, "mislabelled-intent"):** confirmed in `customer-java/.../CustomerService.java` (every resolution failure path returns `WgStatus.REMOVED`, uniform, no contradicting comment) and `CustomerEventR15Processor.java` (gate is `!= PAID`).

**Changelog (6 corrections applied):**

| # | Section | Change |
|---|---|---|
| 1 | §4 Mechanics — Ordering | Replaced blanket "every cross-system call logs and carries on; none retried" with the accurate split: the customer-backend routine catches/logs everything; the profile service catches only the pickup call (so a later failure can abort the order with the pickup already raised); neither retries, CSP-platform hops retry at the event layer. |
| 2 | §4 Mechanics — Cancellability | Replaced "every customer-side start, R15 included, is cancellable" with the correct asymmetry: Connection-Lifecycle rescue can undo every customer-side start including R15, but the customer's own cancel only reaches Connection Lifecycle while plan end is still ahead — so cancelling an R15 pickup only sends the inactive-plan notice, leaving connection/order/legacy record open. |
| 3 | §6 Exceptions — Pickup without order | Replaced "or the name is blank" with "or an automatic start finds no name on file," and added that the customer-app path blocks a blank name before any pickup is raised (so this exception is automatic-start only). |
| 4 | §5 Deliberate or accidental — payment-status row | Relabelled from `accidental` to `intent unknown`; new code signal: "Every lookup failure is deliberately mapped to removed; nothing shows whether R15 was meant to treat that as non-payment." |
| 5 | §7 Work and cost — "touches four systems" | Split into two correct counts: carrying the reason to TAS touches two systems (Asset Custody, where it's dropped, and TAS); carrying self-drop touches five (profile service, customer backend, Connection Lifecycle, Asset Custody, TAS). Labelled `inferred`. |
| 6 | §2 Normal path — Automatic lapse (R15) | Added the three real conditions for the double-raise (deposit/migrated flag, non-blank name, no order yet open) and stated the existing-order branch explicitly: profile service only updates the order (switches self-drop to pickup, adds pickup charge), no inner pickup raised. |

To close the ~195-word gap this opened against the 3,000-word budget, compressed elsewhere in the file (table cells in §4/§5, issue one-liners in §9, prose in §1–§3/§6/§8/§10) without dropping any fact, ISS id, or label — verified no `.java`/`.yml`/path/repo/class-name references leaked into the rewrite.

Also tightened §10's "no retries" claim to "no retries at this stage" so it doesn't contradict the corrected Ordering mechanics (CSP-platform hops do retry, via the event layer, just not this stage's own calls).