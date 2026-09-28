# Validation performed — 25 September 2026

This report covers the V1 toolkit, not a production application.

| Check | Observed result | Limit |
|---|---|---|
| Helper regression suite | 31 Python tests pass, including changed code, changed evidence, dirty submodules, self-review, context drift, missing release mandate and unsupported completion claims | Isolated fixtures test mechanics; fixture PASS is not a real mission approval |
| Source/link/discovery doctor | 35 registered sources resolve; V1 links and both local skill entry points resolve | Does not certify remote source freshness or factual completeness |
| Existing plugin build | 53 skills, 16 agents; no broken/dangling links; marketplace validation passes | No plugin installation or live agent integration claimed |
| Offline starter logic | Blank input, four endpoints, literal text, optional fields, local links and no network dependencies pass Node smoke test | Browser URL policy blocked opening the local page. Visual layout, clipboard and download were not tested in a real browser |
| Skill frontmatter | Local doctor passes basic name/description checks | System quick validator could not run because PyYAML is absent from both available Python environments |
| Independent E01 forward test | Fresh agent challenged action-rate success, rejected above-Home ripple under G13, protected service restoration, proposed conditional reuse and recorded missing live evidence | Concept prepared, not independently verified; checker correctly returned NOT READY |
| Independent helper code review | Two reproduced issues repaired and independently rechecked: verification report must be hashed; submodule content changes must invalidate snapshots. No remaining actionable findings in that bounded review | Not a full security audit or production-system review |
| Extracted delivery | Clean ZIP extraction passes doctor; discovery entries materialized as regular files | Legacy source files retain their original scope/status |

The forward test generated actual mission records, a concept, a verification report and a
non-passing evidence ledger. Its private transcript and local paths are excluded from this
distribution. Findings led to clearer workspace selection, source-reading guidance, the evidence
format example and explicit “prepared” versus “independently verified” status.

The helper review is separate from the forward test: the reviewer examined the helper's code
and reproduced defects. It did not independently approve the installation concept it authored.

E02–E10 are prepared evaluation scenarios and have **not** been run as agent trials. No real
app/backend mission, deployment, customer experiment or reduction in human effort has been
demonstrated. Next validation is one accepted problem in the actual application repositories,
with a comparable human baseline and explicit quality/effort measures.

Reproduce local checks:

```sh
python3 v1/scripts/wiom.py doctor
python3 -m unittest discover -s v1/tests -v
node v1/tests/test_starter.js
./scripts/build-plugin.sh
```

Node is needed only for the starter logic test. The mission helper uses Python's standard library.
