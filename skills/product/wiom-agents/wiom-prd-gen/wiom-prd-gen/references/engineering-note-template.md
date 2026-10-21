# Engineering note template

`<Feature_Name>_Engineering_Note.md` — written with the PRD when it touches existing systems. It holds facts about those systems and open questions for engineering. It is not part of the PRD.

Guidance:
- Build it only from material the PM shared, or that you read from a named source. Every row cites its source; no row without one.
- No design advice ("use a queue", "add a column"). If the PM wants a change to an existing system, that is a rule in the PRD, or its own PRD.
- The PRD names each fact in product words; the observation map says where a tester reads it. Every existing-system fact an AC names has a row there.
- Engineering items the gap finder drops ("not a product gap") go to Questions for engineering, so they are not lost.
- Phase PRDs share one note. Update the note in the same step as the PRD.
- Plain words, short sentences, no markers.

Copy this shape:

```
# <Feature Name> — Engineering note
Serves: <PRD file> v<X.Y> (and phase PRDs). Written from references the PM shared, on <dates>.
Not part of the PRD. It holds facts about existing systems and open engineering questions. It gives no design instruction. Where it and the PRD differ, the PRD wins.

## 1. Existing systems
Per system:
### <System name, as the global terminology files or PRD §1 name it>
- Role in this feature: <reads / writes / triggers / must stay unchanged — the PRD's Bn or Rn ids>
- Reference: <schema extract, code link, doc, date read, who shared it>
- Today: <today's behaviour, as facts, each citing the reference>
- Checked: <what the impact check found, and the PRD id it shaped>
- Settings and codes: <names and today's values, for example setting names, status codes>

## 2. Observation map
| AC | Fact named in the AC (product words) | System | Where it is read (field / event / screen) | Source |
|---|---|---|---|---|

## 3. Questions for engineering
| # | Question | Raised by (interview / gap finder run n) | PRD ids |
|---|---|---|---|
```

Keep the `## 1.` and `## 2.` headings and the observation map's first column as written: the script reads them (`--note`).
