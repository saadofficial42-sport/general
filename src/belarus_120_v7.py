"""Belarus — 120 workers, 7 trades, v7, English (2026-11-29). User: more attractive and clearer version of the latest
Belarus ad (v6). Same facts (demands/2026-10-19-belarus-120/facts.md; no "visa"; employer not named); same five
trade photos incl. women. Clarity: bigger trade table (name / posts / city / salary on one row each), larger benefit
text, fewer small notes.
Design: "Minsk evening" — Minsk skyline photo header under an indigo fade with white title + red/green flag stripe,
five rounded photo tiles with labels, white trade table with alternating rows and big red USD figures, indigo benefits
band, red footer."""
from common import PHONES, PHOTOS, flag, font_css, icon, logo_img, render, whatsapp_icon

IND, IND2, RED, RED2, GRN, CREAM, INK = "#1E2A5A", "#121A3D", "#C8313E", "#9E1F2A", "#2E8B57", "#F7F5F0", "#1E2A5A"
EMAIL = "hr@rslinksconsultants.com"
JOBS = [("Machine Milking Operators", "Men &amp; Women", "10", "Mogilev", "700 – 800"), ("Dairy Plant Labourers", "Men", "6", "Mogilev", "700 – 800"),
        ("Woodworking &amp; Production", "", "20", "Berezino", "800 – 1,100"), ("Poultry Processing", "", "40", "Minsk", "1,000 – 1,600"),
        ("Agriculture &amp; Harvesting", "Men", "10", "Mogilev Region", "600 – 1,200"), ("Bakery Production", "Men &amp; Women", "30", "Borisov", "700 – 850"),
        ("Facility Cleaners", "Women", "4", "Borisov", "600 – 750")]
PICS = [("by_woodworking.jpg", "78% 35%", "Woodworking"), ("by_woman_production.jpg", "center 25%", "Production"), ("by_dairy.jpg", "72% 30%", "Dairy"),
        ("by_bakery.jpg", "30% 45%", "Bakery"), ("by_cleaners.jpg", "center 25%", "Cleaners")]


def build():
    P = lambda f: (PHOTOS / f).as_uri()
    tiles = "".join(f"<div style='flex:1;position:relative;height:180px;border-radius:18px;overflow:hidden;border:4px solid #fff;box-shadow:0 12px 22px #0005'>"
                    f"<img src='{P(f)}' style='width:100%;height:100%;object-fit:cover;object-position:{pos}'>"
                    f"<div style='position:absolute;left:0;right:0;bottom:0;padding:18px 0 6px;background:linear-gradient(0deg,#121A3Dee,#121A3D00);font:800 19px Archivo;color:#fff;text-align:center'>{c}</div></div>" for f, pos, c in PICS)
    rows = "".join(f"<div style='display:grid;grid-template-columns:1fr 80px 190px 210px;align-items:center;height:58px;padding:0 20px;background:{'#fff' if i % 2 == 0 else '#F1F3F9'}'>"
                   f"<div><span style='font:800 24px Archivo;color:{INK}'>{t}</span>{f' <span style=\"font:700 15px Archivo;color:{RED}\">({g})</span>' if g else ''}</div>"
                   f"<span style='font:400 30px Anton;color:{INK};text-align:center'>{q}</span>"
                   f"<span style='font:700 19px Archivo;color:#4C5675'>{c}</span>"
                   f"<span style='font:400 32px Anton;color:{RED};text-align:right'>${s}</span></div>" for i, (t, g, q, c, s) in enumerate(JOBS))
    ben = [("home", "Free accommodation"), ("food", "3 meals / allowance"), ("bus", "Free transport"), ("plane", "Air ticket + return"),
           ("medical", "Medical insurance"), ("calendar", "24 days paid leave"), ("overtime", "Overtime: double pay"), ("idcard", "Residence permit")]
    ben_html = "".join(f"<div style='display:flex;align-items:center;gap:10px'><span style='width:40px;height:40px;border-radius:50%;background:{RED};display:flex;align-items:center;justify-content:center;flex:none'>{icon(ic, 22, '#fff', 2.3)}</span>"
                       f"<span style='font:700 19px Archivo;color:#fff;line-height:1.15'>{t}</span></div>" for ic, t in ben)
    nums = "".join(f"<div style='display:flex;align-items:center;gap:8px'>{whatsapp_icon(30)}<span style='font:400 28px Anton;color:#fff;letter-spacing:.5px'>{n}</span></div>" for n in PHONES)
    body = f"""
<div class='abs' style='inset:0;background:{CREAM}'></div>
<div class='abs' style='top:0;left:0;width:1080px;height:470px;overflow:hidden'><img src='{P("by_minsk_skyline.jpg")}' style='width:100%;height:100%;object-fit:cover;object-position:center 45%'>
 <div style='position:absolute;inset:0;background:linear-gradient(180deg,#121A3Dcc 0%,#1E2A5A99 45%,#1E2A5Aee 85%,{IND} 100%)'></div></div>
<div class='abs' style='top:22px;left:30px;background:#fff;border-radius:14px;padding:2px 12px'>{logo_img('logo-horizontal-light', 'width:250px;height:64px;object-position:left')}</div>
<div class='abs' style='top:24px;right:30px;filter:drop-shadow(0 6px 10px #0007)'>{flag('by', 120, True, 'by7')}</div>
<div class='abs' style='top:104px;left:0;width:1080px;text-align:center'>
 <div style='display:inline-block;background:{RED};color:#fff;font:800 20px Archivo;letter-spacing:5px;padding:7px 18px;border-radius:999px'>URGENT REQUIREMENT · 120 POSTS · 7 TRADES</div>
 <div style='font:400 128px Anton;color:#fff;line-height:.95;letter-spacing:4px;margin-top:12px;text-shadow:0 10px 30px #0008'>WORK IN BELARUS</div>
 <div style='width:360px;height:10px;margin:12px auto 0;display:flex;border-radius:5px;overflow:hidden'><span style='flex:2;background:{RED}'></span><span style='flex:1;background:{GRN}'></span></div>
 <div style='font:700 25px Archivo;color:#fff;margin-top:14px'>Net salary up to <b style='color:#FFD36E'>$1,600 / month</b> · 3-year contract · Work permit · Age 21–45</div></div>

<div class='abs' style='top:364px;left:24px;right:24px;display:flex;gap:12px'>{tiles}</div>

<div class='abs' style='top:566px;left:24px;right:24px;border-radius:20px;overflow:hidden;box-shadow:0 12px 26px #1E2A5A2a;border:2px solid #E3E6EF'>
 <div style='display:grid;grid-template-columns:1fr 80px 190px 210px;align-items:center;height:44px;padding:0 20px;background:{IND};font:800 15px Archivo;color:#C9D0EA;letter-spacing:2px'>
  <span>TRADE</span><span style='text-align:center'>POSTS</span><span>CITY</span><span style='text-align:right'>NET USD / MONTH</span></div>{rows}</div>

<div class='abs' style='top:1036px;left:0;width:1080px;height:124px;background:linear-gradient(100deg,{IND2},{IND})'></div>
<div class='abs' style='top:1050px;left:30px;right:30px;display:grid;grid-template-columns:repeat(4,1fr);gap:12px 14px'>{ben_html}</div>

<div class='abs' style='top:1166px;left:0;width:1080px;text-align:center;font:700 17px Archivo;color:#4C5675'>Documents: CV · Passport (2+ yrs validity) · CNIC · Photos · PCC · Medical fitness &nbsp;|&nbsp; Net salary paid in BYN; USD indicative</div>
<div class='abs' style='top:1198px;left:0;width:1080px;height:152px;background:linear-gradient(100deg,{RED2},{RED})'></div>
<div class='abs' style='top:1212px;left:30px;right:30px;display:grid;grid-template-columns:auto auto auto;justify-content:space-between;gap:6px 0'>{nums}</div>
<div class='abs' style='top:1300px;left:30px;right:30px;display:flex;justify-content:space-between;align-items:center'>
 <span style='font:400 28px Anton;color:#fff;letter-spacing:1px'>SEND YOUR CV ON WHATSAPP</span>
 <span style='display:flex;align-items:center;gap:8px'>{icon('mail', 22, '#fff', 2)}<span style='font:800 21px Archivo;color:#fff'>{EMAIL}</span></span></div>"""
    return (f"<!doctype html><html lang='en'><head><meta charset='utf-8'><style>{font_css()}html,body{{margin:0;width:1080px;height:1350px;overflow:hidden}}"
            f".abs{{position:absolute}}</style></head>"
            f"<body><div style='position:relative;width:1080px;height:1350px;overflow:hidden;background:{CREAM}'>{body}</div></body></html>")


if __name__ == "__main__":
    print(render(build(), "RS-Links-Belarus-120-Workers-v7-English.png"))
