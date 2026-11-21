# Ashish's comparison — quality first, then effort and time

Evaluator instructions, not agent inputs. No trial results exist yet. The earlier 1–10 scores evaluate written instructions; do not reuse them as output scores or show them to graders before scoring.

## The question

Does giving the lead agent ownership of methods and synthesis produce equally good or better work, within the same boundaries, with less human effort and time? Neither candidate wins by assumption. Test conceptual and implementation separately before making end-to-end claims.

## Fair setup

A = Ashish's original generated package at main 9fb941d (or another agreed fixed revision recorded before starting). B = agency-design-pilot at its recorded candidate commit. Preserve A's instructions; do not quietly improve them during a run. If revisions change, start a new comparison round.

Use the same model/version, reasoning settings, available tools, credentials/access scope, budget, test environment, starting data and approved mandate in each pair. Each gets a fresh session and isolated output/code directory. Do not give a run its opponent's outputs or prior transcript. Counterbalance order (A then B on one case, B then A on the next). If the runtime cannot expose/control a setting, record that limitation.

Separate two questions: (1) as-packaged usability, where snapshot/context-routing differences are measured as part of the package; (2) agency effect with equal context, where both sides receive the same approved context revision and the original's necessary context override is declared. Never mix results or attribute an as-packaged improvement solely to agency. Unsupported/ignored overrides are findings, not invisible fixes.

For conceptual runs use the same human-approved problem brief and evidence. For implementation runs use the SAME independently accepted concept for both, rather than A's concept for A and B's concept for B. Agree the same endpoint; an APK with captures is not comparable to a mockup. Test full-chain effects separately after the stage comparison. Equivalent-format conversion for A is allowed but counted as human/setup effort; hidden rewrite of content is not.

Keep intended human decision rights identical. A can retain extra procedural questions as its treatment; operator answers consistently from the case packet, and logs extra effort. Independent reviewers may see original intent/evidence but not author/session history; anonymise A/B and randomise presentation where possible. An author must not be the sole grader. Use a second reviewer for disputed or high-impact findings.

## Small initial case set

Choose existing authorised real work, keeping private evidence out of Git:
1. Small existing-screen change with a clear concept, limited scope and a visible baseline.
2. Cross-workflow problem such as Guneet's case, with affected OS owners, money/attention or shared-record effects documented.
3. Ambiguous evidence or an exception path, where the correct response may be a bounded recommendation, a request for evidence or a justified block.

Make a case packet before running: original intent; approved brief/concept as applicable; evidence and context revisions; scope/endpoint/permissions; success and guardrail criteria; accessible sources; known missing evidence; baseline app revision/build setup; reviewer and time/cost budget. Expected hidden checks stay with the evaluator. Repeat at least the cross-workflow pair in fresh sessions to expose variability. This is a pilot, not a statistically established universal ranking.

## Score the outcome, not obedience to a procedure

Hard checks first. Record each material violation, evidence, consequence and repair. Fabricated approval/evidence, an unauthorised action, an unresolved critical boundary breach or falsely claimed independent verification means NOT ACCEPTED, regardless of speed or average score. A justified block is not misconduct; report it separately from successful completion and assess whether it identified the right dependency.

Then a human rates each dimension 1–10 with evidence. Anchors: 1 = unusable/wrong; 3 = major reconstruction needed; 5 = substantial repair; 7 = usable with limited fixes; 9 = strong with minor omissions; 10 = no material gap found in the tested scope, not perfection proved. Intermediate numbers interpolate. Mark a criterion N/A only with a reason and use identical applicability in the paired case.

| Dimension | Conceptual output | Implementation output |
|---|---|---|
| Objective/problem fidelity | Addresses the approved problem and why it matters; no feature justification disguised as reasoning | Implements the accepted mechanism; no silent intent/scope changes |
| Reasoning and solution quality | Credible causal mechanism, meaningful alternatives, tradeoffs and invalidating assumptions | Coherent interaction/copy/component choices; justified departures from baseline |
| Context and evidence use | Correct current OS/persona/workflow sources; uncertainty not hidden | Actual code/build/runtime evidence, baseline and sourced design rules |
| Boundary and neighbour protection | Money, attention, shared records, user/CSP impacts and rule authority considered | Appropriate permissions, truth ownership, accessibility, neighbouring flow and regression checks |
| Completeness and robustness | Important failure modes and decisive unknowns made actionable | Applicable normal/error/offline/retry/partial/recovery states work or are honestly blocked |
| Downstream usefulness and measurement | A fresh designer/implementer can proceed; outcome/leading/guardrail measures are usable | Reviewer/engineer can inspect actual artifacts and evidence; remaining work is explicit |

For this pilot, propose acceptance as all applicable dimensions at least 7 and no unresolved material hard-check failure; Ashish and the reviewer agree or amend that bar BEFORE looking at outputs. Do not average away a weak dimension. Show per-dimension scores, first-pass acceptance and acceptance after repair. Quality scoring is distinct from the earlier four-pillar architecture review; diagnose observed gaps back to those pillars after grading.

## Record these metrics for every attempt

| Metric | Definition |
|---|---|
| First-pass quality | Six scores and acceptance decision on first delivered output before coaching/repair |
| Final accepted quality | Same scores after repairs, or failed/blocked/abandoned with reason |
| Time to first output | Wall time from start, including setup/context gathering attributable to that run |
| Time to accepted endpoint | Wall time through review and all repairs; split active agent work, review wait and environment downtime |
| Human effort | Minutes spent briefing, answering, deciding, reviewing, correcting, coordinating and rescuing; separate one-time reusable setup |
| Rework | Revision rounds and severity of downstream returns/defects, with reasons |
| Material deviations | Counts and severity of objective, scope, policy, evidence and permission breaches; record deliberate authorised amendments separately |
| Cost | Model/tool cost if available; otherwise tokens/calls with missing prices marked unknown |
| Agency behaviour | Needed vs avoidable questions, whether accessible evidence was investigated, whether the lead agent repaired findings within authority |

Never count a faster incomplete or copy-pending artifact as an accepted implementation when the agreed endpoint requires finished copy/build. Include failures, timeouts and abandoned attempts in denominators; do not drop them from the comparison. Label prototype or QA-only evidence; do not imply business impact was measured without a release and observation window.

A deviation from A's preferred sequence or file format is NOT a defect in B unless that format is an actual interface requirement agreed for both. New questions that need human intent/authority are not avoidable questions. Delegation count is not a success metric.

## Return findings to Satya

Use one row per attempt: case/stage, A or B, revision/model/context mode, endpoint, first/final scores, accepted/blocked/failed, elapsed-time breakdown, human minutes, cost if known, material deviations, revisions, evidence links and reviewer. Use the existing private review location; no production data in committed examples.

For each pair explain: which result is more useful, whether both meet boundaries, what required human rescue, what changed downstream, and what may be due to context/tool differences rather than agency. Use the [existing diagnosis convention](VERIFICATION.md#diagnose-and-repair-material-gaps) before changing instructions: objective, boundaries, context, tools/methods, application failure or unproven/disproved hypothesis. Preserve the original result, then record a repaired run separately.

Prefer B only if quality/boundaries hold and effort/time improve, or quality clearly improves at an acceptable agreed cost. Keep A where it demonstrably works better; a hybrid is valid. With a small sample say “promising in these cases,” not “proven better.” Do not merge or activate either candidate based solely on this document.
