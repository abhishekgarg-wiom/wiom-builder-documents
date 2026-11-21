# Journey Map — install-task-lifecycle trustworthy completion

Status: **PROPOSAL / ADAPTED input**, 21 November 2026. Applies only to the approved local prototype. Concept selection is authorized through MISSION_NOTEBOOK §5; historical concept status is superseded only for that selection. Backend capabilities and final design acceptance remain unestablished.

Sources: PERSONA_BRIEF §5 read first; MISSION_NOTEBOOK §3; DIAGNOSIS; SOLUTION_CONCEPT (Recommendation, Mechanism 1–7, Boundaries, Decisive unknowns); shared/TRIAL and CONCEPT_SOURCES. Boundary Map routes to UX skill, workflow inventory and profiles (`install-task-lifecycle`, `install-execution-wizard`) and workflow-funnel finding aid §§2–3. Inventory is September descriptive evidence, not current runtime authority; its merges are not adopted. Binding structural rules cited here are journey-agent R1–R5 and its output contract. UX skill's calm, benefit-before-ask and escape guidance is advisory; its optimistic reassurance examples cannot override the selected concept's truth requirements.

## 1. Entry points

| Entry | Trigger and destination | Authority / limitation |
|---|---|---|
| Existing Home install task | Authorized CSP opens task → `install-task-lifecycle-completion` at server-authorized current disposition | Inventory's canonical task entry; J-ATTENTION to attention-agent for current Home ruling. Preserve existing ordering; no new card type. |
| Existing wizard | CSP reaches actual final action or returns from required setup → same completion decision | Prior customer, binding and on-site gates remain; intended action mapping J-ACTION. |
| Reopen or foreground | Previously captured attempt exists → same task, read-only reconciliation first | Conditional durability and authorized rediscovery requirement J-RECOVERY; never automatic mutation. |
| Existing deep link / CT push / FPN | Existing task-targeted entry resolves authorized task, then same decision | Inventory reports `/task/install/{taskId}`, INSTALL_TASK_DRILLDOWN and incoming assignment FPN, not new completion notifications. J-ATTENTION / J-ROUTES for code verification. |
| Existing help return | User returns from help → same task, refresh authorized status | J-HELP: actual help destination remains unverified. |

Bell is not admitted as a new install entry; task inventory explicitly excludes it despite the wizard profile mentioning a route-shaped bell model. Banner/CT in-app are not new completion entry mechanisms. No new notification, home overlay, queue or routine call. Existing channels remain outside this change; their route/ruling verification is not assumed complete.

## 2. Screen inventory

A screen-id here is a stable decision boundary, not a container selection. Existing Home, existing help and existing prerequisites are external boundary nodes, not newly designed screens.

| screen-id | Purpose | Merge test | Concept trace |
|---|---|---|---|
| `install-task-lifecycle-completion` | CSP establishes the recorded result of the current install action and the permitted next action. | Merge local submission, receipt, uncertainty, rejection and confirmed result into the existing task context: all answer the same decision; no separate waiting or success page. | Mechanism 1–7, candidate presentation table, reopen narrative, boundaries. |
| `install-execution-wizard-rating` | CSP supplies the separately required rating when authorized. | Keep the existing distinct rating decision; recording a preceding action cannot itself satisfy this input. Reuse existing running wizard; reopened route remains conditional. | Mechanism 5 and no removal of ratings; J-RATING. |

**J-CE-FORMAT:** selected concept has no §6 CE-id ledger. References above preserve its actual headings/numbered mechanism; they are not invented CE identifiers. All app mechanism obligations map to the completion states/edges or retained rating decision. Coordinator may attach a trace ledger as an adapted artifact, without rewriting concept authority.

## 3. Flow graph

- Existing Home/task entry → completion: open exact authorized task, **forward**.
- Existing wizard prerequisites → completion `default`: current action becomes authorized, **forward**.
- completion `default` → `loading`: explicit existing submit, **forward**, one logical attempt; no extra universal confirmation step is added.
- completion `loading` → `receipt-pending` / `unknown` / `error` / `partial` / `success` / `blocked`: verified response or transport observation, **forward**. Only authoritative results enter business outcome states.
- completion `unknown`, `receipt-pending`, `offline`, `stale`, `unavailable` → `loading`: user requests supported read-only result lookup after connectivity/auth permits, **forward**; lookup is not submit.
- completion `error` → `default`: server permits correction, **back**; any replay still requires confirmed safe operation semantics.
- completion `partial` → rating `default`: authoritative remaining step and allowed route, **forward**, only where supported. Otherwise → completion `blocked`, with existing help/return available.
- rating `default` → `loading`: explicit rating submit, **forward**. Its own operation must preserve its identity; do not reuse the code operation as a rating mutation.
- rating `loading` → `success`, `error`, `unknown`, `blocked`: actual result, **forward**.
- rating `success` → completion refreshed disposition: **forward**; rating receipt alone does not invent overall task completion.
- Either screen, **every state** → existing task/work navigation: user Back/return, **escape**. Preserve unresolved identity; navigating is neither cancellation nor permission to leave the installation.
- Either screen, every unresolved/failure/blocked state → existing permitted task help: deliberate request, **escape**, conditional on verified route; never auto-call.

System Back on completion returns to its existing task/work origin; system Back on rating returns to the task completion context without resubmitting either action. Killed/reopened app re-enters through authorized task lookup. Physical site departure is not a graph edge: still-required on-site/customer guidance must remain identifiable before navigation.

## 4. State space

State names below are presentation contract proposals, **not new backend enums**. All rows inherit the navigation escape in §3. Server state, operation result, freshness and local delivery observation remain distinct fields. No deadline or status can be inferred from elapsed client time.

### install-task-lifecycle-completion

| State / category | Cause and permitted next |
|---|---|
| `default` / ready | Existing prerequisites and role permit actual action → explicit submit, existing prerequisites if needed, or escape. |
| `loading` / loading | Initial read, read-only reconciliation or explicit submission in flight. Distinguish operation kind; do not keep an indefinite spinner as the only outcome → returned disposition, `unknown`, `offline`, `unavailable`, or escape. |
| `empty` / empty | Authorized task lookup returns no usable task/result → existing work, scoped help; do not create a replacement completion attempt. |
| `receipt-pending` / partial information | Backend acknowledges receipt but supplies no authoritative business result → supported read-only check, help or escape. Never success. |
| `unknown` / uncertainty | Delivery/result ambiguous, including lost response → read-only lookup/help/escape. No actionable retry without safe contract. |
| `offline` / offline | Cannot check or deliver. Preserve whether no send was possible versus already uncertain; neither implies server rejection → reconnect then authorized lookup, help where usable, escape. No background-send promise. |
| `stale` / freshness | Source explicitly STALE → preserve last known provenance; read-only refresh/help/escape. Cannot authorize replay or overwrite newer confirmed result. |
| `unavailable` / freshness | Source UNAVAILABLE or supported lookup unavailable → help/escape or later read-only check. No false rejection. |
| `error` / proven rejection | Authoritative rejection of the precise action → permitted correction or safe retry only when established, help, escape. Terminal rejection has no retry. |
| `blocked` / blocked | Expired authorization, reassignment, cancellation, unknown schema, unverified route or unmet mandatory prerequisite → latest permitted disposition, supported prerequisite/auth recovery or help/escape. No other assignee's data. |
| `partial` / partial completion | Authoritative action recorded but required step remains → supported rating/prerequisite route, or blocked-with-help if absent. Never whole-task success. |
| `success` / success | Authoritative result attests the exact task completion meaning → ordinary existing work navigation. No compulsory extra acknowledgement. Does not imply customer confirmation, working access, activation or credited payout. |

Partial downstream side-effect failure is **not an invented actionable state**: if source cannot express it, retain unresolved disposition and J-RESULT; owning systems reconcile. Do not replay installation to fix payout, plan, binding, refund or messages.

### install-execution-wizard-rating

| State / category | Cause and permitted next |
|---|---|
| `default` / ready | Server permits remaining rating in verified route → explicit rating submission or escape. |
| `loading` / loading | Rating submission/read in flight → authoritative outcome, unknown/offline/error/blocked, or escape. |
| `empty` / empty | Rating/task context absent → completion lookup, help or escape; never fabricate context. |
| `error` / error | Proven rejection → permitted input correction, safe replay only if verified, help or escape. |
| `blocked` / blocked | No authority, changed task, unavailable reopened route or unrecognized contract → completion lookup/help/escape. |
| `success` / success | Rating itself authoritatively recorded → completion refresh or escape. |
| `offline` / offline | Cannot send/check → preserve attempt, reconnect then read-only lookup, escape. |
| `unknown` / uncertain | Rating response lost → lookup/help/escape, never restart happy-code validation. |
| `stale` / freshness | Explicit stale data → refresh/help/escape, no write authorization. |
| `unavailable` / freshness | Result lookup unavailable → help/escape or later check. |
| partial / N/A | Rating is one recorded action, not a client-calculated fraction. Any partial/ambiguous receipt is `unknown`; pending overall installation belongs to completion. |

## 5. Exits & escapes

Every applicable state has ordinary navigation escape; all nonterminal states additionally retain permitted help or read-only recovery. Success navigation does not assert operational closure of any other system. Abandoning the screen retains uncertainty; cancelling the actual installation is a separate governed action and is never attached to Back. Existing service help remains reachable when internet does not work even if task completion is recorded.

Navigation escape is not a resolution terminal. **J-CONCEPT-CONFLICT (conditional):** mechanism 7 cannot honestly terminate prolonged unresolved cases until the owning resolver and authorized recovery access after closure/reassignment are established. Do not mark this gap solved by the existence of a help link. Prototype illustrates the boundary; production build remains blocked on the authority contract.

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

Baseline became partially readable during this pass. Target `InstallationViewModelNew.kt` search shows `submitHappyCode` at 3203 and separate OTP_VERIFIED / RATING calls at 3219 / 3282; this is only targeted code evidence, not complete flow verification. `.claude/skills/android-rendering`, `docs/skills/android-rendering` and docs render/schema fallback were not found in the then-readable checkout: **J-NO-SCHEMA-DOC**; architectural allocation above is inference from lane contract and concept S8. Baseline HEAD was subsequently confirmed by the coordinator as 1f4e642c386470c9febd0cb378f1312c0f473739. Targeted read: `InstallDrilldownBody.kt:99–105` includes a RATING_PENDING handler, but `InstallDrilldownContent.kt:181–192` explicitly documents that reopened entry is withheld; primary rendering is gated at 333/365. A handler alone does not prove a reachable rating action. Parent code-truth pass must verify the complete renderer/resume chain and supersede this limited observation. No backend interface verified.

## 8. Hand-off notes

- Completion answers PERSONA §5 uncertain recording through distinct receipt/unknown/result states; repeated manual work through identity recovery; wrong site departure through remaining-step continuity; losing recovery after reopen through authorized rediscovery. Hierarchy places those meanings; copy lane owns proposed Hindi; no layout/copy prescribed here.
- Rating answers repeated work and wrongly omitted required steps through its separate authorized decision. Do not imply rating resume is shipped. Hierarchy must carry exact non-default state names above.
- Admin permissions remain server-owned, emotional detail provisional. Technician behavior is outside this CSP proposal.
- Attention/comms: no new outbound completion messages. Existing urgent service attention is not suppressed or reprioritized by this flow.

## 9. Open flags

| Flag | Owner / closing evidence |
|---|---|
| J-ACTION | Product + code-truth: identify actual targeted command and exact completion claim. |
| J-CE-FORMAT | Operator: retain adapted concept-heading trace, without invented confirmed CE ledger. |
| J-ATTENTION / J-ROUTES | Attention + code-truth: rule and verify existing Home/CT/FPN/deep-link entries; no new interruption approved. |
| J-RESULT / J-RECOVERY | Platform/task/visibility: result taxonomy, durable identity, safe replay, freshness, side-effect deduplication and retrieval across closure/devices. |
| J-RATING | Workflow/code-truth: verify running and reopened rating path; no route capability assumed. |
| J-HELP | Task owner: actual scoped help route and availability, including money failure and offline conditions. |
| J-CONCEPT-CONFLICT | Conceptual + resolution owner: conditional missing terminal/resolver continuity for mechanism 7; no fictional resolution promise. |
| J-NO-SCHEMA-DOC / J-CLIENT-LOGIC | Architecture/code-truth: renderer doctrine and actual schema/resume/persistence capability. |
| J-SOURCE-CONFLICT | Code-truth: September inventory's RATING_PENDING resume claim versus selected October workflow's missing reopened action; current code takes evidentiary precedence once fully checked. |

No production-ready verdict follows from this map. These gaps remain visible in the prototype and engineering handoff.
