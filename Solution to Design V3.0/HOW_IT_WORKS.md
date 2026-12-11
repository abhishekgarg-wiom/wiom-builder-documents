# How it works, in plain words

You give the agent a PRD. It turns it into screens in the Wiom app, builds a test app you can click through, and hands it to engineering.

**What it's for:** a solution that moves the goal in the PRD (the number the business wants to change) and is as easy as possible for the user, built so the team spends as little time as possible on it. Every review tells you, in one line each, how the solution helps the goal and the user.

It works in **4 phases**. You are asked to step in **3 times** (the reviews). Between reviews, the agent works on its own and only asks you small, quick questions when it must.

**Every message tells you where things stand.** It opens with four lines: 📍 where we are ("Review 1 of 3 · Agree the solution"), **Running now** (what the agent is doing, or "nothing, waiting for you"), **You need to** (the action, or "nothing") and **Next**. Ask "what's happening?" at any time and you get the same four lines, plus who it is waiting on. Every question is numbered and makes sense on its own, with options A, B (and C), one marked *(suggested)*, and a **Why** line saying the reason in plain words. A choice about the solution also compares the options on four rows: effect on the goal, effort for the customer, risk, and work for the team ("not measured" where nobody knows), so you choose on reasons, not on which screen looks nicer.

```
 Phase 1                Phase 2                    Phase 3                       Phase 4
 Understand & propose   Design the main journeys   Handle what can go wrong      Hand over
 ─────────────────────  ─────────────────────────  ────────────────────────────  ───────────
 reads PRD, checks      final design, Hindi        no network, refusals,         plain prototype
 today's app, users,    words, every screen on     expiry, errors…; builds the   for everyone,
 draws draft screens    one canvas (no test app)   test app once, for all of it  page for
 and a working prototype                                                         engineering
            │                          │                             │
            ▼                          ▼                             ▼
   ★ Review 1               ★ Review 2                    ★ Review 3
   Agree the solution       Check the main journeys       Final approval
```

## Optional: the quick first idea (about 30 to 45 minutes in)

Right after reading the PRD, the agent sends you a link to a **working prototype made from the PRD alone** (the same kind of page you review later, on the same link), before it looks at today's app (so the idea isn't shaped by how the app works now). On one page you can:

- read **the brief**: the problem today, what we're asked to do, the goal, and who it's for;
- **tap through** every main journey, and every unusual situation the PRD names (asking twice, no network…);
- see **every case the PRD needs**, with a "See it" button for each;
- see **what the PRD doesn't answer yet**, who can answer, and the guess the prototype shows meanwhile.

It's made while the agent studies today's app, so it never slows the run down.

**You don't have to reply.** It is not a review, and the agent carries on either way. But if you already have an approach in mind, or something looks right or wrong, say so now: your direction shapes the solution you see at Review 1. If it goes against the PRD, the agent turns it into a question for the PM instead of quietly changing the PRD.

## The 3 reviews

You run each review. **Review 1 and Review 3 need a yes from a design owner of the app** (below); Review 2 is yours alone. At Review 1 the agent also drafts a Linear ticket for the owner, with a short plain brief and the links; it shows you the draft and creates it only when you reply **create it**, assigned to the owner you pick. The owner approves by commenting on the ticket.

| Review | When | What you see | What you do | Time |
|---|---|---|---|---|
| **★ Review 1 · Agree the solution** | About 2 hours after you start | One link: a **working prototype** of every main journey and every unusual situation known so far, playing like the app. Every channel shows side by side (app, WhatsApp, notifications, SMS if any), each with an on/off switch; each open choice is an A/B switch beside the phones that redraws the screens, the suggested one already on, with its four-row comparison and why; a panel plays the other people's part (the partner, payments, the system); a **Flow chart** tab shows every journey; the solution notes hold the full write-up | Tap through, flip the choices, then reply with your picks or changes, and **Lock it** | 5 to 15 min |
| **★ Review 2 · Check the main journeys** | After the detailed design and the final words | A **screen canvas**: every screen of the main journeys and of the unusual situations already known, drawn in today's app look from the app's screenshots. One board per case: its name, when it happens, what the customer gets, then the screens with arrows naming the tap or event; a screen with several outcomes splits into labelled arrows. An **orange dashed frame** marks what is new or changed against today's app. No test app yet (it is built once, for Review 3) | Look through it. Reply **Yes**, or **Change:** with the page and the screen to fix | 10 min |
| **★ Review 3 · Final approval** | After the unusual situations are built | The same link again, now with **every unusual situation** (no network, already requested, expired…) on the real app, and the test app page with its test menu | Check them. Reply **Yes**, or **Change:** and what to fix | 15 min |

**The quickest answer:** at any review you can reply **Accept all suggestions**. Every choice comes with a suggested answer and why; in the first full run, 115 of about 118 answers went with the suggestion.

Nothing is designed in detail before Review 1, and no unusual situation is designed before Review 2. So you never review work built on something you have not agreed. The Review 1 prototype plays the unusual situations already known as rough drafts, so you see them working; they are designed properly after Review 2. It is a web prototype, not the app: building in the app before the solution is agreed would mean rebuilding it on every change, so the app version comes at Review 2.

## Who signs

For each app, **any one** of its design owners signs Review 1, the two sign-offs below and Review 3 (before the hand-over):

| App | Design owners |
|---|---|
| Customer app | Rukmum Vatsalya, or Abhishek Garg (also known as Abhishek Kumar) |
| Partner (CSP) app | Vikash Singh, Saad Beg or Saurav Keshari |
| iOS and other platforms | Abhishek Garg or Ashish Agrawal |

Ashish Agrawal can sign anything, and takes system and business calls: when he approves one, the organisation is aligned and the run goes on. If you are an owner of the app, your own yes signs. A yes passed on for an owner counts when it quotes their words; their comment on the Linear ticket is their own words.

## The 2 sign-offs (an owner's)

Before the final Hindi words are written and the app is built, an owner of the app signs off the **detailed design** (exact layout and parts of each screen).

| Sign-off | When | What it is |
|---|---|---|
| **✎ Sign-off · Detailed design, main journeys** | In Phase 2, before the words and the build | Confirm the detailed layout matches the screens you locked |
| **✎ Sign-off · Detailed design, unusual situations** | In Phase 3, before the words and the build | The same, for the unusual situations |

**Usually there is nothing to sign.** Right after Review 1, Claude offers a standing yes (we suggest it: in the first run, all 37 sign-off items just took the suggestion). With it, the sign-off person is asked **only about what differs** from the screens you locked; if nothing differs, there is no sign-off message at all, and you just see the list at the next review.

## Other questions you may get

- **A quick choice** (A or B, with what each means and why one is suggested). After Review 1 you can let Claude pick its suggestion for small choices and show you the list at the next review.
- **"This screen has to be a little different from what you approved"**: both versions shown side by side. Always asked.
- **"The app code has changed since we started"**: keep going on the version we started with, or move to the latest. Rare.
- **Questions for the PM**: when the PRD doesn't say something. These go to the PM named in the PRD, not you, and don't stop the work.

## After the hand-over: the agent learns

When the work is handed over, the agent asks you one optional question: *what was the hardest, slowest or most confusing part?* Then a **learning helper** looks back at the whole run:

| It does | So that |
|---|---|
| Scores the run: hours to each review, questions asked, how often the suggestion was taken, rework | We can see, in numbers, whether the agent is getting better |
| Compares the score with earlier runs | A change is judged by results, not by opinion |
| Finds what went wrong, slow or confusing, and the rule in the agent that caused it | The same problem doesn't happen again |
| Checks whether the last changes worked, and suggests undoing one that didn't | The agent never keeps a change that made things worse |
| Writes at most 3 improvement proposals, with the evidence | The procedure owner approves them; the agent never changes its own rules by itself |

Anything you say about the agent during the run ("this is confusing", "too many questions") is noted word for word and used here.

**FEEDBACK.md.** After each sign-off, the agent notes in a local file, `FEEDBACK.md` on your machine, what that step taught about the agent: how many rounds it took and why, questions people found unclear, corrections, waits, and a suggested change. No customer data, no secrets, people named by role only. At the end it asks you for a one-line OK, then sends the file as one pull request to the agent's repo (wiom-tech/wiom-builder-documents), so the agent's owners can improve it.

## The files, in plain words

Every file the agent writes starts with a short **"In plain words"** box: what the file is, what it says, what's still open, and what (if anything) you need to do. You never need to read further. Only the final hand-over to engineering (what goes into the Linear ticket) is written for engineers.

| File | What it is |
|---|---|
| `MISSION_NOTEBOOK.md` | The diary of the run. The box at the top says **where we are** and who we're waiting on |
| `PRD_TRACE.md` | Everything the PRD asks for, one line at a time |
| `PRD_CRITIQUE.md` | Gaps and contradictions found in the PRD, as questions for the PM |
| `FIRST_IDEA.html` | The quick first idea: the working prototype from the PRD alone |
| `CODE_TRUTH_REPORT.md`, `SHIPPED_BASELINE.md` | What today's app shows in this area, with screenshots |
| `PERSONA_BRIEF.md` | Who the users are, and in what moment they meet this |
| `SOLUTION_WORKFLOW.md` (and its page) | The solution, step by step |
| `STORYBOARD.html` | The draft screens the prototype is built from (a record, not a review link) |
| `REVIEW1_PROTOTYPE.html` | The working prototype you sign off on at Review 1. One page and one link from the first idea to the hand-over: the same look at every review, with a Flow chart tab |
| `JOURNEY_MAP.md`, `SCREEN_HIERARCHY.md`, `UI_ELEMENTS.md`, `MOTION_SPEC.md` | The detailed design: screen order, layout, design system parts, movement |
| `<app>/review-canvas/` | The screen canvas you check at Review 2: every screen drawn, one board per case, what changed framed orange (its link is in the Review 2 message) |
| `CORNER_CASES.md` | Every unusual situation found |
| `BUILD_REPORT.E.md` | How the test app was built and checked |
| `QA_REPORT.md`, `COVERAGE.md` | Final checks: design rules followed, every PRD point in the app |
| `handoff/everyone.html` | **The prototype for everyone**, the same link and look as Review 1, now final: the solution on the real app, in plain words. Pick a journey or a situation (grouped by theme), step through it on every channel side by side, see the real app's screen for each step, the flow chart, and every decision with why it won. For you (is this what you asked for?), designers (the final product with every case) and testers: its test mode shows what each screen should do, takes Pass / Fail / Note, and copies a test report naming the APK, to check the app engineering hands over |
| `handoff/`, `SOLUTION_PACKAGE.md` | **The hand-over to engineering** (technical, for the Linear ticket): `handoff.md`, attached to the ticket as `<ticket>_tech_handoff.md`. The solution page and `prototype.html` it comes from are built and checked on the agent's machine only, never shared as links |
| `RUN_SCORE.md`, `LEARNINGS.md` | The run in numbers, and what the agent learned about itself |
| `FEEDBACK.md` | What each step taught about working with the agent (stays on your machine; one pull request at the end, with your OK) |

## If you see a code in the files

The agent's files and logs use short codes. You never need them, but if you see one:

| Code | Plain name | What happens there |
|---|---|---|
| S0 | Start | The PRD is saved, the app is picked, today's app code and its screenshots are fetched |
| S1, S1b | Read the PRD | Every line of the PRD listed, then checked for gaps; gaps become questions for the PM |
| S1c | Quick first idea (optional) | The working prototype from the PRD alone: every journey and case, and the open questions; no need to reply |
| S2 | Today's app | What the app shows today in this area, with screenshots from the app's screenshot collection (nothing is built) |
| S3 | The users | Who uses this and in what moment |
| S4, S4b, S4c | The solution, step by step | How it works for the user, checked against the PRD, shown on a page |
| S4d, S4e | Draft screens | The main journeys drawn as phone screens, the base of the prototype |
| S4f | Working prototype | Every journey and known unusual situation playing on every channel, with a switch per choice and its reasons: the one thing you review |
| **Gate W·V** | **★ Review 1 · Agree the solution** | An owner of the app approves the solution, the draft screens and the prototype |
| Pass F | Phase 2 · Design the main journeys | |
| F1 to F5 | Detailed design | Screen order, layout, design system parts, motion, design documents |
| **Gate L·F** | **✎ Sign-off · Detailed design, main journeys** | |
| F7 | Words | The final Hindi words |
| F8 | (not run) | No test app in this phase: it is built once, in Phase 3 |
| F9 | Screen canvas | Every screen drawn on one canvas, with flow arrows and what changed framed orange |
| F10 | Wiom values check | Does it treat the user the Wiom way? (on the drawn screens) |
| **Gate F** | **★ Review 2 · Check the main journeys** | You confirm the drawn screens are what you locked |
| Pass E | Phase 3 · Handle what can go wrong | |
| E0 | Find what can go wrong | A fresh look for every unusual situation |
| E1 to E6 | Detailed design, unusual situations | As F1 to F5, plus layout drafts; a fresh check of the questions for the product manager before they go out (E5b) |
| **Gate L·E** | **✎ Sign-off · Detailed design, unusual situations** | |
| E7 to E10 | Words, build, test app, values | The final words; the test app built once, for the main journeys and every unusual situation, with a test menu to open each situation; the clickable test app; the values check |
| E11, E12 | Final checks | Everything matches the design rules; every PRD point is in the app |
| **Gate E** | **★ Review 3 · Final approval** | An owner of the app accepts the whole solution |
| X1 | Phase 4 · Hand over | Three linked pages and one file. The pages, each linking to the other two: the prototype for everyone (the final solution on the real app, with a test mode for QA), the review canvas (first matched to the final app), and the built app, every screen beside its approved design. The file: `handoff.md` for engineering, attached to the ticket. Plus a list of other tickets whose rules this solution changes, aligned before hand-over |
| X2 | Phase 4 · Learn | The agent scores the run and writes down what it learned about itself; nothing for you to do |

A few more words you may meet: **happy flow** = main journey · **corner case** = unusual situation · **storyboard** = draft screens · **lock** = approve · **ruling** = your answer · **lane** = one of the agent's helpers · **APK** = test app · **copy** = the words on screen · **PRD- question** = question for the PM.
