"""Saudi Arabia — Delivery Drivers, Urdu (2026-12-22). User facts: salary 1800–2000 SAR; accommodation, transport and
SIM by company; medical (from Pakistan) and NAVTTC by the candidate. No RS Links name/logo (user rule).
Car drivers (user 2026-12-22); taxi-driver-at-wheel photo used until a delivery-car photo is supplied.
Design: "night rush" — deep dark petrol-blue city-night (user: no purple) page with neon-lime speed streaks and Riyadh skyline glow, big rider photo
in a slanted frame, lime italic title, giant salary range on a lime slab, glowing benefit chips, candidate-cost note,
indigo footer."""
from common import PHONES, PHOTOS, flag, font_css, icon, render, whatsapp_icon

IND, IND2, LIME, LIME2, CYAN, INK = "#0F2236", "#07131F", "#B8F23A", "#E2FF8A", "#34D6E8", "#0B0826"
EMAIL = "hr@rslinksconsultants.com"
N = lambda v: f"<span class='num'>{v}</span>"
T = lambda s, px, c, extra="", lh=1.8: f"<div class='t' style='font-size:{px}px;color:{c};line-height:{lh};{extra}'>{s}</div>"


def streaks():
    s = "".join(f"<rect x='{x}' y='{y}' width='{w}' height='6' rx='3' fill='url(#sk)' transform='skewX(-20)'/>" for x, y, w in [(560, 120, 380), (620, 150, 260), (520, 470, 420), (600, 500, 300), (580, 530, 200)])
    return (f"<svg width='1080' height='700' style='position:absolute;inset:0'><defs><linearGradient id='sk' x1='0' x2='1'><stop offset='0' stop-color='{LIME}' stop-opacity='0'/>"
            f"<stop offset='1' stop-color='{LIME}' stop-opacity='.9'/></linearGradient></defs>{s}</svg>")


def build():
    P = lambda f: (PHOTOS / f).as_uri()
    ben = [("home", "رہائش"), ("bus", "ٹرانسپورٹ"), ("chat", "سم کارڈ")]
    bl = "".join(f"<div style='flex:1;border-radius:20px;height:200px;background:linear-gradient(160deg,#18384F,{IND});border:2px solid {LIME}88;box-shadow:0 0 24px #B8F23A33;display:flex;flex-direction:column;align-items:center;justify-content:center'>"
                 f"<span style='width:62px;height:62px;border-radius:50%;background:{LIME};display:flex;align-items:center;justify-content:center'>{icon(ic, 32, INK, 2.3)}</span>"
                 f"<div style='height:56px;display:flex;align-items:center;margin-top:6px;overflow:visible'>{T(t, 34, '#fff', 'font-weight:700', 1.3)}</div><div style='height:34px;display:flex;align-items:center;margin-top:10px'>{T('کمپنی کی طرف سے', 22, '#BFD6E2', 'font-weight:700', 1.4)}</div></div>" for ic, t in ben)
    nums = "".join(f"<div style='display:flex;align-items:center;gap:8px'>{whatsapp_icon(30)}<span style='font:400 28px Anton;color:#fff;letter-spacing:.5px'>{n}</span></div>" for n in PHONES)
    body = f"""<div dir='rtl'>
<div class='abs' style='inset:0;background:radial-gradient(circle at 80% 20%,#1E4A63 0%,{IND} 45%,{IND2} 100%)'></div>
{streaks()}
<div class='abs' style='top:0;left:0;width:1080px;height:1350px;background:repeating-linear-gradient(115deg,#ffffff05 0 40px,transparent 40px 80px)'></div>
<div class='abs' style='top:30px;right:30px;filter:drop-shadow(0 6px 10px #0008)'>{flag('saudi', 110, True, 'sadel')}</div>
<div class='abs' style='top:40px;left:30px;width:440px;height:600px;padding:8px;background:linear-gradient(160deg,{LIME},{CYAN});clip-path:polygon(10% 0,100% 0,90% 100%,0 100%);box-shadow:0 0 40px #B8F23A44'>
 <div style='width:100%;height:100%;clip-path:polygon(10% 0,100% 0,90% 100%,0 100%);overflow:hidden'><img src='{P("driver_taxi.jpg")}' style='width:100%;height:100%;object-fit:cover;object-position:62% 40%'></div></div>
<div class='abs' style='top:140px;right:40px;width:600px'>
 <div style='display:inline-block;background:{LIME};border-radius:8px;padding:0 20px;transform:skewX(-8deg)'>{T('فوری ضرورت برائے سعودی عرب', 30, INK, 'font-weight:700', 1.7)}</div>
 {T('ڈلیوری ڈرائیورز', 92, '#fff', 'font-weight:700;margin-top:10px;white-space:nowrap;text-shadow:0 0 30px #B8F23A55', 1.75)}
 {T('(کار ڈرائیورز)', 46, LIME2, 'font-weight:700;margin-top:0', 1.7)}
 <div style='font:italic 400 34px Anton;color:{LIME2};letter-spacing:5px;direction:ltr;text-align:right;margin-top:14px'>CAR DELIVERY DRIVERS · KSA</div></div>

<div class='abs' style='top:680px;left:30px;right:30px;height:170px;border-radius:26px;background:linear-gradient(90deg,{LIME},{LIME2});box-shadow:0 0 40px #B8F23A55;display:flex;align-items:center;justify-content:space-between;padding:0 40px;transform:skewX(-4deg)'>
 <div style='transform:skewX(4deg)'>{T('ماہانہ تنخواہ', 34, INK, 'font-weight:700', 1.6)}{T('سعودی ریال', 26, INK, 'font-weight:700', 1.6)}</div>
 <div style='font:400 110px Anton;color:{INK};line-height:1;direction:ltr;transform:skewX(4deg)'>1800 – 2000</div></div>
<div class='abs' style='top:880px;left:30px;right:30px;display:flex;gap:14px'>{bl}</div>
<div class='abs' style='top:1100px;left:30px;right:30px;height:76px;border-radius:16px;border:2px dashed {CYAN};display:flex;align-items:center;justify-content:center;gap:12px'>{icon('medical', 30, CYAN, 2.3)}{T(f"میڈیکل (پاکستان سے) اور {N('NAVTTC')} امیدوار خود کروائے گا", 30, '#fff', 'font-weight:700;margin-top:-6px', 1.6)}</div>
<div class='abs' style='top:1176px;left:0;width:1080px;text-align:center;display:none'>{T(f"ابھی رابطہ کریں! اپنی {N('CV')} اور ڈرائیونگ لائسنس واٹس ایپ کریں", 26, LIME2, 'font-weight:700', 1.8)}</div>

<div class='abs' style='top:1204px;left:0;width:1080px;height:146px;background:{IND2}'></div>
<div class='abs' style='top:1204px;left:0;width:1080px;height:5px;background:linear-gradient(90deg,{CYAN},{LIME},{CYAN})'></div>
<div class='abs' style='top:1234px;left:60px;right:60px;display:flex;flex-wrap:wrap;justify-content:center;gap:16px 50px;direction:ltr'>{nums}</div>
</div>"""
    return (f"<!doctype html><html lang='ur' dir='rtl'><head><meta charset='utf-8'><style>{font_css()}html,body{{margin:0;width:1080px;height:1350px;overflow:hidden}}"
            f".abs{{position:absolute}}.t{{font-family:'Nastaliq',serif}}.num{{font-family:'Anton','Nastaliq',sans-serif;direction:ltr;unicode-bidi:isolate;display:inline-block;letter-spacing:.5px}}</style></head>"
            f"<body><div style='position:relative;width:1080px;height:1350px;overflow:hidden;background:{IND}'>{body}</div></body></html>")


if __name__ == "__main__":
    print(render(build(), "Saudi-Delivery-Drivers-Urdu.png"))
