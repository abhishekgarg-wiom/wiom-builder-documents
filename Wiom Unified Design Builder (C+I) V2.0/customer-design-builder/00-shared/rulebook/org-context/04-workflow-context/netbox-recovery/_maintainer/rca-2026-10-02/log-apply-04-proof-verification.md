I applied all 9 verifier corrections to `/Users/dmw/Claude/wiom-builder-documents/context/02-workflow-context/netbox-recovery/stages/04-04-proof-verification.md` in place, after independently verifying each one against the code at `/private/tmp/claude-502/-Users-dmw-Claude-wiom-platform-map/65116cbb-dd9d-4701-903d-60e465fbe631/scratchpad/src/` (Technician-App, csp-os-yaml/csp-tas-service, csp-os-yaml/csp-gateway-service, wiom-hub). All 9 were clearly supported by code — none were skipped.

Final word count: 2999 (`wc -w`), within the 3,000-word budget.

**Changelog**

1. **§1 What this stage is** — Added the fourth entry point: the Technician's app also reaches this stage via a photo-primer screen after a *scan failure* (not only its retry screen), opening the same photo wizard. *(Verified: `TechnicianNavHost.kt` `onOcrFailed`→primer→photo graph; `NbrecOcrScanScreen.kt` 7s timeout; `NetboxPhotoViewModel.kt` submits proof.)*

2. **§4 Verdict intake / §6 Records that disagree** — Added that the discard check reads task state only, not verification status, so a later rejection can overturn an automated approval; the attempt record (no longer "pending") is left unupdated and keeps reading approved while the task reads rejected. *(Verified: `VerificationCallbackServiceImpl.java` state-only guard, `handleApproved` leaves state unchanged, `latestPendingVerif` finds nothing once status is APPROVED.)*

3. **§3 Wiom Ops Cannot-do / Queue, §6 Partial completion** — Rewrote "Cannot do": Approve/Reject are gated on verification status (not task state), so a rescue, supersede, exit escalation, 30-day LOST, custody-confirmed recovery, or warehouse return never resets it — these actions stay visible and fail on the terminal guard; only the CSP's own custody-confirmed recovery actually sets Approved. Queue and Partial-completion cross-reference this. *(Verified: `InboundEventProcessingServiceImpl.java` `transitionToTerminal` never touches verificationStatus; `CandidateCommandServiceImpl.java:202` is the only APPROVED setter; wiom-hub `NetboxPickupTicketDetail.tsx` gates on `verification_status === "PENDING"`.)*

4. **§2 step 3 / §6 Late or racing verdicts** — Added `inferred`: the verifier call happens inside the same transaction as the submission, so a fast reply can arrive before commit, be discarded as late, and lose the verdict; a failed transaction after the call leaves the verifier holding an unrecorded attempt. *(Verified: `CandidateCommandServiceImpl.java` `@Transactional` submitProof, synchronous `verificationProvider.submit` before return.)*

5. **§5 table, two rows** — Relabelled "Nothing can finish a task after automated approval" and "Timeout recorded as OPS" from `accidental` to `intent unknown`, since the code comments show deliberate design choices (custody event "may never arrive" is acknowledged; a stated binary SYSTEM/OPS rule already covers the timeout case). Also corrected wording to "nothing *inside the task*" (outside closures can still finish it).

6. **§3 Rejected, attempts left** — Corrected: only automated rejections with a *blank* reason get the generic English text/SYSTEM source; a non-blank verifier reason would show verbatim and be recorded OPS. Noted this is "all seen so far" per a code comment, not a blanket rule.

7. **§6 Verifier absent or down** — Corrected to say the queue shows the task's creation date but not photo wait time, aligning with §3 rather than claiming "no age" at all.

8. **§4 parameters table** — Reject reason length and Hub photo link lifetime changed from "code default / Engineering" to "config default, overridable / Engineering, deployment config," matching their actual env-var-overridable defaults.

9. **§5 table, "Nothing can finish..." row name** and **§6** — tied the overturned-approval mechanism together across Mechanics/Experience/Exceptions with cross-references.

Budget compression (required since corrections added ~380 words to an already near-budget 2994-word card): tightened wording throughout every section — mainly Section 3 (Experience) and the Section 5 table — without dropping any fact, quote, label, or ISS id; one previously-dropped fact ("no readable app creates new legacy rows") was caught and restored during review.