# PRD Trace: t5-net-details

> **In plain words** · Everything the PRD asks for, listed one line at a time, so nothing gets missed.
> - **What it says:** 25 points; 23 of them change what the customer sees. The customer opens Manage, finds their net name and password (hidden until they tap "show"), can copy or share it, and gets a clear message when it will not load or the Netbox cannot report it.
> - **What's still open:** 6 questions for the PM: when is a customer "active", can copy and share be used while the password is still hidden, does "two taps" include tapping "show", where "Help" goes, whether everyone linked to a connection sees the password, and whether the failure message also offers help.
> - **What you need to do:** nothing. The PM gets the questions.

Status: v2 · Source: source/PRD_NET_DETAILS.md v1.0 SHA-256 da73c5e41296 · Companions: none · Read: 2026-12-04 09:20 · Reader: prd-reader-agent
IDs: 25 · App-facing: 23 · Open: 0

## §1 Trace

| ID | Kind | Section | What it says | Actor | App | Shows | Status |
|---|---|---|---|---|---|---|---|
| G1 | GUARDRAIL | §2 | Private by default: The password is hidden until the customer chooses to see it. | customer | Customer | SEES | SETTLED |
| G2 | GUARDRAIL | §2 | Never wrong: The app never shows a password it is not sure of; if it cannot get it, it says so and offers help. | customer | Customer | SEES | SETTLED |
| R1 | STORY | §3 R1 | As a customer, I want to find my net name and password. | customer | Customer | DOES | SETTLED |
| R1a | MUST | §3 R1 | A "Net name and password" row in Manage opens a details screen. | customer | Customer | DOES | SETTLED |
| R1b | MUST | §3 R1 | The screen shows the net name, and the password hidden (dots) with a "show" control. | customer | Customer | SEES | SETTLED |
| R1 MUST NOT (i) | MUST-NOT | §3 R1 | Show the password before the customer taps "show". | customer | Customer | SEES | SETTLED |
| R2 | STORY | §3 R2 | As a customer, I want to give my password to someone. | customer | Customer | DOES | SETTLED |
| R2a | MUST | §3 R2 | A copy control copies the password and confirms it was copied. | customer | Customer | DOES | SETTLED |
| R2b | MUST | §3 R2 | A share control opens the phone's share sheet with the net name and password in one message. | customer | Customer | DOES | SETTLED |
| R3 | STORY | §3 R3 | As a customer, I want to know what to do when it doesn't load. | customer | Customer | SEES | SETTLED |
| R3a | MUST | §3 R3 | While loading, show that it is loading. | customer | Customer | WAITS | SETTLED |
| R3b | MUST | §3 R3 | If it fails, say so and offer "try again". | customer | Customer | DOES | SETTLED |
| R3c | MUST | §3 R3 | If this net box cannot report its password (older net boxes, see §5), say so and offer a link to Help. | customer | Customer | SEES | SETTLED |
| R3 MUST NOT (i) | MUST-NOT | §3 R3 | Show an old or guessed password. | customer | Customer | SEES | SETTLED |
| AC-1 | AC | §3 | Active customer opens Manage, taps "Net name and password": details screen shows the net name and the password as dots. | customer | Customer | SEES | SETTLED |
| AC-2 | AC | §3 | Tap "show": password shown; tapping again hides it. Leaving the screen hides it again. | customer | Customer | DOES | SETTLED |
| AC-3 | AC | §3 | Tap copy: the password is on the clipboard and a short confirmation appears. | customer | Customer | DOES | SETTLED |
| AC-4 | AC | §3 | Tap share: the phone's share sheet opens with one message holding the net name and password. | customer | Customer | DOES | SETTLED |
| AC-5 | AC | §3 | Server does not answer within C-01, screen open: it shows the failure and "try again". | customer | Customer | WAITS | SETTLED |
| AC-6 | AC | §3 | Net box that cannot report its password: screen says the password can't be shown for this net box and links to Help. | customer | Customer | SEES | SETTLED |
| X-4-1 | BOUNDARY | §4 | Out of scope: changing the net name or password; seeing connected devices; customers whose plan has run out (the row is shown only to active customers); any change to login. | customer | Customer | SEES | SETTLED |
| X-5-1 | OTHER | §5 | Source: one read from the server, GET net/details, returning ssid, password, and password_available (false for older net boxes). | server | Backend | NONE | SETTLED |
| X-5-2 | OTHER | §5 | Freshness: read every time the screen opens; never stored on the phone. | customer | Customer | WAITS | SETTLED |
| X-5-3 | OTHER | §5 | Analytics: net_details_opened, net_password_shown, net_password_copied, net_password_shared. | analytics | Customer | NONE | SETTLED |
| C-01 | CONFIG | §6 | Time to wait for the server before showing a failure: 10 seconds. | customer | Customer | WAITS | SETTLED |

## §2 Questions for the PRD owner

| ID | Where (IDs) | Question | Why the design needs it | Blocks |
|---|---|---|---|---|
| PRD-01 | R1a, AC-1, X-4-1 | PRD §4 says plan-run-out customers do not get the row; the Continuity OS (v2.0, lines 172 to 174 and 194) counts the 15 days after the plan ends as still active. Which is it: does the customer in the 15 days after the plan ends get the row? And what does a customer who is not active see in Manage: no row, or a row that explains? | The two sources disagree, so the entry cannot be designed for those customers until one is chosen. | R1a, AC-1 |
| PRD-02 | G1, R1b, R2a, R2b, AC-3, AC-4 | May the customer copy or share the password while it is still hidden, or only after tapping "show"? | G1 says hidden until the customer chooses to see it; R2 puts the password on the clipboard or in a message without saying whether "show" must come first. The design needs one answer. | R2a, R2b, AC-3, AC-4 |
| PRD-03 | Objective (§2), R1, AC-1, AC-2 | Does "two taps" mean reaching the details screen (Manage, then the row), or reaching the readable password (which needs a third tap on "show")? | Sets the success measure the design is judged by, and whether the password may ever be shown without that third tap, which G1 forbids. | — |
| PRD-04 | R3c, AC-6, G2 | Where does the "Help" link go? Today the customer app's help is chat. | The PRD names a link to Help but not its destination, so the design cannot say what the customer lands on. | R3c, AC-6 |
| PRD-05 | R1, R1b, R2, AC-1 | Several people can be linked to one connection (Customer Management OS v2.1 §4.3, CM-6). Do all of them see, copy and share the password, or only one? | The PRD says "the customer" and never says which linked person; the row's audience and G1 depend on it. | R1a, R2a, R2b |
| PRD-06 | G2, R3b, AC-5 | G2 says the app "offers help" when it cannot get the password; R3b and AC-5 offer only "try again". Does the failure message also offer Help? | Two rules differ on what the customer is offered after a failure. | R3b, AC-5 |

## §3 Terms the app will show

| Term | PRD meaning | PRD owner of the term | In the glossary? |
|---|---|---|---|
| Net name | The Wi-Fi network name (ssid) the customer connects a phone to | Test PM (Arjun) | No (glossary has Wi-Fi and Netbox, not this label) |
| Password | The Wi-Fi password of the customer's net box | Test PM (Arjun) | No |
| net box | The physical unit at the customer's home; "older net boxes" cannot report their password | Test PM (Arjun) | Yes, as Netbox: the glossary writes `Netbox` and bans "net box"; raised as TR-TERM |
| Manage | The place in the customer app that holds the new "Net name and password" row | Test PM (Arjun) | No |
| Help | The destination of the link when the password cannot be shown | Test PM (Arjun) | No |
| active customer | A customer whose plan has not run out; only they see the row | Test PM (Arjun) | No (see PRD-01) |
| show / copy / share / try again | The controls the customer taps | Test PM (Arjun) | No |

## §4 Companions

None received. The PRD says it has no open questions; the six questions above are the reader's own or the critic's.

## §F Flags

- TR-ID-EXTRA X-4-1 X-5-1 X-5-2 X-5-3: items with no ID in the PRD (§4 out of scope, §5 System Behaviour rows), added as rows so none is dropped.
- TR-TERM "net box" in the PRD against `Netbox` in the glossary; "net name" and "Manage" are not in the glossary. Copy lane to decide; not a PRD question.
- TR-UNSURE R1 MUST NOT (i): written as Shows SEES (the app withholds the password); no action of the customer is refused.
- TR-COMPANION-CONFLICT none. PRD-01 and PRD-05 name the Continuity OS and Customer Management OS as the other sources.
- TR-UNSURE R3b: Shows could be SEES or DOES; written DOES because it offers "try again".

## §G Revision log

v1 · 2026-12-04 09:00 · first trace (kept as PRD_TRACE.v1.md).
v2 · 2026-12-04 09:20 · X-5-3 App now Customer (the phone sends the events); PRD-01 reworded with both sources; PRD-04 to PRD-06 added.
