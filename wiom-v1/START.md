# Start the V1 pilot

**Starting from a concern or proposed solution? Use the [problem-definition starter](problem-definition/README.md).** It ends with a user-reviewed brief and named human approval before conceptual design. The existing accepted-problem mission route remains below.

**For the human problem owner:** copy only the five-line prompt below. You do not need to read the whole repo or fill the agent’s records.

**For the agent:** follow AGENTS.md, establish shared foundation, then load only the system rules/evidence and guidance relevant to the mission. A source index is a map, not proof that linked material was read.

Copy the five lines below into your coding agent with this repository available. Ordinary language is enough; write “unknown” where needed. You do not have to produce a PRD or repeat Wiom's shared rules.

> Follow wiom-v1/AGENTS.md. This is a V1 pilot.
> **Problem:** [What is happening, and to whom? Add an example or evidence link if available.]
> **Objective:** [What should improve, and why does it matter?]
> **Finish at:** [A conceptual solution / verified implementation / release and measurement.]
> **Special limits, if any:** [Scope, deadline, budget or restrictions specific to this mission; otherwise “none additional”.]

Example, illustrative only:

> Follow wiom-v1/AGENTS.md. This is a V1 pilot.
> **Problem:** Some CSPs miss installation tasks. Investigate the existing flow; I have not chosen a solution.
> **Objective:** Improve reliable installation completion without harming other service work.
> **Finish at:** Verified implementation; do not deploy.
> **Special limits, if any:** Use the existing CSP app and backend. Targets are not yet agreed.

## Explanation for the human — not more fields to fill

The agent retrieves global context and relevant system boundaries, inspects evidence and code, develops the mission record and proposes any missing target or tradeoff. Shared strategy, personas, brand, attention, OS and architecture rules are infrastructure—not repeated human input.

Your explicit request can establish priority/problem acceptance. If evidence contradicts the problem, the agent challenges it with evidence rather than silently choosing another priority. Missing access or authority gets one specific question; unrelated work continues.

## Optional starter

The prompt above works without Python. If useful, the agent can run from repository root:

```sh
python3 wiom-v1/run.py new my-problem --request-file /path/to/request.txt
```

This creates one editable record and source fingerprints in the ignored repository-root missions folder. It does not run the agent or claim readiness. Relevant domain sources can be added with `track`; see [mission guidance](missions/README.md).

For review/setup progress, see [PILOT_READINESS.md](PILOT_READINESS.md). Release and measurement require separate actual authority, runtime access and a follow-up mechanism; verified implementation does not require production deployment.

## Where the four pillars come from

You provide the accepted problem/objective, endpoint and any special limits in the prompt above. The agent retrieves shared context and applicable boundaries and chooses available tools/methods. See the [four-pillar map](README.md#the-four-pillars). No extra human intake fields are required.
