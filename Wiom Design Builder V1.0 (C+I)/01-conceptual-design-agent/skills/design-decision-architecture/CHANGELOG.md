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

## v1.1 — 2026-10-14 (fixes from the dry run)

A simulated interview run through Gate A surfaced these gaps:

- **Pace:** the skill now asks one question per turn, or one tight group, never a whole bank section. AskUserQuestion and open questions get separate turns.
- **Gates:** Gate 0 needs only the owner's confirmation; Gates A, W and F need a critic pass plus the decider. A confirmation the user relays is accepted and recorded as `relayed by <name>`.
- **New S1b, owner roster:** every owner is asked for once, up front, seeded from the routing in CXB-C108. Previously A2, A6, A7 and A8 each asked separately.
- **S4 order and content:** S4 now runs after the owner is known. It also asks for each key doctrine's real lock status and where L3.4 and L3.5 live, and it exports the Open Questions tab.
- **A2:** Conceptual non-Process builder rows default to class 3.
- **A6:** conflicts are shown as one table, and only the contested 2–4 get questions. A6 also adds Document 1 §4's "solves for vs manage or protect" split, which nothing asked before.
- **Status by file header:** status comes from the cited file's own header, not the sheet's Source status column. The column sometimes says Locked where the header says DRAFT.
- **sources.md §5:** now holds the A5, A7 and A8 seed tables, the routing, and the known source problems.
- **Agent:** CRITIC adds check A10 (solves for vs protect), applies the status-by-header rule, and accepts relayed confirmations.
