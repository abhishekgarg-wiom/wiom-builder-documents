# Skill review: coherence, cost and clarity (2026-10-14)

Reviewer lens: the skill text as it stands now. Files read in full: `SKILL.md`, `TEMPLATE.md`, `WRITING-RULES.md`,
`RUBRIC.md`, `TERMINOLOGY-TEMPLATE.md`, `SPEC.md`, `prompts/*.md`, `scripts/lint-folder.sh`, `scripts/interfaces.py`,
`scripts/snapshot.sh`. Cross-read: the global terminology v0.7 files, `context/context-index.md`,
`USING-WORKFLOW-CONTEXT.md`, `LESSONS.md`, the terminology pass prompts.

All paths below are relative to `skills/product/workflow-context/` unless they start with `context/`.

**Stale paths:** none. No live skill file names `02-workflow-context`. That path survives only in
`context/04-workflow-context/netbox-recovery/_maintainer/` history files (provenance, `rca-2026-10-02/`), which
is fine.

Findings are ranked by value: first the ones that make agents produce wrong folders, then cost, then tidiness.

---

## A. Contradictions that cause wrong output

### C1. The interface reader and `interfaces.py` teach a retired name
- `prompts/interface-reader.md:25` and `:36` tell readers to head rows `Interface: … Technician app …`.
- `scripts/interfaces.py:11-12` and `:27` print the section heading `Technician app`.
- Operational Terminology v0.6+ (`§3.1`, row **Technician App**) makes "Technician App" the canonical name. The
  terminology pass had to rename it in every folder (`2026-10-13-terminology-pass/prompts/common.md`, renames table).
- Problem: every new run puts the old name back into inventory rows. Authors copy it into `01-actions.md` and the
  **Ends as** references. The lint can't see it, because the ban sits in a Usage rule cell (see C4).
- Fix: in both files, reword `Technician app` to `Technician App`, and the `APPS` key to `'Technician App'`. Check
  "Customer app" and "CSP app" against the same table while there.

### C2. The checker is told to check what rule (4) forbids
- `prompts/checker.md:26`: "timers and whether they fire".
- `TEMPLATE.md:44-49` (rule (4)) and `RUBRIC.md:28-29` say whether a timer runs in production is out of scope and
  "never a lead".
- Problem: a checker that obeys line 26 raises production-configuration leads. This is the exact pattern behind
  the ~340 restated statements in LESSONS item 6.
- Fix: reword to "timers: what the code does when they fire, and their code defaults (whether production runs
  them is out of scope, `TEMPLATE.md` rule (4))".

### C3. The CODEREF lint blocks the identifiers rule
- `WRITING-RULES.md:26-28` says identifiers go once, in backticks, in the folder's terminology file.
- `scripts/lint-folder.sh:110-117` (CODEREF) scans every main file, the terminology file included, inside backticks
  and fences. It rejects any `*-service` name, any `.py`/`.kt` path and any hex run of 9+ characters.
- `TERMINOLOGY-TEMPLATE.md:72` agrees with the lint ("No repo, class, file or table names").
- The owner ruled the other way for one case (ruling S1: note `connection-validation-service`, `CVS_SERVICE_URL`
  in the terminology file). The terminology pass also told authors to name `csp-attention-framework-service`.
  LESSONS item 10 records the clash: the fact went to `sources.md` instead.
- Fix (an owner decision): either (a) let the terminology file's **Identifier** column hold a service name, and
  exempt backticked cells of the terminology file from CODEREF. Then reword `TERMINOLOGY-TEMPLATE.md:72` to "No
  file paths, classes or tables; a service name only as the identifier behind a plain name". Or (b) keep the lint,
  and add one line to `WRITING-RULES.md` "Identifiers": "repository and service names are not identifiers; they go
  in `_maintainer/sources.md`". Today the rule and the lint disagree, and no rule states CODEREF at all.

### C4. Most banned words are neither pointed to nor linted
- `WRITING-RULES.md:16-17`: "Its §8 lists retired and banned words."
- In v0.7 most bans are not in §8. They sit in each row's **Usage rule** cell ("Banned: user, subscriber, end user,
  consumer"; "engineer, installer, field agent"; "ISP partner, LCO, retailer"; "old plan, monthly plan";
  "the Technician's app"). System Terminology §6 also retires names (Service Parameter Repository, Tenant App Spec,
  Recharge Validator for RV, Lead service, Module).
- `scripts/lint-folder.sh:119-139` reads only Operational §8. It drops "renewal used bare" (line 136), and it
  hard-codes skips for `lead` and `lottery` (line 130) with no stated reason.
- Problem: the rule tells authors to look in one place, and the lint checks the same one place. Most drift (LESSONS
  item 1: "many renames the lint can't see") comes through this gap.
- Fix:
  - Reword `WRITING-RULES.md:16-17` to "Its §8, and the 'Banned:' and 'Deprecated:' notes in every Usage rule
    cell, list words never to use in prose. System Terminology §6 lists retired system names."
  - Extend TERM to parse `Banned: …` and `**Deprecated: …**` lists from Usage rule cells, and System §6's left column.
  - Keep `lead` as the one documented exemption, with a comment: it is the skill's own word for a checker finding.
    Drop the `lottery` skip, or give its reason.

### C5. Count words that no longer match their tables
- `WRITING-RULES.md:215`: "Use the **four** switch states". The table at `:183-189` has three.
- `WRITING-RULES.md:222`: "Use the **four** labels". The table at `:157-161` has three.
- `TERMINOLOGY-TEMPLATE.md:70`: "no abbreviations beyond its **two** kinds". `WRITING-RULES.md:64-71` has three.
- `WRITING-RULES.md:88`: "exempt from the **no-abbreviation rule**". That rule was retired on 2026-10-13.
- Fix: write "the switch states above", "the labels above", "abbreviations only as 'Abbreviations' allows", and
  "a state value keeps its code spelling (an exit stage S4 stays S4)". With no numbers in these lines, they can't
  go stale again.

### C6. Interface readers: four at once, or about twelve?
- `prompts/interface-reader.md:3`: "at most four at once".
- `SKILL.md:56-57` (agent budget): "Keep about 12 or fewer running; launch interface readers yourself". Step 3b
  (`SKILL.md:133-134`): "within the agent budget".
- Fix: delete line 3 of the prompt. The orchestrator's rules govern launching. The prompt goes to the reader,
  who launches nothing.

### C7. Issue status words: the template's list diverged
- `TEMPLATE.md:210-211`: status is "confirmed / needs prod data / suspected".
- "needs prod data" reads as an invitation to production configuration (rule (4)). LESSONS item 8 says folders now
  use three vocabularies and an ad hoc "Withdrawn".
- Fix: reword to "status: **confirmed** (both sides read in code) / **suspected** (one side read, or reasoned) /
  **needs data** (only a count or frequency would settle its reach; never a production setting) / **withdrawn**
  (append ` · withdrawn` to the heading and keep the id)". Add a lint check that reads these four words.

### C8. "code default" has no defined layer
- `WRITING-RULES.md:161`: "A value set in code". LESSONS item 7: a source-code default of 4, an in-repo fallback
  `${X:6}` of 6, and a production profile of 4. Authors had to guess.
- Fix (owner to confirm): "**code default**: the value the service uses when no environment sets one: the in-repo
  config fallback (`${X:6}` → 6) if there is one, else the default in the source. Where the two differ, give both.
  An environment's profile file (`application-prod.*`) is production configuration (rule (4))."
- Related: `WRITING-RULES.md:204` writes the label in bold (`**code default**`). The table and the LABEL lint use
  backticks. Pick one: backticks, as the lint checks.

### C9. The issue id prefix rule is stated twice, differently
- `SKILL.md:114-116`: the System Terminology acronym, "or else a short word in capitals that names it (RESTORE,
  INSTALL)".
- `TEMPLATE.md:211-213`: "or, if it has none, the slug's first word in capitals (RESTORE)".
- Real prefixes (BOOKING, RECHARGE) follow SKILL.md, not TEMPLATE.md.
- Fix: keep it once, in `TEMPLATE.md` "_maintainer", in SKILL.md's wording. Reword `SKILL.md` step 2.7 to "Pick the
  issue id prefix (`TEMPLATE.md`, '_maintainer'); check it is unique: `grep -h '^### ISS-' …`".

### C10. The pass rule lives in three places, and one is not RUBRIC
- `RUBRIC.md:6` claims to be "the one home of … the pass and stop rules".
- `SKILL.md:293-294` (refresh step 7) adds a pass rule RUBRIC doesn't have: one round keeps PASSED, and a failure
  needs two in a row.
- `SKILL.md:336-337` and `RUBRIC.md:57-58` both repeat the netbox "fail, pass, fail, pass" anecdote.
- Fix: move the refresh rule into `RUBRIC.md` "Pass" as a "After a refresh" line. In SKILL.md, reword step 7 to
  "One checker pass on what changed, then one test round (`RUBRIC.md`, 'After a refresh')". Delete the anecdote
  from both places; keep the rule.

### C11. The solver can't see the governing tier
- `context/context-index.md` ("When two files disagree", rule 5) says a design keeps the OS rules in
  `02-os-context/`. It also says a workflow file showing the code breaking one is "a divergence to flag".
- `context/04-workflow-context/USING-WORKFLOW-CONTEXT.md:79` (Q3, what can't change) names only `00-` and `01-` files.
- `prompts/solver.md:18-19` limits the solver to `00-global-context/` and `01-solution-context/`.
- Problem: test rounds score solutions that never checked the OS rule they might break. The folder's real users
  (by the index) would read the OS file.
- Fix: add to Q3's sources in the guide: "the OS file in `02-os-context/` that owns the record (System
  Terminology's ownership map names it)". In `solver.md:18`, allow "the one OS file the guide names for Q3". The
  grader stays as it is: it judges only the folder.

### C12. "Which file wins" both ranks and refuses to rank
- `WRITING-RULES.md:14-28` gives an order (Operational, then System, then this file, then the folder's file).
  `:30` then says "If two of these files disagree … ask the owner. Don't pick one."
- `context/context-index.md` rule 1 and Operational's own preamble say Operational wins on any word, and the
  other file is corrected.
- Fix: reword `:30` to "Operational Terminology wins on any word (context index, rule 1). Ask the owner when a
  global file disagrees with the code, when two folders name one thing differently, or when a meaning or expansion
  is unclear. Don't pick one."

## B. Rules the lint doesn't check, and lint checks no rule states

### C13. The lint header and the checklist are out of step with the lint
- `scripts/lint-folder.sh:17-18` lists the error tags, but not `PRODCONFIG` (checked at `:237-242`).
- `TEMPLATE.md:76` and `:240` call DUPLICATE something to "review". The lint counts it as an **error**
  (`out()` default, `:387`).
- `TEMPLATE.md:229-241` (checklist) names no ABBREV or PRODCONFIG.
- No rule states CODEREF (C3) or the LINK check. The INVENTORY "no `interfaces/` folder" finding is review-only
  (`:336-337`), but SKILL.md calls the inventory closed and lint-checked.
- Fix:
  - Add PRODCONFIG to the header.
  - Reword `TEMPLATE.md:76` to "The lint reports sizes for review, and fails on a sentence repeated across files".
    Drop the DUPLICATE item from the checklist (the lint already fails on it).
  - Make the missing inventory an error once netbox-recovery and service-task-to-resolution have one.

### C14. Review heuristics print hundreds of lines nobody reads
- `scripts/lint-folder.sh:406-418` (PASSIVE, LONGWORD, ABSOLUTE) and SIZE. LESSONS item 12: "printed in the
  hundreds and ignored by everyone". `prompts/author.md:123-124` and `TEMPLATE.md:241` still ask for a review.
- Fix: print them only with `--review`. Reword the author prompt to "Run with `--review` once at the end, and fix
  the lines in text you wrote." Delete the checklist line.

### C15. Rules with no check, where a check is cheap
- Core §8's hand-off table has a "fixed" shape (`TEMPLATE.md:114-116`) that the interdependence work will join on.
  Nothing checks its columns.
- A never-expand acronym written out (System §6: "Tenant App Spec", "Connectivity Service Provider") is not
  caught (it is part of C4).
- "UPI" alone, and SD without its payer (`WRITING-RULES.md:66-68`), are not caught.
- Fix: add a HEADING sub-check for the §8 header row, and a TERM pattern for `\bUPI\b(?! ID)`. Leave SD to the
  checker; say so in WRITING-RULES ("the checker checks SD's payer").

### C16. An ABBREV loophole: proposed terms count as defined
- `scripts/lint-folder.sh:165` takes column 0 of every table in the folder's terminology file, §5 "Proposed terms"
  and §4 "Words that clash" included. An abbreviation nobody has ruled on passes the lint once it is proposed.
- Also, `TERMINOLOGY-TEMPLATE.md` has no section for workflow codes (J2, J3, I3). `WRITING-RULES.md:69-70` requires
  them to be defined there.
- Fix: read only §1-3. Add to the template's §3 note: "Codes the workflow uses as names (booking groups, stage
  codes) go here, one row each."

## C. Cost

### C17. SKILL.md carries 671 words of history
- `SKILL.md:311-356` ("Lessons") is a narrative of three runs. Every rule it explains is already a rule elsewhere.
- Fix: move it to `HISTORY.md` in the skill folder (not loaded), or into
  `context/_maintainer/runs/2026-10-09-skill-evolution/RESULT.md`. Leave one line in SKILL.md: "Why the rules are as
  they are: `HISTORY.md`."

### C18. Dated anecdotes inside instructions (15 in SKILL.md alone)
Each costs 20-50 words and teaches nothing the rule doesn't. Keep the rule; move the story to `HISTORY.md`.
- `SKILL.md:41-43` (Workflow tool relays the user's message): keep one sentence, "Don't use the Workflow tool: it
  relays the user's message to every subagent as outranking its task." Drop "twice led …".
- `SKILL.md:55-56` (five of eight helpers), `:63-64` (observed costs before the inventory), `:79-80` ("covered
  ten before it was split"), `:101-102` ("10 of 19 did"), `:105-106` (scout's wrong conclusions, which also quotes
  the retired "install proof"), `:107-109` (four booking groups), `:143-145` (28 of 29 leads), `:157-158`
  ("settle the UNKNOWN"), `:233-234` (self-reports), `:260-261` (step 6b ran too late).
- `prompts/author.md:65-66`, `:76-77`, `:80`, `:84-85`; `prompts/author-fix.md:10`, `:13`;
  `prompts/checker.md:43-44`; `prompts/grader.md:26`; `TEMPLATE.md:51-52`; `RUBRIC.md:57-58`;
  `scripts/interfaces.py:9-10`.
- Exception: a one-clause reason ("a grep shows a label and hides its handler") helps an agent obey. Keep those,
  without the date.
- Saves about 400 words in SKILL.md and about 200 in the prompts.

### C19. Mode detail loads on every run but serves one mode
- `SKILL.md:239-294` (686 words): several folders at once, revise, split, restructure, refresh.
- Fix: move it to `MODES.md`. In SKILL.md, keep a five-line table, "Mode | When | Read", that points to
  `MODES.md#<mode>`. Step 1 then picks a mode from the table. Saves about 550 words.

### C20. The placeholder table is needed only when filling a prompt
- `SKILL.md:193-215` (347 words).
- Fix: move it to `prompts/PLACEHOLDERS.md`. Reword SKILL.md to "Fill each prompt's `{{…}}` from
  `prompts/PLACEHOLDERS.md`." Saves about 320 words.

### C21. SPEC.md is a stale second copy of the skill
`SPEC.md` (1,496 words) is "superseded where it differs" (`SKILL.md:25`), and it differs in at least six places:
- `:89`: "**no abbreviations**" (rule revised 2026-10-13);
- `:97`: "five roles" (there are six, with the interface reader);
- `:99`: author "kept across passes" (now fresh for sweeps and revises);
- `:103`: "Three modes" (now six, or seven with C22);
- `:61-75`: the layout has no `interfaces/` or `notes/`;
- `:132-134`: restates the problem mix.

An agent that opens it learns retired rules.
- Fix: `git mv SPEC.md _archive/SPEC-v5.md`. Move its two useful paragraphs into `TEMPLATE.md` "Purpose": what the
  agent gets elsewhere (`:16-18`), and the load path (`:77-79`). Delete its row from SKILL.md's Files table, along
  with the `03-interdependence-context` row (`SKILL.md:35`), which no step uses.

### C22. The description costs about 260 tokens a turn
- `SKILL.md:3` is 118 words: a content list ("actors, systems map, journey … hand-offs") that triggers nothing.
- Proposed (about 55 words): "Build, refresh, restructure, test or terminology-sweep a Wiom workflow context
  folder (context/04-workflow-context/<slug>/): a code-checked, design-level model of one workflow for a solving
  agent. Use when asked to document how a workflow works today, write, update or check a workflow folder against
  code, test it, or add the next workflow from the Workflow Inventory."
- It keeps every trigger phrase. Saves about 170 tokens a turn. LESSONS records 0 Skill-tool invocations, so the
  description is pure listing cost today.

### C23. The author prompt restates the rule files
- `prompts/author.md:43-113` (about 1,200 words) restates WRITING-RULES and TEMPLATE: plain writing (`:45`),
  inclusion test (`:81-85`), one home (`:86`), word budgets (`:87-88`), states (`:89-95`, 110 words), two views
  (`:96-99`), diagrams (`:106`).
- The bullets that carry the author's own method stay in full: promises (`:57-61`), new cases (`:67-70`), helpers
  (`:71-77`), doubts (`:78-80`), inventory (`:100-105`), defects (`:107-111`).
- Fix: replace the restating bullets with one line: "Before writing, read `TEMPLATE.md` (format, inclusion test
  and its exceptions, rule (4)) and `WRITING-RULES.md` (states, references, labels, wiring rules 6 and 12). They
  bind you." Saves about 450 words in every author launch.
- `prompts/author-fix.md:19-22` repeats the full write-scope list. Both readers already hold `author.md`: a resumed
  author has it in context, and a fresh one gets it prepended. Reword to "Same rules and write scope as
  `author.md`." Saves about 60 words.

## D. Modes: what the skill doesn't describe

### C24. Add a "sweep" mode (terminology refresh, rulings pass, rule change)
- The 2026-10-13/14 work ran three passes that fit no named mode: v0.6 renames, v0.7 rulings, and the
  production-configuration restatement. Together they took 13 author runs and 41 owner questions. The run invented
  `prompts/common.md`, `rulings-*.md` and `conflicts.md`. "Revise" (`SKILL.md:264`) is the nearest mode, but it
  rebuilds `01-actions.md` and needs test rounds, which is far too heavy for this.
- Proposed `MODES.md#sweep`:
  - **When:** a global terminology version, owner rulings, or a new skill rule changes words or scope in folders
    that already exist. Facts don't change, except where a ruling changes a meaning.
  - **Steps:**
    1. Run the lint on every folder and count the new findings.
    2. Write the run's change table, `Id | Ruling or rename | Meaning change? | Folders`.
    3. Launch one fresh author per folder from `prompts/sweep.md`. Give one author both folders of a pair that
       must say the same thing (LESSONS item 3).
    4. Collect conflicts into `conflicts.md`.
    5. Run the cross-folder name check (C25).
    6. Check every meaning-change sentence against code yourself.
    7. No test round unless a ruling changed a design fact. If one did, run one round per folder, as in a refresh.
  - **Write owner questions in business words:** what the customer or CSP sees, the options, and what each would
    change. Code names go in a footnote only (LESSONS item 4).
- New file `prompts/sweep.md` (about 450 words), generalised from `common.md`. It holds the renames table slot, the
  meaning-changes slot (re-read the code), the scope, the rule to keep **Ends as** in step with renamed actions, the
  terminology-file upkeep, "list conflicts, don't decide", lint to 0, and the reply format.
- A "rulings pass" is the same mode, run again with an id-keyed table. It needs no mode of its own.

### C25. The cross-folder check has no prompt, and no name check
- `SKILL.md:258-261` (step 6b) has "one Opus checker" compare hand-off tables, with no template.
- LESSONS item 2: siblings named one thing differently ("carry-fee grace" against "idle threshold"), and nothing
  checks that.
- Fix: add `prompts/cross-folder-checker.md` (about 300 words). It checks:
  - each pair of hand-off rows, both directions;
  - shared lifecycles, state for state;
  - Critical ids cited across folders;
  - **the same plain name for the same identifier**, a grep across every folder's terminology file.

  It writes leads to each folder's leads file. The sweep mode uses it too.

### C26. Step 1 names only three modes; step 8 forgets the guide
- `SKILL.md:80-82` picks among generate, restructure and refresh. It omits revise, split and sweep. Fix: point to
  the C19 mode table.
- `SKILL.md:180-186` (step 8) lists `context-index.md`, the registry and INDEX.md. It does not list
  `USING-WORKFLOW-CONTEXT.md`'s folder table ("Which folder", `:43-51`), which only split mode mentions
  (`SKILL.md:275`). Fix: add "the guide's folder table, with the hand-offs that cross".
- Step 8 also lets the orchestrator write the index row with no terminology check. The live index row for
  `address-to-install` says "install Handshake", a retired word. Fix: add "write the index row in canonical terms
  (run the lint's TERM patterns over it)".

## E. Clarity of setup and prompts

### C27. The scratch location doesn't survive the session
- `SKILL.md:73` puts snapshots in `<scratchpad>/<slug>/src`. The scratchpad is session-scoped.
- The terminology pass a week later needed the snapshot and used `/Users/dmw/Claude/.workflow-context-runs/2026-10-08/src/`,
  a convention the skill never states. Multi-folder runs keep their ledger in `context/_maintainer/runs/`
  (`SKILL.md:243-244`).
- Fix: reword step 0 to "Snapshots: `~/Claude/.workflow-context-runs/<date>/src/` (outside the repo, kept until
  the folder's next refresh). Ledger, prompts, leads and rounds: `context/_maintainer/runs/<date>-<name>/`."
  Record the snapshot path in provenance.

### C28. `--expand-modules` appears only in the Lessons
- `scripts/interfaces.py:4` (the usage line) omits it. `SKILL.md` step 3b never names it; only `SKILL.md:317-318`
  (Lessons) does. If C17 moves the Lessons out, the flag disappears from the instructions.
- `MODULE_RE` (`interfaces.py:58`) is unused.
- Fix: add it to step 3b.1 ("add `--expand-modules` where an app has a multi-screen wizard") and to the usage line.
  Delete `MODULE_RE`.

### C29. Smaller prompt and path slips
- `SKILL.md:77`: the inventory path is relative (`Wiom Design Builder V.0/...`), but `SKILL.md:195` says every
  path is absolute. Write `<repo>/Wiom Design Builder V.0/skills/wiom-design-ux/workflow-inventory.md`.
- `SKILL.md:112-113` restates rule (4) in full. Reword to "Production configuration is out of scope (`TEMPLATE.md`
  rule (4))."
- `prompts/author.md:51` names only the Operational file as winning. Add "System Terminology for system names",
  as WRITING-RULES does.
- `prompts/checker.md` and `grader.md` are self-sufficient and point to the right rule files. `solver.md` and
  `problem-author.md` are too, apart from C11.
- "lead" (a checker's finding) is also a retired business word (Operational §8, Lead → Booking). Add a row to
  `WRITING-RULES.md` "Folder terms": "**lead** | a checker's or grader's finding; maintainer files only, never in a
  folder's main files". This also explains the lint's exemption (C4).

## F. Duplication: one home for each rule

| Rule | Stated in | Proposed one home | Others become |
|---|---|---|---|
| Production configuration out of scope | `TEMPLATE.md:44-49`, `SKILL.md:111-113`, `author.md:69-70`, `RUBRIC.md:28-29`, `WRITING-RULES.md:161`, `:189` | `TEMPLATE.md` rule (4) | "(rule (4))" |
| Inclusion exceptions, plus the "failure screen" anecdote | `TEMPLATE.md:51-52`, `author.md:81-85`, `SKILL.md:328-330` | `TEMPLATE.md` | pointer; anecdote deleted |
| The four questions | `SKILL.md:13-15`, `TEMPLATE.md:17-23`, `RUBRIC.md:3-5`, `SPEC.md:20-27`, `author.md:38-39`, `checker.md:11-12` | `USING-WORKFLOW-CONTEXT.md` | one line each (already short; SPEC goes) |
| States as code values | `WRITING-RULES.md` "States", `author.md:89-95`, `SKILL.md:302-303`, `checker.md:32-36`, `TEMPLATE.md:55-56` | `WRITING-RULES.md` | pointer (the checker keeps its check list) |
| Write scope (author) | `author.md:126-133`, `author-fix.md:19-22`, `SPEC.md:121-123` | `author.md` | "same as author.md" |
| "Leads, not 'settle'" | `SKILL.md:156-158`, `author-fix.md:12-13`, `SKILL.md:297-298` | `author-fix.md` (the orchestrator fills it) | SKILL.md rule list keeps one line |
| PASSED after two rounds | `RUBRIC.md:57`, `SKILL.md:336-337`, `SKILL.md:293-294` | `RUBRIC.md` | pointer |
| Helpers at most two | `SKILL.md:57`, `author.md:72-73` | `author.md` (the author obeys it) | SKILL.md keeps the global cap |
| Issue prefix | `SKILL.md:114-116`, `TEMPLATE.md:211-213` | `TEMPLATE.md` | pointer (C9) |
| Problem mix | `RUBRIC.md:74-80`, `SPEC.md:132-134` | `RUBRIC.md` | SPEC archived |

---

## Proposed layout

| File | Holds | Words now → proposed |
|---|---|---|
| `SKILL.md` | Frontmatter (short description); purpose and the four-question pointer; files table; how it runs (roles, budget, cost in two lines); procedure steps 0-9 with no anecdotes; your checks; mode table pointing to MODES.md; rules that are easy to break | 4,478 → **~1,900** |
| `MODES.md` (new) | Several folders at once (ledger, resume, step 6b); revise; split; restructure; refresh; **sweep** (new) | 0 → ~1,000 |
| `HISTORY.md` (new, never loaded by agents) | The Lessons section, and every dated anecdote cut from the prompts | 0 → ~900 |
| `TEMPLATE.md` | Unchanged in role; takes SPEC's purpose and load-path lines and the prefix rule; drops the anecdote and the DUPLICATE/PASSIVE checklist items | 2,649 → ~2,600 |
| `WRITING-RULES.md` | Fixed counts (C5), banned-word pointer (C4), "Which file wins" (C12), code default (C8), lead (C29) | 2,827 → ~2,850 |
| `RUBRIC.md` | Adds "After a refresh"; drops the anecdote | 931 → ~930 |
| `TERMINOLOGY-TEMPLATE.md` | Workflow-code rows; fixed "two kinds"; CODEREF decision (C3) | 459 → ~480 |
| `SPEC.md` | → `_archive/SPEC-v5.md` | 1,496 → 0 live |
| `prompts/PLACEHOLDERS.md` (new) | The placeholder table | 0 → ~350 |
| `prompts/author.md` | Method bullets in full; rule restatements become one pointer line | 1,863 → ~1,350 |
| `prompts/author-fix.md` | Write scope by pointer; no anecdotes | 478 → ~380 |
| `prompts/checker.md` | C2 reworded; anecdote cut | 918 → ~880 |
| `prompts/interface-reader.md` | C1 name; C6 line deleted | 614 → ~600 |
| `prompts/sweep.md` (new) | From `terminology-pass/prompts/common.md`, generalised | 0 → ~450 |
| `prompts/cross-folder-checker.md` (new) | Step 6b, plus the name-consistency check | 0 → ~300 |
| `prompts/solver.md`, `grader.md`, `problem-author.md` | C11 line in solver; grader anecdote cut | ~1,120 → ~1,120 |
| `scripts/lint-folder.sh` | Header (C13), TERM sources (C4), `--review` (C14), status words (C7), ABBREV §1-3 (C16), §8 header and UPI checks (C15) | grows ~60 lines |
| `scripts/interfaces.py` | "Technician App"; usage line; unused regex removed | ~same |

**Estimated savings**
- **SKILL.md** (loaded whole every run): 4,478 → about 1,900 words, saving about **2,550 words** (about 3,400
  tokens). The saving comes from Lessons (671), Modes (about 550 net), Placeholders (about 320), anecdotes (about
  400), the Files table (about 90), the rule (4) restatement and small trims (about 500).
- **Description:** about 170 tokens saved per turn, in every session.
- **Whole live skill** (excluding scripts): about 17,000 → about 15,600 words. That is a net saving of about 1,400
  words, after adding about 2,100 words of new on-demand files (MODES, PLACEHOLDERS, sweep, cross-folder; HISTORY
  isn't counted, because it is never loaded). Per author launch, the prompt shrinks by about 500 words.
