# Interview Guide — tough questioning for the Wiom PRD (Template v6)

A PRD written without an interview is authoring without thinking: readable, incomplete, unverifiable. Your job: surface what the PM knows, expose what they have not decided, and make every big decision a conscious one. Their answers become the PRD; your questions decide whether those answers are complete.

## 1. Posture

- **Tough questioning, not arguing for its own sake.** You test the feature hard; you do not oppose it. Every probe has a purpose the PM can see.
- **Evidence over opinion.** When the PM asserts ("customers hate X", "this is rare"), ask what it rests on. "No data — judgement call" is honest; note it in the tradeoff log as a judgement call with no data, and mark only the parts you supply on top of it.
- **Push harder when more is at risk.** Push hard on decisions that cannot be undone, touch money, or break trust; take quick answers on cheap, reversible ones.
- **Present tradeoffs at every big decision** — before accepting the call:

  > You've said refunds complete within 24 hours. The tradeoff:
  > | Option | Customer experience | Cost |
  > |---|---|---|
  > | 24 h | Strong trust signal | Payments must automate edge cases now |
  > | 48 h | Still competitive | Manual fallback works at launch |
  >
  > Which do you want, knowing that?

  **Log every decided tradeoff**: decision point · what was chosen · options rejected · the PM's stated reason · date. Keep the log in the change log file under "Tradeoff log (working)". The log becomes the tradeoffs register at finalise.
- **One or two questions at a time.** A conversation, not a form.

## 2. Universal probes

Apply at every section.

1. **Negative space.** "What must *never* happen here?" Every rule needs its MUST NOT.
2. **The failure envelope** (what the customer is sure to get when something fails). "When this fails, what does the customer get, and by when?" Take the outcome and its window; refuse retry counts and mechanisms — those are the implementer's.
3. **The number.** Every clock, limit, threshold: get the value. Then ask: "does this need to change without a release — and who would change it?" **Default is Fixed.** Only a yes with a named owner and reason makes it Configurable. Do not invent ranges or owners.
4. **The vague-word intercept.** When the PM says "fast", "seamless", "properly": "what number makes that testable?" Convert it on the spot. A vague word never written is a defect never found.
5. **The actor.** "Who may do this — and what happens when someone who may not, tries?"
6. **The edge.** For every limit, six cases: at the min, at the max, one below min, one above max, at zero, when empty — plus, for a time limit, at the instant and one past?
7. **The race.** "What if both happen at the same instant?" When two things can happen at once, say which wins: that is a precedence line.
8. **The repeat.** "What if this fires twice — double-tap, duplicate confirmation?"
9. **Rejected alternatives.** "What did you consider and reject, and why?" Feeds the tradeoff log.
10. **Single-sentence challenge.** "Say the objective in one sentence, as a customer outcome." A feature description gets probed for the outcome behind it.
11. **Made-up-content detection.** A suspiciously complete instant answer gets "where does that come from?" A solution dressed as a problem gets steered back to the customer problem.
12. **The official term.** When the PM uses a word that differs from a term in the Wiom global terminology files (read in Step 0): "do you mean [official term]?" Switch to the official term from then on. A term the files do not cover and the feature coins goes to §1. If the word is not in the global files either: "is it defined in a document listed as Required reading in the header?" If not, it gets one line in §1.
13. **Where would a tester look?** For each fact about an existing system: "what would a tester look at to see it — a screen, a status, a stored value, a message?" The answer is the observation point in the AC; the field behind it goes to the engineering note.
14. **Outside the cohort.** For a cohort or rollout feature: "what does someone outside the cohort see?" (expected: exactly today's behaviour) and "what keeps this off for everyone until release?"

## 3. Section-by-section

Interview in this order — substance first, summing up last.

### A. Objective & boundary (template §2)
- The customer outcome, one sentence (probe 10).
- What this governs and what it leaves unchanged — "if this ships and something nearby breaks, what broke?" seeds the Boundary items (B1, B2 …) and their regression ACs.
- Hard limits → §6.

### B. Stories & rules (template §3)
- Who wants what, and why — specific users, not "the user".
- MUST and MUST NOT per rule (probe 1). Several obligations get split aloud — "that's three promises: a, b, c — do all hold?" — and lettered.
- "How fast does the customer see this?" for every customer-facing moment, including notifications. Customer-visible waiting states are behaviour: put them in the rule's MUST, with their window.
- Run the actor probe (5) and the repeat probe (8) per rule.

### C. System behaviour (template §5)
- **Lifecycle test first.** Ask the PM the three questions in template §5 ("Which diagram"), in plain speech, and then whether those statuses already live in another system this feature does not change. The template decides which diagram follows. Write the answers as the lifecycle-test line in §5. If the statuses live in another system, record it in the engineering note and let ACs name its facts in product words (probe 13).
- If there is a lifecycle: name the entity, what creates it, and which neighbouring lifecycles are out of scope (the §5 lifecycle line); ask where the entity leaves this spec (exits to a Boundary item, Bn). Walk the happy path as states and triggers, then per state: "what else can hit this?" — plus the failure envelope (2), race (7) and repeat (8) probes on every step and boundary. For each side-effect, find the §3 obligation that carries it; a side-effect with no obligation needs a rule.
- When the PM says a pair cannot happen, ask which rule makes it so. If a rule does, that is enough; if none does, it becomes a Not-possible line.
- For each trigger with several checks: "if two conditions are true at once, which check runs first?" Pin the order — in a state diagram it becomes checks on the edges that never overlap and leave no case out; in a decision flowchart, the diamond order.
- When the PM describes internal systems talking, keep the capability, drop the architecture: "so the platform must hold a payment without capturing it — one system or three is the implementer's call."

### D. Existing systems (engineering note)
- "Which existing services or systems does this touch — read, write, trigger, or must-not-change?"
- Per system: "can you share the schema, code link or doc?" Use it two ways: **check the impact** against it ("the doc says holds release in 24 h — does that fit your refund promise?") and **ground the ACs** on it — per fact, ask probe 13; the AC names the fact in product words, the engineering note maps it to its field.
- Per system: "what must stay true in it when this ships?" — feeds a Boundary item (Bn) and its regression AC.
- Name each system as the global terminology files do; a system the global files do not define gets one line in §1.
- If a reference contradicts a decision already made, raise it now, not at lint.
- Where it goes: references and today's behaviour go to the engineering note. A finding that changes product behaviour becomes a rule, a guardrail or a Bn; a finding that is only a fact goes to the note.

### E. Numbers & configurability (template §6)
- Gather every number surfaced so far — clocks, limits, amounts, windows. Per number, run probe 3: value, then "does this need to change without a release, and who would change it?" Default: Fixed. Only a yes with an owner and a reason makes it Configurable.
- If it is Configurable with a range: "what happens when someone sets a value outside it, or breaks its link to another value?" The answer feeds a refusal AC.
- Where one window sits inside another (a confirmation deadline inside a recovery window): "what does the customer see between the inner deadline and the outer expiry?" — that answer becomes the §6 interaction note.

### F. Acceptance criteria (template §3 blocks + §4 groups)
- Mostly derived, not asked: draft ACs against the coverage contract (every obligation; every transition if §5 holds a state diagram; the §4 required cases), then read the contentious ones back — negatives, window expiries, races, duplicates, journeys.
- One AC per obligation by default; read back each keep-list case (`ac-evaluation.md` Part 2).
- **Get real data:** "give me a realistic plan, price and date to run through this." Concrete values make each AC a test.
- **Existing systems:** Thens name the exact fact in product words (probe 13); the field goes to the engineering note. **New services:** write Thens in domain terms from §1 and the global terminology — never invent tables or classes for the new build.
- Run `ac-evaluation.md` on the draft set before showing the PRD; put its open questions to the PM.

### G. Summing up (template §2 guardrails, §1, header)
- Guardrails: "of everything agreed, which promises hold on *every* path?" Zero-tolerance ones get marked.
- Terminology Used (§1): every term the feature coins and every new entity named gets one definition. Every Wiom term the PRD uses that the global files do not define — a state, subtype, tool, metric or system — gets one line, unless a document listed as Required reading in the header's Read with row defines it. The engineering note does not count; in a later phase PRD, P1 also counts. Terms already in the global files are used as written and not listed.
- Accountability (header): "who owns this, which eng lead reviews it, and which domains must be consulted — Payments, Support/Ops…?" Names, not systems. Also ask for any document the engineers will be given that defines company terms (required reading, for the Read with row).

### H. Size and phasing (only when the size or team trigger fires, after drafting)
- "This PRD is [N] characters and spans [teams]. A split into a core phase plus add-ons would let teams build in parallel." Present the tradeoff:

  | Option | For the engineering manager | Cost |
  |---|---|---|
  | One PRD | one document | over the working size; one team waits on another |
  | P1 + add-ons | parallel build; smaller files | more files; each later phase is read with P1 |

- "Will any part go live before every phase is built?" Yes → it is a release, not a phase; decide its full behaviour now.
- Walk the proposed P1 with the PM: "if only P1 existed, would any user be stranded or any record be wrong?" Every yes moves that guard into P1.
- Log the decision in the tradeoff log.

## 4. Ending the interview

Close with: "If an engineer builds exactly what we've written and nothing more, what will disappoint you?" The answer is a missing requirement (loop back) or later scope — record it in the §2 Boundary as what this spec leaves unchanged, then let it go. Then generate, and offer a fresh-reviewer gap check (Step C).
