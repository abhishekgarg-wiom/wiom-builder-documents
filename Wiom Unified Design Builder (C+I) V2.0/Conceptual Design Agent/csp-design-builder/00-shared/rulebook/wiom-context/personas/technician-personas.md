# Wiom Technician Persona — Deepak

**Audience: TECHNICIAN** (one of the three user types: CSP · Technician · Customer). Source of truth for the technician-audience persona lane once locked — **v1.0 DRAFT, awaiting Ashish Agrawal's lock** (drafted Sep 14 2026 on his instruction). Answers the open item recorded in csp-personas.md's lock footer ("Technician persona doc still missing") — without claiming to close it until lock. **While this doc is DRAFT, the Technician Positioning & Interaction Principles v1.2 (LOCKED) outrank it wherever both speak.**

**Provenance:** Four layers, strongest first. (1) **Technician Positioning & Interaction Principles v1.2 — LOCKED**, inside the Escalation Doctrine Google Doc (ID `1QQqvljEHbsdiHul3mJ2t9bfSDaMZnGPiqGYyfMA1wyc`, export lines 362–698, §1–§13 + Closing Principle) — the binding authority on what the technician is and what may reach him. (2) **App/code truth** (`wiom-csp-app-jul28`): Constitution v2.1 §3 Fluid Node, the CSP app's hard TECHNICIAN-login rejection (AuthRepository.kt:49–51), the delegation state machine (sc_restore_v2.md: ASSIGN_TECHNICIAN → 3 app states, RECALL_TASK), executor assignment (`GET /home/executors?skill=INSTALL`, auto-assign-self), masked calls (`called_party=TECHNICIAN`, numeric `executor_id`), and the install spec's "run by the CSP (or their field technician)" (Install_Flow_VS_v2.2.0:37). (3) **Escalation Policy Spec v0.2** audience scope: "TECHNICIAN — no escalation policy may exist, by locked design"; the ES0–ES5 ladder has no technician rung. (4) **The record's verified silences**: zero technician-authored tickets, quotes, interviews, or research exist anywhere in the reviewed record (bug ledger, VoC lane, TAS sheets, DESIGN-STRATEGY — which names technicians only as an ops cost category). "Deepak" is a placeholder — the shape is the canon, not the name. One shape only, because the record supports exactly one.

**What this is — and is not.** This is an execution persona at an even purer grade than the CSP's: Deepak does not own the claim, the money, the commitment, or the customer — he owns the work. He is **not an accountability target** (Wiom never supervises, scores, or pushes at him), and he is **not a smaller CSP** — importing CSP fears wholesale is the specific mistake this doc exists to prevent. Its defining honesty: **no technician has ever been heard on the record.** Every authority and context claim below is [SOURCE]d; every piece of inner texture — fears, motivations, register — is [ASSUMPTION], pending a field-listening pass.

**Product context he lives in:** A Fluid Node working under a CSP firm node — "independent in execution, not in economics" (Constitution §3). His app is an **Execution Workspace** (task details, navigation, checklist, proof submission, inventory support, execution chat, task timers — v1.2 §6): no wallet, no SLA, no earnings, no delegation authority, by locked design. The CSP app rejects his login in code; the CSP App is the accountability-and-control workspace *about* him (workload, status, performance analytics — surfaced only to the CSP, never to him). Wiom reaches him **pull-only**; push reaches him only from his CSP (Work Delivery, or Delegated Automation under a CSP-controlled *binding* volume ceiling). The customer may talk to him for task-execution logistics only — a window that opens when execution begins and closes when the task completes. Economics flow through the CSP; a technician lottery mechanic exists in Wiom's world (taught to CSPs in Pathshala) but nothing on record surfaces earnings to him in-app. Device and language: assume CSP-class budget Android, Hindi-first — [ASSUMPTION: brand guardrails apply to the Technician App by name, but no technician device research exists].

---

## Deepak — the field technician

The person at the customer's door with the ladder, the wire spool, and the NetBox. He receives a task, drives to an address, executes exactly the work the system defined, submits proof, and moves on. In shipped Hindi copy he is named plainly — *टेक्नीशियन नियुक्त* — while the English register softens him to "Team"; a naming ruling is pending. Some days he works his own task list; on CSP-run installs he may be handed the CSP's own phone to drive the 31-screen wizard under a session that isn't his.

| Dimension | The shape |
|---|---|
| **Owns** | Execution, only: receives tasks, executes, updates state, submits proof. Never — customer commitments, the customer relationship, commercial decisions, service promises, escalation outcomes, or operational accountability to Wiom. Delegation changes execution, never accountability. [SOURCE: v1.2 §2–§3; Constitution §3] |
| **May be told (pull)** | Anything that improves execution, while he's voluntarily in a task: address, navigation, checklist, inventory required, customer unavailable, NetBox missing, ETA/countdown, proof required, task completed by another technician. Pull costs no Attention Capital. [SOURCE: v1.2 §4A] |
| **May be pushed (CSP only)** | Work Delivery (assignment / reassignment / cancellation) and Delegated Automation the CSP configured ("15 min before appointment", "upload proof reminder") — every automated message visible to the CSP, under a binding per-technician ceiling. Wiom never independently pushes, calls, WhatsApps, badges, or sounds at him. [SOURCE: v1.2 §4–§5, §12] |
| **Reads like** | Assume Annu Bhaiya's register — spoken Hindi, see → recognize → act, one word one meaning — until evidence separates them [ASSUMPTION — the Vikas pattern; no technician literacy/language research exists]. |
| **Candidate fears** (ALL [ASSUMPTION] — zero recorded voice) | Blame rolling downhill for a failed install he executed but doesn't own · a blocker at the door with no one to tell (v1.2's knowingly-accepted latency gap: blockers route to the CSP, not Wiom) · arriving to a locked door / landlord refusal (DESIGN-STRATEGY's open ops question) · being judged by analytics he never sees (derived from §7's CSP-only analytics). Candidates for field validation — never cite as facts. |
| **Will not** | File an escalation (no rung exists, by locked design) · see SLA, wallet, or earnings surfaces · make or vary a commitment at the door (pricing, refunds, complaints, policy stay with the CSP) · be supervised by Wiom through his app. [SOURCE: Policy Spec v0.2 audience scope; v1.2 §3, §6, §8] |

**Two working contexts, both in scope:** (a) his own Execution Workspace app; (b) **the borrowed phone** — the install spec says the wizard is "run by the CSP *(or their field technician)*", so Deepak hands-on operates CSP-app surfaces under the CSP's session [SOURCE: Install_Flow_VS_v2.2.0:37]. Design consequence: mid-install surfaces may be read by someone who is *not* their addressee — copy that assumes the reader owns the commission or the batch will be read by someone who owns neither.

## The mental question order (the load-bearing artefact)

The workspace inventory (v1.2 §4A/§6) tells us which questions the system already answers — their existence is [SOURCE]d; their *ordering* is [ASSUMPTION] pending field listening.

| # | Deepak asks |
|---|---|
| 1 | *आज कौन-सा काम मिला?* — the assigned list is the day |
| 2 | *कहाँ जाना है?* — address, navigation, route |
| 3 | *क्या लेकर जाना है?* — inventory, NetBox, checklist |
| 4 | *कब तक पहुँचना है?* — ETA, countdown, appointment window |
| 5 | *अंदर कैसे मिलेगा?* — availability, access, arrival coordination (the scoped customer-contact window) |
| 6 | *हो गया — सबूत क्या दूँ?* — proof submission, completion |
| 7 | *अटक गया — किसे बताऊँ?* — blocker reporting, to the CSP |

## Where the doctrine and the record conflict (standing tensions — flag, don't adjudicate)

| Tension | One side | Other side | Status |
|---|---|---|---|
| Wiom push to technicians | v1.2 §12: Wiom-originated push → technician ✗ | July 2026 offer-education ran a CleverTap campaign to technicians (id 1784203536, CT impression = shown) | Campaign predates the v1.2 lock era on record — needs a ruling before any future tech campaign [flag] |
| His name in copy | Hindi: *टेक्नीशियन* (नियुक्त / उपलब्ध नहीं) | English: "Team assigned" / "Team unavailable" | Naming ruling needed before technician-facing copy exists — do not inherit the CSP-side English softening [flag] |
| Blockers at the door | Execution reporting routes to the CSP (v1.2 §9) | Real-time field blockers may need Wiom Ops directly | Knowingly accepted latency gap; Execution Blocker Policy deferred — owner + date to be named by Dhruv (Systems Owner) [SOURCE: v1.2 §9] |
| His earnings | Lottery mechanic exists, taught to CSPs (Pathshala pa_002) | His app shows no earnings, by design | How economics reach him is unrecorded — [flag] |

## Usage rules for the persona lane

- **U1 — The four-question gate is mandatory.** Every technician-facing feature answers v1.2 §13 before it exists: does it improve execution or transfer accountability? Is Wiom displaying or independently claiming attention? Who originated the communication? Does it strengthen the CSP's management of delegated work, or bypass the CSP? No grandfathering.
- **U2 — While DRAFT, v1.2 outranks this doc** wherever both speak. After lock, this doc is the persona authority and v1.2 remains the interaction-boundary authority — they answer different questions.
- **U3 — No recorded voice.** Every fear, motivation, and register claim here is [ASSUMPTION] pending a field-listening pass. A Persona Brief citing this doc must carry those tags forward — never harden them into facts.
- **U4 — He is not a small CSP.** The CSP's money fears (सबूत कहाँ, कमीशन पक्का) are NOT his — he holds no cash and no claim. His exposure is time, effort, and blame [ASSUMPTION]. Importing CSP texture without tags is the named failure mode.
- **U5 — Scope.** The delegated field installer working under one CSP firm, in both contexts (own workspace + borrowed CSP phone — the latter [SOURCE]d). Multi-CSP fluidity is unknown. Escalation and accountability surfaces are permanently out of scope by locked design, not by this doc's choice.
- **U6 — One word, one meaning.** Same repetition-learner assumption as the sibling personas [ASSUMPTION]; term changes route via language-agent's glossary channel — starting with the टेक्नीशियन-vs-Team ruling.

---

*Open at lock:* the field-listening pass — this doc's biggest gap is that no technician has ever been heard on record; every inner-texture claim awaits real voices · the CT-campaign vs no-push tension ruling · the टेक्नीशियन/Team naming ruling · the Execution Blocker Policy (owner + date from Dhruv) · multi-CSP fluidity · how economics/lottery outcomes actually reach him.
