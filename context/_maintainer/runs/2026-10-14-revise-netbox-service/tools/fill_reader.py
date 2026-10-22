"""Split a folder's interface candidates into reader-sized parts and fill one interface-reader prompt per part.

Usage: python3 tools/fill_reader.py <slug>
Writes inventory/parts/<slug>-<interface>[-N].md and prompts/reader-<slug>-<interface>[-N].md; prints one line per
prompt. Safe to re-run.
"""
import os, re, sys
RUN = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
REPO = '/Users/dmw/Claude/wiom-builder-documents-revise'
SKILL = REPO + '/skills/product/workflow-context'
SRC = '/Users/dmw/Claude/.workflow-context-runs/2026-10-08/src'
MAX = 35
DESC = {
 'netbox-recovery': "a customer's Netbox brought back after the service ends (plan lapse past the grace period, a "
   "return request, an exit or a CSP's exit): the pickup task raised and assigned to the CSP or a Technician, the "
   "pickup or walk-in return, Netbox custody and loss, the CSP's carry fee, and the customer security deposit refund",
 'service-task-to-resolution': "a customer's internet problem raised through the customer app, chat, an IVR call or "
   "the Wiom CX team, turned into a service task for the CSP, worked by the CSP or a Technician (including "
   "escalation, platform takeover and a Netbox swap), and resolved",
}
NAMES = {'Customer app': 'customer-app', 'CSP app': 'csp-app', 'Technician App': 'technician-app',
         'Wiom Hub': 'wiom-hub', 'Server presenters': 'presenters'}
slug = sys.argv[1]
text = open(f'{RUN}/inventory/candidates-{slug}.md').read()
body = open(f'{SKILL}/prompts/interface-reader.md').read().split('\n---\n', 1)[1]
groups = {}
for sec in re.split(r'\n(?=## )', text):
    if not sec.startswith('## '): continue
    title = sec.splitlines()[0][3:]
    base = next((v for k, v in NAMES.items() if title.startswith(k)), None)
    rows = [l for l in sec.splitlines() if re.match(r'^\| [a-z]', l)]
    if base: groups.setdefault(base, []).extend((title, r) for r in rows)
for base, rows in groups.items():
    if not rows: continue
    n = (len(rows) + MAX - 1) // MAX
    for k in range(n):
        size = (len(rows) + n - 1) // n
        part = rows[k*size:(k+1)*size]
        name = base if n == 1 else f'{base}-{k+1}'
        pf = f'{RUN}/inventory/parts/{slug}-{name}.md'
        with open(pf, 'w') as f:
            f.write(f'# Candidates for {name} ({slug})\n\n| Kind | Candidate | Seeds found | Path |\n|---|---|---|---|\n')
            last = None
            for title, r in part:
                if title != last: f.write(f'| — | **{title}** | | |\n'); last = title
                f.write(r + '\n')
        rep = {'{{SLUG}}': slug, '{{ONE_LINE_DESCRIPTION}}': DESC[slug], '{{INTERFACE}}': name,
               '{{SECTION}}': 'Candidates', '{{CANDIDATES_FILE}}': pf, '{{SRC}}': SRC, '{{SKILL}}': SKILL,
               '{{FOLDER}}': f'{REPO}/context/04-workflow-context/{slug}'}
        t = re.sub(r'<!--.*?-->', '', body, flags=re.S)
        for a, b in rep.items(): t = t.replace(a, b)
        assert not re.findall(r'\{\{\w+\}\}', t), re.findall(r'\{\{\w+\}\}', t)
        t = t.replace('the candidates listed under the heading "Candidates" in', 'every candidate row in')
        out = f'{RUN}/prompts/reader-{slug}-{name}.md'
        open(out, 'w').write(f'# Interface reader prompt: {slug}, {name}\n\n' + t)
        print(f'{len(part):3d} {out}')
