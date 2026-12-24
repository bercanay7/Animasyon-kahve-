"""En küçük çocuk: I ve J'nin tek ortak kişisi. Baş (yüzü oynar), gövde, iki kol, başına büyük gelen çelenk.
  cocuk(K, kam, t, x, y, sc=1, ...)   x,y: ayağının bastığı yer (dünya birimi).  Kollar: kolu=(ad, omuz açısı, dirsek bükümü, sc) ya da None.
  yuz ayarı: bakis (bx,by), kirp 0..1, agiz 0..1, gul 0..1 (gülen göz ve ağız), kas -1 (kaygı) .. 1 (sevinç)
  tac: None | 0..1 (0 tepede, .5 kaşta, 1 göz üstünde), tac_rot: yana yatması. Döner: sözlük (baş mili, el uçları: dünya)"""
import math, functools, numpy as np, cv2
from motor import *
import motor, oyun as O, kass_yuz as KY, kass_oyna as KO
GSC, BSC = 1.05, .70      # bütün boy ve başın gövdeye oranı
def yb(v, sc=1.): return (130+(-v-130)*BSC)*GSC*sc      # baş birimindeki yüksekliğin ayaktan dünya uzaklığı
YK = dict(yakin=(-5.0, -156.0, 9.4, .06), uzak=(11.4, -154.8, 7.7, .08), burun=(6.4, -145.8), agiz=(3.6, -140.0))      # baş birimi (ayak 0,0)
KY.Y['sc'] = dict(b=['sc_yuz'], u=(YK['yakin'][:2], YK['uzak'][:2], YK['burun'], YK['agiz']), bak=(.1, .1))
_R = KY.R
def _gulen(f, x, y, en, rot, uzak=False):
    """gülerken kapanan göz: yukarı yay (164v'nin göz çizgisi kalınlığında)"""
    c, n = math.cos(rot), math.sin(rot); T = lambda P: np.stack([x+en*(P[:, 0]*c-P[:, 1]*n), y+en*(P[:, 0]*n+P[:, 1]*c)], 1); A = lambda *q: T(np.array(q, np.float64)); u = np.linspace(-.54, .54, 21); f.elips(*A((0., -.10))[0], en*.70, en*.42, KY.GOLGE, .50, en*.13, rot); f.cizgi(T(np.stack([u, .10-.26*np.cos(u*math.pi*.92)], 1)), [en*.05, en*.105, en*.05], KY.SIYAH, .97, .008*en, (.3, .3)); f.cizgi(A((-.40, .30), (.0, .36), (.40, .30)), en*.05, KY.SIYAH, .45, .02*en); f.cizgi(A((-.62, -.50), (-.05, -.74), (.60, -.46)), [en*.05, en*.105, en*.04], KY.SIYAH, .86, .014*en)
def yuz(f, kat='hepsi', bakis=None, kirp=0., agiz=0., gul=0., kas=0.):
    """164v'nin kendi yüzü (kass_yuz.kanonik): aynı ince çizgi, aynı gri gölge, aynı küçük göz. kas <0: kaygılı kaş"""
    q = KY.Y['sc']; k = 8.8; ax, ay = YK['agiz']; g = gul; ks = 1+2.4*min(0., kas)
    if kat in ('hepsi', 'taban'):
        KY.kanonik(f, q, 'sc', {}, 'taban')
        for P in ([(-16.4, -147.4), (-13.4, -143.6), (-9.0, -140.8)], [(-17.2, -150.6), (-15.0, -146.4), (-11.6, -143.4)], [(20.8, -147.6), (18.8, -143.8), (15.4, -141.0)]): f.cizgi(P, .42, KY.SIYAH, .34, .10, (.1, .1))      # yanak altında ince tarama
    if kat not in ('hepsi', 'oyun'): return
    if g < .35 or kirp < .5: KY.kanonik(f, q, 'sc', {}, 'oyun', bakis or (.1, .1), kirp, agiz if g < .35 else None, ks) if g < .35 else [KY.goz(f, x, y, e, r_, *(bakis or (.1, .1)), acik=1-kirp, kas=ks) for x, y, e, r_ in (YK['yakin'], YK['uzak'])]
    else: _gulen(f, *YK['yakin']); _gulen(f, *YK['uzak'], uzak=True)
    if g >= .35:
        L = lambda *P: np.array([(ax+u*k*.92, ay+v*k*.92+.05*u*k) for u, v in P]); h_ = .10+.58*agiz; w_ = .36+.12*g; d = -.13*g; DU, SI = KY.DUDAK, KY.SIYAH
        if agiz > .05:
            f.dolu(egri_(L((-w_-.07, .02+d), (-w_*.45, -.15), (0, -.10), (w_*.45, -.15), (w_+.07, .03+d), (w_*.86, .10+h_*.66), (0, .16+h_*1.10), (-w_*.86, .10+h_*.62), (-w_-.07, .02+d))), DU, .80, k*.02); f.dolu(egri_(L((-w_, .02+d), (-w_*.4, -.03), (0, .0), (w_*.4, -.03), (w_, .03+d), (w_*.74, .06+h_*.62), (0, .06+h_), (-w_*.74, .06+h_*.58), (-w_, .02+d))), _R(.095, .06, .13), .97, k*.010); f.dolu(egri_(L((-w_*.62, .015+d*.4), (0, .02), (w_*.62, .02+d*.4), (w_*.5, .09+.04*agiz), (0, .11+.04*agiz), (-w_*.5, .09+.04*agiz))), _R(.86, .85, .87), .90*min(1, agiz*2.2), k*.012); f.cizgi(L((-w_-.09, .02+d), (-w_*.45, -.11), (0, -.05), (w_*.45, -.11), (w_+.09, .03+d)), [k*.04, k*.055, k*.05, k*.05, k*.036], SI, .9, k*.006, (.35, .35))
        else: f.dolu(egri_(L((-w_, .01+d), (-.10, -.13), (.0, -.08), (.10, -.13), (w_, .02+d), (.10, .17), (-.10, .17), (-w_, .01+d))), DU, .55, k*.025); f.cizgi(L((-w_-.05, .01+d), (-.12, .03), (0, .055+.04*g), (.12, .03), (w_+.05, .02+d)), [k*.045, k*.062, k*.058, k*.055, k*.040], SI, .95, k*.006, (.35, .35))
def egri_(P): return KY.egri(P, 10)
_eski = KY.yuz_ciz
def _yuz_ciz(f, k, kat='hepsi', bakis=None, kirp=0., agiz=None, kas=None): return yuz(f, kat, bakis, kirp, agiz or 0., 0., 0.) if k == 'sc' else _eski(f, k, kat, bakis, kirp, agiz, kas)
KY.yuz_ciz = _yuz_ciz; KY.goz_yeri = (lambda e: lambda k: [YK['yakin'], YK['uzak']] if k == 'sc' else e(k))(KY.goz_yeri)
# ---------------------------------------------------------------- yüzü boyanmış baş (kass_oyna._yuzlu'nun çocuk için olanı)
@functools.lru_cache(160)
def _bas(ad, i, bx, by, kp, ag, gu, ks):
    p = parca(ad); k, R, E = p.d[i]; x0, y0, T = KO._taban(ad); kt, C, M = T[min(i, len(T)-1)]; ox, oy = int(round((x0-p.x0)*k)), int(round((y0-p.y0)*k)); h, w = min(M.shape[0], R.shape[0]-oy), min(M.shape[1], R.shape[1]-ox)
    if i >= len(T) or h < 4 or w < 4: return p
    F = C[:h, :w].copy(); yuz(KY.Firca(F, p.x0+ox/k, p.y0+oy/k, k), 'oyun', (bx, by), kp, ag, gu, ks); m = M[:h, :w, None]; R, E = R.copy(), E.copy(); sl = (slice(oy, oy+h), slice(ox, ox+w)); r = R[sl].astype(f32); r[..., :3] = r[..., :3]*(1-m)+np.clip(F, 0, 1)*255*m*(r[..., 3:]/255); R[sl] = (r+.5).astype(np.uint8); return KO.Gec(p, (k, R, E))
def bas_parca(olcek, bakis=(.1, .1), kirp=0., agiz=0., gul=0., kas=0., ad='sI_c_bas'):
    p = parca(ad); i = 0
    for j, d in enumerate(p.d):
        if d[0] >= olcek*.98: i = j
    q = lambda v, n: round(float(v)*n)/n; return _bas(ad, i, q(kis(bakis[0], -1.3, 1.3), 20), q(kis(bakis[1], -1.3, 1.3), 20), q(kis(kirp), 12), q(kis(agiz), 20), q(kis(gul), 10), q(kis(kas, -1, 1), 10))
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
def kol_koy(K, kam, tur, omuz, aci, bukum, sc=1., rot=0., ayna=False, golge=.3, a=1., ton=None, uza=1., tip=''):
    s_ = -1 if ayna else 1; return koy(K, 'sI_c_kol_'+tur+tip, omuz[0], omuz[1], kam, sc=sc, rot=s_*aci+rot, ayna=ayna, kukla=(KOL_P, kol_q(bukum, uza)), golge=golge, gx=2, gy=4, gb=4, a=a, ton=ton)
TIP = {None: ('', 'sI_c_bas'), 'bor': ('_bor', 'sI_c_bas_o'), 'sar': ('_sar', 'sI_c_bas_k'), 'lac': ('_lac', 'sI_c_bas')}      # çocuk türü -> (giysi eki, baş)
TAC_Y = (-186., -153.)      # çelengin baş üstündeki en yüksek ve en alçak yeri
def kol_yeniden(K, kam, tur, omuz, aci, bukum, sc, maske): return koy(K, 'sI_c_kol_'+tur+TIP[None][0], omuz[0], omuz[1], kam, sc=sc, rot=aci, kukla=(KOL_P, kol_q(bukum)), maske=maske)      # maskedeki parçası: halatı tutan yumruk
def cocuk(K, kam, t, x, y, sc=1., rot=0., ayna=False, egil=0., bas=0., bas_rot=0., bakis=(.1, .1), kirp=None, agiz=0., gul=0., kas=0., tac=None, tac_rot=0., sol=None, sag=None, sol_ard=False, sag_ard=False, govde='sI_c_govde', nefes=1., ziplama=0., yuk=0., golge=.35, ton=None, bul=0., a=1., bas_don=None, el_hedef=None, son=None, ust=False, tip=None, bas_yon=None):
    """sol/sag: (tür 'avuc'|'tut'|'dokun', açı, büküm) ya da (tür, (hx, hy), yön): el dünya noktasına uzanır. *_ard: kol gövdenin arkasında. son: işlev(K, bilgi) baş çizilmeden önce (öne girecek ip vb.)"""
    tr, bs = TIP[tip]; govde = govde+tr; sc = sc*GSC; sb = sc*BSC; p = parca(govde); s_ = -1 if ayna else 1; Y = y-ziplama; P, Q = O.omurga(p, t, egil*s_, bas*s_, nefes, 3.1, yuk=yuk*s_, ayak=1.); c, s = math.cos(rot), math.sin(rot)
    def yer(px, py):      # gövdenin kendi noktası -> dünya, dönme
        u, v, h = O.tasi(P, Q, px, py); dx, dy = u*sc*s_, v*sc; return x+dx*c-dy*s, Y+dx*s+dy*c, (rot+h*s_)
    kirp = O.kirpma(t, 5) if kirp is None else kirp; B = dict(omuz={}, el={})
    def kolu(ad, q):
        ox, oy, oh = yer(*OMUZ[ad]); tur, u, v = q
        if isinstance(u, tuple): aci, buk = ters((ox, oy), u, sc, s_, v); r_ = 0.
        else: aci, buk, r_ = u, v, oh
        kol_koy(K, kam, tur, (ox, oy), aci, buk, sc, r_, ayna, golge*.8, a, ton, tip=tr); B['omuz'][ad] = (ox, oy); B['el'][ad] = kol_ucu((ox, oy), aci, buk, sc, s_)
    if sol and sol_ard: kolu('sol', sol)
    if sag and sag_ard: kolu('sag', sag)
    hx, hy, hh = yer(*BAS_MIL); hr = hh+bas_rot*s_+nefes*.012*gur(t, 8.3, .7)*s_; hc, hn = math.cos(hr), math.sin(hr); Hx = lambda u, v: (hx+(u-1)*sb*s_*hc-(v+130)*sb*hn, hy+(u-1)*sb*s_*hn+(v+130)*sb*hc)
    ty = None if tac is None else TAC_Y[0]+(TAC_Y[1]-TAC_Y[0])*tac
    koy(K, p, x, Y, kam, sc=sc, rot=rot, ayna=ayna, kukla=(P, Q), golge=golge, ton=ton, bul=bul, a=a)
    if tac is not None: koy(K, 'sI_tac_ard', *Hx(2, ty-3), kam, sc=sb*1.04, rot=hr+tac_rot*s_, ayna=ayna,  bul=bul, a=a, ton=(.72,)*3)
    if sol and not sol_ard and not ust: kolu('sol', sol)
    if son: son(K, B)
    sb_ = s_ if bas_yon is None else (1 if bas_yon >= 0 else -1); koy(K, bas_parca(kam[2]*motor.S*sb, (bakis[0]*sb_, bakis[1]), kirp, agiz, gul, kas, bs), hx, hy, kam, sc=sb, rot=hr, sx=1. if bas_yon is None else max(.42, abs(bas_yon)**.6), ayna=sb_ < 0, golge=golge*.7, gx=2, gy=5, gb=5, ton=ton, bul=bul, a=a)
    if tac is not None: koy(K, 'sI_tac_on', *Hx(2, ty+2), kam, sc=sb*1.04, rot=hr+tac_rot*s_, ayna=ayna, golge=.42, gx=1, gy=4, gb=3, bul=bul, a=a)
    if ust and sol: q = ('avuc', Hx(-22, -150), -1) if sol == 'kulak' else sol; kolu('sol', q)      # iki el kulakta, başın önünde
    if sag and not sag_ard: kolu('sag', ('avuc', Hx(26, -150), 1) if sag == 'kulak' else sag)
    B.update(bas=(hx, hy, hr), Hx=Hx); return B
if __name__ == '__main__':
    import sys
    kam = (0, -100, 3.6); T = []
    poz = [dict(), dict(sol=('avuc', 1.9, .2), sag=('avuc', -1.25, -.15), sag_ard=False, bakis=(.4, -.9), agiz=.35, kas=.6, tac=.15), dict(gul=1., agiz=.5, kirp=.95, tac=.2, tac_rot=-.12, sag=('tut', -.9, -.4), sol=('tut', -1.9, .5)), dict(bas_rot=-.42, egil=-.10, sol=('avuc', 3.0, .3), sag=('avuc', 2.6, .5), bakis=(.7, -.5), kas=-.7, tac=.05),
           dict(tac=.95, sol=('avuc', 2.0, .1), sag=('avuc', 1.2, -.1), agiz=.0), dict(tac=.62, kirp=1., agiz=.7, sag=('tut', -.6, -.7), sol=('tut', -2.4, .7)), dict(ayna=True, sag=('dokun', -.1, .1), bakis=(-.6, -.2), kas=-.5, agiz=.3, tac=.3), dict(kas=-1, bakis=(.0, .0), tac=.1, sol=('avuc', 1.8, .1), sag=('avuc', 1.3, 0.))]
    for q in poz: K = levha('164v_z').ciz((560, 1050, 3.6)); cocuk(K, (0, -100, 3.6), 1., 0, 40, **q); T.append(cv2.resize(bitir(K[0].copy(), ken=0)[:, W//2-H//2+int(40*S):W//2+H//2-int(40*S)], (500, 540), interpolation=cv2.INTER_AREA))
    cv2.imwrite(sys.argv[1], np.vstack([np.hstack(T[:4]), np.hstack(T[4:])]), [1, 92])
