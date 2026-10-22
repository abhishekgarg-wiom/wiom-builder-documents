# Maintaining the parallel home

Keep original entry points intact. This home is selected explicitly by its README/AGENTS instructions. Root routing should offer both paths, not silently switch existing missions.

Canonical domain content remains in existing sources; new orchestration and adapters are here. Do not edit generated plugin files or vendored design assets. Consult repository AGENTS.md, CLAUDE.md and existing V1 maintenance requirements before source changes.

## Validate changes

From repository root:

```sh
python3 wiom-v1/run.py check
python3 -m unittest discover -s wiom-v1/evaluations -p 'test_*.py' -v
python3 v1/scripts/wiom.py doctor
```

After deliberate source review, refresh the source manifest with `python3 wiom-v1/run.py refresh-sources`, then inspect its diff and rerun checks. The refresh command does not approve changed doctrine. Mission locks retain their original source fingerprints; status reports drift, not a silent refresh.

No skills were added to the plugin by this parallel home. Run the plugin build if later changing packaged skills or paths. Preview served-file publication before moving context or changing serving rules. This folder has not been added to the context server's publication list.

Keep private mission records under ignored `missions/`, or in an explicitly chosen lead code repository under its data policy. The optional helper's flexible records use a separate provenance format: do not run the old helper's evidence checker against them or claim its readiness validation.

Local checks establish structure and helper behaviour. A pilot establishes agent usability and quality; independent review and runtime evidence establish the selected endpoint's readiness.

## Prevent agency drift during maintenance and use

1. Use AGENTS.md as the single process contract when editing or loading changed instructions. Each new approval or handoff must name a real guardrail and explain why the agent cannot decide within delegated authority.
2. Review the source diff, not just its hash. Record relevant conflict dispositions in CONFLICT_LOG.md; preserve rationale and link affected sources. Refreshing a manifest alone is not review.
3. Run the local check and helper tests. CI configuration runs these for pull requests; it reports source changes that were not accompanied by a manifest review/update.
4. For behavioural changes run evaluations/AGENCY_PROBES.md and attach observed evidence to the PR. A reviewer verifies the results. Hash checks cannot detect semantic drift after a manifest refresh.
5. On every mission resume, inspect source drift and revalidate affected decisions. Apply the governing principle to process conflicts, continue authorised work, and request only genuine missing boundary decisions.

The repository PR template asks for these review details. CI becomes a required merge gate only after a repository administrator configures the `parallel-v1-checks` status as required in branch protection/rulesets. This local change does not configure remote enforcement or named reviewers. Do not claim that every future regression is mechanically prevented.

The final home adds START.md, foundation, systems, boundaries, arc contracts, methods, mission guidance and evaluations. Source classification occurs at statement/section level; boundary index entries are references, not new policy ratification. Keep arc/AUTHORITY.md explicit that only V1 is enabled.

Package CI checks the parallel package and shared core, not all legacy source families. A mission starter does not call the package check as an admission gate. Mission locks start with core sources and add applicable dependencies through track; source drift requires impact assessment, never blind hash refresh.

## Builder manifests

Stage manifests use the schema introduced by PR79: ./ and ../ paths resolve from the manifest directory; other paths resolve from repository root. Read exclusions use explicit files/directory prefixes, not an assumed glob syntax. The repository test verifies this declared contract, while Mukul must verify actual console resolution/enforcement before activation. New archive, maintainer or evaluator directories must be added to both manifests; the test catches missed directories. Relevant design and skills sources are allowed but do not override this home's procedure. Keep Builder on a reviewed main revision after merge and sync; paths here do not activate commands.
