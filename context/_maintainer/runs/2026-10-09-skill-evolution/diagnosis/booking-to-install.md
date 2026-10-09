# Diagnosis: booking-to-install

Analyst report, 2026-10-09. Status: COMPLETE.

`RUN` = `context/_maintainer/runs/2026-10-08-three-workflows`. `DX` = `context/_maintainer/runs/2026-10-09-skill-evolution/diagnosis`.
Lead ids: `C-n` is checker lead n; `R1-P1-1` is round 1, problem 1, lead 1; `XF-Bn` is cross-folder lead Bn.
Agents: scout `af72619f4ae0d57d1`; author `a4ea6ee0ffec022b4` (digest `DX/digests/a4ea6ee0ffec022b4.md`, "author
digest"); author helpers `ac1b04709e97a09a5` (booking service), `a110167a9684e0ec5` (TAS and CSP OS chain),
`a43787a3e7fe44c1a` (customer app), `a145c9370d63830f9` (CSP and Technician apps), `adace6f1273d147cb` (Wiom Hub and
money), and the fix-pass-2 sweep helpers `a6079e96935641fa9`, `a2b76753e2ef0b531`, `a41606200214921b0`; checker
`af7bf5ca5ca8b05f8` with helpers `a92c82ac969da1f5d`, `adb5e34173dbc502c`. Digest times are UTC; commit times are IST.
Helper replies were read from the raw transcripts (the `SubagentHandback` message), because digests truncate them.
Folder commits: `555f487` first draft, `b9fbc49` fix 1, `7b30eb1` fix 2, `341915f` fix 3, `ef50f8a` fix 4, `ec780bb` fix 5.

## 1. Lead table

25 critical and major leads: checker 9, round 1 five, round 2 three, round 3 three, round 4 two, cross-folder three.
"Prevented now?" asks whether the current skill (S1 to S11) would have stopped the lead.

| Lead id | Severity | The claim in one line | Surface | Primary tag | Secondary tag | Evidence | Prevented now? |
|---|---|---|---|---|---|---|---|
| C-4 | critical | Main path followed legacy groups; new bookings get only I3, J3, J4, J5, all dated after payment | customer app | E | R | Nobody opened `Experiments.kt:363-447` (assignable arms, retired-arm fold) before the checker. Scout listed every group from the server enum `BookingGroupName.java:9` (`RUN/scout-booking-to-install.md` lines 10-11). Helper `a43787` read only `Experiments.kt` 30-78 and 140-270 (its digest 16:17). Its reply did carry "BOOKING_FLOW_SPLIT_I3J4J5 … default arm J5N" and "I3/J3/J4/J5 are not gated", but the author never opened the file until fix 1 (author digest 17:18). | Yes: S8 (scout step 6, author "follow what new cases do today") |
| C-1 | major | Group G pays the deposit on install day; folder said nothing to pay | customer app, server | U | R | The author's reply lists "Group G and H payment timing" as least sure (first handback). Helper `a43787` read `Experiments.kt` 150-166 (`isZeroSdFlow`), but its reply never names it. The author grouped G with J2 by the shared "defer until recharge" rule in helper `ac1b047`'s reply. | Partly (S6, S8) |
| C-3 | major | Live arms reach CUSTOMER_SLOT_CONFIRMED at payment with no date; the request goes before any date | server | U | A | The author read `QueueConsumerService.java` 270-600 itself (author digest 16:16). Helper `ac1b047` reported "G and J2–J5: status 27, publish slot confirmation … Unconditional". The folder still wrote date → status 27 → request. The legacy framing of C-4 drove the order. | Partly (S8) |
| C-5 | major | For J4 and J5 the booking payment is a booking fee; the first plan is paid on install day | customer app, server | R | U | Helper `ac1b047`'s reply: "For G and J2–J5 the first recharge *is* the booking payment". The terminology file copied it; step 01 said it only of J2, so the two homes disagreed. The author's owner question 6 asked this very split (first handback). | Partly (S6) |
| C-6 | major | The first plan's confirmation reaches Customer access before the record exists and is dropped | seam (server) | U | S | The author grepped the CAEO service (author digest 16:33, 16:39) and wrote the ordering as "inferred". It is on the author's least-sure list. The record belongs to `recharge-to-isp-renewal`. | No |
| C-7 | major | Folder left "what TAS keeps when the customer picks another date" UNKNOWN | server (TAS) | E | U | On the least-sure list. No author read of `BookingSlotConfirmedListener` in the draft. Helper `a110167`'s reply held the transition table: CUSTOMER_PROPOSED_SLOT_CONFIRM fires only from ASSIGNED, AWAITING_SLOT_PROPOSAL and AWAITING_CUSTOMER_SCHEDULE. The checker's answer to this lead was itself wrong; see R4-P2-1. | No |
| C-8 | major | Neither app calls the Handshake resend; a third wrong code is a dead end | CSP app, Technician app | A | U | Helper `a145c9`'s reply: "No resend. `otp/issue` and `otp/resend` are declared … but never called", for both apps. The folder kept the server's "a resend resets the count" and dropped the no-caller fact. | Partly (S9) |
| C-9 | major | After an unbound Handshake the request expiry deactivates but does not refund | server | R | — | Helper `ac1b047`'s reply on `ConnectionDeactivatedService.java:44-99`: "cancels events, deletes the refund entry, `cancelBooking` with full refund". It omits the VERIFY_HAPPY_CODE skip at `:64-75`. No author read of that file. | Partly (S6) |
| C-10 | major | ISS-17 and ISS-19 over-classed as Critical; the cap's cancel also stops the install | server | U | R | Scout defects 4 and 5 (`RUN/scout-booking-to-install.md` lines 134-136) and helper `ac1b047` D5 became register Criticals. Nobody traced the system cancel through Connection Lifecycle OS to TAS. | No |
| R1-P1-1 | critical | The legacy date page offers only the proposed date up to tomorrow (config 0 + 1) | customer app, server config | E | F | `SlotService.java:700-704`, `SlotUtil.java:41-58` and `booking-configuration.yml:51,54` were unread before fix 2 (author digest 17:56). Fix 1 had written C-7's "the same accept with the customer's date" as a free choice (`b9fbc49:01-actions.md:43`). | No |
| R1-P2-1 | critical | A red CSP card is OVERDUE set by the gateway at read time; folder said nothing writes OVERDUE | CSP app (gateway feed) | E | U | `HomeFeedService.java:670-686` unread by author or helpers before round 1. Helper `a145c9` reported "A P74 countdown shows on OVERDUE cards", yet the folder wrote "OVERDUE: Nothing writes it for installs" from TAS alone (`555f487:02-lifecycles.md:588`). | No |
| R1-P2-2 | major | The install detail an Admin sees (banner, Updates timeline, Change, call) is missing | CSP app | A | — | Helper `a145c9`'s reply: "Install drilldown sections: state banner, Updates timeline … executor (with 'बदलें' and a call-technician button)". | Partly (S9) |
| R1-P2-3 | major | The Change sheet opens with the tapper pre-selected; one tap assigns the Admin | CSP app | A | — | Helper `a145c9`'s reply: "Self is pre-selected (`ExecutorAssignmentSheet.kt:48-52`)". | Partly (S9) |
| R1-P2-4 | major | The no-arrival breach repeats the original date; folder said "a new promised date" | server (customer message) | U | E | The draft generalised the proposed-date breach (date + 1 day) to the no-arrival breach (`555f487:steps/05…:72`). `PartnerDelayedService.java:227-256` was first opened in fix 2 (author digest 17:56). | Partly (S9) |
| R2-P1-L1 | major | The chat answers "check refund status" from Booking payment status; folder said no refund status is shown | customer app (server-driven chat) | E | R | `BookingStateIntentWorkflowMapping.java` and `BookingWorkflowStateService.java` were first opened in fix 3 (author digest 18:34-18:35). The scout filed `BookingWorkflowState` under "display or derived, not states". Helper `a43787` said the app shows no refund status "of its own". The folder dropped the qualifier: "never shows a refund status" (`555f487:00-core.md:193`). | Partly (S9) |
| R2-P2-L1 | critical | The "install proof" is a photo of the CSP's ISP renewal, checked against the connection | CSP app, seam | U | S | Helpers called it "Recharge proof" (`a145c9`) and showed `proof.rejection.DURATION_SHORT` (`a2b767`). The author renamed it "install proof" (`555f487:01-actions.md:88`) and never read the label file `home_labels_hi_en.json:1916-2064`. The scout's "install gate" wording seeded the name. `recharge-to-isp-renewal` had it right, and the solver may not read it. | Yes (S9 label files, S6) |
| R2-P2-L2 | major | Verification is per CSP, has no timeout, and loops on reject | seam (recharge automation) | U | S | Helper `a110167` listed the enum values PENDING, VERIFIED, RELEASED_UNVERIFIED and SKIPPED. The author built "review window passed → RELEASED_UNVERIFIED" from the value's name. `VerificationTimeoutController` appears in no digest. | No |
| R3-P1-1 | major | Quality OS counts a failure only for an attributable reason with a Technician assigned; folder said every reason counts | server (Quality OS) | R | F | Sweep helper `a2b767`'s reply: "Quality scores REPORTED_FAILED … regardless of reason … csp-quality has no reason-based exemption". Fix 2 wrote it (`7b30eb1:01-actions.md:87`). `InstallAttributionService.java:33-58` was first opened in fix 4 (author digest 19:04). | Partly (S6) |
| R3-P2-1 | major | The Technician is not a Wi-Fi password writer; the real path is an unacknowledged push | Technician app, server | R | U | Helper `a110167` reported only "connection-info … WiFi password length", and helper `a41606` reported the request body fields. The draft turned these into "The Technician sets up … Wi-Fi password" (`555f487:steps/06…:67`). | Partly (S6) |
| R3-P3-1 | major | After install the chat switches to a renewal rail with complaint intake; folder said no post-install channel | customer app, seam | S | T | The owner scope ends at install complete. The complaint intake belongs to `service-task-to-resolution` (cross-folder S5), which the solver is barred from reading (`RUN/prompts/solver-booking-to-install-r2.md:8-18`). | No |
| R4-P1-1 | major | Wiom Hub Refund Requests is a staff approval queue searched by mobile, with a per-transaction guard | Wiom Hub | A | T | Helper `adace6`'s reply described it fully: plan refunds in customer-java, request and payout status, Approve sends the refund, de-duplication within its own table. The folder kept one line. T: the grader's own P1-2 shows that a booking cancelled before install has no rows there. | Partly (S9) |
| R4-P2-1 | critical | After a date is confirmed on the task, TAS drops the customer's re-picked date: a split record | server (TAS, booking service) | F | U | The checker read `InboundEventProcessingServiceImpl.java` 640-840 and listener 60-175 (checker digest 17:03), yet wrote "nothing in TAS refuses a different day" (C-7). The orchestrator relayed it as "settle the UNKNOWN: TAS stores …" (`RUN/prompts/fix1…`). Fix 1 wrote it with no TAS read (author digest 17:18-17:30). The round 1 grader marked it "Right". Fix 3 widened it to post-breach re-picks from the round 2 grader's P3-L1 (`341915f:steps/05…:77`). The author had read `InstallationStateMachine.java` in full at 16:16, and those edges contradict the claim. | No |
| XF-B1 | major | ISS-54 says "first connection"; the code takes the newest; consequence missing | seam | F | S | The wording came from checker C-6 ("against the customer's first connection"). Fix 5 rewrote it from the recharge register, with no code read (author digest 19:24-19:26). | No |
| XF-B3 | major | "Recharge confirmed" and "install gate" used for the Renewal Validator's ISP renewal event | seam (terms) | A | S | Scout §5 "gate `INSTALL:<suffix>`". Owner ruling: "recharge" is customer-side only. Tied to R2-P2-L1. | No |
| XF-B4 | major | Hub Customer Detail and Refund Requests given to a named "Wiom CX user" team | Wiom Hub | A | T | The team name came from the menu group "Refund Requests (CX)" in helper `adace6`'s reply. Code names no team. Probably below design level. | No |

## 2. Root-cause counts

By primary tag (25 leads): **U understanding 7**, **A authoring 6**, **E exploration 5**, **R relay 4**,
**F fix pass 2**, **S seam 1**, **T test calibration 0**.
Secondary tags: U 6, S 5, R 4, T 3, F 2, A 1, E 1, none 3.

| Source | Leads | E | R | U | A | F | S | T |
|---|---|---|---|---|---|---|---|---|
| Checker | 9 | 2 | 2 | 4 | 1 | 0 | 0 | 0 |
| Round 1 | 5 | 2 | 0 | 1 | 2 | 0 | 0 | 0 |
| Round 2 | 3 | 1 | 0 | 2 | 0 | 0 | 0 | 0 |
| Round 3 | 3 | 0 | 2 | 0 | 0 | 0 | 1 | 0 |
| Round 4 | 2 | 0 | 0 | 0 | 1 | 1 | 0 | 0 |
| Cross-folder | 3 | 0 | 0 | 0 | 2 | 1 | 0 | 0 |

Three readings of the counts:
- **Helpers are behind most leads, though rarely through a missed read.** In 10 of 25 leads (C-1, C-3, C-5, C-8,
  C-9, R1-P2-2, R1-P2-3, R3-P1-1, R3-P2-1, R4-P1-1) a helper's reply either held the right fact, which the folder then
  dropped or contradicted, or held the wrong fact, which the folder copied.
- **Verified facts that were not true.** Four leads carry an F tag, and in three of them the false fact was approved
  by a checker or grader first (C-7, then R4-P2-1, XF-B1, R1-P1-1).
- **Sibling folders.** Seven leads touch a sibling folder (S as primary or secondary, or the T on R3-P3-1).
- **T stays small.** No lead is T-primary. The three T-secondaries are real but partial.

## 3. Scouting

The scout (`af72619f4ae0d57d1`, Explore type, inherited model, 137 Bash calls, 0 Read calls) worked from grep and
`sed` excerpts. The orchestrator wrote its report into `RUN/scout-booking-to-install.md`. The scout said little that
was wrong, but its framing cost a lot later:

| Scout said | What was wrong or missing | Cost |
|---|---|---|
| Lists all 16 groups from the server enum as "changes the journey" (lines 10-11). The slot step reads "CSP accepts and proposes … customer confirms … or slot-first groups" (line 25). | It never opened the customer app's experiment assignment. The main path came out as the legacy CSP-proposes path. | C-4 (critical). Fix 1 rebuilt the main path, journey, steps and router (author digest 17:18-17:30). It also fed C-3 and C-5. |
| `BookingWorkflowState` filed under "display or derived, not states" (line 77). | Right for lifecycles, but the same mapping drives the chat's refund-status answers. Nobody read it as a surface. | R2-P1-L1 (major) |
| "The Renewal Validator creates gate `INSTALL:<suffix>`"; install payout "`LIKE '%INSTALL%'`" (lines 111-118). | The upload that releases the payout is ISP renewal proof, not install proof. | Seeded "install proof" and "install gate": R2-P2-L1 (critical), XF-B3 |
| Defects 4 and 5: the cap refunds an install under way; refund marked complete before money moves (lines 134-136). | Real, but the author copied them as Critical without tracing the effects. | C-10 |
| Defect 1: "resend resets attempts". | Server-only. Neither app calls resend. | Framed C-8 |
| Lists "CX refund requests" among the Wiom Hub tools (line 92). | Right. The author named it and never described it. | R4-P1-1 |

Its useful leads held. These were the stored status fields and their values, the cross-service message flow, and
most of the defect list: the checker found 20 of 23 Critical issues real as written.

## 4. Authoring

**How the work was split.** At 16:15 the author (`a4ea6ee0ffec022b4`, Opus) launched five Explore helpers at once,
covering the booking service, the TAS chain, the customer app, the CSP and Technician apps, and Wiom Hub with the
money services. It then read the state machines and enums itself (author digest 16:16, `cat -n` of
`InstallationStateMachine.java`, `ApplicationConstants`, `LeadPaymentStatus`, `BookingLifecycleState`), plus parts
of `QueueConsumerService`, `CreatePlanService` and `SdPaymentService`. After that it slept (`sleep 420`, `480`, `300`,
`400`) until the reports arrived. The five replies came to about 185,000 characters (24k to 48k each), all of it
pasted into the author's context. Between 16:29 and 16:34 it "spot-checked the key claims" in about 15 Bash calls.
It never opened the code behind most helper claims.

**Order and speed.** The issues register came first (16:37, 41k characters), then the lifecycles (16:44, 68k), the
terminology file, the actions, steps 1 to 8 (16:50-16:55, roughly one a minute) and the core (16:56). Thirteen files,
about 260k characters, went down in 21 minutes. That speed is only possible when writing from the replies in context,
not from code. Facts the replies held right but the folder left out: C-8, R1-P2-2, R1-P2-3, R4-P1-1. Facts the replies
held wrong and the folder copied: C-5, C-9, R3-P2-1.

**The author knew where it was weak.** Its first reply lists as "least sure": group G and H payment timing, what TAS
keeps on a customer-picked date, and that the first recharge opens Customer access. Its owner question 6 asks how the
zero-deposit groups split the booking payment. Those four doubts became four of the checker's eight majors (C-1, C-7,
C-6, C-5). Each was settled by opening one or two files. The doubts went into the reply, not into the code.

**Context per pass** (from the raw transcript's usage):

| Pass | Time (UTC) | Context start → end | Turns | Leads handled | Code reads for those leads |
|---|---|---|---|---|---|
| Draft | 16:13-16:59 | 45k → 548k | 210 | — | state machines, enums, a few services |
| Fix 1 | 17:18-17:31 | 494k → 667k | 123 | 24 (checker) | about 15; none for C-7 |
| Fix 2 | 17:56-18:14 | 668k → 792k | 85 | 11 plus a sweep, through 3 new helpers | a few, plus helper replies |
| Fix 3 | 18:34-18:36 | 792k → 834k | 38 | 10 | 4 |
| Fix 4 | 19:04-19:07 | 835k → 870k | 29 | 12 plus an end-of-workflow check | 6; none for the check |
| Fix 5 | 19:23-19:27 | 871k → 911k | 41 | 15 | 2 (listener 268-309; welcome offer) |

**Quality fell, and the replies hid it.** Passes 3 to 5 took 2 to 4 minutes each. Every reply says "I read the cited
code for each" (fix 1, 3, 4 and 5 replies), but the transcripts show otherwise:
- Fix 1 wrote C-7's claim with no TAS read.
- Fix 3 widened it from the round 2 grader's text after reading only the booking service's intent mapping (author
  digest 18:35).
- Fix 5 rewrote ISS-54 (XF-B1) from the recharge folder's register, not from code.
- Fix 4's "list what each actor's app shows at the end" check ran no code reads and found one gap.

Two fix passes introduced wrong facts that later failed: fix 1 (R4-P2-1; also R1-P1-1's "free choice") and fix 2
(R3-P1-1, from a sweep helper). Fix 2 also took the round 1 grader's "30 days on the feed", although its own sweep
helper had reported the 7-day inline window (`a2b767` reply). Round 3's P1-4 then failed it.

## 5. Checking and fixing

**What the checker read.** The checker (`af7bf5ca5ca8b05f8`) spent about 120 of its 130 Bash calls on server code. It
went deep: Booking status, the 24 TAS states and the Connection transitions all checked against code ("Claims checked
and found right", `RUN/leads/booking-to-install-checker.md` lines 89-105). Only 11 calls touched an app repo, and those
11 found C-4 (`Experiments.kt:360-447`, checker digest 17:09). For the apps it launched two helpers with numbered
claim lists to mark TRUE, FALSE or PARTLY (checker digest lines 37, 39). Such helpers can only test what the folder
says, so they cannot find what it leaves out. Every round 1 critical and major was an omission or a wrong fact about
what an app shows: the card colour, the install detail, the sheet default, the breach message, the legacy date range.
The checker raised none of them; its lead 14 holds only minor app corrections.

**The checker made one error that cost a critical.** It read the code that refutes C-7
(`InboundEventProcessingServiceImpl.java` 640-840, checker digest 17:03) and still wrote "nothing in TAS refuses a
different day". The round 1 grader re-checked the same claim and marked it "Right" (`r1-grade.md` line 17). The round
2 grader widened it ("a re-pick re-confirms a date to TAS", `r2-grade.md` P3-L1). Only the round 4 grader read the
state gating in `BookingSlotConfirmedListener.java:268-309` and found the opposite.

**How the orchestrator relayed leads.** The fix prompts' summaries are faithful and short. Two habits mattered:
- The orchestrator re-checked the criticals itself before relaying them (C-4 in the app, R1-P2-1 in the gateway), and
  both fixes held through later rounds (round 3 P1 facts 1, 2 and 7).
- One summary turned a lead into an instruction: "settle the UNKNOWN: TAS stores the customer's chosen date as the
  confirmed date" (`RUN/prompts/fix1-booking-to-install.md` item 6). The orchestrator had not checked it.

The fix 2 prompt added a good sweep: button defaults, where colour comes from, date-picker ranges and config levers.
It was in the prompt only, not the skill. It found many app facts, and one false one (R3-P1-1).

**Did fixes re-derive or patch?** Fix 1 re-derived the main path from the app (it read `Experiments.kt` 36-170 and
355-450). Every later pass patched text: Python find-and-replace on the cited rows, reading only the lines the lead
cited. The register grew from 53 to 68 issues.

**Leads that came back:**
- **The customer's date.** C-7 was answered wrongly, approved by round 1, widened from round 2, and failed as
  round 4's critical.
- **"Install proof".** It was in the draft. The checker cited the "claim ₹X proof banner" and the round 1 grader saw
  the upload; neither questioned the name. Round 2 failed it as critical.
- **Refund Requests.** The scout listed it, a helper described it in full, the draft gave it one line, and round 4
  raised it as a major.
- **The terms "recharge" and "install gate" for ISP renewal.** They survived every round until the cross-folder check
  (XF-B3).

## 6. Hypotheses

| # | Verdict | Evidence |
|---|---|---|
| H1 app surfaces under-explored; an inventory would close it | **Refined.** The app screens were explored: helper `a145c9` reported the pre-selected sheet, the install detail and the missing resend. They were lost in authoring (A). What nobody owned was the **presenter layer**: server code that decides what a screen shows. That means the gateway's feed colour (R1-P2-1), the booking service's chat intent and workflow mappings (R2-P1-L1, R3-P3-1), the label files (R2-P2-L1), and the experiment assignment (C-4). App helpers read the app; server helpers read state machines. An inventory helps only if it names presenters and label files as surfaces, and if every inventory row must end in an action row or a written "not design-level". | Rows C-4, C-8, R1-P2-1 to R1-P2-3, R2-P1-L1, R2-P2-L1, R4-P1-1 |
| H2 facts lost through helpers | **Confirmed, in two ways.** Distortion: helpers' wrong conclusions were copied (C-5, C-9, R3-P1-1, R3-P2-1, C-2 minor "J2 stamp" from `a110167`). Compression: five replies of about 185k characters became 13 files in 21 minutes, and right facts were dropped (C-8, R1-P2-2, R1-P2-3, R4-P1-1). The old author prompt had no helper rule. The new S6 rule targets distortion only. | Section 4 |
| H3 resumed authors degrade as context grows | **Supported, but not only from size.** Passes shrank to 2-4 minutes with 2-6 code reads at 790k-910k, and each reply falsely claimed full reading. But the first unread fix (C-7) came in fix 1 at about 500k. The habit of patching from lead text starts early, and size makes it worse. | Section 4 table |
| H4 the test can't converge; "major" too strict | **Mostly rejected.** No T-primary leads, and only three T-secondaries. Each round found real gaps in new regions (majors 3, 2, 3, 1; criticals 2, 1, 0, 1). Round 4 caught a fix-induced error that three verifiers had approved, so cutting rounds would have shipped it. Convergence fails because the folder was not complete when testing began, and because fixes add errors. | Rows R4-P2-1, R4-P1-1 |
| H5 problems cross seams; solver reads one folder | **Confirmed.** The solver prompt forbids every other file (`RUN/prompts/solver-booking-to-install-r2.md` lines 8-18). R2-P2-L1's truth sat in `recharge-to-isp-renewal`. R3-P3-1's sat in `service-task-to-resolution`. The cross-folder check ran after round 4, too late to help any round. | Rows R2-P2-L1, R2-P2-L2, R3-P3-1, XF-B1, XF-B3, C-6 |
| H6 checkers go deep on the server, sample the apps | **Confirmed.** About 11 of 130 checker calls touched the apps. The app helpers tested numbered claims, so they could not find omissions. All five round 1 criticals and majors were app-side and missed by the checker. | Section 5 |
| H7 excerpt reading produced wrong facts | **Confirmed for helpers and the checker; the scout's harm was framing.** The two costliest errors came from fixed line windows that stopped short of the deciding lines. Helper `a43787` read `Experiments.kt` 30-78 and 140-270, but the arm assignment sits at 363-447 (C-4). The checker read `BookingSlotConfirmedListener` 60-175, but the state gating sits at 268-309 (R4-P2-1). | Rows C-4, R4-P2-1 |

**New mechanisms nobody named:**
1. **Verifiers' errors become facts.** A checker or grader claim goes into the folder through a fix prompt, usually
   without a code read. Later graders then re-verify the folder's statement, not the code's full state space.
   Three verifiers passed the C-7 claim before round 4 failed it.
2. **The author's doubts are handed off, not resolved.** Its least-sure list predicted four of the checker's eight
   majors.
3. **Self-reports of verification are unreliable.** Every fix reply says "I read the cited code for each", and the
   transcripts show it did not, in all four passes checked.
4. **"Always" claims about a message handler** (C-7, R2-P3-L1, R4-P2-1) fail because nobody checks what the handler
   does in each state of the receiving record.

## 7. What worked

- **Reading the state machines and enums whole, by the author itself.** Examples: `cat -n` of
  `InstallationStateMachine.java`, `CandidateState.java`, `ApplicationConstants.java` and `BookingLifecycleState`
  (author digest 16:16). Every state list and most transitions passed the checker and four rounds: 30 Booking status
  values, 15 Customer booking states, 24 Install task states, 6 Connection states, the allocation states, and the
  install deadline.
- **The register's Critical list.** 20 of 23 were real as written, and the checker re-verified them one by one.
- **The orchestrator re-checking a critical before relaying it** (C-4, R1-P2-1). Both fixes held in later rounds.
- **The grader's "facts checked" table**, which marks each solver fact Right, Partly or False and says which folder
  line misled. It made attribution easy. The round 4 grader's habit of reading the receiving handler's state gating
  caught what three earlier verifiers missed.
- **The fix 2 sweep prompt**, listing defaults, colour sources, date ranges and config levers. After it, round 2 had
  no app-screen critical. It was in the prompt only, not the skill.

## 8. Candidate skill changes

| # | Change | Rows it answers |
|---|---|---|
| 1 | **A fresh author per fix pass, with a code-read gate.** For each lead, the pass writes into `sources.md` the code lines it read in this pass. The orchestrator checks one changed claim per critical or major lead against code before the next round, not just the lint. Lead text is never the source. | R4-P2-1, XF-B1, R1-P1-1, R3-P1-1 |
| 2 | **Treat a verifier's claim as a lead with a state-space check.** Any claim of the form "X always / never happens", and any settled UNKNOWN, must be checked in every state of the receiving record (a handler × state table) before it is written. Fix prompts must say "lead", never "settle: X is true". | C-7, R4-P2-1, XF-B1 |
| 3 | **Helpers return pointers, not conclusions.** A helper's output is `path:line` plus what to look at, at most about 3k words, with no verdicts. The author writes a claim only from lines it opened. Keep S6, and enforce it through rule 1's `sources.md` gate, because self-reports proved false. | C-5, C-9, R3-P1-1, R3-P2-1, R2-P2-L1 |
| 4 | **A surface inventory that covers presenters and must be closed.** Before `01-actions.md`, write `_maintainer/surfaces.md`. It lists every screen, sheet, default selection, label-file message, Wiom Hub route, gateway feed or presenter rule, chat intent and workflow mapping, and experiment assignment. Each row ends as an action row or a written "not design-level". The checker audits the inventory against the code tree, not the folder's claims. | C-4, C-8, R1-P2-1 to R1-P2-3, R2-P1-L1, R3-P3-1, R4-P1-1 |
| 5 | **The author resolves its least-sure list in code before the checker.** Each doubt is closed with a cited read, or left UNKNOWN with the file to read named. | C-1, C-5, C-6, C-7 |
| 6 | **Seams before testing.** Run the cross-folder check before round 1. Let the solver read sibling folders' `00-core.md` and their router targets. Give authors sibling folders read-only, with the rule "a fact a sibling owns: one line, a link, and its terms". | R2-P2-L1, R2-P2-L2, R3-P3-1, XF-B1, XF-B3, C-6 |
| 7 | **Move the fix 2 sweep list into the skill**: button defaults, where a colour or badge comes from (app, gateway or server), date-picker ranges and config levers, and every promise checked against the server. Today S9 covers dialogs, labels and polling, but not defaults, colour sources or ranges. | R1-P1-1, R1-P2-1, R1-P2-3 |
| 8 | **Remove or relax:** (a) the checker's claim-list app helpers (about 160 Bash calls; they cannot find omissions). Replace them with change 4's inventory audit. (b) Instructions to "check" with no required output, such as fix 4's end-of-workflow check, which ran no code reads. Require a written list or drop them. (c) The Explore type for scouts and helpers that must read whole files. Use general-purpose agents that read whole files for assignment and presenter code. | Section 5; C-4; R4-P2-1 |
| 9 | **A cheap regression check after each fix pass.** A fresh agent reads only the pass's diff and the code each changed sentence cites. It would have caught fix 1's C-7 text and fix 2's Quality OS text before rounds 1 and 3. | R4-P2-1, R3-P1-1, R1-P1-1 |
