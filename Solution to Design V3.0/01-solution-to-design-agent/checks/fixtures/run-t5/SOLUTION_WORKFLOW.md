# Solution Workflow — t5-net-details

> **In plain words** · How "see my net name and password" will work in the customer app, step by step, before any screen is drawn.
> - **What it says:** from the chat, the customer taps the three dots, then a new row in the Manage list, and lands on one new screen with the net name and the password hidden as dots. One tap shows it, and they can copy it or share it with a guest in one message. If the details do not come in 10 seconds, the screen says so and offers to try again; if an older Netbox cannot give its password, it says so and points to Help.
> - **What's still open:** three small choices for you (what an older-Netbox customer still sees, whether switching to another app hides the password, and keeping today's two "change" rows as they are), and six questions with the PM, each with a guess the design uses meanwhile.
> - **What you need to do:** confirm the three journeys and answer the three choices, or accept all suggestions.

Status: CONFIRMED v2 by Test Builder, 2026-12-04 08:55
PRD of record: source/PRD_NET_DETAILS.md v1.0 SHA-256 da73c5e41296 · Trace: PRD_TRACE.md v2 · Apps: Customer · Builder: Test Builder
Built on: customer/CODE_TRUTH_REPORT.md 2026-12-04 08:38 · customer/SHIPPED_BASELINE.md 2026-12-04 08:37 · customer/PERSONA_BRIEF.md 2026-12-04 08:32 · PRD_CRITIQUE.md (round 2 PASS) · FIRST_IDEA.md v1 2026-12-04 08:36 (binds nothing; its 14 cases are placed in §8) · no DIRECTION lines

Citation key: `BL <screen> #n` = row n of that screen's table in customer/SHIPPED_BASELINE.md; `CT` = an evidence row of customer/CODE_TRUTH_REPORT.md, named by its file:line; `PB §n` = customer/PERSONA_BRIEF.md section n.

## §0 Review brief

An active customer finds the Wi-Fi name and password in the app in two taps, from Manage, and can show, copy or share it.

### 1. The problem

Customers forget the Wi-Fi password and call support to get it. The PRD names these calls as the cost to cut.

### 2. The objective

Fewer "what is my password" calls: the customer finds it in the app in two taps. Today it is not in the app at all.

### 3. Who the customer is

A home customer, Hindi first, on a budget Android phone. They want to add a guest's phone quickly and worry about the password being seen by others.

### 4. Jobs to be done

- **Functional:** When a guest asks for the Wi-Fi, I want the password in two taps, so I can connect them quickly.
- **Emotional:** When I open the password, I want it hidden until I choose, so I feel it is safe.
- **Social:** When family visit, I want to share the password in one message, so I can look in control.

### 5. Today's journey

1. The customer opens Manage from the chat menu.
2. There is no password row, so they call support. This is where it breaks.

### 6. The new journey

1. The customer opens Manage and taps the new Wi-Fi row.
2. The screen shows the name and the password as dots; "show", copy and share are one tap each.

### 7. How it helps

- Functional job: two taps to the password. Emotional job: hidden until shown. Social job: one-message share.
- Objective: fewer password calls. Support benefits most.

### 8. Decisions for you

None open.

**Decided already**
- The password is read fresh each time and never kept on the phone.

### 9. Risks and open items

- Who counts as an active customer: the PM.

### 10. Links

- Working prototype: the Review 1 prototype page.
- Technical details: below.


## §1 Who acts

| Actor | App | What they can do in this solution | PRD ids |
|---|---|---|---|
| Active customer (the person logged in to the app) | Customer | Open the details screen from Manage; show and hide the password; copy it; share it with the net name; try again after a failure; follow the Help link | R1, R1a, R1b, R2, R2a, R2b, R3, R3b, R3c, X-4-1 |
| Server | Backend | Answers one read with the net name, the password and whether this Netbox can report it | X-5-1 |
| Phone (system) | Android | Holds the clipboard; draws the share sheet | R2a, R2b |

Several people linked to one connection: who among them gets the row is PRD-05; meanwhile everyone who can open Manage today (CT ManageViewModel.kt:99-111 has no per-person gate).

## §2 What the user can be in

```mermaid
stateDiagram-v2
  [*] --> NotOffered: not an active customer (X-4-1)
  [*] --> RowInManage: active customer opens Manage (R1a)
  RowInManage --> Loading: taps the row (R1a, X-5-2)
  Loading --> PasswordHidden: details arrive, password available (R1b)
  Loading --> Failed: no answer in 10 s, or error (R3b, C-01)
  Loading --> CannotShow: password_available false (R3c)
  PasswordHidden --> PasswordShown: taps show (AC-2)
  PasswordShown --> PasswordHidden: taps again (AC-2)
  PasswordHidden --> Copied: taps copy (R2a)
  PasswordShown --> Copied: taps copy (R2a)
  Copied --> PasswordHidden
  PasswordHidden --> Sharing: taps share (R2b)
  PasswordShown --> Sharing: taps share (R2b)
  Sharing --> PasswordHidden
  Failed --> Loading: try again (R3b)
  Failed --> Help: Help link (PRD-06 held guess)
  CannotShow --> Help: Help link (R3c)
  PasswordShown --> [*]: leaves the screen, hidden next time (AC-2)
  PasswordHidden --> [*]
```

Copied returns to the state the customer was in before (hidden or shown). Sharing opens another app, which sends this app to the background: with DD-2's recommended (a) the customer comes back to the password hidden; with (b) to the state they left. The diagram draws the hidden case. Failed → Help is the held guess for PRD-06.

| State | What the user should understand in it (intent, never copy) | PRD ids |
|---|---|---|
| Not offered | Nothing new in Manage: the row is simply not there (meanwhile, per PRD-01's guess) | X-4-1, AC-1 |
| Row in Manage | There is a place for my net name and password, next to the things I already manage | R1a, AC-1 |
| Loading | The app is fetching my details right now; wait a moment | R3a, X-5-2 |
| Password hidden | This is my net name; my password is here but hidden until I choose to see it | R1b, G1, R1 MUST NOT (i), AC-1 |
| Password shown | I can read my password now; one tap hides it again | AC-2, G1 |
| Copied | The password is copied; I can paste it on the other phone | R2a, AC-3 |
| Sharing | My phone's share list is open with one ready message | R2b, AC-4 |
| Failed | The details did not come; nothing wrong is shown; I can try again | R3b, AC-5, C-01, G2, R3 MUST NOT (i) |
| Cannot show for this Netbox | My Netbox cannot give its password here; Help is where to go | R3c, AC-6, G2 |

No state of the PRD is left out: the server-side read (X-5-1) has no state of its own for the user beyond Loading.

## §3 Happy flows

### HF-1 · Find my net name and password

| App | Actor | Starts from | Ends in | PRD ids |
|---|---|---|---|---|
| Customer | Active customer | Chat screen, three-dot icon (BL chat #5) | Password hidden again after leaving | R1, R1a, R1b, R1 MUST NOT (i), G1, AC-1, AC-2, R3, R3a, X-5-2, X-5-3 |

Steps
1. customer — on the chat, taps the three-dot icon; Manage opens straight away, as today (BL chat #5, per DECISIONS D-8) — S-1
2. app — Manage shows the new "Net name and password" row among today's rows (R1a, AC-1; today's two change rows stay, DD-3) — S-2
3. customer — taps the row (R1a); this is the second tap of the objective (PRD §2, PRD-03) — S-2
4. app — the details screen opens and shows that it is loading; the details are read fresh, never from a copy on the phone (R3a, X-5-1, X-5-2); `net_details_opened` fires (X-5-3) — S-3
5. app — shows the net name, and the password as dots with a show control (R1b, G1, R1 MUST NOT (i), AC-1) — S-3
6. customer — taps show; the password is shown (AC-2); `net_password_shown` fires (X-5-3) — S-3
7. customer — taps again to hide it, or leaves the screen; next time the screen opens it starts hidden and reads fresh (AC-2, X-5-2) — S-3

How it moves the objective: the customer finds the details in two taps from the chat (the three dots, the row) instead of calling support (PRD §1, §2); the third tap on show is the PRD's own G1 (PRD-03).

```mermaid
flowchart TD
  A[Chat: taps three-dot icon<br/>S-1] --> B[Manage: new row<br/>S-2]
  B -->|taps row| C[Details: loading<br/>S-3]
  C --> D[Details: net name, password as dots<br/>S-3]
  D -->|taps show| E[Details: password shown<br/>S-3]
  E -->|taps again or leaves| D
```

### HF-2 · Copy the password for a new phone

| App | Actor | Starts from | Ends in | PRD ids |
|---|---|---|---|---|
| Customer | Active customer | Details screen, reached as in HF-1 steps 1–5 (chat three-dot, BL chat #5) | Password on this phone's clipboard, confirmation seen, pasted into another app on this phone | R2, R2a, AC-3, X-5-3 |

Steps
1. customer — on the details screen, password hidden or shown (copy works in both meanwhile, PRD-02), taps copy (R2a) — S-3
2. app — puts the password on the phone's clipboard and shows a short confirmation that it was copied (R2a, AC-3); `net_password_copied` fires (X-5-3) — S-4
3. customer — switches to another app on this same phone (a chat or SMS to the person, or a note) and pastes the password there, to send it on (R2 "give my password to someone"); the clipboard stays on this phone. Back in the app, the details screen shows dots if the password was hidden, and also if it was shown, under DD-2 (a) (going to another app hides it); under DD-2 (b) it shows the state they left — S-3

How it moves the objective: the customer passes the exact password on in a message without reading it out or retyping it, so no support call and no misread characters (PB §4, §7).

```mermaid
flowchart TD
  A[Details: password hidden or shown<br/>S-3] -->|taps copy| B[Copied confirmation<br/>S-4]
  B -->|pastes in another app on this phone| C[Back on details: hidden under DD-2 a<br/>S-3]
```

### HF-3 · Share the net name and password with a guest

| App | Actor | Starts from | Ends in | PRD ids |
|---|---|---|---|---|
| Customer | Active customer | Details screen, reached as in HF-1 steps 1–5 (chat three-dot, BL chat #5) | Phone's share sheet open with one message | R2, R2b, AC-4, X-5-3 |

Steps
1. customer — on the details screen, password hidden or shown (share works in both meanwhile, PRD-02), taps share (R2b) — S-3
2. app — opens the phone's own share sheet with one message holding the net name and the password (R2b, AC-4); `net_password_shared` fires (X-5-3) — S-5
3. customer — picks an app (for example WhatsApp) and sends; back in the app, the details screen shows dots under DD-2 (a) (opening another app hides the password), or the state they left under DD-2 (b) (G1) — S-3

How it moves the objective: the guest gets both details in one message, so neither the customer nor the guest calls support (PRD §1, §2).

```mermaid
flowchart TD
  A[Details: password hidden or shown<br/>S-3] -->|taps share| B[Phone share sheet, one message<br/>S-5]
  B -->|sends or comes back| C[Back on details: hidden under DD-2 a<br/>S-3]
```

## §4 Corner cases known now

| CC-n | Class | From | Trigger | PRD says | Outcome |
|---|---|---|---|---|---|
| CC-01 | K5 | HF-1 step 4 | The server does not answer within 10 seconds | R3b, AC-5, C-01, G2 | The details screen shows the failure and "try again" (S-3); no password, no stored copy. Meanwhile also a Help link (PRD-06 guess, S-6) |
| CC-02 | K5 | HF-1 step 4 | The server answers with an error | R3b, R3 MUST NOT (i) | Same failed state on the details screen (S-3); the customer is not sent to the app's general error screen (build note §10, item 3) |
| CC-03 | K6 | HF-1 step 4 | No network when the screen opens | R3a, R3b, X-5-2, R3 MUST NOT (i) | Loading, then the failed state with "try again" (S-3); the copy of the password the phone already holds for other features is never shown (CT RenewalRepository.kt:211, SessionManager.kt:985) |
| CC-04 | K2 | HF-1 step 4 | The answer arrives near the 10-second edge | C-01 | Before 10 s: the details; at 10 s: the failed state. The app's general 30-second network wait does not apply to this read (build note §10, item 4) |
| CC-05 | K5 | CC-01 | "Try again" fails again | R3b, G2 | The failed state again, with "try again" (and the Help link meanwhile, PRD-06); first-idea case 13 |
| CC-06 | K8 | HF-1 step 4 | The server says this Netbox cannot report its password (`password_available` false) | R3c, AC-6, G2, R3 MUST NOT (i) | The details screen says the password can't be shown for this Netbox and links to Help (S-3, S-6; destination is PRD-04); whether the net name still shows is DD-1; no password to show, copy or share |
| CC-07 | K9 | HF-1 step 7 | The customer leaves the screen with the password shown, then comes back | AC-2, X-5-2 | Hidden again; the details are read fresh (loading first). Whether sending the app to the background counts as leaving is DD-2 |
| CC-08 | K7 | HF-1 step 2 | A customer who is not active opens Manage | X-4-1, AC-1 | No row (S-2). Held guess for PRD-01: the row shows in the 15 days after the plan ends; no row for other statuses |
| CC-09 | K7 | HF-1 step 2 | A family member linked to the same connection opens Manage | R1, R2 (silent on which person) | Meanwhile (PRD-05): they see, copy and share it the same way |
| CC-10 | K12 | HF-2 step 1, HF-3 step 1 | The customer taps copy or share before show | G1, R2a, R2b | Meanwhile (PRD-02): copy and share work; the password never appears on the details screen without the show tap |

## §5 Screens and surfaces

| S-n | Name | App | New or extends | Flows | Entry points |
|---|---|---|---|---|---|
| S-1 | Chat screen (entry only, unchanged) | Customer | Extends chat (SHIPPED_BASELINE §chat), unchanged: its three-dot icon already opens Manage. Chat state (unchanged) | HF-1 | App open for a renewal customer (BL chat) |
| S-2 | Manage list, with the new row | Customer | Extends manage (SHIPPED_BASELINE §manage): one row added; today's rows, including the two change rows (BL manage #5, #6), stay (DD-3) | HF-1, CC-08, CC-09 | Chat three-dot icon (BL chat #5) |
| S-3 | Net name and password details screen (states: loading, password hidden, password shown, failed, cannot show for this Netbox) | Customer | New. Nearest shipped pieces: the name-and-password card with the eye toggle (SHIPPED_BASELINE §ssid-success #1) and the retry layout (§my-rewards, CODE ONLY) | HF-1, HF-2, HF-3, CC-01..CC-07, CC-10 | Manage row (S-2) |
| S-4 | Copied confirmation (short in-app message on the details screen) | Customer | New use of the app's snackbar pattern (CT WiomSnackbar.kt:23-60) | HF-2 | Copy on S-3 |
| S-5 | Phone share sheet with one message | Android (opened by the Customer app) | New for this path: today's share goes to WhatsApp first (SHIPPED_BASELINE §ssid-success #2); the PRD asks for the phone's share sheet (R2b), so that pattern is not reused | HF-3 | Share on S-3 |
| S-6 | Help screen | Customer | Extends help (SHIPPED_BASELINE §help), unchanged; the destination meanwhile (PRD-04) | CC-01, CC-05, CC-06 | Help link on S-3 |

No surface asks for, shows or promises money, or teaches the recharge model. S-1 is a chat state, unchanged.

## §6 Design decisions for the builder

### DD-1 · When an older Netbox cannot report its password, does the screen still show the net name?

Why open: AC-6 says the screen "says the password can't be shown for this net box and links to Help"; R1b says the screen shows the net name; the PRD is silent on whether the net name stays in that state — R3c, AC-6, R1b
Options:
- (a) Show the net name, then the line that the password can't be shown, and the Help link — the customer still gets half of what they came for (a guest can find the right network); one more element on the state; the net name comes from the same server answer, so G2 holds
- (b) Show only the line and the Help link — simplest state; the customer loses the net name too and is fully stuck
Recommendation: (a) — the net name is sure (the server sent it), so G2 is kept; the customer's fear is "if it does not show, I am stuck again and must call" (PB §5, §7), and the app already shows the net name elsewhere (BL chat #6)
Board: yes (shows on a screen)
PRD ids: R3c, AC-6, R1b, G2
Ruling: pending

### DD-2 · Does sending the app to the background (home button, another app) hide a shown password, like leaving the screen does?

Why open: "Leaving the screen hides it again" — AC-2; the PRD does not say whether switching away from the app counts as leaving
Options:
- (a) Yes: going to the background hides it; back in the app it shows dots — the phone's recent-apps preview never shows the password (today nothing protects it, CT: no FLAG_SECURE). Copy and share both take the customer to another app, so after either they come back to dots and tap show again if they want to read it; the clipboard and the sent message are not affected
- (b) No: only leaving the details screen hides it — after copying or sharing they come back to the password still shown if it was shown; it stays visible in the recent-apps preview
Recommendation: (a) — G1 "private by default"; the customer fears someone looking at their phone (PB §5); copy and share have already done their job when the customer leaves, so hiding on return costs at most one tap
Board: no (no_board: both options draw the same hidden and shown states; only when the app returns to them differs)
PRD ids: AC-2, G1
Ruling: pending

### DD-3 · Do today's two Manage rows that change the net name and the password stay as they are, next to the new row?

Why open: R1a adds "a 'Net name and password' row in Manage"; the PRD is silent on today's "net name" and "net password" rows, which open change screens (BL manage #5, #6), and changing them is out of scope (X-4-1)
Options:
- (a) Keep both change rows exactly as they ship and add the new row near them — nothing the customer knows moves; three rows mention "net", so the words must tell viewing from changing (language and copy work)
- (b) Fold them: the new row only, and the change screens move behind it — fewer rows; moves two shipped rows and adds change actions to the new screen, which the PRD keeps out of scope (X-4-1)
Recommendation: (a) — per DECISIONS D-8 (keep today's entry points; add the new action inside today's screen); the PRD keeps changing the name and password out of scope (X-4-1); the row's place in the list is set later with the screen's order
Board: yes (shows on a screen)
PRD ids: R1a, X-4-1
Ruling: pending

## §7 Questions for the PRD owner

| PRD-n | Question | Owner | Blocks | Meanwhile |
|---|---|---|---|---|
| PRD-01 | The PRD shows the row only to active customers; the company's continuity rule (Continuity OS v2.0, LOCKED, owner: Satyam, l.172-174, l.194, §5.7) keeps app access in the 15 days after the plan ends and says that time must not feel like a punishment. May the row be hidden in those 15 days? And does a customer who is not active see no row, or a row that explains? | Arjun (PM) | R1a, AC-1 | Held guess: the row shows for an active customer and in the 15 days after the plan ends; for any other status there is simply no row (CC-08). Who counts is read from the customer status Manage already holds (CT ManageViewModel.kt:99-111) |
| PRD-02 | May the customer copy or share the password while it is still hidden, or only after tapping show? | Arjun (PM) | R2a, R2b, AC-3, AC-4 | Copy and share work while hidden; the password never appears on screen without the show tap (HF-2, HF-3, CC-10) |
| PRD-03 | Does "two taps" mean reaching the details screen (Manage, then the row), or the readable password (a third tap on show)? | Arjun (PM) | — | Two taps to the screen (three dots, then the row); show is the third (HF-1) |
| PRD-04 | Where does the Help link take the customer? Today Manage's Help row opens a Help screen whose main action dials support (SHIPPED_BASELINE §help); support chat is reachable only by going back. | Arjun (PM) | R3c, AC-6 | The shipped Help screen, unchanged (S-6). The first idea guessed the support chat before the app was read; no Manage link into chat exists today (CT RenewalNavGraph.kt:171-174) |
| PRD-05 | Several people can be linked to one connection (Customer Management OS v2.1 §4.3, CM-6). Do all of them see, copy and share the password, or only the person who booked? | Arjun (PM) | R1a, R2a, R2b | Everyone who can open Manage sees it the same way (CC-09) |
| PRD-06 | When the details fail to load, does the screen offer "try again" only, or "try again" and Help? (G2 says the app "offers help"; R3b and AC-5 say only "try again".) | Arjun (PM) | R3b, AC-5 | "Try again" and a Help link to the same destination as PRD-04 (CC-01, CC-05) |

No new question: the three code-truth clashes and the unread backend are placed as backend contracts and build notes (§10), because the PRD itself settles each (X-5-1, X-5-2, C-01).

## §8 Trace map

| PRD id | Covered by | Note |
|---|---|---|
| G1 | HF-1, HF-2, HF-3, CC-07, CC-10, S-3 | Dots until show; DD-2 on backgrounding; PRD-02 on copy and share while hidden |
| G2 | CC-01, CC-03, CC-05, CC-06, S-3 | Never an old password; Help offered (PRD-04, PRD-06) |
| R1 | HF-1, S-2, S-3 | |
| R1a | HF-1, CC-08, S-2 | Entry through the shipped three-dot icon (BL chat #5); DD-3 |
| R1b | HF-1, S-3 | |
| R1 MUST NOT (i) | HF-1, S-3 | |
| R2 | HF-2, HF-3, S-3 | |
| R2a | HF-2, CC-10, S-4 | |
| R2b | HF-3, CC-10, S-5 | Phone share sheet, not today's WhatsApp-first share |
| R3 | HF-1, CC-01, CC-02, CC-03, CC-05, CC-06, S-3 | The loading step is in HF-1; failures are corner cases |
| R3a | HF-1, CC-03, S-3 | |
| R3b | CC-01, CC-02, CC-03, CC-05, S-3 | PRD-06 |
| R3c | CC-06, S-3, S-6 | DD-1; PRD-04 |
| R3 MUST NOT (i) | CC-01, CC-02, CC-03, CC-06, S-3 | Build note §10 item 5 |
| AC-1 | HF-1, CC-08, S-2, S-3 | PRD-01 |
| AC-2 | HF-1, CC-07, S-3 | DD-2 |
| AC-3 | HF-2, S-4 | |
| AC-4 | HF-3, S-5 | |
| AC-5 | CC-01, CC-04, CC-05, S-3 | |
| AC-6 | CC-06, S-3, S-6 | |
| X-4-1 | CC-08, S-2 | Out-of-scope items in §9 |
| X-5-1 | OUT — server read; app's side is HF-1 step 4 and backend contract §10 item 1 | Not app-facing |
| X-5-2 | HF-1, CC-03, CC-07, S-3 | Build note §10 item 5 |
| X-5-3 | HF-1, HF-2, HF-3 | Four events fired by the app |
| C-01 | CC-01, CC-04, S-3 | Build note §10 item 4 |

First idea's 14 cases, placed: 1 HF-1 · 2 HF-1 · 3 HF-1 and CC-07 · 4 HF-2 · 5 HF-3 · 6 HF-1 (loading step) · 7 CC-01 · 8 CC-06 · 9 CC-08 (PRD-01) · 10 CC-10 (PRD-02) · 11 CC-06 and S-6 (PRD-04; guess changed from chat to the shipped Help screen, see §7) · 12 CC-09 (PRD-05) · 13 CC-05 (PRD-06) · 14 HF-1 (PRD-03). None out of scope. The first idea's choice on an automatic hide timer is out of scope with no decision item: the PRD makes no such rule (§9, first row of its own).

## §9 Out of scope

| What | Why (PRD id or boundary) | Who owns it |
|---|---|---|
| Changing the net name or password (the shipped change screens stay untouched) | X-4-1 | Not this PRD |
| Seeing connected devices | X-4-1 | Not this PRD |
| Customers whose plan has run out (beyond PRD-01's answer) | X-4-1 | Arjun (PM) |
| Any change to login | X-4-1 | Not this PRD |
| The server read itself (`GET net/details`, `password_available`) | X-5-1; backend | Backend, wiom-tech/customer-java |
| Removing the copies of the password other features already keep (booking cache on disk, session copy in memory) | X-5-2 covers this screen's read; those copies serve chat and Wi-Fi connect (CT SessionManager.kt:985, RenewalDataStore.kt:26) | Engineering (customer app) |
| An automatic hide timer while the screen stays open (the first idea's open choice; not designed, no decision asked) | No PRD rule asks for it: AC-2 sets when the password hides | Builder, if wanted later |
| Blocking screenshots | No PRD rule asks for it | — |
| A QR code on the details screen | Not in the PRD (today's QR screen stays as it ships) | — |

## §10 Build notes

Mock data per happy flow (the prototype mocks the server read; it is labelled a mock and never presented as shipped):
- HF-1: an active customer; read answers net name "Sharma Home", a 12-character password with look-alike characters (O/0, l/1, PB §4), `password_available` true, within 2 seconds.
- HF-2: the same answer; clipboard holds exactly the password.
- HF-3: the same answer; the share message holds the net name and the password in one text.

Scenarios per known corner case: CC-01 no answer for 10 s; CC-02 the read returns a server error (500); CC-03 airplane mode on open; CC-04 answer at 9.5 s and at 10.5 s; CC-05 two failures in a row; CC-06 `password_available` false (password empty or null); CC-07 show, leave, come back; CC-08 a customer in the 15 days after the plan ends, and one with a refund order; CC-09 a second linked person logged in; CC-10 copy and share with the password hidden.

Server contracts the app assumes (each a flag for backend, never faked as shipped):
1. `GET net/details` returning `ssid`, `password`, `password_available` (X-5-1). Today the app calls `WgPolicy/GetWifiDetails?nasid=`, which returns `ssid` and `password` only (CT CustomerApiService.kt:82-85, RenewalModels.kt:139-150). Whether `net/details` exists, or is a rename, is unverified: backend repo wiom-tech/customer-java not read (CD-UNVERIFIED).
2. For an older Netbox, `password_available` false, and the password field empty; unverified what the server returns today (CD-UNVERIFIED).
3. The read's error codes. The new path must be added to the app's exempt list so a server error stays on the details screen instead of sending the app to the general error screen (CT NetworkModule.kt:71-77, 224-226).

App-side notes (no person needs to rule; the PRD settles each):
4. A 10-second limit on this one read (C-01); the app's general network wait is 30 s (CT NetworkModule.kt:247-249).
5. Read on every open; never read from or written to the in-memory store or the booking cache; on failure show nothing old (X-5-2, R3 MUST NOT (i); CT RenewalRepository.kt:211 keeps an earlier value on failure, so the new screen must not use that path).
6. The show state is held on the screen only and resets on leaving (AC-2); not carried across leaving the way the change-password field keeps it (CT ChangePasswordScreen.kt:72).
7. Four events, new names in the existing analytics layer (X-5-3; CT Events.kt; none of the four exists today).

## §F Flags

- SW-SHIPPED-CONFLICT source: PRD X-5-1 names `GET net/details` with `password_available`; the app calls `WgPolicy/GetWifiDetails` without it. Placed as backend contract §10 item 1. Owner: backend (wiom-tech/customer-java). Nothing for the builder to rule: the PRD settles it.
- SW-SHIPPED-CONFLICT stored: PRD X-5-2 "never stored on the phone"; the app keeps the password in memory and a booking-time copy on disk. Placed as build note §10 item 5 for this screen; other features' copies in §9. Owner: engineering (customer app).
- SW-SHIPPED-CONFLICT timeout: PRD C-01 10 s against the app's 30 s network wait. Placed as build note §10 item 4. Owner: engineering (customer app).
- SW-PRD-SILENT backend for older Netboxes (CD-UNVERIFIED): what the server returns when a Netbox cannot report its password. Backend contract §10 item 2. Owner: backend (wiom-tech/customer-java).
- SW-DD-OPEN DD-1, DD-2, DD-3: owner builder.

## §G Revision log

v1.r0 — 2026-12-04 08:55 — first workflow: 3 happy flows, 10 corner cases known, 6 screens and surfaces, 3 decisions, 6 PM questions carried (none new).
v2.r0 — 2026-12-04 09:10 — critic round 1 (PUSHBACK 2): W-1 HF-2 step 3, end state and objective line restated (paste into another app on the same phone); W-2 HF-2/HF-3 last steps, the §2 note and DD-2 options now say what backgrounding does after copy and share; A-1 Failed → Help in §2; A-2 auto-hide timer its own §9 row; A-3 15-day row labelled the held guess for PRD-01, with owner Satyam named. v1.r0 kept as SOLUTION_WORKFLOW.v1.r0.md.
