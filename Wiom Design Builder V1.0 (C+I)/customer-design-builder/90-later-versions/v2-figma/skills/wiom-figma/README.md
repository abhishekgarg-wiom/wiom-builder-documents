# wiom-figma — POINTER, deliberately not a copy

The Lane Map's build-side row routes Figma generation through the **wiom-figma** skill (COMPONENT_SPEC.md + OUTPUT.md strings → Vyom Design Generator). That skill is build-side canon homed in the CSP builder:

**`wiom-tech/wiom-builder-documents` → `Wiom Design Builder V.0/skills/wiom-figma/`** (post-merge relative path: `../Wiom Design Builder V.0/skills/wiom-figma/`) — SKILL.md + references (color-variables, text-styles, json-spec-format).

It is one skill serving both builders, exactly like the design lens (`../wiom-ds-design-lens/README.md`): forking it here would create a second stale truth. The customer builder's pipeline ends at the Design Package; the operator runs wiom-figma from its CSP home when Figma output is wanted. `wiom-design-ui` (the older Figma-token reference) holds no tokens since Oct 5 2026 (CSP PR #62) and is retired — not a fallback.
