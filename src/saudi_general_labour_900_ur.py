"""Saudi Arabia — General Labour (900 SAR), Urdu (2026-12-22). Converted from another agency's ad (content only;
Riyadh/workers photo cropped from it). Partner: Shoukat bhai (sheet only). Facts: well-known Saudi company, large
numbers; general labour (construction worker); salary 900 SAR; duty 8 hours + overtime; age 21–35; contract 2 years;
accommodation, medical, transport, iqama by company; other benefits per Saudi labour law. Dropped: instant visa /
instant departure / Islamabad wakala / visa in 2 days, total expenses 265k (cost), self-selection line, NewTech/etkamil
code. No RS Links name or logo (user rule 2026-12-20).
Design: "desert gold sunset" — warm sand-to-amber page with sun disc, big Riyadh+workers photo in an angled frame,
deep green title slab with gold edge, huge gold salary medallion, green-bordered fact list, white benefit chips."""
from common import PHONES, PHOTOS, flag, font_css, icon, render, whatsapp_icon

GRN, GRN2, GOLD, GOLD2, SAND, AMB, INK = "#0B6B3A", "#064A27", "#E3A21A", "#FFD36A", "#FFF4DE", "#F7C873", "#143322"
EMAIL = "hr@rslinksconsultants.com"
N = lambda v: f"<span class='num'>{v}</span>"
T = lambda s, px, c, extra="", lh=1.8: f"<div class='t' style='font-size:{px}px;color:{c};line-height:{lh};{extra}'>{s}</div>"


def build():
    P = lambda f: (PHOTOS / f).as_uri()
    facts = [("clock", "ڈیوٹی", f"{N(8)} گھنٹے + اوور ٹائم"), ("user", "عمر", f"{N(21)} سے {N(35)} سال"), ("calendar", "معاہدہ", f"{N(2)} سال")]
    fl = "".join(f"<div style='display:flex;align-items:center;gap:14px;background:#fff;border-radius:16px;height:88px;padding:0 18px;border-right:8px solid {GRN};box-shadow:0 8px 16px #14332218'>"
                 f"<span style='width:60px;height:60px;border-radius:14px;background:{GRN};display:flex;align-items:center;justify-content:center;flex:none'>{icon(ic, 28, GOLD2, 2.3)}</span>"
                 f"{T(a + ':', 32, '#6A5A3A', 'font-weight:700', 1.7)}{T(b, 38, INK, 'font-weight:700', 1.7)}</div>" for ic, a, b in facts)
    ben = [("home", "رہائش"), ("medical", "میڈیکل"), ("bus", "ٹرانسپورٹ"), ("idcard", "اقامہ")]
    bl = "".join(f"<div style='flex:1;background:linear-gradient(160deg,{GRN},{GRN2});border-radius:18px;height:160px;display:flex;flex-direction:column;align-items:center;justify-content:center;border-bottom:5px solid {GOLD}'>"
                 f"{icon(ic, 42, GOLD2, 2.2)}<div style='height:48px;display:flex;align-items:center'>{T(t, 32, '#fff', 'font-weight:700', 1.5)}</div><div style='height:30px;display:flex;align-items:center;margin-top:6px'>{T('بذمہ کمپنی', 22, '#CFE8D8', 'font-weight:700', 1.4)}</div></div>" for ic, t in ben)
    nums = "".join(f"<div style='display:flex;align-items:center;gap:8px'>{whatsapp_icon(30)}<span style='font:400 28px Anton;color:#fff;letter-spacing:.5px'>{n}</span></div>" for n in PHONES)
    body = f"""<div dir='rtl'>
<div class='abs' style='inset:0;background:linear-gradient(180deg,{AMB} 0%,#FFE3A8 30%,{SAND} 60%,#FFFFFF 100%)'></div>
<div class='abs' style='top:-140px;left:-120px;width:520px;height:520px;border-radius:50%;background:radial-gradient(circle,#FFF2C2 0%,#FFD36A88 40%,transparent 70%)'></div>
<svg class='abs' style='top:470px;left:0' width='1080' height='120'><path d='M0 80 C 200 20, 420 110, 640 60 S 960 30, 1080 70 V120 H0Z' fill='#F3D9A4' opacity='.6'/></svg>
<div class='abs' style='top:28px;right:30px;display:flex;align-items:center;gap:14px;direction:ltr'>{flag('saudi', 110, True, 'sagl9')}</div>
<div class='abs' style='top:40px;left:30px;width:420px;height:520px;padding:8px;background:linear-gradient(160deg,{GOLD2},{GOLD});clip-path:polygon(0 0,100% 4%,100% 100%,0 96%);box-shadow:0 20px 36px #0005'>
 <div style='width:100%;height:100%;clip-path:polygon(0 0,100% 4%,100% 100%,0 96%);overflow:hidden'><img src='{P("sa_riyadh_workers_ref.jpg")}' style='width:100%;height:100%;object-fit:cover;object-position:center 40%'></div></div>
<div class='abs' style='top:110px;right:40px;width:580px'>
 <div style='display:inline-block;background:{GRN};border-radius:10px;padding:0 22px;border:3px solid {GOLD}'>{T('فوری ضرورت برائے سعودی عرب', 36, '#fff', 'font-weight:700', 1.7)}</div>
 {T('مشہور و معروف سعودی کمپنی کو بڑی تعداد میں', 28, '#6A4A10', 'font-weight:700;margin-top:10px', 1.7)}
 <div style='margin-top:6px;background:linear-gradient(90deg,{GRN2},{GRN});border-radius:22px;padding:0 26px;border-bottom:7px solid {GOLD};box-shadow:0 14px 26px #0B6B3A55'>
  {T('جنرل لیبر', 120, GOLD2, 'font-weight:700;text-align:center;text-shadow:0 6px 0 #04331A', 1.6)}</div>
 <div style='font:400 28px Anton;color:{GRN2};letter-spacing:6px;direction:ltr;text-align:center;margin-top:30px'>GENERAL LABOUR · KSA</div></div>

<div class='abs' style='top:556px;left:40px;width:300px;height:300px;border-radius:50%;background:radial-gradient(circle at 35% 30%,#FFF1BE,{GOLD2} 45%,{GOLD} 80%);border:8px solid #fff;box-shadow:0 18px 34px #0005;display:flex;flex-direction:column;align-items:center;justify-content:center'>
 {T('تنخواہ', 30, INK, 'font-weight:700', 1.5)}<div style='font:400 120px Anton;color:{GRN2};line-height:1'>900</div>{T('سعودی ریال', 26, INK, 'font-weight:700', 1.5)}</div>
<div class='abs' style='top:560px;right:40px;width:640px;display:flex;flex-direction:column;gap:10px'>{fl}</div>

<div class='abs' style='top:862px;left:40px;right:40px;text-align:center'>{T('کمپنی کی جانب سے سہولیات', 36, GRN2, 'font-weight:700', 1.7)}</div>
<div class='abs' style='top:930px;left:40px;right:40px;display:flex;gap:14px'>{bl}</div>
<div class='abs' style='top:1100px;left:20px;right:20px;text-align:center'>{T(f"دیگر مراعات لیبر لاء کے مطابق · ابھی واٹس ایپ کریں!", 30, '#6A4A10', 'font-weight:700', 1.8)}</div>

<div class='abs' style='top:1184px;left:0;width:1080px;height:166px;background:linear-gradient(100deg,{GRN2},{GRN})'></div>
<div class='abs' style='top:1178px;left:0;width:1080px;height:6px;background:{GOLD}'></div>
<div class='abs' style='top:1214px;left:60px;right:60px;display:flex;flex-wrap:wrap;justify-content:center;gap:18px 50px;direction:ltr'>{nums}</div>
</div>"""
    return (f"<!doctype html><html lang='ur' dir='rtl'><head><meta charset='utf-8'><style>{font_css()}html,body{{margin:0;width:1080px;height:1350px;overflow:hidden}}"
            f".abs{{position:absolute}}.t{{font-family:'Nastaliq',serif}}.num{{font-family:'Anton','Nastaliq',sans-serif;direction:ltr;unicode-bidi:isolate;display:inline-block;letter-spacing:.5px}}</style></head>"
            f"<body><div style='position:relative;width:1080px;height:1350px;overflow:hidden;background:{SAND}'>{body}</div></body></html>")


if __name__ == "__main__":
    print(render(build(), "Saudi-General-Labour-900-Urdu.png"))
