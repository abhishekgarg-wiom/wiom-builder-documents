# Interfaces — booking-fee-to-address — presenters

Server code that decides what an interface shows. All rows here were added by the author (2026-10-09); the
staging presenters file's rows (CSP app feed and booking decision screens, the booking-status chat, the IVR call)
went to `address-to-install`. Paths are relative to `booking-service-java/src/main/java/com/wiom/` unless a repo
is named.

## Rows

### Interface: Customer — chat refund-status answer (added)
- **Reached from:** a "Check refund status" chip or a typed question in the chat, once the booking's payment status is negative (`message-orchestrator-service/utterance_intent_mapping_v2.csv` `REM_CHECK_REFUND`; `msg-intent-classifier/app/prompts/system_prompt.txt:150-152, 382-383`).
- **Shows, and what decides it:** `BookingWorkflowStateService.java:47-48, 244-254` (−1 → refund initiated, −2 → refund completed); workflows from `config/workflow/BookingStateIntentWorkflowMapping.java:106-128`; amount from `service/workflow/impl/CancelRefundVariableBuilder.java:29-48` (refund amount, else deposit, else 0).
- **Actions: button → handler → call:** none.
- **Defaults and ranges:** the classifier's allowed intents for the initiated state omit `checkRefundStatus` (`system_prompt.txt:382`).
- **Messages:** template text outside the snapshot.
- **Failure and status screens; polling:** none.
- **Ends as:** action: Chat: check refund status

### Interface: Customer — booking messages the booking service sends in this workflow (added)
- **Reached from:** the booking payment (`service/impl/QueueConsumerService.java:493-575`), the date accept (`service/impl/SlotConfirmationHandler.java:139-254, 325-366`), the address save (`service/impl/AddressService.java:982-1055`), the location-change route (`AddressService.java:566-567`), the timers (`service/impl/BookingLifecycleService.java:200-207, 248-249`), the cancels (`service/impl/CancelBookingService.java:106-136, 225-229`; `service/impl/BookingService.java:1774-1779`) and the refund result (`BookingService.java:2735-2739`).
- **Shows, and what decides it:** group-resolved workflow names (`util/GroupWorkflowNameResolver.java:48-174`); text stored in the message orchestrator's database (`message-orchestrator-service/src/main/resources/db/migration/V1__initialise_db.sql:115-133`).
- **Actions: button → handler → call:** message buttons (address request → `openAddressScreen`; cancel → `cancelBooking`).
- **Defaults and ranges:** reminder and timer messages wait for working hours 09:00 to 21:00 India time.
- **Messages:** NOT READ: all text.
- **Failure and status screens; polling:** a missing template is a 404 the booking service logs (`message-orchestrator-service/.../service/WorkflowTriggerService.java:74`).
- **Ends as:** not design-level: the moments each message is sent are written in the action rows and steps they belong to; the wording is outside the code read (listed as an unknown in core §9)

## Not this workflow

None.

## Not read

- Message template text (database rows).

## Experiment arms and remote config

None.
