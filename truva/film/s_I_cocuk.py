"""En küçük çocuk: I ve J'nin tek ortak kişisi. Baş (yüzü oynar), gövde, iki kol, başına büyük gelen çelenk.
  cocuk(K, kam, t, x, y, sc=1, ...)   x,y: ayağının bastığı yer (dünya birimi).  Kollar: kolu=(ad, omuz açısı, dirsek bükümü, sc) ya da None.
  yuz ayarı: bakis (bx,by), kirp 0..1, agiz 0..1, gul 0..1 (gülen göz ve ağız), kas -1 (kaygı) .. 1 (sevinç)
  tac: None | 0..1 (0 tepede, .5 kaşta, 1 göz üstünde), tac_rot: yana yatması. Döner: sözlük (baş mili, el uçları: dünya)"""
import math, functools, numpy as np, cv2
from motor import *
import motor, oyun as O, kass_yuz as KY, kass_oyna as KO
YK = dict(yakin=(-5.0, -156.4, 14.4, .03), uzak=(12.4, -155.2, 11.6, .10), burun=(6.6, -147.4), agiz=(4.0, -141.2))      # baş birimi (ayak 0,0)
KY.Y['sc'] = dict(b=['sc_yuz'], u=((-5.0, -156.4), (12.4, -155.2), (6.6, -147.4), (4.0, -141.2)), bak=(.1, .1))
_R = KY.R
def _goz(f, x, y, en, rot, bx, by, acik, gul, kas, uzak=False):
    c, n = math.cos(rot), math.sin(rot); T = lambda P: np.stack([x+en*(P[:, 0]*c-P[:, 1]*n), y+en*(P[:, 0]*n+P[:, 1]*c)], 1); A = lambda *q: T(np.array(q, np.float64)); u = np.linspace(-.5, .5, 25); cs = np.cos(u*np.pi); h = max(0., acik)
    f.elips(*A((0., -.06))[0], en*.66, en*.50, KY.GOLGE, .34, en*.14, rot); f.elips(*A((0., .36))[0], en*.42, en*.10, KY.GOLGE, .26, en*.09, rot)
    kap = 1-min(1., h/.16)      # kapanınca: 0 uykulu aşağı yay, gul 1: yukarı yay (gülen göz)
    ust = np.stack([u, -h*.44*cs**.62*(1+.10*u)+.05], 1); alt = np.stack([u, h*.30*cs**.80*(1-.42*gul)+.05-.10*gul*h*cs], 1)
    if h > .14:
        P = T(np.vstack([ust, alt[::-1]])); f.dolu(P, (.945, .935, .94), 1., .010*en); q = (P-(f.x0, f.y0))*f.k; m = np.zeros((f.h, f.w), np.uint8); cv2.fillPoly(m, [np.round(q*16).astype(np.int32)], 255, cv2.LINE_AA, 4); m = m.astype(f32)/255
        r = en*.232; i = A((bx*.20*(.85 if uzak else 1.), by*.10-.03*h+.02))[0]; f.elips(*i, r, r, _R(.235, .175, .165), 1., .012*en, 0, m); f.elips(i[0]+r*.05, i[1]+r*.36, r*.68, r*.46, _R(.46, .37, .34), .85, .05*en, 0, m); f.elips(*i, r*.56, r*.56, KY.SIYAH*.6, 1., .012*en, 0, m); f.elips(i[0]-r*.36, i[1]-r*.42, r*.27, r*.25, _R(.97, .96, .96), .96, .012*en, 0, m); f.elips(i[0]+r*.34, i[1]+r*.40, r*.12, r*.11, _R(.9, .88, .88), .7, .015*en, 0, m); f.cizgi(T(ust+(0, .06)), [en*.05, en*.13, en*.05], KY.KOYU, .50, .035*en, maske=m)
        f.cizgi(T(alt), [en*.024, en*.034, en*.03], KY.SIYAH, .62, .010*en, (.2, .3)); f.cizgi(T(np.vstack([[[-.56, .10]], ust, [[.57, .08]]])), [en*.05, en*.085, en*.095, en*.085, en*.05], KY.SIYAH, .97, .008*en, (.3, .3)); [f.cizgi(A((s*.44, -.10*h+.02), (s*.62, -.20*h-.05)), en*.045, KY.SIYAH, .85, .008*en, (.8, .1)) for s in (-1, 1)]
    else:
        y_ = (.05+.13*cs)*(1-gul)+(.10-.24*cs)*gul; f.cizgi(T(np.stack([u*1.06, y_], 1)), [en*.05, en*.10, en*.10, en*.05], KY.SIYAH, .97, .008*en, (.3, .3)); [f.cizgi(A((s*.42, .04+.06*gul), (s*.60, .11*(1-gul)+.12*gul)), en*.045, KY.SIYAH, .8, .008*en, (.8, .1)) for s in (-1, 1)]
    if h > .5: f.cizgi(A((-.40, -.34*h-.06), (-.02, -.50*h-.06), (.42, -.32*h-.06)), en*.034, KY.SIYAH, .55, .008*en)
    s_ = 1 if not uzak else -1; ic, di = (.50, -.50) if not uzak else (-.50, .50); yk = -.80-.13*max(0, kas); e = -.16*min(0, kas); f.cizgi(A((di, yk+.10+e*.6), (0, yk-.05), (ic, yk+.10-e*1.7)), [en*.035, en*.082, en*.075, en*.03], _R(.13, .16, .22), .86, .012*en, (.2, .2))
def yuz(f, kat='hepsi', bakis=None, kirp=0., agiz=0., gul=0., kas=0.):
    """kat 'taban': yanak, burun; 'oyun': gözler, ağız"""
    k = 9.4; bx, by = bakis or (.1, .1); (x1, y1, e1, r1), (x2, y2, e2, r2), (bu, bv), (ax, ay) = YK['yakin'], YK['uzak'], YK['burun'], YK['agiz']; G, SI = KY.GOLGE, KY.SIYAH
    if kat in ('hepsi', 'taban'):
        for x, y, r in ((-9.4, -145.6, 5.8), (16.6, -145.4, 4.6)): f.elips(x, y, r*1.15, r*.86, KY.PEMBE, .58, r*.50); f.elips(x, y-.6, r*.6, r*.45, KY.PEMBE, .34, r*.3)
        f.elips(-1, -170, 12, 5.4, KY.ISIK, .55, 3.); f.elips(4.6, -137.8, 4.2, 1.7, KY.ISIK, .7, 1.1); f.elips(4.4, -138.9+.2, 3.4, .7, G, .30, .7); f.cizgi([(bu+1.2, bv-9), (bu+2.2, bv-4.4), (bu+3.0, bv-1.4)], 2.6, G, .34, 1.1, (.4, .4)); f.elips(bu-.4, bv-2.0, 1.7, 1.5, KY.ISIK, .85, .7)
        f.cizgi([(bu+2.2, bv-5.4), (bu+3.6, bv-2.0), (bu+2.9, bv+.2), (bu+.9, bv+.9)], [.30, .62, .72, .42], SI, .90, .08, (.15, .3)); f.cizgi([(bu-2.8, bv-1.2), (bu-3.1, bv+.2), (bu-1.7, bv+.7)], .46, SI, .72, .08); f.elips(bu-.2, bv+2.4, 1.4, .8, G, .4, .5)
    if kat in ('hepsi', 'oyun'):
        L = lambda *P: np.array([(ax+u*k*.92, ay+v*k*.92+.05*u*k) for u, v in P]); g = gul
        if agiz > .05:
            h_ = .10+.66*agiz; w_ = .30+.13*g-.05*agiz*(1-g); d = -.10*g; DU = KY.DUDAK
            f.dolu(egri_(L((-w_-.07, .02+d), (-w_*.45, -.13), (0, -.09), (w_*.45, -.13), (w_+.07, .03+d), (w_*.86, .10+h_*.66), (0, .14+h_*1.12), (-w_*.86, .10+h_*.62), (-w_-.07, .02+d))), DU, .80, k*.02)
            f.dolu(egri_(L((-w_, .02+d), (-w_*.4, -.03), (0, .0), (w_*.4, -.03), (w_, .03+d), (w_*.74, .06+h_*.62), (0, .06+h_), (-w_*.74, .06+h_*.58), (-w_, .02+d))), _R(.095, .06, .13), .97, k*.010)
            f.dolu(egri_(L((-w_*.62, .015+d*.4), (0, .02), (w_*.62, .02+d*.4), (w_*.5, .09+.04*agiz), (0, .11+.04*agiz), (-w_*.5, .09+.04*agiz))), _R(.90, .89, .91), .92*min(1, agiz*2.4), k*.012)
            if agiz > .25: f.dolu(egri_(L((-w_*.5, .05+h_*.86), (0, .04+h_*.58), (w_*.5, .05+h_*.84), (w_*.2, .05+h_*.96), (-w_*.2, .05+h_*.96))), _R(.42, .36, .72), .85, k*.03)
            f.cizgi(L((-w_-.09, .02+d), (-w_*.45, -.10), (0, -.05), (w_*.45, -.10), (w_+.09, .03+d)), [k*.035, k*.055, k*.05, k*.05, k*.035], SI, .92, k*.006, (.35, .35)); f.cizgi(L((-.16, .20+h_*1.10), (.02, .23+h_*1.13), (.18, .20+h_*1.10)), k*.035, SI, .45, k*.01)
        else:
            w_ = .27+.14*g; d = -.13*g+.05*max(0, -kas); f.dolu(egri_(L((-w_, .01+d), (-.10, -.11), (.0, -.07), (.10, -.11), (w_, .02+d), (.10, .15), (-.10, .15), (-w_, .01+d))), KY.DUDAK, .62, k*.025); f.cizgi(L((-w_-.05, .01+d), (-.12, .03), (0, .055+.04*g), (.12, .03), (w_+.05, .02+d)), [k*.035, k*.058, k*.055, k*.055, k*.035], SI, .95, k*.006, (.35, .35)); f.cizgi(L((-.10, .24), (.10, .24)), k*.032, SI, .40, k*.01)
        if g > .3: [f.cizgi(L((s*(w_+.13), -.16), (s*(w_+.19), .02), (s*(w_+.13), .16)), k*.034, SI, .55*(g-.3)/.7, k*.01) for s in (-1, 1)]
        ac = 1-kirp
        for i, (x, y, e, r_) in enumerate(((x1, y1, e1, r1), (x2, y2, e2, r2))): _goz(f, x, y, e, r_, bx, by, ac*(1-.22*gul), gul, kas, i == 1)
def egri_(P): return KY.egri(P, 10)
_eski = KY.yuz_ciz
def _yuz_ciz(f, k, kat='hepsi', bakis=None, kirp=0., agiz=None, kas=None): return yuz(f, kat, bakis, kirp, agiz or 0., 0., 0.) if k == 'sc' else _eski(f, k, kat, bakis, kirp, agiz, kas)
KY.yuz_ciz = _yuz_ciz; KY.goz_yeri = (lambda e: lambda k: [YK['yakin'], YK['uzak']] if k == 'sc' else e(k))(KY.goz_yeri)
