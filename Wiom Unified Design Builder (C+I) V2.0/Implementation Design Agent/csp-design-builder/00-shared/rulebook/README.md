# Rulebook — the Boundary Map

**Status:** v1.0 DRAFT — awaiting Ashish Agrawal's lock. Written 2026-09-28 19:24. An **index**: it says where each rule lives and never restates one (one rule, one home). The status column quotes each source's own status line and upgrades nothing. Owner: Ashish Agrawal. A missing source is reported as `SD-BOUNDARY-UNMAPPED` (system-design-lens); rows are added on his ruling and logged in `CHANGELOG.md`.

**How to use it**
- Find a source by layer or by topic. Cite the **source file + section or rule ID**, never "the Boundary Map says".
- A source binds only as its own status allows. DRAFT, WIP and ADVISORY sources are context, not obligation.
- Inside `../../../context/`, its `context-index.md` ("When two files disagree") orders its own files. Elsewhere, where two sources disagree and no ruling is recorded, do not pick one. Raise a flag naming both, for the lock authority. A direction that needs a LOCKED source changed is `DX-DOCTRINE` (problem-diagnosis R10).
- **Runtime isolation:** `~/.claude/skills/` holds the V.0 copies under the same names. Read the V1.0 files listed here.
- **External sources** are read at run time; record the commit or date read. Local app clones run stale: read `origin/main`.

**Who consults it — key.** C1 diagnose · C2 persona · C3 system design (Phase B, §L boundary check, wioms-way verdict, critic) · C4 concept board · I1 journey · I2 hierarchy · I3 ui-elements · I4 motion · I5 spec drafts · I6/I8 visual render · I7 copy · I9 values · I10 QA. On-demand implementation lanes: **AT** attention · **CM** comms · **LA** language · **ME** measurement · **DS** ds-steward. **CT** = code-truth-agent (shared). Every implementation lane launch also passes this map and notebook §3 (implementation-design-agent, "Launching lanes"); C3 reads the entries the problem touches (conceptual-design-agent C3 step 1). Beyond that, a cell names a stage or lane only where its procedure, launch or lane file points at the source.

Paths without a repo prefix are relative to the V1.0 root. `../../../context/` is the `context/` folder of this repo (`wiom-tech/wiom-builder-documents`), read live at the commit the run records (ruled 2026-10-21, Ashish Agrawal); ownership and how a run pins it: `00-shared/rulebook/ORG-CONTEXT.md`. `bdocs:` = that repo, `main`, for items outside `context/`. `cspapp:` = repo `wiom-tech/wiom-csp-app-apr09`, `origin/main`.

---

## Layer 1 — Shared Wiom context (belief, strategy, objectives, boundaries)

Layer 1 is `../../../context/organisation/` plus `../../../context/00-global-context/`, read in the load order and precedence its `context-index.md` sets. Governed external canon: never edit it here. The last two rows are not org-context.

| Source | Governs | Status (as the source states it) | Consulted by | Key sections |
|---|---|---|---|---|
| `../../../context/context-index.md` | Load order for the org-context set, and which of its files wins when two disagree | no status line | C1, C3 | "When two files disagree"; "Start here, by what you are doing" |
| `../../../context/organisation/WIOM_ORG_CONTEXT.md` | Org-wide synthesis for Agentic Wiom V1–V3: belief, governing objective, boundaries | "source-grounded working synthesis, not a newly approved constitution or production OS specification" (25 Sep 2026) | C0–C3 | §1 purpose; §3 customer objective, CSP execution; §9 problem definition; §11 boundaries |
| `../../../context/organisation/SOURCES_AND_DECISIONS.md` | Register of known source conflicts (D01–D12) and how to treat them | "Prepared 25 September 2026"; no status line | C3 | Unresolved differences; Maintaining authority |
| `../../../context/organisation/GETTING_STARTED_CHECKLIST.md` | Owner's checklist for starting a mission. Not a rule source | no status line | — (orientation) | "Send these first" |
| `../../../context/00-global-context/00-Wiom-Company-Context.md` | What Wiom is and is not, model truths, the tests a recommendation must pass | "Working draft, 23 August 2026." | C3, I9 | §4 model truths; §5 how to decide; §7 who is in the system; §8 figures you may state |
| `../../../context/00-global-context/02-Wiom-Strategic-Tradeoffs.md` | Choices already made and their cost | "Reviewed 23 August 2026." | C3 | §1–§10; "The one that governs the rest" |
| `../../../context/00-global-context/01-Wiom-Market-Context.md` | Market, timing, position | "Working draft, 23 August 2026." | C1 | §1–§4 |
| `../../../context/00-global-context/03-Wiom-Platform-Overview.md` | Orientation only; it says it is "not the authority on what exists" | "Working draft, 16 September 2026." | C1 | §2 who uses what |
| `../../../context/00-global-context/Wiom-Operational-Terminology.md` · `Wiom-System-Terminology.md` (same folder) | Business/product and platform vocabulary | "v0.5, 23 August 2026"; §10 / §7 terms unresolved. Precedence vs `glossary.md` unruled (below) | C1, C3; I7, LA flag-only (also conceptual-design-agent §5) | §8 deprecated; §9 collisions; §10 unresolved |
| `00-shared/skills/wiom-design-ux/SKILL.md` | Wiom UX philosophy for every app: brand voice, the 12 UX principles, trust building | no status line; the workflow doctrine grades "UX skill prose" ADVISORY | C2, C3 (always: problem-diagnosis §7 step 1); I1, I2, I7, I9, I10, AT, CM, LA, ME | "The 12 UX Principles"; "Trust Building"; the Workflows & funnels note |
| `99-reference/documents/superseded/` — `wiom-company-context.md`, `design-philosophies-capture-aug31.txt` | **Not rule sources; moved out.** The first is a near-copy of `customer-adoption-doctrine.md` (only line 5 differs); the doctrine is the one home. The second is a failed V.0 capture of Google Doc `112_IA9WEaSAAd2WXYOWG0X1nxT50qFv1B9jI62U6kaw`: a saved sign-in page, no content | n/a | nobody | — |

## Layer 2 — Relevant system knowledge

### 2a Customer

| Source | Governs | Status | Consulted by | Key sections |
|---|---|---|---|---|
| `00-shared/skills/wiom-design-ux/customer-adoption-doctrine.md` | Customer-app purpose (Access Adoption), Product Doctrine v1.0, journey stages, visual doctrine | §2 header: "ten doctrines, ALL LOCKED (per the doc's register)"; living SoT is Google Doc `112_IA9…` | C2, C3, I1, I2, I7, I9, AT, CM, ME | §1 barriers; §2 ten doctrines; §4 Journey Architecture v2.0; §6 language; §7 visual doctrine; "How the lanes consume this" |
| `00-shared/rulebook/wiom-context/personas/customer-personas.md` | Customer persona shapes and question order | "Source of truth for the customer-audience persona lane, added Aug 31 2026 on Ashish Agrawal's instruction" (no lock recorded) | C2 | mental question order; usage rules U1–U4b |
| `00-shared/rulebook/wiom-context/personas/DESIGN-STRATEGY.md` | Booking-flow strategy: personas' origin, pillars, measurement, learnings | "A standing reference." (no status line) | C2, C3 | §1; §3 measurement; §4 learnings; §5 open questions |
| `../../../context/01-solution-context/11-Wiom-Customer-OS-Principles-WIP.md` | Principles for any customer-side change | "Working draft, 14 September 2026. Only section 9 binds" | C3 | §3 the four that do not bend; §7 settled questions; §9 |
| `../../../context/01-solution-context/14-Customer-Persona.md` | Customer shapes (business view) | "Working draft, 14 September 2026 … Only section 6 binds." Says copy/tone/interface rulings "live in the design lane" | C2 | §4; §6 |

### 2b CSP

| Source | Governs | Status | Consulted by | Key sections |
|---|---|---|---|---|
| `cspapp:docs/features/foundation/Constitution_v2.1.md` (old file name; on `origin/main` the content is **v2.2**, 27 Aug 2026; the local working tree still shows v2.1) | CSP app constitution: objective, architecture, actors, notification, UX guardrails | "Status: LOCKED — nothing in future versions may violate this document." | C3, DS | §1 objective; §3 actor model; §5 notification; §6 state transparency; §11 what the app is NOT; §12 UX guardrails; §13 architecture rules |
| `00-shared/rulebook/wiom-context/personas/csp-personas.md` | CSP persona shapes (owner, admin), question order, standing resolutions | "v2.0 LOCKED by Ashish Agrawal, Sep 14 2026" | C1 (pre-fill), C2, I7 (voice reference, per the Sep 14 ruling) | question order; conflicts table; usage rules U1–U5; lock record |
| `../../../context/01-solution-context/12-Wiom-CSP-OS-Principles-WIP.md` | Principles for any CSP-side change | "Working draft, 14 September 2026. Only section 11 binds" | C3 | §2 the gate; §5 primitives; §6 price change; §7 constraints; §8 settled questions; §11 |
| `../../../context/01-solution-context/13-CSP-Persona.md` | CSP shapes (business view) | "Working draft, 14 September 2026 … Only section 6 binds." | C2 | §5; §6 |
| `00-shared/rulebook/attention/Unified_Attention_Framework_v1_5.md` | The attention doctrine: lifetime classes, surfaces, intensity ladder, precedence, never-do list | §22.1 lock register: locked "in full" by Ashish Agrawal, 9 Sep 2026, ruling R-3; three open items excluded (belief-break list, conversation surface, inactive Level 3 cells). Footer records a v1.6 amendment (G13, Sep 16 2026) | C3, AT, I10 | §4–§7; §13 priority; §18 never; §21 active vs not; §22.1 |
| `00-shared/rulebook/attention/attention-framework/` — `Unified_Attention_Framework_v1_3.md`, `…Amendment_v1_4.md`, `…Amendment_v1_5.md` | Base text and the amendments folded into v1.5 | v1.3: "§19 Final Lock" statement; v1.4 and v1.5: "Status: READY FOR LOCK" | AT (lineage only) | amendment change lists |
| `00-shared/rulebook/attention/attention-framework/` — `SCENARIOS_FLOWS_STATES.md`, `IMPLEMENTATION_PLAN.md`, `FEATURE_STATUS.md`, `belief_break_mockups.html` | Scenario catalogue, build plan, build state, mockups | catalogue/plan: no status line; FEATURE_STATUS: "v1 built — bell + belief-break inform/quiz + debug panel" | — | §0 index; §A belief-break scenarios |
| `00-shared/rulebook/attention/csp-app-repo-docs/Banner_System_Spec_v1_1_LOCKED.md` | Banner sources, guard test, taxonomy, precedence | "Status: LOCKED" (v1.1 amendment, 27 Apr 2026) | C3, AT, I10 | §1 purpose; §2 three sources + banner guard; §4 taxonomy |
| `00-shared/rulebook/attention/csp-app-repo-docs/CT_INAPP_PLAN.md` | CleverTap in-app: HOME-only allowlist, CTA routing, suppression | "Approved, ready for implementation" | AT, I10 | §1–§2 |
| `00-shared/rulebook/attention/csp-app-repo-docs/` — `BACKEND_SUPPORT_NOTIFICATIONS.md`, `BACKEND_SUPPORT_NEEDED.md`, `bell-FEATURE_STATUS.md` | Backend contracts (bell, push; home feed, banner, CI) and bell build state | contracts: "Last updated: 2026-04-27" (no status line); bell: "v1 (mock-backed, in progress)" | AT | NOTIFICATIONS §1 bell; NEEDED §1–§2 |

attention-agent's contract names the CSP repo copies as its inputs; the files here are V.0 snapshots, carried unchanged.

### 2c Technician and escalation

| Source | Governs | Status | Consulted by | Key sections |
|---|---|---|---|---|
| `00-shared/rulebook/escalation/escalation-doctrine-capture-aug31.txt` (capture of Google Doc `1QQqvljEHbsdiHul3mJ2t9bfSDaMZnGPiqGYyfMA1wyc`) | Three texts: Escalation Doctrine v1.1 (lines 1–160); Escalation Policy Spec v0.1 (from line 165); **Technician Positioning & Interaction Principles v1.2** (lines 363–697) | "Escalation Doctrine v1.1 — LOCKED"; v0.1: "Draft — blocked on §0"; "Technician Positioning & Interaction Principles v1.2 — LOCKED". The workflow doctrine holds WF-14a/b/c at ADVISORY pending ruling T-08 | C2, C3, AT, I10 | Doctrine: principles 1–5, Escalation Tests. Positioning: §1–§13 (§12 matrix) |
| `00-shared/rulebook/escalation/ESCALATION_POLICY_SPEC_v0.2_DRAFT.md` | How escalation runs: ES0–ES5 vocabulary, channel catalogue, constraints; numbers wait for the §0 data pull | "v0.2 — D-0…D-6 LOCKED by Ashish Agrawal at the Aug 31 2026 sitting … Everything in §§1, 3–13 below the pre-staged vocabulary remains §0-gated NON-LOCKABLE scaffolding" | C3 | §0; §2; §4–5; §6; §14 sitting record |
| `00-shared/rulebook/escalation/escalation-plan-v0.2-ladder-capture.txt` | Proposed escalation curves per task family | "Status: proposal, deliberately §0-gated." | — | §5.1–§5.6 curves |
| `00-shared/rulebook/wiom-context/personas/technician-personas.md` | Technician persona shape and question order | "v1.0 DRAFT, awaiting Ashish Agrawal's lock" (precedence while DRAFT: its U2) | C2 | question order; standing tensions; U1–U5 |

### 2d Cross-app rules: workflows, terms, UX rules, evidence

| Source | Governs | Status | Consulted by | Key sections |
|---|---|---|---|---|
| `00-shared/skills/wiom-design-ux/workflow-funnel-doctrine.md` (~444 KB; grep it) | 200 cross-cutting workflow/funnel rules, each citing its source | "v0.1 DRAFT — CONSOLIDATED, NOT LOCKED". Row status = its source's status. Sitting record 8 Sep 2026: "rulings LOCKED; the documents are NOT yet locked". §9 `NEW-01` "LOCKED as of 9 Sep 2026" | C3, I1, ME | §2 WF · §3 ST · §4 RD · §5 FN · §6 AT · §7 ES · §8 GT/OT · §9 NEW · §10 tensions · §13 + SITTING RECORD |
| `00-shared/skills/wiom-design-ux/workflow-inventory.md` + `workflow-inventory-profiles.json` (~232 KB + 1.8 MB) | The map of 65 workflows: entries, states (server vs client), terminal, gaps | "v0.1 DRAFT — NOT LOCKED, and nothing here is a rule." "Shape RULED 8 Sep 2026" | C1, C3, CT, I1, ME | §2 at a glance; §3–§5 profiles; §6 refuted; §9 live breaches; §12 per-workflow rules |
| `00-shared/skills/wiom-design-ux/glossary.md` | English → Hindi UI terms | no status line; Usage Rule 7 carries "lock ruling 2026-08-27" | LA, I7, I5, I9 | term tables; Usage Rules 1–7 |
| `00-shared/skills/wiom-design-ux/writing-playbook.md` · `design-rules.md` | Voice and copy patterns · component-level mobile rules | no status line; design-rules: "These rules are non-negotiable" | I9; any lane that loads `wiom-design-ux` | CTA Writing Guide · CTAs, Pages, Errors, Empty states |
| `../../../context/04-workflow-context/netbox-recovery/00-core.md` (folder: `00-core.md`, `01-actions.md`, `02-lifecycles.md`, `steps/`; read per `../../../context/04-workflow-context/USING-WORKFLOW-CONTEXT.md`) | Netbox recovery (NBREC) as read from code: pickup task, custody, money, refund, legacy path | "DRAFT, not locked" (its own status line governs) | C1, C3 (if the problem touches it) | its problem router in `00-core.md` |
| `../../../context/01-solution-context/15-Wiom-Evidence-Principles-WIP.md` | How to read a number before reasoning from it | "Working draft, 16 September 2026. Only section 4 binds." | C1 | §2; §4 |

### 2e App architecture, code and data

| Source | Governs | Status | Consulted by | Key sections |
|---|---|---|---|---|
| `00-shared/agents/code-truth-agent.md` | Evidence of what the code does today (file:line) | lane contract | C1, C3, I-stages | its R4 (state the copy and age read) |
| Wiom's app repos, read only: `wiom-tech/wiom-csp-app-apr09` (default branch `master`), `wiom-tech/customer-app-kotlin`, `wiom-tech/Technician-App` | Shipped behaviour of each app: screens, states, copy, navigation | code | CT | cite repo, file and commit. `wiom-tech/zerobase-customerapp` is the customer app `workflow-inventory.md` §1 profiled (HEAD `46fda75`); read it only to check those citations |
| Wiom's backend repos, read only: `wiom-tech/customer-java`, `wiom-tech/booking-service-java`, `wiom-tech/user-registry-java` | What the backend does: states, rules, errors, timings, and the data the app gets | code | CT | cite repo, file and commit |
| `wiom-tech/csp-os-yaml`, read only | The CSP-side flow and the rules it is configured with | code (configuration) | CT | cite repo, file and commit |
| `wiom-tech/message-orchestrator-service`, read only | Which chat and notification messages are sent, what triggers each one, and their exact text | code | CT | cite repo, file and commit |

**Wiom's code repos (the four rows above, added 2026-11-19).** A run reads them from a clone fetched at its start, never from a working tree with local changes, and records the commit it read. It never commits, pushes or opens a pull request in any of them. The one change a run makes is I11's build branch in the app's own repo, never pushed. A change a design needs in another repo is raised as a flag naming the repo; it is never made, and never faked in the UI. Code shows what the system does, not why people struggle with it: it can back or disprove a belief, never replace evidence from users or the product team.
| `cspapp:docs/skills/ARCHITECTURE_CONTEXT.md`, `cspapp:.claude/skills/android-rendering/`, `cspapp:.claude/skills/android-pre-build-gate/` | CSP app architecture and rendering law; pre-build gate | not read for this map | I1, I5 (`android-rendering` only) | cited by workflow doctrine §4 RD rows |

### 2f Visual system (implementation only; lives in `02`)

| Source | Governs | Status | Consulted by | Key sections |
|---|---|---|---|---|
| `02-implementation-design-agent/skills/wiom-design-system/README.md` and the skills under it | The DS: foundations tokens, 15 components, Compose layout rules | "Vendored canon — not a Design Builder document"; owner Abhishek Garg, source `github.com/abhishekgarg-wiom/wiom-design-system`; change only via ds-steward-agent | I3, I6/I8, DS, I10 | foundations references; 15 component skills; the android-v2 clarifications file |
| `02-implementation-design-agent/skills/wiom-design-ui/` | Component catalog for the Vyom Figma plugin (no tokens since PR #62, Oct 5 2026) from Figma `T0klEs1aPBk7BOVZonc8JC` | no status line | I3, I6/I8 (second after the DS), I9 | tokens; components |
| `02-implementation-design-agent/skills/wiom-motion/SKILL.md` | Motion doctrine plus the Motion Spec procedure | "Wiom Motion Doctrine — v1.0 (LOCKED)"; "locked by Ashish Agrawal on Aug 26, 2026 (rulings ledger in §7)" | I4, I10 | §2–§6 rules; §7 ledger + defects; §9 procedure |

## Layer 3 — Stage guides

The rulebook is used by two procedures. The session that loads each one is the agent.
- **Conceptual Design Agent:** `01-conceptual-design-agent/skills/conceptual-design-agent/SKILL.md` (C0–C5). Its skills, in `01-conceptual-design-agent/skills/`: problem-diagnosis (R1–R11, question bank, formats), persona-brief, system-design-lens (concept §L, the boundary check against this map), concept-board. Its agents: diagnosis-critic-agent, insight-agent.
- **Implementation Design Agent:** `02-implementation-design-agent/skills/implementation-design-agent/SKILL.md` (I0–I10). Its lanes are in `02-implementation-design-agent/agents/`, plus the wiom-motion (§9) and visual-render skills.
- **Shared:** `00-shared/skills/mission-notebook/SKILL.md` (notebook §3 lists the boundary values in force); `wioms-way`; `code-truth-agent`.
- **Method, not rule:** first principles and Meadows' leverage points are method in `system-design-lens`. Wiom's own adaptation is `../../../context/01-solution-context/10-Wiom-Systems-Thinking.md` ("Working draft, 14 September 2026"). The product chain `bdocs:skills/product/wiom-agents/` (RCA → objective → solution) is **evidence at C1, not answers** (problem-diagnosis §5, "Evidence first").
- The guide's steps 1–3 stay human-owned in V1 and steps 6–7 are outside V1; none has a V1.0 stage guide.

---

## Topic → where the rule lives (quick index)

Short file names below refer to the full paths in the layer tables.

| Topic | Look here (file · section / ID) |
|---|---|
| Interruptions, surface choice, attention budget | UAF v1.5 §5–§7, §13 precedence, §18 · Banner Spec §2 · CT_INAPP_PLAN §1 · Escalation Doctrine Principle 2 · Constitution §5 · workflow doctrine §6 AT rows; AT-22 (DRAFT) · budget numbers **not ratified** (sitting T-44) |
| Escalation | Escalation Doctrine v1.1 (principles, Escalation Tests) · Policy Spec v0.2 §14 D-0…D-6 (ES0–ES5) · plan capture §5 (proposal) · workflow doctrine §7 ES rows |
| Technician positioning | Positioning v1.2 (capture line 363 on), §1–§13 · workflow doctrine WF-14a/b/c (ADVISORY, T-08), RD-10 · `technician-personas.md` U2 |
| Customer adoption barriers | `customer-adoption-doctrine.md` §1, §4 · workflow doctrine WF-04a/b, ST-08 (BINDING) |
| Money and promises | `customer-adoption-doctrine.md` §2 doctrines 2, 3, 4, 5, 10 · workflow doctrine WF-26a (LOCKED), WF-26b (PRECEDENT) · Constitution v2.2 §12 · `../../../context/00-global-context/00-Wiom-Company-Context.md` §5, §8 · `12-Wiom-CSP-OS-Principles-WIP.md` §6 · `csp-personas.md` U4 |
| Terminology | `glossary.md` (Hindi UI terms; Usage Rule 7) via language-agent · org-context `Wiom-Operational-Terminology.md` / `Wiom-System-Terminology.md` v0.5 (Layer 1). Which wins where they meet is **not ruled**: see "Unruled tension" |
| Workflow states and terminals | `workflow-inventory.md` (per slug) · workflow doctrine §3 ST rows (ST-06a, ST-24), WF-26b · Constitution §6 |
| Information vs execution surfaces | workflow doctrine §9 **NEW-01** (LOCKED 9 Sep 2026) · UAF v1.5 §5a rule G13 (v1.6 amendment, 16 Sep 2026) · RD-08 |
| Reliability vs install speed | workflow doctrine OT-07 (§8; substance ruled T-47 on 8 Sep 2026, row grade DRAFT) · evidence `99-reference/documents/INSIGHT_RELIABILITY_VS_SPEED.md` |
| Funnels and measurement | workflow doctrine §5 FN rows · `customer-adoption-doctrine.md` §4 (acquisition event) · `15-Wiom-Evidence-Principles-WIP.md` §4 |
| Process gates and locks | problem-diagnosis §4 (Gates D, C) · workflow doctrine §8 GT rows; sitting D-10 (what QA may enforce) |
| Personas | `00-shared/rulebook/wiom-context/personas/` |
| CTAs and copy | wiom-design-ux SKILL.md §4 CTA Framework · `design-rules.md` CTAs · `writing-playbook.md` CTA Writing Guide |
| Motion | wiom-motion SKILL.md §2–§6, §7 |
| Components and tokens | DS foundations references, component skills, compose layout rules · conflicts → ds-steward-agent |

## What the rulebook does NOT have

Each item was checked on 2026-09-28.
- **No single "Wiom OS" document.** No V1.0 file is titled or defines "Wiom OS". OS specs the attention docs name (CI OS, Quality OS, Compensation OS) are not here. The org-context OS Principles files (11, 12) are working drafts that call an operating system "the set of strategic choices". In V1.0 the OS is this set of sources.
- **Layer 1 is live.** It is the repo's `context/` at the commit the run records (`00-shared/rulebook/ORG-CONTEXT.md`). The status lines quoted in the rows above were read at `df0c678a` (2026-09-28); a file's own status line always wins over this table.
- **No text of the design-philosophies Google Doc** (failed V.0 capture; Layer 1, last row). Use `customer-adoption-doctrine.md`.
- **No leverage-point doctrine.** Meadows and first principles are method (`system-design-lens`). The Wiom adaptation (`10-Wiom-Systems-Thinking.md`) is a working draft.
- **No terminology file from V.0.** V.0 `documents/builder-documents/context/wiom-terminology.md` is 0 bytes and was not carried. Hindi UI terms: `glossary.md`.
- **No locked technician persona.** Its header reads "v1.0 DRAFT, awaiting Ashish Agrawal's lock".
- **No locked workflow doctrine or inventory.** Both are v0.1 DRAFT. Their Sep 8 sitting rulings are locked, but the documents are not (D-11). `NEW-01` is the only §9 rule authored so far.
- **No ratified attention budget numbers** (T-44), no final belief-break event list (owned by Product, UAF §22.1), and no escalation timings (Policy Spec §0-gated).
- **No FPN document.** attention-agent reads FPN behaviour from code via code-truth-agent.
- **No copy lane or spec authority for the customer and technician apps** (workflow doctrine SITTING RECORD, "Still open").
- **No Constitution copy.** Read it at `cspapp:` `origin/main`.

## Unruled tension (flag it; do not resolve it)

- **Terminology precedence.** `../../../context/00-global-context/Wiom-Operational-Terminology.md` says that where it and any other document disagree, "this file wins and the other document is corrected" (also `context-index.md`, "When two files disagree", item 1). V1.0's UI-term home is `00-shared/skills/wiom-design-ux/glossary.md` (language-agent). No ruling says which wins where they meet. A lane that meets a clash flags both files and the word, and picks neither. Owner ruling needed (root `README.md` lists it).
