"""Bahrain — Professional Gardener, English (2026-12-01). Converted from another agency's ad (content only; photos
cropped from it at user request). Facts: skilled & experienced professional gardener; salary starting from BHD 120;
accommodation and food provided by the employer; must have professional gardening experience; skilled in plant care,
pruning, trimming, shaping; experienced in garden designing & landscaping; unskilled candidates not accepted; apply
with CV + working videos on WhatsApp. PKR shown as approx. (1 BHD ≈ 745 PKR).
Design: "garden path" — deep leaf-green page with lime accents, big gardener photo panel top-right with WTC inset,
red Bahrain serrated stripe, white title card, three lime-edged info tiles, requirements list beside a garden photo,
lime 'how to apply' strip, green footer."""
from common import PHONES, PHOTOS, font_css, icon, logo_img, render, whatsapp_icon

GRN, GRN2, LIME, RED, CREAM, INK = "#1F6B3A", "#0F3F22", "#A6D936", "#CE1126", "#F5FAF1", "#0F3F22"
EMAIL = "hr@rslinksconsultants.com"


def flag_bh(w=130):
    h = w * .6
    pts = " ".join(f"{w * .25 + (w * .07 if i % 2 else 0):.1f},{h * i / 10:.1f}" for i in range(11))
    return (f"<svg width='{w}' height='{h:.0f}' style='display:block;box-shadow:0 6px 12px #0005'><rect width='{w}' height='{h}' fill='{RED}'/>"
            f"<polygon points='0,0 {pts} 0,{h}' fill='#fff'/></svg>")


def build():
    P = lambda f: (PHOTOS / f).as_uri()
    info = [("money", "Monthly Salary", "From BHD 120", "≈ PKR 89,000*"), ("home", "Accommodation", "Provided", "by the employer"), ("food", "Food", "Provided", "by the employer")]
    tiles = "".join(f"<div style='flex:1;background:#fff;border-radius:20px;border-top:7px solid {LIME};padding:16px 10px;text-align:center;box-shadow:0 12px 24px #0F3F2230'>"
                    f"<span style='display:inline-flex;width:62px;height:62px;border-radius:50%;background:{GRN};align-items:center;justify-content:center'>{icon(ic, 32, LIME, 2.2)}</span>"
                    f"<div style='font:800 19px Archivo;color:#5A6B5F;margin-top:8px'>{a}</div><div style='font:400 40px Anton;color:{GRN};line-height:1.05'>{b}</div>"
                    f"<div style='font:700 16px Archivo;color:#5A6B5F'>{c}</div></div>" for ic, a, b, c in info)
    req = ["Professional gardening experience – must", "Skilled in plant care, pruning, trimming &amp; shaping", "Experienced in garden designing &amp; landscaping"]
    req_li = "".join(f"<div style='display:flex;align-items:flex-start;gap:12px;margin-top:12px'>{icon('check', 28, GRN, 2.8)}<span style='font:700 22px Archivo;color:{INK};line-height:1.3'>{r}</span></div>" for r in req)
    nums = "".join(f"<div style='display:flex;align-items:center;gap:8px'>{whatsapp_icon(30)}<span style='font:400 28px Anton;color:#fff;letter-spacing:.5px'>{n}</span></div>" for n in PHONES)
    body = f"""
<div class='abs' style='inset:0;background:{CREAM}'></div>
<div class='abs' style='top:0;left:0;width:1080px;height:600px;background:linear-gradient(160deg,{GRN},{GRN2})'></div>
<div class='abs' style='top:0;left:0;width:1080px;height:600px;background:radial-gradient(circle at 15% 85%,#A6D93633,transparent 45%)'></div>
<div class='abs' style='top:0;right:0;width:540px;height:600px;overflow:hidden;clip-path:polygon(14% 0,100% 0,100% 100%,0 100%)'><img src='{P("bh_gardener_ref.jpg")}' style='width:100%;height:100%;object-fit:cover;object-position:40% 40%'></div>
<div class='abs' style='top:0;left:470px;width:120px;height:600px;clip-path:polygon(70% 0,100% 0,30% 100%,0 100%);background:{LIME}'></div>
<div class='abs' style='top:24px;left:30px;background:#fff;border-radius:14px;padding:2px 12px'>{logo_img('logo-horizontal-light', 'width:250px;height:64px;object-position:left')}</div>
<div class='abs' style='top:24px;right:30px'>{flag_bh(120)}</div>
<div class='abs' style='top:130px;left:40px;width:450px'>
 <div style='display:inline-block;background:{RED};color:#fff;font:800 19px Archivo;letter-spacing:4px;padding:7px 16px;border-radius:6px'>WE ARE HIRING</div>
 <div style='font:400 88px Anton;color:#fff;line-height:.95;letter-spacing:1px;margin-top:14px'>PROFESSIONAL<br><span style='color:{LIME}'>GARDENER</span></div>
 <div style='font:400 52px Anton;color:#fff;letter-spacing:8px;margin-top:10px'>BAHRAIN</div>
 <div style='display:inline-flex;align-items:center;gap:10px;margin-top:16px;background:{LIME};border-radius:12px;padding:8px 16px'>{icon('plane', 26, INK, 2.3)}<span style='font:800 22px Archivo;color:{INK}'>Ticket &amp; Protector Included</span></div></div>
<div class='abs' style='top:420px;right:30px;width:130px;height:160px;border-radius:65px 65px 14px 14px;overflow:hidden;border:5px solid #fff;box-shadow:0 12px 24px #0006'><img src='{P("bh_wtc_ref.jpg")}' style='width:100%;height:100%;object-fit:cover;object-position:center 30%'></div>

<div class='abs' style='top:612px;left:30px;right:30px;display:flex;gap:16px'>{tiles}</div>

<div class='abs' style='top:870px;left:30px;width:600px'>
 <div style='font:400 32px Anton;color:{GRN};letter-spacing:1.5px'>REQUIREMENTS</div>{req_li}
 <div style='display:flex;align-items:center;gap:10px;margin-top:16px;background:{RED};border-radius:12px;padding:10px 16px'><svg width='24' height='24' viewBox='0 0 24 24'><circle cx='12' cy='12' r='11' fill='#fff'/><path d='M6 12h12' stroke='{RED}' stroke-width='3.5' stroke-linecap='round'/></svg><span style='font:800 21px Archivo;color:#fff'>Unskilled candidates will not be accepted</span></div></div>
<div class='abs' style='top:870px;right:30px;width:380px;height:250px;border-radius:20px;overflow:hidden;border:5px solid #fff;box-shadow:0 12px 24px #0F3F2240'><img src='{P("bh_garden_ref.jpg")}' style='width:100%;height:100%;object-fit:cover'></div>

<div class='abs' style='top:1136px;left:30px;right:30px;height:46px;border-radius:12px;background:{LIME};display:flex;align-items:center;justify-content:center;gap:10px;font:800 21px Archivo;color:{INK}'>{icon('doc', 24, INK, 2.3)}HOW TO APPLY: Send your CV + working videos on WhatsApp</div>
<div class='abs' style='top:1196px;left:0;width:1080px;height:154px;background:linear-gradient(100deg,{GRN2},{GRN})'></div>
<div class='abs' style='top:1210px;left:30px;right:30px;display:grid;grid-template-columns:auto auto auto;justify-content:space-between;gap:6px 0'>{nums}</div>
<div class='abs' style='top:1300px;left:30px;right:30px;display:flex;justify-content:space-between;align-items:center'>
 <span style='font:600 14px Archivo;color:#BFD9C4'>*Approx. at current exchange rate</span>
 <span style='display:flex;align-items:center;gap:8px'>{icon('mail', 22, LIME, 2)}<span style='font:800 21px Archivo;color:#fff'>{EMAIL}</span></span></div>"""
    return (f"<!doctype html><html lang='en'><head><meta charset='utf-8'><style>{font_css()}html,body{{margin:0;width:1080px;height:1350px;overflow:hidden}}"
            f".abs{{position:absolute}}</style></head>"
            f"<body><div style='position:relative;width:1080px;height:1350px;overflow:hidden;background:{CREAM}'>{body}</div></body></html>")


if __name__ == "__main__":
    print(render(build(), "RS-Links-Bahrain-Professional-Gardener.png"))
