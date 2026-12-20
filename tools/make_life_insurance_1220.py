"""Life Insurance single post (2026-12-20), approved wording only. Hero: home under a gold shield with family (illustration).
Usage: python3 make_life_insurance_1220.py BUILD_DIR (logo.png, pf700/nd500/nd700/m500/m600/m700 .woff2)"""
import asyncio, sys, os
from playwright.async_api import async_playwright
B=os.path.abspath(sys.argv[1]); N='#001231'; NV='#0B2A66'; G='#CE8603'
CSS=f"""
@font-face{{font-family:PF;src:url(pf700.woff2);font-weight:700}}
@font-face{{font-family:ND;src:url(nd500.woff2);font-weight:500}}
@font-face{{font-family:ND;src:url(nd700.woff2);font-weight:700}}
@font-face{{font-family:M;src:url(m500.woff2);font-weight:500}}
@font-face{{font-family:M;src:url(m700.woff2);font-weight:700}}
*{{margin:0;padding:0;box-sizing:border-box}}
body{{width:1080px;height:1350px;position:relative;overflow:hidden;background:#fff;font-family:M;color:{N}}}
.bg{{position:absolute;inset:0;background:radial-gradient(900px 600px at 50% 40%,#FFF7E6 0%,#FFFFFF 70%)}}
.frame{{position:absolute;inset:34px;border:2px solid {G};border-radius:6px}}
.logo{{position:absolute;top:33px;left:49px;width:190px;z-index:5}}
.c{{position:absolute;left:0;right:0;text-align:center}}
.rule{{position:absolute;left:240px;width:600px;height:20px}}
.foot{{position:absolute;left:34px;right:34px;bottom:34px;height:176px;background:{N};border-top:5px solid {G};color:#fff;text-align:center}}
.foot .p{{font-weight:700;font-size:42px;margin-top:40px;letter-spacing:1px}}
.foot .w{{font-weight:500;font-size:30px;color:#E0A63A;margin-top:12px;letter-spacing:1px}}
"""
RULE='<svg class="rule" style="top:%dpx" viewBox="0 0 600 20"><line x1="0" y1="10" x2="270" y2="10" stroke="#CE8603" stroke-width="3"/><line x1="330" y1="10" x2="600" y2="10" stroke="#CE8603" stroke-width="3"/><polygon points="300,0 312,10 300,20 288,10" fill="#CE8603"/></svg>'
SWIRL='<svg style="position:absolute;inset:0" width="1080" height="1350" viewBox="0 0 1080 1350" fill="none"><g stroke="#CE8603" stroke-opacity=".28" stroke-width="1.5"><path d="M-40 520 C 180 380 260 700 120 900"/><path d="M-40 560 C 200 420 280 720 140 940"/><path d="M1120 300 C 900 380 860 560 1000 700"/><path d="M1120 340 C 920 420 880 580 1020 740"/></g></svg>'
def person(x,y,h,col,skirt=False):
    r=h*0.16; 
    body=f'<path d="M{x-h*.17} {y} L{x-h*.12} {y-h*.55} Q{x} {y-h*.62} {x+h*.12} {y-h*.55} L{x+h*.17} {y}Z" fill="{col}"/>' if not skirt else f'<path d="M{x-h*.22} {y} L{x-h*.1} {y-h*.55} Q{x} {y-h*.62} {x+h*.1} {y-h*.55} L{x+h*.22} {y}Z" fill="{col}"/>'
    return f'<circle cx="{x}" cy="{y-h*.76}" r="{r}" fill="{col}"/>'+body
HERO=f"""<svg style="position:absolute;left:190px;top:590px" width="700" height="350" viewBox="0 0 800 400" preserveAspectRatio="xMidYMid meet">
<defs><linearGradient id="g" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#F2C45A"/><stop offset="1" stop-color="#CE8603"/></linearGradient>
<linearGradient id="h1" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#0B2A66"/><stop offset="1" stop-color="#001231"/></linearGradient></defs>
<g stroke="#CE8603" stroke-opacity=".35" fill="none"><circle cx="400" cy="210" r="205"/><circle cx="400" cy="210" r="245" stroke-opacity=".2"/></g>
<path d="M400 20 L600 85 L600 215 C600 300 520 350 400 392 C280 350 200 300 200 215 L200 85Z" fill="url(#g)"/>
<path d="M400 42 L582 100 L582 214 C582 288 512 332 400 370 C288 332 218 288 218 214 L218 100Z" fill="#fff"/>
<path d="M400 90 L500 170 L500 290 L300 290 L300 170Z" fill="url(#h1)"/>
<path d="M280 178 L400 78 L520 178" stroke="#CE8603" stroke-width="12" fill="none" stroke-linejoin="round" stroke-linecap="round"/>
<rect x="378" y="228" width="44" height="62" rx="4" fill="#F2C45A"/>
<rect x="326" y="190" width="36" height="36" rx="3" fill="#F2C45A" fill-opacity=".9"/><rect x="438" y="190" width="36" height="36" rx="3" fill="#F2C45A" fill-opacity=".9"/>
{person(215,376,150,N)}{person(280,376,130,G,True)}{person(525,376,92,N)}{person(585,376,108,G,True)}
<line x1="120" y1="376" x2="680" y2="376" stroke="#B8C1D1" stroke-width="4" stroke-linecap="round"/>
</svg>"""
body=f'''<div class="c" style="top:215px;font-weight:700;font-size:24px;letter-spacing:8px;color:{G}">LIFE INSURANCE</div>'''+(RULE%262)+f'''
<div class="c" style="top:300px;font-family:ND;font-weight:700;font-size:62px;line-height:1.5;padding:0 70px">परिवार की आय और सपने<br>सुरक्षित रखने का <span style="color:{G}">सबसे<br>सरल तरीका,</span> आज ही समझें।</div>'''+HERO+f'''
<div class="c" style="top:985px;font-family:PF;font-weight:700;font-size:44px;line-height:1.35;padding:0 80px">Life Insurance helps protect your<br>family's income and <span style="color:{G}">future plans.</span></div>
<div class="foot"><div class="p">7744009984 &nbsp;|&nbsp; 9922894894</div><div class="w">www.rvnassociate.in</div></div>'''
H='<html><head><meta charset="utf-8"><style>'+CSS+'</style></head><body><div class="bg"></div>'+SWIRL+'<div class="frame"></div><img class="logo" src="logo.png">'+body+'</body></html>'
async def main():
    async with async_playwright() as p:
        b=await p.chromium.launch(executable_path='/usr/bin/google-chrome',args=['--no-sandbox','--allow-file-access-from-files'])
        pg=await b.new_page(viewport={'width':1080,'height':1350})
        open(f'{B}/s1.html','w').write(H)
        await pg.goto(f'file://{B}/s1.html'); await pg.evaluate('document.fonts.ready'); await pg.wait_for_timeout(700)
        await pg.screenshot(path=f'{B}/slide1.png'); await b.close()
    from PIL import Image
    c=Image.new('RGB',(1080,1920),'white'); c.paste(Image.open(f'{B}/slide1.png').convert('RGB'),(0,285)); c.save(f'{B}/story.png')
asyncio.run(main())
