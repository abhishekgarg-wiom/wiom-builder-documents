# Changelog

## v3.5.0 · 2026-12-09 · Into the team repo as "Conceptual Design V3.0"

- **"Problem owner", never "PM".** The person who owns the problem and picks the concept is called the problem owner everywhere: the page, the reply, the guide and the procedure.
- **Feedback loop, as in Solution to Design V3:** `FEEDBACK.md` starts at step 1 and is filled after each checkpoint, with the problem owner's own words about the agent. At the end the agent asks them once how it went (A send · B send with my note · C don't) and, on their OK, opens one pull request carrying only `Conceptual Design V3.0/feedback/<run-id>.md`. Rules and template: `01-concept-agent/formats/feedback.md`; check: `conceptcheck.py feedback` (no phone numbers, emails or secrets).
- **Fetched from the team repo:** the start prompt clones `wiom-tech/wiom-builder-documents` and uses its "Conceptual Design V3.0" folder (access from Sumit Siwach).
- Self-test: 53 checks.

## v3.4.0 · 2026-12-09 · Feedback from Ashish

- **Real flow charts, in the Review 1 prototype's style:** left to right from a Start pill to a bold Done box, the main path in pink, each step tagged with its number and who does it (NEW for added steps, red where today breaks), and dashed boxes below a step for what happens when something goes wrong (red for errors). Full page width, with a caption instead of a legend.
- **Alignment shows the conflict:** each agreement shows the suggestion, the conflict (the rule or concern it went against), what was agreed, the owner's words and proof. Open items show "Suggestion" and "Conflict" too. The check refuses an agreement without them.
- **Prototype section by default:** section 5 of every page; the agent builds a click-through of each concept's main flow before the page. More flows on request at the same link.
- **Reply explained:** why reply, how it helps, why each step, and what happens after you copy (for the problem owner and for a reviewer).
- Self-test: 50 checks.

## v3.3.0 · 2026-12-09 · Final for now: Full mode only

- **Full mode only.** Every run shows two concepts with all checks. Light mode is parked to improve later (`01-concept-agent/parked/light-mode.md`); its code stays, not offered.
- **Flow charts section:** today and each concept in full, one column per person, numbered steps, where today breaks (red), what is new (pink), and what happens when something goes wrong. Each concept needs at least one "goes wrong" path.
- **Prototype on request:** "I want a click-through prototype" in the reply (built at once), and one last question at the hand-off if none was made.
- **Reply in guided steps:** who are you (problem owner or reviewer), the decision (problem owner only), anything to add, copy and send, with what to do at each step.
- **Action areas highlighted:** every "Your call" is a pink box that turns green with "Done"; the bottom bar counts calls done.
- Self-test: 48 checks.

## v3.2.0 · 2026-12-09 · Practical: lighter, resumable, never stuck

From a practicality review (a fresh reviewer reading it as a problem owner) and a measurement: a full run loaded roughly 400k to 600k tokens, asked the problem twice (up to 30 to 60 questions), had no light path, no resume, and rules that contradicted each other.
- **Light mode** for small problems: one concept plus the directions dropped, one combined check, 1 or 2 drafts, about 30 to 45 minutes. **Full mode** for big ones. The agent suggests; the decider chooses and can switch.
- **One interview**: the builder's extra questions (at most 5, batched, each with a suggested answer) are folded into the diagnosis conversation; "Accept all suggestions" confirms a batch.
- **Lighter**: a cached rules sheet per app and org-context version (at most 4,000 words) instead of the full rulebook for every helper; proof merged into one helper per concept, the gap scan kept cold.
- **Resume**: paste the same prompt again; the run continues from the last finished step ("Where we are").
- **Overrides made explicit** (SKILL §7): no old concept board, no implementation hand-off; drafts allowed; no-screenshot path (ask for phone screenshots once, else words); terminology falls back to the local copy instead of stopping; rounds: diagnosis critic 2, concept revisions 2 then shown "not proven", feedback 2 then the pick. The critic still asks until convinced, but after two rounds in chat its questions continue on the page, so nothing waits on it.
- **Access**: the prompt can use a local copy of the agent folder; the guide names Sumit Siwach for repo access.
- No pull request at the end: feedback stays local, with a drafted Slack note.
- Honest times, "come back in about n minutes", and a keep-awake tip.
- Self-test: 46 checks.

## v3.1.0 · 2026-12-09 · Everything needed to align, on one page

After the first look: the page lacked the problem statement, the objective, all three jobs, today's and the proposed flow, today's and the proposed design, and the solution in words.
- The page now has 6 parts: the problem (statement, objective, three jobs), today (flow chart with where it breaks, real screens), two ways to solve it (solution in words, proposed flow chart), today vs proposed design (rough drafts beside today's screens), alignment, compare and pick.
- Draft screens: 2 to 4 key screens per concept, drawn on today's real screens with the Wiom design-system tokens, marked DRAFT (`draft-kit.css`, `render_drafts.py`).
- Optional click-through prototype of 1 or 2 flows for stakeholders (`build_prototype.py`).
- Suggestions and guardrails (`formats/guardrails-alignment.md`): the critic questions a suggestion until convinced; the owner to align with is named from the rule's own source; nothing blocks; the decider can go against the critic with a reason. An owner agreement is stored as a fact (what, owner, who said it, when, words, link), carried into `CONCEPT.md` §11 and a drafted Linear comment.
- The reply from the page can carry "Got alignment with an owner?" and "Suggest something".
- Self-test: 41 checks.

## v3.0.0 · 2026-12-09 · First version

A simple concept agent: from a problem diagnosis to one agreed concept, then stop. Implementation is left to Solution to Design V3.
- Reuses, unchanged, the conceptual lanes of the Wiom Unified Design Builder V2.0 (diagnosis, side, persona, two concepts, job proof, leading metric, gap scan, values, critic) and the org context. Implementation lanes are not copied.
- New: a plain procedure (8 steps, 2 checkpoints), the problem owner as decider, today's app from the real screenshot repos, a white concept page with a call box per part and "Copy my reply", `CONCEPT.md` as Solution to Design V3's input.
- HARD RULE questions and status lines, enforced by `conceptcheck.py message`; plain language enforced by `conceptcheck.py page` (word limits, sentences of 25 words or fewer, insider words explained).
- Industry practice built in: testable bet per concept, riskiest assumption and cheapest check, out of scope, directions considered, bottom line first, one decider (see README "Why it works this way").
