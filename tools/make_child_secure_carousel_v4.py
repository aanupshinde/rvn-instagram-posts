"""Child Secure 4-slide carousel v4 (owner: 4 slides; footer only on last slide) (2026-12-18): slide 1 hook approved by owner. Same approved wording as v1; richer premium layout.
Usage: python3 make_child_secure_carousel_v3.py BUILD_DIR  (BUILD_DIR: logo.png, owner.jpg, pf700/nd500/nd700/m500/m600/m700 .woff2)"""
import asyncio, sys, os
from playwright.async_api import async_playwright
B = os.path.abspath(sys.argv[1])
N='#001231'; G='#CE8603'; S='#B8C1D1'
CSS = f"""
@font-face{{font-family:PF;src:url(pf700.woff2);font-weight:700}}
@font-face{{font-family:ND;src:url(nd500.woff2);font-weight:500}}
@font-face{{font-family:ND;src:url(nd700.woff2);font-weight:700}}
@font-face{{font-family:M;src:url(m500.woff2);font-weight:500}}
@font-face{{font-family:M;src:url(m600.woff2);font-weight:600}}
@font-face{{font-family:M;src:url(m700.woff2);font-weight:700}}
*{{margin:0;padding:0;box-sizing:border-box}}
body{{width:1080px;height:1350px;position:relative;overflow:hidden;background:#fff;font-family:M;color:{N}}}
.bg{{position:absolute;inset:0;background:radial-gradient(1000px 700px at 50% 30%,#FFF6E4 0%,#FFFFFF 65%)}}
.frame{{position:absolute;inset:34px;border:2px solid {G};border-radius:6px}}
.logo{{position:absolute;top:33px;left:49px;width:190px;z-index:5}}
.c{{position:absolute;left:0;right:0;text-align:center}}
.eyebrow{{position:absolute;left:0;right:0;text-align:center;font-weight:700;font-size:22px;letter-spacing:7px;color:{G}}}
.foot{{position:absolute;left:34px;right:34px;bottom:34px;height:176px;background:{N};border-top:5px solid {G};color:#fff;text-align:center;border-radius:0 0 4px 4px}}
.foot .p{{font-weight:700;font-size:42px;margin-top:30px;letter-spacing:1px}}
.foot .w{{font-weight:500;font-size:30px;color:#E0A63A;margin-top:10px;letter-spacing:1px}}
.foot .d{{font-weight:500;font-size:16px;color:#BCC4D6;margin-top:12px}}
.card{{position:absolute;background:#fff;border-radius:28px;box-shadow:0 24px 50px rgba(0,18,49,.13);border:1.5px solid rgba(206,134,3,.45)}}
"""
RULE=f'<svg style="position:absolute;left:240px;width:600px;height:20px;top:%dpx" viewBox="0 0 600 20"><line x1="0" y1="10" x2="270" y2="10" stroke="{G}" stroke-width="3"/><line x1="330" y1="10" x2="600" y2="10" stroke="{G}" stroke-width="3"/><polygon points="300,0 312,10 300,20 288,10" fill="{G}"/></svg>'
def sparkle(x,y,s,c=G): return f'<path d="M{x} {y-s} Q{x+s*.12} {y-s*.12} {x+s} {y} Q{x+s*.12} {y+s*.12} {x} {y+s} Q{x-s*.12} {y+s*.12} {x-s} {y} Q{x-s*.12} {y-s*.12} {x} {y-s}Z" fill="{c}"/>'
# original vector icons (drawn in CSS/SVG, no third-party art)
CAP=f'<polygon points="0,-34 60,-8 0,18 -60,-8" fill="{N}"/><path d="M-34 4 L-34 30 Q0 50 34 30 L34 4 L0 20Z" fill="#0B2A66"/><path d="M50 -4 L50 30" stroke="{G}" stroke-width="4"/><circle cx="50" cy="36" r="8" fill="{G}"/><circle cx="0" cy="-6" r="5" fill="{G}"/>'
BOOK=f'<path d="M-46 -22 Q-16 -30 0 -18 Q16 -30 46 -22 L46 30 Q16 22 0 34 Q-16 22 -46 30Z" fill="#fff" stroke="{G}" stroke-width="4" stroke-linejoin="round"/><path d="M0 -18 L0 34" stroke="{G}" stroke-width="3"/><path d="M-30 -4 Q-14 -8 -6 0 M-30 8 Q-14 4 -6 12 M30 -4 Q14 -8 6 0 M30 8 Q14 4 6 12" stroke="{S}" stroke-width="3" fill="none"/>'
SHIELD=f'<path d="M0 -40 L38 -26 L38 4 Q38 30 0 44 Q-38 30 -38 4 L-38 -26Z" fill="{N}"/><path d="M-16 2 L-4 14 L18 -10" stroke="{G}" stroke-width="7" fill="none" stroke-linecap="round" stroke-linejoin="round"/>'
COIN=f'<path d="M0 22 C -30 0 -26 -24 -12 -24 C -6 -24 -2 -20 0 -15 C 2 -20 6 -24 12 -24 C 26 -24 30 0 0 22Z" fill="{G}"/>'
def badge(x,y,r,inner,bg='#fff',ring=G): return f'<g transform="translate({x} {y})"><circle r="{r}" fill="{bg}" stroke="{ring}" stroke-width="3"/><g transform="scale({r/62:.3f})">{inner}</g></g>'
HERO1=f"""<svg style="position:absolute;left:0;top:690px" width="1080" height="450" viewBox="0 0 1080 450">
<defs><radialGradient id="rg" cx="50%" cy="40%" r="60%"><stop offset="0" stop-color="#FFF3D6"/><stop offset="1" stop-color="#FBE2A6"/></radialGradient>
<linearGradient id="nv" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#0B2A66"/><stop offset="1" stop-color="{N}"/></linearGradient></defs>
<circle cx="540" cy="225" r="190" fill="url(#rg)"/>
<circle cx="540" cy="225" r="190" fill="none" stroke="{G}" stroke-opacity=".5" stroke-width="2"/>
<circle cx="540" cy="225" r="215" fill="none" stroke="{G}" stroke-opacity=".22" stroke-width="1.5" stroke-dasharray="4 10"/>
<circle cx="540" cy="225" r="135" fill="url(#nv)"/>
<circle cx="540" cy="225" r="135" fill="none" stroke="{G}" stroke-width="5"/>
<g transform="translate(540 212) scale(1.4)">{CAP}</g>
{badge(250,110,54,BOOK)}{badge(830,110,54,SHIELD)}{badge(250,340,48,COIN)}{badge(830,340,48,f'<path d="M0 -30 L8 -10 L30 -10 L12 4 L18 26 L0 14 L-18 26 L-12 4 L-30 -10 L-8 -10Z" fill="{G}"/>')}
{sparkle(120,200,22)}{sparkle(960,250,26)}{sparkle(880,420,14)}
</svg>"""
def page(body):
    return ('<html><head><meta charset="utf-8"><style>'+CSS+'</style></head><body><div class="bg"></div><div class="frame"></div>'
     '<img class="logo" src="logo.png">'+body+
     '<div class="foot"><div class="p">7744009984 &nbsp;|&nbsp; 9922894894</div><div class="w">www.rvnassociate.in</div>'
     '<div class="d">Mutual fund investments are subject to market risks. Read all scheme related documents carefully.</div></div></body></html>')

def page_nf(body):
    return ('<html><head><meta charset="utf-8"><style>'+CSS+'</style></head><body><div class="bg"></div><div class="frame"></div>'
     '<img class="logo" src="logo.png">'+body+'</body></html>')
S1=page_nf(f'''<div class="eyebrow" style="top:150px">CHILD SECURE</div>
<div class="c" style="top:200px;font-family:ND;font-weight:700;font-size:66px;line-height:1.5">बच्चों की पढ़ाई का खर्च बढ़ रहा है,<br><span style="color:{G}">प्लानिंग कब शुरू करेंगे?</span></div>
{RULE%(480)}
<div class="c" style="top:510px;font-weight:600;font-size:30px;line-height:1.4;color:#33415C">Plan today for your child's education and dreams.</div>
{HERO1}''')
S2=page_nf(f'''<div class="eyebrow" style="top:170px">CHILD SECURE</div>
{RULE%(214)}
<div class="card" style="left:110px;top:290px;width:860px;height:400px"></div>
<div class="c" style="top:330px;font-family:ND;font-weight:700;font-size:62px;line-height:1.5">बच्चों के <span style="color:{G}">सपनों</span> और<br><span style="color:{G}">शिक्षा</span> के लिए आज ही<br>योजना बनाएं,</div>
<div class="c" style="top:610px;font-family:ND;font-weight:500;font-size:40px;line-height:1.5;color:#33415C">ताकि भविष्य में कोई कमी न रहे।</div>
<svg style="position:absolute;left:0;top:740px" width="1080" height="330" viewBox="0 0 1080 330">
<defs><radialGradient id="rg2" cx="50%" cy="40%" r="60%"><stop offset="0" stop-color="#FFF3D6"/><stop offset="1" stop-color="#FBE2A6"/></radialGradient></defs>
<path d="M140 330 L140 150 A400 150 0 0 1 940 150 L940 330Z" fill="url(#rg2)"/>
<path d="M140 330 L140 150 A400 150 0 0 1 940 150 L940 330" fill="none" stroke="{G}" stroke-opacity=".5" stroke-width="2"/>
{badge(250,170,74,BOOK,ring=G)}{badge(540,150,86,CAP,bg=N,ring=G)}{badge(830,170,74,SHIELD,ring=G)}
{sparkle(120,90,20)}{sparkle(960,80,22)}
</svg>''')
S3=page_nf(f'''<div class="eyebrow" style="top:150px">CHILD SECURE</div>
<div class="c" style="top:260px;font-family:PF;font-weight:700;font-size:80px;line-height:1.25">Secure their future<br>with <span style="color:{G}">the right guidance.</span></div>
{RULE%(560)}
<div class="c" style="top:600px;font-weight:600;font-size:34px;line-height:1.5;color:#33415C">Plan today for your child's education and dreams.</div>
<svg style="position:absolute;left:0;top:760px" width="1080" height="330" viewBox="0 0 1080 330">
<path d="M140 330 L140 150 A400 150 0 0 1 940 150 L940 330Z" fill="#FFF3D6"/>
<path d="M140 330 L140 150 A400 150 0 0 1 940 150 L940 330" fill="none" stroke="{G}" stroke-opacity=".5" stroke-width="2"/>
{badge(250,170,74,BOOK)}{badge(540,150,86,CAP,bg=N,ring=G)}{badge(830,170,74,SHIELD)}
</svg>''')
S4=page(f'''<div class="eyebrow" style="top:150px">MEET YOUR ADVISOR</div>
<div style="position:absolute;left:390px;top:200px;width:300px;height:360px;border-radius:150px 150px 20px 20px;background:linear-gradient(160deg,#0B2A66,{N});box-shadow:0 20px 40px rgba(0,18,49,.22)"></div>
<div style="position:absolute;left:408px;top:216px;width:264px;height:326px;border:3px solid {G};border-radius:132px 132px 14px 14px;padding:8px"><div style="width:100%;height:100%;border-radius:124px 124px 8px 8px;overflow:hidden;background:url(owner.jpg) center 12%/cover"></div></div>
<div class="c" style="top:590px;font-family:PF;font-weight:700;font-size:48px">Ram Vijay Nanekar</div>
<div class="c" style="top:656px;font-weight:700;font-size:21px;letter-spacing:4px;color:{G}">CERTIFIED FINANCIAL ADVISOR</div>
<div class="c" style="top:730px;font-family:PF;font-weight:700;font-size:50px;line-height:1.2">Talk to us about your<br>child's future.</div>
<div class="c" style="top:880px"><span style="display:inline-block;background:{N};color:#fff;font-weight:700;font-size:28px;padding:14px 38px;border-radius:40px;border:2px solid {G}">Call or WhatsApp: 7744009984</span></div>''')

async def main():
    async with async_playwright() as p:
        b=await p.chromium.launch(executable_path='/usr/bin/google-chrome',args=['--no-sandbox','--allow-file-access-from-files'])
        pg=await b.new_page(viewport={'width':1080,'height':1350})
        for i,h in enumerate([S1,S2,S3,S4],1):
            open(f'{B}/v4s{i}.html','w').write(h)
            await pg.goto(f'file://{B}/v4s{i}.html'); await pg.evaluate('document.fonts.ready'); await pg.wait_for_timeout(700)
            await pg.screenshot(path=f'{B}/v4slide{i}.png')
        await b.close()
    from PIL import Image
    c=Image.new('RGB',(1080,1920),'white'); c.paste(Image.open(f'{B}/v4slide1.png').convert('RGB'),(0,285)); c.save(f'{B}/v4story.png')
asyncio.run(main())
