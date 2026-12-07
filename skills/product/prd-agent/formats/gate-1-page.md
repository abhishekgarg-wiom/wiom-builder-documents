# Gate 1 page format

Written for busy human judges. They decide from one screen: at most 600 words before the appendix (prose and tables; Mermaid code does not count). Plain English.

```
# <Idea name>: Gate 1

**Decision asked:** <one sentence>
**Recommended:** <option and one-line reason>
**Who decides:** <names or roles>

## The problem
3 to 5 lines: who struggles to do what, how big (count, out of how many, source), the cause.

## Success measure
One line: measure, baseline, target, window.

## Options
| Option | What changes | Effect on the measure | Reach | OS fit | Why or why not |
In order: fix a bug, existing config or feature, small change in one workflow, new build, do nothing. The owner's idea is one row.
- **Reach**: how many existing events, states and other systems the option meets, with the three that matter most named. High reach means a long PRD and more risk.
- **OS fit**: `fits`, or `needs OS change: <rule>`.

## Recommended solution
How it works in at most 5 lines (Mermaid diagram if more than two steps). First slice. Out of scope.

## Decisions for you
Numbered: the question, the options, the recommended answer, who decides. An OS change asks the OS owner for a yes or no in principle; the exact rule text comes after the map.

## Defaults I set
| A | What I decided | Why |

## Appendix (no word limit; judges need not read it)
Examples; size and cause evidence with rival causes and the bug search; reach lists per option; what else moves (teams, check metric per harm, shifted work, ways to game it); strategy and persona fit; checker notes; code locations and saved queries.
```
