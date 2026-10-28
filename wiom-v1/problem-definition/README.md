# Start with a concern, not a completed problem statement

This is the problem-definition entry point. It runs inside a file-reading AI application with this whole repository available; it is not a hosted bot, installed plugin or automatic reviewer. No Python helper is required.

## For the user

1. Open a local copy of this repository in your team's supported AI application. Ask the enabling team for setup if needed. Do not download this folder alone.
2. Start a new conversation and paste:

> Read wiom-v1/problem-definition/AGENT.md and follow the problem-definition mode in wiom-v1/AGENTS.md. Help me find out whether there is a problem worth solving here, with evidence. Here is what prompted this: [concern, observation or proposed solution]. My business objective or scope, if known: [otherwise say unknown].

3. Answer focused questions and correct misunderstandings. If you brought a solution, expect the agent to test whether it hides a problem, and to size that problem against other gaps before writing it up. You need not fill a template, name tools or supply information the agent can access itself.
4. Review the resulting brief. It always follows the same [format](BRIEF_TEMPLATE.md): a one-screen decision page, a Proof section (it is a problem; it is worth solving), then success measures, boundaries and unknowns. Ask for corrections, then explicitly submit the version you want reviewed.
5. Share that version with Dhruv, Manas or Satya in the team's agreed private review location. One authorised approval is sufficient. Until approved, conceptual design is pending.

If no review location has been agreed, Mukul anchors that setup. The agent can prepare a shareable brief; it must not pretend it has submitted or received approval. Manual sharing works for the first pilot. Repo access does not grant access to analytics, app code or private documents.

## For the enabling team

Use one supported application for the first cohort. Verify it can read the entry point and referenced files; test with synthetic evidence before a real case. Connect only relevant permitted sources. Use a reviewed repository revision, record it in each brief and update between cases; assess changed sources before resuming a case. Preserve local changes during updates.

Read [agent mandate](AGENT.md), [brief format](BRIEF_TEMPLATE.md), [output and review standard](REVIEW.md), [optional methods](METHODS.md), the [sizing](SIZING.md) and [fresh-context challenge](CHALLENGE.md) helper briefs, and [worked example and evaluation cases](EXAMPLES.md). These are the complete launch package; no new repo or Gates dependency.

The helper briefs run as subagents where the application supports them; otherwise the agent runs them inline and labels them. Verify which applies on the supported application. Mukul anchors onboarding, review routing and collection of feedback. The application choice and team review location are operational setup, not prerequisites for writing a brief locally. This package has not yet passed a fresh-user application trial.

## Enforcement limits

The completion check and fixed brief order are instructions to the author, not a runtime validator. A file-reading application can still fail to follow it. For a managed application that must prevent omitted requirements, enforce a structured output contract at the application's handoff boundary: each review requirement must contain substantive content or an explicit unresolved dependency with a resolution route and blocked decision. Reject incomplete output before marking it ready; preserve the readable brief as the user-facing result. A schema can check presence, types and status consistency, but semantic review is still needed to catch wrong metrics, invented sources and unsupported causal claims. This package does not implement that host integration or guarantee error-free outputs.

## Validate before launch

Mukul: use [VALIDATION.md](VALIDATION.md) for sixteen cases, including the isolated designer replay, two variants of the measurement-completeness regression, three adaptive-entry variants and five problem-proof cases. Confirm the supported application, permitted context/evidence access, private review location and an available approver. Then run one fresh-user trial with a real concern. Record findings using REVIEW.md; document completeness alone is not dependable team use.
