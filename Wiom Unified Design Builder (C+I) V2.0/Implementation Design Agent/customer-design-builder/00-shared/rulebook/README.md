# Rulebook — the Customer Boundary Map

**Status:** v1.0 DRAFT — awaiting Ashish Agrawal's lock. Written 2026-10-14. An **index**: it says where each rule lives and never restates one (one rule, one home). The status column quotes each source's own status line and upgrades nothing. A missing source is reported as `SD-BOUNDARY-UNMAPPED` (customer-system-design-lens); rows are added on a ruling and logged in `CHANGELOG.md`.

**Owners.** Design doctrine: Ashish Agrawal. The org/OS context set: the builder-documents context owners (`org-context/SNAPSHOT.md`). The Customer OS specifications: Satyam (architecture authority) and Adit Goel (consolidation) — see each file's own header. The Design System: Abhishek Garg. This map itself: Rukmum.

**How to use it**
- Find a source by layer or by topic. Cite the **source file + section or rule ID**, never "the Boundary Map says".
- A source binds only as its own status allows. DRAFT, WIP and ADVISORY sources are context, not obligation.
- Inside `org-context/`, its own `context-index.md` decides: its **tier table** (owner ruling, 2026-10-13) says how far each tier binds, and its "When two files disagree" orders its files. Elsewhere, where two sources disagree and no ruling is recorded, **do not pick one** — raise a flag naming both, for the lock authority.
- A direction that needs a LOCKED design doctrine changed is `DX-DOCTRINE` (problem-diagnosis R10). A direction that needs a **Customer OS rule** changed is `OS-CONFLICT` plus `SD-HARD-LIMIT-<dir>`: it goes to that OS's owner, never to a design lane (`context-index.md` tier table: "Any suggestion to change, update, modify or amend a rule needs the owner's approval").
- **DRAFT-status discipline carries from V.0 R8:** this builder's own doctrines are v0.1 DRAFT except where a row's cited source is LOCKED/BINDING. A DRAFT rule guides; it cannot HOLD a ship on its own authority.
- **Accuracy warning, carried from `context-index.md`:** the files in `02-os-context/`, `03-interdependence-context/` and `04-workflow-context/` were compiled by agents and may contain inaccuracies. Flag any divergence from code or known information; never resolve it silently in either direction.
- **External sources** are read at run time; record the commit or date read. Local app clones run stale: read `origin/main`.

**Who consults it — key.** C1 diagnose · C2 persona · C3 system design (Phase B, §L boundary check, wioms-way verdict, critic) · C4 concept board · I1 journey · I2 hierarchy · I3 ui-elements · **PF** payment-flows checkpoint · **RU** recharge-understanding checkpoint · I4 motion · I5 spec drafts · I6/I8 visual render · I7 copy · I9 values · I10 QA. On-demand: **AT** attention · **CM** comms · **LA** language · **ME** measurement · **DS** ds-steward · **BS** belief-stabilization · **LC** copy-audit. **CT** = customer-code-truth-agent (shared). Every implementation lane launch also passes this map and notebook §3; C3 reads the entries the problem touches.

Paths without a repo prefix are relative to the V1.0 folder root. `00-shared/rulebook/org-context/` is a verified snapshot of the `context/` folder of repo `wiom-tech/wiom-builder-documents`; provenance, scope, ownership and re-sync: `00-shared/rulebook/org-context/SNAPSHOT.md`. `bdocs:` = that repo, `main`, for items not snapshotted. `custapp:` = repo `wiom-tech/customer-app-kotlin`, `origin/main`.

---

## Layer 1 — Shared Wiom context (belief, strategy, objectives, boundaries)

Layer 1 is `org-context/organisation/` plus `org-context/00-global-context/`, read in the load order and precedence `org-context/context-index.md` sets, plus this builder's two UX-doctrine homes. Governed external canon: never edit it here.

| Source | Governs | Status (as the source states it) | Consulted by | Key sections |
|---|---|---|---|---|
| `org-context/context-index.md` | **The tier table** (how far each tier binds — owner ruling, 2026-10-13), load order, and which org-context file wins when two disagree | no status line; the tier table carries the 2026-10-13 owner ruling | C1, C3 (read first) | tier table; "Start here, by what you are doing"; "Load order"; "When two files disagree" |
| `org-context/organisation/WIOM_ORG_CONTEXT.md` | Org-wide synthesis for Agentic Wiom V1–V3: belief, governing objective, boundaries | "source-grounded working synthesis, not a newly approved constitution or production OS specification" (prepared 25 Sep 2026) | C0–C3 | §1 purpose and vision; §3 customer objective, CSP execution; §6 Customer OS foundations; §9 problem definition and solution choice; §10 ways of working; §11 boundaries, regression and stopping |
| `org-context/organisation/SOURCES_AND_DECISIONS.md` | Register of known source conflicts (D01–D12) and how to treat them | "Prepared 25 September 2026"; no status line | C3 | unresolved differences; maintaining authority |
| `org-context/organisation/GETTING_STARTED_CHECKLIST.md` | Owner's checklist for starting a mission. **Not a rule source** | no status line | — (orientation) | "Send these first" |
| `org-context/00-global-context/00-Wiom-Company-Context.md` | What Wiom is and is not, model truths, the tests a recommendation must pass | "Working draft, 23 August 2026." | C3, I9 | §4 model truths; §5 how to decide (the **hard limits**); §7 who is in the system (the structural boundary); §8 figures you may state |
| `org-context/00-global-context/02-Wiom-Strategic-Tradeoffs.md` | Choices already made and their cost — the **settled positions** | "Reviewed 23 August 2026." | C3 | §1–§10; "The one that governs the rest" |
| `org-context/00-global-context/01-Wiom-Market-Context.md` | Market, timing, position. Built from an investment paper — time-sensitive claims need a current check | "Working draft, 23 August 2026." | C1 | §1–§4 |
| `org-context/00-global-context/03-Wiom-Platform-Overview.md` | Orientation only; it says it is "not the authority on what exists" | "Working draft, 16 September 2026." | C1 | §2 who uses what |
| `org-context/00-global-context/Wiom-Operational-Terminology.md` | Business and product vocabulary; it wins on any **word** (`context-index.md` item 1), identifiers exempt per its rule 9 | **"v0.7, 14 October 2026"**; §10 terms UNRESOLVED; §11 says metrics are not governed here. Precedence vs `glossary.md` **unruled** (below) | C1, C3; I7, LA, LC flag-only | §8 deprecated terms; §9 collisions and identifier exemption; §10 unresolved; §11 metrics |
| `org-context/00-global-context/Wiom-System-Terminology.md` | Platform vocabulary and the **OS ownership map** (which OS owns a concept) | **"v0.7, 14 October 2026"**; §7 terms undefined, "must not be expanded"; operational terminology outranks it on shared words | C3 (to find the owning OS), I7, LA flag-only | the ownership map; §7 undefined; §9 legacy systems |
| `00-shared/skills/wiom-customer-ux/customer-adoption-doctrine.md` | **The governing document of this builder** — customer-app purpose (Access Adoption), Product Doctrine v1.0, the four Access barriers, Journey Architecture v2.0, First Recharge = acquisition event, language and visual doctrine | §2 header: "ten doctrines, ALL LOCKED (per the doc's register)"; living SoT is Ashish's Google Doc; vendored byte-identical (`_build/VENDORED.md`) | C2, C3, I1, I2, PF, RU, I7, I9, AT, CM, ME | §1 barriers; §2 ten doctrines; §4 Journey Architecture v2.0; §6 language; §7 visual doctrine + no-pressure list; "How the lanes consume this" |
| `00-shared/skills/wiom-customer-ux/SKILL.md` | Wiom UX philosophy for the customer app: brand voice, UX principles, trust building | no status line; the workflow doctrine grades "UX skill prose" ADVISORY | C2, C3 (always: problem-diagnosis §7 step 1); I1, I2, I7, I9, I10, AT, CM, LA, ME, BS |  UX principles; trust building; the workflows & funnels note |

## Layer 2 — Relevant system knowledge

### 2a Customer OS specifications — the governance layer (new in V1.0)

`org-context/02-os-context/02-customer-os/`. **Tier binding** (`context-index.md` tier table, owner ruling 2026-10-13): *"Follow them. Challenge a rule only if it is logically incoherent or conflicts with operational reality. Any suggestion to change, update, modify or amend a rule needs the owner's approval."* Find the owning OS through the ownership map in `Wiom-System-Terminology.md`, then load that OS. **Per-file status is what each header says — and two of the eight contradict their own filename: read the header, never the filename.**

| Source (file) | Governs | Status (as its header states it) | Consulted by |
|---|---|---|---|
| `wiom-cust-relationship-state-os-v2.0-locked-20260615.md` | Classifies customer relationship-state from cross-OS evidence under uncertainty. Base-State / Interpretive OS; does NOT orchestrate actions | "Version 2.0 — LOCKED", 15 Jun 2026, Satyam | C3, I1, ME |
| `wiom-cust-continuity-os-v2.0-locked-20260615.md` | ACTIVE_ENTITLED service instances across funded, unfunded and reservation continuity until RESERVATION_EXPIRED. **Recharge is the mechanism; continuity is the governed outcome** | "Version 2.0 — LOCKED", 15 Jun 2026 | C3, I1, PF, RU, ME |
| `wiom-cust-customer-management-os-v2.1-locked-20260701.md` | Customer identity and the service instance — incl. SI minted at OTP verification in `PROVISIONAL` | "Version 2.1 — LOCKED", 1 Jul 2026 | C3, I1 |
| `wiom-cust-b2i-os-v5.1-locked-20260701.md` | Booking-to-install: states S0–S15, outcomes, SI adoption at `BOOKING_FINAL_INTENT_CAPTURED` | "Version 5.1 — LOCKED", 1 Jul 2026 (AMD-B2I-SI-MINT) | C3, I1, PF |
| `wiom-cust-arr-os-v2.0-locked-20260616.md` | At-Risk Resolution: evidence-backed deterioration resolution between Medium+ AT_RISK and restored ACTIVE_ENTITLED or Closure hand-off | "Version 2.0 — LOCKED", 16 Jun 2026, Satyam | C3, I1, AT, CM |
| `wiom-cust-sq-driver-os-v2.0-locked-20260616.md` | Service Quality Driver. Base-State OS | "Version 2.0 — LOCKED", 16 Jun 2026 | C3, I1 |
| `wiom-cust-closure-os-v3.0-locked-20260622.md` | Irreversible continuity dissolution and custody finalisation under maximum power asymmetry. "Closure OS finalizes custody. It does not judge departure." | ⚠️ **"Version 3.0 — DRAFT"** (22 Jun 2026) although the filename says `locked`; v2.0 (16 Jun) is the locked predecessor | C3, I1 — cite v2.0 for what binds, v3.0 as context |
| `wiom-cust-recovery-os-v3.0-locked-20260622.md` | Open recovery obligations (workflow-stock), not customer lifecycle states | ⚠️ **"Version 3.0 — DRAFT"**, "Based on: Recovery OS v2.0 — LOCKED (June 15, 2026)"; filename says `locked` | C3, I1 — cite v2.0 for what binds |
| `org-context/02-os-context/01-csp-os/` (13 files) | The CSP-side OS specifications | per file; several "Final_Locked" | **not a customer lane's rule source.** Read only to understand a cross-app hand-off; a CSP-side change hands off to the CSP builder |

### 2b Customer principles and personas

| Source | Governs | Status | Consulted by | Key sections |
|---|---|---|---|---|
| `org-context/01-solution-context/11-Wiom-Customer-OS-Principles-WIP.md` | Principles for any customer-side change | "Working draft, 14 September 2026. Only section 9 binds" | C3 | §3 the ones that do not bend; §7 settled questions; **§9** |
| `org-context/01-solution-context/14-Customer-Persona.md` | Customer shapes (business view). Says copy/tone/interface rulings "live in the design lane" | "Working draft, 14 September 2026 … Only section 6 binds." Names and ages are placeholders | C2 | §4; **§6** |
| `01-conceptual-design-agent/skills/customer-persona-brief/references/customer-personas.md` | The design lane's persona canon: the two buying-decision shapes (Ramesh/Sunil), mental question order, usage rules U1–U5 | "Source of truth for the customer-audience persona lane, added Aug 31 2026 on Ashish Agrawal's instruction" (no lock recorded); vendored byte-identical | C2, I1 (WF-16a) | mental question order; U1–U5 (U5 = post-install extrapolation rule) |
| `bdocs:Wiom Unified Design Builder (C+I) V2.0/csp-design-builder/00-shared/rulebook/wiom-context/personas/DESIGN-STRATEGY.md` | Booking-flow strategy: the personas' origin, pillars, measurement, learnings | "A standing reference." (no status line) — **external, in the CSP builder** | C2, C3 | §1; §3 measurement; §4 learnings; §5 open questions |
| `org-context/01-solution-context/15-Wiom-Evidence-Principles-WIP.md` | How to read a number before reasoning from it | "Working draft, 16 September 2026. Only section 4 binds." | C1 | §2; **§4** |
| `org-context/01-solution-context/10-Wiom-Systems-Thinking.md` | Wiom's adaptation of Meadows' twelve places to intervene — the **method** for concept §L lens (ii) | "Working draft, 14 September 2026 … Only section 7 binds." | C3 via customer-system-design-lens | §2 where to enter; §3 how much weight the order bears; §4 the twelve; §5 limits; **§7** working rules; §8 prioritising |

### 2c This builder's own doctrines

`00-shared/rulebook/doctrines/`. All four are **v0.1 DRAFT with empty sitting records** (V.0 build decision 3). Per-row Status inside each file = the status of the row's SOURCE, cited verbatim. They guide; they cannot HOLD a ship on their own authority.

| Source | Governs | Status | Consulted by |
|---|---|---|---|
| `doctrines/Payment_Flows_Doctrine_v0.1_DRAFT.md` | How money asks are staged: Commercial Truth Pack, no-new-information-at-payment (WF-18 BINDING), confirmation gates (WF-13a BINDING), no celebration at payment (WF-22b LOCKED), total-for-duration and price-reveal timing (DRAFT), payment-state honesty, refund visibility | v0.1 DRAFT; rows carry their sources' statuses | **C3 (doctrine only)**, PF checkpoint, I1, I2 |
| `doctrines/Recharge_Belief_Doctrine_v0.1_DRAFT.md` | Model-teaching rules: what-you-pay-today before payment, cycle deferred to Welcome Internet (WF-24b LOCKED), no anchors, comprehension is behavioural | v0.1 DRAFT | **C3 (doctrine only)**, RU checkpoint, ME |
| `doctrines/Belief_Stabilization_Doctrine_v0.1_DRAFT.md` | The chat doctrine: what chat is and is not, the three permitted jobs, pinned-context precedence, the 5-point checklist, the chat-state ladder, complaint-transfer belief, basic-bubbles rendering rule | v0.1 DRAFT | **C3 (doctrine only)**, BS, I1, I3, I6/I8, I7 |
| `doctrines/Customer_Attention_Framework_v0.1_DRAFT.md` | Customer-surface attention: the surface set (chat pinned context / PN / WhatsApp / home card / in-chat nudge), the LOCKED admission constraints (adoption doctrine §7 no-pressure list + Operational Honesty), and an honest GAP map | v0.1 DRAFT — "most event classes have no ruling yet; this file exists to make AT-GAP findable" | **C3 (doctrine only)**, AT, I10 |
| `doctrines/SHARED_LOCKED_DOCTRINES.md` | Pointer list to locked canon homed elsewhere: the adoption doctrine, motion v1.0, the glossary, the Principles of Design, the Sep 8 2026 sitting record | pointer list | any lane |
| `00-shared/skills/wiom-customer-ux/chat-copy-guidelines.md` | Chat = belief stabilization, never sales; the three things chat may do; hard exclusions; pinned-context precedence; the 5-point checklist; the four chat states | "v0.1 DRAFT" — Rukmum's working guidelines, never through a sitting | BS, I7, I3, I6/I8 |
| `00-shared/skills/wiom-customer-ux/recharge-belief-model.md` | The day/week/month paradigm, anchor avoidance, total-for-duration framing, the teaching boundary | "v0.1 DRAFT" | RU, C3 |
| `ashishagrawal-iam.github.io/wiom-principles-of-design` | The Principles of Design | external, owner Ashish; read at run time | I2, I9, I10 |

### 2d Workflows — the map, the rules, and the code-read models

| Source | Governs | Status | Consulted by | Key sections |
|---|---|---|---|---|
| `org-context/04-workflow-context/USING-WORKFLOW-CONTEXT.md` | **How to read a workflow folder when choosing a conceptual design** — the one procedure written for exactly this stage: read `00-core.md` in full, follow its problem router, read 2–3 steps, respect design hazards, don't guess to fill a gap | "Status: DRAFT" | **C3** (read before any `04-` folder), I1, CT | "How to read a workflow folder"; "Which folder, and problems that cross folders" |
| `org-context/04-workflow-context/booking-fee-to-address/` | Booking after the fee is paid → address → connection request: booking groups, install date, address, cancel, fee refund. **As the code runs it today** | tier: "Open to change … as long as the change stays within `02-os-context/` and `00-`/`01-`" | C3, I1, PF, CT | `00-core.md` (router, hand-offs, unknowns); `01-actions.md`; `02-lifecycles.md`; `steps/`; `_maintainer/interfaces/customer-app-1.md` |
| `org-context/04-workflow-context/address-to-install/` | Install after the connection request: allocation, install date, technician visit, customer security deposit, install handshake, failed install | same tier | C3, I1, CT | as above; `_maintainer/interfaces/customer-app-1.md`, `customer-app-2.md` |
| `org-context/04-workflow-context/recharge-to-isp-renewal/` | First plan at install, customer recharges, autopay, grace and lapse, then the CSP's ISP renewal. **Keep a customer recharge and a CSP ISP renewal apart — different events** | same tier | C3, I1, PF, RU, ME, CT | `00-core.md`; `steps/01`–`05` (customer side); `_maintainer/interfaces/customer-app.md` (code-read, file:line) |
| `org-context/04-workflow-context/service-task-to-resolution/` | A customer's internet problem raised by app, chat, IVR or CX; restore work; escalation and platform takeover; netbox swap | same tier | C3, I1, AT, CM, CT | `00-core.md`; `steps/01`, `05`, `07` |
| `org-context/04-workflow-context/netbox-recovery/` | Pickup after a connection ends, netbox custody, the customer security-deposit refund | same tier | C3, I1, PF, CT | `00-core.md`; `steps/07-customer-refund.md`, `08-after-recovery.md` |
| `00-shared/skills/wiom-customer-ux/workflow-inventory.md` + `workflow-inventory-data.json` | **The customer map**: ~22 customer-app workflows in two evidence classes — ↻ code-verified (inherited from the CSP inventory @ `bbca195`, each profile @ its app commit) and DESIGN-STAGE (not verified against code), each with a Verification TODO | "v0.1 DRAFT" | C1, C3, CT, I1, ME | §2 at a glance; per-entry state space, terminal, funnel, gaps, cross-app handoff edge |
| `00-shared/skills/wiom-customer-ux/workflow-funnel-doctrine.md` | The customer extract of the cross-cutting workflow/funnel rules (WF-04, WF-13, WF-16, WF-18–WF-27, ST-07, ES-18, GT-30 and the new customer rows), each row citing its source | "v0.1 DRAFT" — **cite the source a row names, never the consolidated file**. Several rows LOCKED/BINDING via the Sep 8 2026 sitting; §9 and the sitting-record section are EMPTY (they belong to Ashish) | C3, I1, I2, PF, RU, BS, ME | §2 workflow structure; §3 state space; §9 (empty); the Sep 8 2026 sitting record cited from the CSP builder |
| `org-context/03-interdependence-context/README.md` | How workflows connect | **"Status: NOT BUILT. Placeholder only."** Agents must not rely on it | — | use each folder's hand-offs table (core §8) and say cross-workflow effects are unchecked |

### 2e Terms

| Source | Governs | Status | Consulted by | Key sections |
|---|---|---|---|---|
| `00-shared/skills/wiom-customer-ux/glossary.md` | English → Hindi UI terms (140+), **Usage Rule 7: रिचार्ज on customer surfaces, रिन्यूअल never** | no status line; Usage Rule 7 carries "lock ruling 2026-08-27"; vendored byte-identical | LA, I7, I5, I9, LC | term tables; Usage Rules 1–7 |
| `00-shared/skills/wiom-customer-ux/glossary-customer-overlay-PROPOSAL.md` | DRAFT proposal: नेट / नेट सेटअप / लगाना over इंटरनेट / WiFi / इंस्टॉलेशन on customer surfaces | **DRAFT, awaiting Ashish.** Advisory until locked; strings it would change carry its PC | LA, I7, LC | the proposed rows |
| `00-shared/skills/wiom-customer-ux/writing-playbook.md` · `design-rules.md` | Voice and copy patterns · component-level mobile rules | no status line; design-rules: "These rules are non-negotiable"; both vendored | I9; any lane loading wiom-customer-ux | CTA writing guide · CTAs, pages, errors, empty states |
| (see Layer 1) `Wiom-Operational-Terminology.md` v0.7 | Business/product vocabulary; wins on any word | v0.7, 14 Oct 2026 | — | precedence vs the glossary is **unruled**: see "Unruled tensions" |

### 2f App code and data

| Source | Governs | Status | Consulted by | Key sections |
|---|---|---|---|---|
| `00-shared/agents/customer-code-truth-agent.md` | Evidence of what the customer app does today (`file:line`) | lane contract | C1, C3, I-stages | its hard rules (state the copy and the age read) |
| `custapp:` repo `wiom-tech/customer-app-kotlin` (+ its backend) | Shipped behaviour — the only authority on what the app does | code | CT, LC | read `origin/main`; a local clone runs stale |
| Wiom's backend repos, read only: `wiom-tech/customer-java`, `wiom-tech/booking-service-java`, `wiom-tech/user-registry-java` | What the backend does: states, rules, errors, timings, and the data the app gets | code | CT | cite repo, file and commit |
| `wiom-tech/message-orchestrator-service`, read only | Which chat and notification messages are sent, what triggers each one, and their exact text | code | CT | cite repo, file and commit |
| The other side of a cross-app wire, read only: `wiom-tech/wiom-csp-app-apr09` (default branch `master`), `wiom-tech/Technician-App`, `wiom-tech/csp-os-yaml` (the CSP OS configuration) | What the CSP and field side do where a customer journey crosses to them | code | CT | cite repo, file and commit; a finding about a CSP or technician surface is the CSP builder's (Lane Map, last row) |

**Wiom's code repos (the four rows above, the last three added 2026-11-19).** A run reads them from a clone fetched at its start, never from a working tree with local changes, and records the commit it read. It never commits, pushes or opens a pull request in any of them. The one change a run makes is I11's build branch in the customer app's repo, never pushed. A change a design needs in another repo is raised as a flag naming the repo; it is never made, and never faked in the UI. Code shows what the system does, not why people struggle with it: it can back or disprove a belief, never replace evidence from users or the product team.
| `org-context/04-workflow-context/*/_maintainer/interfaces/customer-app*.md` | Per-step readings of the customer app's screens, actions, messages and failure states, with Kotlin `file:line` and the live experiment-arm set | compiled by agents; the accuracy warning applies — verify against `origin/main` before relying on one | C3, I1, CT | the Rows sections |
| `99-reference/evidence/data-notes/` | Funnel denominators; the pre-booking chat-data traps | working notes | C1, ME | both files |

### 2g Visual system (implementation only; lives in `02`)

| Source | Governs | Status | Consulted by | Key sections |
|---|---|---|---|---|
| `02-implementation-design-agent/skills/wiom-ds-design-lens/README.md` | **Pointer, never a copy** — the DS is vendored once, in the CSP builder, synced from `github.com/abhishekgarg-wiom/wiom-design-system` (owner Abhishek Garg) | pointer | I3, I6/I8, DS, I10 | read `csp-design-builder/02-implementation-design-agent/skills/wiom-design-system/skills/`, or the DS repo's `origin/main` |
| `02-implementation-design-agent/skills/wiom-motion/SKILL.md` | Motion doctrine plus the §9 Motion Spec procedure | "Wiom Motion Doctrine — v1.0 (LOCKED)", Ashish Agrawal, Aug 26 2026; vendored byte-identical. **It binds "the Wiom Android apps"; customer-app shipped motion has not been audited against it** | I4, I10 | §2–§6 rules; §7 ledger + defect backlog; §9 procedure |
| `02-implementation-design-agent/skills/customer-visual-render/SKILL.md` | What a review visual may show — chat-thread boards and 360×720 frames, structure and final passes | v1.0 DRAFT | I6, I8, I10 | its §3 render law; §11 `VR-` flags |

## Layer 3 — Stage guides

The rulebook is used by two procedures. The session that loads each one **is** the agent.
- **Conceptual Design Agent:** `01-conceptual-design-agent/skills/customer-conceptual-design-agent/SKILL.md` (C0–C5). Its skills: problem-diagnosis (R1–R11, question bank, formats), customer-persona-brief, customer-system-design-lens (concept §L, the boundary check against this map), customer-concept-board. Its agents: customer-diagnosis-critic-agent, customer-insight-agent, customer-copy-audit-agent.
- **Implementation Design Agent:** `02-implementation-design-agent/skills/customer-implementation-design-agent/SKILL.md` (I0–I12). Its lanes are in `02-implementation-design-agent/agents/`, plus the wiom-motion (§9), customer-visual-render and customer-apk-handoff skills.
- **Shared:** `00-shared/skills/mission-notebook/SKILL.md` (notebook §3 lists the boundary values in force); `customer-wioms-way`; `customer-code-truth-agent`.
- **Method, not rule:** first principles and the places to intervene are method in `customer-system-design-lens`. Wiom's own adaptation is `org-context/01-solution-context/10-Wiom-Systems-Thinking.md` (working draft; only §7 binds).

---

## Topic → where the rule lives (quick index)

Short file names below refer to the full paths in the layer tables.

| Topic | Look here (file · section / ID) |
|---|---|
| What the customer app is for | `customer-adoption-doctrine.md` §1 barriers, §2 ten doctrines, §4 Journey Architecture v2.0 · `WIOM_ORG_CONTEXT.md` §3, §6 |
| Customer adoption barriers (Risk / Commitment / Outflow / Effort) | `customer-adoption-doctrine.md` §1, §4 · workflow doctrine WF-04a/b, ST-08 (BINDING) |
| Money and promises | `customer-adoption-doctrine.md` §2 doctrines 2, 3, 4, 5, 10 · `Payment_Flows_Doctrine` (DRAFT; rows carry their sources) · workflow doctrine WF-18, WF-13a (BINDING), WF-22b (LOCKED) · `00-Wiom-Company-Context.md` §5, §8 |
| Recharge, validity, lapse, autopay | **Continuity OS v2.0 (LOCKED)** · `recharge-to-isp-renewal/00-core.md` + `steps/02`–`05` · `Recharge_Belief_Doctrine` (DRAFT) · WF-24b (LOCKED) |
| What a recharge is called | `glossary.md` Usage Rule 7 (रिचार्ज, never रिन्यूअल) · `Wiom-Operational-Terminology.md` (precedence unruled) |
| Booking and install | **B2I OS v5.1 (LOCKED)** S0–S15 · `booking-fee-to-address/` · `address-to-install/` · `customer-adoption-doctrine.md` §4 stage 2 (never a dead end, LOCKED) |
| Identity, service instance, multi-account | **Customer Management OS v2.1 (LOCKED)** · `99-reference/evidence/multi-account-identity-gap/` |
| Closure, exit, refunds, netbox return | **Closure OS v2.0 (LOCKED; v3.0 is DRAFT)** · **Recovery OS v2.0 (LOCKED; v3.0 is DRAFT)** · `netbox-recovery/steps/07-customer-refund.md` |
| Pause, break, continuity gaps | **Continuity OS v2.0** · **Relationship-State OS v2.0** · the inventory's pause entry (DESIGN-STAGE) |
| Net down, slow net, complaints | **ARR OS v2.0 (LOCKED)** · **SQ Driver OS v2.0 (LOCKED)** · `service-task-to-resolution/` · `Belief_Stabilization_Doctrine` complaint-transfer belief (DRAFT) |
| Chat: what it may and may not do | `Belief_Stabilization_Doctrine` + `chat-copy-guidelines.md` (both DRAFT) · `customer-ui-elements-agent` basic-bubbles rule · pinned context = truth, chat = interpretation |
| Interruptions and surface choice | `Customer_Attention_Framework` (DRAFT — expect `AT-GAP`) · `customer-adoption-doctrine.md` §7 no-pressure list + Operational Honesty (the LOCKED admission constraints) |
| Right to leave, no manufactured urgency | workflow doctrine WF-27 (BINDING) · `customer-adoption-doctrine.md` §2 doctrine 5 · paused/not-recharged is a NEUTRAL state |
| Celebration, rewards, offers | workflow doctrine T-01/WF-22b (LOCKED — one celebration state, after the net is live, never at payment) · `customer-adoption-doctrine.md` §2 doctrines 2, 3 |
| Funnels and measurement | `customer-adoption-doctrine.md` §4 (First Recharge = the acquisition event) · workflow doctrine §5 FN rows · `15-Wiom-Evidence-Principles-WIP.md` §4 · `99-reference/evidence/data-notes/` |
| Workflow states and terminals | the owning **Customer OS** (states are its vocabulary) · `04-workflow-context/<folder>/02-lifecycles.md` (exact code values) · `workflow-inventory.md` per slug |
| Process gates and locks | problem-diagnosis §4 (Gates D, C) · implementation-design-agent (Gates L, V) · workflow doctrine §8 GT rows |
| Personas | `customer-personas.md` (design canon, U1–U5) · `14-Customer-Persona.md` §6 (business view) |
| CTAs and copy | `wiom-customer-ux/SKILL.md` CTA framework · `design-rules.md` CTAs · `writing-playbook.md` · `glossary.md` |
| Motion | `wiom-motion/SKILL.md` §2–§6, §7 |
| Components and tokens | the DS lens via `wiom-ds-design-lens/README.md` → conflicts to `customer-ds-steward-agent` |
| CSP or technician surface | **not this builder's** — hand off (Lane Map's last row), `O-CSP-SURFACE` |

## What the rulebook does NOT have

Each item was checked on 2026-10-14.
- **No single "Wiom OS" document.** The OS is this set of sources, led by `org-context/`. `Wiom-System-Terminology.md` §6 is explicit: "An OS is a governed domain system with a locked specification. All OSs have services, but not all services are OSs."
- **No live Layer 1 or 2.** `org-context/` is a snapshot and can fall behind the repo. The commit each run reads is recorded in the notebook header; re-sync is a logged step (`org-context/SNAPSHOT.md`).
- **No interdependence model.** `03-interdependence-context/` says "NOT BUILT. Placeholder only." Cross-workflow effects are declared unchecked.
- **No locked Closure OS v3.0 or Recovery OS v3.0.** Both headers read DRAFT despite `locked` in the filename. v2.0 of each is the locked predecessor.
- **No locked customer attention doctrine.** `Customer_Attention_Framework_v0.1_DRAFT.md` maps the gaps on purpose; most event classes are unruled.
- **No locked workflow doctrine or inventory.** Both v0.1 DRAFT. The Sep 8 2026 sitting rulings are locked; the documents are not. §9 and the sitting record are empty.
- **No locked customer-overlay glossary terms.** नेट / नेट सेटअप / लगाना are a DRAFT proposal awaiting Ashish.
- **No post-install persona.** Renewal, pause, closure, transfer and outage moments are U5 extrapolations with zero walkthrough coverage — every post-install brief carries that as `[ASSUMPTION]`.
- **No customer-app motion audit.** Motion v1.0 binds "the Wiom Android apps"; divergences found in a customer run are new defect-backlog candidates for its §7, proposed through the CSP home.
- **No design-philosophy Google Doc text.** The V.0 capture failed; its content survives as `customer-adoption-doctrine.md`.
- **No Constitution copy** (CSP app). Not a customer rule source; read it in the CSP repo if a cross-app hand-off needs it.
- **No copy or spec authority for the CSP and technician apps.** That is the CSP builder's.

## Unruled tensions — flag them, do not resolve them

- **Terminology precedence.** `Wiom-Operational-Terminology.md` (v0.7) says it wins on any word, and `context-index.md` item 1 repeats it. This builder's Hindi UI-term home is `glossary.md` (customer-language-agent), whose Usage Rule 7 carries its own 2026-08-27 lock ruling. No ruling says which wins where they meet. A lane that meets a clash flags both files and the word, and picks neither.
- **Which "customer OS" a lane means.** `11-Wiom-Customer-OS-Principles-WIP.md` (principles, §9 binds) and `02-os-context/02-customer-os/` (the eight specifications) are different things with similar names. Cite the file, never "the Customer OS".
- **Inventory versus workflow context.** `workflow-inventory.md` (v0.1 DRAFT, this builder) and `04-workflow-context/` (agent-compiled, owner's tier) can disagree about a state or a terminal. Neither is code. A disagreement is a `CD-` question for customer-code-truth-agent, not a pick.
- **B2I version drift.** Earlier customer-side comparison work read B2I v5.0; the snapshot carries **v5.1** (1 Jul 2026, AMD-B2I-SI-MINT: the SI is minted by CM OS at OTP verification, and B2I adopts it). Any design reasoning from v5.0 is re-checked against v5.1.
