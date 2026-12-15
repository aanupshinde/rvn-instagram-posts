import asyncio
from playwright.async_api import async_playwright
MF='Mutual fund investments are subject to market risks. Read all scheme related documents carefully.'
PH='<svg width="24" height="24" viewBox="0 0 24 24" fill="#fff"><path d="M6.6 10.8a15.1 15.1 0 0 0 6.6 6.6l2.2-2.2a1 1 0 0 1 1-.25c1.1.37 2.3.57 3.6.57a1 1 0 0 1 1 1V20a1 1 0 0 1-1 1C10.6 21 3 13.4 3 4a1 1 0 0 1 1-1h3.5a1 1 0 0 1 1 1c0 1.25.2 2.45.57 3.57a1 1 0 0 1-.25 1z"/></svg>'
GL='<svg width="26" height="26" viewBox="0 0 24 24" fill="none" stroke="#fff" stroke-width="1.8"><circle cx="12" cy="12" r="9"/><path d="M3 12h18M12 3c3 3 3 15 0 18M12 3c-3 3-3 15 0 18"/></svg>'
H=f'''<html><head><meta charset="utf-8"><style>
@font-face{{font-family:PF;src:url(pf700.woff2);font-weight:700}}
@font-face{{font-family:SD;src:url(sd700.woff2) ,url(sd700l.woff2);font-weight:700}}
@font-face{{font-family:M;src:url(m500.woff2);font-weight:500}}
@font-face{{font-family:M;src:url(m600.woff2);font-weight:600}}
@font-face{{font-family:M;src:url(m700.woff2);font-weight:700}}
*{{margin:0;padding:0;box-sizing:border-box}}
body{{width:1080px;height:1920px;position:relative;overflow:hidden;background:#fff;font-family:M;color:#001231}}
.a{{position:absolute}}
.photo{{position:absolute;left:300px;top:200px;width:780px;height:1620px;background:url(photo.png) 70% 20%/cover no-repeat}}
.fade{{position:absolute;left:300px;top:200px;width:300px;height:1620px;background:linear-gradient(90deg,#fff 0%,rgba(255,255,255,.85) 35%,rgba(255,255,255,0) 100%)}}
.topfade{{position:absolute;left:300px;top:200px;width:780px;height:100px;background:linear-gradient(180deg,#fff,rgba(255,255,255,0))}}
.logo{{position:absolute;top:70px;left:56px;width:350px;z-index:5}}
.tag{{position:absolute;top:110px;right:64px;display:flex;align-items:center;gap:14px;font-weight:700;font-size:21px;letter-spacing:4px;z-index:5}}
.tag i{{display:block;width:46px;height:3px;background:#CE8603}}
.h{{position:absolute;left:64px;top:380px;font-family:SD,serif;font-weight:700;font-size:72px;line-height:1.38;z-index:3}}
.h .g{{color:#CE8603}}
.bar{{position:absolute;left:64px;top:900px;width:88px;height:5px;background:#CE8603;z-index:3}}
.sub{{position:absolute;left:64px;top:940px;width:440px;font-family:PF,serif;font-weight:700;font-size:40px;line-height:1.35;z-index:3}}
.foot{{position:absolute;left:0;right:0;bottom:0;height:142px;background:#001231;border-top:4px solid #CE8603;color:#fff;z-index:4}}
.row{{display:flex;justify-content:space-between;align-items:center;padding:0 64px;height:90px}}
.it{{display:flex;align-items:center;gap:14px;font-weight:700;font-size:31px;letter-spacing:.5px}}
.ic{{width:46px;height:46px;border-radius:50%;background:#CE8603;display:flex;align-items:center;justify-content:center}}
.d{{border-top:1px solid rgba(255,255,255,.16);margin:0 64px;padding-top:11px;text-align:center;font-weight:500;font-size:16px;color:#BCC4D6}}
</style></head><body>
<div class="photo"></div><div class="fade"></div><div class="topfade"></div>
<img class="logo" src="logo.png"><div class="tag"><i></i>PROTECTION + WEALTH</div>
<div class="h">सुरक्षा और निवेश,<br>दोनों को साथ<br>लेकर चलना<br><span class="g">क्यों ज़रूरी है?</span></div>
<div class="bar"></div>
<div class="sub">Protection and wealth creation work best together.</div>
<div class="foot"><div class="row"><div class="it"><span class="ic">{PH}</span>7744009984 &nbsp;|&nbsp; 9922894894</div><div class="it" style="font-weight:600;font-size:28px"><span class="ic">{GL}</span>www.rvnassociate.in</div></div><div class="d">{MF}</div></div>
</body></html>'''
async def main():
    open('story.html','w').write(H)
    async with async_playwright() as p:
        b=await p.chromium.launch(args=['--allow-file-access-from-files'])
        pg=await b.new_page(viewport={'width':1080,'height':1920})
        await pg.goto('file:///home/claude/build15/story.html'); await pg.wait_for_timeout(800)
        await pg.screenshot(path='story.png'); await b.close()
asyncio.run(main())
