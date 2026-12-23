"""178r ve 170r için boyama katmanı: boya.py'nin bölgelerini ve sınır oturtmasını kullanır, rengi gerçek levhadan ölçülmüş değerlerle kurar.
boya.py'den farkı: (1) kalın siyahların içi siyah kalır, yalnız kenarı altın (pencere, kapı), (2) altının yanına siyah zemin gölgesi düşer, altın soluk krem ve lekelidir,
(3) alev: koyu kırmızı > turuncu > soluk altın saydam mine, (4) duman: gri mine, dipten kızıl ışık alır, (5) gök gerçek levhanın göğünden örneklenir, (6) altın ve beyaz hafif kabarıktır.
  python sb_mine.py hizli AD [x0 y0 x1 y1]   -> VERI/sb/hz_AD.jpg (2x; kutu verilirse 4x kesit)
  python sb_mine.py boya AD                  -> VERI/tahta/AD_mine.png + AD_etiket.npy + piramit"""
import sys, os, json, numpy as np, cv2
import boya as by
from boya import cizgi4, bolge, etiketle, TAHTA, VERI, lerp, gurultu
cv2.setNumThreads(1); f32 = np.float32; R = lambda *q: np.array(q, f32); KOK = by.KOK
SIY = R(.098, .078, .086); KREM, ALT, KAH = R(.62, .82, .93), R(.37, .60, .75), R(.13, .24, .35)      # altın: tam, orta, ince sürülmüş
def yum(x, a, b): u = np.clip((x-a)/(b-a), 0, 1); return u*u*(3-2*u)
def bl(x, s): return cv2.GaussianBlur(x, (0, 0), float(s))
def kbl(x, s, k=4):                                     # büyük bulanıklık küçükte
    h, w = x.shape[:2]; q = cv2.resize(x, (max(2, w//k), max(2, h//k)), interpolation=cv2.INTER_AREA); return cv2.resize(cv2.GaussianBlur(q, (0, 0), float(s)/k), (w, h), interpolation=cv2.INTER_LINEAR)
def altinrenk(g):                                        # g: 0..1 sürülen altının kalınlığı
    g = g[..., None]; return np.where(g < .55, lerp(KAH, ALT, g/.55), lerp(ALT, KREM, np.clip((g-.55)/.45, 0, 1)))
KUMAS = dict(lacivert=(R(.17, .055, .045), R(.56, .17, .085)), kahve=(R(.045, .085, .19), R(.09, .30, .60)), bordo=(R(.08, .045, .12), R(.18, .12, .36)), turkuaz=(R(.24, .13, .04), R(.74, .52, .13)), koyu=(R(.085, .07, .075), R(.20, .165, .185)), zeytin=(R(.05, .09, .10), R(.13, .29, .33)))
ZEM = dict(yesil=(R(.082, .100, .078), R(.128, .185, .128)), tugla=(R(.105, .070, .118), R(.215, .150, .315)), cati=(R(.075, .070, .150), R(.115, .165, .400)), tas=(R(.055, .085, .120), R(.120, .250, .380)), kum=(R(.080, .108, .110), R(.130, .215, .235)))
_gk = {}
def gokdoku(h, w, y0, y1, x0=700, ters=False):
    """gerçek levhanın göğü (700..1940 x 706..1085), istenen boya gerilir; y0..y1: göğün hedefteki dikey aralığı (px)"""
    from motor import levha
    q = [c for c in levha('levha').d if c[0] == 2][0]; k, ox, oy, A = q[0], q[1], q[2], q[3]; a = np.ascontiguousarray(A[int((712-oy)*k):int((1078-oy)*k), int((712-ox)*k):int((1935-ox)*k)]); ol = (y1-y0)/a.shape[0]; b = cv2.resize(a, (int(a.shape[1]*ol), int(y1-y0)), interpolation=cv2.INTER_AREA if ol < 1 else cv2.INTER_CUBIC)
    n = int(np.ceil(w/b.shape[1]))+1; b = np.hstack([b if (i % 2 == 0) != ters else b[:, ::-1] for i in range(n)])[:, :w]; O = np.zeros((h, w, 3), f32); yy = np.clip(np.arange(h)-int(y0), 0, b.shape[0]-1); return b[yy].astype(f32)/255
def mine(L4, E2, B, zemin='yesil', tohum=1, kat=4, gok=(0, None), kor=None):
    """kor: [(x,y,r,güç)] 1x birimde yangın ışığı: dumanı ve altını dipten kızartır"""
    h, w = L4.shape; k = kat/4.; d0 = 1-L4.astype(f32)/255; d = yum(bl(d0, 1.15*k), .30, .74); d = np.maximum(d, np.clip(d0*1.1-.35, 0, 1)*.75)      # yuvarlak uçlu boya çizgisi
    ic = cv2.distanceTransform((d > .5).astype(np.uint8), cv2.DIST_L2, 5); kalin = yum(ic, 5.5*k, 9.5*k); kalin = np.maximum(kalin, bl(kalin, 1.5*k)); y = np.clip(kbl(d, 13*k)*1.5, 0, 1); yb = kbl(d, 34*k)
    n1, n2, n3 = gurultu(h, w, 90*k, tohum), gurultu(h, w, 15*k, tohum+1), gurultu(h, w, 3.4*k, tohum+2); cam = (1+.075*np.clip(n1, -2, 2)+.05*np.clip(n2, -2, 2)+.035*np.clip(n3, -2.5, 2.5))[..., None]; ser = np.clip(.74+.30*gurultu(h, w, 38*k, tohum+3)+.10*n2, .16, 1)
    acik = bl(1-d, 1.*k); bos = yum(y, .20, .46)*np.clip((1.02-y)/.34, .12, 1)*np.clip((acik-.25)*1.6, 0, 1)
    yan = bl(d, 4.5*k); gol = cv2.warpAffine(yan, R([1, 0, 3.5*k], [0, 1, 4.5*k]), (w, h)); O = np.zeros((h, w, 3), f32); AL = np.zeros((h, w), f32); BE = np.zeros((h, w), f32); S = {}
    for i, b in enumerate(B): S.setdefault(b['sinif'], []).append(i+1)
    S.setdefault(zemin, []).append(0)
    ISI = np.zeros((h, w), f32)
    if kor:
        Y, X = np.mgrid[0:h:8, 0:w:8].astype(f32)/kat; q = np.zeros_like(X)
        for (x_, y_, r_, g_) in kor: q += g_*np.exp(-((X-x_)**2+(Y-y_)**2)/(2*r_*r_))
        ISI = np.clip(cv2.resize(q, (w, h), interpolation=cv2.INTER_LINEAR), 0, 1.2)
    for s, I in S.items():
        m2 = np.isin(E2, I)
        if not m2.any(): continue
        m = cv2.resize(m2.astype(f32), (w, h), interpolation=cv2.INTER_LINEAR); m = np.clip((bl(m, 1.3*k)-.5)*2.6+.5, 0, 1); ys, xs = np.where(m > 0); sl = (slice(ys.min(), ys.max()+1), slice(xs.min(), xs.max()+1)); g = lambda q: q[sl][..., None]; D, Yk, M, C, N = g(d), g(y), g(m), cam[sl], g(n1)
        A = np.zeros(D.shape[:2], f32); W_ = np.zeros(D.shape[:2], f32)
        if s in ('beyaz', 'ten', 'serit'):
            i_ = cv2.distanceTransform((m[sl] > .5).astype(np.uint8), cv2.DIST_L2, 5)[..., None]; kn = np.exp(-i_/((26 if s == 'beyaz' else 13)*k)); bul = np.clip(.5+.5*gurultu(h, w, 48*k, tohum+9)[sl][..., None], 0, 1)
            T = lerp(R(.935, .925, .935), R(.60, .555, .575), np.clip(Yk*.85+kn*.38+bul*.13, 0, 1)); T = T*(1+.012*g(n2)); X = lerp(T, SIY*1.05, np.clip(D*1.02, 0, 1)); W_ = (1-d[sl])
            if s == 'ten': X = X*lerp(R(1, 1, 1), R(.93, .94, 1.), np.clip(.5+.5*g(n2), 0, 1)*.6)
        elif s in KUMAS:
            a, c = KUMAS[s]; T = lerp(c, a, np.clip(Yk*1.35+.10*N, 0, 1))*C; gg = np.clip(bos[sl]*np.clip(ser[sl]*1.25, 0, 1)*.92+.04*n3[sl]*(bos[sl] > .2), 0, 1); T = lerp(T, altinrenk(gg*.86), np.clip(gg*1.5, 0, 1)[..., None]*.86); X = lerp(T, SIY, D); A = gg*(1-d[sl])
        elif s in ZEM:
            a, c = ZEM[s]; T = lerp(a, c, np.clip(.50+.24*N+.16*g(n2)-Yk*.42, 0, 1))*C
            if s in ('tugla', 'cati'): T = T*(1+np.clip(g(n3)-1.1, 0, 2)*R(.05, .10, .30))      # morun içindeki kızıl benekler
            T = T*(1-.42*np.clip(g(yan)*1.4, 0, 1)); gg = d[sl]*np.clip(ser[sl]*(1.10 if s != 'yesil' else .98)+.05*n3[sl], .12, 1)*(1-.95*kalin[sl]); al = np.clip(gg*1.7, 0, 1)[..., None]*(.97 if s not in ('yesil', 'kum') else .86)
            T = T*(1-.38*g(gol)*(1-D)); T = lerp(T, SIY*.95, g(kalin)*.92); X = lerp(T, altinrenk(gg if s != 'yesil' else gg*.80), al); A = gg
        elif s == 'gok':
            y1 = gok[1]*kat if gok[1] else ys.max()+1; G = gokdoku(h, w, gok[0]*kat, y1)[sl]; X = lerp(G*(1-.25*np.clip(g(yan), 0, 1)), R(.70, .56, .42), np.clip(D*.55, 0, 1)*g(ser)**.5*.75); A = np.clip((G[..., 2]-G[..., 0])*2.2, 0, 1)*.6
        elif s == 'bulut':
            y1 = gok[1]*kat if gok[1] else ys.max()+1; G = gokdoku(h, w, gok[0]*kat, y1)[sl]; X = lerp(G, R(.90, .87, .88), np.clip(1-Yk*1.55, 0, 1)*.86*np.clip(.75+.2*g(n2), 0, 1)); gg = d[sl]*np.clip(ser[sl], .3, 1); X = lerp(X*(1-.25*g(yan)), altinrenk(gg), np.clip(gg*1.4, 0, 1)[..., None]*.92); A = gg
        elif s == 'duman':                               # gri mine: üstte açık, kıvrımda koyu, dipte kor
            T = lerp(R(.74, .70, .715), R(.235, .20, .215), np.clip(Yk*1.30+.17*N+.05, 0, 1))*C; T = T*(1-.18*np.clip(g(yan)*1.2, 0, 1)); q = np.clip(g(ISI)*(1.05-.25*Yk), 0, 1); T = lerp(T, T*R(.36, .62, 1.12)+R(.0, .05, .16), q*.88); X = lerp(T, SIY*.95, D*.97); W_ = (1-d[sl])*.5
        elif s == 'ates':                                # saydam kırmızı mine: çizginin dibi koyu kızıl, ortası turuncu, en açık yeri soluk altın
            uz = cv2.distanceTransform((d[sl] < .5).astype(np.uint8), cv2.DIST_L2, 5)[..., None]; u = np.clip(uz/(15*k), 0, 1)*.62+np.clip(1-Yk*1.45, 0, 1)*.38+.09*N+.05*g(n2); q = lambda lo, hi: yum(u, lo, hi)
            T = lerp(R(.045, .040, .27), R(.055, .115, .66), q(.02, .34)); T = lerp(T, R(.095, .37, .93), q(.30, .66)); T = lerp(T, R(.44, .78, .97), q(.68, 1.04)*.86)*C; X = lerp(T, R(.055, .038, .105), np.clip(D*1.02, 0, 1)); X = lerp(X, SIY*.9, g(kalin)*.8); A = np.clip(u[..., 0]-.55, 0, 1)*.8*(1-d[sl])
        elif s == 'deniz': T = lerp(R(.735, .700, .710), R(.470, .425, .440), np.clip(Yk*.62+.16*N+.10*g(n2)+.14, 0, 1)); T = lerp(T, R(.80, .775, .78), yum(g(gurultu(h, w, 60*k, tohum+21)), .9, 2.2)*.7)*(1+.02*g(n3)); X = lerp(T, SIY, D*.95); W_ = (1-d[sl])*.35
        elif s in ('altin', 'sac'): T = lerp(R(.56, .76, .87) if s == 'altin' else R(.40, .63, .78), R(.13, .27, .42), np.clip(Yk*1.15+.08*N, 0, 1))*C; X = lerp(T, SIY*R(.8, .95, 1.15), D); A = (1-d[sl])*np.clip(1-y[sl], 0, 1)
        else: X = np.zeros_like(D)+SIY*.72*C
        O[sl] = O[sl]*(1-M)+X*M; AL[sl] = AL[sl]*(1-M[..., 0])+A*M[..., 0]; BE[sl] = BE[sl]*(1-M[..., 0])+W_*M[..., 0]
    for i, b in enumerate(B):
        if b.get('ton'): m = bl(cv2.resize((E2 == i+1).astype(f32), (w, h), interpolation=cv2.INTER_LINEAR), 1.6*k)[..., None]; O = O*(1-m)+np.clip(O*R(*b['ton']), 0, 1)*m
    # figürle zemin arasında siyah zemin çizgisi: bölge sınırında koyulaşma
    kb = np.clip(bl(AL, 1.6*k)*1.0+bl(BE, 2.2*k)*.9, 0, 1); ex = cv2.Sobel(kb, cv2.CV_32F, 1, 0, ksize=3); ey = cv2.Sobel(kb, cv2.CV_32F, 0, 1, ksize=3); O = O*(1+np.clip(-(ex*.55+ey*.85)*-.16, -.10, .13)[..., None])      # kabarıklık: ışık soldan yukarıdan
    if kor: q = ISI[..., None]; L = (O @ R(.114, .587, .299))[..., None]; O = O*(1+q*R(-.10, .02, .16))+q*L*R(.0, .05, .16)
    r = np.random.default_rng(tohum+3); n = int(h*w/(2900*kat*kat)); px, py, u = r.integers(0, w, n), r.integers(0, h, n), r.random((n, 2)); O = np.ascontiguousarray(O)      # toz, delik, çizik
    for a, c, (p, q) in zip(px, py, u): cv2.circle(O, (int(a), int(c)), 1 if p < .72 else 2 if p < .96 else 3, (.55, .68, .78) if q < .45 else (.80, .80, .82) if q < .80 else (.10, .08, .09), -1, cv2.LINE_AA)
    for _ in range(max(1, n//60)): a, c, t, l = r.integers(0, w), r.integers(0, h), r.uniform(0, 3.14), r.uniform(18, 90)*k; q = O[max(0, int(c-l)):int(c+l), max(0, int(a-l)):int(a+l)]; e = np.zeros(q.shape[:2], f32); v = np.linspace(-.5, .5, 9); eg = r.normal(0, .06)*l; P = np.stack([l+v*l*np.cos(t)-eg*np.cos(v*3)*np.sin(t), l+v*l*np.sin(t)+eg*np.cos(v*3)*np.cos(t)], 1); cv2.polylines(e, [np.round(P*8).astype(np.int32)], False, 1., 1, cv2.LINE_AA, 3); q += (e*.10)[..., None]
    return (np.clip(O, 0, 1)*255+.5).astype(np.uint8)
AYAR = {}                                               # AD -> mine() ek ayarları (gok, kor)
def ayar(ad): p = f'{KOK}/boya/{ad}_isik.json'; return json.load(open(p)) if os.path.exists(p) else {}
def boya_(ad, hizli=False, kutu=None):
    L, B = cizgi4(ad), bolge(ad); E = etiketle(ad, B, L); h, w = L.shape; a = ayar(ad); a = dict(gok=tuple(a.get('gok', (0, None))), kor=a.get('kor'), zemin=a.get('zemin', 'yesil'))
    if kutu:                                             # 4x kesit (kenar payıyla)
        x0, y0, x1, y1 = [int(v) for v in kutu]; p = 24; X0, Y0, X1, Y1 = max(0, x0-p), max(0, y0-p), min(w//4, x1+p), min(h//4, y1+p); kr = [(q[0]-X0, q[1]-Y0, q[2], q[3]) for q in a['kor']] if a['kor'] else None; gk = (a['gok'][0]-Y0, (a['gok'][1] or h/4)-Y0); O = mine(L[Y0*4:Y1*4, X0*4:X1*4], E[Y0*2:Y1*2, X0*2:X1*2], B, a['zemin'], gok=gk, kor=kr); O = O[(y0-Y0)*4:(y1-Y0)*4, (x0-X0)*4:(x1-X0)*4]; o = f'{VERI}/sb/kz_{ad}.jpg'; cv2.imwrite(o, O, [1, 92]); print(o, O.shape); return O
    if hizli: L2 = cv2.resize(L, (w//2, h//2), interpolation=cv2.INTER_AREA); O = mine(L2, cv2.resize(E.astype(np.int16), (w//4, h//4), interpolation=cv2.INTER_NEAREST), B, kat=2, **a); o = f'{VERI}/sb/hz_{ad}.jpg'; cv2.imwrite(o, O, [1, 90]); print(o, O.shape); return O
    O = mine(L, E, B, **a); cv2.imwrite(f'{TAHTA}/{ad}_mine.png', O, [cv2.IMWRITE_PNG_COMPRESSION, 1]); np.save(f'{TAHTA}/{ad}_etiket.npy', E.astype(np.int16)); print(ad, O.shape, len(B), 'bölge'); by.piramit(ad, O); return O
if __name__ == '__main__':
    k, ad = sys.argv[1:3]; boya_(ad, hizli=k == 'hizli', kutu=tuple(map(float, sys.argv[3:7])) if len(sys.argv) > 6 else None)
