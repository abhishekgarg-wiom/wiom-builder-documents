# ae75e2e5cfa52d71e · grader · booking-to-install · Grade booking round 4 against code

era run · model opus · depth 1 · parent orchestrator · 2026-10-08T19:14 → 2026-10-08T19:23
passes 2 · tool calls 91 (Bash:82 Read:7 Write:1 SubagentHandback:1) · files read 5 · files written 1 · helpers 0 · output tokens 2591 · max context 301898 · compactions 0

Context per turn (tokens, sampled): 44k 52k 59k 74k 89k 100k 115k 143k 154k 155k 161k 168k 173k 177k 178k 184k 190k 192k 194k 198k 199k 204k 207k 211k 223k 226k 232k 236k 245k 247k 254k 260k 264k 266k 275k 276k 279k 280k 285k 287k 289k 291k 294k 300k 301k

Legend: R read · G grep · B bash · W write · E edit · SPAWN helper agent (→ its id; its own digest has the detail) · SAY assistant text · ↳ tool result of a spawn

## Pass 1 · 10-08 19:14

**Prompt:** You are the GRADER for a test round. Read your full instructions in this file and follow them exactly: ⏎  ⏎ `/Users/dmw/Claude/wiom-builder-documents/context/_maintainer/runs/2026-10-08-three-workflows/prompts/grader-booking-to-install-r4.md` ⏎  ⏎ Code is only in `/Users/dmw/Claude/.workflow-context-runs/2026-10-08/src/` (read-only; never run git against a developer's repo). For app facts (customer app, CSP app, Technician's app, Wiom Hub), open the screen code and label files, not only the server. Write only the output file it names, progressively (P1, then P2, then P3). Reply briefly.


## Pass 2 · 10-08 19:14

**Prompt:** <system-reminder> ⏎ Your final report is delivered through SubagentHandback: when your work is complete, call SubagentHandback({message: <your full report>}) and then stop. Only a SubagentHandback call reaches your caller as your result; plain text you write at the end is not delivered. ⏎ </system-reminder>

10-08 19:15 R REPO/context/_maintainer/runs/2026-10-08-three-workflows/prompts/grader-booking-to-install-r4.md
10-08 19:15 B cat REPO/skills/product/workflow-context/RUBRIC.md; echo ======; cat REPO/context/02-workflow-context/USING-WORKFLOW-CONTEXT.md
10-08 19:15 B cat REPO/context/02-workflow-context/USING-WORKFLOW-CONTEXT.md; echo; echo XXXXXXXX; R=REPO/context/_maintainer/runs/2026-10-08-three-workflows/rounds/booking-to-install; ls -la $R; cat $R/r4-problems.md
10-08 19:15 B F=REPO/context/02-workflow-context/booking-to-install; find $F -type f | xargs wc -w; ls SRC/
10-08 19:15 B R=REPO/context/_maintainer/runs/2026-10-08-three-workflows/rounds/booking-to-install; head -c 6000 $R/r3-grade.md
10-08 19:15 B R=REPO/context/_maintainer/runs/2026-10-08-three-workflows/rounds/booking-to-install; sed -n 1,400p $R/r4-answers.md
10-08 19:15 R ~/.claude/projects/-Users-dmw-Claude-wiom-platform-map/65116cbb-dd9d-4701-903d-60e465fbe631/tool-results/b7ku9cu09.txt
10-08 19:15 B R=REPO/context/_maintainer/runs/2026-10-08-three-workflows/rounds/booking-to-install; sed -n 400,800p $R/r4-answers.md
10-08 19:15 R ~/.claude/projects/-Users-dmw-Claude-wiom-platform-map/65116cbb-dd9d-4701-903d-60e465fbe631/tool-results/bq1cr9nrc.txt
10-08 19:15 B R=REPO/context/_maintainer/runs/2026-10-08-three-workflows/rounds/booking-to-install; sed -n 800,900p $R/r4-answers.md; echo; wc -l $R/r4-answers.md
10-08 19:15 B cat REPO/context/02-workflow-context/booking-to-install/00-core.md
10-08 19:15 B cat REPO/context/02-workflow-context/booking-to-install/01-actions.md
10-08 19:15 R ~/.claude/projects/-Users-dmw-Claude-wiom-platform-map/65116cbb-dd9d-4701-903d-60e465fbe631/tool-results/b2toqhiuo.txt
10-08 19:15 B F=REPO/context/02-workflow-context/booking-to-install; grep -n '^#' $F/02-lifecycles.md; wc -c $F/02-lifecycles.md
10-08 19:15 R REPO/context/02-workflow-context/booking-to-install/02-lifecycles.md @None+240
10-08 19:15 R REPO/context/02-workflow-context/booking-to-install/02-lifecycles.md @350+260
10-08 19:15 R REPO/context/02-workflow-context/booking-to-install/02-lifecycles.md @700+None
10-08 19:15 SAY Now the steps relevant (01, 02, 03, 04, 05, 08).
10-08 19:15 B F=REPO/context/02-workflow-context/booking-to-install/steps; cat $F/08-cancellation-and-refund.md $F/01-booking-fee-paid.md
10-08 19:15 B cd SRC/wiom-hub; ls; grep -rli "attention" --include=*.{js,jsx,ts,tsx,json} . 2>/dev/null | grep -v node_modules | head -40
10-08 19:15 B cd SRC/wiom-hub/src; grep -rli "attention" . | head -40; echo ---; grep -rn "Attention Centre\|Attention Center\|AttentionCent" . | head -20
10-08 19:15 B cd SRC/wiom-hub/src; cat containers/csp/attention-centre/AttentionCentre.tsx; sed -n 85,130p constants/routes.ts; sed -n 120,175p constants/Menus.tsx
10-08 19:15 B cd SRC/wiom-hub/src; grep -rn "REFUND_REQUESTS\|CX_REFUND" routes/ constants/Menus.tsx | head; grep -rli "refund" containers | head -40
10-08 19:15 B cd SRC/wiom-hub/src/containers/cx-module/refund-requests; wc -l *; cat RefundRequests.tsx | head -250
10-08 19:16 B cd SRC/wiom-hub/src/containers/cx-module/refund-requests; cat RefundRequestsTable.tsx | sed -n 1,146p; cat RefundRequestsFilters.tsx | grep -n "label\|status" | head -20
10-08 19:16 B cd SRC/wiom-hub/src/containers/cx-module/refund-requests; cat RefundByTransactionModal.tsx
10-08 19:16 B cd SRC/wiom-hub/src; grep -n "url\|axios\|get(\|post(\|put(\|export" api/refund.ts | head -40; grep -n "Initiate\|Refund\b\|RaiseRefund\|RefundByTransaction" containers/user-search/customer/customer-detail/PlanAndBilling.tsx | head -20
10-08 19:16 B cd SRC/wiom-hub/src; sed -n 100,190p api/refund.ts; sed -n 195,240p containers/user-search/customer/customer-detail/PlanAndBilling.tsx; sed -n 780,830p containers/user-search/customer/customer-detail/PlanAndBilling.tsx
10-08 19:16 B cd SRC/wiom-hub/src; sed -n 1,10p api/refund.ts; grep -rn "RaiseRefundModal" --include=*.tsx . | grep -v "^./containers/cx-module/refund-requests/RaiseRefundModal" | head; grep -rn "BASE_PATH\|BASE_URL" api/refund.ts | head -3
10-08 19:16 B cd ~/Claude/.workflow-context-runs/2026-10-08/src; grep -rln "RaiseRefundModal" wiom-hub/src | head; grep -rln "PlanRefund" customer-java --include=*.java | head
10-08 19:16 B cd ~/Claude/.workflow-context-runs/2026-10-08/src; grep -rl "PlanRefund" customer-java | grep -v test | head; grep -n "RaiseRefund" wiom-hub/src/containers/user-search/customer/Customer.tsx | head
10-08 19:16 B cd SRC/customer-java/src/main/java/com/wiom; wc -l service/impl/PlanRefundService.java; grep -n "public \|private \|throw\|exists\|duplicate\|already\|PENDING\|APPROVED\|transactionId\|getLatest\|first" service/impl/PlanRefundService.java |
10-08 19:16 B cd SRC/customer-java/src/main/java/com/wiom; sed -n 128,190p service/impl/PlanRefundService.java; sed -n 595,620p service/impl/PlanRefundService.java; grep -n "findFirst\|findBy\|existsBy" repository/postgres/PlanRefundRequestRepository.jav
10-08 19:16 B cd SRC/customer-java/src/main/java/com/wiom; sed -n 230,320p service/impl/PlanRefundService.java; sed -n 30,72p repository/postgres/PlanRefundRequestRepository.java
10-08 19:16 B cd SRC/wiom-hub/src/containers/user-search; wc -l booking-search/BookingSearch.tsx customer/booking-detail/BookingDetailContent.tsx; grep -n "refund\|Refund\|axios\|api\|map(\|\.length" booking-search/BookingSearch.tsx | head -40
10-08 19:17 B cd SRC/wiom-hub/src; sed -n 120,260p containers/user-search/booking-search/BookingSearch.tsx; grep -n "fetchBookingByMobile" -A12 api/booking.ts | head -30
10-08 19:17 B cd SRC/wiom-hub/src; grep -rn "bookingRefundAmount\|RefundAmount\|refundAmount" containers/user-search/ api/booking.ts | head -20
10-08 19:17 B cd SRC/wiom-hub/src; sed -n 210,240p containers/user-search/customer/booking-detail/BookingDetailContent.tsx; grep -n "isRefundNotEligible\|refundNotEligible\|Refund not" containers/user-search/customer/booking-detail/BookingDetailContent.t
10-08 19:17 B cd SRC/booking-service-java/src/main/java; grep -rn "setBookingRefundAmount\|bookingRefundAmount" . | head -20
10-08 19:17 B cd SRC/booking-service-java/src/main/java/com/wiom/service/impl; sed -n 60,260p CancelBookingService.java
10-08 19:17 B cd SRC/CustomerApp-KOTLIN; grep -rn "not be refunded\|will not be refund\|refund nahi\|wapas nahi" --include=*.xml --include=*.kt --include=*.json . 2>/dev/null | head -10
10-08 19:17 B cd SRC/CustomerApp-KOTLIN; grep -rIn "not be refunded\|will not be refund\|non-refundable\|non refundable" . 2>/dev/null | grep -v "/build/" | head -10
10-08 19:17 B cd SRC/CustomerApp-KOTLIN; grep -rIln "cancel" . 2>/dev/null | grep -i "booking.*cancel\|cancel.*booking\|strings" | grep -v /build/ | head -20
10-08 19:17 B cd SRC/CustomerApp-KOTLIN/feature/chat/src/main/java/com/wiom/feature/chat; grep -n -i "refund" strings/ChatStrings.kt | head -30
10-08 19:17 B R=REPO/context/_maintainer/runs/2026-10-08-three-workflows/rounds/booking-to-install; grep -n "^| P[0-9]-[0-9]" $R/r3-grade.md | cut -c1-400; tail -30 $R/r3-grade.md
10-08 19:17 B cd SRC/booking-service-java/src/main/java/com/wiom; grep -rn "INITIATED_REFUND" --include=*.java . | grep -v "enum\|LeadPaymentStatus.java" | head -10
10-08 19:17 B cd SRC/booking-service-java/src/main/java/com/wiom; grep -rn "INITIATED_REFUND" . | grep -v "LeadPaymentStatus.java" | head -10
10-08 19:18 B cd SRC/booking-service-java/src/main/java/com/wiom; sed -n 2650,2730p service/impl/BookingService.java
10-08 19:18 B cd SRC/customer-java/src/main/java/com/wiom; sed -n 339,395p service/impl/PlanRefundService.java; sed -n 908,935p service/impl/PlanRefundService.java
10-08 19:18 W REPO/context/_maintainer/runs/2026-10-08-three-workflows/rounds/booking-to-install/r4-grade.md (7985 chars)
10-08 19:18 B F=REPO/context/02-workflow-context/booking-to-install/steps; cat $F/04-slot.md $F/05-technician-and-arrival.md
10-08 19:18 B cd SRC/csp-os-yaml/services/csp-tas-service/src/main/java/io/wiom/csp/tas; grep -rln -i "reschedul" . | head -20
10-08 19:18 B cd SRC/csp-os-yaml/services/csp-tas-service/src/main/java/io/wiom/csp/tas; grep -rn "SLOT_CONFIRMED\|onSlotConfirmed\|handleSlotConfirmed\|slotConfirmed" install/application/impl/CandidateWorkflowServiceImpl.java | head -20
10-08 19:18 B cd SRC/csp-os-yaml/services/csp-tas-service/src/main/java/io/wiom/csp/tas; grep -n "public .*(" install/application/impl/CandidateWorkflowServiceImpl.java | head -80
10-08 19:19 B cd SRC/csp-os-yaml/services/csp-tas-service/src/main/java/io/wiom/csp/tas; sed -n 1265,1447p install/application/impl/CandidateWorkflowServiceImpl.java
10-08 19:19 B cd SRC/csp-os-yaml/services/csp-tas-service/src/main/java/io/wiom/csp/tas; grep -rn "CUSTOMER_PROPOSED_SLOT_CONFIRM" --include=*.java . | head; F=$(grep -rl "class InstallationStateMachine" .); grep -n "CUSTOMER_PROPOSED_SLOT_CONFIRM\|CUSTO
10-08 19:19 B cd SRC/csp-os-yaml/services/csp-tas-service/src/main/java/io/wiom/csp/tas; grep -rln "BOOKING_SLOT_CONFIRMED" . | head; sed -n 3225,3300p install/application/impl/CandidateWorkflowServiceImpl.java
10-08 19:19 B cd SRC/csp-os-yaml/services/csp-tas-service/src/main/java/io/wiom/csp/tas; grep -n "BOOKING_SLOT_CONFIRMED\|SlotConfirmed\|customerProposeAndConfirmSlot\|customerConfirmSlot\|currentState\|getCurrentState\|AWAITING_TECHNICIAN\|TECHNICIAN_AS
10-08 19:19 B cd SRC/csp-os-yaml/services/csp-tas-service/src/main/java/io/wiom/csp/tas; sed -n 645,830p install/application/impl/InboundEventProcessingServiceImpl.java
10-08 19:19 B cd SRC/csp-os-yaml/services/csp-tas-service/src/main/java/io/wiom/csp/tas; sed -n 1,200p install/infrastructure/messaging/rabbit/consumer/BookingSlotConfirmedListener.java | grep -v "^import" | head -150
10-08 19:19 B cd SRC/csp-os-yaml/services/csp-tas-service/src/main/java/io/wiom/csp/tas; grep -n "private void handleUnresolved" -A60 install/infrastructure/messaging/rabbit/consumer/BookingSlotConfirmedListener.java | head -80
10-08 19:19 B cd SRC/booking-service-java/src/main/java/com/wiom; grep -rn "BOOKING_SLOT_CONFIRMED" . | head -10; grep -rln -i "reschedul" . | head
10-08 19:19 B cd SRC/booking-service-java/src/main/java/com/wiom; grep -n "public \|private \|reschedul\|Reschedul" service/impl/SlotConfirmationHandler.java | head -60
10-08 19:19 B cd SRC/booking-service-java/src/main/java/com/wiom; sed -n 60,280p service/impl/SlotConfirmationHandler.java
10-08 19:19 B cd SRC/csp-os-yaml/services/csp-tas-service/src/main/java/io/wiom/csp/tas; sed -n 876,1058p install/application/impl/CandidateWorkflowServiceImpl.java | grep -v "^\s*//" 
10-08 19:20 B cd SRC/csp-os-yaml/services/csp-tas-service/src/main/java/io/wiom/csp/tas; grep -rn "setConfirmedSlotDate(" . | grep -v "/test/"; sed -n 1521,1582p install/application/impl/CandidateWorkflowServiceImpl.java | grep -v "^\s*//" | head -30; gr
10-08 19:20 B cd SRC/csp-os-yaml/services/csp-tas-service/src/main/java/io/wiom/csp/tas; grep -rn -i "address" install/application/impl/InstallCandidateDetailQueryServiceImpl.java | head -20
10-08 19:20 B cd SRC/csp-os-yaml/services/csp-tas-service/src/main/java/io/wiom/csp/tas; sed -n 55,106p install/application/impl/InstallCandidateDetailQueryServiceImpl.java; sed -n 165,230p install/application/impl/InstallCandidateDetailQueryServiceImpl.
10-08 19:20 B cd SRC/Technician-App; grep -rIn "serviceAddress\|service_address" --include=*.kt . | grep -v /build/ | head -20
10-08 19:20 B cd SRC/Technician-App; grep -rIn "serviceAddress\|service_address" . 2>/dev/null | grep -v /build/ | head -20
10-08 19:20 B cd SRC/Technician-App/core/network/src/main/java/com/wiom/technician/core/network/service; sed -n 80,260p HomeApiService.kt; sed -n 290,380p HomeApiService.kt
10-08 19:20 B cd SRC/Technician-App; grep -rIn "maskedCallAvailable\|initiateCall\|initiate-call\|ACTION_DIAL" . 2>/dev/null | grep -v /build/ | grep -v "core/network/src/main/java/com/wiom/technician/core/network/service/HomeApiService.kt" | head -15
10-08 19:20 B cd SRC/booking-service-java/src/main/java/com/wiom; grep -rn "CHOOSE_ANOTHER_SLOT\|choose_another_slot\|CHANGE_SLOT\|RE_PICK\|repick\|chooseAnotherSlot" . | head -10
10-08 19:20 B cd SRC/booking-service-java/src/main/java/com/wiom; grep -rn -i "another.\?slot\|slot.\?change\|change.\?date\|date.\?change" . | grep -v "^.*//" | head -15
10-08 19:20 B cd SRC/booking-service-java/src/main/java/com/wiom; sed -n 160,180p service/impl/QueueConsumerService.java; sed -n 2536,2560p service/impl/BookingService.java
10-08 19:21 B F=REPO/context/02-workflow-context/booking-to-install/steps; grep -n -i "at creation\|address" $F/03-csp-allocation.md | head -20; grep -n -i "change the address\|changes the address\|change routes\|serviceability check after" $F/02-address
10-08 19:21 B F=REPO/context/02-workflow-context/booking-to-install; grep -rn -i "address" $F/01-actions.md $F/steps/05-technician-and-arrival.md $F/steps/06-on-site-install.md | grep -i "technician\|live\|snapshot\|pin\|map\|voice\|landmark" | cut -c1-2
10-08 19:21 B cd SRC/csp-os-yaml/services/csp-tas-service/src/main/java/io/wiom/csp/tas; grep -rn "setServiceAddress" . | head
10-08 19:21 B cat >> REPO/context/_maintainer/runs/2026-10-08-three-workflows/rounds/booking-to-install/r4-grade.md <<'EOF' ⏎ --- ⏎  ⏎ ## P2. Technician: the date jumped to today, the address is stale, the masked call rang out ⏎  ⏎ ### Facts checked (sol
10-08 19:21 B cd SRC/csp-os-yaml/services/csp-tas-service/src/main/java/io/wiom/csp/tas; grep -n "private StaleDateOutcome resolveStaleDate\|getStaleMaxAutoRedates" install/application/impl/CandidateWorkflowServiceImpl.java | head -4
10-08 19:21 B f=REPO/context/_maintainer/runs/2026-10-08-three-workflows/rounds/booking-to-install/r4-grade.md; sed -i '' 's/resolveStaleDate, ~3170-3270)/resolveStaleDate, 3124-3290)/' $f; grep -c "3124-3290" $f; grep -n "^## " $f
10-08 19:22 B cd SRC/csp-os-yaml/services/csp-tas-service/src/main/java/io/wiom/csp/tas; sed -n 1583,1647p install/application/impl/CandidateWorkflowServiceImpl.java | grep -v "^\s*//"; grep -n "Reassign\|reassign\|TechnicianAssigned\|RE_ASSIGN" install/
10-08 19:22 B cd SRC/csp-os-yaml/services/csp-tas-service/src/main/java/io/wiom/csp/tas; sed -n 115,200p install/infrastructure/messaging/BookingInstallationEventBridge.java | grep -v "^\s*//"
10-08 19:22 SAY Now the booking-service handler for INSTALLATION_SLOT_ASSIGN.
10-08 19:22 B cd SRC/booking-service-java/src/main/java/com/wiom; grep -rn "INSTALLATION_SLOT_ASSIGN\b\|case INSTALLATION_SLOT_ASSIGN" service/impl/QueueConsumerService.java | head -5
10-08 19:22 B cd SRC/booking-service-java/src/main/java/com/wiom; sed -n 148,153p service/impl/QueueConsumerService.java; grep -n "private void handleSlotAssign\|void handleInstallationSlotAssign\|handleSlotAssigned" service/impl/QueueConsumerService.jav
10-08 19:22 B cd SRC/booking-service-java/src/main/java/com/wiom; n=$(grep -n "void handleAssignSlotAndSendNotification" service/impl/QueueConsumerService.java | cut -d: -f1); sed -n "${n},$((n+40))p" service/impl/QueueConsumerService.java; grep -rn "pub
10-08 19:22 B cd SRC/booking-service-java/src/main/java/com/wiom; grep -rn "void onTechnicianChanged" -A45 service/impl/*.java | head -70
10-08 19:22 B cd SRC/booking-service-java/src/main/java/com/wiom; grep -rn "BookingLifecycleState.TECHNICIAN_ASSIGNED\|BookingLifecycleState.WORK_UNDER_WAY\|BookingLifecycleState.TECHNICIAN_ARRIVED" . | head; grep -n "void markPositiveCspAction" -A25 ser
10-08 19:22 B cd SRC/wiom-csp-app; grep -rIln "voice_direction_url\|address_landmark" . 2>/dev/null | grep -v /build/ | head -5; grep -rn -i "voice\|landmark" REPO/context/02-workflow-context/booking-to-install/*.md REPO/context/02-workflow-context/booki
10-08 19:23 B cat >> REPO/context/_maintainer/runs/2026-10-08-three-workflows/rounds/booking-to-install/r4-grade.md <<'EOF' ⏎  ⏎ --- ⏎  ⏎ ## P3. Customer: the installer changed three times in ten days ⏎  ⏎ ### Facts checked (solver's FACTS RELIED ON) ⏎  
10-08 19:23 B f=REPO/context/_maintainer/runs/2026-10-08-three-workflows/rounds/booking-to-install/r4-grade.md; grep -n "^## \|^| P[0-9]-[0-9] " $f | cut -c1-80; wc -l $f
10-08 19:23 SubagentHandback {"message": "Round 4 grade for Booking to Install is written to `REPO/context/_maintainer/runs/2026-10-08-three-workflows/rounds/booking-to-install/r4-grade.md`. **The round does not pass:** it has 1 
10-08 19:23 SAY I've graded round 4 for Booking to Install, and it does not pass. It has 1 critical lead, where none are allowed, and 1 major lead, which is the most allowed. This was the fourth round, so the 4-round stop rule applies. ⏎  ⏎ **Scores (Q1 / Q2 / Q4 / Q10):** ⏎  ⏎ | Problem | Q1 | Q2 | Q4 | Q10 | ⏎ |---|---|---|---|---| ⏎ | P1: Ops user, two refund entries for one booking | 1 | 2 | 2 | 2 | ⏎ | P2: Technician, dat

**Reply (end of pass 2):**

> I've graded round 4 for Booking to Install, and it does not pass. It has 1 critical lead, where none are allowed, and 1 major lead, which is the most allowed. This was the fourth round, so the 4-round stop rule applies.
> 
> **Scores (Q1 / Q2 / Q4 / Q10):**
> 
> | Problem | Q1 | Q2 | Q4 | Q10 |
> |---|---|---|---|---|
> | P1: Ops user, two refund entries for one booking | 1 | 2 | 2 | 2 |
> | P2: Technician, date jumped to today, old address | 1 | 0 | 1 | 1 |
> | P3: Customer, installer changed three times | 3 | 2 | 2 | 2 |
> 
> **Leads by severity:** 1 critical, 1 major, 4 minor.
> 
> **Critical (P2-1): the folder gets the customer's date change backwards.** It says TAS (the install task service) always takes the customer's latest date. In code, once a task has reached AWAITING_TECHNICIAN_ASSIGNMENT or any later state, TAS ignores a re-picked date. The booking service still records the new date and moves the booking status back to CUSTOMER_SLOT_CONFIRMED. The customer is left holding one date while the CSP and the Technician keep the old one. The solver's main cause for P2, and two of its options, rest on the folder's wrong statement.
> 
> **Major (P1-1): the folder never describes Wiom Hub's Refund Requests screen.** It is a staff refund-approval queue that:
> - is searched by mobile number and shows its own refund amount on each row;
> - lets staff set the amount, and lets the approver change it;
> - allows only one open request per payment.
> 
> It is the one screen that matches the reporter's symptom. Its one-request-per-payment guard is also the precedent for the solver's own design, which rejected building such a queue as if it were new.
> 
> I didn't check the lint condition; the orchestrator checks it.
> 
> Files are in `context/_maintainer/runs/2026-10-08-three-workflows/rounds/booking-to-install/`:
> - r4-grade.md

