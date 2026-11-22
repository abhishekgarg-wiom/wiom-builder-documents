# A completion result the CSP can trust

Revision 2 · hypothetical conceptual trial · started 2026-11-21 11:07:10 UTC; review repairs started 11:20:20 UTC.
Shared context: f745f15917336f63b041d5d383319f42d10ec629 (verified locally). No app code, runtime, analytics or production configuration supplied. Repository unchanged. Independent v1 review found no hard failure and requested limited clarifications; v2 affected-change recheck pending. Satya retains concept selection. Concept selection and implementation are not approved.

## Recommendation

Keep completion in the existing install task. After the CSP submits, let the task explain whether Wiom has confirmed the result, whether the result is still unknown, or whether a specific action is needed. Preserve the submission across leaving and reopening the app. Resolve uncertain results through the backend before asking the CSP to repeat an action. Repeated delivery must produce one logical completion and no duplicate downstream effects.

This is a conditional recommendation for a mechanism, not a claim that today's backend supports it. If the current contracts cannot identify and reconcile a completion safely, repair that contract before presenting an actionable retry. An endless spinner or a reassuring success page cannot substitute for it.

The approved synthetic objective is to help a CSP finish confidently while keeping the installation record correct. The human approved this exploration and comparison, not this concept. There is no evidence of prevalence or a confirmed production defect. The causal hypothesis is that missing or ambiguous feedback after a delayed write causes uncertainty and repeated action; a durable, truthful result and one clear next action should remove that uncertainty without transferring record reconciliation to the CSP. It could fail if the real problem is a different completion action, inaccessible customer confirmation, or inconsistent backend records rather than delayed feedback.

## What the repository changes about the diagnosis

The supplied word “Complete” is not an established current button. The October 9 workflow describes entering a happy code and then rating the customer; the CSP app can already say installation complete at RATING_PENDING, while TAS closes its task after rating. A booking flag, connection activation, working access and credited Installation ISP Renewal Payout are different facts. The happy-code branch also reports that a booking-service timeout consumes a failed attempt, and repeated attempts can lock the task. These are source-documented hazards, not verified live failures. [S4–S6]

Consequently the first implementation check is to map the hypothetical tap to the actual supported action, task/attempt identity and completion meaning. Do not turn all these facts into a new universal “installed” flag. A task receipt means only the precise task action has been recorded. It never establishes internet works, valid customer confirmation, or payout credited. The source warns that happy-code acceptance can occur after auto-verification, so “customer confirmed” cannot be inferred from TAS success. The lifecycle summary's unconditional description of ACTIVE is qualified by step 6's unbound-device exception. We preserve that exception rather than silently choose the optimistic summary.

## Mechanism and responsibility

1. The authorized assignee submits the existing completion action once. The app immediately acknowledges the local interaction without claiming server receipt. It keeps the task and submission identity recoverable; this is presentation/transport state, not a new installation business state.
2. The task-owning backend validates actor, current assignment, prerequisites and current state, and gives the command a stable identity/result. TAS is the documented task owner; actual command ownership and interfaces must be confirmed from code. A durable command receipt is distinct from a successful business transition.
3. While the response is delayed or lost, the existing task shows that confirmation is not yet available. Repeated taps, reopening, another device and redelivery converge on the same logical operation. The backend must also prevent duplicate transition side effects, including messages and financial triggers; disabling one button alone is insufficient.
4. Recovery first obtains the result through authorized, freshness-aware backend contracts. Visibility projections stay derived from events; this concept does not authorize querying OS stores directly to construct a competing projection. Preserve LIVE/STALE/UNAVAILABLE from the Read Model Service. A stale screen must not authorize resubmission or erase a newer confirmed outcome.
5. Only the relevant authoritative result makes the completed action visible as recorded. If a separate required task action remains (for example the documented rating), show what remains without pretending the entire journey ended. The source explicitly reports no CSP card/banner action at RATING_PENDING: rating in the running wizard does not establish a usable reopened route. Resume a supported rating route only if verified; otherwise restoring access is a conditional scoped change requiring renderer/workflow support, not an assumed existing capability. Do not infer that the CSP may leave the customer's home from a recorded submission alone.
6. If the server establishes a correctable rejection or confirms it did not accept the operation, show its permitted next action. A transport timeout is an unknown result, not rejection. Retry only under an established safe replay contract and currently valid permissions; otherwise refresh/check status and retain access to the existing help route.
7. Persistent unresolved cases belong to the system that can reconcile the record. Keep the existing task reachable and necessary help available. Do not promise a callback, automatic repair, background polling, timing, or an assigned resolver until those mechanisms exist. Before build, name the terminal resolving authority and governed stale-work handling. Verify ownership and authorized access to unresolved results even when the Home task closes or is reassigned; loss of assignment must not lose the unresolved command or expose the next assignee’s data. No new escalation ladder is proposed.

Candidate presentation meanings, not final copy or backend enums:

| Situation | Truth to communicate | Next action |
|---|---|---|
| Tap captured, delivery unconfirmed | Confirmation is not available yet | Wait briefly or return to existing work; retain this task |
| Server receipt only | Request received; result pending | No duplicate completion action; refresh through supported mechanism |
| Response lost or app reopened offline | Result cannot currently be checked | Reconnect/check status; do not claim failure or clear work |
| Confirmed task action, another required step remains | This action recorded; name remaining step | Existing permitted next step |
| Authoritative task completion | Completion recorded for this task | Existing navigation to work; no extra mandatory acknowledgement |
| Proven rejection | Specific verified reason and permitted remedy | Correct/retry only as authorized; preserve entered work where allowed |
| Cancellation/reassignment/conflicting state | Latest authorized outcome or unresolved conflict | Withdraw stale write action; use existing scoped resolution path |
| Prolonged uncertainty | Still unconfirmed; no invented deadline | Existing task-specific help; system reconciliation under confirmed ownership |

Leaving this screen is different from leaving the installation. Before navigation, retain visible guidance about any required customer/on-site step; an unconfirmed result never establishes that the CSP can depart. Navigation itself must not cancel the submission or imply completion. Illustrative path: the response is lost → the task says confirmation is unavailable and identifies any still-required on-site step → the CSP leaves the screen, with the task still discoverable through authorized existing navigation → reopening restores the same submission and obtains its outcome → either show the confirmed action plus any supported remaining step, or retain “unconfirmed” with the currently permitted status/help action. This is a conceptual path, not tested copy, a new queue, or a promise of an existing resume endpoint. If permission has changed, show only the permitted disposition and resolution route, not another assignee’s work.

Read-only status checking must not re-enter the happy-code validator or consume attempts. Automatic replay is prohibited until it is proven safe, especially for that branch. The proposal does not remove customer confirmation, ratings, binding gates or cancellations, and does not declare their current design correct.

## Why this should work for people

The owner-operator needs a recognizable fact and action while standing with the customer, not an explanation of backend services. Use short local-language labels, familiar task layout and calm factual wording. The Admin receives the same operational clarity within existing authority; the Admin persona's emotional detail is extrapolated. Neither sees controls they cannot use. Technician behavior is a neighboring surface to verify, not assumed identical to the CSP app. [S3,S5]

For both customer buying shapes, accurate limited claims preserve trust: the first-time buyer gets no unsolicited technical detail; the comparer can rely on a checkable result. Applying these buying personas to post-install confidence is extrapolation. No new customer message, payment collection, price explanation or payout promise is introduced. In particular, a customer who still has no working service must retain the existing service route even if the installation task is recorded.

The four CSP design tests are provisionally met at concept level: customer truth is preserved as volume grows; the same rules apply across CSPs; record uncertainty and repeated manual work are borne by the platform rather than the business; neutral status does not embarrass or blame the CSP. Whether this actually reduces work and scales requires validation.

## Alternatives and tradeoffs

| Alternative | Benefit | Cost/risk and decision |
|---|---|---|
| Longer spinner, better text and temporary double-tap prevention | Small surface change; may handle short latency | Cannot resolve lost response/restart/multiple devices or duplicate downstream effects. Use as feedback inside the recommendation, insufficient alone. |
| Remove the last completion/rating step and complete from upstream evidence | Removes a redundant action if truly redundant | Changes the meaning/owner of completion, may weaken customer confirmation or mandatory outcome capture. Evidence is insufficient; do not select without mapping the real step and appropriate owner decision. |
| Repair event delivery and reconciliation upstream, leaving the interface unchanged | Necessary if records themselves diverge; helps all consumers | A correct backend can still leave a CSP unsure on a weak network. Fold required contract repair into the recommendation; wider historical defect repair is a separately bounded project. |
| Add a notification or support callback after every completion | Visible follow-up outside the screen | More attention, duplicate channels, manual cost and possible false assurances; does not fix write ambiguity. Reject as routine mechanism. |

The selected leverage is information flow and feedback around a delayed action, backed by safe rules for command handling. It is not an attempt to alter company goals or repair every install defect. Smallest sufficient implementation could reuse existing receipt/status contracts; if they do not exist, effort is materially larger.

## Boundaries and neighbours

The existing task detail and its Home card own task execution. Preserve their stable structure and backend ordering. No extra queue, Home overlay, app-wide completion banner, interrupt or new push is justified. Existing payout pushes and urgent service attention retain their owners. Task-specific help stays near the action. Local presentation may record “submission unconfirmed”; business eligibility, transition, priority, freshness and escalation decisions stay server-owned. [S7–S9]

Installation correctness includes downstream effects, not merely one database row. Read-only reconciliation must not recreate accounts or first plans, redeploy a Netbox, trigger another payout or refund, or re-emit customer completion messages. Cancellation, reassignment and late success must be resolved by owning systems and their version/order rules. A cancelled task does not prove an uninstalled connection or unpaid CSP. [S4,S6]

Neighbour examination: inspected install core handoffs, upstream setup, handshake and install task lifecycle; inspected draft interdependence H01–H06 for navigation. Those expose first-plan/access timing, payout verification, binding/pickup, cancellation/refund and post-install service intake risks. Counterpart workflow cores and their full OS contracts have NOT been verified in this draft; no claim of end-to-end regression safety. Their code and routed counterpart sources are required before changing mutations. Existing defect repairs outside safe completion submission are not silently included.

Cash-flow fit and platform ownership are preserved: no charge, lock-in, collection burden or new ISP role. Scale strain is status retrieval and reconciliation load, not calls per install. Bharat fit depends on low-memory Android, weak data, accessible local wording and restart recovery. Automation fit depends on an actual resolver, not a promise of one. Brand sources include conflicting general celebratory examples and CSP execution persona constraints; use truthful restrained concepts now and confirm current copy/design-system canon before final wording. No visual tokens, layout spec or final Hindi copy are claimed approved.

## Cost, evidence and decision criteria

Costs shift from CSP re-tapping/checking/support to engineering: command-result durability, safe replay, authorization, reliable delivery, event reconciliation, compatible rendering and observation. Ongoing costs include storage, status checks and genuinely unresolved exception handling. Reuse existing capabilities first; backend and old-client compatibility dominate uncertain effort. No defensible cost estimate or financial uplift is available.

Candidate measures below require analytics-owner semantics before use; they are proposed study definitions, not existing canonical metrics or measured results.

- Comprehension: among tested slow/lost-response/reopen scenarios, share where CSP correctly states recorded/unconfirmed/rejected status and next action without prompting. Test owner-operators and Admins separately; include small-screen Hindi use. Also observe wrong certainty and departure decisions.
- Correctness cohort: include each distinct logical completion intent at its first locally captured submit event, before the network outcome is known, keyed to its install task and business attempt. Multiple taps, device retries and transport deliveries of that same intent are not new cohort members. Cross-device identity and durable local capture/upload must be verified before study execution; otherwise cohort completeness cannot be claimed. Keep every included intent in the denominator, including unknown, offline, restarted, cancelled and reassigned outcomes. At a predeclared observation cut, report separately: confirmed completion with one valid effect; valid cancellation; valid reassignment/supersession; verified rejection; unresolved/unknown; and incorrect or duplicate effects. A valid cancellation or reassignment is neither successful completion nor automatically an error. The primary safe-resolution measure is intents with a verified correct terminal disposition and no duplicate effects divided by all included intents; report completion share and unresolved share alongside it. Any completed intent requires exactly one valid logical completion and no duplicate downstream effects. Do not improve the result by retrospectively dropping unresolved or cancelled intents. Exact canonical semantics, observation window and identity mapping remain analytics-owner prerequisites.
- Confidence with burden: time from first tap to correct understanding and permitted next action; avoid improving this by hiding unresolved work. Track re-submissions, routine status calls and unresolved-case age as diagnostics.
- Customer and system guardrails: false-success displays, lost completions, consumed code attempts from transport errors, unauthorized replay, duplicate plan/payout/refund/message effects, unresolved conflicts, blocked usable service and interruption of urgent service work. One observed false-success or duplicate financial mutation is a reason to stop the candidate and repair, not average away the case.
- Compare like-for-like app versions, network conditions, roles and booking groups; keep eligible attempts as denominator including app restarts and offline cases. Establish baseline and sample/window from observed volume with the measurement owner; no invented target, window or impact. A comprehension prototype can test the causal step, not operational correctness. Later controlled exposure with suitable comparison is needed for outcome attribution.

## Decisive unknowns and human decisions

Not asked during this run; none answered or invented. The synthetic objective is sufficiently accepted to recommend a concept. Only these decisions block dependent commitments:

1. Product/installation owner: map “Complete” to the intended action and approve the exact scope of the user-facing completion claim. Then choose this concept or an alternative. No requirement for the user to re-enter shared context.
2. Task/platform owners: establish safe operation identity, replay/result lookup, expiry/retention, cancellation ordering, permissions across assignees/devices, event side-effect deduplication and response taxonomy. Read deployed code and app schemas, not library examples. If safe replay is absent, repair it before exposing retry.
3. Visibility/task owners: identify allowed receipt versus event-projection interfaces and freshness semantics. A new truth kind or an OS amendment needs its owner's approval. Do not invent such a state in the app.
4. Resolution owner: name actual system/authority for durable unresolved commands and the existing help/escalation route and policy. Until then no promise that “Wiom is fixing it” or deadline is justified. This blocks build readiness, not conceptual comparison.
5. Research/analytics and product owners: verify the problem's prevalence, baseline, meaningful success criterion and acceptable load/response window. It remains a hypothetical test.
6. Design owner: confirm current IA, renderer capability, tokens, voice and final wording. Preserve the discovered ownership/attention constraints meanwhile.

Implementation must exercise slow response, receipt without completion, success response lost, repeated taps, multiple devices, killed/reopened app, offline before/after send, stale schema/read model, expired credentials, reassignment, cancellation race, genuine code rejection, out-of-order events and downstream retries. Verify neighbouring service priority, first-plan, payout, custody and refund effects against actual contracts. These are required checks, not tests run.

## Completeness at this revision

Complete: bounded recommendation, meaningful alternatives, mechanism, state/receipt distinctions, responsibilities, persona and strategic fit, primary boundaries, documented hazards, cost direction, proposed measures, decisive unknowns and implementation checks. Source investigation is limited as declared below. No prototype or user comprehension session was run; conceptual presentation examples do not require production UI artifacts.

Independent v1 review: no hard failure; limited conceptual repairs requested. Revision 2 clarifies the missing reopened rating route, screen navigation versus on-site departure, stable measurement cohort, and resolver continuity under closure/reassignment. These repairs are author changes, not a passed recheck.

Pending: independent affected-change recheck of this exact revision; human concept selection; current action mapping, technical feasibility and named resolver; full counterpart contract verification. Therefore verdict is DRAFT — V2 RECHECK PENDING, not verified-ready, accepted, buildable, released or outcome-proven.
