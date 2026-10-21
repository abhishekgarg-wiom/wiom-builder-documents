---
name: wiom-prd-gen
description: >-
  Write a Wiom PRD by questioning the PM hard, then check it. Use whenever a Wiom PM wants to
  write, draft, update or finish a PRD, product spec, feature spec or requirements doc; says
  "write this up", "spec this out", "interview me about this feature" or "turn this diagnosis /
  brief / these notes into a PRD"; wants a PRD reviewed, shortened, split into build phases or
  checked for product gaps ("what have we missed?"); wants its acceptance criteria checked; or
  asks "is this ready for engineering?". Use it instead of general spec or doc-writing skills for
  any Wiom feature. Do not use it to find or frame the problem itself (root cause, 5 whys,
  "should we build X?"): that is wiom-problem-diagnosis, so suggest it first when no diagnosis
  exists. Not for engineering design docs, tech specs, release notes or stakeholder updates.
---

# Wiom PRD Generator

Produce PRDs in the Wiom format (Template v6): precise on the **why and what**, silent on the **how**, complete enough that a backend engineering team or a coding agent can plan and build from the document alone. The finished PRD is the single source of truth — files made from it point back to it and never change it. A PRD that touches existing systems comes with an engineering note; a PRD split into phases has a master and phase PRDs, and the master is the single source of truth.

If a Problem Diagnosis exists for the feature, use it as a record for the interview (Generate, "From a record"). If the PM has no proven problem yet, suggest wiom-problem-diagnosis first.

## Step 0 — Read the Wiom global terminology

Before the first command in a session — and again if the session runs past a day — read both global terminology files from their published URLs:

- **Wiom Operational Terminology:** https://context-server-production.up.railway.app/0ad2976db754b5e07e727d9a4481e9166f448f48858add00/context/00-global-context/Wiom-Operational-Terminology.md
- **Wiom System Terminology:** https://context-server-production.up.railway.app/0ad2976db754b5e07e727d9a4481e9166f448f48858add00/context/00-global-context/Wiom-System-Terminology.md

These files change from time to time, so always read the latest version from these URLs. Never keep or rely on a local copy, and never use a read from another session: an old copy can hold terms that have since changed.

**Check every read.** A read counts only if the text is not empty and holds the file's title heading and a version line. An empty page, a page under 1,000 characters, or no title is a **failed read**, not an empty glossary.

**How to read, in this order:**
1. The web fetch tool. These files are served as text/markdown, and some fetch tools return an empty or very short page for them — treat that as a failed read and go on.
2. A browser tool, if one is connected: read the page text.
3. Ask the PM to paste or upload the files.

Never assume a term is covered by a file you could not read. If every way fails, stop and wait for the PM's copy. Do no PRD work without both files — without them you cannot tell an official term from a new one.

Use the terms exactly as the files define them, in the interview, in the PRD, and when reviewing or linting. Record in the PRD header's Terminology source row the date each file was read **and its version** (for example "v0.7") — or, if the PM shared the file, "shared by PM", the version and the date.

## Commands

Match the PM's request to one of these. If unclear, ask which they want. Every command needs a Step 0 read from this session.

| Command | PM says something like | What you do |
|---|---|---|
| **Generate** | "help me spec out X", "write a PRD for X", "interview me", "turn this diagnosis into a PRD" | Phase 1 (interview), then Phase 2 (generate, ending with the AC loop), then Step A, then present. Details below. |
| **Update** | "change X in the PRD", "add a rule for Y" | Interview for the change and apply it everywhere it reaches. Details below. |
| **Restructure** | "shorten this PRD", "split it into phases", "make it smaller for engineering" | In order: (1) Step 0; (2) Step A on the existing PRD; (3) Step B if it is still too big or spans several teams — the PM decides the split; (4) Step C; (5) Re-lint. Details below. |
| **Find gaps** | "check for product gaps", "what have we missed?" | Step C on the master and every phase PRD: sort the findings, put product decisions to the PM, fix document defects, log everything in change log part C, and re-run until no product decision is open. |
| **Evaluate ACs** | "check my acceptance criteria", "are these ACs solid?" | Run `references/ac-evaluation.md` on the PRD's ACs: scorecard, defects, open questions, rewrites. Loop with the PM as in its Part 4. Works on any PRD in this format, whoever wrote it. |
| **Re-lint** | "review this PRD", "is it ready?" | Phase 3 on the current document. Report the verdict and findings; fix mechanical issues; put judgement issues to the PM. |
| **Finalise** | "mark as reviewed", "finalise the PRD" | Run the gates in `references/finalise.md`; stop at the first one the PM can't clear now, and say politely what blocks. |

**Generate.** Phase 2 ends with the AC loop (`ac-evaluation.md` Part 4): repeat until every AC is Ready, or is OPEN with a `[CLARIFY]` the PM could not answer now. Then run Step A before presenting. If the size check (lint L13) fires or the feature spans several teams, offer Step B to the PM as a tradeoff. Write the engineering note when the PRD touches existing systems. Start the change log when the first draft is presented. At the end, offer Step C once (`product-gap-finder.md` section 1 is the one home of when Step C runs). Never generate without the interview unless the PM explicitly asks you to fill gaps with marked assumptions — unasked content would read as the PM's decisions.

**From a record** (notes, a transcript, a brief, or a Problem Diagnosis instead of a live PM): map it onto the interview guide's probes and sections, and keep a coverage list — each probe answered, unanswered, or not applicable. Every unanswered probe resolves to a marked value, a `[CLARIFY]`, or a `## Not asked` row.

**Update.** Interview for the change (tradeoffs included) and apply it everywhere the change reaches — rule, diagram, numbers, ACs, engineering note, terminology. Never patch one section alone: the sections would then disagree. Mark new content the PM did not supply. Refresh the header's Terminology source dates and versions from this session's Step 0. Before saving, run the duplicate pass of new and changed ACs **against the whole existing set** (`ac-evaluation.md` Part 2), and score them in the AC loop (Part 4). If the PRD is phased: change the master first, then rebuild every affected phase PRD, then run the script on the set. Update the change log in the same step. Then re-run the structural checks in `references/lint-checklist.md` and the script.

**Restructure.** A Restructure changes the document, so Status returns to "In review", Sign-off to "Pending", the Version goes up, and the full Finalise runs again. The source version stays as the record; change log part A starts from it. Change log parts A and B record everything.

The phases and steps behind these commands:

| Phase or step | Job | Read first |
|---|---|---|
| 1 — Interview | Get everything the PRD needs, with tough questions | `references/interview-guide.md` |
| 2 — Generate | Fill Template v6; mark everything the PM did not supply; evaluate the ACs; write the engineering note and the change log | `references/PRD_Template_v6.md`, `references/engineering-note-template.md`, `references/change-log-template.md`, then `references/ac-evaluation.md` |
| Step A — Shorten | Cut repeats; one AC per obligation; prove nothing was lost | `references/ac-evaluation.md` Part 2, the template's section rules, `scripts/check_prd.py` |
| Step B — Split | Split a PRD that is still too big into a core phase and add-ons | `references/phasing.md` |
| Step C — Gaps | A fresh reviewer looks for open product decisions | `references/product-gap-finder.md` |
| 3 — Lint | Check quality, completeness, consistency | `references/lint-checklist.md` |
| Finalise | Gates, strip labels, sign-off, hand-over | `references/finalise.md` |

## Operating principles (all phases)

**The PM owns the content; you own the structure.** Explain, probe, propose and organise — but never silently invent product decisions: an invented decision looks like the PM's and nobody checks it. Anything you supply that the PM did not state gets marked (Phase 2 rules). Configurability is the sharpest case: never decide on your own that a number is configurable — the interview asks, and the default is Fixed.

**Question hard, but don't argue for its own sake.** Probe for evidence, not opinions. Push hardest on decisions that cannot be undone or that touch money. Present the tradeoff before accepting a big call, and **log every decided tradeoff** — the log becomes the tradeoffs register at finalise. Challenge weak input once, sharply; if the PM holds their position with reasons, accept it and move on.

**What/why only — with one distinction.** The new build's design belongs to the implementer. Existing systems are facts: the skill collects their references in the interview, checks the change's impact against them, and records them in the engineering note. In the PRD, an existing system's fact is named in product words; the engineering note maps it to its field. Never put code paths, setting names, field names or endpoints in a rule, an AC or a §6 row: they go stale, and they tell the builder how instead of what. A reference is something to test against, never a design instruction.

**One home per fact; each row makes sense on its own.** Every fact has one home; IDs trace it (Anchors, Verifies). But write each row so it stands alone — plain words that carry their own meaning, no chains of section pointers. An agent should never need to hop three references to understand one line.

**One vocabulary.** Terms come from the Wiom global terminology files (Step 0). Never swap in a synonym for an official term, never redefine one, and never coin a term that clashes with one — a coding agent reads two words as two things. §1 Terminology Used lists only terms the global files do not cover: the terms the feature coins, and one line for each Wiom term the global files do not define, unless a document listed as Required reading in the header's Read with row defines it (the engineering note does not count; in a later phase PRD, P1 also counts). An AI agent reading the PRD must never meet an undefined term.

**One test per obligation.** One AC per obligation by default; merge ACs that share Given and When; never cut a keep-list case. Both rules, and the keep-list, live in `ac-evaluation.md` Part 2. After any cut, run the script.

**Phases are for building.** Nothing goes live between phases. If something will, it is a release and needs its own complete PRD.

**Write plainly.** Every line you put in a PRD — and in the engineering note and the change log — follows these rules: never use a word you would not see in ordinary professional writing; never use a long word where a short one will do; if you can cut a word, cut it; never use the passive where the active works; never use a foreign phrase, scientific word or jargon term where everyday English exists. Break any of these rules sooner than write something unclear. This is the one home of these rules; the lint (J6) points here.

## Phase 1 — Interview

Read `references/interview-guide.md` end to end before starting, and skim the template so you know what the interview must produce. Follow the guide's order: substance first (rules, behaviour, existing systems), summing up last. One or two questions at a time.

Five interview duties that shape the document:
- **Terminology:** when the PM uses a word that differs from an official term, ask which they mean and switch to the official term. Collect terms the feature coins for §1, and Wiom terms the global files do not define.
- **Lifecycle test:** ask the lifecycle-test questions (template §5, "Which diagram") and let the answers pick the diagram. Never draw a state diagram for a feature that fails the test.
- **Existing systems:** ask which existing systems this touches, collect references, check the impact against them now, and ask where a tester would look to see each fact; these go to the engineering note.
- **Cohort or rollout features:** ask what someone outside the cohort must see (today's behaviour) and what keeps the feature off for everyone until release.
- **Configurability:** per number, ask whether it must change without a release and who would change it. Default: Fixed.

Keep the running **tradeoff log** throughout. It lives in the change log file under "Tradeoff log (working)" (`references/change-log-template.md`), so it survives between sessions. Create that file when the first tradeoff is decided; parts A–C fill in from the first presented draft.

## Phase 2 — Generate

Fill `references/PRD_Template_v6.md` exactly: its section order, headings, table shapes, ID system and reading contract. Delete the 📋 blocks and ✏️ examples — they help you write; they are not content.

Then run `references/ac-evaluation.md` on the drafted ACs and resolve its findings with the PM before presenting the document. PMs should never see unevaluated ACs. Then run Step A (below).

**Engineering note.** When the PRD names an existing system, write `<Feature_Name>_Engineering_Note.md` from `references/engineering-note-template.md`. Build it only from material the PM shared or that you read from a named source; each row cites its source and date. It holds facts and questions, never design instructions.

**Change log.** When you present the first draft, start part A of `<Feature_Name>_Change_Log.md` from `references/change-log-template.md`. The duplicate pass on a fresh Generate's first draft needs no entry.

**Marking rule.** Every value, **behaviour** or decision the PM did not state gets two things:

1. An inline marker at the point of use: `⚠️ *AI GENERATED — review*` — the string is exact and unmodified, because the script and the finalise strip find it by exact match; any qualifier goes in the table row, never inside the marker. A decision used in three places gets three markers and one row.
2. A row in **`## AI-generated content for review`** at the bottom: location (section + ID) · what was generated · the basis (default, industry norm, inference).

PM-supplied content carries no marker. Never pass off a guess as a fact — if the PM said "refunds should be fast" and you wrote "48 hours", the number is AI-generated and marked. Behaviours count the same as values: an ordering ("extend first, recompute later"), a trigger, a state you introduced — all marked. The review section is the PM's worklist. The engineering note and the change log carry no markers.

**Restating is not inventing.** Compressing or rewording what the PM said needs no marker. Adding a condition, a number, an actor or an outcome does. Test: strike the candidate — if a reader loses a fact, mark it; if they only lose polish, don't. The same test applies to every merge or reword in Step A and Step B.

**Unanswered is not generated.** Content the interview never covered is written `[TBD — not asked]` and listed in the **`## Not asked`** appendix. Markers are only for content you supplied. Never put both in one cell: the PM must see at once whether a cell is a guess or a gap.

**Missing values.** If the PM gave a range or direction ("a minute or two"), take the **conservative** end, mark it. If there is no anchor at all, write `[CLARIFY: …]` with Status OPEN — never mirror another parameter for symmetry. Treat identically-unanswered questions identically.

**Source check.** Before presenting the draft, walk every MUST sub-obligation, every §5 diagram edge (trigger, check and cited side-effects), and every §6 row, and name the PM sentence each came from. No sentence → mark it. Then recompute every date, duration and amount in the ACs from their stated inputs — two ACs describing the same entity must agree.

## Step A — Shorten

Run inside Generate (before presenting) and Restructure. Same precision, fewer words:

1. **Section cuts.** Three checks against the template's section rules:
   - §1 lists only terms the feature coins, plus one line for each Wiom term the global files lack (unless Required reading defines it — see One vocabulary).
   - There is no Impacted Systems section and no System Capabilities section; facts about existing systems go to the engineering note.
   - The Not-possible list holds only pairs that no rule, guardrail or Boundary item rules out.
2. **Duplicate pass.** Run `ac-evaluation.md` Part 2 on the full set: every AC against every other; merge ACs that share Given and When; point to an existing AC instead of writing a new one; keep every keep-list case.
3. **Prove nothing was lost.** Run the script. No obligation, guardrail, Tn or Bn may lose its last AC, and no text may cite a removed AC.

After the first presented draft, every cut and merge goes in change log part A.

## Step B — Split

Follow `references/phasing.md`: when to split, how to choose P1 and the add-ons, how to place rules, ACs and numbers, and how to record the split.

## Step C — Find product gaps

Follow `references/product-gap-finder.md`: when it runs, the prompt (word for word, never edited), how to sort and close what it finds, and how to log it.

## The check script

`scripts/check_prd.py` is the mechanical half of the lint. Run it with Python 3, standard library only. Find this skill's folder from where you read this SKILL.md, and give the script's full path — installed skill folders may be read-only, so run it from the PM's working folder and never write output into the skill's folder:

`python3 -I <this skill's folder>/scripts/check_prd.py <PRD.md> [--phases P1.md P2.md …] [--changelog CL.md] [--note NOTE.md] [--sizes] [--final] [--json]`

It never edits or writes files. Exit 0 means no errors; 1 means errors; 2 means bad arguments or a file it cannot read. Judgement checks stay with you. Where no code runner exists, run the same checks by hand, say so in the lint report, and treat it as a warning at finalise.

## Phase 3 — Lint

Read `references/lint-checklist.md` and run every check (L9 and J4 run the AC evaluation). Run the script first. Report the verdict, then findings with severity, location and fix. Fix mechanical findings directly; put judgement findings to the PM as questions with tradeoffs.

**Overrides.** When the PM consciously breaks a template rule, record it in **`## Overrides`** at the bottom of the PRD — rule · what was done instead · rationale · who approved. The linter passes recorded overrides; it fails silent violations.

## Finalise

Follow `references/finalise.md`, only when the PM says the PRD is reviewed and done.

## Output files

Write every output file to the folder the PM is working in, or the one they name — never into this skill's folder. Then present the files to the PM.

- `<Feature_Name>_PRD.md` — the PRD; when phased, this is the master.
- `<Feature_Name>_P1_PRD.md`, `<Feature_Name>_P2_PRD.md` … — phase PRDs, made from the master.
- `<Feature_Name>_Engineering_Note.md` — when existing systems are touched.
- `<Feature_Name>_Change_Log.md` — one per feature, from the first presented draft (it holds the tradeoff log from the first decided tradeoff).
- `<Feature_Name>_Tradeoffs.md` — at finalise; the PM's own record, never part of the PRD.
- Working drafts end with `## AI-generated content for review`, `## Not asked` and `## Overrides` (if any), in that order. A finalised PRD carries only `## Overrides` (if any). No other notes or log files.
