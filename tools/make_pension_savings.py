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

def stack(cx, base, n):
    s = ''
    for i in range(n):
        y = base - i*16
        s += f'<rect x="{cx-48}" y="{y}" width="96" height="16" fill="#CE8603"/><ellipse cx="{cx}" cy="{y+16}" rx="48" ry="13" fill="#CE8603"/>'
        s += f'<ellipse cx="{cx}" cy="{y}" rx="48" ry="13" fill="#F2C45A" stroke="#B87400" stroke-width="1.5"/>'
    return s

def page(body):
    return ('<html><head><meta charset="utf-8"><style>' + CSS + '</style></head><body><div class="bg"></div>' + SWIRL +
            '<div class="frame"></div><img class="logo" src="logo.png">' + body +
            '<div class="foot"><div class="p">7744009984 &nbsp;|&nbsp; 9922894894</div><div class="w">www.rvnassociate.in</div></div></body></html>')

HERO = """<svg style="position:absolute;left:140px;top:800px" width="800" height="330" viewBox="0 0 800 330">
<defs><linearGradient id="h1" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#0B2A66"/><stop offset="1" stop-color="#001231"/></linearGradient></defs>
<g stroke="#CE8603" stroke-opacity=".35" fill="none"><circle cx="400" cy="210" r="200"/><circle cx="400" cy="210" r="160"/><circle cx="400" cy="210" r="240" stroke-opacity=".2"/></g>
<path d="M0 330 L0 260 C 120 200 220 235 330 245 C 450 255 560 190 680 215 C 740 228 780 245 800 252 L800 330Z" fill="#B8C1D1" fill-opacity=".55"/>
""" + stack(250, 240, 3) + stack(400, 240, 5) + stack(550, 240, 7) + """
<path d="M0 330 L0 285 C 140 235 260 280 400 280 C 540 280 660 235 800 285 L800 330Z" fill="url(#h1)"/>
</svg>"""

S1 = page('''
<div class="c" style="top:345px;font-family:PF;font-weight:700;font-size:94px;line-height:1.05;color:#001231">Pension &amp; Savings</div>
''' + (RULE % 478) + '''
<div class="c" style="top:520px;font-weight:500;font-size:36px;line-height:1.4;color:#001231;padding:0 90px">Regular savings build a stronger future.<br>Learn how pension and savings plans<br>can work for you.</div>
<div class="c" style="top:705px;font-family:ND;font-weight:700;font-size:31px;line-height:1.5;color:#CE8603;padding:0 50px">नियमित बचत आज की सबसे समझदारी भरी योजना है।<br>अपनी बचत और पेंशन की योजना के बारे में जानें।</div>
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
