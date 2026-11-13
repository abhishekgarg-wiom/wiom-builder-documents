# Implementation Design Agent — Wiom Unified Design Builder (C+I) V2.0

**Status:** DRAFT, awaiting Ashish Agrawal's lock · **To run it:** paste [`RUN_PROMPT.md`](RUN_PROMPT.md) to Claude with this folder's path and a handed-over run directory.

This is the **implementation half** of the Wiom Unified Design Builder, packaged on its own for the people who turn confirmed concepts into visual designs. It covers both apps:

- the CSP side (CSP, Admin, Technician; the CSP app and the Technician App);
- the Customer side (the customer app).

It starts from a concept the decider has already confirmed in the **Conceptual Design Agent** package. It ends with a QA-checked Design Package, the decider's visual sign-off, and then, on both sides, the accepted design built as an APK from the app's own repo (I11) and the engineering handoff made from that APK (I12): a page published as an Artifact, which opens with an interactive prototype of the APK's own captured screens, and a Markdown review file with the same content.

| Side | I11 builds from | Branch | Build |
|---|---|---|---|
| CSP | `https://github.com/wiom-tech/wiom-csp-app-apr09` | `master` (the default; never `main`) | mock flavour |
| Customer | `https://github.com/wiom-tech/customer-app-kotlin` | `main` | `qaDebug` |

## The flow

```mermaid
flowchart LR
  H([Run directory handed over<br/>concept confirmed]) --> I0[I0 Entry check]
  I0 --> I1[I1 Journey] --> I2[I2 Hierarchy] --> I3[I3 Components] --> I4[I4 Motion]
  I4 --> I5[I5 Spec drafts] --> I6[I6 Visuals, structure]
  I6 --> GL{{Gate L<br/>specs lock}}
  GL --> I7[I7 Copy] --> I8[I8 Visuals, final] --> I9[I9 Values] --> I10[I10 QA<br/>SHIP or HOLD]
  I10 --> GV{{Gate V<br/>visual sign-off}}
  GV --> I11[I11 Build<br/>APK from the app repo] --> I12[I12 APK handoff<br/>page + review file, from the APK]
  I1 -. "concept found wrong" .-> RET([Back to the<br/>Conceptual package])
```

The procedure files set the checkpoints between these stages and the customer builder's extra lanes: payment flows, recharge understanding, belief stabilisation and chat states. Any lane, not only the journey, can send a concept back.

## What is in this folder

| Folder | What it is |
|---|---|
| `csp-design-builder/` | The CSP builder's shared layer (`00-shared/`), its Implementation Design Agent (`02-implementation-design-agent/`), the parked later versions (`90-later-versions/`: Figma, code) and its records (`99-reference/`) |
| `customer-design-builder/` | The same for the customer builder, plus its build records (`_build/`) |
| `MANIFEST.md` | Every file, with its role, and the reference copies with the reason for each |

Each builder's top-level `README.md`, `MANIFEST.md`, `RUN_PROMPT.md` and `CHANGELOG.md` are included unchanged. They describe the whole builder, including the conceptual half, which is not run from this folder.

**Reference copies.** Some files of the conceptual half are copied in, because an implementation lane reads or cites them:

- Design QA cites the conceptual lanes' contracts and formats as authority.
- `concept-format.md` says how `SOLUTION_CONCEPT.md` is written.
- The customer persona canon is read by the copy, journey and payment-flows lanes.

`MANIFEST.md` lists each one and why. They are never run as a stage here.

**Org context.** The CSP builder reads Wiom's org context from the repo's `context/` folder (`../../../../context/` from `csp-design-builder/`). Use this package from a clone of `wiom-tech/wiom-builder-documents`, where that folder exists. The customer builder carries its own snapshot in `00-shared/rulebook/org-context/`.

## The hand-over

The conceptual team passes you the **run directory**, `design-runs/<problem-slug>/`. Its entry check (I0) needs:

- `MISSION_NOTEBOOK.md`, with these gate-log lines:
  - `CONCEPT CONFIRMED v<n> by <name>`, with the decider's words;
  - `HANDED OFF to [customer-]implementation-design-agent … — PAUSED: hand-over to the Implementation Design Agent package`;
  - and §7 Concept hand-off, complete.
- The frozen files §7 lists:
  - `DIAGNOSIS.md`, `SOLUTION_CONCEPT.md`, `PERSONA_BRIEF.md`;
  - `STAGE0_CRITIQUE.md`, `CONCEPT_VALUES_CHECK.md`, `CONCEPT_BOARD.html`;
  - the pair it came from.
- `ROUTING.md`, which names the side.

Work in that same run directory.

- **If I0 fails,** send the run directory back with what is missing.
- **If a lane finds the concept wrong** (`J-CONCEPT-CONFLICT`, or a finding that the diagnosis or concept is wrong):
  - record `RETURNED to [customer-]conceptual-design-agent` with the reason and the proposed entry;
  - send the run directory back.

  The conceptual team runs the amendment, the decider re-confirms, and the run comes back to you. I0 then re-runs. Never design around a concept you think is wrong.

## Keeping it current

This folder is **generated**. Do not edit it here. Its source is `Wiom Unified Design Builder (C+I) V2.0/` in `wiom-tech/wiom-builder-documents`: `csp-design-builder/` and `customer-design-builder/`. Change the source, then run `python3 00-router/split-packages.py --build` there. Without `--build`, the script only checks that this package still matches its source.
