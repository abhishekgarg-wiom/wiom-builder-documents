"""Digest the 2026-10-08 run's agent transcripts into readable logs for the diagnosis.

Usage:  python3 tools/digest.py        (from the run folder; safe to re-run, overwrites its outputs)
Writes diagnosis/agents.tsv (one row per agent) and diagnosis/digests/<id>.md (a chronological log per agent).
Agents first active before 2026-10-08 are the netbox-recovery era: listed with era=netbox, digested too (contrast).
"""
import glob, json, os, re, collections

SESSION = os.path.expanduser('~/.claude/projects/-Users-dmw-Claude-wiom-platform-map/65116cbb-dd9d-4701-903d-60e465fbe631')
SUB = SESSION + '/subagents'
HERE = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
OUT = HERE + '/diagnosis'
SRC = '/Users/dmw/Claude/.workflow-context-runs/2026-10-08/src/'
REPO = '/Users/dmw/Claude/wiom-builder-documents/'
SLUGS = ['service-task-to-resolution', 'booking-to-install', 'recharge-to-isp-renewal', 'netbox-recovery']


def short(p):
    return str(p).replace(SRC, 'SRC/').replace(REPO, 'REPO/').replace('/Users/dmw/', '~/')


def load(path):
    rows = []
    for l in open(path, encoding='utf-8'):
        try:
            rows.append(json.loads(l))
        except Exception:
            pass
    return rows


def role_of(desc, depth):
    d = desc.lower()
    if depth >= 2: return 'helper'
    for key, role in [('cross-folder', 'cross-checker'), ('scout', 'scout'), ('scope', 'scout'), ('map repos', 'scout'),
                      ('author', 'author'), ('write', 'problem-author'), ('solve', 'solver'), ('solver', 'solver'),
                      ('grade', 'grader'), ('check', 'checker'), ('fix', 'author')]:
        if key in d: return role
    return 'other'


def tool_line(name, inp):
    i = inp or {}
    if name == 'Read':
        extra = f" @{i.get('offset')}+{i.get('limit')}" if i.get('offset') or i.get('limit') else ''
        return f"R {short(i.get('file_path'))}{extra}"
    if name == 'Grep':
        return f"G /{i.get('pattern')}/ {short(i.get('path', ''))} {i.get('glob', '') or i.get('type', '') or ''}".rstrip()
    if name == 'Glob':
        return f"GLOB {i.get('pattern')} {short(i.get('path', ''))}"
    if name == 'Bash':
        return 'B ' + short(i.get('command', '')).replace('\n', ' ⏎ ')[:240]
    if name == 'Write':
        return f"W {short(i.get('file_path'))} ({len(i.get('content', ''))} chars)"
    if name == 'Edit':
        return f"E {short(i.get('file_path'))} (-{len(i.get('old_string', ''))}/+{len(i.get('new_string', ''))})"
    if name in ('Agent', 'Task'):
        return f"SPAWN [{i.get('subagent_type', '')}/{i.get('model', '')}] {i.get('description', '')}"
    return f"{name} {short(json.dumps(i))[:200]}"


def text_of(content):
    if isinstance(content, str): return content
    if isinstance(content, list):
        return '\n'.join(x.get('text', '') for x in content if isinstance(x, dict) and x.get('type') == 'text')
    return ''


def main():
    os.makedirs(OUT + '/digests', exist_ok=True)
    metas = {}
    for m in glob.glob(SUB + '/agent-*.meta.json'):
        aid = os.path.basename(m)[len('agent-'):-len('.meta.json')]
        metas[aid] = json.load(open(m))
    # who spawned whom: map tool_use id -> spawning agent (or orchestrator)
    spawner = {}
    for row in load(SESSION + '.jsonl'):
        msg = row.get('message') or {}
        if isinstance(msg, dict) and isinstance(msg.get('content'), list):
            for c in msg['content']:
                if isinstance(c, dict) and c.get('type') == 'tool_use' and c.get('name') in ('Agent', 'Task'):
                    spawner[c['id']] = 'orchestrator'
    transcripts = {aid: load(f'{SUB}/agent-{aid}.jsonl') for aid in metas}
    for aid, rows in transcripts.items():
        for row in rows:
            msg = row.get('message') or {}
            if isinstance(msg, dict) and isinstance(msg.get('content'), list):
                for c in msg['content']:
                    if isinstance(c, dict) and c.get('type') == 'tool_use' and c.get('name') in ('Agent', 'Task'):
                        spawner[c['id']] = aid
    child_of_tool = {m.get('toolUseId'): aid for aid, m in metas.items()}

    table = []
    for aid, rows in transcripts.items():
        meta = metas[aid]
        depth = meta.get('spawnDepth', 0)
        desc = meta.get('description', '')
        ts = [r.get('timestamp') for r in rows if r.get('timestamp')]
        start, end = (min(ts), max(ts)) if ts else ('', '')
        first_prompt = ''
        for r in rows:
            if r.get('type') == 'user' and isinstance((r.get('message') or {}).get('content'), str):
                first_prompt = r['message']['content']; break
        folder = next((s for s in SLUGS if s in desc or s.split('-')[0] in desc.lower()), '') or \
            next((s for s in SLUGS if s in first_prompt), '')
        tools = collections.Counter(); reads = set(); writes = set(); spawns = []
        seen_msg = {}; max_ctx = 0; ctx_series = []
        compactions = 0
        lines = []
        pass_no = 0
        last_text = ''
        for r in rows:
            t = r.get('type'); msg = r.get('message') or {}
            tstamp = (r.get('timestamp') or '')[5:16].replace('T', ' ')
            if t == 'system' and 'compact' in json.dumps(r)[:2000].lower():
                compactions += 1; lines.append(f'{tstamp} !! COMPACTION'); continue
            if not isinstance(msg, dict): continue
            content = msg.get('content')
            if t == 'user' and isinstance(content, str) and content.lstrip().startswith('<task-notification'):
                m2 = re.search(r'<summary>(.*?)</summary>', content, re.S)
                lines.append(f'{tstamp} NOTIFY ' + (m2.group(1) if m2 else content[:200]).strip()[:300].replace('\n', ' '))
                continue
            if t == 'user' and isinstance(content, str):
                if 'summary' in content[:200].lower() and 'continued from a previous conversation' in content[:400].lower():
                    compactions += 1
                if last_text:
                    lines.append(f'\n**Reply (end of pass {pass_no}):**\n\n> ' + last_text.strip().replace('\n', '\n> ')[:4000] + '\n')
                    last_text = ''
                pass_no += 1
                lines.append(f'\n## Pass {pass_no} · {tstamp}\n\n**Prompt:** ' + content.strip()[:1500].replace('\n', ' ⏎ ') + '\n')
                continue
            if t == 'assistant':
                mid = msg.get('id')
                u = msg.get('usage') or {}
                if mid:
                    seen_msg[mid] = max(seen_msg.get(mid, 0), u.get('output_tokens', 0))
                if mid and len(ctx_series) < len(seen_msg):
                    ctx = u.get('input_tokens', 0) + u.get('cache_read_input_tokens', 0) + u.get('cache_creation_input_tokens', 0)
                    max_ctx = max(max_ctx, ctx); ctx_series.append(ctx)
                for c in content if isinstance(content, list) else []:
                    if c.get('type') == 'tool_use':
                        tools[c['name']] += 1
                        inp = c.get('input') or {}
                        if c['name'] == 'Read': reads.add(short(inp.get('file_path')))
                        if c['name'] in ('Write', 'Edit'): writes.add(short(inp.get('file_path')))
                        line = tool_line(c['name'], inp)
                        if c['name'] in ('Agent', 'Task'):
                            child = child_of_tool.get(c['id'], '?')
                            spawns.append(f"{child}:{inp.get('description', '')}")
                            line += f' → {child}\n      prompt: ' + short(inp.get('prompt', ''))[:1200].replace('\n', ' ⏎ ')
                        if c['name'] == 'SendMessage':
                            line = f"SEND to {inp.get('to')}: " + str(inp.get('message', ''))[:400].replace('\n', ' ⏎ ')
                        lines.append(f'{tstamp} {line}')
                    elif c.get('type') == 'text' and c.get('text', '').strip():
                        last_text = c['text']
                        lines.append(f"{tstamp} SAY " + c['text'].strip()[:400].replace('\n', ' ⏎ '))
            if t == 'user' and isinstance(content, list):
                for c in content:
                    if c.get('type') == 'tool_result':
                        res = c.get('content')
                        txt = text_of(res) if not isinstance(res, str) else res
                        if 'agentId' in json.dumps(r.get('toolUseResult') or {})[:5000] or (txt and txt.startswith('Async agent launched')):
                            lines.append('      ↳ ' + txt[:1500].replace('\n', ' ⏎ '))
        if last_text:
            lines.append(f'\n**Reply (end of pass {pass_no}):**\n\n> ' + last_text.strip().replace('\n', '\n> ')[:4000] + '\n')
        out_tok = sum(seen_msg.values())
        parent = spawner.get(meta.get('toolUseId'), '?')
        era = 'netbox' if start and start < '2026-10-08' else 'run'
        role = role_of(desc, depth)
        row = dict(id=aid, era=era, role=role, folder=folder, desc=desc, model=meta.get('model', ''), depth=depth,
                   type=meta.get('agentType', ''), parent=parent, start=start[:16], end=end[:16], passes=pass_no,
                   out_tokens=out_tok, max_context=max_ctx, compactions=compactions,
                   tool_calls=sum(tools.values()), reads=len(reads), writes=len(writes),
                   helpers=len(spawns), tools=' '.join(f'{k}:{v}' for k, v in tools.most_common()),
                   spawned=' | '.join(spawns))
        table.append(row)
        hdr = (f"# {aid} · {role} · {folder or '-'} · {desc}\n\n"
               f"era {era} · model {row['model'] or 'inherit'} · depth {depth} · parent {parent} · {row['start']} → {row['end']}\n"
               f"passes {pass_no} · tool calls {row['tool_calls']} ({row['tools']}) · files read {len(reads)} · "
               f"files written {len(writes)} · helpers {len(spawns)} · output tokens {out_tok} · max context {max_ctx} · "
               f"compactions {compactions}\n\nContext per turn (tokens, sampled): "
               + ' '.join(str(x // 1000) + 'k' for x in ctx_series[::max(1, len(ctx_series) // 30)]) + '\n\n'
               "Legend: R read · G grep · B bash · W write · E edit · SPAWN helper agent (→ its id; its own digest has the detail) · "
               "SAY assistant text · ↳ tool result of a spawn\n")
        with open(f"{OUT}/digests/{aid}.md", 'w') as f:
            f.write(hdr + '\n'.join(lines) + '\n')
    # propagate folder to helpers from their parent chain
    by = {r['id']: r for r in table}
    for r in table:
        p, hops = r, 0
        while not r['folder'] and p['parent'] in by and hops < 5:
            p = by[p['parent']]; r['folder'] = p['folder']; hops += 1
    cols = list(table[0].keys())
    table.sort(key=lambda r: (r['era'], r['folder'], r['start']))
    with open(OUT + '/agents.tsv', 'w') as f:
        f.write('\t'.join(cols) + '\n')
        for r in table:
            f.write('\t'.join(str(r[c]).replace('\t', ' ') for c in cols) + '\n')
    print(f"{len(table)} agents; run era {sum(r['era'] == 'run' for r in table)}; digests in {OUT}/digests")


if __name__ == '__main__':
    main()
