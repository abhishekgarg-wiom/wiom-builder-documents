# Sign-offs: who says yes, the Review 1 ticket, and a yes that comes through someone else
> **In plain words** · Who must say yes at each review and sign-off, how the agent drafts and creates the Review 1 ticket for the app's design owner, and when a yes passed on by someone else counts.
> - **What you need to do:** nothing. This is the agent's reference file.

Part of the Solution to Design procedure (`01-solution-to-design-agent/skills/solution-to-design-agent/SKILL.md`), §2 and R10. Read it at S0 (to name the owners), when the Review 1 message is ready (the ticket), and whenever a yes reaches you from someone other than the person who gives it. Ruled by the procedure owner, Abhishek Garg, on 2026-12-07.

## 1. Who signs

For each app, **any one** of that app's design owners signs. One yes is enough.

| App | Design owners |
|---|---|
| Customer app | Rukmum Vatsalya, or Abhishek Garg (also known as Abhishek Kumar: the same person) |
| Partner (CSP) app, and the Technician App | Vikash Singh, Saad Beg or Saurav Keshari |
| iOS and other platforms | Abhishek Garg or Ashish Agrawal |
| Any app, any step | Ashish Agrawal |

| Step | Plain name | Who says yes |
|---|---|---|
| Gate W·V | Review 1 · Agree the solution | an owner of the app |
| Gate L·F | Sign-off · Detailed design, main journeys | an owner of the app (the "lock authority" in the phase files) |
| Gate F | Review 2 · Check the main journeys | the builder (the person running the agent) |
| Gate L·E | Sign-off · Detailed design, unusual situations | an owner of the app |
| Gate E | Review 3 · Final approval, before the hand-over | an owner of the app |

- **The builder may be an owner** (for example Abhishek on the customer app). Then their own yes signs, and the gate line ends `— builder is a <app> owner`.
- **The builder still runs Review 1.** Their picks and change notes are the rounds (phase 1); the gate lines are written on the owner's yes to the named versions. A change the owner asks for is a round like the builder's.
- **Ashish Agrawal** can sign any app at any step, and takes system and business calls (a rule another team owns, a business trade-off, a scope call). His yes on such a call is the organisation's alignment: log `ORG ALIGNMENT by Ashish Agrawal, <ts> — "<words>" — <the call>` and go on without asking anyone again. It is never held as "CLEAR per the PM, waiting for the owner".
- **At S0**, write one `LOCK AUTHORITY` line per app: its owners, and whether the builder is one. Any owner listed may answer any of that app's sign-offs; the line of each sign-off names who did.
- **Two apps:** each app's own owners sign its steps.

## 2. A yes that comes through someone else

- An owner's yes to you in chat is their own words.
- **A comment by the owner on the Linear ticket is their own words.** Quote it, with the comment's link.
- A yes passed on by the builder or anyone else counts only with the owner's words quoted ("Rukmum: 'looks right, approve'"), recorded `relayed by <name>`. "She's fine with it", with no words of hers, is not a yes: ask the owner on the ticket.
- A pick or a lock pressed on a page is never the yes. Never self-confirm.
- Log every owner's yes as `OWNER YES <Review 1 | Sign-off F | Sign-off E | Review 3> by <owner>, <ts> — "<words>" — via <chat | Linear <id> comment <url> | relayed by <name>>`, then write the gate line on the same words.

## 3. The Review 1 ticket

When stretch 1b returns the Review 1 message, also draft a Linear ticket for the app's owners. It carries a short, plain version of the Review 1 brief (`SOLUTION_WORKFLOW.md` §0 "Review brief") and the links, so an owner who was not in the chat can approve.

1. **Draft** `<run>/_operator/scratch/MSG_review1_ticket.md`, in plain words, no codes (`talking-to-people.md`), no customer personal data, no secrets:
   - title: `Review 1: <feature> (<app>): please approve the solution`;
   - the problem; the objective; who the customer is; the jobs to be done; today's journey and the new one; how it helps (the goal, the user); the decisions, each in the question shape with its suggestion and its "Why" line;
   - the links: the working prototype, the Review 1 page (the workflow page), the draft screens;
   - how to answer: "Comment **Approve**, or what to change, on this ticket." When the builder is not an owner, the standing-lock offer (phase 1) is a second question here.
   Run `s2dcheck.py asks` on it, and log `REVIEW TICKET DRAFTED <ts> — MSG_review1_ticket.md — <app>`.
2. **Show it** to the builder in the same send as the Review 1 message, with one question: which owner to assign (the owners of the app, the one you suggest first, with why), and "Reply **create it**". Nothing goes to Linear before their OK.
3. **Create** it after their OK: in the PRD ticket's team, assigned to the owner they picked, with the PRD ticket linked as related. Log `REVIEW TICKET CREATED <id> for <owner> — OK by <builder>, <ts> "<words>" — PRD <id>`. With no Linear access, give the builder the text to paste and log `REVIEW TICKET CREATED — not created: <why>`.
4. **Read the answer** from the ticket's comments at every turn while Review 1 is open, or as relayed with a quote (§2). A new version published in a round goes on the same ticket as one comment saying what changed, shown to the builder in the round's message first.
5. The same ticket carries the owner's later sign-offs when the builder is not an owner: the sign-off list and the Review 3 message go there as comments, shown to the builder first, and the owner's comment is their answer.
