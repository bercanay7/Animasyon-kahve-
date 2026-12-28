"""Kapaklar: python kapak.py CIKTI_KLASORU [sayfa.jpg]. Görüntü filmin kendi çizimleriyle kurulur; hiçbiri sayıyı ve sonu söylemez."""
import sys, os
import film, s_a, s_b, s_e, s_g; from s_g import *; from ortak import *; from kus import kus, ucus, kapan
C = sys.argv[1]; os.makedirs(C, exist_ok=True); D = os.path.dirname(os.path.abspath(__file__)); import cv2
TF = next(skia.Typeface.MakeFromFile(os.path.join(k, a)) for k, _, f in os.walk(os.path.join(D, '..', '..')) if 'node_modules' not in k for a in f if a.lower() == 'bebas.ttf'); KREM = (243, 234, 215); SARI = (255, 206, 92)
def bas_(dosya, im, satir, x, y, boy, ara_=.92, golge=(6, 10, 40), guc=.62):
    im = cv2.resize(im, (1280, 720), interpolation=cv2.INTER_AREA); s = skia.Surface(3840, 2160); c = s.getCanvas(); c.clear(0); c.scale(3, 3); f = skia.Font(TF, boy); f.setHinting(skia.FontHinting.kNone); f.setSubpixel(True)
    for i, sa in enumerate(satir):
        px = x
        for m, rk in sa: c.drawString(m, px, y+i*boy*ara_, f, skia.Paint(AntiAlias=True, Color=skia.Color(*rk))); px += f.measureText(m)
    k = cv2.resize(s.toarray(colorType=skia.kRGBA_8888_ColorType).astype(np.float32)/255, (1280, 720), interpolation=cv2.INTER_AREA); a = k[:, :, 3:]; al = a[:, :, 0]; h = np.clip(cv2.GaussianBlur(al, (0, 0), 34)*1.5, 0, 1)*guc; h = np.maximum(h, np.clip(cv2.GaussianBlur(al, (0, 0), 6)*1.6, 0, 1)*.75*min(1, guc*1.6))[:, :, None]
    o = im/255*(1-h)+np.array(golge)/255*h; o = o*(1-a)+k[:, :, :3]; o = (np.clip(o, 0, 1)*255).astype(np.uint8); cv2.imwrite(os.path.join(C, dosya), o[:, :, ::-1], [cv2.IMWRITE_JPEG_QUALITY, 95]); return o
def hepsi(d): return ((j, i, float(d.X[j, i]), float(d.Y[j, i])) for j in range(d.n[0]) for i in range(d.n[1]))
def kA():
    """aralık kapı, içeriden vuran ışık, eşikte tek küçük kuş"""
    z = .60; k = Kare(5., GX-790, GY-560, z); c, d = k.c, k.d; d.isx = .9; d.derz = 1.6
    for j, i, X, Y in hepsi(d):
        f = max(0, 1-math.hypot((X-GX)*.9, max(0, Y-GY+100))/1500)*(Y > GY); karo(c, d, j, i, GEC if (int(X//240)+int(Y//240)) % 2 else kar(GEC, LAC, .45)); Y > GY and karo(c, d, j, i, kar(KOB, GEC, .35 if (int(X//240)+int(Y//240)) % 2 else .6), min(1, f*1.5))
    c.save(); c.translate(GX-s_b.DX, GY-s_b.DY); s_b.kapi(c, .50, 1., 0, 5.); c.restore(); c.drawPath(duz_([(GX-190, GY), (GX-330, GY+560), (GX+330, GY+560), (GX+190, GY)]), dolgu((255, 226, 140))); isik_kutle(c, GX, GY-560, 760, .75); s = 4.0; x, y = GX-10, GY+250
    c.drawOval(skia.Rect.MakeXYWH(x-250, y-14, 460, 44), dolgu((120, 80, 40), .40)); kus(c, 'kuyruksallayan', x, y-s_e.ayak('kuyruksallayan', s), s, 1, egim=-.42, bas=-.30, bak=(.2, -.6), t=0, tah=3.2); return k.pisir()[..., :3]
def kB():
    """herkesin karosunda numara var, ortadakinde yok"""
    z = 1.5
    k = Kare(5., 80, 0, z); c, d = k.c, k.d; d.isx = .3; T = ['karga', 'keklik', 'saksagan', 'papagan', None, 'bulbul', 'guvercin', 'ordek', 'sahin']; no = 0
    for j, i, X, Y in hepsi(d): karo(c, d, j, i, GEC if (int(X//240)+int(Y//240)) % 2 else kar(GEC, LAC, .5))
    for n, tr in enumerate(T):
        gx, gy = 1+n % 3-1, n//3; x, y = 240*gx+120., -360+240.*gy+120; o = tr is None; c.drawRect(skia.Rect.MakeXYWH(x-120, y-120, 240, 240), dolgu(SARI if o else (208, 216, 232))); s = (1.62 if o else 1.25*s_g.boyu(tr) if hasattr(s_g, 'boyu') else 1.25)
        if not o: no += 1; yazi(c, str(no), x-84, y-62, 74, KOB, 1.)
        kus(c, tr or 'kuyruksallayan', x+(8 if o else 4), y+104-s_e.ayak(tr or 'kuyruksallayan', s), s, -1 if o else 1, egim=-.34, bas=.10 if o else -.06, bak=(.2, .5) if o else (.3, 0), t=0, solgun=0. if o else .35)
    return k.pisir()[..., :3]
def kC():
    """gece, ay ve kendi ışığıyla inen tek tüy"""
    k = Kare(5., 0, 0, .8); c, d = k.c, k.d; d.isx = 1.1
    for j, i, X, Y in hepsi(d): karo(c, d, j, i, GEC if (int(X//240)+int(Y//240)) % 2 else kar(GEC, LAC, .45))
    for i in range(46): yildiz(c, -1150+(i*463) % 2300, -640+(i*277) % 1280, 5+3*(i % 3), AK, .7)
    isik_kutle(c, 470, 0, 900, .55, (120, 210, 230)); isik_kutle(c, 470, 0, 430, .5, (255, 236, 190)); a = -.72; tuy(c, 500-232*5.2*math.cos(a)*.5, 30-232*5.2*math.sin(a)*.5, a, 2.95, tah=2.6); return k.pisir()[..., :3]
O = [bas_('kapak_A.jpg', kA(), [[('İÇERİDE', KREM)], [('KİMSE YOK', SARI)]], 48, 200, 172, 1.04), bas_('kapak_B.jpg', kB(), [[('BENİ', KREM)], [('SAYMAYIN', SARI)]], 40, 292, 160), bas_('kapak_C.jpg', kC(), [[('TEK BİR', KREM)], [('TÜY', SARI)]], 50, 260, 220)]
if len(sys.argv) > 2:
    ust = np.hstack([cv2.resize(o, (800, 450), interpolation=cv2.INTER_AREA) for o in O]); z = np.full((130, ust.shape[1], 3), 24, np.uint8)
    for i, o in enumerate(O): z[18:112, 40+i*800:208+i*800] = cv2.resize(o, (168, 94), interpolation=cv2.INTER_AREA); z[30:98, 260+i*800:380+i*800] = cv2.resize(o, (120, 68), interpolation=cv2.INTER_AREA)
    cv2.imwrite(sys.argv[2], np.vstack([ust, z])[:, :, ::-1])
