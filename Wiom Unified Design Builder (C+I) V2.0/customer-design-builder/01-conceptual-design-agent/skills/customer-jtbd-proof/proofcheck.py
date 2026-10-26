#!/usr/bin/env python3
"""Validate JTBD_PROOF_<X>.md against its concept and the confirmed diagnosis.

Usage:  python3 proofcheck.py <run-dir> <A|B>
Reads <run-dir>/JTBD_PROOF_<X>.md, SOLUTION_CONCEPT_<X>.md and DIAGNOSIS.md.
Prints one line per problem (and per warning) and exits 1 if there is any problem;
prints a summary and exits 0 otherwise. Warnings never fail the check.
Format authority: proof-format.md beside this file. Stdlib only.
Shared by both design builders, byte-identical: the CSP builder (problem-diagnosis/concept-format.md,
"Two concepts") and the customer builder (customer-conceptual-design-agent/two-concepts.md).
"""
import os
import re
import sys

PART = ("situation", "action", "benefit")
CHANGE_CLASSES = ("EXISTS", "NEW", "ASSUMPTION")
RESPONSE_CLASSES = ("SAW", "DATA", "REPORTED", "PERSONA", "BELIEF", "ASSUMPTION")
WEAK = ("ASSUMPTION", "BELIEF")
VERDICTS = ("PROVEN ON ASSUMPTIONS", "NOT PROVEN", "PROVEN")  # longest first, for prefix matching
RANK = {"NOT PROVEN": 0, "PROVEN ON ASSUMPTIONS": 1, "PROVEN": 2}
CODES = {f"SP-{i}" for i in range(8)}
MOVES = ("adds", "restores", "strengthens", "speeds", "slows", "re-aims", "none — direct fix")
RESULTS = ("PASS", "ANSWERED", "FAIL", "N/A")
CHAIN_HEAD = ["MT", "Must be true", "Today", "Change", "Response", "Outcome", "Falsifier", "Sensor"]
TYPES = {"functional": "F", "emotional": "E", "social": "S"}
EMPTY = {"", "—", "-", "none", "n/a"}
ADVISORY = {"S-4": "JP-PUSH", "S-5": "JP-EFFORT-MOVED"}  # advisory tests: a FAIL raises a flag, never forces NOT PROVEN


def norm(s):
    return " ".join(s.replace("**", "").replace("*", "").split()).strip()


def unquote(s):
    s = norm(s)
    return s.strip('"“”\'')


def matches(stamp, status, concept=""):
    """A stamp is current when it equals the concept's Status; when the concept is CONFIRMED or
    NOT CHOSEN at Gate C and the stamp names a revision of the same version (v<n>); or when every
    revision after the stamped one is logged in the concept's §G as record-only
    (the builder's two-concept rules: "Record-only revisions")."""
    if stamp is None or status is None:
        return False
    s, t = norm(stamp), norm(status)
    if s == t:
        return True
    a = re.search(r"\bv(\d+)(?:\.r(\d+))?", s)
    b = re.search(r"\bv(\d+)(?:\.r(\d+))?", t)
    if not (a and b) or a.group(1) != b.group(1):
        return False
    if t.startswith(("CONFIRMED", "NOT CHOSEN")):
        return True
    if a.group(2) and b.group(2) and int(a.group(2)) < int(b.group(2)):
        return all(re.search(rf"\bv{b.group(1)}\.r{k}\s+—\s+record-only", concept)
                   for k in range(int(a.group(2)) + 1, int(b.group(2)) + 1))
    return False

def sections(text, level="## "):
    """Map '§n' (or the heading's first word) -> body, for headings at the given level."""
    out, key, buf = {}, None, []
    for line in text.splitlines():
        if line.startswith(level) and not line.startswith(level + "#"):
            if key is not None:
                out[key] = "\n".join(buf)
            head = line[len(level):].strip()
            key = head.split()[0] if head else ""
            buf = []
        elif key is not None:
            buf.append(line)
    if key is not None:
        out[key] = "\n".join(buf)
    return out


def tables(body):
    """Every markdown table in body as a list of rows (header first, separator dropped)."""
    found, cur = [], []
    for line in body.splitlines() + [""]:
        s = line.strip()
        if s.startswith("|") and s.endswith("|"):
            cells = [c.strip() for c in s[1:-1].split("|")]
            if all(re.fullmatch(r":?-{3,}:?", c) for c in cells if c):
                continue
            cur.append(cells)
        elif cur:
            found.append(cur)
            cur = []
    return found


def verdict_of(text):
    t = norm(text).upper()
    for v in VERDICTS:
        if t.startswith(v):
            return v
    if t.startswith("N/A"):
        return "N/A"
    return None


def classes_in(cell, allowed):
    return [w for w in re.findall(r"\b[A-Z]{3,}\b", cell) if w in allowed]


def main():
    if len(sys.argv) != 3 or sys.argv[2] not in ("A", "B"):
        print(__doc__.strip().splitlines()[2])
        return 2
    run, x = sys.argv[1], sys.argv[2]
    paths = {
        "proof": os.path.join(run, f"JTBD_PROOF_{x}.md"),
        "concept": os.path.join(run, f"SOLUTION_CONCEPT_{x}.md"),
        "diagnosis": os.path.join(run, "DIAGNOSIS.md"),
    }
    problems, warnings = [], []
    for name, p in paths.items():
        if not os.path.isfile(p):
            problems.append(f"missing file: {p}")
    if problems:
        print("\n".join(problems))
        return 1
    proof = open(paths["proof"], encoding="utf-8").read()
    concept = open(paths["concept"], encoding="utf-8").read()
    diagnosis = open(paths["diagnosis"], encoding="utf-8").read()

    # 1. Stamp: Proves value == concept Status value.
    pm = re.search(r"^Proves:\s*(.+)$", proof, re.M)
    cm = re.search(r"^Status:\s*(.+)$", concept, re.M)
    if not pm:
        problems.append("header: no 'Proves:' line")
    elif not cm:
        problems.append(f"{os.path.basename(paths['concept'])}: no 'Status:' line")
    else:
        val = pm.group(1)
        if f"SOLUTION_CONCEPT_{x}.md" not in val:
            problems.append(f"header: 'Proves:' does not name SOLUTION_CONCEPT_{x}.md")
        stamped = norm(val.split("·", 1)[1]) if "·" in val else ""
        if not matches(stamped, cm.group(1), concept):
            problems.append(f"JP-STALE: proof stamped {stamped!r}, concept Status is {norm(cm.group(1))!r}")
    for field in ("Built on:", "Written:", "proofcheck:"):
        if not re.search(rf"^{re.escape(field)}", proof, re.M):
            problems.append(f"header: no '{field}' line")

    sec = sections(proof)
    for s in ("§0", "§1", "§2", "§3", "§4", "§5", "§6"):
        if s not in sec:
            problems.append(f"missing section '## {s} …'")
    csec = sections(concept)

    # Concept elements and the JTBDs they claim (concept §6 element table).
    ces, ce_claims = set(), {}
    for t in tables(csec.get("§6", "")):
        head = [norm(h) for h in t[0]]
        if head and head[0] == "CE":
            jcol = next((i for i, h in enumerate(head) if "JTBD" in h), None)
            for row in t[1:]:
                m = re.match(r"CE-\d+", norm(row[0]))
                if m:
                    ces.add(m.group(0))
                    if jcol is not None and jcol < len(row):
                        ce_claims[m.group(0)] = {TYPES[w] for w in TYPES if w in row[jcol].lower()}
    if not ces:
        problems.append(f"SOLUTION_CONCEPT_{x}.md §6: no element table with CE- IDs found")

    # JTBDs from DIAGNOSIS §S2.
    jtbd = {}
    for t in tables(diagnosis):
        head = [norm(h).lower() for h in t[0]]
        if len(head) >= 2 and head[0] == "type" and "jtbd" in head[1]:
            for row in t[1:]:
                key = TYPES.get(norm(row[0]).lower())
                if key:
                    jtbd[key] = row[1] if len(row) > 1 else ""
            break
    if not jtbd:
        problems.append("DIAGNOSIS.md: §S2 JTBD table (Type | JTBD statement | …) not found")

    # The §L rows of the direction(s) this concept develops (§3 Verdict names 'Concept <X>').
    own, own_l = set(), ""
    t3 = next((t for t in tables(csec.get("§3", "")) if t and norm(t[0][0]) == "#"), None)
    if t3:
        vcol = next((i for i, h in enumerate(t3[0]) if norm(h).startswith("Verdict")), None)
        for r in t3[1:]:
            if vcol is not None and vcol < len(r) and f"Concept {x}" in r[vcol]:
                own.add(norm(r[0]))
    tl = next((t for t in tables(csec.get("§L", "")) if t and norm(t[0][0]) == "#"), None)
    if tl:
        own_l = " ".join(" | ".join(r) for r in tl[1:] if norm(r[0]) in own)
    if not own:
        problems.append(f"SOLUTION_CONCEPT_{x}.md §3: no direction's Verdict reads 'Concept {x}'")

    # 2. §2 Systems paradigm.
    s2 = sec.get("§2", "")
    t2 = tables(s2)
    if not t2 or not norm(t2[0][0][0]).startswith("Failure signature"):
        problems.append("§2: first table must start with the 'Failure signature' column")
    else:
        rows = t2[0][1:]
        if not 1 <= len(rows) <= 2:
            problems.append(f"§2: {len(rows)} failure-signature rows; one, or two when both fit")
        for r in rows:
            if len(r) < 2 or norm(r[1]) not in CODES:
                problems.append(f"§2: paradigm code {r[1] if len(r) > 1 else '?'!r} not in SP-0 … SP-7")
    enters = re.search(r"\*\*Concept enters at:\*\*\s*(.+)", s2)
    points = set(re.findall(r"#(\d+)", enters.group(1))) if enters else set()
    if not enters:
        problems.append("§2: no '**Concept enters at:**' line")
    else:
        q = re.search(r'"([^"]+)"', enters.group(1))
        if not q:
            problems.append("§2: 'Concept enters at' must quote the concept §L leverage cell")
        elif norm(q.group(1)) not in norm(own_l):
            problems.append(f"§2: quoted leverage cell {q.group(1)!r} is not in the §L row of a direction this concept develops (§3 Verdict 'Concept {x}')")
    move = re.search(r"\*\*Loop move:\*\*\s*(.+)", s2)
    if not move or not norm(move.group(1)).startswith(MOVES):
        problems.append("§2: '**Loop move:**' missing or not one of " + " · ".join(MOVES))
    match = re.search(r"\*\*Match:\*\*\s*(.+)", s2)
    if not match:
        problems.append("§2: no '**Match:**' line")
    elif norm(match.group(1)).startswith("MISMATCH") and not re.search(r"\bE-\d+", match.group(1)):
        problems.append("JP-PARADIGM-MISMATCH: MISMATCH needs its explanation with evidence (E-IDs) on the same line")
    elif not norm(match.group(1)).startswith(("MATCH", "MISMATCH")):
        problems.append("§2: Match must be MATCH or MISMATCH")
    fw = next((t for t in t2 if t and norm(t[0][0]) == "Point"), None)
    fw_points = set()
    if fw:
        for r in fw[1:]:
            fw_points |= set(re.findall(r"#(\d+)", r[0]))
        if match and norm(match.group(1)).startswith("MATCH") and any(len(r) > 2 and norm(r[2]).lower().startswith("yes") for r in fw[1:]):
            problems.append("§2: a point's 'Fails when' holds here, so Match cannot be MATCH (MISMATCH, explained with E-IDs)")
    points |= fw_points
    if len(points) > 3:
        problems.append(f"§2: {len(points)} leverage points named; two or three at most (10-Wiom-Systems-Thinking §7 rule 2)")
    missing_fw = {p for p in re.findall(r"#(\d+)", enters.group(1))} - fw_points if enters else set()
    if enters and "none — direct fix" not in enters.group(1) and missing_fw:
        problems.append("§2: no 'Fails when' row for point(s) " + ", ".join("#" + p for p in sorted(missing_fw)))

    # 3. §3 Proof per JTBD.
    s3 = sections(sec.get("§3", ""), "### ")
    verdicts, links, weak_links = {}, 0, 0
    for key, statement in jtbd.items():
        label = f"J-{key}"
        body = s3.get(label)
        if body is None:
            problems.append(f"§3: no '### {label} · …' contract for the diagnosis's {key} JTBD")
            continue
        if norm(body).upper().startswith("N/A"):
            verdicts[label] = "N/A"
            if key == "F":
                problems.append("§3: the functional JTBD cannot be N/A")
            elif not norm(statement).upper().startswith(("N/A", "—")):
                problems.append(f"§3 {label}: N/A only where DIAGNOSIS §S2 marks the job as not applying; it states one")
            continue
        quotes = [unquote(l[1:]) for l in body.splitlines() if l.startswith(">")]
        if unquote(statement) not in quotes:
            problems.append(f"§3 {label}: the JTBD is not quoted verbatim from DIAGNOSIS §S2")
        if "**Done when:**" not in body:
            problems.append(f"§3 {label}: no '**Done when:**' line")
        chain = next((t for t in tables(body) if [norm(h) for h in t[0]] == CHAIN_HEAD), None)
        if not chain:
            problems.append(f"§3 {label}: no chain table with header | " + " | ".join(CHAIN_HEAD) + " |")
            continue
        forced_not_proven, has_weak, no_sensor, seen, used = False, False, False, set(), set()
        for r in chain[1:]:
            r = r + [""] * (8 - len(r))
            mt, must, today, change, resp, outcome, fals, sensor = (norm(c) for c in r[:8])
            where = f"§3 {label} {mt or '?'}"
            if not re.fullmatch(rf"MT-{key}\.\d+", mt):
                problems.append(f"{where}: MT ID must be MT-{key}.<n>")
            if mt in seen:
                problems.append(f"{where}: duplicate MT ID")
            seen.add(mt)
            if not must.lower().startswith(tuple(p + ":" for p in PART)):
                problems.append(f"{where}: 'Must be true' must start with situation:, action: or benefit:")
            low = today.lower()
            if not low.startswith(("holds", "fails")):
                problems.append(f"{where}: 'Today' must start with holds or fails")
                continue
            if not re.search(r"\b(RC-[A-Z](?:\.\d+)?|D\d+\.\d+|E-\d+)", today):
                problems.append(f"{where}: 'Today' cites no diagnosis ID (RC-, D<n>.<n>) or E-ID")
            for rc in re.findall(r"RC-[A-Z](?:\.\d+)?", today):
                if rc not in diagnosis:
                    problems.append(f"{where}: {rc} does not exist in DIAGNOSIS.md")
            if low.startswith("holds"):
                continue
            links += 1
            ce = re.findall(r"CE-\d+", change)
            if change.lower() in EMPTY or not ce:
                forced_not_proven = True
                continue
            for c in ce:
                used.add(c)
                if c not in ces:
                    problems.append(f"{where}: {c} is not in SOLUTION_CONCEPT_{x}.md §6")
            cc, rcl = classes_in(change, CHANGE_CLASSES), classes_in(resp, RESPONSE_CLASSES)
            if not cc:
                problems.append(f"{where}: Change carries no evidence class ({' · '.join(CHANGE_CLASSES)})")
            if not rcl:
                problems.append(f"{where}: Response carries no evidence class ({' · '.join(RESPONSE_CLASSES)})")
            if any(c in WEAK for c in cc + rcl):
                has_weak = True
                weak_links += 1
            if outcome.lower() not in PART:
                problems.append(f"{where}: Outcome must be situation, action or benefit")
            if fals.lower() in EMPTY:
                problems.append(f"{where}: a failing condition needs a Falsifier")
            if sensor.lower().startswith("none") and f"JP-NO-SENSOR-{mt}" in sensor:
                no_sensor = True
                warnings.append(f"WARN {where}: no sensor — JP-NO-SENSOR-{mt} (caps the verdict at PROVEN ON ASSUMPTIONS)")
                if f"JP-NO-SENSOR-{mt}" not in sec.get("§6", ""):
                    problems.append(f"{where}: JP-NO-SENSOR-{mt} is not in §6's flag table")
            elif sensor.lower() in EMPTY or sensor.lower().startswith("none"):
                problems.append(f"{where}: a failing condition needs a Sensor, or 'none — JP-NO-SENSOR-{mt}'")
        vm = re.search(r"\*\*Verdict:\*\*\s*(.+)", body)
        v = verdict_of(vm.group(1)) if vm else None
        if v not in RANK:
            problems.append(f"§3 {label}: no '**Verdict:**' line with PROVEN · PROVEN ON ASSUMPTIONS · NOT PROVEN")
            continue
        if forced_not_proven and v != "NOT PROVEN":
            problems.append(f"§3 {label}: a condition fails today with no concept element, so the verdict must be NOT PROVEN")
        if has_weak and v == "PROVEN":
            problems.append(f"§3 {label}: a link rests on ASSUMPTION or BELIEF, so the verdict cannot be PROVEN")
        if no_sensor and v == "PROVEN":
            problems.append(f"§3 {label}: a failing condition has no sensor, so the verdict cannot be PROVEN")
        if v == "PROVEN ON ASSUMPTIONS" and not (has_weak or no_sensor):
            problems.append(f"§3 {label}: no link rests on ASSUMPTION or BELIEF and every sensor exists, so the verdict is PROVEN")
        verdicts[label] = v
        for c, claimed in ce_claims.items():
            if key in claimed and c not in used:
                warnings.append(f"WARN §3 {label}: {c} claims this JTBD in concept §6 but no link uses it — a candidate gap")

    # 4. Charts.
    for s, cls in (("§1", "fail"), ("§4", "fix")):
        blocks = re.findall(r"```mermaid\n(.*?)```", sec.get(s, ""), re.S)
        if not blocks:
            problems.append(f"{s}: no mermaid causal-loop chart")
        elif not blocks[0].lstrip().startswith("flowchart"):
            problems.append(f"{s}: the chart must start with 'flowchart'")
        elif not re.search(rf"\bclass\s+\S+\s+{cls}\b", blocks[0]):
            problems.append(f"{s}: the chart marks no node with class {cls}")
    if "### 1.3" not in sec.get("§1", ""):
        problems.append("§1: no '### 1.3 Manual-effort locator'")

    # 5. Stress tests.
    st = next((t for t in tables(sec.get("§5", "")) if norm(t[0][0]) == "Test"), None)
    if not st:
        problems.append("§5: no stress-test table (| Test | Question | Result | Detail |)")
    else:
        ids = [re.match(r"S-\d", norm(r[0])).group(0) if re.match(r"S-\d", norm(r[0])) else "?" for r in st[1:]]
        if ids != [f"S-{i}" for i in range(1, 8)]:
            problems.append(f"§5: tests must be S-1 … S-7 in order; found {', '.join(ids)}")
        for r in st[1:]:
            res = norm(r[2]) if len(r) > 2 else ""
            if not res.startswith(RESULTS):
                problems.append(f"§5 {norm(r[0])[:3]}: result {res!r} not one of {' · '.join(RESULTS)}")
            tid = norm(r[0])[:3]
            if res.startswith("FAIL") and tid in ADVISORY:
                if ADVISORY[tid] not in " ".join(r[2:]) and ADVISORY[tid] not in sec.get("§6", ""):
                    problems.append(f"§5 {tid}: an advisory FAIL raises {ADVISORY[tid]} (§6) for the decider")
                continue
            if res.startswith("FAIL"):
                hit = set(re.findall(r"J-[FES]", " ".join(r[2:])))
                if not hit:
                    problems.append(f"§5 {norm(r[0])[:3]}: a FAIL must name the JTBDs whose links it breaks (J-F, J-E, J-S)")
                for j in hit:
                    if verdicts.get(j) not in (None, "NOT PROVEN", "N/A"):
                        problems.append(f"§5 {norm(r[0])[:3]}: FAIL breaks {j}, so {j} must be NOT PROVEN")

    # 6. Verdict tables agree.
    ranked = [v for v in verdicts.values() if v in RANK]
    overall = min(ranked, key=RANK.get) if ranked else None
    for s, col in (("§0", "receipt"), ("§6", "verdict table")):
        t = next((t for t in tables(sec.get(s, "")) if norm(t[0][0]) == "JTBD"), None)
        if not t:
            problems.append(f"{s}: no {col} (| JTBD | Verdict | … |)")
            continue
        for r in t[1:]:
            j, v = norm(r[0]), verdict_of(r[1]) if len(r) > 1 else None
            if j in verdicts and v != verdicts[j]:
                problems.append(f"{s}: {j} reads {v!r}, §3 says {verdicts[j]!r}")
        om = re.search(r"\*\*Overall:\*\*\s*(.+)", sec.get(s, ""))
        if not om:
            problems.append(f"{s}: no '**Overall:**' line")
        elif overall and verdict_of(om.group(1)) != overall:
            problems.append(f"{s}: Overall reads {verdict_of(om.group(1))!r}; the weakest JTBD verdict is {overall!r}")

    out = problems + warnings
    if out:
        print("\n".join(out))
    if problems:
        return 1
    tally = ", ".join(f"{k} {v}" for k, v in sorted(verdicts.items()))
    print(f"proofcheck: OK — Concept {x} · {tally} · overall {overall} · {links} failing conditions linked, {weak_links} on assumption")
    return 0


if __name__ == "__main__":
    sys.exit(main())
