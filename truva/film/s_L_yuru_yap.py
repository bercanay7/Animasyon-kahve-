"""Genç adamın yürüyen alt gövdesi (12 evre) ve eli boş / bağlı üst gövdesi. E ekibinin boyacısıyla (s_E_boya.py): aynı gömlek, aynı bacak, aynı çamur.
  python s_L_yuru_yap.py [evre ..]      -> ../parca/sL_yuru_00..11 (sola yürür; mil (1262,2690), yer y=2690; json'da "ty": gövdenin o evredeki iniş çıkışı)
  python s_L_yuru_yap.py ust            -> ../parca/sL_ust_bos, sL_ust_bag (mil bel (1262,2322))
Evre 0: yakın bacak önde topuk vurur. Bir tur iki adımdır; adım boyu ADIM birim."""
import sys, json, time, numpy as np, cv2
import s_E_boya as EB
from s_E_boya import *
N = 12
ADIM, UYL_, BAL_, BILEK, DURUS = 136., 189., 150., 60., .56          # adım boyu, uyluk, baldır, basan ayakta bileğin yüksekliği, ayağın yerde kaldığı pay
def bilek(p):
    """p 0..1 (0 topuk vuruşu) -> bileğin kalçaya göre x'i (- öne), yerden yüksekliği, ayak ucunun inikliği (derece). Basan ayak yerde tam gövde hızıyla geriye gider: kaymaz."""
    p = p % 1.; on, ar = -ADIM*DURUS*.97, ADIM*DURUS*1.03; TOE = 78.; tut = lambda e: (TOE*(1-math.cos(math.radians(e)))+57*math.sin(math.radians(e))-(57-57)*0, 57*math.cos(math.radians(e))+TOE*math.sin(math.radians(e))+3)
    if p <= DURUS:
        u = p/DURUS; x = on+(ar-on)*u; e = -7*(1-min(1, u/.16))+40*max(0., (u-.60)/.40)**1.5
        if e > 0: dx, h = tut(e); return x-dx*.92, max(BILEK, h), e
        return x, BILEK, e
    u = (p-DURUS)/(1-DURUS); x0, h0, e0 = bilek(DURUS); v = u*u*(3-2*u); return x0+(on-x0)*v, h0+(BILEK-h0)*v+34*math.sin(math.pi*u)**1.2*(1-.35*u), kfr(u, [(0, e0), (.30, e0+6), (.75, 4), (1, -7)])
def kfr(u, L):
    for (a, x), (b, y) in zip(L, L[1:]):
        if u <= b: q = (u-a)/(b-a); q = q*q*(3-2*q); return x+(y-x)*q
    return L[-1][1]
def poz(p):
    """p 0..1 -> yakın ve uzak bacak, gövdenin iniş çıkışı (+ aşağı). Diz iki parçalı ters kinematikle bulunur."""
    ty = 5.5*math.cos(4*math.pi*p)+3
    def b(hx, q, uz):
        x, h, e = bilek(q); H_ = np.array((hx, 2296.+ty)); A = np.array((hx+x, 2690.-uz-h)); d = A-H_; L = min(float(np.hypot(*d)), UYL_+BAL_-1.); al = math.acos(np.clip((UYL_**2+L*L-BAL_**2)/(2*UYL_*L), -1, 1)); tu = math.atan2(d[0], d[1])-al; D = H_+UYL_*np.array((math.sin(tu), math.cos(tu))); s_ = math.atan2(A[0]-D[0], A[1]-D[1]); g = math.degrees(s_); return Bacak(H_, math.degrees(tu), g, g-e, 0., UYL_/UYL[0], BAL_/BAL[0])
    y, z = b(1254, p, 0.), b(1216, p+.5, 13.); y.k0, z.k0 = .55, .50; return y, z, ty
def ayak_x(p):                                             # yerdeki yakın ayağın bileği (adım boyunu ölçmek için)
    y, z, _ = poz(p); return y.B[0], z.B[0]
def kaydet(ad, C, A, C2, A2, T, k, mil, ek, cik=2.4):
    a2 = A2[..., None]*(A[..., None] > .02); C = C*(1-a2)+C2*a2; im = np.dstack([C*A[..., None], A]); im = cv2.resize(im, None, fx=cik/k, fy=cik/k, interpolation=cv2.INTER_AREA); al = im[..., 3:]; c = np.where(al > .004, im[..., :3]/np.maximum(al, .004), 0); im = (np.clip(np.dstack([c, al]), 0, 1)*255+.5).astype(np.uint8); ys, xs = np.where(im[..., 3] > 0); a, b, c_, d = ys.min(), ys.max()+1, xs.min(), xs.max()+1; im = im[a:b, c_:d]
    cv2.imwrite(f'{KLASOR}/{ad}.png', im, [cv2.IMWRITE_PNG_COMPRESSION, 7]); json.dump(dict(olcek=cik, x0=T.x0+float(c_)/cik, y0=T.y0+float(a)/cik, mil=list(mil), **ek), open(f'{KLASOR}/{ad}.json', 'w')); print(ad, im.shape, ek, flush=True)
def yap(i, k=4):
    p = i/N; y, z, ty = poz(p); P = Bos(1000, 2230, 1480, 2716, k); P.taban(); mz = bacak_boya(P, z, .20, 40); my = bacak_boya(P, y, 0., 0); s_ = math.sin(2*math.pi*p); me, uc = etek_boya(P, 0., 3*s_, ty, .012*s_, y, z)
    g = bula(cv2.warpAffine(me, np.float32([[1, 0, 2*k], [0, 1, 8*k]]), (P.w, P.h)), 4*k)*np.clip(np.maximum(mz, my)-me, 0, 1); P.T.C *= (1-.42*g)[..., None]; tum = np.maximum.reduce([mz, my, me]); P.A = P.genis(tum, 1.9); C, A = P.dokusu(7, .66)
    C2, A2 = camur_boya(P, 0., y, z, np.clip(np.maximum(mz, my)-me, 0, 1), me, uc); kaydet(f'sL_yuru_{i:02d}', C, A, C2, A2, P.T, k, (1262, 2690), dict(ty=float(ty), yakin=float(y.B[0]), uzak=float(z.B[0])))
# ---------- üst gövde: s_E_boya.ust ile aynı kurgu, eller ipsiz (bos) ya da ipli (bag). Eller ekibi parçayı yenilerse kendini yeniler.
UST = dict(sL_ust_bos='l_sinon_eller_bos', sL_ust_bag='l_sinon_eller')
def ust_yap(ad, k=4):
    import os
    from s_E_parca import yerles, ust_uste, coz
    el = UST[ad]; X0, Y0, w, h = 1062., 1952., 1480, 1640; yy, xx = np.mgrid[0:h, 0:w].astype(f32); X, Y = (xx+.5)/k+X0, (yy+.5)/k+Y0; T = Tuval(X0, Y0, X0+w/k, Y0+h/k, k)
    SOL = [(1112, 2150), (1122, 2200), (1125, 2226), (1133, 2246), (1147, 2260), (1168, 2269), (1190, 2277), (1210, 2286), (1230, 2297), (1250, 2290), (1262, 2262), (1240, 2200), (1180, 2150)]; SAG = [(1402, 2150), (1402, 2200), (1396, 2230), (1385, 2251), (1370, 2267), (1352, 2278), (1334, 2287), (1318, 2286), (1290, 2272), (1262, 2262), (1290, 2200), (1340, 2150)]; PEL = [(1100, 2130), (1100, 2212), (1130, 2208), (1158, 2190), (1190, 2186), (1222, 2194), (1262, 2244), (1284, 2242), (1312, 2226), (1330, 2196), (1392, 2180), (1404, 2130)]; EL = [(1200, 2272), (1204, 2300), (1212, 2324), (1236, 2334), (1262, 2332), (1268, 2346), (1290, 2345), (1294, 2330), (1314, 2326), (1332, 2302), (1336, 2282), (1312, 2262), (1262, 2240), (1222, 2260)]
    m = np.maximum.reduce([T.maske(q, y) for q, y in ((SOL, .5), (SAG, .5), (PEL, .5), (EL, 2.6))]); G = yerles('l_sinon_govde', k, X0, Y0, w, h, (1-yum(Y, 2196, 2222))[..., None]); e = yerles(el, k, X0, Y0, w, h, (m*yum(Y, 2146, 2172))[..., None]); p = yerles('p_sinon_govde', k, X0, Y0, w, h, (1-yum(Y, 2150, 2185))[..., None]); p *= np.maximum(1-yum(Y, 2085, 2120), np.clip(np.maximum(G[..., 3], e[..., 3])/255, 0, 1))[..., None]; im = np.clip(coz(ust_uste(ust_uste(G, e), p))+.5, 0, 255).astype(np.uint8)
    for u_, b in (('.png', cv2.imencode('.png', im)[1].tobytes()), ('.json', json.dumps(dict(olcek=k, x0=X0, y0=Y0, mil=[1262., 2322.], boyun=[1256., 2008.])).encode())): g = f'{KLASOR}/{ad}.{os.getpid()}.tmp'; open(g, 'wb').write(b); os.replace(g, f'{KLASOR}/{ad}{u_}')
    print(ad, im.shape)
def taze():
    import os
    t = lambda q: os.path.getmtime(f'{KLASOR}/{q}.png') if os.path.exists(f'{KLASOR}/{q}.png') else 0
    for ad, el in UST.items():
        if t(ad) < max(map(t, (el, 'p_sinon_govde', 'l_sinon_govde'))): ust_yap(ad)
if __name__ == '__main__':
    a = sys.argv[1:]
    if a == ['ust']: [ust_yap(q) for q in UST]
    elif a == ['olc']: [print(i, round(poz(i/N)[2], 1), *[round(v, 1) for v in ayak_x(i/N)]) for i in range(N)]
    else:
        for i in (map(int, a) if a else range(N)): t0 = time.time(); yap(i); print(round(time.time()-t0, 1), 'sn', flush=True)
