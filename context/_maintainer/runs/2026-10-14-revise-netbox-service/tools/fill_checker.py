"""Fill the checker prompt for one folder. Usage: python3 tools/fill_checker.py <slug> [extra-questions-file]"""
import os, re, sys
RUN = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
REPO = '/Users/dmw/Claude/wiom-builder-documents-revise'
slug = sys.argv[1]
extra = open(sys.argv[2]).read().strip() if len(sys.argv) > 2 else ''
body = open(f'{REPO}/skills/product/workflow-context/prompts/checker.md').read().split('\n---\n', 1)[1]
rep = {'{{CTX}}': REPO + '/context', '{{SKILL}}': REPO + '/skills/product/workflow-context',
       '{{FOLDER}}': f'{REPO}/context/04-workflow-context/{slug}', '{{SLUG}}': slug,
       '{{SRC}}': '/Users/dmw/Claude/.workflow-context-runs/2026-10-08/src',
       '{{OUT_FILE}}': f'{RUN}/leads/checker-{slug}.md', '{{EXTRA_QUESTIONS}}': extra}
t = re.sub(r'<!--.*?-->', '', body, flags=re.S)
for a, b in rep.items(): t = t.replace(a, b)
assert not re.findall(r'\{\{\w+\}\}', t), re.findall(r'\{\{\w+\}\}', t)
out = f'{RUN}/prompts/checker-{slug}.md'
open(out, 'w').write(f'# Checker prompt: {slug} (2026-10-14)\n\n' + t); print(out)
