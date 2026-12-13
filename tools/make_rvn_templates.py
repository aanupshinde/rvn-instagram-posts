"""RVN house templates built from the layout ideas in the design reference page.
Usage: python3 make_rvn_templates.py BUILD_DIR OUT_DIR
BUILD_DIR must hold: logo.png and owner.jpg (original project files, unchanged),
family-sofa.jpg, and the fonts pf700, sd500, sd700, m500, m600, m700 (.woff2)."""
import asyncio, os, sys
from playwright.async_api import async_playwright
B=os.path.abspath(sys.argv[1]); OUT=os.path.abspath(sys.argv[2])
N='#001231'; G='#CE8603'
MF='Mutual fund investments are subject to market risks. Read all scheme related documents carefully.'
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
.logo{position:absolute;top:44px;left:56px;width:350px;z-index:5}
.tag{position:absolute;top:84px;right:64px;display:flex;align-items:center;gap:14px;font-weight:700;font-size:21px;letter-spacing:4px;z-index:5}
.tag i{display:block;width:46px;height:3px;background:#CE8603}
.h{position:absolute;left:64px;font-family:SD;font-weight:700;white-space:nowrap;line-height:1.4}
.e{position:absolute;left:64px;font-weight:500;font-size:28px;line-height:1.55}
.bar{position:absolute;left:64px;width:88px;height:5px;background:#CE8603}
.g{color:#CE8603}
.foot{position:absolute;left:0;right:0;bottom:0;height:142px;background:#001231;border-top:4px solid #CE8603;color:#fff;z-index:4}
.foot.s{height:104px}
.row{display:flex;justify-content:space-between;align-items:center;padding:0 64px;height:90px}
.foot.s .row{height:100px}
.it{display:flex;align-items:center;gap:14px;font-weight:700;font-size:31px;letter-spacing:.5px}
.ic{width:46px;height:46px;border-radius:50%;background:#CE8603;display:flex;align-items:center;justify-content:center}
.d{border-top:1px solid rgba(255,255,255,.16);margin:0 64px;padding-top:11px;text-align:center;font-weight:500;font-size:16px;color:#BCC4D6}
"""
PH='<svg width="24" height="24" viewBox="0 0 24 24" fill="#fff"><path d="M6.6 10.8a15.1 15.1 0 0 0 6.6 6.6l2.2-2.2a1 1 0 0 1 1-.25c1.1.37 2.3.57 3.6.57a1 1 0 0 1 1 1V20a1 1 0 0 1-1 1C10.6 21 3 13.4 3 4a1 1 0 0 1 1-1h3.5a1 1 0 0 1 1 1c0 1.3.2 2.5.57 3.6a1 1 0 0 1-.25 1z"/></svg>'
GL='<svg width="26" height="26" viewBox="0 0 24 24" fill="none" stroke="#fff" stroke-width="1.8"><circle cx="12" cy="12" r="9"/><path d="M3 12h18M12 3c3 3 3 15 0 18M12 3c-3 3-3 15 0 18"/></svg>'
def foot(mf):
    d=f'<div class="d">{MF}</div>' if mf else ''
    return f'<div class="foot{"" if mf else " s"}"><div class="row"><div class="it"><span class="ic">{PH}</span>7744009984 &nbsp;|&nbsp; 9922894894</div><div class="it" style="font-weight:600;font-size:28px"><span class="ic">{GL}</span>www.rvnassociate.in</div></div>{d}</div>'
def page(tag,mf,body): return f'<html><head><meta charset="utf-8"><style>{CSS}</style></head><body>{body}<img class="logo" src="logo.png"><div class="tag"><i></i>{tag}</div>{foot(mf)}</body></html>'
DEFS=f'''<defs><linearGradient id="gd" x1="0" y1="0" x2="1" y2="1"><stop offset="0" stop-color="#F6C661"/><stop offset=".5" stop-color="#D99411"/><stop offset="1" stop-color="#A96A00"/></linearGradient>
<linearGradient id="nv" x1="0" y1="0" x2="1" y2="1"><stop offset="0" stop-color="#1D3A6E"/><stop offset="1" stop-color="#001231"/></linearGradient>
<radialGradient id="gl" cx=".38" cy=".32" r=".75"><stop offset="0" stop-color="#3C5F9E"/><stop offset="1" stop-color="#001231"/></radialGradient>
<filter id="sh" x="-30%" y="-30%" width="160%" height="170%"><feDropShadow dx="0" dy="22" stdDeviation="22" flood-color="#001231" flood-opacity=".26"/></filter></defs>'''
def svg(top,h,inner): return f'<svg class="a" style="left:0;top:{top}px" width="1080" height="{h}" viewBox="0 0 1080 {h}">{DEFS}{inner}</svg>'

# 1 Life Insurance: photo + pinned note (reference 8)
life=page('LIFE INSURANCE',False,f'''
<div class="a" style="left:0;top:232px;width:1080px;height:1014px;background:url(family-sofa.jpg) 0 -262px/1080px auto no-repeat"></div>
<div class="a" style="left:0;top:1010px;width:1080px;height:236px;background:linear-gradient(rgba(0,18,49,0),rgba(0,18,49,.92))"></div>
<div class="a" style="left:96px;top:222px;width:888px;padding:38px 30px 30px;background:#FFF4D9;transform:rotate(-1.4deg);box-shadow:0 22px 44px rgba(0,0,0,.38);text-align:center;font-family:SD;font-weight:700;font-size:44px;line-height:1.55">परिवार की आय और सपने सुरक्षित रखने का<br><span class="g">सबसे सरल तरीका,</span> आज ही समझें।</div>
<div class="a" style="left:470px;top:204px;width:140px;height:38px;background:rgba(206,134,3,.75);transform:rotate(-3deg)"></div>
<div class="a" style="left:64px;right:64px;top:1138px;text-align:center;color:#fff;font-weight:600;font-size:29px;line-height:1.5">Life Insurance helps protect your family's<br>income and future plans.</div>''')

# 2 Protection + Wealth: two puzzle pieces (reference 1)
L="M0 0H360V130C360 160 376 150 394 138C438 112 478 142 478 190C478 238 438 268 394 242C376 230 360 220 360 250V390H0Z"
R="M0 0H360V390H0V250C0 220 16 230 34 242C78 268 118 238 118 190C118 142 78 112 34 138C16 150 0 160 0 130Z"
pw=page('PROTECTION + WEALTH',True,f'''
<div class="h" style="top:240px;font-size:58px">सुरक्षा और निवेश,</div>
<div class="h" style="top:322px;font-size:46px">दोनों को साथ लेकर चलना <span class="g">क्यों ज़रूरी है?</span></div>
'''+svg(440,620,f'''<g filter="url(#sh)"><path d="{R}" transform="translate(540 90)" fill="url(#gd)"/><path d="{L}" transform="translate(180 90)" fill="url(#nv)"/></g>
<g transform="translate(360 215)" fill="none" stroke="#fff" stroke-width="9" stroke-linejoin="round" stroke-linecap="round"><path d="M0-78L68-52V4C68 46 38 74 0 90C-38 74-68 46-68 4V-52Z"/><path d="M-28 2l20 22 38-42"/></g>
<g transform="translate(768 215)" fill="#fff"><rect x="-70" y="20" width="34" height="66" rx="5"/><rect x="-17" y="-16" width="34" height="102" rx="5"/><rect x="36" y="-56" width="34" height="142" rx="5"/></g>
<g font-family="PF" font-size="50" text-anchor="middle" fill="#fff"><text x="360" y="420">Protection</text><text x="728" y="420">Wealth</text></g>''')+f'''
<div class="bar" style="left:496px;top:1032px"></div>
<div class="a" style="left:64px;right:64px;top:1070px;text-align:center;font-family:PF;font-size:44px;line-height:1.3">Protection and wealth creation<br>work best together.</div>''')

# 3 NRI Solutions: big carousel cover, English only (reference 5)
nri=page('NRI SOLUTIONS',True,f'''
<div class="a" style="left:64px;top:236px;font-family:PF;font-size:146px;line-height:1.04">Living<br><span class="g">abroad?</span></div>
<div class="bar" style="top:570px"></div>
<div class="e" style="top:606px;width:520px;font-size:34px">Understand the right investment and insurance options for NRIs, planned with care.</div>
'''+svg(560,640,f'''<g filter="url(#sh)"><circle cx="800" cy="390" r="220" fill="url(#gl)"/></g>
<g fill="none" stroke="#fff" stroke-opacity=".34" stroke-width="3"><ellipse cx="800" cy="390" rx="95" ry="219"/><ellipse cx="800" cy="390" rx="185" ry="219"/><path d="M800 170V610M580 390H1020M610 280H990M610 500H990"/></g>
<path d="M120 560C250 610 480 600 560 450S700 120 930 130" fill="none" stroke="{G}" stroke-width="6" stroke-dasharray="4 20" stroke-linecap="round"/>
<path transform="translate(948 134) rotate(93) scale(5)" fill="url(#gd)" d="M0-13c1.4 0 2 1.6 2 3.4v5l10 6v2.6L2 1v5l3 2.4V11L0 9.6-5 11V8.400L-2 6V1l-10 3V1.400l10-6v-5C-2-11.400-1.400-13 0-13Z"/>
<circle cx="120" cy="560" r="17" fill="{G}" stroke="#fff" stroke-width="6"/>''')+f'''
<div class="a" style="left:0;right:0;top:1166px;display:flex;justify-content:center;gap:14px"><i style="width:42px;height:12px;border-radius:6px;background:{G}"></i><i style="width:12px;height:12px;border-radius:6px;background:#C9CDD6"></i><i style="width:12px;height:12px;border-radius:6px;background:#C9CDD6"></i></div>''')

# 4 Business Insurance: one hero object (reference 2)
aw=''.join(f'<path d="M{300+i*80} 250h80v52a40 40 0 0 1-80 0Z" fill="{"url(#gd)" if i%2 else "url(#nv)"}"/>' for i in range(6))
biz=page('BUSINESS INSURANCE',False,f'''
<div class="h" style="top:240px;font-size:52px">आपके व्यवसाय की सुरक्षा भी</div>
<div class="h" style="top:316px;font-size:58px">उतनी ही ज़रूरी है <span class="g">जितनी आपकी मेहनत।</span></div>
<div class="bar" style="top:418px"></div>
<div class="e" style="top:446px">Protect your business the way you protect your hard work.</div>
'''+svg(520,730,f'''<rect y="560" width="1080" height="170" fill="#F4F1EA"/>
<ellipse cx="540" cy="580" rx="330" ry="30" fill="#001231" opacity=".14"/>
<path d="M540 20L920 130V360C920 520 750 650 540 700C330 650 160 520 160 360V130Z" fill="#FFF6E1" stroke="url(#gd)" stroke-width="8"/>
<g filter="url(#sh)"><rect x="320" y="240" width="440" height="340" rx="8" fill="#fff" stroke="#D9DCE3" stroke-width="3"/>
<rect x="300" y="190" width="480" height="62" rx="10" fill="url(#nv)"/>{aw}
<rect x="354" y="380" width="208" height="150" rx="6" fill="url(#nv)"/><path d="M370 514L470 396h44L414 514Z" fill="#fff" opacity=".13"/>
<rect x="600" y="370" width="126" height="210" rx="6" fill="url(#gd)"/><circle cx="622" cy="478" r="9" fill="#fff"/>
<rect x="340" y="530" width="236" height="18" rx="4" fill="#B9BFCA"/></g>
<g transform="translate(786 520)" filter="url(#sh)"><circle r="78" fill="url(#gd)" stroke="#fff" stroke-width="8"/><path d="M-32 2l22 24 44-48" fill="none" stroke="#fff" stroke-width="13" stroke-linecap="round" stroke-linejoin="round"/></g>'''))

# 5 Pension & Savings: split cards (reference 4)
def stack(x,n):
    return ''.join(f'<g transform="translate({x} {330-i*26})"><path d="M-62 0v20a62 20 0 0 0 124 0V0Z" fill="#A96A00"/><ellipse rx="62" ry="20" fill="url(#gd)" stroke="#FFE2A3" stroke-width="3"/></g>' for i in range(n))
pen=page('PENSION &amp; SAVINGS',True,f'''
<div class="a" style="left:56px;top:232px;width:968px;height:350px;border-radius:34px;background:#001231;color:#fff;text-align:center;font-family:SD;font-weight:700;font-size:56px;line-height:1.55;padding-top:80px">नियमित बचत आज की<br><span class="g">सबसे समझदारी भरी</span> योजना है।</div>
<div class="a" style="left:56px;top:606px;width:968px;height:572px;border-radius:34px;background:#FBF5E8"></div>
'''+svg(610,420,f'<ellipse cx="540" cy="352" rx="380" ry="26" fill="#001231" opacity=".12"/><g filter="url(#sh)">{stack(260,2)}{stack(400,4)}{stack(540,5)}{stack(680,7)}{stack(820,9)}</g>')+f'''
<div class="a" style="left:96px;right:96px;top:1052px;text-align:center;font-family:PF;font-size:46px;line-height:1.3">Regular savings build<br>a stronger future.</div>''')

# 6 Carousel closing slide: seven services + advisor (reference 3)
I={'Life Insurance':'<path d="M12 20s-8-4.7-8-11a4.5 4.5 0 0 1 8-2.8A4.5 4.5 0 0 1 20 9c0 6.3-8 11-8 11Z"/>',
'Protection + Wealth':'<path d="M12 3l8 3v6c0 5-3.5 7.8-8 9-4.5-1.2-8-4-8-9V6Z"/><path d="M8.5 12l2.5 2.5 4.5-5"/>',
'NRI Solutions':'<circle cx="12" cy="12" r="9"/><path d="M3 12h18M12 3c3 3 3 15 0 18M12 3c-3 3-3 15 0 18"/>',
'Child Secure':'<path d="M2 9l10-5 10 5-10 5Z"/><path d="M6 11v5c3 3 9 3 12 0v-5"/>',
'Pension &amp; Savings':'<ellipse cx="12" cy="6" rx="8" ry="3"/><path d="M4 6v6c0 1.7 3.6 3 8 3s8-1.3 8-3V6M4 12v6c0 1.7 3.6 3 8 3s8-1.3 8-3v-6"/>',
'Retirement Planning':'<circle cx="12" cy="13" r="4"/><path d="M12 3v3M4.5 7l2 2M19.5 7l-2 2M2 17h20M5 21h14"/>',
'Business Insurance':'<path d="M3 8h18v12H3ZM9 8V5h6v3M3 13h18"/>'}
items=''.join(f'<div class="a" style="left:64px;top:{262+i*124}px;display:flex;align-items:center;gap:22px"><div style="width:82px;height:82px;border-radius:50%;background:{N if i%2==0 else G};display:flex;align-items:center;justify-content:center"><svg width="44" height="44" viewBox="0 0 24 24" fill="none" stroke="#fff" stroke-width="1.7" stroke-linecap="round" stroke-linejoin="round">{v}</svg></div><div style="font-weight:700;font-size:30px">{k}</div></div>' for i,(k,v) in enumerate(I.items()))
close=page('OUR SERVICES' if False else 'PUNE',True,f'''{items}
<div class="a" style="left:534px;top:262px;width:482px;height:760px;border:2px solid {G};border-radius:250px 250px 0 0;padding:14px 14px 0;border-bottom:0"><div style="width:100%;height:100%;border-radius:236px 236px 0 0;background:url(owner.jpg) center 20%/cover"></div></div>
<div class="a" style="left:534px;top:1022px;width:482px;height:154px;background:{N};color:#fff;text-align:center;padding-top:26px"><div style="font-family:PF;font-size:40px">Ram Vijay Nanekar</div><div class="g" style="font-weight:600;font-size:25px;margin-top:14px">Certified Finance Advisor</div></div>''')
close=close.replace('<div class="tag"><i></i>PUNE</div>','')

PAGES={'01-life-insurance':life,'02-protection-wealth':pw,'03-nri-solutions':nri,'04-business-insurance':biz,'05-pension-savings':pen,'08-carousel-closing':close}
async def main():
    os.makedirs(OUT,exist_ok=True)
    async with async_playwright() as p:
        br=await p.chromium.launch(executable_path='/usr/bin/google-chrome',args=['--no-sandbox','--allow-file-access-from-files'])
        pg=await br.new_page(viewport={'width':1080,'height':1350})
        for n,h in PAGES.items():
            f=f'{B}/{n}.html'; open(f,'w').write(h)
            await pg.goto('file://'+f); await pg.evaluate('document.fonts.ready'); await pg.wait_for_timeout(700)
            await pg.screenshot(path=f'{OUT}/{n}.png'); os.remove(f)
        await br.close()
asyncio.run(main())
