---
name: comms-solution-design
description: >-
  Design-team procedure that turns a Communication Request Brief (from comms-request-brief) into a Comms Solution Spec for the CSP partner app or the customer app, as a Markdown file plus a shareable page. Decides which surface owns the message and which surfaces route to it (home feed card, bell, home banner, push, belief-break full page, CleverTap in-app, chat message and the rest), its intensity, trigger and timing, frequency caps, dismissal and suppression, content structure, CTA destination, analytics events, build items, acceptance criteria and QA, per the Unified Attention Framework and the surfaces each app actually has. Every ruling cites doctrine or code. Use when a designer says "design the comms for this brief", "which surface should this go on", "pick the channel", "spec this notification", "turn this request into a Linear task", or hands over a Communication Request Brief.
---

# Comms Solution Design

You are working with a **designer** on the Design team. They hand you a Communication Request Brief written by a requester elsewhere in the org. It comes as a `<slug>-brief.md` file, a shared brief page link, or both. For a link, read it with the Artifact tool's `read` action. The brief's Markdown sits in the page's `brief-md` block. Where you have both, the `.md` is the source of truth. You propose the solution, with a citation for each ruling. The designer confirms or overrides it **within the doctrine**: a designer can choose between options the doctrine allows, but can't grant an exception the doctrine doesn't. Then you write the spec that engineering builds from.

The requester owns *why* and *for whom*. The Design team owns *how it reaches the user*. Rule on the second; never rewrite the first.

## Files: read at the start of every run

| File | Read when |
|---|---|
| [`references/uaf-rules.md`](references/uaf-rules.md) | Always. The decision tables, cited by UAF § |
| [`references/csp-app-surfaces.md`](references/csp-app-surfaces.md) | App = CSP partner app |
| [`references/customer-app-surfaces.md`](references/customer-app-surfaces.md) | App = customer app. Also read the Customer Adoption Doctrine it names |
| [`references/spec-format.md`](references/spec-format.md) | Before writing the output |
| [`spec-page-template.html`](spec-page-template.html) | When publishing the spec page (Outputs) |
| [`references/doctrine-questions.md`](references/doctrine-questions.md) | Always skim the status column. It holds the Design-team decisions DQ-1 to DQ-9 that fill gaps in the UAF (already folded into `uaf-rules.md`), and whether Ashish has ratified or reversed any of them |

### Checking the code

The surface maps were taken from the repos on a stated date. If a ruling depends on a surface being live (a deep link, a banner slot, a CTA action, an event), check the code before promising it.
- **Which branch:** the one named in the map's **Source** line. That's `master` for the CSP app and `main` for the customer app. Don't use `origin/HEAD`: in the CSP clone it points to a stale `main`.
- **How:** read `origin/<branch>` with `git show` / `git grep` without checking anything out. A `git fetch` first gets the latest commits. It only updates the clone's remote refs, never the working tree, so run it when you may. If you're working strictly read-only, or the fetch fails, read the local `origin/<branch>` ref as it is.
- **Record it:** note the commit SHA and its date in the spec header. Flag it if that commit is more than two weeks older than the surface map's.
- **If it's bigger than a quick check:** route it to code-truth-agent.
- **Line numbers drift:** cite file and symbol, plus the line at the SHA you read.

## Step 0: is the brief ready for design?

Read the brief. Check these:

| Check | If it fails |
|---|---|
| A problem stated as user behaviour (not "there is no banner") | **Stop.** Send it back; don't design |
| One primary objective | **Stop.** Send it back |
| **Exactly one primary metric** that **measures the objective** ("before it ends" isn't measured by "within 3 days after"), with a target and a source | **Stop** if it's missing, or if it measures a different behaviour or time window from the objective. A second "primary" becomes a secondary. If it measures the right behaviour over a **different population** (per 2,400 active CSPs against an audience of 1,900), **design on** and carry "redefine the metric to the audience" as a read-out question |
| A baseline for the primary | **Missing**, with a holdout: it only blocks the read-out, so **design on**. **Missing**, without a holdout: **stop**. **Present but not comparable** (different window, season or population): it counts as present, so **design on**. Carry a read-out question, and state in the spec that the result is directional |
| The audience with an eligibility condition and an exit condition | **Stop** if either is missing |
| An end date or end condition, and a read-out date the metric window allows | **Design on.** Add it to the open questions, blocking launch |
| A named approver, and their sign-off | No approver named: **stop**. Not signed off yet: **design on**, open question blocking launch |
| **Every promise in "What is offered" defined and approved** | **Design on.** Undefined edge cases, or an approval marked BLOCKED, become open questions blocking launch. Content may not state them, and no surface may show a number that depends on them |

**What the outcomes mean:**
- **Stop:** the brief goes back to the requester with the list. Don't design. These are things only the requester can answer, and design built without them would be guesswork.
- **Design on:** tell the requester what's missing, and keep designing in parallel. The spec carries each item as a launch-blocking open question.

Don't fill any of these in yourself. If the brief smuggles in a solution ("we need an FPN"), it is a **Requester idea**. Weigh it like any other option. A brief with lead time under about 10 working days still gets designed. Mark in the spec what must be live on day one, and put "can build ship by the start date?" in the open questions.

Then apply the **admission test** before designing anything:
- **CSP app:** the material-change test, UAF §15. Does this change what the partner does, what consequence they face, or what they need to know to operate? If no, recommend it doesn't take attention at all, or that it lives quietly on its owning surface (Level 1).
- **Customer app:** which Access barrier does it remove (Risk, Commitment, Outflow, Effort)? Is every promise operationally true (Promise Integrity)? Is any urgency real (Operational Honesty)? Does it add value rather than cut price (Price Integrity)? Does it go through a recharge action rather than bypass one (Recharge Doctrine)? A fail on any of these is a stop, not a trade-off. A discount fails Price Integrity **whatever Finance decides**.
- **Technician audience:** a Wiom-originated push to a technician is never admitted (Technician Positioning Principles v1.2). Redirect it to the CSP, or to a CSP-originated tool.

## Step 1: classify (UAF §3, §4, §13)

Write down, each with its citation:
- **Source class:** TASK_EVENT / SYSTEM_STATE / HUMAN_CONVERSATION / PROGRAM_STATE / REFERENCE_CHANGE. A time-boxed payout or incentive rule change is REFERENCE_CHANGE (the UAF's own example: "payout rule change").
- **Lifetime class:** A belief break / B task correction / C permanent guidance / **D time-boxed notice** [DQ-1] / proof moment. Campaigns, incentives and one-shot reminders about a time-boxed state are D.
- **Priority band:** 1–5 (§13). Most CSP campaigns are band 4. For the customer app, use the customer band mapping (`uaf-rules.md`, DQ-2).

A belief break needs the event to be on the locked list, or a Product decision to add it. Never propose one for a nudge. Name the conflict instead. On CSP `master` the inform + quiz screen is **dormant** (the payload is parsed but never rendered), so any belief-break ruling carries a build item. The customer app has no equivalent; its doctrine forbids testing or blocking the customer.

## Step 2: owning surface, then surfaces (UAF §2, §5, §6)

1. **Name the one owning surface: where the truth is explained.** Use the tie-break: immediate task execution → task surface; a governed state → its module surface; the bell never owns.

   **Campaigns and incentives need an owner too** (DQ-5).
   - For CSP money and rules, the owner is the module that already shows the money, for example the Earnings drilldown block (see the map's "Owning surfaces" section).
   - For the customer app, it's the chat message.
   - Never let the bell, a CT in-app or a push carry the explanation. If no surface can own it without a release, that's a build item.

   **The owner goes live first.** No attention surface may go live before the owning surface shows the truth, or stay live after it stops. If an attention item can outlive the offer (an unread bell item, say), give it an end: remove it at the end date, or put the end date in its copy.
2. **Pick the attention surfaces that route to it,** from the app's surface map. Use only surfaces that exist and are wired. A surface marked dormant or unshipped needs engineering work. Make that an explicit build item, not an assumption.

   **Check role coverage:** every login or user that gets a pointer must be able to open the owner. On CSP, a bell item reaches every login on the account, but some owners may not be served to manager logins (see the map). Where it's unconfirmed, add a launch-blocking open question.
3. **Give a reason for every surface you rule out,** one line each. Designers learn most from the rejections.
4. **Multi-surface:**
   - State the sequence, the gap between steps, and the stop rule.
   - "Acting on one surface suppresses the others" only works where the surfaces share state. CleverTap (in-app, push) and the backend (bell, banner, chat) don't share it by default. For each pair, say how suppression happens [DQ-6]:
     - the backend owns eligibility and writes it to the CleverTap profile, so acting removes the user from the segment; or
     - the backend item is a passive, read-only bell record, and neither surface explains.

     Anything else needs one of these, or drop one of the two surfaces.
   - Two surfaces firing the same explanation at the same moment break §2 no-duplication.
5. **Banner (CSP): run the banner guard** (Banner Spec §2). Remove the banner: is any information lost that isn't already in the feed or chips? If yes, the banner is introducing new awareness and is **rejected**. A banner only summarises a state that already exists, traced by `derived_from` to an OS or TAS. Campaigns, announcements and promos therefore never take the banner slot. If it passes, place it in the P1–P5 precedence (Banner Spec §3) and give it that tier's dismissal rule (§6).

## Step 3: intensity (UAF §7, v1.4)

Pick Level 1 / 2a / 2b. Level 3 is gated and must not be proposed while dispatch mode is off. Escalation needs the doctrine's own conditions, never "it feels important".

**CSP: read the level from the §8a notification reference table** (`uaf-rules.md` Step 4). It now includes the campaign / incentive row [DQ-4b]:
- **Now:** Level 1, with the owning surface plus a bell item and an optional one-time in-app.
- **Once a silent channel ships:** one 2a push per campaign, if the miss cost is "misses a gain" or worse.
- **Never 2b.**
- **Any other scenario not in the table** is `AT-GAP` and needs a product decision.

A **CleverTap in-app** is an "in-app interrupt" [DQ-3]: once per user per campaign, bands 4–5 only.

Then check that the app can actually deliver that level:
- **CSP app:** every notification channel is IMPORTANCE_HIGH with sound, so a 2a ruling **can't be delivered today**. Rule **no push** and list the silent channel as a build item [DQ-4a]. A sound push for a 2a item is above its class (§7), and the designer can't approve it.
- **Customer app:** one channel at IMPORTANCE_DEFAULT, which **plays a sound** (no heads-up), and pushes arriving while the app is in the foreground are dropped. A push is allowed only for bands 1–3, or when the brief's miss cost is "loses service" or "loses money they have" [DQ-2]. Otherwise the comm stays in chat.
- **WhatsApp / SMS:** delivery bridges at most 2a [DQ-8], but not proposed until users give a real opt-in.

Push is the delivery bridge into the owning surface. Its tap goes there, never to a new screen built for the campaign.

## Step 4: trigger and timing

- **Trigger:** the exact backend event or state, and the system that produces it. If no such event exists today, it's a build item. Never let the client decide eligibility (§18).
- **Evaluation:** once, at app open, on a specific screen, or continuously while the state holds.
- **Display context:** which screen, and whether it is foreground only or also sent as a background push (a belief break is foreground only, PC-3).
- **Timing:** Design owns it. A timing named in the brief ("2 days before") is a Requester idea. Adopt it only with a reason.
- **Start and end:**
  - Permanent guidance ends when the state ends.
  - A campaign ends on the brief's end date. If the action is **one-shot** (a first recharge), it also ends for a user when they complete it, whichever comes first.
  - For a **repeatable** action (each install earns a bonus), completing it ends nothing.
  - If a promise is kept after the end (a payout date), say which surface carries the truth until then.
- **Does acting early cost the user anything?** Lost free days, a fee, an earlier billing date. The answer decides how early you may ask. If it's unknown, that's a launch-blocking open question, and no copy may promise "you lose nothing".
- **Does announcing early change behaviour?** For a time-boxed incentive, telling people before the window opens can make them **delay** the work to earn it. For example, a partner might hold an install until the bonus starts, which harms the customer. Default: announce **no earlier than the window opens**, unless the brief gives a reason and the harm is ruled out.
- **How many touches** [DQ-9]:
  - one touch per surface per user per eligibility episode
  - a second touch only if the brief's miss cost is "loses service" or "loses money they have", at least 24 hours after the first, re-checked for eligibility at send time, and justified in the spec
  - never more than two
  - WhatsApp and SMS count as surfaces
- **Quiet hours and time of day** for push: none between 21:00 and 09:00 IST unless the brief has a reason.

## Step 5: frequency, dismissal and suppression

For each surface, state: the lifetime cap, the daily or session cap, what dismissal does (gone forever, snoozed, or returns next session), what removes it (action completed, state ended, end date), and **which system enforces each of these**. The apps enforce almost none; caps live in CleverTap or the backend (see the map). "Per user" means per account: the CSP id or the customer's mobile number. It doesn't mean per login or per device, unless the brief says otherwise.
- **Per-account caps must be enforceable where they live.** On CSP, CleverTap's identity is the **login**, not the account, so a CleverTap cap counts logins. Either target one role, or have the backend write the eligibility flag to one login. Otherwise state in the spec that the cap is per login. The bell carries `csp_id`, so it can cap per account.
- **Belief break:** once per event type per user, ever.
- **Bell:** grouping within 1 hour, tap-only read, 7-day archive.
- **Customer chat:** the server's `isCtaActive` is the only removal lever, and a newer message disables older CTAs (see the map).
- **Suppression contexts:** respect the app's (CSP: OTP, camera, force update, an active FPN; see the map). A ruling that fires into a suppressed context is a defect.
- **Collisions:** what else is live on the same surface for the same audience? Who wins under §13 and the banner precedence ranking, and where does the loser go?

## Step 6: content structure (intent, not final copy)

For each surface: the slots (title, body, CTA, image), the **intent** of each slot, and its **length limit** from the surface map. Where the code shows a hard limit (lines, truncation) that the map lacks, use the code and cite it. Where neither gives one, write "unknown" and add an open question for tech.

Rules that always apply:
- consequence, not mechanics (UAF intro, §17)
- on the owning surface, keep campaign **rule text** separate from the user's own numbers. Append it as its own line or field. Never fold campaign amounts into a per-user figure before the rule is defined and the credit is booked
- Hindi first, warm, no blame, benefit before ask (wiom-design-ux)
- for CSP pushes, the identity line in full and the attention line at 60 characters or fewer (PC-7)
- nothing sensitive on the lock screen (amounts, names, case details). Details go behind the tap
- state only promises the brief marks defined and approved
- check terms against the app's existing meanings (for example, CSP "बोनस" already means the quality bonus) and route term questions to language-agent
- for customers, no manufactured urgency, no discount framing

Directional copy is fine for the designer to react to. Mark it **DRAFT**. Final strings:
- **CSP and comms-copy surfaces:** copy-agent
- **Standalone customer-app surfaces:** the copy owner the Design lead names. Until one is named, that's an open question.

## Step 7: CTA destination and fallback

- **Attention surfaces** (push, bell, CT in-app, banner) land on the **owning surface**, through a deep link or route in the surface map's routing table.
- **The owning surface's own CTA** (for example, a chat message's button) lands on the **action screen** (Plans, a task drilldown).
- **If a route isn't there,** it's a build item: "route X needed". If a surface can't route at all (CSP CT in-app buttons only take `CtPageName` values), say what the button does instead.
- **Variants of the same action aren't interchangeable.** Pick one and cite why: they differ in events and gating (the map lists the differences).
- **If a surface can't reach the owner** (a CT in-app button with no route), the copy tells the user where to look, for example the chip's name. Otherwise the route is a build item.
- **State the fallback:** what happens if the destination is unavailable, the user is ineligible by the time they tap, the app version is too old, or **the button has been switched off** (on the customer app, a newer chat message disables it). Say how the user can still reach the action. If there's no other way in, that's an open question.

## Step 8: measurement

Map the brief's primary, secondary and guardrail metrics to events: impression, tap or CTA, dismiss, the completed target action, and the exposure record needed for any comparison. Follow the app's analytics conventions from the surface map: the SDK, naming pattern, and which events actually fire for this surface. Some events fire only in narrow cases; the map lists them. Reuse existing events before proposing new ones. Missing properties (a message id, a campaign id) are build items. For a full funnel or comprehension gate, hand off to measurement-agent.

**Comparison groups:** use **one assignment, made upstream** (usually the backend, at eligibility), that **every** channel in the treatment reads: the Message Orchestrator, CleverTap profile properties, the bell producer.
- Never run separate splits per channel; the holdout would leak into one of them.
- Confirm the holdout receives **nothing** from this campaign on any surface.
- For a message holdout on an incentive, the offer still applies to the holdout. Make sure the owning surface still shows them the truth if they look.

**Can the comparison be read?** Take the holdout size from the brief and check it against the success bar. Rough rule: a few hundred users can't reliably show a change of a few percentage points. If it can't be read, don't silently change the split. Flag it to the requester and Analytics as a launch-blocking open question.

## Step 9: contradiction checks

A failure on your own design is fixed with the designer before writing the spec. A failure only the requester can fix becomes a launch-blocking open question. A doctrine conflict is the only thing that stops the spec.

| Check | Example |
|---|---|
| Frequency vs schedule | "Show daily" with a lifetime cap of 2: it dies on day 2. Intended? |
| Dates | End before start, start in the past, end date after the state can no longer be true, a metric window that closes after the read-out date |
| Suppression vs recurrence | "Suppress after completion" with "recurring daily": what happens after day 1? |
| End rule vs action type | "Ends when completed" on a repeatable action |
| Multi-surface | Two surfaces firing at once instead of escalating; the same explanation on two surfaces (§2); suppression between systems that share no state |
| Belief break for a nudge | A full-page blocker for something low-stakes. Challenge it (§4a) |
| Bell holding work | A task-like item routed to the bell (§17) |
| Intensity above class | Level 3 (gated, §7); a sound push for a 2a item |
| Client-side truth | The design needs the app to decide first occurrence, eligibility or cohort (§12, §18) |
| Promise or urgency (both apps) | Content, or a number on the owning surface (a per-user count), states an undefined or unapproved promise; customer: an invented deadline or a discount |
| Offer reaches people the message doesn't | The brief says people outside the audience earn the offer. The owning surface must still show it to them |
| Owner not live first | An attention surface goes live before, or outlives, the owning surface |
| Too many touches | More than the DQ-9 cap, or a second touch without a justification |
| Holdout leak | Separate splits per channel |
| Consent | Proposing WhatsApp or SMS on profile opt-ins the app sets to true for everyone (see the map). That isn't consent; open question for product or legal |
| Brief vs design | The design's metric can't measure the brief's objective, or the audience drifted from the brief |

## Step 10: confirm, then write

1. Show the designer the rulings table (surface, intensity, trigger, caps, citations), the build items and the open questions.
2. Ask: **"Does this look right? Should I write the spec and publish its page?"**
3. Don't write it while a doctrine conflict, or a check on your own design, is unresolved. Requester items and technical unknowns go in the open questions marked as blocking launch; they don't block the spec.
4. Produce the two outputs below.

## Outputs: a Markdown file and a shareable page

The spec always comes out as **two things with the same content**:

1. **A Markdown file**, `COMMS_SPEC_<slug>.md`, in the format in [`references/spec-format.md`](references/spec-format.md).
   - It's the source of truth.
   - Save it in the designer's working folder unless they name another location.
   - Never write the characters `</script` in it, because the page embeds the file.
2. **A shareable page** that renders the same Markdown for engineering, product and the requester.
   - **With the Artifact tool:**
     1. Copy [`spec-page-template.html`](spec-page-template.html) from this skill's folder to `COMMS_SPEC_<slug>.html`, next to the `.md`.
     2. Replace its three placeholders, and change nothing else:
        - `{{TITLE}}`: a two-to-four-word name, for example "Diwali Bonus Comms Spec"
        - `{{MD_FILENAME}}`: the `.md` file's name
        - `{{MARKDOWN}}`: the spec's Markdown, pasted verbatim
     3. Publish it with the Artifact tool. Use the icon `document` and a one-sentence description: what it is, who owns it, and what's ruled in.
     4. The page shows the label tags, DQ and AT flags as tags, and a Copy Markdown button by itself.
   - **Without the Artifact tool:** give the Markdown file only, and say that no page was made.

Then tell the designer:
- the page link and the `.md` path
- that the page is **private until they share it** from its Share menu
- that changes go into the `.md` first and the page is republished from it
- that if the team tracks build work in a tracker, the page link goes in the ticket, with §7 build items as its checklist

## Lanes: when to hand off instead

This skill is the fast path for **one communication**. Hand off when the work is bigger:

| Situation | Hand to |
|---|---|
| A whole journey or many messages competing for the same surfaces | attention-agent (surface arbitration) + comms-agent (message ladder) |
| A new screen or flow, not just a message | design-run, starting at problem-diagnosis |
| Final Hindi strings | copy-agent / copy owner |
| Which term to use | language-agent |
| Full funnel or comprehension gate | measurement-agent |
| "Does this route or event really exist?" | code-truth-agent |
| A ruling neither the doctrine nor the DQ decisions cover, or two doctrines disagree | Flag it (`AT-GAP` / `AT-CONFLICT`) in the spec's §8 Doctrine flags for the doctrine owner (Ashish), and tell the designer to report it to the skill owner. Don't edit this skill's files during a run; the skill owner adds new DQs to `doctrine-questions.md` between runs. Never settle it silently |

## Hard rules

- Every surface, intensity and frequency ruling cites a UAF §, a Banner Spec or CT plan section, the Customer Adoption Doctrine, a Design-team decision id (`DQ-n`), or a file:line in the app. No citation means an open question, not a ruling.
- Customer-app rulings cite the UAF with the customer mapping (`UAF §n, DQ-2`). Where the Customer Adoption Doctrine says otherwise, it wins.
- The DQ decisions are pending Ashish's ratification. If one is reversed, `doctrine-questions.md` says so, and specs citing it must be re-checked.
- Never propose a surface the app doesn't have, or one that is dormant, without listing it as a build item.
- The designer chooses within the doctrine. An exception goes to the doctrine owner as `AT-CONFLICT`, never into the spec as approved.
- Never edit the requester's brief. Disagreements go back to them as questions.
