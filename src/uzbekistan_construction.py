"""Uzbekistan — construction company, 4 trades / 115 posts, English (2026-12-20). Converted from partner Mahinder's ad
(content only; photos cropped from it). Facts: leading construction company; CO2 welder 30 @ $750; electric welder 20
@ $600; mason 15 @ $550; general worker 50 @ $400; free accommodation; free food. Dropped: "B2 3-month visa then
1-year extension" (no-visa rule; noted in sheet/brief only), "DEMAND" stamp.
Design: "steel & spark" — warm white page, charcoal diagonal hero band with big welder+mason photo and orange spark
glow, turquoise Uzbek accent, four large salary cards (posts + USD + approx PKR), free accommodation/food pills,
Samarkand skyline strip, charcoal footer."""
from common import PHONES, PHOTOS, flag, font_css, icon, logo_img, render, whatsapp_icon

CH, CH2, OR, OR2, TQ, CREAM, INK = "#1E242C", "#12161B", "#F2701D", "#FFB255", "#1BA3B5", "#FBF8F3", "#1E242C"
EMAIL = "hr@rslinksconsultants.com"
JOBS = [("CO₂ Welder", "30", "750", "2,10,000"), ("Electric Welder", "20", "600", "1,68,000"), ("Mason", "15", "550", "1,54,000"), ("General Worker", "50", "400", "1,12,000")]


def build():
    P = lambda f: (PHOTOS / f).as_uri()
    cards = "".join(f"<div style='background:#fff;border-radius:22px;overflow:hidden;box-shadow:0 14px 28px #1E242C22;border:2px solid #EFE7DC'>"
                    f"<div style='background:linear-gradient(90deg,{CH},#2E3742);padding:10px 20px;display:flex;justify-content:space-between;align-items:center'>"
                    f"<span style='font:400 38px Anton;color:#fff;letter-spacing:1px'>{t}</span><span style='background:{TQ};color:#fff;font:800 19px Archivo;padding:4px 12px;border-radius:999px'>{q} POSTS</span></div>"
                    f"<div style='padding:8px 20px 10px;display:flex;align-items:baseline;justify-content:space-between'><span style='font:400 70px Anton;color:{OR};line-height:1'>${s}</span>"
                    f"<span style='text-align:right'><span style='font:800 15px Archivo;color:#7A7268;display:block;letter-spacing:2px'>PER MONTH</span><span style='font:800 19px Archivo;color:{INK}'>≈ PKR {pk}*</span></span></div></div>" for t, q, s, pk in JOBS)
    nums = "".join(f"<div style='display:flex;align-items:center;gap:8px'>{whatsapp_icon(30)}<span style='font:400 28px Anton;color:#fff;letter-spacing:.5px'>{n}</span></div>" for n in PHONES)
    pill = lambda ic, t: f"<div style='flex:1;display:flex;align-items:center;justify-content:center;gap:14px;background:linear-gradient(90deg,{OR},{OR2});border-radius:18px;height:76px;box-shadow:0 10px 20px #F2701D44'>{icon(ic, 40, '#fff', 2.3)}<span style='font:400 38px Anton;color:#fff;letter-spacing:1px'>{t}</span></div>"
    body = f"""
<div class='abs' style='inset:0;background:{CREAM}'></div>
<div class='abs' style='top:0;left:0;width:1080px;height:520px;background:linear-gradient(160deg,{CH},{CH2});clip-path:polygon(0 0,100% 0,100% 82%,0 100%)'></div>
<div class='abs' style='top:0;right:0;width:600px;height:520px;clip-path:polygon(20% 0,100% 0,100% 82%,0 100%);overflow:hidden'><img src='{P("uz_welder_mason_ref.jpg")}' style='width:100%;height:100%;object-fit:cover;object-position:30% 40%'>
 <div style='position:absolute;inset:0;background:linear-gradient(90deg,{CH} 0%,{CH}00 30%)'></div></div>
<div class='abs' style='top:300px;right:280px;width:260px;height:260px;border-radius:50%;background:radial-gradient(circle,#FFB25555,transparent 65%)'></div>
<div class='abs' style='top:24px;left:30px;background:#fff;border-radius:14px;padding:2px 12px'>{logo_img('logo-horizontal-light', 'width:250px;height:64px;object-position:left')}</div>
<div class='abs' style='top:110px;left:40px;width:480px'>
 <div style='display:flex;align-items:center;gap:14px'>{flag('uzbekistan', 96, True, 'uzcn')}<span style='background:{OR};color:#fff;font:800 18px Archivo;letter-spacing:4px;padding:6px 14px;border-radius:6px'>URGENT HIRING</span></div>
 <div style='font:400 84px Anton;color:#fff;line-height:.95;letter-spacing:2px;margin-top:16px'>CONSTRUCTION<br>JOBS IN <span style='color:{TQ}'>UZBEKISTAN</span></div>
 <div style='font:700 22px Archivo;color:#C9D0D8;margin-top:12px'>Leading construction company · 115 posts</div></div>

<div class='abs' style='top:536px;left:30px;right:30px;display:grid;grid-template-columns:1fr 1fr;gap:14px'>{cards}</div>
<div class='abs' style='top:960px;left:30px;right:30px;display:flex;gap:16px'>{pill('home', 'FREE ACCOMMODATION')}{pill('food', 'FREE FOOD')}</div>
<div class='abs' style='top:1040px;left:0;width:1080px;height:132px;overflow:hidden'><img src='{P("uz_samarkand_strip_ref.jpg")}' style='width:100%;height:100%;object-fit:cover;object-position:center 60%'>
 <div style='position:absolute;inset:0;background:linear-gradient(180deg,{CREAM} 0%,{CREAM}00 35%)'></div>
 <div style='position:absolute;left:30px;bottom:12px;font:600 14px Archivo;color:#fff;text-shadow:0 1px 3px #000'>*PKR approx. at current USD rate</div></div>

<div class='abs' style='top:1172px;left:0;width:1080px;height:178px;background:linear-gradient(100deg,{CH2},{CH})'></div>
<div class='abs' style='top:1172px;left:0;width:1080px;height:6px;background:linear-gradient(90deg,{TQ},{OR},{TQ})'></div>
<div class='abs' style='top:1196px;left:30px;right:30px;display:grid;grid-template-columns:auto auto auto;justify-content:space-between;gap:10px 0'>{nums}</div>
<div class='abs' style='top:1296px;left:30px;right:30px;display:flex;justify-content:space-between;align-items:center'>
 <span style='font:400 28px Anton;color:{OR2};letter-spacing:1px'>SEND YOUR CV ON WHATSAPP</span>
 <span style='display:flex;align-items:center;gap:8px'>{icon('mail', 22, '#fff', 2)}<span style='font:800 21px Archivo;color:#fff'>{EMAIL}</span></span></div>"""
    return (f"<!doctype html><html lang='en'><head><meta charset='utf-8'><style>{font_css()}html,body{{margin:0;width:1080px;height:1350px;overflow:hidden}}"
            f".abs{{position:absolute}}</style></head>"
            f"<body><div style='position:relative;width:1080px;height:1350px;overflow:hidden;background:{CREAM}'>{body}</div></body></html>")


if __name__ == "__main__":
    print(render(build(), "RS-Links-Uzbekistan-Construction-115-Posts.png"))
