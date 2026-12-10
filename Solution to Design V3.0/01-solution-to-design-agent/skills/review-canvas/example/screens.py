"""Example screens for the review-canvas kit: a made-up feature, "change the email on the account".
Not a real Wiom feature and not from any run. A run's own screens.py looks like this: today's screens rebuilt from
<app>/baseline/ with kit/parts.py, the new parts framed with hl() or new_screen(), words from copy's OUTPUT.md."""
import os, sys
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "kit"))
from parts import *   # noqa: F401,F403

EMAIL = "asha@example.com"


def profile(time="10:00"):
    """Today's profile screen, unchanged: no review marks."""
    h = statusbar(time) + topbar("प्रोफ़ाइल")
    rows = [("person", "नाम", "Asha"), ("mail", "ईमेल", EMAIL), ("call", "फ़ोन नं.", "98XXXXX100")]
    y = 92
    for icon, label, value in rows:
        r = (f'<div style="position:absolute;left:14px;top:14px">{ic(icon, 22, "#352D42")}</div>'
             f'<div style="position:absolute;left:52px;top:8px;font-size:13px;line-height:20px;color:{SUB}">{label}</div>'
             f'<div style="position:absolute;left:52px;top:28px;font-size:16px;line-height:24px;font-weight:600">{value}</div>'
             f'<div style="position:absolute;right:12px;top:18px">{ic("chevron_right", 24, PINK)}</div>')
        h += ab(16, y, 328, 64, r, f"box-sizing:border-box;border:1px solid {STROKE};border-radius:16px;background:{BG}")
        y += 76
    return screen(h + gesture())


def edit_email(state="default", time="10:01", line_at="save"):
    """state: default, saving, refused. line_at: where the time line sits, "save" (above the button) or "field"."""
    h = statusbar(time) + topbar(None)
    h += hero("mail", "brand", 96, 112, mini="edit", mini_tone="brand")
    h += line(16, 240, 328, "नया ईमेल डालें", INK, 20, 700, 28)
    h += field(16, 284, 328, "asha.new@example.com", lead="mail", eye=False)
    if state == "refused":
        h += line(16, 344, 328, "ईमेल नहीं बदला। फिर से कोशिश करें।", CRIT, 14) + hl(16, 344, 328, 20, slot="edit-email.refused-line", text="ईमेल नहीं बदला। फिर से कोशिश करें।")
    ty = 662 if line_at == "save" else 346
    h += ab(16, ty, 328, 24, ic("schedule", 18, SUB) + '<span style="margin-left:8px">बदलने में लगभग 2 मिनट लगेंगे</span>',
            f"display:flex;align-items:center;justify-content:center;font-size:13px;line-height:20px;color:{SUB}") + hl(16, ty, 328, 24, slot="edit-email.time-line", text="बदलने में लगभग 2 मिनट लगेंगे")
    h += cta(712, "ईमेल सेव करें")
    h += gesture()
    if state == "saving":
        h += loader_overlay()
    return screen(h)


def on_its_way(time="10:01"):
    return status_screen("mail", "info", "ईमेल बदला जा रहा है", "लगभग 2 मिनट लगेंगे। तब तक पुराना ईमेल चलेगा।",
                         [("notifications", "बदलते ही हम आपको बताएंगे")], time=time, mini="schedule",
                         new="NEW SCREEN · replaces today's 'saved'", slot="on-its-way.screen")


def messages(time="10:03"):
    return lockscreen([notif("app", "ईमेल बदल गया", "अब नए ईमेल पर बिल आएंगे।"),
                       notif("whatsapp", "Wiom", "आपका ईमेल बदल गया। अब नए ईमेल पर बिल आएंगे।")], time)


def chat_done(time="10:03"):
    return chat([("आपका ईमेल बदल गया। अब नए ईमेल पर बिल आएंगे।", "10:03 am", None, True)], time)
