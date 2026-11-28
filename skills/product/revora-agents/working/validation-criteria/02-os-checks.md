# OS PRD validation checks

Version 0.1 · 28 Nov 2026 · Draft for Dhruv

**What this is.** The checks engineering runs on a PRD against the OS (the locked rules for how Wiom's system and business work), written as pass/fail tests. In the v3 workflow these belong in OS Review, which runs beside the Reviewer at PRD review. The Reviewer never checks OS rules.

**Source.** Only S2, `Customer-OS-PRD-Validation.md` (`pva-v3`), has OS checks. S1, `prd-validation-prompt.md`, has none.

**Compared with.** The existing OS Review agent, "Wiom CSP OS Governance Checker" (its `AGENTS.md`, checks C1 to C5).
- **Covered**: the Checker already tests this.
- **Partly**: tested in part.
- **New**: the Checker does not test this.

Contents: 1 Three things to decide first · 2 Check list · 3 The checks · 4 Checker rules engineering does not have · 5 Where I tightened the source

## 1. Three things to decide first

1. **No agent checks the Customer OS.** S2 checks PRDs against the Customer OS. The Checker reads only the 13 CSP OS files and the CSP principles. A customer-side PRD in v3 gets no OS review today. Options: (A) build a Customer OS Checker from the CSP one, with these checks; (B) widen the CSP Checker to both sides. I lean to A: the Checker limits itself to 14 files on purpose, to keep its context clean, and the 8 Customer OS files would double that.
2. **Two copies of the Customer OS, and they already differ.** Engineering reads `os-specs/` in the `customers-os` repo (Markdown only; the prompt's "HTML wins" is out of date). The repo `wiom-builder-documents` holds June 2026 files in `context/02-os-context/02-customer-os/`. Every file differs, including state models. See `04-customer-os-copies-compared.md`. Point the new agent at engineering's copy.
3. **Severity does not line up.** Engineering grades OS gaps Critical to Low and blocks on Critical or High. The Checker gives a verdict per part (PASS, PASS WITH CONDITIONS, NEEDS AMENDMENT, CONFLICT, CANNOT DETERMINE) plus a confidence. Proposed mapping is in OS-09. Without it, the Guide cannot tell which OS findings stop the PRD.

## 2. Check list

| ID | Check | Highest severity | Checker coverage |
| --- | --- | --- | --- |
| OS-01 | Record which OS version was used | Low | New |
| OS-02 | OS wins; nothing excuses a difference | Critical | Covered |
| OS-03 | No rule or invariant broken | Critical | Covered (C5) |
| OS-04 | States, gates and cut-offs match the OS | Critical | Covered (C2, C5) |
| OS-05 | Entities keep their meaning | Critical | Covered (C2) |
| OS-06 | Principles hold | Critical | Covered (C1) |
| OS-07 | No second copy of what an OS already does | High | Partly (C3) |
| OS-08 | OS terms used | Medium | Partly |
| OS-09 | OS conflicts graded the same way | n/a | New |
| OS-10 | AC agree with the OS | Critical | New |
| OS-11 | Architecture and service levels in the OS respected | Critical | New |
| OS-12 | Each conflict offers Option A or B | n/a | Covered |

Count: 12 checks. Covered 6, Partly 2, New 4.

## 3. The checks

**OS-01 Record which OS version was used**
- Checks: the review names the exact version of each OS file it read.
- Pass: the review records the commit (or file version) for each OS file used.
- Fail: no version recorded (Low). Without it, nobody can tell later whether a rule changed after the review.
- Source: S2 §3 "OS version", §6 report header.
- Checker: New. It lists file names, not versions. Add the commit of `main` at read time.

**OS-02 OS wins; nothing excuses a difference**
- Checks: where the PRD differs from the OS, the PRD is wrong until the OS changes.
- Order: (1) OS; (2) resolved decisions in the handoff; (3) PRD; (4) proposals and workflow docs, for context only. A ruling counts only once it sits in the OS file.
- Pass: no difference is excused by "the PRD is newer", an "Overrides" row, an exception record, or a ruling not yet in the OS.
- Fail: the review accepts any of those as a reason (Critical, as a review error).
- Source: S2 precedence, §5.3, §10.
- Checker: Covered. It treats the solution as data, ignores claimed approvals, and does not treat pending text as a rule.

**OS-03 No rule or invariant broken**
- Pass: no part of the PRD breaks an invariant or rule in any OS it touches. The reviewer has read each rule's text, not just its heading.
- Fail: a part breaks one (see OS-09 for severity). Quote the OS file, section and rule.
- Source: S2 V5.
- Checker: Covered (C5).

**OS-04 States, gates and cut-offs match the OS**
- Pass: every state, the way into and out of it, every gate and every cut-off in the PRD matches the OS. No state change is added, skipped or reversed. No manual gate replaces one the OS decides automatically.
- Fail: any differs (see OS-09).
- Source: S2 V5.
- Checker: Covered (C2, C5).

**OS-05 Entities keep their meaning**
- Pass: each entity means the same after the change as before. Two distinct things are not treated as one (for example, task done, connection active, access enabled). No state shows to a user before its conditions are met.
- Fail: an entity or state changes meaning (see OS-09).
- Source: S2 V5 "entities".
- Checker: Covered (C2).

**OS-06 Principles hold**
- Pass: the PRD keeps to the OS principles. For CSP: the four gate tests, eleven primitives, ten constraints, settled questions. For customers: the Customer OS "constitution" S2 names.
- Fail: a part breaks one (Critical).
- Source: S2 V5 "constitution".
- Checker: Covered (C1) for CSP. A Customer OS agent would need its own list; S2 does not say which file holds the constitution.

**OS-07 No second copy of what an OS already does**
- Pass: the PRD does not build a capability an OS already provides, and does not create a second place where an OS-owned fact is decided, stored for decisions, corrected by hand or worked out again.
- Fail: it does either (High; Critical if the copied fact is money).
- Source: S2 V5 "no duplicate capability".
- Checker: Partly. C3 catches a second source of truth. It does not ask whether the whole capability already exists; the Reviewer's validation check "Already exists" covers that from code, before the PRD. Add the capability test to OS Review so both sides of it are checked at PRD time.

**OS-08 OS terms used**
- Pass: every OS entity, state and role in the PRD uses the OS's own word (for CSP: "CSP", not "partner"; "connections", not "a CSP's customers").
- Fail: a synonym or a term used in another sense (Medium if behaviour is the same; treat as OS-05 if meaning changes).
- Source: S2 V5 "OS terms".
- Checker: Partly. It follows the CSP language lock in its own writing, but does not list wrong terms in the PRD as findings. Add that.

**OS-09 OS conflicts graded the same way**
- Engineering's grades (S2 §5.3):
  - Money differs: Critical.
  - A state, gate, cut-off or principle differs: Critical if an AC or rule asserts it, else High.
  - Only ownership or names differ, same behaviour: Medium.
- Proposed mapping to Checker verdicts, so the Guide knows what stops the PRD:

| Checker verdict | Engineering grade | v3 level |
| --- | --- | --- |
| CONFLICT | Critical or High, by the rules above | blocker |
| NEEDS AMENDMENT | Critical or High; stays open until the OS changes | blocker, `Who answers: OS owner` |
| PASS WITH CONDITIONS | High until the PRD carries the conditions | blocker, `Who answers: owner` |
| CANNOT DETERMINE | High | blocker, `Who answers: OS owner` |
| PASS | none | none |

- Pass: every OS finding has a grade from this table.
- Source: S2 §5.3.
- Checker: New. Add a grade line to each finding.

**OS-10 AC agree with the OS**
- Pass: no AC asserts a value, state, gate or order of steps that differs from the OS.
- Fail: an AC contradicts the OS (Critical on money, data or what the customer sees; else High). An AC is wrong, not weak, when it does.
- Source: S2 §5.2 "correct … and the OS".
- Checker: New. It reviews the parts of a solution, not each AC. Depends on the PRD having AC (see `01-standard-prd-checks.md`, section 2).

**OS-11 Architecture and service levels in the OS respected**
- Pass: the PRD keeps any architecture limit or service level (time, availability) that an OS states.
- Fail: it breaks one (Critical if money or service state; else High).
- Source: S2 V5 "architecture and SLA respected".
- Checker: New. The Checker leaves technical detail and parameter values out of scope on purpose. Before adding this, confirm which OS sections hold architecture limits and service levels. If none do, drop this check.

**OS-12 Each conflict offers Option A or B**
- Pass: each OS conflict asks one question: (A) change the PRD to match the OS, or (B) the OS owner changes the OS first. Under B, the gap stays open until the OS file changes.
- Fail: the review leaves the way forward open, or treats B as done before the OS changes.
- Source: S2 §5.3.
- Checker: Covered. NEEDS AMENDMENT says what must change in which OS and who decides.

## 4. Checker rules engineering does not have

Keep these. S2 has no match for them.

- **C4 Right domain.** Each part sits in the OS that owns that job; warn when one OS does another's work, or when a part fits no OS.
- **Unsettled text.** Text marked pending, proposed or "for human review" is not a rule. A verdict that rests on it is CANNOT DETERMINE.
- **Fix direction.** A fix that makes current behaviour official, or works around an OS rule, is reviewed as a rule change.
- **Confidence.** High, medium or low on each finding; low goes to a person.

## 5. Where I tightened the source

- S2 V5 packs seven checks into one line ("rules, states, gates, entities or constitution; no duplicate capability; OS terms; architecture and SLA"). I split it into OS-03 to OS-08 and OS-11 so each can pass or fail alone.
- S2 does not say where "constitution", "architecture" or "SLA" live in the OS files. OS-06 and OS-11 flag this. Engineering should name the sections, or these two checks will be judged by feel.
- "No duplicate capability" in S2 could mean a second source of truth or a rebuilt feature. OS-07 tests both.
