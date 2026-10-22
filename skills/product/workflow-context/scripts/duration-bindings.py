#!/usr/bin/env python3
"""duration-bindings.py — list Spring `Duration` bindings whose configured number has no unit (machine output).

Usage:  duration-bindings.py <src dir> [--all]
  src dir: the run's snapshot folder (one folder per repo), or any folder holding Spring modules.
  --all:   also list environment-only bindings whose name doesn't state a unit (see ENVONLY below).

Spring reads a bare number bound to a `java.time.Duration` as milliseconds, unless the field carries
`@DurationUnit`. So `grace-window: ${GRACE_WINDOW:86400}` meant as a day is 86.4 seconds. For every module with a
`src/main/resources/application.yml|yaml|properties` (the in-repo base config; profile files such as
`application-prod.yml` are production configuration and are not read, TEMPLATE.md rule (4)), it lists:

  BARE:    a Duration field of a `@ConfigurationProperties` class, or a `@Value` Duration, with no `@DurationUnit`,
           whose base-config value or `${X:fallback}` fallback is a bare number: read as that many milliseconds.
  ENVONLY: the same kind of binding whose value is `${X}` with no fallback, and whose property, field or variable
           name states a unit (hours, minutes, seconds, days): the environment sets it, and a bare number set
           there is milliseconds, not the unit the name gives. With --all, every no-fallback Duration binding.

A listed binding is a lead for the author, not a finding: a real millisecond value (a timeout of 5000) is fine.
The author gives the value "with its unit as the binding code reads it" (WRITING-RULES.md).
"""
import os, re, sys

SKIP_DIRS = {'build', '.git', 'node_modules', 'test', 'androidTest', '.gradle', 'dist', 'generated', 'target', 'yaml-prd'}
BASE_CONFIG = ('application.yml', 'application.yaml', 'application.properties')
UNIT_WORD = re.compile(r'(hours?|hrs?|minutes?|mins?|seconds?|secs?|days?)(?![a-z])', re.I)
BARE_NUM = re.compile(r'^-?\d+(\.\d+)?$')


def norm(key):
    """Spring relaxed binding: kebab, camel and snake case name the same property."""
    return re.sub(r'[-_]', '', key).lower()


def read_config(path):
    """Flatten a YAML or .properties file into {normalised key: (dotted key, raw value, line)}. Scalars only."""
    out = {}
    lines = open(path, encoding='utf-8', errors='ignore').read().split('\n')
    if path.endswith('.properties'):
        for i, l in enumerate(lines, 1):
            m = re.match(r'^\s*([\w.\-\[\]]+)\s*[=:]\s*(.*?)\s*$', l)
            if m and not l.lstrip().startswith(('#', '!')):
                out[norm(m.group(1))] = (m.group(1), m.group(2), i)
        return out
    stack = []   # (indent, key)
    for i, l in enumerate(lines, 1):
        if not l.strip() or l.lstrip().startswith('#'):
            continue
        if l.strip() == '---':
            stack = []; continue
        ind = len(l) - len(l.lstrip(' '))
        st = l.strip()
        if st.startswith('- '):
            continue   # list items carry no Duration property of their own here
        m = re.match(r'^(["\']?)([^:#"\']+?)\1\s*:(?:\s+(.*?))?\s*$', st)
        if not m:
            continue
        while stack and stack[-1][0] >= ind:
            stack.pop()
        key, val = m.group(2).strip(), (m.group(3) or '').strip()
        val = re.sub(r'\s+#.*$', '', val).strip().strip('"\'')
        stack.append((ind, key))
        if val and val not in ('|', '>'):
            dotted = '.'.join(k for _, k in stack)
            out[norm(dotted)] = (dotted, val, i)
    return out


def resolve(val):
    """Return (kind, shown value): kind is 'bare', 'env' (no fallback), or 'ok'."""
    m = re.fullmatch(r'\$\{([^:}]+)(?::(.*))?\}', val.strip())
    if m:
        if m.group(2) is None:
            return 'env', '${%s}' % m.group(1)
        k, v = resolve(m.group(2))
        return (k if k != 'ok' else 'ok'), val
    return ('bare' if BARE_NUM.match(val.strip()) else 'ok'), val


def walk(root, exts):
    for d, dirs, files in os.walk(root):
        dirs[:] = [x for x in dirs if x not in SKIP_DIRS]
        for f in files:
            if f.endswith(exts):
                yield os.path.join(d, f)


def line_of(text, pos):
    return text.count('\n', 0, pos) + 1


FIELD = re.compile(r'((?:@[\w.]+(?:\([^)]*\))?\s*)*)(?:(?:private|protected|public|final|static|override|lateinit)\s+)*'
                   r'(?:(?:val|var)\s+(\w+)\s*:\s*(?:java\.time\.)?Duration\b|(?:java\.time\.)?Duration\s+(\w+)\s*[;=])')
RECORD_PART = re.compile(r'((?:@[\w.]+(?:\([^)]*\))?\s*)*)(?:java\.time\.)?Duration\s+(\w+)\s*[,)]')
TYPED = re.compile(r'(?:(?:private|protected|public|final)\s+)+([A-Z]\w*)\s+(\w+)\s*[;=]')
PREFIX = re.compile(r'@ConfigurationProperties\s*\(\s*(?:(?:prefix|value)\s*=\s*)?"([^"]+)"')
CLASS = re.compile(r'\b(?:class|record)\s+([A-Z]\w*)')
VALUE = re.compile(r'@Value\(\s*"\\?\$\{([^}]+?)\}"\s*\)\s*((?:@[\w.]+(?:\([^)]*\))?\s*)*)'
                   r'(?:(?:private|protected|public|final|val|var|lateinit)\s+)*'
                   r'(?:(\w+)\s*:\s*(?:java\.time\.)?Duration\b|(?:java\.time\.)?Duration\s+(\w+))')


def class_bodies(text):
    """Map class or record name -> (start, end) of its body, by brace matching (good enough for config classes)."""
    out = {}
    for m in CLASS.finditer(text):
        start = text.find('{', m.end())
        paren = text.find('(', m.end())
        if start < 0:
            continue
        depth = 0
        for j in range(start, len(text)):
            if text[j] == '{': depth += 1
            elif text[j] == '}':
                depth -= 1
                if depth == 0:
                    # a record's components sit between its name and its body
                    hdr = m.end() if 0 <= paren < start else start
                    out.setdefault(m.group(1), (hdr, j)); break
    return out


def duration_fields(text, span):
    a, b = span
    body = text[a:b]
    for m in FIELD.finditer(body):
        name = m.group(2) or m.group(3)
        yield name, 'DurationUnit' in (m.group(1) or ''), a + m.start()
    if body.lstrip().startswith('('):   # a record's components (setter parameters elsewhere are not bindings)
        for m in RECORD_PART.finditer(body[:body.find('{')]):
            yield m.group(2), 'DurationUnit' in (m.group(1) or ''), a + m.start()


def main():
    args = sys.argv[1:]
    show_all = '--all' in args
    args = [x for x in args if x != '--all']
    if len(args) != 1 or not os.path.isdir(args[0]):
        print(__doc__); sys.exit(2)
    src = os.path.realpath(args[0])
    rows = []
    tail = '/src/main/resources/'
    modules = sorted({p[:p.rindex(tail)] for p in walk(src, BASE_CONFIG) if os.path.dirname(p).endswith(tail[:-1])})
    for mod in modules:
        cfg = {}
        res = os.path.join(mod, 'src', 'main', 'resources')
        for c in BASE_CONFIG:
            if os.path.exists(os.path.join(res, c)):
                for k, (dk, v, ln) in read_config(os.path.join(res, c)).items():
                    cfg[k] = (dk, v, f'{os.path.relpath(os.path.join(res, c), src)}:{ln}')
        sources = list(walk(os.path.join(mod, 'src', 'main'), ('.java', '.kt')))
        texts = {p: open(p, encoding='utf-8', errors='ignore').read() for p in sources}
        # every class in the module, for nested property classes declared in their own file
        all_classes = {}
        for p, t in texts.items():
            for name, span in class_bodies(t).items():
                all_classes.setdefault(name, (p, span))

        def bindings(prefix, cname, p, span, seen):
            t = texts[p]
            for name, has_unit, pos in duration_fields(t, span):
                yield f'{prefix}.{name}', name, has_unit, f'{os.path.relpath(p, src)}:{line_of(t, pos)}', None
            for m in TYPED.finditer(t[span[0]:span[1]]):
                typ, fld = m.group(1), m.group(2)
                if typ in all_classes and typ not in seen and typ != cname:
                    q, sp = all_classes[typ]
                    yield from bindings(f'{prefix}.{fld}', typ, q, sp, seen | {typ})

        for p, t in texts.items():
            for pm in PREFIX.finditer(t):
                cm = CLASS.search(t, pm.end())
                if not cm:
                    continue
                spans = class_bodies(t)
                if cm.group(1) not in spans:
                    continue
                for key, fname, has_unit, where, _ in bindings(pm.group(1), cm.group(1), p, spans[cm.group(1)], {cm.group(1)}):
                    if has_unit:
                        continue
                    c = cfg.get(norm(key))
                    if c:
                        rows.append((key, fname, c[1], c[2], where))
            for vm in VALUE.finditer(t):
                if 'DurationUnit' in (vm.group(2) or ''):
                    continue
                inner = vm.group(1)
                key, _, fb = inner.partition(':')
                fname = vm.group(3) or vm.group(4)
                where = f'{os.path.relpath(p, src)}:{line_of(t, vm.start())}'
                c = cfg.get(norm(key))
                if c:
                    rows.append((key, fname, c[1], c[2], where))
                elif ':' in inner:
                    rows.append((key, fname, '${%s}' % inner, where + ' (@Value fallback)', where))
    n = 0
    for key, fname, val, cfg_where, code_where in sorted(set(rows)):
        kind, shown = resolve(val)
        named = UNIT_WORD.search(' '.join([key.split('.')[-1], fname, val]).replace('-', ' ').replace('_', ' ')
                                 + ' ' + re.sub(r'([a-z])([A-Z])', r'\1 \2', fname))
        if kind == 'bare':
            num = re.findall(r'-?\d+(?:\.\d+)?', val)[-1]
            msg = f'read as {num} ms'
            if named: msg += f' (the name says {named.group(1).lower()})'
            print(f'BARE: {key} = {shown} ({cfg_where}) -> Duration {fname} ({code_where}), no @DurationUnit: {msg}')
            n += 1
        elif kind == 'env' and (named or show_all):
            why = f'the name says {named.group(1).lower()}' if named else 'no unit in the name'
            print(f'ENVONLY: {key} = {shown} ({cfg_where}) -> Duration {fname} ({code_where}), no @DurationUnit and no '
                  f'fallback: a bare number set in the environment is milliseconds ({why})')
            n += 1
    print(f'duration-bindings: {n} binding(s) in {len(modules)} module(s)')


if __name__ == '__main__':
    main()
