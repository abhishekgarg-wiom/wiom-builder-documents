# Start a Wiom mission

Open the whole repository in your coding agent. Send this, in your own words:

> Follow wiom-v1/AGENTS.md. The problem is [what is happening, to whom]. The objective is [what must improve]. Known boundaries are [what must remain true]. Help me reach [concept / design / implementation / release]. Investigate available evidence and tell me only what you cannot resolve within your authority.

You do not need a completed brief or to choose agents. Unknown information can start as unknown. The agent finds what it can and asks for genuinely missing intent, access or boundary decisions.

**Pilot mode is V1:** a person chooses priority and accepts the problem. The agent owns the journey from there within its mandate. V2/V3 are future authority models, not enabled by selecting a stage folder.

For an existing mission, provide its record/location. For existing-product work, provide or connect relevant code and evidence when available. A clone of this library does not grant app/backend/data access.

Optional helper from repository root:

```sh
python3 wiom-v1/run.py new my-problem
```

It creates records under the repository's ignored `missions/my-problem/`. It does not run an agent or certify anything. [Record formats](missions/README.md) are optional.

For team review rather than a mission, open [REVIEW.md](REVIEW.md).
