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

HERO = """<svg style="position:absolute;left:140px;top:770px" width="800" height="380" viewBox="0 0 800 380">
<defs><linearGradient id="g" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#F2C45A"/><stop offset="1" stop-color="#CE8603"/></linearGradient>
<linearGradient id="h1" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#0B2A66"/><stop offset="1" stop-color="#001231"/></linearGradient></defs>
<g stroke="#CE8603" stroke-opacity=".35" fill="none"><circle cx="400" cy="230" r="215"/><circle cx="400" cy="230" r="175"/><circle cx="400" cy="230" r="255" stroke-opacity=".2"/></g>
<circle cx="400" cy="230" r="140" fill="url(#g)"/>
<g fill="none" stroke="#001231" stroke-width="5"><ellipse cx="400" cy="230" rx="140" ry="140"/><ellipse cx="400" cy="230" rx="70" ry="140"/><line x1="400" y1="90" x2="400" y2="370"/><path d="M262 190 C 340 215 460 215 538 190"/><path d="M262 270 C 340 245 460 245 538 270"/><line x1="260" y1="230" x2="540" y2="230"/></g>
<path d="M0 380 L0 300 C 120 230 220 270 330 280 C 450 290 560 220 680 250 C 740 265 780 280 800 290 L800 380Z" fill="#B8C1D1" fill-opacity=".55"/>
<path d="M0 380 L0 330 C 140 270 260 320 400 320 C 540 320 660 270 800 330 L800 380Z" fill="url(#h1)"/>
</svg>"""

S1 = page('''
<div class="c" style="top:330px;font-family:PF;font-weight:700;font-size:150px;line-height:1.05;color:#001231">NRI Solutions</div>
''' + (RULE % 520) + '''
<div class="c" style="top:585px;font-weight:500;font-size:36px;line-height:1.4;color:#001231;padding:0 100px">Living abroad? Understand the right<br>investment and insurance options<br>for NRIs, planned with care.</div>
''' + HERO)

S2 = page('''
<div class="c" style="top:330px;font-family:PF;font-weight:700;font-size:56px;color:#CE8603">NRI Solutions</div>
''' + (RULE % 430) + '''
<div class="c" style="top:480px;font-family:ND,M;font-weight:700;font-size:54px;line-height:1.55;color:#001231;padding:0 70px">भारत से बाहर रहते हुए भी अपने<br>परिवार और निवेश की देखभाल।<br>NRI के लिए सही समाधान समझें।</div>
''' + HERO)

S3 = page('''
<div style="position:absolute;left:310px;top:330px;width:460px;height:540px;border:4px solid #CE8603;border-radius:230px 230px 18px 18px;padding:10px"><div style="width:100%;height:100%;border-radius:220px 220px 10px 10px;overflow:hidden;background:url(owner.jpg) center 22%/cover"></div></div>
<div class="c" style="top:905px;font-family:PF;font-weight:700;font-size:54px;line-height:1.15;color:#001231">NRI Solutions,<br>planned with care.</div>
<div class="c" style="top:1060px;font-weight:700;font-size:30px;color:#001231;letter-spacing:1px">Ram Vijay Nanekar <span style="color:#CE8603">|</span> Certified Finance Advisor</div>''')

async def main():
    async with async_playwright() as p:
        b = await p.chromium.launch(executable_path='/usr/bin/google-chrome', args=['--no-sandbox', '--allow-file-access-from-files'])
        pg = await b.new_page(viewport={'width': 1080, 'height': 1350})
        for i, h in enumerate([S1, S2, S3], 1):
            open(f's{i}.html', 'w').write(h)
            await pg.goto(f'file:///home/claude/build/s{i}.html')
            await pg.wait_for_timeout(700)
            await pg.screenshot(path=f'slide{i}.png')
        await b.close()
asyncio.run(main())
