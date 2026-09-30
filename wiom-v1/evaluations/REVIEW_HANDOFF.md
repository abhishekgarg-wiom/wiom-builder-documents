# Independent review route

Status: packet prepared; reviewer/session not yet assigned. No independent approval claimed. The agent retains responsibility for resolving findings and continuing the mission.

## Package supplied by the Mission Agent

Provide the accepted request/objective; applicable boundaries with source/version and unresolved authority; actual design and code diff at exact revisions; raw test/runtime evidence and limitations; impacted unchanged interfaces/flows; and the requested endpoint. A short record plus links is enough. Never supply only the author's conclusion or hide failed tests.

## Prompt for an independent reviewer

> Review this mission against its objective, applicable boundaries and requested endpoint. Inspect the source evidence and actual artifacts at the recorded revisions. Identify unsupported claims, functional defects, boundary breaches and affected-flow risks. Do not assume a passing helper or test proves readiness. Return PASS, REWORK or BLOCKED scoped to the endpoint, with each material finding's source, evidence, consequence and needed repair/decision. State what you could not inspect. Do not author the change you independently approve.

The reviewer may be a qualified person or a genuinely separate session/agent operating within host permissions. Author self-checks do not count. On material code or assumption changes, review affected findings at the new snapshot; no compulsory full restart for unrelated edits.

## Team action

W04 in [pilot readiness](../PILOT_READINESS.md): identify reviewer/session, evidence-access route and where findings return. An unavailable reviewer leaves independently verified status pending; it does not prevent authorised investigation, implementation preparation or self-checks.

## Trial progression

Local helper tests establish safe creation/resume/provenance. Synthetic walkthroughs establish only bounded observed behaviour. A real pilot tests solution quality, boundary compliance and human effort against a recorded baseline. Keep outcomes and review status explicit; do not infer production readiness from any earlier layer.
