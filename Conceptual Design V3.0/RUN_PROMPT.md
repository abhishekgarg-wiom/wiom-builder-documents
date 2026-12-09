# The start prompt

The guide fills this in for you. By hand: replace the `<...>` parts, then paste it into Claude Code as one message. To continue a stopped run, paste the same prompt again: it picks up where it stopped.

---

Run one problem through Conceptual Design V3: from a problem diagnosis to one agreed solution concept, then stop.

Problem: <who is affected, what you have observed, and any fix you have in mind (treated as one option)>
Problem Diagnosis file: <path or link, or "not with me">
I am: <your name> (I run this and, unless I say otherwise, I decide)
App: <customer app | partner app | not sure>
Agent folder: <path to a local copy of "Conceptual Design V3.0", or "fetch it">

How to run it:
1. Get the agent. If an agent folder path is given above, use that folder. Otherwise clone https://github.com/wiom-tech/wiom-builder-documents (shallow) beside this working folder, or pull it if already there, and use its folder "Conceptual Design V3.0". If you cannot read it, stop and tell me in one line that I need access (Sumit Siwach gives it) or a copy of the folder. Use it as it is and change nothing inside it, except the one feedback pull request at the end, only with my OK.
2. Read its README.md and HOW_IT_WORKS.md, then load 01-concept-agent/skills/concept-agent/SKILL.md and follow it exactly. It is the authority for the run. If a run for this problem already exists in design-runs/, continue it from where it stopped; never start it again.
3. Read code repos only, from clones in design-runs/_repos/, recording each commit: the app repo (customer https://github.com/wiom-tech/customer-app-kotlin, partner https://github.com/wiom-tech/wiom-csp-app-apr09), its screenshot repo (https://github.com/wiom-tech/customer-app-screenshots or https://github.com/wiom-tech/csp-app-screenshots), and the backend repos the problem touches. Never commit, push or open a pull request in any of them. If I cannot read one, say so in one line and carry on.
4. What I expect:
   - Every message opens with where we are, what is running, what I need to do, and what comes next. Before long work, tell me when to come back.
   - HARD RULE: whenever you need anything from me (an answer, a choice, a file, access or help), ask a clear question with your recommendation. Every question is numbered, with options A/B/C compared on goal, customer effort, risk and team effort, one marked suggested, and a Why line. Never ask an open or vague question, and never stop without telling me exactly what you need. Batch related questions so "Accept all suggestions" settles them.
   - Keep every message crisp: lead with what I need to do, short lines, detail on the concept page.
   - Never post on Linear, Slack or WhatsApp, or message anyone yourself: draft it and I send it.
   - After any feedback, redo only what it changes.
   - Stop at the agreed concept. Do not start implementation: that is Solution to Design V3.
5. At the end give me: the concept page link, the path of CONCEPT.md, the next step for Solution to Design V3, and ask me once how working with the agent was, for its feedback file.
