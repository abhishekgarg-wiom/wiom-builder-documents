
Pass 2: test round 1's grader's leads on the folder. 

Same rules and write scope as before (ONLY `00-core.md`, `01-actions.md`, `02-lifecycles.md`,
`BOOKING-TO-INSTALL-TERMINOLOGY.md`, `steps/*.md`, `_maintainer/issues-register.md`,
`_maintainer/builder-notes.md`, `_maintainer/sources.md` in `/Users/dmw/Claude/wiom-builder-documents/context/02-workflow-context/booking-to-install`; nothing else anywhere). Code
comes only from `/Users/dmw/Claude/.workflow-context-runs/2026-10-08/src`; never run git against a developer's repo.

For each lead: read the cited code yourself (and the code around it) and decide whether the folder is wrong or
missing a fact that changes a design. Fix only what the code supports, in your own words, in the fact's one home
(and its diagram), and in the register if it is a defect. Where another file restates the fact, replace the copy
with a link. Reject a lead the code doesn't support, and say why. Never
cut a design fact. Run the lint until it reports 0 errors.

Full leads: `/Users/dmw/Claude/wiom-builder-documents/context/_maintainer/runs/2026-10-08-three-workflows/rounds/booking-to-install/r1-grade.md`.
Summary of the critical and major leads:
Round 1 failed: 2 critical, 3 major, 6 minor. Every critical and major lead is about what an app shows or offers; the server lifecycles held up.
1. CRITICAL (P1-1): the legacy date page offers only dates from the CSP's proposed date up to tomorrow (planning days 0 + buffer 1, no deployment override), so a "tomorrow" proposal shows one tile. The folder treats "choose another date" as a free choice and never names the lever.
2. CRITICAL (P2-1): red on the CSP card means OVERDUE set by the CSP gateway once the slot day has ended with no badge timer fired (amber URGENT never turns red); the folder explains urgency only through the TAS badge, where nothing writes OVERDUE. Orchestrator confirmed the gateway promotes past-slot cards to overdue (`csp-gateway-service/.../feed/service/HomeFeedService.java:675-677`). A red card usually shows "Ticket will be removed in n days".
3. MAJOR (P2-2): the install detail screen the Admin sees is missing: state banner, an "Updates" timeline from TAS, the assignee's name with "Change" and a call button, no start button for non-assignees.
4. MAJOR (P2-3): the "Change" sheet opens with the Admin pre-selected and its button reads "Send to team"; tapping without choosing assigns the install to the Admin.
5. MAJOR (P2-4): the no-arrival breach sends the customer the original confirmed date plus the Technician's name and number, not a "new promised date".

Reply with: per lead, fixed / rejected (with reason) / partly; word counts; the final lint line.


Also fix the 6 minor leads.

**Sweep for the same kind of miss (across all three folders, nearly every failing lead has been about what an app shows
or offers):** for every action row in `01-actions.md` (customer app, CSP app, Technician's app, Wiom Hub), open the
screen code and the label files (`app/src/main/assets/*labels*.json`, string resources) and check: every button's
handler and default selection; every outcome screen and badge, and where its value and colour come from (app,
gateway, or server); every message that promises something (a date, a call, "confirmed", "will be credited"): does the
server do it? Also the date pickers' ranges and other config levers that limit what an actor can choose. Record each
mismatch in the row's "Where that differs from the truth" column, levers in the steps' lever tables, and register
entries where it misleads an actor into a costly action.

Never run a git command that changes anything. Reply briefly (under 250 words): per lead fixed / rejected (why) /
partly; what the sweep found; register changes; the final lint line.