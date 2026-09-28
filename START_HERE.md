# Tell Wiom what needs to get better

You do not need to choose agents, write a PRD or know how to code.

Wiom's shared foundation is in [the organisation context](context/organisation/WIOM_ORG_CONTEXT.md).
For setup, use [the checklist](context/organisation/GETTING_STARTED_CHECKLIST.md)—start with its five items.

1. Open this folder in your coding agent.
2. Paste the message below and replace the last sentence with your problem.
3. Read its recommendation. Answer only the questions it cannot resolve itself.

> Read `skills/wiom-mission/SKILL.md` and run a Wiom V1 mission. My problem is: **[tell us what is going wrong and who it affects]**.

That is enough to begin. If you prefer a form, open [START_HERE.html](START_HERE.html).
It works offline and prepares the message; it does not run an AI or deploy anything.

## Say how far you want to go

- **Explore solutions:** find and compare ways to solve the problem.
- **Design it:** make the selected solution specific enough to build.
- **Build it:** implement and test it in the relevant code repositories, ending at reviewable changes.
- **Release and learn:** also release within explicitly recorded authority and evaluate the outcome.

If you do not choose, the agent explores first and clarifies the endpoint before committing
to implementation. You can change the endpoint without starting a new mission.

For “Build it,” show the agent the real app/backend repository folders. If they are missing,
it can prepare the design and identify the gap, but it cannot claim the feature is built.
You never need to copy Wiom's personas or rules into the brief.

## What you will see

**What we are solving → what I recommend → what I built or tested → what needs you.**

The agent keeps the details in one mission folder. To continue later, say:

> Continue the mission in **[folder]**. Read its mission record and check what changed.

The agent will preserve customer commitments, PayG flexibility, CSP boundaries and Wiom's
backend-driven app architecture. It will check existing work before adding screens or messages.
It will not treat a mockup as working software or a shipped feature as a proven outcome.

## For the person setting up the tools

Python 3 is only needed for the helper commands, not for reading the skill:

```sh
python3 v1/scripts/wiom.py doctor
python3 v1/scripts/wiom.py new --name first-mission --problem "Describe the problem" --endpoint concept
```

The second command creates `missions/first-mission/START.md`. Give that file to your agent.
The helper creates records and checks evidence consistency; the coding agent performs the work.
No API keys, new paid service or model-specific runtime are bundled here.

See [the workflow](v1/WORKFLOW.md), [the worked example](v1/examples/install-attention/mission.md)
and [validation results](v1/evaluations/RESULTS.md) for the current capability and limits.
