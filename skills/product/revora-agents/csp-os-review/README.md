# CSP OS Review agent

CSP OS Review checks a proposed solution against the Wiom CSP OS. It asks whether the solution keeps each OS's objective and principles, keeps what entities and states mean, creates no second source of truth, puts each piece of work in the right OS, and breaks no invariant. It leaves how the work gets done (flows, screens, tools, timings, parameter values) free.

Status: version 1.0, not yet tested on a real PRD.

## Why it exists

Three problems led to it:
- PRDs reaching build with broken OS rules, found late.
- Slow reviews, because only a few people can judge OS fit.
- Ops workarounds that turn into shadow sources of truth.

The aim is to build in line with the OS and still move fast.

## Files

| File | What it is |
| --- | --- |
| `AGENTS.md` | Who the agent is, its sources, workflow rules, behaviour and finish line |
| `skills/csp-os-review/SKILL.md` | How to run a review: parts, owners, the five checks, verdicts |
| `skills/csp-os-review/formats/csp-os-review.md` | The review file's layout |
| `maintenance/CORPUS_RULES_AND_RESTRUCTURE.md` | Rules the OS files should meet, and a separate agent that lints them and builds registers. Not loaded by CSP OS Review |

## Where it fits

In the Revora problem-owner workflow (`../shared/contracts.md`), CSP OS Review is the agent the contracts call "OS Review" at steps 6 and 7, started with the value `os-review`. The name has the CSP prefix because other reviewers will join; the contracts still use the old name. It runs in parallel with the Reviewer on each PRD version, writes `prd-vN-csp-os-review.md`, and writes no `Next:` line. The contracts map its verdicts: `PASS WITH CONDITIONS` becomes a blocker the Guide fixes with the owner; `NEEDS AMENDMENT`, `CONFLICT`, `CANNOT DETERMINE` and low-confidence findings become Gate 2 open items for the OS owner.

It can also run on its own on any solution doc or note.

## Sources

The agent reads only these 14 files from this repo, and nothing else, to keep its context small and its authority clear:

- `context/01-solution-context/12-Wiom-CSP-OS-Principles-WIP.md`
- the 13 OS files in `context/02-os-context/01-csp-os/`: `Asset_Custody_OS_v2.md`, `Capability_Intervention_OS_v2.md`, `Capacity_Coverage_OS_v2.md`, `Compensation_OS_v3.md`, `Connection_Lifecycle_OS_v2.md`, `Customer_Access_Entitlement_OS_v2.md`, `Demand_Allocation_OS_v2.md`, `Enforcement_OS_v2.md`, `Exit_OS_v2.md`, `Payment_Settlement_OS_v4.md`, `Quality_OS_v2.md`, `Support_Resolution_OS_v2.md`, `Visibility_OS_v2.md`

It also reads `../shared/writing-rules.md` for style. It does not read `contracts.md`; the workflow rules it needs are copied into `AGENTS.md` section 6.

If an OS file is renamed or a new version lands, update the table in `AGENTS.md` section 3 and the list above in the same change.

Two files could be added later if reviews show the need: `context/00-global-context/Wiom-Operational-Terminology.md` (the principles file says it outranks the principles on wording) and `context/03-interdependence-context/SHARED-RECORDS.md` (which system owns which record; marked draft). Add them to `AGENTS.md` section 3 first, because the agent is told to open nothing else.

## Decisions behind the design

- **Protected:** entity and state meaning, truth ownership, invariants, primitives, principles. **Free:** workflow, steps, ops, tools, parameter values.
- **Verdicts:** `PASS`, `PASS WITH CONDITIONS`, `NEEDS AMENDMENT`, `CONFLICT`, `CANNOT DETERMINE`, each with a confidence. Any blocking verdict or low confidence sends the point to a person.
- **Input:** any written solution. No PRD structure is assumed.
- **Not technical:** event names, payloads and schemas are out of scope unless they reveal a truth or domain problem.
- **Fixes:** a fix that makes current behaviour official is reviewed as a rule change and sent to a person.
- **Owner:** the agent owner updates it when the OS files change.

## Known problems in the sources

These lower review accuracy until fixed. Details and more are in `maintenance/CORPUS_RULES_AND_RESTRUCTURE.md`.

- Every OS file still has open `[FOR HUMAN REVIEW]` points (3 to 15 per file), and most carry pending amendments inline. The agent treats that text as unsettled and returns `CANNOT DETERMINE` when a verdict depends on it.
- The principles file is a working draft and says only its section 11 binds. Its section 11 also says not to cite the file or its codes "to whoever asked". The review keeps source references on a separate line for internal checking. Strip them if reviews go outside the core team.
- Primitive codes differ between versions of the primitives. The agent names primitives, not codes.
- The OS files are named v2, v3 and v4, but inside them other OSes are cited by older version numbers.

## Not done yet

- No `check_output.py` format check. The other agents' script does not know the CSP OS review format; adding it means changing the shared script at its master.
- Not run on a real PRD. Run it on one before relying on its verdicts.
- This folder was added by hand. The folder README says masters live elsewhere and are copied here by `scripts/sync_copies.sh`. Add `csp-os-review/` to the masters and the sync script, or the next sync may overwrite or drop it.
