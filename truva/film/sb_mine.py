"""178r ve 170r için boyama katmanı: boya.py'nin bölgelerini ve sınır oturtmasını kullanır; rengi ve sürüşü gerçek levhadan (Cleveland 1974.40) ölçülüp gözlenmiş yöntemle kurar.
boya.py'den farkı: altın, ışık alan kenarda dolu, gölgeye doğru sıra sıra tırnaklara bölünür (kazıma kafesi); kalın siyahların içi siyah kalır (pencere, kapı); altının yanına siyah zemin gölgesi düşer;
figürün çevresinde altın değil siyah zemin durur; kumaşa altın kıvrım deseni verilebilir ("desen":1); boş duvara kısa altın tuğla çizgileri; alev saydam kırmızı mine, duman gri mine (dipten kızıl ışık); gök gerçek levhanın göğü.
  python sb_mine.py hizli AD                 -> VERI/sb/hz_AD.jpg (2x)
  python sb_mine.py kesit AD x0 y0 x1 y1     -> VERI/sb/kz_AD.jpg (4x kesit)
  python sb_mine.py piramit AD               -> yalnız düzeyleri AD_mine.png'den yeniden kurar
  python sb_mine.py boya AD                  -> VERI/tahta/AD_mine.png + AD_etiket.npy + piramit
Ek ayar: boya/AD_isik.json {"gok":[y0,y1], "kor":[[x,y,r,güç]..], "zemin":"yesil"}"""
import sys, os, json, numpy as np, cv2
import boya as by
from boya import cizgi4, bolge, etiketle, TAHTA, VERI, lerp
cv2.setNumThreads(1); f32 = np.float32; R = lambda *q: np.array(q, f32); KOK = by.KOK
SIY = R(.098, .078, .086); KREM, ALT, KAH = R(.60, .80, .915), R(.36, .58, .73), R(.12, .23, .345)      # altın: dolu, orta, ince
KUMAS = dict(lacivert=(R(.150, .050, .045), R(.50, .125, .085), .42), kahve=(R(.045, .090, .20), R(.085, .275, .56), 1.), bordo=(R(.085, .050, .125), R(.165, .120, .36), .70), turkuaz=(R(.23, .125, .045), R(.70, .48, .125), .45), koyu=(R(.085, .070, .075), R(.19, .155, .17), .45), zeytin=(R(.05, .09, .10), R(.12, .28, .31), .70))      # koyu, açık, altın payı
ZEM = dict(yesil=(R(.080, .098, .078), R(.122, .172, .124)), tugla=(R(.105, .070, .118), R(.205, .145, .300)), cati=(R(.072, .068, .145), R(.110, .158, .385)), tas=(R(.058, .080, .100), R(.098, .180, .262)), kum=(R(.080, .108, .118), R(.120, .196, .232)))
FIG = set(KUMAS) | {'beyaz', 'ten', 'altin', 'sac', 'serit', 'kara'}
BANT = {}                                               # bantlı boyamada gürültü bütün resme göre örneklenir, dikiş kalmaz
def gurultu(h, w, olcek, tohum):
    if BANT.get('boy') != (h, w): return by.gurultu(h, w, olcek, tohum)
    H, y0 = BANT['H'], BANT['y0']; r = np.random.default_rng(tohum); g = cv2.GaussianBlur(r.normal(size=(int(H/olcek)+4, int(w/olcek)+4)).astype(f32), (0, 0), 1.); gh, gw = g.shape; M = np.array([[gw/w, 0, .5*gw/w-.5], [0, gh/H, (y0+.5)*gh/H-.5]], np.float64); return cv2.warpAffine(g, M, (w, h), flags=cv2.INTER_CUBIC | cv2.WARP_INVERSE_MAP, borderMode=cv2.BORDER_REPLICATE)/(g.std()*.92)
def yum(x, a, b): u = np.clip((x-a)/(b-a), 0, 1); return u*u*(3-2*u)
def bl(x, s): return cv2.GaussianBlur(x, (0, 0), float(s))
def kbl(x, s, k=4): h, w = x.shape[:2]; q = cv2.resize(x, (max(2, w//k), max(2, h//k)), interpolation=cv2.INTER_AREA); return cv2.resize(cv2.GaussianBlur(q, (0, 0), float(s)/k), (w, h), interpolation=cv2.INTER_LINEAR)
def altinrenk(g): g = np.clip(g, 0, 1)[..., None]; return np.where(g < .5, lerp(KAH, ALT, g/.5), lerp(ALT, KREM, (g-.5)/.5))
def temizle(d, k):                                       # büyütmenin tozunu atar: siyah içindeki küçük delik dolar, boştaki kırıntı silinir
    b = (d > .5).astype(np.uint8)
    for ters, esik in ((1, 70), (0, 38)):
        q = 1-b if ters else b; n, lab, st, _ = cv2.connectedComponentsWithStats(q, connectivity=4 if ters else 8); kck = st[:, 4] < esik*k*k; kck[0] = False; m = kck[lab]; b[m] = 1 if ters else 0; m = cv2.dilate(m.astype(np.uint8), np.ones((3, 3), np.uint8)) > 0; d = np.where(m, bl(b.astype(f32), .9*max(k, .5)), d)
    return d
def yonalan(d, k):                                       # çizgilerin yönü (boş yere komşusundan yayılır), 1/4 boyda birim vektör
    q = cv2.resize(d, None, fx=.25, fy=.25, interpolation=cv2.INTER_AREA); q = bl(q, max(.6, .7*k)); x, y = cv2.Sobel(q, cv2.CV_32F, 1, 0), cv2.Sobel(q, cv2.CV_32F, 0, 1); J = np.dstack([x*x, x*y, y*y]); T = np.zeros_like(J)
    for s, a in ((2.2, 1.), (6, .10), (18, .01), (50, .001)): T += bl(J, s*k)*a
    t = .5*np.arctan2(2*T[..., 1], T[..., 0]-T[..., 2])+np.pi/2; return np.cos(t).astype(f32), np.sin(t).astype(f32)
def firca(d, k, V, n=13, adim=1.7, tohum=5, yukari=True):      # çizgi yönünde fırça izi (LIC), yarım boyda; ortalama 0, sapma 1
    h, w = d.shape[0]//2, d.shape[1]//2; r = np.random.default_rng(tohum); N = bl(r.normal(size=(h, w)).astype(f32), .85*max(k, .6)); c, s = V; f = np.where(s > 0, -1, 1) if yukari else np.where(c < 0, -1, 1); c, s = [cv2.resize((q*f).astype(f32), (w, h), interpolation=cv2.INTER_LINEAR) for q in (c, s)]; X, Y = np.meshgrid(np.arange(w, dtype=f32), np.arange(h, dtype=f32)); O = N.copy()
    for yon in (1, -1):
        px, py = X.copy(), Y.copy()
        for _ in range(n): vx, vy = cv2.remap(c, px, py, cv2.INTER_NEAREST, borderMode=cv2.BORDER_REFLECT), cv2.remap(s, px, py, cv2.INTER_NEAREST, borderMode=cv2.BORDER_REFLECT); px += vx*adim*yon*k; py += vy*adim*yon*k; O += cv2.remap(N, px, py, cv2.INTER_LINEAR, borderMode=cv2.BORDER_REFLECT)
    O = cv2.resize(O, (d.shape[1], d.shape[0]), interpolation=cv2.INTER_LINEAR); return (O-O.mean())/O.std()
def kafes(h, w, aci, ara, boy, tohum, x0=0, y0=0):
    """kazıma kafesi: sıra sıra tırnakların eşik haritası (0: ilk altın olan yer, 1: en son)"""
    X, Y = np.meshgrid(np.arange(w, dtype=f32), np.arange(h, dtype=f32)); a, b = gurultu(h, w, ara*7, tohum)*ara*.55, gurultu(h, w, ara*9, tohum+1)*ara*.55; X += a; Y += b; c, s = np.cos(aci).astype(f32), np.sin(aci).astype(f32); v = (-X*s+Y*c)/ara; sr = np.floor(v); r = np.random.default_rng(tohum); ks = r.random(4096).astype(f32); u = (X*c+Y*s)/boy+ks[(sr.astype(np.int64)) % 4096]*.35+.5*(sr % 2); hu = np.floor(u); hc = ks[((sr*131+hu*17).astype(np.int64)) % 4096]
    fu, fv = u-hu-.5, v-sr-.5; return np.clip(np.sqrt((fu*1.75)**2+(fv*1.95)**2)+(hc-.5)*.34, 0, 1.3).astype(f32)
def kivrim(m, d, tohum, boy, sik=1.):
    """kumaşa altın kıvrım deseni (levhadaki Priamos'un giysisi gibi): kıvrık yaprak, üç nokta. m: bölge, d: çizgi. 0..1"""
    r = np.random.default_rng(tohum); h, w = m.shape; o = np.zeros((h, w), np.uint8); uz = cv2.distanceTransform(((m > .5) & (d < .45)).astype(np.uint8), cv2.DIST_L2, 5); ys, xs = np.where(uz > boy*.10)
    if len(ys) < 50: return o.astype(f32)
    say = int(m.sum()/(boy*boy*1.05)*sik*14); K = []; i = r.integers(0, len(ys), say*6)
    for a, b in zip(xs[i], ys[i]):
        b_ = boy*r.uniform(.62, 1.1)
        if any((a-x)**2+(b-y)**2 < (.78*(b_+c)/2)**2 for x, y, c in K) or uz[b, a] < b_*.13: continue
        K.append((a, b, b_)); t0, yon, c = r.uniform(0, 6.28), r.choice([-1, 1]), (float(a), float(b)); u = np.linspace(0, 1, 26); tip = r.random()
        if tip < .72:                                  # sarmal gövde + yaprak
            q = b_*(.46*(1-u)**.8+.07); f = t0+yon*u*4.6; P = np.stack([c[0]+q*np.cos(f), c[1]+q*np.sin(f)], 1); kl = b_*(.045+.085*np.sin(u*np.pi)**1.2+.05*(u > .86)); firca_(o, P, kl)
            for j in (3, 9): e = P[j]; g = f[j]+yon*1.9; v = np.linspace(0, 1, 10); L = b_*r.uniform(.24, .36); firca_(o, np.stack([e[0]+L*v*np.cos(g+yon*v*1.1), e[1]+L*v*np.sin(g+yon*v*1.1)], 1), b_*.11*np.sin(np.clip(v*.9+.1, 0, 1)*np.pi)**.8+.6)
            cv2.circle(o, (int(P[-1][0]), int(P[-1][1])), max(1, int(b_*.065)), 255, -1, cv2.LINE_AA)
        else:                                          # üç yaprak
            for j in range(3): g = t0+j*2.094; cv2.ellipse(o, (int(c[0]+b_*.15*np.cos(g)), int(c[1]+b_*.15*np.sin(g))), (max(1, int(b_*.125)), max(1, int(b_*.095))), np.degrees(g), 0, 360, 255, -1, cv2.LINE_AA)
    return o.astype(f32)/255
def firca_(o, P, kl):                                    # kalınlığı değişen fırça çizgisi (uint8 üstüne)
    P = np.asarray(P, f32); kl = np.broadcast_to(np.asarray(kl, f32), (len(P),)); t = np.gradient(P, axis=0); t /= np.maximum(np.linalg.norm(t, axis=1, keepdims=True), 1e-6); n = np.stack([-t[:, 1], t[:, 0]], 1)*(kl/2)[:, None]; cv2.fillPoly(o, [np.round(np.vstack([P+n, (P-n)[::-1]])*16).astype(np.int32)], 255, cv2.LINE_AA, 4)
def tuglalar(h, w, k, tohum, ara=21):
    """boş duvara: kısa dikey altın tırnaklar, arada soluk yatay derz"""
    o = np.zeros((h, w), np.uint8); r = np.random.default_rng(tohum); a = ara*k
    for j in range(int(h/a)+1):
        y = j*a+r.uniform(-.12, .12)*a; x = -r.uniform(0, 3)*a
        while x < w:
            L = a*r.uniform(1.5, 2.6); eg = r.uniform(-.06, .06)*a
            if r.random() < .34: cv2.line(o, (int((x+a*.2)*8), int((y+eg)*8)), (int((x+L*r.uniform(.5, .95))*8), int((y-eg)*8)), int(r.integers(60, 130)), max(1, int(round(1.6*k))), cv2.LINE_AA, 3)
            if r.random() < .42: q = r.uniform(.30, .62)*a; cv2.line(o, (int((x+eg)*8), int((y+a*.2)*8)), (int(x*8), int((y+a*.2+q)*8)), int(r.integers(130, 255)), max(1, int(round(r.uniform(2.2, 4.2)*k))), cv2.LINE_AA, 3)
            x += L
    return o.astype(f32)/255
GOKX = [1000., 0.]                                       # hedefin x=0'ına gelen levha x'i; ölçek (0: boyuna göre)
def gokdoku(h, w, y0, y1, kat=4, x0=0.):
    """gerçek levhanın göğü (x 722..1945, y 722..1068). y0..y1: göğün hedefteki dikey aralığı (px); x0: kesitin sol kenarı (birim)"""
    from motor import levha
    q = [c for c in levha('levha').d if c[0] == (4 if (GOKX[1] or 1)*4 > 0 and kat/2 > 1.2*(1/(GOKX[1] or 1)) else 2)][0]; k, ox, oy, A = q[0], q[1], q[2], q[3]; a = np.ascontiguousarray(A[int((722-oy)*k):int((1068-oy)*k), int((722-ox)*k):int((1945-ox)*k)]); ol = GOKX[1] or (y1-y0)/kat/346.; n = 2*a.shape[1]
    if ol*kat/k < .7: f = ol*kat/k; a = cv2.resize(a, None, fx=f, fy=f, interpolation=cv2.INTER_AREA); k = k*f; n = 2*a.shape[1]
    X = ((np.arange(w, dtype=np.float64)/kat+x0)/ol+GOKX[0]-722)*k; X = np.mod(X, n); X = np.where(X >= n/2, n-1-X, X); Y = (346+(np.arange(h, dtype=np.float64)-y1)/kat/ol)*k; return cv2.remap(a, *np.meshgrid(X.astype(f32), np.clip(Y, 0, a.shape[0]-1).astype(f32)), cv2.INTER_CUBIC, borderMode=cv2.BORDER_REPLICATE).astype(f32)/255
def mine(L4, E2, B, zemin='yesil', tohum=1, kat=4, gok=(0, None), kor=None, leke=None, xy0=0., hale_=()):
    """kor: [(x,y,r,güç)] 1x birimde yangın ışığı. leke: [(x,y,rx,ry,[b,g,r])] yumuşak renk çarpanı (ışık alan yer, karanlık köşe)"""
    h, w = L4.shape; k = kat/4.; d0 = 1-L4.astype(f32)/255; d0 = temizle(d0, k); y0_ = bl(d0, 1.1*k); d = np.maximum(yum(y0_, .30, .74), np.clip(d0*1.1-.35, 0, 1)*.75); di = yum(y0_, .46, .84)      # di: altın için inceltilmiş çizgi
    uz = cv2.distanceTransform((d < .5).astype(np.uint8), cv2.DIST_L2, 5); ic = cv2.distanceTransform((d > .5).astype(np.uint8), cv2.DIST_L2, 5); kl = cv2.dilate(ic, cv2.getStructuringElement(cv2.MORPH_ELLIPSE, (2*int(9*k)+1,)*2)); kalin = yum(ic, 7.0*k, 11.0*k); kalin = np.maximum(kalin, bl(kalin, 1.5*k)); siyah = yum(bl(kl, 1.6*k), 5.2*k, 7.4*k); y = np.clip(kbl(d, 13*k)*1.5, 0, 1)
    G = lambda o, t: gurultu(h, w, o*k, tohum+t); n1, n2, n3 = G(90, 0), G(15, 1), G(3.4, 2); cam = (1+.075*np.clip(n1, -2, 2)+.05*np.clip(n2, -2, 2)+.035*np.clip(n3, -2.5, 2.5))[..., None]; ser = np.clip(.70+.30*G(38, 3)+.12*n2, .14, 1); nk = gurultu(h, w, 1.5*max(k, .7), tohum+8); asin = yum(ser*1.25+.13*n3+.13*nk+.10*n2, .10, .48)      # asin: aşınan altın solmaz, tane tane dökülür
    dt = np.maximum(yum(ic, 1.1*k, 2.5*k), di*.52*(1-yum(kl, 2.2*k, 3.4*k))); yan = bl(d, 4.5*k); gol = cv2.warpAffine(yan, R([1, 0, 3.5*k], [0, 1, 4.5*k]), (w, h)); O = np.zeros((h, w, 3), f32); AL = np.zeros((h, w), f32); BE = np.zeros((h, w), f32); S = {}; V = yonalan(d, k); FI = {}
    fi = lambda yuk: FI.setdefault(yuk, firca(d, k, V, tohum=tohum+5, yukari=yuk)); aci = cv2.resize(.5*np.arctan2(bl(2*V[0]*V[1], 26*k), bl(V[0]**2-V[1]**2, 26*k)), (w, h), interpolation=cv2.INTER_NEAREST)
    ub = bl(np.minimum(uz, 26*k), 2.2*k); gx, gy_ = cv2.Sobel(ub, cv2.CV_32F, 1, 0, ksize=3)/8, cv2.Sobel(ub, cv2.CV_32F, 0, 1, ksize=3)/8; isik = np.clip(gx*.62+gy_*.78, -1, 1)      # boş yüzün sol üst kenarı ışık alır
    for i, b in enumerate(B): S.setdefault(b['sinif'], []).append(i+1)
    S.setdefault(zemin, []).append(0); fm = np.isin(E2, [i+1 for i, b in enumerate(B) if b['sinif'] in FIG or b['sinif'] in hale_]); fm = cv2.resize(fm.astype(f32), (w, h), interpolation=cv2.INTER_LINEAR); hale = np.clip(bl(cv2.dilate(fm, cv2.getStructuringElement(cv2.MORPH_ELLIPSE, (2*int(5*k)+1,)*2)), 3.*k)*1.15, 0, 1)      # figürün çevresindeki siyah zemin
    ISI = np.zeros((h, w), f32)
    if kor:
        Y, X = np.mgrid[0:h:8, 0:w:8].astype(f32)/kat; q = np.zeros_like(X)
        for (x_, y_, r_, g_) in kor: q += g_*np.exp(-((X-x_)**2+(Y-y_)**2)/(2*r_*r_))
        ISI = np.clip(cv2.resize(q, (w, h), interpolation=cv2.INTER_LINEAR), 0, 1.2)
    for s, I in S.items():
        m2 = np.isin(E2, I)
        if not m2.any(): continue
        m = cv2.resize(m2.astype(f32), (w, h), interpolation=cv2.INTER_LINEAR); m = np.clip((bl(m, 1.3*k)-.5)*2.6+.5, 0, 1); ys, xs = np.where(m > 0); sl = (slice(ys.min(), ys.max()+1), slice(xs.min(), xs.max()+1)); g = lambda q: q[sl][..., None]; D, Yk, M, C, N = g(d), g(y), g(m), cam[sl], g(n1); hh, ww = D.shape[:2]
        A = np.zeros((hh, ww), f32); W_ = np.zeros((hh, ww), f32)
        if s in ('beyaz', 'ten', 'serit'):
            i_ = cv2.distanceTransform((m[sl] > .5).astype(np.uint8), cv2.DIST_L2, 5)[..., None]; kn = np.exp(-i_/((26 if s == 'beyaz' else 13)*k)); bul = np.clip(.5+.5*G(48, 9)[sl][..., None], 0, 1)
            T = lerp(R(.930, .920, .932), R(.60, .555, .575), np.clip(Yk*.80+kn*.36+bul*.13-.10*g(isik), 0, 1)); T = T*(1+.012*g(n2)); X = lerp(T, SIY*1.05, np.clip(D*1.02, 0, 1)); W_ = (1-d[sl])
            if s == 'ten': X = X*lerp(R(1, 1, 1), R(.93, .94, 1.), np.clip(.5+.5*g(n2), 0, 1)*.6)
        elif s in KUMAS:
            a, c, pay = KUMAS[s]; f = fi(True)[sl]; T = lerp(c, a, np.clip(Yk*1.05+.12*N+.10+.05*f[..., None]-.22*g(isik), 0, 1))*C; tn = np.clip(isik[sl], 0, 1)**.8*np.exp(-np.clip(uz[sl]-3*k, 0, None)/(15*k))*1.25+np.clip(1-y[sl]*1.8, 0, 1)*.20; tn = np.clip(tn*pay*np.clip(ser[sl]*1.35, .25, 1.15)+.07*f*pay, 0, 1)
            q = kafes(hh, ww, float(np.median(aci[sl][m[sl] > .5]))+1.35, 8.5*k, 12.5*k, tohum+31); gg = yum(tn*1.32-q, -.10, .14)*yum(tn, .10, .26); gg = np.maximum(gg, yum(tn, .74, .92))*yum(uz[sl], 1.5*k, 4.2*k)
            ds = np.isin(E2, [i for i in I if i and B[i-1].get('desen')])
            if ds.any(): dm = cv2.resize(ds.astype(f32), (w, h), interpolation=cv2.INTER_LINEAR)[sl]; gg = np.maximum(gg, bl(kivrim(dm, d[sl], tohum+77, 44*k), .7*k)*np.clip(ser[sl]*1.2+.12*f, .35, 1)*(1-yum(y[sl], .55, .9)))
            T = lerp(T, altinrenk(.52+.42*ser[sl]+.06*n3[sl]-.25*(1-gg)), (np.clip(gg*1.25, 0, 1)*.95)[..., None]); X = lerp(T, SIY, D); A = gg*(1-d[sl])
        elif s in ZEM:
            a, c = ZEM[s]; T = lerp(a, c, np.clip(.50+(.24*N+.16*g(n2))*(.45 if s == 'kum' else 1)-Yk*.42, 0, 1))*(C if s != 'kum' else 1+(C-1)*.55); hl = g(hale)
            if s in ('tugla', 'cati'): T = T*(1+np.clip(g(n3)-1.1, 0, 2)*R(.05, .10, .30))      # morun içindeki kızıl benek
            T = T*(1-.42*np.clip(g(yan)*1.4, 0, 1)); gg = (dt if s in ('tugla', 'cati') else di)[sl]*np.clip((.42+.58*ser[sl])*(1.12 if s not in ('yesil', 'kum') else .98)+.05*n3[sl], .10, 1)*asin[sl]*(1-hl[..., 0]); kk = kalin[sl] if s in ('tugla', 'cati') else siyah[sl]; gg = gg*(1-.97*kk)*(.62+.38*yum(kl[sl], 2.2*k, 4.4*k) if s in ('tugla', 'cati') else 1.); ku = {'yesil': .66, 'kum': .70}.get(s, 1.)
            if s in ('tas', 'cati'):                      # ışık alan yüz: kafesle kırılan altın
                tn = np.clip(isik[sl], 0, 1)*np.exp(-np.clip(uz[sl]-3*k, 0, None)/((20 if s == 'tas' else 9)*k))*np.clip(ser[sl]*1.2, .2, 1.1)*(1.18 if s == 'tas' else .62); q = kafes(hh, ww, float(np.median(aci[sl][m[sl] > .5]))+1.3, 8.5*k, 12.5*k, tohum+33); g2 = np.maximum(yum(tn*1.30-q, -.10, .14)*yum(tn, .10, .26), yum(tn, .74, .92))*yum(uz[sl], 1.5*k, 4.5*k)*(1-hl[..., 0]); gg = np.maximum(gg, g2*(.55+.40*ser[sl]))
            if s == 'tugla': tb = tuglalar(hh, ww, k, tohum+41); gg = np.maximum(gg, tb*yum(uz[sl], 7*k, 12*k)*np.clip(1.15-y[sl]*2.2, 0, 1)*np.clip(ser[sl]*1.15, .2, 1)*.80)
            if s == 'kum':
                nc, lb, st, _ = cv2.connectedComponentsWithStats(((d[sl] < .5) & (m[sl] > .5)).astype(np.uint8), connectivity=4); ok = (st[:, 4] > 130*k*k) & (st[:, 4] < 5200*k*k) & (st[:, 2] < 5.5*st[:, 3]); ok[0] = False; tas_ = bl(ok[lb].astype(f32), .8*k); T = lerp(T, R(.150, .205, .235)*C, tas_[..., None]*.9); tn = np.clip(isik[sl]*.9+.25, 0, 1)*tas_; gg = np.maximum(gg, yum(tn*1.25-kafes(hh, ww, .15, 7*k, 10*k, tohum+37), -.08, .14)*yum(tn, .10, .3)*.72)
            if s == 'kum': rk = np.random.default_rng(tohum+51); se = np.zeros((hh, ww), f32); nn = int(hh*ww/(300*k*k)); yk_, xk_ = rk.integers(0, hh, nn), rk.integers(0, ww, nn); se[yk_, xk_] = rk.random(nn)**2.2; se = np.clip(bl(se, .75*max(k, .6))*(6.5 if k >= 1 else 3.6), 0, 1)*np.clip(.45+.35*n1[sl]+.5*yum(uz[sl], 6*k, 30*k), .08, 1); gg = np.maximum(gg, se*.62*(1-hl[..., 0]))
            al = np.clip(gg*1.75, 0, 1)[..., None]*(.97 if s not in ('yesil', 'kum') else .80); T = T*(1-.38*g(gol)*(1-D)); T = lerp(T, SIY*.95, np.maximum(kk[..., None]*D*.94, hl*np.clip(D*1.05+.42, 0, 1))); X = lerp(T, altinrenk(gg*ku), al); A = gg*ku
        elif s == 'gok':
            y1 = gok[1]*kat if gok[1] else ys.max()+1; T = gokdoku(h, w, gok[0]*kat, y1, kat, xy0)[sl]; X = lerp(T*(1-.25*np.clip(g(yan), 0, 1)), R(.70, .56, .42), np.clip(D*.55, 0, 1)*g(ser)**.5*.75); A = np.clip((T[..., 2]-T[..., 0])*2.2, 0, 1)*.6
        elif s == 'bulut':                               # beyaz bulut, altın çizgi
            y1 = gok[1]*kat if gok[1] else ys.max()+1; f = fi(False)[sl][..., None]; T = gokdoku(h, w, gok[0]*kat, y1, kat, xy0)[sl]; X = lerp(T, lerp(R(.90, .87, .88), R(.62, .52, .52), np.clip(.35+.25*f-.5*g(isik), 0, 1)), np.clip(1-Yk*1.55, 0, 1)*.88); gg = di[sl]*np.clip(ser[sl], .3, 1); X = lerp(X*(1-.25*g(yan)), altinrenk(gg), np.clip(gg*1.4, 0, 1)[..., None]*.92); A = gg
        elif s == 'duman':                               # gri mine: tepede açık, kıvrımda koyu, dipte kor
            f = fi(False)[sl][..., None]; w1 = np.clip(.44+.55*g(isik)*np.exp(-g(uz)/(34*k))-.50*Yk+.13*N+.085*f, 0, 1); T = lerp(R(.185, .148, .163), R(.415, .365, .375), yum(w1, 0, .5)); T = lerp(T, R(.735, .70, .71), yum(w1, .40, .95))*C; w2 = yum(w1+.12*f, .66, .86)*yum(g(uz), 1.5*k, 6*k)
            T = lerp(T, R(.88, .865, .87), w2*.55); q = np.clip(g(ISI)*1.1, 0, 1)*(1-.75*w2); T = lerp(T, T*R(.50, .70, 1.04)+R(0, .012, .070)*(1-w1), q); X = lerp(T, SIY*.90, np.clip(D*1.02, 0, 1)); W_ = (1-d[sl])*w1[..., 0]*.7
        elif s == 'ates':                                # saydam kırmızı mine; ortası turuncu, en açık yeri fırçayla altın
            f = fi(True)[sl][..., None]; u = np.clip(g(uz)/(18*k), 0, 1)*.46+np.clip(1-Yk*1.30, 0, 1)*.30+.10*N+.10*f+.20*g(isik)*np.exp(-g(uz)/(16*k))+.03; q = lambda lo, hi: yum(u, lo, hi)
            T = lerp(R(.052, .042, .175), R(.052, .088, .43), q(.04, .32)); T = lerp(T, R(.070, .215, .665), q(.30, .62)); T = lerp(T, R(.115, .375, .800), q(.60, .92))*C
            tn = np.clip((u[..., 0]-.40)*1.45+.10*f[..., 0], 0, 1); kf_ = kafes(hh, ww, 1.35, 9*k, 19*k, tohum+35); gg = np.maximum(yum(tn*1.12+.20*f[..., 0]-kf_*.9, -.06, .16)*yum(tn, .16, .36), yum(tn+.12*f[..., 0], .80, .95))*yum(uz[sl], 1.8*k, 4.6*k)*np.clip(ser[sl]*1.3, .35, 1); T = lerp(T, altinrenk(.50+.50*ser[sl]+.08*f[..., 0]), (np.clip(gg*1.2, 0, 1)*.94)[..., None]); X = lerp(T, R(.062, .044, .095), np.clip(D*1.02, 0, 1)); X = lerp(X, SIY*.9, g(kalin)*.85); A = gg
        elif s == 'deniz': f = fi(False)[sl][..., None]; T = lerp(R(.735, .700, .710), R(.470, .425, .440), np.clip(Yk*.62+.16*N+.10*g(n2)+.14+.05*f, 0, 1)); T = lerp(T, R(.80, .775, .78), yum(G(60, 21)[sl][..., None], .9, 2.2)*.7)*(1+.02*g(n3)); X = lerp(T, SIY, D*.95); W_ = (1-d[sl])*.35
        elif s in ('altin', 'sac'):
            f = fi(True)[sl][..., None]; u = np.clip(Yk*1.0+.08*N+.16*f*(1.4 if s == 'sac' else .7)+.16-.30*g(isik), 0, 1); T = lerp(R(.555, .755, .87) if s == 'altin' else R(.42, .65, .79), R(.125, .26, .41), u)*C; X = lerp(T, SIY*R(.8, .95, 1.15), D); A = (1-d[sl])*(1-u[..., 0])
        else: X = np.zeros_like(D)+SIY*.72*C
        O[sl] = O[sl]*(1-M)+X*M; AL[sl] = AL[sl]*(1-M[..., 0])+A*M[..., 0]; BE[sl] = BE[sl]*(1-M[..., 0])+W_*M[..., 0]
    for i, b in enumerate(B):
        if b.get('ton'): m = bl(cv2.resize((E2 == i+1).astype(f32), (w, h), interpolation=cv2.INTER_LINEAR), 1.6*k)[..., None]; O = O*(1-m)+np.clip(O*R(*b['ton']), 0, 1)*m
    if leke:
        Y, X = np.mgrid[0:h:8, 0:w:8].astype(f32)/kat; q = np.ones((*X.shape, 3), f32)
        for (x_, y_, rx, ry, c_) in leke: q *= 1+np.exp(-(((X-x_)/rx)**2+((Y-y_)/ry)**2)/2)[..., None]*(R(*c_)-1)
        O = O*cv2.resize(q, (w, h), interpolation=cv2.INTER_LINEAR)
    kb = np.clip(bl(AL, 1.5*k)+bl(BE, 2.4*k)*.9, 0, 1); ex = cv2.Sobel(kb, cv2.CV_32F, 1, 0, ksize=3); ey = cv2.Sobel(kb, cv2.CV_32F, 0, 1, ksize=3); O = O*(1+np.clip((ex*.55+ey*.85)*.050, -.055, .055)[..., None])      # kabarıklık: ışık soldan yukarıdan
    if kor: q = ISI[..., None]; L = np.clip((O @ R(.114, .587, .299))[..., None]*1.25, 0, 1); O = O*(1+q*lerp(R(-.05, .04, .20), R(-.34, -.15, .02), L))
    r = np.random.default_rng(tohum+3+1000*BANT.get('no', 0)); n = int(h*w/(2900*kat*kat)); px, py, u = r.integers(0, w, n), r.integers(0, h, n), r.random((n, 2)); O = np.ascontiguousarray(O)      # toz, delik, çizik
    for a, c, (p, q) in zip(px, py, u): cv2.circle(O, (int(a), int(c)), 1 if p < .72 else 2 if p < .96 else 3, (.55, .68, .78) if q < .45 else (.80, .80, .82) if q < .80 else (.10, .08, .09), -1, cv2.LINE_AA)
    for _ in range(max(1, n//60)): a, c, t, l = r.integers(0, w), r.integers(0, h), r.uniform(0, 3.14), r.uniform(18, 90)*k; q = O[max(0, int(c-l)):int(c+l), max(0, int(a-l)):int(a+l)]; e = np.zeros(q.shape[:2], f32); v = np.linspace(-.5, .5, 9); eg = r.normal(0, .06)*l; P = np.stack([l+v*l*np.cos(t)-eg*np.cos(v*3)*np.sin(t), l+v*l*np.sin(t)+eg*np.cos(v*3)*np.cos(t)], 1); cv2.polylines(e, [np.round(P*8).astype(np.int32)], False, 1., 1, cv2.LINE_AA, 3); q += (e*.10)[..., None]
    return (np.clip(O, 0, 1)*255+.5).astype(np.uint8)
def piramit(ad, O, pay=40):
    """motorun düzeyleri; kenarda 40 birim ayna payıyla (kadraj levhayı biraz aşınca motor en kaba düzeye düşmesin). Dünya koordinatı değişmez: levhanın sol üstü yine (0,0)"""
    from duzey import yaz
    os.makedirs(f'{VERI}/duzey', exist_ok=True); O = cv2.copyMakeBorder(O, *(pay*4,)*4, cv2.BORDER_REFLECT_101); L = []; k = 4
    while min(O.shape[:2]) > 200: yaz(ad, O, k, -pay, -pay, L); O = cv2.resize(O, None, fx=.5, fy=.5, interpolation=cv2.INTER_AREA); k = k/2 if k/2 != int(k/2) else int(k/2)
    json.dump(L, open(f'{VERI}/duzey/{ad}.json', 'w'), indent=1)
def ayar(ad): p = f'{KOK}/boya/{ad}_isik.json'; return json.load(open(p)) if os.path.exists(p) else {}
def gecis(O, L, E, B, a, G, kat=4, x0=0, y0=0):
    """G: [{"ad": bölge, "sinif": karşı sınıf, "a": [x,y], "b": [x,y]}]: bölge a noktasında karşı sınıf, b noktasında kendisi (alevin dumana dönmesi)"""
    h, w = L.shape
    for g in G or []:
        i = next((j for j, b in enumerate(B) if b['ad'] == g['ad']), None); ys, xs = np.where(E == i+1)
        if not len(ys): continue
        r = kat//2; pay = 20; X0, Y0, X1, Y1 = max(0, xs.min()-pay)*r, max(0, ys.min()-pay)*r, min(E.shape[1], xs.max()+pay)*r, min(E.shape[0], ys.max()+pay)*r; e = E[Y0//r:Y1//r, X0//r:X1//r]; B2 = [dict(b, sinif=g['sinif']) if j == i else b for j, b in enumerate(B)]; kay = lambda q: [(v[0]-X0/kat, v[1]-Y0/kat, *v[2:]) for v in q] if q else None
        Q = mine(L[Y0:Y1, X0:X1], e, B2, a['zemin'], kat=kat, gok=(a['gok'][0]-Y0/kat, (a['gok'][1] or h/kat)-Y0/kat), kor=kay(a['kor']), leke=kay(a['leke']), xy0=x0+X0/kat); yy_, xx_ = np.mgrid[Y0:Y1, X0:X1].astype(f32)/kat; p, q = np.array(g['a'], f32), np.array(g['b'], f32); d = q-p; u = yum(((xx_+x0-p[0])*d[0]+(yy_+y0-p[1])*d[1])/(d@d)+gurultu(Y1-Y0, X1-X0, 9*kat, 3)*.09, 0, 1); m = np.clip(bl(cv2.resize((e == i+1).astype(f32), (X1-X0, Y1-Y0), interpolation=cv2.INTER_LINEAR), 1.2*kat/4), 0, 1); m = (m*(1-u))[..., None]; O[Y0:Y1, X0:X1] = (O[Y0:Y1, X0:X1]*(1-m)+Q*m+.5).astype(np.uint8)
    return O
def mine_bant(L, E, B, a, kat=4, boy=1300, pay=200, dikis=28):
    """bellek için yatay bantlarla: 5680 satırlık levha 5 GB yerine 1.7 GB"""
    h, w = L.shape; n = max(1, int(np.ceil(h/boy)))
    if n == 1: return mine(L, E, B, kat=kat, **a)
    O = np.zeros((h, w, 3), np.uint8); kes_ = [int(round(h*i/n))//4*4 for i in range(n+1)]; kes_[-1] = h
    for i in range(n):
        y0, y1 = max(0, kes_[i]-pay), min(h, kes_[i+1]+pay); u = y0/kat; kay = lambda q: [(v[0], v[1]-u, *v[2:]) for v in q] if q else None; BANT.update(boy=(y1-y0, w), H=h, y0=y0, no=i); Q = mine(L[y0:y1], E[y0//(kat//2):(y1+kat//2-1)//(kat//2)], B, **dict(a, kat=kat, gok=(a['gok'][0]-u, (a['gok'][1] or h/kat)-u), kor=kay(a['kor']), leke=kay(a['leke']))); BANT.clear(); s = kes_[i]; e = kes_[i+1]
        if i: k = np.clip((np.arange(-dikis//2, dikis//2)+dikis/2+.5)/dikis, 0, 1)[:, None, None]; O[s-dikis//2:s+dikis//2] = (O[s-dikis//2:s+dikis//2]*(1-k)+Q[s-dikis//2-y0:s+dikis//2-y0]*k+.5).astype(np.uint8); O[s+dikis//2:min(h, e+dikis//2)] = Q[s+dikis//2-y0:min(h, e+dikis//2)-y0]
        else: O[:min(h, e+dikis//2)] = Q[:min(h, e+dikis//2)]
        del Q; print(f'  bant {i+1}/{n}', flush=True)
    return O
def boya_(ad, hizli=False, kutu=None, kayit=True):
    a = ayar(ad); L, B = cizgi4(a.get('cizgi', ad)), bolge(ad); G = a.get('gecis')
    if a.get('kenar'): x = int(a['kenar']*4); L = L.copy(); n = L.shape[1]-x; L[:, x:] = L[:, x-n:x][:, ::-1]      # sağ kenarda kalan çerçeve çizgisi
    E = etiketle(ad, B, L); h, w = L.shape; GOKX[:] = a.get('gokx', [1000., 0.]); a = dict(gok=tuple(a.get('gok', (0, None))), kor=a.get('kor'), leke=a.get('leke'), zemin=a.get('zemin', 'yesil'), hale_=tuple(a.get('hale', ())))
    if kutu:
        x0, y0, x1, y1 = [int(v) for v in kutu]; p = 24; X0, Y0, X1, Y1 = max(0, x0-p), max(0, y0-p), min(w//4, x1+p), min(h//4, y1+p); kr, lk = [[(q[0]-X0, q[1]-Y0, *q[2:]) for q in a[z]] if a[z] else None for z in ('kor', 'leke')]; b = dict(gok=(a['gok'][0]-Y0, (a['gok'][1] or h/4)-Y0), kor=kr, leke=lk, zemin=a['zemin'], hale_=a['hale_']); l, e = L[Y0*4:Y1*4, X0*4:X1*4], E[Y0*2:Y1*2, X0*2:X1*2]; O = gecis(mine(l, e, B, xy0=X0, **b), l, e, B, b, G, 4, X0, Y0); O = O[(y0-Y0)*4:(y1-Y0)*4, (x0-X0)*4:(x1-X0)*4]; o = f'{VERI}/sb/kz_{ad}.jpg'; cv2.imwrite(o, O, [1, 92]); print(o, O.shape); return O
    if hizli: L2 = cv2.resize(L, (w//2, h//2), interpolation=cv2.INTER_AREA); e = cv2.resize(E.astype(np.int16), (w//4, h//4), interpolation=cv2.INTER_NEAREST); O = gecis(mine(L2, e, B, kat=2, **a), L2, e, B, a, G, 2); o = f'{VERI}/sb/hz_{ad}.jpg'; cv2.imwrite(o, O, [1, 90]); print(o, O.shape); return O
    O = gecis(mine_bant(L, E, B, a), L, E, B, a, G, 4)
    if kayit: cv2.imwrite(f'{TAHTA}/{ad}_mine.png', O, [cv2.IMWRITE_PNG_COMPRESSION, 1]); np.save(f'{TAHTA}/{ad}_etiket.npy', E.astype(np.int16)); print(ad, O.shape, len(B), 'bölge'); piramit(ad, O)
    return O
if __name__ == '__main__':
    k, ad = sys.argv[1:3]
    if k == 'piramit': piramit(ad, cv2.imread(f'{TAHTA}/{ad}_mine.png')); sys.exit()
    boya_(ad, hizli=k == 'hizli', kutu=tuple(map(float, sys.argv[3:7])) if len(sys.argv) > 6 else None)
