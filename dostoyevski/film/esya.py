"""Nesneler ve yerler: mum, buzlu pencere, masa, kâğıt, kar, kubbe, ağaç, altın süs."""
from kisi import *
def sus(b, x, y, s=1., a=0., sag=1, w=2.2, al=.9, n=2):
    """Altın kıvrık dal: lake kutu kenarı süsü."""
    b.save(); b.tasi(x, y); b.don(a); b.olc(s, s*sag); L = []
    for i in range(n):
        X = 120*i; k = 1 if i % 2 == 0 else -1; q = np.linspace(0, 4.4, 40); sp = [(X+78+(34-7.4*v)*math.cos(v*1.15-2.6), k*(-20+(34-7.4*v)*math.sin(v*1.15-2.6))) for v in q]; L.append(ince([(X-6, 0), (X+22, -4*k), (X+44, -34*k)]+sp[4:], w*1.7, 60, .35))
        for u, l in ((8, 26), (30, 22), (58, 26)): L.append(ince([(X+u, -2*k), (X+u+l*.5, k*l*.55), (X+u+l*1.15, k*l*.62)], 6.4, 14)); L.append(ince([(X+u+2, -2*k), (X+u+l*.2, k*l*.75), (X+u+l*.55, k*l*1.1)], 5, 14))
    b.altin(topla(L), a=al, dolu=True, h=.5); b.restore()
def kenar(b, m=26, w=2.4, al=.85, koseli=True):
    """Lake kutunun altın kenarlığı."""
    b.altin(dik(m, m, W-m, H-m, 26), w, al); b.altin(dik(m+11, m+11, W-m-11, H-m-11, 18), w*.5, al*.8)
    if koseli:
        for x, y, sx, sy in ((m+20, m+20, 1, 1), (W-m-20, m+20, -1, 1), (m+20, H-m-20, 1, -1), (W-m-20, H-m-20, -1, -1)): b.save(); b.tasi(x, y); b.olc(sx, sy); sus(b, 14, 16, .55, 0, -1, 2.6, al); b.save(); b.don(math.pi/2); sus(b, 14, -16, .55, 0, 1, 2.6, al); b.restore(); b.restore()
def cerceve(b, kalan=1., al=.95, m=20, boya=True, u0=0.):
    """Kutunun kapağı: dışta siyah lake, içte altın çift tel. kalan 0-1: beş dakikanın saati; tel saat yönünde söner."""
    if b.yak: b.save(); b.sabit(); y_, b.yak = b.yak, None; cerceve(b, kalan, al, m, boya, u0); b.yak = y_; b.restore(); return
    ic = dik(m+8, m+8, W-m-8, H-m-8, 30); d = skia.Path(); d.addRect(skia.Rect.MakeLTRB(-40, -40, W+40, H+40)); d = skia.Op(d, ic, skia.PathOp.kDifference_PathOp)
    if boya: b.sis(d, (0, 0, 0), .55, 16); b.boya(d, LAKE, doku=None, h=0)
    for e, w, c in ((0, 3.4, 1.), (9, 1.4, .8)):
        r = 30-e; x0, y0, x1, y1 = m+8+e, m+8+e, W-m-8-e, H-m-8-e; p = skia.Path(); X = W/2; p.moveTo(X, y0); p.lineTo(x1-r, y0); p.arcTo(skia.Rect.MakeLTRB(x1-2*r, y0, x1, y0+2*r), -90, 90, False); p.lineTo(x1, y1-r); p.arcTo(skia.Rect.MakeLTRB(x1-2*r, y1-2*r, x1, y1), 0, 90, False); p.lineTo(x0+r, y1); p.arcTo(skia.Rect.MakeLTRB(x0, y1-2*r, x0+2*r, y1), 90, 90, False); p.lineTo(x0, y0+r); p.arcTo(skia.Rect.MakeLTRB(x0, y0, x0+2*r, y0+2*r), 180, 90, False); p.lineTo(X, y0)
        if kalan >= 1: b.altin(p, w, al*c)
        else:
            b.altin(p, w*.6, al*c*.16); q = skia.PathMeasure(p, False); L = q.getLength(); s_ = skia.Path(); q.getSegment(L*(1-kalan), L, s_, True); b.altin(s_, w*(2.1 if e == 0 else 1.25), al*c)
            if e == 0 and kalan > 0: P = q.getPosTan(L*(1-kalan))[0]; b.isik(daire(P.x(), P.y(), 46), (255, 176, 80), .55, 16); b.altin(daire(P.x(), P.y(), 9), dolu=True, h=6); b.isik(daire(P.x(), P.y(), 8), (255, 226, 150), .9, 3)
def alev(b, x, y, s=1., t=0., guc=1.):
    """Mum alevi: t ile titrer."""
    k = 1+.05*math.sin(t*11)+.04*math.sin(t*17.3+1); e = 5*math.sin(t*2.3)+3*math.sin(t*5.1+2); b.save(); b.tasi(x, y); b.olc(s); p = egri([(-9, 2), (-12, -14), (-7+e*.2, -38*k), (e, -66*k, 's'), (8+e*.3, -36*k), (12, -14), (8, 2), (0, 7)])
    b.boya(p, (255, 214, 130), .96, doku=None); b.isik(p, (255, 196, 92), .85*guc, 1.2); b.isik(egri([(-5, 0), (-6, -14), (e*.4, -40*k), (6, -14), (4, 0)]), (255, 240, 190), .9*guc, 2.); b.sis(egri([(-5, 4), (-5, -8), (0, -14), (5, -8), (4, 4)]), (70, 90, 160), .55, 2.5); b.isik(daire(0, -26, 70, 84), (255, 170, 70), .15*guc, 30); b.cizgi(egri([(0, 10), (-1, 0), (2, -9)], False), (24, 14, 10), 3, 1); b.restore()
def mum(b, x, y, s=1., t=0., boy=150, guc=1., samdan=True):
    """(x,y) mumun dibi."""
    b.save(); b.tasi(x, y); b.olc(s); p = egri([(-17, 0, 's'), (-16, -boy*.5), (-17, -boy+6, 's'), (-8, -boy), (4, -boy+3), (15, -boy-2, 's'), (17, -boy*.5), (17, 0, 's')]); b.boya(p, rgb('d8b98a'), h=9, kab=26, doku='duz', ton=(0, 0, 0, -boy, rgb('fff0c8')))
    for q in ([(-15, -boy+4), (-19, -boy+30), (-17, -boy+62)], [(9, -boy+2), (13, -boy+20), (12, -boy+40)]): b.boya(kalem(q, 6, 8), rgb('ffeec4'), h=4, kab=6, doku=None)
    if samdan:
        b.boya(egri([(-66, -2), (0, -14), (66, -2), (58, 12), (0, 20), (-58, 12)]), rgb('6b4a22'), h=6, kab=16, doku='duz'); b.altin(egri([(-66, -2), (-58, 12), (0, 20), (58, 12), (66, -2)], False), 2.6); b.altin(egri([(-66, -2), (0, -13), (66, -2), (0, 9)]), 1.8, .8); b.boya(dik(-21, -20, 21, 2, 6), rgb('7a5426'), h=6, kab=12, doku='duz'); b.altin(egri([(-21, -10), (0, -5), (21, -10)], False), 2.2)
        b.altin(egri([(60, 2), (92, -8), (98, 14), (74, 20), (56, 10)], False), 5, 1., h=2)
    b.restore(); alev(b, x, y-(boy+6)*s, s, t, guc)
def don_kristal(x, y, L, a, r, d=0, C=None):
    """Buz çiçeği: dallanan eğreltiotu."""
    C = [] if C is None else C; kv = r.uniform(-.5, .5); P = [(x, y)]; q = a
    for i in range(6): q += kv/6; P.append((P[-1][0]+math.cos(q)*L/6, P[-1][1]+math.sin(q)*L/6))
    if L < 4: return C
    C.append(kalem(P, 1.1+L*.013, .5, 14))
    if d < 2:
        for i in range(1, 6):
            for k in (-1, 1): don_kristal(*P[i], L*(.50-.055*i)*r.uniform(.8, 1.15), a+kv*i/6+k*r.uniform(.62, .85), r, d+1, C)
    return C
def pencere(b, x, y, w, h, t=0., gece=GECE, isik=rgb('3b557f'), demir=True, tohum=4, buz=1.):
    """Kale penceresi: derin kemerli oyuk, buzlu cam, demir. (x,y) camın ortası."""
    b.save(); b.tasi(x, y); K = lambda e, u=0.: egri([(-w-e, h+e*.6+u, 's'), (-w-e, -h*.55), (-w*.62-e*.6, -h*.93-e*.55), (0, -h*1.10-e), (w*.62+e*.6, -h*.93-e*.55), (w+e, -h*.55), (w+e, h+e*.6+u, 's')])
    b.boya(K(58), rgb('2b2023'), h=4, kab=20, doku='tem', aci=.3); b.sis(K(20), rgb('0b080c'), .8, 16); b.boya(egri([(-w-52, h+34, 's'), (w+52, h+34, 's'), (w+16, h+2, 's'), (-w-16, h+2, 's')]), rgb('4a3c40'), h=3, kab=10, doku='tem'); b.altin(K(58), 1.8, .5)
    p = K(0); b.boya(p, gece, doku='duz', ton=(0, -h, 0, h, isik)); b.save(); b.kirp(p); r = rg(tohum, 77); C = []
    if buz:
        for i in range(11): u = i/10; C += don_kristal(-w+2*w*u+r.uniform(-8, 8), h+4, h*r.uniform(.5, 1.15)*(1.1-.7*math.sin(math.pi*u)), -math.pi/2+r.uniform(-.35, .35), r)
        for i in range(5): C += don_kristal((-w if i % 2 else w), h*(.5-.42*i), w*r.uniform(.6, 1.), (0 if i % 2 else math.pi)+r.uniform(-.5, .5), r)
        b.sis(egri([(-w-20, h+20), (-w-10, -h*.2), (-w*.55, h*.35), (0, h*.55), (w*.55, h*.30), (w+10, -h*.3), (w+20, h+20)]), BUZ, .42*buz, 26); fir(b, topla(C), rgb('d5e6f2'), .80*buz); b.kabart(topla(C), 1.4*buz, .9)
    b.restore(); b.altin(p, 2.2, .8)
    if demir:
        for u in (-.34, .34): q = kalem([(w*u*1.02, h+3), (w*u, 0), (w*u, -h*1.05)], 13, 13); b.boya(q, rgb('19151a'), h=6, kab=10, doku=None); b.altin(kalem([(w*u-4.5, h), (w*u-4.5, 0), (w*u-4.5, -h)], 1.3, 1.3), a=.7, dolu=True)
        for v in (-.30, .36): q = kalem([(-w, h*v), (0, h*v), (w, h*v)], 12, 12); b.boya(q, rgb('19151a'), h=6, kab=10, doku=None); b.altin(kalem([(-w, h*v-4), (0, h*v-4), (w, h*v-4)], 1.3, 1.3), a=.7, dolu=True)
    b.restore()
def kagit(b, P, tohum=1, col=SUT, yazili=1., satir=8, murek=rgb('2a2030'), a=1., resim=None, sil=None):
    """Dört köşesi verilen kâğıt; yazılı satır payı 0-1. sil=(v0, v1, g): bu yükseklikteki satırlar g kadar solar (üstüne yazı gelecek)."""
    P = [np.array(q, float) for q in P]; p = yol(P, True); b.sis(yol([q+[7, 11] for q in P], True), (0, 0, 0), .55*a, 9); b.boya(p, col, a, h=1.6, kab=8, doku='duz', ton=(P[0][0], P[0][1], P[2][0], P[2][1], kar(col, OKRA, .30))); r = rg(tohum, 5); L = []; Ls = []; n = satir*yazili
    f = lambda u, v: (P[0]*(1-u)+P[1]*u)*(1-v)+(P[3]*(1-u)+P[2]*u)*v
    for i in range(int(math.ceil(n))):
        v = .10+.80*i/satir; son = min(1., n-i)*(r.uniform(.45, .8) if i == satir-1 else r.uniform(.84, .92)); u = .08
        while u < son:
            e = min(son, u+r.uniform(.04, .13)); m = max(3, int((e-u)*70)); (Ls if sil and sil[0] < v < sil[1] else L).append(yol([f(u+(e-u)*j/m, v+.018*math.sin(j*2.3+i)*r.uniform(.4, 1.3)) for j in range(m+1)])); u = e+.022
    for L_, a_ in ((L, 1.), (Ls, 1-sil[2] if sil else 0)):
        if L_ and a_ > 0: b.cizgi(topla(L_), murek, max(1.2, np.hypot(*(P[3]-P[0]))/150), .85*a*a_, 0)
    b.altin(yol([P[3], P[0], P[1]]), 1.1, .35*a)
def kanat(b, x0, x1, y0, y1, u, sol=True):
    """Kapı kanadı menteşesinde bize doğru döner (u 0 kapalı, 1 açık): b.save() ile b.restore() arasında çizilen kapıyı büker."""
    th = u*math.radians(76); c, s = math.cos(th), math.sin(th)*.11*(x1-x0); X = x0+(x1-x0)*c if sol else x1-(x1-x0)*c; m = skia.Matrix(); K = [skia.Point(x0, y0), skia.Point(x1, y0), skia.Point(x1, y1), skia.Point(x0, y1)]
    m.setPolyToPoly(K, [skia.Point(x0, y0), skia.Point(X, y0-s), skia.Point(X, y1+s), skia.Point(x0, y1)] if sol else [skia.Point(X, y0-s), skia.Point(x1, y0), skia.Point(x1, y1), skia.Point(X, y1+s)]); b.ekle(m)
__all__ = [n for n in globals() if not n.startswith('__')]
