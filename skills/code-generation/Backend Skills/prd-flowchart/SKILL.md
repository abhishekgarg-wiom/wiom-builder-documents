---
name: prd-flowchart
description: >-
  Generate an interactive HTML flowchart diagram from an existing WIOM PRD YAML file.
  Use when the user asks to visualize a PRD, create a flowchart from a YAML,
  generate workflow diagrams, or visualize state machines from a PRD YAML.
  Input: a PRD YAML file in docs/os/. Output: a companion HTML file in docs/os/.
---

# Skill: PRD Flowchart Generator

Generate an interactive, tabbed HTML diagram from a WIOM PRD YAML. Uses Mermaid.js for rendering. Dark theme. No build tools required — opens directly in a browser.

## Pre-Flight

1. Read the entire PRD YAML file.
2. Identify: all `state_machines`, all `flows`, all `events`, and all `dependencies`.
3. Confirm the YAML has at least one state machine or flow before generating.

## Output Path

```
docs/os/{service-name}-flowchart.html
```

Derived from input: `asset-custody-prd.yaml` → `asset-custody-flowchart.html`.

## HTML Structure

### Page Layout

```
┌─────────────────────────────────────────┐
│ Header: {Service Name} Lifecycle        │
│ Subtitle: PRD version — OS ref          │
├─────────────────────────────────────────┤
│ Tab bar: [SM1] [SM2] [Flow1] ... [Deps] │
├─────────────────────────────────────────┤
│ Active diagram section                  │
│  ┌─ Section header (entity, owner, SLA)─┐
│  ├─ Legend                              ─┤
│  ├─ Mermaid diagram                     ─┤
│  └─ Invariants / metadata panel         ─┘
└─────────────────────────────────────────┘
```

### Tab Generation Rules

Generate one tab per item, in this order:

1. **One tab per state machine** — `state_machines[]` → `stateDiagram-v2`
2. **One tab per flow** — `flows[]` → `flowchart TD`
3. **One "Event Map" tab** — all `events[]` → `flowchart LR` (inbound → service → outbound)
4. **One "Dependencies" tab** — all `dependencies[]` → `flowchart TB` (upstream → service → downstream → infra)

### Mermaid Diagram Rules

#### State Machine Diagrams

Use `stateDiagram-v2`. Map from `state_machines[].transitions`:

```
stateDiagram-v2
  direction LR | TB
  [*] --> {initial_state}

  {from} --> {to} : {trigger}\n{guard}\n[{actor}]

  {terminal_state} --> [*]
```

- Direction: `LR` for ordering/linear machines (≤5 states), `TB` for lifecycle machines (>5 states).
- Add `note right of {state}` for states with behavioral metadata (idle counter, carry fee, etc.).
- Terminal states connect to `[*]`.

#### Flow Diagrams

Use `flowchart TD`. Map from `flows[].steps`:

```
flowchart TD
  A([{start step label}]) --> B{Guard: ...}
  B -->|{condition}| C[{process step label}]
  B -->|{other condition}| R[/{error step label}/]
```

Node shapes by step type:
- `start` → `([label])` (stadium/rounded)
- `process` → `[label]` (rectangle)
- `end_success` → `([label])` (stadium/rounded)
- `end_error` → `[/label/]` (parallelogram)
- Decision points (steps with conditional `next`) → `{label}` (diamond)

Styling by role:
- Start nodes: `fill:#1e3a5f,stroke:#6c8cff,color:#e2e4ea`
- Process nodes: `fill:#1e2230,stroke:#6c8cff,color:#e2e4ea`
- Success terminals: `fill:#1a3d2e,stroke:#34d399,color:#e2e4ea`
- Error terminals: `fill:#3d1f1f,stroke:#f87171,color:#e2e4ea`
- Decision nodes: `fill:#2d2a1a,stroke:#fbbf24,color:#e2e4ea`
- Timer/scheduler nodes: `fill:#1e2230,stroke:#a78bfa,color:#e2e4ea`

#### Event Map Diagram

```
flowchart LR
  subgraph INBOUND["Consumed Events"]
    direction TB
    E1[{event_id}\n{emitted_by}]
  end

  subgraph ACS["{Service Name}"]
    direction TB
    SM1[{state_machine_entity}]
  end

  subgraph OUTBOUND["Emitted Events"]
    direction TB
    O1[{event_id}]
  end

  E1 --> ACS
  ACS --> O1
```

#### Dependencies Diagram

Group into subgraphs: Upstream, Downstream, Infrastructure.

```
flowchart TB
  subgraph UPSTREAM["Upstream"]
    SVC1[{service}\n{type}: {data/events}]
  end

  SERVICE[{Service Name}]

  subgraph DOWNSTREAM["Downstream"]
    SVC2[{service}\n{events}]
  end

  subgraph INFRA["Infrastructure"]
    PG[(PostgreSQL)]
    EB[AWS EventBridge]
  end
```

### Section Metadata Panels

Below each diagram, render context panels:

**For state machines:**
- Invariants panel — list all `invariant_ref` with descriptions extracted from YAML guards/notes.
- Behavioral rules panel — idle counter, carry fee, or other per-state metadata from `states[].description`.

**For flows:**
- No extra panel needed — flow steps are self-documenting.

**For events:**
- Downstream consumers panel — which service consumes each outbound event.
- Partition key convention panel.

### Legend

Each diagram section gets a legend bar showing node color meanings:
- Blue = Active/normal state
- Red = Terminal/error state
- Green = Success terminal / transition to next lifecycle
- Amber = Timer-driven / decision point
- Purple = Atomic transient / scheduler step

## Technical Implementation

### Dependencies (CDN only)

```html
<script type="module">
  import mermaid from 'https://cdn.jsdelivr.net/npm/mermaid@11/dist/mermaid.esm.min.mjs';
</script>
```

### Fonts (Google Fonts)

```
DM Sans (400, 500, 600, 700) — body text
JetBrains Mono (400, 500) — code/invariant references
```

### Mermaid Config

```javascript
mermaid.initialize({
  startOnLoad: false,
  theme: 'dark',
  themeVariables: {
    darkMode: true,
    background: '#161922',
    primaryColor: '#2d3555',
    primaryTextColor: '#e2e4ea',
    primaryBorderColor: '#6c8cff',
    lineColor: '#5a6080',
    secondaryColor: '#1e2230',
    tertiaryColor: '#2d2a1a',
    fontFamily: 'DM Sans, system-ui, sans-serif',
    fontSize: '13px',
  },
  flowchart: { curve: 'basis', padding: 20, htmlLabels: true, useMaxWidth: true },
  state: { padding: 12, useMaxWidth: true },
});
```

### Tab Switching

Pure JS — no framework. Each tab button has `data-tab="{section-id}"`. Each section is a `<section id="{section-id}" class="diagram-section">`. Active tab/section gets `.active` class. Render all Mermaid diagrams on page load (not on tab switch) to avoid re-render flash.

### CSS Variables

```css
:root {
  --bg: #0c0e13;
  --surface: #161922;
  --surface-2: #1e2230;
  --border: #2a2e3d;
  --text: #e2e4ea;
  --text-muted: #8b8fa3;
  --accent: #6c8cff;
  --accent-dim: #3d5299;
  --green: #34d399;
  --red: #f87171;
  --amber: #fbbf24;
  --cyan: #22d3ee;
  --pink: #f472b6;
  --purple: #a78bfa;
}
```

## Verification Checklist

After generating, verify:

- [ ] Every `state_machines[]` entry has a corresponding tab with a `stateDiagram-v2`
- [ ] Every `flows[]` entry has a corresponding tab with a `flowchart TD`
- [ ] Every state from `states[]` appears as a node in the state diagram
- [ ] Every transition from `transitions[]` appears as an edge in the state diagram
- [ ] Every flow step from `steps[]` appears as a node in the flow diagram
- [ ] Terminal states connect to `[*]` in state diagrams
- [ ] Start steps use stadium shape `([...])` in flow diagrams
- [ ] Decision steps (conditional `next`) use diamond shape `{...}` in flow diagrams
- [ ] Event map shows all consumed events on the left, all emitted events on the right
- [ ] Dependencies diagram groups upstream/downstream/infra correctly
- [ ] HTML opens in a browser without build tools or local server
- [ ] All Mermaid diagrams render without syntax errors (test by opening the file)
- [ ] Tab switching works — clicking a tab shows only that section
