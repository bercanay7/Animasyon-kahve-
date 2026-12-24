"""Çiçekli koyu yeşil toprak: python kal_toprak.py kaynak | zemin | cicek
kaynak: özgün topraktan çiçekleri siler (dikiş parçaları için). zemin: çiçeksiz çizgili zemini dikerek büyütür. cicek: gerçek çiçek ve otları serper."""
import sys, time
from kal_sus import *; import kal_bolge as B; from kal_zemin import kesit, genis
X0, Y0, X1, Y1 = 700, 1740, 3726, 4066; k = 4
KUTU = [(2384, 2548, 3000, 2900), (3440, 2452, 3716, 2862), (1732, 3280, 1948, 3734), (1012, 2236, 1110, 2676)]
EK_DELIK = [P("690,1750 1300,1850 1300,2700 690,2700"), P("1120,2440 1500,2440 1500,2840 1380,3240 1060,3240 1060,2690 1120,2690"), P("1380,3180 1530,3180 1530,3800 1470,3830 1380,3800"), P("1700,3696 1980,3696 1980,3752 1700,3752"), P("1700,3230 1742,3230 1742,3760 1700,3760"), P("1940,3230 1990,3230 1960,3500 1945,3700 1925,3700"), P("690,2680 780,2680 780,3860 690,3860"), P("980,3730 1090,3730 1090,3860 980,3860"),
    P("1126,2240 1230,2170 2716,1990 2716,2470 2560,2512 2470,2530 2400,2580 2330,2630 2200,2640 1500,2640 1330,2520 1200,2470 1126,2470"), P("700,1926 1012,1926 1012,2700 700,2700"), P("756,2690 1262,2690 1272,2830 1360,3020 1420,3200 1400,3300 1400,3740 1380,3850 1300,3880 990,3880 940,3760 800,3700 756,3500"), P("760,2690 1262,2690 1268,2760 1268,3200 760,3200"),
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
    return [([tuple(q) for q in egri(np.array(B.KIYI), 40)], .0), (P("2960,2668 3060,2605 3180,2560 3320,2562 3460,2610 3620,2640"), .9), (P("700,2180 860,2120 1010,2140 1180,2230 1400,2300 1640,2290"), 1.), (P("1500,2010 1700,2080 1900,2170 2080,2240 2300,2250 2500,2200 2712,2130"), .9), (P("1150,2760 1400,2650 1700,2620 2000,2680 2200,2760 2380,2768"), 1.), (P("700,3060 900,2990 1150,2985 1400,3060 1650,3170 1900,3210 2150,3180"), 1.), (P("2050,3330 2300,3220 2600,3150 2950,3170 3300,3260 3722,3240"), 1.), (P("700,3560 1000,3480 1300,3500 1600,3570 1800,3600"), .9), (P("2400,3640 2700,3560 3050,3570 3400,3650 3722,3620"), .9)]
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
def bak_zemin():
    o = np.load(f'{CIK}/z_toprak_yg.npy', mmap_mode='r'); T = np.load(f'{CIK}/z_toprak_T.npy'); a = np.array(o[::2, ::2]); a = cv2.resize(a, (T.shape[1]//2, T.shape[0]//2), interpolation=cv2.INTER_AREA); b = np.clip(a+cv2.resize(T, (a.shape[1], a.shape[0]), interpolation=cv2.INTER_AREA), 0, 255); d, g = topraklar(); kes = lambda M: cv2.resize(M[int((Y0-700)*2):int((Y1-700)*2), int((X0-700)*2):int((X1-700)*2)], (a.shape[1], a.shape[0]), interpolation=cv2.INTER_NEAREST); D1, G1 = kes(d), kes(g); im = al(X0, Y0, X1, Y1, .5); m = ((D1 > 0) & (G1 > 0))[..., None]; c = np.where(m, b, im).astype(np.uint8); cv2.imwrite(f'{CIK}/zt.jpg', (np.power(c/255., 1/1.35)*255).astype(np.uint8), [1, 87]); print(c.shape)
def gurul(h, w, s, rs):      # yumuşak gürültü ~N(0,1)
    a = cv2.GaussianBlur(rs.normal(size=(int(h/s)+6, int(w/s)+6)).astype(f32), (0, 0), 1.1); a = (a-a.mean())/a.std(); return cv2.resize(a, (w, h), interpolation=cv2.INTER_CUBIC)
def tarama():
    """tepeyi izleyen uzun, ince tarama çizgileri: 4x tek kanal (0..255)"""
    rs = np.random.default_rng(11); w0, h0 = X1-X0, Y1-Y0; C = np.zeros((h0*k, w0*k), np.uint8); L = []
    for q, gu in tepeler(): e = egri(np.array(q), 200); m = float(e[:, 1].mean()); L.append((e, m))
    gn = gurul(h0, w0, 230, rs); xs = np.arange(X0-20, X1+20, 3.); t0 = time.time(); n = 0
    def yol(Lv):
        y = np.full(len(xs), Lv); gz = np.ones(len(xs), bool)
        for e, m in L:
            t = np.clip(np.minimum(xs-e[0, 0], e[-1, 0]-xs)/170, 0, 1); t = t*t*(3-2*t); a = np.interp(xs, e[:, 0], e[:, 1])-m
            if Lv >= m: y = y+t*a*np.exp(-((Lv-m)/120)**2)
        for e, m in L:
            if Lv < m: ic = (xs > e[0, 0]+40) & (xs < e[-1, 0]-40); gz &= ~(ic & (y > np.interp(xs, e[:, 0], e[:, 1])-3))
        return y, gz
    Lv = Y0-60.
    while Lv < Y1+60:
        Lv += rs.uniform(5.6, 7.6); y, gz = yol(Lv); y = y+np.interp(xs, np.linspace(xs[0], xs[-1], 40), rs.normal(0, .9, 40)); i = int(rs.integers(0, 40))
        while i < len(xs)-8:
            b = min(len(xs), i+int(rs.uniform(26, 150))); j = np.arange(i, b); i = b+int(rs.choice((0, 0, 4, 12, 30)))
            j = j[gz[j]]
            if len(j) < 10: continue
            P_ = np.stack([xs[j]-X0, y[j]-Y0], 1).astype(f32); cx, cy = int(np.clip(P_[len(j)//2, 0], 0, w0-1)), int(np.clip(P_[len(j)//2, 1], 0, h0-1)); s = float(np.clip(.62+.34*gn[cy, cx]+rs.normal(0, .16), 0, 1.25))
            if s < .16 or P_[:, 1].max() < -4 or P_[:, 1].min() > h0+4: continue
            d = np.gradient(P_, axis=0); d /= np.maximum(np.linalg.norm(d, axis=1, keepdims=True), 1e-6); bo = np.r_[0, np.cumsum(np.hypot(*np.diff(P_, axis=0).T))]; w = rs.uniform(1.35, 2.2)*np.clip(bo/30, .15, 1)**.6*np.clip((bo[-1]-bo)/40, .1, 1)**.6; nn = np.stack([-d[:, 1], d[:, 0]], 1)*(w/2)[:, None]; q = np.vstack([P_+nn, (P_-nn)[::-1]])*k; a0, b0 = np.floor(q.min(0)).astype(int)-2, np.ceil(q.max(0)).astype(int)+3; a0 = np.maximum(a0, 0); b0 = np.minimum(b0, (w0*k, h0*k))
            if (b0-a0 < 3).any(): continue
            m = np.zeros((b0[1]-a0[1], b0[0]-a0[0]), np.uint8); cv2.fillPoly(m, [np.round((q-a0)*16).astype(np.int32)], int(200*s), cv2.LINE_AA, 4); r = C[a0[1]:b0[1], a0[0]:b0[0]]; np.maximum(r, m, out=r); n += 1
    print('çizgi', n, round(time.time()-t0, 1), flush=True); return C
def serpme(rs, uygun, dolu):
    """çiçek ve ot yerleri: [(ad, x, y, ölçek, açı, ayna)]"""
    ak, mv, ot = [a for a in SUS if a.startswith('beyaz')], ['mavi1', 'mavi4', 'mavi5', 'mavi6', 'mavi7', 'mavi8', 'mavi9', 'mavi3'], ['ot1', 'ot2', 'ot3', 'ot6', 'ot8', 'ot9', 'ot5', 'ot13']; Y = []; N = [tuple(q) for q in dolu]; son = []
    def dene(L, n, ara, tur):
        for _ in range(n):
            x, y = rs.uniform(X0+30, X1-30), rs.uniform(Y0+60, Y1-70)
            if not uygun(x, y, 46) or any((x-a)**2+(y-b)**2 < (ara*(.8 if t != tur else 1)*(1 if t != tur else 1+.28*np.sin(x/310.)*np.sin(y/270.+1)))**2 for a, b, t in N): continue
            ad = L[int(rs.integers(len(L)))]
            if ad in son[-3:]: continue
            son.append(ad); N.append((x, y, tur)); Y.append((ad, x, y, rs.uniform(.74, 1.14), rs.uniform(-24, 24) if tur == 'c' else rs.uniform(-9, 9), bool(rs.integers(2))))
    dene(ot, 900, 235, 'o'); dene(ak+mv+mv, 4000, 142, 'c'); dene(['ot11', 'ot12', 'ot7', 'ot4'], 1500, 118, 'o'); return Y
def bas_sus(o, ad, x, y, s, aci, ay, ton=1.):
    F, a, _, _ = sus(ad); h, w = a.shape; c, n = np.cos(np.radians(aci))*s, np.sin(np.radians(aci))*s; q = -1 if ay else 1; M = np.array([[c*q, -n, 0], [n*q, c, 0]], f32); ko = M[:, :2] @ np.array([[0, w, 0, w], [0, 0, h, h]], f32); x0, y0 = int((x-X0)*k), int((y-Y0)*k); W_, H_ = int(np.ceil(np.ptp(ko[0])))+4, int(np.ceil(np.ptp(ko[1])))+4; M[:, 2] = (W_/2, H_/2)-M[:, :2] @ (w/2, h/2); P_ = cv2.warpAffine(np.dstack([F.astype(f32)*a[..., None], a]), M, (W_, H_), flags=cv2.INTER_AREA if s < .8 else cv2.INTER_CUBIC); u, v = x0-W_//2, y0-H_//2; a0, b0, a1, b1 = max(0, -v), max(0, -u), min(H_, o.shape[0]-v), min(W_, o.shape[1]-u)
    if a1 <= a0 or b1 <= b0: return
    r = o[v+a0:v+a1, u+b0:u+b1].astype(f32); p = P_[a0:a1, b0:b1]; sy, sx = np.mgrid[v+a0:v+a1, u+b0:u+b1]; p = p*((sx > (709-X0)*k) & (sx < (3706-X0)*k) & (sy < (4052-Y0)*k))[..., None]; o[v+a0:v+a1, u+b0:u+b1] = np.clip(r*(1-np.clip(p[..., 3:], 0, 1))+p[..., :3]*ton, 0, 255).astype(np.uint8)
def kur():
    t = time.time(); w0, h0 = X1-X0, Y1-Y0; rs = np.random.default_rng(21); C = tarama(); yg = np.load(f'{CIK}/z_toprak_yg8.npy', mmap_mode='r'); g = np.load(f'{CIK}/z_toprak_g.npy'); d, zz = topraklar(); kes = lambda M, s: cv2.resize(M[int((Y0-700)*2):int((Y1-700)*2), int((X0-700)*2):int((X1-700)*2)], (int(w0*s), int(h0*s)), interpolation=cv2.INTER_NEAREST); D1, G1 = kes(d, 1), kes(zz, 1); im1 = al(X0, Y0, X1, Y1, 1)
    hsv = cv2.cvtColor(cv2.GaussianBlur(im1, (0, 0), 1.), cv2.COLOR_BGR2HSV); duz = ((D1 == 0) & (G1 > 0) & (hsv[..., 2] < 78)).astype(f32); lp = alcak(im1, duz+1e-4, 20); Ll = lp @ np.array([.114, .587, .299], f32); sis = np.clip(44/np.maximum(Ll, 1), .62, 1); sis = cv2.GaussianBlur(sis, (0, 0), 10); sis = np.where(Ll > 44, np.minimum(sis, 1), 1)      # camdaki puslu yansıma
    n1, n2 = gurul(h0, w0, 260, rs), gurul(h0, w0, 90, rs); yes = np.clip(.5+.32*n1+.14*n2, 0, 1)[..., None]; T = np.array([34., 33.5, 32.5], f32)*(1-yes)+np.array([35.5, 40.5, 35.], f32)*yes
    Y, X = np.mgrid[0:h0, 0:w0].astype(f32); a, b = im1.astype(f32)*sis[..., None]*duz[..., None], duz; lv = [(cv2.resize(a, None, fx=.25, fy=.25, interpolation=cv2.INTER_AREA), cv2.resize(b, None, fx=.25, fy=.25, interpolation=cv2.INTER_AREA))]
    while min(lv[-1][1].shape) > 3: p, q = lv[-1]; lv.append((cv2.pyrDown(p), cv2.pyrDown(q)))
    c = lv[-1][0]/np.maximum(lv[-1][1], 1e-4)[..., None]
    for p, q in lv[-2::-1]: c = cv2.pyrUp(c, dstsize=(q.shape[1], q.shape[0])); r = np.clip(q*3, 0, 1)[..., None]; c = c*(1-r)+p/np.maximum(q, 1e-4)[..., None]*r
    c = cv2.resize(cv2.GaussianBlur(c, (0, 0), 4), (w0, h0), interpolation=cv2.INTER_CUBIC)-np.array([4., 6., 6.], f32); us = cv2.distanceTransform((duz < .5).astype(np.uint8), cv2.DIST_L2, 5); us = np.exp(-us/95)[..., None]; T = T*(1-us)+c*us
    e = egri(np.array(B.KIYI), 300); ky = Y+Y0-np.interp(X[0]+X0, e[:, 0], e[:, 1])[None]; zy = np.where(X+X0 < 1500, np.exp(-np.clip(ky-4, 0, None)/52.), 0)[..., None]; zy *= np.clip((1500-X-X0)/140, 0, 1)[..., None]; T = T+zy*np.array([4., 24., 34.], f32); T *= (1-.62*np.exp(-(ky/6.5)**2)*(X+X0 < 1500))[..., None]; T *= np.clip(g, .4, 1.12)[..., None]
    o = np.lib.format.open_memmap(f'{CIK}/z_toprak.npy', 'w+', np.uint8, (h0*k, w0*k, 3)); hm = (D1 > 0).astype(np.uint8); hm[G1 == 0] = 1; km = np.clip(cv2.GaussianBlur((1-cv2.dilate(hm, np.ones((9, 9), np.uint8))).astype(f32), (0, 0), 3.5)*1.15-.05, 0, 1); ay = 250
    for y in range(0, h0, ay):
        e = min(h0, y+ay); s1 = np.s_[y:e]; f = lambda A: cv2.resize(A[max(0, y-2):min(h0, e+2)], (w0*k, (min(h0, e+2)-max(0, y-2))*k), interpolation=cv2.INTER_LINEAR)[(y-max(0, y-2))*k:(y-max(0, y-2)+e-y)*k]; b = f(T)+np.clip(np.array(yg[y*k:e*k]).astype(f32), -18, 60)*.50; c = cv2.GaussianBlur(C[max(0, y*k-8):min(h0*k, e*k+8)], (0, 0), 1.5)[y*k-max(0, y*k-8):][:(e-y)*k].astype(f32)/255; b += c[..., None]*(np.array([15., 25., 24.], f32)+np.clip(c-.5, 0, 1)[..., None]*np.array([6., 34., 52.], f32))*np.clip(f(g), .5, 1.1)[..., None]
        m = f(km)[..., None]; or_ = al(X0, Y0+y, X1, Y0+e, 4).astype(f32)*f(sis)[..., None]; o[y*k:e*k] = np.clip(b*(1-m)+or_*m, 0, 255).astype(np.uint8)
    print('zemin', round(time.time()-t, 1), flush=True); U = cv2.erode(G1, np.ones((3, 3), np.uint8)); BD = cv2.distanceTransform(((D1 > 0) & (G1 > 0)).astype(np.uint8), cv2.DIST_L2, 3); GD = cv2.distanceTransform(G1, cv2.DIST_L2, 3); uy = lambda x, y, r: (lambda a, b: 0 <= a < w0 and 0 <= b < h0 and BD[b, a] > 26 and GD[b, a] > r)(int(x-X0), int(y-Y0))
    dolu = [((q[0]+q[2])/2, (q[1]+q[3])/2, 'c') for q in ((2378, 2572, 2484, 2682), (2514, 2532, 2640, 2650), (2688, 2570, 2768, 2662), (2758, 2668, 2866, 2780), (2828, 2810, 2914, 2892), (2582, 2790, 2702, 2898), (3444, 2462, 3566, 2594), (3546, 2632, 3645, 2728), (3556, 2866, 3676, 2984), (1842, 3430, 1960, 3554), (1782, 3602, 1888, 3710), (2398, 2738, 2490, 2842), (1800, 3300, 1870, 3390), (1740, 3470, 1800, 3560), (700, 3936, 792, 4026), (970, 3945, 1080, 4055), (1310, 3950, 1420, 4060), (1535, 3920, 1655, 4040), (1845, 3840, 1965, 3960), (2010, 3815, 2110, 3915), (2390, 3950, 2490, 4050), (2630, 3935, 2740, 4045), (2900, 3980, 3000, 4060), (3200, 3950, 3300, 4040))]
    S = serpme(rs, uy, dolu); S += [('mavi5', 1025, 3998, .98, 6, False), ('mavi8', 1369, 4004, 1.0, -8, True), ('beyaz1', 1592, 3984, 1.0, 10, False), ('mavi4', 1903, 3902, 1.1, 0, True), ('beyaz4', 2062, 3872, .95, -12, False), ('mavi6', 2948, 4014, .85, 4, False), ('mavi3', 3246, 3992, .9, 60, False)]; json.dump(S, open(f'{CIK}/serpme.json', 'w')); print(len(S), 'süs', flush=True)
    for q in sorted(S, key=lambda q: (not q[0].startswith('ot'), q[2])): bas_sus(o, *q, ton=.93)
    json.dump(dict(x0=X0, y0=Y0, h=h0*k, w=w0*k), open(f'{CIK}/z_toprak.json', 'w')); a = cv2.resize(np.ascontiguousarray(o[::2, ::2]), None, fx=.25, fy=.25, interpolation=cv2.INTER_AREA); cv2.imwrite(f'{CIK}/zt.jpg', (np.power(a/255., 1/1.3)*255).astype(np.uint8), [1, 87]); print('bitti', round(time.time()-t, 1), flush=True)
if __name__ == '__main__':
    for q in sys.argv[1:]: globals()[q]()
