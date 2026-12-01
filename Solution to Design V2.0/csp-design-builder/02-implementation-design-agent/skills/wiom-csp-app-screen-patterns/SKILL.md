---
name: wiom-csp-app-screen-patterns
description: Screen-level structure rules for the Wiom CSP (Partner) app — skeleton, bottom action bar, one decision per step, when to use a bottom sheet, a pop-up or a toast, results, errors, offline and drilldowns. Load before designing, rendering or building any CSP app screen, together with wiom-design-ux.
status: DRAFT 0.1 (18 Nov 2026), pending review by Ashish Agrawal (Gate V). Not installed.
---

# CSP app screen patterns

Components tell you **what a button looks like**. This skill tells you **where things go on a screen and which surface to use**, so a new design reads like the rest of the CSP app.

The rules come from the shipped app (`origin/master` 354b60834, 13 Nov 2026), the app's own design docs (Constitution v2.1, Component Registry v1.1, `docs/design-system/DS_ALIGNMENT_PLAN.md`), the shared rulebook `wiom-design-ux` (`SKILL.md`, `design-rules.md`) and the Wiom DS component skills. Each rule names its evidence (section "Evidence index").

## How to use this skill

1. **Load it with `wiom-design-ux`** (both `SKILL.md` and `design-rules.md`) in every design, render, QA and build lane. This skill does not repeat them; it adds the app's screen structure. Also load `wiom-csp-design-learnings` (decisions and precedents from earlier CSP features) and, when building, capturing or handing off, `wiom-csp-build-review-handoff`.
2. **Study the screen you change first** (CLAUDE.md Rule 0): read its composable, look at its screenshot, name what changes and what stays.
3. **Apply every SP rule below.** Before handing over a screen, run the checklist at the end and record the result.
4. **A rule does not cover it → stop and flag it** for Ashish as a new pattern (DS plan decision D3; `docs/CLAUDE.md` Design Decision Rule). Never invent a layout pattern.
5. **Open decisions (Q-1 to Q-10)**: use the stated default and mark the spot `OPEN: Q-n`. Do not decide them. Where a row names an R1 precedent, show it to the reviewer as the proposal next to the default.

## Precedence

1. The PRD and the locked spec decide **what** happens. These rules decide **where and how it is shown**.
2. Constitution §12 guardrails are non-negotiable.
3. The shipped app is the reference for structure. Design skills decide component looks (DS plan D1, D2).
4. When two sources disagree, use the Q-default below and flag it. Do not pick a side yourself.

---

## A. Screen skeleton

**SP-01 · Full-screen skeleton.** A full screen is: top bar → one scrolling body → a **sticky bottom action bar** when the screen exists to make the user act. The bar holds the screen's main action and sits above the system navigation inset. The body scrolls under the bar; nothing the user must act on sits below the fold without the bar.
*Evidence:* `GuidedDateScreen` (Scaffold `bottomBar = GuidedBottomBar`), `ExitInitiateScreen` (Scaffold `bottomBar`), `NetBoxSwapIntroScreen` (bottom-aligned CTA), install-day screens 02 and 05. *Source:* `design-rules.md` CTAs "Sticky at bottom"; `wiom-cta` "Sticky vs inline placement".

**SP-02 · Top bar.** New screens use `WiomTopBar` (core/designsystem). Pushed screens have back. A flow the user can leave has close (✕) on the right. Help ("मदद") goes in the top bar where the flow has it.
*Evidence:* `GuidedTopBar` (back + ✕ + timer chip), `WizardTopBar` (back, ✕, मदद). *Source:* DS plan Check 16 (no `ModuleHeader` in new code); `design-rules.md` Pages. *See Q-4.*

**SP-03 · Information order.** Lead with what this screen is about, then the state or the one question, then what it means for the user, then the action in the bar. One headline per screen. Details that are not needed for the decision wait behind a tap (expand row, info sheet).
*Evidence:* install-day 02 (identity → status line → team → date with its effect), GROW-96 date step (one question card). *Source:* `wiom-design-ux` §12 Headline → Support → Benefit → CTA; `design-rules.md` "Progressive disclosure".

## B. Actions

**SP-04 · One Primary.** One Primary per screen and per sheet. At most two CTAs in a bar or a sheet: the Primary plus one Secondary or Tertiary. Side by side (Secondary left, Primary right) or stacked (Primary on top).
*Evidence:* install-day 02 (Secondary "आज हो नहीं पाएगा" + Primary "टीम चुनें"), GROW-96 date (Primary + Tertiary link, stacked). *Source:* `design-rules.md` "Max 2 CTAs", "One primary action per screen"; Constitution §7.

**SP-05 · The main action never sits mid-content.** In-content actions are only small contextual affordances on a row or card: call, "दिन बदलें" link, expand. A button in the middle of a card or a scroll is not allowed for the screen's main action.
*Evidence:* GROW-96 date card ("दिन बदलें" link inside the card; commit in the bar), install-day 02 (call row). *Source:* `wiom-cta` placement rule.

**SP-06 · Cards open; screens act.** Cards on Home and in lists carry no buttons. Tapping a card opens its full screen; the actions live in that screen's bottom bar.
*Evidence:* Component Registry v1.1 changes 1–2 (CTA line removed from cards), install-day 01 → 02. *Source:* Registry v1.1.

## C. Flows

**SP-07 · One decision per step.** Each step asks one thing. A task that needs several inputs is split into steps (full screens, or a sheet for a single pick), each with its own bottom bar. Never stack start, reason, end and a summary on one form.
*Evidence:* GROW-96 guided booking (address → date → team), `WithdrawFlowScreen` (input → confirm sheet → processing → success / failure), NetBox swap (intro → setup → photo → verifying → result). *Source:* `design-rules.md` "Progressive disclosure".

**SP-08 · Three taps.** From the screen where a decision starts to the committed action: at most three taps (open → choose → confirm). Fit SP-07 inside this by putting the choice in a sheet and the commit in a confirm sheet.
*Evidence:* install-day decline = "आज हो नहीं पाएगा" → reason → "यह वजह व्योम को बताएं" (3 taps). *Source:* Constitution §12 "≤ 3 taps to complete any action".

**SP-09 · Back, close, processing.** Back goes to the previous step. Close (✕) leaves the flow; if input would be lost, confirm first. While a commit is processing, back does nothing.
*Evidence:* `GuidedBookingFlow` (BackHandler steps back; `NotAcceptedSheet` on ✕), `WizardTopBar` (✕ and system back → `ExitDialog`), `WithdrawFlowScreen` (back blocked in PROCESSING).

## D. Bottom sheets

**SP-10 · What a sheet is for.** One short task over the screen where it started: pick a reason, a day, a date or a person; confirm a commit; read short info. A sheet has a title, at most two CTAs, and its commit CTA at the bottom of the sheet. Height hugs the content; full height only for long lists.
*Evidence:* 91 sheet composables in the app (pick 13, reason 10, confirm ~17, info 15, result 4); install-day 03, 04, 06. *Source:* `design-rules.md` Bottom Sheet; Registry §2.7 ACTION_SHEET; `wiom-bottomsheet` §4.

**SP-11 · Reason sheet.** The server's reasons, in the server's order, single select. Submit stays disabled until a pick (see Q-2). A note box appears only for a reason that needs one, directly under the picked row, with the server's minimum and maximum length.
*Evidence:* `GuidedReasonSheet` (two rows + "और वजहें", free text only when `requiresFreeText`), `ExitReasonSheet`, install-day 03. *See Q-8.*

**SP-12 · Confirm sheet.** Before a commit with consequences: title = the action in the user's words, body = its effect, Primary = the commit in words ("यह वजह व्योम को बताएं"), Secondary = back ("वापस जाएं").
*Evidence:* install-day 04; `WiomConfirmBottomSheet` (its doc: "used in place of AlertDialog for decisions that benefit from visual context"); `BookingCancelConfirmSheet`, `CustodyConfirmSheet`, `MarkLostConfirmSheet`, `PaymentConfirmSheet`. *See Q-1.*

**SP-13 · Never in a sheet.** Multi-step flows, forms with more than two text fields, long read pages. Those are full screens.
*Source:* `wiom-bottomsheet` §4 ("Long form · multi-step flow → Full screen"); `design-rules.md` ("only selection items + maximum 2 text input fields").

## E. Pop-ups (dialogs)

**SP-14 · A pop-up only to block.** Use a dialog only when the app must stop the user: force update, a permission, a blocker that must be cleared, leaving a flow mid-way. Not for the outcome of an action, not for a choice the user is making in a flow.
*Evidence:* 28 dialog composables vs 91 sheets; `ForceUpdateDialog`, `PendingConfirmationBlockerDialog`, `CallLogPermissionDialog`, `ExitDialog`. *Source:* `design-rules.md` Pop-Up ("blocker or optional, max 2 CTAs"); `wiom-dialog` §4. *See Q-1, Q-9.*

## F. Feedback and results

**SP-15 · Stay where you acted.** After an action, the sheet closes and the same screen shows the new state. No automatic jump back to Home. The user leaves when they choose.
*Evidence:* `TaskDrilldownScreen`; install-day 05. *Source:* Registry §2.11 "Post-action behavior".

**SP-16 · A committed decision ends in a readable result.** Show what was recorded, its effect, when, and a reference, as a result state of the screen (or a result screen at the end of a flow) with one CTA. A toast alone is not enough.
*Evidence:* install-day 05 ("आपने जो बताया, वह दर्ज हो गया है", time, booking number, "होम पर जाएं"); `WithdrawFlowScreen` SUCCESS step; `AssignedSuccessScreen`, `CustodySuccessScreen`. *Source:* `wiom-toast` §6 ("terminal outcome → dedicated result screen"). *See Q-7.*

**SP-17 · Toast = quick feedback to one tap.** Bottom of the screen, about 2 s, one at a time, new replaces old. An error toast may carry Retry.
*Evidence:* `ReturnFlowScreen` (error toast with retry), `WalletHomeScreen`. *Source:* Registry §2.6; `wiom-toast` §6.

**SP-18 · A failed send.** Show it where the action was taken (inside the same sheet or screen), say that nothing changed, keep what the user entered, and offer "फिर से भेजें". No separate pop-up.
*Evidence:* install-day 32 (inline line "वजह भेजी नहीं जा सकी, कुछ नहीं बदला; वजह रखी है" + "फिर से भेजें" + "वापस जाएं").

**SP-19 · No network, or the read failed.** Keep showing the last known content, with its time and the fact that there is no internet ("इंटरनेट नहीं है · जानकारी आज शाम 4:10 की है"). An action either queues, and the screen says so with a way to stop sending, or is disabled with the reason. A full-page error with retry only when there is nothing to show.
*Evidence:* install-day 23 (status line with the data time), 26 ("वजह सेव है, इंटरनेट आने पर अपने-आप जाएगी" + "भेजना रोकें"), 30 (decline disabled, "इंटरनेट आने पर बता पाएंगे"). *Source:* Constitution §12 ("every screen renders from local cache; network failure = full read capability"); Registry §2.10. *See Q-6.*

**SP-20 · Loading and empty.** Loading = shimmer that mirrors the final layout. Do not navigate to an empty page; an empty state is a neutral title and subtitle.
*Source:* Registry §2.10; `design-rules.md` Shimmer, Empty States.

## G. Drilldowns

**SP-21 · Chip drilldowns are read-only.** The assurance-strip drilldowns (connections, earnings, quality, काम की स्थिति) show data and carry no buttons in the body. To act, the user goes to the action surface; a navigation link out is allowed.
*Evidence:* `ChipDrilldownSheet` doc ("the body is read-only"). *Source:* Registry §2.11, §2.19.

**SP-22 · Action drilldowns.** A card's full screen: top bar, sections, sticky bottom bar with the state's actions; choices open in sheets (SP-10 to SP-12).
*Evidence:* `TaskDrilldownScreen`, install-day 02. *Source:* Registry §2.11. *See Q-3 for section styling.*

## H. Components

**SP-23 · Design-system components only.** Build new screens from `core/designsystem` (`WiomTopBar`, `WiomButton`, `WiomBottomSheet`, `WiomDialog`, `WiomToast`, list items, inputs). No raw Material components in feature code (DS plan Check 13: `ModalBottomSheet(`, `AlertDialog(`, `TopAppBar(`…), no legacy components (Check 16: `ModuleHeader`), rounded icons only (Check 15). A feature-specific sheet or dialog is fine when it is hosted in `WiomBottomSheet` / `WiomDialog` (DS plan 4B.1).

---

## Open decisions (Ashish) — use the default, mark `OPEN: Q-n`

| Id | Question | Default until decided |
|---|---|---|
| Q-1 | Confirming a commit: sheet (app: ~17 confirm sheets, `WiomConfirmBottomSheet`) or dialog (`wiom-dialog`: destructive confirm → Alert; app: 4 confirm dialogs; logout and remove-member exist both ways) | Confirm sheet (SP-12). R1 precedent (Vikash, 19 Nov, V-11): a DS pop-up for short yes/no confirms; sheets keep confirms with facts, choices or installs. Awaiting Ashish. |
| Q-2 | A CTA before the inputs are complete: shown disabled (app: install-day 06, GROW-96 reason sheet; Registry §2.7) or hidden (`design-rules.md`: "appear only when enabled") | Shown disabled |
| Q-3 | Read-only sections on an action screen: flat sections with dividers (Registry §2.19) or white rounded cards on a subtle background (install-day, GROW-96) | White cards, as the newest screens |
| Q-4 | Header: light `WiomTopBar` on new screens beside purple `ModuleHeader` screens (DS plan REPLACE) — accept the mixed look inside one journey? | `WiomTopBar` |
| Q-5 | Step indicator: long wizards show a progress bar (`WizardProgressBar` in installation, `PickupProgressBar` in pickup, both legacy); the two-step guided booking shows none; the DS offers `wiom-pagination` Bars. Which component, and from how many steps? | Follow the closest shipped flow: none for two steps; a progress bar for a long wizard |
| Q-6 | Where "no internet" shows: inline in the status line with cached content (install-day 23, 26, 30), a banner (Registry §2.10), a Persistent toast (DS plan §9 open), or a full-page error (`design-rules.md`) | Inline status line + cached content |
| Q-7 | Success of a terminal action: result state or screen, or toast (DS plan §9 open: "money success as a toast vs never toast") | Result state (SP-16). R1 precedent (V-12, V-15): a 1.2 s transition, then the state's own screen; no result card. Awaiting Ashish. |
| Q-8 | Free text in a reason: Constitution §12 "structured reasons only, no free text" vs GROW-96 sheet (free text where the server asks) vs R1 PRD R5g ("Other" may carry a note) | Only where the PRD or server asks, under the picked row |
| Q-9 | Dialog CTAs stacked or side by side (DS plan §9 open) | Stacked |
| Q-10 | Actions on a chip drilldown card: SP-21 says read-only; R1 put the answers on its काम की स्थिति card (V-8; one Primary + a Tertiary link since round 3) | Read-only (SP-21). R1 precedent awaiting Ashish. |

---

## Checklist — run before handing over any screen

Record each line as PASS, FAIL (with the fix) or N/A in the lane's report.

1. Rule 0 done: the composable read, the current screenshot seen, changed vs unchanged named.
2. Screen = top bar + scrolling body + sticky bottom bar (if the screen exists to make the user act). (SP-01)
3. The main action is in the bar, not mid-content. (SP-05)
4. One Primary; at most two CTAs per bar or sheet. (SP-04)
5. Each step asks one thing. (SP-07)
6. Count the taps from the starting screen to the commit: ≤ 3. (SP-08)
7. Each sheet is one short task with a title and its CTA at the bottom; no multi-step flow or long form in a sheet. (SP-10, SP-13)
8. No pop-up except a blocker. (SP-14)
9. After the action: same screen, new state; the decision ends in a readable result, not a toast alone. (SP-15, SP-16)
10. Failure shown in place with "nothing changed" and retry; offline keeps the last known content with its time and says there is no internet. (SP-18, SP-19)
11. No buttons in a chip drilldown body. (SP-21)
12. Only `core/designsystem` components; no raw Material, no legacy, rounded icons. (SP-23)
13. Anything not covered here or in `wiom-design-ux` is flagged for Ashish, not invented. Every open decision used is marked `OPEN: Q-n`.

---

## Evidence index

**Shipped code (`origin/master` 354b60834):** `feature/home/.../install/booking/guided/{GuidedBookingFlow,GuidedDateScreen,GuidedTopBar,GuidedReasonSheet}.kt` · `feature/home/.../ui/{ExitInitiateScreen,ExitStatusScreen}.kt` · `feature/home/.../install/ExitReasonSheet.kt` · `feature/home/.../install/booking/{DatePickerSheet,BookingCancelConfirmSheet}.kt` · `feature/netbox/.../swap/NetBoxSwapIntroScreen.kt` · `feature/wallet/.../WithdrawFlowScreen.kt` · `feature/netbox/.../ReturnFlowScreen.kt` · `feature/installation/.../components/{WizardTopBar,WizardProgressBar}.kt` · `feature/pickup/.../PickupComponents.kt` (`PickupProgressBar`) · `core/common/.../composables/{ChipDrilldownSheet,WiomConfirmBottomSheet,ModuleHeader,WiomButton}.kt`.

**App docs:** `docs/features/foundation/Constitution_v2.1.md` (§7, §8, §12) · `docs/features/foundation/CSP_App_Component_Registry_v1_1.md` (§2.6, §2.7, §2.10, §2.11, §2.19) · `docs/design-system/DS_ALIGNMENT_PLAN.md` (D1–D6, Checks 13–16, §9) · `docs/CLAUDE.md` (Design Decision Rule).

**Shared rulebook:** `00-shared/skills/wiom-design-ux/SKILL.md` (§4 CTA framework, §12 information hierarchy) and `design-rules.md`.

**DS skills:** `wiom-cta` (placement, sticky bar), `wiom-bottomsheet` §4, `wiom-dialog` §4, `wiom-toast` §6, `wiom-pagination` §3.

**Screens:** install-day hand-off APK screenshots `run/handoff/screens/01–43` (csp-install-day-cd8ccd pack) · GROW-96 Figma specs `docs/features/booking-decision-clarity/source/specs_doc_img/` (h2-address, h3-date, h4-accepted, h6-team, s-reason-date, s-change-day).

**Counts** (name scan of `origin/master`, 18 Nov 2026): 91 `*Sheet` composables (4 debug) and 28 `*Dialog` composables; of 62 screen files that draw their own `WiomButton`, 49 pin it to the bottom (the other 13 are camera, review or in-content action screens to check one by one).
