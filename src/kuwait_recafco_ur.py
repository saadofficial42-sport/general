"""Kuwait — RECAFCO construction demand (1,000 posts), Urdu (2026-11-29). User: earlier patched ad looked bad (text
too small, client badly placed); show 'Hiring for our client' with RECAFCO name + logo prominently. Facts from the
user's updated ad: mason 75 / asst. mason 75 / tile fixer (ceramic) 100 / asst. tile fixer 100 / plaster mason 200 /
asst. plaster mason 200 / painter 150 / asst. painter 100; skilled 170 KWD, assistants 140 KWD (PKR approx. at
1 KWD ≈ 900, user asked for PKR on Kuwait ads); 8 hrs duty, overtime available; free accommodation, transport,
cooking facility. Dropped: "instant visa, instant departure".
Design: "client spotlight" — navy header, big white client banner with RECAFCO mark + Urdu/English name, gold
1,000-posts ribbon, three construction photos, large two-column trade cards with gold salaries, navy footer."""
from common import PHONES, PHOTOS, flag, font_css, icon, logo_img, render, whatsapp_icon

NAVY, NAVY2, GOLD, GOLD2, RED, CREAM, INK = "#13243F", "#0B1729", "#D9A23B", "#F6D48A", "#B22A2E", "#FBF7EF", "#13243F"
EMAIL = "hr@rslinksconsultants.com"
N = lambda v: f"<span class='num'>{v}</span>"
T = lambda s, px, c, extra="", lh=1.8: f"<div class='t' style='font-size:{px}px;color:{c};line-height:{lh};{extra}'>{s}</div>"
PKR = {"170": "1,53,000", "140": "1,26,000"}
JOBS = [("مستری (اینٹوں کا کام)", 75, "170"), ("معاون مستری", 75, "140"), ("ٹائل فکسر (سرامک)", 100, "170"), ("معاون ٹائل فکسر", 100, "140"),
        ("پلستر مستری", 200, "170"), ("معاون پلستر مستری", 200, "140"), ("پینٹر", 150, "170"), ("معاون پینٹر", 100, "140")]


def build():
    P = lambda f: (PHOTOS / f).as_uri()
    cards = "".join(f"<div style='display:flex;align-items:center;justify-content:space-between;background:#fff;border-radius:16px;padding:0 16px;height:80px;box-shadow:0 6px 14px #13243F18;border-right:7px solid {GOLD if s == '170' else NAVY}'>"
                    f"<div>{T(t, 26, INK, 'font-weight:700;white-space:nowrap', 1.75)}{T(f'آسامیاں: {N(q)}', 18, '#5A6476', 'font-weight:700;margin-top:6px', 1.4)}</div>"
                    f"<div style='text-align:left;direction:ltr;line-height:1'><div style='font:400 38px Anton;color:{RED}'>{s} <span style='font-size:20px'>KWD</span></div>"
                    f"<div style='font:700 16px Archivo;color:#5A6476;margin-top:4px'>≈ PKR {PKR[s]}</div></div></div>" for t, q, s in JOBS)
    ph = lambda f, pos: f"<div style='flex:1;height:140px;border-radius:16px;overflow:hidden;border:4px solid #fff;box-shadow:0 10px 20px #0004'><img src='{P(f)}' style='width:100%;height:100%;object-fit:cover;object-position:{pos}'></div>"
    nums2 = "".join(f"<span style='font:400 30px Anton;color:#fff;letter-spacing:.5px;line-height:1.3;padding:0 16px;{'border-left:2px solid #ffffff55;' if k % 2 else ''}'>{n}</span>" for k, n in enumerate([PHONES[0], PHONES[3], PHONES[1], PHONES[4], PHONES[2], PHONES[5]]))
    nums = "".join(f"<div style='display:flex;align-items:center;gap:8px'>{whatsapp_icon(30)}<span style='font:400 28px Anton;color:#fff;letter-spacing:.5px'>{n}</span></div>" for n in PHONES)
    body = f"""<div dir='rtl'>
<div class='abs' style='inset:0;background:{CREAM}'></div>
<div class='abs' style='top:0;left:0;width:1080px;height:420px;background:linear-gradient(160deg,{NAVY},{NAVY2})'></div>
<div class='abs' style='top:0;left:0;width:1080px;height:420px;background:repeating-linear-gradient(-45deg,#ffffff06 0 30px,transparent 30px 60px)'></div>
<div class='abs' style='top:20px;right:30px;background:#fff;border-radius:14px;padding:2px 12px'>{logo_img('logo-horizontal-light', 'width:240px;height:60px;object-position:right')}</div>
<div class='abs' style='top:22px;left:30px;filter:drop-shadow(0 6px 10px #0007)'>{flag('kw', 110, True, 'kwrc')}</div>
<div class='abs' style='top:96px;left:0;width:1080px;text-align:center'>{T(f"فوری بھرتی برائے <span style='color:{GOLD2}'>کویت</span>", 64, '#fff', 'font-weight:700', 1.7)}</div>

<div class='abs' style='top:206px;left:40px;right:40px;height:200px;background:#fff;border-radius:24px;border:4px solid {GOLD};box-shadow:0 16px 30px #0006;display:flex;align-items:center;gap:26px;padding:0 28px;box-sizing:border-box'>
 <div style='flex:1'>{T('ہمارے کلائنٹ کے لیے بھرتی', 32, RED, 'font-weight:700', 1.9)}
  {T('ریکافکو – ریئل اسٹیٹ کنسٹرکشن اینڈ فیبریکیشن کمپنی', 25, INK, 'font-weight:700;margin-top:4px', 2.0)}
  <div style='font:800 17px Archivo;color:#5A6476;letter-spacing:1px;direction:ltr;text-align:right;margin-top:6px'>RECAFCO · Real Estate Construction &amp; Fabrication Co. · Kuwait</div></div>
 <div style='width:250px;height:130px;flex:none;display:flex;align-items:center;justify-content:center;border-right:3px solid #EEE3CC;padding-right:20px'><img src='{P("client_recafco_mark.png")}' style='max-width:100%;max-height:100%'></div></div>

<div class='abs' style='top:418px;left:0;width:1080px;text-align:center'><span style='display:inline-block;background:linear-gradient(90deg,{GOLD},{GOLD2});border-radius:999px;padding:0 34px;box-shadow:0 8px 16px #0003'>{T(f"مجموعی آسامیاں: {N('1,000')}", 34, INK, 'font-weight:700', 1.6)}</span></div>
<div class='abs' style='top:494px;left:30px;right:30px;display:flex;gap:14px'>{ph('rs_plaster2.jpg', '30% 30%')}{ph('rs_tile_mason.png', 'center')}{ph('ua_hero.png', 'center 30%')}</div>

<div class='abs' style='top:652px;left:30px;right:30px;display:grid;grid-template-columns:1fr 1fr;gap:10px 14px'>{cards}</div>

<div class='abs' style='top:1032px;left:30px;right:30px;height:92px;border-radius:18px;background:{NAVY};display:flex;align-items:center;justify-content:space-around;padding:0 10px'>
 <div style='display:flex;align-items:center;gap:10px'>{icon('clock', 34, GOLD2, 2.2)}{T(f"ڈیوٹی {N(8)} گھنٹے · اوور ٹائم دستیاب", 24, '#fff', 'font-weight:700', 1.7)}</div>
 <div style='width:2px;height:70px;background:#ffffff33'></div>
 <div>{T('مفت سہولیات:', 22, GOLD2, 'font-weight:700', 1.5)}{T('رہائش · ٹرانسپورٹ · کھانا پکانے کی سہولت', 24, '#fff', 'font-weight:700', 1.7)}</div></div>
<div class='abs' style='top:1004px;left:36px'>{T(f"* {N('PKR')} تقریباً، موجودہ ریٹ کے مطابق", 15, '#6A7280', 'font-weight:700', 1.4)}</div>
<div class='abs' style='top:1124px;left:0;width:1080px;text-align:center'>{T(f"عمر کی حد: {N(21)} سے {N(42)} سال &nbsp;|&nbsp; پاسپورٹ کی میعاد: کم از کم {N(2)} سال {N(1)} ماہ", 26, INK, 'font-weight:700', 1.75)}</div>

<div class='abs' style='top:1192px;left:0;width:1080px;height:158px;background:{NAVY}'></div>
<div class='abs' style='top:1192px;left:0;width:1080px;height:5px;background:{GOLD}'></div>
<div class='abs' style='top:1206px;left:24px;display:flex;align-items:center;gap:14px;direction:ltr'>{whatsapp_icon(46)}
 <div style='display:grid;grid-template-columns:auto auto;gap:4px 0'>{nums2}</div></div>
<div class='abs' style='top:1178px;right:0;width:380px;height:70px;background:linear-gradient(90deg,#E0702F,#C85A1E);clip-path:polygon(8% 0,100% 0,100% 100%,0 100%);display:flex;align-items:center;justify-content:center'>{T('ابھی رابطہ کریں!', 36, '#fff', 'font-weight:700', 1.6)}</div>
<div class='abs' style='top:1278px;right:24px;display:flex;align-items:center;gap:10px;direction:ltr'>{icon('mail', 24, GOLD2, 2)}<span style='font:800 22px Archivo;color:#fff'>{EMAIL}</span></div>
</div>"""
    return (f"<!doctype html><html lang='ur' dir='rtl'><head><meta charset='utf-8'><style>{font_css()}html,body{{margin:0;width:1080px;height:1350px;overflow:hidden}}"
            f".abs{{position:absolute}}.t{{font-family:'Nastaliq',serif}}.num{{font-family:'Anton','Nastaliq',sans-serif;direction:ltr;unicode-bidi:isolate;display:inline-block;letter-spacing:.5px}}</style></head>"
            f"<body><div style='position:relative;width:1080px;height:1350px;overflow:hidden;background:{CREAM}'>{body}</div></body></html>")


if __name__ == "__main__":
    print(render(build(), "RS-Links-Kuwait-RECAFCO-1000-Posts-Urdu.png"))
