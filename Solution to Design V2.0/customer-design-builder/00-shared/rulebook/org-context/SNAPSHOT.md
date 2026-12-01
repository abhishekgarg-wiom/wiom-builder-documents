# org-context — snapshot provenance

**Status:** verified snapshot. **Never edited here.**

## What this folder is

A verified copy of the `context/` folder of repo **`wiom-tech/wiom-builder-documents`**, branch `main`, commit **`f619a9f`** (2026-10-14). Taken 2026-10-14 for *Wiom Customer Design Builder V1.0 (C+I)*.

This folder is the **governed external canon** — Wiom's company context, the OS specifications, the principles, the personas, the terminology and the code-read workflow models. Its owners are the builder-documents context owners (see `context-index.md` and each file's own header: Satyam is the architecture authority for the Customer OS specs; Adit Goel consolidated several; the terminology files carry the owner's 2026-10-13 review). **No lane in this builder may edit a file here.** A change is made at the source and this folder is then replaced whole.

## Scope — what was and was not copied

**Copied:** everything under `context/` except the two exclusions below — 168 files.

| Subfolder | Files | What it holds |
|---|---|---|
| `context-index.md` | 1 | the tier table (owner ruling 2026-10-13), load order, precedence |
| `organisation/` | 3 | `WIOM_ORG_CONTEXT.md`, the source-conflict register, the start checklist |
| `00-global-context/` | 6 | company, market, strategic tradeoffs, platform overview, the two terminology files (both v0.7, 14 Oct 2026) |
| `01-solution-context/` | 6 | systems thinking, Customer and CSP OS principles, the two business personas, evidence principles |
| `02-os-context/` | 21 | **the OS specifications** — `01-csp-os/` (13) and `02-customer-os/` (8) |
| `03-interdependence-context/` | 1 | a README that says "NOT BUILT. Placeholder only." |
| `04-workflow-context/` | 130 | `USING-WORKFLOW-CONTEXT.md` + five code-read workflow folders (booking-fee-to-address, address-to-install, recharge-to-isp-renewal, service-task-to-resolution, netbox-recovery), each with `00-core.md`, `01-actions.md`, `02-lifecycles.md`, a terminology file, `steps/` and `_maintainer/` (provenance, sources, issues register, and the per-app **interface readings** with Kotlin `file:line`) |

**Not copied, deliberately:**
- every `_archive/` directory — superseded drafts;
- `context/_maintainer/` at the top level — run scaffolding, prompts and checker logs for how the set was built. `USING-WORKFLOW-CONTEXT.md` itself says: *"Never load anything under `_archive/` or `_maintainer/`."* The per-workflow `_maintainer/` folders **were** kept, because their interface readings and provenance are what a customer design run actually needs; read them as compiled evidence, not as rules.

## How it differs from the CSP builder's snapshot

The CSP builder's *Wiom Design Builder V1.0 (C+I)* snapshotted the same `context/` folder at commit `df0c678a` (2026-09-28) — **17 files**. Between that commit and `f619a9f` the set grew by the parts that matter most to customer design:

- `02-os-context/` did not exist in the CSP snapshot. It now carries the **eight Customer OS specifications** (six LOCKED; Closure v3.0 and Recovery v3.0 are headed DRAFT despite `locked` in their filenames) and thirteen CSP OS files.
- `04-workflow-context/` did not exist. It now carries five workflows read from code, including `recharge-to-isp-renewal` whose `_maintainer/interfaces/customer-app.md` cites the customer app's Kotlin `file:line` and the live experiment-arm set.
- `context-index.md` gained its **tier table** (owner ruling, 2026-10-13) — the statement of how far each tier binds.
- The two terminology files moved from v0.5 (23 Aug 2026) to **v0.7 (14 Oct 2026)**.

So the Customer Boundary Map (`00-shared/rulebook/README.md`) grades several sources differently from the CSP V1.0 Boundary Map. Where the two disagree about a status, **this snapshot's own file headers win** — they are newer. Raise the difference for the Boundary Map owners rather than reconciling it silently.

## Recording it in a run

The mission notebook header carries `Org context: snapshot @ f619a9f`, fixed for the whole run (mission-notebook §1). A run never switches snapshots mid-flight: a re-sync makes affected stages STALE under implementation-design-agent R5.

## Re-syncing

1. Confirm with the context owners that the commit you intend to read is the one they consider current.
2. Replace the folder whole — never file by file, never a merge:
   ```bash
   git -C <clone> fetch origin && git -C <clone> checkout <commit>
   cd "<clone>/context" && find . -type f -not -path '*_archive*' -not -path './_maintainer/*' -print0 \
     | tar --null -cf - --files-from=- | ( cd "<V1.0>/00-shared/rulebook/org-context" && tar xf - )
   ```
3. Update this file's commit, date and file count.
4. Re-read every Boundary Map row whose source changed status, and update the status column — it **quotes** a status, it never upgrades one.
5. Log it in the root `CHANGELOG.md`: what changed, who confirmed the commit, and when.
6. Tell any live run: affected stages go STALE, and a boundary the confirmed concept relied on (notebook §3) sends the run back through the conceptual agent's amendment entry.
