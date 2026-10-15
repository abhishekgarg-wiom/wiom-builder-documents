# Verification record — Customer V1.0 (C+I)

Run 2026-10-14, at the end of the build. Every check below was executed, not asserted. Where a check cannot be automated, it says so.

## 1. V.0 was untouched through the build — PASS (then deliberately merged)

`Wiom Customer Design Builder V.0` was checksummed (`shasum`, all 84 files) **before** the build and again **after**. `diff` of the two sorted manifests was empty — the build itself changed nothing in V.0.

**Superseded by a later decision.** On 2026-10-14, after this check passed, Rukmum ruled that the two folders merge (`DECISIONS.md` decision 21). V.0 was then absorbed: its two unique items moved (the live-copy-audit run to the repo-root `design-runs/`, `customer-design-run/SKILL.md` to `99-reference/superseded/`), and the folder was removed. Its complete tree is in git history at `c5a3975` and tag `merge-ready-1`. So this check records that **the build was non-destructive**; the merge afterwards was an explicit, separately-recorded choice.

```bash
find "Wiom Customer Design Builder V.0" -type f -exec shasum {} + | sort -k2 > before.txt
# ...build...
find "Wiom Customer Design Builder V.0" -type f -exec shasum {} + | sort -k2 > after.txt
diff before.txt after.txt          # empty → 84 files unchanged
```

## 2. Inventory — PASS

**266 files** (264 at build · +1 the rules index · +1 `customer-design-run-SKILL-v0.md`, carried in at the merge). Per section: root 4 · `_build/` 8 · `00-shared/` 190 (agents 2, skills 12, rulebook 175 — of which `org-context/` 169 and `doctrines/` 5, plus the Boundary Map) · `01-conceptual-design-agent/` 17 · `02-implementation-design-agent/` 20 · `90-later-versions/` 3 · `99-reference/` 24.

Outside the folder, at the repo root: `design-runs/` (4 files — the 13 Oct 2026 live copy audit, moved out of V.0 at the merge so a run directory sits where this builder's own rule puts it).

`org-context/` tiers: `organisation/` 3 · `00-global-context/` 6 · `01-solution-context/` 6 · `02-os-context/` 21 (`02-customer-os/` 8, `01-csp-os/` 13) · `03-interdependence-context/` 1 · `04-workflow-context/` 130 · `context-index.md` 1 · `SNAPSHOT.md` 1 = **169**, i.e. the 168 snapshotted context files plus `SNAPSHOT.md`. Matches `SNAPSHOT.md`'s declared scope.

## 3. Lane Map mirrored verbatim — PASS

21 carriers checked (19 agent lane files + both procedure skills). Every one: **31 piped rows** (1 header + 30 lane rows; the `|---|` separator does not match `^| `) and **exactly one** `(you) |`.

```bash
for f in 00-shared/agents/*.md 01-conceptual-design-agent/agents/*.md \
         02-implementation-design-agent/agents/*.md \
         01-conceptual-design-agent/skills/customer-conceptual-design-agent/SKILL.md \
         02-implementation-design-agent/skills/customer-implementation-design-agent/SKILL.md; do
  printf '%s rows=%s you=%s\n' "$f" \
    "$(awk '/^## Lane Map/,/^If work in front of you/' "$f" | grep -c '^| ')" \
    "$(grep -c '(you) |' "$f")"
done
```

Result: 21 files, all `rows=31 you=1`.

## 4. Every cited internal path resolves — PASS

All 86 distinct internal paths cited in backticks across the folder's markdown were tested with `[ -e ]`. **0 missing** after four prose fixes: two references to CSP-builder files (figma-analyst and ui-builder) were re-written to name the CSP folder explicitly, since they do not and should not exist here; one shorthand covering the three `inv-part-*.md` files was expanded to their real filenames.

```bash
grep -rhoE '`(_build|00-shared|01-conceptual-design-agent|02-implementation-design-agent|90-later-versions|99-reference)/[A-Za-z0-9_./-]+' \
  --include='*.md' . | tr -d '`' | sed 's/[.,)]*$//' | sort -u \
  | while IFS= read -r p; do [ -e "$p" ] || echo "MISSING: $p"; done
```

## 5. Vendored canon byte-identical — PASS (exit 0)

`sh _build/check_vendored.sh "<CSP>/Wiom Design Builder V.0"` → 13 of 13 `OK`, exit 0, against `wiom-tech/wiom-builder-documents` @ `f619a9f`. No vendored file drifted between V.0's `4abce0e` baseline and `f619a9f`.

## 6. No stale V.0-rooted paths in lane files — PASS

Eight path families were rewritten (counts in `CHANGELOG.md` §4). A re-grep for the old `` `skills/… ``, `` `doctrines/ ``, `` `evidence/ ``, `` `agents/customer-… `` forms returns **six remaining hits, all correct**: five are explicit references to the **CSP builder's** own paths (`skills/wiom-design-ux/…`, `skills/code-generation/…`), each already prefixed in its sentence with "CSP builder" or "per CSP inventory @ bbca195"; the sixth — an ambiguous "the agent definitions under `agents/`" in `customer-design-qa-agent.md` — was rewritten to name all three agent folders and the two procedure skills.

## 7. New skills' frontmatter — PASS

For each of the six new `SKILL.md` files, the `name:` field equals its directory name: `mission-notebook`, `customer-conceptual-design-agent`, `customer-system-design-lens`, `customer-concept-board`, `customer-implementation-design-agent`, `customer-visual-render`.

## 8. HTML templates — PASS

- `customer-concept-board/template.html`: parses; **68** `{{PLACEHOLDER}}` markers; 49 `data-src` blocks; the board's own traceability rule (all text in `<main>` inside a `data-src` block, a heading, or `.fx`/`.gap`) returns **no unsourced text**; the new `#belief` section is in the TOC; `.kv` and `.carried h3` CSS added for it.
- `customer-visual-render/frame-template.html`: parses (248 start tags); **75** distinct placeholders; one `data-container="chat-thread"` article with its pinned-context block, bubble ladder, `data-belief` attributes, legend and notes; chat CSS added.

Both were **derived from the CSP builder's templates at `f619a9f`**, which is recorded in each file's head comment and in `CHANGELOG.md` §2.

## 9. Internal consistency of the counts this folder claims — PASS

| Claim | Where it is made | Verified |
|---|---|---|
| 19 agent lanes | README, MANIFEST, DECISIONS 1, CHANGELOG 6 | `find */agents -name '*.md' \| wc -l` = 19 (2 + 3 + 14) |
| 8 skill lanes | DECISIONS 2 | 5 in `01/skills` + 3 in `02/skills` (motion, visual-render, implementation-design-agent) + mission-notebook in `00` as a format, not a Lane Map row |
| 30 lane rows | LANE_MAP_CANON, CHANGELOG 2 | counted in §3 above |
| 24 flag prefixes | mission-notebook §5, README, CHANGELOG 2 | 21 carried (V.0 MANIFEST) + `SD-` `CB-` `VR-` |
| 13 vendored files | VENDORED, CHANGELOG 5 | §5 above |
| 168 snapshotted context files | SNAPSHOT, CHANGELOG 3, MANIFEST | §2 above |
| 4 gates | README, RUN_PROMPT, DECISIONS 10 | D, C (conceptual SKILL §3) · L, V (implementation SKILL stage table) |

## 10. Not verified here — declared

- **Nothing was run.** No design run was executed against V1.0, so the procedures are verified for internal consistency and path integrity only, not for behaviour. The first real run is the first behavioural test, and its notebook §10 is where any procedure defect gets proposed.
- **Content accuracy of the `org-context/` snapshot** is its owners'. `context-index.md` carries its own accuracy warning for the `02-`, `03-` and `04-` tiers; the Boundary Map repeats it; the lens requires a divergence to be flagged rather than resolved.
- **The vendored `concept-format.md` still does not list §L** (`VENDORED.md`, drift 3). The lens writes §L anyway and declares the gap. This is an open question for the format's owner, not a defect this build could fix.
- **The walkthrough page was not rebuilt** and is stale against both V.0's final lane count and V1.0's structure (`99-reference/README.md`).
- **No file was installed into `~/.claude`.** V.0's lanes remain the live runtime, which is why both procedures carry the runtime-isolation rule.

## How to re-run these checks

Checks 3–7 are the ones that break when someone edits the folder. Re-run them after any change to a lane file, a path, or the vendored set — and always before tagging a snapshot for the CSP repo.
