# Booking to Install · round 3 · solving agent answers

Folder: `context/02-workflow-context/booking-to-install/` (abbreviated below as `core`, `actions`, `lifecycles`,
`step N`). Global files cited by name. Interdependence context: README only, which says NOT BUILT; every
cross-workflow effect below is **unchecked** (core §8 is the only source for those effects).

---

## P1. CSP: a new install task vanished from my home feed

### Parts read, and why
- `core` in full (router row picked: *"A CSP got the booking but nobody named a Technician; it moved to another
  CSP"* → CSP owner section, Allocation and Install task lifecycles, steps 3 and 5).
- `actions` CSP owner section (and Technician, Wiom Ops user sections for the card and feed-item behaviour).
- `lifecycles`: Connection, Allocation, Install task, Install badge, Measures and clocks.
- `step 3` (where it shows), `step 5` (router), `step 2` (upstream of step 3).
- `step 8`, for one gap: what the CSP's card shows after a system cancel, and what message the booking service gets
  after an acceptance timeout (step 3 does not say).
- Global: company context, strategic tradeoffs, CSP OS principles, systems thinking, evidence principles, CSP
  persona.

### Q1. Where does this problem live?
- **Step 3, allocation to a CSP: the acceptance window.** On the main path (customer's date on file, CSP outside
  the acceptance rollout) the install task is created at `Install task: AWAITING_TECHNICIAN_ASSIGNMENT` while
  `Allocation: ASSIGNED`. The only thing that accepts it is the CSP's first act, `CSP app: assign or change the
  Technician` (step 3 §2 diagram and action 4; lifecycles Install task row "(new) → AWAITING_TECHNICIAN_ASSIGNMENT").
  If the window passes first: `Install task: AWAITING_TECHNICIAN_ASSIGNMENT → CANCELLED_BY_UPSTREAM` and
  `Allocation: ASSIGNED → UNASSIGNED` with an immediate reroute to another CSP (step 3 §2 "acceptance window passes";
  lifecycles Allocation row ASSIGNED → UNASSIGNED).
- **Actor and action:** CSP owner (or Admin). The action that was missing is in-app Technician naming. The
  Technician "telling the family we'd be coming" happens outside every interface the folder knows, so the system
  never learns of it (actions, Technician section: the Technician's app has no accept; it only sees installs
  already named to them).
- **Records:** Allocation (Demand Allocation OS), Install task (TAS), Connection stays `REQUESTED`.
- **Other ways a task leaves a CSP** that fit less well (lifecycles Install task row → CANCELLED_BY_UPSTREAM;
  step 8 §2): the install deadline (72 hours from the end of the slot day or from task creation, code default, so
  unlikely two days after the task appeared); a newer task on the connection; a system deactivation, enforcement or
  exit (other workflows); a customer cancel (`CANCELLED_BY_CUSTOMER`, unlikely since the family is still asking
  when the CSP is coming). And one that removes **only the card**: a Wiom Hub user deactivating CSP feed items
  through the Attention Centre, which any Hub user can do (actions, Wiom Ops user "manage CSP feed items";
  ISS-BOOKING-23). In that case the task could still be live.

**Checking the reporter's beliefs against the folder:**
- *"Just gone, no card":* the folder says a final task stays on the home feed as a greyed card for 30 days, reading
  "Booking cancelled by the system" for a system cancel (actions, CSP "read the home-feed card"; step 8 §3 "What
  the CSP is told"). So either the CSP is looking only at the active list, or the feed item was removed some other
  way (Hub deactivation). This is a data question (below).
- *"Not even in my overdue list":* a task with nobody named goes amber after 1 hour (`Install badge: NORMAL →
  URGENT`, code default), and amber never turns red. Red ("overdue") needs the badge still NORMAL **and** the slot day
  over (actions, CSP "read the home-feed card"; step 5 §3 "Badges and the red card"; lifecycles Install badge). An
  un-accepted task therefore **never** appears as overdue. Its absence there says nothing.
- *"Taken off me over the booking I declined last month":* a decline is a permanent refusal for **that one
  connection**, not the area, plus a 4-hour cooldown (actions, CSP "decline"; step 3 §3 "A decline is permanent";
  lifecycles Allocation ASSIGNED → UNASSIGNED; clocks). Routing considers permanent refusals, Demand Exposure Band,
  cooldown, quality tier and other factors **when it picks a CSP** (step 3 §3). None of the paths that cancel an
  *already assigned* task reads past declines (lifecycles Install task → CANCELLED_BY_UPSTREAM). So a past decline
  cannot be why an assigned task was pulled back. Whether the decline record affects how much future demand the CSP
  is offered (Demand Exposure Band, `lead-allocation`) is not settled in this folder. The CSP's fear is real,
  though, and the app feeds it: after a decline it said "bookings near this place won't be sent to you", which the
  folder marks as untrue (actions, CSP "decline": "The refusal is for this one connection, not the area").

### Q2. Why does it happen?
1. **Naming a Technician is the acceptance, and nobody tells the CSP.** Core §7.4 and §7.10; actions, CSP "assign or
   change the Technician": "Nothing tells the CSP that naming a Technician is what accepts the booking and stops the
   acceptance window." A CSP that plans its round by phone and WhatsApp (CSP persona §2–3) treats the job as taken
   once his Technician has spoken to the family. The system treats it as not yet taken.
2. **The window is short, runs at any hour, and the app quotes a different number.** 2 hours (code default; prod
   UNKNOWN); working-hours gating off (step 3 §3 and §4; clocks). Closing the push says the booking "stays with you
   for 4 hours", a number fixed in the app (actions, CSP "open a new booking"). The push's "I can install this
   connection" button does not accept; it only opens the detail.
3. **The card's countdown doesn't say what happens at zero.** The home-feed card shows the window as a countdown at
   AWAITING_TECHNICIAN_ASSIGNMENT. The push shows none (actions, CSP "open a new booking"). Nothing in the folder says
   the card explains that the connection goes to another CSP when the countdown ends.
4. **After the timeout, the CSP is told little and the reason is wrong.** A greyed "Booking cancelled by the system"
   card. The detail says work had not started by installation day, which is not the trigger here (step 8 §3). The
   Updates timeline has no entry for this (actions, CSP "open an install already assigned").
5. **The customer is told nothing when a CSP drops out** (core §7.10; step 8 §3 "After a failure"). On the main path
   the customer hears nothing from the CSP side until a Technician is named (step 3 §3). The family's only contact is
   the dropped CSP's Technician, reached off-system, so the dropped CSP takes the calls.
6. **Systems lens** (`10-Wiom-Systems-Thinking` §2): *information flows*, because the CSP can't see what accepts or
   what lapses, so his behaviour looks irrational only until you see what he can see; and *rules*, because the act
   that accepts (naming a person, perhaps days ahead) is a poor fit for what acceptance means ("I will do this
   connection").

### Q3. What can change, and what can't?
- **Can change:** what counts as acceptance, the window and gating (parameters), the push and card copy, what the
  CSP and the customer are told. All are engineering levers (step 3 §4).
- **Can't:**
  - CSPs choosing which connections they take is a settled no (CSP principles §8, "Let them choose which
    connections they take. No."). The fix must not turn into "hold everything and pick later".
  - Neutrality: one rule for every CSP (strategic tradeoffs §7). The per-CSP acceptance rollout ("off, pilot, all")
    is acceptable only as a pilot (evidence principles E8), not as a lasting two-tier rule.
  - The customer is Wiom's (company context §7; CSP principles P2). The design should not depend on the CSP's
    Technician talking to the family before the CSP has accepted.
- **Gate tests** (CSP principles §2, §11.1):
  - *Standing* fails today: the CSP is left in front of a family looking powerless (S1).
  - *Less to keep track of* fails: an unstated rule (E3).
  - *No changes out of the blue* fails: the task vanishes with no reason (E1).
  - The recommendation must pass all four tests, including *the customer, as volume grows*.

### Q4. What else moves if I change it?
- **Allocation:** the ASSIGNED → ACCEPTED trigger is TAS's *accepted*, *slot selected* or *Technician assigned*,
  whichever comes first. Each moves `Connection: REQUESTED → PENDING_INSTALL` (lifecycles Allocation;
  Connection). Changing what accepts changes when the connection leaves REQUESTED. That matters for the 7-day
  request expiry, which only runs at REQUESTED.
- **Reroute machinery:** cooldown, same-connection limit (1), routing-failure limit (5, then "no CSP findable" and a
  full refund) (clocks; step 3 §2 branches). Fewer timeouts mean fewer reroutes and fewer "no CSP findable" closures.
- **After acceptance, failure costs more:** every reason counts as a CSP install failure in Quality OS. Install
  tries count toward ending the booking (the fourth failure) (actions, CSP "decline"; lifecycles Connection
  PENDING_INSTALL → REQUESTED and → PENDING_DEACTIVATION). If acceptance gets easier, a CSP that accepts and then
  can't go meets that harder path.
- **Booking service:** the Technician-assigned message moves `Booking status: CUSTOMER_SLOT_CONFIRMED →
  INSTALLATION_ROHIT_ASSIGNED` and gives the customer the Technician's name and number (step 5 §2). Decoupling
  acceptance from naming means the customer can learn the CSP is committed before learning who will come.
- **Timeout message to the booking service:** a CANCELLED_BY_UPSTREAM task sends a task-cancelled message
  (lifecycles Install task, last rows). A task-cancelled message **without** the further-attempts flag cancels the
  booking as UNSERVICEABLE_V2 with a full refund (step 8 table "Task cancelled, final"). The folder records the flag
  for a decline but not for an acceptance timeout. This is unknown and must be confirmed.
- **Other workflows (unchecked):** `lead-allocation`, `install-task-lifecycle` (shared Allocation and Install task),
  `install-decline-exit`, `fpn-overlay` (the full-page push) (core §8).

### Q5. What's already broken or unknown nearby?
- ISS-BOOKING-06: Demand Allocation OS's manual accept and decline ignore which CSP calls (step 3 §6). The design
  must not read an allocation-level accept as proof that this CSP acted.
- ISS-BOOKING-08: TAS barely checks the caller (step 3 §6; step 5 §6). The design must not rely on the named person
  as proof of who acted.
- ISS-BOOKING-23: any Hub user can clear CSP feed items (actions, Wiom Ops). A card can disappear while the task
  lives. The design must not use "card shown" as the CSP's notice of record.
- Unknowns: the live acceptance rollout mode, the CSP app booking flag, the prod window value (step 3 §7; core §9).
  Whether a timeout's task-cancelled message carries the further-attempts flag (not in the folder).

### Q6. How would we know it worked?
Data queries (no data access; written as intended queries):
- Acceptance timeouts as a share of all install tasks created, by week. That is, Install tasks reaching
  CANCELLED_BY_UPSTREAM whose trigger is the acceptance timeout, over tasks created. Target: falls.
- The median and 90th percentile time from `Allocation: ASSIGNED` to `ACCEPTED`.
- Reroutes per connection before the first ACCEPTED, and the share of bookings closing as "no CSP findable".
- The share of accepted tasks that later end INSTALLATION_REPORTED_FAILED or at the install deadline. This is the
  guard that easier acceptance isn't producing accept-and-sit.
- Time from booking confirmed (Customer booking state → AWAITING_CSP_ACTION) to arrival.
- Customer delay messages (NO_CSP_ACTION_YET_DELAYED) per 100 bookings.

### Q7. Is the benefit worth the total cost?
See the recommendation below. Rough judgement: low-to-moderate build, mostly in the CSP app, CSP gateway and TAS
settings. It removes recurring hidden work: the dropped CSP fielding the family's calls, the second CSP starting cold,
and customers waiting through reroutes. Worth it.

### Q8. What happens outside the normal case?
See the recommendation.

### Q9. Known and assumed
See "Known and assumed" below.

### Q10. Is this the right place to intervene?
The symptom shows at the step 3 exit, when the task disappears. It starts earlier, where the system decides which
act counts as acceptance and what the CSP is told about it. Step 2 upstream is not involved: the request, the date
and the ranked list all worked, since the task reached the CSP. Removing the need for a step is possible here. The
Technician-naming act doesn't need to carry acceptance, and the push already has an "I can install this connection"
button that does nothing server-side (actions, CSP "open a new booking"). Merging acceptance into that one tap
removes a hidden step instead of explaining it better. Systems lens: a rules change (what accepts), together with an
information change (what the CSP and the customer see). That is deeper than tuning the window parameter, which
would only stretch the same trap.

### Options
| # | Option | Kind | What changes | Main cost or risk |
|---|---|---|---|---|
| A | **Say the rule.** Card and push state "Name who will install by {time}, or this connection goes to another CSP". The push and card use the server's window, not "4 hours". On timeout, a reason-coded card: "Not accepted in time; moved to another CSP; this does not affect future bookings" (only if the last part is confirmed true). | Information | Copy and CSP gateway fields | Cheap. Leaves the odd rule in place: a CSP must still pick a person days ahead to keep a job |
| B | **Merge acceptance into one tap.** The push and card's "I'll install this connection" accepts the allocation at once. This uses the existing explicit-accept path (`AWAITING_CSP_ACCEPTANCE → AWAITING_TECHNICIAN_ASSIGNMENT`), with no separate detail-screen accept. Naming the Technician becomes a separate obligation, due by a cutoff tied to the slot date (for example the evening before the slot day), enforced as an install failure and a reroute. | Removes or merges a step (rules) | Acceptance rule; rollout setting to "all"; one new TAS timer | Accept-and-sit: a CSP who taps and never names someone holds the job longer than the 2-hour window would have |
| C | **Intervene on the customer side of the hand-off.** When an allocation reroutes, the booking service tells the customer a new CSP is being arranged and that they'll get a name when one is fixed. No Technician contact reaches the customer before acceptance. | Different place in the journey (customer information, step 3 → booking chat) | A new message from the reroute signal | Doesn't stop the CSP losing the job. It removes the family-calls-the-wrong-Technician effect |
| D | **Turn on working-hours gating** for the acceptance window and align the window to how CSPs plan their day. | Parameter | Existing lever (step 3 §4) | Slower routing for evening bookings. Doesn't fix the hidden rule |

### Recommendation: B, with the reason-coded closure from A and the customer message from C
**Rules:**
- An install offer is accepted by one explicit tap, on the push or the card. The tap moves `Allocation: ASSIGNED →
  ACCEPTED` and `Connection: REQUESTED → PENDING_INSTALL`, as the existing accept command already does (actions, CSP
  "accept the booking").
- The acceptance window still applies to the tap, so non-responders still reroute fast.
- After acceptance the CSP must name the doer by a cutoff anchored on the slot date. Default doer is nobody: no
  pre-selection, which also fixes the "Send to team" trap. Missing the cutoff is an install failure under existing
  rules (reroute while tries remain).
- One rule for every CSP: the rollout ends at "all".

**States:** no new states. The main path starts at `AWAITING_CSP_ACCEPTANCE` instead of
`AWAITING_TECHNICIAN_ASSIGNMENT`.

**Information:**
- The CSP sees, in plain words, the acceptance deadline from the server, the naming deadline, and on any removal the
  true reason: window passed, customer cancelled, or reassigned by Wiom.
- If confirmed, the CSP is also told that a timeout or decline affects only that connection.
- The customer is told when a CSP drops out and a new one is being arranged.

**Money:** none moves.

**Who does what:** the CSP commits in one tap and names a person later. Nobody at Wiom handles the case by hand.

**Q4, what else moves:**
- The connection reaches PENDING_INSTALL sooner, so the 7-day request expiry stops sooner.
- More failures land after acceptance and count in Quality OS. Those failures need the naming cutoff to stay tight,
  and the Quality OS treatment of a "missed naming cutoff" must not be harsher than today's timeout. Confirm how a
  timeout is counted today.
- The booking service gets the Technician-assigned message later relative to acceptance, so the customer's
  Technician name arrives at naming, not at acceptance.
- `lead-allocation` and `fpn-overlay` are touched (unchecked).

**Q7, cost and shifted burden:**
- Build: CSP app push and card change; TAS rollout setting plus one cutoff timer; reason-coded final card in the CSP
  gateway; one booking-service message on reroute.
- Running cost: none extra.
- Burden shifts off the CSP (no hidden rule; no forced early choice of person) and off the customer (fewer reroutes,
  told when one happens).
- Some burden moves to the customer when a CSP accepts and then misses the naming cutoff: the reroute happens later
  than a 2-hour timeout would have. The cutoff's position is the parameter that balances this.

**Q8, cases outside the normal path:**
- CSP taps accept and never names anyone → cutoff → install failure and reroute (existing retry path). Watch the
  share in data.
- Old CSP app builds that can't show the accept tap (old versions are normal, CSP persona §2) → the server must fall
  back to "naming also accepts" for those builds, or the job stalls at AWAITING_CSP_ACCEPTANCE until the window
  reroutes it.
- Customer cancels between accept and naming → existing customer cancel path (step 8).
- Enforcement or exit pulls the task → the reason-coded card must say "reassigned by Wiom", not imply blame.
- A Hub user clears the feed item (ISS-BOOKING-23) → the task must still be reachable from the install list, not only
  the feed.
- CSP phone offline when the push lands → the window still reroutes. The reason card tells him why when he next
  opens the app.

**Q5, issues it touches and how it avoids leaning on them:**
- It uses the CSP-side accept command but doesn't treat an allocation-level accept as this CSP's act (ISS-BOOKING-06).
  The accept is recorded against the task's CSP in TAS.
- It doesn't rely on TAS caller checks (ISS-BOOKING-08) for anything beyond what exists today.
- It doesn't use the feed card as the notice of record (ISS-BOOKING-23).

**Q3 check:**
- The four CSP gate tests: customer as volume grows (fewer reroutes); customer across CSPs (one rule); taking part
  (no worse); standing (true reasons, no vanishing).
- Doesn't let CSPs choose connections. Accept or decline already exist.
- Neutral. Cash-flow and platform tests untouched.

### Known and assumed
- **Known (from the folder):** naming a Technician is the only acceptance on the main path; the window is 2 hours
  (code default) at any hour; the app says 4 hours; un-accepted tasks never show red; a decline bars one connection;
  the customer isn't told of a dropout.
- **The assumption that could overturn this:** that this CSP's task left by the **acceptance window passing**
  because the CSP didn't know naming was acceptance. It could instead have been a feed-item deactivation (task still
  live), a customer cancel, enforcement or exit, or a timeout whose message cancelled and refunded the whole booking.
  If most vanished tasks are not timeouts, or if CSPs who time out had already opened the task and chose not to act,
  the recommendation weakens to option A or to a different cause.
- **Data queries to test it:**
  1. For install tasks ending `CANCELLED_BY_UPSTREAM`, split by trigger (acceptance timeout / install deadline /
     newer task / deactivation, enforcement, exit) and by whether `Install badge` had reached URGENT. TAS task
     history (the "moves with reason and actor" Hub's Installation Journey reads).
  2. For acceptance timeouts: was the task opened (attention items marked seen) before the timeout, and how long
     after the push? Is there a later off-app signal, such as the customer calling the dropped CSP's Technician
     (IVR call records, if masked)?
  3. Attention Centre deactivations of install feed items, joined to whether the underlying task was still open.
  4. After an acceptance timeout, did the booking move to `UNSERVICEABLE_V2` (meaning the timeout message lacked the
     further-attempts flag)? Booking status history joined to TAS task cancellations by connection.
  5. Prod acceptance window, rollout mode and CSP app booking flag (parameter store, remote config).
  6. Per CSP: declines in the prior 60 days vs share of later offers received. This tests whether the CSP's fear (a
     past decline costs demand) has any basis, via Demand Exposure Band data in `lead-allocation`.

### Questions for a person, and for the implementation stage
- Is a 2-hour, any-hour window intended? Who owns it?
- Does an acceptance timeout count against a CSP anywhere: Quality OS, Demand Exposure Band, the decline record?
  The reason card can only promise "no effect" if none.
- Implementation: does TAS's task-cancelled message after an acceptance timeout carry the further-attempts flag?
  What do old CSP app builds do on AWAITING_CSP_ACCEPTANCE? Where do greyed final cards render (feed vs list)?

### FACTS RELIED ON
1. Main-path task starts at AWAITING_TECHNICIAN_ASSIGNMENT with the allocation still ASSIGNED; the window keeps
   running until a Technician is named. lifecycles, Install task row "(new) → AWAITING_TECHNICIAN_ASSIGNMENT".
2. Naming a Technician is the acceptance; nothing tells the CSP. core §7.4, §7.10; actions CSP "assign or change
   the Technician".
3. Acceptance window 2 hours (code default), any hour, gating off. lifecycles Measures and clocks; step 3 §3–4.
4. Push says "stays with you for 4 hours" (app constant); push's install button doesn't accept. actions CSP "open
   a new booking".
5. Window passing → Install task CANCELLED_BY_UPSTREAM, Allocation ASSIGNED → UNASSIGNED, reroute, cooldown 4 hours,
   same-connection limit 1. step 3 §2; lifecycles Allocation; clocks.
6. Final tasks stay as greyed cards for 30 days, "Booking cancelled by the system". actions CSP "read the home-feed
   card"; step 8 §3.
7. Red needs badge NORMAL and slot day ended; amber after 1 hour without a Technician never turns red. actions CSP
   "read the home-feed card"; step 5 §3; lifecycles Install badge; clocks.
8. A decline is a permanent refusal for one connection, not the area; the app's after-decline copy says otherwise.
   actions CSP "decline"; step 3 §3.
9. Customer told nothing from the CSP side until a Technician is named; not told when a CSP drops out. step 3 §3;
   step 8 §3; core §7.10.
10. Any Hub user can deactivate CSP feed items (ISS-BOOKING-23). actions Wiom Ops "manage CSP feed items".
11. Explicit accept path exists: AWAITING_CSP_ACCEPTANCE → AWAITING_TECHNICIAN_ASSIGNMENT, rollout default off, prod
    UNKNOWN. lifecycles Install task rows; step 3 §3–4.
12. CANCELLED_BY_UPSTREAM sends the booking service a task-cancelled message; a final one (no further-attempts flag)
    cancels with full refund. lifecycles Install task; step 8 table.
13. After acceptance, every failure reason counts as a CSP install failure in Quality OS; the fourth failure ends the
    booking. actions CSP "decline"; lifecycles Connection; clocks.
14. Install deadline 72 hours from the slot day's end or task creation. clocks.
15. Assign sheet pre-selects the signed-in user; "Send to team" without a choice assigns the tapper. actions CSP
    "assign or change the Technician".

### Files read for P1
`USING-WORKFLOW-CONTEXT.md`; `booking-to-install/00-core.md`; `01-actions.md` (CSP owner, Admin, Technician, Wiom
Ops user sections; Customer for context); `02-lifecycles.md` (Connection, Allocation, Install task, Install task
status, Install badge, Measures and clocks); `steps/02`, `steps/03`, `steps/05`, `steps/08`;
`03-interdependence-context/README.md`; `00-global-context/00-Wiom-Company-Context.md`,
`02-Wiom-Strategic-Tradeoffs.md`; `01-solution-context/10-Wiom-Systems-Thinking.md`,
`12-Wiom-CSP-OS-Principles-WIP.md`, `13-CSP-Persona.md`, `15-Wiom-Evidence-Principles-WIP.md`.

---

## P2. Customer: the Wi-Fi name and password don't work, and I'm being asked to confirm

### Parts read, and why
- `core` in full. Router rows picked: *"The Handshake code: not received, rejected, locked out, or anyone could pass
  it"* (steps 7, 6) and *"A new customer reads blocked … right after install"* (Customer, Customer access, steps 7,
  6). No row names Wi-Fi credentials, so I took the nearest.
- `actions`: Customer section (name the Wi-Fi, rate the visit, connect to the Wi-Fi, pay the deposit, cancel, chat
  refund status) and Technician section (photos, speed test, recharge information, Handshake, rate the customer).
- `lifecycles`: Booking status, Booking payment status, Customer booking state, Booking install marker, Install task,
  Install deposit, Netbox custody, Customer access, Measures and clocks ("install complete" by system).
- `step 6` and `step 7` (where it shows), `step 5` (upstream of 6).
- `step 8`, for one gap: what happens to the customer security deposit if the connection never works.
- Global: company context, strategic tradeoffs, customer OS principles, CSP OS principles, systems thinking,
  evidence principles, both personas.

### Q1. Where does this problem live?
- **Step 6 → step 7 hand-over.** The Technician has done photos (`Install task: INSTALLATION_IN_PROGRESS_POST_FEE`)
  and is moving to the speed test, after which TAS moves to `AWAITING_CUSTOMER_OTP` and the booking service creates
  the account and activates the first plan (`Booking status: INSTALLATION_ROHIT_ARRIVED → DEVICE_ALLOTED →
  NETBOX_CONFIGURED`) (step 6 §2 diagram, actions 3–4).
- "Asking me to confirm everything looks fine" is **`Customer app: rate the visit`** (`Booking status:
  NETBOX_CONFIGURED → PARTNER_RATED`). That rating releases the Handshake code in chat. Reading it to the Technician
  moves `Install task: AWAITING_CUSTOMER_OTP → RATING_PENDING`, `Connection: PENDING_INSTALL → ACTIVE` and
  `Netbox custody → DEPLOYED`, and starts the install payout chain (step 7 §2 diagrams; actions Customer "rate the
  visit", Technician "enter the Handshake code").
- **Wi-Fi credentials:**
  - The customer names the Wi-Fi and sets the password in the customer app. Live groups are asked on install day
    (actions Customer "name the Wi-Fi and set the password").
  - The password reaches the Netbox only once account creation has linked it: `Booking install marker:
    BOOKING_CREATE_ACCOUNT → BOOKING_CREATE_SIGNAL`. Before that it is only stored, and the Handshake code is made
    (lifecycles Booking install marker; step 6 action 5).
  - Step 6 action 3 also lists "Wi-Fi password" among the Technician's setup items. **The folder therefore names two
    writers of the Netbox's Wi-Fi credentials and doesn't say which wins** (gap, recorded as unknown).
- **Actors:** Customer (credentials, rating, code); Technician (setup, speed test, code entry).
- **Records:** Booking install marker, Booking status, Install task, Connection, Netbox custody, and on the money
  side Booking payment status and Install deposit.

**Checking the reporter's beliefs against the folder:**
- *"The password he gave me":* the folder has the customer set the password in the app, with the Technician possibly
  setting one during setup. Either the Technician set credentials the customer's app later replaced (or will
  replace once linked), or the customer hasn't set them yet and the Technician read out a default. Both fit the
  "two writers" gap. Which one applies is unknown.
- *"Name on my phone doesn't match the Netbox label":* a customer-chosen name **should** differ from any printed
  default. The app's "connect" check passes when the phone's network name matches the **saved** name (actions
  Customer "connect to the Wi-Fi"). The mismatch is expected. The failing password is the real fault.
- *"Saying it isn't working makes him redo his paperwork":* nothing in the folder ties the customer's rating to the
  Technician's paperwork. The rating is stored nowhere and only gates the code (actions Customer "rate the visit").
  But withholding it doesn't protect the customer either: the booking side completes by itself 24 hours later (see
  Q2).
- *"I paid the deposit before any of this started":* setup steps can't run until `Install deposit: PAID` (step 6 §3
  "No payment, no setup"). A deposit paid before the CSP's first action is dropped, and the Technician would have
  waited (step 6 branch "Paid before the CSP acted"). Since setup went ahead, TAS saw the deposit as paid.

### Q2. Why does it happen?
1. **Nothing in the flow checks that the customer's own device gets internet before the customer is asked to
   confirm.**
   - The speed test is the Technician's. It always says "Speed is fine", a failed test can still be submitted, and the
     90 Mbps threshold is configured but unread (actions Technician "run the speed test").
   - The customer's "connect to the Wi-Fi" checks only that the network name matches, moves no state and comes as a
     separate button (actions Customer "connect to the Wi-Fi": "Nothing checks that internet works").
2. **The customer's only confirmation is dressed as a courtesy.** The rating sheet says the rating "helps improve
   service". It is stored nowhere, yet it releases the code that completes the install (actions Customer "rate the
   visit"; step 7 §3 "Two ratings").
   - A first-time buyer, standing next to the Technician, will not want to look difficult (customer persona §2:
     credibility, fear about the money already paid).
   - The Technician has the opposite pull. The payout chain starts at the code (step 7 §2), and the Technician's app
     promises "₹20 per task done in time" (actions Technician "rate the customer").
3. **Two writers of Wi-Fi credentials, and a delay before the customer's password reaches the Netbox** (step 6
   action 3 vs action 5; lifecycles Booking install marker). One fact with two owners (customer OS principles C1).
4. **The confirmation isn't needed for completion anyway.**
   - 24 hours after the password reaches the linked Netbox, or after the first plan for a slot-first booking with a
     date, the booking service writes `Customer booking state: → INSTALLED`. TAS then passes **any** code (step 7
     branch "The booking side auto-verifies"; ISS-BOOKING-14; clocks).
   - Even if the customer refuses, the install can close as working.
5. **The first plan starts at the speed test, before the customer has internet** (step 6 action 4; lifecycles Booking
   status DEVICE_ALLOTED → NETBOX_CONFIGURED). Days the customer can't use are being spent (customer OS principles P2).
6. **Deposit after a failed install.** The deposit is copied to the customer backend at account creation and is
   refunded at a later exit through `netbox-recovery` (step 6 §3; core §8). If the customer cancels, the customer
   cancel refunds booking fee, installation payment and deposit (step 8 table). But:
   - the booking service records deposit refunds it does not always send (ISS-BOOKING-21; core §7.8);
   - the chat's refund-status reply says "completed" before any refund (actions Customer "check refund status");
   - once the Handshake has made the connection ACTIVE, Connection Lifecycle OS refuses a customer cancellation (step
     7 branch "An upstream cancel after the Handshake"). The booking-side cancel has no status guard
     (ISS-BOOKING-18), so the two sides would disagree.

   The customer's fear that getting the deposit back "will be its own fight" is well-founded.
7. **Systems lens:** *information flows*, because nobody in the room can see whether the customer's device is
   online; and *rules*, because completion is defined by a code and a timer, not by the customer having internet.

### Q3. What can change, and what can't?
- **Customer OS principles:**
  - P1 truth before convenience: "a payment received does not mean the internet is working". Completion should mean
    working internet.
  - P2: our delay does not consume what they paid for.
  - C1: one fact, one owner. The Wi-Fi credentials need one owner.
  - Settled: "auto-confirm the slot if they do not reply: No" is the same pattern as the 24-hour auto-verify, which
    penalises silence. The auto-verify is not a settled position, so it can change.
- **CSP OS principles:**
  - Risk follows control (P4): the CSP must not carry delay caused by the customer's own phone, so attribution must
    come from evidence (customer OS C4).
  - Standing (S1): the Technician must not be left looking small. A failed check should give him a clear next step,
    not an accusation.
  - No added steps or wasted effort (§4).
- **Hard limits:** cash-flow fit is respected (the deposit and first plan are protected). Platform test unaffected.
  Collection stays with Wiom: no cash at the door.
- **Can't:** let the Technician confirm on the customer's behalf (the customer is Wiom's; CSP principles P2).

### Q4. What else moves if I change it?
Moving or redefining the customer's confirmation moves everything keyed to the Handshake:
- `Connection: PENDING_INSTALL → ACTIVE` → Allocation ACTIVE, Customer access record creation, Connection copy.
- `Netbox custody → DEPLOYED`.
- Quality OS's install outcome and its **on-time flag**.
- Install task verification and the install payout chain → `recharge-to-isp-renewal`, `earnings`.
- Customer booking state INSTALLED → user registry, welcome messages, day 3/7/25 nudges.
- Wiom Hub's "installed" reads PARTNER_RATED (step 7 §2–5; lifecycles Measures and clocks "install complete" table).
- The Handshake badge (URGENT after 4 hours at AWAITING_CUSTOMER_OTP) fires more often if the wait gets longer
  (clocks).
- If the first plan's start moves, `recharge-to-isp-renewal` and the CSP's ISP renewal photo for install verification
  move with it (core §8, both `recharge-to-isp-renewal` rows).

All cross-workflow effects are unchecked.

### Q5. What's already broken or unknown nearby?
- ISS-BOOKING-13 and 14: the 4-digit code never changes; after auto-verify any code passes. A passed code is not the
  customer's confirmation (step 7 §6).
- ISS-BOOKING-10: a silently ignored bind sends a working connection back to REQUESTED, then DEACTIVATED with no
  refund (steps 6 and 7 §6).
- ISS-BOOKING-54: Customer access starts blocked with no entitlement end (step 7 §6).
- ISS-BOOKING-21 and 18: deposit refunds recorded but not sent; cancels with no already-cancelled guard (step 8 §6).
- ISS-BOOKING-58: the app's "failed" doesn't mean no payment (step 6 §6).
- Unknowns:
  - which writer sets the Netbox's Wi-Fi credentials;
  - whether a Netbox-side service can report "customer device online";
  - how many installs complete by auto-verify (step 7 §7; core §9).

### Q6. How would we know it worked?
- The share of installs where the customer's own device confirmed internet before completion, against installs
  completed by auto-verify. Booking data: Customer booking state INSTALLED with no Technician code entry before it.
- Customer contacts (chat or call requests) about "Wi-Fi / password / not working" within 72 hours of install, per 100
  installs.
- The share of installs with `Booking install marker` still BOOKING_CREATE_ACCOUNT at the Handshake (customer
  credentials not yet on the Netbox).
- Time on site from speed test to Handshake. This is the guard on Technician burden.
- The first-plan days used before the customer's first device session (telemetry outside this folder).
- Deposit refunds requested vs actually paid for installs that never worked.

### Q10. Is this the right place to intervene?
The symptom shows at the confirmation (step 7). It starts in step 6:
- credentials have two writers and reach the Netbox late;
- the speed test runs on the Technician's side;
- the first plan starts before the customer is online.

Two placements are possible:
- **At the confirmation, by merging the courtesy rating into a real check.** The step that exists only to release a
  code becomes the step that proves the customer is online. This removes a step rather than adding one.
- **Upstream, by fixing credentials before install day.** This removes on-site naming.

The first fixes this customer's case directly. The second removes one cause. Systems lens: information flow (make the
customer's connectivity visible at the moment of confirmation) plus a rules change (completion requires it).

### Options
| # | Option | Kind | What changes | Main cost or risk |
|---|---|---|---|---|
| A | **Merge "rate the visit" into "I'm online".** The code is released when the customer app, on the Netbox's network under the saved name, reaches the internet. This is the existing "connect to the Wi-Fi" action made into a check. A "Not working" button tells the Technician's app at once, with the reason (wrong password, no network, slow). The courtesy rating moves after completion. | Removes or merges a step (rules plus information) | Code-release rule; customer app check; a new message customer app → booking service → TAS → Technician's app | Customers without a smartphone, or whose phone can't join; longer time on site |
| B | **Credentials fixed before install day, one owner.** The customer names the Wi-Fi and sets the password at the date and address step. The customer's choice is the only writer. The Netbox gets it at bind. The Technician's app shows the network name the customer will see (never the password). | Different place in the journey (step 2 → step 6) | Removes on-site naming and the Technician's credential setting | Doesn't by itself catch other faults (radio off, weak line). Pre-install naming already exists on legacy paths with a re-send signal (lifecycles Booking install marker) |
| C | **Technician-side proof.** The speed test must actually pass the configured threshold. TAS requires a Netbox-reported "customer network up" before AWAITING_CUSTOMER_OTP. | Rules at step 6 (CSP side) | Speed-test rule; Netbox-side signal (unknown if available) | Proves the Netbox, not the customer's device. Depends on an unknown signal |
| D | **Stop silent completion and protect the money.** Disable the 24-hour auto-verify when the customer has reported "not working". Start the first plan's days at verified connectivity, not the speed test. Show the deposit as "held; returned when the Netbox is collected" from the record that pays it. | Rules plus information (money) | Auto-verify rule; plan start; one deposit status line | Plan-start change crosses into `recharge-to-isp-renewal` (unchecked) |

### Recommendation: A, plus the "not working stops auto-verify" part of D
**Rules:**
- The Handshake code is released only when the customer app confirms the phone is on the Netbox's network under the
  saved name **and** reaches the internet through it.
- The customer's star rating of the visit moves to after completion and gates nothing.
- If the customer taps "Not working", or the check fails, the booking service holds the code, **does not arm or
  cancels the 24-hour auto-verify**, and tells TAS. The install task stays at AWAITING_CUSTOMER_OTP.
- The Technician's app shows "Customer reports: {reason}" with the actions it already has (re-check setup, run the
  speed test again).
- Fallback for a customer who can't run the check (no smartphone, phone can't join): the Technician's app can ask for
  the code to be released after the customer confirms in a call or on another household phone. Exact fallback is for
  implementation; it must not let the Technician confirm alone.

**States:** no new lifecycle values needed:
- the hold is "code not yet released" on the booking side, as today for an unnamed Wi-Fi;
- the Technician's view is AWAITING_CUSTOMER_OTP plus a reason.

**Adding a "customer reported not working" fact is a change to what the system records.** Customer OS principles
§9.3 says a person should approve that.

**Information:**
- Customer: "Your internet is confirmed working when your phone connects. You won't be asked to approve until then."
  Deposit line: held, and returned when the Netbox is collected (exit refund lives in `netbox-recovery`).
- Technician: the customer's reported problem in words.

**Money:**
- The install payout chain still starts at the Handshake, so it starts only after real connectivity.
- The deposit is untouched.
- First-plan start stays at the speed test in this recommendation. Moving it (option D) is worth doing but crosses
  workflows. I flag it for a person, not decide it here.

**Who does what:**
- The customer proves connectivity on their own device.
- The Technician fixes what the customer reports, before leaving.
- No Wiom person is in the normal path.

**Q4, what else moves:**
- The Handshake happens later, so Connection ACTIVE, Netbox DEPLOYED, Customer access creation, Quality OS outcome,
  payout chain, Customer booking state INSTALLED and welcome timers all shift by the time the check takes.
- Quality OS's on-time flag must not penalise a CSP for a delay the customer's device caused. Attribution comes from
  the check's reason (C4).
- Wiom Hub's "installed" (PARTNER_RATED, the rating) would move after the Handshake. It needs a new reading.
- `recharge-to-isp-renewal` and `earnings` timing shift (unchecked).

**Q7, cost and shifted burden:**
- Build: moderate. A customer app connectivity check and a not-working path; booking-service code-release rule and
  auto-verify suppression; one message to TAS and the Technician's app; Hub label.
- Running: none.
- The Technician spends a few more minutes on site when something is wrong. That is work he would otherwise have done
  on a revisit, or that would have become a complaint.
- The customer gains: no pressure to approve, and the deposit's fate is stated.
- Burden removed from Wiom CX: complaints about "installed" connections that never worked.

**Q8, cases outside the normal path:**
- Customer without a smartphone or with an incompatible phone → assisted fallback (above), customer-confirmed, never
  Technician-alone.
- Customer is not the account holder (a relative is home) → the check runs on the relative's phone. The code still
  goes to the account holder's chat.
- Customer withholds confirmation with internet working (to delay or bargain) → the check result is evidence. If the
  app reports online, the reason "not working" needs a fault. Unresolved cases end through the existing failure and
  cancel paths, not an auto-verify.
- Technician leaves anyway → the install stays at AWAITING_CUSTOMER_OTP. The install deadline no longer applies after
  the connection-info step (step 7 branch "Wrong code"), so a **new owner and end-point are needed** (a revisit or a
  timed failure). Implementation must settle this; nothing today closes such a stall.
- Customer app offline or old build → fall back to today's flow for that build, and flag it in data.
- The Netbox bind silently ignored (ISS-BOOKING-10) → the check catches "no internet" on site, before the code.

**Q5, issues it touches and how it avoids leaning on them:**
- It doesn't treat a passed code as confirmation (ISS-BOOKING-13 and 14). The confirmation is the device check. The
  code becomes the carrier only after the check.
- It switches off auto-verify for reported failures rather than extending it.
- It doesn't rely on the bind having landed (ISS-BOOKING-10) or on the first plan opening access (ISS-BOOKING-54).
- It doesn't read stored deposit refunds as paid (ISS-BOOKING-21). The deposit line reads the record that pays.

### Known and assumed
- **Known (from the folder):**
  - the customer's confirmation is a rating that gates a code;
  - nothing checks the customer's device;
  - the speed test always says fine;
  - the password reaches the Netbox only after account creation;
  - auto-verify completes the booking side after 24 hours;
  - the first plan starts at the speed test;
  - deposit refunds are recorded but not always sent.
- **The assumption that could overturn this:** that the customer app can reliably tell "on the Netbox's network and
  reaching the internet", and that most "Wi-Fi doesn't work" cases are credential or Netbox-side faults. The
  alternative is the customer's own phone or user error. If phone-side failures dominate, the check mostly delays
  CSPs. The fix then shifts to option B (credentials before the visit) and clearer customer guidance.
- **Data queries:**
  1. Installs where the Handshake came by auto-verify (Customer booking state INSTALLED with no matching
     Technician code entry in TAS before it), as a share of installs, by group.
  2. Installs where `Booking install marker` was still BOOKING_CREATE_ACCOUNT at the Handshake. These are installs
     where the customer's credentials hadn't reached the Netbox.
  3. Booking chat and cancel-call requests within 72 hours of NETBOX_CONFIGURED that mention Wi-Fi, password or not
     working (message orchestrator logs).
  4. First customer-device session after install (Netbox telemetry, outside this folder) minus the speed-test time,
     with the share of installs with no session within 24 hours.
  5. For bookings cancelled after NETBOX_CONFIGURED: deposit refunds requested vs payment-system refunds completed.
  6. Customer app "connect to the Wi-Fi" button events: how often the name matched, and how often the app's account
     check failed.

### Questions for a person, and for the implementation stage
- Who owns the Netbox's Wi-Fi credentials: the customer app or the Technician's setup step? Which wins today?
- Should the first plan's days start at verified connectivity (option D)? This crosses into `recharge-to-isp-renewal`
  and the CSP's install verification.
- Approval to add "customer reported not working" as a recorded fact (customer OS principles §9.3).
- Implementation:
  - can the customer app test reachability over the Netbox's network specifically;
  - is there a Netbox-side "client connected" signal;
  - what ends a stall at AWAITING_CUSTOMER_OTP after the Technician leaves.

### FACTS RELIED ON
1. The customer names the Wi-Fi and sets the password in the app; live groups on install day. actions Customer "name
   the Wi-Fi and set the password".
2. The password reaches the Netbox only once account creation links it (BOOKING_CREATE_ACCOUNT →
   BOOKING_CREATE_SIGNAL); before that only stored. lifecycles Booking install marker; step 6 action 5.
3. The Technician's setup includes "Wi-Fi password". step 6 action 3.
4. Speed test: "Speed is fine" always; failed test submittable; 90 Mbps threshold unread. actions Technician "run the
   speed test".
5. "Connect to the Wi-Fi" matches name only, moves no state, checks nothing about internet. actions Customer
   "connect to the Wi-Fi".
6. Customer rating stored nowhere; releases the Handshake code; NETBOX_CONFIGURED → PARTNER_RATED. actions Customer
   "rate the visit"; lifecycles Booking status; step 7 §2.
7. The Handshake moves Connection ACTIVE, Netbox DEPLOYED, Customer access (new) → BLOCKED, Quality outcome, payout
   chain. step 7 §2; lifecycles Install task AWAITING_CUSTOMER_OTP → RATING_PENDING.
8. 24-hour auto-verify writes INSTALLED; any later code passes (ISS-BOOKING-14). step 7 branches; clocks.
9. Account creation and first-plan activation happen at the speed test. step 6 action 4; lifecycles Booking status.
10. No setup until Install deposit PAID; a pre-first-action payment is dropped. step 6 §3 and branches.
11. Deposit copied to the customer backend at account creation; refunded at exit by `netbox-recovery`. step 6 §3;
    core §8.
12. Customer cancel refunds deposit; deposit refunds recorded but not always sent (ISS-BOOKING-21); refund-status
    reply says completed early. step 8 table and §3; actions Customer "check refund status".
13. Connection Lifecycle OS refuses a customer cancellation once ACTIVE; the booking cancel has no status guard
    (ISS-BOOKING-18). step 7 branch; lifecycles Booking status → BOOKING_CANCELLED.
14. Technician's app promises ₹20 per task done in time; nothing pays it. actions Technician "rate the customer".
15. The install deadline stops applying after the connection-info step. step 7 branch "Wrong code"; lifecycles
    Install task → CANCELLED_BY_UPSTREAM.
16. Handshake badge URGENT after 4 hours. clocks.
17. Wiom Hub reads PARTNER_RATED as "installed". actions Wiom Ops "search a booking"; lifecycles Measures.

### Files read for P2
`USING-WORKFLOW-CONTEXT.md`; `booking-to-install/00-core.md`; `01-actions.md` (Customer, Technician, Wiom Ops);
`02-lifecycles.md` (Booking status, Booking payment status, Customer booking state, Booking install marker, Install
task, Install deposit, Netbox custody, Customer access, Measures and clocks); `steps/05`, `steps/06`, `steps/07`,
`steps/08`; `00-global-context/00-Wiom-Company-Context.md`, `02-Wiom-Strategic-Tradeoffs.md`;
`01-solution-context/10`, `11`, `12`, `13`, `14`, `15`.

---

## P3. Customer: "installed" yesterday, no Wi-Fi visible today, is my paid plan real, and the chat won't help

### Parts read, and why
- `core` in full. Router rows picked:
  - *"A new customer reads blocked, or has no entitlement, right after install"* (Customer; Customer access; steps
    7, 6);
  - *"One system says installed, another says pending…"* (Install task, Connection, Customer booking state; steps 7,
    8);
  - *"The customer can't tell what is happening or when"* (Customer booking state, Booking install marker).
- `actions`: Customer section (name the Wi-Fi, connect, chat banner, chat refund reply, request a call); Technician
  section (speed test, recharge information, Handshake).
- `lifecycles`: Booking status, Customer booking state, Booking install marker, Connection, Install task, Customer
  access, Connection copy, Measures and clocks.
- `step 7` (where it shows), `step 6` (upstream: setup, first plan, recharge information), `step 5` (Technician
  departure context).
- `step 1`, for one gap: which groups paid for the first plan and what that plan is. The customer says "the one I
  already paid for", and step 6 points to step 1 for first plan by group.
- `step 8`, for one gap: what a customer can do or get back once "installed".
- Global: company context, tradeoffs, customer OS principles, systems thinking, evidence principles, customer
  persona.

### Q1. Where does this problem live?
- **Step 7 completion, and its hand-off out of this workflow.** Three records disagree about whether this customer
  has working internet:
  - the booking side: Customer booking state INSTALLED, `Booking install marker: VERIFY_HAPPY_CODE`, banner
    "internet on";
  - the connection: `Connection: ACTIVE`;
  - access: `Customer access: CAEO_STATE_BLOCKED`, created with no entitlement end;
  - and the customer's own experience: no network visible at all.

  (Lifecycles Measures and clocks, "install complete" by system; step 7 §2 second diagram; ISS-BOOKING-54.)
- **Step 6 upstream:**
  - The Technician's speed test (Technician's app, his device) creates the account and activates the first plan
    (`Booking status: DEVICE_ALLOTED → NETBOX_CONFIGURED`).
  - For a live-group booking with a date on file, that same moment arms the 24-hour Handshake auto-verify (lifecycles
    Booking status DEVICE_ALLOTED → NETBOX_CONFIGURED; Booking install marker; clocks).
  - The Technician's app then shows "the customer can now use the internet for the next N days; after that they
    recharge as they wish". N is a CSP gateway constant (2 for live groups), not the plan's real length (actions
    Technician "show the recharge information"; step 6 §4).
- **Actors:** Customer (chat banner, connect, chat); Technician (speed test, recharge information, Handshake).
- **After departure:** no actor or interface in this workflow handles a post-install fault. Core §8 lists no
  hand-off to a service or complaint workflow. The welcome journey (nudges, IVR call) is the only "out" toward the
  customer (core §8 last row).

**Checking the reporter's beliefs against the folder:**
- *"Internet working fine on his phone":* the only on-site test is the Technician's speed test, which always reports
  "Speed is fine" and can be submitted failed (actions Technician "run the speed test"). It says nothing about
  whether the home's Wi-Fi is visible to the customer.
- *"Installation was done":* "done" can be true on the booking side without the customer ever acting. If the
  customer never named the Wi-Fi, the Handshake code is held (step 6 and 7 branches "The customer has not named the
  Wi-Fi"). For a live-group booking with a date, the 24-hour auto-verify, armed at the first plan, still writes
  INSTALLED, and TAS then passes any code (step 7 branch "The booking side auto-verifies"; ISS-BOOKING-14). "Left
  yesterday" fits that timer.
- *"No Wi-Fi name nearby at all":* the folder doesn't model what the Netbox broadcasts:
  - whether a Netbox with no customer-set name shows a default network;
  - the public Wiom Net signal every home Netbox also emits (company context §1);
  - radio or power state.

  Possible readings: customer credentials never reached the Netbox (marker never reached BOOKING_CREATE_SIGNAL);
  Netbox unpowered or not broadcasting; a phone-side issue. **Unknown; the folder can't settle it.**
- *"The plan I'm supposed to already have":* the first plan is real in the customer backend from the speed test
  (step 6 action 4). For the pay-at-install groups (the code default for all new bookings) it was paid on install
  day; for the plan-at-booking group it was paid at booking (step 1 §3 groups table). But the access record starts
  blocked with no entitlement end, because the plan's recharge confirmation arrived before the record existed and was
  dropped (ISS-BOOKING-54). Whether anything acts on that block is unknown (core §9 last row). The customer's doubt
  "is the one I paid for real" matches a real disagreement inside the system.
- *"The chat isn't responding about my house":* after the booking fee almost every screen is a booking-service chat
  message (actions Customer, intro). The chat's known replies are booking-stage ones: refund status, re-pick a
  slot, cancel reasons (actions Customer). A call request reaches nobody (actions Customer "request a call"). The
  folder records no route from this chat to a fault-handling path after install.

### Q2. Why does it happen?
1. **"Complete" is defined by a code or a timer, not by the customer having internet** (core §7.7; step 7 §3
   "Completion order"; clocks).
   - Nothing on site tests the customer's device (actions Customer "connect to the Wi-Fi": name match only).
   - The auto-verify completes the booking side 24 hours later with nobody acting.
2. **The customer is told the wrong plan length at the door.** "N days, then recharge as you wish" uses a constant
   (2), not the plan the customer paid for (actions Technician "show the recharge information"; step 6 §4 "Free days
   the install screens state"). A customer told "2 days, then recharge" who has no Wi-Fi reasonably fears paying
   twice. Welcome nudges at days 3, 7 and 25 then arrive from the customer backend (step 7 §3; core §8).
3. **Access starts blocked and the plan's confirmation is lost** (ISS-BOOKING-54; lifecycles Customer access). The
   system holds two answers to "is the plan running".
4. **No post-install channel.** The booking chat is the only one the customer knows. This workflow hands nothing to a
   service-ticket path (core §8). Wiom Hub can read a booking but not act on it (core §7.10).
5. **Systems lens:**
   - *Goals and rules*: every system optimises its own "complete" (step 7 §3), and none of them is "the customer is
     online";
   - *Information flows*: the customer can't see the true plan and access state, and nobody at Wiom is told the
     customer is offline;
   - *Balancing loop removed*: nothing pulls a "complete but not working" install back.

### Q3. What can change, and what can't?
- **Customer OS principles:**
  - C1 one fact, one owner: "one part says the customer is connected, another says their customer entitlement never
    started" is the named failure.
  - C3 states say what is true now.
  - P2 our delay does not consume what they paid for: days the customer couldn't use because we hadn't delivered are
    not spent.
  - P7 value is never silently absorbed.
  - Settled: "the ticket is closed, so it is fixed: No"; by analogy, a closed install task is not evidence of working
    internet.
- **§9.3:** changing when the first plan's days start, or adding "not yet working" as a state, changes what the system
  treats as owed. That is an architectural change for a person to approve.
- **Company context:** self-service is the default (§4 Operational; tradeoffs §9). The fix must not be "a person
  calls every new customer".
- **Hard limits:** cash-flow fit is the customer's whole concern here and must be met. Platform boundary untouched.
- **CSP OS principles:**
  - Risk follows control (P4): a CSP shouldn't carry a fault caused by the customer's phone or a Wiom system (the
    access block).
  - Neutral rules.

### Q4. What else moves if I change it?
- **First-plan start date** → `recharge-to-isp-renewal`:
  - the plan dates;
  - the Customer Recharge Validator's confirmation into Customer Access Entitlement OS;
  - the Renewal Validator's install gate, and so the CSP's install payout for CSPs on the verification list, which
    waits on a photo of the CSP's ISP renewal for this connection (core §8 both `recharge-to-isp-renewal` rows;
    step 7 §3).
- **Customer access record** creation and its BLOCKED start (lifecycles Customer access).
- **Welcome journey timers** (days 3, 7, 25; IVR call) in the customer backend (core §8).
- **Auto-verify** → Customer booking state INSTALLED → user registry, cancellation of pre-install timers (lifecycles
  Customer booking state → INSTALLED).
- **Install task.** It may already sit at RATING_PENDING or CONNECTION_ACTIVE. A post-install fault path must not
  reopen it: final states are final (lifecycles Install task).
- **Quality OS install outcome** (sent at the Handshake) and **Netbox custody DEPLOYED** (`netbox-recovery`).

Cross-workflow effects are unchecked.

### Q5. What's already broken or unknown nearby?
- ISS-BOOKING-54: access blocked with no entitlement end. Don't rely on the first plan opening access.
- ISS-BOOKING-14 and 13: after auto-verify any code passes. Don't treat INSTALLED as a Handshake.
- ISS-BOOKING-10: unbound reading → REQUESTED → DEACTIVATED with internet still on. Don't rely on Connection ACTIVE
  after the Handshake.
- ISS-BOOKING-15: an upstream cancel can close the install after activation. Don't read a cancelled install as
  uninstalled.
- ISS-BOOKING-09: a Netbox can be DEPLOYED at two connections.
- Unknowns:
  - whether anything acts on CAEO_STATE_BLOCKED for a new customer (core §9);
  - how many installs complete by auto-verify (step 7 §7);
  - what the Netbox broadcasts before customer credentials arrive (not in folder);
  - whether any chat intent reaches support after install (not in folder).

### Q6. How would we know it worked?
- The share of installs with a first customer-device session within 24 hours of completion. Netbox telemetry, outside
  this folder; name the metric with the analytics layer.
- Post-install "not working" reports per 100 installs, and the median time to resolution.
- The share of installs completed by auto-verify. Target: falls toward zero, or only after a verified device session.
- New connections at CAEO_STATE_BLOCKED more than 24 hours after activation. Target: zero.
- First paid recharge timing relative to the first plan's real end. Target: no recharges bought while the first plan
  still has days. A recharge gap itself is not churn (evidence principles E7).
- Repeat booking-chat messages after INSTALLED with no matching reply.

### Q10. Is this the right place to intervene?
The symptom shows after the Technician leaves, which is outside every step in this folder. It starts at steps 6 and 7:
- completion is defined without the customer's device;
- the plan starts and the customer is told its length before anyone knows the customer is online;
- the folder records no hand-off to a fault path.

Intervening only at the chat (a better bot reply) would sit downstream of all three. It would also need to read a
truth the system doesn't hold (access BLOCKED vs plan active).

Removing a step is possible: the 24-hour auto-verify exists only because the customer may not act. If completion
needs the customer's device or Netbox evidence, the auto-verify and the courtesy rating gate both go.

The leverage is in *rules* (what "complete" and "plan start" mean) and *information* (one status the customer sees),
not in adding human follow-up (systems thinking §6, "would this be needed if the product were right?").

### Options
| # | Option | Kind | What changes | Main cost or risk |
|---|---|---|---|---|
| A | **One truthful status in the app.** The chat banner and a plan card read one owner: plan dates from the customer backend; access state from Customer Access Entitlement OS; "working" only after a device session. The customer sees "Your plan: {start}–{end}, not yet started / running". The Technician's "N days" screen shows the real plan. | Information | Banner and plan card source; recharge-information copy | Exposes the ISS-BOOKING-54 disagreement unless that is fixed first (a design must not expose a hazard) |
| B | **Remove auto-verify; completion needs device evidence.** The booking side completes only when the customer's device connects through the Netbox, by an app check or a Netbox-reported client session, not by a 24-hour timer. Without evidence the install stays open. | Removes a step (rules) | Auto-verify retired; completion rule | Needs an owner and an end-point for installs that never get evidence |
| C | **First plan starts at verified connectivity, plus a post-install fault path.** The plan's days start at the first verified device session (P2). From the booking chat, "My Wi-Fi isn't working" in the first days after install opens a fault handled by the installing CSP. While open, plan days are paused and the customer sees that. | Different place in the journey (after step 7: plan start and support hand-off) | Plan-start rule; new hand-off to a service path; chat entry | Crosses into `recharge-to-isp-renewal` and a service workflow not in this folder; abuse (claiming "not working" to stretch days) |
| D | **Fix the access record's start.** Create the Customer access record (or re-deliver the first plan's confirmation) so a new customer starts with access open and an entitlement end matching the plan. | Repair at step 7 | Event order between Connection Lifecycle OS, Customer Recharge Validator and Customer Access Entitlement OS | Repairs a known defect. On its own it doesn't help a customer whose Wi-Fi isn't visible |

### Recommendation: C, built on B, with A's information once D is in place
**Rules:**
- An install is complete for the customer when there is device evidence: the customer app's connectivity check, or a
  Netbox-reported customer device session. Not after a 24-hour timer.
- The 24-hour auto-verify is retired (option B).
- The first plan's days start at that evidence, not at the speed test (customer OS principles P2). This applies to
  every live group, since each has paid for or been given a first plan (step 1 §3).
- For a set period after completion, a fault reported from the customer app opens a fault for the installing CSP
  through the existing CSP-side task route. The plan's days pause while it is open, and resume at fault-cleared
  evidence.
- Installs with no evidence after a set time reach a fault automatically rather than completing.

**States:** this adds "plan not yet started" and "fault open, days paused" as things the system records. Under
customer OS principles §9.3 that is an architectural change, so **escalate to a person**; the period lengths are
settings.

**Information:**
- The customer sees one plan card: start, end, paused, and why.
- The Technician's recharge screen shows the real plan, not a constant.
- The booking chat answers "is my plan real" from that card.
- "My Wi-Fi isn't working" in chat opens the fault and says who will come.

**Money:**
- No money moves.
- Paid days are preserved rather than spent (P7, value not silently absorbed).
- The CSP's install payout timing follows the Handshake as today. Whether it should wait for device evidence is a
  question for the `earnings` owner, not decided here.

**Who does what:**
- The customer reports a fault in the app they already use.
- The installing CSP fixes it, as part of the install.
- No Wiom person is in the normal path.

**Q4, what else moves:**
- Plan dates, the Customer Recharge Validator's and Renewal Validator's timing, and the CSP install verification in
  `recharge-to-isp-renewal`.
- The welcome nudges, which must count from plan start.
- Customer access creation. Option D's fix is a prerequisite so the card can be truthful.
- Quality OS's install outcome, which gains a later "working" signal.

All unchecked across workflows.

**Q7, cost and shifted burden:**
- Build: moderate to large, mostly across workflows (plan start; fault hand-off; access-record order) and a customer
  app status card.
- Running: Netbox telemetry already flows outside this folder, if usable.
- The CSP takes on short post-install fixes, which are within what it controls (CSP principles P4).
- Wiom gives up a few days' revenue timing on installs that weren't working. That cost is ours by principle (P2).
- The customer loses the burden of proving their case, and no longer buys a recharge they didn't need.

**Q8, cases outside the normal path:**
- The customer's own phone is faulty while the Netbox shows other devices online → Netbox evidence completes the
  install. Attribution comes from evidence (C4).
- The household unplugs the Netbox → no session. Fault opened; the CSP visit finds it. Repeat cases are an
  attribution question, not an automatic charge to the customer.
- Abuse (reporting "not working" to stretch days) → device sessions during a "paused" period end the pause (evidence,
  not opinion; P6 proportionate caution).
- Netbox bind ignored (ISS-BOOKING-10) or connection deactivated by request expiry → the fault path must read the
  connection's real state, not assume ACTIVE.
- The CSP exits or is enforced against during the fault → reassignment follows the existing reroute rules (other
  workflows).
- Customer wants to cancel instead → step 8 cancel paths. But Connection Lifecycle OS refuses a customer cancel once
  ACTIVE (step 7 branch), so a refund route for "never worked" needs an owner. Flag for a person.

**Q5, issues it touches and how it avoids leaning on them:**
- It doesn't use INSTALLED, the Handshake or Connection ACTIVE as evidence of working internet (ISS-BOOKING-13, 14,
  10).
- It shows access state only after the ISS-BOOKING-54 order is fixed (D), so it doesn't expose that defect.
- It doesn't read a cancelled install task as uninstalled (ISS-BOOKING-15).

### Known and assumed
- **Known (from the folder):**
  - the on-site test is the Technician's and always "fine";
  - auto-verify completes the booking side after 24 hours, armed at the first plan for dated live-group bookings;
  - the first plan starts at the speed test;
  - access starts BLOCKED with no entitlement end;
  - the Technician quotes a constant day count;
  - no post-install fault hand-off is recorded;
  - call requests reach nobody.
- **The assumption that could overturn this:** that installs like this one, completed with the customer not online,
  are common enough and mostly caused by the system (credentials not delivered, Netbox not broadcasting, access
  blocked) rather than by the customer's phone. If device sessions show almost every install online within hours,
  the fix narrows to A plus D (truthful status, fixed access start). Plan-start and fault changes would then not earn
  their cross-workflow cost.
- **Data queries:**
  1. For installs in the last 60 days: time from `NETBOX_CONFIGURED` to the first customer device session on that
     Netbox (telemetry). Share with none in 24 and 72 hours. Split by whether completion was by Technician code or
     auto-verify.
  2. Installs where Customer booking state reached INSTALLED while `Booking install marker` never reached
     BOOKING_CREATE_SIGNAL (Wi-Fi never named or credentials never delivered).
  3. New connections' Customer access state over their first 7 days: how many stay CAEO_STATE_BLOCKED, and whether a
     block was enforced on the Netbox. This settles core §9's last unknown.
  4. First paid recharges made while the first plan still had days left, per 100 installs.
  5. Booking-chat messages from customers after INSTALLED, by intent, and the share with no reply (message
     orchestrator logs).
  6. Cancel-call requests raised after INSTALLED (actions Customer "request a call": nobody works them).

### Questions for a person, and for the implementation stage
- Approve (or not) recording "plan not yet started" and "fault open, days paused" (customer OS principles §9.3). Who
  owns the period lengths?
- Who owns a "never worked" refund after the connection reads ACTIVE?
- Should the CSP's install payout wait for device evidence? (`earnings` owner.)
- Implementation:
  - is a per-Netbox customer device session available to the booking side in real time;
  - what does the Netbox broadcast before customer credentials arrive;
  - which chat intents exist after install and where they route.

### FACTS RELIED ON
1. Completion differs by system: booking INSTALLED / VERIFY_HAPPY_CODE; Connection ACTIVE; Customer access BLOCKED;
   TAS CONNECTION_ACTIVE at the CSP's rating. lifecycles Measures and clocks; step 7 §3.
2. 24-hour auto-verify writes INSTALLED with nobody acting; for a slot-first booking with a date it is armed at the
   first plan; then any code passes. step 7 branches; lifecycles Booking install marker; clocks; ISS-BOOKING-14.
3. Handshake code is held until the customer names the Wi-Fi (live groups). steps 6 and 7 branches.
4. Speed test is the Technician's, always "Speed is fine", submittable when failed. actions Technician "run the speed
   test".
5. First plan activated at the speed test (DEVICE_ALLOTED → NETBOX_CONFIGURED). step 6 action 4; lifecycles Booking
   status.
6. Recharge-information screen states N days from a CSP gateway constant (2 for live groups), not the plan's length.
   actions Technician "show the recharge information"; step 6 §4.
7. Live groups: plan-at-booking pays the first plan at booking; pay-at-install pays it on install day (code default
   for all new bookings); deposit group gets the offer plan or 14 free days. step 1 §3.
8. Customer access created CAEO_STATE_BLOCKED with no entitlement end; the first plan's confirmation was dropped
   (ISS-BOOKING-54); nothing known consumes the block trigger. lifecycles Customer access; step 7 §2 and §7; core §9.
9. "Connect to the Wi-Fi" matches the network name only and checks no internet. actions Customer.
10. Chat banner reads "internet on" at VERIFY_HAPPY_CODE. actions Customer "read the chat banner"; lifecycles Booking
    install marker.
11. After the booking fee almost every screen is a booking-service chat message; known chat replies are booking-stage
    ones; call requests reach nobody. actions Customer intro, "check refund status", "request a call".
12. Core §8 lists no hand-off to a service or complaint workflow; welcome journey nudges at days 3, 7, 25 and an IVR
    call. core §8; step 7 §3.
13. Connection Lifecycle OS refuses a customer cancel once ACTIVE. step 7 branch "An upstream cancel after the
    Handshake".
14. Unbound reading sends a working connection to REQUESTED then DEACTIVATED, no refund (ISS-BOOKING-10). step 7
    branch; lifecycles Connection.
15. Every home Netbox also emits a public Wiom Net signal. company context §1.

### Files read for P3
`USING-WORKFLOW-CONTEXT.md`; `booking-to-install/00-core.md`; `01-actions.md` (Customer, Technician, Wiom Ops,
Wiom CX); `02-lifecycles.md` (Booking status, Customer booking state, Booking install marker, Cancel call request
via the actions table, Connection, Install task, Customer access, Connection copy, Measures and clocks); `steps/01`,
`steps/05`, `steps/06`, `steps/07`, `steps/08`; `00-global-context/00-Wiom-Company-Context.md`,
`02-Wiom-Strategic-Tradeoffs.md`; `01-solution-context/10`, `11`, `14`, `15`.

### Not read (any problem)
`steps/04-slot.md` (legacy dates; no problem turned on it); `BOOKING-TO-INSTALL-TERMINOLOGY.md` and the global
terminology files (no word was unclear enough to need them); `03-Wiom-Platform-Overview.md`,
`01-Wiom-Market-Context.md`. Nothing under `_maintainer/` of the workflow folder, no code.
