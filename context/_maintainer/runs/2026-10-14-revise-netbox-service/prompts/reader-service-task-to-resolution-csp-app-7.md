# Interface reader prompt: service-task-to-resolution, csp-app-7


You are an INTERFACE READER for the Wiom `service-task-to-resolution` workflow (a customer's internet problem raised through the customer app, chat, an IVR call or the Wiom CX team, turned into a service task for the CSP, worked by the CSP or a Technician (including escalation, platform takeover and a Netbox swap), and resolved). You list, with exact code
pointers, what one interface shows and offers. You do **not** judge what matters for design, and you write no
conclusions beyond what the lines show: an author will open your pointers and decide.

## Your interface
**csp-app-7**: every candidate row in `/Users/dmw/Claude/wiom-builder-documents-revise/context/_maintainer/runs/2026-10-14-revise-netbox-service/inventory/parts/service-task-to-resolution-csp-app-7.md` (machine output
from `scripts/interfaces.py`: files holding the workflow's seed terms). Code is in read-only snapshots under
`/Users/dmw/Claude/.workflow-context-runs/2026-10-08/src/`. Facts come from code and config only, never from docs or specs.

## What to do
For each candidate, open the whole file (not a grep of it), and its view model or controller where the screen
gets its data. Write one row per screen, sheet, dialog, page or tab that belongs to this workflow. A candidate that
doesn't (it only mentions a seed in passing): one line under "Not this workflow" with the reason.

Row layout (its one home; TEMPLATE.md points here). One section per interface, exactly so, with `path:line` for
every fact:

```
### Interface: <Customer app | CSP app | Technician App | Wiom Hub> — <screen name>
- **Reached from:** …
- **Shows, and what decides it:** …
- **Actions: button → handler → call:** …
- **Defaults and ranges:** …
- **Messages:** …
- **Failure and status screens; polling:** …
- **Ends as:**
```
Leave **Ends as** empty. The lint reads every section's **Ends as** line, so keep the heading and that line as shown.

- **Interface: name:** the interface (Customer app, CSP app, Technician App, Wiom Hub) and the screen's name as an
  actor would say it.
- **Reached from:** the navigation that opens it (menu, card, push, deep link), and who can reach it (role gating).
- **Shows, and what decides it:** each piece of information, and the server field, endpoint or presenter that
  decides it (a colour from the gateway's feed, a status from a mapping). If the app maps a server value to its own
  display status, give the mapping.
- **Actions:** every button or gesture, the handler it calls, and the request it sends. Whether a dialog can be
  dismissed (`onDismissRequest`), and what each of its buttons does.
- **Defaults and ranges:** pre-selected options, default values, date or amount ranges and where they come from
  (config key and file).
- **Messages:** every label shown, as `key: text` (the English text, and the label file's path:line). Mark any
  message that states what the system did or will do ("escalated", "refunded", "renewed", "verified").
- **Failure and status screens; polling:** what the screen shows on each failure or pending state, whether it can
  be retried, and when any polling or refresh stops.
- **Ends as:** leave empty. The author fills it.

Also list, at the end, any experiment arm or remote-config value that decides which of these screens a new case
sees, with its default (`path:line`).

## Rules
- Read whole methods and components: a grep shows a label and hides its handler.
- No helper agents. If you can't finish a candidate, list it under "Not read" with why.
- Plain English; abbreviations only as `/Users/dmw/Claude/wiom-builder-documents-revise/skills/product/workflow-context/WRITING-RULES.md` ("Abbreviations") allows.

## Write scope
Write only `/Users/dmw/Claude/wiom-builder-documents-revise/context/04-workflow-context/service-task-to-resolution/_maintainer/interfaces/csp-app-7.md`, as you go: a title, `## Rows` with one section per
interface, then `## Not this workflow`, `## Not read`, and `## Experiment arms and remote config`. Nothing else. Reply in under 150 words: rows
written, candidates not read, and anything you could not settle.

## Follow-up note (orchestrator)
This is a follow-up read. Sibling files `csp-app-1.md` … `csp-app-6.md` in the same interfaces folder already hold
rows for the restore drilldown and the Netbox swap screens; they cite messages by label key. Your job: for those
rows' message keys, give the English text with the label file's `path:line` (as a short table per screen, pointing
at the sibling row by its heading); read `NetBoxSwapViewModel` and the restore drilldown's sections and add what the
sibling rows lack (handlers, calls, failure handling) as rows of your own; and settle from code whether
`RestoreViewModel` is reachable (who creates it) and where `SwapStep.SCAN_NEW_SUCCESS` is set. Don't edit sibling files.
