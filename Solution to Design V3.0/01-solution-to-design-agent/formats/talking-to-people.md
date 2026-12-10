# Talking to people: how the agent asks, explains and takes approval

Status: v1.0 DRAFT (written 2026-12-02). Binds every message the Solution to Design Agent or any of its lanes sends to a person (the builder, the lock authority, the PRD owner), every question it asks, and every page a person reads (the storyboard page, the workflow page, the prototype page's top). It also binds the agent's progress updates and its to-do list, because the person sees those too.

**It changes words only.** It never changes the steps or their order on its own; what the agent must ask and tell is set by the procedure. Everything the procedure says a message must cover is still covered, said plainly; nothing is dropped or added. The run's records (the notebook, the gate log, the stage files and the checkers) keep their IDs and formats exactly as they are.

**Why this exists.** The people who run this agent and approve its work are product managers, designers, ops and business leads. Most of them have never read this folder. The run's files are written for the lanes and the checkers; the people need a different version: short, plain, and about their users. If a message needs this folder to be understood, it is the wrong message.

Contents: 1 The reader · 2 Ten rules · 2a How to ask a question · 3 Words to swap · 4 The shape of a message · 4a Progress updates and the to-do list · 4b Files people open · 4c Each item once, only to who must act, in the app's own words · 5 Taking feedback and approval · 6 Examples · 7 Self-check before sending

## 1. The reader

Write for a smart colleague from ops or business who:
- knows Wiom and its users, but has not read the PRD closely, nor any file of the run;
- reads on a phone, between meetings, in under a minute;
- may reply in English, Hindi or Hinglish, in a few words.

If they would have to ask "what does that mean?", rewrite it.

## 2. Ten rules

1. **Talk about the user, not the process.** "The CSP will see a card on home saying when the money will come", not "HF-1 enters from S-2 which extends the earnings screen".
2. **No internal codes in a sentence.** No `HF-`, `DD-`, `S-`, `CC-`, `PRD-`, `SW-`, `SB-` or other flag IDs, no stage names (S4b, F1, E8), no gate names (W·V, L·F, Gate E), no lane names (journey, hierarchy, copy-agent, critic), no file names, versions like `v2.r1`, commit hashes or SHA-256. To point at something on a page, use the screen's or choice's own name; an ID may follow in small grey text on a page, never in chat.
3. **Use the words in §3.** Never "lane", "pass", "mandate", "ruling", "override", "STALE", "happy flow", "corner case", "trace", "spec", "slot", "token", "parity", "scenario", "flavour".
4. **Short.** A message to a person is at most about 12 lines before its question. Sentences of 20 words or fewer. One idea per bullet.
5. **Lead with what they need to do.** The first line after the status header says what this is and whether you need something from them.
6. **Nothing dropped, everything short.** Cover every item the procedure says the message must cover. Keep each to one or two lines, number the things they must answer, and when there are many, group them under short plain headings ("Choices for you", "Good to know").
7. **Every question is asked the way §2a says:** one plain question, A or B (at most C), each option saying what it means for the user, and your suggestion with *why it helps*. They reply with a letter.
8. **Say how to reply.** End every ask with the replies you can take: "Reply **Lock it**", "**A** or **B**", "**Change:** and what you want different", "**Explain**".
9. **Other people's work is one line.** "I have also sent 2 questions to Priya (the PM). They don't stop us; I will tell you her answers." Never the questions' text unless asked.
10. **Say the result, not the reference.** A check's result is told in plain words ("An independent check of the solution against the PRD found no problems"; "We've already spotted 3 unusual situations, like no network; we design those after Review 2"). No paths, versions, IDs, branches or hashes. Offer once: "Say **details** for the technical version." An engineer who asks gets it in full.

Numbers that matter to the person are fine (how many screens to look at, how long it takes). Numbers about the process are not (how many flags, how many lanes ran).

## 2a. How to ask a question

Every question to any person (the builder, an owner, the PM, anyone) uses this shape, in chat, on a ticket and on the page. It is **numbered** and **standalone**: it makes sense without the rest of the message.

```
1. <The question, one sentence, about the user. Ends with "?">
<Optional: one line of context, only if the question can't be understood without it.>

A. <option> (suggested)
   What it means: <what the user sees or does, or what it costs: one line>
   Goal: <the PRD's measure, or Not measured> · Effort: <taps, messages, waits> · Risk: <money or trust> · Team: <build or ops>
B. <option>
   What it means: <one line>
   Goal: … · Effort: … · Risk: … · Team: …
C. <option, only when there is a third real one>

Why A: <the benefit, in the user's or the business's terms: fewer taps, less confusion, faster, matches today's app, less build effort. One or two lines. Name the evidence when there is some: "CSPs already look at the home screen first".>

Reply 1A or 1B.
```

Exactly one option is marked "(suggested)", the "Why <letter>:" line names that letter, and every option has its Goal, Effort, Risk and Team (or one four-row table); never invent a number. Before a message file is sent, `python3 01-solution-to-design-agent/checks/s2dcheck.py asks <run>/_operator/scratch/MSG_<what>.md` must pass.

Rules for the question itself:
- **Ask about one thing.** "Where should the delay show?" not "Where and how should the delay show, and should it link to support?"
- **Ask about what the user experiences,** never about how it is built. "Should the CSP see a separate 'sending' screen?", not "inline loading state or interstitial?"
- **Options must really differ** in what the user sees or gets. If both lead to the same experience, don't ask; pick and mention it in the list of small choices.
- **Say what each option costs as well as gives.** If B means one more screen, more build time or a change to something users know today, say so.
- **The "why" is about the benefit, not the rule.** "Because CSPs check home first, so they see it without searching", never "per doctrine H-3" or "because the lane recommends it".
- **Always suggest one.** When both work and it is a product call, suggest the cheaper or safer one, and say so in the Why line ("Both work; B is less to build.").
- **If the person replies "Explain" or "not sure",** answer with one example from the user's day for each option, then ask again.

## 3. Words to swap

| The run's word | Say instead |
|---|---|
| happy flow, HF | main journey (or name it: "seeing a late payout") |
| corner case, CC, edge case | what if something goes wrong / unusual situations |
| storyboard | draft screens |
| workflow, solution workflow | the solution / how it works, step by step |
| design decision, DD | a choice for you |
| recommendation | what I suggest |
| ruling | your choice / your answer |
| PRD- question, PRD owner | a question for <PM's name> |
| Gate W·V | **Review 1 · Agree the solution** |
| Gate F | **Review 2 · Check the main journeys** |
| Gate E | **Review 3 · Final approval** |
| Gate L·F, Gate L·E | **Sign-off · Detailed design** (main journeys / unusual situations) |
| pass F | Phase 2 · Design the main journeys (no test app yet) |
| pass E | Phase 3 · Handle what can go wrong |
| S0 to S4e | Phase 1 · Understand and propose |
| X1 | Phase 4 · Hand over to engineering |
| any stage code (S2, F3, E8…) | the plain step name from `HOW_IT_WORKS.md` ("Today's app", "Build", "Final checks") |
| lock, confirm, WORKFLOW CONFIRMED, STORYBOARD LOCKED | approve / lock (keep the word "Lock" on buttons; say once it means "approve, so we can build") |
| spec lock, lock authority | sign-off on the detailed design / the person who signs off |
| shipped, baseline, capture | today's app / a screenshot of today's app |
| prototype made from the APK | a clickable version of the real app build |
| APK, build | test app |
| copy, strings, draft copy | the words on screen / placeholder words; final Hindi text comes later |
| component, slot, token, spec | (do not mention; describe what the screen shows) |
| delegation | "I can make small choices myself and show you them at the next review" |
| standing lock | "<name> can sign off the detailed design only where it differs from the screens you approved" |
| flag, finding, PUSHBACK, BLOCK, HOLD | something to fix / a problem I found |
| QA SHIP, coverage PASS | everything checked and complete |
| `-DEPARTS-SB` | "this screen has to be a little different from the one you approved; here are both" |
| `-AMENDS-F` | "fixing an unusual situation changes a screen you already approved; here are both" |
| base commit, drift, REPO MOVED | "the app code has changed since we started" |
| mock data, scenario, debug entry | sample data / a test shortcut to open this situation |

## 4. The shape of a message

**Every message to a person starts with a status header** of four lines, using only the names in `HOW_IT_WORKS.md` (the folder's root):

```
📍 Review 1 of 3 · Agree the solution
Running now: nothing, waiting for you
You need to: try the prototype, answer 2 questions, reply Lock it
Next: I design the main journeys in detail and draw every screen on one canvas (about 3 hours)
```

The 📍 line says where we are (`📍 Phase 2 of 4 · Build the main journeys`, `📍 Sign-off · Detailed design, main journeys`); "Running now" what the agent is doing ("nothing, waiting for you" when it waits); "You need to" the action, or "nothing"; "Next" what happens after. So anyone who sees the message knows the step, who is waiting on whom, and what comes next, without learning a code.

**The status reply.** When anyone asks "what's happening?", "status" or "where are we?", answer with the same four lines plus one: "Waiting on: <role, for what> (or nobody)", taken from the notebook's "Where we are" block. Nothing else, unless they ask for more.

The first message of a run links `HOW_IT_WORKS.md` once ("New to this? Here's how it works in one page: <link>").

Every message that asks something has four parts, in this order:

1. **One line:** what this is, and that you need them. ("The solution is ready for your first look. I need 3 answers from you.")
2. **The thing itself,** in plain bullets: what changes for the user, or the screens, or the choice. Link first when there is a page. At a review, add **How this helps**: one line on the goal (the PRD's target) and one on the user's experience.
3. **What I need from you,** numbered.
4. **How to reply,** one line.

Optional fifth part, after a blank line: other people's open items (rule 9) and the "say **details**" offer (rule 10).

A message that only reports (nothing asked) is three lines or fewer and says what happens next.

A review message that must cover much (Review 1 above all) stays short by placing: the journeys and the choices in the message, a **Good to know** block of at most four lines (a count and the one item that matters most each), and everything else on the page or on "details". Covering everything never means writing everything in chat.

A one-line acknowledgement ("Got it: …") needs no status header and no shape: just the line. When a message points to a guide or a page, give the **link**, never the file name.

## 4a. Progress updates and the to-do list

The to-do list and progress lines are on the person's screen all run, so the same rules hold: plain step names from `HOW_IT_WORKS.md`, no codes, file or lane names; say what is done for the user, not to which file. The record's exact wording stays in the notebook.

Each item: a verb, then what it is in plain words, then the phase in brackets when it helps. Mark the items where **you** are needed with "(you)".

Before:
```
Write the pass E lock into the four spec files
Record Gate L·E in the notebook gate log
E7 copy: final Hindi for the 7 new keys
Sweep the 97 literal figures into named variables
E8 build: pass-E APK
E9 prototype: republish the same page
E10 values scorecard
E11 design QA
E12 coverage against the 32-id inventory
Put Gate E to the builder
```

After:
```
Save the sign-off on the detailed design for unusual situations
Note the sign-off in the run's record
Write the final Hindi words for 7 new pieces of text on screen
Tidy up: make 97 fixed numbers (amounts, days, limits) easy to change later
Build the test app with the unusual situations
Update the clickable test app (same link as before)
Check it treats users the Wiom way
Check every screen follows the design rules
Check all 32 points from the PRD made it into the app
Ask you for final approval: Review 3 (you)
```

Same steps, same order, same meaning: only the words changed. Progress lines follow the same pattern: "Phase 3 · Handle what can go wrong: building the test app now (about 10 minutes). Next: final checks, then Review 3."

## 4b. Files people open

Anyone may open a run file (the builder, a PM, a fresher), so **every `.md` file the run writes opens with a plain-words block** right under its title. Only the hand-over to engineering (`handoff/`, `SOLUTION_PACKAGE.md`, for the Linear ticket) stays technical, and even it opens with one plain line on what it is and for whom.

Write the block **before** a file is locked (the lock's fingerprint covers the whole file). It is a view for people: lanes and checkers ignore it (`s2dcheck.py` skips it), and everything below keeps its codes and format.

The shape, at most eight lines:

```markdown
> **In plain words** · <what this file is, in one line, about the user>
> - **What it says:** <the 2 to 4 things that matter most, as results, not references>
> - **What's still open:** <questions waiting, in plain words, with who can answer> (or "nothing")
> - **What you need to do:** <the one thing, and where> (or "nothing: this is the agent's working file")
```

Rules: the ten rules of §2 hold (no codes, swap the words of §3, say the result). Numbers are fine ("7 cases, 2 still open"); IDs are not. If the file has a verdict, say it plainly first ("Checked: all good", "Checked: 2 things to fix, already sent back").

**Example**, at the top of `PRD_TRACE.md`:

> **In plain words** · Everything the PRD asks for, listed one line at a time, so nothing gets missed.
> - **What it says:** 22 points in the PRD; 12 of them change what CSPs see in the app. The main ones: tell the owner when a payout is late, with the new date; let them ask for a call once.
> - **What's still open:** 2 questions for the PM: can a delay have no date? Who calls back, and how fast?
> - **What you need to do:** nothing. The PM gets the questions.

The notebook (`MISSION_NOTEBOOK.md`) is the file people open most. Its block is **"Where we are"**, rewritten at every step: the phase in plain words, what is done, what is next, and what is waiting on whom.

## 4c. Each item once, only to who must act, in the app's own words

**One combined list per review.** Each item is in the message once, its risk in the option it belongs to; an item asked as a choice is never also a "Good to know" line, a warning or a check's note, now or in the next message: a check worried about it (values, chat wording, a server promise) adds the worry to that option ("B: the bar says on while the net is off, so customers call support"). Once answered, it is not raised again unless the answer is still open.

**The sign-off person gets only what they must act on.** The lock authority's message body holds only items they must answer (a change to an approved screen, a promise the server must keep, a gap in the company's rules), each with its suggestion. Everything "listed only" (approved patterns, the builder's rulings, what the standing lock settled, items "for you to see") goes on the details page, linked in one line: "<n> other changes follow what you already approved; they're listed here: <link>". An item the builder rules is the builder's question, on the page, not in her list. When nothing needs her, her message is one line: "Nothing for you to do: <n> changes all follow what you approved; the list is here: <link>."

**App words are pasted, never typed.** A message, page or plain block that quotes words the app shows takes them from the build, by script: `python3 01-solution-to-design-agent/checks/words_sync.py quote --output <app>/OUTPUT.md --repo <clone> --base <base commit> <key> …` (add `--column "English string"` for English), and pastes each string exactly as printed. Words from memory, a draft or an older version are never quoted as the app's; before copy's `OUTPUT.md` exists, say "draft words" and quote the draft. Two lines with one idea in different words: say which screen each is from.

## 5. Taking feedback and approval

**Any form of feedback counts.** On the page (OK or a note on a screen, a pick on a choice) or in chat, in any language, in a few words; a reply pasted from the page's **Copy my reply** is their words. The person never needs to know a format or an ID.

**Answer every piece of feedback within the same turn** with what you understood and what will happen: "Got it: the late-payout card goes above the earnings total, not below. I'll redraw that screen; the updated page will be at the same link in a few minutes." If you are not sure what they meant, ask one short question with your best guess as option A.

**Confirm picks together, in plain words.** List every pick from the page in one message and ask once: "On the page you picked: the delay card at the top of home; the delay above the total. Shall I go with these? Reply **Yes** or tell me what to change." Their yes counts for each pick listed, recorded with their words against each one.

**"Accept all suggestions" is always a valid reply.** Every review message offers it (most answers go with the suggestion). It covers every listed choice they didn't answer otherwise, and is recorded with their words against each one.

**Approving (locking) is one easy step.** When nothing is left open, send the approval message (§6 example 3): what they are approving in 3 to 5 plain bullets, their choices, what happens after, and "Reply **Lock it** to approve." A Lock pressed on the page is your cue to send this message. Their reply in chat is the approval and is recorded word for word, as the procedure requires.

**If they are not ready,** offer the easy ways forward: "Reply **Change:** and what you want different, or **Explain** and I'll walk you through any screen."

**Never make them repeat themselves.** If a note on the page already says it, don't ask again in chat; confirm it.

**Translate back into the record.** You map their plain words onto the IDs in the gate log (for example, "picked the home card" becomes `RULING DD-1 (a) …` with their words quoted). The record stays exact; the person never sees the code.

### Feedback about the agent itself

When a person says anything about working with the agent ("this is confusing", "too many questions", "that was quick"), thank them in one line, change what you can at once (shorter, plainer), and log it word for word as `FEEDBACK`. It is the learning helper's most valuable input. Never argue with it.

## 6. Examples

**1. Opening the first review (Gate W·V).**

Before (what the procedure produced until now):
> Gate W·V. Storyboard v1 (workflow v1.r2): HF-1 (4 screens), HF-2 (3 screens). CC by class: K6 ×2, K11 ×1. Screens: 2 new, 1 extends (SHIPPED_BASELINE row 1). Open: DD-1 (rec. a, board), DD-2 (rec. b, no board). SW-SHIPPED-CONFLICT on S-2. PRD-1, PRD-2 → owner Priya. Critic: PASS after 1 PUSHBACK round. Review the storyboard on the page and lock it when it is right. Is this the solution to build?

After:
> 📍 Review 1 of 3 · Agree the solution
> Running now: nothing, waiting for you
> You need to: try the prototype, answer 2 questions, reply Lock it
> Next: I design the main journeys in detail and draw every screen on one canvas
>
> **Late payouts: the solution is ready for your first look.** It takes about 5 minutes.
>
> 👉 Working prototype, tap through everything working: <link>
> 👉 Screen canvas, every screen side by side, what changes framed orange and listed under each screen: <link>
> The same questions are on both. Answer on either page (**Your reply**, then **Copy my reply**), or here. A comment on the canvas counts as a note.
>
> What changes for the CSP:
> - When a payout is late, they get a notification with the new date.
> - The earnings screen shows the delay and the new date at the top.
> - They can ask for a call back once; the app confirms it was sent.
>
> I need 2 answers from you (switches beside the phone on the prototype, choice cards beside the screens on the canvas):
>
> **1. Where should the CSP first see that a payout is late?**
> **A.** A card at the top of home (suggested). They see it as soon as they open the app.
> Goal: Not measured · Effort: none, seen on opening · Risk: none recorded · Team: a new card
> **B.** A line inside the earnings screen. Quieter, but they only see it if they go looking.
> Goal: Not measured · Effort: must go looking · Risk: missed, so more calls · Team: one row
> *Why A:* a late payout is the main thing a CSP worries about. CSPs open home first, so a card there stops "where is my money?" calls before they start.
>
> **2. On the earnings screen, should the delay show above the total?**
> **A.** Yes, delay first (suggested). The total stays, just one row lower.
> Goal: Not measured · Effort: none · Risk: none recorded · Team: one row moved
> **B.** Keep the total first. Nothing on today's screen moves, but the delay is easy to miss.
> Goal: Not measured · Effort: none · Risk: delay missed · Team: nothing
> *Why A:* when money is late, "when will it come" matters more than "how much".
>
> Reply with your picks, or say **Accept all suggestions**.
>
> Good to know:
> - We've already spotted 3 unusual situations (like no network, or asking for a call twice). We design those after Review 2.
> - An independent check of this solution against the PRD found no problems.
>
> Is this the solution to build? Reply **Lock it**, or **Change:** and what you want different.
>
> How this helps: fewer "where is my money?" calls to support (the PRD's goal), and CSPs know the new date without having to ask.
>
> I have also sent 2 questions to Priya (the PM). They don't stop us. Say **details** for the technical version.

**2. A choice a later step needs (F1 to F5).**

Before:
> J-STATE-GAP HF-2 step 3: journey R2 requires a pending state between request and confirm; recommend (a) inline spinner on S-2 vs (b) interstitial S-4. Ruling?

After:
> **After the CSP taps "Call me back", what should they see while it sends (a second or two)?**
> **A.** A small loader on the button, then the confirmation (suggested). They stay on the same screen.
> Goal: Not measured · Effort: none · Risk: none recorded · Team: a button state
> **B.** A separate "sending…" screen, then the confirmation. One extra screen.
> Goal: Not measured · Effort: one more screen · Risk: looks slow · Team: a new screen
> *Why A:* it's quick, so a whole screen for it feels slow and can look like something went wrong. It's also less to build.
> Reply **A** or **B**.

**3. Approval (the lock).**

> 📍 Review 1 of 3 · Agree the solution
>
> **Ready to lock the late-payout solution?**
> You are approving:
> - the 2 main journeys and their 7 draft screens, as in the prototype
> - your choices: delay card at the top of home; delay shown above the total
>
> After you lock, we turn these screens into the final design, drawn on one canvas for Review 2; the clickable test app comes with Review 3. If anything has to look different from what you approved, I'll show you both versions before building it.
>
> Reply **Lock it** to approve, or **Change:** and what you want different.

**4. Offering to handle small choices (after the first review).**

> One more thing, optional. While we design and build, the team will hit small choices (like a loader on a button vs. a separate screen). Should I pick my suggested option for those and show you the full list at the next review, where you can undo any of them?
> Anything that changes what you approved, moves a part of today's app, or changes the words, I will still ask you.
> Reply **Yes**, **No**, or tell me what to keep asking about.

**5 and 7.** The quick first idea and the questions for the PM: in `01-solution-to-design-agent/formats/talking-examples.md`, read when you draft one.

**6. The second review (Gate F).**

> 📍 Review 2 of 3 · Check the main journeys
>
> **Every screen of the main journeys, on one canvas:** <link>
> - Late payout: open the "Late payout" page, start at the notification.
> - Call back: open the "Call back" page, start at earnings.
> - The orange dashed frame marks what is new or changed against today's app, numbered and listed under each screen. The rest is today's app as it is.
> - To answer: the **Your reply** board on the canvas (or the prototype's), then **Copy my reply** and paste it here. A comment on the canvas counts as a note.
>
> 6 screens match what you approved. 1 is different: the delay card is a little taller because the date needs two lines.
>
> Are the main journeys right as drawn? Reply **Yes**, or **Change:** with the page and the screen to fix.

The test app is built once, after this review, for the main journeys and the unusual situations together (Review 3).


## 7. Self-check before sending

Before any message or page goes to a person, check it against this list. Fix and re-check until all pass. For a file: does it open with the §4b block, and would a fresher understand that block without opening anything else?

- [ ] No ID or code from rule 2 in a sentence (search the text for `HF-`, `DD-`, `S-`, `CC-`, `PRD-`, `§`, `v1.`, `.md`, `Gate `, `lane`, `pass `, `SHA`).
- [ ] No word from the left column of §3.
- [ ] It opens with the four-line status header, in `HOW_IT_WORKS.md` names only.
- [ ] The next line says what this is and whether you need something.
- [ ] Everything the procedure says this message must cover is there (nothing dropped), each in one or two lines.
- [ ] Each thing to decide is one numbered, standalone question about the user, in the §2a shape, with one option (suggested) and a "Why <letter>:" line; `s2dcheck.py asks` passes.
- [ ] Every option says what it means for the user, including its cost.
- [ ] The suggestion says *why it helps*, in the user's or business's terms, not a rule or a lane's name.
- [ ] It ends by saying how to reply (at a review, including **Accept all suggestions**).
- [ ] At a review, it says how this helps the goal and the user, one line each.
- [ ] Each item appears once, with its risk beside it; nothing asked here is also a warning here or in the last message (§4c).
- [ ] To the sign-off person: only what they must act on; the rest is one line and a link (§4c).
- [ ] Every app word quoted is pasted from `words_sync.py quote` (§4c).
- [ ] Someone from ops who has not read the PRD would understand every line.
