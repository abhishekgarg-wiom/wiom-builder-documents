# CHANGELOG — design-decision-architecture

## v1.0 — 2026-10-14 (Draft)

Created to drive Document 2 (the Design Decision Architecture) from locked Document 1 and Satyam's 14 Oct brief in #ux-priorities.

- **Question bank.**
  - S1–S6 set up the run: owner, decider, sources, journey.
  - A1–A9 build the five foundations Document 1 §4 requires: prioritisation, expectations, trade-offs, measurement and accountability. They add principles and rule classes, because the brief asks for "a small set of governing principles with sources and scope" and for showing how rules follow from them.
  - W1–W7 follow the brief's seven worked-example parts one to one. W8 tracks the brief's blank item 8.
  - C1–C4 close the run, applying Document 1 §6 (named owner, timebox, stop condition).
- **Propose-then-ask.** The 14 Oct skeleton showed the sheets hold enough evidence to seed a proposal for most questions. Starting from a proposal is faster for the owner, and RUN_LOG keeps the line between proposed and confirmed.
- **Statuses.** OPEN is a first-class answer, because the brief says "Do not invent a benchmark or policy to complete the document".
- **Seed material.** `references/sources.md` §5 holds the 14 Oct seed (P1–P8, five classes, six-level precedence, nine conflicts). All of it is marked Derived and must be confirmed by the owner.
- **Sheet reading.** `references/sources.md` §4 warns that Drive `read_file_content` truncates long tabs: on 14 Oct it dropped CX-33..39.
- **Helper agent.** `decision-architecture-agent` has two modes, EVIDENCE and CRITIC, modelled on `diagnosis-critic-agent`.
