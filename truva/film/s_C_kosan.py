"""Filmin çocuğu koşar, yürür: s_I_cocuk'un gövdesinden bacaklar ayrılır (but + baldır), kollar ve baş onun işlevinden gelir.
  python s_C_kosan.py yap -> ../parca/sC_c_ust[_bor|_sar|_lac], sC_c_but, sC_c_baldir
  kos(K, kam, t, x, y, sc, faz, yon=-1|1, hizli=1., **kw)   faz: çevrim; hizli 0 yürür .. 1 koşar; kw: cocuk() anahtarları"""
import kukla_ince, sys
from motor import *
import s_I_cocuk as SC
from s_C_yuru import _ayak
BUT = [(3.6, -70), (20.8, -70), (20.6, -46), (20.2, -34), (17, -30.5), (12, -29.5), (7, -30.5), (4.4, -34), (3.6, -46)]
BAL = [(4.6, -38), (8, -40.5), (13, -41.2), (17.5, -40.2), (20.4, -37.5), (20.0, -24), (18.2, -11), (23, -7), (31.5, -4), (32, 3.5), (5.4, 3.5), (4.9, -4.6), (8.0, -11.6), (6.4, -24)]
KALCA, DIZ, BIL = (11.5, -63.), (12.2, -35.5), (12.0, -8.5); TABAN = ((29., 1.), (21., 1.4), (6., 1.)); L1, L2 = DIZ[1]-KALCA[1], BIL[1]-DIZ[1]
def yap():
    k = 8
    def yaz(ad, im, x0, y0, mil): cv2.imwrite(f'{KLASOR}/{ad}.png', im, [cv2.IMWRITE_PNG_COMPRESSION, 6]); json.dump(dict(olcek=k, x0=x0, y0=y0, mil=list(mil), kaynak='164v (s_I)'), open(f'{KLASOR}/{ad}.json', 'w')); print(ad, im.shape)
    def maske(poly, sh, x0, y0, b=.9): m = np.zeros(sh, np.uint8); cv2.fillPoly(m, [np.round((np.array(poly)-(x0, y0))*k*16).astype(np.int32)], 255, cv2.LINE_AA, 4); return cv2.GaussianBlur(m, (0, 0), b).astype(f32)/255
    im = cv2.imread(f'{KLASOR}/sI_c_govde.png', -1); x0, y0 = -30., -145.
    for tr in ('', '_bor', '_sar', '_lac'):
        a = cv2.imread(f'{KLASOR}/sI_c_govde{tr}.png', -1); jj = json.load(open(f'{KLASOR}/sI_c_govde{tr}.json')); x0, y0 = jj['x0'], jj['y0']; m = maske([(-40, 12), (-40, -50.6), (-17.6, -50.9), (-13, -49.4), (-8, -47.2), (-3, -45.9), (3, -45.6), (6, -47.2), (12, -49.8), (18.5, -52.2), (24, -51.6), (40, -51.6), (40, 12)], a.shape[:2], x0, y0); a = a.copy(); a[..., 3] = (a[..., 3]*(1-m)).astype(np.uint8); yaz('sC_c_ust'+tr, a, x0, y0, (0, 0))
    x0, y0 = -30., -145.
    # bacak: etek altında kalan bölüm yukarı uzatılır (aynı deri, aynı kontur)
    H_ = im.shape[0]; B = im.copy().astype(f32); ys = lambda y: int((y-y0)*k)
    kay = B[ys(-46)]; L = B[ys(-46), :, :].copy(); xs = (np.arange(im.shape[1])/k+x0); ic = (xs > 3) & (xs < 21); sat = np.zeros_like(L); sat[ic] = L[ic]
    for y in range(ys(-72), ys(-46)): B[y] = sat
    B = B.clip(0, 255).astype(np.uint8)
    for ad, P, mil in (('sC_c_but', BUT, KALCA), ('sC_c_baldir', BAL, DIZ)):
        m = maske(P, im.shape[:2], x0, y0); a = B.copy(); a[..., 3] = (a[..., 3]*m).astype(np.uint8); q = np.array(P); i0, i1, j0, j1 = max(0, int((q[:, 0].min()-2-x0)*k)), int((q[:, 0].max()+2-x0)*k), int((q[:, 1].min()-2-y0)*k), min(H_, int((q[:, 1].max()+2-y0)*k)); a = a[j0:j1, i0:i1]
        if ad == 'sC_c_but':                         # dizde dış çizgi açıkta kalmasın: iki yan konturlu, altı baldırın altında
            pass
        yaz(ad, a, x0+i0/k, y0+j0/k, mil)
def bacak(faz, hizli, A, kalk, bob):
    """yerel birim (ileri +, aşağı +; kök kalçanın altındaki yer): kalça, diz, bilek, but ve baldır açısı, yerden yükseklik"""
    du = .60-.24*hizli; f = faz % 1; HX, HY = 0., KALCA[1]-bob; th = 0.
    if f < du: X = A*(1-2*f/du); Z = 0.
    else: w = (f-du)/(1-du); X = -A+2*A*(w-.5*math.sin(2*math.pi*w)/(2*math.pi)); Z = kalk*math.sin(math.pi*w**.80)**1.1
    T0 = [np.array((q[0]-BIL[0], q[1]-BIL[1])) for q in TABAN]
    for _ in range(4):
        c, s = math.cos(th), math.sin(th); R = [np.array((q[0]*c+q[1]*s, -q[0]*s+q[1]*c)) for q in T0]; ax, ay = X+(TABAN[1][0]-BIL[0])*.6-R[1][0], -max(q[1] for q in R)-Z; dx, dy = ax-HX, ay-HY; D = min(math.hypot(dx, dy), (L1+L2)*.9985); a = math.acos(kis((L1*L1+D*D-L2*L2)/(2*L1*D), -1, 1)); t1 = math.atan2(dx, dy)+a; kx, ky = HX+L1*math.sin(t1), HY+L1*math.cos(t1); t2 = math.atan2(ax-kx, ay-ky); th = kis(t2, -1.25, .35)
    return (HX, HY), (kx, ky), (ax, ay), t1, t2, Z, X
def kos(K, kam, t, x, y, sc, faz, yon=-1, hizli=1., bob=None, ton=None, bul=0., tip=None, temas=1., egil=None, adim=1., **kw):
    q = sc*SC.GSC; s = yon; A = (20+15*hizli)*adim; kalk = (9+17*hizli)*adim; b = (2.2+3.2*hizli)*(abs(math.sin(2*math.pi*(faz+.10+.03*hizli)))-.35)*adim if bob is None else bob; B = [(j, *bacak(faz+.5*j, hizli, A, kalk, b)) for j in (1, 0)]; w = lambda p: (x+p[0]*q*s, y+p[1]*q)
    if adim < .03:                                   # duruyor: kendi bacakları
        if temas: _ayak(K[0], kam, x-9*q, y, 17*q, .5*temas); _ayak(K[0], kam, x+13*q, y, 17*q, .5*temas)
        return SC.cocuk(K, kam, t, x, y, sc, ayna=s < 0, ziplama=max(0., b*q), govde='sI_c_govde', ton=ton, bul=bul, tip=tip, golge=kw.pop('golge', 0.), egil=.03 if egil is None else egil, **kw)
    if temas:
        for j, h, d, a, t1, t2, Z, X in B: _ayak(K[0], kam, *w((a[0]+8, 0)), 17*q, .5*temas*max(.12, 1-Z/14))
    tn = np.array((1, 1, 1), f32) if ton is None else np.asarray(ton, f32)
    for j, h, d, a, t1, t2, Z, X in B:
        g = tn*(.74 if j else 1); of = ((-3.0-6.5*(1-adim), -1.2) if j else (3.0+1.5*(1-adim), 0.))
        wx, wy = w((d[0]+of[0]+.1, d[1]+of[1]+.6)); X_, Y_, z = kam; e = (int(((wx-X_)*z*S+W/2)*16), int(((wy-Y_)*z*S+H/2)*16)); R_ = q*z*S; gor = -99 < e[0]/16 < W+99 and -99 < e[1]/16 < H+99 and R_ > .35
        if gor: cv2.circle(K[0], e, int(9.5*R_*16), tuple(float(v) for v in (.10, .085, .10)), -1, cv2.LINE_AA, 4)      # diz: dışı konturlu yuvarlak
        for ad, p, th in (('sC_c_but', h, t1), ('sC_c_baldir', d, t2)): koy(K, ad, *w((p[0]+of[0], p[1]+of[1])), kam, q, -th*s, ayna=s < 0, ton=g, bul=bul)
        if gor: cv2.circle(K[0], e, int(7.6*R_*16), tuple(float(v)*float(k_) for v, k_ in zip((.845, .825, .845), g)), -1, cv2.LINE_AA, 4)
    return SC.cocuk(K, kam, t, x, y, sc, ayna=s < 0, ziplama=b*q, govde='sC_c_ust', ton=ton, bul=bul, tip=tip, golge=kw.pop('golge', 0.), egil=(.05+.10*hizli) if egil is None else egil, **kw)
if __name__ == '__main__':
    if sys.argv[1] == 'yap': yap()
    else:
        T = []
        for hz in (1., 0.):
            K = kara(); K[0][:] = (.42, .62, .74); K[1][..., 0] = 0; kam = (960, 540, 1.)
            for i in range(8): kos(K, kam, i*.1, 130+i*235, 470, 2.4, i/8, -1, hz, tip=(None, 'bor', 'sar', 'lac')[i % 4], agiz=.7, gul=1., kas=.6, bakis=(.7, 0.), sol=('avuc', 1.2+.5*math.sin(i*.785), .6), sag=('avuc', -1.0+.5*math.sin(i*.785), .6))
            isikla(K, 0., 0, -.5, guc=.6); T.append(bitir(K[0], ken=.3)[:int(520*S)])
        cv2.imwrite(sys.argv[1], np.vstack(T), [1, 88])
