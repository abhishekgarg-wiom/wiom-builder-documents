# affcbee77924f9f85 · scout · booking-to-install · Scope three workflows from inventory

era run · model inherit · depth 1 · parent orchestrator · 2026-10-08T09:49 → 2026-10-08T09:53
passes 1 · tool calls 18 (Bash:11 Read:7) · files read 4 · files written 0 · helpers 0 · output tokens 19085 · max context 173116 · compactions 0

Context per turn (tokens, sampled): 21k 26k 51k 54k 136k 141k 151k 159k 162k 163k 166k 170k 173k

Legend: R read · G grep · B bash · W write · E edit · SPAWN helper agent (→ its id; its own digest has the detail) · SAY assistant text · ↳ tool result of a spawn

## Pass 1 · 10-08 09:49

**Prompt:** Read-only research for planning. I will build three Wiom "workflow context folders" (design-level descriptions of how a workflow works today). I need their scope, boundaries and wording settled from existing documents. Breadth: very thorough within the files named; don't read code. ⏎  ⏎ Workflows the owner asked for: ⏎ 1. **Service (restore)**: a customer's internet problem raised and fixed by the CSP/technician (restore task). ⏎ 2. **Booking to install**, starting after the customer pays the booking fee, through to install complete. ⏎ 3. **Customer recharge to ISP plan renewal**, including the first recharge at install time, through the CSP's ISP renewal for that customer. ⏎  ⏎ Sources: ⏎ - `/Users/dmw/Claude/wiom-builder-documents/Wiom Design Builder V.0/skills/wiom-design-ux/workflow-inventory.md` and `workflow-inventory-profiles.json` (a list under `profiles`; fields: slug, name, purpose, audience, kind, built, host_workflow, wire_identity, entries, states, terminal_condition, funnel, spec_home, gaps, confidence). Relevant slugs likely include: restore-flow, restore-escalation-ladder, outage-flow, execution-blocker-reporting, customer-acquisition-booking, serviceability-waitlist, lead-allocation, install-slot-scheduling, install-task-lifecycle, install-execution-wizard, technician-job-execution, install-security-fee-payment, install-decline-exit, welcome-internet-first-recharge, renewal-recharge-habit, recharge-automation, recharge-batch-claim, dues-escalation-w7. Find any others that be

10-08 09:49 SAY I'll start by reading the named sources in parallel.
10-08 09:49 B cd "REPO/Wiom Design Builder V.0/skills/wiom-design-ux/" && wc -l workflow-inventory.md workflow-inventory-profiles.json; wc -l REPO/context/00-global-context/Wiom-Operational-Terminology.md REPO/context/00-global-context/Wiom-System-Termin
10-08 09:49 R REPO/context/00-global-context/Wiom-Operational-Terminology.md
10-08 09:49 R REPO/context/00-global-context/Wiom-System-Terminology.md
10-08 09:49 R REPO/context/02-workflow-context/netbox-recovery/00-core.md
10-08 09:49 SAY Now the inventory markdown structure and the profile entries for the relevant slugs.
10-08 09:49 B cd "REPO/Wiom Design Builder V.0/skills/wiom-design-ux/" && grep -n "^#" workflow-inventory.md | head -150
10-08 09:49 R REPO/Wiom Design Builder V.0/skills/wiom-design-ux/workflow-inventory.md @None+240
10-08 09:49 R REPO/Wiom Design Builder V.0/skills/wiom-design-ux/workflow-inventory.md @416+135
10-08 09:49 R REPO/Wiom Design Builder V.0/skills/wiom-design-ux/workflow-inventory.md @551+280
10-08 09:49 R REPO/Wiom Design Builder V.0/skills/wiom-design-ux/workflow-inventory.md @831+380
10-08 09:49 SAY The markdown truncates terminals and purposes. Let me pull the full fields from the JSON for the relevant slugs.
10-08 09:49 B cd "REPO/Wiom Design Builder V.0/skills/wiom-design-ux/" && python3 -c " ⏎ import json;d=json.load(open('workflow-inventory-profiles.json')) ⏎ P={p['slug']:p for p in d['profiles']} ⏎ print(list(P['restore-flow'].keys())) ⏎ for s in ['resto
10-08 09:49 B cd "REPO/Wiom Design Builder V.0/skills/wiom-design-ux/" && python3 -c " ⏎ import json;d=json.load(open('workflow-inventory-profiles.json')) ⏎ P={p['slug']:p for p in d['profiles']} ⏎ for s in ['customer-acquisition-booking','lead-allocatio
10-08 09:49 B cd "REPO/Wiom Design Builder V.0/skills/wiom-design-ux/" && python3 -c " ⏎ import json;d=json.load(open('workflow-inventory-profiles.json')) ⏎ P={p['slug']:p for p in d['profiles']} ⏎ for s in ['welcome-internet-first-recharge','renewal-rec
10-08 09:50 B cd "REPO/Wiom Design Builder V.0/skills/wiom-design-ux/" && python3 -c " ⏎ import json;d=json.load(open('workflow-inventory-profiles.json')) ⏎ P={p['slug']:p for p in d['profiles']} ⏎ print(type(P['restore-flow']['states']), json.dumps(P['r
10-08 09:50 SAY Key open thread: whether the money taken at install is a deposit or a first recharge. Let me search the JSON for that, plus the ISP-renewal hand-off pieces.
10-08 09:50 B cd "REPO/Wiom Design Builder V.0/skills/wiom-design-ux/" && grep -o ".\{200\}₹300 recharge.\{200\}" workflow-inventory-profiles.json | head -5; echo ----; grep -o ".\{250\}recharge_education.\{250\}" workflow-inventory-profiles.json | head 
10-08 09:50 B cd "REPO/Wiom Design Builder V.0/skills/wiom-design-ux/" && grep -o ".\{150\}300 recharge.\{150\}" workflow-inventory-profiles.json | head -3; echo ----; grep -o ".\{200\}free_internet_for_days.\{300\}" workflow-inventory-profiles.json | he
10-08 09:50 B cd "REPO/Wiom Design Builder V.0/skills/wiom-design-ux/" && python3 -c " ⏎ import json,re;d=json.load(open('workflow-inventory-profiles.json')) ⏎ print(json.dumps(d['tiers'],ensure_ascii=False)[:2400]) ⏎ print('REPROF',d['reprofiled']) ⏎ c=
10-08 09:50 B cd "REPO/Wiom Design Builder V.0/skills/wiom-design-ux/" && python3 -c " ⏎ import json;d=json.load(open('workflow-inventory-profiles.json')) ⏎ c=d['consolidation'] ⏎ S={'restore-flow','restore-escalation-ladder','outage-flow','renewal-recha
10-08 09:50 B cd "REPO/Wiom Design Builder V.0/skills/wiom-design-ux/" && python3 -c " ⏎ import json,re;d=json.load(open('workflow-inventory-profiles.json')) ⏎ P={p['slug']:p for p in d['profiles']} ⏎ s=json.dumps(P['restore-flow'],ensure_ascii=False) ⏎ 
10-08 09:53 SAY I have what I need. Report follows. ⏎  ⏎ --- ⏎  ⏎ # Scoping report: the three new workflow context folders ⏎  ⏎ **Status of sources:** the workflow inventory is "v0.1 DRAFT — NOT LOCKED" (rulings of 8 Sep are locked; the file is not, D-11). The Operational Terminology says: "Never generate downstream work from an unlocked document. State lock status when citing one." The JSON and the index disagree on confide

**Reply (end of pass 1):**

> I have what I need. Report follows.
> 
> ---
> 
> # Scoping report: the three new workflow context folders
> 
> **Status of sources:** the workflow inventory is "v0.1 DRAFT — NOT LOCKED" (rulings of 8 Sep are locked; the file is not, D-11). The Operational Terminology says: "Never generate downstream work from an unlocked document. State lock status when citing one." The JSON and the index disagree on confidence for three slugs: `lead-allocation` (index low, JSON medium), `install-slot-scheduling` (medium vs high) and `swap-self-attestation-escape` (medium vs high). In the state lists below, (S) means server-owned, (M) mixed and (C) client-derived.
> 
> ## 1. Service (restore)
> 
> **Slugs**
> | Slug | Why / profile |
> |---|---|
> | `restore-flow` (PRIMARY, CSP, built, high; 8 corrections and 7 misses on re-read) | The core flow. The backend has 7 CandidateStates; the app has 14 RestoreStates. Server-owned: PENDING_ACCEPTANCE, ACCEPTED, WORKING, ASSIGNED_TECHNICIAN, VERIFICATION_PENDING. Mixed: ESCALATED_*, CUSTOMER_DENIED, DELEGATED_*, RECLASSIFIED†. RESPOND_NOW is a client alias. **Terminal:** backend COMPLETED/CANCELLED, reached only via SUBMIT_RESOLUTION → server verification. The app collapses both into RESOLVED. |
> | `restore-escalation-ladder` (OVERLAY, host restore-flow, built, high) | escalation_tier 0, ESCALATED_CSP_ACTIVE, CUSTOMER_DENIED (S). **Terminal:** ESCALATED_PLATFORM_TAKEOVER† (S): the card leaves the feed and the CSP sees nothing more. This profile marks these states S; restore-flow marks them M. |
> | `netbox-swap` (SUB, built, high) + `swap-self-attestation-escape` (SUB, built) | Entered from the RESTORE drilldown. The swap ends on SUCCESS/FAILED. The parent task's terminal is disputed. The escape ends SUCCESS (CSP_OVERRIDE), FAILED (handed to the Wiom Ops team) or ABANDONED. |
> | `technician-job-execution` (RESTORE slice only; split ruled) | RESTORE/WORKING … RESOLVED†/RECLASSIFIED†. |
> | Shared, reference only | `task-delegation` (RECALLED exists only on restore), `threshold-attention-ladder`, `attention-ack`. `es-escalation-ladder` is not built and is doctrine only. |
> | Exclude: `outage-flow` (built NO, low, REFUTED, no state enum, no terminal) | The Operational Terminology confines **Outage** to "the multi-connection case; a single connection losing service is a **service task**… The work of handling one has no canonical task name yet — do not invent one." The only link is an "इलाके में नेटवर्क समस्या" reason chip on RESTORE cards. |
> | Exclude: `execution-blocker-reporting` (REFUTED) | Built only for NETBOX_PICKUP. Restore having no escape is ruled a **breach** (Q9), so record it as a design hazard. |
> 
> **Boundaries.** The workflow starts when a service task is created for one connection and ends at the backend terminal. The **escalation ladder belongs inside**: its host is restore-flow. **Outage detection does not.** The start is a gap: no slug profiles the customer raising the problem (customer app, Wiom CX team or IVR call). The profile only says the backend "emits a RESTORE candidate". Hand-offs:
> - RECLASSIFIED and platform takeover hand the task out to the Wiom side.
> - netbox-swap custody is shared with netbox-recovery. That folder's §8 already lists `restore-flow` as "Out | the same connection, unlinked".
> - `shifting-flow` borrows restore's plumbing and escalation_tier but sits in none of the four folders.
> 
> **Terms and conflicts**
> - Task: **Service task**. The row reads: "Customer-raised service request. | restore task | Both names are live… **Deprecated: service ticket, complaint ticket**. Banned: complaint." restore-flow's name ("service ticket"), netbox-swap ("close the service ticket") and the ladder ("ticket") all conflict.
> - `restore-escalation-ladder` is named "Complaint escalation", and the restore profile calls it the "Complaint policy class". The **Escalation** row reads: "A service task raised beyond its first responder. | Banned: complaint escalation." `COMP

