# Parallel agents for Ashish's comparison

Experimental candidates, built on main `9fb941d` on 21 November 2026. Existing agents and their generated packages are unchanged. These are file-based agent instructions, not installed commands or activated Builder services.

## Run either candidate

Open this whole repo at the candidate branch revision in the supported file-reading application. Use a new session for each run. Supply the same approved brief/evidence and permissions used in the comparison.

Conceptual prompt:

> Follow wiom-v1/agency-design-pilot/conceptual/AGENT.md in agency-design-pilot mode. Here is the approved problem brief, approval record, scope and evidence: [references]. Own the conceptual recommendation within its boundaries. Prepare it for independent review and the assigned human acceptance; do not implement or deploy.

Implementation prompt:

> Follow wiom-v1/agency-design-pilot/implementation/AGENT.md in agency-design-pilot mode. Here are the approved problem, accepted concept, evidence and authority: [references]. Endpoint: [design/prototype, verified code change, or QA build/capture]. App/backend revision and permitted test environment: [references]. Own the work through that endpoint, obtain independent review, and report limitations. No production release or external publication is authorised unless stated explicitly.

Both use [one shared context route](CONTEXT.md). They retain evidence, permission, policy and independent-review boundaries while choosing methods and specialists. Readable equivalent briefs are accepted; fixed filenames are not an admission gate.

## Comparison owner

Ashish runs original and candidate agents; a separate human reviewer assesses anonymised outputs where practical. Use [the comparison protocol](../evaluations/DESIGN_AGENCY_COMPARISON.md). Do not give its expected findings or the earlier review scores to tested sessions. The scores in the original review assessed instructions, not measured solution quality.

Status: instructions built; no head-to-head runs or evidence of superiority yet. Record results privately, with aggregate findings in the PR. No existing deployment is switched by this package.
