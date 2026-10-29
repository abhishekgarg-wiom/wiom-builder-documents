#!/usr/bin/env python3
"""Validate CONCEPT_GAPS_<X>.md against its concept and its JTBD proof.

Usage:  python3 gapcheck.py <run-dir> <A|B>
Reads <run-dir>/CONCEPT_GAPS_<X>.md, SOLUTION_CONCEPT_<X>.md and JTBD_PROOF_<X>.md.
Prints one line per problem and exits 1 if there are any; prints a summary and exits 0 otherwise.
Format authority: gaps-format.md beside this file. Stdlib only.
Shared by both design builders, byte-identical: the CSP builder (problem-diagnosis/concept-format.md,
"Two concepts") and the customer builder (customer-conceptual-design-agent/two-concepts.md).
"""
import os
import re
import sys

CLASSES = ["CG-JTBD", "CG-CAUSE", "CG-PARADIGM", "CG-LOOP", "CG-ACTOR", "CG-PERSONA", "CG-EVIDENCE",
           "CG-OWNER", "CG-MEASURE", "CG-SIDE-EFFECT", "CG-REVERSE", "CG-CONSISTENCY", "CG-SCOPE"]
SEVERITIES = ("CRITICAL", "MAJOR", "MINOR")
STATUS = ("✅", "⚠️", "❌")
GAP_HEAD = ["ID", "Class", "Severity", "Where", "What the page says", "Why it matters", "Closes when", "Authority", "State"]
COVER_HEAD = ["Owed", "Item", "Covered by", "Status", "Gap"]
EMPTY = {"", "—", "-"}


def norm(s):
    return " ".join(s.replace("**", "").replace("*", "").split()).strip()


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


def accepted_in_concept(gid, cls, where, concept):
    """A gap is accepted when the concept records the decider's stance on it: DX-STANCE-CG-<id>, or,
    for a CG-JTBD gap on an emotional or social job, DX-STANCE-JP-<E|S> (the gap finder's §5)."""
    if f"DX-STANCE-{gid}" in concept:
        return True
    if cls == "CG-JTBD":
        return any(f"DX-STANCE-JP-{j}" in concept for j in re.findall(r"J-([ES])\b", where))
    return False


def table_with(body, head):
    return next((t for t in tables(body) if [norm(h) for h in t[0]] == head), None)


def main():
    if len(sys.argv) != 3 or sys.argv[2] not in ("A", "B"):
        print(__doc__.strip().splitlines()[2])
        return 2
    run, x = sys.argv[1], sys.argv[2]
    paths = {
        "gaps": os.path.join(run, f"CONCEPT_GAPS_{x}.md"),
        "concept": os.path.join(run, f"SOLUTION_CONCEPT_{x}.md"),
        "proof": os.path.join(run, f"JTBD_PROOF_{x}.md"),
    }
    problems = [f"missing file: {p}" for p in paths.values() if not os.path.isfile(p)]
    if problems:
        print("\n".join(problems))
        return 1
    gaps = open(paths["gaps"], encoding="utf-8").read()
    concept = open(paths["concept"], encoding="utf-8").read()
    proof = open(paths["proof"], encoding="utf-8").read()

    # Stamps.
    status = re.search(r"^Status:\s*(.+)$", concept, re.M)
    status = norm(status.group(1)) if status else None
    proves = re.search(r"^Proves:\s*(.+)$", proof, re.M)
    proves = norm(proves.group(1).split("·", 1)[1]) if proves and "·" in proves.group(1) else None
    for field, want in (("Scans:", status), ("Proof:", proves)):
        m = re.search(rf"^{field}\s*(.+)$", gaps, re.M)
        if not m or "·" not in m.group(1):
            problems.append(f"header: no '{field} <file> · <version>' line")
        elif not matches(m.group(1).split("·", 1)[1], want, concept):
            problems.append(f"CG-STALE: '{field}' stamp {norm(m.group(1).split('·', 1)[1])!r} ≠ current {want!r}")
    if status and proves and not matches(proves, status, concept):
        problems.append(f"the proof is stale (JP-STALE): it proves {proves!r}, the concept is {status!r}; re-run the JTBD proof first")
    sm = re.search(r"^Scanned:\s*(.+)$", gaps, re.M)
    if not sm or not norm(sm.group(1)).endswith(("independent subagent", "IN-SESSION — not independent")):
        problems.append("header: 'Scanned:' must end with 'independent subagent' or 'IN-SESSION — not independent'")
    if not re.search(r"^gapcheck:", gaps, re.M):
        problems.append("header: no 'gapcheck:' line")

    sec = sections(gaps)
    for s in ("§0", "§1", "§2", "§3", "§4"):
        if s not in sec:
            problems.append(f"missing section '## {s} …'")

    # §2 Gaps.
    rows, ids = [], set()
    gt = table_with(sec.get("§2", ""), GAP_HEAD)
    if gt is None:
        problems.append("§2: no gap table with header | " + " | ".join(GAP_HEAD) + " |")
    else:
        for r in gt[1:]:
            r = [norm(c) for c in r] + [""] * (9 - len(r))
            gid, cls, sev, state = r[0], r[1], r[2], r[8]
            if not re.fullmatch(rf"CG-{x}\d+", gid):
                problems.append(f"§2 {gid or '?'}: ID must be CG-{x}<n>")
            if gid in ids:
                problems.append(f"§2 {gid}: duplicate ID")
            ids.add(gid)
            if cls not in CLASSES:
                problems.append(f"§2 {gid}: class {cls!r} is not in the closed list")
            if sev not in SEVERITIES:
                problems.append(f"§2 {gid}: severity {sev!r} is not CRITICAL, MAJOR or MINOR")
            for i, name in ((3, "Where"), (4, "What the page says"), (5, "Why it matters"), (6, "Closes when"), (7, "Authority")):
                if r[i] in EMPTY:
                    problems.append(f"§2 {gid}: empty '{name}'")
            if state.startswith("ACCEPTED"):
                if sev == "CRITICAL":
                    problems.append(f"§2 {gid}: a CRITICAL gap cannot be ACCEPTED, only closed")
                if "DX-STANCE-CG" not in state and "DX-STANCE-JP" not in state:
                    problems.append(f"§2 {gid}: ACCEPTED must cite its DX-STANCE-CG-<id> (or, for a CG-JTBD gap on J-E or J-S, DX-STANCE-JP-<E|S>)")
                elif not accepted_in_concept(gid, cls, r[3], concept):
                    problems.append(f"§2 {gid}: ACCEPTED, but SOLUTION_CONCEPT_{x}.md records no DX-STANCE for it (the decider accepts in the concept, never in this report)")
            elif state != "OPEN":
                problems.append(f"§2 {gid}: state {state!r} is not OPEN or ACCEPTED (closed gaps live in §4)")
            rows.append((gid, cls, sev, state, r[3]))
    open_rows = [g for g in rows if g[3] == "OPEN"]
    want_hl = {g[0] for g in open_rows if g[2] in ("CRITICAL", "MAJOR")}

    # §0 Highlights.
    s0 = sec.get("§0", "")
    vm = re.search(r"\*\*Verdict:\*\*\s*(.+)", s0)
    crit = sum(g[2] == "CRITICAL" for g in open_rows)
    major = sum(g[2] == "MAJOR" for g in open_rows)
    want_v = "BLOCKS GATE C" if crit else "NEEDS DECISIONS" if major else "CLEAR"
    if not vm:
        problems.append("§0: no '**Verdict:**' line")
    elif not norm(vm.group(1)).startswith(want_v):
        problems.append(f"§0: verdict reads {norm(vm.group(1))!r}; open gaps give {want_v!r}")
    hl = set(re.findall(rf"\*\*(CG-{x}\d+)\*\*", s0))
    if hl != want_hl:
        problems.append(f"§0: highlights list {sorted(hl)}; open CRITICAL and MAJOR gaps are {sorted(want_hl)}")

    # §1 Coverage map.
    ct = table_with(sec.get("§1", ""), COVER_HEAD)
    owed = []
    if ct is None:
        problems.append("§1: no coverage table with header | " + " | ".join(COVER_HEAD) + " |")
    else:
        for r in ct[1:]:
            r = [norm(c) for c in r] + [""] * (5 - len(r))
            owed.append(r[0])
            if r[3] not in STATUS:
                problems.append(f"§1 {r[0]}: status {r[3]!r} is not ✅, ⚠️ or ❌")
            named = re.findall(r"CG-[AB]\d+", r[4])
            if r[3] == "❌" and not named:
                problems.append(f"§1 {r[0]}: a ❌ row must name its gap ID")
            for g in named:
                if g not in ids:
                    problems.append(f"§1 {r[0]}: {g} is not in §2")
    csec = sections(concept)
    finals = set()
    for t in tables(csec.get("§6", "")):
        if norm(t[0][0]).startswith("Root cause"):
            for r in t[1:]:
                finals |= set(re.findall(r"RC-[A-Z](?:\.\d+)?", r[0]))
    for rc in sorted(finals):
        if not any(o.startswith(rc) for o in owed):
            problems.append(f"§1: {rc} (concept §6 root-cause table) is not in the coverage map")
    psec = sections(proof)
    receipt = next((t for t in tables(psec.get("§0", "")) if norm(t[0][0]) == "JTBD"), None)
    for r in (receipt or [[]])[1:]:
        j = norm(r[0])
        if re.fullmatch(r"J-[FES]", j) and len(r) > 1 and not norm(r[1]).upper().startswith("N/A"):
            if not any(o.startswith(j + " ") for o in owed):
                problems.append(f"§1: {j} (proof receipt) has no coverage row")

    # §3 Classes checked.
    kt = table_with(sec.get("§3", ""), ["Class", "Result", "Note"])
    if kt is None:
        problems.append("§3: no table with header | Class | Result | Note |")
    else:
        seen = [norm(r[0]) for r in kt[1:]]
        if seen != CLASSES:
            problems.append("§3: classes must be listed once each, in the gap finder's §4 order")
        for r in kt[1:]:
            cls, res = norm(r[0]), norm(r[1]) if len(r) > 1 else ""
            n = sum(g[1] == cls for g in rows)
            m = re.fullmatch(r"FOUND (\d+)", res)
            if m and int(m.group(1)) != n:
                problems.append(f"§3 {cls}: FOUND {m.group(1)}, but §2 has {n}")
            elif not m and not (res == "NONE" or res.startswith("N/A")):
                problems.append(f"§3 {cls}: result {res!r} is not FOUND <n>, NONE or N/A — <reason>")
            elif not m and n:
                problems.append(f"§3 {cls}: reads {res!r}, but §2 has {n} gap(s) of this class")

    if problems:
        print("\n".join(problems))
        return 1
    blocking = [g[0] for g in open_rows if g[2] == "CRITICAL"]
    unaccepted = [g[0] for g in open_rows if g[2] == "MAJOR" and not accepted_in_concept(g[0], g[1], g[4], concept)]
    ready = "READY" if not blocking and not unaccepted else (
        "NOT READY — " + "; ".join(x for x in (
            f"open CRITICAL: {', '.join(blocking)}" if blocking else "",
            f"MAJOR without the decider's acceptance in the concept: {', '.join(unaccepted)}" if unaccepted else "") if x))
    print(f"gapcheck: Gate C (C-6) for Concept {x}: {ready}")
    print(f"gapcheck: OK — Concept {x} · {want_v} · open: {crit} CRITICAL, {major} MAJOR, "
          f"{sum(g[2] == 'MINOR' for g in open_rows)} MINOR · {len(owed)} coverage rows")
    return 0


if __name__ == "__main__":
    sys.exit(main())
