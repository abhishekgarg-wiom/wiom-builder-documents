# Diagnosis: recharge-to-isp-renewal

Analyst report, 2026-10-09. Run diagnosed: `RUN` = `context/_maintainer/runs/2026-10-08-three-workflows`. Digests:
`DX/digests/<id>.md`. Author `a1208877676625f71` (Opus, 9 passes, max context 863k). Scout `aa302b5c015629d8d`.
Checker `a964a6fe68d5c0195` with helpers `a282c9aeab4b822a1`, `aba3525bb4e69b4e7`, `abf3b14417478afc1`. Author
helpers that ran: `ae0c8efd43b64fa29` (customer backend), `a1d6dc9cf5eb4058d` (customer app), `a7d09bc976094c326`
(CSP-side access chain). Times are the digests' timestamps; "line N" means the digest's line number.

**The finding nobody expected.** Five of the author's eight helpers never ran. Each spawn at 16:16–16:19 returned
"Concurrent subagent limit reached. You can run 20 subagents at once. Do not retry." (raw transcript
`agent-a1208877676625f71.jsonl`, records 85–88 and 167). The refused slices were: Renewal Validator and payout; TAS
ISP renewal tasks and automation (tried twice); CSP app ISP renewal UI; Wiom Hub, payments, offers and messages. The
customer-backend helper's own two helpers were refused the same way (`ae0c8efd43b64fa29`, 16:18). The author covered
the four refused slices itself in about ten minutes of grep-filtered reads (digest lines 54–177, 16:17–16:27), and
its first reply never said the helpers had failed (first SubagentHandback, 16:55). The orchestrator never learned
it (`RUN.md` has no mention). **11 of the 19 critical and major leads sit in those four refused slices.**

## 1. Lead table

Sources: C = checker (`RUN/leads/recharge-to-isp-renewal-checker.md`, lead number); R1–R3 = round grades
(`RUN/rounds/recharge-to-isp-renewal/rN-grade.md`, lead id); XF = cross-folder (`RUN/leads/cross-folder-checker.md`).
"Refused slice" means the slice whose helper the concurrency limit refused.

| Lead id (source-number) | Severity | The claim in one line | Surface | Primary tag | Secondary tag | Evidence | Would the skill as it now stands (S1–S11) have prevented it? |
|---|---|---|---|---|---|---|---|
| C-1 | critical | Each payout credit forgives the CSP's correction debt and still pays in full; the folder said "less correction balance" | server | U | — | Author read the handler itself: `a1208877676625f71` 16:18 line 65 (`sed -n 55,200p CompensationEventProcessingServiceImpl.java`, which shows `netAmount = baseAmount - deduction`) and wrote "rate less correction balance" without following `netAmount` to the ledger write (`:121,177`). Refused slice (Renewal Validator and payout). | No. The author opened the code (S6 is met); the error is a misreading of an unused variable. |
| C-2 | major | Exit and enforcement never suppress ISP renewal tasks: TAS's cache and suppress flag are fed only by subscriptions in an unregistered block | server | U | — | Author read TAS registry config itself, 16:19 lines 79–88 (`application.yml` 700–770, `RegistryAutoRegistrar`), and flagged the same block as unregistered for CANCELLED, but did not see that the exit and enforcement handlers sit in it. Refused slice (TAS, refused twice). | No. |
| C-3 | major | Customer expiry never dissolves a reactive obligation (the expiry handler acts only on CAEO_STATE_ENABLED) | server | U | R | Helper `a7d09bc976094c326` reply, T2 row: "ENABLED → BLOCKED … state ENABLED … OPEN obligation DISSOLVED". The author generalised it to the reactive case. It never opened `csp-customer-access-service` handlers before writing (only a config grep, 16:17 line 61; first handler read 17:07 line 259, in fix pass 1). | Partly. S6 would make the author open the T2 lines; whether it then sees the reactive case is a reading question. |
| C-4 | major | The first plan's confirmation is dropped by default (plan sent at the speed-test step, access record made at the Handshake), not an occasional race | seam (booking-to-install) | S | E | Scout flagged it as "unsettled" (`RUN/scout-recharge-to-isp-renewal.md` §7). The install step order is in TAS install code (`InstallStepName.java`, `BookingInstallationEventBridge.java`), which no author-side digest line opens; the booking folder confirmed it (ISS-BOOKING-54; orchestrator note, pass 6, 17:32). | No. Cross-folder alignment came after the fact. |
| C-5 | major | The claim window is fixed when TAS creates the task; a late claim writes a past window and the connection re-pauses | server | U | — | Author read TAS `InboundEventProcessingServiceImpl.java` 60–607 (16:19 line 78, covers `:160-173`) and the Renewal Validator service in full (16:17 line 55). It did not join the three systems' clocks. Refused slice (TAS; Renewal Validator). | No. |
| C-6 | major | The CSP gateway exposes the sweep and expiry-poll triggers with no token | server | A | T | Known: helper `a7d09bc976094c326` reply: "The gateway's `/customer-recharge/trigger-expiry-poll` needs no token at all". Author read the gateway recharge controllers itself (16:18 line 68). The folder still said "any caller inside the network". The checker itself notes "the money effect is small". | No. |
| C-7 | major | Core §7 states the ₹300 install payout as fact; Compensation's base rate has no code default | server (money) | A | — | Steps 1 and 8 already said "base rate (prod UNKNOWN)"; the core kept the scout's "install payout ₹300 or ₹750" (`RUN/scout-…md` §5). One fact, two homes, one wrong. | No. Nothing checks that a value marked UNKNOWN in one file is not stated as fact in another. |
| R1-P2-L1 | critical | The mark-done dialog can't be dismissed, its only button ("Recharge Now" / "Check Other Tasks") sends the claim, and a successful claim shows nothing | CSP app | E | — | Author's only read of the dialog: 16:20 line 100, `sed -n 230,470p RechargeCustomerListScreen.kt \| grep -n "WiomLabels\|text =…"`, which returned label lines only; `onDismissRequest` and the CTA handler (`:405-480`) never shown. Refused slice (CSP app UI). Checker helper `aba3525bb4e69b4e7` checked the copy ("Did you recharge N connections?") and passed it. | Yes. S9 names this exact case (dialog dismissal, every button's handler). |
| R1-P1-L1 | major | Payment history shows every recharge's bill period, queued plans included, and a projected period for a payment that made no plan | customer app + server | E | F | `CustomerPlanHistoryService.java` first opened in fix pass 2 (17:30 line 344). Checker lead 19 (minor) had flagged the absolute "no screen showing the plan…"; fix pass 1 rewrote it to "Outside payment history (past bill periods)…" (commit `fa22123`), a new wrong qualifier. | Partly. S9 covers status screens but does not say to trace a displayed date to its server source. |
| R2-P2-1 | critical | A portal run with no matching portal family is recorded SUCCESS (RENEWAL_SKIPPED_DUE_TO_ERROR); the CSP collects and is paid for nothing | server | E | — | Author only counted `ExecutionStatus` values (16:22 line 124); `executeDiscoveryFlow` first read in fix pass 3 (17:52 line 397). Refused slice (TAS and automation). Checker helper `abf3b14417478afc1` read only `RenewalOrchestrationService.java:588-600` and the checker passed "renewal not required → SUCCESS". | No. Nothing in S1–S11 targets server outcome sub-statuses; this contradicts the new SKILL.md note that "server behaviour held up in every round". |
| R2-P1-1 | major | Login, account and portal failures land on the "technical issue, please wait" screen; the folder says the CSP fixes the login and runs again | CSP app | U | F | Author read the exact mapping at 16:21 (line 109, `RechargeAutomationInProgressScreen.kt` 170–200: `when (detail?.errorSubStatus) … else -> ERROR_SYSTEM`) and still wrote "login failed → … the CSP fixes it and runs again". Fix pass 2 re-read this screen (17:30 lines 339–343) and recorded the technical-issue promise, but left step 7's branch. Refused slice (CSP app UI). | Partly. S9's instruction was already in fix pass 2's prompt and did not catch it. |
| R2-P1-2 | major | A FAILED row can't be re-run; "Change portal" loops back to the same error | CSP app | E | F | `LaunchedEffect(connectionId)` (`:146-170`) and the list's FAILED branch were not read before fix pass 3 (16:21 read was lines 170–200 and 385–410). Fix pass 2 was told to "re-read each CSP app action row against the app code" (`RUN/prompts/fix2-…md`) and took about two minutes. Refused slice (CSP app UI). | Partly. Same instruction as fix pass 2, which missed it. |
| R2-P3-1 | major | The customer app's AutoPay screen shows "Active" and an "Automatic payment date" that don't reflect whether a debit will run | customer app | A | F | Known: helper `a1d6dc9cf5eb4058d` reply: "`isAutoPayActive` … Next payment date and a 'Stop autopay' link (`AutoPayScreen.kt:350,424-432`)". The helper's headline said "the app has no screen showing the plan's expiry date", and the author wrote that absolute. The same sentence produced checker lead 19, R1-P1-L1 and this lead; each fix added only the named exception (commits `f2c51df` → `fa22123` → `e99e7e7`). | Partly. S6 does not help (the author had the reply); nothing tells a fix pass to re-derive an absolute. |
| R3-P3-1 | critical | Wiom Hub's "ISP Recharge History" panel shows each task's claim window as "ISP Recharge Date / ISP Expiry Date" and the payout-claim field as "Status" | Wiom Hub | E | — | Author's only initial read: 16:23 line 134, grep of `PlanAndBilling.tsx` for refund/api/plan, which showed just the `fetchIspRechargeHistory` import. Column mapping (`:277-316`, `:1096-1200`) first read in fix pass 4 (18:17 line 450). Refused slice (Wiom Hub). Scout's grep (15:58 line 156) looked for buttons only. | Partly. S9 asks for Wiom Hub screens "for each message an actor sees"; a mislabelled column is not a message. |
| R3-P1-1 | major | The CSP app wallet's "Recharge" filter lists every paid ISP renewal per connection; only Owner and Manager Plus can open it | CSP app | E | S | Wallet first opened in fix pass 4 (18:18 line 459). Refused slice (CSP app UI). Checker helper `aba3525bb4e69b4e7` found "the wallet menu is Owner / Manager Plus" (digest line 118); the checker's leads file dropped it. Grader notes the wallet belongs to earnings. | Partly. S10's router row ("what can I see of my own past work") points a solver at it but does not make the author read it. |
| R3-P2-1 | major | Every first plan sends a ₹0 `PAYMENT_SUCCESS` text; most booking groups get "first recharge days"; many first plans were bought with the booking payment | server (customer messages; booking seam) | U | F | Scout told the author the first plan "uses the same path as every customer recharge" (§1 item 0). Step 1's own table lists booking-plan groups, yet the step framed every first plan as free extra internet days (the run's term ruling defined that term). Round 1 lead P1-L2 found the per-slice text; fix pass 2 recorded it for step 2 only. Refused slice (messages). | No. |
| R3-P3-2 | major | Wiom Hub's Network Diagnostics tab shows daily data use per connection: service evidence the folder treated as unknowable | Wiom Hub | E | S | `NetworkDiagnostics.tsx` first opened in fix pass 4 (18:17 line 452). Refused slice (Wiom Hub). The evidence borders the service workflow. | No. Not a promise or message, so S9 does not reach it. |
| XF-R1 | major | Step 1 action 6 says the first plan opens Customer access, contradicting the step's own exit | server | F | — | Pass 6 (17:32 lines 371–378) rewrote step 1's exit, diagram and race branch for ISS-RECHARGE-12 and left action 6. | No. |
| XF-R2 | major | The folder names the "legacy task service" where the code sends to the tickets service, which the other folders call the "legacy system" | seam | S | T | Cross-folder naming. The design-relevant part (the close writes RECOVERED, which releases nothing) is one clause; the rest is naming. | No. S11 aligns issue ids, not system names. |

## 2. Root-cause counts

19 critical and major leads (4 critical, 15 major).

**By primary tag**

| Tag | Count | Leads |
|---|---|---|
| E exploration | 7 | R1-P2-L1, R1-P1-L1, R2-P2-1, R2-P1-2, R3-P3-1, R3-P1-1, R3-P3-2 |
| U understanding | 6 | C-1, C-2, C-3, C-5, R2-P1-1, R3-P2-1 |
| A authoring | 3 | C-6, C-7, R2-P3-1 |
| S seam or scope | 2 | C-4, XF-R2 |
| F fix pass | 1 | XF-R1 |
| R relay | 0 | — |
| T test calibration | 0 | — |

Secondary tags: F 5 (R1-P1-L1, R2-P1-1, R2-P1-2, R2-P3-1, R3-P2-1), S 2 (R3-P1-1, R3-P3-2), T 2 (C-6, XF-R2),
R 1 (C-3), E 1 (C-4). Counting both, **fix passes touched 6 of 19 leads**: one created a contradiction, five left a
wrong fact standing beside a patched one.

**By source**

| Source | Critical | Major | Tags (primary) | Surfaces |
|---|---|---|---|---|
| Checker | 1 | 6 | U 4, A 2, S 1 | all server or seam |
| Round 1 | 1 | 1 | E 2 | CSP app, customer app + server |
| Round 2 | 1 | 3 | E 2, U 1, A 1 | server (1), CSP app (2), customer app (1) |
| Round 3 | 1 | 3 | E 3, U 1 | Wiom Hub (2), CSP app (1), server messages (1) |
| Cross-folder | 0 | 2 | F 1, S 1 | server, seam |

**By surface:** server 9 (C-1, 2, 3, 5, 6, 7, R2-P2-1, R3-P2-1, XF-R1); CSP app 4; customer app 2; Wiom Hub 2;
seam 2. The checker found only server and seam leads; 8 of the 10 test-round leads were app or Wiom Hub surfaces.

**By whether the helper for that slice ran:** 11 of 19 leads (C-1, C-2, C-5, R1-P2-L1, R2-P2-1, R2-P1-1, R2-P1-2,
R3-P1-1, R3-P2-1, R3-P3-1, R3-P3-2) sit in the four slices whose helpers the concurrency limit refused. 4 sit in
slices whose helper ran (C-3, C-6, R1-P1-L1, R2-P3-1). 4 are seam, scout or fix-pass leads (C-4, C-7, XF-R1, XF-R2).
All four critical leads (C-1, R1-P2-L1, R2-P2-1, R3-P3-1) are in refused slices.

## 3. Scouting

The scout (`aa302b5c015629d8d`, Explore type, 150 tool calls: 148 Bash and 1 Read, max context 355k) produced
`RUN/scout-recharge-to-isp-renewal.md`. Its reads were grep-filtered excerpts (for example 15:58 line 156, a grep of
`PlanAndBilling.tsx` for buttons, refund and activate).

What it told the author that held up: the eight steps; that the first plan goes through the same path as every
customer recharge (§1 item 0); every stored status field and its values (§2; the checker confirmed all of them); the
claim, automation and confirmation chain (§4); ten defect leads (§7), most of which became Critical issues the
checker confirmed (ISS-RECHARGE-01 to 09); the "install confirmation can arrive before the access record exists"
question (§7, unsettled).

What was wrong or thin, and the cost:
- **One wrong money fact:** "install payout ₹300 or ₹750" (§5). It reached core §7 and became C-7.
- **The race framed as "unsettled"** (§7) let the author write it as a rare race; C-4.
- **Interfaces listed by name, not inventoried.** §3 lists "customer plan and billing with refund by transaction" for
  Wiom Hub (no ISP Recharge History panel, no Network Diagnostics tab), "connection-list batch claim dialog" for the
  CSP app (no word on how it behaves), and no CSP wallet. Those omissions became R3-P3-1, R3-P3-2, R3-P1-1 and
  R1-P2-L1. The scout also listed "history from the drawer", a mock screen nothing reaches (round 3 minor).
- **Execution sub-statuses listed as a count** ("`execution_sub_status` (29 values)", §2), with no meaning per value.
  The SUCCESS sub-status that pays for nothing (R2-P2-1) hid in that count.

Net: the scout's server facts were right and saved work; its interface list was a set of names the author treated as
coverage. H7's "excerpts produced wrong facts" applies to one fact; the larger cost was omission.

## 4. Authoring

**Split of work.** At 16:15–16:19 the author planned eight helper slices with careful prompts (every stored status
field, every value and writer, prod config for "nothing calls it", defects with severity; digest lines 32–50). Three
ran: customer backend (`ae0c8efd43b64fa29`), customer app (`a1d6dc9cf5eb4058d`), CSP-side access chain
(`a7d09bc976094c326`). Five were refused by the 20-agent limit; the author retried TAS once (16:19 line 75), was
refused again, and then read those slices itself: Renewal Validator and Compensation (lines 54–66), gateway (67–71),
TAS (72–93), CSP app (94–109, 162–171), recharge automation (110–124, 176–177), Wiom Hub (128–137), payments and
offers (138–144), attention framework (145–149). That is about ten minutes for five slices, mostly `grep -n` over a
`sed` range. The reads that show only label lines (line 100) or only imports (line 134) are where R1-P2-L1 and
R3-P3-1 came from. The customer-backend helper, whose own two helpers were also refused, instead read whole files in
blocks (`cat -n InternetPlanProcessor.java | sed -n 1,420p`, `ae0c8efd43b64fa29` line 40); its facts held in every
round.

**Did it open the code behind helper claims?** Not for the CSP-side access chain: the Customer access lifecycle
(the largest) was written from `notes-C-caeo.md` (16:29 line 180), a summary of helper `a7d09bc976094c326`; no
author line opens the access service's handlers before the first draft. That is how C-3 happened. For the customer
app it wrote from `notes-B-customer-app.md` (16:27 line 178) and took the helper's headline absolute over the
helper's own body (R2-P3-1).

**Writing order and speed.** Issues register first (16:32), then lifecycles (16:39, 44,672 characters in one Write),
terminology (16:41), actions (16:43), steps 1–8 (16:45–16:49, about one minute each), core last (16:51), sources and
builder notes (16:53–16:54). Seventeen files in 23 minutes. The core, written last, did not pick up the steps' "base
rate, prod UNKNOWN" (C-7).

**Context growth.** 45k at start; 513k when it began writing (16:31); 710k at the end of the first draft; 675k at fix
pass 1 (17:07), 727k at fix pass 2 (17:29), 775k at fix pass 3 (17:52), 813k at fix pass 4 (18:17), 863k at the
cross-folder pass (19:19). It never compacted.

**Did quality fall in later passes?** Fix passes were fast: about 4, 2, 3, 4 and 1 minutes. Each fixed what its lead
named, with a code read (every critical lead was fixed correctly). But:
- The same absolute sentence in `01-actions.md` ("no screen showing the plan…; the only plan state it draws is the
  chat banner") came back three times: checker lead 19 (minor), R1-P1-L1 (major), R2-P3-1 (major). Each fix added
  the one exception the lead named and kept the absolute (commits `f2c51df`, `fa22123`, `e99e7e7`, `f24f0a6`).
- Pass 6 (17:32) rewrote step 1's exit and diagram and left action 6 saying the opposite (XF-R1).
- Fix pass 2 was told to re-read every CSP app action row; it took about two minutes (17:29–17:31), noticed the
  technical-issue screen's promise, and missed the failure-reason mapping in step 7 and the dead FAILED row
  (R2-P1-1, R2-P1-2). It had read that mapping at 16:21.
- Fix pass 3's sweep of "every action row … every outcome screen per failure reason" took three minutes
  (17:52–17:55). Fix pass 4's "wider sweep" took four (18:17–18:21) and did find three screens (Hub CSP pending tab,
  Plan & Status fields, Customer Chat tab).

I cannot separate "large context" from "the fix prompt's per-lead framing" as the cause: there is no fresh-author
fix pass on this folder to compare with. What the evidence does show is that a resumed author answered a sweep
instruction with a few minutes of greps.

## 5. Checking and fixing

**What the checker read.** `a964a6fe68d5c0195` (Opus, 93 tool calls) read the folder and the server deeply itself
and gave three Explore helpers claim lists taken from the folder: customer backend (`a282c9aeab4b822a1`), apps
(`aba3525bb4e69b4e7`), verification, Compensation and automation (`abf3b14417478afc1`). Its seven critical and
major leads are all server or seam. Its four app leads (18–21) are all minor. Because helpers verified the folder's
claims ("For EACH claim answer TRUE / FALSE / PARTLY", digest lines 37–41), they could not find a screen the folder
never named: the Hub panel, the Network Diagnostics tab, the wallet, the discovery bypass. Two signals were lost on
the way: its app helper reported "the wallet menu is Owner / Manager Plus" (`aba3525bb4e69b4e7` line 118), which the
leads file does not carry (it became R3-P1-1); and it rated the "no screen shows the plan" absolute minor (lead 19,
"scope the absolute"), which round 1 rated major.

**How the fix prompts relayed leads.** Each fix prompt (`RUN/prompts/fixN-recharge-to-isp-renewal.md`) summarised
every critical and major lead faithfully, with the code location and "orchestrator confirmed" where it checked, and
said "for each lead: read the cited code yourself … fix … in the fact's one home". The relay was accurate; no lead
was distorted. The framing is per lead, so the author fixed per lead. Fix passes 2–4 added sweeps of growing width.

**Re-derive or patch?** Each fix opened the cited code (every fix pass starts with code reads: lines 259–263, 338–344,
397–409, 450–467) and then patched text by exact string replacement (`python3 … assert a in t … t.replace`). The
patch matched the lead's quoted sentence; restatements elsewhere were not searched for the same claim (XF-R1) and
the claim behind a sentence was not re-derived (the absolute that came back three times).

**Leads that came back:** the customer app absolute (three times, above); the per-slice payment-success text (round 1
minor P1-L2, fixed for step 2 only, back as part of R3-P2-1 for the first plan); the technical-issue screen (fix pass
2 noted it, round 2 still found the step 7 branch wrong).

## 6. Hypotheses

| # | Verdict | Evidence |
|---|---|---|
| H1 app surfaces under-explored; a mechanical inventory would close it | **Confirmed, with a cause the hypothesis doesn't name.** 8 of 10 round leads and 6 of 7 E leads are app or Hub surfaces never opened before a round found them. The scope was not too wide by design: the author planned a CSP app slice and a Hub slice, and the concurrency limit refused both. An inventory would have shown the gap even so. | §1 rows R1-P2-L1, R2-P1-2, R3-P1-1, R3-P3-1, R3-P3-2; refused spawns, transcript records 85–88 |
| H2 facts lost through helpers | **Mostly rejected.** Only 1 lead is relay-tagged (C-3, secondary) and 1 is a fact a helper gave and the author dropped (R2-P3-1). The bigger loss is helpers that **never ran** (11 leads) and a failure nobody reported. | §2 by-slice count; first SubagentHandback 16:55 |
| H3 resumed authors degrade as context grows | **Partly confirmed, cause not isolated.** Fix passes at 675k–863k were 1–4 minutes long, patched the quoted sentence, and left restatements (XF-R1) and absolutes (three returns). But the first draft, at 513k–710k, was written equally fast, and every critical fix was right. | §4 context and pass timings |
| H4 the test can't converge; "major" too strict | **Half confirmed.** Each round opened new surfaces (customer, CSP, Technician; automation, Finance, autopay; Admin, install messages, Ops), so majors went 1 → 3 → 3. But no lead is T-primary: every major changed the solver's recommended option (for example R3-P1-1 turned "build a closed-work view" into "extend the wallet ledger"). The test failed to converge because coverage was incomplete, not because grading was strict. | `rN-grade.md` "why it changes the design" columns |
| H5 problems cross seams; solvers read one folder | **Weak.** All three solvers read only this folder (`a5d08e01bcb15b371`, `ac3245cbe6d6a5be2`, `a06b526839d8b35c1`). Graders handled the netbox seam well (round 1 P3 "Out of scope"). Two round leads carry a seam secondary (wallet: earnings; usage evidence: service), and the grader counted the wallet against this folder because the folder named it as the actor's interface. | r1-grade P3; r3-grade P1-1 attribution note |
| H6 checkers check the server deeply, sample the apps | **Confirmed, and sharper:** the checker verifies the folder's claims, so it cannot find an omitted surface. All 7 of its critical and major leads are server; its app helper checked copy, not handlers; and it dropped the wallet fact its helper found. | §5; checker helper prompts, digest lines 37–41 |
| H7 scout excerpts produced wrong facts | **Weak.** One wrong fact (₹300 → C-7). The scout's cost was omission: an interface list of names, and 29 sub-statuses as a count. | §3 |

**New mechanisms**
1. **Silent spawn failure.** A refused helper returns an error the author reads as "do the work yourself, quickly".
   Nobody counts concurrent agents across the run: three authors × eight helpers plus their helpers' helpers plus
   checkers exceeded 20 within minutes of the parallel launch.
2. **Grep-filtered reads as verification.** `sed -n A,Bp file | grep -n "text ="` shows labels and hides handlers;
   `grep "api\|refund"` shows an import and hides a panel. Every E-tagged app lead traces to a read of this shape.
   Whole-method reads (`cat -n … | sed -n 1,420p`) by the customer-backend helper produced facts that held.
3. **The absolute that survives fixes.** A sentence of the form "X is the only …" invites a fix that adds the named
   exception. Three leads in three passes came from one sentence.
4. **Server outcome sub-statuses go unread.** R2-P2-1 is a server Critical defect (money paid for nothing) missed by
   the scout, the author, the checker and its helper; all four listed or counted the outcome values and none read
   what each SUCCESS sub-status means. It contradicts the new SKILL.md note that server behaviour held up.

## 7. What worked

- **Stored status fields, enumerated with every value and writer.** The author's helper prompts demanded it, and the
  checker found every state list right ("Checked and found right", States). No lifecycle state was ever wrong.
- **The customer-backend helper's whole-file reads.** Round 1 checked 14 of its facts on P1 and P3 and found them
  right (r1-grade, P1 and P3 fact tables).
- **Defect hunting for Critical issues.** All 12 first-draft Critical issues were confirmed by the checker; the
  scout's §7 leads seeded most of them.
- **Fixes that opened the cited code first.** Every critical lead was fixed correctly on the first try (fix pass
  replies, lines 293–310, 351–366, 423–443, 482–499), and no fix introduced a wrong server fact.
- **Orchestrator confirmation of each critical lead before relaying it** (`fixN` prompts, "orchestrator confirmed").
  No fix pass had to argue with a wrong lead.
- **Netbox alignment.** Shared lifecycles matched netbox-recovery from the first draft (checker item 12).

## 8. Candidate skill changes

1. **Count agents across the run, and make a refused spawn a stop, not a shortcut.** Orchestrator: budget concurrent
   agents including authors' helpers and their helpers (the limit is 20). Author prompt: "If a helper spawn fails,
   do not absorb its slice in a quick pass. Say so in your reply, name the slice, and either read it fully yourself
   or ask the orchestrator to relaunch it." Ties to the 11 refused-slice rows: C-1, C-2, C-5, R1-P2-L1, R2-P2-1,
   R2-P1-1, R2-P1-2, R3-P1-1, R3-P2-1, R3-P3-1, R3-P3-2.
2. **A mechanical surface inventory before authoring, used by the author and the checker.** A script or scout step
   lists every navigation route, screen and label file in each app, and every Wiom Hub route and customer- or
   CSP-detail tab, that calls an endpoint or reads a record of this workflow. `01-actions.md` must cover each entry
   or mark it out of scope; the checker checks the inventory, not only the folder's claims. Rows: R1-P2-L1,
   R1-P1-L1, R2-P1-1, R2-P1-2, R2-P3-1, R3-P1-1, R3-P3-1, R3-P3-2. Change the scout's output for interfaces from
   names to this inventory.
3. **"Grep finds; it doesn't verify."** Author and checker prompts: a claim about what code does (a handler, a
   dialog, a column mapping, a computed amount) needs the whole method or component read, and a computed value
   followed to where it is written or shown. Rows: C-1 (`netAmount` never used), C-5, R1-P2-L1, R3-P3-1.
4. **Read every value of an outcome's sub-status for money effect.** For each outcome status a claim or payout reads
   (SUCCESS, FAILED…), list each sub-status and what it pays. Row: R2-P2-1. This is the one server rule the run
   still needs; S9 is app-only.
5. **Fix passes re-derive the claim, not the sentence.** Fix prompt: "For each lead, state the claim the folder
   makes, re-derive it from code, then grep the whole folder for every sentence carrying that claim and fix them
   all. Rewrite any absolute ('only', 'no screen', 'never') as a scoped statement with its evidence." Prefer a fresh
   author working from the files for a fix pass that comes with a sweep. Rows: R1-P1-L1, R2-P1-1, R2-P1-2, R2-P3-1,
   R3-P2-1, XF-R1.
6. **Checker: carry every surface fact its helpers find, and never rate an absolute about what an actor can see as
   minor.** Rows: R3-P1-1 (wallet gating dropped), R1-P1-L1 (lead 19 minor, then major).
7. **One home for money values marked UNKNOWN.** Lint or checklist: a value marked UNKNOWN in any file must not
   appear as a figure elsewhere. Row: C-7.

**Relax or remove**
- **Sweeps appended to a resumed author's fix prompt** (fix passes 2–4). They took 2–4 minutes each and the next
  round still found the same kind of miss. Replace with change 2's inventory, checked by a fresh agent.
- **S6 ("open the code yourself") as the main guard against wrong facts.** On this folder it would have prevented at
  most one lead (C-3). Keep it, but it is not where the errors were; do not spend more prompt words on it.
- **The checker's claim-list helpers.** They verified 25 claims and found no omitted surface. Give them the
  inventory instead of the folder's claims, or drop them and let the Opus checker read the apps itself.

**Agent type, model or role**
- The scout should stay an Explore agent for server leads, but the interface inventory should be a script, not an
  Explore agent's prose.
- Keep Opus for the author and the checker. Give app and Wiom Hub surfaces their own author pass (or their own
  checker) working from the inventory, since 8 of 19 leads were there, 6 of them in slices whose helpers never ran.
