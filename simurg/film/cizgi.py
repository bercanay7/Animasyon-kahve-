"""Çini çizgisi ve bitkileri: kalınlığı değişen tahrir, saz yaprağı, lale, karanfil, gül, sümbül, bulut. Her şey g (0..1) ile büyür."""
import math, skia, numpy as np
from cini import renk, kar, sm, yay, AK, KOB, LAC, TUR, ZUM, MER, TAH, SOL, KUM
def dolgu(c, a=1.): return skia.Paint(Color=renk(c, a), AntiAlias=True)
def kalem(c, w, a=1.): return skia.Paint(Color=renk(c, a), AntiAlias=True, Style=skia.Paint.kStroke_Style, StrokeWidth=w, StrokeCap=skia.Paint.kRound_Cap, StrokeJoin=skia.Paint.kRound_Join)
def yol(P, kapa=False):                                                               # Catmull-Rom → kübik
    P = [tuple(p) for p in P]; n = len(P); y = skia.Path(); y.moveTo(*P[0]); g = (lambda i: P[i % n]) if kapa else (lambda i: P[max(0, min(n-1, i))])
    for i in range(n if kapa else n-1):
        a, b, c, d = g(i-1), g(i), g(i+1), g(i+2); y.cubicTo(b[0]+(c[0]-a[0])/6, b[1]+(c[1]-a[1])/6, c[0]-(d[0]-b[0])/6, c[1]-(d[1]-b[1])/6, c[0], c[1])
    if kapa: y.close()
    return y
def bez(a, b, c, d, n=24): t = np.linspace(0, 1, n)[:, None]; a, b, c, d = map(np.asarray, (a, b, c, d)); return (1-t)**3*a+3*(1-t)**2*t*b+3*(1-t)*t*t*c+t**3*d
def serit(c, P, w, col, g=1., uc=.15, a=1.):                                          # fırça çizgisi: ortası kalın, ucu ince; g kadarı çizilir
    P = np.asarray(P, float); n = len(P); m = max(2, int(math.ceil(n*g))); P = P[:m]; t = np.linspace(0, 1, m); d = np.gradient(P, axis=0); d /= np.maximum(np.hypot(d[:, 0], d[:, 1]), 1e-6)[:, None]; N = np.stack([-d[:, 1], d[:, 0]], 1)
    k = w*.5*(uc+(1-uc)*np.sin(np.pi*np.clip(t*.92+.04, 0, 1))**.7) if np.isscalar(w) else np.asarray(w)[:m]*.5; A = P+N*k[:, None]; B = P-N*k[:, None]; y = skia.Path(); y.addPoly([skia.Point(*p) for p in np.concatenate([A, B[::-1]])], True); c.drawPath(y, dolgu(col, a))
def yaprak(c, x, y, a, L, en, col, ic=None, egri=.25, tah=2.2, g=1., disli=0, damar=True, al=1.):
    """Saz yaprağı (hançer). a: yön, L: boy, egri: ucun kıvrılması, disli: kenar dişi sayısı."""
    L *= g; en *= sm(g, 0, .9)
    if L < 2: return
    c.save(); c.translate(x, y); c.rotate(math.degrees(a)); n = 26; t = np.linspace(0, 1, n); ox = L*(t-.10*egri*egri*t*t); oy = -L*egri*(t**2.2); d = np.gradient(np.stack([ox, oy], 1), axis=0); d /= np.hypot(d[:, 0], d[:, 1])[:, None]; N = np.stack([-d[:, 1], d[:, 0]], 1); k = en*.5*np.sin(np.pi*t**.62)**.95*(1-.15*t); P = np.stack([ox, oy], 1)
    dis = (1+.20*np.abs(((t*disli) % 1)-.15)*(t < .93)*(t > .06)) if disli else np.ones(n); U = P+N*(k*dis)[:, None]; V = P-N*(k*.86*dis)[:, None]; y_ = yol(np.concatenate([U, V[::-1][1:-1]]), True); c.drawPath(y_, dolgu(col, al))
    if ic is not None:
        U2 = P+N*(k*.45)[:, None]; y2 = skia.Path(); y2.addPoly([skia.Point(*p) for p in np.concatenate([P[2:-3], U2[2:-3][::-1]])], True); c.drawPath(y2, dolgu(ic, al))
    if tah: c.drawPath(y_, kalem(TAH, tah, al))
    if damar and tah: serit(c, P[1:-2], tah*1.5, TAH, a=al)
    c.restore()
def sap(c, P, w=5, col=ZUM, g=1.): serit(c, P, np.linspace(w, w*.55, len(P)), TAH, g); serit(c, P, np.linspace(w*.55, w*.3, len(P)), col, g)
def lale(c, x, y, a, s, col=MER, g=1., ac=.35, tah=2.4, ic=AK):
    c.save(); c.translate(x, y); c.rotate(math.degrees(a)+90); k = s*yay(g); 
    if k < 1: c.restore(); return
    c.scale(k/100, k/100)
    for yan in (-1, 1):                                                               # arkadaki yapraklar
        y_ = yol([(0, 0), (yan*(26+20*ac), -34), (yan*(30+34*ac), -78), (yan*(20+44*ac), -128), (yan*(8+16*ac), -92), (yan*4, -40)], True); c.drawPath(y_, dolgu(kar(col, TAH, .18))); c.drawPath(y_, kalem(TAH, tah*100/k))
    y_ = yol([(0, 4), (-24, -22), (-30, -66), (-8, -112), (0, -134), (8, -112), (30, -66), (24, -22)], True); c.drawPath(y_, dolgu(col)); c.drawPath(y_, kalem(TAH, tah*100/k))
    y_ = yol([(0, -112), (-5, -70), (-3, -26), (0, -12), (3, -26), (5, -70)], True); c.drawPath(y_, dolgu(ic, .92))
    c.restore()
def karanfil(c, x, y, a, s, col=MER, g=1., tah=2.2):
    k = s*yay(g)
    if k < 1: return
    c.save(); c.translate(x, y); c.rotate(math.degrees(a)+90); c.scale(k/100, k/100); n = 7
    for i in range(n):
        u = (i-(n-1)/2)/((n-1)/2); b = u*1.05*sm(g, .2, 1); c.save(); c.rotate(math.degrees(b)); y_ = skia.Path(); y_.moveTo(0, -20); y_.quadTo(-20, -60, -17, -84); y_.lineTo(-10, -78); y_.lineTo(-5, -92); y_.lineTo(0, -82); y_.lineTo(5, -92); y_.lineTo(10, -78); y_.lineTo(17, -84); y_.quadTo(20, -60, 0, -20); c.drawPath(y_, dolgu(col)); c.drawPath(y_, kalem(TAH, tah*100/k)); c.drawLine(0, -34, 0, -66, kalem(AK, 4)); c.restore()
    y_ = yol([(0, 6), (-13, -8), (-11, -34), (0, -40), (11, -34), (13, -8)], True); c.drawPath(y_, dolgu(ZUM)); c.drawPath(y_, kalem(TAH, tah*100/k)); c.restore()
def gul(c, x, y, s, col=MER, g=1., dok=0., tah=2.2, don=0.):
    """Yandan açılan hatayi gülü; dok: yaprak dökümü 0..1."""
    k = s*yay(g)
    if k < 1: return
    c.save(); c.translate(x, y); c.scale(k/100, k/100); c.rotate(don)
    for kat, (n, r, L, cc) in enumerate(((8, 0, 100, kar(col, TAH, .12)), (7, .4, 76, col), (5, .1, 50, kar(col, AK, .35)))):
        for i in range(n):
            if (i*7+kat*3) % 11/11. < dok: continue
            c.save(); c.rotate(360*(i+r)/n); q = L*(.55+.45*sm(g, .15*kat, 1)); y_ = yol([(0, 0), (-q*.34, -q*.42), (-q*.26, -q*.88), (0, -q*.80), (q*.26, -q*.88), (q*.34, -q*.42)], True); c.drawPath(y_, dolgu(cc)); c.drawPath(y_, kalem(TAH, tah*100/k)); c.restore()
    c.drawCircle(0, 0, 16, dolgu(AK)); c.drawCircle(0, 0, 16, kalem(TAH, tah*100/k)); [c.drawCircle(8*math.cos(i*1.257), 8*math.sin(i*1.257), 3, dolgu(KOB)) for i in range(5)]; c.restore()
def sumbul(c, P, s, col=KOB, g=1.):
    P = np.asarray(P, float); sap(c, P, s*.16, ZUM, g); n = 13
    for i in range(n):
        u = .38+.60*i/(n-1)
        if u > g: break
        q = P[min(len(P)-1, int(u*(len(P)-1)))]; r = s*(.46-.26*i/n)*sm(g-u, 0, .12); 
        for yan in (-1, 1): z = (q[0]+yan*r*.9, q[1]+(i % 2)*3); c.drawCircle(*z, r*.62, dolgu(col)); c.drawCircle(*z, r*.62, kalem(TAH, 1.6)); c.drawCircle(z[0], z[1], r*.18, dolgu(AK))
def bulut(c, x, y, s, col=TUR, g=1., yon=1, tah=2.2):                                 # çini bulutu: kıvrılan bant
    c.save(); c.translate(x, y); c.scale(s/100*yon, s/100); P = np.concatenate([bez((-150, 10), (-110, -30), (-70, -34), (-40, -6)), bez((-40, -6), (-24, 18), (10, 16), (14, -10))[1:], bez((14, -10), (18, -40), (-22, -44), (-20, -18))[1:], ]); Q = bez((-40, -4), (20, 34), (80, 20), (150, -14)); 
    for R, w in ((Q, 26), (P, 24)): W_ = w*np.sin(np.pi*np.linspace(.03, .97, len(R)))**.6; serit(c, R, W_+2*tah*100/s, TAH, g, a=1.); serit(c, R, W_, col, g)
    c.restore()
