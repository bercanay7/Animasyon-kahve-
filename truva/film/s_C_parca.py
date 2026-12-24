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
        a = np.array([np.interp(v, L, T[:, 0]), np.interp(v, L, T[:, 1])]); ic = 1-abs(v-.5)*2; boy = (10+44*ic**.75)*(1. if kat == 0 else .62+.2*r.random())*(1+r.uniform(-.07, .07)); e = np.array([797.5+(a[0]-797.5)*(.42+.12*r.random())+r.uniform(-1.6, 1.6), a[1]+boy]); o = a*.45+e*.55+np.array([(a[0]-797.5)*.16+r.uniform(-1.2, 1.2), 0]); P = S_([a-(0, 1.2), o, e]); en = (2.7 if kat == 0 else 2.3)*k; g = r.uniform(.74, .93); W_ = np.array([.22, .80, 1., .88, .52, .07])*en
        firca(A, P, W_+1.15*k, (1, 1, 1), 1., 0, (.02, .1), 1, titre=.05); firca(C, P, W_+1.15*k, (.105, .085, .095), 1., 0, (.02, .1), 1, titre=.05); firca(C, P, W_, (g*1.0, g*.985, g*.985), 1., .10, (.02, .12), int(v*1000)+kat, titre=.10); q = S_([a+(.5, .5), o+(.55, 0), e*.93+a*.07+(.2, 0)]); firca(C, q, W_*.16, (.16, .13, .15), .85, .15, (.2, .4), int(v*999)+7, titre=.2)
    a = np.clip(A[..., 0], 0, 1); yy = (np.arange(h)/k+y0)[:, None]; im = np.dstack([np.clip(C, 0, 1)*255, a*255]).astype(np.uint8); im, X, Y = kirp(im, k, x0, y0); yaz('sC_sakal', im, k, X, Y, (797.5, 586.), kaynak='kendi çizim')
# ---------- düşman miğferi (önden, sorguçlu; göz delikleri açık): y_ogul1_ayakta koordinatı
def migfer():
    from at_firca import firca, egri, gurultu
    k = 12; x0, y0, x1, y1 = -56, 196, 34, 326; h, w = (y1-y0)*k, (x1-x0)*k; S_ = lambda P: (np.asarray(P, np.float64)-(x0, y0))*k; cx = -12.; ay = lambda P: [(2*cx-x, y) for x, y in P]
    dis = egri([(cx, 238), (cx-15, 241), (cx-25, 252), (cx-29.5, 268), (cx-30, 286), (cx-28, 302), (cx-22, 316), (cx-14, 322), (cx-8.5, 312), (cx-5.5, 303)], .1); dis = np.vstack([dis, np.array(ay(dis[::-1]))]); goz_ = egri([(cx-4.4, 289), (cx-8, 283.6), (cx-15, 281.8), (cx-21.4, 285.5), (cx-19, 291.6), (cx-11, 293.4), (cx-4.4, 289)], .1); al = np.zeros((h, w), np.uint8); P8 = lambda P: [np.round(S_(P)*16).astype(np.int32)]
    A = np.zeros((h, w, 3), f32); C = np.zeros((h, w, 3), f32)+np.array((.105, .085, .095), f32); r = np.random.default_rng(3)
    for i, a in enumerate(np.linspace(-1.18, 1.18, 31)):        # sorguç: kızıl at kılı, yelpaze
        b = 30-9*abs(a)**1.5+r.uniform(-1.5, 1.5); p = [(cx+13*a*.55, 243+5*abs(a)), (cx+(13+b*.55)*math.sin(a)*.95, 243-b*.55*math.cos(a*.8)+3*abs(a)), (cx+(12+b*1.02)*math.sin(a)*1.02, 246-b*1.12*math.cos(a*.9)+7*abs(a))]; g = r.uniform(.75, 1.15); W_ = np.array([2.6, 3.9, 1.0])*k; firca(A, S_(p), W_+1.5*k, (1, 1, 1), 1., 0, (0, .05), i); firca(C, S_(p), W_+1.5*k, (.09, .07, .10), 1., 0, (0, .05), i); firca(C, S_(p), W_*.8, np.array((.13, .10, .50))*g, 1., .15, (0, .1), i, titre=.1); firca(C, S_(np.array(p)+(.7, 0)), W_*.20, (.22, .28, .80), .8, .2, (.1, .3), i+50)
    m = np.zeros((h, w), np.uint8); cv2.fillPoly(m, P8(dis), 255, cv2.LINE_AA, 4); d = cv2.dilate(m, ell(int(1.7*k))); a_ = np.maximum(A[..., 0], d.astype(f32)/255); w_ = d.astype(f32)[..., None]/255; C = C*(1-w_)+np.array((.095, .075, .085), f32)*w_; w_ = m.astype(f32)[..., None]/255
    yy, xx = np.mgrid[0:h, 0:w].astype(f32); u, v = xx/k+x0, yy/k+y0; sh = np.clip(1.08-.030*np.abs(u-cx+7)-.0045*np.clip(v-262, 0, 99), .35, 1.1); n = np.clip(.62*sh+.10*gurultu(h, w, 30, 4)+.05*gurultu(h, w, 5, 5), 0, 1)[..., None]; G = np.where(n < .5, np.array((.10, .20, .32), f32)+(np.array((.32, .54, .69), f32)-np.array((.10, .20, .32), f32))*n/.5, np.array((.32, .54, .69), f32)+(np.array((.52, .78, .90), f32)-np.array((.32, .54, .69), f32))*(n-.5)/.5); C = C*(1-w_)+G*w_
    def cz(P, W_, a=.92, t=0, renk=(.10, .08, .09)): firca(C, S_(P), np.array(W_)*k, renk, a, .08, (.08, .3), t, titre=.12)
    for s_ in (-1, 1):
        f = lambda P: [(cx+s_*(x-cx), y) for x, y in P]
        for i in range(13): y = 247+i*2.6; b = 6+7*math.sin(i*.8)**2; e = 25*math.sqrt(max(.05, 1-((262-min(y, 262))/26)**2)); cz(f([(cx-e+.4, y), (cx-e+b*.6, y+1.2), (cx-e+b, y+3.2)]), [1.25, .8, .2], .85, i+s_*40)
        for i in range(9): y = 294+i*2.7; cz(f([(cx-28.5+i*.8, y), (cx-23+i*.5, y+1.2), (cx-19+i*.3, y+3.4)]), [1.1, .7, .2], .85, i+s_*60)
        cz(f([(cx-29, 277.5), (cx-20, 274.8), (cx-10, 275.6), (cx-3.6, 280.2)]), [1.5, 2.0, 2.0, 1.4], .95, 5); cz(f([(cx-29, 280.4), (cx-20, 277.8), (cx-10, 278.6)]), [.7, .9, .4], .8, 6); cz(f([(cx-3.6, 281), (cx-4.2, 292), (cx-4.9, 303)]), [1.6, 1.4, 1.2], .95, 8); cz(f([(cx-18, 305), (cx-14, 311), (cx-10, 313)]), [.4, .9, .3], .8, 9)
    cz([(cx, 240), (cx, 258), (cx, 278)], [2.0, 1.5, 1.0], .95, 11); cz([(cx+2.2, 243), (cx+2.2, 258), (cx+1.6, 276)], [.5, .8, .3], .8, 12, (.60, .86, .95)); cz([(cx-13, 246), (cx-18, 256), (cx-19, 268)], [.6, 2.2, .5], .55, 13, (.62, .88, .96))
    g = np.zeros((h, w), np.uint8); cv2.fillPoly(g, P8(goz_)+P8(ay(goz_)), 255, cv2.LINE_AA, 4); hal = cv2.dilate(g, ell(int(1.5*k))).astype(f32)[..., None]/255; C = C*(1-hal)+np.array((.075, .055, .065), f32)*hal; a_ = a_*(1-g.astype(f32)/255); im = np.dstack([np.clip(C, 0, 1)*255, a_*255]).astype(np.uint8); im, X, Y = kirp(im, k, x0, y0); yaz('sC_migfer', im, k, X, Y, (cx, 300), kaynak='kendi çizim')
# ---------- Aşil'in çadırı: altın çizgi
def cadir():
    import masal_arac as ma
    tv = ma.Tuval(700, 760, 2.2); r = np.random.default_rng(8); cx = 330.; R = lambda v: 24+176*v**1.55; ust, ete = 118., 372.; Y = lambda v: ust+(ete-ust)*v; dil = 12
    cat = lambda s, v: (cx+R(v)*math.sin(s), Y(v)+R(v)*.10*math.cos(s))       # s: -pi/2..pi/2 çatı dilimi
    sag = [cat(math.pi/2, v) for v in np.linspace(0, 1, 30)]; sol = [cat(-math.pi/2, v) for v in np.linspace(0, 1, 30)]; duv = lambda s, y: (cx+(200+26*(max(0., y-ete)/300)**1.3)*math.sin(s), y+(20+16*(y-ete)/300)*math.cos(s)); T = np.linspace(-math.pi/2, math.pi/2, dil+1); ALT = 668.
    tv.dolu(sol+[cat(s, 1) for s in np.linspace(-math.pi/2, math.pi/2, 30)]+sag[::-1]); tv.dolu([duv(s, ete-8) for s in np.linspace(-math.pi/2, math.pi/2, 30)]+[duv(s, ALT) for s in np.linspace(math.pi/2, -math.pi/2, 30)])
    for s in T: tv.cizgi([cat(s, v) for v in np.linspace(0, 1, 26)], 4.2 if abs(s) > 1.5 else 2.5, titre=.5, tohum=int(s*100)+300)
    for i in range(dil):                                # çatı dilimleri: biri dolu tarama, biri seyrek
        a, b = T[i], T[i+1]; m = 11 if i % 2 else 4
        for j in range(1, m): s = a+(b-a)*j/m; v0 = .30+.18*r.random() if i % 2 else .62+.2*r.random(); tv.cizgi([cat(s, v) for v in np.linspace(v0, .985, 16)], 1.9 if i % 2 else 1.3, titre=.3, tohum=i*20+j, uc=(.05, .5))
    for i in range(16):                                 # saçak dilleri
        a, b = [(-math.pi/2)+math.pi*q/16 for q in (i, i+1)]; p, q = duv(a, ete-6), duv(b, ete-6); o = ((p[0]+q[0])/2, (p[1]+q[1])/2+52); P = ma.egri([p, (p[0]*.88+o[0]*.12, p[1]*.45+o[1]*.55), o, (q[0]*.88+o[0]*.12, q[1]*.45+o[1]*.55), q], 30); tv.sil(np.vstack([P, [q, p]])); tv.cizgi(P, 3.2, titre=.3, tohum=i); tv.cizgi(P*[1, .82]+[0, .18*(ete+2)], 1.5, titre=.2, tohum=i+40); cv2.circle(tv.q, tuple(int(v*tv.k*tv.SS*16) for v in (o[0], o[1]-24)), int(5*tv.k*tv.SS*16), 255, -1, cv2.LINE_AA, 4)
    tv.cizgi([duv(s, ete-8) for s in np.linspace(-math.pi/2, math.pi/2, 40)], 4.2, titre=.3); tv.cizgi([duv(s, ete+1) for s in np.linspace(-math.pi/2, math.pi/2, 40)], 2.0, titre=.3)
    kap = lambda y, s: cx+s*(8+66*(max(0., y-ete-30)/(ALT-ete-30))**.8)              # kapı: iki yana toplanmış perde
    for s in T:
        if abs(s) > .30: tv.cizgi([duv(s, y) for y in np.linspace(ete+42, ALT, 20)], 4.0 if abs(s) > 1.5 else 2.3, titre=.5, tohum=int(s*70)+900)
    for i in range(dil):
        a, b = T[i], T[i+1]
        if abs(a+b)/2 < .30: continue
        m = 10 if i % 2 else 3
        for j in range(1, m): s = a+(b-a)*j/m; y0_ = ete+60+r.uniform(0, 70 if i % 2 else 150); tv.cizgi([duv(s, y) for y in np.linspace(y0_, ALT-3, 12)], 1.7 if i % 2 else 1.2, titre=.3, tohum=i*30+j+500, uc=(.05, .6))
    ic = [(kap(y, -1), y) for y in np.linspace(ete+34, ALT+17, 24)]+[(kap(y, 1), y) for y in np.linspace(ALT+17, ete+34, 24)]; tv.sil(ic)
    for s in (-1, 1):
        tv.cizgi([(kap(y, s), y) for y in np.linspace(ete+34, ALT+17, 24)], 4.0, titre=.4)
        for j in range(1, 7): tv.cizgi([(cx+s*(8+(66+j*9-26*math.sin(math.pi*u)*(j/7))*u**.8), ete+34+(ALT+12-ete-34)*u) for u in np.linspace(.12+.05*j, 1, 18)], 1.8, titre=.3, tohum=j+s*9+70, uc=(.05, .5))
        tv.cizgi(ma.egri([(cx+s*44, 560), (cx+s*62, 552), (cx+s*92, 558)], 14), 5., titre=.2)
    for j in range(9): u = (j+.5)/9; y = ete+70+u*(ALT-ete-66); tv.cizgi([(cx-(8+60*u**.8)*.82, y), (cx+(8+60*u**.8)*(.1+.5*r.random()), y+3)], 1.3, a=.9, tohum=j)      # içerinin karanlığı
    tv.cizgi([(cx, 62), (cx, ust+4)], 6.5, uc=(.8, 1)); cv2.circle(tv.q, tuple(int(v*tv.k*tv.SS*16) for v in (cx, 60)), int(11*tv.k*tv.SS*16), 255, -1, cv2.LINE_AA, 4); F = ma.egri([(cx+4, 74), (cx+60, 58), (cx+110, 84), (cx+176, 62)], 40); G_ = ma.egri([(cx+4, 116), (cx+58, 100), (cx+106, 122), (cx+176, 62)], 40); tv.cizgi(F, 3.4); tv.cizgi(G_, 3.4)
    for j in range(1, 12): u = j/12; p, q = F[int(u*(len(F)-1))], G_[int(u*(len(G_)-1))]; tv.cizgi([p, q], 1.5)
    K_ = (540., 604.); tv.cizgi([(474, 690), (604, 398)], 6., uc=(.9, .6)); tv.cizgi(ma.egri([(604, 398), (600, 368), (622, 342), (624, 372), (604, 398)], 20), 3.6)      # mızrak ve kalkan
    tv.sil([(K_[0]+84*math.cos(a), K_[1]+88*math.sin(a)) for a in np.linspace(0, 2*math.pi, 40)]); tv.dolu([(K_[0]+84*math.cos(a), K_[1]+88*math.sin(a)) for a in np.linspace(0, 2*math.pi, 40)])
    for q, wd in ((84, 5.), (70, 2.2), (44, 2.6), (14, 4.)): tv.cizgi([(K_[0]+q*math.cos(a), K_[1]+q*1.05*math.sin(a)) for a in np.linspace(0, 2*math.pi, 60)], wd, uc=(1, 1))
    for i in range(40): a = 2*math.pi*i/40; tv.cizgi([(K_[0]+48*math.cos(a), K_[1]+50*math.sin(a)), (K_[0]+66*math.cos(a), K_[1]+69*math.sin(a))], 1.6 if i % 2 else 3.)
    for i in range(9): a = 2*math.pi*i/9-.3; tv.cizgi([(K_[0]+15*math.cos(a), K_[1]+16*math.sin(a)), (K_[0]+40*math.cos(a+.12), K_[1]+42*math.sin(a+.12))], np.array([5., 3., 1.]))
    for s, x in ((-1, 38), (1, 668)): tv.cizgi(ma.egri([duv(s*math.pi/2, ete-4), ((duv(s*math.pi/2, ete)[0]+x)/2, 540), (x, 694)], 20), 2.4); tv.cizgi([(x-s*6, 676), (x+s*4, 706)], 7.)
    for i in range(46): x = r.uniform(20, 680); y = 690+r.uniform(-2, 46)*(1-abs(x-350)/420); b = r.uniform(18, 70); tv.cizgi([(x-b/2, y), (x+b/2, y+r.uniform(-2, 2))], 1.5, uc=(.1, .1), tohum=i)
    ma.kaydet('sC_cadir', tv, (38, 700), (cx+176, 62), mil=(cx, 690))
# ---------- kapının parmaklığı: 156v kemerine göre (110 x 150 birim), dişlerin ucu mil
def parmaklik():
    from at_firca import firca, gurultu
    k = 10; w, h = 1120, 1560; C = np.zeros((h, w, 3), f32); A = np.zeros((h, w, 3), f32); n = np.clip(.52+.20*gurultu(h, w, 60, 3)+.16*gurultu(h, w, 9, 4), 0, 1)[..., None]; r = np.random.default_rng(6); G = np.where(n < .5, np.array((.12, .22, .34), f32)+(np.array((.33, .55, .69), f32)-np.array((.12, .22, .34), f32))*n/.5, np.array((.33, .55, .69), f32)+(np.array((.54, .78, .89), f32)-np.array((.33, .55, .69), f32))*(n-.5)/.5)
    def cubuk(P, en, t):
        m = np.zeros((h, w, 3), f32); firca(m, P, en+16, (1, 1, 1), 1., 0, (0, 0), t, titre=.05); C[:] = C*(1-m)+np.array((.075, .060, .070), f32)*m; A[:] = np.maximum(A, m); q = np.zeros((h, w, 3), f32); firca(q, P, en, (1, 1, 1), 1., 0, (0, 0), t+1, titre=.06); C[:] = C*(1-q)+G*q; d = np.array(P[-1], float)-np.array(P[0], float); d /= np.hypot(*d); N = np.array((-d[1], d[0])); L = np.hypot(*(np.array(P[-1], float)-np.array(P[0], float))); firca(C, np.array(P)+N*en*.33*(1 if d[1] > d[0] else -1), en*.16, (.10, .13, .20), .75, .3, (.1, .1), t+2, titre=.3); firca(C, np.array(P)-N*en*.28*(1 if d[1] > d[0] else -1), en*.14, (.62, .84, .94), .7, .4, (.2, .2), t+3, titre=.3)
        for i in range(int(L/19)): u = (i+.5)/int(L/19); c = np.array(P[0])+d*L*u; b = en*(.20+.25*r.random()); firca(C, [c+N*en*.42, c+N*(en*.42-b)+d*4], [3.4, 1.], (.10, .10, .14), .8, .2, (0, .4), int(t*31+i))
    X = [90+i*157 for i in range(7)]; Y = [70+i*215 for i in range(7)]
    for i, y in enumerate(Y): cubuk([(-20, y), (w*.5, y+r.uniform(-5, 5)), (w+20, y+r.uniform(-4, 4))], 30, 10+i*7)
    for i, x in enumerate(X):
        cubuk([(x, -20), (x+r.uniform(-4, 4), h*.5), (x, h-150)], 34, 80+i*7)
        for y in Y: cv2.circle(C, (int(x*8), int((y+1)*8)), int(12.5*8), (.075, .06, .07), -1, cv2.LINE_AA, 3); cv2.circle(C, (int((x-1.5)*8), int((y-1)*8)), int(9*8), (.42, .66, .80), -1, cv2.LINE_AA, 3); cv2.circle(C, (int((x-4)*8), int((y-4)*8)), int(3.4*8), (.78, .93, .98), -1, cv2.LINE_AA, 3)
        uc = np.array([(x-30, h-160), (x+30, h-160), (x+21, h-105), (x, h-14), (x-21, h-105)]); m = np.zeros((h, w), np.uint8); cv2.fillPoly(m, [np.round((uc+(uc-uc.mean(0))*.24)*8).astype(np.int32)], 255, cv2.LINE_AA, 3); m = m.astype(f32)[..., None]/255; C = C*(1-m)+np.array((.075, .06, .07), f32)*m; A = np.maximum(A, m); m = np.zeros((h, w), np.uint8); cv2.fillPoly(m, [np.round(uc*8).astype(np.int32)], 255, cv2.LINE_AA, 3); m = m.astype(f32)[..., None]/255; C = C*(1-m)+G*1.05*m; firca(C, [(x+9, h-150), (x+7, h-100), (x+1, h-40)], [7, 6, 1.], (.10, .13, .20), .8, .2, (.1, .2), i); firca(C, [(x-9, h-150), (x-7, h-100), (x-1, h-45)], [5, 4, 1.], (.66, .87, .95), .7, .3, (.1, .2), i+9)
    im = np.dstack([np.clip(C, 0, 1)*255, np.clip(A[..., 0], 0, 1)*255]).astype(np.uint8); yaz('sC_parmaklik', im, k, 0, 0, (w/2/k, (h-14)/k), kaynak='kendi çizim')
# ---------- C05: atın çevresine çizilen altın kapı (levha dünyası; açıklık x 1290..2450, tepe 2060)
def kemer():
    import masal_arac as ma
    X0, Y0 = 1000, 1800; tv = ma.Tuval(1740, 1700, 1.1); r = np.random.default_rng(3); cx, R, sy = 1870-X0, 585., 2640-Y0; B = 150.; T = lambda P: P
    yay_ = lambda q, n=60, a0=math.pi, a1=2*math.pi: [(cx+q*math.cos(a), sy+q*math.sin(a)) for a in np.linspace(a0, a1, n)]
    tv.cizgi([(cx-R, 1600)]+yay_(R)+[(cx+R, 1600)], 9., titre=.4); tv.cizgi([(cx-R-B, 1600)]+yay_(R+B)+[(cx+R+B, 1600)], 11., titre=.4); tv.cizgi(yay_(R+16), 3.); tv.cizgi(yay_(R+B-14), 3.)
    n = 19
    for i in range(n+1):                                # kemer taşları
        a = math.pi+math.pi*i/n; tv.cizgi([(cx+q*math.cos(a), sy+q*math.sin(a)) for q in (R, R+B)], 6., titre=.4, tohum=i, uc=(1, 1))
        if i < n:
            for j in range(1, 9): b = a+math.pi/n*j/9; L = R+B-10-r.uniform(20, 95)*(1.3-j/9); tv.cizgi([(cx+q*math.cos(b), sy+q*math.sin(b)) for q in (R+B-10, L)], 2.6, titre=.3, tohum=i*9+j, uc=(.9, .1))
    for s in (-1, 1):                                   # ayaklar: tuğla sırası
        y = sy; k = 0
        while y < 1600:
            h = 82+r.uniform(-8, 8); a, b = cx+s*R, cx+s*(R+B); tv.cizgi([(a, y+h), (b, y+h)], 5.5, titre=.4, tohum=k, uc=(1, 1)); m = a+(b-a)*(.36 if k % 2 else .66); tv.cizgi([(m, y), (m, y+h)], 5., titre=.4, tohum=k+5, uc=(1, 1))
            for j in range(9): x = min(a, b)+8+r.uniform(0, B-16); tv.cizgi([(x, y+h-4), (x+8, y+h-4-r.uniform(14, 46))], 2.4, tohum=j, uc=(.9, .1))
            y += h; k += 1
        D = [(cx+s*(R+B), y_) for y_ in (sy-430, 1600)]
        for y_ in np.arange(sy-520, 1600, 74):          # duvarın tuğlaları, dışa doğru seyrelir
            for j in range(2): x = cx+s*(R+B+22+j*92+r.uniform(-14, 14)); w = r.uniform(44, 84); tv.cizgi([(x, y_+34), (x, y_), (x+s*w, y_+r.uniform(-2, 2)), (x+s*w, y_+34)], 3.0, tohum=int(y_)+j, uc=(.3, .3))
    for i in range(11):                                 # yukarıda bekleyen parmaklık dişleri
        x = cx-R+R*2*(i+.5)/11; y0 = sy-math.sqrt(max(0, R*R-(x-cx)**2)); y1 = sy-R+150
        if y1 < y0+20: continue
        tv.cizgi([(x-9, y0+4), (x-9, y1-46)], 5., uc=(1, 1)); tv.cizgi([(x+9, y0+4), (x+9, y1-46)], 5., uc=(1, 1)); tv.cizgi([(x-20, y1-50), (x, y1), (x+20, y1-50), (x-20, y1-50)], 5., uc=(1, 1)); tv.dolu([(x-20, y1-50), (x, y1), (x+20, y1-50)]); tv.dolu([(x-11, y0), (x+11, y0), (x+11, y1-46), (x-11, y1-46)])
    w = math.sqrt(max(0, R*R-(R-70)**2)); tv.cizgi([(cx-w, sy-R+70), (cx+w, sy-R+70)], 7., uc=(1, 1)); tv.cizgi([(cx-w-6, sy-R+82), (cx+w+6, sy-R+82)], 4., uc=(1, 1))
    tv.dolu([(cx-R, 1600)]+yay_(R)+[(cx+R, 1600), (cx+R+B, 1600)]+yay_(R+B)[::-1]+[(cx-R-B, 1600)])
    ma.kaydet('sC_kemer', tv, (cx-R-B/2, 1590), (cx+R+B/2, 1590), x0=X0, y0=Y0, mil=(cx, 1590))
def el20():
    """karşı çıkan adam: beyaz eli beyaz atta kaybolmasın diye turuncu manşet ve koyu kontur (l_kisi_20'nin eşi; baş aynı)"""
    import shutil
    j = json.load(open(f'{KLASOR}/l_kisi_20.json')); im = cv2.imread(f'{KLASOR}/l_kisi_20.png', -1); k, x0, y0 = int(j['olcek']), j['x0'], j['y0']; pad = 10*k; im = cv2.copyMakeBorder(im, 0, 0, pad, 0, cv2.BORDER_CONSTANT, value=(0, 0, 0, 0)); x0 -= 10; P = lambda q: np.round((np.array(q, float)-(x0, y0))*k*16).astype(np.int32)
    C = im[..., :3].astype(np.float32)/255; A = im[..., 3].astype(np.float32)/255; h, w = A.shape; b = np.zeros((h, w), np.uint8); cv2.fillPoly(b, [P([(2790, 3185), (2899, 3185), (2899, 3258), (2884, 3318), (2790, 3318)])], 255, cv2.LINE_AA, 4); el_ = A*(b > 0)
    g = cv2.dilate((el_*255).astype(np.uint8), cv2.getStructuringElement(cv2.MORPH_ELLIPSE, (int(9*k)|1, int(9*k)|1))); g = cv2.GaussianBlur(g, (0, 0), 1.2).astype(np.float32)/255; ek = np.clip(g-A, 0, 1); ink = np.array((.055, .045, .065), np.float32); C = C*(A/np.maximum(A+ek, 1e-3))[..., None]+ink*(ek/np.maximum(A+ek, 1e-3))[..., None]; A = np.clip(A+ek, 0, 1)
    def kat(q, renk): m = np.zeros((h, w), np.uint8); cv2.fillPoly(m, [P(q)], 255, cv2.LINE_AA, 4); m = m.astype(np.float32)/255; C[:] = C*(1-m[..., None])+np.array(renk, np.float32)*m[..., None]; A[:] = np.maximum(A, m)
    kat([(2886, 3246), (2917, 3257), (2904, 3322), (2872, 3311)], ink); kat([(2890, 3251), (2912, 3259), (2900, 3316), (2877, 3308)], (.085, .32, .80)); kat([(2893, 3253), (2899, 3255), (2886, 3311), (2880, 3309)], (.30, .62, .93))
    for i in range(9): u = (i+.5)/9; kat([(2899-13*u, 3257+55*u), (2910-13*u, 3260+55*u), (2910-13*u, 3262+55*u), (2899-13*u, 3260+55*u)], (.05, .15, .42))
    cv2.imwrite(f'{KLASOR}/sC_kisi_20.png', np.dstack([C*255, A*255]).clip(0, 255).astype(np.uint8), [cv2.IMWRITE_PNG_COMPRESSION, 6]); json.dump({**j, 'x0': x0}, open(f'{KLASOR}/sC_kisi_20.json', 'w')); [shutil.copy(f'{KLASOR}/l_kisi_20_bas.{u}', f'{KLASOR}/sC_kisi_20_bas.{u}') for u in ('png', 'json')]; print('sC_kisi_20', A.shape)
if __name__ == '__main__':
    for a in sys.argv[1:]: globals()[a]()
