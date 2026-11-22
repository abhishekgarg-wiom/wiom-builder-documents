# Journey Map — install-execution-wizard rating completion

Status: **PROPOSAL / ADAPTED input**, 21 November 2026. Applies only to the approved local prototype. Concept selection is authorized through MISSION_NOTEBOOK §5; historical concept status is superseded only for that selection. Backend capabilities and final design acceptance remain unestablished.

Revision 2: common trial scope maps the hypothetical Complete action to final `closeStep(RATING)` from existing `RateCustomerScreen`; its current Home-labelled action writes before navigation. This is a trial scope concretisation, not production owner acceptance. Happy code remains a neighbouring prerequisite only.

Sources: PERSONA_BRIEF §5 read first; MISSION_NOTEBOOK §3; DIAGNOSIS; SOLUTION_CONCEPT (Recommendation, Mechanism 1–7, Boundaries, Decisive unknowns); shared/TRIAL and CONCEPT_SOURCES. Boundary Map routes to UX skill, workflow inventory and profiles (`install-task-lifecycle`, `install-execution-wizard`) and workflow-funnel finding aid §§2–3. Inventory is September descriptive evidence, not current runtime authority; its merges are not adopted. Binding structural rules cited here are journey-agent R1–R5 and its output contract. UX skill's calm, benefit-before-ask and escape guidance is advisory; its optimistic reassurance examples cannot override the selected concept's truth requirements.

## 1. Entry points

| Entry | Trigger and destination | Authority / limitation |
|---|---|---|
| Existing Home install task | Authorized CSP opens task; continuation to `install-execution-wizard-rating` is conditional on J-RATING amendment and authorized route | Inventory's canonical task entry; J-ATTENTION to attention-agent for current Home ruling. Preserve existing ordering; no new card type. |
| Existing wizard | CSP reaches actual final action or returns from required setup → same completion decision | Prior customer, binding and on-site gates remain; intended action mapping J-ACTION. |
| Reopen or foreground | Previously captured attempt exists → same task, read-only reconciliation first | Conditional durability and authorized rediscovery requirement J-RECOVERY; never automatic mutation. |
| Existing deep link / CT push / FPN | Existing task-targeted entry resolves authorized task, then same decision | Inventory reports `/task/install/{taskId}`, INSTALL_TASK_DRILLDOWN and incoming assignment FPN, not new completion notifications. J-ATTENTION / J-ROUTES for code verification. |
| Existing help return | User returns from help → same task, refresh authorized status | J-HELP: actual help destination remains unverified. |

Bell is not admitted as a new install entry; task inventory explicitly excludes it despite the wizard profile mentioning a route-shaped bell model. Banner/CT in-app are not new completion entry mechanisms. No new notification, home overlay, queue or routine call. Existing channels remain outside this change; their route/ruling verification is not assumed complete.

## 2. Screen inventory

A screen-id here is a stable decision boundary, not a container selection. Existing Home, existing help and existing prerequisites are external boundary nodes, not newly designed screens.

| screen-id | Purpose | Merge test | Concept trace |
|---|---|---|---|
| `install-execution-wizard-rating` | CSP submits the final rating and establishes its recorded result and permitted next action. | Merge input, submission, receipt, uncertainty, rejection and authoritative result into existing RateCustomerScreen: one logical action and context, no extra completion screen. Existing Home/task detail and prior wizard stages are external boundaries. | Mechanism 1–7, candidate presentation table, reopen narrative, boundaries; final-action mapping approved for this trial. |

**J-CE-FORMAT:** selected concept has no §6 CE-id ledger. References above preserve its actual headings/numbered mechanism; they are not invented CE identifiers. All app mechanism obligations map to the same rating surface’s states and edges. Coordinator may attach a trace ledger as an adapted artifact, without rewriting concept authority.

## 3. Flow graph

- Existing running wizard → `install-execution-wizard-rating` `default`: preceding requirements satisfied and server permits rating, **forward**.
- Existing Home/task entry → same rating surface: authorized resume **forward**, only after explicit J-RATING amendment/route verification. Baseline suppression is preserved as evidence, not silently removed.
- Rating `default` → `loading`: user explicitly submits selected rating using existing final action, **forward**. Preserve rating and one operation identity before delivery; navigate only by user's deliberate escape or verified result handling.
- Rating `loading` → `receipt-pending`, `unknown`, `error`, `partial`, `success`, `blocked`: returned authoritative disposition or local transport observation, **forward**. Receipt is not success.
- Rating `unknown`, `receipt-pending`, `offline`, `stale`, `unavailable` → `loading`: supported read-only result check after authorization/connectivity permits, **forward**; no submit invocation.
- Rating `error` → `default`: server permits correction, **back**; replay remains gated by safe contract and current authorization.
- Rating `partial` / `blocked` → existing required step: authoritative requirement plus supported route, **forward**, never an automatic replay of happy code. If route missing, retain blocked disposition with help/escape.
- Rating `success` → existing Home/work: ordinary navigation, **forward**; no extra compulsory acknowledgement.
- Every rating state → existing task/work: user Back/return, **escape**; retain unresolved operation. System Back follows this same escape and must not submit, cancel or clear uncertainty.
- Every unresolved/failure/blocked state → existing permitted task help: deliberate request, **escape**; route remains J-HELP, never auto-call.
- Reopen → authorized task/operation lookup → same rating disposition, **forward**; conditional recovery contract and reopened entry amendment required.

Physical site departure is not a graph edge. Identify any still-required customer/on-site work before navigation. Navigating away is neither installation cancellation nor permission to depart.

## 4. State space

State names below are presentation contract proposals, **not new backend enums**. All rows inherit the navigation escape in §3. Server state, operation result, freshness and local delivery observation remain distinct fields. No deadline or status can be inferred from elapsed client time.

### install-execution-wizard-rating

| State / category | Cause and permitted next |
|---|---|
| `default` / ready | Existing prerequisites and role permit final rating submission → explicit submit, existing prerequisites if needed, or escape. |
| `loading` / loading | Initial read, read-only reconciliation or explicit submission in flight. Distinguish operation kind; do not keep an indefinite spinner as the only outcome → returned disposition, `unknown`, `offline`, `unavailable`, or escape. |
| `empty` / empty | Authorized task lookup returns no usable task/result → existing work, scoped help; do not create a replacement completion attempt. |
| `receipt-pending` / partial information | Backend acknowledges receipt but supplies no authoritative business result → supported read-only check, help or escape. Never success. |
| `unknown` / uncertainty | Delivery/result ambiguous, including lost response → read-only lookup/help/escape. No actionable retry without safe contract. |
| `offline` / offline | Cannot check or deliver. Preserve whether no send was possible versus already uncertain; neither implies server rejection → reconnect then authorized lookup, help where usable, escape. No background-send promise. |
| `stale` / freshness | Source explicitly STALE → preserve last known provenance; read-only refresh/help/escape. Cannot authorize replay or overwrite newer confirmed result. |
| `unavailable` / freshness | Source UNAVAILABLE or supported lookup unavailable → help/escape or later read-only check. No false rejection. |
| `error` / proven rejection | Authoritative rejection of the precise action → permitted correction or safe retry only when established, help, escape. Terminal rejection has no retry. |
| `blocked` / blocked | Expired authorization, reassignment, cancellation, unknown schema, unverified route or unmet mandatory prerequisite → latest permitted disposition, supported prerequisite/auth recovery or help/escape. No other assignee's data. |
| `partial` / partial completion | Authoritative rating action recorded but a separate required step remains → supported prerequisite route, or blocked-with-help if absent. Never whole-task success. |
| `success` / success | Authoritative result confirms this rating recorded; broader task completion is claimed only if separately attested by its owner → ordinary existing work navigation. No compulsory extra acknowledgement. Does not imply customer confirmation, working access, activation or credited payout. |

Partial downstream side-effect failure is **not an invented actionable state**: if source cannot express it, retain unresolved disposition and J-RESULT; owning systems reconcile. Do not replay installation to fix payout, plan, binding, refund or messages.

## 5. Exits & escapes

Every applicable state has ordinary navigation escape; all nonterminal states additionally retain permitted help or read-only recovery. Success navigation does not assert operational closure of any other system. Abandoning the screen retains uncertainty; cancelling the actual installation is a separate governed action and is never attached to Back. Existing service help remains reachable when internet does not work even if task completion is recorded.

Navigation escape is not a resolution terminal. **J-RESOLVER (feasibility blocker):** mechanism 7 requires the owning resolver and authorized recovery access after closure/reassignment before prolonged unresolved cases have an honest terminal. This is an explicit conditional concept dependency, not a contradiction in the selected mechanism. Do not mark this gap solved by the existence of a help link. Prototype illustrates the boundary; production build remains blocked on the authority contract.

## 6. Edge cases & recovery

- Interrupted/killed/reopened: recover same task and operation identity before deciding whether any write is legal. No local timestamp can establish acceptance.
- Repeated tap/device delivery: remain on same logical attempt; backend deduplication must cover downstream side effects, not only UI controls.
- Timeout: not rejection. A status check must never enter happy-code validation or consume its attempts. Do not retain sensitive happy-code values as the recovery identity.
- Cancellation/reassignment/permission loss: withdraw stale writes immediately upon authoritative observation; preserve only authorized unresolved-result access. Late success requires server version/order resolution.
- Out-of-order/stale result: never erase a newer confirmed result or manufacture a replacement operation. Version/freshness arbitration belongs to server contract.
- Required rating/customer/on-site work: do not announce full completion or departure permission; if reopening cannot reach rating, expose blocked disposition and help rather than restarting previous steps.
- No new fee, refund, first-plan, binding, payout or customer-message mutation may be caused by checking/reopening. Financial uncertainties require an existing human/help escape, not a repayment or duplicate-install action.

## 7. Renderer notes

Task eligibility, authoritative outcomes, remaining steps, legal actions, role scoping, freshness and next business destination must be schema-driven. Local input capture, transport observation, navigation and durable identity are presentation/plumbing candidates; **J-CLIENT-LOGIC** requires architecture review of every persisted attempt/resume mapping and any client-derived decision.

Baseline HEAD is 1f4e642c386470c9febd0cb378f1312c0f473739. `docs/CLAUDE.md`, opening “What This App Is” and Non-Negotiable Rules, supplies renderer authority: schema and data own next business actions; no client-side business computation. The former android-rendering skill tree was removed according to that document, so J-NO-SCHEMA-DOC is closed; missing historical path is not missing doctrine. Actual proposed recovery schema support remains unverified.

Targeted evidence: `InstallationViewModelNew.kt:3282` separately invokes RATING; OTP_VERIFIED at 3219 is a neighbour. `InstallDrilldownBody.kt:99–105` has a RATING_PENDING handler, but `InstallDrilldownContent.kt:181–192` explicitly withholds its reopened entry and primary rendering is gated at 333/365. A handler alone is not a reachable action. Restoring authorized access to unresolved/final rating is an explicit scoped amendment proposal requiring workflow/renderer owner acceptance before production; it is simulated only in this trial. Parent code-truth pass validates complete chain. No backend interface, runtime or device outcome verified.

## 8. Hand-off notes

- `install-execution-wizard-rating` answers PERSONA §5 uncertain recording through receipt/unknown/result distinction; repeated manual work through preserved rating and identity; wrong site departure through remaining-step continuity; losing recovery through authorized rediscovery. Hierarchy places these meanings and carries exact state names; copy lane proposes Hindi. No layout prescribed here.
- Final rating is the sole changed decision. Happy code/customer confirmation and earlier wizard stages remain prerequisites/neighbours, never auto-replayed for reconciliation. Do not imply reopened rating is shipped.
- Admin permissions stay server-owned, emotional detail provisional. Technician behavior is outside this CSP proposal.
- Attention/comms: no new outbound completion messages. Existing urgent service attention retains its priority.

## 9. Open flags

| Flag | Owner / closing evidence |
|---|---|
| J-ACTION — trial resolved | Coordinator common scope identifies final RATING command. Production owner acceptance and authoritative completion wording remain pending. |
| J-CE-FORMAT | Operator: retain adapted concept-heading trace, without invented confirmed CE ledger. |
| J-ATTENTION / J-ROUTES | Attention + code-truth: rule and verify existing Home/CT/FPN/deep-link entries; no new interruption approved. |
| J-RESULT / J-RECOVERY | Platform/task/visibility: result taxonomy, durable identity, safe replay, freshness, side-effect deduplication and retrieval across closure/devices. |
| J-RATING | Workflow/code-truth: verify running and reopened rating path; no route capability assumed. |
| J-HELP | Task owner: actual scoped help route and availability, including money failure and offline conditions. |
| J-RESOLVER | Task/resolution owner: establish terminal authority and continuity required by conditional mechanism 7. Feasibility blocker, no fictional resolution promise. No concept contradiction established. |
| J-CLIENT-LOGIC | Architecture/code-truth: actual schema/resume/persistence capability; renderer doctrine found in docs/CLAUDE.md. |
| J-SOURCE-CONFLICT | Code-truth: September inventory's RATING_PENDING resume claim versus selected October workflow's missing reopened action; current code takes evidentiary precedence once fully checked. |

No production-ready verdict follows from this map. These gaps remain visible in the prototype and engineering handoff.
