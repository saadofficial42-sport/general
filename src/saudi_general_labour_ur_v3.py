"""Saudi Arabia — General Labour, Urdu v3 (user: lighter background). Based on v2 (2026-12-16). User: v1 'not a good ad — need more graphics and styles'.
Same facts as saudi_general_labour_ur.py; five numbers only (no +92 348 5158069).
Design: "gold industrial burst" — royal-blue page with light rays, gold brush strokes and a glowing refinery skyline,
folded ribbon banner, 3D gold gradient title, tilted gold-framed worker photo + overlapping team polaroid, rotated
gold starburst salary badge, colour-header fact cards (like a notice board), orange/blue edu/age cards, angled footer."""
import math

from common import PHONES, PHOTOS, flag, font_css, icon, logo_img, render, whatsapp_icon

BL, BL2, BL3, GOLD, GOLD2, OR, GRN, RED, INK = "#0E3A8C", "#082560", "#04163D", "#F2B21B", "#FFE07A", "#F57C1F", "#0B6B3A", "#D62A2A", "#0B1E45"
EMAIL = "hr@rslinksconsultants.com"
NUMS5 = [p for p in PHONES if p != "+92 348 5158069"]
N = lambda v: f"<span class='num'>{v}</span>"
T = lambda s, px, c, extra="", lh=1.8: f"<div class='t' style='font-size:{px}px;color:{c};line-height:{lh};{extra}'>{s}</div>"


def rays():
    s = "".join(f"<polygon points='540,-60 {540 + 1400 * math.cos(math.radians(a)):.0f},{-60 + 1400 * math.sin(math.radians(a)):.0f} {540 + 1400 * math.cos(math.radians(a + 5)):.0f},{-60 + 1400 * math.sin(math.radians(a + 5)):.0f}' fill='#2C64D8' opacity='.05'/>" for a in range(10, 175, 12))
    return f"<svg width='1080' height='1350' style='position:absolute;inset:0'>{s}</svg>"


def burst(size):
    c = size / 2
    pts = " ".join(f"{c + (c if i % 2 == 0 else c * .86) * math.cos(math.radians(i * 7.5)):.1f},{c + (c if i % 2 == 0 else c * .86) * math.sin(math.radians(i * 7.5)):.1f}" for i in range(48))
    return (f"<svg width='{size}' height='{size}' style='position:absolute;inset:0;filter:drop-shadow(0 16px 24px #0009)'><defs><radialGradient id='sg' cx='.35' cy='.3' r='.85'>"
            f"<stop offset='0' stop-color='#FFF4C2'/><stop offset='.5' stop-color='{GOLD2}'/><stop offset='1' stop-color='{GOLD}'/></radialGradient></defs>"
            f"<polygon points='{pts}' fill='url(#sg)' stroke='#fff' stroke-width='5'/></svg>")


def refinery(col):
    s = ""
    for x, tw, th in [(20, 30, 230), (80, 22, 170), (130, 36, 270), (200, 22, 160), (260, 30, 210), (760, 26, 200), (820, 38, 260), (890, 22, 170), (950, 32, 230), (1020, 24, 180)]:
        s += f"<rect x='{x}' y='{300 - th}' width='{tw}' height='{th}' fill='{col}'/>" + "".join(f"<rect x='{x - 6}' y='{300 - th + k}' width='{tw + 12}' height='5' fill='{col}'/>" for k in range(18, th, 44))
    for x in (380, 480, 580, 680):
        s += f"<rect x='{x - 40}' y='180' width='80' height='120' fill='{col}'/><ellipse cx='{x}' cy='180' rx='40' ry='14' fill='{col}'/>"
    s += f"<rect x='0' y='280' width='1080' height='20' fill='{col}'/><path d='M0 250 H1080' stroke='{col}' stroke-width='6'/>"
    return f"<svg width='1080' height='300' style='display:block'>{s}</svg>"


def brush(w, h, col, op):
    return (f"<svg width='{w}' height='{h}' viewBox='0 0 400 80' preserveAspectRatio='none' style='display:block'>"
            f"<path d='M4 30 Q40 6 120 14 T260 10 T396 22 L392 58 Q300 74 200 66 T40 72 Q10 64 4 30Z' fill='{col}' opacity='{op}'/></svg>")


def build():
    P = lambda f: (PHOTOS / f).as_uri()
    card = lambda ic, head, body, hc: (f"<div style='flex:1;border-radius:18px;overflow:hidden;background:#fff;box-shadow:0 12px 22px #0E3A8C33;border:1.5px solid #D6E2F5'>"
                                       f"<div style='background:linear-gradient(90deg,{hc},{hc}cc);height:62px;display:flex;align-items:center;justify-content:center;gap:10px'>{icon(ic, 28, '#fff', 2.3)}{T(head, 26, '#fff', 'font-weight:700', 1.6)}</div>"
                                       f"<div style='height:84px;display:flex;align-items:center;justify-content:center'>{body}</div></div>")
    co = T('کمپنی دے گی', 28, INK, 'font-weight:700', 1.7)
    cards = (card('clock', 'ڈیوٹی', f"<div style='display:flex;align-items:center;gap:8px'><span style='font:400 52px Anton;color:{RED}'>11</span>{T('گھنٹے', 30, INK, 'font-weight:700', 1.6)}</div>", BL) +
             card('home', 'رہائش', co, BL) + card('medical', 'میڈیکل', co, BL) + card('bus', 'ٹرانسپورٹ', co, BL))
    nums = "".join(f"<div style='display:flex;align-items:center;gap:8px'>{whatsapp_icon(34)}<span style='font:400 31px Anton;color:#fff;letter-spacing:.5px'>{n}</span></div>" for n in NUMS5)
    body = f"""<div dir='rtl'>
<div class='abs' style='inset:0;background:linear-gradient(180deg,#CFE5FF 0%,#EAF4FF 40%,#FFFFFF 75%,#F3F7FD 100%)'></div>
{rays()}
<div class='abs' style='top:300px;left:0;opacity:.55'>{refinery('#0E3A8C40')}</div>
<div class='abs' style='top:560px;left:0;width:1080px;height:40px;background:linear-gradient(180deg,#0E3A8C22,transparent)'></div>
<div class='abs' style='top:140px;right:-40px;width:760px;opacity:.9'>{brush(760, 130, '#F2B21B', .35)}</div>
<div class='abs' style='top:22px;right:30px;background:#fff;border-radius:14px;padding:2px 12px;box-shadow:0 8px 16px #0006'>{logo_img('logo-horizontal-light', 'width:240px;height:62px;object-position:right')}</div>
<div class='abs' style='top:24px;left:30px;filter:drop-shadow(0 6px 10px #0008)'>{flag('saudi', 120, True, 'sagl2')}</div>

<div class='abs' style='top:108px;right:60px'>
 <div style='position:relative;display:inline-block;background:linear-gradient(180deg,#E53935,{RED});padding:0 34px;clip-path:polygon(0 0,100% 0,96% 50%,100% 100%,0 100%,4% 50%);box-shadow:0 8px 16px #0006'>{T('فوری ضرورت برائے سعودی عرب', 34, '#fff', 'font-weight:700', 1.7)}</div></div>
<div class='abs' style='top:160px;right:50px;width:620px;text-align:right'>
 <div class='t' style='font-size:128px;line-height:1.75;font-weight:700;color:{BL};text-shadow:0 4px 0 {GOLD},0 12px 24px #0E3A8C55'>جنرل لیبر</div></div>
<div class='abs' style='top:412px;right:60px'><span style='display:inline-block;background:{GOLD};padding:0 22px;border-radius:8px;transform:rotate(-1.5deg)'>{T('سعودی عرب کے بڑے انڈسٹریل پراجیکٹ کے لیے', 26, INK, 'font-weight:700', 1.75)}</span></div>
<div class='abs' style='top:490px;right:64px;font:400 28px Anton;color:{BL};letter-spacing:5px;direction:ltr'>GENERAL LABOUR · SAUDI ARABIA</div>

<div class='abs' style='top:130px;left:44px;width:330px;height:410px;padding:9px;background:linear-gradient(135deg,{GOLD2},{GOLD},#B87A00);border-radius:22px;transform:rotate(-4deg);box-shadow:0 24px 40px #0E3A8C55'>
 <div style='width:100%;height:100%;border-radius:15px;overflow:hidden'><img src='{P("rslinks_construction_engineer.png")}' style='width:100%;height:100%;object-fit:cover;object-position:center 25%'></div></div>


<div class='abs' style='top:616px;left:0;width:1080px;height:200px;background:linear-gradient(90deg,{BL}00,{BL}18 20%,{BL}18 80%,{BL}00)'></div>
<div class='abs' style='top:600px;right:70px;width:560px;height:230px;display:flex;flex-direction:column;justify-content:center;align-items:center'>
 <div style='background:{GRN};border:3px solid {GOLD};border-radius:999px;padding:0 34px'>{T('جنرل لیبر سیلری', 32, '#fff', 'font-weight:700', 1.65)}</div>
 <div style='font:400 128px Anton;color:{BL};line-height:1;direction:ltr;margin-top:6px;text-shadow:0 6px 0 {GOLD}'>1300 <span style='color:{RED}'>+</span> 300</div></div>
<div class='abs' style='top:610px;left:60px;width:250px;height:250px;transform:rotate(-10deg)'>{burst(250)}
 <div style='position:absolute;inset:0;display:flex;flex-direction:column;align-items:center;justify-content:center'>
  {T('ماہانہ', 26, INK, 'font-weight:700', 1.4)}<div style='font:400 58px Anton;color:{RED};line-height:1'>1600</div><div style='font:400 24px Anton;color:{INK};letter-spacing:3px'>SAR</div>{T('کل تنخواہ', 22, INK, 'font-weight:700', 1.5)}</div></div>

<div class='abs' style='top:880px;left:30px;right:30px;display:flex;gap:12px'>{cards}</div>

<div class='abs' style='top:1046px;left:30px;right:30px;display:flex;gap:14px'>
 <div style='flex:1;border-radius:18px;overflow:hidden;background:#fff;display:flex;box-shadow:0 10px 20px #0E3A8C2a;border:1.5px solid #D6E2F5'><div style='width:190px;background:linear-gradient(135deg,{OR},#E0600B);display:flex;align-items:center;justify-content:center'>{T('تعلیم', 34, '#fff', 'font-weight:700', 1.6)}</div><div style='flex:1;display:flex;align-items:center;justify-content:center'>{T('مڈل / میٹرک', 36, INK, 'font-weight:700', 1.7)}</div></div>
 <div style='flex:1;border-radius:18px;overflow:hidden;background:#fff;display:flex;box-shadow:0 10px 20px #0E3A8C2a;border:1.5px solid #D6E2F5'><div style='width:190px;background:linear-gradient(135deg,{BL},{BL2});display:flex;align-items:center;justify-content:center'>{T('عمر', 34, '#fff', 'font-weight:700', 1.6)}</div><div style='flex:1;display:flex;align-items:center;justify-content:center;gap:10px'>{T(f"<span style='font:400 46px Anton;color:{RED}'>21</span> سے <span style='font:400 46px Anton;color:{RED}'>35</span> سال", 32, INK, 'font-weight:700', 1.7)}</div></div></div>

<div class='abs' style='top:1166px;left:0;width:1080px;height:184px;background:{BL3}'></div>
<div class='abs' style='top:1166px;left:0;width:1080px;height:184px;background:linear-gradient(100deg,{GRN} 0%,#05452A 34%,transparent 34.2%)'></div>
<div class='abs' style='top:1160px;left:0;width:1080px;height:7px;background:linear-gradient(90deg,{GOLD},{GOLD2},{GOLD})'></div>
<div class='abs' style='top:1190px;left:30px;width:320px;text-align:center'>{T('ابھی رابطہ کریں!', 44, GOLD2, 'font-weight:700', 1.55)}{T(f"اپنی {N('CV')} واٹس ایپ کریں", 24, '#fff', 'font-weight:700', 1.6)}</div>
<div class='abs' style='top:1184px;left:400px;right:30px;display:grid;grid-template-columns:auto auto;justify-content:space-between;gap:8px 0;direction:ltr'>{nums}
 <div style='display:flex;align-items:center;gap:8px'>{icon('mail', 26, GOLD2, 2)}<span style='font:800 19px Archivo;color:#fff'>{EMAIL}</span></div></div>
</div>"""
    return (f"<!doctype html><html lang='ur' dir='rtl'><head><meta charset='utf-8'><style>{font_css()}html,body{{margin:0;width:1080px;height:1350px;overflow:hidden}}"
            f".abs{{position:absolute}}.t{{font-family:'Nastaliq',serif}}.num{{font-family:'Anton','Nastaliq',sans-serif;direction:ltr;unicode-bidi:isolate;display:inline-block;letter-spacing:.5px}}</style></head>"
            f"<body><div style='position:relative;width:1080px;height:1350px;overflow:hidden;background:{BL2}'>{body}</div></body></html>")


if __name__ == "__main__":
    print(render(build(), "RS-Links-Saudi-General-Labour-Industrial-v3-Urdu.png"))
