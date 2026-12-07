# Usual events a change meets

A starting list for the map and for counting reach. It comes from gaps engineering found in past PRDs, not from a full read of the system, so treat it as a minimum. For each item, find it in code and decide: the change meets it (give it a map ID) or it cannot (say why, with evidence). Add what the code shows that this list lacks.

**Customer money and plan**
- Plan expiry
- Recharge (by customer, by CSP for the customer, from an old app version)
- Autopay debit, and a failed debit
- Refund or reversal of a payment
- Extension or compensation days granted
- Security deposit taken or returned
- Plan change

**Service state**
- Service cut and restored (the record and the device can disagree)
- Device offline or no signal while the plan is active
- A job that runs on a schedule and acts on many customers

**Connection lifecycle**
- New install, booking and its cancellation
- Closure request and its cancellation
- Pickup timers and pickup tickets (customer asked, support raised, expiry based)
- Transfer to another CSP, and relocation to another address
- Device swap
- CSP asks to deactivate a customer; CSP goes off the network

**People and channels**
- Support acting for the customer or the CSP
- Service ticket open on the connection
- Scheduled messages and calls (reminders, IVR, notifications) already queued
- Calls connected through a masked number
- Old app versions (customer app, CSP app) that do not know the change

**Every call to another system** (payment gateway, messaging, telephony, device control): it can fail, time out, or succeed twice.

**Every action**: it can be done twice, by two parties at once, or by a party who should not.
