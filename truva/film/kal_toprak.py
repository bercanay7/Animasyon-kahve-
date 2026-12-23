"""Çiçekli koyu yeşil toprak: python kal_toprak.py kaynak | zemin | cicek
kaynak: özgün topraktan çiçekleri siler (dikiş parçaları için). zemin: çiçeksiz çizgili zemini dikerek büyütür. cicek: gerçek çiçek ve otları serper."""
import sys, time
from kal_sus import *; import kal_bolge as B; from kal_zemin import kesit, genis
X0, Y0, X1, Y1 = 700, 1740, 3726, 4066; k = 4
KUTU = [(2384, 2548, 3000, 2900), (3440, 2452, 3716, 2862), (1732, 3280, 1948, 3734), (1012, 2236, 1110, 2676)]
EK_DELIK = [P("1126,2240 1230,2170 2716,1990 2716,2470 2560,2512 2470,2530 2400,2580 2330,2630 2200,2640 1500,2640 1330,2520 1200,2470 1126,2470"), P("700,1926 1012,1926 1012,2700 700,2700"), P("756,2690 1262,2690 1272,2830 1360,3020 1420,3200 1400,3300 1400,3740 1380,3850 1300,3880 990,3880 940,3760 800,3700 756,3500"), P("760,2690 1262,2690 1268,2760 1268,3200 760,3200"),
    P("1000,2700 1110,2690 1110,2880 1040,2870"), P("2396,2985 2700,3010 2960,2972 3130,2990 3420,2900 3560,2960 3640,3090 3690,3200 3700,3640 3640,3700 3560,3760 3520,3925 3320,3925 3300,3760 3180,3745 3100,3745 3080,3945 2985,3945 2950,3960 2820,3960 2700,3850 2620,3790 2540,3790 2440,3740 2300,3640 2110,3640 2110,3200 2300,3100"), P("2110,3440 2200,3440 2200,3750 2150,3800 2110,3700"), P("2830,3500 2950,3500 2950,3962 2850,3962 2830,3900"), P("3322,3640 3520,3640 3520,3926 3322,3926")]
def topraklar():
    """k=2: delik, toprak bölgesi (iç resim)"""
    kk = 2; d = B.delik(True, kk, 5); z = B.bolge(kk); g = (z == 4).astype(np.uint8); w, h = d.shape[1], d.shape[0]
    for q in EK_DELIK: d |= maske(np.asarray(q, f32), 700, 700, w, h, kk)
    a = ((d == 0) & (g > 0)).astype(np.uint8); n, lab, st, _ = cv2.connectedComponentsWithStats(a); d[np.isin(lab, [i for i in range(1, n) if st[i, 4] < 3500*kk*kk])] = 1; return d, g
def alcak(im, m, s):      # maskeli alçak geçiren (m: 0..1)
    f = .125; a = cv2.resize(im.astype(f32)*m[..., None], None, fx=f, fy=f, interpolation=cv2.INTER_AREA); b = cv2.resize(m.astype(f32), None, fx=f, fy=f, interpolation=cv2.INTER_AREA); a = cv2.GaussianBlur(a, (0, 0), s*f)/np.maximum(cv2.GaussianBlur(b, (0, 0), s*f), 1e-3)[..., None]; return cv2.resize(a, (im.shape[1], im.shape[0]), interpolation=cv2.INTER_LINEAR)
def susmaske(x0, y0, x1, y1):
    """kutudaki çiçek ve ot (1): kalıplar + kalın altın, mavi, beyaz lekeler"""
    im = al(x0, y0, x1, y1, k); H, W = im.shape[:2]; g = cv2.GaussianBlur(im, (0, 0), 2.); hsv = cv2.cvtColor(g, cv2.COLOR_BGR2HSV); v = hsv[..., 2].astype(f32); mv = (g[..., 0].astype(f32)-g[..., 1:].max(2)) > 14; al_ = v > 78; el_ = lambda r: cv2.getStructuringElement(cv2.MORPH_ELLIPSE, (int(r*k)+1,)*2); q = cv2.morphologyEx((al_ | mv).astype(np.uint8), cv2.MORPH_OPEN, el_(3.2)); q = cv2.dilate(q, el_(4)) & (al_ | mv).astype(np.uint8) | q; m = q
    for ad in SUS:
        F, a, u, w_ = sus(ad)
        if u > x1 or w_ > y1 or u+a.shape[1]/k < x0 or w_+a.shape[0]/k < y0: continue
        b = (a > .07).astype(np.uint8); ax, ay = int((u-x0)*k), int((w_-y0)*k); sx0, sy0 = max(0, -ax), max(0, -ay); ex, ey = min(b.shape[1], W-ax), min(b.shape[0], H-ay); m[ay+sy0:ay+ey, ax+sx0:ax+ex] |= b[sy0:ey, sx0:ex]
    return im, cv2.dilate(m, el_(4.5))
def kaynak():
    for i, q in enumerate(KUTU):
        t = time.time(); im, m = susmaske(*q); h, w = m.shape; o, a = doldur(im, m, None, kes_=1, r=8, ton=1., kirp=14, D=1.4, ara=130); np.save(f'{CIK}/tk_{i}.npy', o); print(q, len(a), f'{m.mean():.2f}', round(time.time()-t, 1), flush=True)
    H = max(np.load(f'{CIK}/tk_{i}.npy', mmap_mode="r").shape[0] for i in range(4)); L = [cv2.copyMakeBorder(np.load(f'{CIK}/tk_{i}.npy'), 0, H-np.load(f'{CIK}/tk_{i}.npy', mmap_mode="r").shape[0], 0, 20, cv2.BORDER_CONSTANT, value=(200, 60, 200)) for i in range(4)]; a = np.hstack(L); a = cv2.resize(a, None, fx=1700/a.shape[1], fy=1700/a.shape[1], interpolation=cv2.INTER_AREA); cv2.imwrite(f'{CIK}/tk.jpg', (np.power(a/255., 1/1.5)*255).astype(np.uint8), [1, 86])
def dikis(e):      # en ucuz dikey yol (DP): e (h,w) -> her satırda kesim sütunu
    h, w = e.shape; c = e.copy(); yo = np.zeros((h, w), np.int8)
    for y in range(1, h):
        a = np.pad(c[y-1], 1, constant_values=1e9); q = np.stack([a[:-2], a[1:-1], a[2:]]); j = q.argmin(0); c[y] += q[j, np.arange(w)]; yo[y] = j-1
    s = np.zeros(h, int); s[-1] = c[-1].argmin()
    for y in range(h-1, 0, -1): s[y-1] = np.clip(s[y]+yo[y, s[y]], 0, w-1)
    return s
def kaynaklar(kk=.5):
    """[(4x yüksek geçiren), 4x geçerli, kk ölçeğinde yg, geçerli]"""
    L = []
    for i in range(4):
        im = np.load(f'{CIK}/tk_{i}.npy'); hsv = cv2.cvtColor(im, cv2.COLOR_BGR2HSV); ak = ((hsv[..., 2] > 135) & (hsv[..., 1] < 70)).astype(np.uint8); n, lab, st, _ = cv2.connectedComponentsWithStats(ak); b = np.isin(lab, [j for j in range(1, n) if max(st[j, 2:4]) > 3.2*k]).astype(np.uint8); im = cv2.inpaint(im, cv2.dilate(b, np.ones((5, 5), np.uint8)), 4, cv2.INPAINT_TELEA) if b.any() else im
        lp = alcak(im, np.ones(im.shape[:2], f32), 9*k); g = ((lp[..., 2]-lp[..., 1]) < 2.5).astype(np.uint8); g = cv2.morphologyEx(cv2.morphologyEx(g, cv2.MORPH_OPEN, np.ones((41, 41), np.uint8)), cv2.MORPH_CLOSE, np.ones((21, 21), np.uint8)); g[:8] = g[-8:] = 0; g[:, :8] = g[:, -8:] = 0; yg = im.astype(f32)-alcak(im, g.astype(f32)+1e-3, 13*k)
        for ay in (False, True): a, b = (yg[:, ::-1], g[:, ::-1]) if ay else (yg, g); a, b = np.ascontiguousarray(a), np.ascontiguousarray(b); L.append((a, b, cv2.resize(a, None, fx=kk/k, fy=kk/k, interpolation=cv2.INTER_AREA), cv2.resize(b, None, fx=kk/k, fy=kk/k, interpolation=cv2.INTER_NEAREST)))
    return L
def tepeler():      # yumuşak tepe çizgileri: (noktalar, güç)
    return [(P("700,2180 860,2120 1010,2140 1180,2230 1400,2300 1640,2290"), 1.), (P("1500,2010 1700,2080 1900,2170 2080,2240 2300,2250 2500,2200 2712,2130"), .9), (P("1150,2760 1400,2650 1700,2620 2000,2680 2200,2760 2380,2768"), 1.), (P("700,3060 900,2990 1150,2985 1400,3060 1650,3170 1900,3210 2150,3180"), 1.), (P("2050,3330 2300,3220 2600,3150 2950,3170 3300,3260 3722,3240"), 1.), (P("700,3560 1000,3480 1300,3500 1600,3570 1800,3600"), .9), (P("2400,3640 2700,3560 3050,3570 3400,3650 3722,3620"), .9)]
def zemin():
    t = time.time(); kk = .5; d, g = topraklar(); w0, h0 = X1-X0, Y1-Y0; kes = lambda M, s: cv2.resize(M[int((Y0-700)*2):int((Y1-700)*2), int((X0-700)*2):int((X1-700)*2)], (int(w0*s), int(h0*s)), interpolation=cv2.INTER_NEAREST)
    im = al(X0, Y0, X1, Y1, 1); D1 = kes(d, 1); G1 = kes(g, 1); sm = np.zeros_like(D1); _, m4 = None, None
    hsv = cv2.cvtColor(cv2.GaussianBlur(im, (0, 0), 1.), cv2.COLOR_BGR2HSV); suslu = cv2.dilate(((hsv[..., 2] > 74) | (cv2.GaussianBlur(im, (0, 0), 1.)[..., 0].astype(int)-cv2.GaussianBlur(im, (0, 0), 1.)[..., 1:].max(2) > 14)).astype(np.uint8), np.ones((5, 5), np.uint8)); bil = ((D1 == 0) & (G1 > 0)).astype(np.uint8); duz = (cv2.erode(bil, np.ones((9, 9), np.uint8)) & (1-suslu)).astype(f32)
    # hedef alçak frekans: bilinen düz topraktan yayılır
    a, b = im.astype(f32)*duz[..., None], duz; lv = [(cv2.resize(a, None, fx=.25, fy=.25, interpolation=cv2.INTER_AREA), cv2.resize(b, None, fx=.25, fy=.25, interpolation=cv2.INTER_AREA))]
    while min(lv[-1][1].shape) > 3: p, q = lv[-1]; lv.append((cv2.pyrDown(p), cv2.pyrDown(q)))
    c = lv[-1][0]/np.maximum(lv[-1][1], 1e-4)[..., None]
    for p, q in lv[-2::-1]: c = cv2.pyrUp(c, dstsize=(q.shape[1], q.shape[0])); r = np.clip(q*3, 0, 1)[..., None]; c = c*(1-r)+p/np.maximum(q, 1e-4)[..., None]*r
    c = cv2.GaussianBlur(c, (0, 0), 6); T = cv2.resize(c, (w0, h0), interpolation=cv2.INTER_CUBIC); ort = np.median(im[duz > 0], axis=0); T = T*.55+ort*.45
    lp = alcak(cv2.resize(im, None, fx=1, fy=1), duz+1e-4, 13); yg = (im.astype(f32)-lp)
    S = kaynaklar(kk); h, w = int(h0*kk), int(w0*kk); hed = cv2.resize((cv2.dilate(((D1 > 0) & (G1 > 0)).astype(np.uint8), np.ones((7, 7), np.uint8))), (w, h), interpolation=cv2.INTER_NEAREST) > 0; O = cv2.resize(yg*duz[..., None], (w, h), interpolation=cv2.INTER_AREA); V = cv2.resize(duz, (w, h), interpolation=cv2.INTER_AREA) > .9; V &= ~hed; n, bi = 34, 12; ad = n-bi; rs = np.random.default_rng(5); kul = [np.zeros(s[2].shape[:2], f32) for s in S]; gc = [cv2.erode(np.pad(s[3], 0), np.ones((n, n), np.uint8), anchor=(0, 0))[:s[3].shape[0]-n+1, :s[3].shape[1]-n+1] for s in S]; P_ = []; yap = np.zeros((h, w), bool)
    for y in range(-bi//2, h-bi, ad):
        for x in range(-bi//2, w-bi, ad):
            y_, x_ = int(np.clip(y, 0, h-n)), int(np.clip(x, 0, w-n)); s = np.s_[y_:y_+n, x_:x_+n]; H_ = hed[s]
            if not (H_ & ~yap[s]).any(): continue
            m = (V[s] | yap[s]); m3 = np.repeat(m[..., None].astype(f32), 3, 2); en = []
            for i, q in enumerate(S):
                if not gc[i].any(): continue
                R = cv2.matchTemplate(q[2], O[s], cv2.TM_SQDIFF, mask=m3) if m.sum() > 20 else rs.random(gc[i].shape).astype(f32)*2000; R = R/(m.sum()*3+1)+kul[i][:R.shape[0], :R.shape[1]]*16; R = np.where(gc[i] > 0, R, 1e9); j = np.argpartition(R.ravel(), 6)[:6]; en += [(R.ravel()[u], i, u//R.shape[1], u % R.shape[1]) for u in j]
            en.sort(); en = [e for e in en if e[0] < en[0][0]*1.12+2]; _, i, sy, sx = en[rs.integers(len(en))]; q = S[i][2][sy:sy+n, sx:sx+n]; Y, X = np.mgrid[0:S[i][2].shape[0], 0:S[i][2].shape[1]]; kul[i] += np.exp(-((Y-sy)**2+(X-sx)**2)/(2*14**2)).astype(f32); kul[i] *= .999
            e = ((q-O[s])**2).sum(2); ey = yap[s]; mk = np.ones((n, n), bool)
            if ey[:, :bi].mean() > .5: c_ = dikis(e[:, :bi]); mk &= np.arange(n)[None] >= c_[:, None]
            if ey[:bi].mean() > .5: c_ = dikis(e[:bi].T); mk &= np.arange(n)[:, None] >= c_[None]
            if ey[:, -bi:].mean() > .5: c_ = dikis(e[:, -bi:]); mk &= np.arange(n)[None] < n-bi+c_[:, None]
            mk = (mk | ~ey) & H_; O[s] = np.where(mk[..., None], q, O[s]); yap[s] |= mk; P_.append((y_, x_, i, sy, sx, mk))
    print('yama', len(P_), round(time.time()-t, 1), flush=True); F = int(k/kk); o = np.lib.format.open_memmap(f'{CIK}/z_toprak_yg.npy', 'w+', f32, (h0*k, w0*k, 3)); o[:] = 0
    for y_, x_, i, sy, sx, mk in P_:
        p = 2; a = cv2.resize(np.pad(mk.astype(f32), p), ((n+2*p)*F,)*2, interpolation=cv2.INTER_LINEAR); a = np.clip(cv2.GaussianBlur(a, (0, 0), 1.*k)*1.7-.12, 0, 1); ty, tx, uy, ux = (y_-p)*F, (x_-p)*F, (sy-p)*F, (sx-p)*F; A = S[i][0]; a0, b0 = max(0, -ty, -uy), max(0, -tx, -ux); a1, b1 = min((n+2*p)*F, o.shape[0]-ty, A.shape[0]-uy), min((n+2*p)*F, o.shape[1]-tx, A.shape[1]-ux)
        u = np.array(o[ty+a0:ty+a1, tx+b0:tx+b1]); al_ = a[a0:a1, b0:b1, None]; o[ty+a0:ty+a1, tx+b0:tx+b1] = u*(1-al_)+A[uy+a0:uy+a1, ux+b0:ux+b1]*al_
    # tepe gölgeleri
    g = np.ones((h0, w0), f32); Y, X = np.mgrid[0:h0, 0:w0].astype(f32)
    for q, gu in tepeler(): e = egri(np.array(q), 200); yy_ = np.interp(X[0]+X0, e[:, 0], e[:, 1], left=np.nan, right=np.nan)-Y0; u = Y-yy_[None]; uc = np.clip(np.minimum(X[0]+X0-e[0, 0], e[-1, 0]-X[0]-X0)/160, 0, 1); f = (.42*np.exp(-np.where(u < 0, u/26, u/7)**2)-.16*np.exp(-((u-34)/26)**2))*gu; g *= 1-np.nan_to_num(f)*uc
    np.save(f'{CIK}/z_toprak_T.npy', T*g[..., None]); np.save(f'{CIK}/z_toprak_g.npy', g); print('zemin', round(time.time()-t, 1), flush=True)
if __name__ == '__main__':
    for q in sys.argv[1:]: globals()[q]()
