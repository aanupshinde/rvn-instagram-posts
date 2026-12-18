"""Child Secure 4-slide carousel v5 (2026-12-18): modern layout.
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
      '<div class="glow" style="left:-160px;top:820px;width:500px;height:500px;background:rgba(206,134,3,.12)"></div>'
      '<div class="frame"></div><img class="logo" src="logo.png">'+prog(n)+body+f+'</body></html>')
# original vector icons
CAP=f'<polygon points="0,-34 60,-8 0,18 -60,-8" fill="{N}"/><path d="M-34 4 L-34 30 Q0 50 34 30 L34 4 L0 20Z" fill="{NV}"/><path d="M50 -4 L50 30" stroke="{G}" stroke-width="4"/><circle cx="50" cy="36" r="8" fill="{G}"/><circle cx="0" cy="-6" r="5" fill="{G}"/>'
BOOK=f'<path d="M-46 -22 Q-16 -30 0 -18 Q16 -30 46 -22 L46 30 Q16 22 0 34 Q-16 22 -46 30Z" fill="#fff" stroke="{G}" stroke-width="4" stroke-linejoin="round"/><path d="M0 -18 L0 34" stroke="{G}" stroke-width="3"/><path d="M-30 -4 Q-14 -8 -6 0 M-30 8 Q-14 4 -6 12 M30 -4 Q14 -8 6 0 M30 8 Q14 4 6 12" stroke="{SL}" stroke-width="3" fill="none"/>'
SHIELD=f'<path d="M0 -40 L38 -26 L38 4 Q38 30 0 44 Q-38 30 -38 4 L-38 -26Z" fill="{N}"/><path d="M-16 2 L-4 14 L18 -10" stroke="{G}" stroke-width="7" fill="none" stroke-linecap="round" stroke-linejoin="round"/>'
HEART=f'<path d="M0 26 C -34 2 -30 -26 -14 -26 C -6 -26 -2 -20 0 -14 C 2 -20 6 -26 14 -26 C 30 -26 34 2 0 26Z" fill="{G}"/>'
STAR=f'<path d="M0 -30 L8 -10 L30 -10 L12 4 L18 26 L0 14 L-18 26 L-12 4 L-30 -10 L-8 -10Z" fill="{G}"/>'
def icon(x,y,inner,scale=1.6): return f'<div class="ic" style="left:{x-75}px;top:{y-75}px"><svg width="110" height="110" viewBox="-60 -60 120 120" style="transform:scale({scale/1.6:.2f})">{inner}</svg></div>'
def sv_icon(inner,s=1.0,size=110): return f'<svg width="{size}" height="{size}" viewBox="-60 -60 120 120">{inner}</svg>'
# ---- Slide 1: hook
S1=page(f'''<div class="eye" style="top:200px">CHILD SECURE</div>
<div class="abs" style="left:90px;top:250px;font-family:ND;font-weight:700;font-size:64px;line-height:1.5;width:900px">बच्चों की पढ़ाई का खर्च<br>बढ़ रहा है,<br><span style="color:{G}">प्लानिंग कब शुरू करेंगे?</span></div>
<div class="abs" style="left:90px;top:600px;font-weight:600;font-size:30px;color:{INK}">Plan today for your child's education and dreams.</div>
<div class="navy" style="left:60px;top:690px;width:960px;height:520px">
 <svg style="position:absolute;inset:0" width="960" height="520" viewBox="0 0 960 520" fill="none">
  <circle cx="480" cy="260" r="210" stroke="{GL}" stroke-opacity=".35" stroke-width="2"/>
  <circle cx="480" cy="260" r="290" stroke="{GL}" stroke-opacity=".18" stroke-width="1.5" stroke-dasharray="3 9"/>
  <circle cx="480" cy="260" r="150" fill="{G}" fill-opacity=".14"/>
  <path d="M0 470 Q480 360 960 470" stroke="{GL}" stroke-opacity=".3" stroke-width="2" fill="none"/>
 </svg>
 <div class="abs" style="left:330px;top:110px;width:300px;height:300px;border-radius:50%;background:linear-gradient(160deg,{GL},{G});box-shadow:0 20px 40px rgba(0,0,0,.25)"></div>
 <svg class="abs" style="left:375px;top:150px" width="210" height="210" viewBox="-60 -60 120 120">{CAP}</svg>
 <div class="ic" style="left:90px;top:120px;width:130px;height:130px"><svg width="90" height="90" viewBox="-60 -60 120 120">{BOOK}</svg></div>
 <div class="ic" style="left:740px;top:120px;width:130px;height:130px"><svg width="90" height="90" viewBox="-60 -60 120 120">{SHIELD}</svg></div>
 <div class="ic" style="left:90px;top:300px;width:130px;height:130px"><svg width="80" height="80" viewBox="-60 -60 120 120">{HEART}</svg></div>
 <div class="ic" style="left:740px;top:300px;width:130px;height:130px"><svg width="80" height="80" viewBox="-60 -60 120 120">{STAR}</svg></div>
</div>''',1)
# ---- Slide 2: approved Hindi line in glass card
S2=page(f'''<div class="eye" style="top:200px">CHILD SECURE</div>
<div class="card" style="left:90px;top:280px;width:900px;height:520px"></div>
<div class="abs" style="left:90px;top:335px;width:900px;text-align:center;font-family:ND;font-weight:700;font-size:62px;line-height:1.55">बच्चों के <span style="color:{G}">सपनों</span> और<br><span style="color:{G}">शिक्षा</span> के लिए आज ही<br>योजना बनाएं,</div>
<div class="abs" style="left:90px;top:668px;width:900px;text-align:center;font-family:ND;font-weight:500;font-size:40px;color:{INK}">ताकि भविष्य में कोई कमी न रहे।</div>
<div class="ic" style="left:200px;top:880px"><svg width="90" height="90" viewBox="-60 -60 120 120">{BOOK}</svg></div>
<div class="ic" style="left:465px;top:880px;width:150px;height:150px;background:{N}"><svg width="100" height="100" viewBox="-60 -60 120 120">{CAP}</svg></div>
<div class="ic" style="left:730px;top:880px"><svg width="90" height="90" viewBox="-60 -60 120 120">{SHIELD}</svg></div>''',2)
# ---- Slide 3: headline + three rows
def row(y,title,sub,inner):
    return (f'<div class="row" style="top:{y}px"><div style="width:96px;height:96px;border-radius:50%;background:{N};display:flex;align-items:center;justify-content:center;flex-shrink:0">'
            f'<svg width="66" height="66" viewBox="-60 -60 120 120">{inner}</svg></div><div><div class="t">{title}</div><div class="s">{sub}</div></div></div>')
S3=page(f'''<div class="eye" style="top:200px">CHILD SECURE</div>
<div class="abs" style="left:90px;top:250px;font-family:PF;font-weight:700;font-size:84px;line-height:1.18;width:900px">Secure their future with <span style="color:{G}">the right guidance.</span></div>
<div class="abs" style="left:90px;top:590px;font-weight:600;font-size:30px;color:{INK}">Plan today for your child's education and dreams.</div>
{row(655,"Education","Plan for school, college and beyond.",BOOK)}
{row(835,"Dreams","Support the dreams your child chooses.",STAR)}
{row(1015,"Security","Protect what matters most, step by step.",SHIELD)}''',3)
# ---- Slide 4: advisor + CTA + footer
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
            open(f'{B}/v5s{i}.html','w').write(h)
            await pg.goto(f'file://{B}/v5s{i}.html'); await pg.evaluate('document.fonts.ready'); await pg.wait_for_timeout(700)
            await pg.screenshot(path=f'{B}/v5slide{i}.png')
        await b.close()
    from PIL import Image
    c=Image.new('RGB',(1080,1920),'white'); c.paste(Image.open(f'{B}/v5slide1.png').convert('RGB'),(0,285)); c.save(f'{B}/v5story.png')
asyncio.run(main())
