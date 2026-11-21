# Two agent approaches: one CSP task

Synthetic trial, 21 November 2026. Review material, not deployed product or approved policy.

A CSP submits the last installation step, but a slow connection leaves them unsure whether it worked. We wanted a clear, truthful next action without duplicate records, false success, extra calls or a new workflow. Code inspection narrowed implementation to the final customer-rating submission.

Both conceptual approaches favoured recovering the result of the **same attempt** before allowing a safe next action. A durable backend job was an alternative only if evidence justified it. Both implementation authors received that same selected concept and app revision.

**Finding:** the four-pillar approach reached a usable draft sooner. Both first prototypes had recovery defects. Independent review and repair were necessary for both. Both repaired prototypes received a coarse 8/10 AI-review judgment; that is not proof of customer benefit or production readiness.

## Open the work

- [Readable comparison report: scores, time, tokens, repairs and limitations](implementation/REPORT.md)
- [Interactive report](implementation/comparison.html)
- [Original prototype](implementation/original/prototype.html) and [engineering guidance](implementation/original/ENGINEERING_GUIDANCE.md)
- [Four-pillar prototype](implementation/new/prototype.html), [engineering guidance](implementation/new/IMPLEMENTATION.md) and [copy](implementation/new/COPY.md)
- [Original conceptual recommendation](conceptual/original-approach/REPORT.md), [concept A](conceptual/original-approach/SOLUTION_CONCEPT_A.md) and [alternative B](conceptual/original-approach/SOLUTION_CONCEPT_B.md)
- [Four-pillar conceptual solution](conceptual/new-approach/concept-v2.md)
- [Common implementation input](implementation/shared/TRIAL.md)
- [Original independent final recheck](implementation/review-Y/RECHECK.md) and [four-pillar final recheck](implementation/review-X/RECHECK.md)

GitHub displays HTML source; it does not run these prototypes. Download the branch using **Code → Download ZIP**, unzip it, and open `review-artifacts/2026-11-21-design-agency/implementation/comparison.html` in Chrome. Keep the folders together so its links and images work. Alternatively download either `prototype.html` using GitHub's **Download raw file** button and open it locally; each prototype is self-contained. These are local simulators, not live app connections. Use their scenario controls to compare the same case in both.

## Agents used

- [Four-pillar agents and entry instructions](../../wiom-v1/agency-design-pilot/README.md)
- [Four-pillar conceptual mandate](../../wiom-v1/agency-design-pilot/conceptual/AGENT.md)
- [Four-pillar implementation mandate](../../wiom-v1/agency-design-pilot/implementation/AGENT.md)
- [Original conceptual package](../../Wiom%20Unified%20Design%20Builder%20%28C%2BI%29%20V2.0/Conceptual%20Design%20Agent/)
- [Original implementation package](../../Wiom%20Unified%20Design%20Builder%20%28C%2BI%29%20V2.0/Implementation%20Design%20Agent/)
- [Comparison protocol](../../wiom-v1/evaluations/DESIGN_AGENCY_COMPARISON.md)

## Conceptual stage effort

| Observation | Original | Four-pillar |
|---|---|---|
| First conceptual draft/options | 14m27s | 4m40s |
| Recorded reviewed/repaired endpoint | About 33 minutes | 14m27s |
| Estimated visible lead input through first draft | 100k–125k tokens | 90k–110k tokens |
| First-draft artifact output estimate | 12k–18k tokens | About 6.1k tokens |

Original elapsed time includes a stalled browser preview of about 6m39s. Additional original specialist work has partial accounting, including 47.9k visible input and 7k–9k output; this is not a complete total. Conceptual repair and later review are not all included in the first-draft estimates. See the [original record](conceptual/original-approach/REPORT.md) and [new record](conceptual/new-approach/run-record.md). Implementation accounting is in the main report. Never treat these ranges as exact billed tokens or calculate precise cost savings from them.

## How to interpret this archive

- Library baseline: `wiom-tech/wiom-builder-documents` at `f745f15917336f63b041d5d383319f42d10ec629`.
- App baseline: `wiom-tech/wiom-csp-app-apr09` at `1f4e642c386470c9febd0cb378f1312c0f473739`. The app clone is not included or modified. `APP_BASELINE` and `LIBRARY_BASELINE` in historical records refer to these checkouts.
- Personal machine paths were replaced with portable labels. Historical local evidence references are provenance, not promises of downloadable files. Final prototype bytes are unchanged; hashes are in [PROTOTYPE_SHA256.json](PROTOTYPE_SHA256.json).
- Included: concepts, specs, copy, timing records, review findings, targeted test results and screenshots. Excluded: raw chats, app clone, redundant prototype snapshots, local runner scripts and repeated font/source assets. Original prototype embeds its fonts.
- Historical records retain their status at the time. This README and final rechecks explain the final endpoint. The original concept A has a later r3 correction; its concept board and some companion records remain r2 and are not final approval evidence.
- Procedural approvals were reused with Satya's permission. Original APK/static-board procedures were adapted to the explicitly selected interactive-prototype endpoint. Formal original SHIP approval was not claimed.
- One synthetic case, same model family, non-blinded reviewer who saw the new approach first. Times include waits, preparation and repair. No backend verification, Android build, CSP study or business outcome was measured.

## Requested review from Ashish

Please challenge the concept, compare the same recovery scenarios in both prototypes, and check whether the repairs protect Wiom's boundaries. Then run both approaches on another real case with the same brief, source access and endpoint. Record solution quality, boundary violations, first-pass defects, repair effort, human questions, elapsed time and metered tokens where available. Keep the evaluator separate from the author and vary which output is reviewed first. Do not rank approaches only by speed or a neat average score.
