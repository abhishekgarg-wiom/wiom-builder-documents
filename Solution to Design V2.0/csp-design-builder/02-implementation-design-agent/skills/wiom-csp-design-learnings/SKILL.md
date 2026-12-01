---
name: wiom-csp-design-learnings
description: >-
  Design rules learned on CSP Availability R1 (v1 → v2 → round 3): confirms, transitions, status-first cards, menu pill and dot, block clashes, copy. Load with wiom-csp-app-screen-patterns before any CSP app design.
---

# CSP app design learnings (from CSP Availability R1, 17–19 Nov 2026)

R1 took three design rounds: v1 (17 Nov, board PMkJmdYgm8kCnp1EbJSmbp) → v2 (18 Nov, board 4Mru5YPu6Bjt96yT92DvYG, decisions V-1 … V-10) → round 3 (19 Nov, board N13e3B4YW7XhDMLs3kHU7G, decisions V-11 … V-16). Most of rounds 2 and 3 corrected the same few things. Apply these from the first draft of the next feature, so round 1 starts where R1 ended.

## How to use

1. Load with `wiom-csp-app-screen-patterns` and `wiom-design-ux`. Do CLAUDE.md Rule 0 first: every R1 surface extended a shipped one.
2. Each rule carries its source and status:
   - **SETTLED**: Vikash's direction as design owner. Gate V is still Ashish's.
   - **ASHISH**: departs from a screen-pattern rule or an open Q-n. Propose the R1 precedent, mark `OPEN: Q-n`, let Ashish decide.
   - **PRODUCT**: a ruling from Mukul (owner), Namrata (co-owner) or Dhruv (stay/supply).
3. Anything these rules do not cover: flag it, do not invent.

## A. What changed from v1 to round 3, and the lesson

| Area | v1 (17 Nov) | v2 (18 Nov) | Round 3 (19 Nov) | Lesson |
|---|---|---|---|---|
| Where he acts | Hub screen; status card with inline buttons; question inset → "जवाब दें" → answer step | Status screen = top bar + one scroll + sticky bar; answers are the bar's buttons (V-1, V-2) | same | Start from the screen-pattern skeleton. Never a separate question section. |
| Flow | One long form | One question per step: कब से → वजह → कब तक → confirm (V-1) | Step 1 has its own top bar, heading, body (R3-6) | One decision per step from day one. |
| Confirm | Card actions sent without a confirm | A confirm sheet before every commit (V-1) | Short yes/no confirms are pop-ups; confirms with facts, changes, choices or installs stay sheets (V-11) | Choose by content: yes/no → pop-up; facts → sheet. |
| After a commit | Toast + three outcome dialogs | Result state: "दर्ज हो गया" line + "होम पर जाएं" (V-1) | 1.2 s transition (tick + one line), then that state's own screen and buttons; no result card, no होम पर जाएं (V-12, V-15) | The new state is the confirmation. |
| Available | Status card with actions | Prompt + Tertiary "नया काम नहीं लेंगे" + read time | Tag, "आप काम के लिए उपलब्ध हैं", divider, right-aligned link "उपलब्ध नहीं"; no bar, no read time (V-13, V-15) | Nothing wrong → show the status and a small way out. |
| Headlines | "{end} तक नया काम नहीं आएगा" | same | "{end} तक आप⏎उपलब्ध नहीं हैं"; planned "{start} से⏎{end} तक आप⏎उपलब्ध नहीं हैं" (V-14, V-15) | Say his state, in आप form, not the system's effect. |
| Words | "नहीं, काम कर रहे हैं" · "हाँ, अभी काम नहीं कर पाएँगे" · "नया काम आने दें" | "मैं उपलब्ध हूँ, काम दें" · "मैं अभी उपलब्ध नहीं हूँ" · "मुझे समय और तारीख बदलनी है"; the same words on card, bar and confirm title (V-8, V-9) | Pop-up commit "हाँ उपलब्ध है" | First-person answers; one action, one name everywhere. |
| Menu row | "नया काम लेना या नहीं" + tag + date line | Like नेट बॉक्स's row: one line "मेरी उपलब्धता" + pill (V-4); ☰ ring + dot and row dot while an answer is pending (V-5); screen title = menu name (V-6) | same | Copy the nearest shipped pattern. |
| Pickers | Month grid + 30-minute chips | Android calendar, then clock; out-of-window days greyed; CTA disabled with the reason (V-3) | same | Use the platform pickers. |
| काम की स्थिति card | Status card with buttons + toast | R1 card with pink buttons; result on the card (V-8) | Second button Tertiary; no result card; full-screen transition (R3-8) | One Primary; the second action is a link. |
| Installs in the window | Separate step, not recorded (D-1) | Inside the confirm sheet, recorded | Two steps in one sheet: A the facts → B one choice per install (R3-7) | Facts first, then one choice per item. |
| Two cards | Hide the four positive verdicts (F-08) | One card while new work is off; the shipped card is not drawn (V-10) | Wiom's pause first; the quality block after he answers (V-16) | Never stack two blocking cards: sequence them. |
| Paused + plan | Showed his own end (D-2) | The joined end | same | Show the effective window. |
| System states | none | Offline (last copy + time, actions off), loading shimmer, not read (full page + reload), sending lock | Sending = the pop-up's Primary loading | Design all four states up front. |

## B. Rules for the next feature

1. **Skeleton.** A status screen is `WiomTopBar` (title = the menu row's name), one scrolling body, and a sticky bar when the screen exists to act. *V-1, V-6. SETTLED.*
2. **One decision per step.** Each step has its own top bar, heading and body, and the copy must agree between steps (R1 left steps 2–3 on an older top bar: F-7, round 3). *V-1, R3-6. SETTLED.*
3. **Answers are buttons, not a question block.** For a pause: Primary "मैं उपलब्ध हूँ, काम दें", Secondary "मैं अभी उपलब्ध नहीं हूँ". *V-2, V-8, V-9. SETTLED; the Primary choice (F-1) is ASHISH.*
4. **One action, one name.** The card button, the bar button and the confirm's title use the same words; a pop-up's commit is the yes-form ("हाँ उपलब्ध है"). *V-9, V-11. SETTLED.*
5. **Confirms by content.**
   - Yes/no with no facts → DS pop-up: `WiomDialog` Alert, neutral `WarningAmber` badge; title = the question in his words, body = why; Primary yes, Tertiary "वापस जाएँ", stacked. While sending, Primary loads and Tertiary is disabled.
   - Facts, "बदलें", choices or installs → bottom sheet.
   - A failed or not-needed send reopens the confirm sheet with the line and "फिर से भेजें".
   *V-11. ASHISH (Q-1, SP-12, SP-14). Open: the pop-up body gives the why, not the effect.*
6. **After every commit: transition, then the state.**
   - 1.2 s: green tick 40 dp + one `type.title.lg` line saying the new state or what changed; back and taps are swallowed.
   - Then the screen where he acted, in the new state, with that state's own buttons. No result card, no recorded line, no "होम पर जाएं", no toast.
   - Write a transition line for every commit type: available, break, time updated, plan removed, exit, reason changed (R1 missed the last one: F-6, round 3).
   *V-12, V-14, V-15. ASHISH (Q-7, SP-16).*
7. **Status-first cards.** Order: tag → headline in आप form → meaning bullets → facts with "बदलें" where editable → read time (none on Available) → actions in the bar. Available is only tag, headline, divider and a right-aligned small link. *V-13, V-15. SETTLED.*
8. **Headlines.** Say his state ("{end} तक आप उपलब्ध नहीं हैं"), not the system's effect ("नया काम नहीं आएगा"). Line breaks (⏎) go in the string as Figma draws them; a window over two days takes two lines. *V-14, V-15. SETTLED.*
9. **Platform pickers.** Android calendar, then clock, as two steps. Days outside the window are greyed; a time outside it keeps the CTA disabled with the reason. *V-3. SETTLED.*
10. **Entry points copy the nearest shipped pattern.** The menu row is built like नेट बॉक्स's: one line, the name and a pill — green "उपलब्ध हैं", orange "कन्फर्म करें", grey "ब्रेक पर हैं", grey "उपलब्ध नहीं हैं". A pending answer puts a ring and dot on ☰ and a dot on the row's icon until he answers. *V-4, V-5. SETTLED; menu wording (F-5, v2) and the ☰ dot (F-7, v2) are ASHISH.*
11. **Cards on a chip drilldown (काम की स्थिति).** If a card must act: one Primary plus the second action as a Tertiary link. They open the same pop-ups and sheets as the status screen; the transition covers the screen; the card then shows the new state. *V-8, R3-8. ASHISH (F-8 vs SP-21).*
12. **One card at a time.** While the feature's card shows, the shipped card it contradicts is not drawn, but Zones and other shipped content keep rendering. When a Wiom-side block and his own state clash, show first what needs his answer (Wiom's pause), then the next block (quality) after he answers. *V-7, V-10, V-16. SETTLED.*
13. **Items affected by a decision** (installs inside a break): step A shows the facts; step B gives one choice per item ("हम ही करेंगे" / give back to Wiom). The send is enabled once every item is chosen; Back returns to A. *V-15, R3-7. SETTLED.*
14. **System states on every surface.** *SP-18 … SP-20.*
    - Offline: the last copy with its time, actions disabled with "इंटरनेट आने पर बदल पाएंगे".
    - Loading: shimmer shaped like the final layout.
    - Not read: full page with reload; hide the content that depends on it.
    - Sending: Primary loading, nothing else tappable.
15. **Shipped screens stay.** Put every change behind one server switch: off means today's screens, and the shipped Maestro flows must still pass. Never add code to `TaskDrilldownScreen`. *V-7.*
16. **Framing.** *PRODUCT, Dhruv and Namrata, 18 Nov.*
    - Availability is general (is the CSP working), not "new work"; "no new work" is an outcome. The copy rewording is still open (F-6, v2).
    - The exit reason is intent only, never an Exit OS trigger.
    - Assume people are not planners: available or not, nothing more.
    - Keep the status (who, why, since) apart from the actions (the menu and status screen). R1's gap: no Available card on काम की स्थिति.

## C. Copy rules learned

- Hindi comes only from the strings file. Vikash's Figma copy goes in as drawn; typos are listed for the copy lane (`run/OUTPUT.md`), never fixed by hand. R1's list: भजें→भेजें, स्तिथि→स्थिति, हमे→हमें, बतायें→बताएँ, लिये→लिए, "नहीं ?", double spaces, की/कि, जाएँ/जाएं.
- After renaming an option, rename it everywhere. R1 kept "किसी और को" in a fact and a note after the choice was renamed (F-9, round 3).
- One phrase, one meaning on a screen: the shipped "काम रुका हुआ" and R1's "नया काम रुका हुआ" clashed (v1 F-03).
- Every new commit type needs its transition line and its failure line.

## D. How Vikash reviews (work this way)

- He redraws one flow in Figma and expects it carried to every flow and screen, then code that matches Figma frame by frame, then the APK, the review board and the dev MD.
- Ask decisions as concrete picks (he answered four at once). Ask only what only he can decide.
- Show every Linear or Slack message as a draft first; he trims it (round 3: he dropped the change summary and the status paragraph).
- Report contradictions as findings with their decider; never design around them. Use round-prefixed ids (R3-F5): R1's F-numbers collided across rounds.

## E. Open items from R1 to check on the next feature

Q-1 (pop-up vs sheet) · Q-7 (transition vs result) · SP-21 (actions on a chip drilldown) · F-1 (Primary on Paused) · F-2 (a bar without a Primary) · F-3 (tap counts over three) · the menu wording and pill · the ☰ dot · "नया काम" framing · round-3 F-5 … F-12. Decider: Ashish (Gate V and L). Product: Mukul.

## First-draft checklist

1. Rule 0 done; the closest shipped pattern named for every entry point.
2. Skeleton, one decision per step, answers in the bar.
3. Every confirm classified: pop-up (yes/no) or sheet (facts or choices).
4. Every commit: transition line, end state, failure line.
5. Status-first cards; Available kept minimal.
6. Headlines in आप form; one action, one name.
7. All four system states drawn.
8. No two blocking cards at once; clashes sequenced.
9. Shipped surfaces unchanged with the feature off.
10. Open items marked `OPEN: Q-n` with their decider.
