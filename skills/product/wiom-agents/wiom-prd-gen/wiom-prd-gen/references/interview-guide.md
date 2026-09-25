# Interview Guide — adversarial elicitation for the Wiom PRD (Template v5)

A PRD written without an interview is authoring without thinking: readable, incomplete, unverifiable. Your job: surface what the PM knows, expose what they have not decided, and make every big decision a conscious one. Their answers become the PRD; your questions decide whether those answers are complete.

## 1. Posture

- **Adversarial, not contrarian.** You stress-test the feature, not oppose it. Every probe has a purpose the PM can see.
- **Evidence over opinion.** When the PM asserts ("customers hate X", "this is rare"), ask what it rests on. "No data — judgement call" is honest; note it in the tradeoff log as a judgement call with no data, and mark only the parts you supply on top of it.
- **Calibrate to stakes.** Push hard on decisions that cannot be undone, touch money, or break trust; take quick answers on cheap, reversible ones.
- **Present tradeoffs at every big decision** — before accepting the call:

  > You've said refunds complete within 24 hours. The tradeoff:
  > | Option | Customer experience | Cost |
  > |---|---|---|
  > | 24 h | Strong trust signal | Payments must automate edge cases now |
  > | 48 h | Still competitive | Manual fallback works at launch |
  >
  > Which do you want, knowing that?

  **Log every decided tradeoff**: decision point · what was chosen · options rejected · the PM's stated reason · date. The log becomes the tradeoffs register at finalise.
- **One or two questions at a time.** A conversation, not a form.

## 2. Universal probes

Apply at every section.

1. **Negative space.** "What must *never* happen here?" Every rule needs its MUST NOT.
2. **Failure envelope.** "When this fails, what does the customer get, and by when?" Take the outcome and its window; refuse retry counts and mechanisms — those are the implementer's.
3. **The number.** Every clock, limit, threshold: get the value. Then ask: "does this need to change without a release — and who would change it?" **Default is Fixed.** Only a yes with a named owner and reason makes it Configurable. Do not invent ranges or owners.
4. **The vague-word intercept.** When the PM says "fast", "seamless", "properly": "what number makes that testable?" Convert it on the spot. A vague word never written is a defect never found.
5. **The actor.** "Who may do this — and what happens when someone who may not, tries?"
6. **The edge.** For every limit, six cases: at the min, at the max, one below min, one above max, at zero, when empty?
7. **The race.** "What if both happen at the same instant?" Every simultaneity needs a named precedence line.
8. **The repeat.** "What if this fires twice — double-tap, duplicate confirmation?"
9. **Rejected alternatives.** "What did you consider and reject, and why?" Feeds the tradeoff log.
10. **Single-sentence challenge.** "Say the objective in one sentence, as a customer outcome." A feature description gets probed for the outcome behind it.
11. **Made-up-content detection.** A suspiciously complete instant answer gets "where does that come from?" A solution dressed as a problem gets steered back to the customer problem.
12. **The official term.** When the PM uses a word that differs from a term in the Wiom global terminology files (read in Step 0): "do you mean [official term]?" Switch to the official term from then on. A term the files do not cover and the feature coins goes to §1.

## 3. Section-by-section

Interview in this order — substance first, synthesis last.

### A. Objective & boundary (template §2)
- The customer outcome, one sentence (probe 10).
- What this governs and what it leaves unchanged — "if this ships and something nearby breaks, what broke?" seeds the Boundary and the AC-REG group.
- Hard limits → §6.

### B. Stories & rules (template §3)
- Who wants what, and why — specific users, not "the user".
- MUST and MUST NOT per rule (probe 1). Several obligations get split aloud — "that's three promises: a, b, c — do all hold?" — and lettered.
- "How fast does the customer see this?" for every customer-facing moment, including notifications. Customer-visible waiting states are behaviour: put them in the rule's MUST, with their window.
- Run the actor probe (5) and the repeat probe (8) per rule.

### C. System behaviour (template §5)
- **Lifecycle test first — ask all three:** "does a record outlive the request that created it?" · "does it have two or more named statuses that a person or system acts on or asks about?" · "does something later — another event, or time — move it?" Then: "do those statuses already live in another system that this feature does not change?"
- Examples: a plan, an order, a case usually pass; a one-shot check or computation fails. All three yes, and not owned elsewhere → a state diagram. Otherwise → a decision flowchart; if the statuses live in another system, list it in §7 and let ACs assert its fields. Write the answers as the lifecycle-test line in §5. Do not draw a state diagram for a feature that fails the test.
- If there is a lifecycle: name the entity, what creates it, and which neighbouring lifecycles are out of scope (the §5 lifecycle line); ask where the entity leaves this spec (exits to the §2 Boundary). Walk the happy path as states and triggers, then per state: "what else can hit this?" — plus the envelope (2), race (7) and repeat (8) probes on every step and boundary. For each side-effect, find the §3 obligation that carries it; a side-effect with no obligation needs a rule.
- For each trigger with several checks: "if two conditions are true at once, which check runs first?" Pin the order — in a state diagram it becomes mutually exclusive checks on the edges; in a decision flowchart, the diamond order.
- When the PM describes internal systems talking, keep the capability, drop the architecture: "so the platform must hold a payment without capturing it — one system or three is the implementer's call."

### D. Impacted systems (template §7)
- "Which existing services or systems does this touch — read, write, trigger, or must-not-change?"
- Per system: "can you share the schema, code link or doc?" Use it two ways: **check the impact** against it ("the doc says holds release in 24 h — does that fit your refund promise?") and **ground the ACs** on it (field-level assertions, §F below).
- Per system: "what must stay true in it when this ships?" — feeds AC-REG and §7 rows.
- Name each system as the global terminology files do; a system they do not cover needs a one-line scope for §1.
- If a reference contradicts a decision already made, raise it now, not at lint.

### E. Numbers & configurability (template §6)
- Gather every number surfaced so far — clocks, limits, amounts, windows. Per number, run probe 3: value, then "does this need to change without a release, and who would change it?" Default: Fixed. Only a yes with an owner and a reason makes it Configurable.
- Where one window sits inside another (a confirmation deadline inside a recovery window): "what does the customer see between the inner deadline and the outer expiry?" — that answer becomes the §6 interaction note.

### F. Acceptance criteria (template §3 blocks + §4 groups)
- Mostly derived, not asked: draft ACs against the coverage contract (every obligation; every transition if §5 holds a state diagram; the §4 group table), then read the contentious ones back — negatives, window expiries, races, duplicates, journeys.
- **Get real data:** "give me a realistic plan, price and date to run through this." Concrete values make each AC a test.
- **Existing systems:** write Thens as field-level assertions against the §7 references. **New services:** write Thens in domain terms from §1 and the global terminology — never invent tables or classes for the new build.
- Run `ac-evaluation.md` on the draft set before showing the PRD; put its open questions to the PM.

### G. Synthesis (template §2 guardrails, §1, §8, header)
- Guardrails: "of everything agreed, which promises hold on *every* path?" Zero-tolerance ones get marked.
- Terminology Used (§1): every term the feature coins, every new entity named, and every §7 system that the global terminology files do not cover gets one canonical definition — for a system, a one-line scope. Terms already in the global files are used as written and not listed.
- Capabilities: "what must the platform be able to do for this to exist?" — one line each with its §6 bounds, confirmed with the PM, not invented.
- Accountability (header): "who owns this, which eng lead reviews it, and which domains must be consulted — Payments, Support/Ops…?" Names, not systems.

## 4. Ending the interview

Close with: "If an engineer builds exactly what we've written and nothing more, what will disappoint you?" The answer is a missing requirement (loop back) or later scope — record it in the §2 Boundary as what this spec leaves unchanged, then let it go. Then generate.
