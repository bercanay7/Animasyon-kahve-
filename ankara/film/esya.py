"""Pilotun ve filmin eşyaları: tepe, mızrak, taht, sur, kitap, kalem, davul, tas, hokka; ayakta insan kısa yolu."""
import numpy as np, skia, os
from functools import lru_cache
from kalem import *; from cizim import *
YAZI = os.path.join(os.path.dirname(os.path.abspath(__file__)), 'fonts')
def ara(a, b, u): return np.asarray(a, float)*(1-u)+np.asarray(b, float)*u
def insan(L, x, y, s=1., ayna=False, a=0., renk='kir', yog=.85, tip='kavuk', kulah='kizil', kusak='kir', agiz=0., kas=0., goz=(.5, 0), sakal=1., yas=.5, sakal_renk=None, on=((106, 108), (150, 150)), arka=((-112, 100), (-78, 168)), parmak=0., parmak2=0., bas_a=-.04, bas_x=0., bas_y=0., salla=0., yuru=0., etek=112, ten='ten', basr='ak', elde=None, davul=0., kisa=1., kavuk_y=0.):
    """(x, y) yerdeki nokta. on/arka: (dirsek, el) yakın ve uzak kol, boyundan ölçülür. elde(L, D, s, el): yakın elde duran şey, kolun altına çizilir."""
    b = 250*kisa; D0 = lambda P: don(don(P, o=(0, b), a=a), s=s, x=x, y=y-8*s, ayna=ayna); D = D0; ad = 26*np.sin(yuru)
    L.golge(x, y-2*s, 118*s, .34); ayak(L, D, s, -42+ad, b+2-max(0, 10*np.cos(yuru))*(yuru != 0)); ayak(L, D, s, 38-ad, b+6-max(0, -10*np.cos(yuru))*(yuru != 0))
    if arka: kol(L, D, s, (-40, 40), arka[0], arka[1], renk, yog, en=(32, 34, 26), parmak=parmak2, arka=True)
    kaftan(L, D, s, renk, yog, salla=salla, kusak=kusak, yuru=yuru*2, etek=etek, boy=b)
    B = lambda P: D(don(P, x=6+bas_x, y=-52+bas_y, a=bas_a)); bas(L, B, s, tip=tip, ten=ten, agiz=agiz, goz=goz, kas=kas, sakal=sakal, renk=basr, sakal_renk=sakal_renk, yas=yas, kulah=kulah)
    if davul: davul_(L, D, s, 30, 128, 62, davul)
    if elde: elde(L, D, s, on[1])
    if on: kol(L, D, s, (30, 42), on[0], on[1], renk, yog, en=(32, 36, 27), parmak=parmak)
    return D
def davul_(L, D, s, x, y, r, vur=1.):
    """İki yüzü deri, ortası ahşap davul; önden dörtte üç."""
    B = lambda P, q, **k: L.bicim(D(P), q, gen=k.pop('gen', 12)*s, kont=k.pop('kont', 3.2)*s, **k); g = r*.62; B(np.vstack([elips(x-g, y, r*.42, r, n=36)[9:28], elips(x+g*.6, y, r*.42, r, n=36)[np.r_[27:36, 0:10]]]), 'odun', yog=1.1, kenar=.8, kat=[(D(egri([(x-g*.6+i*g*.4, y-r*.95), (x-g*.75+i*g*.4, y), (x-g*.6+i*g*.4, y+r*.95)])), .5) for i in range(3)], katg=9*s)
    for i in range(6): q = i/5*2-1; L.cizgi(D([(x-g-r*.1, y+q*r*.9), (x+g*.55, y+(q*.8+.14*(-1)**i)*r)]), 3*s, guc=.85, uc=(.6, .6))
    B(elips(x+g*.6, y, r*.42, r), 'ak', yog=1.2, kenar=.6, gen=14, kont=3.6); L.cizgi(D(elips(x+g*.6, y, r*.33, r*.84)), 2*s, guc=.6)
def mizrak(L, P0, a, boy, u=1., en=9., tuy=True):
    """P0 yerdeki uç, a eğim (dikeyden), u 0..1 yukarıdan inişi."""
    d = np.array([np.sin(a), -np.cos(a)]); P0 = np.array(P0, float)+d*(1-u)**2*900; Q = P0+d*boy; L.cizgi(np.array([P0+(Q-P0)*q for q in np.linspace(0, 1, 6)]), en, uc=(.7, .9), oyna=.15, tohum=int(P0[0]))
    n = np.array([-d[1], d[0]]); L.bicim(egri([Q-n*en*.5, Q+d*boy*.05-n*en*1.5, Q+d*boy*.19, Q+d*boy*.05+n*en*1.5, Q+n*en*.5], True, 5), 'boz', yog=1.2, kenar=.8, gen=6, kont=2.8)
    if tuy: [L.cizgi(egri([Q-d*boy*.02, Q-d*boy*.06+n*(8+i*5)+np.array([0, 8]), Q-d*boy*.11+n*(6+i*7)+np.array([0, 20+i*4])]), 4.5, uc=(.7, .03)) for i in range(4)]
def taht(L, x, y, s=1., renk='odun'):
    """Boş taht; (x, y) yerdeki orta. Kısa ayak, yüksek yuvarlak arkalık, minder."""
    D = lambda P: don(P, s=s, x=x, y=y); B = lambda P, r, **k: L.bicim(D(P), r, gen=k.pop('gen', 14)*s, kont=k.pop('kont', 3.6)*s, **k); K = lambda P, e, **k: L.cizgi(D(P), e*s, **k)
    L.golge(x, y, 150*s, .4)
    for sx in (-1, 1): B(egri([(sx*96, -70), (sx*104, -30), (sx*98, 0), (sx*80, 0), (sx*78, -34), (sx*72, -70)], True, 6), renk, yog=1.25, kenar=.7)
    ar = np.vstack([[(-104, -96)], egri([(-104, -96), (-112, -190), (-96, -262), (-58, -300), (-22, -312), (0, -338), (22, -312), (58, -300), (96, -262), (112, -190), (104, -96)], n=7)]); B(ar, renk, kenar=.85, gen=26); ic = egri([(-78, -104), (-84, -190), (-68, -244), (0, -276), (68, -244), (84, -190), (78, -104)], n=7); B(ic, 'kir', yog=1., kenar=.9, gen=22, kont=3)
    for i in range(3): a = 14-i*4.5; K(egri([(-58+i*19, -112), (-62+i*20, -188), (-46+i*15, -226), (0, -252+i*16), (46-i*15, -226), (62-i*20, -188), (58-i*19, -112)]), 2.6, guc=.7)
    L.yaldiz(D(elips(0, -296, 13, 13))); K(elips(0, -296, 13, 13), 2.6)
    B(egri([(-122, -104), (0, -112), (122, -104), (126, -70), (0, -62), (-126, -70)], True, 7), renk, yog=1.1, kenar=.8, kat=[(D(egri([(-110, -86), (0, -90), (110, -86)])), .7)], katg=8*s); B(egri([(-98, -112), (-104, -134), (0, -146), (104, -134), (98, -112), (0, -104)], True, 7), 'boz', yog=.8, kenar=.8, kat=[(D(egri([(-60+i*40, -142), (-54+i*40, -126), (-62+i*40, -110)])), .6) for i in range(4)], katg=9*s)
    for sx in (-1, 1): B(egri([(sx*108, -100), (sx*120, -150), (sx*138, -166), (sx*140, -140), (sx*128, -100)], True, 6), renk, yog=1.15, kenar=.7)
def sur_cizgi(bx=960, kap=118, kh=300, ust=330, alt=1100, gen=1500, diz=46):
    """Surun tek parça dış çizgisi: iki kapı kulesi, mazgallar, ortada yuvarlak kemerli açıklık."""
    P = [(bx-gen, alt), (bx-gen, ust+120)]; x = bx-gen
    def maz(x0, x1, y, w=diz):
        n = max(1, int(round((x1-x0)/(2*w)))); w = (x1-x0)/(2*n); o = []
        for i in range(n): o += [(x0+2*i*w, y), (x0+2*i*w, y-34), (x0+(2*i+1)*w, y-34), (x0+(2*i+1)*w, y)]
        return o+[(x1, y)]
    P += maz(bx-gen, bx-350, ust+120); P += maz(bx-350, bx-160, ust); P += [(bx-160, ust+90)]+maz(bx-160, bx+160, ust+90); P += maz(bx+160, bx+350, ust); P += [(bx+350, ust+120)]+maz(bx+350, bx+gen, ust+120)+[(bx+gen, ust+120), (bx+gen, alt), (bx+kap, alt), (bx+kap, alt-kh+kap-60)]
    th = np.linspace(0, np.pi, 26); P += [(bx+kap*np.cos(a), alt-kh+kap-60-kap*np.sin(a)) for a in th]; P += [(bx-kap, alt)]; return np.array(P, float)
def sik(P, d=18):
    """köşeleri koruyarak nokta sıklaştır"""
    o = []
    for a, b in zip(P, np.roll(P, -1, 0)): n = max(1, int(np.hypot(*(b-a))/d)); o.append(a+(b-a)*np.linspace(0, 1, n, endpoint=False)[:, None])
    return np.vstack(o)
def sur(L, u=1., kapi=0., **k):
    bx, kap, kh, ust, alt, gen = 960, 118, 300, 330, 1100, 1500; P = sik(sur_cizgi(bx, kap, kh, ust, alt, gen)); r = L.bicim(P, 'boz', yog=.75, kenar=.8, gen=46, kont=5, doku=.16)
    rr = np.random.default_rng(6)
    for y in range(ust+110, alt, 58):                                     # taş ve tuğla sıraları
        for x0, x1 in ((bx-gen, bx-kap-26), (bx+kap+26, bx+gen)):
            if y > ust+150 or True: L.cizgi([(x0+(x1-x0)*q, y+3*np.sin(q*31+y)) for q in np.linspace(0, 1, 26)], 3.2 if (y//58) % 3 else 9, guc=.42 if (y//58) % 3 else .30, uc=(1, 1), kes=r)
        if y > ust+120:
            for x in np.arange(bx-gen+(y//58 % 2)*44, bx+gen, 88): abs(x-bx) > kap+30 and L.cizgi([(x+rr.normal()*5, y+4), (x+rr.normal()*5, y+54)], 2.6, guc=.42, kes=r)
    for sx in (-1, 1):
        L.cizgi([(bx+sx*350, ust+4), (bx+sx*352, ust+400), (bx+sx*350, alt)], 7, guc=.8, uc=(.8, .8)); L.cizgi([(bx+sx*160, ust+90), (bx+sx*162, ust+400), (bx+sx*160, alt)], 6, guc=.8, uc=(.8, .8))
        for yy in (ust+110, ust+290): L.bicim(egri([(bx+sx*255-13, yy+44), (bx+sx*255-13, yy+8), (bx+sx*255, yy-8), (bx+sx*255+13, yy+8), (bx+sx*255+13, yy+44)], True, 5), 'koyu', yog=2, kenar=.5, gen=8, kont=3)
    th = np.linspace(-.1, np.pi+.1, 40); cy = alt-kh+kap-60; L.cizgi(np.c_[bx+(kap+30)*np.cos(th), cy-(kap+30)*np.sin(th)], 6, guc=.85, uc=(.6, .6)); [L.cizgi([(bx+(kap+4)*np.cos(a), cy-(kap+4)*np.sin(a)), (bx+(kap+30)*np.cos(a), cy-(kap+30)*np.sin(a))], 3.4, guc=.7) for a in np.linspace(0, np.pi, 13)]
def kapi(L, u, bx=960, kap=118, kh=300, alt=1100):
    """Ahşap kanatlar; u=0 kapalı, 1 açık (menteşede daralır)."""
    cy = alt-kh+kap-60; w = max(.10, np.cos(u*np.pi*.47))
    for sx in (-1, 1):
        th = np.linspace(0, np.pi/2, 14); P = np.vstack([[(kap, alt-cy+cy)], np.c_[kap*np.cos(th), cy-kap*np.sin(th)], [(0, alt)]]); X = lambda P: np.c_[bx+sx*(kap-(kap-np.asarray(P, float)[:, 0])*w), np.asarray(P, float)[:, 1]]
        L.bicim(sik(X(P)), 'odun', yog=1.25+u*.5, kenar=.8, gen=20, kont=4); [L.cizgi(X([(kap*q, cy-kap*np.sqrt(1-q*q)+6), (kap*q, alt)]), 3.4, guc=.8, uc=(.8, .8)) for q in (.25, .5, .75)]
        for yy in (cy+30, cy+110): L.cizgi(X([(4, yy), (kap, yy)]), 8, guc=.8, uc=(.9, .9)); [L.bicim(elips(*X([(kap*q, yy)])[0], 5*w+1, 5), 'sari', yog=.8, kenar=.6, gen=3, kont=2) for q in (.12, .37, .62, .87)]
def satir(L, x0, x1, y, u=1., tohum=0, h=15, en=5.5, guc=.9):
    """Okunmayan, yalnız yazı izlenimi veren mürekkep satırı (sağdan sola)."""
    r = np.random.default_rng(tohum); x = x1; son = x1-(x1-x0)*u
    while x > max(x0+20, son):
        w = r.uniform(26, 74); w = min(w, x-x0-4); n = int(w/11)+2; X = np.linspace(x, x-w, n); Y = y+r.uniform(-h*.45, h*.45, n)*np.r_[.3, np.ones(n-2), .2]; Y[-1] = y+r.uniform(0, h*.7); L.cizgi(egri(np.c_[X, Y], n=4), en, guc=guc, uc=(.4, .25), tohum=int(x)); 
        if r.random() < .55: L.cizgi(elips(x-w*r.uniform(.2, .8), y+h*r.choice([-1.25, 1.35]), 1.6, 1.6, n=8), 3.6, guc=guc)
        if r.random() < .3: q = x-w*r.uniform(.2, .9); L.cizgi([(q, y-h*1.5), (q+3, y+h*.2)], en*.9, guc=guc)
        x -= w+r.uniform(9, 19)
def kamis(L, uc, a=-.9, boy=430, en=13):
    """Kamış kalem: uc yazan nokta, a yönü."""
    d = np.array([np.cos(a), np.sin(a)]); n = np.array([-d[1], d[0]]); u = np.array(uc, float); L.bicim(sik(np.array([u, u+d*46+n*en*.8, u+d*70+n*en, u+d*boy+n*en, u+d*boy-n*en, u+d*70-n*en, u+d*40-n*en*.35]), 22), 'odun', yog=.95, kenar=.8, gen=12, kont=3.6); L.bicim(np.array([u, u+d*46+n*en*.8, u+d*40-n*en*.35]), 'koyu', yog=2, kenar=.4, gen=5, kont=2.4)
    for q in (.42, .78): c = u+d*boy*q; L.cizgi(egri([c-n*en, c+d*5, c+n*en]), 4, guc=.8); L.cizgi(egri([c-n*en+d*7, c+d*12, c+n*en+d*7]), 2.4, guc=.7)
def el(L, x, y, s=1., a=0., renk='kir', ayna=False, kalem=True):
    """Kalem tutan el, bileği ve yeniyle; (x, y) kalemin ucu."""
    D = lambda P: don(P, s=s, x=x, y=y, a=a, ayna=ayna); B = lambda P, r, **k: L.bicim(D(P), r, gen=k.pop('gen', 14)*s, kont=k.pop('kont', 3.4)*s, **k); K = lambda P, e, **k: L.cizgi(D(P), e*s, **k)
    B(egri([(250, 96), (330, 90), (520, 170), (640, 320), (470, 420), (340, 300), (236, 190)], True, 8), renk, yog=.9, kenar=.85, gen=30, kont=4, kat=[(D(egri([(270+i*46, 110+i*20), (286+i*44, 180+i*26), (260+i*46, 220+i*40)])), .8) for i in range(5)], katg=16*s)
    B(egri([(92, -6), (150, -34), (216, 0), (274, 84), (262, 176), (196, 180), (130, 130), (92, 74)], True, 8), 'ten', kenar=.6, gen=24, kat=[(D(egri([(120, 60), (170, 90), (220, 150)])), .5)], katg=12*s)
    for i in range(3): B(egri([(92+i*14, 60+i*24), (58+i*16, 50+i*26), (44+i*20, 66+i*24), (62+i*18, 84+i*22), (118+i*14, 96+i*20)], True, 7), 'ten', yog=1.05, kenar=.6, gen=10, kont=3)
    if kalem: kamis(L, D([(0, 0)])[0], a=-.72+a if not ayna else np.pi+.72+a, boy=390*s, en=12*s)
    B(egri([(146, -28), (96, -22), (52, 4), (30, 22), (40, 38), (66, 30), (112, 22), (160, 30)], True, 8), 'ten', kenar=.55, gen=12); K(egri([(34, 24), (42, 22), (46, 30)]), 2.2); B(egri([(120, 60), (84, 66), (48, 46), (44, 32), (62, 30), (110, 38)], True, 7), 'ten', kenar=.55, gen=10)
    B(egri([(236, 84), (262, 70), (300, 92), (292, 196), (252, 214), (222, 188)], True, 7), 'ak', kenar=.6, gen=12)
def hokka(L, x, y, s=1.):
    D = lambda P: don(P, s=s, x=x, y=y); B = lambda P, r, **k: L.bicim(D(P), r, gen=k.pop('gen', 16)*s, kont=k.pop('kont', 3.6)*s, **k); L.golge(x, y+2, 92*s, .4)
    B(egri([(-46, -112), (-58, -84), (-84, -46), (-72, -6), (0, 6), (72, -6), (84, -46), (58, -84), (46, -112), (0, -106)], True, 7), 'boz', yog=1., kenar=.95, gen=24, kat=[(D(egri([(-74, -40), (0, -26), (74, -40)])), .6)], katg=10*s); L.yaldiz(D(egri([(-58, -88), (0, -76), (58, -88), (62, -76), (0, -63), (-62, -76)], True, 6))); L.cizgi(D(egri([(-62, -76), (0, -63), (62, -76)])), 2.6*s); B(elips(0, -112, 47, 14), 'boz', yog=1.1, kenar=.6, gen=8); B(elips(0, -110, 36, 9), 'koyu', yog=3, kenar=.5, gen=6, kont=2.4)
def tas(L, x, y, s=1., halka=(), a=0.):
    """İçinde su olan bakır tas; halka: [0..1] yarıçaplar."""
    D = lambda P: don(P, s=s, x=x, y=y, a=a); B = lambda P, r, **k: L.bicim(D(P), r, gen=k.pop('gen', 24)*s, kont=k.pop('kont', 4.4)*s, **k)
    B(egri([(-250, -20), (-226, 70), (-140, 140), (0, 162), (140, 140), (226, 70), (250, -20), (0, 40)], True, 9), 'odun', yog=1.1, kenar=.95, gen=46, kat=[(D(egri([(-210, 60), (0, 118), (210, 60)])), .6), (D(egri([(-160, 104), (0, 146), (160, 104)])), .6)], katg=14*s); B(elips(0, -20, 252, 78, n=60), 'odun', yog=.9, kenar=.7, gen=16); w = elips(0, -14, 222, 62, n=60); r = B(w, 'ak', yog=1.6, kenar=.55, gen=30, kont=3.4)
    for q in halka:
        if 0 < q < 1.05: L.cizgi(D(elips(0, -14, 222*q, 62*q, n=60)), 6.5*s*(1.15-q*.6), guc=.85*min(1, (1.08-q)*2.5), uc=(1, 1), kes=r); L.cizgi(D(elips(0, -10, 222*q*.93, 62*q*.93, n=60)), 2.6*s, guc=.4*min(1, (1.08-q)*2.5), uc=(1, 1), kes=r)
def minik_fil(L, x, y, s, u=1., tohum=0):
    """Defterdeki tek çizgilik fil; u çizilme payı."""
    K = [egri([(-44, 30), (-46, -4), (-30, -28), (4, -32), (26, -20)]), egri([(26, -20), (44, -30), (58, -14), (58, 8), (66, 30), (78, 26)]), egri([(58, 8), (46, 14), (34, 8), (32, 30), (18, 30), (16, 12), (-18, 14), (-20, 30), (-34, 30)]), egri([(28, -14), (20, 2), (34, 6), (36, -8)]), egri([(-46, -4), (-54, 4), (-52, 14)]), elips(48, -10, 1.6, 1.6, n=8)]
    for i, k in enumerate(K):
        v = np.clip(u*len(K)-i, 0, 1)
        if v > 0: L.cizgi(don(k[:max(2, int(len(k)*v))], s=s, x=x, y=y), 5.2*s, uc=(.5, .35), tohum=tohum+i)
@lru_cache(8)
def _harf(metin, boy, font):
    F = [skia.Font(skia.Typeface.MakeFromFile(os.path.join(YAZI, f'{font}{i}.ttf')), boy) for i in (0, 1)]; x = 0.; out = []
    for h in metin:
        f = F[0] if F[0].unicharToGlyph(ord(h)) else F[1]; g = f.unicharToGlyph(ord(h)); p = f.getPath(g); C = []
        if p is not None and not p.isEmpty():
            m = skia.PathMeasure(p, True, 1)
            while True:
                l = m.getLength()
                if l > 0: C.append(np.array([[q.fX, q.fY] for q in (m.getPosTan(v)[0] for v in np.linspace(0, l*.9999, max(14, int(l/6))))])+[x, 0])
                if not m.nextContour(): break
        out.append(C); x += f.getWidths([g])[0]
    return out, x
def yazi(L, metin, x, y, boy, font, renk='koyu', yog=2., u=1., orta=True, kont=0, kenar=.5):
    """Harfler ıslak mürekkeple; u soldan sağa yazılış."""
    H_, w = _harf(metin, boy, font); x0 = x-w/2 if orta else x
    for i, C in enumerate(H_):
        if not C: continue
        v = np.clip(u*len(H_)*1.15-i, 0, 1)
        if v <= 0: continue
        E = [L.e(c+[x0, y]) for c in C]; r = L.maske(E, 3, tek=True)
        if r is None: continue
        m, a, b = r; h, k = m.shape; sl = (slice(a, a+h), slice(b, b+k))
        if v < 1: xx = np.linspace(0, 1, k, dtype=np.float32)[None]+.10*L.g[sl]; m = m*np.clip((v*1.25-xx)/.12, 0, 1)
        bm = cv2.GaussianBlur(m, (0, 0), boy*.045*L.b); d = (RENK[renk] if isinstance(renk, str) else renk)*(yog*(1+.10*L.g[sl]))[..., None]+(kenar*np.clip((1-bm)*1.8, 0, 1))[..., None]*MUREKKEP; q = m[..., None]; L.T[sl] = L.T[sl]*(1-q)+np.exp(-d)*q; L.al[sl] = np.maximum(L.al[sl], m)
