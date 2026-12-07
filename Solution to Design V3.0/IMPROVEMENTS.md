# Improving the Solution to Design agent

Status: DRAFT v1.6 proposal (2026-12-02). Plain-language summary of what we changed, why, where we learned it, and what to try next. For how the agent works, read [`HOW_IT_WORKS.md`](HOW_IT_WORKS.md) first.

## 1. What the agent is for

**An effortless way to go from a decided solution to something real** (screens, words, a working test app) that:
1. **moves the organisation's goal**: the number the PRD wants to change;
2. **gives the user the best experience** the PRD allows: fewer steps, clearer words, no dead ends;
3. **saves the team's time**: the person is asked only what really needs them, in words anyone can follow.

Every change below is judged against these three. If a rule doesn't help one of them, it should go.

## 2. Honest criticism of v1.5

The agent is careful and its quality bar is high. The record of its first full run (CSP Availability R1, kept in `CHANGELOG.md`) shows it catches things people miss: **65 of 106 unusual situations were found by its fresh scan**, not by the solution document. That is worth keeping. But:

| Problem | Evidence | Why it matters |
|---|---|---|
| **It asks far too many questions, and most change nothing** | About **118 answers** recorded; **115 matched the agent's own suggestion**. All 37 sign-off items went with the suggestion | Hours of waiting for answers that change nothing; people tune out and stop reading |
| **It spoke its own language** | Messages full of codes (`HF-2`, `DD-1`, Gate W·V, L·F, "lane", "pass E") | Only the people who built it could follow it; a non-technical runner couldn't approve with confidence |
| **Its instructions are very large** | Main instruction file **81 KB**, plus 39 to 49 KB reference procedures, **25 helpers, 35 steps**, about **0.9 MB** of helper files | More time and cost per step, and more chance a rule is missed. Published guidance keeps main files to a few KB (§6) |
| **Its checks went round and round** | Each independent check needed **3 rounds** (about 30 min); **4 reconcile rounds** between helpers before one sign-off | Slow, and nobody decides; the same question goes back and forth |
| **"Accept all" was treated as a rule-break** | The builder's "select all the recommended options" was logged as a deviation, and the quality check then **held the build** on it | Punished the person for the most sensible answer |
| **It's slow to the first thing you can click** | About **12 hours** of working time from PRD to the first clickable test app | Feedback comes late; changes are costly by then |
| **It never asked "does this help the goal and the user?" until late** | The values check comes after the build; the solution check only asks "is it faithful to the PRD" | A solution can follow the PRD perfectly and still add needless effort for the user |
| **It only fits big PRDs** | No lighter route for a copy change or a one-screen tweak | Small asks go through the full machine, or skip the agent entirely |

## 3. What we changed now

Each change only touches **how the agent talks, how many times it asks, and how it runs its helpers**. Every protection stays (§5).

| # | Change | What it does in the process | Learned from | Evidence |
|---|---|---|---|---|
| 1 | **Plain language everywhere a person reads.** New rulebook [`talking-to-people.md`](01-solution-to-design-agent/formats/talking-to-people.md); plain step names in [`HOW_IT_WORKS.md`](HOW_IT_WORKS.md); review page relabelled | Every question, review message, page label, progress line and to-do item is in plain words, with a "📍 where we are" line. The records keep their codes | Anthropic, *Effective context engineering* (clear, example-led instructions); GitHub spec-kit's clarify step | Our own: the user could not follow the gate messages |
| 2 | **Every question explains itself.** One plain question, options that say what they mean (and cost), a suggestion with *why it helps* | The person can answer in seconds, without reading the files | GitHub spec-kit `/clarify`: one question at a time, each with a recommended answer accepted by "yes" | spec-kit has about 150k GitHub stars |
| 3 | **"Accept all suggestions" is a valid answer, and picks are confirmed in one message** | One reply can settle every routine choice; the quality check now accepts it instead of holding the build | OpenAI Agents SDK: pending approvals are batched into one list | First run: 115 of about 118 answers matched the suggestion; the "accept all" reply caused a build hold |
| 4 | **At most 5 decisions in a review message**, the ones that change the most screens; the rest are on the page with the suggestion marked | Shorter messages; attention goes to what matters | spec-kit: at most 5 questions per clarify session | |
| 5 | **Both "standing" offers are now recommended** (let the agent take its suggestion on small choices; sign off detailed design only where it differs) | Most sign-off sittings become a short list of differences | superpowers: one approval of the design, then build; OpenAI `always_approve` | First run: all 37 sign-off items went with the suggestion |
| 6 | **"How this helps" at every review**: one line on the goal, one on the user | Every approval is made with the goal and the user in view | Wiom's own purpose for the agent (§1) | |
| 7 | **New goal-and-user check** in the independent solution check: each main journey must tie to the PRD's goal; any step that adds effort for the user without a reason is questioned, with a lighter option | Catches needless steps before anything is designed, when they cost nothing to change | Anthropic, *Building effective agents*: check at the gates between steps | Earlier change is cheaper: in the first run the solution was locked at about 2 h, the test app came at about 12 h |
| 8 | **Two rounds, then the person** for every check-and-fix loop | No more 3 to 4 rounds of back-and-forth; what's left goes to the person as one short list with suggested fixes | Anthropic, *Building effective agents*: set stopping conditions | First run: 3 rounds per check, 4 reconcile rounds |
| 9 | **One helper does screen order and screen parts together** by default (it was optional) | Fewer hand-offs, nothing to reconcile between those two | Cognition, *Don't build multi-agents*: split helpers make conflicting hidden choices | First run: 4 reconcile rounds between helpers |
| 10 | **The right model for each helper**: strongest for the solution, screens, checks, Hindi words and the build; a faster model for reading, mapping and drafting, moved up automatically if it fails twice | Faster and cheaper without lowering the bar on what matters | wshobson/agents and VoltAgent subagents set a model per agent; Anthropic: multi-agent runs use about 15× the tokens of a chat | |

**Added after the first version of this list:**

| # | Change | What it does in the process | Learned from | Evidence |
|---|---|---|---|---|
| 11 | **Quick first idea, as a clickable prototype** (optional, never a gate): about 30 to 45 minutes in, before today's app is read, the agent shares a page you can tap through: the problem, the task, the goal, every main journey and unusual case the PRD needs, a table of all cases, and what the PRD still doesn't answer. It is drawn with the same kit as Review 1's screens, beside the study of today's app, so it adds no wait; its cases are checked again by the workflow critic and the unusual-situations helper | The reviewer can steer early, or share the approach they already have in mind, and PRD gaps surface before any design. Their reply shapes the solution shown at Review 1; silence costs nothing | obra/superpowers: talk through the design in short sections before writing it; GitHub spec-kit: clarify the spec before planning | First run: Review 1 was the one review whose answers changed the solution, and it came at about 2 h; a steer at about 30 min arrives before the solution is written |
| 12 | **Every file opens in plain words**: each file the agent writes starts with a short "In plain words" box (what it is, what it says, what's open, what you need to do), and the notebook's box says where the run is. Only the hand-over to engineering stays technical | Anyone (a PM, a fresher) can open any file and understand it without learning the codes, and nothing in the process changes: the checks skip the box, so the technical body stays exactly as the helpers need it | Anthropic, "Building effective agents": make the agent's work transparent to people; the plain-language research behind §2 rows (people read the first lines and skim the rest) | Asked by the product designer testing the agent: "only the deliverable which will go in the linear ticket should be technical" |
| 13 | **A scorecard for every run** (`s2dcheck.py score`): hours to each review, questions asked and how many took the suggestion, critic rounds, deviations, rework, and what people said, all read from the run's diary | Turns "it feels better" into numbers we can compare run to run; every other change here is judged by it | Anthropic, *How we built our multi-agent research system*: measure and iterate on agent behaviour; claude-task-master (measured its token cut) | The first run's numbers had to be dug out by hand; now they are written for every run |
| 14 | **A learning helper** (`learning-agent`) after every run: scores the run, finds what went wrong or slow and the rule that caused it, checks whether earlier changes worked, keeps a shared learning book across runs, and writes at most 3 proposals with evidence. A person approves; it never changes the agent's rules itself, and never weakens a guideline | The agent improves from real use, not from guesses, and bad changes get caught and undone | Reflexion (Shinn et al., 2023) and ExpeL (Zhao et al., 2023): agents improve by writing down lessons and re-reading them; Voyager (Wang et al., 2023): a growing library of proven skills | The first run's own lessons (L-1 to L-7 in the learning book) produced v1.5 and v1.6 by hand; this makes that loop happen every run |
| 15 | **Review 1 screens start from the first idea**: the screen-drawing helper carries over the first idea's screens that still fit, and redraws only what today's app or the solution changed | Less double drawing; the first idea is not thrown away | Voyager: reuse what is already built | Measured by hours to Review 1 against the first run's about 2 h |
| 16 | **Every suggestion says why**, on the Review 1 page too ("Why we suggest (a): …") | Easier to choose; a suggestion without a reason was the most common gap left on the page | GitHub spec-kit: a recommended answer with its reasoning | Rule 2a of the plain-language rulebook, now also on the page |
| 17 | **Instructions split by phase**: the core file plus one file per phase and one for the reused helpers; a session loads only what its phase needs | Phase 1 now loads about 61 KB of instructions instead of about 94 KB (35% less); fewer missed rules | Anthropic Agent Skills: progressive disclosure; wshobson/agents skill budgets | First test run: the 94 KB file could not be read in one go (cut off at line 229) |
| 18 | **A shorter first-idea page**: the first 8 cases and the 5 biggest questions show; the rest fold away. The chat message names only the biggest question | A non-technical reader meets a short page first, without losing anything | Plain-language practice: lead with what matters, details on request (rule 10 of the rulebook) | First test run: 21 cases and 12 questions on one page |
| 19 | **Independence and the clock, checked**: a fresh session is preferred for every cold check, and in-session checks are counted and re-run; the scorecard flags time stamps out of order or ahead of the clock | Honest checks and honest numbers | Anthropic: separate evaluators from builders | First test run: the cold critic ran in the same session; 2 stamps were written ahead of the clock |
| 20 | **A simpler diary**: phases not yet reached are one row; PRD gaps are logged once; a line for the built first idea | Less bookkeeping, nothing duplicated | | First test run: about 40 rows asked for up front; findings ledgered twice |
| 21 | **Read only what the moment needs**: the main agent keeps a short router, a rule card and the diary rules; each stretch of work between two human stops runs as its own helper with only that stretch's rules; a reading map gives every role a size budget that a script checks | The main agent reads 48.7 KB instead of about 88 KB (45% less) and stays that small for the whole run, so it misses fewer rules and is not slowed by summaries | Anthropic Agent Skills (progressive disclosure); Anthropic, *Effective context engineering* (keep the context small and relevant); wshobson/agents (size budgets) | Test runs: one helper read about 280 KB for Phase 1; the main file could not be read in one go |
| 22 | **More helpers at the same time, where safe**: the users helper starts with PRD reading; today's app and the first idea start beside the PRD check; the detailed design starts while you review Review 1 (on the suggestions, kept only if nothing changed); the app's wiring is built early from the approved solution; the unusual-situations search runs as three independent helpers while you review Review 2; the hand-over is drafted while you review Review 3 | Your review time and the waiting between steps are used for work; the slowest search runs about three times faster | Anthropic, *Building effective agents* (parallelization: sectioning and voting); Anthropic multi-agent research (parallel subagents cut research time; coupled work does not split well) | Test 3: 13 of 14 answers took the suggestion, so starting on the suggestions is usually kept; the scorecard counts kept vs thrown away to prove it |

## 4. What to try next (test before adopting)

Ranked by value for effort. Each needs one test run before it becomes the rule.

| # | Idea | What it would do | Learned from | Effort |
|---|---|---|---|---|
| B | **Fast lane for small asks** (a copy change, one screen, no money shown): one review, one pass, unusual situations in the same pass | Small work in about an hour instead of a full day | BMAD-METHOD "Fast Lane"; Kiro "Quick Spec" (no approval gates) | Medium |
| C | **"Just the words" and "just one screen" routes**, using the copy helper or one designer helper directly | The agent becomes useful for any solution, not only full PRDs | BMAD scale-adaptive tracks | Medium |
| E | **Scripts instead of AI for mechanical checks** (every PRD point present, design tokens used, every screen captured) | Instant, free and identical every time; AI only for judgment | Anthropic Agent Skills: scripts for deterministic work | Medium |
| F | **Merge the two sign-offs into the reviews** entirely. Mostly done already: with the standing yes (recommended since v1.5), a sign-off asks only what differs, and nothing when nothing differs. Going further would let the build start before the differences are answered | At most one fewer message, when something differs | spec-kit, superpowers, Kiro | Low, but needs the owner's agreement and the scorecard first |
| H | **One home page per run** (where we are, links to every review) | One link instead of many files | none yet | Medium; wait for feedback lines that ask for it |
| G | **One designer helper for journey, layout, parts and motion** in a single context; separate helpers only for the build, the test app and the independent checks | Fewer hand-offs and reconciles; one mind behind each screen | Cognition; Anthropic (multi-agent fits poorly when steps depend on each other) | High |

## 5. What we will not change (the guidelines)

These protect the solution, and the first run's record supports every one:

- **A person approves every review**, in their own words; the agent never approves for them.
- **The PRD is the solution of record**: gaps become questions for the PM, never guesses.
- **Main journeys first, unusual situations after**, and the fresh scan for unusual situations stays (it found 65 of 106).
- **The independent checks stay independent**: never written or overruled by the agent.
- **Only the copy helper writes Hindi.**
- **The test app is made from the real build**, never drawn to look like it.
- **Every decision is recorded**, with who said it, when, and their words.

## 6. How to improve the instructions without breaking the process

1. **Change words, not rules, first.** Plain language and examples are safe; a changed rule needs a test run.
2. **One idea per change, with its reason and its source**, logged in `CHANGELOG.md` with the expected effect.
3. **Keep the codes, change what people see.** Checkers, records and helpers depend on the codes; people get plain names (`HOW_IT_WORKS.md`).
4. **Move, don't delete.** To shrink a large file, move a section to a reference file and leave a one-line pointer with the same section number, so every "see §7" still works. Load the reference only at the step that needs it.
5. **Show, don't list.** Replace long rule lists with two or three good examples (Anthropic's advice), as `talking-to-people.md` does.
6. **Run the checks after every change**: `python3 01-solution-to-design-agent/checks/test_s2dcheck.py`, `test_ds_index.py`, and `s2dcheck.py paths`.
7. **Test on a real PRD, then compare** against the first run's numbers (§2) before making a change the rule.
8. **Never edit the copied helper folders** (`csp-design-builder/`, `customer-design-builder/`); adjust how this agent uses them instead (`VENDORED.md`).

## 7. References

| Source | What we took |
|---|---|
| [github/spec-kit](https://github.com/github/spec-kit), [clarify step](https://raw.githubusercontent.com/github/spec-kit/main/templates/commands/clarify.md) | At most 5 questions, one at a time, each with a recommended answer |
| [bmad-code-org/BMAD-METHOD](https://github.com/bmad-code-org/BMAD-METHOD) | A fast lane sized to the work |
| [eyaltoledano/claude-task-master](https://github.com/eyaltoledano/claude-task-master) | Measure instruction cost; offer a lean mode (about 21k vs 5k tokens) |
| [anthropics/skills](https://github.com/anthropics/skills), [Equipping agents with Agent Skills](https://www.anthropic.com/engineering/equipping-agents-for-the-real-world-with-agent-skills) | Load detail only when needed; scripts for deterministic work |
| [Anthropic: Building effective agents](https://www.anthropic.com/engineering/building-effective-agents) | Add complexity only when it helps; checks between steps; stopping conditions |
| [Anthropic: How we built our multi-agent research system](https://www.anthropic.com/engineering/multi-agent-research-system) | Multi-agent runs use about 15× a chat's tokens; poor fit for tightly linked steps; hand off through files |
| [Anthropic: Effective context engineering for AI agents](https://www.anthropic.com/engineering/effective-context-engineering-for-ai-agents) | A few clear examples beat long rule lists; short summaries between helpers |
| [Cognition: Don't build multi-agents](https://cognition.com/blog/dont-build-multi-agents) | Prefer one agent for linked work; split helpers make conflicting choices |
| [wshobson/agents](https://github.com/wshobson/agents), [VoltAgent/awesome-claude-code-subagents](https://github.com/VoltAgent/awesome-claude-code-subagents) | A model per helper; small skill files (8 KB budget) |
| [obra/superpowers](https://github.com/obra/superpowers) | Show the design in short readable parts, approve once, then build |
| [Kiro specs](https://kiro.dev/docs/specs/) | A quick spec with no approval stops for small work; independent tasks in waves |
| [Reflexion (Shinn et al., 2023)](https://arxiv.org/abs/2303.11366) | Lessons written down after each attempt and re-read before the next one improve an agent without retraining |
| [ExpeL (Zhao et al., 2023)](https://arxiv.org/abs/2308.10144) | Gather insights across many tasks, keep them in a shared store, use them on new tasks |
| [Voyager (Wang et al., 2023)](https://arxiv.org/abs/2305.16291) | A growing library of proven skills, reused instead of rebuilt |
| [OpenAI Agents SDK: human in the loop](https://openai.github.io/openai-agents-python/human_in_the_loop/) | Batch pending approvals into one list; let a decision stick |
| This folder's `CHANGELOG.md` (first run, CSP Availability R1) | Every number about our own runs in this document |

Star counts and figures from outside sources were read on 2026-12-02 and are as their pages stated them.

## Test 3, Review 2 change round (procedure after 2a92ce2)
| # | What the test found | What changed |
|---|---|---|
| T-102 | A question sent just before a rule change: unclear what to do with its answer | It stands; record the answer as given |
| T-103 | A one-number spec change needed a whole helper launch | The operator copies a builder's ruled number into the spec and logs it as REPAIRED |
| T-104 | Unclear if the build waits for the lock stamp | The recorded "yes" is the lock; the build starts on it |
| T-105 | The chat-wording check ran twice in one round | It runs once, on copy's words |
| T-106 | Rebuild took 53 of 69 minutes (two emulator walks) | Build and recapture share one emulator session; the captures are the proof |
| T-107 | Copy and the builder each guessed the keys for a list of lengths | Override 12: spec-author writes one key per list length |
| T-108 | "Switch off analytics" was vague | Switch off anything carrying the test customer's id, listed with proof |
| T-109 | The builder was asked about the same words twice | The risk goes into the suggestion of the first message |

## Speed round 1 (from test 3's timings)
Test 3 showed the compile itself takes about 75 seconds; the 30 to 53 minute "builds" were the emulator starting again, separate proof walks, and a build lane hand-editing words.

| # | What changes | Proof it works |
|---|---|---|
| S-1 | Warm builds: never clean, keep the build daemon, one test variant, minutes written in the report (override 13) | Test 3: warm `assembleQaDebug` = 1 min 15 s |
| S-2 | One emulator for the whole run: `skills/flow-prototype/emu.sh` (up / fresh / down, with a time log). Install over and clear data instead of a reboot | Script written; first real use is test 4 |
| S-3 | A words-only change needs no build lane: `checks/words_sync.py apply` moves the changed words from the old OUTPUT to the app; `check` proves every word is in the app before a gate | On test 3's real files: 30/30 found; the old OUTPUT shows exactly the 4 lines changed at Review 2; the 3 new list keys are sent to ui-builder. 6 unit tests |

## Test 3, Phase 3 (pass E) fixes
| # | What the test found | What changed |
|---|---|---|
| T-129 | Phase 3 always stopped for the lock authority before the build | New screens made only from approved patterns are listed, not asked; the build goes on during her answer; Review 3 still waits for it |
| T-123 | The changes check listed 491 lines, almost all reflowed text | Lanes keep approved rows as they are and add beside them; the check compares rows by id (code in `s2dcheck amends`) |
| T-117, T-130 | The builder heard about changed screens twice, in three message sets | At most three builder messages in Phase 3: after E3, at the lock, at Review 3. Each change is asked once |
| T-115, T-120 | The PM got three messages, one correcting the operator's own guesses | One PM message after E5, with the meantime behaviour quoted from the lanes |
| T-126 | A ruling settled earlier became a question again once written into a locked row | It stays settled; it is listed for the record |
| T-127, T-128 | Frames came after the last reconcile, and redrew screens the app already showed | Frames come before it, for new and changed screens only |
| T-113 | The scan split into 3 groups gave duplicates | Each group gets its own number range; a cold assembler merges and renumbers |
| T-132 | Lists too long for a phone | More than 5 items: give the count and the top 5, and put the full list on the linked page |

## Test 3, end of Phase 3 (build to Review 3) fixes
| # | What the test found | What changed |
|---|---|---|
| T-139 | The build step took 10.6 hours on the clock: it waited on its own background job overnight | Every walk has a 30-minute time box, a progress line every 10 screens, no wait without a timeout |
| T-140 | All 97 situations were photographed twice | In Phase 3 the prototype's capture is the only walk; the build just smoke-tests the entries |
| T-146 | The builder was asked a question, then asked again for final approval | Review 3 carries builder-only questions first: "answer these, then accept" |
| T-142 | A fact about today's app (the no-internet cover skips home) surfaced only at the build | Every shipped screen a situation extends is checked against the code first |
| T-135, T-137, T-138 | Sign-off fixes changed approved screens or words without the builder seeing them; word questions came in pieces | The sign-off list says what words and approved screens change; the builder gets them in the same round, in one message |
| T-141 | Unphotographed cases counted as failures in the early check | "Waiting for pictures" is its own status |
| T-143, T-149 | Build items had no rule; the "settled for you" count was typed from memory (45, really 34) | Build items are settled like the others; the count comes from `s2dcheck delegated` |
| T-144 | A one-door fix recaptured about 60 screens | A pixel diff first; only screens that really differ are recaptured |
| T-145, T-148 | After the overnight stall nobody was told; resuming after the outage had no steps | An overrun line for people; a resume checklist |
| T-147 | Fixing a plain block meant relaunching an independent checker | The operator rewrites the block and logs it |

## Test 3, Phase 4 fixes
| # | What the test found | What changed |
|---|---|---|
| T-154 (learning proposal 2) | The scorecard missed 21 answers written as "— name, time" (said 37 in 10; really 58 in 13) | Reads both forms, any time format; lists any ruling line it cannot read |
| T-151, T-156 | The builder's last word answers were not in the accepted test app | Words answered at Review 3 go in by script, are rechecked and rebuilt before the yes is recorded |
| T-153 | The learning helper assumed it could write into the procedure folder | When the folder is read-only it writes into the run, with the target path |
| — | No fair way to compare two runs | `s2dcheck compare` puts two runs side by side from their logs |

## Test 4, Phase 1 fixes (lean version)
| # | What the test found | What changed |
|---|---|---|
| T4-2 | A stretch helper could end its reply while its own helpers were still running | It waits for them, with a timeout |
| T4-3, T4-9 | A local page can't save the builder's marks | The message says so and lists every other choice under "details" |
| T4-7, T4-4 | A critic round could keep the same version number, so an out-of-date storyboard could slip through | A critic round always makes a new version; advice under a PASS is kept, not sent back |
| T4-8 | No example for the PM's question note | Example 6: up to 5 big ones first, numbered, our guess in brackets |
| T4-5, T4-10, T4-1 | Small unclear spots (first idea vs the workflow start, two different closings, an old count of overrides) | Clarified |
| T4-12 | The message relabelled options, so "3A" could be recorded as the wrong option | The letter map is logged; every ruling names the plan's own letter |
| T4-13, T4-14, T4-19, T4-22 | Unclear how to read a mixed reply; a conflicting answer was applied | Typed picks are rulings; an explicit request beats "as you suggest"; only clear answers are applied; a builder wish that breaks a company rule goes to the rule's owner through the PM |
| T4-S5 | Early drafts were thrown away because one line changed | Promotion compares only what the draft used; a few changed rows are redone, the rest kept |
| T4-S2 | Early screen drafts had placeholder attention slots | Attention and language may run in the early stretch |
| T4-S4, T4-15, T4-20, T4-21 | Helpers skipped their rule reading under time pressure; small gaps for stretch helpers | "Never trade reading for speed"; drift check on resume; rulings only in the notebook; message files exempt from the plain block |
| T4-32, T4-31, T4-25, T4-28, T4-27 | After an amendment, the plain file name held an unconfirmed draft; lock stamps used the writing time | The plain name is always the record (drafts are named `-draft`); stamps use the time of the person's words |
| T4-40 | The draft screens simplified a shipped screen (the net-box return), found only at Phase 2 | Extended shipped screens are drawn as the code says they are today |
| T4-37 | The same owner question went round three times | A PM naming the owner is taken as clear, with a written-confirmation condition; never a third ask |
| T4-36, T4-41, T4-39, T4-29, T4-38 | Times typed by hand; one departure under several ids; missing log forms | Time from `date` on every log write; one id per departure; new log forms |
| T4-23, T4-33 | The plan page was built by throwaway scripts that broke 3 times, with false "missing" alarms | `solution-workflow-board/build_board.py`: reads by structure, self-checks the page cell by cell (23 tests; both real runs build with 0 misses) |
| (found by the page builder) | The checker stopped reading a table at a blank line, so it skipped 31 of test 4's trace rows | Tables continue across blank lines (55 of 55 rows read) |
| Test 4 Review 2 (builder's catch) | The agent suggested "रुका" for pause; today's app already says "नेट रुका हुआ है" for a lapsed recharge | Override 14 + `words_sync.py uses`: every new word is searched in today's app first; a used word is never suggested |

## Tests 3 and 4, follow-up fixes (questions, messages, records)
| # | What the test found | What changed |
|---|---|---|
| T4 PM rounds (item 5) | 8 of the PM's 11 rule-setting answers clashed with company rules and took 10 follow-up questions; our own guesses in brackets did not follow those rules either | Before a note goes to the PM, every suggested answer is checked against the locked rules (the critic's rule check, on the suggestions alone); a guess that breaks a rule is changed or the question names the rule |
| T4 Review 2 (item 6) | "The bar says चालू है too early" was a question, a Good-to-know line in the same message, and a Good-to-know line again in the next | One combined list per review: each item once, its risk beside it in the option; never asked and warned about in the same or next message |
| T4 sign-offs, T-80 (item 7) | Rukmum's messages carried "also for you to see" items and the builder's own questions beside the few she had to answer | Her message holds only what she must act on; everything listed only goes on the details page, one line and a link, or "Nothing for you to do" |
| T-66, T4-17, T4-36, T4-86 (item 8) | Log lines typed ahead of the clock, out of order, and 215 lines appended after the last section | `s2dcheck.py logline` writes every log line: it stamps the clock itself, places the line at the end of the log section, and refuses a line out of order or a time ahead of the clock (5 tests) |
| T4-111, T4-54 (item 9) | Sibling lines said one idea in two ways; reviewers could not tell a misquote from a variant | `words_sync.py same` flags lines with the same meaning (same English meaning, a note, or a slot-map group) whose Hindi differs; run before every review of a build (4 tests; on test 4's final words it finds 1 group to look at) |
| T4-111 (item 10) | App words in messages were typed by hand, so a reviewer could not tell which line a quote came from | `words_sync.py quote KEY…` prints each key's words exactly as the build has them (and flags any not in the app); messages paste from it (4 tests) |
| T-22, T-53, T4-107 (item 11) | Helpers invented names (a field, log forms, list keys) that nobody asked for, found late | Every launch says "use only the names the plan gives; flag a new one at once"; `s2dcheck.py names` lists any name a helper's file uses that no plan file gives (2 tests; on test 4's final component file it lists one component name for a look) |
| Tests 3 and 4 rulings (item 14) | The same choices (the pause word, what the bar says before the net is back, the English scope) were argued again in each run | `learning/DECISIONS.md`: 10 past decisions that apply beyond one feature; Phase 1 reads it and offers a matching one as the suggestion, saying it was decided before; the learning helper proposes new rows |

## Lean pass: evidence moved out of the procedure (after test 5)
Each rule below stays in the procedure, shortened; the test story that justified it now lives here, so stretches read less at start.

| Rule (where it lives now) | The evidence behind it |
|---|---|
| Critics: at most two rounds per finding (core R14) | The first run's critics needed three rounds each |
| Check every suggested answer before it goes to the PM (phase 1, S1 and S1b) | Test 4: 8 of the PM's 11 rule-setting answers clashed with locked rules and took 10 follow-up questions |
| At most five decisions per review; "Accept all suggestions" (phase 1 Gate W·V; talking-to-people §5) | First run: 115 of about 118 answers went with the suggestion |
| Both standing rulings recommended (phase 1, Standing rulings) | First run: all 37 spec-lock items and almost every lane item went with the suggestion; asking one by one cost hours and changed nothing |
| Smoke test only the entries at F8 (phase 2, F8) | Test 5: the smoke and the capture walked the same screens |
| Patch the mock layer when the mock build is broken (phase 2, F8) | The first run met a broken mock build at the base commit |
| COULD cases listed, not designed (phase 3) | Test 5: 41 cases for an 8-screen feature, 17 of them COULD, each passing through five lanes |
| One reconcile step after E4 and one after E5 (phase 3) | First run: lanes flagged each other one hop at a time; four reconcile rounds between E4 and the lock (learning L-6) |
| `emu.sh net` checks name lookup (phase 3, When a step overruns) | Test 5: the emulator answered a ping by number while the app was offline; `emu.sh down` then `up` fixed it in seconds |
| Scenario list fits one screen per group (phase 3, E8) | Test 5: a 47-row list became 7 groups |
| Override 14: a word today's app uses elsewhere is never suggested (reused-lanes.md) | Test 4: "रुका" already meant "net stopped, recharge ran out" |
| Override 16: shipped screens from the screenshot repos (reused-lanes.md; detail in `reference/screenshot-repos.md`) | First used on CSP Attendance R1 (`RULING BASELINE-SOURCE`, 2026-11-30); now the rule |
| Override 17: every departure in one table (reused-lanes.md) | Test 5: the shipped language switch kept on a new screen reached no lane's flags; the table caught it |
| Waiting on lanes: short loops, check files first (stretch-runner.md) | Test 4 lost 69 idle minutes waiting on a notice that had already come |
| Each item once per review (talking-to-people §4c) | Test 4: "the bar says चालू है too early" was a question of Review 2, a Good-to-know line in the same message, and again in the next |

## Test 5, late fixes (lean pass)
| # | What the test found | What changed |
|---|---|---|
| T5-45 | A small ruled look-or-word change took about 12 minutes through the lanes; by the operator holding the pens, 3 | Phase 2 (and pointers in phases 3 and 4): a ruled change touching at most about two spec rows and one file may be made by the operator holding the lanes' pens |
| T5-46 | A change at Review 3 with nothing new for QA or coverage to check still had no shorter path | Phase 3: a change with no new key, string, state or behaviour re-runs only the values check on the recaptured screens; QA and coverage carry |
| T5-51 | The open-flags table named owners who must act before release (server team, word-list owner, PM, design-system owner), with no message for each | Phase 4: one hand-off message per such owner, linked from the builder's message |
| Size | Start reads had grown past their budgets as rules were added | Evidence moved here; duplicates point to one home; the notebook's starter template and override 16's detail moved to files read only when needed. Budgets back to the originals |
