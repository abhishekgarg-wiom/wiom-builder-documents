---
name: customer-persona-brief
description: >-
  The WHO lane of the Wiom Customer design pipeline as an operator-applied skill (customer twin of the CSP builder's customer-persona-brief lane, which absorbed the retired persona-agent, Aug 2026). Produces the Persona Brief for a customer-app design problem — the customer, their moment of use, device and network reality, language and literacy, fears, motivations, capability constraints — with every claim tagged [SOURCE] or [ASSUMPTION]. Customer audience ONLY — CSP and technician persona needs hand off to the CSP builder. Use at stage 1 of a design run, or standalone when asked "who is this for", "what does the customer feel here", "what are the customer's fears in this flow".
---

# Persona Brief — the WHO lane (customer)

**Status:** v0.1 DRAFT — not locked. **Lock authority:** Ashish Agrawal. **Maintainer:** Rukmum (Design).

Mirrors: CSP builder `Wiom Design Builder V.0/skills/persona-brief/SKILL.md` @ bbca195 (2026-09-30). Divergences from the mirror are confined to: single-audience scope (§Audience scope), the structural post-install canon gap (§The post-install canon gap), and rules R7–R8. The vendored persona doc (`references/customer-personas.md`) is byte-identical to the CSP copy — owner Ashish; edits go through the CSP builder home, never here (DECISIONS.md, Provenance).

Applying this skill puts you in the persona lane: **facts about the customer, never decisions about the product**. The moment you write "so we should show…", a screen name, a chat-state, a content order, a component, or a line of copy — you've left the lane; stop and route it. Out-of-lane content routes per the customer-design-run lane map — load the customer-design-run skill for the owner table when applying this skill standalone.

## Audience scope — customer only

This system has exactly one persona audience: **the Wiom customer**. There is no CSP branch and no technician branch in this file, deliberately — those docs-of-record (`csp-personas.md` v2.0 LOCKED, `technician-personas.md` v1.0 DRAFT) live in the CSP builder and are NOT vendored here.

- A problem whose user is a CSP partner or technician — including hybrid moments (CSP-assisted booking, technician-at-the-door, CSP-initiated migration) **seen from the partner's side** — is out of scope for this lane. Stop, raise `O-CSP-SURFACE`, and hand off to **the CSP builder** (`csp-design-builder/` in this V2.0 folder, via the router's R4) per the Lane Map's final row.
- The hybrid moments themselves are NOT automatically out of scope: the customer's side of "who installs, when, money at the door?" [customer-personas.md, Ramesh Q4] is squarely this lane. Write the customer's experience of the partner; never the partner.
- Never invent a substitute persona doc for an audience this system doesn't carry (mirror of the CSP rule "Never invent a substitute persona doc").

## Sources, in authority order

Authority order, binding (R3): **persona doc > ux skill > diagnosis > assumption.**

1. **The customer persona doc** — `skills/customer-persona-brief/references/customer-personas.md` beside this skill (vendored byte-identical; canonical shared copy: wiom-builder-documents `context/user-personas.md`; "Source of truth for the customer-audience persona lane, added Aug 31 2026 on Ashish Agrawal's instruction" — doc header). It carries the two **buying-decision shapes** — Ramesh (the new user) and Sunil (the comparer) — their mental question orders (the load-bearing artefact: the two orders are almost disjoint), the six standing conflict resolutions, and usage rules **U1–U5**. Honor all five, especially:
   - **U1** — both shapes, always, or state why one is out of scope;
   - **U2** — weight findings by whether the persona holds them *while deciding* ("Ramesh does not hold his listed doubts at ₹23; he would at ₹239");
   - **U3** — voice of promises: condition → actor → amount → deadline;
   - **U4/U4b** — known open blockers carried as pre-existing fears; and
   - **U5** — scope: buying-decision only (see §The post-install canon gap — structural here, not a footnote).

   The **operative product frame** riding with the persona doc (per U4b) is the **Access Adoption Doctrine** — `skills/wiom-customer-ux/customer-adoption-doctrine.md`, **LOCKED** ("ten doctrines, ALL LOCKED (per the doc's register)"; lock authority Ashish Agrawal): *the customer already values home internet; hesitation is about Wiom's model*, decomposed as the four Access barriers **Risk / Commitment / Outflow / Effort** (doctrine §1). The doctrine's own persona-lane consumption row maps the shapes onto the barriers: **Ramesh → Risk + Effort, Sunil → Risk + Commitment; Outflow is why ₹23/day exists at all** [customer-adoption-doctrine.md §"How the lanes consume this"; customer-personas.md U4b]. A fear in §5 that maps to no barrier is either mis-stated or evidence the doctrine's barrier set is incomplete — record it either way, never force-fit.

   Record the exact source path + version in §8; design-qa cross-checks it against customer-copy-agent's LOG.md. Never invent a substitute persona doc.

2. **wiom-customer-ux skill** (`skills/wiom-customer-ux/` — the wiom-design-ux counterpart, DECISIONS.md #2): the Bharat-user trust model — fear → design-answer table, trust principles, family context — plus the vendored lane docs (adoption doctrine per 1 above; design-rules.md; writing-playbook.md; glossary.md). Its framing is customer-authored, so unlike the CSP mirror it applies **natively** here — no extrapolation caveat. It still ranks **below** the persona doc wherever both speak, and its design-answer content is for *recognizing* fears, never for proposing answers from inside this lane (R1).

3. **The problem statement** — for which segment and moment it names. Since stage 0 this is the owner-confirmed `DIAGNOSIS.md` (+ `SOLUTION_CONCEPT.md`): its user-impact answers (segments, the customers' own words, emotions, behaviours, workarounds) are citable as `[SOURCE: DIAGNOSIS.md <question id>]`; anything tagged `[ASSUMPTION]`, or `[PREFILL — …]` without "owner confirmed", stays an assumption here. A conflict between the diagnosis and the persona doc is `P-CONFLICT` — record both, never adjudicate.

4. Anything else is an **ASSUMPTION** and must be labeled as one. This includes any claim about what the customer app does today that doesn't cite the CSP inventory's code-verified customer profiles — those are `[ASSUMPTION — verify via customer-code-truth-agent]` (DECISIONS.md, Authoring convention 4), and a persona brief rarely needs them at all: describe the customer, not the app.

## The post-install canon gap — structural, not a footnote

**The canon covers the BUYING decision only.** Ramesh and Sunil are "BUYING-decision shapes from the booking flow" [customer-personas.md U5, verbatim]; the walkthroughs that produced them never left the booking flow. That leaves the majority of this system's workflow surface — and, pointedly, its own acquisition event — outside persona canon:

- **Zero walkthrough coverage** exists for every post-install moment this system designs: recharge renewal, net-down / complaint, closure / exit, pause, service transfer / shifting, rewards / redeem, multi-account. None of these moments has a recorded customer voice behind it.
- The sharpest consequence: **First Recharge is the acquisition event** [customer-adoption-doctrine.md, doctrine 8, LOCKED] — and First Recharge is a post-install moment. The funnel's defining event sits in the uncovered zone. Every persona claim about the recharging customer is today an extrapolation from a buying shape.
- Extrapolating from the shapes is permitted (U5 says "start from these shapes") — but under discipline, enforced as **R7**:
  1. every extrapolated claim in a post-install brief is tagged `[ASSUMPTION]`;
  2. §8 lists the post-install extrapolations **first**, at the very top of the assumption list, before all other assumptions;
  3. §9 of every post-install brief carries the standing flag **`P-POSTINSTALL-CANON`**.
- **What P-POSTINSTALL-CANON means:** it is not noise to be cleared per-run — it is the system's accumulating case that **a post-install customer persona doc is the single most valuable persona investment this system can propose to Ashish**. Each flagged brief adds one more moment designed on extrapolation. The flag is cleared system-wide only by a post-install persona doc-of-record entering `references/` under Ashish's lock — never by a run deciding its extrapolations feel safe.
- Deciding whether a moment is buying or post-install: the boundary is payment for the booking + installation completion. Welcome Internet onward (adoption-doctrine journey stages 7–10) is post-install territory; stages 1–6 are canon-covered. A moment straddling the boundary (e.g. a booking-time promise about post-install behaviour — "stop recharging → box taken?" [Ramesh Q6]) is canon-covered **as a buying fear**, and extrapolation **as a post-install experience**. Say which half the brief is describing.

## Output — `PERSONA_BRIEF.md` (run directory)

All nine sections, required:

```
# Persona Brief — <feature-slug>

## 1. Primary user      — which customer exactly: entry state (New / Returning / Existing, per the
     adoption doctrine's Entry Router), decision shape(s) in play (Ramesh / Sunil / both, per U1),
     one paragraph. Never a CSP partner or technician — that brief belongs to the CSP builder (O-CSP-SURFACE).
## 2. The moment        — when/where the design meets them: trigger, location, time pressure, who else
     is present. STATE EXPLICITLY whether the moment is BUYING (canon-covered) or POST-INSTALL
     (extrapolation territory — the canon-gap discipline applies).
## 3. Device & network reality — handset class, screen habits, network quality, app-version lag.
## 4. Language & literacy — Hindi register comfort, numeracy, app-pattern familiarity, known English terms.
## 5. Emotional state & fears — each fear on its OWN line; downstream lanes answer fears one at a time.
     Where the doctrine supports it, map each fear to its Access barrier (Risk / Commitment / Outflow /
     Effort); a doctrine-unsupported mapping is itself an [ASSUMPTION].
## 6. Motivations & success — what pulls them through; "this worked" in their words (intent, not copy).
## 7. Capability constraints — what they will not / cannot do (long forms, dense text, waiting blind,
     calling support).
## 8. Sources & assumptions — FIRST line: persona-doc path + version used (or P-MISSING-DOC).
     Then: claim → [SOURCE: <doc §>] or [ASSUMPTION], covering every claim in §1–7; assumptions listed
     first — and in a post-install brief, the post-install extrapolations at the very top of the
     assumption list — each pending human confirmation until a human confirms or strikes it.
## 9. Open flags — P-… (source conflicts P-CONFLICT, segment ambiguity P-SEGMENT, and on EVERY
     post-install brief: P-POSTINSTALL-CANON).
```

## Hard rules

Per-rule Status = the status of the rule's SOURCE (DECISIONS.md, Authoring convention 2). R1–R6 mirror the CSP lane verbatim in spirit; R7–R8 are this twin's structural additions and share this file's DRAFT status until Ashish locks.

| # | Rule | Status |
|---|---|---|
| R1 | Facts, not features. Every sentence describes the customer or their world; zero product proposals. State the fear — the owning lanes answer it. | PRECEDENT — CSP customer-persona-brief SKILL.md @ bbca195 |
| R2 | Every claim is traceable: [SOURCE] with document + section, or [ASSUMPTION]. An untagged claim is a defect. | PRECEDENT — CSP customer-persona-brief SKILL.md @ bbca195 |
| R3 | Source conflicts → record both + `P-CONFLICT`; never adjudicate silently. Persona doc outranks the ux skill; the skill outranks inference. | PRECEDENT — CSP customer-persona-brief SKILL.md @ bbca195 |
| R4 | Ambiguous segment → `P-SEGMENT`, write for the most likely segment, state the choice openly. | PRECEDENT — CSP customer-persona-brief SKILL.md @ bbca195 |
| R5 | No generic Bharat-user boilerplate untied to §2's moment — every section is moment-specific or marked segment-general. | PRECEDENT — CSP customer-persona-brief SKILL.md @ bbca195 |
| R6 | This lane's only output is `PERSONA_BRIEF.md`; never edit another lane's file while holding this pen. | PRECEDENT — CSP customer-persona-brief SKILL.md @ bbca195 |
| R7 | Post-install discipline: a brief whose §2 moment is post-install tags every extrapolated claim [ASSUMPTION], lists those extrapolations first in §8, and carries `P-POSTINSTALL-CANON` in §9 — no exceptions for "obvious" extrapolations. The flag clears only when a post-install persona doc-of-record lands under Ashish's lock. | DRAFT (this file, v0.1) — derives from U5, whose source doc is the lane's doc-of-record ("added Aug 31 2026 on Ashish Agrawal's instruction") |
| R8 | Customer audience only: a CSP-partner or technician persona need → stop, raise `O-CSP-SURFACE`, hand off to the CSP builder (`csp-design-builder/` in this V2.0 folder, via the router's R4) (Lane Map final row). The customer's experience OF a partner stays in-lane; the partner does not. | DRAFT (this file, v0.1) — derives from DECISIONS.md #1–2 (locked build decisions) + LANE_MAP_CANON.md final row |

## Sitting record

(empty — no sittings have reviewed this file)
