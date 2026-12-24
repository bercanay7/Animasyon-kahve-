"""Gedik: 164v'nin sağlam suru sopa vuruşlarıyla tuğla tuğla yıkılır, ardından şehir görünür. Koordinat: 164v dünya birimi.
  gedik(K, kam, t, VURUS)     K = levha('164v_z').ciz(kam). VURUS = [(an, (x, y)), ...] sopanın değdiği an ve yer. İlk vuruştan önce duvar sağlam, sonuncudan ~1,6 sn sonra gedik levhadaki hâliyle açık.
  tugla_ucur(K, kam, t, t0, x, y, vx, vy, no, sc)     tek tuğla: koyulduğu yerden fırlar, düşer, seker
  VURUS_ORNEK                 dört vuruşluk hazır dizi (t'ye eklenecek anlar)
  python tugla.py kur         parçaları üretir: c_sur (sağlam duvar), c_tugla_0..7        python tugla.py dene      b164/tg.jpg
Parçalar: c_sur mil (652,560); c_dip (yıkılmadan önce molozun yerinde düz toprak) mil (650,690); c_tugla_N mil tuğlanın ortası (0,0 çevresinde; x,y ile koy)."""
import sys, math, json, functools, numpy as np, cv2
from motor import *
import motor, oyun as O
SUR = [(531, 408), (772, 408), (772, 706), (744, 706), (706, 690), (668, 668), (626, 646), (580, 626), (531, 610)]      # sağlam duvarın kapladığı yer
BO, EN, OY = 10., 20., 408.
VURUS_ORNEK = [(0., (640, 560)), (.62, (612, 500)), (1.18, (694, 520)), (1.70, (650, 610))]
@functools.lru_cache(None)
def tuglalar():
    """[(sıra, x0, y0, en)] duvardaki tuğlaların yeri (kur() ile aynı düzen)"""
    r = np.random.default_rng(77); o = []; P = np.array(SUR, f32); i = 0; y = OY
    while y < 706:
        x = 531-EN+(i % 2)*EN/2+r.uniform(-2, 2)
        while x < 772:
            w = EN*r.uniform(.84, 1.16)
            if cv2.pointPolygonTest(P, (float(np.clip(x+w/2, 533, 770)), float(y+BO/2)), False) >= 0: o.append((i, float(x), float(y), float(w)))
            x += w
        y += BO; i += 1
    return o
def _tas(C, L, h, d, a, kirik):
    """tek tuğla: ön yüz sur moru, üst yüz altın, yan koyu; merkez (0,0)"""
    c, n = np.cos(a), np.sin(a); T = lambda q: np.stack([q[:, 0]*c-q[:, 1]*n, q[:, 0]*n+q[:, 1]*c], 1); r = C.r; l, k = L/2, h/2; on = np.array([(-l, -k), (l*.3, -k), (l*.55, -k*.1), (l*.2, k*.35), (l*.42, k), (-l, k)] if kirik else [(-l, -k), (l, -k), (l, k), (-l, k)], float)+r.uniform(-.4, .4, (6 if kirik else 4, 2)); v = np.array([d*.55, -d*.62])*(1 if c > 0 else -1); ust = np.array([on[0], on[1], on[1]+v, on[0]+v]); yan = np.array([on[1], on[1]+v, on[2]+v, on[2]])
    C.dolu('u', 'altin', T(ust), 1.0, ton=[.95, .95, .95]); C.dolu('y', 'tugla', T(yan), 1.0, ton=[.7, .7, .7]); C.dolu('o', 'tugla', T(on), 1.1); dip = on[-2] if kirik else on[2]
    for i in range(4): u = (i+.7)/5; p, q = on[0]+(on[1]-on[0])*u*.92, on[-1]+(dip-on[-1])*u*.92; C.firca(T(np.array([p*.42+q*.58, p*.12+q*.88])), .55, (.4, .2), 10)
def kur():
    import kass_kes as KS, kass_kesikler
    def duvar(C):
        C.sil(SUR); C.bolge('duvar', 'tugla', SUR); r = C.r
        for i, x, y, w in tuglalar():
            C.firca([(x, y+r.uniform(-.4, .4)), (x+w/2, y+r.uniform(-.5, .5)), (x+w, y+r.uniform(-.4, .4))], 1.15*r.uniform(.8, 1.2), (.9, .9), n=20); C.firca([(x+r.uniform(-.4, .4), y+.4), (x+r.uniform(-.5, .5), y+BO/2), (x+r.uniform(-.4, .4), y+BO-.4)], 1.05*r.uniform(.8, 1.2), (.9, .9), n=12)
            if r.random() < .30: [C.firca([(x+w*u, y+BO*.62), (x+w*u+1.2, y+BO*.92)], .6, (.4, .3), n=8) for u in np.linspace(.18, .86, 6)]
        for y in np.arange(424, 640, 5.4): C.firca([(762, y-1), (768, y-.4), (772, y)], [.5, 1.2, 1.4], (.2, .8), n=14)
    KS.KESIK['c_sur'] = dict(fig=[], mil=(652, 560), ek=duvar, kutu=(519, 396, 784, 718), olcek=4, delik=4000, kontur=1.4); KS.yap('c_sur')
    def toprak(C):      # yıkılmadan önce duvarın dibi: molozsuz toprak
        P = [(494, 596), (531, 604), (580, 620), (626, 640), (668, 662), (706, 684), (744, 702), (800, 706), (806, 770), (790, 806), (700, 792), (616, 744), (536, 708), (494, 668)]; C.bolge('t', 'yesil', P); r = C.r
        for k_ in range(7): d = 9+k_*7.5; e = np.array([(x, 640+(x-560)*.44+d+1.2*np.sin(x*.05+k_)) for x in np.linspace(512+k_*6, 780-k_*8, 24)]); [C.firca(e[a:b], [.7, 1.15, .7], (.12, .12), 60) for a, b in ((0, int(r.integers(8, 13))), (int(r.integers(14, 17)), 24))]
    KS.KESIK['c_dip'] = dict(fig=[], mil=(650, 690), ek=toprak, kutu=(482, 584, 818, 818), olcek=4, delik=4000, kontur=.1); KS.yap('c_dip'); p_ = f'{KLASOR}/c_dip.png'; im = cv2.imread(p_, -1); a = (im[..., 3] > 127).astype(np.uint8); a = cv2.copyMakeBorder(a, 1, 1, 1, 1, cv2.BORDER_CONSTANT, value=0); d = cv2.distanceTransform(a, cv2.DIST_L2, 5)[1:-1, 1:-1]/4; u = np.clip((d-1)/12, 0, 1); im[..., 3] = (255*u*u*(3-2*u)).astype(np.uint8); cv2.imwrite(p_, im)
    for n in range(8):
        r = np.random.default_rng(300+n); L, h, d = 17*r.uniform(.9, 1.1), 8.4, 6.5
        def t(C, L=L, h=h, d=d, n=n): C.r = np.random.default_rng(300+n); _tas(C, L, h, d, [0, .5, -.45, .25, 1.2, -.9, 2.6, .1][n], n in (2, 5, 7))
        KS.KESIK[f'c_tugla_{n}'] = dict(fig=[], mil=(2, -2), ek=t, kutu=(-22, -22, 26, 22), olcek=8, delik=60, ada=30, kontur=1.1, yum=1.0); KS.yap(f'c_tugla_{n}')
@functools.lru_cache(32)
def plan(V):
    """her tuğlanın kopma anı ve hızı: en yakın vuruştan dışa doğru, üsttekiler desteksiz kalınca"""
    r = np.random.default_rng(5); o = []
    for i, x, y, w in tuglalar():
        cx, cy = x+w/2, y+BO/2; best = min((t+np.hypot(cx-a, (cy-b)*1.15)/430.+max(0, (np.hypot(cx-a, cy-b)-46)/150.) for t, (a, b) in V)); best += max(0., (b0-cy)/900. if (b0 := 560) > cy else 0.)+r.uniform(0, .10); t, (a, b) = min(V, key=lambda q: np.hypot(cx-q[1][0], cy-q[1][1])); u = np.array((cx-a, cy-b)); u = u/max(8., np.hypot(*u)); o.append((best, x, y, w, float(u[0]*r.uniform(30, 120)+r.uniform(-26, 26)), float(-r.uniform(40, 150)+u[1]*30), float(r.uniform(-5, 5)), int(r.integers(0, 8))))
    return o
def tugla_ucur(K, kam, t, t0, x, y, vx, vy, no=0, sc=1., donme=4., yer=None, a=1.):
    """tek tuğla: t0'da (x,y)'den kopar, yerçekimiyle düşer, yer çizgisinde (y) bir kez seker, kalır"""
    u = t-t0
    if u <= 0: return K
    g = 620.; yer = y+150 if yer is None else yer; h = max(1., yer-y); T = (-vy+math.sqrt(vy*vy+2*g*h))/g
    if u < T: X, Y, r = x+vx*u, y+vy*u+.5*g*u*u, donme*u
    else: s = u-T; v2 = -.26*(vy+g*T); T2 = -2*v2/g; q = min(s, T2); X, Y, r = x+vx*T+vx*.45*q, yer+v2*q+.5*g*q*q, donme*T+donme*.4*q
    return koy(K, f'c_tugla_{no % 8}', X, Y, kam, sc=sc, rot=r, a=a, golge=.35, gx=3, gy=6, gb=5)
YER = lambda x: 640+(x-530)*.42                              # molozun oturduğu çizgi
def gedik(K, kam, t, V=VURUS_ORNEK, toz=1., ucan=1.):
    V = tuple((float(a), tuple(map(float, b))) for a, b in V); L = plan(V); p = parca('c_sur'); X, Y, z = kam; k = 2; son = max(q[0] for q in L); F, E = K; koy(K, 'c_dip', kam=kam, a=1-float(sg(t, V[0][0]+.45, V[-1][0]+1.0)))
    if t < son:                                              # kalan duvar: kopan tuğlaların yeri boş
        m = np.ones((int(p.boy*k)+2, int(p.en*k)+2), np.uint8)*255
        for q in L:
            if t >= q[0]: cv2.rectangle(m, (int((q[1]-p.x0)*k), int((q[2]-p.y0)*k)), (int((q[1]+q[3]-p.x0)*k), int((q[2]+BO-p.y0)*k)), 0, -1)
        for q in L:                                          # sarsılan komşular
            pass
        kal = cv2.dilate(m, np.ones((3, 3), np.uint8)); zz = z*S; M = np.array([[zz/k, 0, (p.x0-X)*zz+W/2], [0, zz/k, (p.y0-Y)*zz+H/2]], np.float64); ek_ = cv2.warpAffine(kal, M, (W, H), flags=cv2.INTER_LINEAR, borderValue=0).astype(f32)/255; q = max([math.exp(-9*(t-a)) for a, _ in V if t >= a] or [0.]); ks = cv2.GaussianBlur(ek_, (0, 0), max(1., 2.2*zz)); koy(K, p, p.mil[0]+1.6*q*math.sin(t*90), p.mil[1]+1.2*q*math.cos(t*77), kam, maske=ek_); ka = np.clip(ek_-ks, 0, 1)*0; F *= 1-(np.clip(ks-ek_, 0, 1)*.55)[..., None]      # deliğin kenarı gölgeli
    for i, q in enumerate(L):
        if ucan > 0 and t > q[0] and i % 2 == 0 and t-q[0] < 3.: b = q[1]+q[3]/2; tugla_ucur(K, kam, t, q[0], b, q[2]+BO/2, q[4], q[5], q[7], sc=q[3]/19., donme=q[6], yer=YER(b)+(i*37 % 60)-6, a=float(1-sg(t-q[0], 2.2, 3.)))
    if toz > 0:
        for i, (a, (x, y)) in enumerate(V): O.toz(F, kam, x, y+20, t, a+.02, en=90, yuk=70, n=12, sure=1.5, guc=.42*toz, renk=(.62, .60, .66), tohum=i); O.toz(F, kam, x, YER(x)+16, t, a+.30, en=170, yuk=34, n=14, sure=1.8, guc=.40*toz, renk=(.58, .57, .62), tohum=i+9)
    return K
if __name__ == '__main__':
    if sys.argv[1] == 'kur': kur()
    else:
        T = []
        for t in (-.1, .12, .5, .95, 1.45, 2.0, 2.7, 4.6): kam = (650, 575, 3.0); K = levha('164v_z').ciz(kam); gedik(K, kam, t); T.append(cv2.resize(bitir(K[0].copy()), None, fx=.42, fy=.42, interpolation=cv2.INTER_AREA))
        cv2.imwrite(f'{VERI}/b164/tg.jpg', np.vstack([np.hstack(T[i:i+2]) for i in range(0, 8, 2)]), [1, 90])
