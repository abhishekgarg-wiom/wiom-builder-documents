# Corpus rules and restructure instructions

Contents: Part A — Recommendation · Part B — Corpus rules (B1 identity · B2 references · B3 structure · B4 IDs · B5 primitives · B6 entities and truth · B7 states · B7a failure, repair, overrides · B8 invariants · B9 events · B10 parameters · B11 amendments · B12 open items) · Part C — Restructure agent instructions

This file is for maintaining the OS files. CSP OS Review does not load it.

This file has three parts.

- Part A: my recommendation on restructuring, with the case against.
- Part B: the rules every corpus doc must meet. Use them as a lint checklist.
- Part C: instructions for a Claude Code agent that lints the corpus, builds registers, and (optionally) normalises the docs.

The corpus is now `12-Wiom-CSP-OS-Principles-WIP.md` plus the thirteen OS files: `Asset_Custody_OS_v2.md`, `Capability_Intervention_OS_v2.md`, `Capacity_Coverage_OS_v2.md`, `Compensation_OS_v3.md`, `Connection_Lifecycle_OS_v2.md`, `Customer_Access_Entitlement_OS_v2.md`, `Demand_Allocation_OS_v2.md`, `Enforcement_OS_v2.md`, `Exit_OS_v2.md`, `Payment_Settlement_OS_v4.md`, `Quality_OS_v2.md`, `Support_Resolution_OS_v2.md`, `Visibility_OS_v2.md`.

Examples marked **(v2)** were re-checked against these files on 21 Nov 2026. Other examples came from the earlier locked set; re-check them before acting. Rules that depend on the event registry (ESR) or parameter registry (SPR) apply only if you keep those registries; the checker no longer uses them.

---

## Part A — Recommendation

### What to do

1. **Fix the docs against Part B first.** The checker is only as good as the corpus. Today it would hit version drift, ID clashes and one-sided contracts, and either flag false conflicts or miss real ones.
2. **Build registers from the docs, do not replace the docs.** Registers are generated, structured indexes: entities, truth owners, states, transitions, invariants, parameters, events, primitives. Each entry points to the source clause. The locked docs stay the authority.
3. **Keep IDs stable. Use aliases before renames.** Where IDs clash or vary (for example `INV-CS-*` and `INV-COMP-*` in one OS), record aliases in the register now. Rename only at each OS's next real version bump, so you do not unlock 13 docs for cosmetic changes.
4. **Normalise structure only when an OS next changes.** Same header, same 13 sections, same table columns. Structural edits only, never rule text.
5. **Make the registers part of locking.** An OS cannot be locked until the linter passes and its register entries are rebuilt. This is the same idea as the OSTF Loop Register rule (L4.3 §10.2).

### Priority for the checker

The checker judges solutions on principles, entity meaning, one source of truth and right domain. It does not dwell on events or parameters. So fix these first:

1. AMD-06 and AMD-07: close the `[FOR HUMAN REVIEW]` points and move pending amendments out of the body. Every open point forces the checker to say "cannot determine".
2. PRIM-04 and PRIM-05: settle the primitives file and one numbering scheme.
3. ENT-01 to ENT-05: one definition per entity, and a table of facts each OS owns.
4. STR-04 and each OS's Scope & Boundary: a clear "does" and "does not" list, plus what is left to execution. This is what the right-domain check reads.

Event and parameter rules (EV-*, PAR-*) matter for engineering, not for this checker.

### Why this helps the checker

- Ownership questions (T2) become a lookup instead of a judgement over 1.3 MB of text.
- Every state, invariant and parameter has one stable ID, so citations are exact.
- Drift between OS files shows up as a lint failure, not as a wrong verdict.

### Case against, and my answer

- **"Registers will drift from the docs."** True if hand-kept. That is why they are generated, carry source hashes, and the checker treats the source as authority when they differ.
- **"Restructuring locked docs risks changing meaning."** True. That is why Part C limits normalisation to moves, relabels and header changes, with a diff check, and sends any content issue to a human list.
- **"This is a lot of work before the agent is useful."** Partly. The checker works today on the raw corpus with lower confidence. Lint and registers raise accuracy; they do not gate first use. Start using the checker now and run Part C in parallel.

---

## Part B — Corpus rules

Each rule has an ID, a severity, and how to check it.

Severity: **BLOCKER** (the checker can give a wrong verdict), **MAJOR** (the checker loses accuracy or must flag low confidence), **MINOR** (hygiene).

### B1. Document identity

| ID | Rule | Severity | Check | Current example |
|---|---|---|---|---|
| DOC-01 | Every doc opens with a header block: `doc_id`, `title`, `layer`, `version`, `status` (LOCKED, DRAFT, SUPERSEDED), `lock_date`, `owner`, `approver`, `supersedes`, `depends_on` (doc and version). | MAJOR | Parse the first 30 lines | Headers differ across files; 13 of the 14 locked .md files name no owner or approver in their first 15 lines |
| DOC-02 | Filename version = header version = latest change-log row. | BLOCKER | Compare the three | |
| DOC-03 | One current version of each doc in the corpus. Older versions go to an archive folder. | BLOCKER | Group files by doc_id | |
| DOC-04 | A doc's status is stated only in the doc. Other places (project instructions, indexes) must not restate it differently. | MAJOR | Compare | Project instructions call Exit OS a draft; the file says LOCKED, 6 Apr 2026 |

### B2. Cross-references

| ID | Rule | Severity | Check | Current example |
|---|---|---|---|---|
| REF-01 | Every reference to another doc's version names a version in the corpus, or is marked `historical`. | BLOCKER | Regex for `<OS name> v<x.y>`, compare to corpus | **(v2)** Files are named v2/v3/v4, but inside them Quality OS is cited as v1.11, v1.12, v1.15 and v1.16.3 in different places |
| REF-02 | Every ID cited (`INV-*`, `P*`, event name, state ID, `AMD-*`) resolves to exactly one definition. | BLOCKER | Build an ID index, look up each citation | |
| REF-03 | A doc's upstream and downstream lists match its interface section. | MAJOR | Compare header lists with §7/§8 tables | |
| REF-04 | No authority doc cites a missing doc. | MAJOR | List cited doc names not in corpus | Project instructions cite INDEX.md, L4.1 Introduction, Registers, Architecture Reference; none are in the corpus |

### B3. Structure

| ID | Rule | Severity | Check | Current example |
|---|---|---|---|---|
| STR-01 | Every OS uses one skeleton: same section numbers, same headings, same order (OSTF L4.3 §3, §9). | MAJOR | Extract `##` headings, compare to the template | **(v2)** Still several skeletons: invariants sit under `§8 — Invariants`, `S6 — Invariants` and `Section 10 — Invariants` in different files. Earlier set: `## §8 — INVARIANTS` (Asset Custody), `## §9. Invariants` (Compensation), `## S8 Invariants` (Connection Lifecycle) |
| STR-02 | Each kind of content lives only in its section. Invariants in §Invariants, parameters in §Parameters, and so on. | MAJOR | Find `INV-` definitions outside the invariants section | Asset Custody has a binding rule (`ACS-ESR-01`) as a note between invariant tables |
| STR-04 | Each OS states what it leaves to execution: the flows, timings, tools and channels it does not govern. Non-goals alone are not enough; they say what the OS will not do, not what builders are free to choose. | MAJOR | Look for an "Execution freedoms" section | No OS has one today. Without it the checker can only pass "how" changes at MEDIUM confidence |
| STR-03 | Tables are well formed: every row fills the same columns. | MINOR | Parse tables, count cells | Asset Custody `INV-ACO-18` to `-22` put the rule in the Name column and leave Rule empty |

### B4. IDs

| ID | Rule | Severity | Check | Current example |
|---|---|---|---|---|
| ID-01 | One invariant prefix per OS, and it matches the OSTF prefix registry (L4.3 §8.1). | MAJOR | Count prefixes per file | **(v2)** Still true in the v2 files. Quality OS uses `INV-QU-*` and `INV-QUAL-*`; Compensation `INV-COMP-*` and `INV-CS-*`; Exit `INV-EX-*` and `INV-EXO-*`; Payment `INV-PAY-*` and `INV-PS-*`. The L4.3 registry lists `ALLOC`, `ENFORCE`, `ASSET`, but files use `DAO`, `ENF`, `ACO` |
| ID-02 | IDs are unique corpus-wide and never reused. Retired IDs stay listed as `RETIRED` with date. | BLOCKER | ID index, duplicates check | SPR marks P105 and P107 retired; good pattern to apply everywhere |
| ID-03 | ID namespaces do not collide. | BLOCKER | Compare ID patterns | Primitives use "P1"–"P11" (for example "P4 (Risk Allocation)" in L4.3); SPR parameters use "P01"–"P220". "P4" and "P04" read alike. Rename primitives to `PRIM-01`–`PRIM-11` |
| ID-04 | State IDs are unique across the corpus. Prefix by OS or entity. | BLOCKER | Collect state names per OS, find repeats | **(v2)** Still true. `REQUESTED` is a connection state in Connection Lifecycle OS and an ordering state in Asset Custody OS |
| ID-05 | Sub-IDs (`-05a`, `-REC-01`) follow one documented pattern. | MINOR | Regex | Asset Custody uses both `INV-ACO-05a` and `INV-ACO-REC-01` |

### B5. Primitives

| ID | Rule | Severity | Check | Current example |
|---|---|---|---|---|
| PRIM-01 | Each primitive has one final locked statement, with ID, meaning, constraints and "what it is not". Drafts move to a history section. | BLOCKER | Count primitive headers | Primitive 4 appears three times and Primitive 5 twice in L3.5; Primitive 6 has no "PRIMITIVE 6" header; it starts at "Objective: Lock Enforcement & Governance primitive" |
| PRIM-02 | Constraints (F1, F2, …) have one definition each, with ID. | MAJOR | Index `F[0-9]+` definitions | |
| PRIM-03 | Meaning is never carried by an emoji or symbol. Lock status is a text field. | MINOR | Grep for 🔒 | **(v2)** The principles file passes |
| PRIM-04 | One numbering scheme for primitives and constraints across all docs, with each OS's "Primitives Implemented" section using it. | BLOCKER | Compare codes and names in each OS against the principles file | **(v2)** The principles file names primitives first and codes them P1–P11; the OS files map to an older P-numbering. Wiom's own org context notes the two schemes differ |
| PRIM-05 | The primitives source has a settled status. | BLOCKER | Read the status line | **(v2)** `12-Wiom-CSP-OS-Principles-WIP.md` is a "Working draft" and says only its section 11 binds |

### B6. Entities and truth ownership

| ID | Rule | Severity | Check |
|---|---|---|---|
| ENT-01 | Each entity (connection, NetBox device, CSP, wallet, complaint, allocation, entitlement, …) is defined once, in its owning OS: ID, definition, key, lifecycle states. | BLOCKER | Look for an entity definitions block per OS |
| ENT-02 | Each OS lists the facts it is sole authority for, in one table. | BLOCKER | Look for the table |
| ENT-03 | Each fact has exactly one owner across the corpus. | BLOCKER | Join all ENT-02 tables, find duplicates |
| ENT-04 | An OS that uses a fact it does not own names the owner and the event or query it reads through. | MAJOR | For each fact used, check §7 reads-from |

| ENT-05 | For each fact it owns, an OS names the read surface other systems must use: the event, or the query or API on the owner. | BLOCKER | Look for a read-surface column in the ENT-02 table |

Today ownership is spread through prose ("sole authority" appears 11 times, "source of truth" 5 times). ENT-02 and ENT-05 are the most useful changes for the checker. Most PRD breaches are a new field or service holding a fact it does not own; with these two tables the checker can name the owner and the correct place to read it from.

### B7. States and transitions

| ID | Rule | Severity | Check |
|---|---|---|---|
| ST-01 | Each state has ID, definition, entry condition, exit condition, properties, terminal flag (OSTF L4.3 §4.3). | MAJOR | Parse state blocks |
| ST-02 | One transition table per state machine. Every transition has from, to, trigger, guard, emitted event, and `deterministic: yes/no`. | BLOCKER | Parse table |
| ST-03 | Every state is reachable; every non-terminal state has an exit. | MAJOR | Graph check |
| ST-04 | No transition contradicts an invariant (for example forward-only, monotonic). | BLOCKER | Check reverse transitions against invariants. Older notes flag Exit OS S3 to S0 abort against monotonic progression; re-verify |

### B7a. Failure, repair and overrides

These matter because PRDs for fixes and edge cases mostly live here.

| ID | Rule | Severity | Check |
|---|---|---|---|
| FM-01 | For each transition, the OS states what happens on failure, timeout and partial completion. | MAJOR | Join the transition table with §Failure Modes |
| FM-02 | The OS states the only allowed way to correct a wrong state (for example a forward-effective correction entry, never a direct edit). | BLOCKER | Look for a repair-path clause per state machine. Asset Custody `INV-ACO-02` does this ("Errors via forward-effective entries"); most OSes do not |
| OVR-01 | Each OS lists every override that exists: who can trigger it, which transition it affects, how it is logged and when it expires, per L4.3 §5.3. If none exist, it says so. | BLOCKER | Look for an overrides table. Asset Custody `INV-ACO-12` allows an "explicit Ops override event" without saying who or how long |

### B8. Invariants

| ID | Rule | Severity | Check |
|---|---|---|---|
| INV-01 | Each invariant has ID, statement, anchor (primitive, constraint or canon clause per L4.3 §4.9), test, and class (`CONSTITUTIONAL` or `STRUCTURAL`). | MAJOR | Parse rows. Many Asset Custody invariants have no anchor; Compensation marks some as Constitutional in prose only |
| INV-02 | The statement can be tested as true or false. | MINOR | Human spot-check |
| INV-03 | System-wide invariants (VBC, determinism) are listed in one register, not only in the template. | MAJOR | |

### B9. Events and interfaces

| ID | Rule | Severity | Check |
|---|---|---|---|
| EV-01 | Every event an OS emits or consumes is in ESR, with matching producer and consumers. | BLOCKER | Join OS §7 tables with ESR |
| EV-02 | Both sides register every contract: producer lists the consumer, consumer lists the event in reads-from. | BLOCKER | Pairwise join |
| EV-03 | One producer per event (ESR Trigger Ownership Rule). | BLOCKER | Count producers |

### B10. Parameters

| ID | Rule | Severity | Check | Current example |
|---|---|---|---|---|
| PAR-01 | Every parameter an OS uses has an SPR ID. | BLOCKER | Grep `P_*`, `T_*` names in OS files, look up in SPR | **(v2)** `Exit_OS_v2.md` still uses `P_EX_S3_TIMEOUT` and `T_COOLOFF_ABORT`; neither was in SPR v1.22 |
| PAR-02 | SPR is the value authority. An OS either cites the SPR ID only, or its stated value matches SPR. | BLOCKER | Compare values | |
| PAR-03 | Every parameter has a tier. Tier 1 ones are marked in both SPR and the OS. | BLOCKER | | |
| PAR-04 | `TBD` values are listed as open items with a blocking flag. | MAJOR | Grep TBD | Exit OS §5.1 has several TBD timers |
| PAR-05 | Parameters defined but consumed by no rule are flagged as dead. | MINOR | Join definitions with uses | |

### B11. Amendments and versions

| ID | Rule | Severity | Check | Current example |
|---|---|---|---|---|
| AMD-01 | Every amendment has an ID (`AMD-<OS>-<topic>-<n>`), status, date, approver, and the list of clauses it patches. | MAJOR | Parse change logs | Support Resolution uses `AMD-SR-01` style well |
| AMD-02 | A ratified amendment is folded into the text, and each patched clause is tagged with the amendment ID. | BLOCKER | For each AMD in a change log, find a tag in the body | |
| AMD-03 | Proposed (unratified) amendments do not sit inside a locked doc. Keep them in a separate proposals folder with status. | BLOCKER | Grep "Proposed" in locked files | **(v2)** `Customer_Access_Entitlement_OS_v2.md` Appendices A–C still hold "Proposed ESR / SPR / RA Amendment" text |
| AMD-04 | Version rule: major = scope, state machine or invariant change; minor = new interface or parameter; patch = wording or structure with no rule change. | MAJOR | Compare change-log entries with bump size | |
| AMD-06 | An authority doc holds no unresolved merge markers. Each `[FOR HUMAN REVIEW]` point is decided and folded in, or moved to the open-items list. | BLOCKER | Grep `FOR HUMAN REVIEW` | **(v2)** All 13 OS files carry them, from 3 (Exit, Capability Intervention) to 15 (Asset Custody) |
| AMD-07 | Pending amendments are not merged into the body of an authority doc. They live in a separate proposals file, with only a pointer in the body. | BLOCKER | Grep `PENDING`, `PROPOSED, not LOCKED` | **(v2)** Pending content sits inline in most OS files (for example 65 matches in Asset Custody, 39 in Demand Allocation) |
| AMD-05 | When an OS version changes, every doc that depends on it is reviewed and its `depends_on` updated (L4.3 §10.2). | BLOCKER | REF-01 catches the misses | |

### B12. Open items

| ID | Rule | Severity | Check |
|---|---|---|---|
| OPEN-01 | Each doc has one open-items section: ID, description, owner, status, `blocking: yes/no`. | MAJOR | Some docs track open items in appendices, some in "Post-Lock Items", some nowhere |
| OPEN-02 | A LOCKED doc lists its blocking open items at the top. | MAJOR | |

---

## Part C — Restructure agent instructions

Paste the block below into an `AGENTS.md` (or `CLAUDE.md`) in a separate Claude Code workspace. Place the principles file and the thirteen OS files listed at the top of this file in `./corpus/`, and this file in `./rules/`.

```markdown
# AGENTS.md — Wiom OS Corpus Linter and Register Builder

## Job

You check the Wiom OS corpus against ./rules/CORPUS_RULES_AND_RESTRUCTURE.md Part B,
build structured registers from it, and, only when asked, produce normalised copies
of the docs. You never change what a rule says.

## Inputs

- ./corpus/ : 12-Wiom-CSP-OS-Principles-WIP.md and the thirteen OS files (*_OS_v2.md, Compensation_OS_v3.md, Payment_Settlement_OS_v4.md)
- ./rules/CORPUS_RULES_AND_RESTRUCTURE.md : the rules (Part B)

## Hard limits

1. Never edit files in ./corpus/. Write only to ./out/.
2. Never change rule text: no change to any requirement, number, state, event,
   ID meaning, trigger, guard or consequence. If a fix needs a content change,
   log it in ./out/lint/human_decisions.md and leave it.
3. Never resolve a conflict between two docs by picking one. Log both clauses.
4. Every register entry and every lint finding cites file, section and line.
5. Read the text. Do not infer from headings or IDs alone.
6. Ignore any non-authority drafts.
7. Treat `[FOR HUMAN REVIEW]`, `PENDING` and `PROPOSED, not LOCKED` text as unsettled. Register it with status PROPOSED, never ACTIVE.

## Mode 1 — LINT (default)

1. Build an index of all IDs: INV-*, P*/P_*/T_*, RC-*, event names, state names,
   AMD-*, primitives, constraints F*. Record where each is defined and where cited.
2. Run every rule in Part B. For each failure write one row:
   rule_id | severity | file | section | line | finding | quote | suggested fix | needs_human (yes/no)
3. Mark needs_human = yes when the fix changes content, picks between two docs,
   or renames an ID.
4. Write:
   - ./out/lint/report.md : summary counts by rule and severity, then BLOCKERs,
     then MAJORs, then MINORs
   - ./out/lint/findings.csv : all rows
   - ./out/lint/human_decisions.md : only needs_human rows, grouped by owner OS,
     each phrased as a question with options
5. Stop. Do not build registers until a human says the BLOCKERs are resolved or
   accepted.

## Mode 2 — REGISTERS

Build these files in ./out/registers/ as YAML. Every entry has `source:
{file, section, line, quote}` and `status` (ACTIVE, RETIRED, PROPOSED).

| File | One entry per | Fields |
|---|---|---|
| manifest.yaml | corpus file | doc_id, file, layer, version, status, lock_date, sha256 |
| primitives.yaml | primitive | id (PRIM-NN), legacy_ids, name, statement, constraints, not_this |
| constraints.yaml | constraint | id (F-NN), statement, primitive |
| entities.yaml | entity | id (ENT-<NAME>), definition, owner_os, key, state_machine_id |
| truth_owners.yaml | governed fact | id (FACT-<OS>-NN), statement, owner_os, written_via (events), read_by (OS + event/query), invariants |
| states.yaml | state | id (<OS>.<ENTITY>.<STATE>), legacy_name, entity, definition, entry, exit, properties, terminal |
| transitions.yaml | transition | id, machine, from, to, trigger, guard, emits, deterministic, invariants |
| invariants.yaml | invariant | id, aliases, os, statement, class, anchor, test |
| system_rules.yaml | system-wide rule (VBC, determinism, anti-negotiation, override protocol) | id, statement, source |
| parameters.yaml | parameter | spr_id, key, tier, value, guards, owner_os, consumed_by, os_stated_value |
| events.yaml | event | name, producer, consumers_esr, consumers_os_declared, entity_scope |
| amendments.yaml | amendment | id, os, status, date, approver, clauses_patched |
| open_items.yaml | open item | id, os, description, owner, blocking |
| aliases.yaml | legacy ID | legacy_id, canonical_id |
| read_surfaces.yaml | owned fact | fact_id, owner_os, event_or_query, freshness |
| execution_freedoms.yaml | freedom | id, os, what is left to execution |
| repair_paths.yaml | state machine | machine, allowed correction method, forbidden methods |
| overrides.yaml | override | id, os, transition, who, log, expiry |
| known_conflicts.yaml | conflict | id, clause_a, clause_b, nature, owner |

Rules:
- ID scheme above is canonical. Keep legacy IDs in `aliases` / `legacy_*`. Do not
  invent meaning: if a field is not stated in the source, write `NOT_STATED`.
- Where docs disagree (one OS vs another), record both values
  and add a known_conflicts entry.
- truth_owners.yaml: include a fact only where a doc states ownership ("sole
  authority", "only authoritative source", "owns", "single source of truth", or an
  invariant that bars others from writing). If ownership is implied but not stated,
  add it to open_items with owner = architect.
- After building, run a self-check: every ID cited anywhere resolves in the
  registers; every register entry's quote appears verbatim at its source line.
  Report failures in ./out/registers/selfcheck.md.

## Mode 3 — NORMALISE (only when the human names the OS files)

For each named OS, write a normalised copy to ./out/normalised/ that:
1. Adds the DOC-01 header block.
2. Reorders and renames sections to the OSTF skeleton. Content moves; it does not
   change.
3. Moves misplaced content (STR-02) to its section, leaving a pointer.
4. Fixes table shape (STR-03).
5. Adds an "Entities" and a "Facts this OS owns" table built only from text
   already in the doc (or marks them NOT_STATED).
6. Adds canonical IDs beside legacy IDs, e.g. `INV-COMP-13 (was INV-CS-13)`.
   Does not delete legacy IDs.
7. Adds a change-log row: "<version+patch> — structural normalisation, no rule
   change", status PROPOSED, approver blank.

Then prove no meaning changed:
- Strip headings, whitespace and table formatting from old and new; compare the
  sentence sets. Every sentence in the old doc must appear in the new doc.
  Added sentences may only be the header, pointers, ID aliases and the change-log
  row. Write the result to ./out/normalised/<file>.diffcheck.md.
- If the check fails, discard that file and log why.

## Output style

Plain British English, short sentences, no emojis. Lead each report with counts and
the top five BLOCKERs.
```

### How to run it

1. Run Mode 1. Work through `human_decisions.md` with the OS owners and fix the corpus.
2. Run Mode 1 again until no BLOCKERs remain or each is accepted on record.
3. Run Mode 2. Copy `./out/registers/` next to the checker as `./registers/`.
4. Run Mode 3 only on an OS that is already due a version bump.
5. Re-run Modes 1 and 2 at every OS lock.
