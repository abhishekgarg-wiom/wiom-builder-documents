# Context set review

**What this is.** A review of the ten files in `context/`, against their stated purpose: to let AI agents across Wiom — agents that also have code and data access — understand problems and build solutions grounded in the reality of Wiom's users, market and strategy.

**Status.** 15 September 2026. Findings only; no context file was edited. Every quotation below was checked against the file. Claims about the analytics layer were checked against the live semantic layer, not inferred.

**The short version.** The files are individually well made — disciplined, honest about their gaps, and unusually thoughtful about how they might be misused. As a *set* they do not yet work, for three structural reasons: there is no entry point, there is no rule for which file wins, and the join to data and code is missing on both sides.

---

## 1. The three highest-leverage changes

### 1.1 Write `context-index.md`

It is currently zero bytes, at the root of the directory agents are pointed at.

The ten `**Use it when.**` lines only work as a routing table if you already have all ten files open. That is circular: the routing information is distributed across the things being routed to. An agent with a task and a directory listing has filenames, a two-tier numeric split nobody explains, `WIP` on two files, and a numbering sequence that jumps 00, 01, 03, then 10–14.

Loading order changes the answer. An agent that reaches `12` without `03` will not know that "always at least two CSPs per locality" is settled, and will propose consolidating. An agent that reaches `11` without the terminology file will write "subscriber" and "ticket" throughout.

**Proposed content:**

```markdown
# Context index

**What this set is.** Everything an agent needs to understand Wiom before proposing
anything. You also have code and data; these files tell you what the code and data mean,
what is already decided, and what must not be broken.

**If in doubt, load all ten.** The set is about 1,550 lines and fits comfortably. Sampling
is what produces confidently wrong answers.

## Start here, by what you are doing

| If you are… | Load |
|---|---|
| Naming anything, or writing prose about Wiom | `Wiom-Operational-Terminology`, then `Wiom-System-Terminology` |
| Asking why a number moved | `02-Wiom-Evidence-Principles`, `10`, then the side file (`11` or `12`) |
| Designing or reviewing a customer-facing change | `00`, `03`, `11`, `14` |
| Designing or reviewing a CSP-facing change | `00`, `03`, `12`, `13` |
| Deciding which problem to solve, or whether a fix is worth building | `10`, then the side file |
| Judging whether something is already settled | `03`, plus the settled-questions section of `11` or `12` |
| Writing a strategy or positioning argument | `00`, `01`, `03` |

## Load order

Terminology first — otherwise everything downstream is mis-said. Then `00` for the limits,
`03` for what is already settled, then the side-specific pair, then `10` last: leverage
analysis is scaffolding over the rest, and its section 5 assumes `00` sections 5 and 7 are
already known. `01` is load-on-demand; it is the one file most tasks can skip.

## When two files disagree

1. **Terminology wins on any word.** Scoped to vocabulary only. Identifiers are exempt — see
   rule 9 of that file.
2. **Hard limits** — `00` §5 tests 1 and 3, and the `00` §7 structural boundary. Crossing one
   is never a recommendation; it is an escalation.
3. **Settled positions** — `03`, plus the settled-questions sections of `11` and `12`.
   Reversing one is an escalation with a named trigger, not a proposal.
4. **Binding sections** — `10` §7, `11` §9, `12` §11, `13` §6, `14` §6. These govern method
   within the above.
5. **Everything else** is a reasoning aid and is meant to be argued with.

**Redesign first; escalate only when redesign is impossible within the hard limits.** These
are sequential, not alternative.

## The two tiers

`00-global-context/` is what is true about Wiom — the company, the market, the settled
choices, the vocabulary. `01-solution-context/` is how to decide what to build. Unnumbered
files are cross-cutting and load first. The numbering is non-contiguous by design: `02` and
`04`–`09` do not exist.
```

Also correct the root `CLAUDE.md`, which still says "`context/` is three zero-byte placeholders." That has not been true since the set landed.

FEEDBACK FOR CLAUDE - Broadly agree with the above. However, we should not anchor just on "numbers" but on specific filenames to reference them as the numbers may be interpretated incorrectly. Also the Claude.md should have instructions to check the filenames in case of updates and changes and update these instructions. 

### 1.2 Add the identifier exemption, and an evidence file

**These are one change in two parts.** The first stops the terminology files from breaking data work. The second supplies the reasoning layer the stated purpose requires and the set currently lacks.

**Part one — the identifier exemption.** `Wiom-Operational-Terminology.md:13` says:

> 1. Use the **canonical term**. Never substitute a banned or deprecated word, even if the person you are answering used one.

The live semantic layer — 1,362 metrics, which these same agents have a tool for — includes `partner_reported_active_customers` and seven more `partner_reported_*` metrics, `psf_balance`, `psf_per_active_customer`, `bonus_claim_rate_m0`, and a source table named `partner_janam_kundli`. Every one of those uses vocabulary this file bans: "Partner" retired at v0.2, "PSF" at v0.4.

An agent that reads rule 1 and then calls `list_metrics` has two options, both wrong: refuse to name the metric it just queried, or silently rename it and emit a query that cannot run. This fires on the most common task shape in the set — anything touching data.

The authors knew this category existed. §5.2 carves out `M+` "only when quoting a column or query". It was never generalised.

**Proposed — add as rule 9 in §1:**

> 9. **Identifiers are exempt.** Metric names, column names, table names, event names, API fields and repository paths are quoted verbatim, including banned and deprecated words — `partner_reported_active_customers` stays exactly as it is. The bans in this file govern your prose. Never rename an identifier to comply, and never invent a compliant alias for one. When an identifier's name conflicts with canonical vocabulary, quote the identifier and use the canonical term in the sentence around it.

**Part two — `02-Wiom-Evidence-Principles.md`.** Across all ten files, "data" appears fourteen times and every instance is incidental — the transport layer, mobile data caps, the CSP's phone having weak data. The only genuine evidence guidance in 1,550 lines is two paragraphs of `10` §6 ("Silence is data", "Read the slope, not the height").

Meanwhile the semantic layer is doing that work itself, and doing it well. `r15_churn_rate` carries in its own description:

> CANONICAL churn rate (audit C8): a bare "churn rate" ask means THIS metric. The trial-cohort variants r0_recharge_churn_rate / r1_recharge_churn_rate are a different fact (fct_early_churn_daily) and cohort denominator — not interchangeable.

And `partner_reported_active_customers` is labelled NON-CANONICAL, diverging from `active_customers_r15`.

So an agent asked the single most common analytical question at a pay-as-you-go company — "why did churn rise?" — gets, from this set: no definition of churn, a principle about not flagging people who have not recharged, and no pointer to the layer that holds the real answer.

The new file should follow the house shape — a short preamble, coded principles, a symptom table, one binding section. Minimum contents:

- **Canonical versus reported.** A number from a scorecard and a number from the system of record are different facts. Name which one you used.
- **Denominator first.** Before explaining why a rate moved, establish whether its denominator moved.
- **Cohort mix before behaviour.** A blended rate can move with nobody changing their behaviour.
- **Silence is a reading, or an instrumentation failure.** Extend `10` §6: establish which before interpreting it.
- **"A metric moved" is not "the thing moved."** The name is a label, not a definition.
- **The metric's own description outranks intuition about its name.** Read it before using it.
- **A recharge gap is not churn** — restored from the archived working rules, where it was load-bearing and is now absent everywhere. The precise metric definition belongs to the analytics layer; ask for it rather than assuming one.

FEEDBACK FOR CLAUDE - Agree with both points, ensure that rule 9 is clear and consider other places to give instructions so that identifiers are not overridden to stay true to terminology files and lead to issues in data or code retrieval. The terminology files are primarily for agent prose and document usage to ensure consistency. Also agree with creating an evidence principles but add to the solution context folder, not the global context folder. Side note - I have update the filenames in global context to fix the numbering. Make appropriate updates across documents. 

### 1.3 Resolve redesign-versus-escalate, and the `00 §8` figure contradiction

**Redesign versus escalate.** `12:23` says:

> Every CSP-side decision passes these, in order. If one fails, redesign the decision. Do not trade it against something else, and do not send it up for an exception.

`10:159` says the opposite for the same event:

> So a finding that the strongest available lever would cross one of them is a real finding, and worth saying plainly — but it is an escalation, not a recommendation.

And `03`'s preamble says to "take that to a person rather than settling it in a document."

An agent whose best available fix fails `12`'s gate has two documented, incompatible next steps. Precedence conflicts like this do not produce visible errors — they produce agents that pick whichever file they loaded last, inconsistently, with confident prose either way.

**Proposed — add to `12` §11 and to the index ladder:** *Redesign first. Escalate only when no redesign satisfies the gate within the hard limits. These are sequential, not alternative: escalation without an attempted redesign is an exception request, which this file does not grant.*

**The figure contradiction.** `00` §8 lists five figures and says they are "the only Wiom figures that may be stated as fact." But three structural constants are stated as fact elsewhere in the same set: the 30-day ISP cycle (`00:88`), "always at least two" CSPs per locality (`03:53`), and "ten times bigger, not ten per cent" (`00:63`).

So `00` §8 currently forbids figures that `00` §5 and §7 state.

**Proposed — add to `00` §8:** *Structural constants may also be stated: the 30-day ISP cycle, at least two CSPs per locality, and a scale ambition of ten times rather than ten per cent. These describe how the model is built rather than how it is performing, and they do not go stale the way a rate does.*

FEEDBACK FOR CLAUDE -- I think remove 12:23 entirely. Overall, one important consideration is that the solution context should provide guidance and not prescription, and it should not bound an agent's creativity but still keep it aligned with our principles and strategy. Make amendments accordingly in the context files. 

---

## 2. Must fix

### 2.1 `13` has the CSP collecting cash; `00` makes that a hard limit

`13:23`:

> He runs a cash business in a small local territory. He collects recharge cash at doorsteps…

`00:87` lists under what a CSP does **not** do: "Find customers, set pricing, collect payment, or own the customer." `00:68` makes it non-negotiable:

> Tests 1 and 3 are hard limits… So is the structural boundary set out in section 7: the CSP does not own the customer, set pricing, or collect payment.

`12` P2 and F2 forbid it independently.

This is the sharpest contradiction in the set, because both agents are reading their documents correctly. One designs a cash-collection surface from the persona; the other rejects it as a structural breach. `13` also builds the owner-operator's entire fear list and question order on cash handling, so this is not a stray sentence.

The likely truth is that `13` describes observed reality while `00`/`12` describe the target model — but no file says so, so an agent cannot tell.

**Proposed replacement for `13:23`:**

> He runs a cash business in a small local territory. Customers still hand him cash — a practice the model is designed away from rather than built on, since `00` §7 places collection with Wiom. He renews the upstream ISP plan on a third-party portal using his own saved login, and claims what he has earned in the app.

**And add to `13` §6:** *Never design a surface that assumes or eases cash collection by a CSP. Where he is holding cash today, the surface's job is proof and handover, not collection.*

FEEDBACK FOR CLAUDE -- Agree with the above. The cash collection type of activity described in the persona is not specific to how he operates with Wiom but in general (as he may also sell other internet plans from other ISPs or providers to his customers). 

### 2.2 `11` miscounts its own principles

`11:17`: "The first is to walk all thirteen principles against a proposal". `11:189`, inside the binding section: "An answer that tours all thirteen is a scoring exercise wearing the clothes of an analysis."

The file contains four C-codes and eleven P-codes. Thirteen is neither. Since §3 says the C-codes are architectural rather than decisions, the binding set is the eleven.

**Proposed:** change both to "all eleven principles in section 5". A wrong count inside a binding section corrodes trust in every other count in the set.

FEEDBACK FOR CLAUDE - Agree

### 2.3 `14` points at the wrong binding section

`14:7` says "Only section 5 binds." Section 5 is a table of conflicts; the binding section is `## 6. Working with these shapes` at line 74. `14:15` repeats the error. `13:7` gets it right, which makes the inconsistency between two sibling files worse.

**Proposed:** change both references in `14` to section 6.

FEEDBACK FOR CLAUDE - Agree

### 2.4 `P1`–`P11` mean different things in `11` and `12`

Both files tell agents the codes exist "so a decision can say which principle it turned on, and so two people can check they are arguing about the same thing." But `11` P2 is "Our delay does not consume what they paid for" while `12` P2 is "The customer is Wiom's"; `11` P7 and `12` P7 are likewise unrelated.

Any artefact touching both sides produces an unresolvable reference.

**Proposed:** prefix by side — `CX-P1`…`CX-P11` in `11`, `CSP-P1`…`CSP-P11` in `12` — and add one line to each code paragraph: *Codes are scoped to this file and carry the `CX-` prefix; CSP-side codes carry `CSP-` and are a different set.*

Related: `11`'s `C1` collides with the governed `C1` in `Wiom-Operational-Terminology` §2, where C1 is a clause number, not an abbreviation. The two meanings are adjacent enough — both about single ownership of truth — that an agent will merge them silently. Renumber `11`'s axioms to `CX-A1`…`CX-A4`.

FEEDBACK FOR CLAUDE - Agree with this, fix holistically and carefully to ensure it is precise and does not lead to drift. 

### 2.5 `11` §2 step 3 points at frameworks that do not exist

`11:29`:

> | 3 | **The standing frameworks** — identity, trust signals, harm, obligation, and the boundary between what we hold and what we say. | Derive the answer from it. Stop. |

This is step 3 of a five-step binding filter, and it tells the agent to *derive an answer from* these. Trust signals and obligations are partly specified in `11` §6. Identity, harm, and the communication boundary appear nowhere in the set. An agent reaching step 3 either invents a framework or skips to step 4 — and skipping means precedent decides a question doctrine should have answered.

**Proposed:** *The standing frameworks — identity, trust signals, harm, obligation, and the boundary between what we hold and what we say. Only trust signals and obligation are specified here, in section 6. The others are not yet documented in this set: say so and ask, rather than deriving one.*

`10` §8 handles its own gap exactly this way, and is the model.

FEEDBACK FOR CLAUDE -- In general, both 11 and 12 are guiding documents on how to develop solutions/ systems/ processes for customers and CSP. They should be self contained and clear and give direction on tradeoffs. If they refer to items that are unavailable or unclear, or do not serve the purpose of guidance to the agent, then omit them. REVIEW THESE CHANGES WITH ME FIRST. 

### 2.6 `12:83` "a locked principle" has three possible referents

> Performance is read as a weekly pattern, never a single event. A breach of a locked principle stops immediately.

"Locked" could mean a principle in a LOCKED governance document — but `12` is itself a working draft, on which reading the rule never fires; or the Fundamental Principles behind FPV, which is a defined enforcement concept in the system terminology; or any of the eleven P-codes in §5. These trigger stoppage under very different conditions. `12:178` and `12:103` drop the qualifier entirely, widening it further.

**Proposed:** name the governed concept explicitly, and align lines 103 and 178 to the same term.

FEEDBACK FOR CLAUDE - Yes be explicit in all the rules about the governed concept. 

### 2.7 `12:27` gate test 1 admits two opposite readings

> Does this keep the customer experience the same at scale?

Reading one: the experience must not degrade as volume grows — a floor. Reading two: the experience must be uniform across customers and CSPs — a consistency requirement. A change that improves the experience for some customers passes the first and fails the second. This is a hard gate whose failure means reject, so the ambiguity is expensive.

**Proposed:** split into two tests — *Does this hold the customer experience at or above its current standard as volume grows?* and *Does this keep the customer experience consistent across every CSP?* — each with its own reject.

FEEDBACK FOR CLAUDE - Agree make the change. 

### 2.8 Terminology violations in the files that defer to terminology

Ten lowercase `netbox` across `00` (seven), `01` (one) and `03` (one), against `Wiom-Operational-Terminology:159`: "Written `Netbox` — never `NetBox`, `net box` or `netbox`."

And `10:169` uses "a partner with no volume" — a term retired at v0.2, in the file most often read for analysis framing, while `12:228` enforces "CSP, never partner" two files away.

**Proposed:** capitalise all ten; change `10:169` to "a CSP with no volume".

FEEDBACK FOR CLAUDE - Agree


### 2.9 `11` §4 uses "doctrine" and "parameter" against their governed definitions

The terminology file defines **Doctrine** as a governing document, countable, with an explicit ban on the unqualified form. `11` uses it as a mass noun meaning "the class of architectural commitments". **Parameter** is governed as a value tunable *without changing behaviour*; `11` uses it for thresholds whose whole purpose is to change behaviour.

**Proposed:** retitle `11` §4 to "What is architecture and what is a threshold" and rewrite in those terms; or, if the words are kept, add: *Used here in the architectural sense, not the governed senses in `Wiom-Operational-Terminology` §2.*

Related: "category", "harm", "trust signal" and "obligation" carry architectural weight in `11` — §9 keys its strongest escalation rule to whether a change "would alter what a category means" — but none is governed by either terminology file. Either close the list in `11` §4 (*The four categories are exactly: harm, trust signal, obligation, state*) or raise them for addition to the terminology governance vocabulary, which already governs Parameter, Invariant and Doctrine.

FEEDBACK FOR CLAUDE - Agree and we should use the terminology consistently. For doc 11 - "category", "harm", "trust signal" and "obligation" - these may not be established terms yet but are just prose, determine if they need to be updated or can be kept as is. 

---

## 3. Worth doing


**The `11` P3 seam.** P3 says walking away from a short recharge creates no refund obligation. True as stated, but the adjacent case is the one the model exists for: a customer who stopped because cash ran out. P3 gives an agent language to classify that as their own choice. Add: *Inability to pay is not the same as walking away: where cash flow rather than choice ended the tenure, that is a cash-flow-fit question for the plan design, not an obligation question for this customer.*

FEEDBACK FOR CLAUDE -- Agree

**The `11` P9 seam.** P9 forbids normalising chronic under-delivery. `03` §1 accepts, as a settled cost, that quality varies with infrastructure Wiom does not own. An agent asked about a persistently under-performing locality gets "never normalise it" and "an accepted cost" from two binding-adjacent files. Add to P9: *Where the local infrastructure cannot carry the plan sold, the failure is in what was sold there — correct the offer, the serviceability promise or the coverage, never quietly re-baseline the customer's expectation.*

FEEDBACK FOR CLAUDE -- "Local infastructure" is in the domain of the CSP to maintain, improve, fix - and an area where we can also give them support (via capital, tools, guidance, solutions etc). So local infrastructure limitations can be factored in when thinking about the primitives, but there should be an aspiration from the CSP and Wiom to overcome them in the long term. Be clear about this so that it does not become a crutch to override the right long term decisions to be made. 


**`12` P4 uptime attribution.** P4 says a CSP carries only what they control, and lists uptime. `03` §1 says quality varies with whoever built the local infrastructure. As written, P4 is stronger than the model can honour, and quality enforcement designs will attribute infrastructure limits to CSPs — breaking `12` S2 and gate test 3. Bound it: *uptime to the extent the local infrastructure permits; where the ceiling is the infrastructure rather than the CSP, that is a coverage and standards question, not a performance finding.*

FEEDBACK FOR CLAUDE -- "Local infastructure" is in the domain of the CSP to maintain, improve, fix - and an area where we can also give them support (via capital, tools, guidance, solutions etc). So local infrastructure limitations can be factored in when thinking about the primitives, but there should be an aspiration from the CSP and Wiom to overcome them in the long term. Be clear about this so that it does not become a crutch to override the right long term decisions to be made. 

**The ₹23 drift.** `00:102` qualifies it precisely: "the smallest recharge, not what a customer pays to start — a customer's first plan runs about a month." `14:17` drops the qualification and adds "the message that travels". An agent writing customer-facing copy from `14` alone will present ₹23 as the entry cost, which `00` says it is not — and which `14`'s own comparer persona is built to punish. Carry the qualification or drop the number.

FEEDBACK FOR CLAUDE -- "a customer's first plan runs about a month" this is INCORRECT. Remove this line. Make both consistent - the recharge small recharge entry price and the flexibility that it offers are critical for positioning (for the "message that travels").

**One citation convention.** In use across the set: `00-global-context/03`, bare `03`, `00` section 7, `` `Wiom-Operational-Terminology` ``, lowercase prose, bold, and unqualified "section 5" meaning a section of the current file. `` `03` `` is ambiguous between the file and a section. Recommend `` `NN` §N `` for other files, `§N` alone for self-reference, exact filename in backticks for the terminology files, and never the directory path — the directory is an organisational detail that will change.

FEEDBACK FOR CLAUDE -- fix and make it clean and consistent and precise. ENSURE NO DRIFT. 

**Restore "a pilot is not a policy."** It was in the archived working rules, nothing else in the set covers it, and agents reading code will find feature flags and experiments with no rule for how much authority to grant them.

FEEDBACK FOR CLAUDE -- very much agree - its very important that we run pilots that help us refine, challenge our beliefs and policies!

**Say where the numbers live.** Four files say "ask where it lives"; none says where. `13`'s whole premise is a CSP whose central question is "how much, when, and where will I see it?" — and an agent designing that screen may state no amount, no timing, no threshold. Add a pointer in `00` §8: the analytics layer for metrics, named human owners for commercial terms.

FEEDBACK FOR CLAUDE -- agree with this.

**The delivery-practice gap.** `10` §8 honestly says nothing here covers who owns an outcome, how work is reviewed, or how it ships — and forbids inferring it. For "write a PRD", the set's correct behaviour is therefore to decline. Either write that file, or say in the index that artefact shape comes from the skills library and is deliberately out of scope.

FEEDBACK FOR CLAUDE - This is not in the scope of these context files as such. These files are an aid to the overall agentic delivery process that is being defined (does not need to be stated explicility, this is more an FYI for you)

**Redundancy worth collapsing.** The customer-ownership boundary is stated three times (`00` §7, `03` §2, `12` P2); `12` P2 handles it correctly by pointing rather than restating, and `03` §2 should do the same. "Automation over headcount" appears in `03` §9, `00` §4 and `00` §5. `10:155` paraphrases `00` §5's test structure and will silently go stale if `00` is edited.

FEEDBACK FOR CLAUDE - Go for it. Ensure no drift or made up content is introduced when doing so. 

**One contradiction between the two highest-authority files.** `00` §8 says the 150 million target segment counts *people, not households*. `Wiom-Operational-Terminology` §3.2 says households. Fix the terminology entry.

FEEDBACK - fix to households. 

---

## 4. Optional polish

- `WIP` sits in two filenames while the other three carry status only in the Status line. An agent may discount the two files whose names say WIP.
- The terminology files carry no number, so the highest-authority document in the set sorts last in a directory listing.
- `Wiom-System-Terminology` §1 numbering runs 1, 2, 3, 4, 7, 5, 6.
- `Wiom-System-Terminology` §5 CAEO names its own unresolved contradiction and leaves it. Honest, but CAEO appears in the analytics layer too, so it is worth a ruling.
- `01` is the weakest file and says so. It earns its place for "why incumbents cannot copy this"; the index should mark it load-on-demand rather than leaving agents to load it by default.

FEEDBACK FOR CLAUDE - Sure fix this.

---

## 5. Systemic patterns

**Parallel files drift apart.** `11` and `12` were built from one template and then edited independently: identical code namespaces for different content, near-identical framing paragraphs, but divergent counts. `13` and `14` likewise, with one correct and one incorrect binding pointer. Any fix should be applied to the pair, not to one file.

FEEDBACK FOR CLAUDE - ABSOLUTELY FIX THIS!

**Authority is asserted but not wired.** Four files declare that the terminology file outranks them; three of the five global files violate its most repeated spelling rule; and the terms carrying the most architectural weight in `11` are governed by neither terminology file. The precedence claim is currently an intention rather than something an agent can enforce.

FEEDBACK FOR CLAUDE -- this is because 11 is not fully implemented yet, so the terminology is currently prose till adopted. Fix the other spelling issues etc. 

**Hand-maintained counts drift.** "thirteen", "Only section N binds", "the four that do not bend" — three of these are currently wrong. Where the exact number is not itself load-bearing, prefer "every principle in section 5" to a literal count.

FEEDBACK FOR CLAUDE -- AGree with this clearer for an agent and reduces errors. 

**Binding sections restate their own rules more softly above.** Every file separates reasoning from binding rules, which is good design. The failure is that the prose above often repeats a binding rule with a hedge attached — "should rarely", "generally" — so an agent reading top to bottom meets the weak form first. Where a rule appears twice, the non-binding statement should match the binding wording or be cut.

FEEDBACK FOR CLAUDE -- agree with this, makes sense. ensure its precise. 

---

## 6. What the set does well, and should keep

Worth recording so it survives revision:

- **The binding/non-binding split**, declared in the preamble and fenced in one section. It is the single best structural decision in the set.
- **Honest gap-marking.** `10` §8 says plainly that delivery practice is undocumented and forbids inferring it. That is better than a plausible invention, and it is the pattern §2.5 should adopt.
- **Pointing rather than restating.** `12` P2: "This follows from the structural boundary in `00` section 7 rather than restating it." Every other cross-file overlap should copy this.
- **Naming a seam instead of dissolving it.** `12` §7 F4 names its tension with `03` §6 rather than pretending it resolves. That is the model treatment for the seams in §3 above.
- **The personas' evidence discipline** — `13` marks the admin shape as extrapolated rather than observed, so an agent knows which half to trust.

---

## 7. A note on provenance

Three reviewers with no prior context read the set independently. Every finding above was then checked against the file: quotations re-read, counts recounted, the metric names and their canonical/non-canonical labels confirmed against the live semantic layer rather than assumed.

Several of the defects are in files written in the session that produced them — including `10:169`'s deprecated "partner", which survived while that same rule was being enforced two files away. That is the argument for fresh reviewers over self-review, and for re-running this exercise after the next round of edits rather than trusting that the fixes landed.
