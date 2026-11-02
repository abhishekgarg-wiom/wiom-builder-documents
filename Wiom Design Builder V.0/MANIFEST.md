# Wiom Design Builder V.0 — bundle manifest

**Assembled:** Aug 31 2026 · **Owner:** Ashish Agrawal (Solution Design)
**What this is:** a versioned SNAPSHOT of the complete design-lane system — every agent, skill lane, doctrine, and governing document — in one folder.
**To USE it:** hand Claude the prompt in [`RUN_PROMPT.md`](RUN_PROMPT.md) with this folder's path and a problem statement.

> **This folder is the SINGLE document home** (Ashish's ruling, Aug 31 2026). It lives in two places, same content:
> - Shared: `github.com/wiom-tech/wiom-builder-documents` → `Wiom Design Builder V.0/` — the repo's old top-level agents/ · design-lane skills/ · context/ · builder-project-docs/ were removed in its favor; the team plugin (`plugin/`) symlinks agents from this folder.
> - Local snapshot: `~/.claude/Wiom Design Builder V.0/`.
>
> ⚠️ **The RUNTIME is separate from the document home.** The pipeline executes from `~/.claude/agents/` and `~/.claude/skills/` — those are the live machine, not archive copies, and must not be deleted. To evolve the system: edit the runtime homes, mirror the change into this folder, PR the repo.

## agents/ — 15 design-lane agents
diagnosis-critic (stage-0 independent check) · journey · hierarchy · ui-elements · spec-author · copy (v1.1, audience-scoped registers) · language · attention · comms · measurement · code-truth · insight · ds-steward · wioms-way · design-qa. (The two build-side agents, figma-analyst and ui-builder, were removed from this folder and the repo on Sep 30 2026 — they write and analyse code, not design. The Lane Map's last row still names them as the downstream build side.) All lane-map carriers share the identical 20-row Lane Map; rule: one agent, one question — "stop, name the owning agent, hand off."

## skills/ — the 4 skill lanes + 3 consuming skills (no development code)
- **Comms skills moved out (Nov 2 2026).** `comms-request-brief/` and `comms-solution-design/` (added here Oct 29 2026) now live in **`Wiom Experiment Builder V.0/`** at the repo root, the home for communication requests and experiments. They still read this folder's `doctrines/` and `skills/wiom-design-ux/`, and they hand off to the agents in `agents/`.
- `design-run/` — THE PIPELINE (stage 0 + 9 stages; the operator loading it IS the orchestrator). Start here to run anything.
- `problem-diagnosis/` — **stage 0, diagnose first** (added Sep 24 2026). Interviews the problem-owner from `question-bank.md` (the Wiom Problem Diagnosis Template v1606 as sections D1–D5, plus proposed additions), pushes for answers, and owns the two human gates nothing may be designed without: DIAGNOSIS CONFIRMED and CONCEPT CONFIRMED (`SOLUTION_CONCEPT.md` = the solution in words + flowcharts). **Questions live only in `question-bank.md`** — to add or alter one, edit that file and add a `CHANGELOG.md` row; nothing else changes. Checked by `agents/diagnosis-critic-agent.md`.
- `persona-brief/` — stage 1 (references/customer-personas.md = Ramesh/Sunil canon + CSP/Technician audience notes).
- `wiom-motion/` — motion doctrine v1.0 LOCKED + §9 Motion Spec procedure (stage 5). Its defect backlog (DB-1…DB-9) moved to Linear (wiom-csp-app) on Oct 5 2026.
- `wiom-design-ux/` — copy/UX doctrine home: **glossary.md** (Usage Rule 7: रिन्यूअल CSP/technician vs रिचार्ज customer), **customer-adoption-doctrine.md** (ten LOCKED Product Doctrines, four Access barriers, Journey Architecture v2.0, First Recharge = acquisition event).
  Also **workflow-funnel-doctrine.md** — v0.1 DRAFT (Sep 8 2026), NOT LOCKED: every workflow/funnel rule already in force across the system consolidated into one file (200 verified rows, §10 = 55 tensions for the sitting, §9 = empty table for Ashish's NEW rules, §13 = sitting record D-1…D-11). Nothing in it is new until §9 is filled and the sitting locks it.
  And **workflow-inventory.md** (+ `workflow-inventory-profiles.json`, the full un-truncated sidecar) — v0.1 DRAFT: the MAP of all 65 workflows across the CSP, customer and technician apps, with each one's real states (server-owned vs client-derived marked per state), terminal, funnel, spec home and gaps. The doctrine holds the CROSS-CUTTING rules; per-workflow rules attach to a slug and a state here. §7 = 12 proposed merges + 6 splits (NOT applied), §9 = 9 live shipped-vs-locked-doctrine breaches, §10 = 11 shape questions for the lock authority, §12 = empty table for per-workflow rules.
- `wiom-ds-design-lens/` — **the Wiom Design System, design half only** (foundations + 15 components; 16 skills). A generated, code-free copy: every Kotlin / Jetpack Compose section and the Compose-only `wiom-compose-layout-rules` skill are removed, everything a designer needs is kept (Figma instancing, anatomy, variants, tokens per state, surface contract, decision logic). `ui-elements-agent` and `design-qa-agent` read it. **Never edit by hand** — rebuild with `build_lens.py` after every design-system sync. The FULL design system (with code) is not a design document and left this folder on Sep 30 2026: it lives in the engineering skills area of the repo, `skills/code-generation/wiom-design-system/`, from where the `wiom-android` plugin ships it to engineers. It stays vendored canon owned by the Design System team (`github.com/abhishekgarg-wiom/wiom-design-system`, Abhishek Garg); changes go through `ds-steward-agent` as amendment proposals for him to lock.
- `wiom-design-ui/`, `wiom-figma/` — build-side consumers (COMPONENT_SPEC → Figma/code). `wiom-design-ui` holds no tokens since Oct 5 2026 (V1 tables removed after Keertika's design-skills audit). It is now only the Vyom plugin component catalog, pointing to foundations and the DS V2 component skills. Figma file of record: **Wiom DS V2** `ZPErh7YU7omdbyy2o268Qo`.
Architecture rule (locked): doctrine = skill · judgment = agent · verification = independent agent · procedure = skill.

## doctrines/
- `Unified_Attention_Framework_v1_5.md` — UAF, current consolidated copy.
- `attention-framework/` — v1.3 base + v1.4/v1.5 amendments, scenarios/flows/states, implementation plan (Android module tree and build-skill chain stripped Sep 30 2026), belief-break mockups (from the app repo's docs).
- `ESCALATION_POLICY_SPEC_v0.2_DRAFT.md` — D-0…D-6 LOCKED Aug 31 sitting (§14 = sitting record); ES0–ES5 vocabulary; §§1–13 numbers stay §0-gated until the data pull lands.
- `escalation-doctrine-capture-aug31.txt` — full text capture of the Google Doc (ID `1QQqvljEHbsdiHul3mJ2t9bfSDaMZnGPiqGYyfMA1wyc`): Escalation Doctrine v1.1 LOCKED + Policy Spec v0.1 + **Technician Positioning & Interaction Principles v1.2 LOCKED**.
- `design-philosophies-capture-aug31.txt` — full text capture of the Customer App Design Philosophy Google Doc (ID `112_IA9WEaSAAd2WXYOWG0X1nxT50qFv1B9jI62U6kaw`); source of customer-adoption-doctrine.md.
- `escalation-plan-v0.2-ladder-capture.txt` — Plan artifact text (A0–A5 ladder + five curves; ladder since renamed ES0–ES5).
- `DESIGN-STRATEGY.md` — customer-persona source (Ramesh 34 / Sunil 41 walkthroughs).
- `csp-app-repo-docs/` — the attention doctrines that live in the CSP app repo, exported from **origin/main** on Aug 31 (local clones run stale): `Banner_System_Spec_v1_1_LOCKED.md` (canonical precedence/dismissal), `BACKEND_SUPPORT_NOTIFICATIONS.md` (bell contract §1, belief breaks §2, push §3, proof moments §4), `CT_INAPP_PLAN.md` (HOME-only allowlist, suppression contexts; its six Kotlin blocks were blanked on Sep 30 2026 with line numbers kept, because doctrine rules cite this file by line), `bell-FEATURE_STATUS.md` (source-file map stripped), `BACKEND_SUPPORT_NEEDED.md` (implementation contract §2). FPN has no doc — behavior reads from code/branches via code-truth-agent.
Constitution v2.2 lives in the app repo (merged via PR #602 — read origin/main, local clones run stale).

## documents/
- `ESCALATION_S0_MEASUREMENT_BRIEF.md` — the §0 data pull as a Builder-Mode brief (D-4: Analytics/Customer Servicing, 60-day window, deadline Sep 14 2026).
- `INSIGHT_RELIABILITY_VS_SPEED.md` — VoC evidence for the reliability-vs-install-speed doctrine thread (521 tickets, Aug 31 pull).
- `wiom-design-lanes.html` — source of the "Wiom Design Lanes" webpage, **synced Sep 30 2026 to the published v5.3** (575 KB; v5.3 adds stage 0 diagnose-first and reflects the removal of development code from this folder). v5 added §07 the 200 workflow & funnel rules and §08 the 65-workflow inventory — both filterable and searchable, with every rule ID and workflow slug clickable and every chip explained on hover. **The published artifact remains authoritative** (it can be republished from another session) — always re-read it before editing, and rebuild rather than hand-editing: the page's data is a generated JSON block, produced by `build_artifact.py` + `build2.py` + `build3.py` from the inventory and doctrine. Artifact: https://claude.ai/code/artifact/c7994dcd-7c5b-4510-a052-b2e3f5dfbb92
- `builder-documents/` — the shared repo's `context/` (company context, user personas, terminology) and `builder-project-docs/` (escalation spec+brief mirrors, renewal backend brief, README). Since the Aug 31 consolidation these live ONLY here — the repo's old top-level copies were removed.

## evidence/
- `renewal-success-share/` — **an evidence extract, not a run.** The pipeline's first end-to-end execution was an experiment; 25 of its 30 files were deleted on Sep 10 2026 as uncited experiment output. Five remain because **53 doctrine rules cite this run and 29 cite it as their only evidence**, including `RD-12` (LOCKED) and `GT-20` (BINDING): `JOURNEY_MAP.md` (37 citations) · `DESIGN_RUN_PLAN.md` (23) · `MEASUREMENT_SPEC.md` (15) · `CODE_TRUTH_REPORT.md` (7) · `DESIGN_PACKAGE.md` (5). Read its README before deleting anything further.

## Reviewed, deliberately NOT included
- `~/.claude/skills/make-pages-interactive/` — generic web-page skill, not a design lane.
- App repo clones/worktrees and one-off HTML artifacts in the workspace — working files, not system pieces.
- `~/Downloads/Design Decision Principles — v2.html` — provenance unconfirmed; review before adopting into canon.
