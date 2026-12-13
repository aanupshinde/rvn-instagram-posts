import asyncio
from playwright.async_api import async_playwright
CSS = """
@font-face{font-family:PF;src:url(pf700.woff2);font-weight:700}
@font-face{font-family:ND;src:url(nd700.woff2);font-weight:700}
@font-face{font-family:M;src:url(m500.woff2);font-weight:500}
@font-face{font-family:M;src:url(m700.woff2);font-weight:700}
*{margin:0;padding:0;box-sizing:border-box}
body{width:1080px;height:1350px;position:relative;overflow:hidden;background:#fff;font-family:M}
.frame{position:absolute;inset:26px;border:2px solid #CE8603;border-radius:22px}
.logo{position:absolute;top:44px;left:310px;width:460px}
.foot{position:absolute;left:26px;right:26px;bottom:26px;height:160px;background:#001231;border-top:5px solid #CE8603;border-radius:0 0 22px 22px;text-align:center;color:#fff}
.foot .p{font-weight:700;font-size:42px;margin-top:28px;letter-spacing:1px}
.foot .w{font-weight:500;font-size:31px;color:#E0A63A;margin-top:12px;letter-spacing:1px}
.c{position:absolute;left:0;right:0;text-align:center}
.dis{position:absolute;left:40px;right:40px;top:1134px;text-align:center;font-size:19px;font-weight:500;color:#4A5570}
svg.art{position:absolute;left:0;top:0}
"""
NAVY='#001231'; GOLD='#CE8603'; SKIN='#D99A6C'; SKIN2='#E5AA7C'; SKINS='#B9774C'; HAIR='#17110F'

DEFS = '''<defs>
<linearGradient id="arch" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#FFE9BD"/><stop offset="1" stop-color="#FFF9EE"/></linearGradient>
<linearGradient id="navy" x1="0" y1="0" x2="1" y2="1"><stop offset="0" stop-color="#17346E"/><stop offset="1" stop-color="#001231"/></linearGradient>
<linearGradient id="gold" x1="0" y1="0" x2="1" y2="1"><stop offset="0" stop-color="#F6CD6B"/><stop offset="1" stop-color="#C47D00"/></linearGradient>
<linearGradient id="white" x1="0" y1="0" x2="1" y2="1"><stop offset="0" stop-color="#FFFFFF"/><stop offset="1" stop-color="#DCE1EC"/></linearGradient>
<radialGradient id="face" cx=".42" cy=".38" r=".75"><stop offset="0" stop-color="#EBB489"/><stop offset="1" stop-color="#D2905F"/></radialGradient>
<filter id="sh" x="-30%" y="-30%" width="160%" height="170%"><feDropShadow dx="0" dy="10" stdDeviation="12" flood-color="#001231" flood-opacity=".18"/></filter>
</defs>'''

def eyes(y, dx, s=1.0, lash=False):
    o=''
    for side in (-1,1):
        x=side*dx
        o+=f'<path d="M{x-17*s} {y-25*s} Q {x} {y-35*s} {x+17*s} {y-25*s}" stroke="{HAIR}" stroke-width="{5*s}" fill="none" stroke-linecap="round"/>'
        o+=f'<ellipse cx="{x}" cy="{y}" rx="{13*s}" ry="{9.5*s}" fill="#fff"/><circle cx="{x}" cy="{y}" r="{8*s}" fill="#3A2115"/><circle cx="{x}" cy="{y}" r="{4*s}" fill="#0B0605"/><circle cx="{x+3*s}" cy="{y-3*s}" r="{2.6*s}" fill="#fff"/>'
        o+=f'<path d="M{x-14*s} {y-4*s} Q {x} {y-15*s} {x+14*s} {y-4*s}" stroke="{HAIR}" stroke-width="{3.6*s if lash else 2.6*s}" fill="none" stroke-linecap="round"/>'
    return o

def features(lip='#A9473F', s=1.0):
    return (f'<path d="M-4 8 Q -10 30 3 31" stroke="{SKINS}" stroke-width="4" fill="none" stroke-linecap="round"/>'
            f'<path d="M-30 48 Q 0 82 30 48 Q 0 58 -30 48Z" fill="#fff" stroke="{lip}" stroke-width="4" stroke-linejoin="round"/>'
            f'<ellipse cx="-49" cy="30" rx="17" ry="10" fill="#E46E5A" opacity=".22"/><ellipse cx="49" cy="30" rx="17" ry="10" fill="#E46E5A" opacity=".22"/>')

def neck(): return f'<path d="M-30 55 L-32 138 Q 0 165 32 138 L30 55Z" fill="{SKIN}"/><path d="M-30 75 Q 0 112 30 75 L30 98 Q 0 122 -30 98Z" fill="{SKINS}" opacity=".45"/>'
def ears(): return f'<ellipse cx="-74" cy="6" rx="13" ry="20" fill="{SKIN}"/><ellipse cx="74" cy="6" rx="13" ry="20" fill="{SKIN}"/>'
FACE='<path d="M-74 -15 C-74 -88 74 -88 74 -15 C74 45 40 96 0 96 C-40 96 -74 45 -74 -15Z" fill="url(#face)"/>'

def arm(d, col, w=52):
    return f'<path d="{d}" stroke="{col}" stroke-width="{w}" fill="none" stroke-linecap="round" stroke-linejoin="round"/>'
def hand(x,y,r=24): return f'<ellipse cx="{x}" cy="{y}" rx="{r}" ry="{r*.8}" fill="{SKIN2}"/>'

def father(x,y,s=1.0,tilt=4):
    body=(f'<path d="M-158 480 L-150 225 C-145 160 -80 128 -34 122 L34 122 C80 128 145 160 150 225 L158 480Z" fill="url(#navy)"/>'
          f'<path d="M-34 122 L0 178 L34 122 L48 132 L14 196 L0 178 L-14 196 L-48 132Z" fill="#fff"/>'
          f'<path d="M0 180 L0 440" stroke="#fff" stroke-opacity=".25" stroke-width="3"/>'
          +''.join(f'<circle cx="0" cy="{c}" r="5" fill="{GOLD}"/>' for c in (220,270,320)))
    head=(neck().replace('-30 55','-33 55')+ears()+f'<path d="M-76 0 C-84 -100 84 -100 76 0 C50 -60 -50 -60 -76 0Z" fill="{HAIR}"/>'+FACE+
          f'<path d="M-68 25 C-66 82 -34 106 0 106 C34 106 66 82 68 25 C56 58 42 74 30 70 C16 40 -16 40 -30 70 C-42 74 -56 58 -68 25Z" fill="{HAIR}" opacity=".88"/>'
          +f'<path d="M-77 4 C-92 -108 92 -108 77 4 C72 -40 52 -68 0 -68 C-52 -68 -72 -40 -77 4Z" fill="{HAIR}"/>'
          +eyes(-2,31)+features('#8E3B34')+
          f'<path d="M-32 45 Q -16 34 0 40 Q 16 34 32 45 Q 14 50 0 47 Q -14 50 -32 45Z" fill="{HAIR}"/>'
          f'<path d="M-78 -8 C-92 -70 -52 -112 0 -108 C40 -120 90 -90 80 -8 C74 -40 66 -56 56 -60 C28 -46 -20 -52 -46 -70 C-62 -58 -74 -40 -78 -8Z" fill="{HAIR}"/>')
    return f'<g transform="translate({x},{y}) scale({s})">{body}<g transform="rotate({tilt} 0 96)">{head}</g></g>'

def mother(x,y,s=1.0,tilt=-5):
    back=f'<path d="M0 -112 C-78 -116 -104 -54 -100 20 C-96 90 -130 150 -118 215 C-90 240 -40 215 -30 160 L40 160 C60 215 110 225 126 196 C96 140 104 80 100 10 C100 -62 74 -116 0 -112Z" fill="{HAIR}"/>'
    body=(f'<path d="M-140 480 L-130 225 C-122 165 -72 132 -30 124 L30 124 C72 132 122 165 130 225 L140 480Z" fill="url(#gold)"/>'
          f'<path d="M-30 124 Q 0 190 30 124" fill="{SKIN}"/><path d="M-32 124 Q 0 192 32 124" stroke="{NAVY}" stroke-width="7" fill="none"/>'
          f'<path d="M126 205 C60 215 -40 300 -122 440 L-138 480 L40 480 C70 380 110 300 136 270Z" fill="url(#navy)"/>'
          f'<path d="M126 205 C60 215 -40 300 -122 440" stroke="#F6CD6B" stroke-width="7" fill="none"/>')
    head=(neck()+ears()+FACE+eyes(-2,30,1.02,True)+features('#B23A48')+
          f'<circle cx="0" cy="-34" r="6" fill="#9E1B32"/>'
          f'<path d="M-77 8 C-90 -68 -50 -100 0 -100 C50 -100 90 -68 77 8 C72 -30 56 -58 8 -72 C-14 -48 -50 -34 -70 -28 C-74 -16 -76 -4 -77 8Z" fill="{HAIR}"/>'
          f'<circle cx="-75" cy="36" r="9" fill="url(#gold)"/><circle cx="75" cy="36" r="9" fill="url(#gold)"/>')
    return f'<g transform="translate({x},{y}) scale({s})"><g transform="rotate({tilt} 0 96)">{back}</g>{body}<g transform="rotate({tilt} 0 96)">{head}</g></g>'

def daughter(x,y,s=1.0,cap=False,tilt=0):
    back=(f'<path d="M-88 -30 C-98 40 -104 88 -82 120 C-60 108 -56 70 -58 30Z" fill="{HAIR}"/><path d="M88 -30 C98 40 104 88 82 120 C60 108 56 70 58 30Z" fill="{HAIR}"/>')
    body=(f'<path d="M-112 420 L-104 215 C-98 160 -60 134 -28 128 L28 128 C60 134 98 160 104 215 L112 420Z" fill="url(#white)" stroke="#C6CDDD" stroke-width="2"/>'
          f'<path d="M-28 128 Q -4 176 0 150 Q 4 176 28 128 L44 138 Q 24 190 0 158 Q -24 190 -44 138Z" fill="{NAVY}"/>'
          f'<path d="M-62 200 L62 200 L72 420 L-72 420Z" fill="url(#navy)"/><path d="M-60 204 L-80 140 M60 204 L80 140" stroke="{NAVY}" stroke-width="18"/>'
          f'<circle cx="-48" cy="214" r="8" fill="{GOLD}"/><circle cx="48" cy="214" r="8" fill="{GOLD}"/>')
    head=(neck()+ears()+FACE+eyes(2,31,1.15,True)+features('#B4453F')+
          f'<path d="M-78 4 C-92 -66 -50 -102 0 -102 C50 -102 92 -66 78 4 C70 -22 64 -40 50 -48 C20 -38 -30 -36 -56 -52 C-70 -34 -74 -16 -78 4Z" fill="{HAIR}"/>'
          f'<g fill="url(#gold)"><circle cx="-80" cy="-26" r="14"/><circle cx="80" cy="-26" r="14"/></g>')
    if cap:
        head+=(f'<path d="M-60 -92 L-56 -52 C-20 -74 20 -74 56 -52 L60 -92Z" fill="{NAVY}"/><polygon points="0,-156 128,-106 0,-60 -128,-106" fill="url(#navy)" stroke="{GOLD}" stroke-width="3"/>'
               f'<path d="M0 -108 L104 -96 L108 -36" stroke="{GOLD}" stroke-width="6" fill="none"/><circle cx="0" cy="-108" r="8" fill="{GOLD}"/><path d="M98 -40 L118 -40 L124 2 L92 2Z" fill="url(#gold)"/>')
    return f'<g transform="translate({x},{y}) scale({s})"><g transform="rotate({tilt} 0 96)">{back}</g>{body}<g transform="rotate({tilt} 0 96)">{head}</g></g>'

def cap(x,y,s,r=0):
    return f'<g transform="translate({x},{y}) rotate({r}) scale({s})"><polygon points="0,-30 62,-6 0,18 -62,-6" fill="{NAVY}"/><path d="M-32 8 L-32 34 Q 0 52 32 34 L32 8 L0 20Z" fill="{NAVY}"/><path d="M0 -6 L48 2 L50 36" stroke="{GOLD}" stroke-width="5" fill="none"/><circle cx="50" cy="40" r="7" fill="{GOLD}"/></g>'
def book(x,y,s,r=0):
    return f'<g transform="translate({x},{y}) rotate({r}) scale({s})"><path d="M0 -20 C-20 -36 -48 -34 -60 -26 L-60 30 C-44 22 -20 22 0 36 C20 22 44 22 60 30 L60 -26 C48 -34 20 -36 0 -20Z" fill="#fff" stroke="{GOLD}" stroke-width="6" stroke-linejoin="round"/><path d="M0 -18 L0 34" stroke="{GOLD}" stroke-width="5"/></g>'
def star(x,y,r):
    return f'<path d="M{x} {y-r} Q {x} {y} {x+r} {y} Q {x} {y} {x} {y+r} Q {x} {y} {x-r} {y} Q {x} {y} {x} {y-r}Z" fill="{GOLD}"/>'

def arch(top):
    return (f'<path d="M84 1126 L84 {top+360} C84 {top+140} 280 {top} 540 {top} C800 {top} 996 {top+140} 996 {top+360} L996 1126Z" fill="url(#arch)"/>'
            f'<path d="M60 1126 L60 {top+358} C60 {top+122} 266 {top-22} 540 {top-22} C814 {top-22} 1020 {top+122} 1020 {top+358} L1020 1126" fill="none" stroke="{GOLD}" stroke-opacity=".55" stroke-width="2"/>')

def art1():
    top=572
    o=DEFS+arch(top)
    o+=cap(172,740,1.0,-12)+book(912,752,.9,10)+star(268,662,18)+star(826,656,24)+star(122,900,13)+star(962,902,13)
    o+=f'<g filter="url(#sh)">{father(322,766,.98,7)}{mother(764,772,.98,-8)}</g>'
    o+=f'<g filter="url(#sh)">{daughter(542,852,.92,False,3)}</g>'
    # table
    o+=f'<rect x="60" y="1036" width="960" height="24" rx="8" fill="url(#gold)"/><rect x="84" y="1060" width="912" height="66" fill="url(#navy)"/>'
    # notebook, hands, pencil
    o+=f'<g filter="url(#sh)"><path d="M444 1036 L468 986 Q 506 974 542 992 Q 578 974 616 986 L640 1036Z" fill="#fff" stroke="#C6CDDD" stroke-width="2"/><path d="M542 992 L542 1036" stroke="#C6CDDD" stroke-width="3"/>'
    o+=''.join(f'<path d="M{478-i*3} {998+i*11} L528 {1000+i*11} M556 {1000+i*11} L{606+i*3} {998+i*11}" stroke="#AAB3C8" stroke-width="3"/>' for i in range(3))+'</g>'
    o+=arm('M460 1002 L478 1022','#fff',34)+hand(486,1022,23)
    o+=arm('M624 1002 L604 1022','#fff',34)+f'<path d="M566 990 L604 1034" stroke="{GOLD}" stroke-width="10" stroke-linecap="round"/><path d="M566 990 L560 983" stroke="{NAVY}" stroke-width="7" stroke-linecap="round"/>'+hand(596,1022,23)
    # parents' forearms on table
    o+=arm('M196 1012 Q 240 1036 330 1026',NAVY,46)+hand(352,1026,27)
    o+=arm('M884 1012 Q 840 1036 752 1026','#D89A20',44)+hand(730,1026,25)
    # books and cup
    o+=''.join(f'<rect x="{x}" y="{y}" width="{w}" height="20" rx="4" fill="{c}"/><rect x="{x+10}" y="{y+6}" width="{w-20}" height="4" fill="#fff" opacity=".7"/>' for x,y,w,c in ((112,1016,110,NAVY),(120,996,96,'#CE8603'),(108,976,104,'#AAB3C8')))
    o+=f'<path d="M926 978 L938 1036 L978 1036 L990 978Z" fill="url(#gold)"/><path d="M944 978 L936 940 M958 978 L958 932 M972 978 L982 944" stroke="{NAVY}" stroke-width="9" stroke-linecap="round"/>'
    return o

def art2():
    top=632
    o=DEFS+arch(top)
    o+=book(164,860,.9,-10)+cap(912,842,.9,10)+star(226,742,22)+star(866,736,17)+star(130,1010,13)+star(950,1012,13)
    o+=f'<g filter="url(#sh)">{father(346,806,.92,8)}{mother(734,812,.92,-9)}</g>'
    o+=f'<g filter="url(#sh)">{daughter(540,902,.86,True,-3)}</g>'
    # parents' hands on the child's shoulders, child's certificate
    o+=f'<g filter="url(#sh)" transform="rotate(-6 540 1080)"><rect x="470" y="1056" width="140" height="50" rx="25" fill="#fff" stroke="#C6CDDD" stroke-width="2"/><rect x="526" y="1053" width="26" height="56" fill="url(#gold)"/></g>'
    o+=hand(474,1086,21)+hand(606,1074,21)
    o+=f'<path d="M84 1126 L84 1110 C 300 1084 420 1124 560 1116 C 720 1106 860 1084 996 1100 L996 1126Z" fill="url(#navy)"/><path d="M84 1110 C 300 1084 420 1124 560 1116 C 720 1106 860 1084 996 1100" fill="none" stroke="{GOLD}" stroke-width="5"/>'
    return o

RULE=lambda y: f'<svg style="position:absolute;left:390px;top:{y}px" width="300" height="20"><line x1="0" y1="10" x2="126" y2="10" stroke="#CE8603" stroke-width="3"/><line x1="174" y1="10" x2="300" y2="10" stroke="#CE8603" stroke-width="3"/><polygon points="150,0 162,10 150,20 138,10" fill="#CE8603"/></svg>'
DIS='<div class="dis">Mutual fund investments are subject to market risks. Read all scheme related documents carefully.</div>'

def page(body, art=''):
    a=f'<svg class="art" width="1080" height="1350" viewBox="0 0 1080 1350"><clipPath id="cl"><rect width="1080" height="1122"/></clipPath><g clip-path="url(#cl)">{art}</g></svg>' if art else ''
    return ('<html><head><meta charset="utf-8"><style>'+CSS+'</style></head><body>'+a+'<div class="frame"></div><img class="logo" src="logo.png">'+body+DIS+
            '<div class="foot"><div class="p">7744009984 &nbsp;|&nbsp; 9922894894</div><div class="w">www.rvnassociate.in</div></div></body></html>')

S1=page(f'''<div class="c" style="top:258px;font-family:PF;font-weight:700;font-size:118px;line-height:1.1;color:{NAVY}">Child Secure</div>
{RULE(406)}
<div class="c" style="top:440px;font-weight:700;font-size:36px;line-height:1.38;color:{NAVY}">Plan today for your child's<br>education and dreams.</div>''', art1())

S2=page(f'''<div class="c" style="top:264px;font-family:PF;font-weight:700;font-size:54px;color:{GOLD}">Child Secure</div>
{RULE(350)}
<div class="c" style="top:380px;font-family:ND;font-weight:700;font-size:52px;line-height:1.48;color:{NAVY}">बच्चों के सपनों और शिक्षा के लिए<br>आज ही योजना बनाएं,<br>ताकि भविष्य में कोई कमी न रहे।</div>''', art2())

S3=page(f'''<div style="position:absolute;left:325px;top:292px;width:430px;height:560px;border:4px solid {GOLD};border-radius:215px 215px 20px 20px;padding:10px;box-shadow:0 18px 40px rgba(0,18,49,.16)"><div style="width:100%;height:100%;border-radius:202px 202px 12px 12px;overflow:hidden;background:url(owner.jpg) center 22%/cover"></div></div>
<div class="c" style="top:884px;font-family:PF;font-weight:700;font-size:54px;line-height:1.18;color:{NAVY}">Secure their future with<br>the right guidance.</div>
<div class="c" style="top:1048px;font-weight:700;font-size:30px;color:{NAVY};letter-spacing:1px">Ram Vijay Nanekar <span style="color:{GOLD}">|</span> Certified Finance Advisor</div>''')

async def main():
    async with async_playwright() as p:
        b=await p.chromium.launch(executable_path='/usr/bin/google-chrome', args=['--no-sandbox','--allow-file-access-from-files'])
        pg=await b.new_page(viewport={'width':1080,'height':1350})
        for i,h in enumerate([S1,S2,S3],1):
            open(f'/home/claude/build/s{i}.html','w').write(h)
            await pg.goto(f'file:///home/claude/build/s{i}.html')
            await pg.evaluate('document.fonts.ready')
            await pg.wait_for_timeout(700)
            await pg.screenshot(path=f'/home/claude/build/slide{i}.png')
        await b.close()
asyncio.run(main())
