# Format: coding spec

Written by the Spec Writer in `coding-spec`. Saved as `coding-spec-vN.md`, where N is one more than the highest of the run state's `specs vN` and any coding spec, design brief or handoff check in the packet.

The coding spec turns each PRD requirement into test cases an engineer can build against. It holds no code design, no implementation choices and no task breakdown. A missing fact becomes a change request, never a guess. Test-case scores are the Spec Writer's self-check: only failures appear, as gaps or open items.

## Layout

Header block from contracts section 4 (`doc: coding-spec`, `agent: spec-writer <version>`). First line after it: `# Coding spec: <idea title>`. Last line: `Next: reviewer:handoff` (the coding spec is the routing output of the run).

| Section | What goes in it |
| --- | --- |
| Affected areas and what must not break | `**Areas affected:**` and `**Must not break:**`, copied from the PRD's engineering view. |
| Test cases | TC1 and on. PRD IDs names the R and the US it tests (at least one of each). Case is `normal`, `edge`, `failure` or `regression`; edge cases of stated rules cover at the limit, one past it, empty, and twice. A `regression` case protects a "must not break" item: it cites the R or US it protects (one is enough) and says "must not break" in its Given, When or Then. Type is `unit`, `integration`, `end-to-end` or `manual`. Given, When and Then describe one behaviour. Example data is concrete. |
| Coverage | One row per PRD requirement: the R ID, and the TC IDs that test it, or the EQ or OI that holds it up. Every TC appears here; a regression case goes under the requirement it protects. |
| Engineering questions | Each EQ from the PRD, unchanged, with who must answer and the TC IDs it holds up (`—` if none). Header row only if the PRD has none. |
| Open items | Each OI carried from the PRD and run state, plus gaps at the change-request cap, with who must answer and what it holds up. Header row only if none. |

Rules the check enforces:
- Every R in Test cases has a Coverage row, every TC has a place in Coverage, and every TC in Coverage exists and cites that R (a regression case that cites only a US may sit under any R).
- A regression case cites an R or US and says "must not break"; every other case cites at least one R and one US.
- `inputs:` names no coding spec, design brief or handoff check at this version or higher.
- IDs are matched as whole tokens (R1 never matches R10), in tables only.
- With `--prd`: every R in the PRD has a Coverage row, and every R, US, M, G, D or EQ cited in a table exists in the PRD. OI IDs are exempt.
- Markers are not checked here; the spec may quote them.

```format
headings:
- ## Affected areas and what must not break
- ## Test cases
- ## Coverage
- ## Engineering questions
- ## Open items
tables:
## Test cases => | ID | PRD IDs | Case | Type | Given | When | Then | Example data |
## Coverage => | Requirement | Test cases |
## Engineering questions => | ID | Question | For | Holds up |
## Open items => | ID | Item | For | Holds up |
fields:
- **Areas affected:**
- **Must not break:**
```
