# PR section template

Add this to the feature PR's description. `ct_spec_check.js --pr-md` fills the table; the
agent writes the rest. Keep it short: a reviewer reads it in a minute.

```markdown
## CleverTap events — <TICKET-ID> (agent: wiom-clevertap-implement)

**Read:** PRD <version + where> · ticket comments to <date> · design: <Figma file / "no design change" (who said so)>
**Spec:** `analytics/specs/<ticket-id>/ct_spec.csv` (derived) · **Check:** PASS vs `origin/<base>`, nothing unplanned or removed
**Result:** <n> added by the agent · <n> already done by the developer · <n> no event · <n> need the PM

| Spec ID | Event | What | Status | Source | Where |
|---|---|---|---|---|---|
| GROW-241-01 | install_candidate_opened | entry_source=launch_reminder on reminder openings | ALREADY_DONE | PRD R3i, comment Q9 | LaunchReminderHomeHost.kt:52 |
| GROW-241-04 | — | sequence start / skip / back-out | NO_EVENT | PRD B4 (no new event) | — |

### Needs the PM (defaults taken, UAT not blocked)
- **<ID>**: <the disagreement or open value> — default taken: <what the code does now>

### Suggestions not applied
- <useful tracking a PRD clause rules out, or outside the branch's scope>

### Tests
- `<TestClass>`: <test names> — PASS / NOT_RUN (no JDK in the agent session; CI runs them)

### For UAT (CleverTap Test project)
- Do <action> → expect `<event>` with `<key>=<value>`, once.
- Do <other action> → expect `<event>` **without** `<value>`.
```

Spec mode (PM-written spec): same section, with `Spec:` naming the PM's spec and
`CONFLICT` / `BLOCKED` rows under "Needs the PM".
