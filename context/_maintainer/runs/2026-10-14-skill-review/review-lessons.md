# Skill review: lessons → changes (2026-10-14)

Reviewer lens: turn the 15 lessons in `LESSONS.md` into changes to `skills/product/workflow-context/`.
Read-only review. Evidence: `LESSONS.md`; `../2026-10-13-terminology-pass/` (`RUN.md`, `conflicts.md`,
`prompts/*.md`); `../2026-10-09-skill-evolution/` (`skill-improvements.md`, `RESULT.md`, `diagnosis/DIAGNOSIS.md`);
the five folders as they stand, sampled with grep and the lint.

## Measurements taken for this review

| What | Result |
|---|---|
| Lint on all five folders | 0 errors each. About 1,200 review lines: PASSIVE about 600, ABSOLUTE about 550, LONGWORD 27, SIZE 56. netbox-recovery and service-task-to-resolution also print `INVENTORY: no _maintainer/interfaces/` (a review line, not an error). |
| Issue status values | Two register layouts. netbox and service put status in the heading (`· Critical · confirmed ·`); the other three use a `Status:` line. netbox headings: 122 confirmed, 17 needs prod data, 3 suspected, 1 withdrawn. Across all registers: "confirmed (carried)" 22, "needs prod data" 23, "suspected" 20, plus free text ("confirmed in the booking service; …", "confirmed in readable code", "inferred from code", "confirmed, re-checked 2026-10-09"). "Withdrawn" appears in three forms: heading suffix plus Status line (ISS-NBREC-01, ISS-SERVICE-11), a table cell (ISS-NBREC-127), and a "Withdrawn:" title prefix with the severity changed to Low (ISS-RECHARGE-68). |
| Same identifier, different plain names across folder terminology files | About 45 identifiers appear in two folders. Many are only grouped differently. At least ten are real name splits: `CUSTOMER_TIMELINE_T18` "day-18 coupon event" (recharge) vs "wiom net coupon event" (netbox); `CUSTOMER_TIMELINE_T24` "day-24 event" vs "autopay reminder event"; `AWS_SCHEDULER_ENABLED` "TAS scheduler" vs "task scheduler"; `LIFECYCLE_SLOT_DAY_*` "date-day check-ins" vs "slot-day check-ins"; `integration_point` "booking install marker" vs "install marker"; `CUSTOMER_RECHARGED_V2` "legacy record close on recharge" vs "recharge closing"; `CL_CONNECTION_DEACTIVATED` "connection deactivated" vs "connection ended"; `DEVICE_RESCUED` "rescue" vs "bind". |
| Same plain name defined in two folders | 25 names. 15 are the booking pair (booking-fee-to-address and address-to-install define "customer cancellation", "total paid", "booking refund timer", "live groups"… twice). Some differ in substance: "request expiry" is "7 days (code default)" in one, "a set time" in the other; "zero-action window" is "48 hours" in one, "a set time" in the other. |
| "legacy … service" names | All in use now match System §9. The check is easy: `legacy <words> (service|registry|portal)` against §9's first column ("legacy pickup record" and "legacy service record" are records, not systems). |
| Production configuration left in folders | Main files and registers: clean except headings that the lint lets through because they also say "out of scope" (ISS-SERVICE-11's title still reads "Prod config turns off…"). Maintainer files: netbox `builder-notes.md` 158 lines, `sources.md` 86, `evidence-base.md` 75, `catalog.md` 36, `v2/` and `rca-2026-10-02/` about 60 more; each big file carries only a notice at the top. Recharge `sources.md` 6. |
| Inventories | address, booking-fee and recharge have `_maintainer/interfaces/`. netbox and service have none. A CSP-app control inventory for service exists in `../2026-10-09-skill-evolution/interfaces/control-service/` (two files and `COMPARISON.md`: the folder already held 21 of 24 design-level facts). |
| netbox's base | Built 2026-10-01 from a "v1 evidence base" (csp-os-yaml `13c9695a6`, CSP app `development@8b27cdebe`), restructured five times, **NOT PASSED** under the v2 rubric (provenance §5), never tested under the current two-round rubric. Its `_maintainer/` still holds `catalog.md`, `evidence-base.md`, `v2/` and `rca-2026-10-02/`. Provenance still names `context/02-workflow-context/`. |
| Unit hazard | `csp-customer-access-service/src/main/resources/application.yml:113` `grace-window: ${GRACE_WINDOW:86400}` binds to `private Duration graceWindow = Duration.ZERO` in `CaeoParameters` (a `@ConfigurationProperties` class): a bare number is read as milliseconds. A 40-line prototype (match `Duration` fields in `@ConfigurationProperties` classes without `@DurationUnit` to bare numbers in `application*.yml`) gave 7 candidates in csp-os-yaml, GRACE_WINDOW and EXTENSION_THRESHOLD (3600, dormant) among them; the rest were real millisecond values. It did not find TAS's `OVERDUE_GRACE_HOURS` in the 2026-10-08 snapshot, so that binding is read another way. |
| The second unit hazard was lost | `conflicts.md` Q1 says TAS's `OVERDUE_GRACE_HOURS` "bare number in config is read as milliseconds". Neither the service folder (`02-lifecycles.md` says "code defaults 1 hour and 0"), its register, nor the global Overdue Time Buffer row carries that. Access cut-off delay does carry it (ISS-RECHARGE-11). |
| Derived copy | `Wiom Design Builder V1.0 (C+I)/00-shared/rulebook/org-context/02-workflow-context/netbox-recovery.md` still has production-configuration phrasing. |

## Lesson by lesson: does the skill already address it?

| # | Lesson | Addressed? | Proposal |
|---|---|---|---|
| 1 | Folders drift from rulings; no terminology refresh mode | No | P3 |
| 2 | Authors invent names; siblings disagree; nothing checks across folders | No | P4, P3 |
| 3 | Paired folders must say the same thing | No (only "give one author both") | P4 |
| 4 | Owner questions came back in code language | No | P8 |
| 5 | Abbreviation rule revised | **Yes** (S40: WRITING-RULES, lint builds the allowed list) | Only the CODEREF clash in P11 |
| 6 | Production configuration out of scope, added late | **Mostly** (TEMPLATE rule (4), RUBRIC, author.md, SKILL 2.6, lint PRODCONFIG) | P2 closes the gaps |
| 7 | "Code default" is ambiguous | No | P9 |
| 8 | Issue status vocabulary diverged | No | P6 |
| 9 | Unit-less number bound to a Duration, twice | No | P7 |
| 10 | CODEREF blocks the owner's "note the code name" | No | P11 |
| 11 | Only Critical ids in main files blocks an owner-requested link | No | P11 |
| 12 | Review warnings in the hundreds, ignored | No | P10 |
| 13 | Run folder, ledger, saved prompts, commit per folder, lint 0 | Partly ("Several folders at once") | P3 codifies it for passes that are not builds |
| 14 | Separate read-only agent to verify facts for a global file | No | P15 |
| 15 | Big historical maintainer notes; derived copies go stale | No | P1 (netbox pre-clean), P14 |

## S12–S40: do they still hold after the later rules?

All hold, with these conflicts or gaps:
- **S16 (wiring rule: "live sender")** vs rule (4). "Live" is not defined. A checker can read it as "runs in production". WRITING-RULES rule 12 needs "live = a caller or sender exists in the code read at the pinned refs". → P2.
- **S26 (checker)**: `checker.md` item 1 still asks for "timers and whether they fire", an invitation to judge production schedulers. The checker prompt never names rule (4); only RUBRIC does, for graders. → P2.
- **Step 2.6 and author.md "follow what new cases do today"** (from 2026-10-08) vs rule (4). When a remote flag picks the path, its live value is out of scope, so "what new cases do" is undecidable from code. The skill says "read the assignment code and its defaults", which is the code default's path, not what new cases do. Say so plainly, and take the main-path choice to the owner as a business ruling. → P2.
- **S22 (Owner-ruled terms in the folder file)** vs the terminology pass, which removed folder rows for words now in global files. TERMINOLOGY-TEMPLATE's own example (grace period) is a global term, which "never redefines one" forbids. → P12.
- **S28 (cross-folder check 6b)** compares hand-off tables and shared lifecycles, not words. → P4.
- **S31 (two passing rounds)**: no rule says whether a pass that changes meanings in PASSED folders (grace period, Booking Confirmed, Acquisition Offer) needs a test round. → P3.
- **S35 (revise) and Refresh**: no rule for a folder built before S12 (no inventory). OPEN-ITEMS calls it "refresh", but refresh says "change nothing the diff doesn't touch". → P1.
- **S36 (placeholders; step 0)**: step 0 puts snapshots in the session scratchpad, which dies with the session. Every later run used `/Users/dmw/Claude/.workflow-context-runs/2026-10-08/src/`. → P1.
- **S38 (reader layout)**: `interface-reader.md`'s heading list says "Technician app"; the v0.6 rename is "Technician App". Every author then renames each Ends as. → P11 (trivial).
- **S40 (abbreviations)** vs the owner's S1 ruling: CODEREF rejects a repository name anywhere in a folder file, including the terminology file's Identifier column. → P11.

## Proposals, ranked by value

### P1. Catch-up refresh for netbox-recovery and service-task-to-resolution (the next job)
- **Lessons:** 13, 15; open items in `context/_maintainer/OPEN-ITEMS.md`; S35, S36.
- **Change (SKILL.md, Modes → Refresh; author.md mode comment):**
  1. **Decision rule.** A folder built before the current skill (no `_maintainer/interfaces/`, or provenance with no skill sha, or never tested under the two-round rubric) is not refreshed. It is **revised at new refs**: steps 0–3b, a fresh author with the revise mode line plus `{{CHANGED}}`, the checker, the cross-folder check, and **two** test rounds. Netbox meets all three conditions. Service meets two (it passed one round under the old rubric).
  2. **One shared snapshot.** Name its persistent home in step 0 (`/Users/dmw/Claude/.workflow-context-runs/<date>/src`, with `repos.txt`), not the scratchpad. Ask the owner up front: bring both folders to the 2026-10-08 snapshot the other three use, or move all five to a new one. Ask again which CSP app branch (netbox read `development@8b27cdebe`).
  3. **Pre-clean netbox `_maintainer/` before any agent reads it.** `git rm` `catalog.md`, `evidence-base.md`, `v2/` and `rca-2026-10-02/` (git history keeps them), or move them to `context/_maintainer/archive/`. They are the old generator's evidence base, with about 200 production-configuration lines and the old layout. Restate or cut the 158 such lines in `builder-notes.md`. Fix provenance's stale `02-workflow-context` path.
  4. **Seed service's inventory** from `../2026-10-09-skill-evolution/interfaces/control-service/` (CSP app), then run readers for the Technician App, the customer app, Wiom Hub and presenters.
  5. **Hand the author the open items as leads:** the control's three gaps, the recharge-expired notice, and the lost Overdue Time Buffer unit fact (P7).
  6. **Lint:** `--require-inventory` turns the "no `_maintainer/interfaces/`" line into an error; refresh and revise use it. LAYOUT also flags any `_maintainer/` entry outside the allowed set (`issues-register.md`, `builder-notes.md`, `sources.md`, `provenance.md`, `interfaces/`, `notes/`).
- **Files:** SKILL.md (step 0, Modes), prompts/author.md, scripts/lint-folder.sh.
- **Effect:** the refresh starts from a rule, not from guesswork about "refresh" vs "revise". Authors don't re-import the old evidence base's production-config facts, and the two folders end on the same footing as the other three.
- **Cost:** about 1 hour of skill edits. The run itself is a revise per folder, about 8–12M tokens each (SKILL.md's cost line), not the 2–3M a refresh would be.

### P2. Close the production-configuration gaps
- **Lesson:** 6; S16, S26, step 2.6.
- **Change:**
  - `prompts/checker.md` item 1: "timers and whether they fire" → "timers: what arms them in code, and whether any code calls them". Item 9: add "production configuration (TEMPLATE rule (4)) is never a lead".
  - `WRITING-RULES.md` rule 12: define **live** as "a caller or sender exists in the code read at the pinned refs; whether it runs in production is out of scope".
  - `SKILL.md` 2.6 and `author.md` "Follow what new cases do": where a remote flag picks the path, the main path is the code default's path. Write the other as a business branch of the same decision point. If that looks wrong, ask the owner which path is main: that is a business ruling, not configuration.
  - `lint-folder.sh` PRODCONFIG: add `needs prod data`, `prod overrides?`, `production profile`, `\bin prod\b`. Stop exempting a line just because it says "out of scope" when it sits in an issue heading. Scan `builder-notes.md`, `sources.md` and `notes/` as review lines. List PRODCONFIG in the header's error tags (it's missing).
- **Files:** prompts/checker.md, WRITING-RULES.md, SKILL.md, prompts/author.md, scripts/lint-folder.sh.
- **Effect:** the checker in the next refresh won't raise "the scheduler is off in production" leads that the owner already ruled out. Those leads cost about 340 restatements and 3 withdrawals this week.
- **Cost:** under an hour.

### P3. A terminology refresh mode (rulings pass)
- **Lessons:** 1, 2, 13; S31.
- **Change:** a new mode in `SKILL.md`, plus `prompts/terminology-pass.md`, generalised from `../2026-10-13-terminology-pass/prompts/common.md` and the two rulings prompts:
  - **Trigger:** a global terminology version bump. Run a `lint-all` across every folder and record the TERM count per folder in the run ledger. Each folder records the terminology version it was checked against (provenance line `Terminology: v0.7`); the lint warns when the global file's version is newer.
  - **Run folder:** `RUN.md` (resume protocol, state table, log, Next action), `prompts/` (common prompt plus one rulings file per part), `conflicts.md` (per-folder ids, a "shared across folders" section, a rulings table with "Applied in").
  - **Authors:** a fresh Opus author per folder per part. They split renames from **meaning changes**; a meaning change needs a code re-read, named in the reply.
  - **Judgement calls are conflicts.** A name with no ruling, a deleted unknown, a withdrawn issue, a renamed record: each is listed, never decided. The service author deleted the network-policy unknown while netbox kept it (Q8).
  - **The orchestrator merges duplicate questions** across folders before the owner sees them, then runs the cross-folder term check (P4). It ends with a checker limited to sentences whose meaning changed. No test round unless a design hazard's text changed; PASSED stays PASSED.
- **Files:** SKILL.md (Modes, Files table), new prompts/terminology-pass.md, scripts (lint-all wrapper or a `--all` flag).
- **Effect:** the next version bump starts from a template, not three improvised prompts. Disagreements between siblings surface before the owner's round, not after it. This pass took 13 author runs and 41 owner questions over three parts.
- **Cost:** about 2 hours to write. Saves about one improvised part per pass.

### P4. Cross-folder terminology check and one home across folders
- **Lessons:** 2, 3; S28.
- **Change:**
  - New `scripts/lint-terms.sh <04-workflow-context>` (or `lint-folder.sh --cross`), with three checks:
    - `TERMSPLIT` (error): a backticked identifier given different plain names in two folder terminology files.
    - `TERMDUP` (review): one plain name defined in two folders; identical text passes, or one row must link to the other.
    - `LEGACY` (error): a "legacy … service/registry/portal" phrase that System §9 doesn't name.
  - **Rule (TERMINOLOGY-TEMPLATE and WRITING-RULES "Which file wins"):** a word two folders use has one home, the upstream folder by core §8's hand-off direction. The other folder's row says "see `<folder>` terminology §N". The booking pair's 15 shared rows become 15 links.
  - Run it in step 6b, at the end of every terminology pass, and in refresh.
- **Files:** new script; TERMINOLOGY-TEMPLATE.md; WRITING-RULES.md; SKILL.md step 6b.
- **Effect:** catches today's ten or so name splits (T18, T24, slot-day/date-day check-ins and the rest) and the drift a pass leaves. Paired-folder rows like "booking confirmed" can't diverge, because only one copy exists.
- **Cost:** about 80 lines of Python plus a one-time clean-up pass over the existing splits (owner picks the names; a short author pass on two or three folders).

### P5. A rulings ledger for rulings that aren't terms
- **Lessons:** 1, 2, 4; it is also what the refresh author needs.
- **Change:** `context/_maintainer/RULINGS.md` gets one row per owner ruling: id, date, ruling in one line, scope, where applied. Term rulings point at the global row. Non-term rulings live here: production configuration out of scope; the deposit is paid on install day (B5); flow order differences are design choices (Q6); network policy is configuration (Q8); R1–R10 of 2026-10-10. `author.md` "Read first" adds it, and the terminology mode appends to it.
- **Files:** new context/_maintainer/RULINGS.md (seeded from `conflicts.md`, `../2026-10-09-skill-evolution/owner-questions.md`, TERMINOLOGY-REVIEW.md); prompts/author.md; SKILL.md step 8.
- **Effect:** a fresh refresh author meets today's rulings without reading three run folders. Without the ledger, B5 lives only in booking's builder notes and Q6 only in `conflicts.md`.
- **Cost:** about an hour to seed.

### P6. A closed issue status vocabulary and one register layout
- **Lesson:** 8.
- **Change:**
  - `TEMPLATE.md` (_maintainer): status is one of `confirmed`, `suspected`, `withdrawn (<who> <date>: <reason>)`. Detail such as "carried" or "re-checked" goes in the body.
  - Drop "needs prod data", pending an owner ruling. It asks for reach and frequency, which "What goes in" already leaves out. Reach goes in Effect as "Reach: UNKNOWN".
  - One layout, the heading form the HAZARD check already parses: `### ISS-X-NN · title · Severity · status · step`. A withdrawn issue keeps its id and severity, and no main file may cite it.
  - Lint `ISSUE:` reads the status as HAZARD reads severity, and errors on any other value or on a cited withdrawn id.
- **Files:** TEMPLATE.md, scripts/lint-folder.sh, prompts/author.md (one line).
- **Effect:** a solving agent's implementation stage can filter by status. The measured drift (four "confirmed" variants, 23 "needs prod data", three withdrawn forms) stops at the lint.
- **Cost:** 30 lines of lint. A mechanical normalisation pass on five registers (Sonnet is enough; about 0.3M tokens).

### P7. A unit check for durations
- **Lesson:** 9.
- **Change:**
  - New `scripts/duration-bindings.py <src>`. It lists `Duration` fields in `@ConfigurationProperties` classes, and `@Value` injections into `Duration`, with no `@DurationUnit`, whose config value or `${X:default}` fallback is a bare number. The prototype gave 7 candidates in csp-os-yaml, including the real hazard. It must be extended to catch how TAS reads `OVERDUE_GRACE_HOURS`, which the prototype missed.
  - `checker.md` item 1 and WRITING-RULES rule 7: "Give every value its source **and its unit as the binding code reads it**; a Spring `Duration` given a bare number is milliseconds."
  - Feed the script's list to the author in `{{WORKFLOW_HINTS}}`.
- **Files:** new script; prompts/checker.md; WRITING-RULES.md; SKILL.md step 2.5.
- **Effect:** the hazard was found twice by hand. The second time it reached an owner question but never the folder (service still says "code defaults 1 hour and 0").
- **Cost:** about 1 hour, including tests on both known cases.

### P8. Owner questions in the owner's language
- **Lesson:** 4.
- **Change:** `SKILL.md` (step 4, and "Several folders": `owner-questions.md`) fixes one format:
  - **What happens today**, in one or two sentences, as the actor sees it, with no identifiers (code names only in a closing parenthesis);
  - **What is unclear**;
  - **Options**, with what each changes in which folders;
  - **Recommendation**;
  - **Blocking or not.**

  The orchestrator rewrites authors' questions into this form before sending, and merges duplicates.
- **Files:** SKILL.md; prompts/author.md ("list it in your reply": add "say what the actor sees").
- **Effect:** R3, A6 and S2 each came back as "explain first", costing a ruling cycle. Q1 and Q3 then needed a third part.
- **Cost:** minutes.

### P9. Define "code default"
- **Lesson:** 7.
- **Change:** `WRITING-RULES.md` Labels.
  - **code default** = the value the service uses when no environment value is set: the in-repo base config's fallback (`${X:6}` in `application.yml`) where one exists, else the code's literal.
  - Profile files (`application-prod.yml`, `-qa`) are production configuration (rule (4)).
  - When the class literal differs from the config fallback (`CaeoParameters` `Duration.ZERO` vs `86400`; IVR tries 4 vs 6), the folder states the fallback. Builder notes record the dead literal.
- **Files:** WRITING-RULES.md; TEMPLATE.md rule (4) (one clause).
- **Effect:** stops the IVR 4-vs-6 kind of flip-flop between passes.
- **Cost:** minutes.

### P10. Make lint review lines usable
- **Lesson:** 12.
- **Change:**
  - By default `lint-folder.sh` prints errors plus one count line per review tag.
  - `--review` prints the review lines. `--since <git ref>` limits them to lines changed since that ref, so a fix author reviews its own ten lines, not 300.
  - Prompts say "run `--review --since <base>`".
- **Files:** scripts/lint-folder.sh; prompts/author.md, author-fix.md; TEMPLATE.md checklist.
- **Effect:** about 1,200 review lines across five folders today, read by no one. Scoped lines get read.
- **Cost:** about 30 lines.

### P11. Lint rules that block owner requests
- **Lessons:** 10, 11; S38, S40.
- **Change:**
  - (a) CODEREF exempts backticked text in the terminology file's Identifier column, so a system's code name can be noted where the owner asked (S1). The other choice is to rule that code names of systems live only in System Terminology and `sources.md`, and say so in TERMINOLOGY-TEMPLATE. The owner picks.
  - (b) HAZARD requires Critical only in step §6 and core §7. Elsewhere it accepts an id written with its severity ("ISS-BOOKING-70, High"). The owner's links to ISS-RECHARGE-29 and ISS-BOOKING-70 then keep their ids.
  - (c) `interface-reader.md`: "Technician app" → "Technician App".
- **Files:** scripts/lint-folder.sh; TERMINOLOGY-TEMPLATE.md; WRITING-RULES.md (Severity); prompts/interface-reader.md.
- **Effect:** an owner request no longer becomes a lint workaround ("a defect in the issues register").
- **Cost:** under an hour.

### P12. Fix the Owner-ruled terms rule (S22)
- **Lesson:** 2; S22.
- **Change:** in `TERMINOLOGY-TEMPLATE.md`, owner-ruled terms get a row only when they are this workflow's own words. A ruled global word gets no row. It goes in "Words that clash" only where a code word in this workflow misleads (`GRACE` status → grace period). Replace the grace-period example.
- **Files:** TERMINOLOGY-TEMPLATE.md.
- **Effect:** removes a rule the last pass had to work against ("remove rows for words now in the global files").
- **Cost:** minutes.

### P13. Pin the skill version and shorten the description
- **Lesson:** skill doctor findings.
- **Change:**
  - Record the skill's commit sha in `RUN.md` and provenance at run start. The skill is a symlink to the repo, so the checked-out branch is the live skill. Rule (4) changed mid-pass and forced a third part.
  - Don't edit the skill on a run's branch mid-run without logging it in the ledger.
  - Cut the description from about 260 tokens to about 70, keeping the trigger phrases ("workflow context folder", "refresh", "test whether it is enough").
- **Files:** SKILL.md (frontmatter, step 0, step 8).
- **Effect:** provenance says which rules built a folder, which P1's decision rule needs. It also saves about 190 tokens on every turn of every session.
- **Cost:** minutes.

### P14. Archives and derived copies
- **Lesson:** 15.
- **Change:**
  - Step 8 lists known derived copies (the `Wiom Design Builder V1.0 (C+I)` rulebook's `netbox-recovery.md`) and marks them stale on every refresh, or regenerates them.
  - The `_maintainer/` allowlist in P1 keeps archives out of folders.
- **Files:** SKILL.md step 8; the derived copy's header.
- **Effect:** a reader of the derived copy knows it is stale.
- **Cost:** minutes.

### P15. A fact-verifier role for global-file rows
- **Lesson:** 14.
- **Change:** add a role to SKILL.md's roles table: **Fact verifier**, read-only, writes to scratch. It confirms a fact in code before the orchestrator writes it into a global file (as with this run's §9 legacy rows). Opus for cross-service facts, Sonnet for a lookup.
- **Files:** SKILL.md.
- **Effect:** global files stay code-checked; folders cite them as truth.
- **Cost:** minutes.

## What the next refresh needs that the skill lacks (summary)

1. A revise-not-refresh rule for folders built before the current skill (P1.1).
2. One persistent shared snapshot and a branch decision (P1.2).
3. netbox's `_maintainer/` cleaned before any agent reads it (P1.3), and the inventory made mandatory (P1.6).
4. Service's existing CSP-app control inventory as a seed (P1.4), and the open items as leads (P1.5).
5. The checker and wiring rule aligned with rule (4) (P2).
6. A rulings ledger the author reads (P5).
7. A status vocabulary to write new issues in (P6).
8. A unit check (P7), so the Overdue Time Buffer fact lands this time.
9. The cross-folder term check run at the end (P4), since both folders share names with the three newer ones (`CUSTOMER_TIMELINE_*`, `AWS_SCHEDULER_ENABLED`, `DEVICE_RESCUED`).
