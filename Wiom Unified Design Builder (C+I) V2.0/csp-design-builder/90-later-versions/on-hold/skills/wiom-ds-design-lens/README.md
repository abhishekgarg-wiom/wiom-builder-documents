# Wiom DS — Design Lens

**What:** a design-only copy of the Wiom Design System skills, with the engineering half removed.
The full source is not kept in the Design Builder folder — it lives in wiom-builder-documents at
`skills/code-generation/wiom-design-system/` (the engineering skills area). **Generated — never edit by hand.** Rebuild after every DS sync:

```
python3 build_lens.py                       # inside a wiom-builder-documents clone
python3 build_lens.py <path/to/wiom-design-system>   # any other copy of the source
```

**Why:** the vendored DS skills serve engineers and designers at once. ~50% of every component
skill is Kotlin / Jetpack Compose (Public API, token resolvers, implementation skeletons,
screen-level code recipes, "common mistake → fix" code). Design lanes never use it, but paid for
it in context on every component lookup and risked specifying at code level instead of design level.

**Kept (design needs it):** frontmatter · Figma instancing + node IDs · code-enum ↔ Figma variant
map (the design→build naming bridge) · anatomy diagrams · types/variants · tokens per type × state ·
surface contract · pairing · universal rules · decision logic · Figma traceability · all foundations
(color, type, spacing, radius, stroke, shadow, iconography rules).

**Removed:** sections headed Compose API / Kotlin / Implementation / Token resolver / Public API /
Common mistake / Screen-level recipes / helper composables · every `kotlin`, `bash`, `python`
code block · the whole `wiom-compose-layout-rules` skill (Compose-only). Each removed section
leaves a one-line marker, so headings still line up with the source.

**Left as-is on purpose:** a few universal rules mention code inline (e.g. "heights fixed at
64/112/152 dp — don't override with `Modifier.height`"). The rule is design canon; rewriting
vendored prose would fork it.

**Ownership:** the source stays the DS team's (Abhishek Garg). This lens changes no rule — it only
filters. If the lens and the source ever disagree, the source wins; rebuild.

**Who reads it:** `ui-elements-agent` (stage 4) and `design-qa-agent`. `ds-steward-agent` keeps
reading the full source, because its amendments are drafted against it.

See `BUILD_REPORT.md` for per-file before/after sizes.
