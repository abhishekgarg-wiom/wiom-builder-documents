# Diagnosis: service-task-to-resolution (the folder that passed)

Analyst report, 2026-10-09. Read only. Status: COMPLETE.

`RUN` = `context/_maintainer/runs/2026-10-08-three-workflows`. Agent ids come from `DX/agents.tsv`. Digest times are
UTC (`10-08 HH:MM`), as in `DX/digests/<id>.md`. Folder commits: draft `060a1d3`, fix 1 `44b6f34`, fix 2 `a543a8d`,
fix 3 `662686c`, fix 4 `7c386b1`, cross-folder `28d2c69`. Code paths are relative to the snapshot `src/`.

Agents: scout `a83e3bb1df8084492`; author `a52850d64e6efbf62` (19 passes, 197 tool calls, 733k max context);
author's helpers `a6e540d0f9cbf6042` (customer side), `a24aae0f11d99fe99` (tickets, IVR, Kapture, Wiom Hub),
`a282916f90c70d5ab` (CSP app, Technician app, gateway), `a06b5753060c2c86a` (TAS, Quality OS, Compensation OS),
`a064009942919be3a` (Asset Custody swap), and later `a68c295acc9268f57`, `a1e06cc14b18e8446` (app promise sweeps);
helpers' own helpers `a5292f939058e2b1a`, `acbb3505d5ea34dd9`, `a18e302d8f10ea2d9`, `a0431cfa9aa976827`,
`a77f6d0765a191b8d`; checker `acfd5efd922c05a7e`; graders `acf12e3d4ac58905b` (round 1), `ad77d238a51b91373`
(round 2), `ae8aeae4fda22e2eb` (round 3); cross-folder checker `a20ec7508c519e581`.

## 1. Lead table

Every critical and major lead: checker 1 critical and 3 major; round 1, 3 major; round 2, 1 critical and 1 major;
round 3, 1 major; cross-folder, 3 major for this folder. 13 leads.

"Prevented now?" judges the current skill files (S1–S11: `SKILL.md`, `TEMPLATE.md`, `prompts/author.md`,
`prompts/checker.md`).

| Lead id | Severity | The claim in one line | Surface | Primary | Secondary | Evidence | Prevented now? |
|---|---|---|---|---|---|---|---|
| CK-1 | critical | A swap that fails after PROVISIONAL leaves custody contradicting the network: pickup raised for the old Netbox the CSP holds, the new one stays in stock | server | A | U | Helper `a064009942919be3a` reply §2–§3: "A FAILED after PROVISIONAL does not call Remote to reverse the mapping (`markFailed`, :420-437)", "No custody change happens at PROVISIONAL", deactivation then moves custody on the old device. Draft `060a1d3` mentions the non-reversal only in passing (02-lifecycles; step 6 §7 lists "whether the remote router service reverses a mapping" as unknown); register rated the cause High inside ISS-21 | No. Nothing asks the author to follow a known defect onto the other records it touches |
| CK-2 | major | Platform takeover by hand-off is unreachable at code defaults; the folder drew it as a live branch | server | U | R (scout) | Author read `EscalationServiceImpl.java` 40–523 and `ComplaintServiceImpl.java` 330–620 itself (`a52850d64e6efbf62` 10-08 16:17). Scout note §1.6 already said "hand-off exhaustion → PLATFORM task"; the author repeated it (draft 02-lifecycles row "At the hand-off limit: the executor becomes the platform") | No |
| CK-3 | major | No server refuses Resolve during a swap; the only server lock sits on a route nothing calls; the real lock is the apps' button swap | server, CSP app, Technician app | U | — | Author read `ComplaintTaskServiceImpl.java` 50–300 (16:18) and itself recorded that route as having no caller (draft `sources.md:49`), yet cited `ComplaintTaskServiceImpl.java:102-109` as the lock (draft `sources.md:62`). App helper `a282916f90c70d5ab` reported the client-side swap of the button ("Continue NetBox swap", `RestoreDrilldownContent.kt:486-494`) | No. A server reasoning error: a guard on a dead route was read as live |
| CK-4 | major | The customer's rating is a third quality input (M4), so a service task moves the verdict and bonus eligibility through it | server (customer-java → gateway → Quality OS) | R | A | Helper `a06b5753060c2c86a` reply §5: "Resolution timeliness and long-open complaints are 2 of the 4 composite metrics" (the other two unnamed); the author copied "two of four". Helper `a6e540d0f9cbf6042` reply §6 had the rating forward to Quality OS; it reached 01-actions only. The author first opened csp-quality-service in fix pass 1 (16:58) | Likely yes ("Open the code yourself": the cited `DailyMetricSnapshotServiceImpl.java:123-127` names all four) |
| R1 P1-L1 | major | Quality OS ignores reopen lineage and first-intake minutes; each reopen is scored on its own deadline | server | U | R | Draft step 7 §3: "a reopen adds a new row with the reopen flag". The author read Support Resolution OS's sender side (`ResolutionFinalizer`, 16:18) and no Quality OS code; helper `a06b5753060c2c86a` listed the ledger columns without saying lineage is dropped | Partly. Opening the cited upsert (`InboundEventProcessingServiceImpl.java:119-161`) would show it, but no rule says "check that the consumer reads the field" |
| R1 P1-L2 | major | The dormant verification path is a stub (telemetry always inconclusive, prompt is a log line, silence resolves) on the scheduler that also drives tier 0 | server | A | U | The author read `VerificationServiceImpl.java` 40–585 itself (16:17–16:18), which holds the stub and the auto-resolve; draft 02-lifecycles: "Arms the telemetry and customer-verification timers" | No. The inclusion test still pushes a dead path's internals out, though "switch it on" is a design lever |
| R1 P3-L1 | major | A record moved to the CSP queue can be diverted to the duplicate-partner queue and reach nobody | server (legacy tickets) | A | R | Helper `a24aae0f11d99fe99` reply "Dedupe": the DPT rule with citations, plus its own guess "most likely never matches. That is my inference." The draft has no DPT; the grader's grep found none | No |
| R2 P3-1 | critical | On a failed swap both apps say "escalated to the Wiom ops team"; nothing escalates | CSP app, Technician app | E | A | App helper `a282916f90c70d5ab` (16:16–16:22) read `NetBoxSwapViewModel.kt` but never `NetBoxSwapFailedScreen.kt` or `netbox_swap_labels_hi_en.json` (it read only `restore_labels`); reply: "A failure here goes to the FAILED screen and cannot be retried". The author parked that screen in builder notes (draft `builder-notes.md:55`). Run-time `TEMPLATE.md:35,39` and `WRITING-RULES.md` rule 9 kept "copy" and "failure handling" out. Checker read no label file | Yes, by `author.md` "Check every promise an app makes" and `checker.md` item 3. But the current `TEMPLATE.md:35,39`, rule 9 and the inclusion test still exclude copy and failure handling: a conflict |
| R2 P1-1 | major | Both apps stop polling the swap at the first miss, so a later pass or the automatic override never reaches the screen | CSP app, Technician app | R | E | Helper `a282916f90c70d5ab` read `NetBoxSwapViewModel.kt:355-625` (16:18); its reply said "polled every 5 s … NOT_CONFIRMED or NO_DATA → NOT_VERIFIED", not that the loop ends. The Technician app's swap view model was not read. The author wrote "a status checked every 5 seconds" (draft 01-actions row "confirm the swap") without opening it | Yes ("when a screen stops polling"; "Open the code yourself") |
| R3 P1-1 | major | The helpline half-record is a Kapture ticket that the legacy webhook turns into a legacy record; it is not a separate system | server (ivr-service, tickets) | U | R; partly T | Helper `a24aae0f11d99fe99` headline: "two ticket services … behaviour UNKNOWN", while the same reply (and its helper `a18e302d8f10ea2d9`) gave `halfTicketConfig{title,comment,folder,queue,source}`, `isNotSendWebhook=false` and webhook creation on `addTicketThroughApi`. Nobody joined them. Round 1 grader `acf12e3d4ac58905b` endorsed the UNKNOWN; round 3's grader overturned it with "most likely" | No |
| XF S2 | major | A connection PAUSED for a missed ISP renewal reaches intake as supply down; the same CSP gets an unlinked restore task | seam (recharge) | S | U | Scout note §7.7 flagged "access state hard-coded ENABLED (`ComplaintServiceImpl.java:326`)"; the author read that file in full (16:16–16:17). The recharge folder was written in parallel; draft core §8: "Only netbox-recovery has a folder" | Partly: only the cross-folder check, which already ran |
| XF S3 | major | "A customer recharge closes open legacy records": the only live recharge message closes only pickup and cash-collection records | server (legacy tickets) | U | R | Helper `a24aae0f11d99fe99`: "`CUSTOMER_RECHARGED` closes all OPEN tickets of the type (`BootsStrapServices.cs:241-254`)", with no sender check. Draft 02-lifecycles: "OPEN → CLOSED · A customer recharge (an older recharge event)" | No |
| XF S4 | major | Core calls service-failure compensation "extra internet days", against the owner's ruling | seam (terms shared with recharge) | A | — | The ruling sits in the author's own prompt (`RUN/prompts/author-service-task-to-resolution.md:62-63`: keep "extra internet days" apart from "entitlement extension"). Draft `00-core.md:31`, written last (16:40) | No. The lint does not check a ruled term's scope |

## 2. Root-cause counts

By primary tag (13 leads):

| Tag | Count | Leads |
|---|---|---|
| U understanding | 5 | CK-2, CK-3, R1 P1-L1, R3 P1-1, XF S3 |
| A authoring | 4 | CK-1, R1 P1-L2, R1 P3-L1, XF S4 |
| R relay | 2 | CK-4, R2 P1-1 |
| E exploration | 1 | R2 P3-1 |
| S seam or scope | 1 | XF S2 |
| F fix pass | 0 | (one minor: cross-folder S6, the Connection arrow "PENDING_INSTALL --> DEACTIVATED : custody reconfirm", first appears in fix pass 1, `44b6f34` 02-lifecycles:495) |
| T test calibration | 0 | (R3 P1-1 partly: the grader's claim is itself "most likely") |

Secondary tags: R 5 (CK-2 via the scout, R1 P1-L1, R1 P3-L1, R3 P1-1, XF S3), U 3, A 2, E 1.

By source:

| Source | Leads | Primary tags |
|---|---|---|
| Checker | 4 | A 1, U 2, R 1 |
| Round 1 | 3 | U 1, A 2 |
| Round 2 | 2 | E 1, R 1 |
| Round 3 | 1 | U 1 |
| Cross-folder | 3 | S 1, U 1, A 1 |

By surface: server 9, apps 2 (both in round 2), seam 2. The other two folders failed almost only on app and Wiom Hub
surfaces (`RUN/RUN.md` event log; current `SKILL.md` Lessons). This folder's failing leads were mostly server facts
the author or a helper had already read: 9 of 13 are U or A, where the code was in hand.

## 3. Scouting

The scout (`a83e3bb1df8084492`, Explore, 125 tool calls, 339k context) read the core server files in full, not in
excerpts: for example `EscalationServiceImpl.java @60+465` at 10-08 15:49. Its note (`RUN/scout-service-task-to-resolution.md`)
was mostly right and useful: the five-gate chat, the state lists for ten fields (all held), most of the register's
Critical issues (§7.1–§7.5 became ISS-SERVICE-01 to 10, all confirmed by the checker), and the dead verification
routes.

Wrong or missing, and what it cost:
- **Wrong: "hand-off exhaustion → PLATFORM task" (§1.6).** The author re-read the same file and repeated it: CK-2,
  major. The error came from reasoning, not from reading excerpts.
- **Wrong: "swap commit resets carry fee on the new Netbox" (§5).** It clears the flags, not the state: round 3
  minor P2-1.
- **Seed of R3 P1-1:** §4 names "a ticket-service-java (not in snapshot)" as the closure and title sender. The
  helpers then built the helpline half-record into a second, unread system.
- **Flagged but not followed:** §7.7 "access state hard-coded ENABLED (`ComplaintServiceImpl.java:326`)". That is
  the root of cross-folder S2; nobody asked what a PAUSED connection does at intake.
- **Wrong but caught:** "Technician uses START_WORK" and "Resolve … `RestoreViewModel.kt:199-214`" (dead code). The
  app helper corrected both; they never reached the folder.
- **Missing:** the swap failure screen and its text, the duplicate-partner queue, the rating as a quality input,
  Quality OS ignoring lineage. None of these was the scout's to find at its depth; all were in files the helpers read.

Verdict: the scout cost one major lead directly (CK-2) and seeded one (R3 P1-1). Its errors were conclusions drawn
from full reads, so H7's mechanism ("excerpts") does not fit this folder.

## 4. Authoring

**How the author split the work** (`a52850d64e6efbf62`, pass 2):
- 10-08 16:13–16:15: read the skill files, the scout note, `RUN.md`, the netbox-recovery folder as a model, and the
  global terminology.
- 16:15–16:16: launched five helpers with long slice prompts. Each said "cite every fact as repo/path:line", "say
  UNKNOWN, never guess", "facts from code and config only". The app prompt added "Read the apps, don't infer from
  the server". No prompt asked for label text, failure screens or polling ends.
- Three helpers launched helpers of their own (depth 3: `a5292f939058e2b1a`, `acbb3505d5ea34dd9`,
  `a18e302d8f10ea2d9`, `a0431cfa9aa976827`, `a77f6d0765a191b8d`). The IVR facts reached the author through two
  relays.
- 16:16–16:21: while they ran, the author read Support Resolution OS itself, in whole files with line numbers
  (`ComplaintServiceImpl` 60–1224, `EscalationServiceImpl`, `VerificationServiceImpl`, `ComplaintTaskServiceImpl`,
  the inbound processor, `ResolutionFinalizer`, the Kapture sync services, the swap service, `PermissionAspect`, the
  event enums, TAS's adapter to it). It read no app, Quality OS, Asset Custody OS or legacy-tickets code.
- The author's prompt (`RUN/prompts/author-service-task-to-resolution.md`) had no rule about helpers. The lesson
  "one author … reads code directly" lived only in the orchestrator's `SKILL.md` (`ee14b87:SKILL.md:210-211`).

**Did it open the code behind helper claims?** Barely. After the last reply (16:24) it ran two spot checks (16:25:
the reassignment event and TAS; `Ticket.cs`, `KaptureTicket.cs`, `Utils.cs`), then wrote. Its own reply said: "The
TAS facts are second-hand … I spot-checked only part of them." App, Quality OS, Asset Custody OS and legacy-tickets
facts went in from helper replies.

**Order of writing** (16:27–16:43, 16 minutes): issues register (16:29) → lifecycles (16:31) → terminology (16:33)
→ actions (16:35) → steps 1–7 (16:36–16:38) → core (16:40) → sources → builder notes (16:42). The lint ran after
each file. The core went last, in the heaviest context, and carries the ruled-term slip (XF S4).

**Context growth:** 44k at start; about 400–576k while writing the draft (the five helper reports added about 150k
on top of the Support Resolution OS reads); 733k at the end of pass 19. The five fix passes added only about 150k.

**Did quality fall in later passes?** No sign of it here.
- Fix passes: fix 1, 4 minutes for 12 leads; fix 2, 2 minutes for 8; fix 3, 12 minutes with the sweep; fix 4, 1
  minute; cross-folder, 1 minute.
- No lead came back. The next round's grader confirmed each earlier major as fixed: round 2 grade, P2 table; round
  3 grade, P3 row 9 ("Quality OS ignores lineage: Right") and P2 row 6 ("screen stops checking after first miss:
  Right").
- One minor regression: fix pass 1 added the Connection arrow "PENDING_INSTALL --> DEACTIVATED : custody
  reconfirm" (`44b6f34` 02-lifecycles:495), which the cross-folder check flagged (S6).

## 5. Checking and fixing

**What the checker read** (`acfd5efd922c05a7e`, 115 tool calls):
- Server: Support Resolution OS about 26 lines, TAS 12, Connection Lifecycle OS 5, Asset Custody OS 4, Quality OS 3.
- Apps: the CSP app about 13 lines and the Technician app 3, all on which action each button sends and the swap
  button lock (10-08 16:47–16:52). It opened no label file, no swap screen and no Wiom Hub code. In the customer
  app it read only `RatingViewModel`.
- Result: all four server leads (CK-1 to CK-4) and a long, accurate "found right" list. It missed both app leads
  that round 2 found.

**The checker pushed the folder the wrong way once.** Its minor lead 12 applied the writing rules: "failure handling
out". Fix pass 1 moved three failure rows to builder notes (`44b6f34` builder-notes, "Moved out in fix pass 1:
failure handling"). The swap failure screen was already parked there (draft `builder-notes.md:55`). Round 2's
critical was that failure screen's text.

**How the orchestrator relayed leads** (`RUN/prompts/fix1…fix4-service-task-to-resolution.md`, `fix-xf-…`): a
faithful one-line summary per critical and major lead, with code locations, the full leads file, and "read the
cited code yourself". The orchestrator confirmed the round 2 critical in code before relaying (fix 3 prompt cites
`netbox_swap_labels_hi_en.json:260`), and added a sweep of every app promise. No lead was distorted in relay.

**Re-derived or patched?** Both. In each pass the author opened the cited code first (digest 16:57–16:58,
17:22, 17:42, 18:13, 19:18). It then edited by exact-string replacement (`assert a in s`), sentence by sentence,
and grepped the folder for other copies of the wrong fact (17:01:
`rg "refuses a normal|locked out|two of four|deadline while verifying"`). The fix 3 sweep went to two helpers
(`a68c295acc9268f57`, `a1e06cc14b18e8446`). The author spot-opened two of their claims (17:52), wrote ISS-SERVICE-46
to 53, and marked one "suspected" (ISS-52). None of these was contradicted later.

**Leads that came back:** none.

## 6. Hypotheses

| Hypothesis | Verdict | Evidence |
|---|---|---|
| H1 app surfaces under-explored; a mechanical inventory would help | **Confirmed, with a twist: surface count drove the pass** | This folder's first-draft actions file names Wiom Hub twice; booking-to-install's 22 times, recharge-to-isp-renewal's 25 times (`git show <first commit>:…/01-actions.md \| grep -c "Wiom Hub"`). The customer app here is chat only. Fewest surfaces, fewest app leads (2 of 13). Both app leads came from one helper covering two apps, the gateway and pushes in 8 minutes, with no list of screens or label files. An inventory would have shown `NetBoxSwapFailedScreen.kt` and `netbox_swap_labels_hi_en.json` as unread |
| H2 facts lost through helpers | **Partly.** "Despite the rule" is wrong: the rule never reached the author's prompt | 8 of 13 leads trace through a helper. Only 2 are pure relay losses (CK-4, R2 P1-1) and 1 is an unexplored file behind a helper (R2 P3-1). In 4 (CK-1, R1 P3-L1, R3 P1-1, XF S3) the reply carried the fact; the author's judgment lost it. 3 more (CK-2, CK-3, R1 P1-L2) came from code the author read itself |
| H3 resumed authors degrade as context grows | **Not supported here** | 733k max; 36 leads fixed over 5 passes; none came back; 1 minor regression. The resumed author kept its Support Resolution OS reading, so fixes took 1–12 minutes |
| H4 the test can't converge | **Not for this folder**; the mechanism is visible | Majors 3 → 1 → 1; criticals 0 → 1 → 0. Grader depth grows by round: round 1 accepted the helpline UNKNOWN that round 3 overturned with "most likely". No critical or major lead here fails the T test |
| H5 problems cross seams; solver reads one folder | **Not observed** | No round lead for this folder turned on another folder. The seam leads (S2, S4) came only from the cross-folder check |
| H6 checkers check the server deeply but sample the apps | **Confirmed** | Section 5: about 50 server lines; 16 app lines, all on which action is sent; zero label files. Caught 4 of 4 server majors, 0 of 2 app leads |
| H7 scouts read excerpts, producing wrong facts | **Rejected here** | The scout read whole files (`EscalationServiceImpl @60+465`). Its wrong facts were conclusions. The author re-read the file and repeated one (CK-2): anchoring, not excerpts |

**Mechanisms the hypotheses don't name:**
- **M1. The skill's own exclusions hid the critical.** "Copy" is out (run `TEMPLATE.md:35`; `WRITING-RULES.md` rule
  9: "Describe information, not screens. No copy"). "Failure handling" is out (`TEMPLATE.md:39`; the inclusion
  test). The swap failure screen was known, parked as failure handling, and its text never read; then the checker
  pushed more failure rows out. The critical was a failure screen's copy. The current skill adds the promise check
  (`author.md:44-48`) but keeps both exclusions (current `TEMPLATE.md:35,39`, rule 9, `author.md:54-56`,
  `checker.md:45`), so the two still conflict.
- **M2. Wiring errors inside the server: four of five U leads.** A field sent but never read (R1 P1-L1). A handler
  with no sender (XF S3). A guard on a route with no caller (CK-3). A dormant path assumed to work (R1 P1-L2). The
  author applied the "live caller and live consumer" test well elsewhere: first response never leaves TAS; the
  reallocation event has no producer; PENDING_VERIFICATION has no caller (all confirmed by the checker). It just
  wasn't systematic. No rule in the skill asks for it.
- **M3. Facts split across helper replies were never joined.** The helpline (R3 P1-1) needed the IVR reply's
  Kapture fields plus the tickets reply's webhook rule. The rating (CK-4) needed the customer helper's forward plus
  the quality helper's metric list. Slicing helpers by repo puts the seams between replies, and nobody reads both
  ends.
- **M4. Known defects not followed to their consequences** (CK-1). "The remote mapping is not reversed" was written
  down; the Critical was its effect on two custody records and the pickup that follows.
- **M5. Scout anchoring.** An author re-reading the same code reached the scout's wrong conclusion (CK-2).

## 7. What worked

Facts that held through the checker, three rounds and the cross-folder check:
- **The author read the central server itself, in whole files, before any helper replied.** Support Resolution OS's
  ten state lists, its transitions, the scheduler settings, the verdict mapping, the terminal gate and the 10 Critical
  issues all held. Evidence: the checker's "Claims checked and found right" list and ISS-01 to 10 verdicts; the
  "facts checked" tables in rounds 1–3, almost all "Right".
- **Live-caller checks where the author made them.** "First response never leaves TAS" was confirmed in rounds 1
  and 2. The checker also confirmed "no live app sends START_WORK or DIAGNOSE_FAULT" and "the reallocation event
  has consumers but no producer".
- **Helper prompts that forced citations and UNKNOWN.** The app helper's corrections of the scout held: `RestoreViewModel`
  is dead code, START_WORK is never sent, the gateway sends null escalation tier and empty proof steps.
- **Fix passes that open the cited code, fix in one place, then grep for copies.** No lead came back.
- **The orchestrator confirmed each critical in code before relaying it,** and added the app promise sweep after
  round 2. Round 3 then found no app lead.
- **Small app surface.** No Wiom Hub page for service tasks, and a chat-only customer app. That is luck of the
  workflow, not practice, but it explains much of the contrast with the other two folders.

## 8. Candidate skill changes

| # | Change | Rows it answers | Type |
|---|---|---|---|
| 1 | **Reconcile the exclusions with the promise check.** In `TEMPLATE.md:35,39`, `WRITING-RULES.md` rule 9, `author.md` inclusion test and `checker.md` item 8: copy stays out *except any message that says what the system did or will do* ("escalated", "verified", "live", "credited"); failure handling stays out *except what each actor is told on failure and who holds the case afterwards*. Today a checker can still cite rule 9 to push such a fact out, as lead 12 did | R2 P3-1, R2 P1-1 | Change and relax |
| 2 | **A wiring check for every claim the folder relies on.** For each trigger, guard, transition and field, name the live caller or sender, and the consumer that reads it. A guard counts only on a live path. A field counts only if its consumer reads it. A dormant path gets one line on what switching it on would really do (stubs, defaults, coupled timers). Add it to `author.md` and as a checker item | CK-3, R1 P1-L1, R1 P1-L2, XF S3 | Add |
| 3 | **Follow each defect to the records it changes.** For each register issue, list the other records it touches and who reads them; any corrupted record makes it Critical | CK-1 | Add |
| 4 | **A written surface inventory before authoring.** Per app: each screen this workflow reaches, including failure and status screens, its label file, and where polling stops; each one opened by the author and listed in `sources.md`, so the checker can diff it. `author.md` now asks for the reading; this makes it checkable | R2 P3-1, R2 P1-1 (H1) | Strengthen |
| 5 | **Cover seams, not repos.** If helpers are used, slice them by end-to-end flow (intake from the IVR call to the service task), not by repository. The author reads both ends of every cross-service seam itself. Forbid helpers launching helpers: five did here | R3 P1-1, CK-4 | Change |
| 6 | **Put the helper rule in the author's prompt.** The run's author never saw it (it lived in `SKILL.md` Lessons). The current `author.md:52-53` ("Open the code yourself … list anything you wrote without reading") is the right form. Don't ban helpers outright: in this folder the helper replies carried most of the facts, and the losses were judgment, not relay | CK-4, R2 P1-1 (H2) | Keep; relax any outright ban |
| 7 | **Treat scout conclusions as claims to re-derive.** Reachability, arithmetic and "X causes Y" in a scout note are marked as unverified, and the author works them out from code. The current `SKILL.md` step 2 has the orchestrator scout without agents; keep that | CK-2 | Add one line |
| 8 | **Check the owner's term rulings mechanically.** Put each ruled term with its one meaning in the folder's terminology file, and have the lint flag the term near a banned context (here "extra internet days" next to compensation) | XF S4 | Add (small) |
| 9 | **Keep the resumed author for narrow fix passes.** Nothing here supports a fresh author per pass (H3): a resumed author fixed 36 leads in five short passes with no relapse. Start a fresh author only for a restructure or past a set context limit | — | Keep |
| 10 | **Move the app promise sweep from fix pass 3 to authoring.** Beyond the two round 2 leads, it found six more broken promises (ISS-SERVICE-48 to 53), and all held. Run it before the checker, not after a failed round | R2 P3-1, R2 P1-1 | Move |
| 11 | **Give the checker an app reading quota.** It must open the label files and every status and failure screen for the swap and resolve flows (current `checker.md` item 3 says so; add a required list in its output of the app files opened) | H6 | Strengthen |

No change of model is supported by this folder's evidence. The Explore type used for the scout and the depth-3
helpers did no harm here; the harm came from nesting (change 5).
