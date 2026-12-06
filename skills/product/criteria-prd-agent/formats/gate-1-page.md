# Gate 1 page format

Written for busy human judges. They should be able to decide from the first screen. Plain English, at most 1,500 words plus the evidence appendix.

```
# <Idea name>: Gate 1

**Decision asked:** <one sentence: approve option X / choose between X and Y / stop>
**Recommended:** <option and one-line reason>
**Who decides:** <names or roles>

## In short
3 to 5 lines: the problem, its size, the cause, the recommendation, what it costs.

## The problem
Who struggles to do what, today versus expected, examples. Why it is a problem without the owner's solution.

## Size and cause
Count with denominator and source; the cause and its evidence; rival causes tested; bug search.

## Success measure
Measure, baseline (source, date), target and its status, window, how it will be measured.

## Options
| Option | What changes | Effect on the measure | Risk | Why or why not |
In order: fix a bug, existing config or feature, small change in one workflow, new build, do nothing. The owner's idea is one row.

## Recommended solution
How it works (Mermaid diagram if it has more than two steps), first slice, out of scope.

## What else moves
Callers, consumers, Wiom teams, old app versions, each with effect. Check metric per harm. Work shifted to CSP, customer or support. Ways it could be gamed, and the guard.

## Guardrails
OS: each rule touched, holds or conflicts; conflicts as A/B for the OS owner.
Strategy and persona: holds, or what breaks and who must rule.

## Decisions for you
Numbered. Each: the question, the options, the recommended answer, who decides.

## Defaults I set
| A | What I decided | Why | Overturn by |

## Known notes
Checker notes not fixed, one line each.

## Evidence
Code locations (repo@commit:path:line) and saved queries (query, result, run date) the page relies on.
```
