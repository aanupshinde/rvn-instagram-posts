import asyncio, os
from playwright.async_api import async_playwright
D=os.path.dirname(os.path.abspath(__file__))
N='#001231'; G='#CE8603'
CSS="""
@font-face{font-family:PF;src:url(pf700.woff2);font-weight:700}
@font-face{font-family:SD;src:url(sd500.woff2);font-weight:500}
@font-face{font-family:SD;src:url(sd700.woff2);font-weight:700}
@font-face{font-family:M;src:url(m500.woff2);font-weight:500}
@font-face{font-family:M;src:url(m600.woff2);font-weight:600}
@font-face{font-family:M;src:url(m700.woff2);font-weight:700}
*{margin:0;padding:0;box-sizing:border-box}
body{width:1080px;height:1350px;position:relative;overflow:hidden;background:#fff;font-family:M;color:#001231}
.a{position:absolute}
.logo{position:absolute;top:44px;left:56px;width:350px}
.tag{position:absolute;top:84px;right:64px;display:flex;align-items:center;gap:14px;font-family:M;font-weight:700;font-size:21px;letter-spacing:5px;color:#001231}
.tag i{display:block;width:46px;height:3px;background:#CE8603}
.h{position:absolute;left:64px;font-family:SD;white-space:nowrap}
.bar{position:absolute;left:64px;width:88px;height:5px;background:#CE8603}
.foot{position:absolute;left:0;right:0;bottom:0;height:142px;background:#001231;border-top:4px solid #CE8603;color:#fff}
.row{display:flex;justify-content:space-between;align-items:center;padding:0 64px;height:90px}
.it{display:flex;align-items:center;gap:14px;font-weight:700;font-size:31px;letter-spacing:.5px}
.ic{width:46px;height:46px;border-radius:50%;background:#CE8603;display:flex;align-items:center;justify-content:center}
.d{border-top:1px solid rgba(255,255,255,.16);margin:0 64px;padding-top:11px;text-align:center;font-weight:500;font-size:16px;color:#BCC4D6}
"""
PH='<svg width="24" height="24" viewBox="0 0 24 24" fill="#fff"><path d="M6.6 10.8a15.1 15.1 0 0 0 6.6 6.6l2.2-2.2a1 1 0 0 1 1-.25c1.1.37 2.3.57 3.6.57a1 1 0 0 1 1 1V20a1 1 0 0 1-1 1C10.6 21 3 13.400 3 4a1 1 0 0 1 1-1h3.5a1 1 0 0 1 1 1c0 1.300.2 2.500.57 3.600a1 1 0 0 1-.25 1z"/></svg>'
GL='<svg width="26" height="26" viewBox="0 0 24 24" fill="none" stroke="#fff" stroke-width="1.8"><circle cx="12" cy="12" r="9"/><path d="M3 12h18M12 3c3 3 3 15 0 18M12 3c-3 3-3 15 0 18"/></svg>'
FOOT=f'<div class="foot"><div class="row"><div class="it"><span class="ic">{PH}</span>7744009984 &nbsp;|&nbsp; 9922894894</div><div class="it" style="font-weight:600;font-size:28px"><span class="ic">{GL}</span>www.rvnassociate.in</div></div><div class="d">Mutual fund investments are subject to market risks. Read all scheme related documents carefully.</div></div>'
HEAD='<img class="logo" src="logo.png"><div class="tag"><i></i>CHILD SECURE</div>'
def page(body): return f'<html><head><meta charset="utf-8"><style>{CSS}</style></head><body>{body}{HEAD}{FOOT}</body></html>'

S1=page(f'''<img class="a" src="study.jpg" style="width:1300px;height:1300px;left:-112px;top:8px;filter:brightness(1.03) contrast(1.03)">
<div class="a" style="left:0;top:0;width:1080px;height:660px;background:linear-gradient(#fff 0,#fff 200px,rgba(255,255,255,.88) 470px,rgba(255,255,255,0))"></div>
<div class="h" style="top:256px;font-weight:500;font-size:54px">क्या आपने बच्चों की</div>
<div class="h" style="top:332px;font-weight:700;font-size:92px;line-height:1.35;color:{G}">पढ़ाई की प्लानिंग</div>
<div class="h" style="top:452px;font-weight:700;font-size:68px">शुरू की है?</div>
<div class="bar" style="top:570px"></div>
<div class="a" style="left:64px;top:592px;font-weight:500;font-size:27px;line-height:1.5">Plan today for your child's<br>education and dreams.</div>''')

S2=page(f'''<div class="a" style="left:120px;top:612px;width:840px;height:840px;border-radius:50%;background:radial-gradient(#FBE3AE,#FFF3D8)"></div>
<div class="a" style="left:82px;top:574px;width:916px;height:916px;border-radius:50%;border:2px solid rgba(206,134,3,.55)"></div>
<img class="a" src="grad.jpg" style="width:1230px;height:1230px;left:-70px;top:232px;mix-blend-mode:multiply;filter:brightness(1.045)">
<div class="h" style="top:246px;font-weight:700;font-size:64px;line-height:1.38">बच्चों के <span style="color:{G}">सपनों</span> और<br><span style="color:{G}">शिक्षा</span> के लिए<br>आज ही योजना बनाएं,</div>
<div class="bar" style="top:518px"></div>
<div class="h" style="top:538px;font-weight:500;font-size:28px;line-height:1.65">ताकि भविष्य में कोई कमी न रहे।</div>''')

S3=page(f'''<div class="h" style="top:246px;font-family:PF;font-size:76px;line-height:1.14">Secure their future with<br><span style="color:{G}">the right guidance.</span></div>
<div class="a" style="left:440px;top:496px;width:576px;height:712px;border:2px solid {G};border-radius:300px 300px 0 0;border-bottom:0;padding:14px 14px 0"><div style="width:100%;height:100%;border-radius:286px 286px 0 0;background:url(owner.jpg) center 20%/cover"></div></div>
<div class="bar" style="top:930px"></div>
<div class="a" style="left:64px;top:962px;font-family:PF;font-size:50px;line-height:1.2">Ram Vijay<br>Nanekar</div>
<div class="a" style="left:64px;top:1100px;font-weight:600;font-size:25px;letter-spacing:.2px;color:{G}">Certified Finance Advisor</div>''')

async def main():
    async with async_playwright() as p:
        b=await p.chromium.launch(executable_path='/usr/bin/google-chrome',args=['--no-sandbox','--allow-file-access-from-files'])
        pg=await b.new_page(viewport={'width':1080,'height':1350})
        for i,h in enumerate([S1,S2,S3],1):
            open(f'{D}/t{i}.html','w').write(h)
            await pg.goto(f'file://{D}/t{i}.html')
            await pg.evaluate('document.fonts.ready'); await pg.wait_for_timeout(800)
            await pg.screenshot(path=f'{D}/pro{i}.png')
        await b.close()
    from PIL import Image
    c=Image.new('RGB',(1080,1920),'white'); c.paste(Image.open(f'{D}/pro1.png').convert('RGB'),(0,285)); c.save(f'{D}/pro-story.png')
asyncio.run(main())
