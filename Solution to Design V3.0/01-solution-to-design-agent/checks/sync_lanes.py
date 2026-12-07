#!/usr/bin/env python3
"""Copy in (--build) or verify (default) the V2.0 lanes and the org context this folder runs on.

    python3 "Solution to Design V3.0/01-solution-to-design-agent/checks/sync_lanes.py"          verify
    python3 "Solution to Design V3.0/01-solution-to-design-agent/checks/sync_lanes.py" --build  copy, then verify

Solution to Design V3.0 runs the Implementation Design Agent's lanes of Wiom Unified Design
Builder (C+I) V2.0. They are copied into this folder as csp-design-builder/ and
customer-design-builder/, so the folder carries everything it runs. The source stays in V2.0:
edit the lanes there, then run --build here.

What is copied is the same set V2.0's own Implementation Design Agent package carries, read from
V2.0's 00-router/split-packages.py so the two can never disagree: each builder's top-level files
(and the customer builder's _build/), 00-shared/, 02-implementation-design-agent/,
90-later-versions/, 99-reference/, and the conceptual files the implementation lanes cite (the
persona-brief skills among them).

It also copies the repo's org context (context/, without its top-level _maintainer/ working
area) into this folder's context/, so the folder runs on its own. The one change made to any copy:
the CSP builder reaches the org context as `../../context/` from its root, which inside this folder
becomes `../context/`. Everything else is byte-identical.

Verify, with the sources present: fails on a file that differs from its source (after that one
rewrite), a file only on one side, or a path a copied lane cites that exists in the source builder
but was not copied. Without the sources (the folder copied out of the repo on its own): checks the
copies against the file list and content hash recorded in VENDORED.md. Writes VENDORED.md on --build.
Python 3, standard library only.
"""
import filecmp
import hashlib
import importlib.util
import os
import shutil
import subprocess
import sys
import tempfile

FOLDER = os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))  # Solution to Design V3.0/
REPO = os.path.dirname(FOLDER)
V2 = os.path.join(REPO, "Wiom Unified Design Builder (C+I) V2.0")
SPLIT = os.path.join(V2, "00-router", "split-packages.py")
CONTEXT_SRC = os.path.join(REPO, "context")
CONTEXT_EXCLUDE = ("_maintainer",)  # top level only: the context maintainers' working area
REWRITES = {"csp-design-builder": (("../../context/", "../context/"),)}
RECORD = os.path.join(FOLDER, "VENDORED.md")


def load_split():
    if not os.path.isfile(SPLIT):
        sys.exit(f"cannot find V2.0's package script: {SPLIT}")
    spec = importlib.util.spec_from_file_location("split_packages", SPLIT)
    mod = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(mod)
    return mod


def parts(sp, builder):
    """(relative path in the builder, role, why) for everything the implementation half carries."""
    pkg = sp.IMPLEMENTATION
    out = [(d, "builder record", "") for d in sp.TOP_DOCS + sp.EXTRA.get(builder, ())]
    out += [(d, "shared" if d == "00-shared" else "implementation", "") for d in sp.OWN[pkg]]
    out += [(p, "reference", why) for p, why in sp.REFERENCE[(pkg, builder)].items()]
    return out


def copy(sp, src, dst, rewrites=()):
    os.makedirs(os.path.dirname(dst), exist_ok=True)
    if rewrites and src.endswith(sp.TEXT):
        with open(src, encoding="utf-8", errors="surrogateescape") as f:
            text = f.read()
        for old, new in rewrites:
            text = text.replace(old, new)
        with open(dst, "w", encoding="utf-8", errors="surrogateescape") as f:
            f.write(text)
        shutil.copymode(src, dst)
    else:
        shutil.copy2(src, dst)


def build(sp, out):
    """Copy both builders' implementation half and the org context under `out`; return [(path, role, why)]."""
    rows = []
    for b in sp.BUILDERS:
        src = os.path.join(V2, b)
        for part, role, why in parts(sp, b):
            p = os.path.join(src, part)
            if not os.path.exists(p):
                sys.exit(f"missing source: {b}/{part}")
            for f in sp.files_under(p):
                rel = os.path.relpath(f, src)
                copy(sp, f, os.path.join(out, b, rel), REWRITES.get(b, ()))
                rows.append((os.path.join(b, rel), role, why))
    for entry in sorted(os.listdir(CONTEXT_SRC)):
        if entry in CONTEXT_EXCLUDE or entry.startswith("."):
            continue
        for f in sp.files_under(os.path.join(CONTEXT_SRC, entry)):
            rel = os.path.relpath(f, CONTEXT_SRC)
            copy(sp, f, os.path.join(out, "context", rel))
            rows.append((os.path.join("context", rel), "context", ""))
    return rows


def unresolved(sp, out):
    """Paths the copied implementation files cite that exist in the source builder but were not copied."""
    problems = []
    for b in sp.BUILDERS:
        src, dst = os.path.join(V2, b), os.path.join(out, b)
        for part in sp.OWN[sp.IMPLEMENTATION]:
            if part == "00-shared":
                continue
            for f in sp.files_under(os.path.join(dst, part)):
                if not f.endswith(sp.TEXT) or os.path.basename(f) == "CHANGELOG.md":
                    continue
                text = sp.LANE_MAP.sub("", open(f, encoding="utf-8", errors="ignore").read())
                for m in set(sp.PATH.findall(text)):
                    p = m.rstrip(".)/")
                    if os.path.exists(os.path.join(src, p)) and not os.path.exists(os.path.join(dst, p)):
                        problems.append(f"{b}/{os.path.relpath(f, dst)} cites {p}, which was not copied")
    return problems


def compare(a, b, rel=""):
    out = []
    d = filecmp.dircmp(a, b, ignore=[".DS_Store", "__pycache__"])
    out += [f"only in the source: {os.path.join(rel, x)}" for x in d.left_only]
    out += [f"only in this folder: {os.path.join(rel, x)}" for x in d.right_only]
    _, mismatch, errors = filecmp.cmpfiles(a, b, d.common_files, shallow=False)
    out += [f"differs: {os.path.join(rel, x)}" for x in mismatch + errors]
    for sub in d.common_dirs:
        out += compare(os.path.join(a, sub), os.path.join(b, sub), os.path.join(rel, sub))
    return out


def source_commit():
    try:
        return subprocess.run(["git", "-C", V2, "log", "-1", "--format=%h", "--", "."],
                              capture_output=True, text=True, check=True).stdout.strip() or "unknown"
    except Exception:
        return "unknown"


def tree_hash(root, rows):
    h = hashlib.sha256()
    for path, _, _ in sorted(rows):
        h.update(path.encode())
        with open(os.path.join(root, path), "rb") as f:
            h.update(hashlib.sha256(f.read()).digest())
    return h.hexdigest()[:12]


def repo_commit(path):
    try:
        return subprocess.run(["git", "-C", path, "log", "-1", "--format=%h", "--", "."],
                              capture_output=True, text=True, check=True).stdout.strip() or "unknown"
    except Exception:
        return "unknown"


def write_record(sp, rows):
    by_role = {}
    for _, role, _ in rows:
        by_role[role] = by_role.get(role, 0) + 1
    lines = [
        "# VENDORED — the V2.0 lanes copied into this folder",
        "",
        "Generated by `01-solution-to-design-agent/checks/sync_lanes.py --build`. Do not edit the copies or this file by hand:",
        "edit the lanes in `Wiom Unified Design Builder (C+I) V2.0/`, then rebuild.",
        "",
        f"- Lanes from: `Wiom Unified Design Builder (C+I) V2.0/` at its last commit `{source_commit()}`; "
        "the set is V2.0's Implementation Design Agent package, as its `00-router/split-packages.py` defines it",
        f"- Org context from: the repo's `context/` at its last commit `{repo_commit(CONTEXT_SRC)}`, without its top-level `_maintainer/`",
        f"- Copied: {len(rows)} files into `csp-design-builder/`, `customer-design-builder/` and `context/`. "
        "One rewrite: in `csp-design-builder/`, `../../context/` reads `../context/`. Everything else is byte-identical",
        f"- Content hash: `{tree_hash(FOLDER, rows)}` (SHA-256 over the paths and file hashes, first 12)",
        "",
        "| Role | Files | What it is |",
        "|---|---|---|",
    ]
    meaning = {
        "builder record": "each builder's README, MANIFEST, RUN_PROMPT and CHANGELOG (and the customer `_build/`): the builder alias table every launch passes is in its README",
        "shared": "each builder's `00-shared/`: code-truth, wioms-way, the rulebook (Boundary Map), wiom-design-ux, mission-notebook",
        "implementation": "each builder's `02-implementation-design-agent/` (every reused lane), `90-later-versions/` and `99-reference/`",
        "reference": "the conceptual files the implementation lanes cite (QA's authority list), including the persona-brief skills run at S3",
        "context": "the org context: terminology, company and solution context, OS rules, workflow context, organisation synthesis",
    }
    for role in ("builder record", "shared", "implementation", "reference", "context"):
        lines.append(f"| {role} | {by_role.get(role, 0)} | {meaning[role]} |")
    lines += ["", "## Reference copies", "", "| Copied | Why it is here |", "|---|---|"]
    for b in sp.BUILDERS:
        for part, why in sp.REFERENCE[(sp.IMPLEMENTATION, b)].items():
            lines.append(f"| `{b}/{part}` | {why} |")
    lines += ["", "## Files", "", "<!-- file list: path TAB sha256 (first 16); read by sync_lanes.py when the sources are absent -->", "```"]
    for path, _, _ in sorted(rows):
        with open(os.path.join(FOLDER, path), "rb") as fh:
            lines.append(f"{path}\t{hashlib.sha256(fh.read()).hexdigest()[:16]}")
    lines.append("```")
    with open(RECORD, "w", encoding="utf-8") as f:
        f.write("\n".join(lines) + "\n")


def verify_from_record():
    """Without the sources: every file VENDORED.md lists is present with its recorded hash, and no extra file."""
    if not os.path.isfile(RECORD):
        return ["VENDORED.md is missing, and the sources are not here to rebuild from"]
    text = open(RECORD, encoding="utf-8").read()
    block = text.split("<!-- file list", 1)[-1].split("```", 2)
    listed = {}
    if len(block) >= 2:
        for line in block[1].strip().splitlines():
            if "\t" in line:
                path, digest = line.split("\t", 1)
                listed[path] = digest.strip()
    bad = []
    for path, digest in listed.items():
        full = os.path.join(FOLDER, path)
        if not os.path.isfile(full):
            bad.append(f"missing: {path}")
            continue
        with open(full, "rb") as fh:
            if hashlib.sha256(fh.read()).hexdigest()[:16] != digest:
                bad.append(f"changed: {path}")
    for root_dir in ("csp-design-builder", "customer-design-builder", "context"):
        for dirpath, dirs, names in os.walk(os.path.join(FOLDER, root_dir)):
            dirs[:] = [d for d in dirs if d != "__pycache__"]
            for n in names:
                if n == ".DS_Store":
                    continue
                rel = os.path.relpath(os.path.join(dirpath, n), FOLDER)
                if rel not in listed:
                    bad.append(f"not in VENDORED.md: {rel}")
    if not listed:
        bad.append("VENDORED.md lists no files")
    return bad


def main():
    if not os.path.isfile(SPLIT) or not os.path.isdir(CONTEXT_SRC):
        if "--build" in sys.argv[1:]:
            sys.exit("cannot rebuild: the V2.0 folder or the repo's context/ is not beside this folder")
        bad = verify_from_record()
        for line in bad:
            print(line)
        if bad:
            print(f"sync_lanes: {len(bad)} problem(s) against VENDORED.md")
            sys.exit(1)
        print("sync_lanes: ok — sources not present; every copied file matches VENDORED.md")
        return
    sp = load_split()
    if "--build" in sys.argv[1:]:
        for b in sp.BUILDERS + ("context",):
            shutil.rmtree(os.path.join(FOLDER, b), ignore_errors=True)
        rows = build(sp, FOLDER)
        write_record(sp, rows)
        print(f"copied: {len(rows)} files into {', '.join(sp.BUILDERS + ('context',))}")
    with tempfile.TemporaryDirectory() as tmp:
        build(sp, tmp)
        bad = unresolved(sp, tmp)
        for b in sp.BUILDERS + ("context",):
            mine = os.path.join(FOLDER, b)
            if not os.path.isdir(mine):
                bad.append(f"{b}/ is missing — run with --build")
                continue
            bad += [f"DRIFT {b}: {x}" for x in compare(os.path.join(tmp, b), mine)]
    for line in bad:
        print(line)
    if bad:
        print(f"sync_lanes: {len(bad)} problem(s) — edit the lanes in V2.0, then run with --build")
        sys.exit(1)
    print("sync_lanes: ok — the copied lanes and context match their sources, and every path the lanes cite was copied")


if __name__ == "__main__":
    main()
