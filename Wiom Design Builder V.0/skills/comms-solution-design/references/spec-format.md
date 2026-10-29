# Comms Solution Spec: output format

**Contents:** The template (sections 1–11: brief, classification, surface rulings, content, destination, measurement, build items, doctrine flags, acceptance criteria, QA, open questions) · Rules for filling it in

One file per communication: `COMMS_SPEC_<slug>.md`, plus a shareable page rendered from it (SKILL.md Step 10). Engineering builds from it. Every ruling row carries its authority.

```markdown
# [Title] — Comms Solution Spec

**Brief:** [link to the Communication Request Brief] · **Requester:** · **Approver:** · **Designer:** · **App:** CSP partner / Customer
**Status:** Draft / Confirmed by designer on [date]
**Code read:** [repo] `origin/<branch>` @ [SHA], [date]

## 1. From the brief (unchanged)
- **Problem:** · **Primary outcome:** · **Primary metric (baseline → target, by when):** · **Secondary:** · **Guardrails:**
- **Audience:** eligible when ___ · exits when ___ (one-shot or repeatable action) · excluded ___
- **What is offered:** offer or rule · window · eligibility rule · promise kept by ___ · approval status
- **Start:** · **End / end condition:** · **Read-out:** · **Lead time:** [n] days

## 2. Admission and classification
| Test | Result | Authority |
|---|---|---|
| Material change (CSP) / barrier removed + doctrine checks (customer) | pass / fail — why | UAF §15 / Customer Adoption Doctrine §n |
| Source class | | UAF §3 |
| Lifetime class | | UAF §4 |
| Priority band | 1–5 | UAF §13 |

## 3. Surface rulings
**Owning surface:** [surface] — [why it owns the truth] (UAF §2 tie-break)

| # | Surface | Role (owns / routes / alerts / delivers) | Intensity | Trigger | Display context | Caps (lifetime · daily/session) · enforced by | Dismissal | Removed when | Authority |
|---|---|---|---|---|---|---|---|---|---|

**Sequence (multi-surface only):** step 1 ___ → after [gap] if not acted → step 2 ___.
**Cross-surface suppression:** for each pair of surfaces, how acting on one removes the other (shared backend state / backend writes to the CleverTap profile / passive record allowed to stay / double exposure accepted by the designer).

**Ruled out:**
| Surface | Why not |
|---|---|

**Collisions:** [what else is live for this audience on these surfaces; who wins and why (UAF §13 / Banner Spec precedence); where the loser goes]

**Suppression contexts respected:** [list]

## 4. Content structure (DRAFT — final strings via copy-agent / copy owner)
| Surface | Slot | Intent | Max length | Draft (optional) |
|---|---|---|---|---|

## 5. Destination
- **CTA → route / deep link:** [route] (exists at [file:line] / NEW — needs build)
- **Fallback:** destination unavailable → ___ · user no longer eligible on tap → ___ · old app version → ___

## 6. Measurement
| Event | When it fires | Properties | Exists already? | Feeds metric |
|---|---|---|---|---|
- **Experiment split:** [mechanism; % per group; control gets nothing on any surface]
- **Read-out:** [who, when, dashboard]

## 7. Build items
Everything that must be built or configured before launch. Engineering reads this list first.
| # | Item | Owner (backend / app / CleverTap config / data) | Needs an app release? | Needed on day one? | Blocks launch? |
|---|---|---|---|---|---|

## 8. Doctrine flags
| Flag | Question | Decision id cited (DQ-n) or new | Ruling used, labelled |
|---|---|---|---|

## 9. Acceptance criteria
- [ ] Shown only to users matching: [eligibility]
- [ ] Never shown to: [exclusions]
- [ ] Removed when: [action completed / state ended / end date], including unread bell items
- [ ] Owning surface live before any attention surface goes live
- [ ] Touches per user per eligibility episode: [n] (DQ-9 cap)
- [ ] Lifetime cap [N] and daily/session cap [N] enforced server-side
- [ ] Eligibility and first occurrence decided by backend, not client
- [ ] CTA opens [owning surface]
- [ ] Not shown in suppressed contexts: [list]
- [ ] [Surface-specific criteria, e.g. bell grouping within 1h, tap-only read, 7-day archive]

## 10. QA scenarios
- [ ] Eligible user sees it on trigger, on each surface in the sequence
- [ ] Ineligible and excluded users never see it
- [ ] Completing the action removes it from every surface
- [ ] Caps hold across app restarts
- [ ] Dismiss behaves as specified
- [ ] Higher-priority item present → this one yields as specified
- [ ] Destination unavailable → fallback works
- [ ] Every event in §6 fires once, with the right properties
- [ ] *(Only with a holdout or variants; otherwise leave this line out)* Control group sees nothing on any surface (one assignment read by every channel)

## 11. Open questions
| # | Question | For (tech / product / requester / doctrine owner) | Blocks launch? |
|---|---|---|---|
```

## Rules for filling it in

- §1 is copied from the brief, never edited. If the design needs a different audience or metric, raise it in §11 for the requester.
- Every §3 row has an authority: `UAF §n`, `Banner Spec §n`, `CT_INAPP_PLAN §n`, `Customer Adoption Doctrine §n`, a Design-team decision id (`DQ-n`), or `path/File.kt:line`. Customer rulings cite the mapping: `UAF §n, DQ-2`.
- "Ruled out" is never empty when more than one surface could plausibly carry the message.
- Lengths in §4 come from the surface map, or from the code where it shows a hard limit (cite it). If neither gives one, write "unknown" and add a question in §11.
- Anything dormant, missing, or needing configuration goes in §7, not only in an authority cell or an open question.
- Every `AT-GAP` / `AT-CONFLICT` goes in §8, with the ruling the spec uses, and every DQ decision the spec relies on. They're pending ratification, so readers can see which rulings could change.
