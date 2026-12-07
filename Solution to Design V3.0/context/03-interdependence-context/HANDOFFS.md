# Hand-offs and effects

All entries are **documented on both sides, not code-validated in this map**. The specific effects below are summaries of the cited core §8 rows; uncertainty is retained. They are leads for change-impact investigation, not instructions to repair code. The full source rows remain in sources.json.

## H01 — Booking request, date and cancellation

Sources: [booking-fee-to-address](../04-workflow-context/booking-fee-to-address/00-core.md#8-hand-offs-with-other-workflows) · [address-to-install](../04-workflow-context/address-to-install/00-core.md#8-hand-offs-with-other-workflows).

Both sides document request/date delivery and cancellation/refund interaction. Booking service holds booking/payment; Connection Lifecycle OS holds connection; TAS holds install task. Address updates can be read live in install detail while connection zone/location remain unchanged.

**Before changing this:** Changes to date/address/cancel must check existing task copies, accepted connection, install progress and booking-fee versus install-day refunds. A message sent is not a reconciled state.

## H02 — Booking payment and first plan

Sources: [booking-fee-to-address](../04-workflow-context/booking-fee-to-address/00-core.md#8-hand-offs-with-other-workflows) · [recharge-to-isp-renewal](../04-workflow-context/recharge-to-isp-renewal/00-core.md#8-hand-offs-with-other-workflows).

Both sides document first-plan/payment-reference links. J3 first plan is paid at booking; other named pay-at-install groups cross via install. Later plan refunds can reach the booking transaction already refunded by cancellation.

**Before changing this:** Keep payment identity and refund ownership visible; check duplicate refund prevention with the legacy payment service. Its behaviour is UNKNOWN in these sources.

## H03 — Install activation, access and ISP renewal

Sources: [address-to-install](../04-workflow-context/address-to-install/00-core.md#8-hand-offs-with-other-workflows) · [recharge-to-isp-renewal](../04-workflow-context/recharge-to-isp-renewal/00-core.md#8-hand-offs-with-other-workflows).

Both sides document first plan creation, task completion handshake and verification. Install describes first-plan recharge confirmation preceding creation of the access record and being dropped; an access record starts blocked. Installation ISP Renewal Payout release may wait for proof.

**Before changing this:** Do not equate plan creation, completed task, active connection, enabled access and released payout. Check event ordering, access interpretation, proof routing and first-plan refund owner.

## H04 — Post-install service intake

Sources: [address-to-install](../04-workflow-context/address-to-install/00-core.md#8-hand-offs-with-other-workflows) · [service-task-to-resolution](../04-workflow-context/service-task-to-resolution/00-core.md#8-hand-offs-with-other-workflows).

Both sides document post-install chat entering service intake. Installation defects have a class/deadline, but the source says no title maps to it.

**Before changing this:** Check actual intake classification and existing chat lookup failures. Do not infer that all early faults enter a dedicated installation-defect path.

## H05 — Booking cancellation and recovery eligibility

Sources: [booking-fee-to-address](../04-workflow-context/booking-fee-to-address/00-core.md#8-hand-offs-with-other-workflows) · [netbox-recovery](../04-workflow-context/netbox-recovery/00-core.md#8-hand-offs-with-other-workflows).

Both sides document cancellation after acceptance ending a never-installed connection. Recovery may receive closing state with no installed Netbox; this is not evidence of a pickup task being created.

**Before changing this:** Distinguish connection deactivation from deployed custody and customer deposit order. Do not start recovery or promise a deposit refund solely from a booking cancellation.

## H06 — Installed custody, deposit and subsequent recovery

Sources: [address-to-install](../04-workflow-context/address-to-install/00-core.md#8-hand-offs-with-other-workflows) · [netbox-recovery](../04-workflow-context/netbox-recovery/00-core.md#8-hand-offs-with-other-workflows).

Both sides document install binding/custody and deposit amount copied to the customer record. Binding can cancel a pickup. Failed or cancelled never-installed connections can close without a deployed Netbox to recover.

**Before changing this:** Check device identity and custody state separately from connection state and money paid. The install-day refund and later exit refund are different paths; inspect both before changing deposit handling.

## H07 — Lapse, rescue and ISP renewal work

Sources: [recharge-to-isp-renewal](../04-workflow-context/recharge-to-isp-renewal/00-core.md#8-hand-offs-with-other-workflows) · [netbox-recovery](../04-workflow-context/netbox-recovery/00-core.md#8-hand-offs-with-other-workflows).

Both sides document lapse starting recovery, plans closing deposit orders and recharge closing legacy pickup records. A rescue landing PAUSED opens a supply obligation/ISP renewal task. Recovery also reports pickup start does not close existing ISP renewal work.

**Before changing this:** Check plan, connection, access, supply obligation, deposit order and both pickup representations. Test recharge/pickup overlap and late callbacks; do not assume all tasks cancel together.

## H08 — Recharge gates and service work

Sources: [recharge-to-isp-renewal](../04-workflow-context/recharge-to-isp-renewal/00-core.md#8-hand-offs-with-other-workflows) · [service-task-to-resolution](../04-workflow-context/service-task-to-resolution/00-core.md#8-hand-offs-with-other-workflows).

Both sides document plan-expired chat routing to recharge without a service record, recharge-related service subtypes, and a missed ISP renewal appearing as a supply fault. A restore task and ISP renewal task may coexist without a link.

**Before changing this:** Check plan versus access versus connection meaning, task ownership and customer communication. A successful recharge does not establish that service records close; sources report a missing older sender.

## H09 — Swap, recovery and service closure

Sources: [service-task-to-resolution](../04-workflow-context/service-task-to-resolution/00-core.md#8-hand-offs-with-other-workflows) · [netbox-recovery](../04-workflow-context/netbox-recovery/00-core.md#8-hand-offs-with-other-workflows).

Both sides document app swap affecting custody/hand-back and later pickup identity, deactivation failing a live swap, and connection deactivation ending open service tasks. Wiom Hub swap is reported to bypass custody, leaving a later pickup pointed at the old device.

**Before changing this:** Check app and Wiom Hub paths separately, old/new device identities, return/carry-fee consequences and service scoring on closure. Do not treat physical replacement as proof that custody was updated.

## Relationships without a mapped counterpart

Exit, earnings, Quality, inventory/warehouse, outage handling, attention/delegation, Wiom Net, acquisition and shifting are named by these sources but do not all have dedicated workflow folders in the mapped set. See [GAPS](GAPS.md); a source-side row alone does not prove the counterpart consumes it. The booking folder explicitly says an out-of-zone paid booking is not handed to serviceability-waitlist. Exit/reassignment rows also contain explicit “nothing today” paths; never convert those into active arrows.
