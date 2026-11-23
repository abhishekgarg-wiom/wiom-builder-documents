---
name: concept-board
description: C4 of the Conceptual Design Agent — renders the two solution concepts as one self-contained page of words, flows and diagrams (CONCEPT_BOARD.html in the run directory) for the decider to compare and choose from before Gate C — side by side, each with its JTBD proof, leading metrics and highlighted gaps. Applied in-flow by the session running conceptual-design-agent; launches no subagents. A view, never a source. Use at C4, before any presentation or Gate C turn when a concept version changed, or when asked to "show the concepts", "concept board", "compare the two concepts".
---

# Concept Board — C4, show the two concepts

Status: v1.1 DRAFT (two concepts) — awaiting Ashish Agrawal's lock (v1.0 written 2026-09-28; v1.1 2026-10-26). Flags: `CB-`.

This skill puts you in the concept-board lane (Lane Map in `01-conceptual-design-agent/skills/conceptual-design-agent/SKILL.md`): render the concept files as one page the decider can read on a laptop or a phone. Phase B now produces two concepts (concept-format, "Two concepts"), so the page shows both — the comparison first, then each concept in full, with its JTBD proof, its leading metrics and its gaps highlighted. The board is a **view**. The files stay the source, and the decider confirms a concept file at Gate C (`01-conceptual-design-agent/skills/problem-diagnosis/SKILL.md` §4), never the board.

## 1. When it runs

- **C4**, once C3 has written both concepts (with §L), their values checks, proofs, leading metrics and gap reports, and `CONCEPT_COMPARISON.md` — and `paircheck.py`, `proofcheck.py`, `metriccheck.py` and `gapcheck.py` pass (conceptual-design-agent CR10).
- **Before every later presentation or Gate C turn** in which either concept's `v<n>.r<k>` or the comparison's differs from the board's stamps. A board whose stamps do not match is stale (`CB-STALE`) and is never shown as current.
- **Once at CONCEPT CONFIRMED**, to stamp and freeze it (§6).

## 2. Inputs and output

Read each input in full every time. All live in `design-runs/<problem-slug>/`. `<X>` is each concept letter, A then B.

| Input | Sections used | Format owner |
|---|---|---|
| `DIAGNOSIS.md` (the version the concepts' "Built on" names) | Header, §S1–§S4 | `…/problem-diagnosis/diagnosis-format.md` §3 |
| `PERSONA_BRIEF.md` | §1, §2, §5, first line of §8 | `…/persona-brief/SKILL.md` |
| `CONCEPT_COMPARISON.md` | Header, §P1–§P5 | `…/problem-diagnosis/comparison-format.md` |
| `SOLUTION_CONCEPT_<X>.md` | Header + carried risks, §1–§12, §L, §K, §F | `…/problem-diagnosis/concept-format.md`; §L: `…/system-design-lens/SKILL.md` |
| `JTBD_PROOF_<X>.md` | Header, §0–§6 | `…/jtbd-proof/proof-format.md` |
| `LEADING_METRICS_<X>.md` | Header, §0, §3, §4, §5 | `…/leading-metric-proof/metrics-format.md` |
| `CONCEPT_GAPS_<X>.md` | Header, §0–§2 | `…/concept-gap-finder/gaps-format.md` |
| `CONCEPT_VALUES_CHECK_<X>.md` | pillar table, overall verdict, `W-` flags | `00-shared/agents/wioms-way.md` (V1.0 call points) |

(`…` = `01-conceptual-design-agent/skills`.) Template: `01-conceptual-design-agent/skills/concept-board/template.html`. Output: `design-runs/<problem-slug>/CONCEPT_BOARD.html` — the only file this lane writes. Under `DX-SINGLE-CONCEPT` there is one concept: the other letter's stamp meta, chip, article and rows are deleted, and the comparison's §P3–§P4 blocks with them; the remaining concept keeps its own letter.

A missing file or empty section is shown as a gap ("Not written yet — `<file>` `<§>`") and raises `CB-MISSING-INPUT`. Never fill a gap from memory or the conversation.

## 3. Board sections and their sources

Keep this order. Every content block carries `data-src="<file> <§>"`; a derived block also names its derivation, e.g. `data-src="SOLUTION_CONCEPT_A.md §6 (grouped by Realised in)"`.

| # | Board section | Source — quote (verbatim) or derive (mechanical) |
|---|---|---|
| 0 | Header stamp | both concept headers: slug, Status, Built on, Decider; comparison Status; generated-at from the clock |
| 0a | Gap alert (only if either concept has an open CRITICAL gap) | derive: the CRITICAL lines of each `CONCEPT_GAPS_<X>.md` §0, letter-prefixed |
| 0b | Values alert (only if a pillar is ❌) | derive: the ❌ rows of each values check, letter-prefixed |
| 0c | Risks carried from the diagnosis | the shared header block (concept A's copy) |
| 1 | The problem | DIAGNOSIS §S1, §S2, §S4; the shared concept §2 |
| 2 | Who it is for | PERSONA_BRIEF §1, §2, §5 (one fear per line, tags kept), §8 first line |
| 3 | Two concepts side by side | `CONCEPT_COMPARISON.md` §P1 (difference test and lines), §P2 table, §P3, §P4, §P5 question — verbatim |
| 4 | Directions considered | the shared §3 + §L rows joined on direction `#`; derive: transpose (attributes as rows, directions as columns), the developed directions marked with their concept letter from §3 Verdict |
| X.1 | The solution in words | concept §1; the direction it develops + reason from the opening of §4 |
| X.2 | How it works, per actor | concept §4, incl. failure, no action, offline |
| X.3 | Flows | every mermaid block in concept §5, verbatim, captioned with its heading |
| X.4 | JTBD proof | proof §0 (receipt table and lines), §2 (both tables and the enters / move / match lines), the §1.2 and §4 charts verbatim, §3 (each JTBD's quote, Done when, chain table, verdict line), §5 |
| X.4b | Leading metrics | metrics §0 (receipt table and lines), §3 (each metric's definition table, movement table and verdict line), §4 stress tests |
| X.5 | Gaps | gaps header `Scanned:` line, §0 (verdict and highlights), §1 coverage map, §2 gap table |
| X.6 | Why this concept holds | concept §L closing paragraph; §11 |
| X.7 | Traceability | concept §6, both tables |
| X.8 | Boundaries | this concept's direction: its §L boundary cell and §3 doctrine-fit cell; §7 non-goals; derive: open `DX-DOCTRINE` flags from §F |
| X.9 | How we'll know it worked | concept §8, in the file's own structure |
| X.10 | Risks | concept §9 |
| X.11 | Values check | that concept's values-check table, overall verdict, `W-` flags |
| X.12 | Decisions still open | derive: §10 questions with no recorded answer and §K rows not RESOLVED, then answered ones with their one-line answer; open flags from §F, §L (`SD-`), values (`W-`), proof §6 (`JP-`), leading metrics §5 (`LM-`) |
| X.13 | What implementation would design (preview) | concept §12; derive: §6 elements grouped by "Realised in" |
| 5 | Sources | each input with its version or stamp, or its last-modified time (`date -r <file> "+%F %H:%M"`) when it carries none |

Sections X.1–X.13 are the template's per-concept article, filled for A, then for B. Table headers are copied from the source table's own header row; the §L columns come from the file, not from memory. **Mechanical** means copy, filter by a named field, count, group by a named field, join on an ID, transpose, or set a class from a closed value (a verdict, a severity, a coverage status — the template's comments name the classes). Never summarise, shorten, reorder inside a quote, translate or rephrase. Quotes keep their language (Hindi user quotes stay Hindi) and their tags.

**Highlighting the gaps** is how the board makes them visible: open CRITICAL gaps get the top alert and red rows, MAJOR gaps amber, coverage cells green, amber or red by their ✅ ⚠️ ❌ — always from the gap report's own values, never from a judgement made on the board.

## 4. Rendering rules

- Start from the template: keep its CSS and script, replace every `{{PLACEHOLDER}}`, repeat the marked blocks, delete optional blocks whose source is absent.
- **Flows.** Each concept §5 chart and each proof chart goes into its own `<pre class="mermaid" data-from="<file>">`, copied verbatim — no edits to nodes, labels, `classDef`s or layout; only `<`, `>`, `&` are escaped. Mermaid loads from `https://cdn.jsdelivr.net/npm/mermaid@11/dist/mermaid.min.js`, the page's only external asset; when a chart fails or the script cannot load, the page shows the chart's source instead. A chart that fails with the library loaded raises `CB-RENDER-FAIL-<X>-<chart>`: concept-format §5 counts it as missing, so C3 fixes it in the concept or the proof, never on the board. A library that did not load (offline) is not a chart defect.
- **No design.** No screens, phone frames, wireframes, UI mock-ups, UI icons, component names or strings (problem-diagnosis R9). If a quoted block holds one, quote it as is, mark it, and raise `CB-OUT-OF-LANE` to C3.
- The board's own words are only the template's fixed labels, the stamps and gap notes.
- **No winner on the board.** The board never marks one concept as better: the only recommendation shown is the comparison's §P4, labelled as such.
- Light theme; laptop and phone width with no horizontal page scroll; prints cleanly.

## 5. Stamping

- `<meta name="concept-version-A">`, `<meta name="concept-version-B">` and `<meta name="comparison-version">` carry each file's Status value exactly — `DRAFT v<n>.r<k>`, `CONFIRMED v<n> by <name>, <YYYY-MM-DD HH:MM>` or `NOT CHOSEN v<n> at Gate C, <YYYY-MM-DD HH:MM>` — and so do the header chips.
- Generated-at comes from `date "+%F %H:%M"` when the file is written.
- The footer says: "A view of the concept files. The files are the source."

## 6. Showing it, and the freeze

- **Show it** by opening the file (`open <path>` on macOS) or rendering it where the environment can (browser pane, visual widget); otherwise give the path. Where pages can be published, publish only when the owner asks — the board may carry user quotes.
- The board adds to the turns of problem-diagnosis §4 and §7; it never replaces them. The comparison, each concept's §1 paragraph, its current charts, proof receipt, leading-metric receipt and gap highlights are still shown in chat, and the gate question is asked there.
- **At CONCEPT CONFIRMED**, after the promotion, regenerate from the confirmed pair: the chosen concept stamped CONFIRMED, the other NOT CHOSEN, the comparison DECIDED. Only those stamps may differ from the board shown in the gate turn; anything else means that board was stale (`CB-STALE`) and must be re-shown before C5. The board is then frozen and listed in the C5 hand-off.
- **On a later concept amendment** (return path), copy the frozen board to `CONCEPT_BOARD.v<n>.html` first; the new draft gets a fresh `CONCEPT_BOARD.html`.
- Record the output and every `CB-` flag in `MISSION_NOTEBOOK.md` per `00-shared/skills/mission-notebook/SKILL.md` (§9 work completed, §6 flag ledger).

## 7. Flags — `CB-`

| Flag | Raised when | Owner | Blocks |
|---|---|---|---|
| `CB-STALE` | a board stamp ≠ its file's Status | concept-board | showing it as current |
| `CB-MISSING-INPUT` | input file or section absent or empty | its lane (C1 · C2 · C3) | nothing; the gap stays visible |
| `CB-RENDER-FAIL-<X>-<chart>` | a concept §5 chart or a proof chart does not render | C3 | per concept-format §5 and problem-diagnosis §4 C-1 |
| `CB-OUT-OF-LANE` | a quote holds a screen, component, token, string or motion | C3 | — (goes to the critic) |
| `CB-JOIN` | a §L/§K row or `CE-` ID matches no §3 direction or §6 element | C3 | nothing; shown unjoined |
| `CB-UNTRACEABLE` | self-check finds text with no source | concept-board | showing the board |

## 8. Self-check — after every generation, before showing

1. **Stamps** — each `concept-version-<X>` meta equals that concept's Status value; `comparison-version` equals the comparison's; the quoted diagnosis version equals "Built on".
2. **No placeholders** — no `{{UPPER_CASE}}` marker left (mermaid's own `{{ }}` node shape is not one).
3. **Traceable** — all text in `<main>` sits in a `data-src` block, a heading, or an element of class `fx` (fixed label) or `gap`.
4. **Charts verbatim** — for each source file, the `pre.mermaid` blocks whose `data-from` names it equal that file's mermaid blocks, same count and order (concept §5 charts; the proof's §1.2 and §4 charts).
5. **Highlights complete** — for each concept, the gap IDs in the board's highlight list equal those in `CONCEPT_GAPS_<X>.md` §0.
6. **Spot-check** three quoted blocks against their source, one a table cell, one from a proof chain table.
7. **Look** — every chart rendered or shows its source; no horizontal scroll at phone width.

Checks 1–5:

```
python3 - design-runs/<problem-slug> <<'PY'
import sys,re,html,os
from html.parser import HTMLParser
d=sys.argv[1];B=open(d+'/CONCEPT_BOARD.html',encoding='utf-8').read()
rd=lambda f:open(os.path.join(d,f),encoding='utf-8').read() if os.path.isfile(os.path.join(d,f)) else ''
n=lambda s:' '.join(s.split());bad=[]
L=[x for x in 'AB' if rd('SOLUTION_CONCEPT_%s.md'%x)]
for x,f in [(x,'SOLUTION_CONCEPT_%s.md'%x) for x in L]+[('','CONCEPT_COMPARISON.md')]:
  st=re.search(r'^Status:(.*)$',rd(f),re.M);name='concept-version-'+x if x else 'comparison-version'
  mv=re.search(r'<meta name="%s" content="([^"]*)"'%name,B)
  if not(st and mv and n(html.unescape(mv.group(1)))==n(st.group(1))):bad.append('1 stamp '+name)
if re.search(r'\{\{[A-Z0-9_]+\}\}',B):bad.append('2 placeholders')
bm={}
for f,m in re.findall(r'<pre class="mermaid" data-from="([^"]+)"[^>]*>(.*?)</pre>',B,re.S):bm.setdefault(f,[]).append(html.unescape(m).strip('\n'))
if len(re.findall(r'<pre class="mermaid"',B))!=sum(map(len,bm.values())):bad.append('4 a pre.mermaid has no data-from')
for x in L:
  for f in ('SOLUTION_CONCEPT_%s.md'%x,'JTBD_PROOF_%s.md'%x):
    cm=[m.strip('\n') for m in re.findall(r'```mermaid\n(.*?)```',rd(f),re.S)]
    if cm!=bm.get(f,[]):bad.append('4 charts %s: %d vs %d, or text differs'%(f,len(cm),len(bm.get(f,[]))))
  g=rd('CONCEPT_GAPS_%s.md'%x);s0=g.split('## §0',1)[1].split('\n## ',1)[0] if '## §0' in g else ''
  want=set(re.findall(r'\*\*(CG-%s\d+)\*\*'%x,s0))
  blk=re.search(r'data-src="CONCEPT_GAPS_%s.md §0">(.*?)</ul>'%x,B,re.S)
  have=set(re.findall(r'CG-%s\d+'%x,blk.group(1))) if blk else set()
  if want!=have:bad.append('5 highlights %s: board %s vs file %s'%(x,sorted(have),sorted(want)))
V=('meta','br','hr','img','input','link','wbr','col')
class P(HTMLParser):
  def __init__(s):super().__init__();s.k=[];s.m=0
  def handle_starttag(s,t,a):
    a=dict(a);s.m|=t=='main'
    if t not in V:s.k.append('data-src' in a or t in('h2','h3','script','style','button') or bool({'fx','gap'}&set((a.get('class') or '').split())))
  def handle_endtag(s,t):
    if t=='main':s.m=0
    if s.k and t not in V:s.k.pop()
  def handle_data(s,x):
    if s.m and x.strip() and not any(s.k):bad.append('3 unsourced: '+x.strip()[:60])
P().feed(B);print('\n'.join(bad) or 'PASS 1-5')
PY
```

Any failure: fix the board or raise its flag. Never show a board that fails checks 1–5.

## 9. Hard rules

- **CB-R1. A view, never a source.** Every line is quoted or mechanically derived from a named file and section: no new claims, directions, recommendations, summaries, screens, UI mock-ups or strings.
- **CB-R2. Charts are copied, never drawn.** No redrawing, fixing, restyling or adding a chart.
- **CB-R3. Stamped every time.** A stale board is never shown as current.
- **CB-R4. Frozen at CONCEPT CONFIRMED.** Later changes need a new concept version (problem-diagnosis R11).
- **CB-R5. One output.** Only `CONCEPT_BOARD.html`; never edit an input file while holding this pen. Input problems go back to their lane as flags.
- **CB-R6. The board is not a gate.** Confirmation is the decider's explicit answer, recorded per problem-diagnosis §4 and R8 — never a reaction to the page.
- **CB-R7. Local by default.** Publish only on the owner's request.
- **CB-R8. Both concepts, equally.** Each concept gets the same sections, in the same order, at the same depth; the board never ranks them.
