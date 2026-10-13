# Organisation context: sources and decisions

Prepared 25 September 2026. Companion to [the shared context](WIOM_ORG_CONTEXT.md).

## Contents

- [Coverage and limits](#coverage-and-limits)
- [Repository and document sources](#repository-and-document-sources)
- [Conversation coverage](#conversation-coverage)
- [Unresolved differences](#unresolved-differences)
- [Maintaining authority](#maintaining-authority)

## Coverage and limits

This synthesis extends the earlier V1 foundation with company/market/persona sources, selected Wiom strategy, growth, CSP and customer conversations, and connected Drive documents. It is not an exhaustive export of the Design, Epic or other ChatGPT projects. Available task discovery exposed recent conversations but not a complete project-wide searchable archive. Some long answers were truncated; some attachments were not retrieved. Only visible content supports this synthesis.

Sources were inspected on 25 September 2026. Dates below are source dates or provider modification dates as identified; a modification date alone does not prove a policy change. A source labelled “locked” is recorded as such; that label alone does not establish that it remains the latest deployed authority.

Direct user statements establish intent within their scope. Assistant recommendations remain proposals unless acceptance is visible. Illustrative examples are not research observations or live parameters. Partial reads are identified below; they must not support claims about unseen portions.

The actual customer/CSP/technician apps, backend services, production configuration, analytics and release systems are **not connected or verified by this context build**. Local architecture/build notes are references. The repository is a skill/context library, not those applications.

## Repository and document sources

| ID | Source | Status, inspected scope and use |
|---|---|---|
| R01 | [Company context](../00-global-context/00-Wiom-Company-Context.md), [settled strategic tradeoffs](../00-global-context/02-Wiom-Strategic-Tradeoffs.md) | Repository sources, August 2026 context; read. Purpose, ownership, hard limits and tradeoffs. Preserve their original status and scoped authority. |
| R02 | [Market context](../00-global-context/01-Wiom-Market-Context.md) | Working draft derived from an investment paper; read. Competitive explanation is an internal thesis, not fresh competitor verification. |
| R03 | [Platform overview](../00-global-context/03-Wiom-Platform-Overview.md) | September orientation; read. Illustrative app/role/domain map, expressly not current implementation authority. |
| R04 | [Customer OS principles](../01-solution-context/11-Wiom-Customer-OS-Principles-WIP.md) | September working reasoning source; read. Only its expressly binding section and settled positions bind according to the context index. Not the complete production customer OS. |
| R05 | [CSP OS principles](../01-solution-context/12-Wiom-CSP-OS-Principles-WIP.md), [CSP persona](../01-solution-context/13-CSP-Persona.md) | September reasoning/persona sources; read. Four gates, functional/emotional/social constraints, eleven reasoning primitives. Conflict with R08 is not resolved. |
| R06 | [Systems thinking](../01-solution-context/10-Wiom-Systems-Thinking.md) | September reasoning scaffold; read. Locate the actual constraint, inspect feedback and repeated human effort. Does not mandate structural redesign over parameters. |
| R07 | [Evidence principles](../01-solution-context/15-Wiom-Evidence-Principles-WIP.md), [customer persona](../01-solution-context/14-Customer-Persona.md) | September working sources; read. Exact measures, attribution limits and buying-decision shapes; not complete lifecycle research. |
| R08 | [Wiom System Architecture Reference v1.1.5 LOCKED](https://drive.google.com/file/d/1WcyUn5L9MMgkubb0cux_3czhvxNF289K/view) | Header 6 March 2026; modified 7 March. Full text fetched; opening architecture, primitives, constraints, OS map, execution and meaning sections inspected. The remainder is not treated as fully audited. Governing currency requires confirmation. |
| R09 | [Customer System Architecture Context Note](https://docs.google.com/document/d/1S3cXkYyeJKKeUolnpcV2ypQ-VYUrfxQkfZzeTPkppUk/edit) | Modified 1 May 2026; full text fetched, extensive sections inspected with some long output truncated. Evolving proposals within one document: customer reality, primitives, B2I scope and signal authority. No final merged primitive registry inferred. |
| R10 | [Wiom Problem Diagnosis Template (Final) v1606](https://docs.google.com/document/d/1dI1uhqHTYlR-3G_aSJJ7L3f5lzlOQb4yQhHP4lhYpHs/edit) | Modified 24 September; readable text inspected. Customer-world evidence and functional/emotional/social JTBD. Historical examples, numerical benchmarks and causal shortcuts are not adopted as policy. |
| R11 | [Customer App Design Philosophy](https://docs.google.com/document/d/112_IA9WEaSAAd2WXYOWG0X1nxT50qFv1B9jI62U6kaw/edit) | Modified 15 July 2026. Full text fetched; opening, comparison/new-purpose and later doctrine sections inspected; some middle output truncated. Contains successive framings in one document. Use new access-adoption direction, not every historical paragraph simultaneously. |
| R12 | [App architecture](../../skills/code-generation/app-skills/ARCHITECTURE_CONTEXT.md), [V1 architecture adapter](../../v1/governance/ARCHITECTURE.md) | Repository architecture plus previously inspected local rendering/architecture notes. Backend truth and rendering separation incorporated. Local examples marked draft are not current API contracts. |
| R13 | [CSP App Design Philosophy](https://docs.google.com/document/d/1GUpcc8GZ12PFYZgm6uiXyF7BL60KNte6e1m7y4TPGYs/edit), [local snapshot](../../v1/context/CSP-APP-PHILOSOPHY.md) | Full readable source fetched; modified 24 July 2026. Explicitly requested by owner. Operating interface, fluency, calm execution and bounded app purpose. |
| R14 | [From Market Validation to Scalable Growth](https://drive.google.com/file/d/1XfzPyLKjud3DmYCQbFjjiI28dEsaxMIR/view) | Modified 19 August; readable text inspected. Model reset, PayG, CSP capability and operating leverage. Historical financial/headcount targets omitted from current policy. |
| R15 | [Wiom Geo Planning Architecture](https://docs.google.com/document/d/18h-HHr_5qLezcQok8Vv-aG8keX8NW4GgZMFNKDKHI2M/edit) | Modified 23 September; readable text inspected. Stable planning units, address serviceability, demand/supply separation and CSP-by-zone cap. Pending choices are not production configuration. |
| R16 | [Agentic Wiom V1](https://docs.google.com/document/d/1jnfLRro52Ubrvn8OYS7Ef_KPrAVUPclFJ-FXQn-FJk4/edit) | Modified 24 September; full readable text inspected. Saved charter: input, mission ownership, authority, intervention/failure taxonomy, baseline and promotion provisions. Not evidence that the programme has already met them. |
| R17 | [System Led Execution v2](https://docs.google.com/document/d/1W1_UKQv1BColvcZkwtRVGOb9r4y1wpOHRvgnsT8TDKQ/edit) | Modified 17 January; full text fetched, opening ~13,000 characters inspected. Rule-led runtime, declared work and gaps. Historical bot/task details not assumed current. |
| R18 | [Wiom Growth Operating Model v0.4 FINAL](https://drive.google.com/file/d/1c8Qz7EouaLRa5UgKBHARaY62nfQIYI7P/view) | Modified 24 August; full text fetched, opening ~12,000 characters inspected. Run/improve obligations, attention and distinct operational outcomes. Current organisation/owners not established. |
| R19 | [UAF v1.5 with G13 amendment](../../Wiom%20Design%20Builder%20V.0/doctrines/Unified_Attention_Framework_v1_5.md), [escalation draft](../../Wiom%20Design%20Builder%20V.0/doctrines/ESCALATION_POLICY_SPEC_v0.2_DRAFT.md), [ratification capture](../../Wiom%20Design%20Builder%20V.0/doctrines/escalation-doctrine-capture-aug31.txt) | Earlier toolkit review incorporated these. Distinguish approved principles from unratified timing and deferred implementation. No claim of live cross-event enforcement. |
| R20 | [Chat Learnings Operating Note v1.1](https://docs.google.com/document/d/1zcD4tH2WAT9L2ONHJdGb_NC1aEeiQvauZLkWxEVb1Ek/edit) | Modified 12 June; full text fetched, first ~12,000 of ~13,000 characters inspected. Chatters are a selected sample; page/system repair before bot expansion. Serviceability bypass suggestion conflicts with later promise direction. |

The existing [V1 provenance register](../../v1/context/SOURCES.md) retains local-reference provenance and prior conflicts. The shared document is derived context; source status remains authoritative.

## Conversation coverage

Titles below are the retrieved titles. Private conversation links require the owner's access. Coverage is selective, not a claim to every turn or attached file.

| ID | Conversation | Coverage and what it establishes |
|---|---|---|
| C01 | [Frame agentic Wiom strategy](https://chatgpt.com/c/6ab491cf-d614-83ee-b772-520a73b14b68); [provided shared link](https://chatgpt.com/share/6ab5d9bf-27d8-83ee-b117-3357abe7cd8b) | All seven retrieved turns inspected. Owner's direction evolves to right-to-left V1 implementation, V2 diagnosis, V3 prioritisation. R16 supplies the saved charter. |
| C02 | [Structure growth model problems](https://chatgpt.com/c/6ab1e782-7d48-83ee-9c60-d51f6751a533) | All eleven turns retrieved; some long assistant text truncated. Owner statements cover fulfilled-customer reasoning, one promise truth, shared geography, change visibility and incremental economics. Reported serviceability change lacks row-level causal validation here. |
| C03 | [Evaluate CSP OS Proposal](https://chatgpt.com/c/6ab091a6-6438-83ee-8650-7fc60aa8770c) | Recent turns plus three older pages inspected; older history remains. Geo/cap direction, asset custody and unresolved liability/pool treatment. Team attachments not audited; no economics formula adopted. |
| C04 | [Define Stay Pod Objective](https://chatgpt.com/c/6aac9d28-9f7c-83e8-b6ff-db72e5391e72) | Latest fifteen turns inspected; older history remains. PayG pause, real service, handling versus network execution, one customer truth, offers versus failure obligations. An initial ninth-day parameter appears in a user statement; its current validity is unknown. |
| C05 | [Growth Strategy Feedback](https://chatgpt.com/c/6a892eda-ee08-83ee-93d0-5a5ba7d61bb2) | Latest ten turns inspected; older history remains. Different teams' outputs must connect to the same higher outcome; calls are diagnostics. Historical structures and targets not adopted as current. |
| C06 | [Growth Strategy Planning](https://chatgpt.com/c/6aab8734-cbc0-83ee-b434-15f2c376e27a) | Earlier selective read; long response partial. Expansion, penetration and CAC questions, not confirmed reorganisation. |
| C07 | [Evaluate circle notifications](https://chatgpt.com/c/6ab22402-7ccc-83ee-8c21-8be3e84081ec) | Both turns inspected; one long assistant response truncated. Owner concerns about full-page interruption/action metrics; suggested ripple is not approved doctrine. |
| C08 | [Modeling install efficiency](https://chatgpt.com/c/6aacd6fb-b000-83e8-bb7d-4784f5885a90) | Latest four turns inspected. Owner challenges causal usefulness of a forecasting model. Not used to assert a quantified installation effect. |
| C09 | Current task | Explicit mandate: common org context, customer objective/CSP agent, PayG foundation, architecture, regression prevention, conceptual design plus implementation, practical V1 and comprehensive gaps checklist. |

Other discovered personal or unrelated conversations were excluded. Project labels in prior discovery help find sources but are not evidence of reading an entire project. Provide additional key decisions by exact chat/document link; do not re-create their contents manually.

## Unresolved differences

| ID | Difference | Safe treatment and decision needed |
|---|---|---|
| D01 | March locked architecture P1–P11 and F/E/S codes differ from September CSP reasoning codes | Preserve both labelled versions; use full names. Owner must identify the governing structural canon and whether the later file is an amendment or reasoning layer. Structural changes depending on the conflict cannot pass review meanwhile. |
| D02 | Customer architecture uses evolving reality primitives and execution primitives; later customer reasoning reuses C-codes differently | Do not merge them into a new numbered canon. Obtain current customer ontology, state/obligation owners and explicitly approved primitive register, if one exists. |
| D03 | Older customer architecture wording rejects an unknown bucket; September evidence/attribution principles allow uncertainty without blame | Do not force unsupported attribution. Confirm the live contract's unknown/degraded state and applicable amendment. |
| D04 | Customer app philosophy contains old education-first and newer access-adoption framings | Use newer stated purpose for reasoning; confirm approved version for design enforcement. Do not impose acquisition teaching on existing/returning users. |
| D05 | June chat-learning note suggests provisional serviceability based on neighbour information; September direction requires one promise truth | Do not implement a bypass from the older experiment. Confirm current promise authority and degraded/no-promise behaviour. |
| D06 | January runtime doctrine rejects ad hoc human judgement; September charter grants agent solution judgement | Separate executing approved rules from designing amendments. Agent creativity does not confer production policy authority; runtime determinism does not forbid design reasoning. |
| D07 | Older diagnosis template implies coupled business/JTBD improvement confirms RCA, and supplies numerical benchmarks | Apply current evidence principles: improvement alone is not causal proof; use mission-specific evidence and thresholds. User-world understanding does not forbid investigating a known technical fault. |
| D08 | Stay discussions contain offers, a user-proposed initial day threshold and assistant exit-save recommendations | None establishes current runtime policy. Distinguish habit budget from compensation; preserve settled customer-initiated exit treatment. Confirm live clocks separately. |
| D09 | March architecture strategy examples mention ISP agreements; company model assigns the CSP's ISP relationship to the CSP | Do not infer a new Wiom ISP/infrastructure role from an example. Corporate hard limits govern; an actual change needs explicit owner authority. |
| D10 | V1 starter accepts one sentence; saved charter requires accepted problem, metric/baseline, boundaries and success/kill conditions | A short message starts intake/exploration. Resolve the contract before implementation. Unknown fields remain visible; no invented baseline. |
| D11 | Historic OS indexes claim locked versions; Drive discovery finds later versions, and code is not attached | Neither filename nor timestamp proves current authority/deployment. Build an owner-confirmed active spec/amendment/parameter index and compare to deployed code. |
| D12 | Geo proposal and discussions give thresholds, zone-count ideas and cap semantics | Keep the direction, but do not ship proposed thresholds. Confirm atom/zone schema, parameter namespace and implementation. |

## Local leverage-points source check, 26 September 2026

Found the original `Leverage_Points.pdf` (Donella Meadows, Sustainability Institute, 1999)
in Documents, plus an archived RESET text copy. Inspected the PDF opening/title and the
archive's visible text; the full Wiom adaptation was read. This is not a complete new audit
of every example in the essay. The owner explicitly requested that the framework be named
and used. The existing guide now supplies mission application and system-building prioritisation;
its blanket prohibition on naming the framework is replaced with plain-language attribution.
No private source path is required at runtime and the original essay is not newly redistributed.

## Maintaining authority

**Owner correction, 25 September 2026 (C09):** the initial synthesis framed the purpose too
narrowly around affordable internet. The owner explicitly clarified the belief in a fair world,
information as a tool for everyone's fair chance, sachetising information, internet as entry
point, PayG as the rail for further information sachets, and the “Don't settle” brand attitude.
These statements now lead the company and organisation context and the V1 foundation.
The practical brand implications are labelled as synthesis, not purported quotations or a
newly approved copy manual. This correction supersedes the narrow purpose framing; it does
not amend OS rules, customer-facing terminology or live commercial parameters.

The owner further clarified that existing models make people settle and adjust their lives;
Wiom challenges this and believes models must fit people's lives. This is recorded as a direct
owner statement. The resulting design questions and pause example are labelled practical
applications, not claims of new research or amendments to operational authority.

For each resolved difference record: decision; approving owner; date; scope; source/version; superseded rule; effective date; affected contracts/configuration; migration and regression implications. If two sources can coexist at different scopes, record that explicitly rather than choosing a winner by timestamp.

For new material, distinguish **approved rule**, **accepted direction**, **working hypothesis**, **historical example**, **observed runtime fact** and **unknown**. Current context ownership is a setup item; this document does not invent named approvers.

Raw chats are not copied into Git. Derived context can be portable without implying every linked private source will be accessible to every agent. A mission records the exact sources it actually read and any access gaps.

## Owner-directed integration, 26 September 2026

The owner requested implementation of the preceding gap assessment. Added the owner-stated
PM-WANI/shared-capacity/variable-cost model, transport independence and affordability with
curated choice; no external regulatory or current unit-economic claims were verified here.
Separated objective from desired outcome; made first principles and AI agency explicit; added
CSP delegation/exception doctrine and corresponding review checks. Existing OS authority,
primitive conflicts, PayG rights, persona uncertainty and architecture constraints remain intact.
