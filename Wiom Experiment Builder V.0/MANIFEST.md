# Wiom Experiment Builder V.0 — bundle manifest

**Assembled:** 2 Nov 2026 · **Owner:** Design team · **Status:** V.0. Both skills have been dry-run three times on a CSP request and a customer request. The nine doctrine decisions they rely on are pending Ashish's ratification.
**What this is:** the home for taking a **communication request or experiment** from "someone in the org wants to tell users something" to a spec engineering can build. It covers the CSP partner app and the customer app.
**To USE it:** hand Claude the prompt in [`RUN_PROMPT.md`](RUN_PROMPT.md) with this folder's path. Use prompt A if you're the requester, or prompt B if you're the designer.

> **The RUNTIME is separate from this document home.** The skills execute from `~/.claude/skills/`. To evolve them, edit the runtime, mirror the change into this folder (local snapshot: `~/.claude/Wiom Experiment Builder V.0/`), then PR the repo. `main` is protected.

## How it flows

```
Anyone in the org ──► comms-request-brief ──► Communication Request Brief
                                              (<slug>-brief.md + shareable page)
                                                        │
Designer ─────────────► comms-solution-design ◄─────────┘
                                 │
                                 ▼
                        Comms Solution Spec ──► engineering
                        (COMMS_SPEC_<slug>.md + shareable page)
```

The requester owns *why* and *for whom*. The Design team owns *how it reaches the user*.

## skills/

- **`comms-request-brief/`: org-wide intake.**
  - Interviews any requester a question or two at a time, and replies in Hindi when they write in Hindi.
  - Captures problem, objective, audience, what is offered, impact, measurement (baseline, target, guardrails, comparability), comparison group, dates and owners.
  - Labels every fact Confirmed, Estimate or Unknown, and tags each open question with what it blocks (build, launch or read-out).
  - Never picks a channel.
  - Output: `<slug>-brief.md` plus a shareable page built from `brief-page-template.html`.
  - Can also be pasted into Claude.ai, ChatGPT or Gemini.
- **`comms-solution-design/`: the Design-team procedure.**
  - Turns a brief into a Comms Solution Spec covering the owning surface, attention surfaces, loudness, trigger and timing, caps, content structure, destination, measurement, build items, acceptance criteria and QA.
  - Every ruling cites the UAF, the Banner Spec, the CT in-app plan, the Customer Adoption Doctrine, a DQ decision, or a file and line in the app.
  - Output: `COMMS_SPEC_<slug>.md` plus a shareable page built from `spec-page-template.html`.
  - `references/` holds:
    - `uaf-rules.md`: a UAF digest including the §8a table, the customer-app mapping and the touch cap.
    - `csp-app-surfaces.md` and `customer-app-surfaces.md`: what each app actually supports, read from CSP `master` @ `f731c71` and customer `main` @ `f3b07c5` on 29 Oct 2026.
    - `spec-format.md`: the spec template.
    - `doctrine-questions.md`: nine Design-team decisions, DQ-1 to DQ-9, pending ratification.
  - It is the fast path for **one communication**. Whole journeys still go through attention-agent and comms-agent.

## agents/

None of its own yet. The skill hands off to design-lane agents that live in `Wiom Design Builder V.0/agents/`:
- `attention-agent`: surface arbitration across many messages.
- `comms-agent`: message ladders.
- `copy-agent` and `language-agent`: final Hindi strings and term choices.
- `measurement-agent`: full funnels.
- `code-truth-agent`: checks that a route or event really exists.

They stay there because the team plugin ships agents from that folder.

## What it relies on (not copied here, single-home rule)

| Needed | Lives in |
|---|---|
| Unified Attention Framework (consolidated v1.5, with §8a) | `Wiom Design Builder V.0/doctrines/Unified_Attention_Framework_v1_5.md` and `doctrines/attention-framework/` |
| Banner System Spec, CT in-app plan, bell contract | `Wiom Design Builder V.0/doctrines/csp-app-repo-docs/`, and the CSP app repo's `docs/` on `master` |
| Customer Adoption Doctrine, glossary, UX rules | `Wiom Design Builder V.0/skills/wiom-design-ux/` |
| The apps themselves | `wiom-tech/wiom-csp-app-apr09` (`master`) and `wiom-tech/customer-app-kotlin` (`main`) |

## Open items

- **Ashish to ratify or reverse DQ-1 to DQ-9** (`skills/comms-solution-design/references/doctrine-questions.md`).
- **Upload to ROS Agent Studio.**
- **Add Lane Map rows** in the design-lane agents naming these two skills.
- **Refresh the surface maps** when either app changes its surfaces, routes or events. They record the commit they were read from.
