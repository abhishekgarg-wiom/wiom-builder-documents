#!/usr/bin/env python3
"""Build (--build) or verify (default) the two shareable packages of this folder.

    python3 00-router/split-packages.py            verify: rebuild in a temp dir, compare
                                                   with the committed packages; exit 1 on
                                                   any drift or unresolved reference
    python3 00-router/split-packages.py --build    rebuild both package folders, then verify

The packages are generated copies. The source stays csp-design-builder/,
customer-design-builder/ and 00-router/; edit there, then run --build.

  Conceptual Design Agent/       00-router + each builder's 00-shared and
                                 01-conceptual-design-agent
  Implementation Design Agent/   each builder's 00-shared, 02-implementation-design-agent,
                                 90-later-versions and 99-reference

Each package also carries:
  - its README.md and RUN_PROMPT.md, from 00-router/packages/<package>/;
  - each builder's top-level README.md, MANIFEST.md, RUN_PROMPT.md, CHANGELOG.md
    (and the customer builder's _build/), unchanged;
  - reference copies: the few files of the other half that its procedures read or
    cite (REFERENCE below), never run from the package;
  - a generated MANIFEST.md listing every file and why it is there.

One rewrite is applied to every copied text file: the CSP builder reaches the repo's
org context as `../../context/` from its root. Inside a package the builder sits one
folder deeper, so that becomes `../../../context/`.
"""
import filecmp
import os
import re
import shutil
import sys
import tempfile

HERE = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))  # the V2.0 folder
BUILDERS = ("csp-design-builder", "customer-design-builder")
TOP_DOCS = ("README.md", "MANIFEST.md", "RUN_PROMPT.md", "CHANGELOG.md")
CONCEPTUAL = "Conceptual Design Agent"
IMPLEMENTATION = "Implementation Design Agent"
ROUTER_EXCLUDE = ("sync-builders.sh", "split-packages.py", "packages")
TEXT = (".md", ".py", ".sh", ".html", ".txt", ".json", ".yaml", ".yml", ".csv")
REWRITES = (("../../context/", "../../../context/"),)

OWN = {
    CONCEPTUAL: ("00-shared", "01-conceptual-design-agent"),
    IMPLEMENTATION: ("00-shared", "02-implementation-design-agent", "90-later-versions", "99-reference"),
}
EXTRA = {"customer-design-builder": ("_build",)}  # builder records, in both packages

# Files of the other half that a package's procedures read or cite. Path -> why.
REFERENCE = {
    (CONCEPTUAL, "csp-design-builder"): {
        "02-implementation-design-agent/agents/language-agent.md":
            "term rulings: the single-question shortcut (conceptual-design-agent §5)",
    },
    (CONCEPTUAL, "customer-design-builder"): {
        "02-implementation-design-agent/agents/customer-language-agent.md":
            "term rulings: the single-question shortcut (customer-conceptual-design-agent §5)",
        "02-implementation-design-agent/agents/customer-copy-agent.md":
            "customer-copy-audit-agent checks against its contract",
        "02-implementation-design-agent/skills/wiom-motion/SKILL.md":
            "the critic's LOCKED citable doctrine list names it",
        "99-reference/evidence/data-notes":
            "funnel denominators the conceptual agent and the leading-metric proof read",
    },
    (IMPLEMENTATION, "csp-design-builder"): {
        "01-conceptual-design-agent/skills/conceptual-design-agent/SKILL.md":
            "design-qa cites it; the Return path names its amendment entry (run by the conceptual team)",
        "01-conceptual-design-agent/skills/problem-diagnosis":
            "concept-format.md is how SOLUTION_CONCEPT.md is written; design-qa cites the skill, its bank and formats",
        "01-conceptual-design-agent/skills/persona-brief":
            "design-qa checks PERSONA_BRIEF.md against it",
        "01-conceptual-design-agent/skills/system-design-lens/SKILL.md":
            "design-qa cites it (concept §L)",
        "01-conceptual-design-agent/skills/concept-board":
            "design-qa cites it",
        "01-conceptual-design-agent/agents":
            "design-qa cites every lane's agent definition",
    },
    (IMPLEMENTATION, "customer-design-builder"): {
        "01-conceptual-design-agent/skills/customer-conceptual-design-agent":
            "customer-design-qa cites it (CR1–CR10); I0 reads two-concepts.md; the Return path names its amendment entry",
        "01-conceptual-design-agent/skills/problem-diagnosis":
            "concept-format.md is how SOLUTION_CONCEPT.md is written; customer-design-qa cites the skill, its bank and formats",
        "01-conceptual-design-agent/skills/customer-persona-brief":
            "customer-design-qa cites it; copy, journey and payment-flows read its persona canon",
        "01-conceptual-design-agent/agents":
            "customer-design-qa cites every lane's agent definition",
    },
}

# References that deliberately stay in the other package: the hand-over replaces them.
HANDOVER = {
    (CONCEPTUAL, "csp-design-builder"): {
        "02-implementation-design-agent/skills/implementation-design-agent/SKILL.md",
    },
    (CONCEPTUAL, "customer-design-builder"): {
        "02-implementation-design-agent/skills/customer-implementation-design-agent/SKILL.md",
    },
    (IMPLEMENTATION, "csp-design-builder"): set(),
    (IMPLEMENTATION, "customer-design-builder"): set(),
}

PATH = re.compile(
    r"(?<![\w/.-])((?:00-shared|01-conceptual-design-agent|02-implementation-design-agent"
    r"|90-later-versions|99-reference|_build)/[A-Za-z0-9_./()+-]*[A-Za-z0-9_)/-])")
LANE_MAP = re.compile(r"## Lane Map.*?(?=\nIf work in front of you|\n## )", re.S)


def files_under(path):
    if os.path.isfile(path):
        return [path]
    out = []
    for root, dirs, names in os.walk(path):
        dirs[:] = sorted(d for d in dirs if d != "__pycache__")
        out += [os.path.join(root, n) for n in sorted(names) if n != ".DS_Store"]
    return out


def copy(src, dst):
    os.makedirs(os.path.dirname(dst), exist_ok=True)
    if src.endswith(TEXT):
        with open(src, encoding="utf-8", errors="surrogateescape") as f:
            text = f.read()
        for old, new in REWRITES:
            text = text.replace(old, new)
        with open(dst, "w", encoding="utf-8", errors="surrogateescape") as f:
            f.write(text)
        shutil.copymode(src, dst)
    else:
        shutil.copy2(src, dst)


def build(out):
    """Write both packages under `out`; return {package: [(path, role, why)]}."""
    listing = {}
    for pkg in (CONCEPTUAL, IMPLEMENTATION):
        root = os.path.join(out, pkg)
        rows = []
        tmpl = os.path.join(HERE, "00-router", "packages", pkg)
        for f in files_under(tmpl):
            rel = os.path.relpath(f, tmpl)
            copy(f, os.path.join(root, rel))
            rows.append((rel, "package", ""))
        if pkg == CONCEPTUAL:
            src = os.path.join(HERE, "00-router")
            for f in files_under(src):
                rel = os.path.relpath(f, src)
                if rel.split(os.sep)[0] in ROUTER_EXCLUDE:
                    continue
                copy(f, os.path.join(root, "00-router", rel))
                rows.append((os.path.join("00-router", rel), "router", ""))
        for b in BUILDERS:
            bsrc = os.path.join(HERE, b)
            parts = [(d, "builder record") for d in TOP_DOCS + EXTRA.get(b, ())]
            parts += [(d, "shared" if d == "00-shared" else "own") for d in OWN[pkg]]
            parts += [(p, "reference") for p in REFERENCE[(pkg, b)]]
            for part, role in parts:
                p = os.path.join(bsrc, part)
                if not os.path.exists(p):
                    sys.exit(f"missing source: {b}/{part}")
                why = REFERENCE[(pkg, b)].get(part, "")
                for f in files_under(p):
                    rel = os.path.relpath(f, bsrc)
                    copy(f, os.path.join(root, b, rel))
                    rows.append((os.path.join(b, rel), role, why))
        listing[pkg] = rows
        write_manifest(root, pkg, rows)
    return listing


def write_manifest(root, pkg, rows):
    other = IMPLEMENTATION if pkg == CONCEPTUAL else CONCEPTUAL
    lines = [
        f"# {pkg} — package manifest",
        "",
        "Generated by `00-router/split-packages.py` in `Wiom Unified Design Builder (C+I) V2.0`. "
        "Do not edit this package by hand: edit the source builders there, then rebuild.",
        "",
        "| Role | Meaning |",
        "|---|---|",
        "| package | this package's own README and RUN_PROMPT |",
    ]
    if pkg == CONCEPTUAL:
        lines.append("| router | the Router Agent, which runs first |")
    lines += [
        "| builder record | the builder's own top-level files, unchanged; they describe the whole builder, "
        f"including the half that lives in the {other} package |",
        "| shared | the builder's shared layer (`00-shared/`), also in the other package |",
        "| own | this package's agent and its lanes |",
        "| reference | a file of the other half that this half reads or cites; never run from this package |",
        "",
    ]
    refs = {}
    for path, role, why in rows:
        if role == "reference":
            refs.setdefault(why, []).append(path)
    if refs:
        lines += ["## Reference copies", "", "| Copied from the other half | Why it is here |", "|---|---|"]
        for (pk, b), spec in REFERENCE.items():
            if pk != pkg:
                continue
            for part, why in spec.items():
                n = len([r for r in refs.get(why, []) if r.startswith(b + os.sep + part)])
                lines.append(f"| `{b}/{part}`{' (' + str(n) + ' files)' if n > 1 else ''} | {why} |")
        lines.append("")
    left = sorted(p for (pk, b), s in HANDOVER.items() if pk == pkg for p in (f"{b}/{x}" for x in s))
    if left:
        lines += ["## Left in the other package — replaced by the hand-over", ""]
        lines += [f"- `{p}`" for p in left]
        lines.append("")
    lines += [f"## Files ({len(rows) + 1})", "", "| File | Role |", "|---|---|", "| `MANIFEST.md` | package |"]
    lines += [f"| `{p}` | {r} |" for p, r, _ in sorted(rows)]
    with open(os.path.join(root, "MANIFEST.md"), "w", encoding="utf-8") as f:
        f.write("\n".join(lines) + "\n")


def unresolved(out):
    """Paths a package's own files cite that exist in the source but not in the package."""
    problems = []
    for pkg in (CONCEPTUAL, IMPLEMENTATION):
        for b in BUILDERS:
            src, dst = os.path.join(HERE, b), os.path.join(out, pkg, b)
            for part in OWN[pkg]:
                if part == "00-shared":
                    continue
                for f in files_under(os.path.join(dst, part)):
                    if not f.endswith(TEXT) or os.path.basename(f) == "CHANGELOG.md":
                        continue
                    text = LANE_MAP.sub("", open(f, encoding="utf-8", errors="ignore").read())
                    for m in set(PATH.findall(text)):
                        p = m.rstrip(".)/")
                        if not os.path.exists(os.path.join(src, p)) or os.path.exists(os.path.join(dst, p)):
                            continue
                        if p in HANDOVER[(pkg, b)]:
                            continue
                        problems.append(f"{pkg}/{b}/{os.path.relpath(f, dst)} cites {p}, not in the package")
    return problems


def compare(a, b, rel=""):
    """Differences between two trees, as lines."""
    out = []
    d = filecmp.dircmp(a, b, ignore=[".DS_Store", "__pycache__"])
    out += [f"only in the fresh build: {os.path.join(rel, x)}" for x in d.left_only]
    out += [f"only in the committed package: {os.path.join(rel, x)}" for x in d.right_only]
    _, mismatch, errors = filecmp.cmpfiles(a, b, d.common_files, shallow=False)
    out += [f"differs: {os.path.join(rel, x)}" for x in mismatch + errors]
    for sub in d.common_dirs:
        out += compare(os.path.join(a, sub), os.path.join(b, sub), os.path.join(rel, sub))
    return out


def main():
    if "--build" in sys.argv[1:]:
        for pkg in (CONCEPTUAL, IMPLEMENTATION):
            shutil.rmtree(os.path.join(HERE, pkg), ignore_errors=True)
        listing = build(HERE)
        for pkg, rows in listing.items():
            print(f"built: {pkg} ({len(rows) + 1} files)")
    with tempfile.TemporaryDirectory() as tmp:
        build(tmp)
        bad = unresolved(tmp)
        for pkg in (CONCEPTUAL, IMPLEMENTATION):
            committed = os.path.join(HERE, pkg)
            if not os.path.isdir(committed):
                bad.append(f"{pkg}/ is missing — run with --build")
                continue
            bad += [f"DRIFT {pkg}: {x}" for x in compare(os.path.join(tmp, pkg), committed)]
    for line in bad:
        print(line)
    if bad:
        print(f"split-packages: {len(bad)} problem(s)")
        sys.exit(1)
    print("split-packages: ok — both packages match their sources and every cited path resolves")


if __name__ == "__main__":
    main()
