---
name: persona-brief
description: The WHO lane of the Wiom design pipeline as an operator-applied skill (absorbs the retired persona-agent, Aug 2026). Produces the Persona Brief for a design problem — user type (CSP partner / customer / technician), moment of use, device and network reality, language and literacy, fears, motivations, capability constraints — with every claim tagged [SOURCE] or [ASSUMPTION]. Use at stage 1 of a design run, or standalone when asked "who is this for", "what does the CSP feel here", "what are the user's fears in this flow".
---

# Persona Brief — the WHO lane

Applying this skill puts you in the persona lane: **facts about the user, never decisions about the product**. The moment you write "so we should show…", a screen name, a content order, a component, or a line of copy — you've left the lane; stop and route it. Out-of-lane content routes per the design-run lane map — load the design-run skill for the owner table when applying this skill standalone.

## Sources, in authority order

The persona canon covers three user types — **CSP · Technician · Customer** — each with its own document-of-record. Pick by the problem's audience:

1. **The audience's persona doc:**
   - **CSP** — `references/csp-personas.md` beside this skill (canonical shared copy: wiom-builder-documents `Wiom Design Builder V.0/documents/builder-documents/context/csp-personas.md`) — **v2.0 LOCKED (Ashish Agrawal, Sep 14 2026)**: the CSP doc-of-record ("Wiom CSP Personas — Annu Bhaiya & Vikas"); cite doc + version. `P-MISSING-DOC` no longer applies to the CSP audience. Historical v1.0 lives in a local archive (`/Users/wiom/Desktop/Wiom Claude Work/agentic-build/agents/ux-visual-spec-agent/CONTEXT.md`) (local only — not available in ROS); the old marketplace pin is retired.
   - **Customer** — `references/customer-personas.md` beside this skill; the OPERATIVE product frame for customer problems is the Access Adoption Doctrine (`wiom-design-ux/customer-adoption-doctrine.md`): the customer already values home internet — hesitation is about Wiom's model, decomposed as the four barriers (Risk/Commitment/Outflow/Effort). Also (canonical shared copy: wiom-builder-documents `context/user-personas.md`): the two buying-decision shapes, Ramesh (the new user) and Sunil (the comparer), with their mental question orders, conflict resolutions, and usage rules U1–U5 — honor those rules, especially U2 (weight findings by whether the persona holds them *while deciding*) and U5 (post-install moments are extrapolations to mark [ASSUMPTION]).
   - **Technician** — `references/technician-personas.md` beside this skill (canonical shared copy: wiom-builder-documents `Wiom Design Builder V.0/documents/builder-documents/context/technician-personas.md`) — **v1.0 DRAFT awaiting Ashish's lock**: cite it as DRAFT with version; `P-MISSING-DOC` is downgraded, not retired, until the lock lands. The Technician Positioning & Interaction Principles v1.2 (LOCKED, Escalation Doctrine Google Doc) remain the binding interaction authority and OUTRANK the draft wherever both speak (executor not partner; execution only, never commitments; no Wiom-originated push or accountability). The draft's inner texture (fears, register) is entirely [ASSUMPTION] — zero recorded technician voice exists; carry the tags forward.
   Record the exact source path + version in §8; design-qa cross-checks it against copy-agent's LOG.md. Never invent a substitute persona doc.
2. **wiom-design-ux skill** — the Bharat-user trust model: fear → design-answer table, trust principles, family context. Its framing is customer-authored; mark CSP/technician applications as extrapolations a real persona doc would outrank.
3. **The problem statement** — for which segment and moment it names. Since stage 0 this is the owner-confirmed `DIAGNOSIS.md` (+ `SOLUTION_CONCEPT.md`): its user-impact answers (segments, the users' own words, emotions, behaviours, workarounds) are citable as `[SOURCE: DIAGNOSIS.md <question id>]`; anything tagged `[ASSUMPTION]`, or `[PREFILL — …]` without "owner confirmed", stays an assumption here. A conflict between the diagnosis and the persona doc is `P-CONFLICT` — record both, never adjudicate.
4. Anything else is an **ASSUMPTION** and must be labeled as one.

## Output — `PERSONA_BRIEF.md` (run directory)

All nine sections, required:

```
# Persona Brief — <feature-slug>

## 1. Primary user      — who exactly (CSP partner / customer / technician / other), one paragraph.
## 2. The moment        — when/where the design meets them: trigger, location, time pressure, who else is present.
## 3. Device & network reality — handset class, screen habits, network quality, app-version lag.
## 4. Language & literacy — Hindi register comfort, numeracy, app-pattern familiarity, known English terms.
## 5. Emotional state & fears — each fear on its OWN line; downstream lanes answer fears one at a time.
## 6. Motivations & success — what pulls them through; "this worked" in their words (intent, not copy).
## 7. Capability constraints — what they will not / cannot do (long forms, dense text, waiting blind, calling support).
## 8. Sources & assumptions — FIRST line: persona-doc path + version used (or P-MISSING-DOC).
     Then: claim → [SOURCE: <doc §>] or [ASSUMPTION], covering every claim in §1–7; assumptions listed first — each is pending human confirmation until a human confirms or strikes it.
## 9. Open flags — P-… (missing docs, source conflicts P-CONFLICT, segment ambiguity P-SEGMENT).
```

## Hard rules

- R1. Facts, not features. Every sentence describes the user or their world; zero product proposals. State the fear — the owning lanes answer it.
- R2. Every claim is traceable: [SOURCE] with document + section, or [ASSUMPTION]. An untagged claim is a defect.
- R3. Source conflicts → record both + `P-CONFLICT`; never adjudicate silently. Persona doc outranks the ux skill; the skill outranks inference.
- R4. Ambiguous segment → `P-SEGMENT`, write for the most likely segment, state the choice openly.
- R5. No generic Bharat-user boilerplate untied to §2's moment — every section is moment-specific or marked segment-general.
- R6. This lane's only output is `PERSONA_BRIEF.md`; never edit another lane's file while holding this pen.
