"""Saudi Arabia — Mali cum Garden Cleaner, Urdu (2026-12-18). Converted from Gilgit Baltistan OEP's ad (content only;
photos cropped from it at user request). Facts: well-known company; mali cum garden cleaner; salary 500 + 200 SAR;
duty 8 hours + overtime; accommodation, medical, transport by company; education middle / matric; age 21–45; work:
cleaning gardens & parks of the Diplomatic Enclave and looking after the nursery area; landscape-worker NAVTCC
(trade test) required (user corrected 'NewTech' to NAVTCC). Ticket & protector included; medical and NAVTCC
arranged by candidate. Dropped: other agency's name and numbers. All six RS Links numbers.
Design: "fresh lawn" — light mint-to-white page with soft leaf shapes, Riyadh skyline strip, big worker photo in a
rounded leaf-shaped frame, deep green Nastaliq title on a sun-yellow brush, red salary ribbon, six round icon tiles,
work-description card, green footer."""
from common import PHONES, PHOTOS, flag, font_css, icon, logo_img, render, whatsapp_icon

GRN, GRN2, MINT, YEL, RED, INK = "#0E7A3E", "#075A2C", "#E6F6EA", "#FFD23F", "#D62E2E", "#0F3B22"
EMAIL = "hr@rslinksconsultants.com"
N = lambda v: f"<span class='num'>{v}</span>"
T = lambda s, px, c, extra="", lh=1.8: f"<div class='t' style='font-size:{px}px;color:{c};line-height:{lh};{extra}'>{s}</div>"


def leaves():
    sh = [(70, 560, 120, -30, .10), (1000, 820, 150, 40, .08), (520, 1120, 90, 15, .07), (980, 170, 100, -50, .09), (60, 1000, 110, 60, .08)]
    s = "".join(f"<path transform='translate({x} {y}) rotate({r}) scale({k / 100})' d='M0 -100 C 60 -60, 60 60, 0 100 C -60 60, -60 -60, 0 -100Z' fill='{GRN}' opacity='{o}'/>" for x, y, k, r, o in sh)
    return f"<svg width='1080' height='1350' style='position:absolute;inset:0'>{s}</svg>"


def build():
    P = lambda f: (PHOTOS / f).as_uri()
    tiles = [("clock", "ڈیوٹی", f"{N(8)} گھنٹے + اوور ٹائم"), ("home", "رہائش", "کمپنی دے گی"), ("medical", "میڈیکل", "کمپنی دے گی"),
             ("bus", "ٹرانسپورٹ", "کمپنی دے گی"), ("doc", "تعلیم", "مڈل / میٹرک"), ("user", "عمر", f"{N(21)} سے {N(45)} سال")]
    tl = "".join(f"<div style='background:#fff;border-radius:20px;border:2px solid #CDEBD5;box-shadow:0 10px 20px #0E7A3E1f;display:flex;flex-direction:column;align-items:center;justify-content:center;padding:6px 4px'>"
                 f"<span style='width:62px;height:62px;border-radius:50%;background:linear-gradient(135deg,{GRN},{GRN2});display:flex;align-items:center;justify-content:center'>{icon(ic, 32, YEL, 2.2)}</span>"
                 f"{T(a, 24, GRN2, 'font-weight:700;margin-top:8px', 1.9)}{T(b, 21, INK, 'font-weight:700;white-space:nowrap;margin-top:6px', 1.9)}</div>" for ic, a, b in tiles)
    nums = "".join(f"<div style='display:flex;align-items:center;gap:8px'>{whatsapp_icon(30)}<span style='font:400 28px Anton;color:#fff;letter-spacing:.5px'>{n}</span></div>" for n in PHONES)
    body = f"""<div dir='rtl'>
<div class='abs' style='inset:0;background:linear-gradient(180deg,#D7EEFF 0%,{MINT} 30%,#FFFFFF 70%,{MINT} 100%)'></div>
{leaves()}

<div class='abs' style='top:22px;right:30px;background:#fff;border-radius:14px;padding:2px 12px;box-shadow:0 6px 14px #0002'>{logo_img('logo-horizontal-light', 'width:250px;height:64px;object-position:right')}</div>
<div class='abs' style='top:24px;left:30px;filter:drop-shadow(0 6px 10px #0004)'>{flag('saudi', 120, True, 'samg')}</div>
<div class='abs' style='top:112px;right:40px;width:620px'>
 <div style='display:inline-block;background:{RED};border-radius:10px;padding:0 22px;transform:rotate(-1.5deg);box-shadow:0 8px 16px #D62E2E44'>{T('فوری ضرورت برائے سعودی عرب', 32, '#fff', 'font-weight:700', 1.7)}</div>
 {T('مشہور و معروف کمپنی کے لیے', 25, GRN2, 'font-weight:700;margin-top:8px', 1.7)}
 <div style='position:relative;margin-top:6px'>
  <svg style='position:absolute;top:30px;right:-20px' width='640' height='150' viewBox='0 0 400 80' preserveAspectRatio='none'><path d='M4 30 Q40 6 120 14 T260 10 T396 22 L392 58 Q300 74 200 66 T40 72 Q10 64 4 30Z' fill='{YEL}'/></svg>
  <div style='position:relative'>{T('مالی کم گارڈن کلینر', 82, GRN2, 'font-weight:700', 1.8)}</div></div>
 <div style='font:400 28px Anton;color:{GRN};letter-spacing:5px;direction:ltr;text-align:right;margin-top:18px'>GARDENER CUM CLEANER · KSA</div>
 <div style='display:inline-flex;align-items:center;gap:16px;margin-top:16px;background:linear-gradient(90deg,{RED},#B61E1E);border-radius:16px;padding:6px 26px;box-shadow:0 12px 24px #D62E2E55'>
  {T('سیلری', 34, '#fff', 'font-weight:700', 1.6)}<span style='font:400 72px Anton;color:#fff;line-height:1;direction:ltr'>500 <span style='color:{YEL}'>+</span> 200</span>{T('ریال', 30, YEL, 'font-weight:700', 1.6)}</div></div>
<div class='abs' style='top:120px;left:36px;width:330px;height:470px;border-radius:165px 165px 26px 26px;padding:8px;background:linear-gradient(160deg,{YEL},{GRN});box-shadow:0 22px 40px #0F3B2244'>
 <div style='width:100%;height:100%;border-radius:157px 157px 20px 20px;overflow:hidden;border:5px solid #fff;box-sizing:border-box'><img src='{P("sa_landscape_worker_ref.jpg")}' style='width:100%;height:100%;object-fit:cover;object-position:center 30%'></div></div>
<div class='abs' style='top:520px;left:250px;width:170px;height:130px;border-radius:16px;overflow:hidden;border:5px solid #fff;transform:rotate(5deg);box-shadow:0 12px 22px #0005'><img src='{P("bh_gardener_ref.jpg")}' style='width:100%;height:100%;object-fit:cover;object-position:40% 40%'></div>

<div class='abs' style='top:670px;left:30px;right:30px;height:214px;display:grid;grid-template-columns:repeat(6,1fr);gap:10px'>{tl}</div>

<div class='abs' style='top:902px;left:30px;right:30px;border-radius:20px;background:#fff;border-right:10px solid {GRN};box-shadow:0 10px 22px #0E7A3E22;padding:14px 26px'>
 <div style='display:flex;align-items:center;gap:12px'>{icon('check', 30, GRN, 2.6)}{T('کام کی نوعیت', 28, GRN, 'font-weight:700', 1.8)}</div>
 {T('ڈپلومیٹک انکلیو کے گارڈنز اور پارکوں کی صفائی اور نرسری ایریا کی دیکھ بھال', 26, INK, 'font-weight:700;margin-top:10px', 1.9)}</div>
<div class='abs' style='top:1066px;left:30px;right:30px;height:62px;border-radius:16px;background:linear-gradient(90deg,{GRN2},{GRN});display:flex;align-items:center;justify-content:center;gap:12px'>{icon('idcard', 30, YEL, 2.3)}{T(f"لینڈ اسکیپ ورکر کا {N('NAVTCC')} (ٹریڈ ٹیسٹ) لازمی", 27, '#fff', 'font-weight:700;margin-top:-6px', 1.7)}</div>
<div class='abs' style='top:1134px;left:30px;right:30px;height:50px;border-radius:14px;background:{YEL};display:flex;align-items:center;justify-content:center;gap:10px'>{icon('plane', 26, INK, 2.3)}{T(f"ٹکٹ اور پروٹیکٹر شامل · میڈیکل اور {N('NAVTCC')} امیدوار خود کروائے گا", 24, INK, 'font-weight:700;white-space:nowrap;margin-top:-6px', 1.6)}</div>

<div class='abs' style='top:1196px;left:0;width:1080px;height:154px;background:linear-gradient(100deg,{GRN2},{GRN})'></div>
<div class='abs' style='top:1190px;left:0;width:1080px;height:6px;background:{YEL}'></div>
<div class='abs' style='top:1210px;left:30px;right:30px;display:grid;grid-template-columns:auto auto auto;justify-content:space-between;gap:8px 0;direction:ltr'>{nums}</div>
<div class='abs' style='top:1304px;left:0;right:0;display:flex;justify-content:center;align-items:center;gap:10px;direction:ltr'>{icon('mail', 22, YEL, 2)}<span style='font:800 22px Archivo;color:#fff'>{EMAIL}</span></div>
</div>"""
    return (f"<!doctype html><html lang='ur' dir='rtl'><head><meta charset='utf-8'><style>{font_css()}html,body{{margin:0;width:1080px;height:1350px;overflow:hidden}}"
            f".abs{{position:absolute}}.t{{font-family:'Nastaliq',serif}}.num{{font-family:'Anton','Nastaliq',sans-serif;direction:ltr;unicode-bidi:isolate;display:inline-block;letter-spacing:.5px}}</style></head>"
            f"<body><div style='position:relative;width:1080px;height:1350px;overflow:hidden;background:{MINT}'>{body}</div></body></html>")


if __name__ == "__main__":
    print(render(build(), "RS-Links-Saudi-Mali-Garden-Cleaner-Urdu.png"))
