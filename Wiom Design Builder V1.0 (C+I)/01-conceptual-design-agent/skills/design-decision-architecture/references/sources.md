# Sources — where the evidence lives and how to read it

Read this at the start of every run. Every location here can move; if one fails, say so and ask the user for the new location. Never fall back to memory.

## Contents

1. The rule sheet (primary input)
2. The builder repos (where the rules came from)
3. The OS and context documents (where obligations come from)
4. Reading the sheet reliably
5. Seed material from the 14 Oct 2026 skeleton (Derived, not settled)

---

## 1. The rule sheet

**Rules & Tradeoffs:** https://docs.google.com/spreadsheets/d/1m-LulZZyjg7oj1h4vDWYo0nZSgavWjq_5jpz3bEa4pc/edit

| Tab | gid | What it holds | Columns |
|---|---|---|---|
| Open Questions | (first tab) | 7 open questions; Q6 = the customer app's governing purpose | #, question, user (CSP / Customer) |
| Design Tradeoffs | 362054299 | 85 rules by Dhruv, from the context documents: SH-01..03, CSP-01..43, CX-01..39 | App, Section, ID, We do, We do not, Source, Type (S = stated, I = AI-inferred) |
| CSP Builder Rules | 528953722 | 491 rules from the CSP design builder: CSPB-C### (Conceptual), CSPB-I### (Implementation) | Dhruv's 7 + Category, Layer, Source status, Overlaps with Design Tradeoffs, Notes |
| Customer Builder Rules | 384111344 | 389 rules from the customer design builder: CXB-C###, CXB-I### | same as CSP Builder Rules |

Counts are as of 14 Oct 2026. Count again at every run, because people edit the sheet.

**Source codes in the Design Tradeoffs Source column:**
- L3.4 / L3.5 = Layer-3 principle docs
- 12 = CSP OS Principles; 13 = CSP Persona
- UAF = Unified Attention Framework
- CAD = Customer Adoption Doctrine
- DR = design rules

Resolve each code to a file under `org-context/` (§3) before you call anything Settled.

## 2. The builder repos

| Builder | Local clone | Folder |
|---|---|---|
| CSP | `~/wiom-builder-documents` (origin `wiom-tech/wiom-builder-documents`) | `Wiom Design Builder V1.0 (C+I)/` |
| Customer | `~/wiom-customer-design-builder` (origin `rukmumvatsalya/wiom-customer-design-builder`) | `Wiom Customer Design Builder V1.0 (C+I)/` |

Run `git pull --ff-only` before you cite anything. The Builder Rules tabs give each rule's file path, relative to that folder, in the Source column.

## 3. The OS and context documents (obligations)

Both builders carry a snapshot under `00-shared/rulebook/org-context/`:

- `00-global-context/`: company context (Wiom's objective), market, strategic tradeoffs, terminology
- `01-solution-context/`: 10 Systems Thinking, 11 Customer OS Principles (WIP), 12 CSP OS Principles (WIP), 13 CSP Persona, 14 Customer Persona, 15 Evidence Principles (WIP)
- `02-os-context/` (customer builder): the CSP OS docs and the Customer OS docs. Note: Closure and Recovery v3.0 say DRAFT in the header but "locked" in the filename; trust the header.
- `04-workflow-context/` (customer builder): address-to-install, booking-fee-to-address, netbox-recovery, recharge-to-isp-renewal, service-task-to-resolution. Each has steps and an issues register.

A rule counts as **Settled** only when it can be cited to a document whose own header says Locked or Final. WIP, Draft and Proposal sources make it **Derived** at best.

## 4. Reading the sheet reliably

The goal is one file per tab in `<run>/sheets/`: `design_tradeoffs.csv`, `csp_builder_rules.csv`, `customer_builder_rules.csv`, `open_questions.csv`. Use the first method that works. Then check each file's row count against §1, because a silently truncated read looks like a complete one.

1. **Google Sheets connector**, if it is connected: read each tab by range and write the CSVs.
2. **Ask the user to download the tabs.** In the sheet, open each tab and choose File → Download → Comma-separated values. Save the files into `<run>/sheets/` under the names above, then confirm. It takes about a minute and is the most reliable route.
3. **Claude in Chrome, copy and paste.** Do this only with the user's OK, because it overwrites their clipboard:
   1. Open the tab.
   2. Click a cell.
   3. Press cmd+a, then cmd+c.
   4. Run `pbpaste > <run>/sheets/<tab>.tsv`.
   5. Repeat for each tab.
4. **Claude in Chrome, counts only.** A gviz fetch inside the page answers small questions, such as row counts or a short range:
   `await (await fetch(location.href.split('/edit')[0] + '/gviz/tq?tqx=out:csv&gid=<gid>&range=<A1:G10>')).text()`
   Returning a whole tab through the tool gets truncated or blocked, so never use it as the export.
5. **Google Drive `read_file_content`** is fine for getting oriented but truncates long tabs. On 14 Oct it returned 78 of the 85 Design Tradeoffs rows and dropped CX-33..39. Never use it as the export.

Writing back to the sheet is outside this skill. It changes a shared team artifact, so ask the user before any write.

## 5. Seed material from the 14 Oct 2026 skeleton

The first skeleton of Document 2 was drafted on 14 Oct 2026 as a Claude Doc: https://claude.ai/code/artifact/4f8a46a7-9f28-4f74-a63f-e0cf93e78335

Everything below is **Derived**: proposals for the owner to confirm, change or drop. Never present any of it as decided.

**Candidate principles.** Each line gives the principle, then the Design Tradeoffs rows that follow from it.

| ID | Principle | Rows that follow |
|---|---|---|
| P1 | Show the truth: only what the system has done and ops can deliver | CSP-15/16/17, CX-16/17/18/19, SH-02 |
| P2 | People act by recognising, not by reading or interpreting | CSP-10/11/12/13, CX-28/30/31/39 |
| P3 | No blame, no pressure, no shame | SH-03, CSP-34/36/39/43, CX-27 |
| P4 | Attention is earned: silent by default; interrupt only when waiting causes harm | CSP-05, CSP-20..23/25/26, CX-37 |
| P5 | The system decides; Wiom is the one voice on price and terms | SH-01, CSP-07/40, CX-14/15 |
| P6 | Flexibility and adoption come before short-term revenue (customer) | CX-04, CX-08..13, CX-35/36 |
| P7 | Prove understanding before relying on it | CX-03/07/26, CSP-27/28 |
| P8 | Every state has a way forward, including failure | CSP-14, CX-33/34 |

Still open: whether the CSP stance rows (CSP-01..06, "CSP viability as a floor") make a ninth principle.

**Rule classes:**
1. Foundational constraint
2. Commercial policy
3. Experience principle
4. Implementation standard
5. Process rule

**Trade-off precedence**, highest first:
1. Rights and OS obligations
2. Truth and no harm
3. Understanding
4. Effort and speed
5. Operating efficiency
6. Comfort and delight

**Conflicts already found in the sheets.** Each needs a resolution, or an owner to decide it.

- CSP tone: CSP-30 against wioms-way Pillar 2.
- Celebration on the CSP side: CSP-29 against wiom-motion D-4, which is Locked.
- Customer tone: CX-20 against customer-wioms-way Pillar 2.
- Autopay: CX-10 against WF-13c.
- Who sets expectations: CX-19 against ST-06b, downgraded on 8 Sep.
- Whether to teach the model: CX-01/02 against the customer personas.
- The word "Recharge" on CSP surfaces: the language-agent whitelist against copy-agent v1.1, glossary rule 7 and CSP-41.
- Monthly-equivalent prices: PFD-11 against the PAYG anchor.
- Terminology precedence (Operational Terminology against glossary.md): never ruled.

**Proposed worked-example journey:** Welcome Internet to First Recharge. Workflow context: `recharge-to-isp-renewal` steps 01–02. Live violations the builders flag:
- the M:SS countdown on the payment screen
- the grace-period copy that opens with "अरे!" (CAF §3)
