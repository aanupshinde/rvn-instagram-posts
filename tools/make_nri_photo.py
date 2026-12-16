"""NRI Solutions 5-slide photo carousel + Story (first used 2026-12-16). English only.
Usage: python3 -I tools/make_nri_photo.py BUILD_DIR OUT_DIR
BUILD_DIR: logo.png, owner.jpg (original project files), nri-*.jpg (templates/assets),
pf700.woff2, m500/m600/m700.woff2."""
import sys, pathlib
from PIL import Image
from playwright.sync_api import sync_playwright
B = pathlib.Path(sys.argv[1]).resolve(); O = pathlib.Path(sys.argv[2]).resolve(); O.mkdir(exist_ok=True)
MF = 'Mutual fund investments are subject to market risks. Read all scheme related documents carefully.'
PH = '<svg width="24" height="24" viewBox="0 0 24 24" fill="#fff"><path d="M6.6 10.8a15.1 15.1 0 0 0 6.6 6.6l2.2-2.2a1 1 0 0 1 1-.25c1.1.37 2.3.57 3.6.57a1 1 0 0 1 1 1V20a1 1 0 0 1-1 1C10.6 21 3 13.4 3 4a1 1 0 0 1 1-1h3.5a1 1 0 0 1 1 1c0 1.25.2 2.45.57 3.57a1 1 0 0 1-.25 1z"/></svg>'
GL = '<svg width="26" height="26" viewBox="0 0 24 24" fill="none" stroke="#fff" stroke-width="1.8"><circle cx="12" cy="12" r="9"/><path d="M3 12h18M12 3c3 3 3 15 0 18M12 3c-3 3-3 15 0 18"/></svg>'
CSS = """
@font-face{font-family:PF;src:url(pf700.woff2);font-weight:700}
@font-face{font-family:M;src:url(m500.woff2);font-weight:500}
@font-face{font-family:M;src:url(m600.woff2);font-weight:600}
@font-face{font-family:M;src:url(m700.woff2);font-weight:700}
*{margin:0;padding:0;box-sizing:border-box}
body{width:1080px;height:1350px;position:relative;overflow:hidden;background:#fff;font-family:M;color:#001231}
div,img{position:absolute}
.logo{top:29px;left:47px;width:266px;z-index:5}  /* visible logo 250x101 px at x=56, y=41; owner rule 2026-12-16: small, always left */
.c{left:0;right:0;text-align:center;z-index:3}
.pf{font-family:PF;font-weight:700}
.bar{left:496px;width:88px;height:5px;background:#CE8603;z-index:3}
.eye{left:0;right:0;text-align:center;font-weight:700;font-size:24px;letter-spacing:6px;color:#CE8603;z-index:3}
.ph{overflow:hidden}
.ph img{display:block}
.foot{left:0;right:0;bottom:0;height:142px;background:#001231;border-top:4px solid #CE8603;color:#fff;z-index:6}
.row{position:static;display:flex;justify-content:space-between;align-items:center;padding:0 64px;height:90px}
.it{position:static;display:flex;align-items:center;gap:14px;font-weight:700;font-size:31px;letter-spacing:.5px}
.ic{position:static;width:46px;height:46px;border-radius:50%;background:#CE8603;display:flex;align-items:center;justify-content:center}
.d{position:static;border-top:1px solid rgba(255,255,255,.16);margin:0 64px;padding-top:11px;text-align:center;font-weight:500;font-size:16px;color:#BCC4D6}
"""
FOOT = (f'<div class="foot"><div class="row"><div class="it"><span class="ic">{PH}</span>7744009984 &nbsp;|&nbsp; 9922894894</div>'
        f'<div class="it" style="font-weight:600;font-size:28px"><span class="ic">{GL}</span>www.rvnassociate.in</div></div><div class="d">{MF}</div></div>')

def photo(name, x, y, w, h, scale, sx, sy, extra=''):
    """Window (x,y,w,h) on the slide showing the source photo from (sx,sy), uniformly scaled."""
    sw, _ = Image.open(B / name).size
    return (f'<div class="ph" style="left:{x}px;top:{y}px;width:{w}px;height:{h}px;{extra}">'
            f'<img src="{name}" style="left:{-sx*scale:.1f}px;top:{-sy*scale:.1f}px;width:{sw*scale:.1f}px"></div>')

K = 1080 / 1530
# 1: airport, full photo under a white band
S1 = ('<div class="c pf" style="top:215px;font-size:108px;line-height:1.1">NRI Solutions</div>'
      '<div class="bar" style="top:362px"></div>'
      '<div class="c" style="top:390px;font-weight:500;font-size:33px;line-height:1.45">Living abroad? Understand the right investment<br>and insurance options for NRIs, planned with care.</div>'
      + photo('nri-airport.jpg', 0, 510, 1080, 696, K, 0, 750))
# 2: office window, framed photo above a big question
S2 = (photo('nri-office-window.jpg', 60, 230, 960, 720, 960/1530, 0, 950, 'border:3px solid #CE8603;border-radius:18px')
      + '<div class="c pf" style="top:985px;font-size:104px;line-height:1.15">Living abroad?</div>'
      '<div class="eye" style="top:1137px">NRI SOLUTIONS</div>')
# 3: parents, headline over the open sky
S3 = (photo('nri-parents.jpg', 0, 0, 1080, 1206, K, 0, 340)
      + '<div style="left:0;top:0;width:1080px;height:520px;background:linear-gradient(180deg,#fff 0%,#fff 38%,rgba(255,255,255,.75) 75%,rgba(255,255,255,0) 100%);z-index:2"></div>'
      '<div class="eye" style="top:232px">NRI SOLUTIONS</div>'
      '<div class="c pf" style="top:285px;font-size:66px;line-height:1.22">Investment and insurance<br>options for NRIs</div>')
# 4: still life, headline on the white marble
S4 = (photo('nri-passport.jpg', 0, 0, 1080, 1206, K, 0, 500)
      + '<div style="left:0;top:0;width:1080px;height:420px;background:linear-gradient(180deg,#fff 0%,#fff 50%,rgba(255,255,255,0) 100%);z-index:2"></div>'
      '<div class="c pf" style="top:225px;font-size:66px;line-height:1.22">NRI Solutions,<br>planned with care.</div>')
# 5: advisor and call to action
S5 = ('<div class="c pf" style="top:220px;font-size:60px;line-height:1.22">Talk to our<br>Certified Finance Advisor</div>'
      '<div style="left:340px;top:405px;width:400px;height:520px;border:4px solid #CE8603;border-radius:200px 200px 18px 18px;padding:10px">'
      '<div style="position:static;width:100%;height:100%;border-radius:190px 190px 10px 10px;background:url(owner.jpg) center 12%/cover"></div></div>'
      '<div class="c pf" style="top:948px;font-size:42px">Ram Vijay Nanekar</div>'
      '<div class="c" style="top:1010px;font-weight:700;font-size:21px;letter-spacing:3px;color:#CE8603">CERTIFIED FINANCE ADVISOR</div>'
      '<div style="left:215px;top:1070px;width:650px;height:96px;border-radius:48px;background:#CE8603;color:#fff;font-weight:700;font-size:36px;line-height:96px;text-align:center">Call or WhatsApp: 7744009984</div>')

with sync_playwright() as p:
    b = p.chromium.launch(args=['--allow-file-access-from-files'])
    pg = b.new_page(viewport={'width': 1080, 'height': 1350})
    for i, body in enumerate([S1, S2, S3, S4, S5], 1):
        h = B / f's{i}.html'
        h.write_text(f'<html><head><meta charset="utf-8"><style>{CSS}</style></head><body><img class="logo" src="logo.png">{body}{FOOT}</body></html>')
        pg.goto(h.as_uri()); pg.wait_for_timeout(900)
        pg.screenshot(path=str(O / f'slide{i}.png'))
    b.close()
st = Image.new('RGB', (1080, 1920), 'white')
st.paste(Image.open(O / 'slide1.png').convert('RGB'), (0, 285)); st.save(O / 'story.png')
