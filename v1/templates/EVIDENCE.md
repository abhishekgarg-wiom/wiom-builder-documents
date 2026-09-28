# Evidence record — for agents, not a user form

`wiom.py new` creates `evidence.json`. Update it as the work happens. Do not invent entries
to satisfy the checker. The user should never have to fill this JSON.

`author` identifies the implementing agent/person. `problem_acceptance` records `accepted`,
`by` and `reference` to the actual user request or decision. An accepted problem can still have
uncertain causes. `repositories` is a list of actual Git root snapshots:

```json
{"path": "/actual/repo", "head": "actual-commit", "tree_sha256": "actual-hash"}
```

Add a repository initially as `{"path":"/actual/repo"}` and run `wiom.py snapshot <mission>`;
copy the returned repository records into the evidence ledger. This operation reads, not edits,
the target repo. It includes tracked and non-ignored untracked files, excluding mission records.
Record the repo baseline separately in mission.md. Inspect submodules as separate repositories
where their content changes or the mission depends on their uncommitted state.

Every `checks` item has a unique `id`, `kind`, `requirement`, `status`, `result` and `artifacts`.
Kinds required by endpoint are listed by `wiom.py check` when missing. Example shape only:

```json
{
  "id": "T01",
  "kind": "tests",
  "requirement": "Completion before dispatch cancels the reminder",
  "status": "pass",
  "result": "Describe the actual observed result, not the expected result",
  "command": "Actual command run",
  "exit_code": 0,
  "environment": "Actual environment and revision",
  "artifacts": [{"path": "evidence/test-output.txt", "sha256": "actual-hash"}]
}
```

Use `wiom.py artifact <file>` to obtain the actual hash; prefer paths relative to the mission
folder for portability. Keep raw outputs in `evidence/` inside the mission. For non-executable
review checks, reference a substantive report with evidence and cited sources, not a list of PASS.
`status: na` requires `reason` and `reviewed_by`; core concept/governance/test/regression checks
cannot be waived. Runtime UI can be N/A for a backend-only change only with an independent
rationale and other appropriate contract/runtime evidence.

Findings have `id`, `blocking`, `status` and a `resolution` when resolved. Keep full evidence and
consequence in verification.md. No blocking finding can be silently downgraded just to pass.

After records and code are stable, run `wiom.py snapshot <mission>` again. The independent
verifier records:

```json
{
  "independent": true,
  "reviewer": "distinct reviewer identity",
  "endpoint": "concept",
  "verdict": "PASS",
  "snapshot": "actual current snapshot",
  "artifacts": [{"path": "verification.md", "sha256": "actual-hash"}]
}
```

The review's own record is excluded from the snapshot to avoid a circular hash. All other
claims are bound to it. Write verification.md, hash it and then finalize the review record.
Do not use verification.md as an artifact inside another check while also placing the final
snapshot inside that same file; use separate check evidence files to avoid circular references.

`deployment` requires actual `revision`, `deployed_at`, `rollback`, evidence `artifacts`, and
`authorization` with `by`, `reference`, `environment`, `scope`. `outcome` requires status
`improved`, `not-improved` or `inconclusive`, plus `baseline`, `cohort`, `denominator`, `window`,
`result`, `guardrails`, `next_decision` and `artifacts`. Until observed, leave them null and report
measurement pending. The consistency checker verifies fields/hashes, not authenticity or causal validity.
