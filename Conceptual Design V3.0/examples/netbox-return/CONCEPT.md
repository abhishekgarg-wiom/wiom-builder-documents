# Concept: Net-box return
> **In plain words** · Only the partner's scan records a net-box return today. The agreed concept: the customer reads a return code to the engineer at the door, so both sides confirm. (Example, not a confirmed run.)
> - **Agreed by:** the problem owner (example), 2026-12-09: "Go with A, code at the door"
> - **App:** customer app

## 1. The problem
Customers handing back the net-box have no part and no proof; the partner alone records the pickup and often scans late to dodge the carry fee. Goal: failed pickups from 64% to 40% or less, no date yet.

## 2. The customer's jobs
Functional: hand the box back once and get my money without chasing anyone. Emotional: feel sure I can prove I gave it. Social: be seen as honest.

## 3. The agreed concept
Code at the door. 1. Customer gets the pickup ticket in chat, push and WhatsApp. 2. Engineer scans the box. 3. System sends a return code on every channel. 4. Customer reads it out. 5. System closes the return when it matches. 6. Wiom pays money owed in 3 to 5 days.

## 4. What changes in today's app
- `today/chat-home.png`: the status strip shows the pickup and the code at the visit.
- `today/chat-reply.png`: a new chat message carries the code, large.
- `today/manage.png`: a row for the open return.

## 5. Outside the app
Send the code by push and WhatsApp at scan time (message-orchestrator-service). Close the pickup only on a matching code (booking backend, partner app).

## 6. Rules it must keep
Money lands in 3 to 5 days; at most 3 messages per event (example).

## 7. The number that moves first
Share of pickups closed at the door; counter-metric: support calls about returns; first read after one week.

## 8. Open questions and known gaps
Customers with no mobile data at the door (problem owner). How long a customer may wait for the visit (problem owner).

## 9. Not chosen
Concept B, confirm in chat after: spots late scans a day later but does not remove the reason to scan late.

## 10. Sources
examples/netbox-return/concept.json and the example's screens.

## 11. Alignments (facts)
- Pickup customers' accounts are deleted after the money is sent. Owner: Satyam. Reported by Bhavin (problem owner), 2026-12-07: "Aligned with Satyam, he is ok with deletion after money is sent". No link.

## 12. Open alignment and decisions against the critic
- Also send the code by SMS: needs alignment with Bhavin (problem owner). Next: share last month's data on customers offline at visit time.
