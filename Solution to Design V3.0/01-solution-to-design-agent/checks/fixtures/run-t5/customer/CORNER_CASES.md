# Corner Cases — t5-net-details (Customer)
> **In plain words** · A list of every unusual thing that can happen when a customer looks up, copies or shares their net name and password, and what the customer must still be able to do when it happens.
> - **What it says:** 41 situations in all. The serious ones: the server sends a blank password and the app would quietly copy or share nothing; the app cannot tell whether the customer is active and must decide whether to show the new row; a password changed elsewhere can leave an old one on screen, in the copied text or in a sent message; switching the details screen to English leaves the Manage list in Hindi when the customer goes back; and letters that look alike (O and 0, l and 1) can still be misread.
> - **What's still open:** three questions for the product owner: what to do when the customer's status is unknown, whether a password left in the phone's copy memory counts as "kept on the phone", and whether the app should tell a customer how to stop a guest after sharing. Each has a safe answer the design uses until he replies.
> - **What you need to do:** nothing now. The design helpers use this list in the next round; the product owner gets the three questions.

Status: v1 · Scanner: corner-case-agent (cold)
Scanned: SOLUTION_WORKFLOW.md v2 (CONFIRMED 2026-12-04 08:55) · PRD_TRACE.md v2 · source/PRD_NET_DETAILS.md v1.0 · MISSION_NOTEBOOK.md §7 (DD-1 (a), DD-2 (a), DD-3 (a); PRD-01..06 = workflow §7 "Meanwhile") · pass-F/JOURNEY_MAP.md v1 2026-12-04 · pass-F/SCREEN_HIERARCHY.md v1 2026-12-04 · pass-F/COMPONENT_SPEC.md · pass-F/MOTION_SPEC.md · pass-F/VS_DRAFT.md · pass-F/SC_DRAFT.md (LOCKED v1 09:33) · pass-F/MODULE_TEMPLATE_DRAFT.md · pass-F/SLOT_KEY_MAP.md · pass-F/OUTPUT.md · pass-F/BUILD_REPORT.F.md (branch s2d/t5-net-details @ c4fdfcd1 on base 03763a54) · prototype/capture 2026-12-04 10:05–10:07 (flow.json + 13 captures) · CODE_TRUTH_REPORT.md 2026-12-04 08:38 · PERSONA_BRIEF.md

Code references read on the run branch: `feature/renewal/.../viewmodel/NetDetailsViewModel.kt`, `.../ui/NetDetailsScreen.kt`, `.../s2dnetdetails/S2dNetDetailsNavGraph.kt`, `.../viewmodel/RenewalBaseViewModel.kt`, all `@ c4fdfcd1` (abbreviated below as file:line).

## §0 Verdict

Cases: 41 (MUST 10 · SHOULD 14 · COULD 17)
PRD-silent: 15
New beyond the workflow's §4: 31 (CC-11..CC-41; CC-01..CC-10 carried with their numbers)

Highlights, most serious first:
1. **CC-13 (MUST): a "password available" answer with an empty password** is drawn today as a ready screen with no dots, and copy and share would hand on an empty password (NetDetailsViewModel.kt:62-65, `password.orEmpty()`). G2 says the app never shows a password it is not sure of.
2. **CC-19 (SHOULD, PRD-07): status unknown on Manage.** When Manage's status call fails or the phone is offline, the app cannot tell whether the customer is in the PRD-01 window; the row rule says nothing for that case.
3. **CC-22 (SHOULD): password changed elsewhere.** The details screen, the copied text and a sent message can all hold an older password after a change on another phone, through Manage's change row, or by support (G2).
4. **CC-11 (SHOULD): language switch on the details screen does not carry back to Manage.** Capture `hf1-manage-en` is titled "Manage in English" but every text in it is Hindi; each screen keeps its own snapshot of the language (RenewalBaseViewModel.kt:13).
5. **CC-12 (SHOULD): look-alike characters.** The shown password in `hf1-shown` (`Sh0rmaO1l1N9`) uses body type with no O/0, l/1 distinction (GAP-02); read aloud or retyped, it leads back to the support call the PRD aims to remove.

Cross-check against the first idea's 14 cases (read last): 1–6 and 14 are the happy flows and PRD-03; 7 → CC-01; 8 → CC-06; 9 → CC-08; 10 → CC-10; 11 → CC-06 (Help destination, PRD-04); 12 → CC-09; 13 → CC-05. Nothing missed.

No K0 case: every case fits one of the twelve classes.

## §1 Coverage map

| Class | HF-1 | HF-2 | HF-3 |
|---|---|---|---|
| K1 | CC-20 | CC-28 | CC-29 |
| K2 | CC-04, CC-15, CC-21 | N/A — copy has no limit, window or configured value | N/A — one fixed message; length edges are CC-15 on S-3 |
| K3 | CC-25, CC-41 | CC-26 | CC-27 |
| K4 | CC-22, CC-23 | CC-22, CC-33 | CC-22 |
| K5 | CC-01, CC-02, CC-05 | N/A — copy is on the phone; its refusal is CC-28 | CC-30 |
| K6 | CC-03, CC-31 | N/A — details already in memory; copy needs no network | N/A — sheet opens offline; the target app queues the send |
| K7 | CC-08, CC-09, CC-19 | CC-09 | CC-09 |
| K8 | CC-06, CC-13, CC-14, CC-15, CC-17, CC-18 | CC-13, CC-16 | CC-13, CC-16 |
| K9 | CC-07, CC-11 | CC-32 | CC-32 |
| K10 | CC-35 | CC-34 | N/A — phone's sheet owns the moment; no Wiom surface competes |
| K11 | CC-38 | CC-26 | CC-27, CC-37 |
| K12 | CC-12, CC-24, CC-36, CC-39 | CC-10 | CC-10, CC-40 |

## §2 Cases

| CC-n | Class | From | Trigger | PRD says | The user must be able to | Owner | Severity | Source |
|---|---|---|---|---|---|---|---|---|
| CC-01 | K5 | HF-1 step 4 | The server does not answer within 10 seconds | AC-5: "Given the server does not answer within C-01… it shows the failure and 'try again'" | Know the details did not come, see nothing old, try again; reach Help meanwhile (PRD-06) | spec-author, hierarchy, copy | MUST | WORKFLOW §4 |
| CC-02 | K5 | HF-1 step 4 | The server answers with an error | R3b: "If it fails, say so and offer 'try again'" | Stay on the details screen with the failure and "try again", never thrown to the app's general error screen | spec-author, backend | MUST | WORKFLOW §4 |
| CC-03 | K6 | HF-1 step 4 | No network when the details screen opens | R3 MUST NOT (i): "Show an old or guessed password" | See the wait, then the failure with "try again"; never the copy of the password the phone already holds for other features | spec-author, journey | MUST | WORKFLOW §4 |
| CC-04 | K2 | HF-1 step 4 | The answer arrives near the 10-second edge (9.5 s, 10.5 s) | C-01: "Time to wait for the server before showing a failure: 10 seconds" | Get the details if they came in time; get the failure at 10 s, and a late answer must not replace the failure | spec-author | MUST | WORKFLOW §4 |
| CC-05 | K5 | CC-01 | "Try again" fails again | R3b: "If it fails, say so and offer 'try again'"; G2 "offers help" | Keep trying, or go to Help, without the screen looking unchanged after the tap (PRD-06) | spec-author, hierarchy, copy | MUST | WORKFLOW §4 |
| CC-06 | K8 | HF-1 step 4 | `password_available` false (older Netbox) | AC-6: "says the password can't be shown for this net box and links to Help" | See the net name (DD-1 (a)), understand the password cannot be shown here without a technical reason, reach Help (PRD-04) | hierarchy, copy, spec-author | MUST | WORKFLOW §4 |
| CC-07 | K9 | HF-1 step 7 | Leaves the screen with the password shown, then comes back | AC-2: "Leaving the screen hides it again" | Come back to dots and a fresh read; under DD-2 (a) the same after the app goes to the background | spec-author | MUST | WORKFLOW §4 |
| CC-08 | K7 | HF-1 step 2 | A customer outside the active window (or with a refund order) opens Manage | X-4-1: "the row is shown only to active customers" | See Manage as today, no row and no hint (PRD-01 answer: row for active and the 15 days after plan end) | journey, spec-author | MUST | WORKFLOW §4 |
| CC-09 | K7 | HF-1 step 2 | A family member linked to the same connection opens Manage | PRD-SILENT (R1, R2 say "the customer", not which linked person; PRD-05 answered) | See, copy and share the same way as the booker (PRD-05 answer) | journey, backend | SHOULD | WORKFLOW §4 |
| CC-10 | K12 | HF-2 step 1, HF-3 step 1 | Taps copy or share before show | G1: "The password is hidden until the customer chooses to see it" | Copy or share while it stays hidden on screen (PRD-02 answer); never see it appear without tapping show | spec-author, ui-elements | MUST | WORKFLOW §4 |
| CC-11 | K9 | HF-1 step 7 | Switches the details screen to English with the top-bar toggle, then goes back | PRD-SILENT | Find Manage in the language they just chose, not the old one | journey, spec-author | SHOULD | NEW — capture hf1-manage-en (every text Hindi after the switch on hf1-hidden-en); RenewalBaseViewModel.kt:13 (each screen snapshots the language once) |
| CC-12 | K12 | HF-1 step 6 | The shown password holds look-alike characters (O/0, l/1) and is read aloud or retyped | PRD-SILENT (G2 "Never wrong" covers the value, not its legibility) | Tell every character apart with no doubt, so the guest types the right password first time | ui-elements | SHOULD | NEW — capture hf1-shown (`Sh0rmaO1l1N9`); COMPONENT_SPEC GAP-02; PERSONA_BRIEF §4 |
| CC-13 | K8 | HF-1 step 5 | Server says `password_available` true but the password is empty or null | G2: "never shows a password it is not sure of; if it cannot get it, it says so" | Be told it could not be shown (as CC-06 or CC-01), never see an empty field or copy or share an empty password | backend, spec-author | MUST | NEW — NetDetailsViewModel.kt:62-65 (`password.orEmpty()` gives a ready screen with zero dots; copy and share act on it) |
| CC-14 | K8 | HF-1 step 5 | The answer has an empty or missing net name | R1b: "The screen shows the net name, and the password hidden" | Never see a blank where their net name should be; be told it could not load and try again | backend, spec-author | SHOULD | NEW — SC_DRAFT §1.2 (`ssid` typed string, no empty rule); SA-ENDPOINT-NEEDED-1 |
| CC-15 | K8 | HF-1 step 5 | A very long net name (up to 32 characters) or password (up to 63) | PRD-SILENT | Read and share the whole value; nothing cut off on screen or in the message | ui-elements | COULD | NEW — SCREEN_HIERARCHY hand-off ("UI wraps and grows, never truncates"); NetDetailsScreen.kt:310 |
| CC-16 | K8 | HF-2 step 2 | Net name or password holds spaces (leading or trailing), Devanagari, emoji or symbols | R2a: "A copy control copies the password and confirms it was copied" | Get exactly the characters the Netbox uses, in the copy and in the message, including spaces they cannot see | spec-author, ui-elements | COULD | NEW — SC_DRAFT INV-9 ("exactly the password"); OUTPUT.md shareText placeholders |
| CC-17 | K8 | HF-1 step 5 | The dots match the password's real length | G1: "The password is hidden until the customer chooses to see it" | Keep the password private from an onlooker, length included, if the design judges it worth it | ui-elements | COULD | NEW — NetDetailsScreen.kt:264 (`MASK.repeat(ready.password.length)`); capture hf1-hidden (12 dots) |
| CC-18 | K8 | HF-1 step 4 | The answer is malformed or carries an unknown shape (field missing, other wrapper, extra state) | G2: "if it cannot get it, it says so and offers help" | Get the failure with "try again", never a half-filled or guessed screen | backend, spec-author | SHOULD | NEW — SC_DRAFT SA-ENDPOINT-NEEDED-1 (wrapper and error bodies unknown); CODE_TRUTH CD-UNVERIFIED backend |
| CC-19 | K7 | HF-1 step 2 | Manage cannot tell the customer's status (status call failed, offline; status UNKNOWN) | PRD-SILENT (X-4-1 names active customers only) | Not be shown a row the PRD may forbid, and not be left stuck with no route if they are active (PRD-07; meanwhile no row) | PRD owner, journey | SHOULD | NEW — CODE_TRUTH ManageViewModel.kt:128-136; JOURNEY_MAP §4 manage partial / offline "N/A — pass E (new)" |
| CC-20 | K1 | HF-1 step 4 | The server refuses the read (person or status not allowed, session expired) | PRD-SILENT | See nothing of the details, understand it could not be shown, and not loop on "try again" when retrying cannot help | backend, spec-author, copy | SHOULD | NEW — BUILD_REPORT.F server contract 6 (who may read it); SC_DRAFT SA-ENDPOINT-NEEDED-1 (error codes unknown) |
| CC-21 | K2 | HF-1 step 2 | Customer at the edge of the 15-day window (day 15 vs 16), or app and server disagree on it | X-4-1: "the row is shown only to active customers" | See the row exactly when the server will also answer; never a row that leads to a refusal | backend, journey | SHOULD | NEW — JOURNEY_MAP J-CLIENT-LOGIC row-gate (GRACE not verified as the 15-day window); BUILD_REPORT.F UB-F8-5 |
| CC-22 | K4 | HF-1 step 5, HF-2 step 3, HF-3 step 3 | The password is changed elsewhere (another phone, Manage's change row, support) after the screen read it | G2: "The app never shows a password it is not sure of" | Get the new password on the next open; not keep handing on an old one from an open screen or the clipboard | journey, backend | SHOULD | NEW — JOURNEY_MAP §6 concurrent change; CODE_TRUTH RenewalRepository.kt:293-320 |
| CC-23 | K4 | HF-1 step 4 | The plan ends or the 15 days pass while the details screen is open | PRD-SILENT (X-4-1 sets who gets the row, not an open screen) | Finish what they opened; the next open follows the row rule | journey | COULD | NEW — JOURNEY_MAP §4 details "status changes while the screen is open (new)" |
| CC-24 | K12 | HF-1 step 6 | Password left shown while the phone is handed to the guest or left on a table | G1: "The password is hidden until the customer chooses to see it" | Hide it with one tap at any time; know it hides when the phone locks (no timer, workflow §9) | journey | COULD | NEW — PERSONA_BRIEF §7 ("May pass the phone to the guest"); workflow §9 auto-hide out of scope |
| CC-25 | K3 | HF-1 step 3 | Double tap on the Manage row | PRD-SILENT | Land on one details screen, with one read and one opened event | spec-author, measurement | SHOULD | NEW — NetDetailsViewModel.kt:57-59 (event and read fire per screen created); X-5-3 counts |
| CC-26 | K3 | HF-2 step 1 | Copy tapped several times quickly | PRD-SILENT | See one clear confirmation, not a queue of them lasting several seconds | ui-elements, measurement | COULD | NEW — NetDetailsScreen.kt:134-142 (unlimited toast queue, 2 s each); NetDetailsViewModel.kt:87 (event per tap) |
| CC-27 | K3 | HF-3 step 1 | Share tapped twice quickly | PRD-SILENT | Get one share sheet, one message | spec-author, measurement | COULD | NEW — NetDetailsScreen.kt:169-172 (no guard against a second chooser) |
| CC-28 | K1 | HF-2 step 2 | The phone refuses the clipboard write (maker restriction, managed work profile) | R2a: "A copy control copies the password and confirms it was copied" | Be told only what really happened: never a "copied" note when nothing was copied | spec-author | COULD | NEW — NetDetailsScreen.kt:163-167, 443-445 (toast queued after the write, no check) |
| CC-29 | K1 | HF-3 step 2 | No app can take the share, or the phone will not open the sheet | R2b: "A share control opens the phone's share sheet" | Know the share did not open, and still have copy as a way out | spec-author, measurement | COULD | NEW — NetDetailsScreen.kt:454 (`runCatching` swallows the failure); NetDetailsViewModel.kt:95-99 (event fired and password hidden first) |
| CC-30 | K5 | HF-3 step 2 | The sheet opened but nothing was sent (dismissed) | X-5-3: "net_password_shared" | Leave freely; the team must not count an opened sheet as a sent password | measurement | SHOULD | NEW — JOURNEY_MAP §3 edge (`net_password_shared` fires on open); SCREEN_HIERARCHY checklist |
| CC-31 | K6 | HF-1 step 4 | Slow network: backs out of the wait and taps the row again | X-5-2: "Read every time the screen opens" | Get a fresh wait each time, and never have an answer from the abandoned open land on the new screen | spec-author | COULD | NEW — JOURNEY_MAP §3 system back ("back abandons the read"); SC_DRAFT BA-14 |
| CC-32 | K9 | HF-2 step 3, HF-3 step 3 | The phone closes the app while the customer pastes or sends in another app | X-5-2: "never stored on the phone" | Come back to the wait and a fresh read, and if that read fails, the failure state, not a stale or blank screen | journey, spec-author | SHOULD | NEW — JOURNEY_MAP J-ADDS-PATH-STATE hf2-after, hf3-after; SC_DRAFT BA-11; PERSONA_BRIEF §3 budget phones |
| CC-33 | K4 | HF-2 step 3 | The password stays in the phone's copy memory (and the keyboard's history) long after | X-5-2: "Read every time the screen opens; never stored on the phone" (silent on the clipboard) | Paste it where they need it; the product owner decides whether it should be cleared later (PRD-08; meanwhile left to the phone, marked sensitive) | PRD owner, spec-author | SHOULD | NEW — SC_DRAFT INV-9; JOURNEY_MAP J-CLIP-PREVIEW |
| CC-34 | K10 | HF-2 step 2 | Android 13+ shows its own "copied" notice next to the app's | AC-3: "the password is on the clipboard and a short confirmation appears" | See one clear confirmation, not two that compete | ui-elements | COULD | NEW — JOURNEY_MAP J-CLIP-PREVIEW; BUILD_REPORT.F smoke capture 07 |
| CC-35 | K10 | HF-1 step 6 | An app-wide surface takes over while the details are open (general error screen from another call, forced update, logout, a tapped push) | PRD-SILENT | Never find the password still readable when they come back; start hidden | journey | COULD | NEW — CODE_TRUTH NetworkModule.kt:224-226 and AppViewModel.kt:49 (app-wide error navigation) |
| CC-36 | K12 | HF-1 step 2 | Taps one of the two shipped change rows thinking it shows the password | PRD-SILENT (X-4-1 keeps changing out of scope) | Tell viewing from changing at a glance; a wrong tap must not show them an older password from the change screen | copy, hierarchy | SHOULD | NEW — capture hf1-manage (three "net" rows together); CODE_TRUTH ChangePasswordViewModel.kt:36-39 (field filled from the in-memory copy) and RenewalRepository.kt:211 (copy can be old) |
| CC-37 | K11 | HF-3 step 3 | Sent to the wrong person, or later wants the guest off the net | PRD-SILENT | Know what they can do after a message cannot be taken back (PRD-09; meanwhile nothing on screen, the shipped change row stays their control) | PRD owner, hierarchy | COULD | NEW — PERSONA_BRIEF §5 guest fear; SCREEN_HIERARCHY H-FEAR-UNOWNED share |
| CC-38 | K11 | HF-1 step 7 | Shows and hides several times, or reopens the screen again and again | X-5-3: "net_details_opened, net_password_shown" | Do it freely; the team must read the counts as taps, not customers | measurement | COULD | NEW — NetDetailsViewModel.kt:59, 75 (event on every open and every show) |
| CC-39 | K12 | HF-1 step 6 | Screen reader is on: the shown password is read aloud in a room | G1: "The password is hidden until the customer chooses to see it" | Know the phone will speak it before they choose to show it; hidden state must not speak it | ui-elements | COULD | NEW — SC_DRAFT K-10, K-11 spoken keys; COMPONENT_SPEC hand-off accessibility |
| CC-40 | K12 | HF-3 step 2 | The message labels follow the customer's app language, but the guest reads another | PRD-SILENT | Send a message the guest can use whatever language they read; the values are always plain | copy | COULD | NEW — OUTPUT.md `netDetails.shareText` (hi/en); capture hf3-sheet |
| CC-41 | K3 | CC-05 | "Try again" or reopen tapped many times in a row | PRD-SILENT | Keep trying without the server turning them away for trying | backend | COULD | NEW — BUILD_REPORT.F server contract 5 (no rate limit assumed) |

## §3 Questions for the PRD owner

| PRD-n | CC ids | Question |
|---|---|---|
| PRD-07 | CC-19 | When the app cannot tell a customer's status (the status read failed or the phone is offline), should Manage show the "Net name and password" row or hide it? Safest meanwhile: hide it; the row shows only when the status is known to be in the PRD-01 window. |
| PRD-08 | CC-33 | Does a password left in the phone's copy memory count as "stored on the phone" (X-5-2)? Should the app clear it after some time? Safest meanwhile: leave it to the phone, marked sensitive so the phone hides its preview; no automatic clearing (it would break pasting on a slow handover). |
| PRD-09 | CC-37 | After a share, should the app tell the customer how to stop a guest using the net (changing the password)? Safest meanwhile: say nothing on the details screen; the shipped change-password row in Manage stays the customer's control. |

## §F Flags

- CC-BUILD-GAP CC-13: the pass-F screen turns a "password available" answer with an empty password into a ready screen (NetDetailsViewModel.kt:62-65). Owner: spec-author, backend. Found here, fixed in pass E.
- CC-CAPTURE-LABEL hf1-manage-en: flow.json titles the capture "Manage in English, with the new row", but its texts are all Hindi; the link note "Back to Manage, now in English" does not match the capture. Owner: operator (capture labels), journey (CC-11).
- No CC-NEW-NAME: every name used is the workflow's, the pass-F files' or the code's at c4fdfcd1.
