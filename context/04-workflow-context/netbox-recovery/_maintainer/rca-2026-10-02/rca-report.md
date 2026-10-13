# Root-cause report: netbox-recovery folder defects → workflow-context generator

Input: 126 graded folder defects from restructure run `wf_6c8bdf89-40d` (4 rounds, NOT PASSED), each re-analysed
for origin, catching stage, decision relevance (scoped rubric) and whether it is still present. Generator,
TEMPLATE.md and RUBRIC.md read as they stand on disk (including the uncommitted R7/R9 scoping).

## Headline findings

1. **Scoping R7/R9 does not make most client detail minor.** 104 of 126 defects stay decision-relevant
   under the scoped rule. Of the 38 CSP-app client defects, 31 stay decision-relevant, because they change
   "what an actor is shown versus what happens" or the solver's option depends on them (the hinge clause:
   idx 0, 33, 34). Only 22 defects become implementation-level. Of those, 4 had been graded major (6, 7, 26,
   35: analytics schemas, event wiring). The scoping is correct and should stay, but it will not pass the
   loop alone. The blocker is in generation, chiefly in the evidence base.
2. **59 of 126 defects (47%) started in the evidence base** (47 silent, 12 wrong), and this run never
   re-checked it. The run was `restructure` mode: the v1 evidence base was taken as given. Every
   compose-stage check (card-verify) also uses that evidence base as its reference. So a gap in the
   evidence base passes every later stage, and only a grader who reads code can catch it.
3. **There is no omission check anywhere in the build.** Card-verify checks the claims a card makes, never
   the evidence-base facts the card dropped. issues.md and 00-core.md are never verified at all; the only
   check on them is a Sonnet lint. Together this produces 35 COMPOSE-OMISSION, 22 COMPOSE-DISTORTION and
   5 CROSS-FILE-DRIFT defects.
4. **Fixes are never written back to the evidence base.** The reviser edits only agent-facing files. At
   least 25 rows note that the fix is missing from `_maintainer/evidence-base.md` (for example 16, 17, 19,
   20, 24, 25, 29, 30, 33, 37, 64, 65, 73, 89, 106, 107). A refresh, which recomposes from the evidence
   base, will bring these errors back.
5. **Budgets are saturated.** Every card ended each round at 2,995–3,000 words, and the core ended at
   4,997. Revisers cut facts to fit: 22 (an Earnings mention), 66 (an IVR-PIN fact a previous round had
   added), and 5 (an old phrase left in place while the new one was added). Meanwhile the cards still
   carry implementation-level detail (Hindi strings, page names, analytics names) that the scoped rubric
   says can go.

## 1. Root causes, ranked by decision-relevant defects explained

Every decision-relevant defect is assigned to exactly one primary cause. The full mapping is in the appendix.

| # | Root cause | DR defects | Where it should be caught |
|---|---|---|---|
| RC1 | The client apps were not read as their own source of truth. The evidence read stopped at the gateway and assumed the app renders what the server sends. | **25** | evidence-read / evidence-verify |
| RC2 | Card compose drops facts the evidence base holds, and no stage looks for omissions | **25** | card-compose / card-verify |
| RC3 | Paraphrase and compression distort facts: dropped qualifiers, merged facts, collision words, miscalibrated labels | **15** | card-compose / card-verify / core |
| RC4 | The evidence base records no per-transition, per-flag or per-field attributes, so consequences are never derived | **14** | evidence-read / evidence-draft |
| RC5 | Sibling modules, adjacent workflows and parallel writers were never swept for precedents | **8** | evidence-read (plan) |
| RC6 | issues.md is reframed by Sonnet in ~60 words and never verified | **7** | issues-reframe |
| RC7 | The core is composed once, never verified, and not recomposed after evidence-base revisions; the lint is an LLM | **5** | core-compose / lint |
| RC8 | The reviser trusts grader fix text, edits only the named section, and cuts facts for budget | **5** | eval-revise |

**Cross-cutting pattern: unscoped absence or universal claims.** At least 18 decision-relevant defects are
claims of the form "no X exists", "only", "never" or "the only defect", stated without the layer that was
searched: 0, 3, 14, 16, 18, 19, 20, 21, 30, 33, 42, 45, 85, 101, 108, 113, 124, 125. They come from all
three stages (evidence-read, compose, reframe), so the fix is a rule applied at every stage (see RC1 and
RC3 changes).

### RC1: client apps not read as a source of truth (25)
The evidence base inferred app behaviour from the gateway's responses, or read only part of the client:
- **0, 33**: "The app's deep-link handler has no pickup route." The reader stopped partway through the
  router's branch block. Lines 415-440, just past where it stopped, hold the route, which fails only because
  the page handler lacks a case. This was the run's only critical defect, and it changed both where the fix
  belongs and what it costs.
- **42, 43, 44**: "The detail screen uses the threshold only", taken from gateway code. In fact the app's
  pill recomputes overdue from the phone clock, and the v2 list rows bypass the gateway's synthesis. As a
  result the designer recommended a gateway-only fix.
- **16, 17, 79**: acknowledgement. The evidence base names the three paths that acknowledge without asking,
  yet still says "set only after confirm". It also never records the toast, revert or offline outcomes, or
  the stale-cache loop.
- The same pattern covers the Technician app being "the same" by analogy (76, 91, 114), client analytics
  never swept (18, 19, 21), and scanner internals (4, 39, 40, 120, 121).

### RC2: compose omits facts the evidence base had (25)
- **13**: the evidence base held a full door → flow → records table, but no card owned it, because the stage
  map assigns each card evidence sections and the table fell between stages.
- **41**: DAMAGED, the condition model, damage pricing and the uncalled classifier are all in the evidence
  base, spread over four sections. No card brings them together, and the core's state row drops DAMAGED.
- **10, 85**: precedents in other workflows (install's server-checked happy code, Support Resolution's
  platform takeover) were filtered out as "not this workflow", and a card stated "no such mechanism exists".
- **95, 22, 59**: simple single-line facts in the evidence base ("₹0 writes no ledger row", "Earnings shows
  gross", "the amount is read at decision time") never reached the card. Card-verify did not flag them,
  because it checks only the claims present in the card.

### RC3: paraphrase and compression distortion (15)
- **1**: "commented out" became "built but switched off", which the designer read as a remote flag.
- **11**: once code names were removed, TAS's event and custody's event read as the same event, because the
  paraphrase dropped which service emits each.
- **29**: the enum `RECOVERED` (customer retained) was written as the English word "recovered" in a workflow
  where that word means the Netbox came back.
- **15**: "the older pickup flow" (a CSP-app screen) and "legacy pickup records" (the ticket chain) are two
  different systems with near-synonymous names.
- **5, 14, 20**: qualifiers dropped: "wallet effect" became "wallet is net", "on the home feed" became
  app-wide, and a title saying "never stores proof" overrode the body's exception.
- Others: **104** (a code-certain fact labelled `inferred`), **98** (`deliberate` written as "unchanged"),
  **94** (card-apply "corrected" a right fact into a wrong one).

### RC4: no structured attributes in the evidence base (14)
These facts were knowable, but the evidence base had nowhere to put them:
- **9**: what happens to open pickups when the scheduler flag flips. Nothing reaches them: the timers are
  one-shot, created at task creation only.
- **28, 106**: whether each transition records an actor. Recovery-confirm records none, and the timeline
  shows the current assignee instead.
- **97, 105**: where a timestamp comes from. The wallet's "pickup confirmed" time is when Compensation
  processed the payout.
- The rest: **30** (every side effect of a shared close routine), **56** (an external call made inside the
  transaction), **37** (a stale yml comment trusted over the code gate), **31** (only some blocks of a
  screen read), **124** (an "only a log line" summary contradicting its own next clause).

### RC5: sibling and adjacent sweep missing (8)
- **64, 65, 101**: TAS's own install and restore modules already have a call log, slot confirmation, a
  daily reminder cron and a per-module PII choice. The designer treated these as absent or platform-wide.
- **107, 108, 109**: tickets-service-net has an admin bulk close, a Kapture reopen and a server-generated
  OTP. None was read.
- **122, 34**: router-outage telemetry and the gateway's per-task detail read were never read.

### RC6: issues.md unverified (7)
- **8**: "deadline is not an event" became "an event with no subscriber", which made the fix look far
  cheaper than it is.
- **45**: the reframer built the Consequence from the issue's title and Impact ("closes nothing"), not from
  "What happens", so it missed the later warehouse close at ₹0.
- **88**: a Do-not-compound line was compressed into a ban on any handoff design (over-constraint).
- Also **54, 70, 71, 115**. The reframer runs on Sonnet over 25 ids per batch, and no step after it checks
  the result.

### RC7: core unverified (5)
- **113**: the evidence base was revised to confirm an external caller (about 84 prod calls in 30 days), and
  the core still says "no confirmed external caller".
- **125**: the core says TAS has no closure-cause record. The evidence base cites four closure-cause fields.
- **112**: landmine flags differ between core, issues.md and card, though the TEMPLATE checklist requires
  parity.
- Also **83** (intent label drift) and **103**.

### RC8: revision-introduced (5)
- **12**: the reviser turned grader fix D005 into a claim about doors, which made the no-proof symptom apply
  to all four doors.
- **38**: the reviser read one callback, missed the overwrite in the next, and so wrote a data query that
  returns about zero, the query core §8 relies on.
- **66**: an IVR-PIN fact added in r1 was cut in r2 to fit the budget.
- **116**: "line left out" was paraphrased as "the takeover state was knowingly not built".
- **92**: the reviser could not find the evidence for half of the grader's fix, although the evidence base
  already held it.

## 2. Changes, per root cause

All line numbers refer to `workflows/generate-workflow-context.js`.

**RC1: client apps (expected to remove most of the 25, plus the 7 non-DR client rows)**
- *Plan (l.86-91):* replace "one slice per app or surface cluster" with mandatory slices. Give each client
  app that renders the workflow its own slice (CSP app, Technician app, customer app, Wiom Hub), read
  independently of the server. Add one slice for "links, pushes and in-app routing end to end" and one for
  "client analytics and logs".
- *Read (l.95-102):* add a per-screen contract: the source of each displayed value (server field, local
  recomputation, or cache); every block rendered; every tap traced to its call or to a dead end (commented
  out, no caller, unhandled page); the outcome on success, failure and offline; analytics events fired and
  their properties; and differences from the other app. State it as a rule: "Never infer what an app shows
  from what the server sends."
- *Evidence verify (l.118-130):* add a fixed ninth group, "cross-layer claims". Every sentence of the form
  "the app shows / does / cannot" must be confirmed in client code, with the client path:line, or refuted.
  Run it on Opus (the default); keep Sonnet for apply.
- *Restructure mode:* add a targeted "gap sweep" before Stage map. It runs the RC1 and RC5 slices against an
  existing evidence base, writes additions into it, and then runs `confirm-register`. Today restructure
  trusts the evidence base blind, and that is where 59 defects came from.
- *TEMPLATE, Stage cards §3:* make a **Doors** table compulsory where a stage has more than one entry point
  (door → flow → records written → payout), plus an "on failure the actor sees" line for each action.

**RC2: compose omissions (expected to catch about 20-25)**
- *Stage map schema (l.46-49):* add `ownedTables` (evidence-base tables that span stages, each assigned to
  exactly one card) and `precedents` (the evidence base's cross-workflow section, sent to every card's §8
  and to core §5). The prompt also requires that every Do-not-compound line and every "Related:" cross-ref
  of a stage's ISS ids is carried.
- *Card-verify (l.179-185):* add an **omission pass** to the existing prompt: "Walk evidence-base sections
  ${s.evidenceSections}, and every evidence-base paragraph naming this stage's states, actors or ISS ids.
  List each fact a design could rest on that the card neither states nor points to (problem: `missing`)."
  The CORR schema already has `missing`; the prompt never asks for it. Model: Opus.
- *Budget headroom:* the compose target is ≤2,700 words, with 3,000 kept as the hard cap, so revisions have
  room. Add a compression order to RULES. Drop first: Hindi strings beyond one gloss per decision-relevant
  copy, page, event and field names, and a repeated identifier. These move to `_maintainer/catalog.md`.
  Never drop: records written, whether a payout or charge fires, what the actor is shown versus what
  happens, an intent label's code signal, a Do-not-compound line, a precedent.

**RC3: distortion (expected to catch most of the 15)**
- *RULES (l.35-40) and TEMPLATE rule 3:* add a fixed vocabulary.
  - Switches: "commented out in source (needs a release)", "build flag", "remote flag (prod UNKNOWN)",
    "prod yml off". Never a bare "switched off".
  - Events and records: always name the emitter and the timing ("TAS's …, at TAS commit"; "custody's …,
    after validation").
  - An enum value that collides with a workflow word gets a gloss at first use and is never lowercased into
    prose.
  - Distinct systems get distinct fixed names; no near-synonyms such as "older" and "legacy".
  - Every "only", "never", "always", "no record" or "none" carries its scope ("on the home feed",
    "server-side").
  - Comparatives ("richer", "simpler") are allowed only after a two-way check.
- *Card-verify:* treat each absolute and each comparative as a claim to check in both directions: grep the
  evidence base and the code for counterexamples on other surfaces.
- *Card-apply (l.186-190, Sonnet):* when the code contradicts both the evidence base and the card's own
  cited issue (as in 94), the change must be skipped and reported, not applied.

**RC4: structured attributes (expected to catch about 12 of the 14)**
- *Evidence draft (l.104-111):* require these tables.
  - Per transition: trigger, actor recorded (where, or "none"), records written, events emitted,
    timestamps (and their source), money, external calls inside the transaction, and the failure outcome.
  - Per flag or parameter: code default, prod yml, every gate it shares or does not share, and the effect on
    in-flight records, per service it spans.
  - Per gate or threshold: false accept and false reject.
  - Per shared routine called: all of its side effects.
  - Per screen: all blocks.
  - Per absence claim: the layers searched.
- *Evidence verify prompt:* "A claim such as 'only defect is X', 'no record', or 'never' passes only with its
  search scope stated; config comments are not facts (check the code gate)."

**RC5: sibling sweep (expected to catch the 8, plus the compose half of 10 and 85)**
- *Plan:* add a mandatory slice, "precedents and parallel writers". It covers sibling modules in the same
  services (install, restore, ISP Plan Renewal), every other writer of the workflow's records (legacy ticket
  chain, Kapture webhooks, admin bulk endpoints) and adjacent telemetry. It asks a fixed list of questions:
  does a comparable call log, slot confirmation, doorstep code, takeover, periodic job, reopen, or
  per-module storage choice exist elsewhere?
- *TEMPLATE:* the evidence base must have a "Precedents in other workflows" section, and core §5 gets a
  Precedents row, so the next run keeps this structure.

**RC6: issues.md (expected to catch the 7)**
- *Reframe (l.199-208):* switch the model from SONNET to the default (Opus), or keep Sonnet and add the
  verify step below; I would do both for S1 and S2. Add to the prompt:
  - Build Symptom and Consequence from "What happens", not from the title or Impact.
  - Each Do-not-compound clause appears in Interaction risk with its permissions intact.
  - A negative existence claim ("X is not an event") stays a separate sentence.
  - Add no consequence words the evidence base does not state.
  - Allow up to ~90 words for multi-variant entries.
- *New step `verify:issues`* after assemble (Opus, parallel per 25 ids, CORR schema): check each entry
  against its evidence-base entry and the stage card, then run the existing Sonnet apply step.

**RC7: core and lint (expected to catch the 5)**
- *New step `verify:core`* after core compose (Opus, CORR). It looks for merged facts (36), label drift
  (83, 104), the lead unknowns against the evidence base's latest revision (113), and the state table
  against the cards (41, 125).
- *Lint (l.138-146):* move every mechanical check into `scripts/lint-folder.sh`, which emits tagged lines
  (`BUDGET:`, `CODEREF:`, `HEADING:`, `ISS-MISSING:`, `LANDMINE-PARITY:`, `UNLINKED:`). The script compares
  the landmine id sets across issues.md headers, core §6 and card §9. A Haiku agent runs it, and a Sonnet
  agent fixes only the tagged lines. Today an LLM "checks" parity, and 112 got through.

**RC8: revision (expected to catch the 5, and to stop the evidence base and the folder drifting apart)**
- *Pre-revise confirm:* extend `confirm-new` (l.297-302) to every fixable major or critical defect, not only
  `newIssue` ones. Before the reviser sees a defect, an Opus step re-checks the grader's `truth` and `fix`
  against the code it cites and narrows any overstatement (3, 12). Merge duplicate defects across scenarios
  first (97 and 105 are the same fact).
- *Revise prompt (l.303-311):* add five rules.
  - Re-read the cited code at its lines; a grader fix is a hypothesis.
  - After each change, grep all agent-facing files for the old sentence and fix every occurrence (3, 5).
  - Never cut a fact an earlier revision added; compress implementation-level detail instead (66, 22).
  - Back-port every change and every new ISS id to `_maintainer/evidence-base.md`.
  - Return the evidence-base edits in the changelog.
- *Split the reviser by file,* one per card plus core plus issues, as PLAN §5a already intends. Today one
  agent handles 30-42 defects across 10 files.
- *New step `verify:revision`* (Sonnet) after revise: verify only the changed lines (diff of the folder
  since the round started) against code, then run lint.

**Rubric (small changes)**
- Keep the scoped R7/R9. Tighten the hinge clause: a fact counts as decision-relevant through the hinge only
  if the grader names the option or recommendation that would change, in `whyDecisive`.
- State that a decision-relevant gap can still be minor when the grader shows it did not change the
  recommendation. Graders already behaved this way: 62 of 104 decision-relevant defects were graded minor.

## 3. What the graders got wrong, and prevention

The graders were correct on 120 of 126 and partly correct on 6. All six errors matter because the reviser
copies grader text into the folder:
- **3**: overstated the truth ("every task entry goes to photos; only the Netbox-tab scan remains") and
  missed the Connections row's older scanner. Round 1 copied this into ISS-203 and core §6, and it is still
  partly there.
- **17**: right conclusion, wrong reason (claimed TAS never emits ACKNOWLEDGE_PICKUP).
- **28**: wrong audit trigger value: it is the method, not "csp".
- **63, 117**: flagged as a gap something the core already marks `UNKNOWN`, against the rubric's own
  attribution rule. 117 also cited a sibling endpoint's comment as proof.
- **92**: correct, but the fix gave no evidence-base citation, so the reviser applied only half of it.
- **Severity and scope (systematic):** this run's grader schema had no `decisionRelevant` field (it is not
  in `defects.json`), so rounds were scored on the unscoped rubric, and 4 implementation-level defects were
  graded major. In the other direction, 62 decision-relevant defects were graded minor. One more pattern
  seen above: a fix text can carry a new overgeneralisation (12, from D005).

Prevention:
1. Add `truthScope` (the layers and entry points checked) and `truthEvidence` (path:line) to the GRADE
   schema, and require both.
2. Run the pre-revise confirm step described under RC8.
3. In the grade prompt, before a defect is filed as a gap, the grader must grep the folder for `UNKNOWN`
   on the same fact.
4. Merge duplicate defects across scenarios before revise.

## 4. What should NOT change

- **The scoped R7/R9 rule** and the `decisionRelevant`/`whyDecisive` fields. They correctly reclassified 22
  defects. Keep implementation-level defects reported and fixed.
- **Isolation in evaluation:** the scenario author never sees the folder, the designer has no code and no
  data, and the grader has code. This is what surfaced 22 genuinely new code defects.
- **Rule 3, no code references,** and identifiers given once at their definition. The distortions it
  caused (1, 11, 15, 29) are fixed by the vocabulary rules, not by letting code back in.
- **Hard caps:** core 5,000 words, cards 3,000. Add headroom and a compression order instead of raising the
  caps.
- **Card pipeline shape:** compose (Opus) → verify (Opus) → apply (Sonnet, with a code check). It works for
  claims. Extend it with the omission pass; do not replace it.
- **Intent and knowledge labels from code only, and UNKNOWN for anything not settled.** No defect came from
  the rule itself. 104 and 98 are labelling slips that the verify step should catch.
- **Issue identity:** stable ISS ids, the LANDMINE definition, and the S3 table.
- **Pass and stop rules,** and the last-round revise, which is already patched in.

## Appendix: primary-cause assignment (decision-relevant only)

- RC1: 0, 2, 4, 16, 17, 18, 19, 21, 25, 33, 39, 40, 42, 43, 44, 73, 75, 76, 77, 79, 89, 91, 114, 120, 121
- RC2: 10, 13, 22, 23, 24, 27, 32, 41, 51, 53, 59, 61, 62, 68, 72, 74, 78, 81, 84, 85, 86, 90, 95, 99, 111
- RC3: 1, 3, 5, 11, 14, 15, 20, 29, 36, 49, 52, 93, 94, 98, 104
- RC4: 9, 28, 30, 31, 37, 55, 56, 60, 80, 97, 102, 105, 106, 124
- RC5: 34, 64, 65, 101, 107, 108, 109, 122
- RC6: 8, 45, 54, 70, 71, 88, 115
- RC7: 83, 103, 112, 113, 125
- RC8: 12, 38, 66, 92, 116
- Not decision-relevant (22): 6, 7, 26, 35, 46, 47, 48, 50, 57, 58, 63, 67, 69, 82, 87, 96, 100, 110, 117, 118, 119, 123
- Still present in the folder, decision-relevant: 0, 3, 5, 16, 25, 33, 34, 36, 37, 38, 39, 40, 41, 42, 43, 44,
  45, 66, 76, 92, 113, 114, 115, 116, 120, 121, 122, 124, 125 (each row's `fix` field holds the edit).
