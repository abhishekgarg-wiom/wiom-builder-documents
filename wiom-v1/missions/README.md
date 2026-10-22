# One continuing record, flexible format

Retain direction, authority, evidence, decisions and results across the arc. One concise record or linked artifacts are sufficient. [The short starter](../START.md) is the only human intake; the agent maintains the record.

The optional helper creates one mission.md and context-lock.json. Separate [design](templates/design.md) and [verification](templates/verification.md) templates remain available only when useful. Private records stay in ignored repository-root missions/ or an authorised lead code repository under its data policy.

## Optional provenance tools

```sh
python3 wiom-v1/run.py new sample --request-file /path/to/request.txt
python3 wiom-v1/run.py track missions/sample --source context/01-solution-context/13-CSP-Persona.md
python3 wiom-v1/run.py status missions/sample
```

Sources are library-relative. The initial lock covers the shared core; the agent adds relevant domain sources when they inform decisions. It does not include every legacy skill or workflow. Record external code revisions and runtime evidence directly in the mission; do not copy credentials or production data into this library.

Status accepts a folder of Markdown records or a single Markdown record with any name. Without a lock it reports that drift was not checked, not that the mission is invalid. Existing schema-1 locks are readable. Changed/deleted tracked sources are reported without overwriting their old hashes; new unrelated sources are ignored. Assess impact in the record before deliberately changing an existing baseline.

Package CI fingerprints and mission provenance have different scopes. Package checks cannot block creating a mission merely because unrelated documentation changed. Neither tool certifies readiness or approval.
