---
name: permit-sync
description: Audit all @CheckPermission annotations across CSP services, diff against docs/os/permit-io-resources-actions.md, update the doc, populate create_permit_resources.py, and guide running the sync against dev and prod Permit.io environments.
version: 1.0.0
---

# Permit.io Permission Sync

Use this skill whenever:
- A developer adds or changes a `@CheckPermission` annotation
- A periodic audit is requested ("sync permissions", "check permit.io", "what's missing in permit")
- A new service is onboarded with auth

---

## Step 0 — Cross-Service Routing Grant Audit (MANDATORY — run before Steps 1–4)

Every new event-handler `@CheckPermission` (action `HANDLE_*`, `PROCESS_*`, `INGEST_*`, `RECEIVE*`) requires a matching producer grant. Do not proceed to Step 1 until this gate is clear.

### 0a — Find all new event-handler permissions added this session

```bash
grep -r "@CheckPermission" services/ --include="*.java" -h \
  | grep -v "^\s*//" \
  | grep -oP 'action\s*=\s*"(HANDLE_|PROCESS_|INGEST_|RECEIVE)[^"]+",\s*resource\s*=\s*"[^"]+"' \
  | sort -u
```

For each result, determine the **producer service** (the service that publishes the event type handled by this endpoint) by checking the subscriber's `application.yml` `subscriptions:` block and cross-referencing the producer's `producers:` block.

### 0b — Update `permit-io-producer-grants.yaml`

Add the `RESOURCE:ACTION` entry under the producer service:

```yaml
# skills/permit-sync/permit-io-producer-grants.yaml
<producer-service-name>:
  - RESOURCE_KEY:ACTION_NAME
```

### 0c — Update `PRODUCER_GRANTS` in `create_permit_resources.py`

Add the same `"RESOURCE:ACTION"` string to `PRODUCER_GRANTS[<producer-service-name>]` in:
`services/shared-libs/csp-auth-service/scripts/create_permit_resources.py`

### 0d — Blockers (stop if any apply)

- [BLOCKER] New event-handler `@CheckPermission` added but no matching entry in `permit-io-producer-grants.yaml` → producer gets 403 on every event dispatch.
- [BLOCKER] Entry added to `permit-io-producer-grants.yaml` but not to `PRODUCER_GRANTS` in `create_permit_resources.py` → grant will never be provisioned in Permit.io.
- [BLOCKER] `PRODUCER_GRANTS` entry references a `RESOURCE:ACTION` not in `RESOURCES` dict → Permit.io grant will fail (resource does not exist yet).
- [WARNING] Entry in `permit-io-producer-grants.yaml` with no matching subscription in any service's `application.yml` → likely stale; confirm before removing.

---

## Step 1 — Extract all active @CheckPermission pairs from code

Run the following to get every active (non-commented) annotation:

```bash
grep -r "@CheckPermission" services/ --include="*.java" -h \
  | grep -v "^\s*//" \
  | grep -oP 'action\s*=\s*"[^"]+",\s*resource\s*=\s*"[^"]+"' \
  | sort -u
```

Parse each match into `(resource, action)` pairs.

---

## Step 2 — Load the current Permit.io reference doc

Read `skills/permit-sync/permit-io-resources-actions.md` and extract every documented `(resource, action)` pair from the markdown tables.

---

## Step 3 — Compute the gap

**Missing from doc** = pairs in code (Step 1) that are NOT in doc (Step 2).

Group missing pairs by resource key. For each resource:
- If the resource does not exist in doc → it is a **new resource** (needs POST to Permit.io)
- If the resource exists but the action is new → it is a **new action on existing resource** (needs PATCH to Permit.io)

**Also check for renames** — if a pair in the doc has no matching annotation in code, flag it as `[possibly renamed or removed]`.

---

## Step 4 — Update docs/os/permit-io-resources-actions.md

Append missing rows to the correct service section in `skills/permit-sync/permit-io-resources-actions.md`. If a service section doesn't exist, create it.

Format:
```markdown
## <service-name>

| Resource | Action |
|----------|--------|
| `RESOURCE_KEY` | `ACTION_KEY` |
```

Do NOT remove existing rows without confirming with the user that the permission was intentionally deleted from code.

---

## Step 5 — Update create_permit_resources.py

File: `services/shared-libs/csp-auth-service/scripts/create_permit_resources.py`

### 5a — Populate RESOURCES dict with ALL gap entries

Group by resource key → list of actions. Only include the **delta** (entries not yet in Permit.io):

```python
RESOURCES = {
    "NEW_RESOURCE_KEY": ["ACTION_1", "ACTION_2"],
    "EXISTING_RESOURCE_KEY": ["NEW_ACTION_ONLY"],   # existing resource, new actions
    # ...
}
```

### 5b — Add PATCH fallback for existing resources

The current `create_resource` function only does POST (fails with 409 if resource exists). Add this function and update `main()`:

```python
def patch_resource_actions(key: str, actions: list[str]) -> None:
    print(f"Patching resource '{key}' — adding actions {actions} ...")
    payload = {
        "actions": {action: {"name": action} for action in actions},
    }
    result = request("PATCH", f"/schema/{PROJECT}/{ENVIRONMENT}/resources/{key}", payload)
    print(f"  Patched: id={result['id']}")


def create_or_patch_resource(key: str, actions: list[str]) -> None:
    try:
        create_resource(key, actions)
    except urllib.error.HTTPError as e:
        if e.code == 409:
            print(f"  Resource '{key}' already exists — patching actions instead.")
            patch_resource_actions(key, actions)
        else:
            print(f"  Skipped '{key}' (see error above).")


def main() -> None:
    if not API_KEY:
        print("ERROR: PERMIT_API_KEY is not set.", file=sys.stderr)
        sys.exit(1)

    for resource_key, actions in RESOURCES.items():
        create_or_patch_resource(resource_key, actions)

    print("\nDone.")
```

---

## Step 6 — Run for Dev

```bash
PERMIT_API_KEY=<dev-api-key> PERMIT_PROJECT=default PERMIT_ENV=dev \
  python services/shared-libs/csp-auth-service/scripts/create_permit_resources.py
```

Confirm: every line prints `Created:` or `Patched:`. No `ERROR` lines.

---

## Step 7 — Run for Prod

```bash
PERMIT_API_KEY=<prod-api-key> PERMIT_PROJECT=default PERMIT_ENV=production \
  python services/shared-libs/csp-auth-service/scripts/create_permit_resources.py
```

Same confirmation check.

---

## Step 8 — Assign permissions to roles (if new resources were added)

If any **brand-new resources** were created, assign all their actions to the `admin` role in both environments via the Permit.io console or API. The `admin` role should always have full access to all resources.

---

## Verification Checklist

- [ ] `skills/permit-sync/permit-io-resources-actions.md` updated with all new (resource, action) pairs
- [ ] `create_permit_resources.py` RESOURCES dict contains all gap entries
- [ ] Script ran successfully for **dev** — no errors
- [ ] Script ran successfully for **prod** — no errors
- [ ] Permit.io console shows new resources/actions in both environments
- [ ] Any newly-protected endpoint returns `200` (not `403`) for an authorized caller

---

## Anomalies — raise as blockers

- [BLOCKER] A `@CheckPermission` pair exists in code with no matching row in `permit-io-resources-actions.md` AND script has not been run — authorization will fail in production with a 403 for every caller.
- [BLOCKER] `RESOURCES` dict in script is non-empty but script has not been run against prod — dev and prod Permit.io schemas are out of sync.
- [WARNING] A row exists in `permit-io-resources-actions.md` with no matching `@CheckPermission` in code — likely a renamed or removed permission; confirm before deleting from the doc.
