#!/usr/bin/env python3
"""Build the design lens of the Wiom Design System.

The vendored DS skills are written for engineers and designers
at once — about half of every component skill is Kotlin / Jetpack Compose code.
Design lanes (ui-elements-agent, hierarchy, QA) only need the design half: anatomy,
variants, tokens per state, rules, decision logic, Figma instancing.

This script DERIVES a read-only design copy. It never edits the vendored source
(owned by the DS team — changes go through ds-steward-agent). Re-run after every
DS sync:  python3 build_lens.py [path/to/wiom-design-system]

The full source lives outside the design folder, in the engineering skills area of
wiom-builder-documents (skills/code-generation/wiom-design-system/). Run from a clone of
that repo, or pass the path to any copy of the source (e.g. a clone of the DS team's repo).
"""
import pathlib, re, shutil, sys

HERE = pathlib.Path(__file__).resolve().parent
_ARG = [pathlib.Path(sys.argv[1]).expanduser()] if len(sys.argv) > 1 else []
_CANDIDATES = _ARG + [HERE.parents[2] / "skills" / "code-generation" / "wiom-design-system"]
SRC = next((c / "skills" for c in _CANDIDATES if (c / "skills").is_dir()), None)
OUT = HERE / "skills"

# Whole skills that are engineering-only.
SKIP_SKILLS = {"wiom-compose-layout-rules"}

# A heading matching this drops its whole section (until the next heading of same/higher level).
CODE_SECTION = re.compile(
    r"Compose|Kotlin|Public API|Common mistake|Token resolver"
    r"|[Ii]mplementation(?! note)|Helper composables|helpers — one per type|Icon Size Object"
    r"|^Dependency$|Intrinsic sizing|Inner row|StickyCtaBar|Code example|Screen-level recipe"
)
CODE_LANGS = {"kotlin", "kt", "java", "xml", "gradle", "groovy", "bash", "sh", "powershell", "python"}
FENCE = re.compile(r"^\s*```(\w*)")
HEADING = re.compile(r"^(#{1,6})\s+(.*)")


def strip(text: str):
    out, dropped_sections, dropped_code = [], 0, 0
    lines = text.split("\n")
    i, n = 0, len(lines)
    skip_level = None  # heading level whose section is being dropped
    in_front = lines[0].strip() == "---" if lines else False
    while i < n:
        line = lines[i]
        # frontmatter passes through untouched
        if in_front:
            out.append(line)
            if i > 0 and line.strip() == "---":
                in_front = False
            i += 1
            continue
        h = HEADING.match(line)
        if h:
            level, title = len(h.group(1)), re.sub(r"^[\d.]+\s*", "", h.group(2)).strip()
            if skip_level is not None and level <= skip_level:
                skip_level = None
            if skip_level is None and CODE_SECTION.search(title):
                skip_level = level
                dropped_sections += 1
                out.append(f"{line}\n\n> _Engineering section — omitted from the design lens. "
                           f"Code ships to engineers in the `wiom-android` plugin "
                           f"(wiom-builder-documents `skills/code-generation/wiom-design-system/`)._\n")
                i += 1
                continue
        f = FENCE.match(line)
        if f:
            lang = f.group(1).lower()
            j = i + 1
            while j < n and not FENCE.match(lines[j]):
                j += 1
            block = lines[i:j + 1]
            if skip_level is None:
                if lang in CODE_LANGS:
                    dropped_code += len(block) - 2
                    out.append(f"> _{lang} snippet omitted (design lens)._")
                else:
                    out.extend(block)
            i = j + 1
            continue
        if skip_level is None:
            out.append(line)
        i += 1
    return "\n".join(out), dropped_sections, dropped_code


def main():
    if SRC is None:
        sys.exit("design-system source not found — run from a wiom-builder-documents clone, "
                 "or pass the path: python3 build_lens.py <path/to/wiom-design-system>")
    if OUT.exists():
        shutil.rmtree(OUT)
    report = []
    for src in sorted(SRC.rglob("*.md")):
        rel = src.relative_to(SRC)
        if rel.parts[0] in SKIP_SKILLS:
            report.append((str(rel), "SKIPPED (engineering-only skill)", 0, 0))
            continue
        text = src.read_text(encoding="utf-8")
        lens, secs, code = strip(text)
        dst = OUT / rel
        dst.parent.mkdir(parents=True, exist_ok=True)
        dst.write_text(lens, encoding="utf-8")
        report.append((str(rel), f"{len(text):>6} → {len(lens):>6} chars", secs, code))
    before = sum((SRC / r[0]).stat().st_size for r in report if "SKIPPED" not in r[1]) + \
        sum((SRC / r[0]).stat().st_size for r in report if "SKIPPED" in r[1])
    after = sum(p.stat().st_size for p in OUT.rglob("*.md"))
    lines = ["| File | Size | Code sections dropped | Code lines dropped |", "|---|---|---|---|"]
    lines += [f"| `{r}` | {s} | {a} | {b} |" for r, s, a, b in report]
    lines.append(f"\n**Total: {before:,} → {after:,} bytes ({100 - after * 100 // before}% smaller).**")
    (HERE / "BUILD_REPORT.md").write_text(
        "# Design lens — build report\n\nGenerated by `build_lens.py`. Do not edit by hand.\n\n"
        + "\n".join(lines) + "\n", encoding="utf-8")
    print("\n".join(lines))


if __name__ == "__main__":
    main()
