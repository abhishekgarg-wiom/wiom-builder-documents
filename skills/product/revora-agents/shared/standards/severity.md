# Severity

Version 1.3 · 2 Dec 2026 · Read by: every reviewing agent (Concept Reviewer, PRD Validator, CSP OS Review, Customer OS Review) and the Guide. One scale for the whole workflow. No skill may hard-code "this is High"; it gives the test and cites a rule here. The one exception is the OS levels, whose home is the `prd-os-review-core` skill.

## The scale

| Level | Means | Blocks |
| --- | --- | --- |
| Critical | A builder would build the wrong thing on a core path, or a required part is missing | yes |
| High | A builder would have to guess about behaviour; or the idea breaks a strategic tradeoff or an OS rule | yes |
| Medium | Missing detail that does not change behaviour on a core path | no |
| Low | Wording, labels, numbering | no |

<a id="core-path"></a>**Core path:** any path that decides money, service state, a device, the CSP's work, or what the customer or CSP is shown or told about them. This is the one definition; other files cite `severity.md#core-path`. Main and secondary paths inside it: TB2.

**Blocking** = Critical or High with Status `open` (in a validation, also `disputed`: `contract#findings`). Only blocking findings start a fix loop. What happens to Medium and Low findings is in `contract#findings`.

## Concept stage

The Concept Reviewer judges whether the idea is worth building, not whether a builder can build it. Write the rule code in the Rule cell.

| Rule | Level | When |
| --- | --- | --- |
| `concept-C not-real` | Critical | The evidence shows the problem is not real, or too small to matter. |
| `concept-C exists` | Critical | Something that exists already solves all of the problem. |
| `concept-H evidence` | High | The evidence does not show the problem is real or big enough, or a re-run number is off by more than the tolerance in `standards/evidence.md`. |
| `concept-H strategy` | High | The idea breaks a strategic tradeoff (`standards/strategy-check.md`). |
| `concept-H simpler` | High | A lower rung would move the measure as well, and the concept gives no reason against it (`standards/smallest-change.md`). |
| `concept-H decide` | High | The concept leaves out or gets wrong a part people need to decide go or stop: the measure (M1), first slice, who it lands on, size or risk. |
| `concept-M` | Medium | Anything else that matters, including all missing build detail: the PRD has not been written yet. |
| `concept-L` | Low | Wording, labels. |

## OS reviews

Set in the OS core skill (`prd-os-review-core`), summarised here: money differs = Critical; a state, gate, cut-off, principle or rule differs = Critical if an AC or rule asserts it, else High; only names or ownership differ with the same behaviour = Medium. `CONFLICT` and `NEEDS AMENDMENT` are Critical or High. `CANNOT DETERMINE` is High. A parameter value changed within a range the OS allows is Medium (`os-parameter`, Who answers `OS owner`), unless the parameter is constitutional or the change removes or bypasses a window or clock (High; Critical on money or service state). The other side is affected and not yet reviewed: High (`os-side`), Who answers `guide`. When two levels both fit, an OS reviewer takes the higher, unlike TB4, because an OS break found late costs an OS change. If this summary and `prd-os-review-core` (Severity and Rule) ever differ, the skill wins.

## PRD and change request: the rule ladder

From engineering's standard and P1 5.3. Used by the PRD Validator on every check in `standards/prd-standard.md`.

**J1 behaviour test.** Before Critical or High, run the two-builds test (TB10). If it fails, cap at Medium (Low for wording). As engineering's P1 puts it: a non-behaviour topic is behaviour only when it leaves behaviour undefined ("which tool alerts" or "who confirms by when": no).

**Order.** Where a check's own severity line names a level for the case (TB3), that level fixes the rule ID, but TB10 still has to pass: every Critical or High, named or not, needs its two builds, else it is Medium. Apply in this order: split and merge (TB5), then the named level (TB3), then J1, then the other tie-breaks. A gap is raised once, under the first check in list order that owns it, so its level does not depend on which run found it.

| Level | Means (E) | Blocks | Rules that set it (cite the rule ID in the finding) |
| --- | --- | --- | --- |
| Critical | A builder would build the wrong thing on a core path, or a required part is missing | yes | **K1** no PRD, no AC at all, or a story, requirement, AC, core flow, states or edge-case section missing or empty. **K2** two statements a builder must follow clash on a core path (includes an AC that contradicts its own requirement, a rule, a flow or a decision). **K3** a money or device path has no named end state. **K4** a case that can happen on a money or device path has no stated outcome. |
| High | A builder would have to guess about behaviour | yes | **H1** a line has two readings, a missing number or an undefined boundary, and the readings give a different amount, set of people or bookings, service or device state, or message on a main path (TB2, TB10); or such an outcome is left unstated or handed to engineering. Not H1: a reading the requirements and AC already rule out (L); a value this PRD takes by name from another PRD, an OS or live config (M, decide before build) unless it decides who gets money or how much; an open list or term on a secondary path (M). **H2** a story, requirement, rule or must/never statement on a main path, or a main failure path, has no AC (TB10: name the wrong build that passes every AC); or the only AC for a main-path outcome is not testable or not specific about the money, state or message it checks. A rule stated only in a values, security, audit or access row, or a test gap on a secondary path, is M. **H3** a diagram contradicts the text, rules or AC; or a flow with several actors, a status change or money has no diagram and unclear text. **H4** a state change with no trigger, a timer with no start or end, a non-money path with no end state. **H5** a clash off the core path that changes what a customer or CSP sees; a clash on a secondary path (TB2) is M. **H6** a case that can happen on another core path, or a reached party or old version on a core path, has no stated outcome. **H7** a decision lives only outside the requirements, or the PRD drifts from the approved concept, and a builder would build the old or unagreed behaviour. |
| Medium | Missing detail that does not change behaviour on a core path | no | **M** anything that fails J1; and these topics by default: non-functional needs, monitoring, migration mechanics, rollback, volumes, security, storage, dependencies, owners, dates, copy status, surface listing, app-version listing, measures and metrics, governance; secondary limits and failure paths; AC to split; orphan or untraced AC; diagram missing while text is clear. |
| Low | Wording, numbering, labels | no | **L** wording, labels, numbering, missing IDs, undefined codes, synonyms with the same meaning, how-to-build named with no design choice fixed. |

**Tie-break rules.** The noise check ran engineering's prompts three times on the same PRDs. Counts were stable, but on a PRD near the bar each run picked a different 3 to 5 Highs from a pool of borderline issues. These rules make the Validator give the same answer each time. A Critical or High must also pass TB10, because C1 and C2 showed about 3 times engineering's count otherwise, and each extra blocking row costs a fix that can break something.

- <a id="tb1"></a>**TB1 Walk the ladder top down.** Test K1 to K4, then H1 to H7, then M, then L. The first rule that fires sets the level. Do not weigh or average. Write the rule ID in the finding.
- <a id="tb2"></a>**TB2 Main and secondary paths.** Core path as defined in [Core path](#core-path). Inside a core area, these are secondary paths, as engineering rates them:
  - (a) operator and internal tools: who may act, what a setting tool checks, where an internal case appears, audit, access;
  - (b) rollback and off-switch behaviour beyond the end state the PRD names (a switch or rollback that can leave the product stuck, with no way back on or out, is not secondary: H4);
  - (c) delivery of a message whose trigger and content are stated: which app version gets which copy, re-sends, channel, timing while the message path is down (not a call that changes service state, such as a cancellation sent to the CSP platform);
  - (d) labels, copy and wording (not a label that names which money a line holds when two kinds share it, and not a field or list a main-path rule depends on: V05);
  - (e) notes, links and info sheets that move no money and change no state;
  - (f) test data and tolerances, except a money worked example that does not add up;
  - (g) an old app version whose outcome the PRD states.

  Test K3, K4, H1 for an undefined field or list a main-path rule depends on (prd-standard V05), H3 (a diagram contradicts a requirement or AC), H4 (no end state, dead end, no way out; includes what is sent or shown after a same-day switch-back) and H7 (reverses an owner, gate or OS answer) first, and write which you tested; only if none fires is a gap on a secondary path Medium. In C1 both runs demoted a dead-end off switch by citing (a) or (b) without testing H4. Failure paths of the main action (a refresh fails, a refund is rejected, the CSP platform is down) are main paths.
- <a id="tb3"></a>**TB3 Match engineering, not your own taste.** Where engineering names a level for a case (a requirement on a main path with no AC is High; a diagram that contradicts the text is High even when the requirements and AC agree), use it. The autopsy shows engineering rates these higher than a strict build-wrong test would. Our goal is to predict engineering, so we rate as it does, including where it rates a case Medium on a secondary path.
- <a id="tb4"></a>**TB4 When two levels both fit, apply TB10.** If the two builds differ on a main path, take the higher; if not, the lower. Mark it `borderline` either way, and list borderline Mediums first in `## Findings`, so the Guide carries them into `## Carry into solutioning` where engineering sees them. (b G-004 and G-005, the two Mediums once left open, both pass TB10.)
- <a id="tb5"></a>**TB5 One root cause, one finding.** If one fix would close several rows, merge them and grade by the worst part. If one row holds several problems, split it first, then grade each. One display rule's arithmetic and its field boundary are one root cause: one row.
- <a id="tb6"></a>**TB6 Unsure whether a case can happen?** Check code. Still unsure: treat it as possible and say so, but rate it Medium unless you can name the mechanism in code or data (a call that can fail, records that exist). C1 found blocking rows built on one record or a guessed outage.
- <a id="tb7"></a>**TB7 Cheap fix.** Mark any finding the writer can fix in one line with no product choice as `cheap fix`, whatever its level. Ease of fix never lowers the level.
- <a id="tb8"></a>**TB8 Decided elsewhere is still open.** A decision in a comment, an answer or the log does not lower the level until the requirements carry it.
- <a id="tb9"></a>**TB9 Engineering questions.** A finding whose answer is only how to build is Medium at most. A finding that leaves an outcome unstated keeps its level, even if engineering would build it.
- <a id="tb10"></a>**TB10 Two builds.** Before filing Critical or High, write in the finding: **Build A** … / **Build B** …: two things a builder could ship that each follow every requirement and AC as written; and **Seen:** what a customer or CSP would get differently on a main path (TB2): a different amount, set of people, CSPs or bookings, service or device state, or promise or message.
  - For a missing outcome (K3, K4, H4, H6), A and B are the two outcomes a builder would most likely pick.
  - For a missing or wrong AC (H2), Build B is a wrong build that passes every AC.
  - If you cannot write both builds, or Seen names only an internal step, tool, channel, label or test value, file Medium. A desk re-grade of C1 and C2 found this cut 51 of 56 over-rated rows and kept every gap engineering flags in 2 or more of 3 runs.
