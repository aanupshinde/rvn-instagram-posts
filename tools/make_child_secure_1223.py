"""Child Secure 5-slide carousel + Story (2026-12-23), new AI photos supplied by owner (p1..p4).
Logo top-left on all slides; owner photo + CTA + footer only on slide 5.
Usage: python3 make_child_secure_1223.py BUILD_DIR OUT_DIR
BUILD_DIR needs: logo.png, owner.jpg (original project files), p1-p4.png, pf700/nd500/nd700/m500/m600/m700 .woff2"""
import asyncio, sys, os
from playwright.async_api import async_playwright
B = os.path.abspath(sys.argv[1]); O = os.path.abspath(sys.argv[2]); os.makedirs(O, exist_ok=True)
N = '#001231'; NV = '#0B2A66'; G = '#CE8603'; GL = '#F2C45A'; INK = '#33415C'
CSS = """
@font-face{font-family:PF;src:url(pf700.woff2);font-weight:700}
@font-face{font-family:ND;src:url(nd500.woff2);font-weight:500}
@font-face{font-family:ND;src:url(nd700.woff2);font-weight:700}
@font-face{font-family:M;src:url(m500.woff2);font-weight:500}
@font-face{font-family:M;src:url(m600.woff2);font-weight:600}
@font-face{font-family:M;src:url(m700.woff2);font-weight:700}
*{margin:0;padding:0;box-sizing:border-box}
body{width:1080px;height:HEIGHTpx;position:relative;overflow:hidden;background:#fff;font-family:M;color:NAVY}
.frame{position:absolute;inset:34px;border:2px solid GOLD;border-radius:6px;z-index:6;pointer-events:none}
.logo{position:absolute;top:33px;left:49px;width:190px;z-index:7}
.prog{position:absolute;top:70px;right:80px;display:flex;gap:10px;z-index:7}
.prog i{display:block;width:44px;height:6px;border-radius:3px;background:#E6E9F0}
.prog i.on{background:GOLD;width:72px}
.eye{position:absolute;left:90px;font-weight:700;font-size:22px;letter-spacing:7px;color:GOLD;z-index:4}
.abs{position:absolute;z-index:4}
.card{position:absolute;z-index:3;border-radius:36px;background:rgba(255,255,255,.93);border:1.5px solid rgba(206,134,3,.35);box-shadow:0 30px 60px rgba(0,18,49,.12)}
.navy{position:absolute;border-radius:40px;background:linear-gradient(155deg,NV,NAVY);box-shadow:0 36px 70px rgba(0,18,49,.28);overflow:hidden}
.foot{position:absolute;left:34px;right:34px;bottom:34px;height:176px;background:NAVY;border-top:5px solid GOLD;color:#fff;text-align:center;border-radius:0 0 4px 4px;z-index:5}
.foot .p{font-weight:700;font-size:42px;margin-top:30px;letter-spacing:1px}
.foot .w{font-weight:500;font-size:30px;color:#E0A63A;margin-top:10px;letter-spacing:1px}
.foot .d{font-weight:500;font-size:16px;color:#BCC4D6;margin-top:12px}
.pill{position:absolute;z-index:4;height:64px;padding:0 34px;border-radius:40px;background:NAVY;color:#fff;font-weight:600;font-size:26px;line-height:64px}
""".replace('NAVY', N).replace('GOLD', G).replace('NV', NV)

def prog(n):
    return '<div class="prog">' + ''.join(f'<i class="{"on" if k == n else ""}"></i>' for k in range(1, 6)) + '</div>'

def page(body, n=None, foot=False, h=1350, story=False):
    f = ('<div class="foot"><div class="p">7744009984 &nbsp;|&nbsp; 9922894894</div><div class="w">www.rvnassociate.in</div>'
         '<div class="d">Mutual fund investments are subject to market risks. Read all scheme related documents carefully.</div></div>') if foot else ''
    css = CSS.replace('HEIGHT', str(h))
    logo = '<img class="logo" src="logo.png" style="top:110px;left:49px">' if story else '<img class="logo" src="logo.png">'
    fr = '' if story else '<div class="frame"></div>'
    return ('<html><head><meta charset="utf-8"><style>' + css + '</style></head><body>'
            + fr + logo + (prog(n) if n else '') + body + f + '</body></html>')

def photo(src, top, h, pos, fade_from=70):
    # photo scaled to full width (1080), cropped by box height; soft fade to white at the bottom
    return (f'<div class="abs" style="z-index:1;left:0;top:{top}px;width:1080px;height:{h}px;background:url({src}) {pos} / 1080px auto no-repeat"></div>'
            f'<div class="abs" style="z-index:2;left:0;top:{top}px;width:1080px;height:{h}px;background:linear-gradient(to bottom,rgba(255,255,255,0) {fade_from}%,#fff 100%)"></div>')

# ---- Slide 1: father and daughter at school gate + approved hook
S1 = page(photo('p1.png', 150, 700, '0 -300px', 76) + f'''
<div class="eye" style="top:860px">CHILD SECURE</div>
<div class="abs" style="left:90px;top:895px;font-family:ND;font-weight:700;font-size:60px;line-height:1.45;width:900px">बच्चों की पढ़ाई का खर्च<br>बढ़ रहा है,<br><span style="color:{G}">प्लानिंग कब शुरू करेंगे?</span></div>
<div class="pill" style="left:90px;top:1200px">Plan today for your child's education and dreams.</div>''', 1)

# ---- Slide 2: mother and son in library + approved Hindi line
S2 = page(photo('p2.png', 150, 800, '0 -330px', 62) + f'''
<div class="card" style="left:90px;top:790px;width:900px;height:400px"></div>
<div class="abs" style="left:90px;top:828px;width:900px;text-align:center;font-family:ND;font-weight:700;font-size:56px;line-height:1.5">बच्चों के <span style="color:{G}">सपनों</span> और<br><span style="color:{G}">शिक्षा</span> के लिए आज ही<br>योजना बनाएं,</div>
<div class="abs" style="left:90px;top:1078px;width:900px;text-align:center;font-family:ND;font-weight:500;font-size:36px;color:{INK}">ताकि भविष्य में कोई कमी न रहे।</div>
<div class="abs" style="left:440px;top:1142px;width:200px;height:6px;border-radius:3px;background:{G}"></div>''', 2)

# ---- Slide 3: family on campus + approved English line
S3 = page(photo('p3.png', 150, 780, '0 -230px', 72) + f'''
<div class="eye" style="top:905px">CHILD SECURE</div>
<div class="abs" style="left:90px;top:945px;font-family:PF;font-weight:700;font-size:66px;line-height:1.2;width:900px">Secure their future with <span style="color:{G}">the right guidance.</span></div>
<div class="abs" style="left:90px;top:1190px;width:900px;text-align:center"><span style="display:inline-block;margin:0 8px;padding:12px 28px;border-radius:30px;background:{GL};color:{N};font-weight:700;font-size:24px">Education</span><span style="display:inline-block;margin:0 8px;padding:12px 28px;border-radius:30px;background:{N};color:#fff;font-weight:700;font-size:24px">Dreams</span><span style="display:inline-block;margin:0 8px;padding:12px 28px;border-radius:30px;background:{G};color:#fff;font-weight:700;font-size:24px">Security</span></div>''', 3)

# ---- Slide 4: parent and child hands, piggy bank + new Hindi line (no numbers, no claims)
S4 = page(photo('p4.png', 150, 760, '0 -400px', 74) + f'''
<div class="eye" style="top:870px">CHILD SECURE</div>
<div class="abs" style="left:90px;top:908px;font-family:ND;font-weight:700;font-size:58px;line-height:1.45;width:900px">छोटी शुरुआत <span style="color:{G}">आज,</span><br>बड़े सपनों की तैयारी <span style="color:{G}">कल।</span></div>
<div class="pill" style="left:90px;top:1130px">Small steps today. Big dreams tomorrow.</div>''', 4)

# ---- Slide 5: owner photo + CTA only + footer
S5 = page(f'''<div class="eye" style="top:200px">MEET YOUR ADVISOR</div>
<div class="navy" style="left:300px;top:215px;width:480px;height:520px;border-radius:240px 240px 36px 36px"></div>
<div class="abs" style="left:330px;top:245px;width:420px;height:470px;border:4px solid {G};border-radius:210px 210px 22px 22px;padding:10px"><div style="width:100%;height:100%;border-radius:200px 200px 14px 14px;overflow:hidden;background:url(owner.jpg) center 12%/cover"></div></div>
<div class="abs" style="left:0;right:0;top:785px;text-align:center;font-family:PF;font-weight:700;font-size:52px">Ram Vijay Nanekar</div>
<div class="abs" style="left:0;right:0;top:855px;text-align:center;font-weight:700;font-size:23px;letter-spacing:4px;color:{G}">CERTIFIED FINANCIAL ADVISOR</div>
<div class="abs" style="left:0;right:0;top:915px;text-align:center;font-family:PF;font-weight:700;font-size:44px;line-height:1.2">Talk to us about your<br>child's future.</div>
<div class="abs" style="left:0;right:0;top:1030px;text-align:center"><span style="display:inline-block;background:{N};color:#fff;font-weight:700;font-size:28px;padding:14px 38px;border-radius:40px;border:2px solid {G}">Call or WhatsApp: 7744009984</span></div>''', 5, foot=True)

# ---- Story 1080x1920 (slide 1 idea; key content inside the Story safe zone)
ST = page(photo('p1.png', 260, 1000, '0 -230px', 80) + f'''
<div class="eye" style="top:1230px">CHILD SECURE</div>
<div class="abs" style="left:90px;top:1272px;font-family:ND;font-weight:700;font-size:64px;line-height:1.45;width:900px">बच्चों की पढ़ाई का खर्च<br>बढ़ रहा है,<br><span style="color:{G}">प्लानिंग कब शुरू करेंगे?</span></div>
<div class="pill" style="left:90px;top:1620px">Plan today for your child's education and dreams.</div>''', None, h=1920, story=True)

async def main():
    async with async_playwright() as p:
        b = await p.chromium.launch(args=['--no-sandbox', '--allow-file-access-from-files'])
        for name, html, h in [('slide1', S1, 1350), ('slide2', S2, 1350), ('slide3', S3, 1350), ('slide4', S4, 1350), ('slide5', S5, 1350), ('story', ST, 1920)]:
            pg = await b.new_page(viewport={'width': 1080, 'height': h})
            open(f'{B}/{name}.html', 'w').write(html)
            await pg.goto(f'file://{B}/{name}.html'); await pg.evaluate('document.fonts.ready'); await pg.wait_for_timeout(700)
            await pg.screenshot(path=f'{O}/{name}.png')
            await pg.close()
        await b.close()
asyncio.run(main())
