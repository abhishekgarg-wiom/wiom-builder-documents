# Coverage — t5-net-details (Customer)
> **In plain words** · The final tick-list from an independent checker: for every point in the PRD and every unusual situation, does the recorded test app show it?
> - **What it says:** all 23 PRD points the customer sees are shown in the recording. All 10 situations that must work are shown. In total 31 of the 41 unusual situations are shown (one of them through the made-up server answers) and 3 are settled by the run owner's own decisions. 7 smaller ones are only partly recorded. Nothing is missing from the app.
> - **What's still open:** two questions for the run owner come first in the final review. First, after the phone closes the app in the background, only the "could not load" ending can be recorded: does he accept that? Second, the phone's own "copied" notice and the app's note appear together: keep both? Five other partly recorded situations are listed so he sees them.
> - **What you need to do:** the run owner answers the two questions in the final review, then accepts or not.

Status: v1 · Checker: solution-critic-agent, COVERAGE mode (independent subagent, cold)
APK: build/wiom-qa-debug-2026_12_01-qa-3126.E8.apk SHA-256 ce155d310444 · Build report: BUILD_REPORT.E.md · Capture: prototype/capture/flow.json 2026-12-04 11:47–12:13 (98 screens with UI dumps, 100 links; parity PASS, out/handoff.html.parity.md) · Trace: PRD_TRACE.md v2 · Workflow: SOLUTION_WORKFLOW.md v2 · Corner cases: CORNER_CASES.md v1

Started from COVERAGE.PRE.md v1; every row re-read on the E9 screens. Evidence is the dump text (`<id>.xml`) unless it says "png" (read from the picture where the dump leaves a value out).

## §0 Verdict

Verdict: PASS (on the builder's answers to questions 1 and 2 in §3; ask them first at Gate E)

PRD items (23 app-facing): SHOWN 23.
Corner cases (41): SHOWN 30 · SERVER 1 · RULED 3 · PARTIAL 7 · NOT BUILT 0 · BLOCKED 0. All 10 MUST cases SHOWN. The PARTIAL rows are SHOULD or COULD: CC-23, CC-25, CC-26, CC-27, CC-32, CC-34, CC-39.
Every PRD question (PRD-01..09) is ANSWERED ("Guesses OK", Arjun): no row is WAITING.

## §1 PRD items

| PRD id | Status | Shown in | Evidence | Note |
|---|---|---|---|---|
| G1 | SHOWN | hf1-hidden, hf1-shown, hf2-after | hidden: field described "पासवर्ड, पासवर्ड दिखाएं", no value; value "Sh0rmaO1l1N9" only on hf1-shown after the show tap; hf2-after hidden again | DD-2 (a) |
| G2 | SHOWN | cc01, cc06, cc13a | cc01 and cc13a: "नेट की जानकारी अभी नहीं आ पाई", no password, "फिर कोशिश करें", "मदद लें"; cc06: "इस नेट-बॉक्स का पासवर्ड यहाँ नहीं दिख सकता" + "मदद लें" | CC-13 → Failed by RULING J-AMENDS-F (A) 10:59 |
| R1 | SHOWN | hf1-manage, hf1-hidden | Manage row → details | |
| R1a | SHOWN | hf1-manage, hf1-hidden | row "नेट का नाम और पासवर्ड देखें" in Manage; link hf1-manage → hf1-hidden | |
| R1b | SHOWN | hf1-hidden | "नेट का नाम" "Sharma Home"; "पासवर्ड" hidden; "दिखाएं" | |
| R1 MUST NOT (i) | SHOWN | hf1-hidden, hf1-loading | no password text before the show tap | |
| R2 | SHOWN | hf2-copied, hf3-sheet | copy and share both walked | |
| R2a | SHOWN | hf2-copied | after tap copy: "पासवर्ड कॉपी हो गया है" | link note: clip marked sensitive, read back before the note |
| R2b | SHOWN | hf3-sheet | system share list, "Sharing text" = "नेट का नाम: Sharma Home / पासवर्ड: Sh0rmaO1l1N9" in one message | |
| R3 | SHOWN | hf1-loading, cc01, cc06 | loading, failure, older Netbox | |
| R3a | SHOWN | hf1-loading, cc31-wait | "आपके नेट की जानकारी आ रही है" | |
| R3b | SHOWN | cc01, cc02, cc01-retry | failure line + "फिर कोशिश करें"; retry → loading at once | Help also offered (PRD-06) |
| R3c | SHOWN | cc06, cc06-help | note + "मदद लें" row → shipped Help screen ("मदद लें", call 88803 22222) | PRD-04 |
| R3 MUST NOT (i) | SHOWN | cc03, cc04b, cc22-second-shown | offline and late answer: failure, no password; reopened after a change: "N3wPa55word7", not the old one | |
| AC-1 | SHOWN | hf1-manage, hf1-hidden | active mock customer: row → net name and dots | |
| AC-2 | SHOWN | hf1-shown, hf1-hidden, cc07-again | show → value; link hf1-shown → hf1-hidden "Hide: back to dots"; leave and reopen → dots | |
| AC-3 | SHOWN | hf2-copied | short confirmation | |
| AC-4 | SHOWN | hf3-sheet | one message with both values | |
| AC-5 | SHOWN | cc01 | 10 s cut → failure and try again | |
| AC-6 | SHOWN | cc06 | "इस नेट-बॉक्स का पासवर्ड यहाँ नहीं दिख सकता", Help | |
| X-4-1 | SHOWN | hf1-manage, cc08a, cc08b | row for active; cc08a, cc08b: Manage has the change rows and "लॉग आउट", no view row | PRD-01 |
| X-5-2 | SHOWN | cc07-again, cc22-second-shown, cc31-again | fresh read on each open (link note "Reads net details fresh on every open") | |
| C-01 | SHOWN | cc04a, cc04b, cc01 | 9.5 s → details; 10.5 s and 15 s → failure | |

## §2 Corner cases

| CC-n | Status | Shown in | Note |
|---|---|---|---|
| CC-01 | SHOWN | cc01, cc01-retry | scenario cc01: failure at 10 s, Help offered, retry → loading |
| CC-02 | SHOWN | cc02 | 500 → failure stays on the details screen |
| CC-03 | SHOWN | cc03 | offline line "इंटरनेट से कनेक्ट करके फिर कोशिश करें" |
| CC-04 | SHOWN | cc04a, cc04b | 9.5 s → details; 10.5 s → failure |
| CC-05 | SHOWN | cc05, cc05-help | try again → loading → failure again (self-link); Help → Help screen |
| CC-06 | SHOWN | cc06, cc06-help | net name kept (DD-1 (a)), note, Help; no show/copy/share |
| CC-07 | SHOWN | cc07-shown, cc07-again | shown, back, reopen → dots |
| CC-08 | SHOWN | cc08a, cc08b | no row, nothing in its place |
| CC-09 | SERVER | cc09, cc09-details | same as the booker; server contract 9 |
| CC-10 | SHOWN | cc10-copied, hf3-sheet | copy while dots: note, field stays hidden; share opened from hf1-hidden |
| CC-11 | RULED | cc11-en, cc11-manage | RULING J-LANG-BACK (A), Test Builder 10:59: Manage keeps its language on Back (cc11-manage in Hindi) |
| CC-12 | RULED | cc12-shown | RULING U-GAP-02-INTERIM (a), Test Builder 09:33, and U-LOOKALIKE (a) 10:38: body type kept; "Sh0rmaO1l1N9" shown; the need (tell O/0, l/1 apart) is not met: Gate E says so |
| CC-13 | SHOWN | cc13a, cc13b | empty and null password → failure, never empty dots |
| CC-14 | SHOWN | cc14 | empty net name → failure |
| CC-15 | SHOWN | cc15-shown | 32-character name and 63-character password, both whole in the dump |
| CC-16 | SHOWN | cc16, cc16-shown | "शर्मा घर 🏠 " with trailing space in the dump; password " p@ss w0rd#&"'<>" with leading space (png; the dump omits that node's text) |
| CC-17 | RULED | cc17 | RULING U-MASK-LENGTH (a) 10:38: one dot per character; cc17 png shows 8 dots (hf1-hidden 12) |
| CC-18 | SHOWN | cc18 | unreadable body → failure |
| CC-19 | SHOWN | cc19 | no row (PRD-07 answered) |
| CC-20 | SHOWN | cc20 | refusal → failure with try again and Help (RULING J-REFUSAL (a) 10:28) |
| CC-21 | SHOWN | cc21a-details, cc21b-details | day 15: details; app and server disagree: failure with Help (RULING J-WINDOW-EDGE (a)) |
| CC-22 | SHOWN | cc22-first-shown, cc22-second-shown | old then new password on reopen; server contract 10 |
| CC-23 | PARTIAL | cc23-details | open screen keeps its details; Manage on the next open without the row is not captured (RULING UB-E8a-5 (A) 10:28) |
| CC-24 | SHOWN | cc24-after | lock and unlock → dots |
| CC-25 | PARTIAL | cc25 | entry only; the double tap was not walked (E9 note) |
| CC-26 | PARTIAL | cc26, cc26-copied | cc26-copied shows the phone's notice but no app note; one-note-per-burst not proven (finding 3) |
| CC-27 | PARTIAL | cc27 | entry only; the second share tap was not walked |
| CC-28 | SHOWN | cc28-failed | "पासवर्ड कॉपी नहीं हो पाया", no "copied" |
| CC-29 | SHOWN | cc29-failed | hidden + "शेयर नहीं खुल पाया, पासवर्ड कॉपी कर सकते हैं"; copy still there |
| CC-30 | SHOWN | cc30-sheet, cc30-after | dismiss → hidden; the counting half is RULING E-D17 (as written) 10:47, measurement lane before E11 |
| CC-31 | SHOWN | cc31-wait, cc31-again | back during the wait, row again → fresh wait |
| CC-32 | PARTIAL | cc32-after | after the phone closes the app: fresh load → failure; success side not reachable (RULING UB-E8a-1 (A) 10:28, delegated); question 1 for the builder |
| CC-33 | SHOWN | cc33, cc34-copied | left to the phone (PRD-08 answered); phone's clipboard preview shows dots, so the clip is marked sensitive (png) |
| CC-34 | PARTIAL | cc34-copied | phone's notice and the app's "पासवर्ड कॉपी हो गया है" both on screen, overlapping; question 2 for the builder |
| CC-35 | SHOWN | cc35-takeover, cc35-after | stand-in page; back → dots |
| CC-36 | SHOWN | cc36 | "नेट का नाम बदलें", "नेट पासवर्ड बदलें" beside "नेट का नाम और पासवर्ड देखें" (RULING W-MANAGE-SIBLINGS (A)) |
| CC-37 | SHOWN | cc37, hf3-after | nothing after a share (PRD-09 answered) |
| CC-38 | SHOWN | cc38, cc38-details | reopen reads fresh; counts are taps (SC-A1 §1.4-E) |
| CC-39 | PARTIAL | cc39 | hidden field described "Password, Show password", never the dots; TalkBack on and the shown value were not walked |
| CC-40 | SHOWN | cc40-en, cc40-sheet | English message "Net name: Sharma Home / Password: Sh0rmaO1l1N9"; values plain |
| CC-41 | SHOWN | cc41, cc41-after | three failures, then details |

## §3 Findings

1. **Question 1 for the builder: CC-32 (SHOULD).** After the phone closes the app, the test app can show only "fresh load → could not load" (cc32-after); CC-32 also asks for the details coming back. Accepted as RULING UB-E8a-1 (A) 10:28 under a delegation; phase 3 says a screen the capture cannot reach goes to the builder, never a delegation. Owner: operator. Ask: "After the phone closes the app, the recording can only show the 'could not load' ending. Accept that (yes / no)?" A yes is a RULING line and the row becomes RULED.
2. **Question 2 for the builder: CC-34 (COULD).** cc34-copied shows the phone's own clipboard notice and the app's note together, overlapping; CC-34 asks for one clear confirmation. The cover cited (J-CLIP-PREVIEW (a), pass F) is about marking the clip sensitive and predates the case. Owner: builder (accept) or customer-ui-elements (design). Ask: "On newer phones the phone's 'copied' notice and ours show together. Keep both (yes), or ask design to show only one?"
3. **CC-26 not proven (COULD, for Gate E).** cc26-copied holds no app note at all (dump and png), only the phone's notice, so "one note per burst" is not shown; hf2-copied and cc10-copied do show the note after a single tap. Likely captured after the 2 s note ended. Owner: flow-prototype (recapture if the builder wants it); not a build defect on this evidence.
4. **Not walked by tap (for Gate E):** CC-25 double tap, CC-27 second share tap, CC-39 TalkBack (entry only), CC-23 Manage after the plan ends. Each is built per BUILD_REPORT.E.md and none is MUST; Gate E lists them as partly recorded.
5. **CC-12 need not met:** ruled by the builder (body type, gap sent to the DS owner); Gate E should say in plain words that O/0 and l/1 can still be confused.
6. **No invention found.** Every captured element maps to a PRD item, a workflow state or a ruling; the only non-design pages are the qaDebug test menu and the CC-35 stand-in page (RULING UB-NEW-NAME S2dNetDetailsRoute.Takeover (a) 10:28).
7. **Analytics (X-5-3)** is not app-facing in the trace; the events are blocked on the test route (link notes), so the measurement lane checks them before release (E-D17, UB-F8a-8 (a)).
