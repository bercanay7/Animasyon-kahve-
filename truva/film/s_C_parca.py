"""C (Kumsal) sahnesinin kendi parçaları: python s_C_parca.py bulut bacak sur cadir migfer [...]  -> ../parca/sC_*.png/.json (sur: VERI/sahne_C/sur_*.npy)
  bulut   156v'nin bulut kümesi üç kesik: sC_bulut_1 (sağ, tombul), sC_bulut_2 (orta), sC_bulut_3 (sol, uzun): dev atın başının önünden ve ardından geçer
  bacak   gerçek levhadaki atın ön ve arka toynakları 4x (at_temiz): 'Kumsalda bir at' yakın planı; l_at'ın üstüne aynı mille konur
  sur     surun yakın plan taşı (kendi dünyası 1 birim = 1080p'de 1 px): boş hâli, on çentikli hâli, çentik sırası
  cadir   altın çizgiyle Aşil'in çadırı (m_ parçaları gibi masal.ciz ile çizilir)
  migfer  kampta unutulmuş miğfer (k_asker_1'den)"""
import sys, os, json, math, numpy as np, cv2
cv2.setNumThreads(1)
from motor import levha, KLASOR, VERI
f32 = np.float32; CIK = f'{VERI}/sahne_C'; os.makedirs(CIK, exist_ok=True)
def sg(x, a, b): u = np.clip((np.asarray(x, f32)-a)/(b-a), 0, 1); return u*u*(3-2*u)
def yaz(ad, im, k, x0, y0, mil, **ek): cv2.imwrite(f'{KLASOR}/{ad}.png', im, [cv2.IMWRITE_PNG_COMPRESSION, 6]); json.dump(dict(olcek=k, x0=float(x0), y0=float(y0), mil=[float(v) for v in mil], **ek), open(f'{KLASOR}/{ad}.json', 'w')); print(ad, im.shape, mil)
def cokgen(h, w, P, k, x0, y0, tuy=0.):
    m = np.zeros((h, w), np.uint8); cv2.fillPoly(m, [np.round((np.asarray(P, np.float64)-(x0, y0))*k*16).astype(np.int32)], 255, cv2.LINE_AA, 4); m = m.astype(f32)/255; return cv2.GaussianBlur(m, (0, 0), tuy*k) if tuy else m
def kirp(im, k, x0, y0, pay=3): ys, xs = np.where(im[..., 3] > 6); a, b, c, d = max(0, xs.min()-pay), max(0, ys.min()-pay), xs.max()+pay, ys.max()+pay; return im[b:d, a:c], x0+a/k, y0+b/k
def ell(r): return cv2.getStructuringElement(cv2.MORPH_ELLIPSE, (2*r+1,)*2)
# ---------- bulutlar
def bulut():
    k = 4; A = np.ascontiguousarray(np.asarray(levha('156v_z').d[0][3][:215*k, :430*k])); B, R = A[..., 0].astype(f32), A[..., 2].astype(f32); m = np.maximum(1-sg(B-R, 40, 80), sg(R, 95, 130)); b = (m > .5).astype(np.uint8); b[int(186*k):, 170*k:216*k] = 0; b[int(150*k):, :int(126*k)] = 0; b = cv2.morphologyEx(b, cv2.MORPH_CLOSE, ell(9))
    for ad, p, mil in (('sC_bulut', [(-2, -2), (432, -2), (432, 212), (-2, 212)], (215, 100)), ('sC_bulut_1', [(284, 18), (300, 10), (430, 10), (430, 206), (296, 206), (280, 170), (276, 120), (282, 60)], (345, 110))):
        q = (b*(cokgen(*b.shape, p, k, 0, 0) > .5)).astype(np.uint8); n, lab, st, _ = cv2.connectedComponentsWithStats(q); q = (lab == 1+int(np.argmax(st[1:, 4]))).astype(np.uint8); d = cv2.floodFill(cv2.copyMakeBorder(q, 1, 1, 1, 1, cv2.BORDER_CONSTANT), None, (0, 0), 2)[1][1:-1, 1:-1]; a = sg(cv2.GaussianBlur((d != 2).astype(f32), (0, 0), 1.8), .40, .85); im = np.dstack([A.astype(f32), a*255]).astype(np.uint8); im, x0, y0 = kirp(im, k, 0, 0); yaz(ad, im, k, x0, y0, mil)
# ---------- toynaklar
def bacak():
    X0, Y0, k = 1330, 2100, 4; A = np.load(f'{VERI}/at_is/at_temiz.npy', mmap_mode='r'); M = np.load(f'{VERI}/at_is/at_m4.npy', mmap_mode='r'); x0, y0, x1, y1 = 1440, 3330, 2170, 3950; sl = (slice((y0-Y0)*k, (y1-Y0)*k), slice((x0-X0)*k, (x1-X0)*k)); C = np.ascontiguousarray(A[sl]); m = np.ascontiguousarray(M[sl]); a = sg(cv2.GaussianBlur((m > 0).astype(f32), (0, 0), 2.4), .42, .92); yy = np.arange(a.shape[0], dtype=f32)[:, None]/k; a = a*sg(yy, 0, 70); a8 = (a*255+.5).astype(np.uint8); im = np.dstack([C, a8]); im, x0, y0 = kirp(im, k, x0, y0); yaz('sC_bacak', im, k, x0, y0, (1800, 3870), kaynak='levha')
# ---------- sur taşı: kendi dünyası 2800x1560 (1 birim = 1080p'de 1 px)
CENTIK = [((520, 398), (512, 664)), ((588, 392), (584, 668)), ((655, 401), (657, 660)), ((722, 394), (728, 671)), ((462, 632), (782, 428)), ((906, 396), (900, 662)), ((974, 401), (972, 669)), ((1041, 393), (1046, 664)), ((1108, 399), (1112, 660)), ((846, 640), (1172, 420))]
def sur():
    from at_firca import firca, gurultu
    w, h = 2800, 1560; r = np.random.default_rng(5); PL, AL0, AL1, AL2 = [np.array(q, f32) for q in ((.170, .118, .208), (.16, .28, .40), (.35, .55, .69), (.55, .78, .89))]
    C = PL*(1+.13*gurultu(h, w, 420, 1)+.07*gurultu(h, w, 80, 2)+.045*gurultu(h, w, 5, 3))[..., None]; hucre = np.zeros((h, w), np.uint8); Y = [-70, 196, 860, 1146, 1412, 1640]; X = [[-80, 300, 760, 1130, 1610, 2030, 2460, 2900], [-140, 336, 1772, 2290, 2900], [-60, 420, 840, 1390, 1800, 2240, 2900], [-80, 250, 700, 1180, 1540, 2010, 2500, 2900], [-60, 480, 900, 1400, 1900, 2400, 2900]]; T = []
    for j, (a, b) in enumerate(zip(Y, Y[1:])):          # taşlar: köşeleri yuvarlak, kenarı titrek
        for c, d in zip(X[j], X[j][1:]):
            g = 11; x0, y0, x1, y1 = c+g, a+g, d-g, b-g; R = 26+r.integers(0, 22); P = []
            for cx, cy, th in ((x1-R, y0+R, -90), (x1-R, y1-R, 0), (x0+R, y1-R, 90), (x0+R, y0+R, 180)): P += [(cx+R*math.cos(math.radians(th+q)), cy+R*math.sin(math.radians(th+q))) for q in np.linspace(0, 90, 8)]
            P = np.array(P); n = len(P); Q = [];
            for i in range(n): p, q = P[i], P[(i+1) % n]; m = max(1, int(np.hypot(*(q-p))/16)); Q += [p+(q-p)*u/m for u in range(m)]
            Q = np.array(Q); f = cv2.GaussianBlur(np.tile(r.normal(size=(len(Q), 2)), (3, 1)).astype(f32), (1, 0), sigmaX=.1, sigmaY=5.5)[len(Q):2*len(Q)]*22; Q = Q+f; T.append((j, x0, y0, x1, y1)); cv2.fillPoly(hucre, [np.round(Q*8).astype(np.int32)], 255, cv2.LINE_AA, 3)
    e = cv2.GaussianBlur(hucre.astype(f32)/255, (0, 0), 2.2)+.10*gurultu(h, w, 7, 8)+.05*gurultu(h, w, 2.2, 9); harc = 1-sg(e, .42, .58)          # harç = altın
    ic = cv2.GaussianBlur(hucre.astype(f32)/255, (0, 0), 26); yy, xx = np.mgrid[0:h, 0:w].astype(f32); dx, dy = cv2.Sobel(ic, cv2.CV_32F, 1, 0), cv2.Sobel(ic, cv2.CV_32F, 0, 1); C *= np.clip(1-(1-ic)*.55+np.clip(dx*.8+dy*1.0, -.05, .05)*3.2, .3, 1.4)[..., None]      # taşın kabarması
    for i in range(1500): x, y = r.uniform(0, w), r.uniform(0, h); L = r.uniform(5, 26); firca(C, [(x, y), (x+L, y+r.uniform(-2, 2))], r.uniform(1.2, 3.4), (.17, .13, .40) if r.random() < .75 else (.10, .06, .12), r.uniform(.25, .7), .2, (.4, .4), i)      # kızıl kırıntı
    for j, x0, y0, x1, y1 in T:                         # alt ve sağ kenarda usta taraması
        if x1-x0 > 1200: s = np.arange(x0+60, x1-40, 21); s = s[(s > x0+930)]
        else: s = np.arange(x0+22, x1-10, 17+4*((j+int(x0)) % 3))
        for i, x in enumerate(s):
            b = (26+58*abs(math.sin(i*.37+x0*.01))+r.uniform(-8, 14))*(1.25 if x1-x0 < 1200 else .8); firca(C, [(x, y1-9), (x-b*.16, y1-9-b*.5), (x-b*.42, y1-9-b)], [4.2, 3.6, 1.0], AL1*r.uniform(.72, .95), .85, .35, (.05, .5), int(x*3+y0))
        if x1-x0 < 1200:
            for i, y in enumerate(np.arange(y0+30, y1-20, 19)): b = 20+34*abs(math.sin(i*.5+x0)); firca(C, [(x1-8, y), (x1-8-b, y+b*.22)], [3.8, 1.], AL1*r.uniform(.7, .9), .8, .35, (.05, .5), int(y*5+x0))
    n = .5+.24*gurultu(h, w, 150, 12)+.20*gurultu(h, w, 22, 13)+.13*gurultu(h, w, 3.2, 14); n = np.clip(n, 0, 1)[..., None]; G = np.where(n < .5, AL0+(AL1-AL0)*n/.5, AL1+(AL2-AL1)*(n-.5)/.5); kur = sg(gurultu(h, w, 4.5, 15)+.35*gurultu(h, w, 40, 16), 1.5, 2.3); C = C*(1-harc[..., None])+G*harc[..., None]*(1-.55*kur[..., None])
    kn = cv2.GaussianBlur(harc, (0, 0), 3.2)-cv2.GaussianBlur(np.roll(harc, (4, 5), (0, 1)), (0, 0), 3.2); C *= (1-.75*np.clip(-kn, 0, 1)*(1-harc))[..., None]                                    # harcın taşa düşen gölgesi
    for i in range(260): x, y = r.uniform(0, w), r.uniform(0, h); cv2.circle(C, (int(x*8), int(y*8)), int(r.uniform(5, 13)), (.72, .74, .78), -1, cv2.LINE_AA, 3)
    # taşın kopuk köşeleri, eski çizikler
    for x, y, a_, L in ((392, 250, .5, 90), (1700, 270, 2.5, 110), (1690, 800, -.7, 120), (420, 790, -.4, 80), (1330, 260, .3, 130)): firca(C, [(x, y), (x+L*.5*math.cos(a_), y+L*.5*math.sin(a_)+6), (x+L*math.cos(a_), y+L*math.sin(a_))], [1., 3.2, 1.], AL1*.8, .7, .4, (.3, .3), int(x))
    C = np.clip(C, 0, 1); D = C.copy(); I = np.zeros((h, w), np.uint8)
    for i, (p, q) in enumerate(CENTIK):                 # çentik: koyu oyuk, taze altın yüz, keskin ışık
        p, q = np.array(p, float), np.array(q, float); d = q-p; L = np.hypot(*d); d /= L; N = np.array((-d[1], d[0])); o = p+d*L*.5+N*r.uniform(-4, 4); W_ = np.array([7, 21, 24, 22, 17, 5.]); E0 = D.copy(); sag = np.array((3.6, 1.4)); K_ = lambda P, ww, c, a, t: firca(D, P, ww, c, a, .12, (.06, .08), i*7+t, titre=.16)
        K_([p-sag*1.4, o-sag*1.4, q-sag*1.4], W_*1.42, (.055, .035, .060), .95, 1); K_([p, o, q], W_, (.27, .47, .62), 1., 2); K_([p+sag, o+sag, q+sag], W_*.52, (.50, .78, .92), .95, 3); K_([p-sag*.9, o-sag*.9, q-sag*.9], W_*.30, (.09, .15, .24), .9, 4)
        for u in range(9): c_ = p+(d*r.uniform(-.02, .10)+N*r.uniform(-.07, .07))*L; firca(D, [c_, c_+r.uniform(-9, 9, 2)], r.uniform(2, 5), (.42, .68, .82), .8, .1, (.3, .3), i*31+u)
        m = np.abs(D-E0).sum(2) > .012; I[m & (I == 0)] = i+1
        if i in (4, 9): I[m & (I < i+1) & (np.abs(D-E0).sum(2) > .05)] = i+1
    # kesişen yerlerde önceki çentik kendi hâliyle görünsün diye her adımın kendisi saklanır
    X0, Y0, X1, Y1 = 420, 350, 1230, 720; np.save(f'{CIK}/sur_0.npy', (C*255+.5).astype(np.uint8)); np.save(f'{CIK}/sur_1.npy', (D*255+.5).astype(np.uint8)); np.save(f'{CIK}/sur_i.npy', I); cv2.imwrite(f'{CIK}/sur.jpg', cv2.resize((D*255).astype(np.uint8), None, fx=.6, fy=.6, interpolation=cv2.INTER_AREA), [1, 92]); print('sur', D.shape)
# ---------- bekçinin sakalı (on yılda uzar): k_truvali_7 / sC_bekci koordinatı; uzama = koy(..., sy=0..1)
def sakal():
    from at_firca import firca, egri
    k = 16; x0, y0, x1, y1 = 764, 564, 822, 652; h, w = int((y1-y0)*k), int((x1-x0)*k); C = np.zeros((h, w, 3), f32)+np.array((.80, .80, .80), f32); A = np.zeros((h, w, 3), f32); r = np.random.default_rng(4); T = egri([(775.2, 571.5), (777.6, 578), (781.6, 583.6), (786.5, 587.2), (792, 588.8), (797.5, 589.6), (802.5, 588.2), (806.6, 583.2), (808.6, 576)], .05); L = np.r_[0, np.cumsum(np.hypot(*np.diff(T, axis=0).T))]; L /= L[-1]
    u = np.r_[np.linspace(.0, 1., 25), np.linspace(.03, .97, 19)]; sira = [(0, v) for v in u[:25]]+[(1, v) for v in u[25:]]; S_ = lambda P: (np.asarray(P, np.float64)-(x0, y0))*k
    for kat, v in sorted(sira, key=lambda q: (q[0], -abs(q[1]-.5))):
        a = np.array([np.interp(v, L, T[:, 0]), np.interp(v, L, T[:, 1])]); ic = 1-abs(v-.5)*2; boy = (10+44*ic**.75)*(1. if kat == 0 else .62+.2*r.random())*(1+r.uniform(-.07, .07)); e = np.array([797.5+(a[0]-797.5)*(.42+.12*r.random())+r.uniform(-1.6, 1.6), a[1]+boy]); o = a*.45+e*.55+np.array([(a[0]-797.5)*.16+r.uniform(-1.2, 1.2), 0]); P = S_([a-(0, 1.2), o, e]); en = (2.7 if kat == 0 else 2.3)*k; g = r.uniform(.74, .93); W_ = np.array([.75, 1., .9, .55, .08])*en
        firca(A, P, W_+1.15*k, (1, 1, 1), 1., 0, (.02, .1), 1, titre=.05); firca(C, P, W_+1.15*k, (.105, .085, .095), 1., 0, (.02, .1), 1, titre=.05); firca(C, P, W_, (g*1.0, g*.985, g*.985), 1., .10, (.02, .12), int(v*1000)+kat, titre=.10); q = S_([a+(.5, .5), o+(.55, 0), e*.93+a*.07+(.2, 0)]); firca(C, q, W_*.16, (.16, .13, .15), .85, .15, (.2, .4), int(v*999)+7, titre=.2)
    a = np.clip(A[..., 0], 0, 1); yy = (np.arange(h)/k+y0)[:, None]; im = np.dstack([np.clip(C, 0, 1)*255, a*255]).astype(np.uint8); im, X, Y = kirp(im, k, x0, y0); yaz('sC_sakal', im, k, X, Y, (797.5, 586.), kaynak='kendi çizim')
if __name__ == '__main__':
    for a in sys.argv[1:]: globals()[a]()
