"""parts.py: phone-screen parts for the review canvas (Solution to Design V3.0, F9).

Each function returns literal HTML for a part of one 360x800 phone screen, drawn in the Wiom design system's look
(tokens below; icons are Material Symbols Rounded by name). A run writes its own screens.py that composes these
parts into its screens, rebuilt from the shipped screens in <app>/baseline/ (the screenshot repo) with copy's
final words. Same function + same arguments = identical markup. Nothing here is product data.

Review marks (not part of the design): hl() frames a part that is new or changed against today's app,
new_screen() frames a whole new screen, tagel() is the small orange tag they carry. Every board explains them
in its legend line (board.py).
"""
FONT = "font-family:'Noto Sans','Noto Sans Devanagari',sans-serif"
INK = "#161021"; SUB = "#5C5570"; PINK = "#D9008D"; BG = "#FAF9FC"
INFO_BG = "#F1E5FF"; INFO = "#6D17CE"; WARN_BG = "#FFE9A1"; WARN_TX = "#372902"
CRIT_BG = "#FFE5E7"; CRIT = "#D92130"; POS_BG = "#E1FAED"; POS = "#008043"
GREY_CARD = "#F1EDF7"; STROKE = "#D7D3E0"; STROKE_DEF = "#E8E4F0"
HL = "#E8590C"   # review highlight: new or changed against today's app (not part of the design)
HLCSS = f"outline:2px dashed {HL};outline-offset:4px;position:relative"
MARK = "बदला जा रहा है"   # example default for badge(); pass your own text

# ---- per-screen records, read by build.py after each screen function returns (take()).
# Changes: every hl(), new_screen(), new notif() and new chat bubble registers one numbered change; its tag shows
# "NEW 1", "CHANGED 2"... and build.py lists them under the screen as "What changed". Describe each by slot=
# (a SCREEN_HIERARCHY.md slot id; build.py takes its intent from there) or, only where no slot exists, what=.
# Lint: copy-length limits (heading <= 6 words, supporting line <= 12 words, card rows <= 2) on new words;
# today's shipped words are exempt (shipped=True).
LIMITS = {"heading": 6, "line": 12, "rows": 2}
_CHG, _LINT = [], []


def take():
    """(changes, lint findings) recorded since the last take(); build.py calls it around each screen."""
    global _CHG, _LINT
    c, l = _CHG, _LINT
    _CHG, _LINT = [], []
    return c, l


def _reg(kind, slot=None, what=None):
    _CHG.append({"kind": kind, "slot": slot, "what": what})
    return f"{kind} {len(_CHG)}"


def _words(t):
    import re as _re
    return len(_re.sub(r"<[^>]+>", " ", str(t)).split())


def lint(text, kind="line", shipped=False):
    """Record a copy-length finding when new words are over the limit. Returns the text unchanged."""
    if not shipped and kind in LIMITS and _words(text) > LIMITS[kind]:
        _LINT.append(f"{kind} has {_words(text)} words (limit {LIMITS[kind]}): {text}")
    return text


def ic(name, size=24, color="#352D42", fill=1, extra=""):
    return (f'<span style="font-family:\'Material Symbols Rounded\';font-size:{size}px;line-height:{size}px;'
            f'width:{size}px;height:{size}px;display:inline-block;overflow:hidden;color:{color};'
            f'font-variation-settings:\'FILL\' {fill};{extra}">{name}</span>')


def ab(x, y, w, h, inner, style=""):
    hs = f"height:{h}px;" if h is not None else ""
    return f'<div style="position:absolute;left:{x}px;top:{y}px;width:{w}px;{hs}{style}">{inner}</div>'


def tagel(label="NEW", top=-11, right=6):
    return (f'<span style="position:absolute;top:{top}px;right:{right}px;background:{HL};color:#FFFFFF;border-radius:6px;'
            f'padding:0 6px;font-family:\'Noto Sans\',sans-serif;font-size:10px;line-height:16px;font-weight:700;'
            f'letter-spacing:0.4px;white-space:nowrap;z-index:5">{label}</span>')


def hl(x, y, w, h, label="NEW", r=12, slot=None, what=None, text=None, shipped=False):
    """Dashed orange frame over a part that is new or changed from today's app, tagged "NEW <n>" / "CHANGED <n>".
    label: NEW or CHANGED (a ": reason" after it goes into the note). slot/what: see take(). text: the new words in
    the part, linted as a supporting line."""
    kind, _, why = label.partition(":")
    kind = kind.strip().upper()
    if text is not None:
        lint(text, "line", shipped)
    tag = _reg(kind, slot, (what or "") + (f" ({why.strip().lower()})" if why.strip() else "") or None)
    return (f'<div style="position:absolute;left:{x-5}px;top:{y-5}px;width:{w+10}px;height:{h+10}px;box-sizing:border-box;'
            f'border:2px dashed {HL};border-radius:{r}px;pointer-events:none;z-index:4">{tagel(tag, -10, 8)}</div>')


def new_screen(label="NEW SCREEN", slot=None, what=None):
    """Frame a whole new screen. label may add " · replaces today's '<x>'"; it goes into the note."""
    tag = _reg("NEW SCREEN", slot, what or label.partition("·")[2].strip() or "a new screen")
    return (f'<div style="position:absolute;left:3px;top:3px;width:354px;height:794px;box-sizing:border-box;border:3px dashed {HL};'
            f'border-radius:14px;pointer-events:none;z-index:4">{tagel(tag, 120, 100)}</div>')


def statusbar(time="10:00", wifi=True, dark=False):
    c = "#FAF9FC" if dark else INK
    icons = ic("signal_cellular_alt", 16, c) + (ic("wifi", 16, c) if wifi else "") + ic("battery_full", 16, c)
    return (ab(16, 4, 80, 16, time, f"font-size:13px;line-height:16px;color:{c};font-weight:500")
            + ab(280, 4, 64, 16, icons, "display:flex;justify-content:flex-end;gap:2px"))


def gesture(dark=False):
    c = "#FAF9FC" if dark else INK
    return ab(126, 786, 108, 4, "", f"background:{c};border-radius:2px")


def topbar(title=None, back=True, lang=True, call=False):
    h = ""
    if back:
        h += ab(16, 40, 24, 24, ic("arrow_back", 24, INK))
    if title:
        h += ab(56, 38, 220, 28, title, f"font-size:18px;line-height:28px;font-weight:700;color:{INK};white-space:nowrap;overflow:hidden")
    if lang:
        h += ab(320, 40, 24, 24, ic("translate", 24, INK))
    if call:
        x = 280 if lang else 320
        h += ab(x, 40, 24, 24, ic("call", 24, INK))
    return h


def screen(inner, bg=BG):
    return (f'<div style="position:relative;width:360px;height:800px;overflow:hidden;background:{bg};{FONT};color:{INK}">'
            f'{inner}</div>')


def cta(y, text, kind="primary", w=328, x=16):
    if kind == "primary":
        st = f"background:{PINK};color:#FFFFFF;border:none"
    elif kind == "secondary":
        st = f"background:#FFE5F6;color:{PINK};border:none"
    else:
        st = f"background:#D7D3E0;color:#A7A1B2;border:none"
    return (f'<button style="position:absolute;left:{x}px;top:{y}px;width:{w}px;height:48px;border-radius:24px;{st};'
            f'font-family:inherit;font-size:16px;line-height:24px;font-weight:600;padding:0">{text}</button>')


def note(x, y, w, text, tone="neutral", size=14, icon=None):
    bgc, tc = {"neutral": (GREY_CARD, INK), "info": (INFO_BG, INK), "warning": (WARN_BG, WARN_TX),
               "critical": (CRIT_BG, INK), "positive": (POS_BG, INK)}[tone]
    ico = ""
    pad = 12
    if icon:
        icol = {"info": INFO, "warning": "#7A5D00", "critical": CRIT, "positive": POS, "neutral": "#5C5570"}[tone]
        ico = f'<div style="position:absolute;left:12px;top:12px">{ic(icon, 20, icol)}</div>'
        pad = 40
    return (f'<div style="position:absolute;left:{x}px;top:{y}px;width:{w}px;box-sizing:border-box;background:{bgc};'
            f'border-radius:12px;padding:10px 12px 10px {pad}px;font-size:{size}px;line-height:20px;color:{tc}">{ico}{text}</div>')


def badge(x, y, text=MARK, tone="info"):
    bgc, tc = {"info": (INFO_BG, INFO), "critical": (CRIT_BG, CRIT), "positive": (POS_BG, POS)}[tone]
    return (f'<div style="position:absolute;left:{x}px;top:{y}px;background:{bgc};color:{tc};border-radius:8px;'
            f'padding:2px 8px;font-size:12px;line-height:20px;font-weight:600;white-space:nowrap">{text}</div>')


def loader_overlay(label=None):
    ring = ('<div style="width:40px;height:40px;border-radius:20px;border:4px solid #FFE5F6;border-top-color:#D9008D;'
            'box-sizing:border-box"></div>')
    return (ab(0, 0, 360, 800, "", "background:rgba(22,16,33,0.45)")
            + ab(144, 364, 72, 72, ring, "background:#FAF9FC;border-radius:16px;display:flex;align-items:center;justify-content:center"))


def keyboard(y=470):
    def key(t, w=30, bg="#FFFFFF"):
        return (f'<span style="display:inline-block;width:{w}px;height:40px;line-height:40px;text-align:center;background:{bg};'
                f'border-radius:6px;font-size:18px;color:{INK};font-family:\'Noto Sans\',sans-serif">{t}</span>')
    rows = ["qwertyuiop", "asdfghjkl", "zxcvbnm"]
    h = ab(0, y, 360, 800 - y, "", "background:#EEF0F7")
    h += ab(12, y + 8, 336, 32, ic("apps", 22, "#352D42") + ic("mood", 22, "#352D42") + ic("content_paste", 22, "#352D42")
            + ic("settings", 22, "#352D42") + ic("mic", 22, "#352D42"),
            "display:flex;justify-content:space-between;align-items:center")
    yy = y + 50
    for i, r in enumerate(rows):
        inner = "".join(key(c) for c in r)
        if i == 2:
            inner = key(ic("arrow_upward", 18, INK), 42, "#D9DDF0") + inner + key(ic("backspace", 18, INK), 42, "#D9DDF0")
        h += ab(4, yy, 352, 40, inner, "display:flex;justify-content:center;gap:4px")
        yy += 50
    h += ab(4, yy, 352, 40, key("?123", 52, "#D9DDF0") + key(",", 30, "#D9DDF0") + key("", 150)
            + key(".", 30, "#D9DDF0") + key(ic("check", 20, INK), 60, "#B8C8F5"),
            "display:flex;justify-content:center;gap:4px")
    return h


def hero(icon, tone, y, size=112, mini=None, mini_tone=None):
    """Lg icon badge: circular subtle fill + glyph; optional small status disc at the lower right."""
    bgc, col = {"brand": ("#FFE5F6", PINK), "info": (INFO_BG, INFO), "positive": (POS_BG, POS),
                "critical": (CRIT_BG, CRIT), "warning": (WARN_BG, "#7A5D00")}[tone]
    g = int(size * 0.5)
    inner = (f'<div style="width:{size}px;height:{size}px;border-radius:{size//2}px;background:{bgc};display:flex;'
             f'align-items:center;justify-content:center;position:relative">{ic(icon, g, col)}')
    if mini:
        mb, mc = {"brand": (PINK, "#FFFFFF"), "info": (INFO, "#FFFFFF"), "positive": (POS, "#FFFFFF"),
                  "critical": (CRIT, "#FFFFFF")}[mini_tone or tone]
        m = int(size * 0.34)
        inner += (f'<div style="position:absolute;right:-2px;bottom:-2px;width:{m}px;height:{m}px;border-radius:{m//2}px;'
                  f'background:{mb};border:3px solid {BG};display:flex;align-items:center;justify-content:center">{ic(mini, int(m*0.58), mc)}</div>')
    inner += '</div>'
    return ab(0, y, 360, size, inner, "display:flex;justify-content:center")


def field(x, y, w, value, lead="lock", eye=True, border=STROKE, readonly=False, bold=True, caret=False):
    bgc = GREY_CARD if readonly else BG
    col = SUB if readonly else INK
    car = f'<span style="display:inline-block;width:2px;height:20px;background:{PINK};vertical-align:middle;margin-left:1px"></span>' if caret else ""
    h = (f'<div style="position:absolute;left:{x}px;top:{y}px;width:{w}px;height:52px;box-sizing:border-box;'
         f'border:1px solid {border};border-radius:12px;background:{bgc}">')
    h += f'<div style="position:absolute;left:14px;top:14px">{ic(lead, 22, "#898296")}</div>'
    h += (f'<div style="position:absolute;left:52px;top:13px;width:{w-100}px;font-size:16px;line-height:24px;'
          f'font-weight:{600 if bold else 400};color:{col};white-space:nowrap;overflow:hidden">{value}{car}</div>')
    if eye:
        h += f'<div style="position:absolute;right:14px;top:14px">{ic("visibility_off", 22, PINK)}</div>'
    return h + "</div>"


def line(x, y, w, text, color=SUB, size=14, weight=400, lh=20, align="left"):
    return ab(x, y, w, None, text, f"font-size:{size}px;line-height:{lh}px;color:{color};font-weight:{weight};text-align:{align}")


def headsup_banner(title, body):
    inner = (f'<div style="position:absolute;left:12px;top:12px;width:24px;height:24px;border-radius:12px;background:{PINK};'
             f'display:flex;align-items:center;justify-content:center">{ic("all_inclusive", 16, "#FFFFFF")}</div>'
             f'<div style="position:absolute;left:44px;top:10px;font-size:12px;line-height:16px;color:{SUB}">Wiom · अभी</div>'
             f'<div style="position:absolute;left:44px;top:28px;width:280px;font-size:14px;line-height:20px;font-weight:700;color:{INK}">{title}</div>'
             f'<div style="position:absolute;left:44px;top:50px;width:280px;font-size:14px;line-height:20px;color:{INK}">{body}</div>')
    return ab(8, 30, 344, 116, inner, "background:#FFFFFF;border-radius:20px;box-shadow:0 6px 20px rgba(22,16,33,0.25)")


def lockscreen(items, time="10:00", date="गुरु, 10 दिस.", wifi=True):
    h = statusbar(time, wifi, dark=True)
    h += line(0, 70, 360, time, "#FAF9FC", 64, 300, 72, "center")
    h += line(0, 146, 360, date, "#FAF9FC", 16, 400, 24, "center")
    h += ab(12, 200, 336, None, "".join(items))
    h += ab(160, 724, 40, 40, ic("lock", 24, "#FAF9FC"), "display:flex;align-items:center;justify-content:center")
    return screen(h + gesture(True), "linear-gradient(180deg,#3B2A4F 0%,#1E1828 100%)")


def notif(app, title, body, time="अभी", new=True, app_name="Wiom", slot=None):
    """One notification card for lockscreen(). app: "app" (the Wiom app's push) or "whatsapp"."""
    if app == "whatsapp":
        logo = (f'<div style="width:28px;height:28px;border-radius:14px;background:#25D366;display:flex;align-items:center;'
                f'justify-content:center">{ic("chat", 16, "#FFFFFF")}</div>')
        name = f"WhatsApp · {app_name}"
    else:
        logo = (f'<div style="width:28px;height:28px;border-radius:14px;background:{PINK};display:flex;align-items:center;'
                f'justify-content:center">{ic("all_inclusive", 18, "#FFFFFF")}</div>')
        name = app_name
    if new:
        lint(body, "line")
        tag = _reg("NEW", slot, f"{'WhatsApp message' if app == 'whatsapp' else 'push'}: {title}")
    mark = (f"outline:2px dashed {HL};outline-offset:3px", tagel(tag, -10, 14)) if new else ("", "")
    return (f'<div style="position:relative;background:#FFFFFF;border-radius:22px;padding:12px 14px 14px 52px;margin-bottom:14px;'
            f'box-sizing:border-box;width:336px;{mark[0]}">{mark[1]}'
            f'<div style="position:absolute;left:12px;top:12px">{logo}</div>'
            f'<div style="font-size:12px;line-height:16px;color:{SUB}">{name} · {time}</div>'
            f'<div style="font-size:14px;line-height:20px;font-weight:700;color:{INK};margin-top:2px">{title}</div>'
            f'<div style="font-size:14px;line-height:20px;color:{INK}">{body}</div></div>')


def chat(msgs=(), time="10:00", title="व्योम", subtitle="ऑनलाइन", pinned=None, reply_hint="यहाँ पूछें...."):
    """The app's chat screen. msgs: [(text, time, link or None, new)]; pinned: inner HTML of today's pinned card, or None."""
    h = statusbar(time)
    top = (f'<div style="position:absolute;left:12px;top:8px;width:40px;height:40px;border-radius:20px;border:1px solid {STROKE};'
           f'display:flex;align-items:center;justify-content:center;background:#FFFFFF">{ic("all_inclusive", 24, PINK)}</div>'
           f'<div style="position:absolute;left:62px;top:8px;font-size:15px;line-height:20px;font-weight:600">{title}</div>'
           f'<div style="position:absolute;left:62px;top:28px;font-size:11px;line-height:16px;color:{SUB}">{subtitle}</div>'
           f'<div style="position:absolute;left:276px;top:16px">{ic("call", 24, INK, 0)}</div>'
           f'<div style="position:absolute;left:320px;top:16px">{ic("more_vert", 24, INK)}</div>')
    h += ab(0, 24, 360, 56, top, f"background:#FFFFFF;border-bottom:1px solid {STROKE_DEF}")
    y = 96
    if pinned:
        h += ab(14, 90, 332, 60, pinned, "background:#FFFFFF;border-radius:14px;box-shadow:0 2px 6px rgba(22,16,33,0.12)")
        y = 166
    flow = ""
    for text, t, link, new in msgs:
        lk = ""
        if link:
            lk = (f'<div style="height:1px;background:#D7D9DE;margin:8px 0"></div>'
                  f'<div style="text-align:center;font-size:14px;line-height:20px;font-weight:600;color:{PINK};padding-bottom:4px">{link}</div>')
        if new:
            lint(text, "line")
            mk = (HLCSS, tagel(_reg("NEW", None, "chat message: " + str(text)[:60]), -14, 6))
        else:
            mk = ("position:relative", "")
        flow += (f'<div style="width:256px;box-sizing:border-box;background:#EBEDF0;border-radius:14px;margin-bottom:18px;'
                 f'padding:10px 12px 6px 12px;font-size:14px;line-height:20px;color:{INK};{mk[0]}">{mk[1]}{text}'
                 f'<div style="text-align:right;font-size:10px;line-height:14px;color:{SUB};margin-top:2px">{t}</div>{lk}</div>')
    if msgs:
        h += ab(24, y, 300, None, flow)
    h += ab(12, 700, 272, 52, reply_hint, f"box-sizing:border-box;border:1px solid {STROKE};border-radius:26px;background:#FFFFFF;"
            f"font-size:16px;line-height:50px;padding-left:20px;color:#A7A1B2")
    h += ab(296, 700, 52, 52, ic("mic", 26, "#FFFFFF"), f"border-radius:26px;background:{PINK};display:flex;align-items:center;justify-content:center")
    return screen(h + gesture(), "#F6F7F8")


def status_screen(icon, tone, heading, line_text, rows=(), action="ठीक है", time="10:00", mini=None, new=None, slot=None, what=None):
    """The clean result or wait screen: a big round picture, one heading, one short line, at most 2 rows, one button.
    rows: [(icon, short text)], at most 2. new: a label for new_screen() when the whole screen is new, else None."""
    if len(rows) > LIMITS["rows"]:
        _LINT.append(f"card has {len(rows)} rows (limit {LIMITS['rows']})")
    lint(heading, "heading")
    lint(line_text, "line")
    for _i, _t in rows:
        lint(_t, "line")
    h = statusbar(time) + topbar(None)
    h += hero(icon, tone, 156, 120, mini=mini, mini_tone=tone if mini else None)
    h += line(24, 304, 312, heading, INK, 22, 700, 32, "center")
    h += line(24, 344, 312, line_text, SUB, 15, 400, 22, "center")
    if rows:
        card = ""
        for i, (ico, txt) in enumerate(rows):
            top = 16 + i * 56
            card += (f'<div style="position:absolute;left:16px;top:{top}px;width:36px;height:36px;border-radius:18px;background:{GREY_CARD};'
                     f'display:flex;align-items:center;justify-content:center">{ic(ico, 20, "#352D42")}</div>'
                     f'<div style="position:absolute;left:64px;top:{top + 8}px;width:240px;font-size:14px;line-height:20px;color:{INK}">{txt}</div>')
        if len(rows) == 2:
            card += f'<div style="position:absolute;left:64px;right:16px;top:62px;height:1px;background:{STROKE_DEF}"></div>'
        h += ab(16, 420, 328, 68 + 56 * (len(rows) - 1), card,
                f"box-sizing:border-box;border:1px solid {STROKE_DEF};border-radius:16px;background:#FFFFFF")
    if action:
        h += cta(712, action)
    return screen(h + gesture() + (new_screen(new, slot, what) if new else ""))
