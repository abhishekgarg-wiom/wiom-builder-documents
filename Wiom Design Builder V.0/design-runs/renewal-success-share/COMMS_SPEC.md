# Comms Spec — renewal-success-share

Stage: comms (OUT-OF-APP MESSAGES). Scope: the campaign's shape — sequence, cadence, structure,
payload — for every message this journey sends beyond the app's own screens. Channel and
intensity are consumed from `ATTENTION_SPEC.md` (R-1…R-4); final Hindi strings are consumed by
the copy discipline downstream (see CM-STRINGS). Nothing here is a screen, a component, or a
string.

Inputs read: `JOURNEY_MAP.md` (states + the share edge), `PERSONA_BRIEF.md` (CSP = sender;
customer = receiver of the shared acknowledgement), `ATTENTION_SPEC.md` (R-2 disciplined
silence, R-3 bell + ≤2a unseen-success push ceiling, R-4 failure silence), `CODE_TRUTH_REPORT.md`
(rows 17, 19 — share mechanics, absent artifact), `TERM_RULING.md` (रसीद / रिचार्ज रसीद),
`wiom-csp-app-jul28/Install_and_Service_communication.xlsx` (conflict check, §1.4 below),
`wiom-csp-app-jul28/docs/BACKEND_SUPPORT_NOTIFICATIONS.md` (BSN §1.1/§1.5/§3.2 payload
conventions), shipped share code (`feature/installation/.../IspAccountActions.kt:88-158`,
`feature/pathshala/.../PathshalaScreen.kt:163,465-494`).

---

## 1. Message ladder

### 1.1 Ladder table

| # | trigger state | audience | channel (per attention ruling) | timing/cadence | message intent (NOT copy) | structure (slots) | deep link / KV payload | expiry/supersede rule |
|---|---|---|---|---|---|---|---|---|
| **M1** | `renewal-success` — success state, per confirmed customer; also E3 re-entry mode | **Customer** (Bharat-baseline reader, ~10s patience; family co-audience) — sent *by the CSP from their own WhatsApp identity*. The CSP's own thread copy is the sender-side durable record | **WhatsApp, direct intent** — CSP→customer share, user-initiated. Not an interrupting Wiom surface, so outside attention arbitration by nature; consistent with R-2 (the owning surface offers it, nothing interrupts). Mechanics per shipped precedent §1.2 | On tap, at the doorstep moment; **re-share always allowed, any number of times** (idempotent artifact — same ref id, so duplicates are self-evidently the same document); retrievable via E3 within the bell's 7-day persistence window | "Your recharge is recorded — here is your रिचार्ज रसीद. Keep this message; it is your proof." Benefit-first, no promise the system cannot keep (§1.3 claims discipline) | **Image artifact + text**, slots in §1.3. Degraded forms M1a/M1b below | No app deep link in the message (customer may not have any Wiom app; the artifact must be self-sufficient). Share intent payload: `ACTION_SEND`, `image/jpeg` + `EXTRA_TEXT`, FileProvider URI, `setPackage("com.whatsapp")` (§1.2) | **No expiry — by construction.** The artifact asserts only past-tense facts (cash received, claim recorded, timestamp, ref id) that can never become false, so it cannot outlive its truth (hard rule R3 satisfied structurally). No supersession between months: recurring monthly रसीद in the same thread are distinguished by date + ref id. Dispute case → §1.3.4 + CM-DISPUTE |
| **M1a** | `renewal-success` → `artifact-degraded` (image render/fetch unavailable) | Customer | WhatsApp, direct intent, **text-only** (`text/plain`) | Same as M1 | Same intent; text alone must carry the full proof payload | Text slots T1–T3 (§1.3.2) **+ the image-only fields folded into text** (amount included here — the privacy trade in §1.3.3 is accepted for the degraded form because proof-value beats preview-privacy when the image is impossible; first line stays amount-free) | Same intent mechanics, no `EXTRA_STREAM` | Same as M1 |
| **M1b** | `renewal-success` → `share-unavailable` (WhatsApp missing / intent fails) | Customer (via CSP's manual relay) | **Clipboard copy** of the M1a text + in-app guidance — shipped fallback precedent (`IspAccountActions.kt:147-157`). Whether a system-chooser path is added instead is ui-elements/spec-author's call; this ladder guarantees only that the text form always exists | Same as M1 | Same intent | M1a text | n/a (clipboard) | Same as M1. Note: the shipped fallback toast is hardcoded English — precedent flaw, do not copy; fallback guidance string goes through CM-STRINGS |
| **B1** | Release success recorded server-side (every confirm event, seen or unseen) | **CSP** | **Bell item** — placement ruled by attention R-3 (lightweight record, routing only; the one home-adjacent surface doctrine admits). Listed here because its payload/deep-link draft is comms + spec-author per AT-NOTE-2 | On event; same-`event_type` grouping within 1h → one grouped item ("N रिचार्ज confirm" shape — BSN §1.1 already shows the "5 नए रिचार्ज" grouped convention); 50-item cap | "Confirm recorded — रसीद ready to share" retrieval record; count when grouped | BSN §1.1 item shape: `source_class: TASK_EVENT`, `event_type` (naming = spec-author, e.g. `RECHARGE_CONFIRM_RECORDED`), server-composed `title`/`body` (intents §4), `grouped_count`, `group_key` | `deep_link` → `renewal-success` re-entry mode for the confirmed set (route does not exist today → **CM-ROUTE**); depends on J-BACKEND-RECENT recent-set contract | Read item persists greyed **7 days** (BSN §1.5 — this doctrinal window is E3's expiry; after it, retrieval is J-HISTORY's problem, not a message's). Tap after backend recent-set expiry must land safely (route guard → `recharge-customer-list`) |
| **M2** | **Unseen success** (journey EC-2): release success recorded AND no `renewal-success` render ack within grace window | **CSP** | **Push, silent — UAF 2a ceiling** per attention R-3 ("unseen-success case only"). Whether it fires at all and when = this spec | **T+5 min** after release success with no seen-ack (window rationale §2.2); **one send per confirm event**; events within the 1h grouping window collapse into one push with updated count; **daily cap 2** — further unseen events ride B1 only; no reminders, no re-sends | "Your confirm is recorded — the रसीद is ready when you want to share it." Calm record-keeping frame; **no congratulation** (Constitution §5), no urgency, no fear | Title + body slots (§4); count only when grouped | BSN §3.2 FCM **data** message: `attention_level: "2"` (delivered silent = 2a; silent-channel mechanics are client-side), `source_class: "TASK_EVENT"`, `event_type` same as B1, server-composed `title`/`body`, `deep_link` same target as B1 (**CM-ROUTE**), `belief_break: "false"`. Note: this is the BSN transactional path, **not** the CT KV route (`page_name`/`execution_id`/`batch_id`/`deadline_at` per `CtPageName.kt` / `PendingRoute`) — which push path is live in `WiomFirebaseMessagingService` needs code-truth verification → folded into CM-ROUTE | **FCM TTL = 1h**: undelivered past TTL → dropped, never arrives stale (bell remains the durable record). **Cancel-on-seen**: seen-ack before send → scheduled push cancelled; seen after delivery → app clears the notification on `renewal-success` render (client mechanic, noted for spec-author/ui-builder). Superseded by a newer grouped push for the same window (replace, not stack) |

### 1.2 M1 channel mechanics (per shipped precedent — the richest one, CODE_TRUTH row 17)

Adopted from `IspAccountActions.shareCustomerDetailsOnWhatsApp` (installation), the image+text
precedent: `Intent.ACTION_SEND`, `type = image/jpeg` when the artifact exists else `text/plain`,
`EXTRA_TEXT` always populated (text must survive even when the image rides along),
`EXTRA_STREAM` via FileProvider cache URI + `FLAG_GRANT_READ_URI_PERMISSION`,
`setPackage("com.whatsapp")` (recipient chosen inside WhatsApp's picker — journey EC-7 accepts
this), `ActivityNotFoundException` → M1b. The pathshala `wa.me` pattern is **not** used: wa.me
carries text only and requires a target number; the artifact is the point here. No system share
sheet (none shipped; adding one is not this lane's call).

**Artifact production is a capability gap:** no compose-to-bitmap share exists anywhere in the
app (CODE_TRUTH row 17 greps). Two viable mechanisms, choice not mine: (a) client renders the
रसीद card to bitmap (new code), (b) backend returns a pre-rendered image URL fetched like the
Aadhaar presigned-URL precedent (`AadhaarDownloader.fetchBitmapFromUrl`, already shipped). The
journey's constraint binds either way: `renewal-success` renders without a gating fetch, and the
**text form must always be shareable** (M1a) regardless of artifact availability → **CM-ARTIFACT-MECH**.

### 1.3 M1 payload structure

#### 1.3.1 Image artifact — field slots (all values server-composed display-ready fields per the renderer doctrine; contract = spec-author)

| slot | content intent | rule |
|---|---|---|
| A1 | Wiom brand mark + artifact title (term ruled: **रिचार्ज रसीद**, TERM_RULING 2026-08-27) | Term binds once glossary locks (L-2/L-3 pending) |
| A2 | Customer name as registered | Names the artifact's owner — EC-7 wrong-thread self-evidence |
| A3 | Date + time of the confirm | Anchors every claim to a moment |
| A4 | **Amount collected (₹, whole rupees) — IMAGE ONLY** (never in text; §1.3.3). This is the **cash the customer paid** — plan price. **Commission never appears on any customer-facing slot** — it is CSP-private (mirror of push privacy rule R5) | Hard rule |
| A5 | Reference id (`rechargeTicketId` / `rechargeReferenceId` — data exists, never surfaced; CODE_TRUTH row 19) | The dispute-proof anchor serving *both* parties; answers "सही जगह गए?" |
| A6 | Issuer line: CSP name/firm | The रसीद is fundamentally "this CSP received your cash and it is recorded with Wiom under ref A5" — the CSP is the accountable node (Constitution ~L146–150) |
| A7 | *Conditional:* plan / validity period — **only if the release response asserts it** | Claims discipline below; availability per state = server schema (spec-author), per journey H-3/H-4 |

**Claims discipline (journey H-3/H-4, shipped OQ-5 gap must not be reproduced):** the artifact
asserts only (i) cash received by the CSP, (ii) confirm recorded on the Wiom side, (iii) when,
(iv) under what reference. It never asserts portal-side success, internet continuity ("नेट चलेगा
till X") unless the server explicitly returns that field, and never anything about commission.
This is what makes the no-expiry rule in the ladder true.

#### 1.3.2 Text — slots (rides with the image; alone in M1a/M1b)

| slot | content intent | envelope |
|---|---|---|
| T1 | First line: recharge-recorded intent + customer name | ≤ ~35 Devanagari graphemes — this line is what the recipient's lock screen / notification preview shows; **amount-free by rule** |
| T2 | Date + reference id intent | one short line |
| T3 | Keep-this-message intent — the message itself is the proof, benefit-first ("यह आपकी रसीद है" framing territory), no CTA, no link | one short line |
| — | Total | ≤ ~300 chars; 10-second read; 10-year-old Hindi (PERSONA §4 receiver baseline) |

#### 1.3.3 Lock-screen privacy (rule R5 applied to the recipient's phone)

The customer's notification preview renders the **text** (first line) and a "photo" glyph; the
image opens behind the tap. Therefore: **amount lives on the image only; the text never carries
it** (M1 form). Customer's own name in T1 is not a leak in their own thread — and in a
wrong-thread send it is the instant tell (EC-7 mitigation). Residual: newer WhatsApp versions
can show a small image thumbnail in the notification — the amount's size/placement on the
artifact should be illegible at thumbnail scale; that is a within-artifact layout concern →
noted for hierarchy/ui-elements, not specced here. M1a (text-only) knowingly trades this rule
for proof-value — recorded as a deliberate exception, not an oversight.

#### 1.3.4 Disputed batch — why the रसीद survives it

A delivered WhatsApp message cannot be recalled, edited, or expired by Wiom. The ladder
therefore never lets a perishable claim ride M1: if the batch is later disputed or reversed
(ops action, customer claims non-payment, wrong-row confirm surfacing late), the artifact's
past-tense record — *this CSP received cash, recorded at time T under ref R* — remains true and
becomes **evidence for whichever party is right**, which is exactly what a रसीद is for. No
automated correction/retraction message can be specced: no dispute state exists in the journey
(backend contract is all-or-nothing, J-PARTIAL), and no attention ruling covers a
correction-class event. If a reversal lifecycle ever ships, its correction ladder needs a
journey state and an attention ruling first → **CM-DISPUTE**.

### 1.4 Shipped-matrix conflict check (`Install_and_Service_communication.xlsx`)

Checked sheets: Install Journey (37 rows), Service journey (14 rows), State Map, plus the two
draft sheets. **No Recharge/Renewal sheet, row, or state exists** — the matrix covers install
and service-restore lifecycles only, and its rows are in-app timeline updates + home-card
subtitles, not out-of-app sends. **No CM-MATRIX conflict.** Conventions inherited where they
apply: state-anchored rows, Item Type taxonomy (this ladder's rows are all "State Change" class
— it deliberately contains **zero Threshold/escalation rows**, per attention R-4), severity
vocabulary n/a to out-of-app sends. Deliberately *not* inherited: the matrix's escalation-nudge
framing ("वरना कनेक्शन आपसे हट जाएगी" / bonus-threat rows) — fear/urgency framing, contrary to
wiom-design-ux; since this run touches no shared row, that is an observation for the matrix's
human owner, not a flag. Recommendation (human owner; this lane does not edit the xlsx per R7):
add a "Recharge Journey" sheet referencing this ladder when strings land.

### 1.5 States that deliberately send nothing

| trigger state | no message — reason |
|---|---|
| `confirm-failed` | **Attention R-4 disciplined silence.** The standing feed truth (Level-3 batch card, never suppressed) *is* the recovery; a failure push/bell/banner would duplicate it (UAF §2) and no escalation authority exists (ED P5, AT-GAP-2). In-app state handling is the journey's/hierarchy's |
| `confirm-unknown` | Same ruling. Bonus: the one sub-case that earns anything — unknown-that-actually-registered — resolves through **B1** (rows gone + bell routes to the रसीद), already in the ladder |
| `renewal-success` seen in foreground | **Attention R-2**: success earns no push/bell-interrupt/banner/CT to the CSP — the owning screen, batch-card decrement, and ledger entry discharge the mechanical-truth duty. (B1 is a retrieval record, not a success interrupt) |
| `processing`, list states (loading/error/empty/loaded/confirm-decision) | Transient in-flow states; nothing out-of-app may narrate an in-hand screen |
| RENEWAL_DUE / RENEWAL_OVERDUE standing work (campaign push "आज N रिचार्ज बाकी") | **Not ruled in** — no attention ruling grants it, and AT-CONFLICT-1 (Constitution §5 vs UAF §8a's missing batch-block row) blocks any admission. If ever wanted: attention ruling first, then a ladder amendment here. Not flagged CM-CHANNEL because no message is being designed — recorded as a closed door |
| Wiom→customer direct confirmation (SMS/WABA to the customer, bypassing the CSP) | Out of scope and structurally different: the whole design is that **the CSP hands the proof over** — the trust transaction is theirs (PERSONA §6 "trusted local guy"). A parallel Wiom-direct send would need customer-app/CRM infrastructure and its own run |
| AUTO_RECHARGE_FLOW success | Out of this run's scope (journey scope ruling; J-AUTO-ACK). Its रसीद job converges in a follow-up run |

---

## 2. Sequences & collisions

### 2.1 The one sequence: confirm event → record → (maybe) bridge

```
release success (server)
  ├─ B1 bell item          — always, immediately; 1h grouping; 7-day persistence
  ├─ seen-ack within 5 min — M2 cancelled; sequence ends (the common case: CSP is watching)
  └─ no seen-ack at T+5min — M2 push, once, silent, TTL 1h
        ├─ delivered, tapped → renewal-success re-entry → seen-ack → notification cleared
        ├─ delivered, ignored → nothing further, ever (bell carries the record to 7 days)
        └─ undelivered past TTL → dropped (device off/offline) — bell is the fallback record
```

**Stop conditions (R4):** M2 stops on seen-ack, on TTL death, or after its single send —
whichever first. Nothing in this spec repeats on a timer. M1 is user-initiated only — no
automated repeat, so no cadence to bound; re-shares are the CSP's hand every time.

**Max-frequency guards:** M2 ≤1 per confirm event, events within 1h collapse to one grouped
push (replace-in-place, updated count — never two stacked notifications for one batch day),
≤2/day; beyond the cap, unseen events ride B1 only. B1 bounded by BSN's own 1h grouping +
50-item cap (attention's collision table already cleared the budget).

### 2.2 Timing rationale for the 5-minute grace (the timing attention handed to this lane)

Short enough that the doorstep moment may still be alive (customer patience ~10s for reading,
but the visit lasts minutes; a रसीद shared 5 minutes late still lands in-person or as the CSP
walks away). Long enough to lose the race gracefully against the natural recovery path — cold
relaunch on a budget device + education pass-through + list reload + E3/B1 tap all complete
well inside 5 minutes when the CSP notices the crash themselves (journey EC-2's common case),
and the seen-ack cancels the push before it fires. Tuning this constant post-launch is a
measurement question (seen-latency distribution) — measurement-agent's instrument, not a new
message.

### 2.3 Collisions

| collision | resolution |
|---|---|
| M2 vs the CSP mid-module (re-entered on their own) | Seen-ack cancellation covers the renewal-success case; a CSP sitting on the *list* at T+5 gets a redundant-but-true silent push deep-linking to the रसीद they haven't seen — accepted (2a, silent, truthful, once) |
| M2 vs a second confirm event inside the grace window | Collapse into one grouped push (count updated), mirroring B1's `group_key` window — one batch day, one bridge |
| M2 vs other app pushes (install/service TASK_EVENTs) | No arbitration needed at this altitude: distinct `event_type`s, backend grouping is per-type (BSN §3.4/§3.5); cross-campaign same-moment contention is attention's lane and its collision table rules this inventory clean |
| M1 vs anything | User-initiated share on the customer's channel — collides with nothing Wiom sends. Same-thread history collision (last month's रसीद) resolved by date + ref id on every artifact |
| Supersession that would change which surface fires | None designed. If a future amendment makes M2's job migrate surfaces (e.g. to a Home card), that is a re-ruling → route back as CM-CHANNEL per R0 |

---

## 3. Education patterns

**None.** This campaign teaches nothing out-of-app: M1 is an acknowledgement artifact (proof,
not pedagogy — self-sufficient in one 10-second read), M2 is a bridge, B1 is a record. The
module's education surface (`recharge-education`, frequency-gated v1.2) is in-app and untouched.
Making the share *benefit* legible before exit is in-app persuasion — journey H-5, hierarchy's
lane. One hand-off: whether customers actually **comprehend the रसीद** (do they read it as
proof? does the ref id register as "the thing to quote"?) is a comprehension-gate question in
the Samajh framing — measurement-agent to spec if the run wants the gate; no education message
exists to hang it on here.

---

## 4. String hand-off

**CM-STRINGS applies to every row.** Comms surfaces are outside copy-agent's current CSP-app
scope and need a human copy owner until a comms copy lane exists. Two ownership wrinkles for
that human: (a) B1/M2 strings are `[SERVER-COMPOSED]` per BSN — the string owner feeds the
backend, not a label bundle; (b) the M1 artifact + text are rendered/composed **in the CSP app**
but read by the **customer segment** — copy-agent's persona governance is CSP-only, so even if
its scope extends, the receiver profile (PERSONA §4 baseline) governs these strings, not the
CSP reader profile. Terms already ruled and binding once the glossary locks: रिचार्ज (locked),
रसीद / रिचार्ज रसीद (advisory until L-2/L-3 close — `GLOSSARY_CHANGE_PROPOSAL.md`).

| # | slot | intent (restated) | channel limit envelope |
|---|---|---|---|
| S1 | M1 artifact A1 title | "रिचार्ज रसीद" title form | Artifact layout's constraint (hierarchy/ui-elements); term fixed |
| S2 | M1 artifact A4/A5/A7 field labels | amount-collected label; reference-id label; conditional validity label | short labels, 5-field-card discipline as spirit |
| S3 | M1 text T1 | recharge recorded + customer name; **no amount** | ≤ ~35 Devanagari graphemes (lock-screen line) |
| S4 | M1 text T2 | date + ref id | one line |
| S5 | M1 text T3 | keep-this-message / this-is-your-proof, benefit-first, no CTA | one line; total message ≤ ~300 chars |
| S6 | M1a text (degraded) | S3–S5 + amount folded in after the first line | same total envelope |
| S7 | M1b fallback guidance (in-app toast/inline) | "copied — send it to the customer" intent, Hindi (shipped English toast is not a precedent to keep) | toast-length |
| S8 | M2 push title | confirm recorded (count when grouped); no names, no amounts | ≤ ~30 graphemes (collapsed-safe) |
| S9 | M2 push body | रसीद ready to share when you want; calm, no congratulation, no urgency | ≤ ~45 graphemes collapsed-safe |
| S10 | B1 bell title/body | same intent family as S8/S9, record register; grouped form "N रिचार्ज confirm" shape | BSN item shape; grouped-count interpolation |

---

## 5. Open flags

| flag | what | routed to |
|---|---|---|
| **CM-STRINGS** | All final wording above (S1–S10) needs a human copy owner — comms surfaces sit outside copy-agent's CSP-app scope; B1/M2 are server-composed; M1 is customer-audience. Includes replacing the hardcoded-English fallback toast precedent | Human copy owner (orchestrator to assign); glossary lock (L-2/L-3) gates रसीद |
| **CM-ROUTE** | Deep-link target for B1/M2 (`renewal-success` re-entry) does not exist — `CtPageName` wires only `RECHARGE_CUSTOMER_LIST`, and no BSN `deep_link` route covers this module. Also to verify: which push path (`WiomFirebaseMessagingService` CT-KV vs BSN data-message) is live for TASK_EVENTs; safe-landing route guard on expiry; `com.whatsapp` package-visibility declaration (Android 11+) already present via the installation feature | code-truth-agent (verification) + spec-author (route/payload contract; pairs with J-BACKEND-RECENT, AT-NOTE-2) |
| **CM-SEEN-ACK** | M2's trigger and cancel-on-seen need a "renewal-success rendered" ack the backend can observe (event + property contract), plus the T+5min scheduler on the backend side | measurement-agent (event contract) + spec-author |
| **CM-ARTIFACT-MECH** | No render-to-bitmap share exists (CODE_TRUTH row 17); artifact production = client compose-to-bitmap (new) vs backend pre-rendered image URL (Aadhaar-fetch precedent exists). Either way M1a text-form must remain always available | spec-author + code-truth-agent; component itself = ui-elements (their GAP already flagged) |
| **CM-DISPUTE** | No correction/retraction message can be specced for a disputed/reversed batch — no journey state, no attention ruling, and WhatsApp cannot recall. Mitigated by construction (past-tense-facts-only artifact). If a reversal lifecycle ships, its correction ladder needs journey + attention first | orchestrator (backlog; pairs with J-PARTIAL, J-HISTORY) |
| **CM-CHANNEL** | **None open.** Every message in this ladder has a covering ruling (M1 user-initiated on the customer's channel; M2 ≤2a per R-3; B1 per R-3) — recorded so the absence is auditable. Future renewal-due campaign pushes remain blocked on AT-CONFLICT-1 (attention's lane) | — |
| **CM-MATRIX** | **None.** No Recharge/Renewal row exists in the shipped xlsx; this ladder extends the matrix's conventions without touching a live row. Recommendation to add a "Recharge Journey" sheet passed to the matrix's human owner | Human owner of the xlsx |
