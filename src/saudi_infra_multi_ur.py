"""Saudi Arabia — infrastructure project, 31 positions, Urdu (2026-12-17). Converted from another agency's newspaper ad
(content only). Employer named at user request (2026-12-17): NESMA Infrastructure & Technology (name only, no logo). Duplicate rows merged
(civil supervisor, civil foreman, coating supervisor appear twice). Facts: duty 8 hours; contract 2 years;
accommodation, medical, transport by company; other benefits per local labour law; bring complete documents.
Dropped: instant visa / instant departure, "no agent/sub-agent in Pakistan", employer name/logo; interview dates
19–21 Dec 2026 (with delegation) added at user request.
Design: "blueprint board" — tall 1080x1620; navy header with orange urgency ribbon, blueprint-grid page, 4 photo strip,
two columns of four category boards (white rows, orange salary chips), navy facts bar, orange/navy footer."""
from pathlib import Path

from common import OUTPUT, PHONES, PHOTOS, _launch, flag, font_css, icon, logo_img, whatsapp_icon

NV, NV2, OR, OR2, BP, INK = "#0D2A4A", "#081B31", "#F26B1D", "#FF9A4D", "#E8F1FA", "#0D2A4A"
EMAIL = "hr@rslinksconsultants.com"
W, H = 1080, 1760
N = lambda v: f"<span class='num'>{v}</span>"
T = lambda s, px, c, extra="", lh=1.8: f"<div class='t' style='font-size:{px}px;color:{c};line-height:{lh};{extra}'>{s}</div>"
P = lambda a, b=None: f"{a} + {b}" if b else a
GROUPS = [
    ("مینجمنٹ اور انجینئرنگ", "user", [("پروجیکٹ مینیجر", "12,500 – 13,000"), ("سائٹ مینیجر", "10,000 – 13,000"), ("لیڈ انسٹرومنٹ انجینئر", "6,000 – 7,500"), ("انسٹرومنٹ انجینئر", "5,000 – 7,500")]),
    ("سپروائزرز اور فورمین", "check", [("سکیفولڈنگ سپروائزر", "3000 + 300"), ("انسٹرومنٹ سپروائزر", "3,000 – 4,000"), ("سول سپروائزر", "2700 + 300"), ("سول فورمین", "2700 + 300"),
                                     ("سروئیر (Surveyor)", "2700 + 300"), ("مکینیکل سپروائزر", "2,600 – 3,000"), ("انسٹرومنٹ فورمین", "2,600 – 3,000"), ("اسٹور کیپر", "2,500 – 2,800"),
                                     ("کوٹنگ سپروائزر", "2500 + 300"), ("پائپنگ سپروائزر", "2400 + 300"), ("پائپنگ فورمین", "2400 + 300")]),
    ("آپریٹرز اور ڈرائیورز", "bus", [("کرین آپریٹر (150 ٹن)", "1700 + 300"), ("بوب کیٹ آپریٹر", "1700 + 300"), ("بوم ٹرک آپریٹر", "1700 + 300"), ("ٹریلر ڈرائیور", "1700 + 300"), ("ایکسکیویٹر آپریٹر", "1200 + 300")]),
    ("ٹیکنیشنز اور ہنرمند", "gear", [("انسٹرومنٹ ٹیکنیشن", "1,500 – 1,700"), ("پائپ فٹر", "1400 + 300"), ("پائپ فیبریکیٹر", "1400 + 300"), ("کوٹر (Coater)", "1400 + 300"), ("کوٹنگ اپلیکیٹر", "1400 + 300"),
                                    ("لینڈ سروئیر", "1400 + 300"), ("6G ویلڈر", "1200 + 300"), ("ویلڈر", "1200 + 300"), ("شٹرنگ کارپینٹر", "1200 + 300"), ("میسن", "1200 + 300"), ("لیبر / پینٹر", "1200 + 300")]),
]


def board(title, ic, rows):
    r = "".join(f"<div style='display:flex;align-items:center;justify-content:space-between;height:47px;padding:0 14px;background:{'#fff' if i % 2 == 0 else '#F4F8FC'}'>"
                f"{T(n.replace('6G', N('6G')).replace('150', N('150')).replace('(Surveyor)', '').replace('(Coater)', ''), 21, INK, 'font-weight:700;white-space:nowrap;margin-top:-10px', 1.6)}"
                f"<span style='font:400 22px Anton;color:#fff;background:{OR};padding:1px 10px;border-radius:7px;direction:ltr;white-space:nowrap'>{s}</span></div>" for i, (n, s) in enumerate(rows))
    return (f"<div style='border-radius:18px;overflow:hidden;background:#fff;box-shadow:0 10px 22px #0D2A4A26;border:1.5px solid #CFDDEB;margin-bottom:14px'>"
            f"<div style='background:linear-gradient(90deg,{NV},#1B4A7A);height:54px;display:flex;align-items:center;gap:10px;padding:0 16px'><span style='width:36px;height:36px;border-radius:50%;background:{OR};display:flex;align-items:center;justify-content:center'>{icon(ic, 20, '#fff', 2.4)}</span>{T(title, 25, '#fff', 'font-weight:700;margin-top:-8px', 1.6)}</div>{r}</div>")


def build():
    ph = lambda f, pos: f"<div style='flex:1;height:150px;border-radius:14px;overflow:hidden;border:4px solid #fff;box-shadow:0 8px 16px #0006'><img src='{(PHOTOS / f).as_uri()}' style='width:100%;height:100%;object-fit:cover;object-position:{pos}'></div>"
    nums = "".join(f"<div style='display:flex;align-items:center;gap:8px'>{whatsapp_icon(32)}<span style='font:400 29px Anton;color:#fff;letter-spacing:.5px'>{n}</span></div>" for n in PHONES)
    facts = [("clock", f"ڈیوٹی {N(8)} گھنٹے"), ("calendar", f"معاہدہ {N(2)} سال"), ("home", "رہائش، میڈیکل، ٹرانسپورٹ بذمہ کمپنی"), ("check", "دیگر مراعات لیبر لاء کے مطابق")]
    fct = "".join(f"<div style='display:flex;align-items:center;gap:10px'>{icon(ic, 30, OR2, 2.3)}{T(t, 23, '#fff', 'font-weight:700;white-space:nowrap', 1.7)}</div>" for ic, t in facts)
    body = f"""<div dir='rtl'>
<div class='abs' style='inset:0;background:{BP};background-image:linear-gradient(#0D2A4A10 1px,transparent 1px),linear-gradient(90deg,#0D2A4A10 1px,transparent 1px);background-size:36px 36px'></div>
<div class='abs' style='top:0;left:0;width:{W}px;height:340px;background:linear-gradient(160deg,{NV},{NV2})'></div>
<svg class='abs' style='top:300px;left:0' width='{W}' height='60'><path d='M0 0 H{W} V20 L{W // 2} 60 L0 20Z' fill='{NV2}'/></svg>
<div class='abs' style='top:22px;right:30px;background:#fff;border-radius:14px;padding:2px 12px'>{logo_img('logo-horizontal-light', 'width:240px;height:62px;object-position:right')}</div>
<div class='abs' style='top:24px;left:30px;filter:drop-shadow(0 6px 10px #0008)'>{flag('saudi', 116, True, 'sainf')}</div>
<div class='abs' style='top:92px;left:0;width:{W}px;text-align:center'>
 <div style='display:inline-block;background:linear-gradient(90deg,{OR},{OR2});padding:0 30px;clip-path:polygon(0 0,100% 0,96% 50%,100% 100%,0 100%,4% 50%)'>{T('فوری ضرورت برائے سعودی عرب', 32, '#fff', 'font-weight:700', 1.7)}</div>
 {T('انفراسٹرکچر پراجیکٹ کے لیے بھرتی', 54, '#fff', 'font-weight:700;margin-top:0', 1.7)}
 <div style='display:inline-flex;align-items:center;gap:14px;margin-top:14px;background:#fff;border-radius:14px;padding:6px 20px;border:3px solid {OR}'>{T('سعودی عرب کی معروف کمپنی', 22, OR, 'font-weight:700;margin-top:-8px', 1.8)}<span style='font:900 30px Archivo;color:{NV};direction:ltr;letter-spacing:.5px'>NESMA Infrastructure &amp; Technology</span></div>
 {T(f"{N(31)} مختلف شعبے · ہنرمند اور پروفیشنل افراد", 22, '#BFD3EA', 'font-weight:700;margin-top:6px', 1.6)}</div>
<div class='abs' style='top:364px;left:30px;right:30px;display:flex;gap:12px'>{ph('rslinks_construction_engineer.png', 'center 25%')}{ph('tr_welder.png', 'center 30%')}{ph('elec_panel_main.jpg', 'center 30%')}{ph('rs_tile_mason.png', 'center')}</div>
<div class='abs' style='top:534px;right:30px;width:500px'>{board(*GROUPS[0])}{board(*GROUPS[1])}</div>
<div class='abs' style='top:534px;left:30px;width:500px'>{board(*GROUPS[2])}{board(*GROUPS[3])}</div>
<div class='abs' style='top:1446px;left:30px;right:30px;height:84px;border-radius:16px;background:{NV};display:flex;align-items:center;justify-content:space-around;padding:0 10px'>{fct}</div>
<div class='abs' style='top:1534px;left:30px;right:30px;height:50px;border-radius:12px;background:linear-gradient(90deg,{OR},{OR2});display:flex;align-items:center;justify-content:center;gap:12px'>{icon('calendar', 26, '#fff', 2.3)}{T(f"ٹیسٹ / انٹرویو: {N(19)}، {N(20)} اور {N(21)} دسمبر {N(2026)} · ڈیلیگیشن کی موجودگی میں", 23, '#fff', 'font-weight:700;white-space:nowrap;margin-top:-6px', 1.6)}</div>
<div class='abs' style='top:1590px;left:0;width:{W}px;height:170px;background:linear-gradient(100deg,{NV2},{NV})'></div>
<div class='abs' style='top:1590px;left:0;width:{W}px;height:6px;background:{OR}'></div>
<div class='abs' style='top:1608px;left:30px;right:30px;display:grid;grid-template-columns:auto auto auto;justify-content:space-between;gap:8px 0;direction:ltr'>{nums}</div>
<div class='abs' style='top:1698px;left:30px;right:30px;display:flex;justify-content:space-between;align-items:center'>
 {T(f"ابھی رابطہ کریں! اپنی {N('CV')} واٹس ایپ کریں", 26, OR2, 'font-weight:700', 1.7)}
 <span style='display:flex;align-items:center;gap:8px;direction:ltr'>{icon('mail', 22, '#fff', 2)}<span style='font:800 21px Archivo;color:#fff'>{EMAIL}</span></span></div>
</div>"""
    return (f"<!doctype html><html lang='ur' dir='rtl'><head><meta charset='utf-8'><style>{font_css()}html,body{{margin:0;width:{W}px;height:{H}px;overflow:hidden}}"
            f".abs{{position:absolute}}.t{{font-family:'Nastaliq',serif}}.num{{font-family:'Anton','Nastaliq',sans-serif;direction:ltr;unicode-bidi:isolate;display:inline-block;letter-spacing:.5px}}</style></head>"
            f"<body><div style='position:relative;width:{W}px;height:{H}px;overflow:hidden;background:{BP}'>{body}</div></body></html>")


def main(name="RS-Links-Saudi-Infrastructure-31-Positions-Urdu.png"):
    from playwright.sync_api import sync_playwright
    tmp = OUTPUT / ".tmp" / (Path(name).stem + ".html"); tmp.parent.mkdir(parents=True, exist_ok=True)
    tmp.write_text(build(), encoding="utf-8")
    with sync_playwright() as p:
        b = _launch(p); pg = b.new_page(viewport={"width": W, "height": H}, device_scale_factor=1)
        pg.goto(tmp.as_uri()); pg.evaluate("document.fonts.ready"); pg.wait_for_timeout(400)
        pg.screenshot(path=str(OUTPUT / name)); b.close()
    print(OUTPUT / name)


if __name__ == "__main__":
    main()
