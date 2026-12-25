"""Kapaklar: python kapak.py -> kapak_A.jpg, kapak_B.jpg (1280x720) ve küçük boy denemesi. Kare filmin kendi motorundan."""
import sys, os; Y = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, Y+'/../film'); import sahne; from sahne import *; sahne.nis = (lambda n: lambda T, *a, **k: n(T, *a, **{**k, 'pen': False}))(sahne.nis); from PIL import Image, ImageDraw, ImageFont, ImageFilter
FNT = Y+'/../font/bebas.ttf'
def yazi_(F, L, x, y, h, golge=.75):
    """L: [(satır, renk)]"""
    im = Image.fromarray((np.clip(F, 0, 1)*255).astype(np.uint8)[..., ::-1]).convert('RGB').resize((1920, 1080)); f = ImageFont.truetype(FNT, h); yy = y; s = Image.new('L', im.size, 0); d = ImageDraw.Draw(s)
    for m, r in L: d.text((x, yy), m, 255, f); yy += int(h*.93)
    im = Image.composite(Image.new('RGB', im.size, (20, 8, 8)), im, s.filter(ImageFilter.MaxFilter(9)).transform(im.size, Image.AFFINE, (1, 0, -6, 0, 1, -9)).filter(ImageFilter.GaussianBlur(9)).point(lambda v: int(v*golge))); d = ImageDraw.Draw(im); yy = y
    for m, r in L: d.text((x, yy), m, r, f, stroke_width=3, stroke_fill=(26, 10, 10)); yy += int(h*.93)
    return im
FIL, ALTIN = (243, 234, 215), (240, 190, 84)
def A():
    A_, o, tc = yakin(1., 1., .80, X=1330, Y=640, sc=1.06); F = kumasa(A_, 2, o, met_=[tac(tc, isik=1.12)], isik=1.14); return yazi_(F, [('YANLIŞ', FIL), ('GELİN', ALTIN)], 90, 250, 330)
def B():
    M = don(585, 985, 1.85, .10); 
    def on(T): kral(T.a, M, 'opucuk')
    A_, o, tc = yakin(1., 1., .74, X=1420, Y=600, sc=1.0, on=on); F = kumasa(A_, 2, o, met_=[tac(tc, isik=1.12)], isik=1.14); return yazi_(F, [('ÖPME!', FIL)], 90, 46, 400)
if __name__ == '__main__':
    L = []
    for ad, f in (('A', A), ('B', B)): im = f(); im.resize((1280, 720), Image.LANCZOS).save(f'{Y}/kapak_{ad}.jpg', quality=93); L.append(im)
    k = Image.new('RGB', (1320, 420), (15, 15, 15)); [k.paste(q.resize((640, 360), Image.LANCZOS), (i*660, 0)) for i, q in enumerate(L)]; [k.paste(q.resize((168, 94), Image.LANCZOS), (10+i*340, 0)) or k.paste(q.resize((120, 68), Image.LANCZOS), (190+i*340, 0)) for i, q in enumerate(L)] if 0 else None; s = Image.new('RGB', (1320, 480), (15, 15, 15)); s.paste(k, (0, 0)); [(s.paste(q.resize((168, 94), Image.LANCZOS), (10+i*660, 372)), s.paste(q.resize((120, 68), Image.LANCZOS), (200+i*660, 372))) for i, q in enumerate(L)]; s.save(V+'/film/kapak.png')
