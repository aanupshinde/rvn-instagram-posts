"""Retirement Planning 5-slide carousel, PHOTO version (2026-12-19): owner-supplied photos p1-p4.png (cropped from the owner's ZIP), approved wording only.
Logo small top-left on all slides; footer + disclaimer + owner photo + CTA on last slide only (owner rule 2026-12-18).
Usage: python3 make_retirement_carousel_1219.py BUILD_DIR (logo.png, owner.jpg, pf700/nd500/nd700/m500/m600/m700 .woff2)"""
import asyncio, sys, os
from playwright.async_api import async_playwright
B=os.path.abspath(sys.argv[1]); N='#001231'; NV='#0B2A66'; G='#CE8603'; SL='#B8C1D1'
CSS=f"""
@font-face{{font-family:PF;src:url(pf700.woff2);font-weight:700}}
@font-face{{font-family:ND;src:url(nd500.woff2);font-weight:500}}
@font-face{{font-family:ND;src:url(nd700.woff2);font-weight:700}}
@font-face{{font-family:M;src:url(m500.woff2);font-weight:500}}
@font-face{{font-family:M;src:url(m600.woff2);font-weight:600}}
@font-face{{font-family:M;src:url(m700.woff2);font-weight:700}}
*{{margin:0;padding:0;box-sizing:border-box}}
body{{width:1080px;height:1350px;position:relative;overflow:hidden;background:#fff;font-family:M;color:{N}}}
.bg{{position:absolute;inset:0;background:radial-gradient(900px 600px at 50% 22%,#FFF7E6 0%,#FFFFFF 70%)}}
.frame{{position:absolute;inset:34px;border:2px solid {G};border-radius:6px}}
.logo{{position:absolute;top:33px;left:49px;width:190px;z-index:5}}
.prog{{position:absolute;top:70px;right:80px;display:flex;gap:10px;z-index:5}}
.prog i{{display:block;width:44px;height:6px;border-radius:3px;background:rgba(255,255,255,.85);box-shadow:0 0 0 1px rgba(0,18,49,.12)}}
.prog i.on{{background:{G};width:72px}}
.eye{{position:absolute;left:0;right:0;text-align:center;font-weight:700;font-size:24px;letter-spacing:8px;color:{G}}}
.abs{{position:absolute}}
.c{{position:absolute;left:0;right:0;text-align:center}}
.rule{{position:absolute;left:240px;width:600px;height:20px}}
.foot{{position:absolute;left:34px;right:34px;bottom:34px;height:176px;background:{N};border-top:5px solid {G};color:#fff;text-align:center}}
.foot .p{{font-weight:700;font-size:42px;margin-top:30px;letter-spacing:1px}}
.foot .w{{font-weight:500;font-size:30px;color:#E0A63A;margin-top:10px;letter-spacing:1px}}
.foot .d{{font-weight:500;font-size:16px;color:#BCC4D6;margin-top:12px}}
"""
RULE='<svg class="rule" style="top:%dpx" viewBox="0 0 600 20"><line x1="0" y1="10" x2="270" y2="10" stroke="#CE8603" stroke-width="3"/><line x1="330" y1="10" x2="600" y2="10" stroke="#CE8603" stroke-width="3"/><polygon points="300,0 312,10 300,20 288,10" fill="#CE8603"/></svg>'
SWIRL='<svg style="position:absolute;inset:0" width="1080" height="1350" viewBox="0 0 1080 1350" fill="none"><g stroke="#CE8603" stroke-opacity=".28" stroke-width="1.5"><path d="M-40 520 C 180 380 260 700 120 900"/><path d="M-40 560 C 200 420 280 720 140 940"/><path d="M-40 600 C 220 460 300 740 160 980"/><path d="M1120 300 C 900 380 860 560 1000 700"/><path d="M1120 340 C 920 420 880 580 1020 740"/></g></svg>'
def prog(n): return '<div class="prog">'+''.join(f'<i class="{"on" if k==n else ""}"></i>' for k in range(1,6))+'</div>'
def page(body,n,foot=False):
    f=('<div class="foot"><div class="p">7744009984 &nbsp;|&nbsp; 9922894894</div><div class="w">www.rvnassociate.in</div>'
       '<div class="d">Mutual fund investments are subject to market risks. Read all scheme related documents carefully.</div></div>') if foot else ''
    return ('<html><head><meta charset="utf-8"><style>'+CSS+'</style></head><body><div class="bg"></div>'+SWIRL+
            '<div class="frame"></div><img class="logo" src="logo.png">'+prog(n)+body+f+'</body></html>')
def hero(top): return f"""<svg style="position:absolute;left:140px;top:{top}px" width="800" height="380" viewBox="0 0 800 380">
<defs><linearGradient id="g" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#F2C45A"/><stop offset="1" stop-color="#CE8603"/></linearGradient>
<linearGradient id="h1" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#0B2A66"/><stop offset="1" stop-color="#001231"/></linearGradient></defs>
<g stroke="#CE8603" stroke-opacity=".35" fill="none"><circle cx="400" cy="250" r="230"/><circle cx="400" cy="250" r="190"/><circle cx="400" cy="250" r="270" stroke-opacity=".2"/></g>
<circle cx="400" cy="250" r="150" fill="url(#g)"/>
<path d="M0 380 L0 300 C 120 230 220 270 330 280 C 450 290 560 220 680 250 C 740 265 780 280 800 290 L800 380Z" fill="#B8C1D1" fill-opacity=".55"/>
<path d="M0 380 L0 330 C 140 270 260 320 400 320 C 540 320 660 270 800 330 L800 380Z" fill="url(#h1)"/>
<path d="M360 380 C 380 350 430 340 400 322 C 380 312 420 300 440 300" stroke="#E0A63A" stroke-width="7" fill="none" stroke-linecap="round"/>
</svg>"""
FADE='linear-gradient(to bottom,rgba(255,255,255,0) 62%,#fff 100%)'
TOP='linear-gradient(to bottom,rgba(255,255,255,.9) 0,rgba(255,255,255,0) 170px)'
def photo(n): return (f'<div class="abs" style="left:0;top:0;width:1080px;height:820px;background:url(p{n}.png) center top/cover no-repeat"></div>'
  f'<div class="abs" style="left:0;top:0;width:1080px;height:820px;background:{FADE}"></div><div class="abs" style="left:0;top:0;width:1080px;height:820px;background:{TOP}"></div>')
S1=page(photo(1)+f'''<div class="eye" style="top:850px">RETIREMENT PLANNING</div>
<div class="c" style="top:900px;font-family:PF;font-weight:700;font-size:96px;line-height:1.05">Retirement Planning</div>'''+(RULE%1030)+f'''
<div class="c" style="top:1075px;font-weight:500;font-size:40px;line-height:1.4;padding:0 100px">A calm retirement starts with<br>a plan made today.</div>''',1)
S2=page(photo(2)+f'''<div class="eye" style="top:850px">RETIREMENT PLANNING</div>'''+(RULE%905)+f'''
<div class="c" style="top:950px;font-family:ND;font-weight:700;font-size:70px;line-height:1.55">रिटायरमेंट के बाद भी<br>सुकून से जीने के लिए</div>''',2)
S3=page(photo(3)+f'''<div class="eye" style="top:850px">RETIREMENT PLANNING</div>'''+(RULE%905)+f'''
<div class="c" style="top:960px;font-family:ND;font-weight:700;font-size:96px;line-height:1.5;color:{G}">आज से<br>योजना बनाएं।</div>''',3)
S4=page(photo(4)+f'''<div class="eye" style="top:850px">RETIREMENT PLANNING</div>'''+(RULE%905)+f'''
<div class="c" style="top:950px;font-family:PF;font-weight:700;font-size:70px;line-height:1.25;padding:0 70px">A calm retirement starts with <span style="color:{G}">a plan made today.</span></div>''',4)
S5=page(f'''<div class="abs" style="left:300px;top:150px;width:480px;height:520px;border-radius:240px 240px 36px 36px;background:linear-gradient(155deg,{NV},{N});box-shadow:0 36px 70px rgba(0,18,49,.28)"></div>
<div class="abs" style="left:330px;top:180px;width:420px;height:470px;border:4px solid {G};border-radius:210px 210px 22px 22px;padding:10px"><div style="width:100%;height:100%;border-radius:200px 200px 14px 14px;overflow:hidden;background:url(owner.jpg) center 12%/cover"></div></div>
<div class="c" style="top:705px;font-family:PF;font-weight:700;font-size:50px">Ram Vijay Nanekar</div>
<div class="c" style="top:775px;font-weight:700;font-size:23px;letter-spacing:4px;color:{G}">CERTIFIED FINANCIAL ADVISOR</div>
<div class="c" style="top:850px;font-family:PF;font-weight:700;font-size:62px;line-height:1.2">Talk to us about your<br><span style="color:{G}">retirement goals.</span></div>''',5,foot=True)
async def main():
    async with async_playwright() as p:
        b=await p.chromium.launch(executable_path='/usr/bin/google-chrome',args=['--no-sandbox','--allow-file-access-from-files'])
        pg=await b.new_page(viewport={'width':1080,'height':1350})
        for i,h in enumerate([S1,S2,S3,S4,S5],1):
            open(f'{B}/s{i}.html','w').write(h)
            await pg.goto(f'file://{B}/s{i}.html'); await pg.evaluate('document.fonts.ready'); await pg.wait_for_timeout(700)
            await pg.screenshot(path=f'{B}/slide{i}.png')
        await b.close()
    from PIL import Image
    c=Image.new('RGB',(1080,1920),'white'); c.paste(Image.open(f'{B}/slide1.png').convert('RGB'),(0,285)); c.save(f'{B}/story.png')
asyncio.run(main())
