# Reading code for the checks

How to re-derive, from code yourself, what X0, V05, V06, V07, V12, V14, V15, V16 and V17 need. Code is evidence about the PRD, never the subject: you never judge the code's design. Every claim cites `repo@SHA:path:line` at code that runs, not a comment, README or API description (`standards/evidence.md`).

## Order

1. Start from the code facts' `## Repos` and `## Facts` only. Read each repo at the SHA the code facts give, so run `a` and run `b` read the same code. A repo the code facts do not list: read its current head and record the SHA. If a repo's head has moved on a path the change touches, say so in `## In short`.
2. Find where each changed behaviour lives today (below).
3. Write your own lists of callers, consumers, states and old versions.
4. Only then open the code facts' callers and searches, and the PRD's surfaces. Compare. A caller you found that the code facts miss is a gap in the PRD only if the PRD also states no outcome for it (V16).

Reading the Guide's lists first makes you check its work instead of the code, and its misses become yours.

## Where it lives today

- Search with the exact words from `Wiom-System-Terminology.md`, then with the names the code uses.
- Read both sides of each flow: caller and called, customer app and CSP app.
- Record each search: query, repo, hits, and how you classed each hit (affected, or not affected and why).

## Callers and consumers (V16, X0 bar 4)

On a change request, an unlisted caller fails bar item 4 (`prd-standard.md#which-check-owns-a-gap`).

For each place the change touches, search every code repo you can read for. Code only: never OS specs (`customers-os:os-specs/` and `proposals/`, or `csp-os-yaml:os/`); `csp-os-yaml`'s service code (for example `services/`) is code and in scope, because gateway and wallet code live there; other documents only through the reading list (`contract#reading`):
- callers of the function, endpoint or job;
- readers and writers of the record, field or table;
- readers of each config key, since one key is often read by several services;
- consumers of each event, including analytics events, metrics, dashboards and reports;
- partner app, CSP app, web, router firmware, billing, ISP and other outside partners, and support tools.

`HANDOFFS.md` and `SHARED-RECORDS.md` are hints. Confirm each in code. A hint the code contradicts goes in your evidence, not in a finding.

Two quiet cases to look for: a figure users already see that changes meaning, period or source; and a code path that skips a step the PRD says "always" happens.

Say in the `checks` evidence that effects through data copies or manual steps may be missed by a code search.

## Old app and firmware versions (V15, V16, X0 bar 4)

- From code: the minimum supported version and any force-update rule.
- From data: version spread over the last 30 days, with share per version. If the data tools are down, write `not checked: <tool> unavailable` and use the minimum supported version.
- For each changed behaviour a client sees, decide what an old version does after the change: ignores a new field, breaks on a changed value, shows stale copy.

## States and timers (V14)

- Find where each state is defined (an enum, a status column, a constant) and every place that sets it. Those setters are the triggers.
- For a timer, find what starts it, what stops it and what runs when it expires.
- Match each state name in the PRD to one state in code. A PRD name that could map to two code states is a V07 gap.

<a id="terms"></a>
## Terms that map to two things (V05, V07)

For each term the PRD defines by behaviour ("install under way", "active customer"), or as "existing", "as today" or "unchanged":
1. Find the guard: the function, enum or query that decides it.
2. Search for every caller of that guard, and for other code that decides the same thing without it (grep the term's key words, the states it names, and the records it reads). Include jobs and schedulers that apply it.
3. List each place in Evidence with `repo@SHA:path:line`. Do not stop at the first enum: in C1 a lifecycle state and a refund-service check both decided "install under way", and differed.
Two places that can disagree mean the term has two readings.

## Edge cases (V15)

Decide from code whether each case on the standard's list can happen:
- a network call can time out or fail; look for its timeout and error handling;
- a rerun after a partial failure: what was already sent or written, and does a guard block or repeat it;
- the same action twice: is there a guard on the key, or can a button fire twice;
- two actions at once: shared records written without a lock;
- offline: what the screen shows with nothing saved, and with saved data;
- one person in two roles: can one user hold both in code, and what do they get;
- each outside service and data source, at each point it is read.

A case that cannot happen needs the line that proves it (J7). Unsure: treat it as possible and say so (`standards/severity.md#tb6`).

## Today's behaviour (V06, V12, V17)

- A destination a user action opens must exist today, or the PRD must create it.
- An AC that claims today's behaviour must match the code.
- Existing records the change touches: find the table and what writes it, so V17 can test the PRD's `## Existing records on day one`.

## Simpler option (X0)

Search code and config for something that already does what the change asks: a config value, a flag, an existing feature, or a bug whose fix would move the measure. Name it with its location, or write what you searched and that you found none.
