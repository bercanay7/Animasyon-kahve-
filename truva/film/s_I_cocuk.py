"""En küçük çocuk: I ve J'nin tek ortak kişisi. Baş (yüzü oynar), gövde, iki kol, başına büyük gelen çelenk.
  cocuk(K, kam, t, x, y, sc=1, ...)   x,y: ayağının bastığı yer (dünya birimi).  Kollar: kolu=(ad, omuz açısı, dirsek bükümü, sc) ya da None.
  yuz ayarı: bakis (bx,by), kirp 0..1, agiz 0..1, gul 0..1 (gülen göz ve ağız), kas -1 (kaygı) .. 1 (sevinç)
  tac: None | 0..1 (0 tepede, .5 kaşta, 1 göz üstünde), tac_rot: yana yatması. Döner: sözlük (baş mili, el uçları: dünya)"""
import math, functools, numpy as np, cv2
from motor import *
import motor, oyun as O, kass_yuz as KY, kass_oyna as KO
YK = dict(yakin=(-5.2, -155.6, 12.6, .05), uzak=(11.8, -154.2, 10.4, .10), burun=(6.8, -146.6), agiz=(4.0, -140.6))      # baş birimi (ayak 0,0)
KY.Y['sc'] = dict(b=['sc_yuz'], u=((-5.2, -155.6), (11.8, -154.2), (6.8, -146.6), (4.0, -140.6)), bak=(.1, .1))
_R = KY.R
def _goz(f, x, y, en, rot, bx, by, acik, gul, kas, uzak=False):
    c, n = math.cos(rot), math.sin(rot); T = lambda P: np.stack([x+en*(P[:, 0]*c-P[:, 1]*n), y+en*(P[:, 0]*n+P[:, 1]*c)], 1); A = lambda *q: T(np.array(q, np.float64)); u = np.linspace(-.5, .5, 25); cs = np.cos(u*np.pi); h = max(0., acik)
    f.elips(*A((0., -.06))[0], en*.66, en*.50, KY.GOLGE, .34, en*.14, rot); f.elips(*A((0., .36))[0], en*.42, en*.10, KY.GOLGE, .26, en*.09, rot)
    kap = 1-min(1., h/.16)      # kapanınca: 0 uykulu aşağı yay, gul 1: yukarı yay (gülen göz)
    ust = np.stack([u, -h*.37*cs**.66*(1-.16*u*(-1 if uzak else 1))+.04+.05*u*(-1 if uzak else 1)], 1); alt = np.stack([u, h*.245*cs**.85*(1-.42*gul)+.04-.10*gul*h*cs+.05*u*(-1 if uzak else 1)], 1)
    if h > .14:
        P = T(np.vstack([ust, alt[::-1]])); f.dolu(P, (.945, .935, .94), 1., .010*en); q = (P-(f.x0, f.y0))*f.k; m = np.zeros((f.h, f.w), np.uint8); cv2.fillPoly(m, [np.round(q*16).astype(np.int32)], 255, cv2.LINE_AA, 4); m = m.astype(f32)/255
        r = en*.212; i = A((bx*.20*(.85 if uzak else 1.), by*.10-.03*h+.02))[0]; f.elips(*i, r, r, _R(.235, .175, .165), 1., .012*en, 0, m); f.elips(i[0]+r*.05, i[1]+r*.36, r*.68, r*.46, _R(.46, .37, .34), .85, .05*en, 0, m); f.elips(*i, r*.56, r*.56, KY.SIYAH*.6, 1., .012*en, 0, m); f.elips(i[0]-r*.36, i[1]-r*.42, r*.21, r*.19, _R(.95, .94, .94), .92, .012*en, 0, m); f.cizgi(T(ust+(0, .06)), [en*.05, en*.13, en*.05], KY.KOYU, .50, .035*en, maske=m)
        f.cizgi(T(alt), [en*.024, en*.034, en*.03], KY.SIYAH, .62, .010*en, (.2, .3)); f.cizgi(T(np.vstack([[[-.56, .10]], ust, [[.57, .08]]])), [en*.05, en*.085, en*.095, en*.085, en*.05], KY.SIYAH, .97, .008*en, (.3, .3))
    else:
        y_ = (.05+.13*cs)*(1-gul)+(.10-.24*cs)*gul; f.cizgi(T(np.stack([u*1.06, y_], 1)), [en*.05, en*.10, en*.10, en*.05], KY.SIYAH, .97, .008*en, (.3, .3))
    if h > .5: f.cizgi(A((-.40, -.34*h-.06), (-.02, -.50*h-.06), (.42, -.32*h-.06)), en*.034, KY.SIYAH, .55, .008*en)
    s_ = 1 if not uzak else -1; ic, di = (.50, -.50) if not uzak else (-.50, .50); yk = -.80-.13*max(0, kas); e = -.16*min(0, kas); f.cizgi(A((di, yk+.10+e*.6), (0, yk-.05), (ic, yk+.10-e*1.7)), [en*.035, en*.082, en*.075, en*.03], _R(.13, .16, .22), .86, .012*en, (.2, .2))
def yuz(f, kat='hepsi', bakis=None, kirp=0., agiz=0., gul=0., kas=0.):
    """kat 'taban': yanak, burun; 'oyun': gözler, ağız"""
    k = 10.4; bx, by = bakis or (.1, .1); (x1, y1, e1, r1), (x2, y2, e2, r2), (bu, bv), (ax, ay) = YK['yakin'], YK['uzak'], YK['burun'], YK['agiz']; G, SI = KY.GOLGE, KY.SIYAH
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
# ---------------------------------------------------------------- yüzü boyanmış baş (kass_oyna._yuzlu'nun çocuk için olanı)
@functools.lru_cache(160)
def _bas(i, bx, by, kp, ag, gu, ks):
    p = parca('sI_c_bas'); k, R, E = p.d[i]; x0, y0, T = KO._taban('sI_c_bas'); kt, C, M = T[min(i, len(T)-1)]; ox, oy = int(round((x0-p.x0)*k)), int(round((y0-p.y0)*k)); h, w = min(M.shape[0], R.shape[0]-oy), min(M.shape[1], R.shape[1]-ox)
    if i >= len(T) or h < 4 or w < 4: return p
    F = C[:h, :w].copy(); yuz(KY.Firca(F, p.x0+ox/k, p.y0+oy/k, k), 'oyun', (bx, by), kp, ag, gu, ks); m = M[:h, :w, None]; R, E = R.copy(), E.copy(); sl = (slice(oy, oy+h), slice(ox, ox+w)); r = R[sl].astype(f32); r[..., :3] = r[..., :3]*(1-m)+np.clip(F, 0, 1)*255*m*(r[..., 3:]/255); R[sl] = (r+.5).astype(np.uint8); return KO.Gec(p, (k, R, E))
def bas_parca(olcek, bakis=(.1, .1), kirp=0., agiz=0., gul=0., kas=0.):
    p = parca('sI_c_bas'); i = 0
    for j, d in enumerate(p.d):
        if d[0] >= olcek*.98: i = j
    q = lambda v, n: round(float(v)*n)/n; return _bas(i, q(kis(bakis[0], -1.3, 1.3), 20), q(kis(bakis[1], -1.3, 1.3), 20), q(kis(kirp), 12), q(kis(agiz), 20), q(kis(gul), 10), q(kis(kas, -1, 1), 10))
OMUZ = dict(sol=(-15.5, -122.5), sag=(15.5, -122)); BAS_MIL = (1., -130.); KOL_P = np.array([(0, 0), (14, 0), (27, 0), (33, 0), (45, 0), (57, 0), (72, 0)], float)
def kol_q(bukum, uza=1.):
    """dirsekten (30) bükülmüş kolun iğneleri; bukum radyan"""
    Q = []
    for x, y in KOL_P:
        x = x*uza
        if x <= 30*uza: Q.append((x, 0.))
        else: d = x-30*uza; Q.append((30*uza+d*math.cos(bukum), d*math.sin(bukum)))
    return np.array(Q)
def kol_ucu(omuz, aci, bukum, sc=1., s_=1, uz=66.): X, Y = omuz; dx, dy = 30*math.cos(aci)+(uz-30)*math.cos(aci+bukum), 30*math.sin(aci)+(uz-30)*math.sin(aci+bukum); return X+dx*sc*s_, Y+dy*sc
def ters(omuz, hedef, sc=1., s_=1, yon=1, uz=66.):
    """el hedefe değsin: (omuz açısı, dirsek bükümü). yon: dirseğin kırıldığı yan"""
    dx, dy = (hedef[0]-omuz[0])/sc*s_, (hedef[1]-omuz[1])/sc; a, b = 30., uz-30; d = kis(math.hypot(dx, dy), abs(a-b)+.5, a+b-.2); q = math.acos(kis((d*d-a*a-b*b)/(2*a*b), -1, 1))*yon; return math.atan2(dy, dx)-math.atan2(b*math.sin(q), a+b*math.cos(q)), q
def kol_koy(K, kam, tur, omuz, aci, bukum, sc=1., rot=0., ayna=False, golge=.3, a=1., ton=None, uza=1., yenler=True):
    s_ = -1 if ayna else 1; return koy(K, 'sI_c_kol_'+tur, omuz[0], omuz[1], kam, sc=sc, rot=s_*aci+rot, ayna=ayna, kukla=(KOL_P, kol_q(bukum, uza)), golge=golge, gx=2, gy=4, gb=4, a=a, ton=ton)
TAC_Y = (-186., -153.)      # çelengin baş üstündeki en yüksek ve en alçak yeri
def cocuk(K, kam, t, x, y, sc=1., rot=0., ayna=False, egil=0., bas=0., bas_rot=0., bakis=(.1, .1), kirp=None, agiz=0., gul=0., kas=0., tac=None, tac_rot=0., sol=None, sag=None, sol_ard=False, sag_ard=False, govde='sI_c_govde', nefes=1., ziplama=0., yuk=0., golge=.35, ton=None, bul=0., a=1., bas_don=None, el_hedef=None, son=None):
    """sol/sag: (tür 'avuc'|'tut'|'dokun', açı, büküm) ya da (tür, (hx, hy), yön): el dünya noktasına uzanır. *_ard: kol gövdenin arkasında. son: işlev(K, bilgi) baş çizilmeden önce (öne girecek ip vb.)"""
    p = parca(govde); s_ = -1 if ayna else 1; Y = y-ziplama; P, Q = O.omurga(p, t, egil*s_, bas*s_, nefes, 3.1, yuk=yuk*s_, ayak=1.); c, s = math.cos(rot), math.sin(rot)
    def yer(px, py):      # gövdenin kendi noktası -> dünya, dönme
        u, v, h = O.tasi(P, Q, px, py); dx, dy = u*sc*s_, v*sc; return x+dx*c-dy*s, Y+dx*s+dy*c, (rot+h*s_)
    kirp = O.kirpma(t, 5) if kirp is None else kirp; B = dict(omuz={}, el={})
    def kolu(ad, q):
        ox, oy, oh = yer(*OMUZ[ad]); tur, u, v = q
        if isinstance(u, tuple): aci, buk = ters((ox, oy), u, sc, s_, v); r_ = 0.
        else: aci, buk, r_ = u, v, oh
        kol_koy(K, kam, tur, (ox, oy), aci, buk, sc, r_, ayna, golge*.8, a, ton); B['omuz'][ad] = (ox, oy); B['el'][ad] = kol_ucu((ox, oy), aci, buk, sc, s_)
    if sol and sol_ard: kolu('sol', sol)
    if sag and sag_ard: kolu('sag', sag)
    hx, hy, hh = yer(*BAS_MIL); hr = hh+bas_rot*s_+nefes*.012*gur(t, 8.3, .7)*s_; hc, hn = math.cos(hr), math.sin(hr); Hx = lambda u, v: (hx+(u-1)*sc*s_*hc-(v+130)*sc*hn, hy+(u-1)*sc*s_*hn+(v+130)*sc*hc)
    ty = None if tac is None else TAC_Y[0]+(TAC_Y[1]-TAC_Y[0])*tac
    koy(K, p, x, Y, kam, sc=sc, rot=rot, ayna=ayna, kukla=(P, Q), golge=golge, ton=ton, bul=bul, a=a)
    if tac is not None: koy(K, 'sI_tac_ard', *Hx(2, ty-3), kam, sc=sc, rot=hr+tac_rot*s_, ayna=ayna, bul=bul, a=a, ton=(.72,)*3)
    if sol and not sol_ard and sol[-1] != 'on': kolu('sol', sol)
    if son: son(K, B)
    koy(K, bas_parca(kam[2]*motor.S*sc, (bakis[0]*s_, bakis[1]), kirp, agiz, gul, kas), hx, hy, kam, sc=sc, rot=hr, ayna=ayna, golge=golge*.7, gx=2, gy=5, gb=5, ton=ton, bul=bul, a=a)
    if tac is not None: koy(K, 'sI_tac_on', *Hx(2, ty+2), kam, sc=sc, rot=hr+tac_rot*s_, ayna=ayna, golge=.42, gx=1, gy=4, gb=3, bul=bul, a=a)
    if sag and not sag_ard: kolu('sag', sag)
    B.update(bas=(hx, hy, hr), Hx=Hx); return B
if __name__ == '__main__':
    import sys
    kam = (0, -100, 3.6); T = []
    poz = [dict(), dict(sol=('avuc', 1.9, .2), sag=('avuc', -1.25, -.15), sag_ard=False, bakis=(.4, -.9), agiz=.35, kas=.6, tac=.15), dict(gul=1., agiz=.5, kirp=.95, tac=.2, tac_rot=-.12, sag=('tut', -.9, -.4), sol=('tut', -1.9, .5)), dict(bas_rot=-.42, egil=-.10, sol=('avuc', 3.0, .3), sag=('avuc', 2.6, .5), bakis=(.7, -.5), kas=-.7, tac=.05),
           dict(tac=.95, sol=('avuc', 2.0, .1), sag=('avuc', 1.2, -.1), agiz=.0), dict(tac=.62, kirp=1., agiz=.7, sag=('tut', -.6, -.7), sol=('tut', -2.4, .7)), dict(ayna=True, sag=('dokun', -.1, .1), bakis=(-.6, -.2), kas=-.5, agiz=.3, tac=.3), dict(kas=-1, bakis=(.0, .0), tac=.1, sol=('avuc', 1.8, .1), sag=('avuc', 1.3, 0.))]
    for q in poz: K = levha('164v_z').ciz((560, 1050, 3.6)); cocuk(K, (0, -100, 3.6), 1., 0, 40, **q); T.append(cv2.resize(bitir(K[0].copy(), ken=0)[:, W//2-H//2+int(40*S):W//2+H//2-int(40*S)], (500, 540), interpolation=cv2.INTER_AREA))
    cv2.imwrite(sys.argv[1], np.vstack([np.hstack(T[:4]), np.hstack(T[4:])]), [1, 92])
