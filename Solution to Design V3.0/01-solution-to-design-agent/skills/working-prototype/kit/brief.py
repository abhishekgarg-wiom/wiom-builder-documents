"""brief.py: the designer's brief shown at Review 1 (Solution to Design V3.1).

One file per app, `<app>/prototype/data/brief.json`, written from the workflow's Review brief (parts 1 to 7) and,
when the run started from it, CONCEPT.md. The working prototype shows it as "Before you review" (its notes and the
Today tab of its flow chart); the review canvas shows it on its "Before you review" board. One file, two pages.

{
  "problem":   "What goes wrong today, for the customer and for Wiom, with the numbers the PRD gives",
  "objective": {"measure": "the number that shows success", "today": "its value today", "target": "where it should go, by when"},
  "customer":  "Who they are: situation, language, device, what they know or worry about",
  "jobs": {"functional": "When ..., I want ..., so I can ...",
           "emotional":  "When ..., I want to feel ..., so I ...",
           "social":     "When ..., I want others to see me as ..., so ..."},
  "solution":  "The new journey in words, at most 150 words",
  "helps":     ["How it helps one job or the measure, one line each"],
  "today_flow": {"caption": "optional",
                 "steps": [{"l": "what happens", "who": "Customer", "pain": "where it breaks (optional, at least one step has it)"}],
                 "end": "how today's journey ends",
                 "branches": [{"at": 1, "if": "when this goes wrong", "l": "what happens then"}]},
  "today_screens": [{"capture": "<baseline screen id>", "name": "caption"}]          (optional, prototype only)
}

Required at Review 1 (both pages) and on any page that carries it. Plain words: no internal codes, no em dash.
"""
import re

CODE_RX = re.compile(r'\b(HF|CC|DD|PRD|SW|SB|PT|SOL)-\d+|\bS-\d+\b')
JOBS = ('functional', 'emotional', 'social')


def check_brief(b, where='brief.json'):
    """Returns a list of problems (empty = PASS)."""
    if not isinstance(b, dict) or not b:
        return [f'{where}: missing. Review 1 needs the designer\'s brief: problem, objective, customer, three jobs, '
                'the solution in words, how it helps, and today\'s flow']
    errs = []
    for k in ('problem', 'customer', 'solution'):
        if not str(b.get(k, '')).strip():
            errs.append(f'{where}: "{k}" is empty')
    o = b.get('objective') or {}
    for k in ('measure', 'today'):
        if not str(o.get(k, '')).strip():
            errs.append(f'{where}: objective "{k}" is empty (write "Not measured." when no number exists)')
    j = b.get('jobs') or {}
    for k in JOBS:
        t = str(j.get(k, '')).strip()
        if not t:
            errs.append(f'{where}: the {k} job is missing (all three: functional, emotional, social)')
        elif not t.lower().startswith('when '):
            errs.append(f'{where}: the {k} job should read "When ..., I want ..., so ..."')
    if not [h for h in b.get('helps', []) if str(h).strip()]:
        errs.append(f'{where}: "helps" needs at least one line (against a job or the measure)')
    if len(str(b.get('solution', '')).split()) > 150:
        errs.append(f'{where}: the solution in words is over 150 words')
    tf = b.get('today_flow') or {}
    st = tf.get('steps', [])
    if len(st) < 3:
        errs.append(f'{where}: today_flow needs 3 or more steps (today\'s journey as lived)')
    if st and not any(str(s.get('pain', '')).strip() for s in st):
        errs.append(f'{where}: today_flow marks no step with "pain" (where today\'s journey breaks)')
    for i, s in enumerate(st):
        if not str(s.get('l', '')).strip():
            errs.append(f'{where}: today_flow step {i + 1} has no text')
    if st and not str(tf.get('end', '')).strip():
        errs.append(f'{where}: today_flow "end" is empty (how today\'s journey ends)')
    for br in tf.get('branches', []):
        if not isinstance(br.get('at'), int) or not 0 <= br['at'] < len(st) or not br.get('if') or not br.get('l'):
            errs.append(f'{where}: a today_flow branch needs "at" (a step number from 0), "if" and "l"')
    for t in texts(b):
        if CODE_RX.search(t):
            errs.append(f'{where}: internal code where a person reads it: {t[:60]!r}')
        if '—' in t:
            errs.append(f'{where}: em dash in {t[:60]!r}')
    return errs


def texts(node, key=None):
    if key in ('capture', 'at'):
        return
    if isinstance(node, str):
        yield node
    elif isinstance(node, list):
        for x in node:
            yield from texts(x)
    elif isinstance(node, dict):
        for k, v in node.items():
            yield from texts(v, k)
