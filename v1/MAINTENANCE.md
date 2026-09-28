# Maintaining V1

Source of the V1 entry point: `skills/wiom-mission/SKILL.md`. The root AGENTS.md, local
`.agents/skills` / `.claude/skills` links and generated plugin link resolve to it. Do not edit
generated plugin files. `scripts/build-plugin.sh` regenerates the existing plugin and validates it.
The mission skill is shipped there for compatibility; direct folder use needs no plugin install.

V.0 stays available for explicit legacy runs. V1 WORKFLOW.md documents process adapters; domain
doctrine and design-system ownership remain intact. Do not spread new copies of the lane map.

Run:

```sh
python3 v1/scripts/wiom.py doctor
python3 -m unittest discover -s v1/tests -v
node v1/tests/test_starter.js
./scripts/build-plugin.sh
```

`doctor` checks registered source paths, skill discovery links, V1 Markdown links and basic
frontmatter. Tests exercise path safety, resume, context drift and unsupported completion claims.
Neither proves an agent makes good decisions. Use `v1/evaluations/SCENARIOS.md` for independent
forward testing, retain observed transcripts outside Git, and record actual results in RESULTS.md.

Source updates require provenance/status review. Do not apply remote changes silently to an
active mission. `wiom.py refresh-context` reports changed sources and reopens review. The agent
decides which substantive assumptions and checks need revisiting; an unchanged source hash does
not guarantee remote currency. Current app/backend contracts must be recorded per mission.

No raw chat exports, personal machine paths, secrets or production data belong in committed
examples. `missions/` is ignored for private local use; code-repo mission records should follow
that repository's data policy. To share this toolkit, use `wiom.py bundle --output <zip>`:
only Git-tracked files and explicitly scoped V1 additions are included; local missions are excluded.

Delivery of the toolkit is not certification of a production application. Pilot output quality,
cycle time and intervention effort against a comparable human baseline. Repeated interventions
should lead to a targeted improvement with evidence, not unchecked growth of rules.
