# Wiom Customer Workflow Inventory — v0.1 DRAFT

**Status:** v0.1 DRAFT — not locked. **Lock authority:** Ashish Agrawal. **Maintainer:** Rukmum (Design).

**Built:** Oct 6 2026. **Companion:** the CSP builder's `workflow-funnel-doctrine.md` (cross-cutting rules; sitting rulings T-01/T-02 of Sep 8 2026 bind) and this builder's doctrines under `skills/`. Full code-verified profiles live in the CSP inventory's `workflow-inventory-profiles.json` — this file never re-states them from memory.

**Sources.** Two, never mixed:

1. **CSP inventory @ bbca195** (`wiom-tech/wiom-builder-documents` → `Wiom Design Builder V.0/skills/wiom-design-ux/workflow-inventory.md`, 2026-09-30) — the single profiling home for every code-verified (↻) entry here. Its underlying repo reads: CSP app `wiom-csp-app-jul28` @ `151729f4` · customer app `wiom-tech/zerobase-customerapp` @ `46fda75` · technician app `wiom-tech/Technician-App` branch `lottery-sunset` @ `1a3e56a` (per CSP inventory §1 provenance table @ bbca195).
2. **Maintainer design records** — Rukmum's PRDs, OS-spec comparisons, prototypes and project records (the maintainer's working notes — local only, not available in ROS; what a rule or entry needs from them lives in this folder) — for every DESIGN-STAGE entry. **Not verified against code.**

> **Standing warning — descriptive, not normative.** Nothing in this inventory is a rule, and this inventory can make nothing true. It is the *map*: the customer-side workflows, their states, terminals and gaps, so that per-workflow rules have something concrete to attach to. A rule binds only through its SOURCE (LOCKED doctrine, BINDING spec row, sitting ruling) — never through its appearance here. Per-workflow rules attach to a named slug and a named state, and only the lock authority grades them.

## §1 How this was built

One pass, Oct 6 2026, by the maintainer — no discovery agents, no adversarial verification run of its own. Every entry therefore declares which of exactly two evidence classes it belongs to, and the classes are not interchangeable:

**↻ CODE-VERIFIED (7 entries, of which 3 REF).** Inherited whole from the CSP inventory's cross-app re-profiling (its §1 step 4: 13 workflows re-profiled after the operator-error provenance correction; the ↻ rows are the corrected ones). These are the only entries in this file whose state lists, terminals and gaps were ever read out of code — and they were read by the CSP builder's agents, at the commits named above, not by this builder. Their correction counts ("_Verified: n correction(s), m missed_") and ⚠️ **profile still shaky** notes are carried **verbatim**: a ↻ mark means *code-read once, adversarially re-read once, still imperfect* — not *true*. The CSP inventory's honest limits transfer with them: ~95% line accuracy on `.kt` citations with errors clustering in JSON/Markdown citations; repo docs overstate completeness in one consistent direction; mock-as-truth is a systemic risk [per CSP inventory §1 @ bbca195]. These entries are **inherited, not forked**: the CSP inventory remains the single profiling home, and any correction, re-profile or dispute routes there — this file only mirrors the result at a named commit.

**DESIGN-STAGE (15 entries — of which 11 DESIGN-STAGE, 1 DESIGN/SPEC-STAGE, 2 PROBLEM-STAGE, 1 PROBLEM/DESIGN-STAGE; the SPEC-STAGE and PROBLEM-STAGE vocabulary is defined at the head of §5).** Built from the maintainer's own design work — PRDs (Shail's Service Transfer v0.2, Cancel Pickup v0.3, Netbox Return for All v0.4), the Customer OS v2.0/v3.0/v4.0 spec set (`github.com/aditgoel-ship-it/wiom-cust-os-docs`), HTML prototypes in Documents/Downloads, and the project memory records that index them. **None of this has been verified against `wiom-tech/customer-app-kotlin` or its backend.** Their "states" are *proposals* — what the design says should exist — and carry `(?)` owners throughout. Every claim in them about what the customer app does *today* is an assumption unless it cites a ↻ profile; each entry closes with a **Verification TODO** naming what customer-code-truth-agent must establish before any downstream lane treats its states as real. No per-workflow rule may attach to a DESIGN-STAGE state. (Authoring convention 4, `_build/DECISIONS.md`: never assume current product behavior.)

Note the asymmetry honestly: the CSP inventory was built by 101 agents across discover/profile/verify runs; this one was built by one designer collating her own work. The DESIGN-STAGE half of this map is a *statement of design intent awaiting forensics*, and is labelled as such on every entry.

## §2 At a glance

**22 entries · 7 ↻ CODE-VERIFIED (3 of them REF) · 15 not code-verified (11 DESIGN-STAGE · 1 DESIGN/SPEC-STAGE · 2 PROBLEM-STAGE · 1 PROBLEM/DESIGN-STAGE).**

Legend — **↻** inherited code-verified profile (CSP inventory @ bbca195) · **DS** DESIGN-STAGE, not verified against code · **SPEC** SPEC-STAGE, state machine defined in a LOCKED OS spec, still unverified against code · **PS** PROBLEM-STAGE, diagnosed problem with no solution states (both defined at the head of §5) · **REF** refuted by the CSP inventory's adversarial re-read: a mode/branch/stage, not a distinct workflow · **T** reachable terminal · **F** funnel instrumented · states `(S)` server-owned / `(C)` client-derived / `(M)` mixed / `(?)` unknown · `†` terminal.

| Slug | Section | Evidence | Aud | Built | States | T | F | Conf |
|---|---|---|---|---|---|---|---|---|
| `customer-acquisition-booking` | §3 | ↻ | Cust | ✓ | 18 | ✓ | ✗ | high |
| `install-security-fee-payment` | §3 | ↻ | Cust (CSP/tech gated) | ✓ | 13 | ✓ | ✓ | high |
| `renewal-recharge-habit` | §3 | ↻ | Active cust + CSP rail | ✓ | 10 | ✓ | ✓ | high |
| `install-slot-scheduling` | §3 | ↻ | CSP + Cust handshake | ✓ | 11 | ✓ | ✓ | medium |
| `welcome-internet-first-recharge` | §3 | ↻ **REF** | Newly installed cust | ✗ | 4 | ✓ | ✗ | low |
| `serviceability-waitlist` | §3 | ↻ **REF** | Cust (not-serviceable) | ✗ | 4 | ✗ | ✗ | medium |
| `lead-allocation` | §3 | ↻ **REF** | Cust + CSP | ✓ | 5 | ✓ | ✓ | low |
| `recharge-understanding-education` | §4 | DS | Cust | ? | proposed | ? | none | design-stage |
| `rewards-redeem` | §4 | DS | Cust | ? | proposed | ? | none | design-stage |
| `offers-advance-booking` | §4 | DS | Cust (prospect) | ? | proposed | ? | none | design-stage |
| `value-wallet-ledgers` | §4 | DS | Cust | ? | proposed | ? | none | design-stage |
| `plan-vs-payment-projection` | §4 | DS | Cust | ? | proposed | ? | none | design-stage |
| `onboarding-address-first` | §4 | DS | Cust (prospect) | ? | proposed | ? | none | design-stage |
| `account-closure-exit` | §5 | DS/SPEC | Cust | ? | proposed | ? | none | design-stage |
| `forced-closure-refund-bond` | §5 | DS | Cust | ? | proposed | ? | none | design-stage |
| `netbox-return-for-all` | §5 | DS | Cust | ? | proposed | ? | none | design-stage |
| `cancel-pickup-inactive-plan` | §5 | DS | Cust | ? | proposed | ? | none | design-stage |
| `service-transfer-shifting` | §5 | DS | Cust (→ CSP) | ? | proposed | ? | none | design-stage |
| `pause-declaration` | §5 | DS | Cust | ? | proposed | ? | none | design-stage |
| `net-down-complaint` | §5 | PS | Cust (→ CC/CSP) | ? | proposed | ? | none | design-stage |
| `multi-account-recharge` | §5 | PS | Cust (multi-account) | ? | proposed | ? | none | design-stage |
| `installation-slot-journey` | §5 | PS/DS | Cust (post-booking) | ? | proposed | ? | none | design-stage |

The `?` columns on DESIGN-STAGE rows are deliberate, not lazy: *Built*, *Terminal reachability* and even state counts are exactly what customer-code-truth-agent has not yet established for them. Writing a ✓ or an integer there would launder a design proposal into a code claim. Each DS entry's own section (§4 and §5) carries its proposed states and its Verification TODO.

Two DS slugs sit in known tension with ↻ rows and must reconcile at verification time: `installation-slot-journey` (§5) rides the same handshake `install-slot-scheduling` (↻) profiles from code — the DS entry is the *experience redesign* of that code-verified machine, not a second machine; and `multi-account-recharge` (§5) is an identity-model gap over the same rails `renewal-recharge-habit` (↻) profiles.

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
**Spec home.** wiom-design-ux/customer-adoption-doctrine.md:24 (Doctrine 8 Experience Before Revenue), :50-52 (stages 7 Welcome Internet, 8 Guided Adoption… · **Escalation class.** None, and per doctrine none is permitted in a form that applies pressure. WF-22 and the no-pressure visual do…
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

## §4 DESIGN-STAGE workflows — recharge, value & onboarding

**Status of every entry in this section: DESIGN-STAGE — not verified against code.** These six workflows exist as maintainer prototypes, Figma reads and locked-with-maintainer design decisions (Rukmum's project records, Jul–Sep 2026), not as code-verified profiles. No state listed here has a wire citation; every owner is `(?)` until customer-code-truth-agent runs against `wiom-tech/customer-app-kotlin`. The only code-backed anchors cited are the CSP inventory's ↻ customer profiles [per CSP inventory @ bbca195]. Nothing in this section is a rule; per-workflow rules attach to these slugs once states are verified.

Legend as §2: `(?)` unknown owner · `†` proposed terminal.

---

### `recharge-understanding-education` — "रिचार्ज समझें": teaching the day paradigm without the ₹500 anchor
**status DESIGN-STAGE — not verified against code · Cust · teaching-surface · confidence low (design-stage)**

"कितना लगेगा?" — the customer arrives with a monthly-bill frame and a live ₹500/month anchor (the forced PAYG migration context, `project_payg_migration.md`); the flow must teach the day/week/month recharge shape FIRST and reveal price only on interaction, because any number visible on load is instantly compared against the anchor and loses (`project_recharge_understanding_page.md`: "Price reveals only on interaction"). Framing locked with maintainer: **total for the chosen duration**, never per-day, never a monthly equivalent — carried into the RU rulebook as recharge-belief-model.md RB-06/RB-07/RB-08 (DRAFT, `skills/wiom-customer-ux/recharge-belief-model.md`).

**Proposed states (9).** `paradigm-hero shown, price hidden`(?) · `price revealed by interaction (tap-card A / slider-drag B / reveal-all C)`(?) · `duration selected`(?) · `1-day row — deliberately untagged`(?) · `row with generic "offer" tag (2/7 दिन)`(?) · `14-day row — "best offer" tag`(?) · `non-14 selection → nudge-to-14 shown`(?) · `reward visible in offer section (persistent slot)`(?) · `handoff into recharge/payment flow`(?†)
**Proposed terminal.** No terminal of its own — the page ends by handing a chosen duration into the recharge flow; comprehension (recharge-belief-model.md RB-14: verified behaviourally, never assumed) has no designed observable yet.
**Funnel.** none — uninstrumented.
**Spec home.** `Downloads/recharge-understanding-page.html` — 3 designs on one page (A tap-a-card, B days-slider 1→30 "strongest paradigm teacher", C सबकी-कीमत-दिखाएं reveal-all), per `project_recharge_understanding_page.md` (prices ₹29/₹179/₹349/₹649 are placeholders) · offer-tag construct: `project_recharge_offer_tagging_decisions.md`, decisions locked 2 Sep 2026 (headline "up to 14 days free net", free days match duration 1:1 capped at 14; MoM at `Documents/MoM-recharge-offer-tagging.md`) · the paradigm's home-surface animation: `project_home_recharge_day_calendar.md` — Splash (Figma CA Sep Sprint 2026, file `2eedz4zZ2nA6j3EYjREcgR`, node 3001:20042) 212×200 slot swapped for a live day-range calendar, 11 variations in `Documents/recharge-calendar-11-variations.html`, shared artifact "ग्यारह रिचार्ज कैलेंडर" (claude.ai/code/artifact/e466bd97-7ed1-411b-95e7-37c5d9806675); V6 (end-date-as-hero, Jio calendar-validity precedent) noted as likely the most customer-useful.
**Cross-app edge.** none — teaching surface only; the money it leads to is this builder's recharge flow, and the CSP side sees only the resulting रिन्यूअल (glossary Usage Rule 7, LOCKED).
**Gaps.** (a) **Teaching-boundary placement unruled**: WF-24b / recharge-belief-model.md RB-12 (LOCKED) defer recharge-CYCLE teaching to Welcome Internet and bar it pre-payment, while this page exists precisely to re-teach the paradigm to migrating existing customers — whether a post-install migration surface is inside or outside the WF-24b boundary is not ruled anywhere; recharge-belief-model.md RB-02 (BINDING) separately bars re-teaching the mobile-recharge model itself. (b) **BLOCKING open decision carried from the 2 Sep MoM**: do 28/56/84-day recharges get the 14-day cap, nothing, or a different benefit — recorded as blocking the recharge screen design. (c) Nudge mechanic + frequency cap, reward state on renewal, zero-reward empty state, Hindi tag strings, and interaction with the ₹300 ज़मानत / welcome offer all open (same MoM). (d) Winner mechanic among A/B/C never picked; masked-coupon treatment (so the month total doesn't read as an increase) offered but unbuilt. (e) No comprehension observable → recharge-belief-model.md RB-14 unsatisfiable as designed.
**Verification TODO.** code-truth must establish: whether any recharge-education surface exists in `customer-app-kotlin` today and what the live plan-picker actually renders (tags, durations, prices); whether the Splash illustration slot (Figma 3001:20042) matches shipped layout; what events, if any, fire on plan selection — before any state above is treated as real.

---

### `rewards-redeem` — इनाम: earn on recharge, reveal, bank, redeem
**status DESIGN-STAGE — not verified against code · Cust · value/engagement · confidence low (design-stage)**

"मेरा इनाम कहाँ है, और कब लगेगा?" — the plan you pick decides the reward: a **14-दिन recharge carries the announced** `+14 दिन मुफ़्त` offer (green ऑफर badge, 14→28 doubling card, auto-applies when the current plan ends), while **1/2/7/28-दिन recharges earn a surprise** revealed only after नेट सेटअप (scratch / gift-coupon / kite reveals; मोती the Shih Tzu built but hidden), which must be **manually redeemed** — claiming only *banks* it (`project_rewards_one_flow.md`, the one merged flow; `isFourteen(d)` gates exactly 14, not ≥14). Redemption itself has three designed entries: recharge-to-redeem from the reward page, recharge-to-redeem from a chat nudge, and direct redeem with no recharge (`project_reward_redeem_3_flows.md`, incl. the 1-Sep बिल-का-विवरण screen whose one addition over the live bill screen is the green ₹0 free-days line).

**Proposed states (10).** `reward earned at payment (banked, pre-reveal)`(?) · `announced 14-day bonus queued — auto-apply badge, no button`(?) · `surprise unrevealed — plain house-style chat bubble + "इनाम देखें"`(?) · `reveal modal (scratch/gift/kite; मोती dormant)`(?) · `claimed/banked — मेरे इनाम card pending + "रिडीम करें"`(?) · `redeem-with-recharge in flight (bill screen, free-days line)`(?) · `direct-redeem in flight`(?) · `redeemed/live — "इस्तेमाल हो गया · नेट अब [date] तक"`(?†) · `auto-applied on plan end`(?†) · `empty state — "अभी कोई इनाम नहीं…"`(?)
**Proposed terminal.** Reward consumed → it stops being a holding and becomes **days in the history** (recharge-belief-model.md RB-17's handoff rule: one home unused, one landing once used, never two at once).
**Funnel.** none — uninstrumented.
**Spec home.** `Documents/wiom-rewards-one-flow.html` → live at rukmumvatsalya.github.io/wiom-rewards-one-flow/ (repo `rukmumvatsalya/wiom-rewards-one-flow`); artifact claude.ai/code/artifact/d664ee20-8522-44e9-8fe3-33b9703d1657 · `Documents/reward-redeem-3-flows.html` (`project_reward_redeem_3_flows.md`) · surprise-reveal canon: `project_shih_tzu_surprise_reward.md` — `Downloads/recharge-to-reward-flow.html`, artifacts fe1c7de9…329c2 and 71f0fc4a…47c51; festival-rotation vision (kite = Independence Day; rakhi/charkha/diya planned) · in-chat prompt corrected to a plain `.ci-bub` bubble per `chat-copy-guidelines.md` — no सरप्राइज़/offer language in chat; delight lives in the reveal.
**Cross-app edge.** none — earn/reveal/redeem is wholly in-app; no CSP or technician surface touches the इनाम lifecycle.
**Gaps.** (a) **T-01 tension, routed to lock authority**: the reward moment fires immediately after a recharge payment; WF-22b (LOCKED, T-01: "No celebration until the service works" — calm confirmation at payment, one delight moment post value delivery) does not say whether a post-recharge reveal for a customer whose net already works is post-value-delivery or celebration-at-payment. Already recorded as **T-C5** in this builder's `workflow-funnel-doctrine.md` §10 and as Payment Flows doctrine §4 Q4 — **who rules: Ashish Agrawal**; no reward-reveal may be staged as doctrine-compliant until ruled. (b) **recharge-belief-model.md RB-03 tension (LOCKED doctrine 3)**: "auto-credited promotional days are named violations" — yet the announced 14-day bonus auto-applies by design; needs the same sitting. (c) Surprise day-counts unconfirmed: 1→1, 2→2, 7→5 "to finalize later"; **28→7 is a fresh assumption not confirmed with anyone**, smaller than the 14-day bonus and harder to claim. (d) मोती is hidden (button commented out), default reveal is scratch — the dormant-state decision is undated for revival. (e) Two redemption semantics coexist across records (auto-apply copy vs manual रिडीम) — corrected in the one-flow build but the 3-flows file still auto-adds with recharge.
**Verification TODO.** code-truth must establish: whether any reward/इनाम construct exists on the wire (reward object, redemption endpoint, auto-apply job), whether the chat header 🎁 icon and मेरे इनाम page exist as shipped (the Figma read in `project_value_architecture_v2.md` node 14846-46426 saw tabs नये/इस्तेमाल हुए/बीते हुए — a Figma fact, not a code fact), and whether anything fires an event when a reward is banked or redeemed.

---

### `offers-advance-booking` — offers revealed before money, रिचार्ज = बुकिंग, serviceability-personalised
**status DESIGN-STAGE — not verified against code · Cust · customer-journey/money · confidence low (design-stage)**

"पैसे माँगने से पहले बताओ मुझे मिलेगा क्या — और मेरे इलाके का सच क्या है" — v2 of the one-flow booking prototype reveals three conditional offers (2→+2, 7→+7, 14→+14 दिन, perforated-ticket cards) *before* any money ask, keeps **the recharge itself as the booking** (a ₹25 booking advance was tried and dropped), banks all three at payment, and lets each fire later on its matching recharge length (`project_offers_advance_booking_v2.md`, 23 screens). A parallel merge onto Abhishek's Sep flow keeps **his** locked-offer semantics — offers locked to your name, pick one post-payment — with this builder's visuals only (`project_sep_offer_booking_flow_v2.md`). The personalisation layer on top: serviceability certainty tiers S0–S9 collapsed (28 Sep, maintainer's call) to **two gates, LIVE and SLOT** → the customer hears exactly one of two sentences — Group A "हम आपके इलाके में हैं" (14 दिन flat, short window) or Group B "हम अभी नहीं पहुँचे" (30 दिन flat + accrual + demand counter + नेट पास, never a date) — governed by the promise ladder (Time > Order > Information > Nothing) and **contingent generosity**: offer strength rises as certainty falls, but only via instruments that cost nothing unless delivered (`project_serviceability_personalised_offers.md`; 24 screens in `Documents/serviceability-screens.html`).

**Proposed states (12).** `edu screens (नेट बॉक्स / रिचार्ज मॉडल / no-charge)`(?) · `offers revealed (3 tickets, pre-money)`(?) · `serviceability GROUP A — live, date window`(?) · `serviceability GROUP B — not reached, नेट पास issued`(?) · `नेट पास fresh / 6-weeks-no-news / area-opened`(?) · `plan picked — downstream amounts driven`(?) · `recharge-as-booking paid`(?) · `offers banked (full-page reward moment)`(?) · `slot chosen → confirm`(?) · `chat handoff (payment confirm → 3-offer message → address ask)`(?) · `FAIL-01 — S0 collapsed post-payment: auto-refund + 45 दिन + #1 apology`(?†) · `FAIL-02 — window slipped: +3 दिन auto-added`(?)
**Proposed terminal.** Booking paid + slot confirmed → the lead leaves the customer surface for CSP allocation; on the customer side the journey continues into setup tracking (→ `onboarding-address-first` / chat), so the clean terminal here is the handoff itself — or FAIL-01's refund.
**Funnel.** none — uninstrumented.
**Spec home.** rukmumvatsalya.github.io/wiom-rewards-one-flow/`v2.html` (repo `wiom-rewards-one-flow`; v1 untouched) · `sep-offer-v2.html` same repo (source: `abhishekgarg-wiom/sep-offer-booking-flow`) · `Documents/serviceability-screens.html` (gate + S0–S9 + नेट पास ×3 + FAIL-01/02 + 4-type waiting messages + decision matrix).
**Cross-app edge.** hands off to → **csp:lead-allocation** (booking → CSP install candidate; the shipped acquisition flow's true terminal is `lead_allocated` with a refundable ₹100 `booking_deposit` [per CSP inventory @ bbca195]) and the slot leg to → **csp:install-slot-scheduling** (two-actor cross-app handshake [per CSP inventory @ bbca195]). The Group-B capacity hole also implies a CSP-side instrument: a "मेरे यहाँ जगह नहीं" toggle in the partner app — CSP-builder territory, flag O-CSP-SURFACE if a run reaches for it.
**Gaps.** (a) **Two incompatible offer models coexist** — conditional-auto-fire (this builder's) vs locked-pick-one (Abhishek's); the merged file deliberately keeps his semantics, and the merged flow **celebrates twice** (after payment and after booking-confirm) — known duplication left in, to raise if that version goes forward. (b) **WF-24b tension**: edu2 teaches the recharge model pre-payment; T-02 (LOCKED) bars recharge-cycle teaching before Welcome Internet — the edu-screen content needs a teaching-boundary ruling (recharge-belief-model.md RB-11's commercial-truth-set is the permitted scope). (c) **WF-22b tension**: the full-page reward moment sits immediately after payment (same T-C5 question as `rewards-redeem`). (d) First offer "2 pe din extra" built as 2→+2 on the doubling pattern — **confirm if +1 was meant**. (e) **CAPACITY is untracked by decision** — S3 addresses sit silently inside Group A and surface as install-day failures, making FAIL-01 the primary absorber of an untracked failure mode, not an edge case. (f) The one DECIDE from the matrix is open: whether to take money at S3 at all (maintainer recommendation: ship the ₹0 pass first, measure, add cash later); advance-booking money, where taken, held as **days not rupees** with an auto-refund date (ties to `project_first_recharge_as_booking_fee.md`). (g) Prices placeholders throughout.
**Verification TODO.** code-truth must establish: the shipped acquisition flow's actual screens vs this redesign (baseline is `customer-acquisition-booking` ↻, 18 states, high confidence [per CSP inventory @ bbca195]); whether any serviceability tiering beyond a binary check exists on the wire (`serviceability-waitlist` was REFUTED as a distinct workflow [per CSP inventory @ bbca195]); whether any offer/reward object survives payment server-side.

---

### `value-wallet-ledgers` — दिन / ₹-छूट / ₹: three value units, one home each, no merged wallet
**status DESIGN-STAGE — not verified against code · Cust · value-architecture · confidence low (design-stage)**

"मेरे पास क्या है, और वो कब काम आएगा?" — the five apparent value units (recharge days, इनाम days, कूपन, मुआवज़े के घंटे, ₹) collapse to **three**: **दिन** (extends नेट — a day is a day whoever gave it), **₹ छूट** (कूपन — reduces what you pay), **₹** (money that moved) — maintainer's correction 21 Aug 2026, do not re-split (`project_value_architecture_v2.md`). The v2 merged **मेरे पास क्या है** wallet is **DEAD** (maintainer rejection, same day: a designer's abstraction that made मेरा नेट do four jobs) — the replacement rule is a **handoff, not a merge**: इनाम lives in मेरे इनाम → becomes days in history; कूपन lives in मेरे कूपन and **auto-applies inside the recharge flow, not as a page** → becomes a discount on a receipt; मुआवज़ा has no holding state → becomes days/hours in history (carried as recharge-belief-model.md RB-17, DRAFT). Sticky rule (maintainer, emphatic): the pinned card states truth only — no days, no CTA, not tappable; **three roles, no overlap: sticky states truth · chat does the nudging · header holds the doors.**

**Proposed states (9).** `इनाम held — नये / इस्तेमाल हुए / बीते हुए`(?) · `इनाम auto-apply queued (green ✓, no action) vs manual (amber 🕐 + countdown + रिडीम)`(?) · `कूपन available`(?) · `कूपन auto-applied in recharge — price visibly changes on the plan row`(?) · `कूपन used → discount on a receipt`(?†) · `कूपन expired`(?†) · `मुआवज़ा issued (two chat bubbles: apology naming the outage + quieter coupon)`(?) · `मुआवज़ा landed as days/hours in history`(?†) · `hero shows "18 दिन 4 घंटे बाकी" (hours never rounded, never claimed to move the end date)`(?)
**Proposed terminal.** Every unit's terminal is its history landing: days in the day ledger, discount on a receipt, hours in history — never a second holding surface.
**Funnel.** none — uninstrumented.
**Spec home.** `Documents/wiom-value-architecture-v2.html` + clickable `Documents/wiom-v2-prototype.html` + final `Documents/wiom-v3-prototype.html` (चैट → 🎁 → मेरा नेट = hero + रिचार्ज करें + two rows; ⋮ → मैनेज करें → कूपन · भुगतान की जानकारी; भुगतान की जानकारी = the one history, ₹ with days beneath, इनाम/मुआवज़ा in info-purple, no ₹0 ever) · Figma verified reads: कूपन विवरण frames 427325659/427325658 (coupon strings, caps, T&C) and node 14846-46426 (chat 🎁 header, reveal-as-bubble — complies with `feedback_chat_basic_bubbles_no_promo_cards.md`; इनाम tabs adopted verbatim).
**Cross-app edge.** none directly — but मुआवज़ा originates in outage/complaint handling whose resolution machinery is CSP-side (→ csp:restore-flow [per CSP inventory @ bbca195]); the customer surface only renders the apology.
**Gaps.** (a) **The conditional-apology problem** — the live-copy chat bubble calls three different things इनाम, makes compensation for Wiom's own outage **conditional on paying online and on time**, and thanks the customer for cooperating during an outage; v2 splits it (apology naming the outage + new end date, then a separate quieter coupon bubble) and renames compensation **मुआवज़ा** (owed) vs **इनाम** (earned/gifted) — the rename is a glossary matter (customer-language-agent lane; glossary today maps Reward → इनाम only) and the conditionality is an Operational-Honesty breach candidate for the lock authority. (b) **Three open questions block the design**: can two coupons apply to one recharge (कुल राशि ₹100 implies yes; T&C says single-use only)? do मुआवज़ा hours move the end date — must the hero read 18 दिन 4 घंटे? do इनाम days and a coupon stack in one recharge (v2 assumes yes)? (c) Coupon-screen findings stand: ₹30-तक-की-छूट capped at 10% means the headline is a number most customers never receive; three identical अभी-लाभ-उठाएं CTAs; raw expiry instead of countdown; used coupons should show realised value. (d) इनाम-page Figma bug: card says "जोड़ दिया गया है" then offers "अभी रिडीम करें"; both cards carry the same green ✓. (e) "नये" tab label semantically wrong for a weeks-held reward (उपलब्ध better) — flagged, not changed.
**Verification TODO.** code-truth must establish: whether कूपन, इनाम and compensation exist as wire objects with states (or only as chat strings — मुआवज़े के घंटे "exists only as a chat message" per the design-stage inventory); whether coupon auto-apply is feasible in the shipped recharge flow; what the pinned card can render today.

---

### `plan-vs-payment-projection` — one event log, two projections: मेरा नेट (days) vs भुगतान और रसीदें (₹)
**status DESIGN-STAGE — not verified against code · Cust · IA/projection · confidence low (design-stage)**

"मेरा नेट कब तक चलेगा?" vs "मैंने दिया क्या था?" — the customer keeps a ledger of **days**; the shipped screen is a ledger of **rupees** with बिल की अवधि demoted to grey metadata, which is why ₹0 events (free days, इनाम days) break it (`project_plan_page_vs_payment_page.md`). Resolution: **one event history, two projections** — मेरा नेट = destination, present tense, days-denominated (days remaining + end date hero; no rupee is ever the hero); भुगतान और रसीदें = archive, past tense, rupee-denominated; रिचार्ज is the only event on both, projected differently. Carried as recharge-belief-model.md RB-15/RB-16 (DRAFT). The IA reality this lands in (verified in Figma, not assumed): **the app has no nav and no home — chat IS the home**; the receipts ledger sits 3 taps deep (chat → ⋮ → मैनेज करें → भुगतान की जानकारी), and **no रिचार्ज करें row and no मेरा नेट row exist anywhere** — the highest-frequency job in a PAYG product has no entry point outside a chat nudge.

**Proposed states (8).** `मेरा नेट hero — days remaining + end date`(?) · `queued entitlements visible (free/reward days)`(?) · `payment card पूरा`(?†) · `payment card जारी (no deadline, no exit — today's forever-pending)`(?) · `refund card (completed — no TXN ID, no ⬇ today)`(?†) · `कैश method variant`(?) · `failed payment / failed-reversed refund`(?) — **entire column missing from the Figma card matrix** · `₹0 service event — renders in the day ledger only, never as a rupee row`(?)
**Proposed terminal.** None — both surfaces are standing projections, not journeys; the only terminal-like event is a history row becoming immutable.
**Funnel.** none — uninstrumented.
**Spec home.** Figma node 178-43895, file `8OMg9BTNhVDJxQ5ii10OWj` "CA Final Dev → Jan 2026 Onwards" — भुगतान की जानकारी, 11 hand-authored cards, 3×2×2 matrix (रिचार्ज ₹1,549 / नेट-बॉक्स ज़मानत ₹300 / बुकिंग ₹100 × भुगतान/रिफंड × पूरा/जारी) · chat/⋮/मैनेज करें path: nodes 182-62545, 182-62555, 178-41647 · prototypes `Documents/wiom-plan-vs-payment.html`, `wiom-plan-payment-prototype.html` (v1), superseded for structure by `Documents/wiom-v3-prototype.html` (see `value-wallet-ledgers`).
**Cross-app edge.** none — but the missing refund states matter to the bond write-off protocol's partial/wallet-only refunds (`reference_closure_os_bond_protocol.md`) whose delivery legs are CSP/ops-side (→ csp-system closure/recovery lanes).
**Gaps.** (a) **Failure column missing entirely** — a failed recharge shows "प्रक्रिया जारी है" forever; no partial or wallet-only refund card exists although the bond protocol produces them; TXN ID + ⬇ receipt absent on all completed refund cards. (b) Copy bugs on the frame: `बिल की अवधि` contradicts the recharge reframe (→ `नेट की अवधि`; canonical example under recharge-belief-model.md RB-05); सिक्योरिटी/सिक्युरिटी/ज़मानत for one concept; रिफंड vs रिफ़ंड on one card; कैंसिल → रद्द; `!` on flat-tone cards. Frame confirms ₹300 (not ₹250) for the नेट-बॉक्स deposit — feeding the open ₹300-vs-₹250 conflict (Payment Flows doctrine §4 Q1). (c) **Internal supersession to resolve**: this record recommends expanding the pinned card to `चालू है · 18 दिन बाकी` and making it tappable; the later v3 ruling (21 Aug, `project_value_architecture_v2.md`) bars anything on the sticky — मेरा नेट is reached from the 🎁 header icon instead. The v3 ruling is the maintainer's later word; the pin-expansion recommendation should be treated as superseded, but no sitting has recorded it. (d) **Agreed first thing to solve** before any new surface: close the recharge → नेट confirmation loop on the existing screen (success states the service outcome; pending gets a deadline + exit; add failed). (e) Identity-model split: chat pin says `घर का नेट: रमेश`, मैनेज करें says डिवाइस ID — two models for one connection (ties to the `multi-account-recharge` entry; evidence: `evidence/multi-account-identity-gap/`).
**Verification TODO.** code-truth must establish: whether the system emits an **activation event or only payment-success** — if only the latter, "28 दिन जुड़े" is a promise the app cannot keep (the record's own open question); whether the 11-card matrix matches shipped renderers; what the pinned card and ⋮ menu actually contain on HEAD.

---

### `onboarding-address-first` — address before money: serviceability proven, then the first recharge books it
**status DESIGN-STAGE — not verified against code · Cust · customer-journey · confidence low (design-stage)**

"पहले बताओ मेरे घर लग सकता है — फिर पैसे की बात" — reorder the acquisition flow so **address and serviceability come before plan and payment**: splash → ONE landing screen with 3 auto-sliding feature slides (the CTA changes per slide and *is* the next question; slide 1 carries the V11 calendar animation) → number → OTP → **address immediately** (GPS pin + house/floor/landmark) → animated partner-serviceability check → named partner confirmed (+ distance) → plan selection (1/2/7/14/28, 14 preselected "सबसे अच्छा ऑफ़र") → **UPI payment framed as the first recharge, not a booking fee** → booked → setup-tracking timeline (`project_onboarding_address_first.md`, 7 Sep 2026). The JTBD spine (cross-ref `project_address_capture_jtbd.md`, Satyam's layered framing, extended to 4): Customer JTBD (वर्मा जी — पता share करना, भरोसा रहे CSP पहुँचेगा) · CSP JTBD (राजेश जी — feasibility decision at booking time; deepest fear "commit के बाद पता चले लग ही नहीं सकता") · Wiom objective (structured + verifiable capture) · CSP execution requirement (doorstep से पहले actionable truth). **Address capture = serviceability checkpoint, not contact info.**

**Proposed states (11).** `landing — slide 1/2/3 (autoplay, CTA mutates; स्किप from slide 2)`(?) · `number entered`(?) · `OTP verified`(?) · `address captured (GPS pin + house/floor/landmark)`(?) · `serviceability check running (3-step wait, auto-advances)`(?) · `partner confirmed`(?) · `not serviceable → off-ramp into the Group-B promise (see offers-advance-booking)`(?) · `plan selected (slide-3 slider choice preselects here)`(?) · `first-recharge payment in flight`(?) · `booked — "recharge days start the day net goes live" stated on purpose`(?†) · `setup tracking (partner card + call)`(?)
**Proposed terminal.** Booking success hands the lead off-app; the customer-side resting state is the setup-tracking timeline until install day.
**Funnel.** none — uninstrumented.
**Spec home.** `Documents/onboarding-address-first.html` (12 screens, rail harness, house tokens) · slide-1 animation ported from `Documents/recharge-calendar-11-variations.html` V11 (see `recharge-understanding-education`) · reframe lineage: `project_first_recharge_as_booking_fee.md` (recharge-as-booking-fee experiment + refund tag) and its L2 variant.
**Cross-app edge.** hands off to → **csp:lead-allocation** (the shipped flow's terminal is `lead_allocated`; today money enters as a refundable ₹100 `booking_deposit`, which this redesign replaces with the first recharge [per CSP inventory @ bbca195]) → then **csp:install-task-lifecycle** / **csp:install-slot-scheduling** for execution. The address-capture layer is itself a cross-app contract: the CSP JTBD pack's system rule — booking acceptance must link to a CSP feasibility check; uncertain feasibility → a "tentative interest" state, not a confirmed booking — writes a state into BOTH inventories if adopted.
**Gaps.** (a) **Address capture is not decision-grade** — the whole JTBD problem: the customer doesn't know what detail is "enough" (landmark? gali? floor? pin?); the flow sketches fields but no structure/validation that would surface gaps *before CSP dispatch*, and the "tentative interest" state exists nowhere. (b) **Payment-semantics conflict with shipped truth**: first-recharge-as-booking vs the live refundable ₹100 `booking_deposit` [per CSP inventory @ bbca195] — the token-tension already recorded as Payment Flows doctrine §4 Q2 (₹10/₹23/₹100 three token stories). (c) Prices ₹35/65/199/349/649 are placeholders, not locked; 14-day preselection + "सबसे अच्छा ऑफ़र" must reconcile with the 2 Sep tagging decisions (best-offer tag, 1-day untagged). (d) Slide-2/3 education content pre-payment needs the same WF-24b scoping as `offers-advance-booking` gap (b) — recharge-belief-model.md RB-11's commercial truth set is the ceiling. (e) The serviceability off-ramp's promise content is owned by `offers-advance-booking`'s Group A/B model; the two prototypes have not been merged. (f) The parallel L2 "Locked Users" offer variant (`project_first_recharge_l2_offer_variant.md`) is a second competing front door — unreconciled.
**Verification TODO.** code-truth must establish: the shipped acquisition order (the baseline `customer-acquisition-booking` ↻ profile, 18 states, splash → auth → … [per CSP inventory @ bbca195]) and exactly where address is captured in it today; whether a serviceability check exists pre-payment on the wire; what the booking payment object actually is on HEAD (amount, refund tag, state machine) — before any reordering claim is treated as buildable.

## §5 DESIGN-STAGE workflows — lifecycle, exit & support

*Nothing in this section is code-verified. Every entry below exists as a PRD, an OS spec, a prototype, or a problem record — not as a profiled state machine in a shipped repo. States carry `(?)` owners throughout: the owner column is a design intent, not a wire fact. Each entry closes with the Verification TODO that a code-truth pass must clear before any per-workflow rule may attach to a named state here. Funnels are "none — uninstrumented" in every entry below; where a spec declares events, that is recorded under Verification TODO, not under Funnel.*

*Status vocabulary used below:* **DESIGN-STAGE** = designed by the maintainer, unverified against code. **SPEC-STAGE** = the state machine is defined in a LOCKED OS spec (`github.com/aditgoel-ship-it/wiom-cust-os-docs`), still unverified against shipped code — a stronger source than a prototype, still not wire truth. **PROBLEM-STAGE** = a diagnosed problem with a JTBD, no solution states at all; listed so the gap has an address.

---

### `account-closure-exit` — Customer account closure / exit (Closure OS journey)

**status DESIGN-STAGE / SPEC-STAGE — not verified against code** · Customer · account-lifecycle · confidence low (design) / medium (spec-side state machine)

"मैं जा रहा हूँ — मेरा पैसा और मेरा हिसाब साफ़ करो" — the whole customer-side exit: from the first lapse or declaration, through recall/reversal, device custody, the refund, to CLOSURE_FINAL. The spec layer is strong — Closure OS v2.0 (LOCKED 2026-06-16, `os-specs/wiom-cust-closure-os-v2.0-locked-20260616.md`) defines two orthogonal machines (relationship × custody), five closure conditions, and a 4-stage refund lifecycle — but no part of that machine has been verified against shipped customer-app code. The maintainer's design work covers **11 scenarios**: 4A self-initiated (non-reaffirmation/passive lapse · explicit choice + pro-rata · reversal/welcome-back · refund tracker · custody dispute · non-recovery + D-007C · life-event overlay · B2I pre-install CLOSURE_HANDOFF) and 4B CSP migration (seamless CONNECTION_CHANGED continuity · service gap/plan frozen · forced/declined → full C2) — where 4B is mostly **continuity, NOT closure** (same `service_instance_id`); only no-alternative (N5) and customer-declines (N6) reach closure. Design was then rebuilt as **3 grounded cases** from Shail's PRDs: Case 1 non-reaffirmation (calm recall, deposit-first, NO pro-rata per BR-04), Case 2 explicit choice (immediate initiation, pro-rata at CLOSURE_INITIATED per BR-02/INV-01), Case 3 Wiom-initiated forced closure (apology-not-transaction; → `forced-closure-refund-bond` below).

**Proposed states** (SPEC-STAGE where Closure OS v2.0 defines them; all `(?)` — unverified against code). Relationship machine: `ACTIVE_ENTITLED`(?) · `recall window (GRACE-adjacent calm period)`(?) · `CLOSURE_INITIATED`(?) · `RECALL_CANCELLED (reversal, same SI)`(?) · `CLOSURE_HANDOFF (B2I pre-install)`(?) · `CLOSURE_FINAL`(?†) — the 4A machine is a 13-state spine with 10 reason codes converging on CLOSURE_INITIATED→CLOSURE_FINAL or reversing to ACTIVE_ENTITLED [per Closure OS v2.0 §4A, SPEC-STAGE]. Custody machine: `self-return / pickup pending`(?) · `dual-attestation handover`(?) · `RECOVERY_IN_PROGRESS`(?) · `not-recovered → non_recovery_reason (7 codes)`(?) · custody-dispute → **v3.0 delta: `CUSTODY_DISPUTED` removed — disputes auto-resolve inside `CP-CLOSURE-20` (7-day adjudication, confidence=AMBIGUOUS, never branded a refuser; Doctrine #11 / INV-EXIT-01)** — the only customer-facing change in the 22-Jun v2.0→v3.0 relock (B2I v5.0 / Recovery v3.0 are boundary-test cleanups with zero customer-facing surface). Refund machine: see `forced-closure-refund-bond`.

**Proposed terminal.** `CLOSURE_FINAL`(?†) — and the spec's load-bearing nuance: closure gates on refund **Stage 3 FINALIZED initiated, not Stage 4 EXECUTED** [Closure OS v2.0 §5.11, SPEC-STAGE]. Reversal is a non-terminal exit back to ACTIVE_ENTITLED.

**Funnel.** none — uninstrumented. No closure event spine exists in any design doc read.

**Spec home.** Closure OS **v2.0 LOCKED 2026-06-16** + **v3.0 re-lock 22 Jun** (+ ESR v2.4, SPR v2.9) — `github.com/aditgoel-ship-it/wiom-cust-os-docs` · PRDs (owner Shail, all v0.2.2, DRAFT): `wiom-nonreaffirmation-closure-PRD-v0_1.5.html`, `wiom-explicit-choice-closure-PRD-v0_1.5.html`, `wiom-initiated-forced-closure-service-unavailability-PRD-v0_1.5.html` (Downloads) · Prototypes (repo `rukmumvatsalya/wiom-os-comparison`): `closure-cases.html` (tabbed 3-case shell, Prototype/Design toggle), `closure-build-delta.html` (Reuse/Improve/Add build map), `closure-build-checklist.html` (30 items), `closure-new-screens.html` (28 net-new screens: 9/7/8/4). Earlier superseded: `closure-exit-flows.html`, `closure-exit-master-flow.html`.

**Cross-app edge.** Device pickup/recovery leg hands off to → **csp:`device-pickup-return`** (SUB, code-verified in the CSP inventory) and → **csp:`netbox-recovery`** (PRI, code-verified; NBREC = recovery from a churned customer — exactly this flow's custody leg, with its own code-verified non-happy paths). The 4B migration scenarios ride → **csp:`csp-exit-journey`** (code-verified) on the partner side.

**Gaps.** (1) What the live app has today is maintainer-recorded from a June-2026 explore pass, not a CSP-inventory profile — recorded as: only a transactional cancel-reason list, RouterRecovery self-drop(₹300)/pickup(₹250) + UPI refund, a PaymentHistory that filters refunds out, GRACE with no recall comms; nothing for refund-stage tracking, pro-rata, reversal, custody dispute, write-off, SD-first recall, life-event, or CSP-migration continuity **[ASSUMPTION — verify via customer-code-truth-agent]**. (2) PRD TBDs pending Satyam/Legal: advance-notice period, reroute ceiling, CP-CLOSURE-CONFIRM-WINDOW, UPI-RETRY count, UPI name-mismatch policy — designs carry placeholders. (3) The per-scenario file and the delta file disagree on rendering doctrine (screen-everywhere vs chat/screen split) — the chat/screen split is the governing one per the belief-stabilization lane.

**Verification TODO.** Establish against the live customer repo: which CustomerStatus values actually exist (memory records `ACTIVE/GRACE/ROUTER_REFUND_ORDER_*` in RenewalModels.kt **[ASSUMPTION — verify via customer-code-truth-agent]**); whether ANY Closure OS state (CLOSURE_INITIATED, PROVISIONED, RECALL_CANCELLED) has shipped; whether the refund-lifecycle/reversal/write-off specced since v1.2 ever reached customers (flagged unverified in the v3 comparison work); commit + corrections recorded per §8.

---

### `forced-closure-refund-bond` — Forced-closure refund delivery + Bond Write-Off Protocol A–D

**status DESIGN-STAGE — not verified against code (spec facts verified against the LOCKED OS text)** · Customer (disengaged — uninstalled app / unreachable / failed rail) · money overlay on `account-closure-exit` · confidence low (design) / high (spec facts)

How refund money reaches a customer the app can no longer reach, after a Wiom-initiated forced closure (reason 8, `service-unavailability`). The one entry in this section whose spec layer is **verified against the LOCKED OS text itself** (`reference_closure_os_bond_protocol.md`, verified against Closure OS v2.0 LOCKED 2026-06-16): cite those facts as spec-verified, not assumption — they are still unverified against shipped code. Design model: **two parallel tracks, money leads** — Track 1 Money (4-stage lifecycle → bond ladder A–D), Track 2 Device (custody; for reason 8 every device outcome is no-penalty, trust NONE, device NEVER gates or reduces the money). Governing principle: **the channel that failed (the app) cannot be the channel of repair** — WhatsApp thread is home, login-less web handshake (number→OTP→UPI/confirm-device/declare-lost) is the doorway, IVR/CC is fallback; never ask the customer to reinstall the app, in any phase.

**Proposed states** (spec-verified against Closure OS v2.0 LOCKED; all `(?)` — unverified against code). Refund lifecycle [§5.11]: `ELIGIBLE`(?) → `PROVISIONED (amount reserved + customer-visible — the deadlock break for the "device taken, money held" class)`(?) → `FINALIZED`(?) → `EXECUTED`(?†). Bond Write-Off [§5.12], triggered on `CUSTOMER_UNREACHABLE` at longstop OR `NO_UPI` payment failure, **device-agnostic — it only delivers money already determined owed**: `Phase A — automated UPI retry, Day 0–7 (CP-CLOSURE-WO-AUTO-WINDOW=7)`(?) · `Phase B — ops fallback, Day 7–30 (WO-OPS-WINDOW=30, ≤3 attempts WO-OPS-ATTEMPTS=3; alternate UPI / bank / cash via CSP — cash is sanctioned in Phase B ONLY)`(?) · `Phase C — alt payout, Day 30–60 (LOCKED spec = WALLET_CREDIT only)`(?) · `Phase D — REFUND_WRITTEN_OFF at Day 60 (CP-CLOSURE-BOND-HOLD-LONGSTOP=60; explicit/auditable; reactivates on re-entry per AMD-CM-18; prohibited before A/B/C exhausted per INV-EXIT-29)`(?†). Attribution rail: 7 `non_recovery_reason` codes [§5.5] with the **D-007C filter (INV-EXIT-28)**: `CUSTOMER_REFUSED` may be set ONLY on genuine (not circumstantial) refusal AND Wiom's committed actions complete — else `CSP_OPERATION_FAILURE`/`THIRD_PARTY_UNAVAILABLE`. Reason-8 refund is **unconditional full C2 (deposit + all unused balance), regardless of device, via PRD BR-05** — refund-without-device is NOT a bond-protocol clause; it is decided upstream by §5.4 reason + §5.5 code.

**Proposed terminal.** `EXECUTED`(?†) on any successful rail, else `REFUND_WRITTEN_OFF`(?†) — a parked, reactivatable terminal, not an extinguished one (AMD-CM-18).

**Funnel.** none — uninstrumented.

**Spec home.** Closure OS **v2.0 LOCKED 2026-06-16** §5.11/§5.12/§5.5 (spec-verified via `reference_closure_os_bond_protocol.md`) · PRD `wiom-initiated-forced-closure-service-unavailability-PRD-v0_1.5.html` (Shail, v0.2.2, DRAFT) · Design: `Downloads/wiom-forced-closure-refund-bond-protocol-flow-v0.1.html` (two-track swimlanes, Day 0→60 timeline, phase cards with WhatsApp-style Hindi comms, web-handshake screens, action×phase execution map).

**Cross-app edge.** Phase-B "cash via CSP" and every field visit (device recovery, on-spot disbursement) execute through the CSP: hands off to → **csp:`device-pickup-return`** / **csp:`netbox-recovery`** (both code-verified). The cash-disbursement leg has **no CSP-side workflow at all** today — a boundary with only one bank.

**Gaps — the 4 open questions for Shail/Satyam (all PROPOSED, none in locked spec).** (1) Phase-C wallet-only is wrong for reason 8 — no service exists in a dead area to spend wallet credit against; proposed reorder to cash/bank-first. (2) No `DEVICE_LOST_DECLARED` taxonomy code exists — risk of mis-coding a lost-device declaration as `CUSTOMER_REFUSED` → wrong forfeiture. (3) Cash-disbursement proof is undefined in spec (device pickup-proof IS defined, §5.2 — a real proof asymmetry); proposed OTP-receipt + signed/thumbprint voucher + geotagged photo. (4) One handshake, two independent legs (Device → `DEVICE_RECOVERED`; Cash → new `CASH_DISBURSED` event) rather than a separate cash handshake.

**Verification TODO.** Whether any refund-lifecycle state is persisted anywhere customer-visible today; whether WhatsApp outbound exists as a rail at all (no outbound rail is on record anywhere in this inventory — see §7); whether the "524 stuck-refund" class the PROVISIONED stage was designed to fix is measurable in current data. Commit + corrections per §8.

---

### `netbox-return-for-all` — Netbox Return for All (return decoupled from refund)

**status DESIGN-STAGE — not verified against code** · Customer · device-custody / support · confidence low

"नेट बॉक्स वापस करना है" for **every** holder — including J3/J4 no-deposit customers. Core unlock per PRD v0.4: the "Return netbox" option is gated on refund eligibility today, so no-deposit customers cannot raise a pickup at all [per PRD v0.4 — a PRD claim about current behavior, **[ASSUMPTION — verify via customer-code-truth-agent]**]; the fix gates on *netbox held · no open pickup · plan active or inside C-08* and resolves the deposit branch **after** the tap. Five guardrails: G1 return≠refund · G2 no money where none is due (zero tolerance) · G3 one pickup at a time · G4 missing UPI blocks nothing · G5 full amount before submit.

**Proposed states (10, designed).** `T1/T2/T3 menu entry states`(?) · `T5 confirm bottom sheet (new)`(?) · `C-02 amount-free drop-mode (new variant)`(?) · chat states `T5, T12, T10, T7, T14/T8, T2, T15`(?). Design decisions on record (not to be silently re-litigated): confirm is a bottom sheet, not a centre dialog; PRD R6a's "two buttons" built as a split text-link row per the chat-bubbles rule (flagged to PM, not silently reinterpreted); `netbox_pickup_confirmed_no_refund` must be **its own workflow**, never T6's template with amounts nulled (nulling leaks "₹0"/empty UPI and breaks G2); T14 refund-pending is two bubbles (pickup / money) carrying "साथी का आना इस पर नहीं रुकेगा।"; return/cancel/retry never use `negative.primary`.

**Proposed terminal.** Pickup raised and confirmed (chat T15 / confirmation state)(?†); the refund branch terminates independently — that decoupling IS the feature (G1).

**Funnel.** none — uninstrumented.

**Spec home.** `Netbox_Return_For_All_PRD.md` v0.4, 15 Sep 2026 (PM Namrata Biswas, Eng Akash Sharma — DRAFT) · Design: `Documents/netbox-return-states.html` (10 states, Wiom DS tokens, final Hindi copy) · artifact `2d1a0d0f-7047-4158-81ea-6d1ecbddbb55`.

**Cross-app edge.** The raised pickup becomes a CSP task: hands off to → **csp:`device-pickup-return`** (SUB, code-verified, 16 states — the partner-side half of this exact handshake).

**Gaps.** Open, blocking: does raising a pickup stop नेट immediately or only at collection? — three designed screens carry that promise either way. C-08 < C-04 silent dead zone. Which of the 8 message workflows already exist is unestablished.

**Verification TODO.** Confirm the current refund-eligibility gate in code; establish which chat workflows (T-series) ship today; resolve the stop-नेट timing question with backend truth before the promise copy locks. Commit + corrections per §8.

---

### `cancel-pickup-inactive-plan` — Cancel netbox pickup on an inactive plan

**status DESIGN-STAGE — not verified against code** · Customer · device-custody / support · confidence low

Plan lapsed + open pickup + customer taps "cancel pickup" → today they are bounced to chat workflow `cancel_netbox_pickup_plan_inactive`; the tap cancels nothing (only a completed recharge rescues a pickup) and the message never says the netbox goes anyway without a recharge [per PRD v0.3's problem statement — **[ASSUMPTION — verify via customer-code-truth-agent]**; the PRD cites customer-java#105 (menu cancel, released 13 Aug 2026) and #122 (chat intent) as the shipped substrate]. The fix: replace that chat message with an in-place bottom sheet carrying 5 facts and two ways forward. Guardrails: G1 this flow cancels nothing · G2 nothing is charged · G3 always told the netbox goes unless they recharge · G4 told once, no duplicate chat message.

**Proposed states (12, designed).** `T1 customer-raised`(?) · `T1b system-raised`(?) · **`T2 the recharge-or-continue choice sheet — the only new screen`**(?) · `T4 plan page`(?) · `T5 chat ack`(?) · `T6 backed out`(?) · `T8 left without paying`(?) · `T9 unconfirmed (C-02 60s)`(?) · `T3 not offered (C-01)`(?) · `P2 already collected`(?) · `P1 recharge mid-flight`(?) · `AC-REG-1 live plan`(?). Design calls on record: T2 = 3 status facts then an अगर-तो consequence pair (positive.tint "अभी रिचार्ज किया तो" / warning.subtle "रिचार्ज नहीं किया तो" — the second block IS G3); CTA vertical stack, Primary "रिचार्ज करके वापसी रोकें", Tertiary "वापसी होने दें", **not Destructive**; T3 removes the row entirely rather than disabling; T9 stays neutral, not negative.tint.

**Proposed terminal.** Either recharge completes (pickup auto-rescued, → recharge rails)(?†) or the customer lets the return proceed (pickup continues to its own terminal in `netbox-return-for-all` / csp:`device-pickup-return`)(?†). This flow itself cancels nothing by design (G1).

**Funnel.** none — uninstrumented (M1 baseline unfilled in the PRD).

**Spec home.** `Cancel_Netbox_Pickup_Inactive_Plan_PRD.md` v0.3, 15 Sep 2026 (Namrata Biswas / Akash Sharma — DRAFT; builds on Jaivin Prajapati's Cancel_Device_Pickup_PRD v0.2) · Design: `Documents/cancel-pickup-inactive-plan-states.html` (12 states, rail nav + per-state token/anchor panel).

**Cross-app edge.** The pickup being (not) cancelled is the partner's task: → **csp:`device-pickup-return`** (code-verified). The rescue path exits into the recharge rails (§4's money workflows).

**Gaps.** Menu vs chat now give different answers (AC-REG-4 vs #122). The "return goes ahead otherwise" line is maintainer-added and needs PM sign-off. C-02 60s default, M1 baseline, 3 Consulted names unfilled. Jaivin's R5 is being overridden — he must be told. The T4 info banner is a maintainer addition outside the PRD's §1 Boundary.

**Verification TODO.** Confirm `cancel_netbox_pickup_plan_inactive` exists and what it says today; confirm #105/#122 shipped behavior; establish C-02's real value. Commit + corrections per §8.

---

### `service-transfer-shifting` — Service transfer / shifting (customer relocation, 5a)

**status DESIGN-STAGE — not verified against code** · Customer · account-lifecycle (continuity) · confidence low

A customer moving to a **Wiom-serviceable** address keeps Wiom: the relationship *moves with them* — old `service_instance` closes `service-transfer` (custody-only, no churn), new SI stands up at the new address. Experience model (A8): ONE continuous relationship — never exit/churn/signup language; system **reads** `custody_state` + plan state, never asks (BR-03); the only customer-meaningful fork is **keep-netbox** (carry it, deposit persists, BR-04) vs **new-netbox**; same-CSP vs new-CSP is invisible (territory-driven, BR-06); funded days carry as **credit**, not cash (BR-09); no second booking fee/deposit (Guardrail 2). Grounded in Closure OS v2.0 **§5.9 Transfer Mode**: `TRANSFER_IN_PROGRESS` suppresses churn closure (INV-01); A17 `TRANSFER_COMPLETED` → close old SI `service-transfer`, device routes to new SI, pro-rata carries; A18 `TRANSFER_CANCELLED` → old SI resumes, clock from pause; reason 10 `customer-relocation`, trust NONE; window CP-CON-20 = 14 days [SPEC-STAGE].

**Proposed states** (?-owned throughout): 5-stage spine → `declare move`(?) · `serviceability check at new address`(?) · `TRANSFER_IN_PROGRESS`(?) · keep-vs-new-netbox fork — keep: `carry box, deposit persists`(?); new: `6a rollover (old box recovered → ₹0)`(?) / `6b pay new ₹300 deposit (old box not recovered → Exit OS forfeiture)`(?) / `6c UPI payment`(?) / `6d paid`(?) · `install at new address`(?) · `TRANSFER_COMPLETED`(?†) / `TRANSFER_CANCELLED`(?) · unserviceable off-ramp → exit (screen 14, ⚑ blocked on C-02).

**Proposed terminal.** `TRANSFER_COMPLETED`(?†) — old SI closed `service-transfer`, new SI live. Off-ramp terminal belongs to `account-closure-exit` / `forced-closure-refund-bond`.

**Funnel.** none — uninstrumented.

**Spec home.** `wiom-service-transfer-PRD-v0_2.html` (Shail, v0.2, DRAFT) · Closure OS v2.0 §5.9 (LOCKED) · service-transfer workflow draft (booking fee WAIVED, deposit ROLLOVER_ON_RECOVERY, `CASE_VACATED_BY_SERVICE_TRANSFER`) · Designs: `Downloads/wiom-shifting-customer-flow-v0.1.html` (spine, fork, off-ramp, 15-screen inventory) + `Downloads/wiom-shifting-screens-v0.1.html` (14 screens, Wiom DS, Hindi-first).

**Cross-app edge.** Hands off to → **csp:`shifting-flow`**, which **IS code-verified in the CSP inventory** (PRI, mixed audience, 9 states, confidence high) — and that profile's own findings bind this design's expectations hard: the CSP side has **no spec, zero funnel instrumentation, no attention surface** (no CleverTap page_name, so no push can route to a shifting task), and both CSP terminals vanish the card locally in violation of WF-36 [per CSP inventory @ bbca195]. A customer-side "transfer tracker" promising movement would today be watching a partner-side flow that reports nothing.

**Gaps.** C-09 netbox compatibility-check timing (S3 vs S10 — decides whether "carry your box" can break on-site). C-02 unserviceable-exit refund class (`service-unavailability` full vs `EXTERNAL_LIFE_EVENT`) — screen 14 blocked. BR-07 preferred date = preference not promise. **C-08 (new-netbox deposit) is RESOLVED by founder ruling (service-transfer workflow §6.3: rollover on recovery, else new ₹300) — PRD v0.2 still cites it as "pending"; the PRD is stale, reconcile it rather than trusting its "pending" at face value.** Out of scope: 5b Wiom-initiated transfer; same-address swap (`CONNECTION_CHANGED`).

**Verification TODO.** Whether any transfer state exists in the customer app (the CSP inventory verified only the CSP side); whether the customer can even declare a move in-app today; the C-09 check's real location. Commit + corrections per §8.

---

### `pause-declaration` — Customer pause declaration ("ब्रेक")

**status DESIGN-STAGE — not verified against code** · Customer · account-lifecycle (continuity) · confidence low

A customer going away declares a **break** so the silence that follows is designed, not accidental. Core model per spec v1.1: pause (`CUSTOMER_PAUSED`) is captured ONLY in the unfunded/reservation window (after plan expiry); it is **system-internal** — the customer gets a warm chat ack, then total silence, then a frictionless return. Not a mode, no re-enrolment. **Passive-only posture**: no push/SMS/email; recharge always accessible (C4). Term decision: pause = **"ब्रेक"** (warm, non-ceremonial). Governed by RS OS v2.0 + Continuity OS v2.0 (both LOCKED 2026-06-15).

**Proposed states / flows (7 designed, customer-app scope).** `A — declare break via User Agent chat (say-break → reason enum + optional duration → confirm with silence promise; Workflow 4, BR-09)`(?) · `B — blocked while plan active (BR-08/BEC-01/AC-14: non-negative refusal, door open post-expiry)`(?) · `C — pull-only nudges (near-end + staleness-end + already-recharged suppression; BR-10/B6.4; max 2, in-app only)`(?) · `D — welcome back (BR-07/AMD-CON-15/AC-15; no absence duration, no guilt) + memory-not-loaded fallback`(?) · `E — recharge under Passive-only: deliberately IDENTICAL to normal expired, NO pause label (B6.3)`(?) · `F — reversal after CLOSURE_INITIATED, Zone 2 (Workflow 5/BEC-08/ALT-06: RECALL_CANCELLED zero-fee, fork → declare break OR recharge)`(?) · `G — manage break (extend/cancel, ALT-04) — flagged [ASSUMPTION]: spec routes this via support, not self-serve; shown for discussion only`(?).

**Proposed terminal.** None of its own by design — the break ends by recharge (→ recharge rails) or decays into the closure machine (→ `account-closure-exit`). That terminal-lessness is the feature: `CUSTOMER_PAUSED` suppresses the decay comms, it does not create a new journey.

**Funnel.** none — uninstrumented (nudge-suppression correctness is unmeasurable today).

**Spec home.** `Customer_Pause_Declaration_Spec_v1_1.html` (Downloads, DRAFT) under RS OS v2.0 + Continuity OS v2.0 (LOCKED 20260615) · Design: `Downloads/pause-customer-screens.html` (Wiom DS, Hindi-first, bilingual copy table per B6.4). Copy is first-draft, pending the 5-point chat checklist.

**Cross-app edge.** None — deliberately. The pause is invisible to the CSP (system-internal); flow F's reversal edge touches `account-closure-exit`'s recall machinery, not any CSP surface.

**Cross-cutting rules touching it.** **WF-27 (CSP builder `workflow-funnel-doctrine.md`) — the neutral-state rule — applies**: Flow E's recharge screen renders the paused customer's expiry state exactly as the normal expired state, no pause label, no special framing (spec B6.3 is the same rule stated locally). The Passive-only posture is also the customer-attention-agent's cleanest precedent for "designed silence."

**Verification TODO.** Whether `CUSTOMER_PAUSED` exists anywhere server-side; whether the User Agent chat can carry Workflow 4 today; nudge-suppression mechanics. Open spec Q-01: duration field structured vs free-text (affects nudge timing). Commit + corrections per §8.

---

### `net-down-complaint` — Net down / slow → complaint transfer (call deflection)

**status PROBLEM-STAGE — diagnosed, not designed, not verified against code** · Customer · support · confidence low

Customer's नेट stops or slows → they open the app → chat → describe the problem → **the app tells them to call customer care** → they call, repeat everything, a ticket gets created [maintainer-recorded problem statement — **[ASSUMPTION — verify via customer-code-truth-agent]**]. Volume/cost figures on record: ~1050 calls/day at ₹30/call — **maintainer-recorded [ASSUMPTION], pending a data pull; do not cite as measured fact.** The diagnosis that binds all future design here: chat collects the complaint but does not create **belief that the problem has been transferred** — customers did use chat first (discoverability is not the problem); they don't prefer calling, they prefer certainty of transfer, and today only the call delivers it. JTBD (Functional): transfer the problem to someone who will own it, so I can get back to what I was doing. (Emotional): feel heard, know movement is happening. (Social): look like I picked a reliable provider in front of the people I recommended it to. The design test is not "did the customer get information" but "does the customer believe the problem is now in someone else's hands and movement is happening" — belief-stabilization lane territory, stated verbatim in its doctrine.

**Proposed states.** None exist — no solution has been designed. The only recorded sequence is the problem's own: `chat complaint collected`(?) → `pushed to call`(?) → `CC ticket created out-of-band`(?).

**Proposed terminal.** Undefined. The future terminal must be a belief event (problem visibly in Wiom's hands + movement visible), not an information event.

**Funnel.** none — uninstrumented (even the chat→call drop is unmeasured; the ₹30×1050 figure has no instrumented source).

**Spec home.** `project_net_down_call_deflection.md` (maintainer problem record + JTBD framing). No PRD, no prototype.

**Cross-app edge.** The repair itself is → **csp:`restore-flow`** (PRI, code-verified, confidence high, 14 states, funnel partially instrumented) — and the CSP profile already confirms the customer appears in it only as the confirming party in the proof step [per CSP inventory @ bbca195]. The missing piece is the customer-side read of that machine: restore's states exist server-side; nothing on record shows them projected into customer chat.

**Gaps.** The entire workflow is the gap: no designed transfer-belief moment, no customer-side status projection of the restore ticket, no measured baseline.

**Verification TODO.** Pull the real call volume/cost (replace the [ASSUMPTION] figures); establish via code-truth what the chat actually does on a net-down intent today (which workflow fires, whether a ticket is created in-app or only via CC); establish whether any restore-state projection reaches the customer app. Commit + corrections per §8.

---

### `multi-account-recharge` — Multi-account recharge misattribution

**status PROBLEM-STAGE — diagnosed, not designed, not verified against code** · Customer · money / identity · confidence low

Same person, 2+ Wiom accounts across phone numbers/devices. They recharge Account A, open the app on Phone 2 (Account B), see the old balance, and call CC: "पैसा कटा, recharge नहीं दिख रहा।" The recharge landed correctly — on the account they are not looking at. Root cause is an **identity-model gap**: the system's model is 1 phone number = 1 account = 1 customer; the customer's model is "I am one person, I have Wiom at home." Suspected contributors (all unquantified): UPI/shortlink recharge abstracts away which number received credit; dual SIM / SIM swap / shared family phones; recharges done by shopkeepers/relatives/agents; duplicate accounts created after SIM change or reinstall [maintainer problem record — **[ASSUMPTION — verify via customer-code-truth-agent]** throughout]. Frame as an identity-architecture signal, not a CC-ticket problem: the same root cause plausibly drives duplicate accounts, broken tenure/loyalty, referral leakage, wrong segmentation.

**Proposed states.** None — no solution designed. Solution layers on record for future diagnosis work only: band-aid (CC lookup, post-recharge SMS with account ID) · mid (self-serve "find my recharge", account linking) · deep (Customer → N Connections identity re-architecture — which is what the OS four-tier hierarchy `customer_id → service_instance_id → connection_id → netbox_id` already formalizes on paper [per OS comparison v2 record, SPEC-STAGE]).

**Proposed terminal.** Undefined.

**Funnel.** none — uninstrumented; the three sizing questions are themselves unanswered: (1) what % of "recharge not reflecting" calls are this vs real failures, (2) how many customers hold multi-accounts, (3) intentional (shop+home) vs accidental.

**Spec home.** `evidence/multi-account-identity-gap/` (this builder's problem record — the citing home for this entry). No PRD.

**Cross-app edge.** None — this rides the recharge rails (§4) and the CC channel; no CSP workflow is party to it.

**Gaps.** Everything after the diagnosis. Stage-0 (problem-diagnosis lane) must run before any journey work; the three sizing questions are its entry criteria.

**Verification TODO.** The sizing data pull; whether the shipped identity model matches the recorded 1-number-1-account claim; whether the OS four-tier hierarchy has any code reality. Commit + corrections per §8.

---

### `installation-slot-journey` — Post-booking installation slot journey

**status PROBLEM-STAGE / DESIGN-STAGE boundary — diagnosed + reframed, not redesigned, not verified against code** · Customer · customer-journey · confidence low

Between booking and install, the customer's doubts — when will it happen, why the delay, where is the engineer, can I change the date, what time on the day — generate CC calls. The load-bearing reframe (user-corrected 2026-04-29): this is a **push-vs-pull gap, NOT a missing-information gap**. In-app information was confirmed shown at every stage (booking confirmed · slot assigned · shared · confirmed · slot day · missed) — but customers don't open the app between booking and install, so they never see it [user-confirmed as of 2026-04-29 — **[ASSUMPTION — verify via customer-code-truth-agent]** for current code]. Recorded constraints as of then: day-only slots (no time windows), **no PN, no WhatsApp — everything pull-only**, no preference capture, no self-serve reschedule. Two priority levers: (1) a push channel (PN + WhatsApp) — the biggest lever, an infra decision not a UX one; (2) a day-of time window — the only real missing-info gap. Secondary: preference capture, unmissable status on open, self-serve agency.

**Proposed states.** No redesign exists. The slot states on record: `slot not shared`(?) · `shared but unconfirmed`(?) · `confirmed`(?) — and the customer side of the handshake IS code-verified in the CSP inventory's ↻ profile: `slot_proposed`(S) · `slot_confirmed`(M†) · `slot_change_pending`(S) · `slot_breached`(S) · `cancel_refund_initiated`(S†) [per CSP inventory @ bbca195 — with that profile's own caveat: 6 corrections, 7 missed on adversarial re-read, confidence medium].

**Proposed terminal.** Customer-side `slot_confirmed` ↔ CSP-side `SLOT_CONFIRMED` — the handshake close that unlocks technician assignment [per CSP inventory @ bbca195; its claimed exclusivity was refuted on re-read — treat as approximate].

**Funnel.** CSP-side instrumented; customer-side design work has none of its own.

**Spec home.** `project_installation_slot_journey.md` (maintainer record, reframe + lever ranking). Strategic questions already queued for product: is no-PN/WhatsApp a real constraint or never-prioritized; day-only slots ops constraint or simplification; cost of a missed slot; are best-effort preferences acceptable to capture.

**Cross-app edge.** → **csp:`install-slot-scheduling`** ↻ — **code-verified, and the CSP side of this exact handshake** (two-actor cross-app handshake, server-owned state machine on each side, client-rendered deadline on the CSP side) [per CSP inventory @ bbca195]. Its code-verified customer-side findings bind any redesign here: the customer's "choose another day" path is a **stub**; both customer CTAs collapse to the same outcome (`openSlotPickerScreen` and `selectOtherSlot` map to identical TriggerEvents); the customer's confirmed date is client-supplied, not echoed from the server's `proposedInstallationDate` [per CSP inventory @ bbca195].

**Gaps.** The push rail does not exist (see §7 — this is the inventory's single widest standing gap, and this workflow is where it bites hardest). The "choose another day" stub means the one agency affordance shown to customers is false. Time-of-day is dropped in the CSP UI but required on the wire ("12:00"/"12:00" on every proposal) [per CSP inventory @ bbca195] — so a day-of time-window promise has no data to stand on today.

**Verification TODO.** Re-verify the "info shown at every stage" claim against current code (user-confirmed Apr 2026, 5+ months stale); confirm the slot-picker stub is still a stub; establish whether any outbound channel has shipped since. Commit + corrections per §8.

---

## §6 Cross-app edge table

Every boundary where a customer workflow in this inventory hands work to — or consumes work from — the CSP system (`wiom-tech/wiom-builder-documents`, Wiom Design Builder V.0). One row per edge. **"CSP side verified" = the slug carries a code-verified profile in the CSP inventory @ bbca195; "customer side" states this inventory's own status.** Rules about these boundaries should be written about the HANDOFF CONTRACT (what must arrive, in what time, what happens when it does not) — the CSP inventory's own F9 finding, adopted here verbatim as method.

| Customer slug (this inventory) | → CSP slug | What crosses the boundary | CSP side | Customer side |
|---|---|---|---|---|
| customer acquisition / booking (§3) | csp:`lead-allocation` ↻ | Completed booking → CSP install candidate (push + feed arrival; not a state machine on the CSP side) | code-verified (low conf, REF — stranding path, no terminal) | per §3 |
| customer acquisition / booking (§3) | csp:`customer-acquisition-booking` ↻ | The same journey's customer half is itself profiled in the CSP inventory (18 states, server-owned machine) | code-verified (high conf) | per §3 |
| booking deposit / ₹300 (§3–§4) | csp:`install-security-fee-payment` ↻ | ₹300 NetBox deposit money-gate inside the installation wizard | code-verified (high conf, funnel ✓) | per §3–§4 |
| recharge rails (§4) | csp:`renewal-recharge-habit` ↻ | Recurring recharge loop; two independent rails for the same money | code-verified (high conf, funnel ✓) | per §4 |
| first recharge / welcome (§4) | csp:`welcome-internet-first-recharge` ↻ | Doctrine-named stage; in code a free customer_plans row + one unmarked generic recharge pass | code-verified as NOT distinctly built (REF, low conf) | per §4 |
| `installation-slot-journey` | csp:`install-slot-scheduling` ↻ | The slot handshake itself — CSP proposes under countdown, customer confirms in chat; SLOT_CONFIRMED unlocks technician assignment | code-verified (medium conf, funnel ✓; profile flagged shaky) | PROBLEM/DESIGN-STAGE |
| `net-down-complaint` | csp:`restore-flow` | The complaint's repair: RESTORE candidate lifecycle; customer is the confirming party in the proof step | code-verified (high conf) | PROBLEM-STAGE |
| `service-transfer-shifting` | csp:`shifting-flow` | The relocation execution: CSP moves the connection; customer-side transfer states unverified | code-verified (high conf — but no spec, no funnel, no attention surface on the CSP side) | DESIGN-STAGE |
| `netbox-return-for-all` | csp:`device-pickup-return` | Customer-raised pickup → CSP collection task (16 states) | code-verified (medium conf) | DESIGN-STAGE |
| `cancel-pickup-inactive-plan` | csp:`device-pickup-return` | The same pickup task, approached from the cancel side; recharge rescues it, nothing else does | code-verified (medium conf) | DESIGN-STAGE |
| `account-closure-exit` (custody leg) | csp:`device-pickup-return` / csp:`netbox-recovery` | Exit-time device recovery from a churned/churning customer (NBREC); dual-attestation handover is the designed meeting point | code-verified (medium conf; NBREC drilldown renderer dormant per its profile) | DESIGN/SPEC-STAGE |
| `account-closure-exit` (4B migration) | csp:`csp-exit-journey` | CSP withdrawal → customer continuity-or-closure fork (N5/N6 only reach closure) | code-verified (high conf) | DESIGN/SPEC-STAGE |
| `forced-closure-refund-bond` (Phase B cash; field legs) | csp:`device-pickup-return` / csp:`netbox-recovery` | Cash-via-CSP disbursement + device recovery visits; **no CSP-side cash-disbursement workflow exists at all** | code-verified for device legs only — cash leg has NO profile on either side | DESIGN-STAGE |
| `pause-declaration` | — (none) | Deliberately nothing crosses: pause is system-internal and invisible to the CSP | — | DESIGN-STAGE |
| `multi-account-recharge` | — (none) | Rides recharge rails + CC channel only | — | PROBLEM-STAGE |

*Merge note: §3/§4 maintainers — reconcile your slugs into the first five rows (written here from the CSP inventory's ↻ roster, since those are the only code-verified customer profiles that exist); if a §3/§4 entry adds an edge not listed, add the row rather than widening an existing one.*

## §7 Known gaps rollup

The standing gaps that recur across entries — each is ONE gap with many surfaces, and should be fixed once, not per-workflow.

1. **No outbound reminder/push rail.** No PN, no WhatsApp, no SMS ladder reaches the customer at the moments this inventory's workflows need one: post-booking slot movement (`installation-slot-journey` — user-confirmed pull-only as of 2026-04-29), closure recall bookends, refund-stage changes, transfer progress. `forced-closure-refund-bond` *designs around* its absence (WhatsApp thread + web handshake, because the app channel is dead by definition) — the rest of the inventory simply suffers it. Status: **[ASSUMPTION — verify via customer-code-truth-agent]** that no rail has shipped since Apr 2026; the customer-comms-agent lane owns the ladder design once verified; the infra decision is not a design-lane call.
2. **Uninstrumented funnels, inventory-wide.** Every §5 entry's funnel reads "none." On the code-verified side the picture is barely better: csp:`shifting-flow` zero events, csp:`install-slot-scheduling`'s customer re-entry legs uncontracted [per CSP inventory @ bbca195]. The customer milestone spine (First Recharge as THE acquisition event) exists in doctrine and nowhere in instrumentation this inventory can cite. customer-measurement-agent lane; GT-10's instrument-before-ship discipline (CSP builder) is the precedent to mirror.
3. **Client-stubbed serviceability.** The not-serviceable branch is a client-side dead end: nothing captured on refusal, no waitlist table/endpoint/screen/event anywhere, pre-chat refusal is an unbounded client retry loop with no server record [per CSP inventory @ bbca195, `serviceability-waitlist` — code-verified as NOT built]. This poisons two §5 entries directly: `service-transfer-shifting`'s new-address check and `account-closure-exit`'s B2I/unserviceable off-ramps inherit whatever the check really does.
4. **DESIGN-STAGE verification debt — the §5 ledger itself.** Nine entries; zero verified against code; two (net-down, multi-account) have no design at all; three rest on PRDs whose own claims about current behavior are unverified ([ASSUMPTION] markers above); one (`service-transfer-shifting`) rests partly on a PRD known to be stale against a founder ruling (C-08). Until the §8 pass runs per entry, **no per-workflow rule may cite a §5 state as real**, and every prototype screen in the spec homes above is a proposal, not a contract.
5. **The spec↔code gap has a known sign.** The CSP inventory's honest-limits note (repo docs overstate completeness, consistently in one direction) applies with more force here: our sources are PRDs and LOCKED OS specs that *precede* implementation. Default assumption for any §5 state: it does not exist in code until code-truth says otherwise.

## §8 How to update this inventory

1. **DESIGN-STAGE → code-verified requires a code-truth pass. Nothing else promotes an entry.** The pass is the CSP inventory's ↻ convention, adopted whole: customer-code-truth-agent reads the live customer repo at a named commit, re-profiles the entry (entries, states with real (S)/(C)/(M) owners, terminal, funnel, gaps), and the updated entry records **(a) the repo + commit read, (b) every correction against the design-stage claims, (c) what the adversarial re-read missed** — the ⚠️ corrections note format, verbatim. An entry that survives gains the ↻ mark and a real confidence grade; one that doesn't is re-marked (REFUTED / not-built / branch-of) exactly as the CSP inventory does, never quietly deleted.
2. **Identify the repo first.** Maintainer records name `wiom-tech/customer-app-kotlin`; the CSP inventory's cross-app correction read `wiom-tech/zerobase-customerapp` (`in.wiom.chatx`) @ `46fda75`. Whether these are the same repo, a rename, or two apps is itself the first code-truth question — no §5 entry may cite either until it is settled.
3. **[ASSUMPTION] markers are work orders.** Each one names exactly what the pass must establish; clearing one without recording the answer (and its citation) in the entry is a defect. New claims about current behavior added between passes take the same marker — per DECISIONS.md convention 4, there is no third state.
4. **SPEC-STAGE is not a waiver.** A LOCKED OS spec (Closure OS v2.0/v3.0, RS/Continuity OS v2.0) fixes what the system SHOULD do; the entry still needs the code pass to say what it DOES. Spec-verified facts keep their citation to the spec file + lock date; code facts cite file:line + commit; the two are never merged into one unlabeled claim.
5. **Edits route by lane.** Per-entry state/terminal changes: customer-code-truth-agent evidence → maintainer applies. New workflows: through stage-0 diagnosis, not direct insertion. §6 edge rows change only when either side's inventory changes, and name the CSP inventory commit they were checked against. Lock: this document locks only by sitting ruling (lock authority: Ashish Agrawal); until then every entry stays DRAFT and the §9 record stays the only promotion path.

## §9 Sitting record

*(empty — no sittings held on this document yet)*
