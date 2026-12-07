# 90 — Later versions (parked)

Status: v1.0 DRAFT — awaiting Ashish Agrawal's lock.

**V1 ends at accepted visual designs**: the `DESIGN ACCEPTED (V1) by <name>, <ts>` line at Gate V, given only on QA SHIP. Everything in this folder comes after that point, so nothing here runs in V1. No V1.0 procedure calls these files, and the Lane Map marks the Figma and code lanes PARKED. The Implementation Design Agent's "V1 scope fence" (`02-implementation-design-agent/skills/implementation-design-agent/SKILL.md`) says never to load them, even where a carried file names them.

| Folder | What it is | Why it waits |
|---|---|---|
| `90-later-versions/v2-figma/skills/wiom-figma/` | Skill (SKILL.md + 3 references). Builds Figma screens through the Vyom Design Generator plugin from `COMPONENT_SPEC.md` and `OUTPUT.md` strings. | **V2 = Figma.** It starts from a design accepted at Gate V. |
| `90-later-versions/v2-figma/agents/figma-analyst.md` | Agent. Compares a Figma design with the repo's code and returns a gap report and an implementation checklist. Read-only. | V2. It needs a Figma file to exist first. |
| `90-later-versions/on-hold/skills/wiom-ds-design-lens/` | A design-only copy of the vendored design system skills, with the Kotlin/Compose half removed. `build_lens.py` generated it on Sep 24 2026 (757,882 → 535,546 bytes, 30% smaller). It dropped code sections and code blocks and skipped `wiom-compose-layout-rules`, but changed no rule. The DS source wins wherever the two disagree (see its `README.md` and `BUILD_REPORT.md`). | On hold since Sep 24 2026 and never wired to any lane. V1 lanes read the full design system in `02-implementation-design-agent/skills/wiom-design-system/`. |

**Activated 2026-11-03: ui-builder.** It moved to `02-implementation-design-agent/agents/ui-builder.md` as the I11 build lane (a mock-flavour APK of the accepted design, followed by the I12 handoff page made from that APK). Its body gained a V1.0 call-point note; the rest is unchanged. Production build lanes are still the technology teams' V3.

## Parked files are byte-identical to V.0

Nothing here was edited. These files may still carry V.0 paths and wording, for example:
- figma-analyst lists `~/.claude/skills/`, which holds the V.0 copies;
- the lens README says "`ui-elements-agent` (stage 4)", which is I3 in V1.0;
- `build_lens.py` reads its source from `../wiom-design-system/` next to itself. That was true in V.0's `skills/` folder but not here, so the lens cannot be rebuilt where it now sits.

Read V.0 names through the Alias Table (root `README.md`) and `MANIFEST.md`'s path map. Do not edit parked files to fix them.

## How to activate a parked item later

1. **Move it into its owning section.** A Figma or code lane goes wherever the procedure that will call it lives. The design lens goes next to the design system in `02-implementation-design-agent/skills/`, which also makes its build path resolve again.
2. **Add or restore its Lane Map row in every carrier**, meaning each carrier agent and both procedure skills. The row changes from `90 · V2`/`90 · V3` PARKED to its new home. The lens is not a lane. To activate it, point the lanes that read the design system at it, which is an edit to those lanes.
3. **Adapt its paths and names** to V1.0 at that point, and name its call point in the procedure that will use it.
4. **Note it in `CHANGELOG.md`**, including every edit and the move, and update its `MANIFEST.md` row.
5. **Have the lock authority rule on it** (Ashish Agrawal for the builder, and the DS owner, Abhishek Garg, for anything that touches design-system canon). It stays DRAFT until that ruling.
