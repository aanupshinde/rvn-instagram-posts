"""Life Insurance carousel 2026-12-27: 5 slides 1080x1350 + Story 1080x1920 from owner-supplied photos.
Usage: python3 make_life_insurance_1227.py BUILD_DIR OUT_DIR
BUILD_DIR: logo.png (original), owner.jpg (original), p1..p4.png (supplied photos), fonts pf700 nd500 nd700 m500 m600 m700 .woff2"""
import asyncio, sys, os
from playwright.async_api import async_playwright
B=os.path.abspath(sys.argv[1]); O=os.path.abspath(sys.argv[2]); os.makedirs(O,exist_ok=True)
N='#001231'; G='#CE8603'
CSS=f"""
@font-face{{font-family:PF;src:url(pf700.woff2);font-weight:700}}
@font-face{{font-family:ND;src:url(nd500.woff2);font-weight:500}}
@font-face{{font-family:ND;src:url(nd700.woff2);font-weight:700}}
@font-face{{font-family:M;src:url(m500.woff2);font-weight:500}}
@font-face{{font-family:M;src:url(m600.woff2);font-weight:600}}
@font-face{{font-family:M;src:url(m700.woff2);font-weight:700}}
*{{margin:0;padding:0;box-sizing:border-box}}
body{{position:relative;overflow:hidden;background:#fff;font-family:M;color:{N}}}
.frame{{position:absolute;inset:34px;border:2px solid {G};border-radius:6px;z-index:6;pointer-events:none}}
.logo{{position:absolute;top:33px;left:49px;width:190px;z-index:7}}
.dots{{position:absolute;right:80px;top:70px;display:flex;gap:10px;z-index:7}}
.dots i{{display:block;width:44px;height:7px;border-radius:4px;background:#E3E7EE}}
.dots i.on{{background:{G};width:72px}}
.eye{{position:absolute;left:80px;font-weight:700;font-size:23px;letter-spacing:8px;color:{G}}}
.h{{position:absolute;left:80px;right:80px;font-family:ND;font-weight:700;color:{N}}}
.h b{{color:{G};font-weight:700}}
.s{{position:absolute;left:80px;right:80px;font-family:PF;font-weight:700;color:#3a4a6b}}
.card{{position:absolute;left:56px;right:56px;border-radius:30px;overflow:hidden;border:3px solid {G};box-shadow:0 18px 40px rgba(0,18,49,.18)}}
.card img{{width:100%;height:100%;object-fit:cover;display:block}}
.foot{{position:absolute;left:34px;right:34px;bottom:34px;background:{N};border-top:5px solid {G};color:#fff;text-align:center}}
"""
def dots(n): return '<div class="dots">'+''.join('<i class="on"></i>' if i==n else '<i></i>' for i in range(1,6))+'</div>'
def page(w,h,inner): return f'<html><head><meta charset="utf-8"><style>{CSS} body{{width:{w}px;height:{h}px}}</style></head><body>{inner}<div class="frame"></div><img class="logo" src="logo.png"></body></html>'
SL=[
 ('p1','0%',"परिवार की आय सुरक्षित रखने के बारे में <b>कब सोचेंगे?</b>","Life Insurance helps protect your family's income and future plans."),
 ('p2','23%',"परिवार की आय और सपने सुरक्षित रखने का <b>सबसे सरल तरीका,</b> आज ही समझें।","Your family's dreams deserve protection."),
 ('p3','63%',"आज की छोटी सुरक्षा, बच्चों के <b>कल की मज़बूत नींव।</b>","Build a strong foundation for your family's tomorrow."),
 ('p4','57%',"सही योजना चुनने से पहले अपने परिवार की <b>ज़रूरतें समझें।</b>","Understand your needs before you choose a plan."),
]
def feed(i):
    img,pos,h,s=SL[i]
    return page(1080,1350,f'''{dots(i+1)}
<div class="eye" style="top:132px">LIFE INSURANCE</div>
<div class="h" style="top:172px;font-size:62px;line-height:1.36">{h}</div>
<div class="s" style="top:430px;font-size:29px;line-height:1.3">{s}</div>
<div class="card" style="top:500px;height:790px"><img src="{img}.png" style="object-position:50% {pos}"></div>''')
def last():
    return page(1080,1350,f'''{dots(5)}
<div class="eye" style="top:150px">MEET YOUR ADVISOR</div>
<div style="position:absolute;left:300px;top:200px;width:480px;height:500px;border-radius:240px 240px 34px 34px;background:linear-gradient(#0B2A66,{N});box-shadow:0 20px 40px rgba(0,18,49,.25)"></div>
<div style="position:absolute;left:314px;top:214px;width:452px;height:472px;border-radius:226px 226px 22px 22px;border:3px solid {G};overflow:hidden"><img src="owner.jpg" style="width:100%;height:100%;object-fit:cover;object-position:50% 8%;display:block"></div>
<div style="position:absolute;left:0;right:0;top:728px;text-align:center;font-family:PF;font-weight:700;font-size:56px">Ram Vijay Nanekar</div>
<div style="position:absolute;left:0;right:0;top:800px;text-align:center;font-weight:700;font-size:25px;letter-spacing:6px;color:{G}">CERTIFIED FINANCIAL ADVISOR</div>
<div style="position:absolute;left:70px;right:70px;top:852px;text-align:center;font-family:ND;font-weight:700;font-size:47px;line-height:1.45">अपने परिवार की सुरक्षा के बारे में <span style="color:{G}">आज ही बात करें।</span></div>
<div style="position:absolute;left:0;right:0;top:1050px;text-align:center"><span style="display:inline-block;background:{N};color:#fff;border:3px solid {G};border-radius:50px;padding:20px 48px;font-weight:700;font-size:35px">Call or WhatsApp: 7744009984</span></div>
<div class="foot" style="height:172px"><div style="font-weight:700;font-size:42px;margin-top:34px;letter-spacing:1px">7744009984 &nbsp;|&nbsp; 9922894894</div><div style="font-weight:500;font-size:30px;color:#E0A63A;margin-top:12px;letter-spacing:1px">www.rvnassociate.in</div></div>''')
def story():
    img,pos,h,s=SL[0]
    return page(1080,1920,f'''
<div class="logo" style="top:110px;left:60px"></div>
<div class="eye" style="top:300px">LIFE INSURANCE</div>
<div class="h" style="top:345px;font-size:72px;line-height:1.36">{h}</div>
<div class="s" style="top:690px;font-size:34px;line-height:1.3">{s}</div>
<div class="card" style="top:800px;height:790px"><img src="{img}.png" style="object-position:50% 0%"></div>
<div style="position:absolute;left:56px;right:56px;top:1625px;height:120px;background:{N};border-top:4px solid {G};border-radius:0 0 22px 22px;color:#fff;text-align:center"><div style="font-weight:700;font-size:38px;margin-top:22px">7744009984 &nbsp;|&nbsp; 9922894894</div><div style="font-weight:500;font-size:26px;color:#E0A63A;margin-top:6px">www.rvnassociate.in</div></div>''').replace('<div class="logo" style="top:110px;left:60px"></div>','').replace('<img class="logo" src="logo.png">','<img class="logo" src="logo.png" style="top:110px;left:60px">').replace('.frame{{','.frame{{')
async def main():
    async with async_playwright() as p:
        b=await p.chromium.launch(executable_path='/usr/bin/google-chrome',args=['--no-sandbox','--allow-file-access-from-files'])
        jobs=[(f'slide{i+1}',1080,1350,feed(i)) for i in range(4)]+[('slide5',1080,1350,last()),('story',1080,1920,story())]
        for name,w,h,html in jobs:
            pg=await b.new_page(viewport={'width':w,'height':h})
            open(f'{B}/{name}.html','w').write(html)
            await pg.goto(f'file://{B}/{name}.html'); await pg.evaluate('document.fonts.ready'); await pg.wait_for_timeout(600)
            await pg.screenshot(path=f'{O}/{name}.png'); await pg.close()
        await b.close()
asyncio.run(main())
