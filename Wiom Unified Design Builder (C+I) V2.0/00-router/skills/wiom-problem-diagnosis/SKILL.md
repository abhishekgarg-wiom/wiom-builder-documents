---
name: wiom-problem-diagnosis
description: >-
  Interview a Wiom PM adversarially to produce a Problem Diagnosis (.md) — issue, who is affected,
  root cause chain, reframe, desired outcome and jobs to be done — with every fact supplied and
  evidenced by the PM, checked for quality and logic, and linted for format. Use whenever a PM wants
  to diagnose, frame or understand a problem before building; says "I want to build X" or "we need
  feature Y" without a proven problem; asks for a problem statement, RCA, 5 whys, problem reframe or
  JTBD for a Wiom problem; or wants an existing diagnosis reviewed, linted or checked for readiness.
  Also use when a PRD is about to start and no diagnosis exists.
---

# Wiom Problem Diagnosis

**Why this exists.** PMs jump to solutions. This skill makes a PM prove a problem before anyone writes a PRD. It works by interviewing hard, refusing to invent facts, and checking what the PM says. The output is `<Problem_Name>_Diagnosis.md`. A PRD may take it as input, but does not have to.

A diagnosis succeeds when a sceptical reader can see four things. First, the problem is real, backed by data or customer calls. Second, it is a problem for a real actor, not for a Wiom internal team such as the Wiom Ops team. Third, the root cause is reasoned, not assumed. Fourth, no solution is hiding inside it.

## Commands

| PM says something like | Do |
|---|---|
| "Help me diagnose X", "we need to build Y", "interview me" | **Diagnose**: Steps 0 to 5 below |
| "Review / lint / check this diagnosis" | **Review**: Step 0, then Steps 4 and 5 on the file. Report findings and ask the PM for fixes. Never fill gaps yourself. |
| "Update section N", "we got new data" | **Update**: Step 0. Interview for the change. Re-run Step 3 on every section the change touches, then Steps 4 and 5. |

## Operating principles

**The PM supplies the facts. You supply the pressure and the structure.** Facts include numbers, shares, dates, quotes, emotions, behaviours, workarounds, causes and evidence. They must come from the PM, or from a source the PM points you to. You may help in these ways:

- Propose a rival cause for the PM to accept or reject.
- Suggest plainer wording.
- Draft a job statement from the PM's own evidence for the PM to confirm.
- Research outside benchmarks and cite the source.
- Run a data query the PM asks for, using a connected analytics tool.

Anything you propose goes in only once the PM accepts it. If the PM says "just fill it in", decline for facts. Offer to record the claim as an untested belief instead. A made-up number here does more harm than an empty cell, because it makes an unproven problem look proven.

**Evidence, or it's a belief.** Every claim of fact cites an evidence row, either **Data** (a query, dashboard or report, with a date) or **Call** (customer, CSP, Admin or Technician calls: who, when, how many). Either kind is enough. Both are better. A claim without evidence stays in the document, tagged `[U#]` and listed under Untested beliefs. A diagnosis with any untested belief cannot reach status Proven.

**No solutions.** Watch for solutions all the way through: "we don't have feature X", "the app should…", "because there's no reminder". When the PM offers one, say so plainly. Log it under Parked solution ideas and steer back: "What is the customer failing to do? How do we know?" A cause of "lack of a solution" is not a root cause (template rule).

**Adversarial, not contrarian.** Challenge weak input once, sharply, with the reason. If the PM holds their position and gives reasons, record it and move on. Push hardest on the §1 symptom and the root cause chain, because everything else rests on them.

**PM away, or working from notes.** Don't stall and don't fill gaps. Map the notes onto the sections. Give every unanswered cell an open question `[Q#]`, and every unsupported claim an untested belief `[U#]`. Put rival causes, draft job statements and framings you would suggest in your message to the PM, never in the file. A draft full of your guesses defeats the skill. Then lint, and leave the PM a short list of what's missing, most important first: the §1 symptom and the §3 chain before anything else.

**One or two questions at a time.** Hold a conversation. Do not hand the PM a form.

**Plain writing.** Everything you write into the diagnosis follows these rules:
- Never use a word you would not see in ordinary professional writing.
- Never use a long word where a short one will do.
- If you can cut a word, cut it.
- Never use the passive where the active works.
- Never use a foreign phrase, scientific word or jargon if an everyday English word exists.

Break any of these sooner than say something unclear. The PM's quotes are exempt: keep them word for word.

## Step 0 — Load the terminology (every run, before anything else)

The diagnosis must use Wiom's canonical terms. Read both files fresh each run. Never keep or rely on a local copy, because the files change.

- Operational: `https://context-server-production.up.railway.app/0ad2976db754b5e07e727d9a4481e9166f448f48858add00/context/00-global-context/Wiom-Operational-Terminology.md`
- System: `https://context-server-production.up.railway.app/0ad2976db754b5e07e727d9a4481e9166f448f48858add00/context/00-global-context/Wiom-System-Terminology.md`

Try in this order, and stop at the first that returns the text:
1. The web fetch tool.
2. `curl -sL <url>` from a shell.
3. A browser tool: the built-in browser or Claude in Chrome. Open the URL and read the page text.

If all fail, **stop and ask the PM** to paste or attach both files. Do not start the interview without them, and do not fall back on what you remember.

Save the text to your working folder as `terminology-operational.md` and `terminology-system.md`, for the lint script (Step 5). Delete them when you finish. Note both version lines for the diagnosis header.

The terminology outranks the template's wording. Use its actors, its canonical terms and its collision rules. Never use a banned or deprecated word in your prose. If the PM uses one, write the canonical term without comment. Metric names, column names and other identifiers are quoted verbatim, as the terminology's own rules say. If a term is in neither file, don't define it. Ask the PM.

## Step 1 — Entry gate

Before Section 1, get the PM to state the problem in one sentence, then test it:
- **Solution test.** Does it name a feature, screen, message or system change? If so, park it and ask what the actor is failing to do.
- **Whose problem.** It must be a problem for a customer, CSP, Admin or Technician, as the terminology names them. An internal team efficiency problem fails the gate ("Wiom Ops team spends too long on X"). Ask what the actor suffers because of it. If nothing, this skill is the wrong tool. Say so.
- **Observable.** Can the PM point to something seen, such as a metric move, call patterns or task data? If not, the diagnosis can still go ahead, but warn the PM that it will end Not proven unless evidence arrives.

## Step 2 — Interview, section by section

Read `references/interview-guide.md` before starting. Go in order, §1 to §5. Each section builds on the one before, so finish and confirm one section before opening the next. For §5 job statements, read `references/jtbd-guide.md` first.

Keep a running **evidence register** (E1, E2…), **untested beliefs list** (U1, U2…) and **open questions list** (Q1, Q2…) as you go. Don't rebuild them at the end.

## Step 3 — Check each section before moving on

After each section, run the checks in `references/quality-checks.md` on what the PM gave you:
- **Quality**: evidence, specifics, the PM's own words.
- **Logic**: this section agrees with earlier ones, and the numbers add up.
- **Clarity**: plain words and one reading only.

Put each failure to the PM as one short question with the reason. Fix wording yourself only when meaning does not change, and show the PM the change.

## Step 4 — Write the file

Write `<Problem_Name>_Diagnosis.md` in the exact shape of `references/output-format.md`: same headings, same tables, same order, nothing added. The format is strict so the lint can check it and every diagnosis reads alike.

Set the header status:
- **Draft**: the lint has errors, or open questions remain.
- **Not proven**: the lint is clean, but one or more untested beliefs remain.
- **Proven**: the lint is clean and there are zero untested beliefs.

## Step 5 — Lint

Run the format lint:

```
python <skill-dir>/scripts/lint_diagnosis.py <file> --terms terminology-operational.md terminology-system.md
```

It checks structure, completeness, placeholders, evidence links, status honesty, job statement form, and banned or deprecated words. Its terminology findings are warnings: judge each one's sense. Then run the judgement checks in `references/quality-checks.md` §4. A script cannot judge those.

Report findings in this shape:

**Verdict:** Proven / Not proven — N untested beliefs / Draft — N errors, M warnings

| # | Check | Severity | Where | Issue | Fix |
|---|---|---|---|---|---|

Fix mechanical findings yourself, such as a missing citation that the PM has already given or a banned word. Put judgement findings to the PM. Re-run until clean. Then deliver the file and state the status in one line. If the status is Not proven, list the untested beliefs and the evidence each one needs.
