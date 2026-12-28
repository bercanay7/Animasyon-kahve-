"""Yer ve hava: çadır tavanı gibi dikilmiş gök, keçe tepeler, tülden toz ve sis, yıldızlar."""
from fil import *
def gok(b, ox, oy, col, col2, n=26, kordon=None, sark=16, mat='bez', kal=.55, a0=0., ton=.05, dik_=None, tohum=1, R=2600):
    """Dilimleri (ox,oy)'de toplanan çadır tavanı. Dilimler aynı tondadır, yalnız dikişleri ve sarkması görünür."""
    b.parca(tum(), col, mat, 0, 1, 0, kal=kal, ton=('r', ox, oy, 1500, col2)); r = _r(12, tohum)
    for i in range(n):
        a = a0+(i+r.uniform(-.08, .08))*2*math.pi/n; ca, sa = math.cos(a), math.sin(a); p = yol([(ox+40*ca, oy+40*sa), (ox+R*ca, oy+R*sa)]); q = _p(BlendMode=skia.BlendMode.kPlus); q.setColor4f(_c4(0, 0, .13, 1)); b.H.drawPath(p, kalemle(q, 11)); q = _p(BlendMode=skia.BlendMode.kPlus, MaskFilter=bul(5)); q.setColor4f(_c4(0, 3.2/HU, 0, 1)); b.H.drawPath(p, kalemle(q, 9))
        a2 = a+math.pi/n; q = skia.Path(); q.moveTo(ox, oy); w = math.pi/n*.62; q.lineTo(ox+R*math.cos(a2-w), oy+R*math.sin(a2-w)); q.lineTo(ox+R*math.cos(a2+w), oy+R*math.sin(a2+w)); q.close(); b.kabart(q, sark, 34); b.boya(q, col2 if i % 2 else (0, 0, 0), ton, 30)
        if kordon: b.dikis(p, kordon, 10, 12, 2.4, .8, .6)
def tepe(b, P, col, mat='kece', h=8, kabH=22, kab=70, dikis_=None, sira=3, ara=34, kor=None, kw=7, ton=None, met=0.):
    """P: sırt çizgisi noktaları; altı karenin dışına iner. dikis_: kapitone dikiş rengi."""
    q = egri([(P[0][0], H+300, 's'), (P[0][0], P[0][1], 's')]+list(P[1:-1])+[(P[-1][0], P[-1][1], 's'), (P[-1][0], H+300, 's')]); b.parca(q, col, mat, h, kab, kabH, ton=ton)
    if dikis_: Q = ornek(P, 50); [b.dikis(egri(Q[::3]+[0, ara*(i+1)+i*i*4], False), dikis_, 13, 13, 3., .85, 3.2, faz=i*9) for i in range(sira)]
    if kor: b.kordon(egri(P, False), kor, kw, met=met)
    return q
def bulut(b, x, y, s, col, a=.8, mat='tul', h=14, n=7, tohum=0, ic=None, ton=None, ol=1.2, kabH=16, en=1.):
    """Dilim dilim toz ya da duman: yuvarlak öbekler, içinde zincir işi kıvrımlar."""
    r = _r(21, tohum); p = skia.Path(); m = []
    for i in range(n): u = i/(n-1)-.5; q = (60+70*(1-(2*u)**2)*r.uniform(.8, 1.2))*s; X, Y_ = x+u*520*s*en, y-q*.45-30*s*r.random(); p.addCircle(X, Y_, q); m.append((X, Y_, q))
    p.addRoundRect(skia.Rect.MakeLTRB(x-290*s*en, y-50*s, x+290*s*en, y+90*s), 60*s, 60*s); p.setFillType(skia.PathFillType.kWinding); p = skia.Simplify(p) or p; b.parca(p, col, mat, h, 46*s, kabH*s, a=a, ton=ton, ol=ol, kal=1)
    if ic:
        for i_, (X, Y_, q) in enumerate(m):
            if i_ % 2 == 0: continue
            A = r.uniform(3.5, 4.1); z = 1 if i_ % 4 == 1 else -1; T = [(X+z*q*.70*(1-j/25)*math.cos(A+j*.36), Y_+q*.02+q*.70*(1-j/25)*math.sin(A+j*.36)) for j in range(21)]; b.kordon(egri(T, False), ic, 4.4*max(.7, s), min(1, a+.1), met=0, h=1.8)
    return p
def mizrak(b, X, y0, y1, col=(40, 24, 26), w=5, uc=KEMIK, tohum=1, eg=.05, flama=None):
    r = _r(14, tohum); p, q, f = skia.Path(), skia.Path(), []
    for x in X: d = r.normal(0, eg)*(y0-y1); t = y1+r.uniform(-40, 40); p.moveTo(x, y0); p.lineTo(x+d, t); a = math.atan2(t-y0, d); q.addPath(yaprak(x+d, t+4, a, 34, 6)); f.append((x+d, t))
    b.ip(p, col, w, 1., 2.6, .2); b.parca(q, uc, 'atlas', 8, 4, 3)
    if flama: [b.parca(egri([(x, t+10, 's'), (x+38, t+18+6*r.random()), (x+66, t+30, 's'), (x+34, t+38), (x, t+42, 's')]), flama[i % len(flama)], 'atlas', 7, 8, 4) for i, (x, t) in enumerate(f) if i % 4 == 0]
__all__ = [n for n in globals() if not n.startswith('__')]                                    # alt çizgili adlar da geçsin
