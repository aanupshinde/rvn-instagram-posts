"""Child Secure 4-slide carousel v6 (2026-12-18): owner-supplied people photos, more colour.
Logo top-left on all slides; footer + disclaimer + owner photo + CTA only on last slide.
Usage: python3 make_child_secure_carousel_v5.py BUILD_DIR (logo.png, owner.jpg, pf700/nd500/nd700/m500/m600/m700 .woff2)"""
import asyncio, sys, os
from playwright.async_api import async_playwright
B=os.path.abspath(sys.argv[1]); N='#001231'; NV='#0B2A66'; G='#CE8603'; GL='#F2C45A'; SL='#B8C1D1'; INK='#33415C'
CSS=f"""
@font-face{{font-family:PF;src:url(pf700.woff2);font-weight:700}}
@font-face{{font-family:ND;src:url(nd500.woff2);font-weight:500}}
@font-face{{font-family:ND;src:url(nd700.woff2);font-weight:700}}
@font-face{{font-family:M;src:url(m500.woff2);font-weight:500}}
@font-face{{font-family:M;src:url(m600.woff2);font-weight:600}}
@font-face{{font-family:M;src:url(m700.woff2);font-weight:700}}
*{{margin:0;padding:0;box-sizing:border-box}}
body{{width:1080px;height:1350px;position:relative;overflow:hidden;background:#fff;font-family:M;color:{N}}}
.glow{{position:absolute;border-radius:50%;filter:blur(70px)}}
.frame{{position:absolute;inset:34px;border:2px solid {G};border-radius:6px}}
.logo{{position:absolute;top:33px;left:49px;width:190px;z-index:5}}
.prog{{position:absolute;top:70px;right:80px;display:flex;gap:10px;z-index:5}}
.prog i{{display:block;width:44px;height:6px;border-radius:3px;background:#E6E9F0}}
.prog i.on{{background:{G};width:72px}}
.eye{{position:absolute;left:90px;font-weight:700;font-size:22px;letter-spacing:7px;color:{G}}}
.abs{{position:absolute}}
.card{{position:absolute;border-radius:36px;background:rgba(255,255,255,.72);backdrop-filter:blur(10px);border:1.5px solid rgba(206,134,3,.35);box-shadow:0 30px 60px rgba(0,18,49,.10)}}
.navy{{position:absolute;border-radius:40px;background:linear-gradient(155deg,{NV},{N});box-shadow:0 36px 70px rgba(0,18,49,.28);overflow:hidden}}
.foot{{position:absolute;left:34px;right:34px;bottom:34px;height:176px;background:{N};border-top:5px solid {G};color:#fff;text-align:center;border-radius:0 0 4px 4px}}
.foot .p{{font-weight:700;font-size:42px;margin-top:30px;letter-spacing:1px}}
.foot .w{{font-weight:500;font-size:30px;color:#E0A63A;margin-top:10px;letter-spacing:1px}}
.foot .d{{font-weight:500;font-size:16px;color:#BCC4D6;margin-top:12px}}
.ic{{position:absolute;width:150px;height:150px;border-radius:50%;background:#fff;box-shadow:0 18px 36px rgba(0,18,49,.18);display:flex;align-items:center;justify-content:center;border:2px solid rgba(206,134,3,.5)}}
.row{{position:absolute;left:90px;right:90px;height:150px;border-radius:30px;background:#fff;box-shadow:0 18px 40px rgba(0,18,49,.09);border:1.5px solid rgba(206,134,3,.3);display:flex;align-items:center;padding:0 34px;gap:30px}}
.row .t{{font-family:PF;font-weight:700;font-size:40px;line-height:1.1}}
.row .s{{font-weight:500;font-size:24px;color:{INK};margin-top:6px}}
"""
def prog(n): return '<div class="prog">'+''.join(f'<i class="{"on" if k==n else ""}"></i>' for k in range(1,5))+'</div>'
def page(body,n,foot=False):
    f=(f'<div class="foot"><div class="p">7744009984 &nbsp;|&nbsp; 9922894894</div><div class="w">www.rvnassociate.in</div>'
       f'<div class="d">Mutual fund investments are subject to market risks. Read all scheme related documents carefully.</div></div>') if foot else ''
    return ('<html><head><meta charset="utf-8"><style>'+CSS+'</style></head><body>'
      '<div class="glow" style="left:600px;top:-120px;width:600px;height:600px;background:rgba(242,196,90,.28)"></div>'
      ''
      '<div class="frame"></div><img class="logo" src="logo.png">'+prog(n)+body+f+'</body></html>')
# original vector icons
CAP=f'<polygon points="0,-34 60,-8 0,18 -60,-8" fill="{N}"/><path d="M-34 4 L-34 30 Q0 50 34 30 L34 4 L0 20Z" fill="{NV}"/><path d="M50 -4 L50 30" stroke="{G}" stroke-width="4"/><circle cx="50" cy="36" r="8" fill="{G}"/><circle cx="0" cy="-6" r="5" fill="{G}"/>'
BOOK=f'<path d="M-46 -22 Q-16 -30 0 -18 Q16 -30 46 -22 L46 30 Q16 22 0 34 Q-16 22 -46 30Z" fill="#fff" stroke="{G}" stroke-width="4" stroke-linejoin="round"/><path d="M0 -18 L0 34" stroke="{G}" stroke-width="3"/><path d="M-30 -4 Q-14 -8 -6 0 M-30 8 Q-14 4 -6 12 M30 -4 Q14 -8 6 0 M30 8 Q14 4 6 12" stroke="{SL}" stroke-width="3" fill="none"/>'
SHIELD=f'<path d="M0 -40 L38 -26 L38 4 Q38 30 0 44 Q-38 30 -38 4 L-38 -26Z" fill="{N}"/><path d="M-16 2 L-4 14 L18 -10" stroke="{G}" stroke-width="7" fill="none" stroke-linecap="round" stroke-linejoin="round"/>'
HEART=f'<path d="M0 26 C -34 2 -30 -26 -14 -26 C -6 -26 -2 -20 0 -14 C 2 -20 6 -26 14 -26 C 30 -26 34 2 0 26Z" fill="{G}"/>'
STAR=f'<path d="M0 -30 L8 -10 L30 -10 L12 4 L18 26 L0 14 L-18 26 L-12 4 L-30 -10 L-8 -10Z" fill="{G}"/>'
def icon(x,y,inner,scale=1.6): return f'<div class="ic" style="left:{x-75}px;top:{y-75}px"><svg width="110" height="110" viewBox="-60 -60 120 120" style="transform:scale({scale/1.6:.2f})">{inner}</svg></div>'
def sv_icon(inner,s=1.0,size=110): return f'<svg width="{size}" height="{size}" viewBox="-60 -60 120 120">{inner}</svg>'

FADE='linear-gradient(to bottom,rgba(255,255,255,0) 58%,#fff 100%)'
def photo(src,top,h,pos='center 30%'):
    return f'<div class="abs" style="left:0;top:{top}px;width:1080px;height:{h}px;background:url({src}) {pos}/cover no-repeat"></div><div class="abs" style="left:0;top:{top}px;width:1080px;height:{h}px;background:{FADE}"></div>'
# ---- Slide 1: family at study table (owner-supplied photo)
S1=page(photo('family.png',0,840,'center 35%')+f'''
<div class="eye" style="top:840px">CHILD SECURE</div>
<div class="abs" style="left:90px;top:880px;font-family:ND;font-weight:700;font-size:60px;line-height:1.5;width:900px">बच्चों की पढ़ाई का खर्च<br>बढ़ रहा है,<br><span style="color:{G}">प्लानिंग कब शुरू करेंगे?</span></div>
<div class="abs" style="left:90px;top:1190px;height:64px;padding:0 34px;border-radius:40px;background:{N};color:#fff;font-weight:600;font-size:26px;line-height:64px">Plan today for your child's education and dreams.</div>''',1)
# ---- Slide 2: mother and son walking to school + approved Hindi line
S2=page(photo('walk.png',0,900,'center 45%')+f'''
<div class="card" style="left:90px;top:700px;width:900px;height:400px;background:rgba(255,255,255,.92)"></div>
<div class="abs" style="left:90px;top:735px;width:900px;text-align:center;font-family:ND;font-weight:700;font-size:56px;line-height:1.5">बच्चों के <span style="color:{G}">सपनों</span> और<br><span style="color:{G}">शिक्षा</span> के लिए आज ही<br>योजना बनाएं,</div>
<div class="abs" style="left:90px;top:985px;width:900px;text-align:center;font-family:ND;font-weight:500;font-size:36px;color:{INK}">ताकि भविष्य में कोई कमी न रहे।</div>
<div class="abs" style="left:440px;top:1050px;width:200px;height:6px;border-radius:3px;background:{G}"></div>''',2)
# ---- Slide 3: girl with notebook in gold arch + three gold pills
S3=page(f'''<div class="eye" style="top:200px">CHILD SECURE</div>
<div class="abs" style="left:90px;top:245px;font-family:PF;font-weight:700;font-size:70px;line-height:1.18;width:900px">Secure their future with <span style="color:{G}">the right guidance.</span></div>
<div class="navy" style="left:310px;top:500px;width:460px;height:540px;border-radius:230px 230px 30px 30px"></div>
<div class="abs" style="left:330px;top:520px;width:420px;height:500px;border:4px solid {G};border-radius:210px 210px 20px 20px;overflow:hidden;background:url(girl.png) center 22%/cover"></div>
<div class="abs" style="left:330px;top:860px;width:420px;height:160px;background:linear-gradient(to bottom,rgba(255,255,255,0),#fff 85%)"></div>
<div class="abs" style="left:90px;top:1080px;width:900px;text-align:center"><span style="display:inline-block;margin:0 8px;padding:12px 28px;border-radius:30px;background:{GL};color:{N};font-weight:700;font-size:24px">Education</span><span style="display:inline-block;margin:0 8px;padding:12px 28px;border-radius:30px;background:{N};color:#fff;font-weight:700;font-size:24px">Dreams</span><span style="display:inline-block;margin:0 8px;padding:12px 28px;border-radius:30px;background:{G};color:#fff;font-weight:700;font-size:24px">Security</span></div>''',3)

S4=page(f'''<div class="eye" style="top:200px">MEET YOUR ADVISOR</div>
<div class="navy" style="left:300px;top:215px;width:480px;height:520px;border-radius:240px 240px 36px 36px"></div>
<div class="abs" style="left:330px;top:245px;width:420px;height:470px;border:4px solid {G};border-radius:210px 210px 22px 22px;padding:10px"><div style="width:100%;height:100%;border-radius:200px 200px 14px 14px;overflow:hidden;background:url(owner.jpg) center 12%/cover"></div></div>
<div class="abs" style="left:0;right:0;top:785px;text-align:center;font-family:PF;font-weight:700;font-size:52px">Ram Vijay Nanekar</div>
<div class="abs" style="left:0;right:0;top:855px;text-align:center;font-weight:700;font-size:23px;letter-spacing:4px;color:{G}">CERTIFIED FINANCIAL ADVISOR</div>
<div class="abs" style="left:0;right:0;top:915px;text-align:center;font-family:PF;font-weight:700;font-size:44px;line-height:1.2">Talk to us about your<br>child's future.</div>
<div class="abs" style="left:0;right:0;top:1030px;text-align:center"><span style="display:inline-block;background:{N};color:#fff;font-weight:700;font-size:28px;padding:14px 38px;border-radius:40px;border:2px solid {G}">Call or WhatsApp: 7744009984</span></div>''',4,foot=True)

async def main():
    async with async_playwright() as p:
        b=await p.chromium.launch(executable_path='/usr/bin/google-chrome',args=['--no-sandbox','--allow-file-access-from-files'])
        pg=await b.new_page(viewport={'width':1080,'height':1350})
        for i,h in enumerate([S1,S2,S3,S4],1):
            open(f'{B}/v6s{i}.html','w').write(h)
            await pg.goto(f'file://{B}/v6s{i}.html'); await pg.evaluate('document.fonts.ready'); await pg.wait_for_timeout(700)
            await pg.screenshot(path=f'{B}/v6slide{i}.png')
        await b.close()
    from PIL import Image
    c=Image.new('RGB',(1080,1920),'white'); c.paste(Image.open(f'{B}/v6slide1.png').convert('RGB'),(0,285)); c.save(f'{B}/v6story.png')
asyncio.run(main())
