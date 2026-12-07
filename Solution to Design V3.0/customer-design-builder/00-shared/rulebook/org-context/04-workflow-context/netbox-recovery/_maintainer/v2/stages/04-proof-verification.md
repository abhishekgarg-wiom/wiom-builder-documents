# Stage 4 · Photo proof and verification

DRAFT, not LOCKED · as of 2026-10-01 · read with `USING-WORKFLOW-CONTEXT.md`. Section labels apply unless a claim carries its own.

## 1. What this stage is

`implemented`. Starts when the CSP (or a delegated Technician) sends two photos instead of a scan match, and
TAS moves the pickup task from `IN_PROGRESS` to `VERIFICATION_PENDING` with verification status `PENDING`.
Ends when a verdict or an outside event moves the task on.

Entry points: the CSP app photo wizard (after a scan timeout, or "resend photos" after a rejection), the older
pickup flow's photo fallback (Stage 3, Doors), and the Technician's app.

| Exit | Task | Next |
|---|---|---|
| Wiom Ops approves in Wiom Hub | `COMPLETED`, method CSP pickup, no proof reference | Netbox to `IDLE`, ₹50 (Stage 6) |
| Verifier approves | stays `VERIFICATION_PENDING`; app display state `VERIFIED` | stuck (ISS-NBREC-02) |
| Rejection, attempts left | `IN_PROGRESS`, reason `VERIFICATION_REJECTED_RETRY` | photos again only; the CSP app never re-offers the task scan (ISS-NBREC-203); the Netbox-tab custody scan remains |
| Rejection at the cap | `IN_PROGRESS`, reason `VERIFICATION_REJECTED_FINAL`, not actionable | dead end (ISS-NBREC-03) |
| Verifier timeout | treated as a rejection | rows above (ISS-NBREC-04) |
| Outside: custody scan / warehouse return / rescue / supersede / 30-day LOST | `COMPLETED` / `CANCELLED` / `FAILED` | Stages 5, 6, 8 |

Report-unable is refused from `VERIFICATION_PENDING`.

## 2. Normal path

`implemented`.
1. The CSP takes a front and a back photo, reviews them and taps "जांच के लिए भेजें" (send for checking). The
   app uploads both, then submits.
2. TAS checks the request's CSP, `IN_PROGRESS`, attempts below the cap, and storage links; it counts the
   attempt **now**, records it (number, time, photos), moves the task to `VERIFICATION_PENDING`, marks it
   not CSP-actionable and raises its attention mark.
3. TAS posts the Netbox id, both photo links, an OCR flag and the attempt number to the external verifier,
   ignores any verifier error, and arms the verification timeout (only if its scheduler is on). `inferred`:
   the call sits inside the submission's transaction, so a fast reply can be discarded as late, and a
   failed commit leaves the verifier holding an unrecorded attempt.
4. A verdict arrives one of three ways: a verifier callback, a Wiom Ops decision in Wiom Hub (only while
   verification is `PENDING`), or a timeout filing a synthetic rejection.
5. **Wiom Ops approve:** TAS marks the attempt approved and completes the task in the same action, then sends
   Asset Custody OS the recovery-confirmed command, moving the Netbox to `IDLE`; Compensation OS pays the
   ₹50 recovery credit (Stage 6). Events: verification-approved (task still under review), then
   recovery-confirmed; never TAS's completed event, which only custody-driven closures emit (ISS-NBREC-221).
6. **Rejection:** back to `IN_PROGRESS`. With attempts left the CSP can only resubmit photos from the task:
   the CSP app routes every task entry to the photo wizard (the Technician's app differs). At the cap the
   task stays open but nothing in the CSP app can finish it.

## 3. Experience

### CSP (owner and Admins)
- **Entering** `implemented`. The scan-timeout fallback; no quality check, no location (ISS-NBREC-107).
- **Waiting** `implemented`. Banner and card say "being checked". Action bar, deadline and report-unable are
  hidden; reward line "-"; no time promised, no push for either verdict. The detail carries the submission
  time but renders it nowhere.
- **After automated approval** `implemented`. A green "Netbox verified" banner reads as done, yet no ₹50 arrives, the home card still says
  "being checked" (ISS-NBREC-103), and "Ticket resolve करें" fails with an "acknowledge failed" toast. The
  only working exit isn't suggested.
- **After Wiom Ops approval** `implemented`. Task reads "recovery complete", no amount; the ₹50 credit push is
  the only notice.
- **Rejected, attempts left** `implemented`. Both the main button and the overflow resolve open the photo
  wizard; the scan is not offered (ISS-NBREC-203). The banner shows the stored reason verbatim; automated rejections with no reason read "Photos unclear — please resubmit"
  (all so far). A timeout shows the raw code (ISS-NBREC-04). The group card jumps to the
  top with "resend photos". The attempt-count line is commented out, so tries left are invisible.
- **Rejected at the cap** `implemented`. "Photo verification failed" plus the reason, and "Wiom is looking
  into it" — nobody is (ISS-NBREC-03). The home line still says
  "resend photos" (ISS-NBREC-91). Start and the scan are blocked ("attempts used up"). Decision left `inferred`: report unable for the ₹200, find the custody scan, or wait for a
  LOST that may never come (ISS-NBREC-01).
- **Delegated pickups** `implemented`. A delegating owner sees "{name} डिवाइस लेने गए हैं" ({name} has gone to
  collect it), not the rejection banners.

### Technician
`implemented`. Pending: "being checked — nothing left to do". After automated approval: "Netbox pickup
successful", though it isn't. A retry rejection opens the retry screen with the reason. A final rejection opens only the
ordinary in-progress screen "पिकअप चालू है" (pickup in progress), button "पिकअप पूरा करें" (complete pickup)
going to the scan; TAS accepts a scan from there, so the Technician can finish where the owner cannot
(`inferred`). Scan failures there show as success (ISS-NBREC-186).

### Wiom Ops team
- **Queue** `implemented`. Wiom Hub "Netbox Pickup Tickets", paged newest-created first (fixed server-side, no
  sort option), so the oldest waits fall to later pages. The Hub's state dropdown has no review state, so photo
  work is found via verification status, which also lists tasks closed outside review. Server-side the list
  already filters by Netbox id, CSP id or name, verification status and any task state, review included, so
  combining state and verification status separates the buckets with no new query. The list carries only
  creation time; the submission time exists on the task but not in the list, so no wait time is visible.
- **Decision** `implemented`. The detail shows task id, CSP, Netbox id, state, attempt count and the latest
  two photos — no customer, address, earlier attempts, capture place or time — so the reviewer can only
  compare the label with the Netbox id. The approve prompt doesn't say approval completes and pays. Success
  shows a toast and refreshes the list; a failure shows the server's error text as a toast, so a refused
  approval is visible, not silent.
- **After automated approval** `implemented`. The list shows a green "Approved" verification chip and the raw
  state `VERIFICATION_PENDING` (the Hub's state labels omit review); the detail shows no Approve or Reject, so
  the stuck task reads as done and offers no action (ISS-NBREC-234).
- **Photo links** `inferred`. Signed at list load for 900 seconds (code default); then "No Image", while
  Approve stays live.
- **Reject** `implemented`. The dialog needs only a non-blank reason; the server needs 10–500 characters, so
  a short reason fails after the dialog closes (ISS-NBREC-169). The typed reason is the CSP's only
  diagnosis. The dialog's example text is the system's generic reason, "Photos unclear — please resubmit",
  inviting reviewers to reuse it (`inferred`, ISS-NBREC-205).
- **Cannot do** `implemented`. Approve and Reject show only while verification status reads pending, which
  closures elsewhere (rescue, supersede, exit, 30-day LOST, custody scan, warehouse return) never reset, so
  both appear on closed tasks and fail. After automated approval they are hidden; TAS's guard refuses the
  override only if the detail was opened while still pending (ISS-NBREC-02). Final rejection leaves no action (ISS-NBREC-03). No approver is recorded (ISS-NBREC-59).
- **Legacy "Pickup Tickets"** `implemented`. A second screen reviews legacy pickup rows: human only, cap of
  2; cap-out asks the legacy task service to force-close, but the legacy resolution that produces is
  UNKNOWN (that service isn't readable); neither screen touches the other's record (ISS-NBREC-77). Whether
  new rows are still produced is UNKNOWN.

### External photo verifier
`implemented`. Receives the Netbox id, two photo links, the OCR flag (always false) and the attempt number;
answers with APPROVED or REJECTED and an optional reason. Who runs it, and whether it's configured in
production, is UNKNOWN (ISS-NBREC-43). `reported (code comment + migration)`: every pre-existing REJECTED row
carries the substituted blank-reason text, so the automated path has returned verdicts somewhere.

## 4. Mechanics and parameters

`implemented` unless labelled.
- **Attempts** are counted at submission. Retry or final is decided at rejection time: final when attempts
  reach the cap.
- **Verdict intake.** Callbacks are de-duplicated by callback id. The discard check reads task state only,
  not verification status, so a later rejection after an automated approval is still accepted — the task
  moves on but its attempt record keeps reading approved (section 6). A callback carries no attempt number and applies to the latest pending attempt, so a late
  verdict on an earlier attempt can land on the current one (`inferred` as a field case).
- **Who rejected.** The source is SYSTEM only when a blank automated reason is replaced by generic text;
  every other rejection, timeout included, is OPS (ISS-NBREC-04). Approvals carry no source. The source, not the text, separates them;
  historical rows outside its backfill have none (ISS-NBREC-205).
- **Approval.** Automated approval sets the status, cancels the timeout and publishes an unconsumed event:
  the same verification-approved event an Ops approval publishes; in events only a "manual-override-" prefix on
  the causation id tells them apart. In records, an Ops approval completes the task in the same transaction and
  writes no processed-callback row; an automated one leaves the task under review and writes one.
  Wiom Ops approval also completes the task, before Asset Custody validates (ISS-NBREC-38).
- **Conflicting writes.** A version check on the task makes one of two racing verdicts fail (`inferred`); no
  money moves here (Stage 6).

| Parameter | Default | Who can change it | Effect |
|---|---|---|---|
| Verification attempt cap (`max-verification-attempts`) | 2 field value, never applies; no fallback; prod UNKNOWN | Engineering | Retry versus final rejection |
| Verification timeout (`verification-timeout-hours`) | 48 h field value, never applies; prod UNKNOWN | Engineering | Automatic rejection |
| TAS scheduler flag | off (prod yml) | Engineering, deployment env | Whether timeouts exist (ISS-NBREC-01) |
| Reject reason length | 10–500, config default, overridable | Engineering | Wiom Ops reject accepted or refused |
| Verifier address and key | local fallback, empty key | Engineering | Whether a verifier exists at all |
| Hub photo link lifetime (`nbrec.photo-presign-ttl-seconds`) | 900 s, config default, overridable | Engineering | How long the reviewer can see the photos |
| Legacy attempt cap | 2 (in-repo config) | Engineering | Legacy force-close |

## 5. Deliberate or accidental

| Behaviour | Label | Code signal |
|---|---|---|
| Automated approval is advisory | `deliberate` | A comment: completion belongs to custody; approval stays a quality signal |
| Nothing inside the task can finish it after automated approval | `intent unknown` | A comment notes the custody event "may never arrive"; nothing shows the stall is intended. The override is blocked by TAS's status check (verification must be pending) and by Wiom Hub's matching button gate |
| Wiom Ops approval completes at once | `deliberate` | A comment: Wiom Ops intervention short-circuits the two-step flow rather than wait for custody |
| Approve/reject gated on verification status, not task state | `intent unknown` | A guard checks only that verification status reads pending; nothing addresses a task closed elsewhere |
| Report-unable refused after proof | `deliberate` | A code comment: post-proof states must complete the review pipeline |
| Final rejection leads nowhere | `accidental` | Code logs "Wiom follow-up"; no consumer, no escalation task; the app's own line is commented out |
| App blocks the scan after a final rejection | `accidental` | The used-up check runs before the scan branch, though scanning uses no photo attempt |
| Retry rejection routes to photos, not the scanner | `intent unknown` | Start-work routing keys on the reason code; no comment |
| Blank automated reason replaced by generic text | `deliberate` | A comment: the provider has never sent reasons; the substitution keeps the integration working |
| Timeout recorded as OPS | `intent unknown` | The same comment's rule (only the substitution is SYSTEM) puts it in OPS; no sign it was considered |
| Timeout files a rejection using an attempt | `deliberate` routing; attempt use `intent unknown` | A comment routes it through the normal rejection flow; the attempt was counted at submission |
| No capture location | `deliberate` | A comment forbids wiring phone location pending a product and consent decision |
| OCR flag never sent | `accidental` | The app tracks it but the call has no parameter for it |
| Older flow sends the front photo twice | `accidental` | Its manual fallback passes the front photo as the back (ISS-NBREC-44) |
| Verdict applied to the latest pending attempt | `intent unknown` | The callback has no attempt field |
| No push on any verdict | `intent unknown` | No mapping in the notification service |

## 6. Exceptions and failure

- **Verifier absent or down** `implemented`. Submission errors are swallowed. Scheduler on: each timeout
  uses an attempt, maybe ending in the final dead end. Off (in-repo production): the photo waits for a Wiom
  Ops user to open it. Who handles: Wiom Ops if they look, otherwise nobody.
- **Approved but stuck** `implemented`. Exits are outside the task: a Netbox-tab custody scan, a warehouse
  return, a rescue. A 30-day sweep instead puts the Netbox LOST and charges the CSP ₹200 despite approved
  photos. Who handles: nobody; no alert exists.
- **Final rejection** `implemented`. The CSP pays ₹200 by report-unable, finds the custody scan, or waits;
  nobody at Wiom is told. A delegated task can still be scanned from the Technician's app (`inferred`).
- **Late or racing verdicts** `inferred`. A verdict after a Wiom Ops decision is discarded; one after a CSP
  resubmit applies to the new attempt; two at once leave one in error.
- **Records that disagree** `implemented`. Wiom Ops approval marks TAS complete before custody agrees; if
  custody has already moved (a CSP loss declaration, say), TAS says recovered while custody says LOST
  (ISS-NBREC-38) — as does an overturned automated approval, between the task and its attempt record
  (Mechanics, Verdict intake). TAS-route photos never reach custody (ISS-NBREC-174).
- **Partial completion** `implemented`. An upload failure sends nothing. A rescue or supersede mid-review
  cancels the task; photos remain unreviewed, with Approve and Reject still shown (Wiom Ops, Cannot do).
- **Abuse openings.** `inferred`: no capture location, time or customer is shown, so any photo of the right
  label suffices. `implemented`: the approve/reject endpoint authenticates no user and records no approver
  (ISS-NBREC-59); the screen opens for any Hub user (ISS-NBREC-136). `inferred`: the verifier callback
  enforces only a no-op permission check (ISS-NBREC-19), so anyone reaching TAS could post a verdict.

## 7. Work and cost today

- **CSP or Technician** `implemented`. Two photos per attempt; an open-ended wait; after automated approval
  or final rejection, a custody scan to find, or the ₹200 itself.
- **Wiom Ops team** `inferred`. Automated approval never completes a task, so every photo completion needs a
  person, with no wait-based ordering, expiring links, retyping and two screens.
- **Which system owns each truth.**

| Truth | Owner |
|---|---|
| Attempts, verdicts, reasons, source | TAS (verification records) |
| Task completion | TAS, ahead of custody |
| Netbox custody after approval | Asset Custody OS |
| ₹50 and ₹200 | Compensation OS, Payment Settlement OS (Stage 6) |
| Photos | Storage, referenced only from TAS |
| Legacy review rows | the legacy pickup service |
| Attempt cap, timeout, verifier address | Engineering config |

A change here touches TAS's verdict path, Wiom Hub (its button gate mirrors TAS's guard; change both), both apps, and Asset Custody if completion moves.

## 8. Upstream and downstream

- **Fed by** Stage 3: a timed-out scan (or a label-text rejection, ISS-NBREC-204) routes the CSP here; a retry rejection loops back. Why it exists (`inferred`):
  proof for the ₹50 when a scan can't match the Netbox.
- **Feeds** Stage 6 (approval leads to the ₹50; a stuck task can lead to the ₹200), Stage 8 (the Netbox is
  `IDLE` in the CSP's stock), and Stage 3 only via the Netbox-tab custody scan. Stage 5 can cancel the task
  mid-review; approval doesn't trigger the customer security deposit refund (Stage 7).
- **Depends on** the verifier, the TAS scheduler, Wiom Ops attention and the home card rules.

## 9. Issues here

- **Dead ends:** ISS-NBREC-02 automated approval deadlocks; override refused · ISS-NBREC-03 final rejection,
  no finish path, nobody told · ISS-NBREC-203 after a rejection, photos only, never the scan.
- **Verdicts:** ISS-NBREC-01 timeout off in prod config · ISS-NBREC-04 timeout recorded as human rejection,
  spends an attempt · ISS-NBREC-43 verifier untrustworthy · ISS-NBREC-205 Hub example equals system text.
- **Records:** ISS-NBREC-38 TAS completes before custody · ISS-NBREC-221 completion event gaps · ISS-NBREC-45 echoed command always rejected ·
  ISS-NBREC-174 TAS-route proof never reaches custody · ISS-NBREC-98 timeline omits approval and closing ·
  ISS-NBREC-44 older flow sends one photo twice · ISS-NBREC-107 no location, no OCR flag.
- **Screens:** ISS-NBREC-91 "resend" after final rejection · ISS-NBREC-103 approved counts as "being
  checked" · ISS-NBREC-234 Hub shows approved-but-stuck as done, no action · ISS-NBREC-77 two Hub screens, two records · ISS-NBREC-136 Hub screen over-open ·
  ISS-NBREC-169 reject dialog skips length rule · ISS-NBREC-59 approve/reject authenticate nobody.

## 10. Known vs assumed

- `implemented`: state moves, attempt rules, screens, absence of pushes and follow-up. `inferred`: link
  expiry, misapplied or racing verdicts, the Technician's scan escape, Wiom Ops load.
- Open questions:
  1. Is a verifier live in production, and what share of verdicts does it give?
  2. Is the TAS scheduler on in production? What are the live attempt cap and timeout?
  3. How many tasks sit approved-but-open or finally rejected, for how long?
  4. Who on the Wiom Ops team watches the Hub queue, how often?
  5. Are legacy review rows still produced?
