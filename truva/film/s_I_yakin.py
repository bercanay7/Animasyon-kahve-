"""I'nın dört yakın planı: levhanın KENDİ insanları (s_E'nin KIM, Yer ve s_E_yuz tarifleri; gövde, omuz, yaka ve boyunlarıyla). İp göğüslerinin önünden geçer.
  plan(i, t, a, b, kam) -> K    i: 0..3 duruş; a, b: planın başı ve sonu (hikâye); kam: aynı anın geniş dünyadaki kadrajı (altın halka oradan geçer)"""
import math, functools, numpy as np, cv2
from motor import *
import motor, oyun as O, kass_oyna as KO, s_I_esik as ES
@functools.lru_cache(1)
def E_(): import s_E; return s_E
# kişi: (ad, X, Z, boynun yüksekliği | None, bütün figür aynada mı, evre)      kamera: (x0, y0, z0) -> (x1, y1, z1)      arka: kapının tuğlası (sI_esik kadrajı)
PLAN = [dict(L=[('11', -34, 110, 664, 1, 1), ('20', 312, 0, 640, 0, 2), ('09', -318, 0, 644, 0, 0)], kam=((-2, -606, 1.80), (-6, -610, 1.90)), ark=(300, -330, 3.1), ip=(-512, -470)),
        dict(L=[('k3', 276, 60, 640, 1, 5), ('17', -288, 40, 648, 1, 4), ('23', 6, 0, 636, 1, 6)], kam=((2, -622, 2.00), (-2, -626, 2.12)), ark=(560, -350, 3.5), ip=(-478, -498)),
        dict(L=[('21', 316, 50, 656, 1, 7), ('22', -312, 30, 634, 1, 8), ('03', 14, 0, 640, 1, 9)], kam=((6, -628, 1.86), (10, -632, 1.96)), ark=(700, -330, 3.3), ip=(-474, -508)),
        dict(L=[('04', -150, 30, 648, 0, 10), ('18', 132, 0, 640, 0, 11)], kam=((112, -662, 2.42), (118, -668, 2.60)), ark=(430, -360, 4.2), ip=(-566, -540))]
@functools.lru_cache(None)
def _pay(no, n=46.):
    """temiz başın altına boş yer: ağız büyük açılınca inen çene parçanın kenarında düz kesilmesin"""
    import copy
    p = parca('sE_y_'+no); q = copy.copy(p); ek = lambda k: ((0, int(round(n*k))), (0, 0), (0, 0)); q.d = [(k, np.pad(R, ek(k)), np.pad(G, ek(k))) for k, R, G in p.d]; q.h = q.d[0][1].shape[0]; q.boy = q.h/q.k; return q
@functools.lru_cache(160)
def _yuz(no, i, an):
    Y = E_().Y; p = _pay(no); k, R, G = p.d[i]; R, G = R.astype(f32), G.astype(f32); Y.ciz_yuz(R, G, p, k, Y.T[no], dict(zip(Y.DUZ, [v/20 for v in an]))); return Y.portre.Gecici(p, (k, np.clip(R+.5, 0, 255).astype(np.uint8), np.clip(G+.5, 0, 255).astype(np.uint8)))
def yuz(no, f, q):
    i = max([n for n, c in enumerate(_pay(no).d) if c[0] >= q*.98], default=0); return _yuz(no, i, tuple(int(round(f[a]*20)) for a in E_().Y.DUZ))
def kisi(K, k0, w, t, f, yon=None, ton=1., bton=1.):
    """s_E.kisi gibi, ama baş gövdeden ayrı döner. yon -1..1: baktığı yan (ortada daralır); None: figürün kendi yanı"""
    E = E_(); k = E.kd(k0, w.Z); Y = E.Y; no = E.KIM[w.ad][0]; p = parca(w.gv); koy(K, p, w.X, w.Y0, k, sc=w.s0, rot=w.rot, ayna=w.ga, ton=E.u3(ton), kukla=w.PQ); y0 = Y.T[no]['yon']; ba, sx, r = w.ba, 1., w.r
    if yon is not None: ba = (yon >= 0) != (y0 > 0); sx = max(.40, abs(yon)**.6); r = w.r if ba == w.ba else 2*w.rot-w.r
    koy(K, yuz(no, f, k[2]*S*w.sh), w.HX, w.HY, k, sc=w.sh, rot=r, sx=sx, ayna=ba, ton=E.u3(bton))
def ruh(i, j, t, a, b, ev):
    """(ifade, başın yönü): I ağızlar tek tek kapanır, baş ata döner · II yalnız ortadaki döner, vazgeçer · III kimse dönmez · IV gözler yumulu, ağızlar en büyük"""
    Y = E_().Y; s = KO.sarki(t, ev, 1., 1.15); yon = 1.; soy = {**Y.DUZ, 'ac': .85, 'ag': min(1., .34+.80*s), 'kas': .25, 'ic': .1, 'bx': .5, 'by': -.1}; kp = O.kirpma(t, ev*1.3+2.)
    if i == 0:      # i. ağız sesin anlarında kapanır (tKES+.11+.13j)
        n = {'09': 0, '11': 1, '20': 2}[j]; c = ES.tKES+.11+.13*n; u = float(sg(t, c, c+.13)); f = Y.kar({**soy, 'ag': .62+.10*math.sin(n*2.1), 'ac': 1.05}, {**Y.IF['sus'], 'ac': 1.12, 'bx': .8, 'by': -.15}, u); yon = ES.don(t, [(0, 1), (c+.09, -1)], .17); return f, yon
    if i == 1 and j == '23':
        d0, d1 = a+.20, a+.68; yon = ES.don(t, [(0, 1), (d0, -1), (d1, 1)], .16); u = float(sg(t, d0-.04, d0+.10)*(1-sg(t, d1+.06, d1+.18))); return Y.kar(soy, {**Y.IF['merak'], 'bx': .8, 'ag': .10}, u), yon
    if i == 3: v = .74+.26*abs(math.sin((t*2.35+ev*.37)*math.pi)); return {**Y.DUZ, 'ac': 0., 'ag': v, 'kas': .55, 'ic': .35, 'gul': .10}, yon
    soy['ac'] *= 1-kp; return soy, yon
def plan(i, t, a, b, kam):
    E = E_(); q = PLAN[i]; u = (t-a)/(b-a); (x0, y0, z0), (x1, y1, z1) = q['kam']; e1, e2 = el(t, 2.2, 9+i); z = z0+(z1-z0)*u; k0 = (x0+(x1-x0)*u+e1/z, y0+(y1-y0)*u+e2/z, z); K = levha('sI_esik').ciz(q['ark']); F, G = K; F[:] = cv2.GaussianBlur(F, (0, 0), 3.4*S)*np.array((.74, .70, .74), f32); G[..., 0] *= .25; F *= (1-.35*np.clip(vv, 0, 1))[..., None]
    ck = ES.cek_(t) if i == 3 else 0.
    for ad, X, Z, H_, ay, ev in q['L']:
        f, yon = ruh(i, ad, t, a, b, ev); s = 1 if not (i == 0 and t > ES.tKES+.3) else .25; sal = math.sin((t*2.05+ev*.37)*math.pi)*s; w = E.Yer(ad, X+34*ck, Z, t, H_, dY=-5*abs(sal)*(i != 0)+10*ck, rot=.012*sal+.055*ck, egil=.022*sal+.07*ck, bas=.030*math.sin(t*2.6+ev*2.3)*s-.07*ck, ayna=bool(ay)); kisi(K, k0, w, t, f, yon, .98, 1.02)
    ya, yb = q['ip']; k = E.kd(k0, -70.); w_ = 1000/k[2]; g = .55 if i < 3 else 1.; O.ip(K, k, [(k[0]-w_, ya), (k[0]-w_*.30, ya+(yb-ya)*.35+26*(1-g)), (k[0]+w_*.35, ya+(yb-ya)*.68+20*(1-g)), (k[0]+w_, yb)], kalin=19., gergin=1., t=t, titre=1.8*ck, golge=.45, **ES.IPR); return K
