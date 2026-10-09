# Diagnosis: the test harness (problem authors, solvers, graders)

Analyst: harness analyst, 2026-10-09. Subject: the 10 test rounds of the 2026-10-08 run (service 3, recharge 3,
booking 4), with the netbox-recovery rounds as a contrast. Evidence: `RUN/rounds/*/r*-{problems,answers,grade}.md`,
`RUN/prompts/*`, the digests in `DX/digests/`, `DX/agents.tsv`, the skill at `ee14b87`, the folders' git history and
the code snapshot `SRC` = `/Users/dmw/Claude/.workflow-context-runs/2026-10-08/src/`.

Ids used below: `S` service-task-to-resolution, `R` recharge-to-isp-renewal, `B` booking-to-install; `B-r2-P2` is
booking, round 2, problem 2; `B-r2-P2-L1` is that problem's first lead.

---

## 0. Headline findings

1. **The test does not converge because every round samples new ground.** 28 of the 29 critical and major leads
   came from code no earlier round had touched (§3). The one repeat was an error the test itself put in the folder.
2. **The test injects errors.** A grader's wrong code claim (B-r2-P3-L1, read one side of a message boundary only)
   was copied into the folder by fix pass 3 and became round 4's critical lead (B-r4-P2-L1). A grader helper's
   half-right claim ("greyed for 30 days") went the same way and came back as a minor lead in round 3 (§4).
3. **Severity is not the cause of non-convergence.** Re-grading all 29 critical and major leads by the rubric's
   own test ("does it change the design?") moves 2 critical to major and 4 major to minor, but flips no round
   from fail to pass (§2). The failures are mostly real.
4. **The rubric's critical and major definitions overlap.** "Misled the design on a fact that matters" (critical)
   and "a fact that changes the design was missing or wrong" (major) describe the same thing. Graders used critical
   for "wrong and relied on" in some rounds and major for the same kind of fault in others (§2.3).
5. **The orchestrator's mix line, not the Sonnet author, drives drift.** Mix lines moved from journey situations
   (round 1) to named screens and tools (rounds 3 and 4), and twice handed the author a false premise ("a promised
   credit", "the Attention Centre") that the grader then chased into new app detail (§1.2).
6. **Seams cost real leads.** 8 of 30 problems cross into another workflow. The solver may not open sibling folders.
   Two failing leads (one critical) had their answer in a sibling folder the solver was forbidden to read (§5).
7. **A pass is a sample, not a state.** The netbox folder, the contrast that "passed", alternated fail, pass, fail,
   pass under the same rule (provenance v4-1 to v5r4). Service passed round 3 with 1 major on three problems (§3.2).
8. **Solvers read everything.** Every solver read the whole folder and all global files whatever the router said;
   the "files read 1 to 23" spread in `agents.tsv` counts only Read calls, not `cat` (§5). Solver faults were rare
   (2 noted, none counted).

---

## 1. Problems

### 1.1 The 30 problems

Surface: where the cause the grader found lives. "Own cause": does the problem state the system's inner working.
"Answer": where the design-relevant fact was at the time of the round (folder, other folder, nowhere, or folder
wrong).

| Id | Voice | About | Surface it leads into | Own cause? | Answer |
|---|---|---|---|---|---|
| S-r1-P1 | Customer | Same fault returns; told "fixed" before confirming | Server (Support Resolution OS verification, Quality OS ledger) | No | Folder wrong (2 majors) |
| S-r1-P2 | CSP owner | Task escalated and taken away | Server ladder; CSP app card line | No | Folder (minors only) |
| S-r1-P3 | Wiom CX | Reopen or raise fresh on a closed task | Legacy .NET tickets, Kapture | No | Nowhere (duplicate-partner diversion) |
| S-r2-P1 | Technician | Swap verdict never arrives | CSP and Technician apps (polling) | No | Nowhere (folder said app keeps checking) |
| S-r2-P2 | CSP owner | Scored on turnaround time never given | Server (Quality OS) | No | Folder (minors only) |
| S-r2-P3 | Wiom Ops | Failed swaps "handed to us" pile up | Both apps' failure screen | Partly: names the false hand-off the grader found | Folder wrong (said failure is silent) |
| S-r3-P1 | Customer | Helpline promised a visit; nobody came | IVR, Kapture, legacy webhook (seam) | No | Folder marked UNKNOWN; code half-shows it |
| S-r3-P2 | CSP owner | App promised a swap credit; wallet shows a deduction | Earnings and carry fee (seam) | False premise: no screen promises a credit | Folder right (no credit); carry fee in another workflow |
| S-r3-P3 | Customer | Fault "since install" handed off to nobody | Install defect (seam with booking) | No | Folder (minors only) |
| R-r1-P1 | Customer | Early recharge added no days | Customer app payment history | No | Folder wrong |
| R-r1-P2 | CSP owner | Marked done, told payout coming, nothing came | CSP app claim dialog | Partly ("no way back in the app") | Folder wrong |
| R-r1-P3 | Technician | Pickup at a house that just recharged | Seam with netbox-recovery | No | Folder plus hand-off (scored 3/3/3/3) |
| R-r2-P1 | CSP owner | Automation failures with a vague card | CSP app automation screens | No | Folder wrong |
| R-r2-P2 | Wiom Finance | Recharge revenue and payouts don't reconcile | Server (automation bypass); earnings seam | No | Nowhere |
| R-r2-P3 | Customer | Autopay silently didn't run | Customer app autopay screen | No | Folder wrong (said no status shown) |
| R-r3-P1 | CSP Admin | No record of ISP renewals I finished | CSP app wallet (earnings seam) | No | Nowhere |
| R-r3-P2 | Customer | Extra days read as a paid recharge | Customer backend text message; booking message (seam) | No | Nowhere |
| R-r3-P3 | Wiom Ops | Refund dispute: paid vs ISP renewal done | Wiom Hub customer detail tabs | No | Nowhere / folder incomplete |
| B-r1-P1 | Customer | "Choose another day" fixed a day I never chose | Customer app date page, booking config (legacy path) | Partly (describes the flow closely) | Nowhere |
| B-r1-P2 | CSP Admin | Red card on a delegated task | CSP app card colour (gateway), drilldown, sheet | No | Nowhere |
| B-r1-P3 | Technician | Deposit paid, screen still waits | Technician app, TAS | No | Folder (minors only) |
| B-r2-P1 | Customer | Partial refund; app says "processing" | Booking chat refund status | Partly false ("partial credit", "send Netbox back") | Folder wrong (said no refund status shown) |
| B-r2-P2 | CSP owner | Install payout missing; deduction elsewhere | Install proof review (recharge automation) | No | **Other folder** (recharge folder's proof rows) |
| B-r2-P3 | Wiom Ops | Paid bookings with a passed date | Server (booking timers, TAS) | No | Folder (minors only) |
| B-r3-P1 | CSP owner | Install task vanished from home feed | CSP app feed; allocation; Quality OS | No | Folder wrong on Quality OS counting |
| B-r3-P2 | Customer | Wi-Fi name and password don't work | Booking service push to Netbox; Technician app | No | Folder wrong (invented second writer) |
| B-r3-P3 | Customer | "Installed", no Wi-Fi, chat useless | Customer app after install (seam with service) | No | **Other folder** (service step 1 chat intake) |
| B-r4-P1 | Wiom Ops | Two refund entries in the Attention Centre | Wiom Hub | **False premise** (Attention Centre holds no bookings) | Nowhere; grader's matching screen cannot hold this case (§2.3) |
| B-r4-P2 | Technician | Date jumped, address stale | TAS and booking service date split | No | Folder wrong (fix-pass error, §4.2) |
| B-r4-P3 | Customer | Installer changed three times | Server messages | No | Folder (minors only) |

Totals: the answer was in the folder for 8 problems (no critical or major lead; one of them through the hand-off
table), the folder was wrong for 10, the fact was nowhere for 10 (one of them marked UNKNOWN), and in another folder
for 2.
No problem stated its own cause outright. Two carried a false premise and two partly named the mechanism.

### 1.2 Drift, and why

Problems moved towards app and Wiom Hub surfaces and towards seams round by round:

| Round | Problems whose cause sat in an app or Wiom Hub | Problems crossing a seam |
|---|---|---|
| 1 (9) | 4 (R-r1-P1, R-r1-P2, B-r1-P1, B-r1-P2) | 1 |
| 2 (9) | 6 | 2 |
| 3 (9) | 6 | 5 |
| 4 (3) | 2 | 0 |

The cause is the **mix line**, which the orchestrator writes per round (`prompts/problem-author-*-rN.md` line 22).
Round 1 lines name situations ("one customer who paid the booking fee and is waiting"). Later lines name screens
and tools: R r3 "what they can see and do"; B r4 "Wiom Hub on a booking (search, refund config, a stuck install,
or the Attention Centre)"; S r3 "what their app tells them during a service task (a message, a status or a
promised credit that turned out wrong)". Two false premises trace straight to these lines:

- S-r3-P2's "the swap cost would come back to me as a credit" comes from S r3's mix ("a promised credit that turned
  out wrong"). The grader found no screen that promises a credit (S r3 grade, P2 fact 3).
- B-r4-P1's "process their booking fee refund from the Attention Centre" comes from B r4's mix ("or the Attention
  Centre"). The solver correctly ruled the Attention Centre out; the grader then went looking for a screen that
  matched the symptom and raised a major on Wiom Hub's Refund Requests (B-r4-P1-L1), a plan-refund queue that its
  own next lead says cannot hold a booking cancelled before install (B-r4-P1-L2).

The orchestrator wrote the mix with knowledge of the folder's weak points and of the previous round's leads (for
example S r2's "the Netbox swap" right after the checker's swap critical, `RUN.md` event log). That steers rounds
towards known holes rather than sampling the journey. The prior-problems rule then pushes each round off covered
ground, onto less central surfaces. Voice rotation adds actors whose only surface is an app or Wiom Hub (CSP Admin,
Wiom Ops on Hub).

The Sonnet authors followed their brief well (§6). The profile (spec) sometimes put a real app promise into a
problem (S-r2-P3's "handed over to us" matches the real failure screen), which helped the test.

---

## 2. Grading calibration

### 2.1 My test

I applied `RUBRIC.md` literally: **major** only if the missing or wrong fact would change the solver's recommended
option or where it intervenes; **critical** only if it also carries a design hazard (trust or permission gap, money
paid wrongly or twice, a corrupted record), or the folder misled the design into one. Same design, cheaper or partly
built already: minor. I read the grader's "why" column against the solver's recommendation in the answers file.

### 2.2 Every critical and major lead

| Lead | Fault | Grader | Mine | Reason |
|---|---|---|---|---|
| S-r1-P1-L1 | Quality OS never reads reopen lineage; folder says a reopen flag is used | major | major | Recommendation's quality change becomes a new build (answers P1 §6) |
| S-r1-P1-L2 | Dormant verification path is a stub, auto-resolves on silence, shares the disabled scheduler | major | major | Recommendation B's premise "switch on an existing commitment" is false |
| S-r1-P3-L1 | Moving a fresh record to the CSP queue can divert it to the duplicate-partner queue | major | minor | Grader: "Recommendation B survives"; changes the interim card only |
| S-r2-P3-1 | Both apps say a failed swap "has been escalated to the Wiom ops team"; nothing escalates | critical | critical | Trust hazard; solver called the reporter's claim false (Q2 = 0) |
| S-r2-P1-1 | Both apps stop polling after the first miss | major | major | A nearer, cheaper lever; corrupts the solver's evidence plan |
| S-r3-P1-1 | Helpline half-record is a Kapture ticket that becomes a legacy record | major | minor | Folder marked it UNKNOWN; grader's chain is inference ("most likely"; ticket-service not in the snapshot); recommendation A survives |
| R-r1-P2-L1 | Mark-done dialog can't be dismissed; its only button claims; success is silent | critical | critical | Recommended merge already exists; a "Recharge Now" button that claims invites claims before renewing |
| R-r1-P1-L1 | Payment history shows each recharge's dates, even for a payment that made no plan | major | major | Option D exists; the screen can't be trusted as evidence |
| R-r2-P2-1 | Portal run marked SUCCESS when nothing renewed; payout follows | critical | critical | Money paid for no ISP renewal |
| R-r2-P1-1 | Login failures land on "wait for Wiom" screen; folder says CSP can fix | major | major | Folder wrong on the reporter's question (solver recovered by inference) |
| R-r2-P1-2 | A failed run can't be retried from the app | major | major | Wiom-side retry becomes the only path |
| R-r2-P3-1 | App shows "Autopay · Active" and a payment date | major | major | Option A builds what exists; fix becomes "make it truthful" |
| R-r3-P3-1 | Wiom Hub "ISP Recharge History" shows a claim window as an ISP renewal date | critical | critical | Refund and deduction decided on a misleading record |
| R-r3-P1-1 | Wallet ledger lists paid ISP renewals; Manager can't open it | major | major (seam) | Moves Q10 from build to extend; the wallet is earnings' (grader overrode its own out-of-scope rule) |
| R-r3-P2-1 | Every first plan sends a ₹0 "payment success" text; most groups get "first recharge days" | major | major | Reporter's exact symptom; different fix point |
| R-r3-P3-2 | Wiom Hub Network Diagnostics shows daily usage | major | major | Answers the solver's overturning assumption |
| B-r1-P1-1 | Date page offers only the proposed date or tomorrow (config) | critical | major | Changes the design (a config lever); no hazard |
| B-r1-P2-1 | Red card is the gateway's read-time overdue | critical | major | Recommendation A rests on the wrong account; no hazard |
| B-r1-P2-2 | Install detail with an updates timeline exists | major | major | Options A and B largely exist |
| B-r1-P2-3 | Change sheet pre-selects the Admin | major | major | The fix point is the sheet's default |
| B-r1-P2-4 | No-arrival breach repeats the original date | major | minor | Option C narrows for one case; one-date-owner design stands |
| B-r2-P2-L1 | "Install proof" is a photo of the CSP's ISP renewal | critical | critical | Recommendation would pay on Netbox photos with no ISP plan proof |
| B-r2-P2-L2 | Verification per CSP, no timeout, reject loop | major | major | Option D built on a release window that doesn't exist |
| B-r2-P1-L1 | Chat answers "check refund status" | major | major | Solver rejected Option B as if no status existed |
| B-r3-P1-1 | Quality OS counts a failure only if attributable and a Technician was named | major | major | The recommended enforcement would not bite |
| B-r3-P2-1 | No second writer of the Wi-Fi password; push is unacknowledged | major | major | Options B and C change shape |
| B-r3-P3-1 | Post-install customer app: renewal chat, complaint intake | major | major (seam) | Solver designed a duplicate fault path |
| B-r4-P2-1 | TAS drops a re-picked date after a Technician is named; split record | critical | critical | Corrupted (split) record; folder had the opposite (§4.2) |
| B-r4-P1-1 | Wiom Hub Refund Requests queue | major | minor | Solver's design "sound against the code" (grader); premise false; screen can't hold the case (B-r4-P1-L2) |

Graders: 8 critical, 21 major. Mine: 6 critical, 19 major, 4 minor.

**Effect on pass:** none. Under my severities S r3 still passes and every other round still fails (each has a
critical or two or more majors). The bar is not what keeps these folders from passing.

### 2.3 Inconsistencies

- **Wrong-and-relied-on is critical in some rounds, major in others.** B-r1-P1-1, B-r1-P2-1 and R-r1-P2-L1 were
  critical with no hazard, because the solver built on a wrong statement. S-r1-P1-L1 (wrong reopen flag, built on),
  B-r3-P1-1 (wrong counting rule, built on) and B-r3-P2-1 ("a fact the folder invented") got major. The rubric's
  critical clause "misled the design on a fact that matters" covers all six.
- **Seam attribution varies.** R-r3-P1-1 was counted though the grader wrote "the wallet belongs to earnings"; R r3
  P3 put Wiom Hub's payout book out of scope for the same reason; R r1 P3 put the pickup cancel path out of scope as
  netbox-recovery's. B-r2-P2's deduction went to earnings (out of scope) while the proof review, which the recharge
  folder already documented, was counted critical against booking.
- **UNKNOWN was not honoured once.** S-r3-P1-1 was raised as major against a fact the folder marked UNKNOWN, on an
  inference the grader called "most likely". The rubric says a correctly marked UNKNOWN is not a gap.
- **A lead contradicts its neighbour.** B-r4-P1-1 says Refund Requests "matches the reporter's symptom"; B-r4-P1-L2
  says a plan refund needs a plan record, which a pre-install cancel never has.
- **Graders confirm a fact in one state and not others.** B r1's grader marked "TAS checks only for null and stores
  it" Right for the legacy proposal state; round 4 found TAS ignores the date once a Technician is named.
- **Scores are not used.** Q1, Q2, Q4, Q10 scores are diagnostic and drive nothing; they cost each grader a section.

---

## 3. Convergence

### 3.1 New surfaces per round

| Folder | Round | Critical + major | From a surface no earlier round touched |
|---|---|---|---|
| S | 1 | 3 | 3 (Quality ledger, verification service, legacy duplicate check) |
| S | 2 | 2 | 2 (app failure screen, app polling) |
| S | 3 | 1 | 1 (IVR half-ticket) |
| R | 1 | 2 | 2 (CSP claim dialog, payment history) |
| R | 2 | 4 | 4 (automation bypass, failure screens, retry, autopay screen) |
| R | 3 | 4 | 4 (two Wiom Hub tabs, wallet ledger, first-plan text) |
| B | 1 | 5 | 5 (date page config, card colour, drilldown, sheet, breach message) |
| B | 2 | 3 | 3 (proof review, verification timeout, chat refund status) |
| B | 3 | 3 | 3 (Quality attribution, credential push, post-install app) |
| B | 4 | 2 | 1 (Refund Requests). The other, the date split, is a surface rounds 1 and 2 touched, wrongly |

28 of 29 from new surfaces. About 18 of 29 sit in an app or Wiom Hub, 11 on the server. About 20 of 29 are a wrong
statement, 9 an omission (my classification of each lead's "what the folder says or lacks" column). The most fragile kind of statement is an unqualified negative about what an app shows: "no screen
shows a refund status" (B-r2-P1-L1), "the only live plan state is the chat banner" (R-r2-P3-1), "past bill periods"
(R-r1-P1-L1), a failure that is "silent" (S-r2-P3-1), "leaves the CSP app's list" (B-r1-P2-5). Each was refuted by
one screen nobody had opened.

### 3.2 Will it converge?

Not on folders of this breadth. Each round is three draws from a large set of surfaces (the booking folder spans
three apps, Wiom Hub, the booking service, TAS, allocation, Quality OS and the payment path). A round passes when
the three draws happen to miss every unexamined screen. The fix pass closes what was drawn, so the expected count
falls only as fast as the unexamined set shrinks, and each fix pass also sweeps new detail in (and can add errors,
§4.2).

The contrast agrees. Under the same pass rule netbox-recovery went: v4-1 0/2/13 fail, v4-2 0/1/4 pass, v5r1 0/2/1
fail, v5r2 0/1/4 pass, v5r3 0/2/4 fail (the CSP app's Connections list and Wiom Hub's older Pickup Tracking, again
app surfaces), v5r4 0/1/4 pass (`netbox-recovery/_maintainer/provenance.md`). It never had a critical, but its
majors sat on the 1-or-2 line and the pass alternated. Its scope is one workflow, narrower than any of the three.
Service passed in round 3 with exactly one major; recharge's majors went 1, 3, 3.

The stop rule ("two rounds in a row with no fewer majors") read noise as failure for recharge: rounds 2 and 3 found
four new, real surfaces each.

### 3.3 What would make it converge without letting real gaps through

1. **Split regression from discovery.** Each round re-asks one or two earlier failing problems (did the fix work?)
   and adds one new one. Pass needs the regression problems clean and no critical on the new one. Today nothing
   re-tests a fix: the last round's fixes are never tested (`RUN.md`, every folder).
2. **Severity by counterfactual.** The grader writes the recommendation it believes the solver would make with the
   fact. Major only if that differs. Same option, partly built or cheaper: minor, flagged "precedent missed".
3. **Critical only for hazards.** Drop "misled the design on a fact that matters" from critical; keep trust,
   permission, money and corrupted records. Wrong-and-built-on becomes major.
4. **Score only what the router claims.** A lead whose fact the folder does not route to and which belongs to a
   sibling's hand-off goes to that sibling's backlog, not to this round's count.
5. **Move discovery out of the test.** The test finds screens because nobody listed them. A mechanical inventory of
   screens, label files and Wiom Hub routes per actor (checker or author phase) is the place to find them; the test
   should then mostly find wrong conclusions.
6. **Pass on two rounds, not one.** Require no critical across the last two rounds and at most one major in each.
   A single three-problem sample can't separate a good folder from a lucky draw (netbox alternated).

A fixed question bank alone would converge but would overfit the fixes; pair it with one fresh problem per round.

---

## 4. Grader method

### 4.1 What graders read

Run graders made 36 to 114 tool calls (`agents.tsv`), almost all `grep`/`sed` on code through Bash, and hit 238k to
341k context. Two of ten (B r1, B r3) spawned one helper per problem; the rest worked alone. Every lead names what
was searched in the folder, as the rubric asks. From round 2 on, graders leaned on earlier rounds: B r4's fact table
marks ten rows "Not re-checked (earlier rounds)".

### 4.2 Spot checks in the code snapshot

| Lead | Claim | Check | Verdict |
|---|---|---|---|
| B-r4-P2-1 | TAS ignores a re-picked date once a Technician is named | `csp-tas-service/.../BookingSlotConfirmedListener.java` `handleUnresolved`: only pre-proposal states are processed; otherwise "idempotent no-op" | Right |
| B-r2-P3-L1 | "The slot accept/change routes have no status guard, so a re-pick re-confirms a date to TAS" | Same listener. The grader read only booking-service files (digest `a7caef514108033ff` lines 99–104) and inferred the TAS side | **Wrong** |
| R-r2-P2-1 | Bypass marks SUCCESS with nothing renewed | `ExecutionSubStatus.java:15` (`RENEWAL_SKIPPED_DUE_TO_ERROR`, in the SUCCESS block); `RenewalOrchestrationService.java:214-256` | Right |
| S-r2-P3-1 | Failure screen says "escalated to the Wiom ops team" | `wiom-csp-app/app/src/main/assets/netbox_swap_labels_hi_en.json:258-260` | Right |
| B-r3-P1-1 | Failure with no Technician is unscored | `csp-quality-service/.../InstallAttributionService.java` `classifyReportedFailure` | Right |
| B-r1-P1-1 | Date window is today + 0 + 1 | `booking-service-java/src/main/resources/booking-configuration.yml:51,54`; `SlotUtil.java` | Right as code defaults; both are environment variables, so "no deployment overrides it" is an absence in the snapshot, not proof |
| B-r1-P2-5 | Final install stays on Home as a greyed card for 30 days | `csp-gateway-service/src/main/resources/application.yml` `feed.inline-window: 7d`, `terminal-retention: 30d` | **Half right**: 7 days inline, then the archive. Came from helper `a36c754e1760cc05a` (its C6 row); the grader copied it |
| S-r3-P1-1 | Helpline half-record is a Kapture ticket | `ivr-service/.../CallFlowQueueConfig.java` `HalfTicketConfig` (title, folder, queue, source); `HalfTicketCreationResponse(id, url)` | **Plausible, unproven**: Kapture-shaped, but the link to the legacy webhook runs through ticket-service, which is not in the snapshot |

**The test put errors into the folder.** B-r2-P3-L1's wrong claim went into `steps/05-technician-and-arrival.md:77`
in fix pass 3 (commit `341915f`: "a date picked through the slot page re-confirms to TAS, since the accept has no
status check"). Core §7 driver 5, "TAS stores whatever date the customer last accepted", entered in fix pass 1
(`b9fbc49`) from the checker. B r1's grader marked the TAS half "Right" for the legacy state only. Round 4's
critical (B-r4-P2-1) is that statement. The "30 days" claim followed the same route and came back as B-r3-P1-4.
Graders' code claims reach the folder through a fix pass that does not re-read both sides.

---

## 5. Solvers

- **They read everything.** All ten run solvers opened `00-core.md`, `01-actions.md`, `02-lifecycles.md` (whole or in
  large ranges), nearly every step file, and all global files (company context, tradeoffs, both OS principle files,
  systems thinking, evidence principles, both personas). The low "files read" counts in `agents.tsv` (1 for
  `a06b526839d8b35c1`, 4 for `acc77bff0388766d6`) are `cat` through Bash, not selective reading. Context reached
  179k–235k. The router did not narrow reading, so "did reading more help" cannot be tested: there was no variation.
- **Solver faults were rare.** Graders noted two (S-r3-P3 fact 8, a contradiction with step 7; R-r3-P1 fact 14,
  a field list it missed) and counted neither. One solver beat its folder: R-r2-P1 inferred the login failure
  correctly against the folder's statement.
- **Facts the folder had but the solver missed:** none behind a critical or major lead.
- **Facts in another folder:** B-r2-P2-L1 (critical). The recharge folder at that time already had "CSP app: send
  ISP renewal proof … while Install verification: PENDING" (`recharge-to-isp-renewal/01-actions.md:82`, and a Proof
  reviewer section). B-r3-P3-1 (major). The service folder had the chat complaint intake (`steps/01-problem-raised.md`,
  terminology "internet problem (chat) … `internetIssue`"). The solver prompt allows only the one folder ("Never open
  … any other file").
- **The one seam problem that scored 3/3/3/3** (R-r1-P3, pickup after recharge) is the one where the folder's
  hand-off row pointed to a sibling that held the answer, and the solver stopped at the boundary correctly.

**H5: confirmed.** 8 of 30 problems cross a seam. The solver can't read the sibling, and the grader then charges the
gap to the folder under test or exempts it, inconsistently (§2.3).

---

## 6. Problem authors (Sonnet)

Quality was good for what they were given. Each took 1–3 minutes and 10–19 tool calls (`agents.tsv`), read the
profile JSON, the global terminology and personas, and the prior-problems file, and never opened the folder. Voices
were consistent and in Wiom's terms; no problem stated the inner mechanism. Weaknesses:

- Two false premises, both copied from the orchestrator's mix line (§1.2). Sonnet did not check them against the
  global files (the Attention Centre is not a refund tool in any global file it read).
- Problems carry 3–5 fears each ("payout, the customer, my reputation, the next cycle"). Graders then check every
  fear, which multiplies surfaces: B-r2-P2's "deduction against the same customer's name" sent the grader into
  earnings before ruling it out of scope.
- The profile is a spec. When it described a promise, problems inherited it (S-r2-P3); useful once, but it can also
  plant features that were never built.

A stronger model would not fix the main defect, which is the brief. A better brief: the orchestrator's mix names
actor and situation only, never a screen, tool or symptom; one fear per problem; any named tool must appear in the
global files or the profile.

---

## 7. Hypotheses

- **H4 (test can't converge; "major" too strict): half confirmed.** Non-convergence is confirmed and its mechanism is
  sampling new surfaces (28 of 29) plus test-introduced errors. "Major too strict" is rejected: a literal re-grade
  flips no round. App detail mostly did change the design (existing screens contradicting the folder).
- **H5 (problems cross seams; solver reads one folder): confirmed.** 8 of 30 cross; 2 failing leads (1 critical)
  were answered in a sibling folder the solver was forbidden to open.
- **H2 (facts lost through helpers):** the harness shows it too. B r1's grader copied a helper's half-right claim.
- **H6 (checkers sample the apps):** consistent. 18 of 29 failing leads are app or Wiom Hub surfaces, and the
  grader of B r1 summed it up: "every critical and major lead is a fact about what an app shows or offers … the
  server-side lifecycles held up well" (B r1 grade, last paragraph).
- **H7 (scouts read excerpts):** B-r1-P2-4 and B-r2-P1-L1 trace to files the booking scout opened
  (`PartnerDelayedService`, `BookingWorkflowStateService`, digest `af72619f4ae0d57d1` 15:54–15:55).
- **New: the orchestrator's mix line is an uncontrolled input.** It encodes the orchestrator's knowledge of the
  folder, steers rounds to known holes and seeds false premises.
- **New: the test is not neutral.** Grader leads become folder text without a second reading.

### Provisional root-cause tags for the 29 critical and major leads (harness view)

Tagged from whether any agent before the round opened the code behind the lead (grep of the folder's scout, author,
helper and checker digests, with timestamps against the round's start). "R" here means someone read it and it did
not reach the folder correctly; the folder analysts can split R from A.

| Tag | Count | Leads |
|---|---|---|
| E | 7 | S-r1-P3-L1, R-r2-P2-1, R-r3-P1-1, R-r3-P2-1, R-r3-P3-2, B-r1-P1-1, B-r3-P1-1 |
| R | 12 | S-r1-P1-L1, S-r2-P1-1, R-r1-P1-L1, R-r2-P1-1, R-r2-P1-2, R-r2-P3-1, B-r1-P2-1, B-r1-P2-2, B-r1-P2-3, B-r1-P2-4, B-r2-P2-L2, B-r2-P1-L1 |
| U | 5 | S-r1-P1-L2, S-r2-P3-1, R-r1-P2-L1, R-r3-P3-1, B-r3-P2-1 |
| S | 2 | B-r2-P2-L1, B-r3-P3-1 |
| F | 1 | B-r4-P2-1 (from a grader's wrong claim) |
| T | 2 | S-r3-P1-1 (UNKNOWN in folder; inference), B-r4-P1-1 (false premise; design unchanged) |
| A | 0 | — |

---

## 8. Candidate changes

### Rubric (`RUBRIC.md`)

1. **Critical = hazard only** (trust, permission, money, corrupted record). Remove "misled the design on a fact that
   matters"; that is major. Evidence: §2.3, six leads split three and three.
2. **Major needs a stated counterfactual:** "with the fact, the recommendation would be …". Same option, partly built
   or cheaper: minor, marked "precedent missed". Evidence: S-r1-P3-L1, B-r1-P2-4, B-r4-P1-1 (grader: design survives).
3. **Honour UNKNOWN unless the code proves the contrary.** An inference is not a lead. Evidence: S-r3-P1-1.
4. **Seam rule:** a fact that belongs to a sibling's workflow and that the sibling folder holds is a router-row lead
   (minor) for this folder, not a major. Evidence: B-r2-P2-L1, B-r3-P3-1, R-r3-P1-1.
5. **Pass on two rounds, with regression problems:** each round re-asks one or two earlier failing problems; pass
   needs those clean and no critical across two consecutive rounds. Replace the stop rule's "no fewer majors" with
   "failing leads come only from new surfaces for two rounds" → hand back to the author for an inventory pass.
   Evidence: §3, netbox alternation, recharge stopped on new surfaces.
6. **Remove the Q1/Q2/Q4/Q10 scores**, or keep one line. They decide nothing (rubric: "doesn't decide the pass").

### Problem author prompt and the orchestrator's mix

7. **Mix names actor and situation only**, never a screen, tool, symptom or feature; the orchestrator must not use
   what it knows about the folder's issues. Evidence: S-r3-P2 and B-r4-P1 false premises (§1.2).
8. **One fear per problem**, and any tool named must appear in the global files or the profile. Evidence: §6.

### Solver prompt

9. **Allow sibling folders through the hand-off table** (read the sibling's core router and the step it names).
   Evidence: §5, H5.
10. **Drop the blanket global-file reading**, or name the two or three files each question needs. Solvers spent about
    half their reads on global files that the grader does not grade.

### Grader prompt

11. **Cross-service claims need both sides read:** producer and consumer cited, or the claim is marked "one side
    read". Evidence: B-r2-P3-L1 → B-r4-P2-1.
12. **No helper relay without a code citation the grader re-opens.** Evidence: B-r1-P2-5 from helper
    `a36c754e1760cc05a`.
13. **Earlier-round confirmations carry the condition checked** (state, group); a fact confirmed under one condition
    is not "Right" in general. Evidence: B r1 fact row "TAS … stores it".
14. **Don't hunt for a screen to match a false premise.** If the problem's premise is false, say so and grade the
    rest. Evidence: B-r4-P1-1.

### Fix pass (author-fix prompt; not this analyst's subject, but the harness depends on it)

15. **Every grader code claim is re-read in code by the fixer before it enters the folder**, both sides of any message
    boundary. Evidence: commit `341915f`, step 5 line 77.
16. **Negative statements about app surfaces need the screens searched listed in the builder notes**, or are written as
    UNKNOWN. Evidence: §3.1, five refuted negatives.

### What to remove

- The per-problem scores table (item 6).
- The orchestrator-authored symptoms in the mix (item 7).
- The single-round pass (item 5).
- The solver's open read of all global files (item 10).
