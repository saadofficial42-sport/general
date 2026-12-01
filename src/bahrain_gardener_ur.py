"""Bahrain — Professional Gardener, Urdu (2026-12-01). Same facts/design as bahrain_gardener.py, right-to-left."""
from common import PHONES, PHOTOS, font_css, icon, logo_img, render, whatsapp_icon
from bahrain_gardener import GRN, GRN2, LIME, RED, CREAM, INK, EMAIL, flag_bh

N = lambda v: f"<span class='num'>{v}</span>"
T = lambda s, px, c, extra="", lh=1.8: f"<div class='t' style='font-size:{px}px;color:{c};line-height:{lh};{extra}'>{s}</div>"


def build():
    P = lambda f: (PHOTOS / f).as_uri()
    info = [("money", "ماہانہ تنخواہ", f"<span style='font:400 40px Anton;color:{GRN};direction:ltr;display:inline-block'>BHD 120</span>", f"کم از کم · تقریباً {N('PKR 89,000')}*"),
            ("home", "رہائش", T('فراہم', 38, GRN, 'font-weight:700', 1.5), "آجر کی طرف سے"), ("food", "کھانا", T('فراہم', 38, GRN, 'font-weight:700', 1.5), "آجر کی طرف سے")]
    tiles = "".join(f"<div style='flex:1;background:#fff;border-radius:20px;border-top:7px solid {LIME};padding:12px 10px;text-align:center;box-shadow:0 12px 24px #0F3F2230'>"
                    f"<span style='display:inline-flex;width:58px;height:58px;border-radius:50%;background:{GRN};align-items:center;justify-content:center'>{icon(ic, 30, LIME, 2.2)}</span>"
                    f"{T(a, 22, '#5A6B5F', 'font-weight:700', 1.6)}<div style='min-height:58px;display:flex;align-items:center;justify-content:center'>{b}</div>{T(c, 17, '#5A6B5F', 'font-weight:700', 1.5)}</div>" for ic, a, b, c in info)
    req = ["پروفیشنل گارڈننگ کا تجربہ لازمی", "پودوں کی دیکھ بھال، کٹائی، تراش خراش اور شیپنگ میں مہارت", "گارڈن ڈیزائننگ اور لینڈ اسکیپنگ کا تجربہ"]
    req_li = "".join(f"<div style='display:flex;align-items:center;gap:12px;margin-top:6px'>{icon('check', 26, GRN, 2.8)}{T(r, 22, INK, 'font-weight:700', 1.85)}</div>" for r in req)
    nums = "".join(f"<div style='display:flex;align-items:center;gap:8px'>{whatsapp_icon(30)}<span style='font:400 28px Anton;color:#fff;letter-spacing:.5px'>{n}</span></div>" for n in PHONES)
    body = f"""<div dir='rtl'>
<div class='abs' style='inset:0;background:{CREAM}'></div>
<div class='abs' style='top:0;left:0;width:1080px;height:600px;background:linear-gradient(200deg,{GRN},{GRN2})'></div>
<div class='abs' style='top:0;left:0;width:540px;height:600px;overflow:hidden;clip-path:polygon(0 0,86% 0,100% 100%,0 100%)'><img src='{P("bh_gardener_ref.jpg")}' style='width:100%;height:100%;object-fit:cover;object-position:40% 40%;transform:scaleX(-1)'></div>
<div class='abs' style='top:0;left:490px;width:120px;height:600px;clip-path:polygon(0 0,30% 0,100% 100%,70% 100%);background:{LIME}'></div>
<div class='abs' style='top:24px;right:30px;background:#fff;border-radius:14px;padding:2px 12px'>{logo_img('logo-horizontal-light', 'width:250px;height:64px;object-position:right')}</div>
<div class='abs' style='top:24px;left:30px'>{flag_bh(120)}</div>
<div class='abs' style='top:420px;left:30px;width:130px;height:160px;border-radius:65px 65px 14px 14px;overflow:hidden;border:5px solid #fff;box-shadow:0 12px 24px #0006'><img src='{P("bh_wtc_ref.jpg")}' style='width:100%;height:100%;object-fit:cover;object-position:center 30%'></div>
<div class='abs' style='top:104px;right:40px;width:440px'>
 <div style='display:inline-block;background:{RED};border-radius:8px;padding:0 18px'>{T('فوری ضرورت برائے بحرین', 28, '#fff', 'font-weight:700', 1.7)}</div>
 {T('پروفیشنل', 70, '#fff', 'font-weight:700;margin-top:14px', 1.8)}
 {T('گارڈنر / مالی', 70, LIME, 'font-weight:700;margin-top:4px', 1.8)}
 <div style='font:400 26px Anton;color:#fff;letter-spacing:3px;direction:ltr;text-align:right;margin-top:6px;white-space:nowrap'>GARDENER · BAHRAIN</div>
 <div style='display:inline-flex;align-items:center;gap:10px;margin-top:12px;background:{LIME};border-radius:12px;padding:0 16px'>{icon('plane', 26, INK, 2.3)}{T('ٹکٹ اور پروٹیکٹر شامل', 26, INK, 'font-weight:700', 1.7)}</div></div>

<div class='abs' style='top:612px;left:30px;right:30px;display:flex;gap:16px'>{tiles}</div>

<div class='abs' style='top:860px;right:30px;width:640px'>
 {T('شرائط', 34, GRN, 'font-weight:700', 1.7)}{req_li}
 <div style='display:flex;align-items:center;gap:10px;margin-top:14px;background:{RED};border-radius:12px;padding:2px 16px'>
  <svg width='26' height='26' viewBox='0 0 24 24'><circle cx='12' cy='12' r='11' fill='#fff'/><path d='M6 12h12' stroke='{RED}' stroke-width='3.5' stroke-linecap='round'/></svg>{T('غیر ہنرمند امیدوار قابلِ قبول نہیں', 24, '#fff', 'font-weight:700', 1.75)}</div></div>
<div class='abs' style='top:870px;left:30px;width:340px;height:240px;border-radius:20px;overflow:hidden;border:5px solid #fff;box-shadow:0 12px 24px #0F3F2240'><img src='{P("bh_garden_ref.jpg")}' style='width:100%;height:100%;object-fit:cover'></div>

<div class='abs' style='top:1136px;left:30px;right:30px;height:52px;border-radius:12px;background:{LIME};display:flex;align-items:center;justify-content:center;gap:10px'>{icon('doc', 24, INK, 2.3)}{T(f"اپنی {N('CV')} اور کام کی ویڈیوز واٹس ایپ کریں", 24, INK, 'font-weight:700', 1.7)}</div>
<div class='abs' style='top:1196px;left:0;width:1080px;height:154px;background:linear-gradient(100deg,{GRN2},{GRN})'></div>
<div class='abs' style='top:1210px;left:30px;right:30px;display:grid;grid-template-columns:auto auto auto;justify-content:space-between;gap:6px 0;direction:ltr'>{nums}</div>
<div class='abs' style='top:1296px;left:30px;right:30px;display:flex;justify-content:space-between;align-items:center'>
 {T('* تقریباً، موجودہ ریٹ کے مطابق', 15, '#BFD9C4', 'font-weight:700', 1.5)}
 <span style='display:flex;align-items:center;gap:8px;direction:ltr'>{icon('mail', 22, LIME, 2)}<span style='font:800 21px Archivo;color:#fff'>{EMAIL}</span></span></div>
</div>"""
    return (f"<!doctype html><html lang='ur' dir='rtl'><head><meta charset='utf-8'><style>{font_css()}html,body{{margin:0;width:1080px;height:1350px;overflow:hidden}}"
            f".abs{{position:absolute}}.t{{font-family:'Nastaliq',serif}}.num{{font-family:'Anton','Nastaliq',sans-serif;direction:ltr;unicode-bidi:isolate;display:inline-block;letter-spacing:.5px}}</style></head>"
            f"<body><div style='position:relative;width:1080px;height:1350px;overflow:hidden;background:{CREAM}'>{body}</div></body></html>")


if __name__ == "__main__":
    print(render(build(), "RS-Links-Bahrain-Professional-Gardener-Urdu.png"))
