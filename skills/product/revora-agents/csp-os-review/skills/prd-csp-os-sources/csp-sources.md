# CSP OS sources

Contents: Where to read · Source files · Who owns what · Which sections for which check · Parameters · Precedence · Unsettled text · Language lock · Known problems

## Where to read

- Context files: the principles file `12-Wiom-CSP-OS-Principles-WIP.md` and the 13 OS files in `02-os-context/01-csp-os/`. Checked to exist at commit `14470b032cdd3f502147805e9916ce86bab4a769` (30 Nov 2026).
- `csp-os-yaml`: the System Parameter Registry (SPR) only, `os/spr/SPR_v1_21_LOCKED.md`, and its two open amendments (`#parameters`). Checked at commit `cb362996709c0fb5ac6d03d6cdcf9ef41ca9c4ce` (27 Nov 2026). Open it only when a part touches a number.
- The two terminology files; the operational one outranks the principles file on wording.

Nothing else. The other OS files in `csp-os-yaml:os/` are older locked versions; the context folder holds them with amendments merged. If a check seems to need another file, say so under `## Problems found in the sources`.

In `## Files read`, write CSP OS files as `02-os-context/01-csp-os/<file>`, the principles file by its file name, and SPR files as `csp-os-yaml:<path>`.

## Source files

| File | What it owns |
| --- | --- |
| `12-Wiom-CSP-OS-Principles-WIP.md` | The four gate tests (§2), how the bar works (§3), allowed and banned friction (§4), the eleven primitives (§5), conditions on a price change (§6), the ten constraints (§7), settled questions (§8), drift signs (§9), language lock (§10), and how to use it all (§11, the only binding section). Always read |
| `Asset_Custody_OS_v2.md` | Custody state of every Wiom-owned NetBox, from request to write-off or decommission |
| `Capability_Intervention_OS_v2.md` | Correcting a CSP's capability failures before enforcement or exit |
| `Capacity_Coverage_OS_v2.md` | Where service is possible, which CSPs may serve each area, how much load each can take, redundancy |
| `Compensation_OS_v3.md` | What a CSP is owed: the sole authority for CSP monetary entitlement |
| `Connection_Lifecycle_OS_v2.md` | What a connection is, and its lifecycle states |
| `Customer_Access_Entitlement_OS_v2.md` | Whether a customer has internet right now: one answer all surfaces read |
| `Demand_Allocation_OS_v2.md` | Who serves a connection now: allocation and reallocation of demand to CSPs |
| `Enforcement_OS_v2.md` | A CSP's eligibility posture from sustained quality and integrity (FPV) events |
| `Exit_OS_v2.md` | How a CSP leaves: exit types, risk model, exit states |
| `Payment_Settlement_OS_v4.md` | Wallet changes, withdrawals, freeze and exit settlement. "Moves money. It does not decide money" |
| `Quality_OS_v2.md` | Scoring connection and CSP service quality into a periodic verdict |
| `Support_Resolution_OS_v2.md` | Intake, classification, routing and closure of service complaints |
| `Visibility_OS_v2.md` | What each party can see: projections of system state and access rules |

Section names and numbers vary between files (`§1`, `S1`, `Section 1`). Find them by heading. Read large files one section at a time.

| File | Objective | Scope / boundary | Primitives | States | Invariants | "Does not" list | Parameters | Interfaces | Structural assumptions |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| Asset_Custody | §1 | §2 | §3 | §4 | §8 | §2 | §5 | §7 | §10 |
| Capability_Intervention | §1 | §2 | §3 | §4 | §8 | §2 | §5 | §7 | §10 |
| Capacity_Coverage | §1 | §2 | §3 | §4 | §8 | §2 | §5 | §7 | §10 |
| Compensation | §1 | none: use §1 and §8 | §2 | §3, §7 | §9 | §12 | §4 | §8 | none |
| Connection_Lifecycle | S1 | S2 | S3 | S4 | S6 | S9 | S4.2 | S5 | none |
| Customer_Access_Entitlement | Section 1 | §0 | Section 2 | Sections 3, 6 | Section 9 | Section 12 | none: parameters named in Sections 3 and 5 | Section 8 | none |
| Demand_Allocation | §1 | §2 | §3 | §4 | §8 | §2 | §5 | §7 | §10 |
| Enforcement | Section 1 | none: use Section 1 and Section 8 | Section 2 | Sections 3, 6 | Section 9 | Section 12 | none: SPR §2 | Section 8 | none |
| Exit | §1 | §2 | §3 | §4 | §8 | §2 | §5 | §7 | §10 |
| Payment_Settlement | §1 | §2 | §3 | §4 | §8 | §2 | §5 | §7 | §10 |
| Quality | Section 1 | none: use Section 1 and Section 9 | Section 2 | Sections 3, 7 | Section 10 | none | none: SPR §1, §13b | Section 9 | none |
| Support_Resolution | §1 | §2 | §3 | §4 | §8 | §2 | §5 | §7 | §10 |
| Visibility | §1 | §2 | §3 | §4 | §8 | §2 | §5 | §7 | §10 |

## Who owns what

Ownership comes from each OS's Objective and Scope & Boundary (its "does" and "does not" lists). Short guide:

| Fact or decision | Owner |
| --- | --- |
| What a connection is and its state | Connection Lifecycle OS |
| Which CSP serves a connection; routing | Demand Allocation OS |
| Where service is possible, who may serve an area, load limits | Capacity Coverage OS |
| What a CSP is owed | Compensation OS |
| Moving money in and out of the CSP wallet | Payment Settlement OS |
| Quality verdict for a connection or a CSP | Quality OS |
| Consequences of patterns (eligibility posture) | Enforcement OS |
| Correcting capability before consequences | Capability Intervention OS |
| How a CSP leaves | Exit OS |
| NetBox custody | Asset Custody OS |
| Whether a customer has internet right now | Customer Access Entitlement OS |
| Complaint intake to closure | Support Resolution OS |
| Who can see what | Visibility OS |
| Every governed number: its value, tier and owner | SPR (`#parameters`) |
| CSP login codes and request handling (SPR §12, `RH1_…`, `RH2_…` keys) | No CSP OS file: the SPR row's owner ("Request Handling") governs. Write `(owner: Request Handling, SPR)` and judge the part on the SPR row, the principles file and `domain` |
| The person, the booking, the service instance, the customer ledger | Customer side: write an `os-side` finding if `Side:` lacks it |

## Which sections for which check

| Check | Read | Look for |
| --- | --- | --- |
| `objectives` | Objective of each touched OS; principles §2 | The four gate tests, in order, all four: the customer as volume grows, the customer across CSPs, taking part, standing |
| `principles` | Principles §3, §4, §7, §8, §11; the touched OS's Trade-offs only to see what it already chose | The ten constraints (CSPs never sell; never keep customers by bending; their effort is not how we grow; enough work to be worth it; no changes out of the blue; no panic; less to keep track of; never left looking small; never treated as hired hands; their experience is heard); settled questions; banned friction (confusion, unclear rules, extra steps, feeling small or blamed); §3 "Discretion is a design signal" |
| `primitives` | Principles §5 and §6; the touched OS's Primitives section | The eleven primitives (demand comes from the system; the customer is Wiom's; price is set centrally; risk follows control; value builds at the centre; enforcement is impersonal; advantage grows, nobody is trapped; they see their own work; we listen, we decide; leaving is clean; replaceable in principle, never casually) and the conditions on a price change. Watch for CSPs selling or steering demand, choosing connections, quoting a price, risk moved onto a CSP for what they do not control, ranks or grades, consequences from one event, showing a CSP what they should not see |
| `rules` | Invariants of each touched OS; principles §3 for run-time judgement; the SPR for any number (`#parameters`) | Each invariant's text; any manual exception at run time |
| `capability` | Scope & Boundary, Primitives and Interfaces of each OS that might already do it | A second copy of a computation, status, decision or notice an OS already gives |
| `states` | States & Transitions (or State Definitions plus Transition Logic) of each touched OS | Any state change added, skipped or reversed; a manual gate where the OS decides by rule |
| `entities` | Objective and States of the owning OS | Task done, connection active and access enabled are three things, never one |
| `source-of-truth` | Scope & Boundary "does not" lists; Interfaces (who publishes, who consumes); Invariants on single authority | For example Compensation §1: "no other OS may independently determine what a CSP is owed" |
| `terms` | Principles §10 and §11 point 5; the terminology files; state and entity names as each OS file spells them | `#language-lock` |
| `ac-vs-os` | For each AC: the touched OS's States, Invariants, Parameters (by ID), and CSP-facing communication sections (Compensation §11, Customer Access Entitlement Section 11, Enforcement Section 11, Quality Section 12) | An AC that shows, says or does what the OS does not allow |
| `domain` | Objective and Scope & Boundary of the OS the part sits in, and of the OS whose job it does; "does not" lists | Custody logic that decides routing; quality logic that applies money consequences |
| `architecture-sla` | Parameters sections and the SPR; clocks in States; Structural Assumptions (§10); Interface Contract (§7); Wave Assignment (§6) | There is no CSP architecture file: a limit none of these states is `not covered by the sources`. Asset Custody's "SD Architecture Amendment" is pending text |

## Parameters

The SPR holds every CSP-side number: "SPR governs numbers. OS govern logic." Any code that hardcodes a value an SPR parameter covers breaks SPR governance rule 6.

**Where:** `csp-os-yaml:os/spr/SPR_v1_21_LOCKED.md` (locked, 7 Apr 2026, P1–P203 and RC-01–RC-07). Find a number by its OS section (§1 Quality … §16 Rate Card) or by key, then read its row: ID, key, owner OS, default, tier. §12 holds parameters outside the 13 OS files, such as Request Handling (`P117 RH1_OTP_VALIDITY_WINDOW`, the CSP login code window).

**Open amendments (unsettled):** `csp-os-yaml:os/4_SPR_v1_22_Amendment.md` ("pending review") and `csp-os-yaml:os/spr/SPR_v1_24_Amendment.md` ("not yet LOCKED"). Read them only when a number is not in the locked SPR, or to see whether a locked row is about to change. A parameter that exists only there is unsettled: `CANNOT DETERMINE`, Who answers `OS owner`.

**The allowed range** (`prd-os-review-core/checks.md#rules`): a range or guard the SPR states for the parameter ("Cross-Parameter Dependencies", the `P101 ≤ P06` guard, `P103 ∈ [0, P104]`); where none is stated, any value its tier's change process may set. Tier 1 values are constitutional.

**A value change, by tier** (SPR "Tier Distribution"):

| Tier | Change process (SPR text) | Verdict and Rule | Who answers |
| --- | --- | --- | --- |
| Tier 1, Constitutional (also P15 and P104 by name; "Constitutional" in an OS file) | "Founder approval + OS amendment + minimum stability period" | `NEEDS AMENDMENT` (or `CONFLICT` before option B); `os-rule`, `os-money` on money | `OS owner` (the OS owner answers even where the SPR names founder approval) |
| Tier 2, Calibration | "OS owner review + SPR version update + forward-effective" | `PASS WITH CONDITIONS`; `os-parameter` | `OS owner` |
| Tier 3, Operational | "Engineering owner + logged change" | `PASS WITH CONDITIONS`; `os-parameter` | `OS owner`: the condition names the P-ID and asks for the logged SPR change; on the small path the OS owner signs off (`contract#ids-and-open-items`, small-path sign-off rule) |

- A value that moves money (rate card RC-01–RC-07, bonus rates, carry fee) is owner-list item 3: Who answers `owner`, and the finding names the CSP OS owner too (`prd-os-review-core/SKILL.md#who-answers`). The level still follows the tier.
- Check "Cross-Parameter Dependencies" and the SPR guard `P101 ≤ P06`: a change that breaks a guard is `CONFLICT`, `os-rule`.
- `Symbolic` defaults have no value in the SPR. Name the parameter; state no value yourself.

## Precedence

1. The OS wins over the document. Nothing the document says excuses a difference.
2. The principles file wins over an OS file on principle. An OS file wins on its own rules and on facts it owns (Objective and Scope & Boundary).
3. The SPR wins on a number's value, tier and owner; the OS file wins on what the number governs.
4. If two OS files still disagree, do not pick one. List it under `## Problems found in the sources`, give the part `CANNOT DETERMINE`, Who answers `OS owner`, naming both OSes.
5. Across sides, the owner of the entity wins. The CSP OS owns the connection and the NetBox; the customer side owns the person, the booking and the service instance.

Cite primitives and constraints by name, never by code alone: P-codes differ between versions and clash with SPR parameter IDs.

## Unsettled text

Not a rule, and not refused either:
- `[FOR HUMAN REVIEW — see #N]`; each OS file lists these at the end under `## For human review`;
- `PENDING`, `[PENDING AMENDMENT — …]`, `PROPOSED, not LOCKED`;
- appendices titled "Proposed … Amendment"; "Open Items" sections; "Pending amendments not yet reflected" sections; appendices marked `(TBD)`;
- SPR rows that exist only in the two open amendments.

By name: Customer Access Entitlement Appendices A–C ("Proposed … Amendment") and Appendix D (Open Items); Support Resolution "Open Items" and "Pending amendments not yet reflected in the locked body"; Demand Allocation Appendices C, D and E (TBD).

The principles file is a working draft: only §11 binds; the rest is a way of reasoning. Use all of it to reason, and treat the gate tests, primitives, constraints and settled questions as the tests the idea must pass, because the OS files implement them. A finding that rests only on the reasoning sections takes one step lower confidence and says so.

## Language lock

From principles §10: CSP, never partner; connections, never a CSP's customers; CSP payout, never commission; no levels, ranks or grades for CSPs. State and entity names exactly as each OS file spells them. §11 also says never to cite the file or its codes to whoever asked: keep principles citations in the Evidence column only.

## Known problems

Name one under `## Problems found in the sources` only when a verdict depends on it; otherwise it may go under `## Notes for the OS owner` if this idea is the first to meet it.
- Every OS file is "Locked + Amendments Merged" and still carries 3 to 15 `[FOR HUMAN REVIEW]` items and inline `PENDING` marks.
- The OS files are named v2, v3, v4, but cite each other by older versions. The SPR sections name older OS versions too (for example "§1 Quality OS v1.12").
- Quality OS parameters P01–P18 are "almost entirely undefined placeholders"; about 24 new keys wait on SPR v1.22.
- No CSP OS covers install task execution (the technician's work at the customer's home). For such a part, `capability`, `rules` and `states` report `not relevant: no CSP OS covers install execution`, and the part is judged on the principles file and `domain`, at medium confidence. The same holds for a part governed only by an SPR row outside the 13 OS files (Request Handling, incident management): `#who-owns-what`.
- No CSP OS file names its owner. The owner of every CSP OS is in `shared/os-owners.md` (`prd-os-review-core`).
- `Customer_Access_Entitlement_OS_v2.md` overlaps the customer side's Continuity OS on the customer entitlement. If a verdict depends on which owns the fact, give `CANNOT DETERMINE`, Who answers `OS owner`, and write an `os-side` finding if `Side:` lacks the customer side.
