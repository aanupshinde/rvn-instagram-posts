"""Child Secure 3-slide carousel (2026-12-18). Premium retirement-template look, small logo top-left.
Usage: python3 make_child_secure_carousel.py BUILD_DIR   (BUILD_DIR has logo.png, owner.jpg, pf700/nd500/nd700/m500/m600/m700 .woff2)"""
import asyncio, sys, os
from playwright.async_api import async_playwright
B = os.path.abspath(sys.argv[1])
CSS = """
@font-face{font-family:PF;src:url(pf700.woff2);font-weight:700}
@font-face{font-family:ND;src:url(nd500.woff2);font-weight:500}
@font-face{font-family:ND;src:url(nd700.woff2);font-weight:700}
@font-face{font-family:M;src:url(m500.woff2);font-weight:500}
@font-face{font-family:M;src:url(m600.woff2);font-weight:600}
@font-face{font-family:M;src:url(m700.woff2);font-weight:700}
*{margin:0;padding:0;box-sizing:border-box}
body{width:1080px;height:1350px;position:relative;overflow:hidden;background:#fff;font-family:M;color:#001231}
.bg{position:absolute;inset:0;background:radial-gradient(900px 600px at 50% 22%,#FFF7E6 0%,#FFFFFF 70%)}
.frame{position:absolute;inset:34px;border:2px solid #CE8603;border-radius:6px}
.logo{position:absolute;top:33px;left:49px;width:190px;z-index:5}
.c{position:absolute;left:0;right:0;text-align:center}
.rule{position:absolute;left:240px;width:600px;height:20px}
.foot{position:absolute;left:34px;right:34px;bottom:34px;height:176px;background:#001231;border-top:5px solid #CE8603;color:#fff;text-align:center}
.foot .p{font-weight:700;font-size:42px;margin-top:30px;letter-spacing:1px}
.foot .w{font-weight:500;font-size:30px;color:#E0A63A;margin-top:10px;letter-spacing:1px}
.foot .d{font-weight:500;font-size:16px;color:#BCC4D6;margin-top:12px}
"""
RULE='<svg class="rule" style="top:%dpx" viewBox="0 0 600 20"><line x1="0" y1="10" x2="270" y2="10" stroke="#CE8603" stroke-width="3"/><line x1="330" y1="10" x2="600" y2="10" stroke="#CE8603" stroke-width="3"/><polygon points="300,0 312,10 300,20 288,10" fill="#CE8603"/></svg>'
SWIRL='<svg style="position:absolute;inset:0" width="1080" height="1350" viewBox="0 0 1080 1350" fill="none"><g stroke="#CE8603" stroke-opacity=".28" stroke-width="1.5"><path d="M-40 520 C 180 380 260 700 120 900"/><path d="M-40 560 C 200 420 280 720 140 940"/><path d="M-40 600 C 220 460 300 740 160 980"/><path d="M1120 300 C 900 380 860 560 1000 700"/><path d="M1120 340 C 920 420 880 580 1020 740"/></g></svg>'
def page(body):
    return ('<html><head><meta charset="utf-8"><style>'+CSS+'</style></head><body><div class="bg"></div>'+SWIRL+
      '<div class="frame"></div><img class="logo" src="logo.png">'+body+
      '<div class="foot"><div class="p">7744009984 &nbsp;|&nbsp; 9922894894</div><div class="w">www.rvnassociate.in</div>'
      '<div class="d">Mutual fund investments are subject to market risks. Read all scheme related documents carefully.</div></div></body></html>')
# hero: gold arch, graduation cap, books, open book, sparkles (original vector art)
def spark(x,y,s): return f'<path d="M{x} {y-s} L{x+s*.28} {y-s*.28} L{x+s} {y} L{x+s*.28} {y+s*.28} L{x} {y+s} L{x-s*.28} {y+s*.28} L{x-s} {y} L{x-s*.28} {y-s*.28}Z" fill="#CE8603"/>'
HERO=f"""<svg style="position:absolute;left:140px;top:745px" width="800" height="400" viewBox="0 0 800 400">
<defs><linearGradient id="g" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#F2C45A"/><stop offset="1" stop-color="#CE8603"/></linearGradient>
<linearGradient id="n" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#0B2A66"/><stop offset="1" stop-color="#001231"/></linearGradient></defs>
<path d="M60 400 L60 230 A340 230 0 0 1 740 230 L740 400Z" fill="#FFF3D8"/>
<path d="M60 400 L60 230 A340 230 0 0 1 740 230 L740 400" fill="none" stroke="#CE8603" stroke-opacity=".55" stroke-width="2"/>
<path d="M30 400 L30 240 A370 240 0 0 1 770 240 L770 400" fill="none" stroke="#CE8603" stroke-opacity=".25" stroke-width="1.5"/>
<!-- cap -->
<polygon points="400,60 620,140 400,220 180,140" fill="url(#n)"/>
<path d="M270 182 L270 250 C 330 290 470 290 530 250 L530 182 L400 228Z" fill="#001231"/>
<path d="M600 150 L600 250" stroke="#CE8603" stroke-width="6" stroke-linecap="round"/><circle cx="600" cy="262" r="14" fill="url(#g)"/>
<circle cx="400" cy="140" r="9" fill="url(#g)"/>
<!-- open book -->
<path d="M400 372 C 340 340 250 340 190 356 L190 300 C 250 284 340 284 400 316Z" fill="#fff" stroke="#CE8603" stroke-width="4" stroke-linejoin="round"/>
<path d="M400 372 C 460 340 550 340 610 356 L610 300 C 550 284 460 284 400 316Z" fill="#fff" stroke="#CE8603" stroke-width="4" stroke-linejoin="round"/>
<path d="M400 316 L400 372" stroke="#CE8603" stroke-width="4"/>
<!-- stack -->
<rect x="90" y="360" width="110" height="20" rx="3" fill="url(#n)"/><rect x="100" y="340" width="96" height="20" rx="3" fill="url(#g)"/><rect x="86" y="320" width="104" height="20" rx="3" fill="#B8C1D1"/>
{spark(150,210,22)}{spark(660,120,28)}{spark(700,300,16)}{spark(230,90,14)}
</svg>"""
S1=page('''<div class="c" style="top:215px;font-family:PF;font-weight:700;font-size:150px;line-height:1.05">Child<br>Secure</div>'''+(RULE%545)+'''
<div class="c" style="top:590px;font-weight:600;font-size:40px;line-height:1.4;padding:0 120px">Plan today for your child's<br>education and dreams.</div>'''+HERO)
S2=page('''<div class="c" style="top:215px;font-family:PF;font-weight:700;font-size:56px;color:#CE8603">Child Secure</div>'''+(RULE%310)+'''
<div class="c" style="top:350px;font-family:ND;font-weight:700;font-size:62px;line-height:1.5">बच्चों के <span style="color:#CE8603">सपनों</span> और<br><span style="color:#CE8603">शिक्षा</span> के लिए आज ही<br>योजना बनाएं,</div>
<div class="c" style="top:660px;font-family:ND;font-weight:500;font-size:40px;line-height:1.5">ताकि भविष्य में कोई कमी न रहे।</div>'''+HERO)
S3=page('''<div class="c" style="top:215px;font-family:PF;font-weight:700;font-size:62px;line-height:1.15">Secure their future with<br><span style="color:#CE8603">the right guidance.</span></div>
<div style="position:absolute;left:350px;top:395px;width:380px;height:470px;border:4px solid #CE8603;border-radius:190px 190px 18px 18px;padding:10px"><div style="width:100%;height:100%;border-radius:180px 180px 10px 10px;overflow:hidden;background:url(owner.jpg) center 12%/cover"></div></div>
<div class="c" style="top:895px;font-family:PF;font-weight:700;font-size:50px">Ram Vijay Nanekar</div>
<div class="c" style="top:968px;font-weight:700;font-size:23px;letter-spacing:4px;color:#CE8603">CERTIFIED FINANCIAL ADVISOR</div>
<div class="c" style="top:1030px;font-weight:600;font-size:30px">Call or WhatsApp: 7744009984</div>''')
async def main():
    async with async_playwright() as p:
        b=await p.chromium.launch(executable_path='/usr/bin/google-chrome',args=['--no-sandbox','--allow-file-access-from-files'])
        pg=await b.new_page(viewport={'width':1080,'height':1350})
        for i,h in enumerate([S1,S2,S3],1):
            open(f'{B}/s{i}.html','w').write(h)
            await pg.goto(f'file://{B}/s{i}.html'); await pg.evaluate('document.fonts.ready'); await pg.wait_for_timeout(700)
            await pg.screenshot(path=f'{B}/slide{i}.png')
        await b.close()
    from PIL import Image
    c=Image.new('RGB',(1080,1920),'white'); c.paste(Image.open(f'{B}/slide1.png').convert('RGB'),(0,285)); c.save(f'{B}/story.png')
asyncio.run(main())
