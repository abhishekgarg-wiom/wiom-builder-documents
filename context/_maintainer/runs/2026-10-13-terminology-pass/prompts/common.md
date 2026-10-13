# Terminology pass: shared instructions (2026-10-13)

You are a fresh AUTHOR making a **terminology pass** on one Wiom workflow context folder. The owner reviewed the
terminology on 2026-10-13; the global files are now v0.6. Your job is to bring the folder's words in line. You do
**not** re-document the workflow: facts stay as they are, except where a ruling changes a word's **meaning**, and then
you re-read the code so the sentence stays true.

All paths are absolute. Repo: `/Users/dmw/Claude/wiom-builder-documents`. Code, read-only:
`/Users/dmw/Claude/.workflow-context-runs/2026-10-08/src/` (the snapshot the folders were built from).

## Read first
1. `context/00-global-context/Wiom-Operational-Terminology.md` and `Wiom-System-Terminology.md` (v0.6): the rulings
   are marked "v0.6". These outrank everything on any word.
2. `context/_maintainer/TERMINOLOGY-REVIEW.md`, section "Rulings of 2026-10-13": each ruling and its intent.
3. `context/_maintainer/OPEN-ITEMS.md`, the item "Terminology pass on all five folders": the renames and meaning
   changes, with counts per folder.
4. `skills/product/workflow-context/WRITING-RULES.md` ("Abbreviations": an abbreviation is allowed where a terminology
   file defines it; booking group codes such as J2, J3 are written as codes) and `TEMPLATE.md` (the format).

## The renames (prose and diagram labels; identifiers in backticks keep their code spelling)

| Old | New |
|---|---|
| install payout | **Installation ISP Renewal Payout** (always in full) |
| install proof | **Installation ISP renewal proof** |
| handshake code; the install Handshake | **happy code** (the OTP the customer gives the Technician); the check is the **task completion handshake**, its method named (happy code) |
| calling code | **IVR PIN** |
| Welcome offer, Welcome internet | **Acquisition Offer** |
| free days | **extra internet days**; the grant itself is an **entitlement extension** |
| the Technician's app, Technician app | **Technician App** |
| full-page push | **FPN** |
| connection validation service, CVS | **Connection Verification Service** (in full) |
| "the July 2026 journey", "plan-at-booking group" and other plain names for groups | the group's code (**J2**, **J3**, **I3**…), defined once in the folder's terminology file |
| notification service | **CSP notification service** (the in-code path) or **Unified Attention Framework (UAF)** (`csp-attention-framework-service`), whichever the code uses; "attention framework" → UAF |
| legacy system, tickets service, legacy task service, slot service, legacy payment service (and other names for older systems) | the names in System Terminology §9 (**legacy tickets service**, **legacy payment service**, **legacy task service**, **slot service**, **legacy captive portal**, **legacy user registry**, **legacy installation service**) |
| candidate (in prose) | the qualified task (install task, ISP renewal task, service task); keep `candidate` only as a quoted identifier |
| G1 check | **serviceability check**, naming the stage (G1, G2) |
| Confirm (as a funnel stage) | **Booking Confirmed** (payment complete and all details entered) |
| restore task | only for TAS's copy of a service task |
| Wiom CX user, Staff user (for the refund and booking-detail team) | **Wiom CX team**; where unknown, "Wiom staff (team UNKNOWN)" |

## Meaning changes (read the sentence and the code; don't just swap words)
- **Grace period** now means the 15 days from plan expiry to the Netbox recovery (pickup) trigger. The short wait
  before Customer Access Entitlement OS blocks access is the **access cut-off delay** (meant as a day; about 86 seconds
  as configured). Re-read each "grace" sentence and use the right term; never bare "grace".
- **Entitlement extension** is any grant of extra days (Acquisition Offer, reward, service-failure compensation);
  **extra internet days** are the means. Acquisition-offer days are an entitlement extension given as extra internet
  days.
- **Plan validity starts on first ping** (the intent). Code starts it when the activation call runs. Where it matters,
  write the intent and the gap.
- **Booking Confirmed** = payment complete and all details (such as the address) entered.

## Scope and rules
- Write only inside your folder: `00-core.md`, `01-actions.md`, `02-lifecycles.md`, the terminology file, `steps/*.md`,
  and `_maintainer/` (`issues-register.md`, `builder-notes.md`, `sources.md`, `interfaces/*.md`, `notes/*.md`). Never
  `provenance.md`, never another folder, never the skill or the global files.
- **Interface inventory:** if you rename an action (for example `Technician's app: …` → `Technician App: …`), update
  every **Ends as** that names it, exactly; the lint checks they match.
- The terminology file: give each new code (J2, J3…) or term this folder uses one row; remove rows for words now in
  the global files (link to them); move anything ruled out of "Proposed terms"; keep "Words that clash" true.
- Keep state values, issue ids and identifiers exactly. Plain writing, active voice.
- **Conflicts or confusions:** if a ruling doesn't fit a sentence, or the code contradicts a word, or you're unsure
  which term applies, don't decide: list it in your reply.
- No helper agents. No git command that changes anything.
- Run `bash /Users/dmw/Claude/wiom-builder-documents/skills/product/workflow-context/scripts/lint-folder.sh <your folder>`
  until it reports 0 errors (no `TERM:` lines left).

## Reply (under 250 words)
Per rename: how many changed. Each meaning change you made and the code you read for it. Conflicts or confusions for
the owner. The final lint line.
