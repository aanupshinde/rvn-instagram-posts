import asyncio
from playwright.async_api import async_playwright
CSS = """
@font-face{font-family:PF;src:url(pf700.woff2);font-weight:700}
@font-face{font-family:ND;src:url(nd700.woff2);font-weight:700}
@font-face{font-family:M;src:url(m500.woff2);font-weight:500}
@font-face{font-family:M;src:url(m700.woff2);font-weight:700}
*{margin:0;padding:0;box-sizing:border-box}
body{width:1080px;height:1350px;position:relative;overflow:hidden;background:#fff;font-family:M}
.bg{position:absolute;inset:0;background:radial-gradient(900px 600px at 50% 18%,#FFF7E6 0%,#FFFFFF 70%)}
.frame{position:absolute;inset:34px;border:2px solid #CE8603;border-radius:6px}
.logo{position:absolute;top:70px;left:290px;width:500px}
.rule{position:absolute;left:240px;width:600px;height:20px}
.foot{position:absolute;left:34px;right:34px;bottom:34px;height:190px;background:#001231;border-top:5px solid #CE8603;text-align:center;color:#fff}
.foot .p{font-weight:700;font-size:42px;margin-top:38px;letter-spacing:1px}
.foot .w{font-weight:500;font-size:32px;color:#E0A63A;margin-top:14px;letter-spacing:1px}
.c{position:absolute;left:0;right:0;text-align:center}
"""
RULE = '<svg class="rule" style="top:%dpx" viewBox="0 0 600 20"><line x1="0" y1="10" x2="270" y2="10" stroke="#CE8603" stroke-width="3"/><line x1="330" y1="10" x2="600" y2="10" stroke="#CE8603" stroke-width="3"/><polygon points="300,0 312,10 300,20 288,10" fill="#CE8603"/></svg>'
SWIRL = '<svg style="position:absolute;inset:0" width="1080" height="1350" viewBox="0 0 1080 1350" fill="none"><g stroke="#CE8603" stroke-opacity=".28" stroke-width="1.5"><path d="M-40 520 C 180 380 260 700 120 900"/><path d="M-40 560 C 200 420 280 720 140 940"/><path d="M-40 600 C 220 460 300 740 160 980"/><path d="M1120 300 C 900 380 860 560 1000 700"/><path d="M1120 340 C 920 420 880 580 1020 740"/></g></svg>'

def page(body):
    return ('<html><head><meta charset="utf-8"><style>' + CSS + '</style></head><body><div class="bg"></div>' + SWIRL +
            '<div class="frame"></div><img class="logo" src="logo.png">' + body +
            '<div class="foot"><div class="p">7744009984 &nbsp;|&nbsp; 9922894894</div><div class="w">www.rvnassociate.in</div></div></body></html>')

HERO = """<svg style="position:absolute;left:140px;top:790px" width="800" height="360" viewBox="0 0 800 380">
<defs><linearGradient id="g" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#F2C45A"/><stop offset="1" stop-color="#CE8603"/></linearGradient>
<linearGradient id="h1" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#0B2A66"/><stop offset="1" stop-color="#001231"/></linearGradient></defs>
<g stroke="#CE8603" stroke-opacity=".35" fill="none"><circle cx="400" cy="230" r="215"/><circle cx="400" cy="230" r="175"/><circle cx="400" cy="230" r="255" stroke-opacity=".2"/></g>
<circle cx="400" cy="230" r="140" fill="url(#g)"/>
<path d="M400 140 L478 170 L478 232 C478 272 445 298 400 316 C355 298 322 272 322 232 L322 170Z" fill="#001231"/>
<path d="M400 268 C 360 240 350 214 366 198 C 380 185 396 192 400 204 C 404 192 420 185 434 198 C 450 214 440 240 400 268Z" fill="#F2C45A"/>
<path d="M0 380 L0 300 C 120 230 220 270 330 280 C 450 290 560 220 680 250 C 740 265 780 280 800 290 L800 380Z" fill="#B8C1D1" fill-opacity=".55"/>
<path d="M0 380 L0 330 C 140 270 260 320 400 320 C 540 320 660 270 800 330 L800 380Z" fill="url(#h1)"/>
</svg>"""

S1 = page('''
<div class="c" style="top:320px;font-family:PF;font-weight:700;font-size:136px;line-height:1.05;color:#001231">Life Insurance</div>
''' + (RULE % 490) + '''
<div class="c" style="top:545px;font-weight:500;font-size:38px;line-height:1.4;color:#001231;padding:0 110px">helps protect your family's income<br>and future plans.</div>
<div class="c" style="top:685px;font-family:ND;font-weight:700;font-size:36px;line-height:1.5;color:#CE8603;padding:0 100px">परिवार की आय और सपने सुरक्षित रखने का<br>सबसे सरल तरीका, आज ही समझें।</div>
''' + HERO)

async def main():
    async with async_playwright() as p:
        b = await p.chromium.launch(executable_path='/usr/bin/google-chrome', args=['--no-sandbox', '--allow-file-access-from-files'])
        pg = await b.new_page(viewport={'width': 1080, 'height': 1350})
        open('s1.html', 'w').write(S1)
        await pg.goto('file:///home/claude/build/s1.html')
        await pg.wait_for_timeout(700)
        await pg.screenshot(path='slide1.png')
        await b.close()
asyncio.run(main())
