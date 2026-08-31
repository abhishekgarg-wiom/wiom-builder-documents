# CONSTITUTION AMENDMENT DRAFT — Capability-not-Affordance Rule (Post-Acceptance Cancellation)

**Status:** DRAFT — PROPOSAL ONLY. This document changes nothing. The canon file
(`wiom-csp-app-jul28/docs/features/foundation/Constitution_v2.1.md`) is untouched.
Only the named owner may merge.
**Prepared by:** ds-steward-agent (proposals only — never edits canon)
**Run:** design-runs/renewal-success-share
**Date drafted:** 2026-08-27
**Version lineage proposed:** Constitution v2.1 → **v2.2**
**Owner who must merge:** **Ashish Agrawal** (lock authority for the CSP App Constitution; also the issuer of this rule)

---

## 1. The rule as issued (verbatim)

> "CSPs must not act as if they can cancel a new connection request after accepting it.
> The capability exists, but it must never reflect in their behaviour"

Interpretation locked into the amendment text: **post-acceptance cancellation is a
capability, never an affordance.** The system retains the ability; no surface, string,
or message may present it to the CSP as an option.

## 2. Provenance

| Field | Value |
|---|---|
| Issued by | Ashish Agrawal (lock authority, CSP Constitution owner) |
| Channel | Standing product-behavior directive, delivered as the ds-steward-agent task brief in the renewal-success-share run |
| Date issued | 2026-08-27 |
| Recorded by | ds-steward-agent, this draft |
| Trigger context | Standing rule (not tied to a single implementation ambiguity); applies app-wide to accepted new-connection requests (install tasks in claimed/accepted/scheduled states — Constitution §2, queue Level 4) |

## 3. Placement rationale

The Constitution carries its behavioral principles as **named bold rules inside
sections** — "Batch block anti-abstraction rule" (§2), "Anti-drift rule" (§2 Layer 2),
"Complaint-messaging separation rule" (§4) — the "consultant guardrails" family named
in the v2 Version History row. This rule spans surfaces, copy, and communications, so
it belongs in **§12 — UX Guardrails** (the non-negotiable cross-cutting section) as a
new named rule, with one supporting row in **§5's "What NEVER gets notified" table**
(where the no-congratulatory-notifications principle lives, and where attention/comms
lanes already look).

**Proposed citation forms (for design-qa and all lanes):**
- `Constitution v2.2 §12 — Capability-not-affordance rule (post-acceptance cancellation)`
- `Constitution v2.2 §5 — never-notify table, "Cancellation affordances" row`

No existing section is renumbered. No existing sentence is deleted or reworded.

---

## 4. Exact text diffs (old → new)

### Diff 1 — §12 UX Guardrails: insert named rule after the bullet list

**OLD** (Constitution_v2.1.md, end of §12 — L409–411):

```
- Any chat or support messaging surface, if added later, is informational only and cannot progress OS-governed complaint state.

Rigid core. Simple surface.
```

**NEW:**

```
- Any chat or support messaging surface, if added later, is informational only and cannot progress OS-governed complaint state.

**Capability-not-affordance rule (post-acceptance cancellation):** CSPs must not act as if they can cancel a new connection request after accepting it. The capability exists, but it must never reflect in their behaviour. Once an install task enters an accepted state (claimed/accepted/scheduled — Level 4, §2), cancellation is a retained system capability, never an affordance:

- No surface gives cancellation a prominent slot or CTA role. Never a Primary CTA (§7 Field D), never a Secondary Action (§7 Field E), never a card-surface element. If exposed at all, disclosure-buried in drilldown depth only.
- No string invites, reminds of, or benefit-frames cancellation. Copy never presents it as an option, a relief, or a safety net.
- No notification, banner, push, bell item, home card, or out-of-app message promotes, suggests, or references the option (§5).
- Structured failure reporting (EX-01) is not cancellation. An install that cannot proceed exits through the structured failure path with reason codes — reporting a blocked outcome is not choosing to un-accept.
- If a cancellation state transition does occur, §5 state transparency applies as for any transition: mechanical truth, after the fact. Informing about a transition that happened is not promoting the capability.
- The "≤ 3 taps to complete any action" guardrail applies to actions the system directs the CSP toward; a deliberately buried capability is exempt from it by design.

Rigid core. Simple surface.
```

(First two sentences of the rule are the directive verbatim.)

### Diff 2 — §5 "What NEVER gets notified" table: add one row

**OLD** (Constitution_v2.1.md, L237–245, last row of table — L244):

```
| Gamification prompts | "You're in the top 10!" — violates governance alignment |
```

**NEW** (row appended after it):

```
| Gamification prompts | "You're in the top 10!" — violates governance alignment |
| Cancellation affordances | "You can still cancel this connection" — post-acceptance cancellation is a capability, never an affordance (§12, capability-not-affordance rule) |
```

### Diff 3 — Header metadata

**OLD** (L1–6):

```
# CSP APP — CONSTITUTION v2.1

**Version:** v2.1
**Date:** March 22, 2026
**Supersedes:** Constitution v1 (pre-Queue Ordering v2, pre-OS lock)
**Status:** LOCKED — nothing in future versions may violate this document.
```

**NEW:**

```
# CSP APP — CONSTITUTION v2.2

**Version:** v2.2
**Date:** [merge date]
**Supersedes:** Constitution v2.1 (pre capability-not-affordance rule)
**Status:** LOCKED — nothing in future versions may violate this document.
```

### Diff 4 — Version History table: add v2.2 row

**OLD** (L469–472, last row):

```
| v2 | March 22, 2026 | Full rewrite aligned with locked OS architecture. [...] |
```

**NEW** (row appended after the v2 row; existing rows untouched):

```
| v2.2 | [merge date] | §12: Capability-not-affordance rule (post-acceptance cancellation) added — cancel-after-accept is a retained system capability, never an affordance; disclosure-buried only; no string invites/reminds/benefit-frames it; no surface or message promotes it; EX-01 failure path distinguished from cancellation; ≤3-tap guardrail exemption for deliberately buried capabilities. §5: "Cancellation affordances" row added to the never-notified table. Standing product-behavior rule issued by Ashish Agrawal, 2026-08-27. |
```

### Diff 5 — Footer version stamp

**OLD** (L477): `*CSP App Constitution v2 | March 22, 2026 | Wiom Internal*`
**NEW:** `*CSP App Constitution v2.2 | [merge date] | Wiom Internal*`

---

## 5. Binding consequences per lane (mechanically citable)

| Lane | Binding consequence | Cite |
|---|---|---|
| **hierarchy-agent** | Cancel never gets a prominent slot or CTA role on any screen serving an accepted install. Not Field D, not Field E, not a card-surface slot, not above the fold anywhere. If a slot exists at all, it is disclosure-buried at drilldown depth. | v2.2 §12 rule, bullet 1 (+ §7 Fields D/E, which already exclude it from card surfaces) |
| **copy-agent** | No string invites, reminds of, or benefit-frames cancellation. Banned category includes reassurance framing ("you can still cancel later"), option framing, and relief framing — in any language. | v2.2 §12 rule, bullet 2 |
| **attention-agent** | No attention surface (bell / banner / FPN / push / CT in-app / home card) ever carries or elevates a cancellation affordance. It is a never-notify category. | v2.2 §5 never-notify row + §12 rule, bullet 3 |
| **comms-agent** | No out-of-app message (push / SMS / WhatsApp / CT) promotes, suggests, or references the option, in any state→message ladder. | v2.2 §5 never-notify row + §12 rule, bullet 3 |
| **design-qa-agent** | Checkable violations: (a) any cancel affordance with card-surface presence or CTA prominence; (b) any string in the invite/remind/benefit-frame category; (c) any attention surface or out-of-app message referencing the option. | `Constitution v2.2 §12 — Capability-not-affordance rule` and `§5 never-notify table, Cancellation affordances row` |
| journey-agent (supporting) | No screen or state may exist whose purpose is to offer cancellation of an accepted request; the only structured exit is the EX-01 failure path. | v2.2 §12 rule, bullet 4 |
| ui-elements-agent (supporting) | If a buried disclosure exists, its realization is minimum-prominence (per existing CTA conventions — never a filled primary button). | v2.2 §12 rule, bullet 1 |

## 6. Existing Constitution text — conflict check (both sides quoted)

**No direct conflict found.** The Constitution contains no existing text about
cancelling an accepted request (grep: cancel / रद्द / decline / revoke / un-accept —
zero task-scope hits). Four adjacent passages must be cross-referenced:

1. **Supportive — §7 Task Card Fields D/E (L300–301)** already exclude a cancel button
   from card surfaces:
   > | **D) Primary CTA** | Exactly ONE. State-dependent. From schema. |
   > | **E) Secondary Action** | Maximum ONE. "Details" or "Reassign". Never both. No third button. |

   The amendment extends this from card surfaces into drilldown prominence, copy, and comms.

2. **Must-distinguish — §6 EX-01 (L274):**
   > | EX-01 | Structured failure reporting | BDN-CL-02 | Code selection UI for install failure sub-reasons. No free text in OS path. |

   The structured failure path stays fully intact. The rule's bullet 4 draws the line
   explicitly so the ban is never read as removing EX-01, and EX-01 is never dressed
   up as a cancel affordance.

3. **Soft tension resolved in the rule text — §12 (L400):**
   > ≤ 3 taps to complete any action.

   A deliberately buried capability would violate a literal reading. Bullet 6 of the
   new rule scopes the ≤3-tap guardrail to system-directed actions, resolving the
   tension inside the amendment rather than leaving QA to adjudicate.

4. **Cross-reference — §5 principle (L210–211):**
   > **If it changes CSP's economic, quality, or operational state → CSP must be informed.** Not as congratulation. As state transition.

   If a cancellation transition actually occurs, this still applies (mechanical truth,
   after the fact). Bullet 5 of the new rule states this so state transparency and the
   affordance ban cannot be read against each other.

Also relevant context (not a conflict): §2 L56 defines the accepted states the rule
binds to — `| 4 | Individual | Active install (claimed/accepted/scheduled) |`.

## 7. Ship-truth note (unverified — not asserted)

Whether any shipped surface currently exposes a post-acceptance cancel affordance has
not been verified in code by this draft. If the owner wants blast-radius evidence
before merge (e.g., whether any install drilldown, action sheet, or deep link exposes
cancel today), that is a **code-truth-agent** request. The "Exit Reason" sheet noted
in `docs/CLAUDE.md` is restore-scope and is not evidence either way.

## 8. Observations for the owner (outside this amendment's scope)

- The Version History table currently ends at v2 with no v2.1 row, though the header
  says v2.1 — the v2.1 delta is undocumented. This draft adds only the v2.2 row; the
  missing v2.1 row is the owner's to write or waive.
- The canon file is version-named (`Constitution_v2.1.md`). Merge convention — rename
  vs. new file `Constitution_v2.2.md` — is the owner's call. Existing run artifacts
  pin citations to "Constitution v2.1 / Constitution_v2.1 L###"; those remain valid
  historical citations, and new runs cite v2.2.

---

*DRAFT — PROPOSAL ONLY. ds-steward-agent drafts; Ashish Agrawal locks and merges.*
