# 99 — Reference (records, not procedures)

Status: v1.0 DRAFT — awaiting Ashish Agrawal's lock.

This folder holds records: evidence and documents that rules and lanes cite. **Nothing here is a procedure.** No V1.0 agent loads these files as a skill or agent, and nothing written in them is an instruction to a lane. Read them as evidence, cite them by path, and do not write to them during a run.

**All files are byte-identical to V.0.**

## What is here

| Path | What it is |
|---|---|
| `99-reference/evidence/renewal-success-share/` (6 files) | What survives of the renewal success page + shareable रसीद run (Aug 2026), the pipeline's first end-to-end run. It is an experiment, not canon. 25 of its 30 files were deleted on 10 Sep 2026. Five stay because the Workflow & Funnel Doctrine (`00-shared/skills/wiom-design-ux/workflow-funnel-doctrine.md`) rests on them: 53 rules cite the run and 29 cite it as their only evidence, including `RD-12` (LOCKED) and `GT-20` (BINDING). Its `README.md` (`99-reference/evidence/renewal-success-share/README.md`) says to treat them as precedent-grade evidence. They are not a template and not the shape of a run. Do not delete any of them without re-sourcing or striking the rules that depend on them. |
| `99-reference/documents/ESCALATION_S0_MEASUREMENT_BRIEF.md` | The §0 data pull of the Escalation Policy Spec v0.2 (`00-shared/rulebook/escalation/ESCALATION_POLICY_SPEC_v0.2_DRAFT.md`), written as a Builder-Mode brief. It gives D-4 owners (Analytics, Customer Servicing), a 60-day window and a deadline of Sep 14 2026. |
| `99-reference/documents/INSIGHT_RELIABILITY_VS_SPEED.md` | An insight-agent report on the reliability-vs-install-speed question: 521 CSP Frontline Portal tickets, pulled on 31 Aug 2026. It is the VoC evidence behind workflow doctrine OT-07 / T-47. |
| `99-reference/documents/wiom-design-lanes.html` | Source of the "Wiom Design Lanes" webpage, synced on Sep 8 2026 to published v5.2. **It describes V.0, not V1.0**: V.0 lane names and stage numbers, and no C/I stages. The published artifact is authoritative, and its URL is in V.0's `MANIFEST.md` (`~/.claude/Wiom Design Builder V.0/MANIFEST.md`). The V1.0 lanes are in the Lane Map in each carrier and in the root `README.md`. |
| `99-reference/documents/builder-project-docs/` | The Builder Mode project folder from the shared builder-documents repo (V.0 `documents/builder-documents/builder-project-docs/`). It holds three files. `README.md` indexes the folder, which is for internal use only. `renewal-success-backend-brief.md` gives the four backend asks (SA-ENDPOINT-NEEDED-1..4) from the renewal-success run, and its own header flags its code anchors as CD-STALE. `ProblemsBrief.html` is the brief given to Builder Mode participants; open it in a browser. |
| `99-reference/documents/superseded/` (2 files) | Two V.0 files moved out of the active rulebook; no lane reads them. `wiom-company-context.md` (V.0 `documents/builder-documents/context/`) is a near-copy of `00-shared/skills/wiom-design-ux/customer-adoption-doctrine.md`: only line 5 differs, where the doctrine carries the Aug 31 routing note. The doctrine is the one home. `design-philosophies-capture-aug31.txt` (V.0 `doctrines/`) is a saved Google sign-in page with no document content: the V.0 capture failed. The source is Google Doc `112_IA9WEaSAAd2WXYOWG0X1nxT50qFv1B9jI62U6kaw`, per V.0's `MANIFEST.md`. |

## What V.0 had here that moved or was dropped

- V.0 `documents/builder-documents/context/` held company context and personas. The personas are rules and context, not records, so they now live in `00-shared/rulebook/wiom-context/personas/`. Its company-context file is in `superseded/` (above); Wiom's company context now comes from `00-shared/rulebook/org-context/`.
- The empty `wiom-terminology.md` was not carried. `00-shared/skills/wiom-design-ux/glossary.md` is the terminology home.
- The byte-identical duplicates of the escalation spec and the S0 brief in V.0 `builder-project-docs/` were not carried. Each has one home: the spec in `00-shared/rulebook/escalation/` and the brief in `99-reference/documents/`.

## Citations that name V.0 paths

Governed files keep their V.0 wording, and so do these records. For example, the workflow doctrine cites `evidence/renewal-success-share/` and `documents/INSIGHT_RELIABILITY_VS_SPEED.md` by their V.0 paths. Resolve any such path through `MANIFEST.md`'s path map (here it means `99-reference/…`), and V.0 names such as `design-run`, "stage 2" and `DESIGN_RUN_PLAN.md` through the Alias Table in the root `README.md`. Never edit the citing file or the record to fix them.
