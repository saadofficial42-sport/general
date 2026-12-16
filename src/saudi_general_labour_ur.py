"""Saudi Arabia — General Labour (major industrial project), Urdu (2026-12-16). Converted from Gilgit Baltistan OEP's
ad (Wali bhai). Facts: general labour; salary 1300 + 300 SAR; duty 11 hours; accommodation, medical, transport by
company; education middle / matric; age 21–35. Dropped: client/brand name and logo (third-party brand), "NewTech /
wakala ready" (visa process wording). User: only FIVE numbers on this ad — remove +92 348 5158069.
Design: "refinery night" — deep petroleum-navy page with gold refinery silhouette and glow, big gold Nastaliq title,
hard-hat worker photo in a gold-rimmed hexagon, wide gold salary bar, dark glass fact tiles, green Saudi accent footer."""
from common import PHONES, PHOTOS, flag, font_css, icon, logo_img, render, whatsapp_icon

NV, NV2, GOLD, GOLD2, GRN, INK = "#0C1B33", "#060E1D", "#E8B23A", "#FFD978", "#0B6B3A", "#0C1B33"
EMAIL = "hr@rslinksconsultants.com"
NUMS5 = [p for p in PHONES if p != "+92 348 5158069"]
N = lambda v: f"<span class='num'>{v}</span>"
T = lambda s, px, c, extra="", lh=1.8: f"<div class='t' style='font-size:{px}px;color:{c};line-height:{lh};{extra}'>{s}</div>"


def refinery(w, h, col):
    s = ""
    for x, tw, th in [(40, 34, 260), (110, 26, 200), (170, 40, 300), (250, 24, 180), (320, 36, 240), (720, 30, 220), (790, 42, 290), (870, 26, 190), (940, 36, 250), (1010, 28, 200)]:
        s += f"<rect x='{x}' y='{h - th}' width='{tw}' height='{th}' fill='{col}'/>" + "".join(f"<rect x='{x - 6}' y='{h - th + k}' width='{tw + 12}' height='6' fill='{col}'/>" for k in range(20, th, 50))
    s += f"<rect x='0' y='{h - 60}' width='{w}' height='60' fill='{col}'/>"
    for x in (420, 520, 620):
        s += f"<ellipse cx='{x}' cy='{h - 60}' rx='44' ry='18' fill='{col}'/><rect x='{x - 44}' y='{h - 140}' width='88' height='80' fill='{col}'/><ellipse cx='{x}' cy='{h - 140}' rx='44' ry='18' fill='{col}'/>"
    return f"<svg width='{w}' height='{h}' style='display:block'>{s}</svg>"


def build():
    P = lambda f: (PHOTOS / f).as_uri()
    facts = [("clock", "ڈیوٹی", f"{N(11)} گھنٹے"), ("home", "رہائش", "کمپنی دے گی"), ("medical", "میڈیکل", "کمپنی دے گی"), ("bus", "ٹرانسپورٹ", "کمپنی دے گی")]
    tiles = "".join(f"<div style='flex:1;border-radius:18px;background:linear-gradient(160deg,#ffffff1c,#ffffff08);border:1.5px solid {GOLD}66;display:flex;flex-direction:column;align-items:center;justify-content:center;padding:10px 6px'>"
                    f"<span style='width:56px;height:56px;border-radius:50%;background:{GOLD};display:flex;align-items:center;justify-content:center'>{icon(ic, 30, INK, 2.3)}</span>"
                    f"{T(a, 25, GOLD2, 'font-weight:700;margin-top:6px', 1.9)}{T(b, 25, '#fff', 'font-weight:700;margin-top:6px', 1.9)}</div>" for ic, a, b in facts)
    req = [("doc", "تعلیم", "مڈل / میٹرک"), ("user", "امیدوار کی عمر", f"{N(21)} سے {N(35)} سال")]
    reqs = "".join(f"<div style='flex:1;display:flex;align-items:center;gap:16px;background:#fff;border-radius:18px;padding:0 22px;height:110px;border-right:8px solid {GOLD}'>"
                   f"<span style='width:58px;height:58px;border-radius:14px;background:{NV};display:flex;align-items:center;justify-content:center;flex:none'>{icon(ic, 30, GOLD2, 2.3)}</span>"
                   f"<div>{T(a, 21, '#5A6476', 'font-weight:700', 1.7)}{T(b, 30, INK, 'font-weight:700;margin-top:4px', 1.7)}</div></div>" for ic, a, b in req)
    nums = "".join(f"<div style='display:flex;align-items:center;gap:8px'>{whatsapp_icon(32)}<span style='font:400 30px Anton;color:#fff;letter-spacing:.5px'>{n}</span></div>" for n in NUMS5)
    body = f"""<div dir='rtl'>
<div class='abs' style='inset:0;background:radial-gradient(circle at 50% 18%,#1D3A66 0%,{NV} 45%,{NV2} 100%)'></div>
<div class='abs' style='top:160px;left:0;opacity:.35'>{refinery(1080, 330, '#E8B23A55')}</div>
<div class='abs' style='top:-120px;left:290px;width:500px;height:500px;border-radius:50%;background:radial-gradient(circle,#E8B23A33,transparent 65%)'></div>
<div class='abs' style='top:24px;right:30px;background:#fff;border-radius:14px;padding:2px 12px'>{logo_img('logo-horizontal-light', 'width:250px;height:64px;object-position:right')}</div>
<div class='abs' style='top:26px;left:30px;filter:drop-shadow(0 6px 10px #0008)'>{flag('saudi', 120, True, 'sagl')}</div>
<div class='abs' style='top:110px;right:40px;width:600px'>
 <div style='display:inline-block;background:{GRN};border-radius:10px;padding:0 22px;border:2px solid {GOLD}'>{T('فوری ضرورت برائے سعودی عرب', 30, '#fff', 'font-weight:700', 1.75)}</div>
 {T('جنرل لیبر', 110, GOLD2, 'font-weight:700;margin-top:4px;text-shadow:0 10px 30px #000', 1.6)}
 {T('سعودی عرب کے بڑے انڈسٹریل پراجیکٹ کے لیے', 26, '#fff', 'font-weight:700;margin-top:18px', 1.8)}
 <div style='font:400 30px Anton;color:#fff;letter-spacing:6px;direction:ltr;text-align:right;margin-top:4px'>GENERAL LABOUR · KSA</div></div>
<div class='abs' style='top:112px;left:40px;width:360px;height:400px;clip-path:polygon(25% 0,75% 0,100% 50%,75% 100%,25% 100%,0 50%);background:linear-gradient(135deg,{GOLD2},{GOLD})'></div>
<div class='abs' style='top:122px;left:50px;width:340px;height:380px;clip-path:polygon(25% 0,75% 0,100% 50%,75% 100%,25% 100%,0 50%);overflow:hidden'><img src='{P("rslinks_construction_engineer.png")}' style='width:100%;height:100%;object-fit:cover;object-position:center 25%'></div>

<div class='abs' style='top:560px;left:30px;right:30px;height:170px;border-radius:26px;background:linear-gradient(90deg,{GOLD},{GOLD2},{GOLD});box-shadow:0 16px 34px #0008;display:flex;align-items:center;justify-content:space-between;padding:0 40px'>
 <div>{T('ماہانہ تنخواہ', 34, INK, 'font-weight:700', 1.6)}{T('سعودی ریال', 26, INK, 'font-weight:700', 1.6)}</div>
 <div style='font:400 112px Anton;color:{INK};line-height:1;direction:ltr'>1300 <span style='color:{GRN}'>+</span> 300</div></div>

<div class='abs' style='top:752px;left:30px;right:30px;height:196px;display:flex;gap:14px'>{tiles}</div>
<div class='abs' style='top:964px;left:30px;right:30px;display:flex;gap:14px'>{reqs}</div>
<div class='abs' style='top:1088px;left:0;width:1080px;text-align:center'>{T(f"ابھی رابطہ کریں! اپنی {N('CV')} واٹس ایپ کریں", 36, GOLD2, 'font-weight:700', 1.75)}</div>

<div class='abs' style='top:1176px;left:0;width:1080px;height:174px;background:linear-gradient(100deg,#05452A,{GRN})'></div>
<div class='abs' style='top:1170px;left:0;width:1080px;height:6px;background:{GOLD}'></div>
<div class='abs' style='top:1192px;left:40px;right:40px;display:grid;grid-template-columns:auto auto auto;justify-content:space-between;gap:12px 0;direction:ltr'>{nums}
 <div style='display:flex;align-items:center;gap:8px'>{icon('mail', 26, GOLD2, 2)}<span style='font:800 22px Archivo;color:#fff'>{EMAIL}</span></div></div>
</div>"""
    return (f"<!doctype html><html lang='ur' dir='rtl'><head><meta charset='utf-8'><style>{font_css()}html,body{{margin:0;width:1080px;height:1350px;overflow:hidden}}"
            f".abs{{position:absolute}}.t{{font-family:'Nastaliq',serif}}.num{{font-family:'Anton','Nastaliq',sans-serif;direction:ltr;unicode-bidi:isolate;display:inline-block;letter-spacing:.5px}}</style></head>"
            f"<body><div style='position:relative;width:1080px;height:1350px;overflow:hidden;background:{NV}'>{body}</div></body></html>")


if __name__ == "__main__":
    print(render(build(), "RS-Links-Saudi-General-Labour-Industrial-Urdu.png"))
