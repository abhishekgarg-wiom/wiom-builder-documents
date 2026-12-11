"""decisions.py: the interactive boards of the review canvas (Solution to Design V3.0, S4f and F9).

decision_board(): one decision next to the screens it affects. The question, an A/B/C pill per option (the suggested
one marked), the four rows (effect on the goal, customer effort, risk, team effort) with the shown option's column
highlighted, the "Why" line, "Something new" and a note box. Tapping a pill picks it and swaps the phone to that
option's screen.

reply_board(): "Your reply". Every decision with its pills, "Take the suggestion for the rest", other notes, the
answer, and "Copy my reply". The text it makes has the same shape as the working prototype's Copy my reply
(skills/working-prototype/kit/feedback.js replyText), so gate intake reads either.

Each artboard keeps its own state; a card also saves its pick in the viewer's browser (localStorage, when the canvas
allows it) and the reply board reads it on open and on "Read my picks from the cards". The reply board has its own
pills, so it works alone. Nothing is sent anywhere: the reviewer pastes the reply in the chat with the agent.
"""
import html as _h
import json
from board import esc_links

FONT = "font-family:'Noto Sans','Noto Sans Devanagari',sans-serif"
ROWS = [("goal", "Effect on the goal"), ("effort", "Customer effort"), ("risk", "Risk"), ("team", "Team effort")]
L = lambda k: str(k).upper()


def _page(title, w, h, body, script, lang="hi"):
    return f'''<!doctype html>
<html lang="{lang}">
<head>
<meta charset="utf-8">
<title>{_h.escape(title)}</title>
<script src="./support.js"></script>
</head>
<body>
<x-dc>
<helmet>
<link rel="stylesheet" href="https://fonts.googleapis.com/css2?family=Noto+Sans:wght@300;400;500;600;700&amp;family=Noto+Sans+Devanagari:wght@300;400;500;600;700&amp;display=swap">
<link rel="stylesheet" href="https://fonts.googleapis.com/css2?family=Material+Symbols+Rounded:opsz,wght,FILL,GRAD@20..48,400,0..1,0&amp;display=block">
<style>
body{{margin:0}}
:root{{color-scheme:only light}}html,body{{background:#FFFFFF;color:#161021}}
textarea,input,select,button{{color-scheme:only light;background-color:#FFFFFF;color:#161021}}
:root{{color-scheme:light}}
</style>
</helmet>
<div style="position: relative; width: {w}px; height: {h}px; background: #FFFFFF; overflow: hidden; color: #161021; {FONT}">
{body}
</div>
</x-dc>
<script type="text/x-dc" data-dc-script data-props='{{"$preview":{{"width":{w},"height":{h}}}}}'>
{script}
</script>
</body>
</html>
'''


def _js(o):
    return json.dumps(o, ensure_ascii=False).replace("</", "<\\/")


PILL = ("display:inline-block;border-radius:20px;padding:8px 16px;margin:0 8px 8px 0;font-size:15px;line-height:20px;"
        "font-weight:600;cursor:pointer;text-decoration:none;border:2px solid #D7D3E0")


def decision_board(d, store, case_title, phones, n, nav=()):
    """d: {id, q, sug, why, opts: [{k, t, goal, effort, risk, team}]}; phones: {k: phone-frame HTML};
    n: its number in the reply. Returns (html, w, h)."""
    w, h = 1420, 1060
    opts = [{"k": o["k"], "L": L(o["k"]), "t": o["t"], **{r: o.get(r, "Not measured.") for r, _ in ROWS}} for o in d["opts"]]
    nv = " · ".join(f'<a href="{_h.escape(hr, quote=True)}" style="color:#B0007A;text-decoration:none;font-weight:600">{t}</a>' for t, hr in nav)
    rows = "".join(
        f'<div style="display:flex;gap:8px;margin-top:6px"><div style="width:150px;flex:none;font-size:13px;line-height:18px;'
        f'font-weight:700;color:#3E3750">{lab}</div>'
        f'<sc-for list="{{{{ opts }}}}" as="o" hint-placeholder-count="2"><div style="{{{{ o.cell }}}}">{{{{ o.{key} }}}}</div></sc-for></div>'
        for key, lab in ROWS)
    variants = "".join(
        f'<sc-if value="{{{{ show.{o["k"]} }}}}" hint-placeholder-val="{{{{ {"true" if o["k"] == d["sug"] else "false"} }}}}">{phones.get(o["k"], "")}</sc-if>'
        for o in d["opts"])
    body = f'''<div style="position:absolute;left:64px;top:56px;width:720px">
<div style="font-size:15px;line-height:22px">{nv}</div>
<div style="margin-top:14px"><span style="display:inline-block;background:#161021;color:#FAF9FC;border-radius:6px;padding:0 8px;font-size:13px;line-height:22px;font-weight:600">Choice {n}</span> <span style="font-size:13px;color:#3E3750">for: {_h.escape(case_title)}</span></div>
<div style="font-size:28px;line-height:36px;font-weight:700;margin-top:10px">{_h.escape(d["q"])}</div>
<div style="font-size:14px;line-height:20px;color:#3E3750;margin-top:6px">Press <b>Play</b> on this board, then tap an option: the phone shows its screen. Compare them on the four rows, not on the look. Or give your input in the prototype (link above).</div>
<div style="margin-top:16px"><sc-for list="{{{{ opts }}}}" as="o" hint-placeholder-count="2"><a href="#" onClick="{{{{ o.pick }}}}" style="{{{{ o.pill }}}}">{{{{ o.label }}}}</a></sc-for></div>
<div style="margin-top:10px;display:flex;gap:8px"><div style="width:150px;flex:none"></div><sc-for list="{{{{ opts }}}}" as="o" hint-placeholder-count="2"><div style="{{{{ o.head }}}}">{{{{ o.L }}}}. {{{{ o.t }}}}</div></sc-for></div>
{rows}
<div style="margin-top:16px;font-size:15px;line-height:22px"><b>Why {L(d["sug"])} is suggested:</b> {esc_links(d.get("why", ""))}</div>
<div style="margin-top:16px;font-size:14px;line-height:20px;font-weight:700">{{{{ status }}}}</div>
<label style="display:block;margin-top:14px;font-size:13px;font-weight:700" for="idea">Something new (your own option, optional)</label>
<textarea id="idea" rows="2" value="{{{{ idea }}}}" onChange="{{{{ setIdea }}}}" style="width:100%;box-sizing:border-box;border:1px solid #D7D3E0;border-radius:10px;padding:8px;font:inherit;font-size:14px"></textarea>
<label style="display:block;margin-top:10px;font-size:13px;font-weight:700" for="note">Your note on this choice (optional)</label>
<textarea id="note" rows="2" value="{{{{ note }}}}" onChange="{{{{ setNote }}}}" style="width:100%;box-sizing:border-box;border:1px solid #D7D3E0;border-radius:10px;padding:8px;font:inherit;font-size:14px"></textarea>
<div style="font-size:12px;line-height:16px;color:#5C5570;margin-top:6px">Your pick and notes go into "Your reply" on the Overview page. Nothing is sent from here.</div>
</div>
<div style="position:absolute;left:880px;top:120px;width:380px;height:820px">{variants}</div>'''
    data = {"id": d["id"], "sug": d["sug"], "opts": opts, "store": store}
    script = f'''class Component extends DCLogic {{
  constructor(p) {{ super(p); this.state = {{ picked: null, idea: '', note: '' }}; }}
  componentDidMount() {{ try {{ const s = JSON.parse(localStorage.getItem(D.store) || '{{}}'); const r = (s.cards || {{}})[D.id]; if (r) this.setState(r); }} catch (e) {{}} }}
  save(next) {{ const st = Object.assign({{}}, this.state, next); this.setState(next);
    try {{ const s = JSON.parse(localStorage.getItem(D.store) || '{{}}'); s.cards = s.cards || {{}}; s.cards[D.id] = {{ picked: st.picked, idea: st.idea, note: st.note }}; localStorage.setItem(D.store, JSON.stringify(s)); }} catch (e) {{}} }}
  renderVals() {{
    const shown = this.state.picked || D.sug; const show = {{}};
    D.opts.forEach((o) => {{ show[o.k] = o.k === shown; }});
    const opts = D.opts.map((o) => {{ const on = o.k === shown, mine = o.k === this.state.picked;
      return Object.assign({{}}, o, {{
        label: o.L + '. ' + o.t + (o.k === D.sug ? '  (suggested)' : '') + (mine ? '  ✓' : ''),
        pill: '{PILL};' + (mine ? 'background:#D9008D;color:#FFFFFF;border-color:#D9008D' : on ? 'background:#FFE5F6;color:#B0007A;border-color:#D9008D' : 'background:#FFFFFF;color:#161021'),
        head: 'flex:1;font-size:13px;line-height:18px;font-weight:700;padding:6px 8px;border-radius:8px;' + (on ? 'background:#FFE5F6' : 'background:#F7F5FA'),
        cell: 'flex:1;font-size:13px;line-height:18px;padding:6px 8px;border-radius:8px;' + (on ? 'background:#FFF3FA' : 'background:#FAF9FC'),
        pick: (e) => {{ if (e && e.preventDefault) e.preventDefault(); this.save({{ picked: o.k }}); }} }}); }});
    const p = D.opts.find((o) => o.k === this.state.picked);
    return {{ opts, show, idea: this.state.idea, note: this.state.note,
      status: p ? 'Your pick: ' + p.L + ', ' + p.t : 'Not picked yet (the phone shows the suggested option)',
      setIdea: (e) => this.save({{ idea: e.target.value }}), setNote: (e) => this.save({{ note: e.target.value }}) }};
  }}
}}
const D = {_js(data)};'''
    return _page(f"Choice {n}: {d['q']}", w, h, body, script), w, h


def reply_board(decisions, store, stage, title, nav=()):
    """decisions: [{id, q, sug, opts, case}] in reply order. Returns (html, w, h)."""
    w = 1500
    h = 760 + 150 * len(decisions)
    ds = [{"id": d["id"], "q": d["q"], "sug": d["sug"], "case": d.get("case", ""),
           "opts": [{"k": o["k"], "L": L(o["k"]), "t": o["t"]} for o in d["opts"]]} for d in decisions]
    nv = " · ".join(f'<a href="{_h.escape(hr, quote=True)}" style="color:#B0007A;text-decoration:none;font-weight:600">{t}</a>' for t, hr in nav)
    btn = ("display:inline-block;border-radius:22px;padding:10px 18px;margin:0 8px 8px 0;font-size:15px;line-height:20px;"
           "font-weight:600;text-decoration:none;cursor:pointer")
    body = f'''<div style="position:absolute;left:64px;top:56px;width:{w - 128}px">
<div style="font-size:15px;line-height:22px">{nv}</div>
<div style="font-size:32px;line-height:40px;font-weight:700;margin-top:12px">Your reply</div>
<div style="font-size:16px;line-height:24px;color:#3E3750;margin-top:6px"><b>Easiest: give your input in the prototype</b> (link at the top right). To answer here instead, press <b>Play</b> on this board first (on the canvas, boards only take clicks and typing in Play). Pick an option for each choice (or "Something new"), add any notes, choose your answer, then <b>Copy my reply</b> and paste it in the chat with the agent. Notes on a screen: leave a comment on the canvas, the agent reads them too.</div>
<div style="margin-top:14px"><a href="#" onClick="{{{{ load }}}}" style="{btn};background:#F1EDF7;color:#161021">Read my picks from the cards</a><a href="#" onClick="{{{{ acceptRest }}}}" style="{btn};background:#F1EDF7;color:#161021">{{{{ restLabel }}}}</a></div>
<div style="display:flex;flex-wrap:wrap;gap:16px;margin-top:8px">
<div style="flex:1 1 760px;min-width:0">
<sc-for list="{{{{ ds }}}}" as="d" hint-placeholder-count="2">
<div style="border:1px solid #E8E4F0;border-radius:16px;padding:14px 16px;margin-bottom:12px">
<div style="font-size:16px;line-height:22px;font-weight:700">{{{{ d.n }}}}. {{{{ d.q }}}}</div>
<div style="font-size:12px;line-height:16px;color:#5C5570">{{{{ d.case }}}}</div>
<div style="margin-top:8px"><sc-for list="{{{{ d.pills }}}}" as="o" hint-placeholder-count="3"><a href="#" onClick="{{{{ o.pick }}}}" style="{{{{ o.style }}}}">{{{{ o.label }}}}</a></sc-for></div>
<sc-if value="{{{{ d.isNew }}}}" hint-placeholder-val="{{{{ false }}}}"><textarea rows="2" value="{{{{ d.idea }}}}" onChange="{{{{ d.setIdea }}}}" aria-label="Something new" style="width:100%;box-sizing:border-box;border:1px solid #D7D3E0;border-radius:10px;padding:8px;font:inherit;font-size:14px"></textarea></sc-if>
</div>
</sc-for>
<label style="display:block;font-size:14px;font-weight:700;margin-top:8px" for="other">Other notes (optional)</label>
<textarea id="other" rows="3" value="{{{{ general }}}}" onChange="{{{{ setGeneral }}}}" style="width:100%;box-sizing:border-box;border:1px solid #D7D3E0;border-radius:10px;padding:8px;font:inherit;font-size:14px"></textarea>
<div style="font-size:14px;font-weight:700;margin-top:12px">Your answer</div>
<div style="margin-top:6px"><sc-for list="{{{{ answers }}}}" as="a" hint-placeholder-count="3"><a href="#" onClick="{{{{ a.pick }}}}" style="{{{{ a.style }}}}">{{{{ a.label }}}}</a></sc-for></div>
</div>
<div style="flex:1 1 480px;min-width:0">
<div style="font-size:16px;font-weight:700">What you will send</div>
<textarea readonly rows="22" value="{{{{ text }}}}" aria-label="Your reply text" style="width:100%;box-sizing:border-box;border:1px solid #D7D3E0;border-radius:12px;padding:10px;font-family:ui-monospace,Menlo,monospace;font-size:12px;line-height:18px;background:#F7F5FA;margin-top:6px"></textarea>
<a href="#" onClick="{{{{ copy }}}}" style="{btn};background:#D9008D;color:#FFFFFF;margin-top:10px">Copy my reply</a>
<div style="font-size:13px;line-height:18px;color:#3E3750">{{{{ copied }}}}</div>
</div>
</div>
</div>'''
    data = {"ds": ds, "store": store, "stage": stage, "title": title}
    script = f'''class Component extends DCLogic {{
  constructor(p) {{ super(p); this.state = {{ picks: {{}}, bysug: {{}}, idea: {{}}, cardNotes: {{}}, general: '', answer: '', copied: '' }}; }}
  componentDidMount() {{ this.read(); }}
  read() {{ try {{ const s = JSON.parse(localStorage.getItem(R.store) || '{{}}'); const c = s.cards || {{}};
      const picks = Object.assign({{}}, this.state.picks), idea = Object.assign({{}}, this.state.idea), cardNotes = {{}};
      R.ds.forEach((d) => {{ const r = c[d.id]; if (!r) return; if (r.picked && !picks[d.id]) picks[d.id] = r.picked;
        if (r.idea && String(r.idea).trim()) {{ idea[d.id] = r.idea; if (!picks[d.id]) picks[d.id] = 'new'; }}
        if (r.note && String(r.note).trim()) cardNotes[d.id] = r.note; }});
      this.setState({{ picks, idea, cardNotes }}); }} catch (e) {{}} }}
  text() {{ const S = this.state, out = [R.stage + ' reply: ' + R.title, 'From the screen canvas, ' + new Date().toISOString().slice(0, 10)];
    if (R.ds.length) {{ out.push('', 'Choices'); R.ds.forEach((d, i) => {{ const p = S.picks[d.id], o = d.opts.find((x) => x.k === p);
      out.push((i + 1) + '. ' + d.q);
      if (p === 'new' && String(S.idea[d.id] || '').trim()) out.push('   Something new: ' + String(S.idea[d.id]).trim());
      else if (o) out.push('   Pick: ' + o.L + ', ' + o.t + (S.bysug[d.id] ? ' (the suggestion)' : ''));
      else out.push('   Not picked yet'); }}); }}
    const ns = R.ds.filter((d) => String(S.cardNotes[d.id] || '').trim());
    if (ns.length) {{ out.push('', 'Notes on screens'); ns.forEach((d) => out.push('- ' + (d.case || 'A screen') + ', choice: ' + d.q + ': ' + String(S.cardNotes[d.id]).trim())); }}
    if (String(S.general || '').trim()) out.push('', 'Other notes', String(S.general).trim());
    const changed = Object.values(S.picks).some((v) => v === 'new') || Object.keys(S.cardNotes).length || String(S.general || '').trim();
    const a = S.answer === 'lock' && changed ? 'change' : S.answer;
    out.push('', a === 'lock' ? 'Answer: Lock it.' : a === 'change' ? 'Answer: Change: make the picks and notes above, then send me the page again.' : 'Answer: not given yet.');
    return out.join('\\n'); }}
  renderVals() {{ const S = this.state, stop = (e) => {{ if (e && e.preventDefault) e.preventDefault(); }};
    const pill = (on) => '{btn};padding:6px 14px;border:2px solid ' + (on ? '#D9008D;background:#D9008D;color:#FFFFFF' : '#D7D3E0;background:#FFFFFF;color:#161021');
    const ds = R.ds.map((d, i) => Object.assign({{}}, d, {{ n: i + 1, isNew: S.picks[d.id] === 'new', idea: S.idea[d.id] || '',
      setIdea: (e) => this.setState({{ idea: Object.assign({{}}, S.idea, {{ [d.id]: e.target.value }}) }}),
      pills: d.opts.map((o) => ({{ label: o.L + '. ' + o.t + (o.k === d.sug ? '  (suggested)' : ''), style: pill(S.picks[d.id] === o.k),
        pick: (e) => {{ stop(e); this.setState({{ picks: Object.assign({{}}, S.picks, {{ [d.id]: o.k }}), bysug: Object.assign({{}}, S.bysug, {{ [d.id]: false }}) }}); }} }}))
        .concat([{{ label: 'Something new', style: pill(S.picks[d.id] === 'new'), pick: (e) => {{ stop(e); this.setState({{ picks: Object.assign({{}}, S.picks, {{ [d.id]: 'new' }}) }}); }} }}]) }}));
    const rest = R.ds.filter((d) => !S.picks[d.id]);
    const answers = [['lock', 'Lock it'], ['change', 'Change'], ['', 'Not yet']].map(([k, l]) => ({{ label: l, style: pill(S.answer === k),
      pick: (e) => {{ stop(e); this.setState({{ answer: k }}); }} }}));
    const text = this.text();
    return {{ ds, answers, text, general: S.general, copied: S.copied,
      restLabel: rest.length ? 'Take the suggestion for the ' + rest.length + ' I have not picked' : 'Every choice is picked',
      setGeneral: (e) => this.setState({{ general: e.target.value }}),
      load: (e) => {{ stop(e); this.read(); }},
      acceptRest: (e) => {{ stop(e); const picks = Object.assign({{}}, S.picks), bysug = Object.assign({{}}, S.bysug);
        rest.forEach((d) => {{ picks[d.id] = d.sug; bysug[d.id] = true; }}); this.setState({{ picks, bysug }}); }},
      copy: (e) => {{ stop(e); const done = (m) => this.setState({{ copied: m }});
        try {{ navigator.clipboard.writeText(text).then(() => done('Copied: paste it in the chat with the agent.'), () => done('Select the text above and copy it.')); }}
        catch (x) {{ done('Select the text above and copy it.'); }} }} }}; }}
}}
const R = {_js(data)};'''
    return _page("Your reply", w, h, body, script), w, h
