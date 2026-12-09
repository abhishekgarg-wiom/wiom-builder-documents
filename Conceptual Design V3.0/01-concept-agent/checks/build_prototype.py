#!/usr/bin/env python3
"""Build a simple click-through prototype from prototype.json.

Plain words: a phone you tap through, for 1 or 2 flows, for stakeholders to feel the
concept. Rough draft screens; Solution to Design makes the real prototype later.

    python3 build_prototype.py <run>/prototype.json [out.html]
"""
import base64, html, io, json, os, sys

try:
    from PIL import Image
except Exception:
    Image = None


def e(x):
    return html.escape(str(x if x is not None else ""))


def data(path):
    raw = open(path, "rb").read()
    if Image is None:
        return "data:image/png;base64," + base64.b64encode(raw).decode(), (1, 2)
    im = Image.open(io.BytesIO(raw)).convert("RGB")
    w, h = im.size
    buf = io.BytesIO()
    im.resize((360, round(h * 360 / w))).save(buf, "WEBP", quality=78)
    return "data:image/webp;base64," + base64.b64encode(buf.getvalue()).decode(), (w, h)


def check(p, base):
    errs = []
    flows = p.get("flows") or []
    if not 1 <= len(flows) <= 2:
        errs.append("prototype: 1 or 2 flows")
    for f in flows:
        if len(str(f.get("name", "")).split()) > 6 or not f.get("name"):
            errs.append(f"flow '{f.get('name')}': name of 1 to 6 words")
        st = f.get("steps") or []
        if len(st) < 2:
            errs.append(f"flow '{f.get('name')}': at least 2 steps")
        for i, s in enumerate(st, 1):
            if not os.path.exists(os.path.join(base, str(s.get("img", "")))):
                errs.append(f"flow '{f.get('name')}' step {i}: image {s.get('img')} not found")
            if i < len(st) and not s.get("tap"):
                errs.append(f"flow '{f.get('name')}' step {i}: needs a tap box to the next step")
    return errs


def build(p, base):
    flows = []
    for f in p["flows"]:
        steps = []
        for s in f["steps"]:
            src, (w, h) = data(os.path.join(base, s["img"]))
            t = s.get("tap")
            tap = [t[0] / w, t[1] / h, (t[2] - t[0]) / w, (t[3] - t[1]) / h] if t else None
            steps.append({"src": src, "ar": h / w, "cap": s.get("caption", ""), "tap": tap})
        flows.append({"name": f["name"], "concept": f.get("concept", ""), "steps": steps})
    title = p.get("title", "Concept prototype")
    return f'''<!DOCTYPE html><html lang="en"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1"><title>{e(title)}</title>
<style>body{{margin:0;background:#fff;color:#161021;font:15px/1.5 system-ui,-apple-system,"Noto Sans",sans-serif}}.w{{max-width:760px;margin:auto;padding:24px 16px;display:grid;grid-template-columns:340px 1fr;gap:28px}}@media(max-width:700px){{.w{{grid-template-columns:1fr}}}}
h1{{font-size:22px;margin:0 0 4px}}.tag{{display:inline-block;background:#FFF2BF;color:#B85C00;font-weight:800;font-size:11px;letter-spacing:.08em;padding:3px 7px;border-radius:4px}}
.phone{{position:relative;width:320px;border:8px solid #1d1726;border-radius:30px;overflow:hidden;box-shadow:0 8px 24px rgba(22,16,33,.18)}}.phone img{{display:block;width:100%}}
.hot{{position:absolute;border:2px solid rgba(217,0,141,.0);border-radius:8px;cursor:pointer;animation:p 1.6s infinite}}@keyframes p{{50%{{border-color:rgba(217,0,141,.85);background:rgba(217,0,141,.08)}}}}
.flows button,.nav button{{font:inherit;border:1px solid #D7D3E0;background:#fff;border-radius:999px;padding:8px 14px;margin:0 6px 8px 0;cursor:pointer}}.flows button[aria-pressed=true]{{background:#161021;color:#fff;border-color:#161021}}
.cap{{font-size:17px;font-weight:700;margin:14px 0 4px}}.mute{{color:#5C5570}}</style></head><body><div class="w">
<div><div class="phone" id="ph"><img id="im" alt=""><div class="hot" id="hot" hidden></div></div></div>
<div><span class="tag">ROUGH DRAFT</span><h1>{e(title)}</h1><p class="mute">Tap the pulsing spot, or use Next. Rough screens to agree the idea; Solution to Design draws the real ones.</p>
<div class="flows" id="fl"></div><p class="cap" id="cap"></p><p class="mute" id="pos"></p><div class="nav"><button id="back">Back</button><button id="next">Next</button></div></div></div>
<script>const F={json.dumps(flows)};let f=0,s=0;
const fl=document.getElementById('fl');F.forEach((x,i)=>{{const b=document.createElement('button');b.textContent=(x.concept?'Concept '+x.concept+': ':'')+x.name;b.onclick=()=>{{f=i;s=0;show()}};fl.append(b)}});
function show(){{const st=F[f].steps[s];document.getElementById('im').src=st.src;document.getElementById('cap').textContent=st.cap;document.getElementById('pos').textContent='Step '+(s+1)+' of '+F[f].steps.length;
[...fl.children].forEach((b,i)=>b.setAttribute('aria-pressed',i===f));const h=document.getElementById('hot');if(st.tap&&s<F[f].steps.length-1){{h.hidden=false;h.style.left=st.tap[0]*100+'%';h.style.top=st.tap[1]*100+'%';h.style.width=st.tap[2]*100+'%';h.style.height=st.tap[3]*100+'%'}}else h.hidden=true}}
document.getElementById('hot').onclick=()=>{{s=Math.min(s+1,F[f].steps.length-1);show()}};document.getElementById('next').onclick=()=>{{s=Math.min(s+1,F[f].steps.length-1);show()}};document.getElementById('back').onclick=()=>{{s=Math.max(s-1,0);show()}};show();
</script></body></html>'''


if __name__ == "__main__":
    if len(sys.argv) < 2:
        print(__doc__); sys.exit(2)
    p = json.load(open(sys.argv[1], encoding="utf-8"))
    base = os.path.dirname(os.path.abspath(sys.argv[1]))
    errs = check(p, base)
    if errs:
        for x in errs:
            print("FAIL:", x)
        sys.exit(1)
    out = sys.argv[2] if len(sys.argv) > 2 else os.path.join(base, "PROTOTYPE.html")
    open(out, "w", encoding="utf-8").write(build(p, base))
    print("wrote", out)
