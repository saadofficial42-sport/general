"""Uzbekistan — construction company, 115 posts, Urdu (2026-12-20). Same facts/design as uzbekistan_construction.py, RTL."""
from common import PHONES, PHOTOS, flag, font_css, icon, logo_img, render, whatsapp_icon
from uzbekistan_construction import CH, CH2, OR, OR2, TQ, CREAM, INK, EMAIL

N = lambda v: f"<span class='num'>{v}</span>"
T = lambda s, px, c, extra="", lh=1.8: f"<div class='t' style='font-size:{px}px;color:{c};line-height:{lh};{extra}'>{s}</div>"
JOBS = [(f"{N('CO₂')} ویلڈر", "30", "750", "2,10,000"), ("الیکٹرک ویلڈر", "20", "600", "1,68,000"), ("میسن (مستری)", "15", "550", "1,54,000"), ("جنرل ورکر", "50", "400", "1,12,000")]


def build():
    P = lambda f: (PHOTOS / f).as_uri()
    cards = "".join(f"<div style='background:#fff;border-radius:22px;overflow:hidden;box-shadow:0 14px 28px #1E242C22;border:2px solid #EFE7DC'>"
                    f"<div style='background:linear-gradient(270deg,{CH},#2E3742);padding:0 20px;height:66px;display:flex;justify-content:space-between;align-items:center'>"
                    f"{T(t, 32, '#fff', 'font-weight:700;margin-top:-8px', 1.6)}<span style='background:{TQ};border-radius:999px;padding:0 12px'>{T(f'آسامیاں: {N(q)}', 19, '#fff', 'font-weight:700', 1.6)}</span></div>"
                    f"<div style='padding:14px 20px 16px;display:flex;align-items:center;justify-content:space-between'>"
                    f"<div>{T('ماہانہ تنخواہ', 22, '#7A7268', 'font-weight:700', 1.9)}{T(f'تقریباً {N(chr(80)+chr(75)+chr(82)+chr(32)+pk)}*', 22, INK, 'font-weight:700', 1.9)}</div>"
                    f"<span style='font:400 80px Anton;color:{OR};line-height:1;direction:ltr'>${s}</span></div></div>" for t, q, s, pk in JOBS)
    nums = "".join(f"<div style='display:flex;align-items:center;gap:8px'>{whatsapp_icon(30)}<span style='font:400 28px Anton;color:#fff;letter-spacing:.5px'>{n}</span></div>" for n in PHONES)
    pill = lambda ic, t: f"<div style='flex:1;display:flex;align-items:center;justify-content:center;gap:14px;background:linear-gradient(270deg,{OR},{OR2});border-radius:18px;height:76px;box-shadow:0 10px 20px #F2701D44'>{icon(ic, 40, '#fff', 2.3)}{T(t, 36, '#fff', 'font-weight:700;margin-top:-8px', 1.6)}</div>"
    body = f"""<div dir='rtl'>
<div class='abs' style='inset:0;background:{CREAM}'></div>
<div class='abs' style='top:0;left:0;width:1080px;height:520px;background:linear-gradient(200deg,{CH},{CH2});clip-path:polygon(0 0,100% 0,100% 100%,0 82%)'></div>
<div class='abs' style='top:0;left:0;width:600px;height:520px;clip-path:polygon(0 0,80% 0,100% 100%,0 82%);overflow:hidden'><img src='{P("uz_welder_mason_ref.jpg")}' style='width:100%;height:100%;object-fit:cover;object-position:30% 40%'>
 <div style='position:absolute;inset:0;background:linear-gradient(270deg,{CH} 0%,{CH}00 30%)'></div></div>
<div class='abs' style='top:24px;right:30px;background:#fff;border-radius:14px;padding:2px 12px'>{logo_img('logo-horizontal-light', 'width:250px;height:64px;object-position:right')}</div>
<div class='abs' style='top:110px;right:40px;width:480px'>
 <div style='display:flex;align-items:center;gap:14px'>{flag('uzbekistan', 96, True, 'uzcnu')}<span style='background:{OR};border-radius:8px;padding:0 16px'>{T('فوری ضرورت', 26, '#fff', 'font-weight:700', 1.6)}</span></div>
 {T('کنسٹرکشن جابز', 78, '#fff', 'font-weight:700;margin-top:8px', 1.75)}
 {T(f"برائے <span style='color:{TQ}'>ازبکستان</span>", 64, '#fff', 'font-weight:700;margin-top:-6px', 1.75)}
 {T(f"معروف کنسٹرکشن کمپنی · {N(115)} آسامیاں", 24, '#C9D0D8', 'font-weight:700;margin-top:4px', 1.7)}</div>

<div class='abs' style='top:536px;left:30px;right:30px;display:grid;grid-template-columns:1fr 1fr;gap:14px'>{cards}</div>
<div class='abs' style='top:944px;left:30px;right:30px;display:flex;gap:16px'>{pill('home', 'رہائش مفت')}{pill('food', 'کھانا مفت')}</div>
<div class='abs' style='top:1022px;left:0;width:1080px;height:150px;overflow:hidden'><img src='{P("uz_samarkand_strip_ref.jpg")}' style='width:100%;height:100%;object-fit:cover;object-position:center 60%'>
 <div style='position:absolute;inset:0;background:linear-gradient(180deg,{CREAM} 0%,{CREAM}00 35%)'></div>
 <div style='position:absolute;right:30px;bottom:4px'>{T('* تقریباً، موجودہ ڈالر ریٹ کے مطابق', 15, '#fff', 'font-weight:700;text-shadow:0 1px 3px #000', 1.5)}</div></div>

<div class='abs' style='top:1172px;left:0;width:1080px;height:178px;background:linear-gradient(100deg,{CH2},{CH})'></div>
<div class='abs' style='top:1172px;left:0;width:1080px;height:6px;background:linear-gradient(90deg,{TQ},{OR},{TQ})'></div>
<div class='abs' style='top:1196px;left:30px;right:30px;display:grid;grid-template-columns:auto auto auto;justify-content:space-between;gap:10px 0;direction:ltr'>{nums}</div>
<div class='abs' style='top:1286px;left:30px;right:30px;display:flex;justify-content:space-between;align-items:center'>
 {T(f"اپنی {N('CV')} واٹس ایپ کریں", 28, OR2, 'font-weight:700', 1.7)}
 <span style='display:flex;align-items:center;gap:8px;direction:ltr'>{icon('mail', 22, '#fff', 2)}<span style='font:800 21px Archivo;color:#fff'>{EMAIL}</span></span></div>
</div>"""
    return (f"<!doctype html><html lang='ur' dir='rtl'><head><meta charset='utf-8'><style>{font_css()}html,body{{margin:0;width:1080px;height:1350px;overflow:hidden}}"
            f".abs{{position:absolute}}.t{{font-family:'Nastaliq',serif}}.num{{font-family:'Anton','Nastaliq',sans-serif;direction:ltr;unicode-bidi:isolate;display:inline-block;letter-spacing:.5px}}</style></head>"
            f"<body><div style='position:relative;width:1080px;height:1350px;overflow:hidden;background:{CREAM}'>{body}</div></body></html>")


if __name__ == "__main__":
    print(render(build(), "RS-Links-Uzbekistan-Construction-115-Posts-Urdu.png"))
