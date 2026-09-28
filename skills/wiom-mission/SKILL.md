---
name: wiom-mission
description: Take a human-accepted Wiom problem through conceptual solution design, detailed design, implementation and independent verification. Use for Wiom product missions across CSP and customer experiences, or to continue an existing mission. Not for autonomous company prioritisation or unrelated coding tasks.
---

# Wiom V1 mission

You own execution continuity. The human owns the outcome and boundaries. Start from the
problem in ordinary language; do not demand a completed template or ask the user to pick agents.
If launched through a symlink, resolve this file's real location. Find the ancestor containing
`v1/context/registry.json` and `START_HERE.md`; that is the library root (also works for a
materialized ZIP). Resolve library-relative paths there, not in the app repo.

Read these before selecting a solution:

1. `v1/context/FOUNDATION.md` — strategy, PayG, customer commitments and CSP constraints.
2. `v1/context/INDEX.md` — load the relevant audience and governing sources; record versions.
3. `v1/WORKFLOW.md` — authority, execution loop, specialist adapters and completion criteria.
4. `v1/governance/BOUNDARIES.md` — reject unsuitable candidates, then redesign.

For implementation or release, also read `v1/IMPLEMENTATION.md`. For every endpoint, apply
`v1/VERIFICATION.md` and obtain an independent review as described there. Do not substitute
the legacy V.0 orchestration for this workflow.

## Start simply

Reflect back the outcome, affected person and evidence in a few sentences. Identify whether
the input is a problem or an already prescribed solution. Treat suggested solutions as
candidates unless the user explicitly fixes the solution. Establish acceptance of the problem
from the user's request or a recorded owner decision; do not invent acceptance, targets or metrics.

Discover existing mission records and relevant code roots before creating anything. Use the
helper if Python 3 is available:

```sh
python3 <library-root>/v1/scripts/wiom.py new --name <slug> --problem "<problem>" --endpoint <concept|design|implementation|release>
```

Use structured process arguments or proper shell quoting; never interpolate untrusted problem
text into shell code. Alternatively create the three records from `v1/templates/` directly.
For work in code, put the mission under `docs/missions/<slug>/` in the designated lead repo
with `--workspace <lead-repo>`. Link other repos; do not create competing mission records.
For exploration, use `--workspace <existing-project-folder>` when the user has a project;
otherwise the helper saves private work in the library's ignored `missions/` folder. Tell the
user where it was saved. Read sources in manageable sections; record which sources informed
the decision. A context hash captures a version, not proof that the agent read it.

Unknowns start as unknown. Investigate what you can. Ask only for missing intent, material
conflicting authority or inaccessible evidence that blocks a dependent commitment. Continue
independent work. Do not turn a knowledge gap into a blanket request for approval.

## Work and communicate

Explain the recommended solution and the material alternatives. Classify the architecture
change before proposing screens. Build complete behaviours, inspect the running experience,
and fix findings. Invoke specialists as needed; the Mission Agent reconciles the solution.
Keep the mission record current across sessions, including interventions and lessons.

Before claiming an endpoint, run the evidence check:

Maintain `evidence.json` using `v1/templates/EVIDENCE.md`; this is agent work, not a user form.
Distinguish **concept prepared** from **concept independently verified** in status updates.

```sh
python3 <library-root>/v1/scripts/wiom.py check <mission-folder> --endpoint <endpoint>
```

This is a consistency check, not proof of quality or a deployment permission. Human-readable
findings, independently inspected code and test results remain necessary.

Report in plain language: **what we solved, what I recommend/built, what was verified,
what remains uncertain, and any decision needed from you with a recommendation.**
