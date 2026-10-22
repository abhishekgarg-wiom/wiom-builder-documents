---
name: customer-concept-board
description: C4 of the Customer Conceptual Design Agent — renders the solution concept as one self-contained page of words, flows and diagrams (CONCEPT_BOARD.html in the run directory) for the decider to align on before Gate C. Includes section 5b, what the customer would come to believe. Applied in-flow by the session running customer-conceptual-design-agent; launches no subagents. A view, never a source. Use at C4, before any presentation or Gate C turn when the concept version changed, or when asked to "show the concept" or "concept board".
---

# Customer Concept Board — C4, show the concept

Status: **v1.0 DRAFT — awaiting Ashish Agrawal's lock** (written 2026-10-14). Flags: `CB-`. Paths are relative to the *Wiom Customer Design Builder V1.0 (C+I)* folder root.

This skill puts you in the customer-concept-board lane (Lane Map in `01-conceptual-design-agent/skills/customer-conceptual-design-agent/SKILL.md`): render the concept files as one page the decider can read on a laptop or a phone. The board is a **view**. The files stay the source, and the decider confirms the concept file at Gate C (problem-diagnosis §4), never the board.

Derived from the CSP builder's concept-board lane, with **section 5b** added — what the customer would come to believe, where that belief lives, and the model-teaching and money-ask dependencies the concept declared. That section exists because the customer app's work is belief: the decider should see the belief claim before Gate C, not discover it at I7.

## 1. When it runs

- **C4**, once C3 has written `SOLUTION_CONCEPT.md` (with §L) and `CONCEPT_VALUES_CHECK.md`.
- **Before every later presentation or Gate C turn** in which the concept's `v<n>.r<k>` differs from the board's stamp. A board whose stamp does not match the concept's Status line is stale (`CB-STALE`) and is never shown as current.
- **Once at CONCEPT CONFIRMED**, to stamp and freeze it (§6).

## 2. Inputs and output

Read each input in full every time. All live in `design-runs/<problem-slug>/`.

| Input | Sections used | Format owner |
|---|---|---|
| `DIAGNOSIS.md` (the version the concept's "Built on" names) | Header, §S1–§S4 | `…/problem-diagnosis/diagnosis-format.md` §3 |
| `PERSONA_BRIEF.md` | §1, §2, §5, first line of §8 | `…/customer-persona-brief/SKILL.md` |
| `SOLUTION_CONCEPT.md` | Header + carried risks, §1–§12, §L, §K, §F | `…/problem-diagnosis/concept-format.md`; §L: `…/customer-system-design-lens/SKILL.md` |
| `CONCEPT_VALUES_CHECK.md` | pillar table, overall verdict, `W-` flags | `00-shared/agents/customer-wioms-way.md` (V1.0 call points) |

(`…` = `01-conceptual-design-agent/skills`.) Template: `01-conceptual-design-agent/skills/customer-concept-board/template.html`. Output: `design-runs/<problem-slug>/CONCEPT_BOARD.html` — the only file this lane writes.

A missing file or empty section is shown as a gap ("Not written yet — `<file>` `<§>`") and raises `CB-MISSING-INPUT`. Never fill a gap from memory or the conversation.

## 3. Board sections and their sources

Keep this order. Every content block carries `data-src="<file> <§>"`; a derived block also names its derivation.

| # | Board section | Source — quote (verbatim) or derive (mechanical) |
|---|---|---|
| 0 | Header stamp | concept header: slug, Status, Built on, Decider; generated-at from the clock |
| 0a | Values alert (only if a pillar is ❌) | derive: the ❌ rows of the values check |
| 0b | Risks carried from the diagnosis | concept header `DX-WAIVED-*` list |
| 1 | The problem | DIAGNOSIS §S1, §S2, §S4; concept §2 root causes |
| 2 | Who it is for | PERSONA_BRIEF §1, §2, §5 (one fear per line, tags kept — `[ASSUMPTION]` marks included), §8 first line |
| 3 | The solution in words | concept §1; recommended direction + reason from the opening of §4 |
| 4 | How it works, per actor | concept §4, incl. failure, no action, offline |
| 5 | Flows | every mermaid block in concept §5, verbatim, captioned with its heading |
| **5b** | **What the customer would come to believe** | the **recommended** direction's §L **Belief effect** cell, split on its own ` · ` separators into Believes / Where that belief lives / Holds on the bad path; then, each only if §F carries it: `O-MODEL-TEACHING`, `O-MONEY-ASK`, `O-EARLY-WORDING`, quoted. **Quote the cell; never word a message** |
| 6 | Directions compared | §3 + §L rows joined on direction `#`; derive: transpose (attributes as rows, directions as columns), recommended column marked from §3 Verdict; §L "why the recommendation holds"; §11 deferred |
| 7 | Traceability | concept §6, both tables |
| 8 | Boundaries | recommended direction's §L boundary cell and §3 doctrine-fit cell; §7 non-goals; derive: open `DX-DOCTRINE` and `OS-CONFLICT` flags from §F |
| 9 | How we'll know it worked | concept §8, in the file's own structure |
| 10 | Risks | concept §9 |
| 11 | Values check | values-check table, overall verdict, `W-` flags |
| 12 | Decisions still open | derive: §10 questions with no recorded answer and §K rows not RESOLVED, then answered ones with their one-line answer; open flags from §F, §L (`SD-`), values (`W-`) |
| 13 | What implementation will design (preview) | concept §12; derive: §6 elements grouped by "Realised in" |
| 14 | Sources | each input with its version, or its last-modified time (`date -r <file> "+%F %H:%M"`) when it carries none |

Table headers are copied from the source table's own header row; the §L columns come from the file, not from memory. **Mechanical** means copy, filter by a named field, count, group by a named field, join on an ID, transpose. Never summarise, shorten, reorder inside a quote, translate or rephrase.

**Hindi stays Hindi.** Customer quotes, glossary terms and any Devanagari in the concept are rendered as written. The template's font stack carries `Noto Sans Devanagari`. Translating a quote to make a cell shorter is a `CB-UNTRACEABLE` failure, not an editorial choice.

## 4. Rendering rules

- Start from the template: keep its CSS and script, replace every `{{PLACEHOLDER}}`, repeat the marked blocks, delete optional blocks whose source is absent.
- **Flows.** Each concept §5 chart goes into its own `<pre class="mermaid">`, copied verbatim — no edits to nodes, labels, `classDef`s or layout; only `<`, `>`, `&` are escaped. Mermaid loads from the CDN the template names, the page's only external asset; when a chart fails or the script cannot load, the page shows the chart's source instead. A chart that fails with the library loaded raises `CB-RENDER-FAIL-<5.x>`: concept-format §5 counts it as missing, so C3 fixes it in the concept, never on the board. A library that did not load (offline) is not a chart defect.
- **No design.** No screens, phone frames, chat mock-ups, bubbles, wireframes, UI icons, component names or strings (problem-diagnosis R9). Section 5b names a belief; it never renders a message. If a quoted block holds a screen, a chat state's wording or a string, quote it as is, mark it, and raise `CB-OUT-OF-LANE` to C3.
- The board's own words are only the template's fixed labels, the stamp and gap notes.
- Light theme; laptop and phone width with no horizontal page scroll; prints cleanly.

## 5. Stamping

- `<meta name="concept-version">` and the header chip carry the concept's Status value exactly: `DRAFT v<n>.r<k>` or `CONFIRMED v<n> by <name>, <YYYY-MM-DD HH:MM>`.
- Generated-at comes from `date "+%F %H:%M"` when the file is written.
- The footer says: "A view of the concept files. The files are the source."

## 6. Showing it, and the freeze

- **Show it** by opening the file (`open <path>` on macOS) or rendering it where the environment can (browser pane, visual widget); otherwise give the path. Where pages can be published, **publish only when the owner asks** — the board may carry customer quotes.
- The board adds to the turns of problem-diagnosis §4 and §7; it never replaces them. The §1 paragraph and current charts are still shown in chat, and the gate question is asked there.
- **At CONCEPT CONFIRMED**, regenerate from the confirmed version with the CONFIRMED stamp. Only the stamp may differ from the board shown in the gate turn; anything else means that board was stale (`CB-STALE`) and must be re-shown before C5. The board is then frozen and listed in the C5 hand-off.
- **On a later concept amendment** (return path), copy the frozen board to `CONCEPT_BOARD.v<n>.html` first; the new draft gets a fresh `CONCEPT_BOARD.html`.
- Record the output and every `CB-` flag in `MISSION_NOTEBOOK.md` (§9 work completed, §6 flag ledger).

## 7. Flags — `CB-`

| Flag | Raised when | Owner | Blocks |
|---|---|---|---|
| `CB-STALE` | board stamp ≠ concept Status | customer-concept-board | showing it as current |
| `CB-MISSING-INPUT` | input file or section absent or empty | its lane (C1 · C2 · C3) | nothing; the gap stays visible |
| `CB-RENDER-FAIL-<5.x>` | a §5 chart does not render | C3 | per concept-format §5 and problem-diagnosis §4 |
| `CB-OUT-OF-LANE` | a quote holds a screen, chat-state wording, component, token, string or motion | C3 | — (goes to the critic) |
| `CB-JOIN` | a §L/§K row or `CE-` ID matches no §3 direction or §6 element | C3 | nothing; shown unjoined |
| `CB-NO-BELIEF` | §L's recommended row has no Belief effect cell, or the cell cannot be split into the three parts section 5b needs | C3 (customer-system-design-lens) | nothing; 5b shows the gap |
| `CB-UNTRACEABLE` | self-check finds text with no source | customer-concept-board | showing the board |

## 8. Self-check — after every generation, before showing

1. **Stamp** — meta concept-version equals the concept Status value; the quoted diagnosis version equals "Built on".
2. **No placeholders** — no `{{UPPER_CASE}}` marker left (mermaid's own `{{ }}` node shape is not one).
3. **Traceable** — all text in `<main>` sits in a `data-src` block, a heading, or an element of class `fx` (fixed label) or `gap`.
4. **Charts verbatim** — the `pre.mermaid` blocks equal the concept §5 mermaid blocks, same count and order.
5. **Belief present** — section 5b's three fields are filled from the recommended §L row, or the gap is shown and `CB-NO-BELIEF` raised.
6. **Spot-check** three quoted blocks against their source, one a table cell, one Devanagari.
7. **Look** — every chart rendered or shows its source; no horizontal scroll at phone width.

Checks 1–4:

```
python3 - design-runs/<problem-slug> <<'PY'
import sys,re,html
from html.parser import HTMLParser
d=sys.argv[1];B=open(d+'/CONCEPT_BOARD.html',encoding='utf-8').read();C=open(d+'/SOLUTION_CONCEPT.md',encoding='utf-8').read()
n=lambda s:' '.join(s.split());bad=[];st=re.search(r'^Status:(.*)$',C,re.M)
mv=re.search(r'<meta name="concept-version" content="([^"]*)"',B)
if not(st and mv and n(html.unescape(mv.group(1)))==n(st.group(1))):bad.append('1 stamp')
if re.search(r'\{\{[A-Z0-9_]+\}\}',B):bad.append('2 placeholders')
cm=[m.strip('\n') for m in re.findall(r'```mermaid\n(.*?)```',C,re.S)]
bm=[html.unescape(m).strip('\n') for m in re.findall(r'<pre class="mermaid"[^>]*>(.*?)</pre>',B,re.S)]
if cm!=bm:bad.append('4 charts: %d vs %d, or text differs'%(len(cm),len(bm)))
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
P().feed(B);print('\n'.join(bad) or 'PASS 1-4')
PY
```

Any failure: fix the board or raise its flag. Never show a board that fails checks 1–4.

## 9. Hard rules

- **CB-R1. A view, never a source.** Every line is quoted or mechanically derived from a named file and section: no new claims, directions, recommendations, summaries, screens, chat mock-ups or strings.
- **CB-R2. Charts are copied, never drawn.** No redrawing, fixing, restyling or adding a chart.
- **CB-R3. Stamped every time.** A stale board is never shown as current.
- **CB-R4. Frozen at CONCEPT CONFIRMED.** Later changes need a new concept version (problem-diagnosis R11).
- **CB-R5. One output.** Only `CONCEPT_BOARD.html`; never edit an input file while holding this pen. Input problems go back to their lane as flags.
- **CB-R6. The board is not a gate.** Confirmation is the decider's explicit answer, recorded per problem-diagnosis §4 — never a reaction to the page.
- **CB-R7. Local by default.** Publish only on the owner's request.
- **CB-R8. Belief is named, never worded.** Section 5b carries what the customer must come to believe and where it lives. The message that would create that belief is customer-belief-stabilization-agent's at I7, and its wording is customer-copy-agent's.
