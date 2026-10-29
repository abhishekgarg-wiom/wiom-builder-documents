# Wiom Customer Workflow Inventory — v0.1 DRAFT

**Status:** v0.1 DRAFT — not locked. **Lock authority:** Ashish Agrawal. **Maintainer:** Rukmum (Design).

**Built:** Oct 6 2026. **Companion:** the CSP builder's `workflow-funnel-doctrine.md` (cross-cutting rules; sitting rulings T-01/T-02 of Sep 8 2026 bind) and this builder's doctrines under `skills/`. Full code-verified profiles live in the CSP inventory's `workflow-inventory-profiles.json` — this file never re-states them from memory.

**Sources.** Two, never mixed:

1. **CSP inventory @ bbca195** (`wiom-tech/wiom-builder-documents` → `Wiom Design Builder V.0/skills/wiom-design-ux/workflow-inventory.md`, 2026-09-30) — the single profiling home for every code-verified (↻) entry here. Its underlying repo reads: CSP app `wiom-csp-app-jul28` @ `151729f4` · customer app `wiom-tech/zerobase-customerapp` @ `46fda75` · technician app `wiom-tech/Technician-App` branch `lottery-sunset` @ `1a3e56a` (per CSP inventory §1 provenance table @ bbca195).
2. **Maintainer design records** — Rukmum's PRDs, OS-spec comparisons, prototypes and project memory (`~/.claude/projects/-Users-rukmumvatsalya-Documents/memory/`) — for every DESIGN-STAGE entry. **Not verified against code.**

> **Standing warning — descriptive, not normative.** Nothing in this inventory is a rule, and this inventory can make nothing true. It is the *map*: the customer-side workflows, their states, terminals and gaps, so that per-workflow rules have something concrete to attach to. A rule binds only through its SOURCE (LOCKED doctrine, BINDING spec row, sitting ruling) — never through its appearance here. Per-workflow rules attach to a named slug and a named state, and only the lock authority grades them.

## §1 How this was built

One pass, Oct 6 2026, by the maintainer — no discovery agents, no adversarial verification run of its own. Every entry therefore declares which of exactly two evidence classes it belongs to, and the classes are not interchangeable:

**↻ CODE-VERIFIED (7 entries, of which 3 REF).** Inherited whole from the CSP inventory's cross-app re-profiling (its §1 step 4: 13 workflows re-profiled after the operator-error provenance correction; the ↻ rows are the corrected ones). These are the only entries in this file whose state lists, terminals and gaps were ever read out of code — and they were read by the CSP builder's agents, at the commits named above, not by this builder. Their correction counts ("_Verified: n correction(s), m missed_") and ⚠️ **profile still shaky** notes are carried **verbatim**: a ↻ mark means *code-read once, adversarially re-read once, still imperfect* — not *true*. The CSP inventory's honest limits transfer with them: ~95% line accuracy on `.kt` citations with errors clustering in JSON/Markdown citations; repo docs overstate completeness in one consistent direction; mock-as-truth is a systemic risk [per CSP inventory §1 @ bbca195]. These entries are **inherited, not forked**: the CSP inventory remains the single profiling home, and any correction, re-profile or dispute routes there — this file only mirrors the result at a named commit.

**DESIGN-STAGE (15 entries).** Built from the maintainer's own design work — PRDs (Shail's Service Transfer v0.2, Cancel Pickup v0.3, Netbox Return for All v0.4), the Customer OS v2.0/v3.0/v4.0 spec set (`github.com/aditgoel-ship-it/wiom-cust-os-docs`), HTML prototypes in Documents/Downloads, and the project memory records that index them. **None of this has been verified against `wiom-tech/customer-app-kotlin` or its backend.** Their "states" are *proposals* — what the design says should exist — and carry `(?)` owners throughout. Every claim in them about what the customer app does *today* is an assumption unless it cites a ↻ profile; each entry closes with a **Verification TODO** naming what code-truth-agent must establish before any downstream lane treats its states as real. No per-workflow rule may attach to a DESIGN-STAGE state. (Authoring convention 4, `_build/DECISIONS.md`: never assume current product behavior.)

Note the asymmetry honestly: the CSP inventory was built by 101 agents across discover/profile/verify runs; this one was built by one designer collating her own work. The DESIGN-STAGE half of this map is a *statement of design intent awaiting forensics*, and is labelled as such on every entry.

## §2 At a glance

**22 entries · 7 ↻ code-verified (3 of them REF) · 15 DESIGN-STAGE.**

Legend — **↻** inherited code-verified profile (CSP inventory @ bbca195) · **DS** DESIGN-STAGE, not verified against code · **REF** refuted by the CSP inventory's adversarial re-read: a mode/branch/stage, not a distinct workflow · **T** reachable terminal · **F** funnel instrumented · states `(S)` server-owned / `(C)` client-derived / `(M)` mixed / `(?)` unknown · `†` terminal.

| Slug | Part | Evidence | Aud | Built | States | T | F | Conf |
|---|---|---|---|---|---|---|---|---|
| `customer-acquisition-booking` | A | ↻ | Cust | ✓ | 18 | ✓ | ✗ | high |
| `install-security-fee-payment` | A | ↻ | Cust (CSP/tech gated) | ✓ | 13 | ✓ | ✓ | high |
| `renewal-recharge-habit` | A | ↻ | Active cust + CSP rail | ✓ | 10 | ✓ | ✓ | high |
| `install-slot-scheduling` | A | ↻ | CSP + Cust handshake | ✓ | 11 | ✓ | ✓ | medium |
| `welcome-internet-first-recharge` | A | ↻ **REF** | Newly installed cust | ✗ | 4 | ✓ | ✗ | low |
| `serviceability-waitlist` | A | ↻ **REF** | Cust (not-serviceable) | ✗ | 4 | ✗ | ✗ | medium |
| `lead-allocation` | A | ↻ **REF** | Cust + CSP | ✓ | 5 | ✓ | ✓ | low |
| `recharge-understanding-education` | B | DS | Cust | ? | proposed | ? | none | design-stage |
| `rewards-redeem` | B | DS | Cust | ? | proposed | ? | none | design-stage |
| `offers-advance-booking` | B | DS | Cust (prospect) | ? | proposed | ? | none | design-stage |
| `value-wallet-ledgers` | B | DS | Cust | ? | proposed | ? | none | design-stage |
| `plan-vs-payment-projection` | B | DS | Cust | ? | proposed | ? | none | design-stage |
| `onboarding-address-first` | B | DS | Cust (prospect) | ? | proposed | ? | none | design-stage |
| `account-closure-exit` | C | DS | Cust | ? | proposed | ? | none | design-stage |
| `forced-closure-refund-bond` | C | DS | Cust | ? | proposed | ? | none | design-stage |
| `netbox-return-for-all` | C | DS | Cust | ? | proposed | ? | none | design-stage |
| `cancel-pickup-inactive-plan` | C | DS | Cust | ? | proposed | ? | none | design-stage |
| `service-transfer-shifting` | C | DS | Cust (→ CSP) | ? | proposed | ? | none | design-stage |
| `pause-declaration` | C | DS | Cust | ? | proposed | ? | none | design-stage |
| `net-down-complaint` | C | DS | Cust (→ CC/CSP) | ? | proposed | ? | none | design-stage |
| `multi-account-recharge` | C | DS | Cust (multi-account) | ? | proposed | ? | none | design-stage |
| `installation-slot-journey` | C | DS | Cust (post-booking) | ? | proposed | ? | none | design-stage |

The `?` columns on DESIGN-STAGE rows are deliberate, not lazy: *Built*, *Terminal reachability* and even state counts are exactly what code-truth-agent has not yet established for them. Writing a ✓ or an integer there would launder a design proposal into a code claim. Each DS entry's own section (parts B and C) carries its proposed states and its Verification TODO.

Two DS slugs sit in known tension with ↻ rows and must reconcile at verification time: `installation-slot-journey` (C) rides the same handshake `install-slot-scheduling` (↻) profiles from code — the DS entry is the *experience redesign* of that code-verified machine, not a second machine; and `multi-account-recharge` (C) is an identity-model gap over the same rails `renewal-recharge-habit` (↻) profiles.

## §3 INHERITED entries (↻)

The seven customer-side profiles below are carried over **in full, verbatim** from the CSP inventory @ bbca195 — including their Wire/Entries/States/Terminal/Funnel/Spec-home/Cross-app-boundary/Gaps sections, their correction tallies, and their ⚠️ shaky-profile notes. Citation paths of the form `customer:…` / `csp:…` / `technician:…` resolve against the repos named in that inventory's §1 provenance table, at its commits — not against anything in this folder. Nothing was edited, summarised or "improved"; where a source line is truncated with `…`, the full text lives in the CSP inventory's `workflow-inventory-profiles.json`.

**On the three REF entries.** The CSP inventory's adversarial verifiers refuted `welcome-internet-first-recharge`, `serviceability-waitlist` and `lead-allocation` as *distinct workflows*: each is a mode, branch or transition of a real workflow (a boolean plan-row column + one generic recharge pass; the not-serviceable branch of `customer-acquisition-booking`; a state transition with no closure of its own). They are retained here because customer design work keeps reaching for these names — but **REF means: never write per-workflow rules against this slug.** Rules about Welcome Internet attach to `renewal-recharge-habit`'s states or to the adoption doctrine; rules about the not-serviceable moment attach to `customer-acquisition-booking`; rules about allocation attach to the workflows on either side of the handoff.

### `customer-acquisition-booking` ↻ — Customer acquisition & booking (splash → auth → pre-chat → payment → booking confirmed)
*Inherited verbatim from the CSP inventory @ bbca195 — single profiling home; corrections route there.*

**Customer (prospect / re-booking former customer) · customer-journey workflow, single-app with a server-owned state machine behind it · built yes · confidence high**

Take a prospective Wiom customer from first app open to a confirmed installation booking: reassure (offering), check serviceability by GPS, explain the commercial model and price, collect phone+name, authenticate by OTP, take the refundable ₹100 booking depos…

**Wire.** Two identities, joined at OTP verify. Pre-auth the journey is anonymous and client-only — no server record exists (customer:android/app/src/main/java/in/wiom/chatx/ui/prechat/LocationCheckViewModel.kt:118 fires GET /api/serviceability/loca…
**Entries.** **Cold open, new/logged-out user → splash with CTA** (App launch with no valid token; SplashViewModel sets isNewUser=t…) · **Cold open, returning authenticated user → skips the wh…** (tokenManager.isLoggedIn && userId != null → 1.5 s welcome flash…) · **OTP verify of an already-known phone → bypasses bookin…** (verify-otp returns is_new_user=false, so AppNavigation routes to…) · **Re-book from a terminal lifecycle state (cancelled or…** (A booking_deposit payment succeeding while user.state ∈ {netbox_…) · **Debug-only user picker (long-press logo)** (SplashViewModel.goToDevSelect → `userSelect` route, jumps into c…)
**States (18).** `splash (new user, awaiting CTA)`(C) · `offering`(C) · `locationCheck / permission sub-machi`(C) · `locationCheck / serviceability query`(S) · `locationAvailable`(C) · `notServiceable (pre-chat)`(C) · `howItWorks`(C) · `pricing`(C) · `phoneName`(C) · `auth: otp requested`(M) · `auth: verified / session created`(S) · `payment(booking_deposit): READY / PR`(M) · `ssid_input_pending (BOOKING_INCOMPLE`(S) · `address_submission_pending (BOOKING_`(S) · `latlong_submission_pending (BOOKING_`(S) · `unserviceable (BOOKING_INCOMPLETE)`(S) · `lead_allocated (SETUP_PENDING)`(S†) · `cancel_refund_initiated → cancelled_`(S†)
**Terminal.** The booking is complete when the server-side users row reaches workflow step `lead_allocated` — i.e. the `latlong_serviceable` event fires with IVRcontactName + IVRcontactNumber and customer_state derives to SETUP_PENDING. It is NOT the ₹100 payment: booking_deposit SUCCESS only moves the user to s…
**Funnel.** **none — uninstrumented**
**Spec home.** customer:context/modules/M2_PRE_CHAT.md (pre-chat flow — STALE, see gaps) · customer:context/modules/M1_AUTH.md (OTP/JWT) · customer:context/modules/M3_PAYMENTS.md (orde… · **Escalation class.** None as a graded ladder. There is no ES0–ES5 equivalent in the customer app or its backend. The only escalati…
**Cross-app boundary.** Boundary exists in the model but is UNBRIDGED in code. The customer journey leaves the customer app's control at lead_allocated → slot_proposed → tech_assigned: from there the work is a CSP/technician INSTALL task (csp:core/model/src/main/java/com/wiom/csp/co…
**Cross-cutting rules touching it.** _none name it_
**Gaps.** The in-chat serviceability gate — the one that actually decides the booking — is CLIENT-STUBBED to always pass. ChatViewModel hardcodes g2Check → ("l… · The backend serviceability oracle is a stub too: /api/serviceability/location returns {serviceable:true, city:'Demo City'} for any valid coordinate… · The pre-chat GPS result is never persisted. lat/lng and the serviceable verdict live only in LocationCheckUiState and are discarded on navigation (cu… · Serviceability is checked twice against different sources — GPS pre-auth, then address-derived lat/long post-payment (customer:context/CUSTOMER_JOURN… · The name collected on PhoneNameScreen is never sent to the server: VerifyOtpRequest carries only phone + otp (customer:android/app/src/main/java/in/w…

> ⚠️ **8 corrections, 4 missed on adversarial re-read — profile still shaky.** MIS-CITED LINE: `rebook_payment_success` is at customer:backend/data/event_registry.json:190 (block 189-195), NOT :157. Line 157 is `"to_state": "slot_breached"` belonging to the `slot_date…

### `install-security-fee-payment` ↻ — Install Security Fee Payment (₹300 NetBox deposit)
*Inherited verbatim from the CSP inventory @ bbca195 — single profiling home; corrections route there.*

**Customer pays (customer app chat + payment screen). CSP partner and delegated technician watch and are gated by it (install wizard s8c/s12 + task drilldown). · cross-app money-gate inside the installation wizard · built yes · confidence high**

Collect the refundable ₹300 NetBox security deposit from the customer at the moment the installer is on site, so the install wizard can unblock and the NetBox can be powered up. The money is the customer's; the surfaces that wait on it are CSP-side and techni…

**Wire.** purpose="security_deposit" on POST /api/payments/create-order (customer:backend/src/routes/payments.js:16 VALID_PURPOSES; customer:android/app/src/main/java/in/wiom/chatx/data/remote/PaymentApiService.kt:30-34) ↔ drilldown.install_details…
**Entries.** **Chat CTA "भुगतान करें" on install state rohit_arrived…** (Server transitions the customer to rohit_arrived (event tech_arr…) · **chatPayment nav route with purpose=security_deposit, a…** (CtaActionHandler routes the CTA; PaymentViewModel reads purpose/…) · **Re-entry after process death — saved orderId resumes i…** (PaymentViewModel init finds savedStateHandle["orderId"]) · **CSP/technician install wizard reaches s8c PayG System…** (closeStep(AADHAR) returns and the drilldown re-fetch reports cur…) · **Aadhaar-submit pre-paid bypass — wizard skips the wait…** (Post-submit drilldown returns state=INSTALLATION_IN_PROGRESS_POS…)
**States (13).** `READY (customer payment screen, pre-`(C) · `CREATED (payment order)`(S) · `PROCESSING`(M) · `PENDING`(M) · `SUCCESS (order)`(S) · `FAILED / timeout`(M) · `409 re-check`(S) · `rohit_arrived (customer chat lifecyc`(S) · `installation_payment_completed (cust`(M†) · `FEE_COLLECTION_PENDING (CSP/technici`(S) · `security_fee_status = PENDING`(S) · `security_fee_status = PAID`(S†) · `INSTALLATION_IN_PROGRESS_POST_FEE`(S†)
**Terminal.** Two terminals, one per app, and they are not the same signal. Customer side: PaymentPhase.SUCCESS followed by a client-issued POST /chat/event payment_completed landing the chat lifecycle in installation_payment_completed. CSP/technician side: drilldown.install_details.security_fee_status == "PAID"…
**Funnel.** instrumented — payg_acknowledged (csp:core/data/src/main/java/com/wiom/csp/core/data/analytics/AnalyticsTracker.kt:91) — reused across 5 surfaces s3/s8c/s15/s30/recharge_education, so it cannot…
**Spec home.** customer:context/modules/M3_PAYMENTS.md (order lifecycle, 5 PaymentViewModel phases, purpose→Hindi string table incl. सिक्योरिटी डिपॉज़िट / ₹300 जमा करें, Juspay migrati… · **Escalation class.** None in code for the customer. No escalation ladder, timer, or reminder fires on an unpaid ₹300 — the custome…
**Cross-app boundary.** Customer app → CSP gateway. The customer's payment leaves the customer app entirely and re-enters the CSP/technician world only as a boolean: drilldown.install_details.security_fee_status ∈ {PENDING, PAID}, read by GET /home/tasks/{id} (csp:core/network/.../H…
**Cross-cutting rules touching it.** _none name it_
**Gaps.** The two apps never touch the same money. The CSP/technician wizard waits on drilldown.install_details.security_fee_status from the CSP gateway (csp:c… · Server does not close the loop on the customer side. handlePaymentSuccess handles recharge and booking_deposit and returns null for security_deposit… · Customer-side poll gives up; CSP-side poll never does. The customer screen fails the payment at 120s (customer:.../PaymentViewModel.kt:174, :201-205)… · FEE_COLLECTION_PENDING has no bespoke attention surface — it falls into the generic in-progress banner alongside IN_PROGRESS, PRE_FEE, POST_FEE, AWAI… · ₹300 is a presentation-layer default in three places, not one config: sdAmount ?: 300 in the CSP wizard (csp:feature/installation/.../PaygSystemInfoS…

> ⚠️ **7 corrections, 4 missed on adversarial re-read — profile still shaky.** FALSE CLAIM — "the only hardcoded '₹300' acknowledgement string in any repo (technician:...PaygAcceptanceScreen.kt:174)". The CSP app carries the identical string: csp:feature/installation/…

### `renewal-recharge-habit` ↻ — Renewal / Recharge Habit
*Inherited verbatim from the CSP inventory @ bbca195 — single profiling home; corrections route there.*

**Active customer (customer app chat, plan selection, payment). CSP partner runs a parallel batch rail for the connections they own (ISP Recharge module + connections drilldown). · recurring lifecycle loop with a terminal decay path; two independent rails for the same money · built yes · confidence high**

Keep a live connection live — carry the customer from an expiring plan through recharge back to active, and when they do not recharge, walk them down grace period → NetBox pickup. This is the recurring money and the retention spine.

**Wire.** Customer rail: purpose="recharge" + plan_id on POST /api/payments/create-order (customer:backend/src/routes/payments.js:16, :192-204; customer:android/app/src/main/java/in/wiom/chatx/data/remote/PaymentApiService.kt:30-34, PlanDto :76-84)…
**Entries.** **Recharge CTA from active — pre-buying while the curren…** (Customer asks about plan status or recharge in the active state…) · **Recharge CTA from grace_period — the net is already pa…** (plan_expired fires the customer into grace_period; on_entry rend…) · **Recharge from pickup_scheduled — last chance before th…** (grace_expired moved the customer to pickup_scheduled; recharge S…) · **PlanSelectionScreen → chatPayment with purpose=recharg…** (openPlanPage CTA; plan tap carries planId and pricePaise into th…) · **Time, not the customer — the 15-minute planExpiry job** (Cron sweep finds ACTIVE customer_plans with expires_at <= now, o…)
**States (10).** `active with an ACTIVE plan`(S) · `QUEUED plan (pre-bought renewal)`(S) · `seamless rollover`(S) · `grace_period`(S) · `pickup_scheduled`(S) · `netbox_returned`(S†) · `recharge order PENDING / SUCCESS / F`(M) · `recharge SUCCESS → plan_renewed → ac`(S†) · `CSP rail: RechargeStatus PENDING / V`(S) · `CSP rail dialog machine: None → Conf`(C†)
**Terminal.** The loop has two exits and they are opposite. Success exit (repeating, not final): recharge order SUCCESS → planOps.createCustomerPlan → for a grace_period/pickup_scheduled user, plan_renewed → active pushed over SSE; for an active user, a QUEUED row that later rolls over seamlessly. Decay exit (fi…
**Funnel.** instrumented — recharge_customer_selected (csp:core/data/src/main/java/com/wiom/csp/core/data/analytics/AnalyticsTracker.kt:152, fired at csp:feature/recharge/src/main/java/com/wiom/csp/feature/…
**Spec home.** customer:context/CUSTOMER_JOURNEY.md (install + renewal lifecycle flows) · customer:context/renewal_workflow_templates.csv (renewal copy incl. pickup/refund/security-dep… · **Escalation class.** For the customer there is no escalation ladder, only a decay ladder that runs on time rather than on attentio…
**Cross-app boundary.** Two boundaries, both leaky. (1) Customer app ↔ CSP app around the same connection: the CSP sees a customer needing money as a row with statusDetail == "recharge.pending" plus a planExpiryDate on RechargeCustomer (csp:core/model/.../recharge/RechargeModels.kt:…
**Cross-cutting rules touching it.** _none name it_
**Gaps.** Two rails, one debt, no reconciliation. The customer can recharge themselves in the customer app (POST /api/payments/create-order purpose=recharge, c… · The CSP rail asks the partner to attest, not to transact: "क्या आपने {count} कनेक्शन का रिचार्ज किया?" / "यह कार्रवाई वापस नहीं हो सकती।" (csp:app/sr… · recharge_link_sent is fired from the wrong place (csp:feature/recharge/.../RechargeCustomerListScreen.kt:350) — a live instrumentation defect, not a… · Known open question on the CSP rail: the success dialog ("बढ़िया!") fires before releaseCommission runs — OQ-5 in csp:docs/features/recharge-batch-fl… · No reminders anywhere. Everything the customer sees about an approaching or elapsed expiry is pull-only chat: grace_period's on_entry fires when the…

> ⚠️ **5 corrections, 3 missed on adversarial re-read — profile still shaky.** MATERIALLY INCOMPLETE — "two independent rails" is wrong; there are THREE. The CSP app ships a full recharge-automation module the profile never mentions: csp:feature/recharge-automation/sr…

### `install-slot-scheduling` ↻ — Install slot scheduling (CSP proposes, customer confirms)
*Inherited verbatim from the CSP inventory @ bbca195 — single profiling home; corrections route there.*

**Parent: `—` · CSP partner (proposes, waits, reschedules) and customer (accepts or asks for another day). The technician is a downstream reader of the confirmed slot, not a party to the handshake. · built yes · confidence medium · funnel instrumented**

Fix the day the technician will come. The CSP names a date under a countdown; the customer accepts it in chat; the candidate becomes SLOT_CONFIRMED, which is the only state that unlocks technician assignment. A genuine…

**States (11).** `AWAITING_SLOT_PROPOSAL (CSP)`(S) · `AWAITING_CUSTOMER_SELECTION (CSP)`(M) · `AWAITING_CUSTOMER_SLOT_CONFIRMATION `(S) · `SLOT_CONFIRMED (CSP)`(S†) · `NEEDS_RESCHEDULING (CSP)`(S) · `SCHEDULING_FAILED (CSP)`(S†) · `slot_proposed (customer)`(S) · `slot_confirmed (customer)`(M†) · `slot_change_pending (customer)`(S) · `slot_breached (customer)`(S) · `cancel_refund_initiated (customer, f`(S†)
**Terminal.** The handshake closes successfully when the customer's acceptance lands as step `slot_confirmed` on the customer side and the candidate reads SLOT_CONFIRMED on the CSP side — the single state that ope…
**Gaps.** The customer's 'choose another day' path is a stub. customer:android/app/src/main/java/in/wiom/chatx/ui/screens/slot/Sl… · Both customer CTAs collapse to the same outcome: `openSlotPickerScreen` and `selectOtherSlot` map to identical TriggerE… · The customer's confirmed date is client-supplied, not echoed from the server's proposedInstallationDate — the client se… · Time-of-day is dropped in the CSP UI but still required on the wire, so every proposal carries "12:00"/"12:00" (csp:fea…

> ⚠️ **6 corrections, 7 missed on adversarial re-read — profile still shaky.** TERMINAL IS WRONG. 'SLOT_CONFIRMED … the single state that opens the ExecutorAssignmentSheet' is refuted twice: csp:feature/home/src/main/java/com/wi…

### `welcome-internet-first-recharge` ↻ — Welcome Internet → First Recharge
*Inherited verbatim from the CSP inventory @ bbca195 — single profiling home; corrections route there.*

**Newly installed customer (customer app chat). CSP/technician deliver the education about it at the end of the install wizard but never see the conversion. · doctrine-named journey stage; in code, a free customer_plans row plus one unmarked pass through the generic recharge path · built **NO** · confidence low**

Give the newly installed customer a short free plan so they experience the flexibility of the model, then have them convert that experience into the first paid recharge — which the doctrine names as the acquisition event.

**Wire.** customer_plans.is_free_plan = 1 (customer:backend/src/db/database.js:166) — the only durable marker of Welcome Internet. Chat-side the day count travels as context var freePlanDays (customer:backend/data/event_registry.json:63, required on…
**Entries.** **Welcome Internet is created automatically on plan_acti…** (resolver.handleEvent('plan_activated', …, 'active') and planOps…) · **The "अगला रिचार्ज करें" CTA on happy_code — the only s…** (Entry into state happy_code (event rating_submitted)) · **Generic recharge CTA from the active state — indisting…** (Customer types/taps recharge, or opens check_plan_status, while…) · **CSP/technician-side education only: s30 Recharge Info…** (Wizard reaches s30 after s29 SpeedTest)
**States (4).** `free plan ACTIVE (is_free_plan = 1)`(S) · `active (chat lifecycle) during the f`(S) · `first paid customer_plans row (QUEUE`(S†) · `— no state named for First Recharge `(?)
**Terminal.** No code-defined terminal. The doctrine's terminal — "First Recharge = the acquisition event" — has no representation in any repo. The nearest derivable proxy is: the first customer_plans row for a user with is_free_plan = 0 and a non-null payment_order_id reaching status ACTIVE. Nothing computes, s…
**Funnel.** **none — uninstrumented**
**Spec home.** /Users/wiom/.claude/skills/wiom-design-ux/customer-adoption-doctrine.md:24 (Doctrine 8 Experience Before Revenue), :50-52 (stages 7 Welcome Internet, 8 Guided Adoption… · **Escalation class.** None, and per doctrine none is permitted in a form that applies pressure. WF-22 and the no-pressure visual do…
**Cross-app boundary.** CSP/technician app → customer app, education only, and the boundary is one-way and lossy. The installer's s30 screen tells the customer (via the CSP's mouth) that the net runs for `free_internet_for_days` and "इसके बाद रिचार्ज कस्टमर अपनी मर्ज़ी से करता है" (…
**Cross-cutting rules touching it.** _none name it_
**Gaps.** This is not a distinct workflow. Welcome Internet is one boolean column on a plan row; First Recharge is the generic recharge path executed once. Nei… · The previous pass's finding that this is doctrine-only is half right and half wrong, and the half it got wrong matters. Welcome Internet IS in code (… · The free plan is chosen by duration-matching against the paid catalog with a silent fallback: catalog.find(p => p.duration_days === freeDays) \|\| ca… · Welcome Internet's own copy undercuts its doctrinal purpose. Doctrine ST-09 requires the state to show remaining days, recharge rhythm, control and n… · There is no expiry-approaching surface during the free days. The only thing that happens when the free plan runs out is planExpiry's 15-minute sweep…

> ⚠️ **REFUTED — not a distinct workflow.** FALSE — "Welcome Internet is created automatically on plan_activated". Nothing in the customer repo fires plan_activated. The only two occurrences in customer:backend/src and customer:andro…

### `serviceability-waitlist` ↻ — Serviceability waitlist (not a distinct workflow — the not-serviceable branch, plus an unbuilt doctrine capability)
*Inherited verbatim from the CSP inventory @ bbca195 — single profiling home; corrections route there.*

**Parent: `—` · Customer whose location fails a serviceability check (pre-auth prospect, or a paid customer whose address fails post-payment) · built **NO** · confidence medium · funnel **none****

Intended purpose per doctrine: turn a not-serviceable answer into a captured lead — record location/phone/interest, explain what happens next, and notify when coverage arrives, so stage 2 is "resolved-or-waitlist" and n…

**States (4).** `notServiceable (pre-chat)`(C) · `unserviceable (post-payment, BOOKING`(S) · `cancelled_refund_completed (CANCELLE`(S†) · `waitlisted / notify-when-available`(?)
**Terminal.** As a workflow of its own: none — it has no terminal because it is not a workflow. As a branch: the pre-chat variant has NO terminal at all (an unbounded client-side retry loop with no server record a…
**Gaps.** PLAINLY: serviceability-waitlist is NOT a distinct workflow and should not hold an inventory entry as one. It is the no… · No waitlist exists in any form: no table, no endpoint, no screen, no event, no notify-me. Repo-wide greps across all th… · Nothing is captured on refusal, which is the sharpest product gap. Doctrine requires capturing location/phone/interest… · Both branches violate the doctrine's "never a dead end" rule (customer-adoption-doctrine.md:45). Pre-chat is a literal…

> ⚠️ **REFUTED — not a distinct workflow.** CENTRAL WIRING CLAIM REFUTED: the unserviceable CTA does NOT fire `retry_serviceability`. customer:backend/data/states/install/unserviceable.json:20…

### `lead-allocation` ↻ — Lead allocation (booking → CSP install candidate)
*Inherited verbatim from the CSP inventory @ bbca195 — single profiling home; corrections route there.*

**Customer (booking confirmation + IVR contact) and CSP partner (lead arrival). Technician is not an actor at this stage. · cross-app handoff; state-machine step on the customer side, push+feed arrival on the CSP side. Not a state machine on the CSP side. · built yes · confidence low**

Turn a paid, address-confirmed customer booking into an install candidate owned by a specific CSP partner, and tell that CSP it exists. The customer app's job ends at 'your booking is confirmed, expect a call'; the CSP app's job begins at a candidate already…

**Wire.** CUSTOMER: workflow step `lead_allocated` (customer state SETUP_PENDING), entered by event `latlong_serviceable` requiring context vars IVRcontactName + IVRcontactNumber — customer:backend/data/event_registry.json:10-16, customer:context/CU…
**Entries.** **Customer taps the serviceability-check CTA (`g2Check`)…** (CTA tap in chat, state latlong_submission_pending) · **Backend accepts the event and transitions the user, th…** (POST /api/chat/event validated against the event registry) · **CSP receives a full-screen FPN overlay for a new nearb…** (FCM data push, pn_type=ES_INSTALL_CANDIDATE_CREATED (or legacy F…) · **CSP opens the app with no push and simply finds the ca…** (GET /home/feed returns an INSTALL task in AWAITING_SLOT_PROPOSAL) · **Debug-only: force the FPN overlay, or seed a candidate…** (HomeDebugScreen scenario / debugShowFpnOverlay)
**States (5).** `latlong_submission_pending (customer`(S) · `lead_allocated (customer)`(M) · `unserviceable (customer, failure bra`(M) · `AWAITING_SLOT_PROPOSAL (CSP arrival `(S) · `assignmentSource NEW / RETRY / REALL`(?)
**Terminal.** On the customer side, lead_allocated ends only when `slot_proposed` fires (into the slot-scheduling workflow) or when `cancel_initiated` fires; there is no timeout out of lead_allocated. On the CSP side there is no terminal state for allocation at all — the candidate arrives already allocated in AW…
**Funnel.** instrumented — fpn_delivered — csp:app/src/main/java/com/wiom/csp/WiomFirebaseMessagingService.kt:276, fpn_render_failed — csp:core/data/src/main/java/com/wiom/csp/core/data/analytics/AnalyticsT…
**Spec home.** customer:context/CUSTOMER_JOURNEY.md (lines 45-52, 99-101, 122-146, 163-183) — the customer lifecycle reference, two-tier state/step model · customer:backend/data/event_… · **Escalation class.** None. This is the one link in the install chain with no deadline on either side. The CSP has no accept/declin…
**Cross-app boundary.** The journey leaves the customer app at the `latlong_serviceable` → `lead_allocated` transition, carried by POST /api/chat/event (customer:backend/src/routes/chat.js:161) and echoed back over SSE. It re-enters the world at the CSP app as a CleverTap FCM push w…
**Cross-cutting rules touching it.** _none name it_
**Gaps.** Serviceability is never actually checked. The client fires latlong_serviceable unconditionally with a TODO admitting it (customer:android/app/src/mai… · The IVR contact the customer is told to save is hardcoded in the Android client: 'Wiom Support' / '9876543210' (customer:android/app/src/main/java/in… · No allocation logic is observable in any of the three repos. 'Demand Allocation OS' / demand-allocation-service is referenced by name only. · assignmentSource (NEW/RETRY/REALLOCATION) — the sole model of allocation provenance in the CSP app — has no backend field and always reads 'NEW' (csp… · The customer app has no analytics of any kind, so the lead funnel cannot be measured before the CSP push.

> ⚠️ **REFUTED — not a distinct workflow.** NOT A WORKFLOW — fails the group's own test. The profile concedes it: 'Allocation is therefore a transition, not a workflow with its own closure', 'Not a state machine on the CSP side', 'CS…
