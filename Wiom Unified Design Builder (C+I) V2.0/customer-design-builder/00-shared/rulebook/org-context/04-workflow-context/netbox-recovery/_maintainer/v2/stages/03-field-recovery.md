# Stage 3 · Field recovery: contact, visit, scan or report-unable

DRAFT · as of 2026-10-01 · read with `USING-WORKFLOW-CONTEXT.md` · every claim is `implemented` unless marked.

## 1. What this stage is

The physical part of a Netbox recovery: the CSP (owner or Admin) or a delegated Technician works an owned
pickup task. Entry: task `PENDING_PICKUP` (not yet acknowledged) or `IN_PROGRESS` (acknowledged); Netbox
`CUSTOMER_RECOVERY_PENDING` (still at the home); connection `PENDING_DEACTIVATION`.

| Exit | Pickup task | Netbox custody | Next |
|---|---|---|---|
| Recovery confirmed (task scan, or Netbox-tab custody scan) | `COMPLETED` | `IDLE` in the CSP's own stock | Stages 6, 8 |
| Photos instead of a scan | `VERIFICATION_PENDING` | unchanged | Stage 4 |
| Report-unable | `CANCELLED`, reason `CSP_REPORTED_UNABLE` | `LOST`, reason `NOT_RECOVERED_FROM_CUSTOMER` | Stage 6 |

Side exits that half-move records are in §6.

## 2. Normal path

1. The CSP opens the pickup detail: name and address (task-creation snapshot; if empty, the zone id or
   "UNKNOWN", ISS-NBREC-217), a maps link searching that text, not the saved location (ISS-NBREC-216),
   reward and deduction lines. The door decides the flow (§4).
2. The CSP calls (masked or direct, §4), visits and collects the Netbox. No server record of the visit;
   CSP-app CleverTap events carry the member's location when granted (§4 Evidence).
3. "Start pickup" asks "did you bring back the Netbox?". "Yes" acknowledges if needed (`PENDING_PICKUP` → `IN_PROGRESS`) and opens the scanner.
4. The scanner needs the task's Netbox id, from barcode or label text, in 7-second attempts, unlimited
   retries. A matching barcode is rejected unless enough label words show (ISS-NBREC-204).
5. On a match the app uploads a proof image (blocking: a failed upload shows the fail sheet, §3, and sends
   nothing), then sends recovery-confirmed. TAS completes the task at once; Asset Custody OS then moves
   the Netbox to `IDLE` and signals Compensation OS to pay (₹50 locally; prod UNKNOWN).
6. If scanning keeps failing, "नेट बॉक्स की फ़ोटो अपलोड करें" (upload a Netbox photo) leads to Stage 4.

A Technician does the same from `IN_PROGRESS` (acknowledged at delegation), with the same label-text gate and
7-second attempts, but no frame and no attempt log; only the blank image proves it (ISS-NBREC-209).

## 3. Experience

### CSP (owner or Admin)
- **Sees** a reward line that becomes a hyphen after the display deadline though payout runs longer
  (Stage 6), and a ₹200 deduction warning.
- **Decides:** keep trying, switch to photos, or give up via "wiom को वापस भेजें" (send back to Wiom). After a
  photo rejection the main doors offer only photos (ISS-NBREC-203); the connections door re-offers a scanner.
- **Start and acknowledgement.** Only the primary button's "Yes" asks about possession; the overflow
  resolve, self-assign and delegation acknowledge without asking (ISS-NBREC-104).
- **Sees on a failed scan** one "try again" sheet for every cause; after a label-check rejection the barcode
  already matched, and the tips push the CSP to frame less label text (ISS-NBREC-204).
- **Promised on scan:** "{amount} has been added to your wallet", before Compensation OS decides. **Disagrees:** it also shows on most failed confirmations (ISS-NBREC-181), and
  after a timeout TAS may have completed anyway (ISS-NBREC-201); a rescan then returns Home silently.
- **Report-unable sheet:** five reasons (unreachable, refused, address not found, Netbox damaged, other);
  "the pickup will be taken from you and Wiom will handle it". **Disagrees:** nothing at Wiom takes
  over; the Netbox goes `LOST` and the ₹200 follows. "Task closed" shows before the call returns.
- **Cannot see** whether a call connected or which flow a door opens.
- **Dead ends:** a `FAILED` pickup opens as "status unknown" (ISS-NBREC-92); the overflow resolve is offered
  where the server refuses (ISS-NBREC-99); an acknowledgement already made blocks start (ISS-NBREC-211).

### Technician
Delegated pickups only, never an amount. Same false success on a failed confirmation (ISS-NBREC-186); a
failed report-unable silently goes back (ISS-NBREC-208). Earns no ₹50, bears no ₹200.

### Customer and Wiom Ops team
The customer sees no CSP-side state (Stage 7). Wiom Ops has no report-unable queue, no view of calls or
cross-CSP flags.

## 4. Mechanics and parameters

**Who may act.** Commands check only that the request's CSP id equals the task's; the gateway prefers it to
the token; TAS checks neither token nor assignee.

**Doors.** The app, not the task, picks the flow, by a family label: `NETBOX_PICKUP` (TAS's family) or
`NETBOX_RETURN` (an older label TAS never produces). Both show the same screens; nothing tells them apart
(ISS-NBREC-212).

| Door | Label | Start / resubmit opens | Records touched |
|---|---|---|---|
| Home group card; Netbox-tab Accept Return list; Netbox detail "view pickup ticket" | `NETBOX_PICKUP` | Main path: acknowledge, attempts guard, main scanner; resubmit opens photos | TAS task; blank-image proof |
| Connections view "closing" row | `NETBOX_RETURN`, set by the app | Older pickup flow on its own scanner (same recogniser and gate); no attempts guard | Same TAS task; scan proof is the real camera frame; photo fallback sends the front photo twice |
| Netbox detail "brought back" | none | Older flow's screens, no server call until close, then the walk-in return | Custody only: no payout; task open until a warehouse return completes it with ₹0 (ISS-NBREC-09) |
| Home `NETBOX_RETURN` card; notification overlay | — | Older flow | Dead: the label never arrives |

The older flow exists only in the CSP app; it says "completed" early and can show ₹50 on a path paying nothing (ISS-NBREC-213).

**Acknowledge** is accepted only from `PENDING_PICKUP`, never twice. The CSP app sends it silently
before start or assign, judging from the task copy it holds (on the current feed, the detail fetched at open);
after a refusal it refetches nothing, so start stays blocked until the pickup is reopened (ISS-NBREC-211).
The app proceeds on any success response (scanner, photos or assign), so a server change accepting a repeat
acknowledgement reaches every shipped build without a release. TAS records no actor (ISS-NBREC-210).

**Recovery-confirmed** is accepted from any active state, photos under review included; proof is optional;
only the Netbox id is checked. TAS first looks the customer up synchronously (Connection Lifecycle OS, then
customer backend), untimed, so the app can time out after the commit (ISS-NBREC-201). TAS
commits `COMPLETED`, approves verification and emits its customer-addressed recovery signal (Stage 7) before
Asset Custody OS validates. How completion routes differ in TAS (all stamp method `CSP_PICKUP` except a
warehouse return):

| Route | Stored proof | Verification status | TAS "completed" event | Other mark |
|---|---|---|---|---|
| In-task scan | link (blank image; real frame on the older flow) | approved | no | — |
| Wiom Ops photo approval | null | approved, approved attempt | no | no processed-callback row |
| Custody scan | null | unchanged | yes | frame link on custody's audit row |
| Warehouse return | null | unchanged | yes | method `RETURNED_TO_WAREHOUSE` |

**No actor** is recorded: TAS, its event, custody's audit row and the payout name
only the CSP. Only each app's CleverTap recovery event names the member; the Technician app fires it even
when refused (ISS-NBREC-218).

**Evidence.** Every CleverTap event from a signed-in CSP-app member carries location status, plus coordinates, accuracy, fix age and a mock flag when a fix exists. Code keeps this location out of every Wiom backend. The stored proof is a blank 1×1 image. The CSP app uploads a real frame at the end of every attempt. TAS writes every CSP-app attempt as one log line, never a table: CSP, phone model, OS and app version, expected Netbox, raw barcode and OCR text, result, reason, and a 7-day frame link. Per-CSP, per-phone and per-app-version scan failure rates can be read from it today; log retention and storage lifecycle are UNKNOWN. A different Netbox's id survives only in the raw barcode text (ISS-NBREC-223). CleverTap's scan-attempt event is double-counted in the CSP app and match-only in the Technician app (ISS-NBREC-230). Failed acknowledge and assign commands are also Crashlytics non-fatals (two per failed tap in the CSP app, one in the Technician app), with account, CSP name, device model, OS and app version (Stage 2 §7).

**Contact.** Fetched live, never stored on the task. A call is bridged only for a caller with registered SIM
numbers, in the IVR cohort or under the global flag; otherwise "masked" returns the real number, as does the
app's own fallback (IVR off, no PIN). The pickup context never reaches a server log (ISS-NBREC-179). 
CleverTap logs call taps (not connected calls), the start sheet and "Yes", not "No".

**Report-unable** is allowed only from `PENDING_PICKUP` or `IN_PROGRESS`. TAS keeps the optional text as a
cancellation note, the reason code only in a log line; both apps send the reason to analytics before the
call, refused taps included (ISS-NBREC-39, ISS-NBREC-97). Asset Custody OS moves the Netbox straight to `LOST`
with pre-loss state `IDLE` (found later, it returns to CSP stock), stops carry fee, lowers Netbox Risk
Exposure and cancels the 30-day timer. No loss actor is recorded, but custody's audit trigger
separates this from the 30-day sweep. Compensation OS charges the flat amount
whatever the reason.

**Netbox-tab custody scan** (a separate recogniser) accepts any decoded barcode with no label check (its
comment: gating dropped genuine Netboxes; the captured frame is the anti-fraud control). It uploads that
frame: a recovering Netbox is confirmed (`IDLE`, ₹50, task closed); one mapped elsewhere is blocked and
flagged; a `LOST` one is reconfirmed (charge reversed, no ₹50).

| Parameter | Default | Who can change it | Effect |
|---|---|---|---|
| `max-verification-attempts` | no fallback (2 unused); prod UNKNOWN | Engineering (env) | Once used up, the app also blocks scanning |
| `custody-scan-attempts`, `custody-session-lapse-minutes` | no fallback; prod UNKNOWN | Engineering (env) | Custody-scan attempts, session life |
| `recovery-payout-amount-paise` | local ₹50; prod UNKNOWN | Engineering (env) | Payout, reward line; ₹50 shown on read error |
| `IVR_USER_CONNECTION_ENABLED` plus the IVR cohort | `false` (prod yml); env override UNKNOWN | Engineering; cohort data | Bridged call or real number |
| App IVR flag; call-log sync ask (`csp_call_log_permission`) | remote; off by app default | Engineering, remote config | Direct-number path; call-history sync |
| Scan timeout; "other" text; label-text threshold | 7 s; 3–200 characters; 25% of 27 words | App release | Attempt length; report-unable button; barcode match gate |

## 5. Deliberate or accidental

- Report-unable straight to `LOST`: **deliberate** (a dedicated "CSP escalation" transition). "Wiom
  will handle it" with no follow-up: **intent unknown** (a gateway comment says the takeover state was
  knowingly not built).
- Report-unable refused during photo review: **deliberate** (comment: post-proof states "are not
  short-circuitable by CSP tap"). "Other" text optional on the server: **deliberate** (the rule blocked
  CSPs). Reason code only logged: **intent unknown**. No loss actor: **accidental** (the field's comment
  says every `LOST` records one).
- Found report-unable Netbox goes to CSP stock: **deliberate** (comment: returning it home would reactivate
  an ended connection).
- Recovery-confirmed from any state, proof optional, no actor: **intent unknown** (a state-machine comment
  says only Asset Custody's signal should complete).
- Blank 1×1 proof: **intent unknown** (named "placeholder", yet uploaded).
- "Did you bring it back?" before acknowledging: **intent unknown**.
- Failed confirmation shown as success (both apps): **accidental** (the error branch says "retryable" but
  never reads the result).
- Label-text gate on task-scan barcode matches: **deliberate** per its comment (anti-fraud against copies),
  contradicted by the custody scanner's comment, which rejects the same check. Hindi words never matching:
  **accidental**.
- Member location sent to CleverTap only, never to a Wiom backend, database or log: **deliberate** (a code comment states the rule and a test enforces it).
- Direct number when no PIN, IVR off or outside the cohort: **deliberate** (a comment names the fallback).
  Text-only map link: **intent unknown**.
- No ownership check on contact, walk-in return, custody confirm: **intent unknown** (custody resolve checks
  the holder, confirm does not).
- Walk-in return: not cancellable **deliberate** (undoing would un-deactivate another OS's connection);
  audited from a removed "deployed" move **accidental**; pays nothing **intent unknown**.
- Cross-CSP flags never reviewed: **intent unknown** (a schema comment names a Wiom support queue).
- No CSP-side way to declare a Netbox damaged: **deliberate** (an app comment records product decisions of 2026-09-09 and 2026-09-15 and calls losing "damaged" the cost of the design). A CSP damage declaration reverses that decision.

## 6. Exceptions and failure

- **Customer-caused failure** (unreachable, refused, wrong address, damaged): only report-unable, ₹200
  whatever the reason, no reason stored. *Who handles it:* nobody. *Risk follows control* bites.
- **Not the task's Netbox** (unrecorded swap, Stage 1): the task scan cannot match; a custody scan of
  another CSP's Netbox says "talk to Wiom support", a flag nobody reads. *Who handles it:* nobody.
- **Genuine Netbox, scan keeps failing** (ISS-NBREC-204): pushed into photo review like a CSP without it. *Who handles it:* nobody.
- **False success.** The task stays open; if the 30-day sweep runs, ₹200 is charged while the CSP holds
  the Netbox; a custody scan reverses it, no ₹50. *Who notices:* nobody until a deduction push.
- **Rescue lands first.** A later scan goes Home silently; the CSP holds a Netbox custody places at the
  home. *Who handles it:* nobody (Stage 5).
- **Partial completion.** TAS records recovery before custody agrees; if custody refuses, records disagree,
  no ₹50, no reconciliation. A commit hidden by a timeout looks like a false success (ISS-NBREC-201).
- **Report-unable by mistake.** Irreversible in TAS. A later custody scan returns the Netbox to CSP stock
  and reverses the ₹200; "मिल गया" (found it) is refused once collected. Wiom Ops re-raises only via the
  Blocked-pickup correction (Stage 6).
- **Netbox-tab entries that half-move records.** *Walk-in return* (§4 Doors; ISS-NBREC-44, ISS-NBREC-09):
  non-cancellable, never ₹50.
  *Loss declaration* on a recovering Netbox (no button; a direct call works): priced as a custody loss, task left open.
  *No CSP way to record condition.* Report-condition is never offered on a recovering Netbox (custody has no edge from recovery to awaiting hand-back). On CSP stock or awaiting hand-back the app's "lost" action opens mark-lost, not the condition picker; "damaged" appears only if the mark-lost preview fails, and then runs a plain return (§5).
- **Abuse possible today.** Charge or close another CSP's pickup (ISS-NBREC-18), confirm another CSP's
  Netbox (ISS-NBREC-60), pull any Netbox into a return (ISS-NBREC-21), read real numbers (ISS-NBREC-22);
  close one's own pickups for ₹50 without the Netbox.
- **Records that disagree.** No server-stored reason, loss actor or confirming member.

## 7. Work and cost today

| Actor | Effort | Money |
|---|---|---|
| CSP | Calls (own minutes when direct), travel, scan retries, photos | +the payout; −₹200 from the CSP Security Deposit on report-unable |
| Technician | Same field work | None |
| Wiom Ops team | Alternate numbers; Blocked-pickup corrections; no follow-up queue | — |

**Who owns each truth a change would touch.** TAS: task state, acknowledgement, proof reference,
cancellation note. Asset Custody OS: holder, location, `LOST` reason and actor, cross-CSP flags,
custody-scan frame. Compensation OS and Payment Settlement OS: money and collection. Customer record and
calling service: numbers, call records. CleverTap only: report-unable reason, acting and confirming member,
call taps, member location at each tap. Scan attempts: TAS log lines (per attempt: CSP, phone model, app version, frame link), stored frames, CleverTap. Client command failures: Crashlytics.

## 8. Upstream and downstream

**Feeds it.** Stage 2's owned task, Stage 1's Netbox and the task-creation customer snapshot (a swap or
stale address shows up here). **Why it exists:** the scan is the only evidence step before money moves.

**Reusable, absent here.** TAS's install module: a per-task call-attempt log, slot confirmation, a
server-checked doorstep code (happy code), navigation by coordinates. Support Resolution OS: a platform
takeover (a platform-owned task with a response SLA); NBREC has none (ISS-NBREC-161). Asset Custody OS: a
condition classification on the custody record (ops-only, no caller; ISS-NBREC-163).

**Depends on it.** Stage 4 (photos); Stage 5 (rescues race it); Stage 6 (payout, ₹200, reversals); Stage 7
(customer refund **not** triggered here); Stage 8 (stock with carry fee; connection open until a
warehouse return).

## 9. Issues here

- **Trust:** ISS-NBREC-18, ISS-NBREC-20, ISS-NBREC-21, ISS-NBREC-60, ISS-NBREC-191 (no ownership or proof
  check) · ISS-NBREC-22, ISS-NBREC-175 (real numbers).
- **Scan:** ISS-NBREC-41 blank proof · ISS-NBREC-42 weak against fakes · ISS-NBREC-204 rejects genuine Netboxes · ISS-NBREC-181, ISS-NBREC-186 false
  success · ISS-NBREC-201 hidden completion · ISS-NBREC-209 Technician no frame · ISS-NBREC-114 no connection id · ISS-NBREC-218 no confirming
  member · ISS-NBREC-216 text-only map link · ISS-NBREC-223 log loses gate reason · ISS-NBREC-230 scan event double-counted.
- **Start and doors:** ISS-NBREC-104 "start" means "in hand" only on the primary button · ISS-NBREC-211 stale acknowledgement blocks start · ISS-NBREC-212
  two flows by door · ISS-NBREC-213 older flow's false "completed" · ISS-NBREC-44 older flow.
- **Report-unable:** ISS-NBREC-05 immediate `LOST` and ₹200 · ISS-NBREC-39 reason not stored · ISS-NBREC-113 no actor ·
  ISS-NBREC-97 "closed" early · ISS-NBREC-173 client-only rule · ISS-NBREC-208 Technician failure silent.
- **Netbox tab:** ISS-NBREC-09 walk-in pays nothing · ISS-NBREC-10 declaration priced as custody loss · ISS-NBREC-133 optimistic
  state (latent) · ISS-NBREC-197 cross-CSP flags unread.
- **Screens, contact:** ISS-NBREC-92 "status unknown" · ISS-NBREC-99 resolve offered where refused ·
  ISS-NBREC-179 no per-pickup call record.

Nearby: ISS-NBREC-203, ISS-NBREC-01, ISS-NBREC-19, ISS-NBREC-38, ISS-NBREC-63, ISS-NBREC-210.

## 10. Known vs assumed

**Implemented:** each option's money and ordering cost is in core mechanic 4. **Not proof of
recovery:** a `COMPLETED` task, a `CSP_PICKUP` method, a payout, a success analytics event.

**Open questions**
1. Do production timers run (does silence ever cost money)? How often do report-unable events carry a location fix near the address?
2. Should a customer-caused report-unable cost ₹200, and should the reason be kept?
3. Is masked calling on in prod, how many calls are masked, is call-history sync on?
4. How long are scan-attempt log lines and scan frames kept; can they settle disputes? Failed-attempt frames can show whether the CSP held the right Netbox.
5. Which doors do CSPs use; how often does the older flow complete pickups?
