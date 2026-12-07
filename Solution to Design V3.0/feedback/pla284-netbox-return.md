# Feedback on the agent: pla284-netbox-return
> **In plain words** · What working with the agent was like on the first real task (net-box return), step by step, and what to change in the agent.
> - **What you need to do:** nothing. Written by the operator after the run, from the run notes and the conversation, because this run started before FEEDBACK.md existed.

Run: pla284-netbox-return · App: customer app · Procedure: V2.0 at 13bda94 (pinned) · Started: 2026-12-04
Rules: plain words · no customer personal data · no secrets · people by role only (the builder, the PM, the partner-side owner, the policy owner).

## Review 1 · Agree the solution
- **Rounds:** 3. Why: the first draft (4 Dec) came before the PM's answers and the builder's own decided solution page were fully read in. Round 2 folded in the PM's Slack reply and the builder's answers. Round 3 folded in the builder's notes on the working prototype: message order, at most 3 messages per event, WhatsApp and push always sent, A/B switches beside the phones.
- **Unclear questions:** a lettered list (A to G) the operator asked in chat was not saved as a file, so the builder's "A will be same as ios" could not be traced later. Some questions mixed several decisions in one.
- **Corrections:** the agent kept company-rule versions over the builder's explicit words in two places (office first, delete only those who asked); the builder had to override. The builder moved sign-off from the draft screens to the working prototype.
- **Waits and slow parts:** about 2 days of waiting for answers (PM and builder), a laptop sleep of 30 minutes, an expired document link.
- **In their words:** "why can't we have the working prototype in the REVIEW 1 with all the cases so the builder can review everything working in the prototype with notifications and chat messages" (the builder). "this prototyping artifact is the best one why do i need other artifact" (the builder).
- **Suggested change to the agent:** done since: Review 1 is signed on a working prototype with A/B switches (S4f); every chat list is saved as a MSG_ file first; when a rule overrides the builder's own words, the workflow lane looks for an option that keeps both.

## Sign-off · Detailed design, main journeys
- **Rounds:** 1, by exception (standing lock). The builder named himself the sign-off person and pre-approved Reviews 2 and 3.
- **Unclear questions:** none asked.
- **Corrections:** the procedure had no rule for a builder approving later reviews in advance; recorded as a deviation.
- **Waits and slow parts:** none.
- **In their words:** "lets build the end to end solution till end i confirm every review and i will give my signoff" (the builder).
- **Suggested change to the agent:** done since: a "standing confirmation" rule, and per-app design owners named in the procedure (the customer-app owner was hard-coded as one person).

## Review 2 · Check the main journeys
- **Rounds:** 1, on the builder's advance yes.
- **Unclear questions:** none.
- **Corrections:** the values check caught a raw placeholder that the build and the screenshots both missed.
- **Waits and slow parts:** taking screenshots of 77 screens took 57 minutes, the slowest step of the phase.
- **In their words:** none.
- **Suggested change to the agent:** done since: a placeholder check (`words_sync placeholders`); no notification pop-ups over screenshots; keep-awake during capture.

## Sign-off · Detailed design, unusual situations
- **Rounds:** 1, by exception.
- **Unclear questions:** about 25 change requests across 7 helpers were the same change seen several times.
- **Corrections:** one helper rewrote its review without its earlier rows; the amends check caught it.
- **Waits and slow parts:** none from people.
- **In their words:** none.
- **Suggested change to the agent:** done since: change requests cite a parent so the list counts changes, not flags.

## Review 3 · Final approval
- **Rounds:** 2: the review, then one words round the builder chose (9 changes, all accepted).
- **Unclear questions:** none.
- **Corrections:** the solution's deletion rule conflicted with another ticket (the iPhone account-deletion ticket); the agent did not notice, and the builder had to ask for the alignment.
- **Waits and slow parts:** screenshots of the rebuilt app took 159 minutes, cut by a server overload, a usage limit and two laptop sleeps. Three dropped situations and 48 lines with no screenshot were found late.
- **In their words:** "based on our calls we took that deletion will happen after the uPI given lets update these things on the ios-41 ticket as well so nothing conflict around delete account" (the builder). "do not repeat anything" (the builder, after a restart).
- **Suggested change to the agent:** done since: a linked-tickets step at hand-over; checks for dropped situations and for lines with no screenshot; each helper keeps a STATE.md so a restart redoes nothing.

## Hand-over
- **Rounds:** 1.
- **Unclear questions:** none.
- **Corrections:** the builder asked that the hand-over have an easy, clickable prototype for non-technical people (the requester, designers, testers), separate from the technical pack.
- **Waits and slow parts:** the real-app prototype was too large to publish as one file until screens were packed small.
- **In their words:** "there should be and interactive intutive prototype artifact for non technical people to understand what is the final solution" (the builder).
- **Suggested change to the agent:** done since: the "for everyone" final prototype with plain names and a QA mode; the single-file packing is automatic.

## Overall
- **The most useful changes, best first:** (1) review on a working prototype with switches, not on documents; (2) a plain Review 1 brief and a Review 1 ticket for the design owner; (3) catch conflicts with linked tickets before hand-over.
- **Pull request:** https://github.com/abhishekgarg-wiom/solution-to-design-agent/pull/1 (sent with the builder's OK, 2026-12-07)
