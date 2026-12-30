"""Parçalar arası geçişler: ışıklı iki kareden bir kare. (A, B, u, t, S) -> uint8 HxWx3."""
from ortak import *
def _s(u): return u*u*(3-2*u)
def savur_(A, B, u, t, S): return savur(A, B, u, 1)
_KP = {}
def _kanat_isikli(S):
    """Tahtırevanın kendi perdesi: kadife kıvrımlar, iç kenarda sırma kordon ve saçak. Bir kez ışıklanır, sonra kayar."""
    if S not in _KP:
        b = Bez(S); b.parca(dik(-80, -80, 2000, 1160), BORDO, 'kadife', 10, 1, 0, kal=.8); r = _r(511)
        for i in range(21): x = 40+92*i+r.uniform(-14, 14); b.kivrim([(x, -40), (x+r.uniform(-16, 16), 400), (x+r.uniform(-20, 20), 760), (x+r.uniform(-24, 24), 1130)], 40, 22)
        for x in (1868, 1842): b.kordon(yol([(x, -40), (x, 1130)]), ALTIN, 10 if x > 1850 else 5, h=9)
        b.parca(dik(1880, -40, 1930, 1130), rgb('3a0a16'), 'kadife', 6, 10, 4); L = isik_((-.42, -.70, .56), (1.10, .94, .74), (.30, .27, .32), (.10, .07, .06), [], None, 1.05, ruz=0); im = np.asarray(isikla(b, L, 0., S)); _KP[S] = im[:, :int(1872*S)].copy()
    return _KP[S]
def perde(A, B, u, t, S):
    """İki kanat kapanır (u<.5), kapalıyken resim değişir, açılır. Kanat açılırken kıvrımları sıkışır."""
    A, B = np.asarray(A), np.asarray(B); h, w = A.shape[:2]; o = (A if u < .5 else B).copy(); q = _s(min(1, u/.46)) if u < .5 else 1-_s(max(0, (u-.54)/.46)); K = _kanat_isikli(S); d = int(round(q*(w/2+2)))
    if d < 2: return o
    c = max(d, int(w*.5*(.42+.58*q))); k = cv2.resize(K, (c, h), interpolation=cv2.INTER_AREA)[:, -d:]; g = np.exp(-np.arange(int(70*S)+1)/(26*S))*.45*min(1, q*3)
    e = min(len(g), w//2-d)
    if e > 0: o[:, d:d+e] = (o[:, d:d+e]*(1-g[:e])[None, :, None]).astype(np.uint8); o[:, w-d-e:w-d] = (o[:, w-d-e:w-d]*(1-g[:e][::-1])[None, :, None]).astype(np.uint8)
    o[:, :min(d, w//2+1)] = k[:, :min(d, w//2+1)]; r = k[:, ::-1]; o[:, w-d:] = r; return o

def pencere(A, B, u, t, S, k=(793, 84, 1210, 440), geri=True, rad=0):
    """A, B'nin içindeki bir pencereye çekilir (kamera geri çıkar). k: pencerenin B'deki yeri (1920x1080)."""
    A, B = np.asarray(A), np.asarray(B); h, w = A.shape[:2]; x0, y0_, x1, y1_ = [q*S for q in k]; u = _s(u); bw, bh = x1-x0, y1_-y0_; Z = max(w/bw, h/bh); z = math.exp(math.log(Z)*(1-u)); f = (z-1)*Z/((Z-1)*z); mx, my = (x0+x1)/2, (y0_+y1_)/2      # z=Z iken pencere kareyi doldurur
    cx, cy = lerp(w/2, mx, f), lerp(h/2, my, f); M = np.float32([[z, 0, w/2-cx*z], [0, z, h/2-cy*z]]); o = cv2.warpAffine(B, M, (w, h), flags=cv2.INTER_LINEAR, borderMode=cv2.BORDER_REPLICATE)
    Xc, Yc = (mx-cx)*z+w/2, (my-cy)*z+h/2; r = 2*max(max(min(bw*z/2, Xc), min(bw*z/2, w-Xc))/w, max(min(bh*z/2, Yc), min(bh*z/2, h-Yc))/h)      # pencere kareyi doldururken resim tam ölçüsüne iner, sonda sıçramaz
    N = np.float32([[r, 0, Xc-w*r/2], [0, r, Yc-h*r/2]]); a = cv2.warpAffine(A, N, (w, h), flags=cv2.INTER_AREA if r < .6 else cv2.INTER_LINEAR, borderMode=cv2.BORDER_REPLICATE)
    X0, Y0, X1, Y1 = (x0-cx)*z+w/2, (y0_-cy)*z+h/2, (x1-cx)*z+w/2, (y1_-cy)*z+h/2; r_ = max(.02, max(2., (rad*S if rad else .045*min(bw, bh))*z)*_s(min(1, u/.14))); e = 9*S*min(1.6, max(1., z**.5)); g = 1-sm(u, .80, 1.)
    yy, xx = np.mgrid[0:h, 0:w].astype(np.float32)                                         # resim kesilmiş kâğıt değil, kenarı bastırılmış bez: yuvarlak köşe, krem pay, altın teyel, gölge
    def dd(ox=0., oy=0.): qx, qy = np.abs(xx-(X0+X1)/2-ox)-(X1-X0)/2+r_, np.abs(yy-(Y0+Y1)/2-oy)-(Y1-Y0)/2+r_; return np.hypot(np.maximum(qx, 0), np.maximum(qy, 0))+np.minimum(np.maximum(qx, qy), 0)-r_
    D = dd(); Ds = dd(5*S, 9*S); go = (np.clip(1-Ds/(26*S), 0, 1)**2*.42*g*(D > 0))[..., None]; dis = np.clip(e-D+.5, 0, 1); ic = np.clip(.5-D, 0, 1); pay = (dis*(1-ic)*g)[..., None]; tey = np.clip(1.6*S-np.abs(D-e*.52)+.5, 0, 1)*(((xx+yy)/S % 24) < 14); hem = np.array([226, 208, 172], np.float32)*(1-tey[..., None])+np.array([172, 122, 52], np.float32)*tey[..., None]
    o = o*(1-go); o = o*(1-pay)+hem*pay; m = (ic*g)[..., None]; return np.clip(o*(1-m)+a*m+.5, 0, 255).astype(np.uint8)
def dal(A, B, u, t, S, k=(793, 84, 1210, 440), rad=0):
    """Tersi: kamera A'nın içindeki bir yere dalar, orada B vardır."""
    return pencere(B, A, 1-u, t, S, k, True, rad)
def yildirim(A, B, u, t, S):
    """Sayfa tepeden aşağı altın bir yıldırımla yarılır, iki yarısı ayrılır; arkası fırtına."""
    A, B = np.asarray(A), np.asarray(B); h, w = A.shape[:2]; r = _r(521); Y = np.linspace(-.02, 1.02, 13); X = .52+.085*np.where(np.arange(13) % 2, 1, -1)*r.uniform(.5, 1.15, 13)+.02*np.linspace(1, -1, 13); yy = np.arange(h)/h; xx = np.interp(yy, Y, X)*w
    g = min(1, u/.26); d = _s(max(0, (u-.30)/.70))**1.15*w*.66; G = np.arange(w)[None, :]; e = xx[:, None]; o = np.empty_like(A); k = int(d); L = np.zeros_like(A); R = np.zeros_like(A)
    if k == 0: o[:] = A; sol = np.ones((h, w), bool); sag = ~sol
    else: L[:, :w-k] = A[:, k:]; R[:, k:] = A[:, :w-k]; sol = G < e-k; sag = G > e+k; o[:] = B; o[sol] = L[sol]; o[sag] = R[sag]
    f = o.astype(np.float32)
    if k: ds = np.where(G < e, G-(e-k), (e+k)-G); go = np.clip(ds/(46*S), 0, 1)*(~sol)*(~sag); f *= np.where(sol | sag, 1, .45+.55*go)[..., None]       # kalkan sayfanın gölgesi
    kal = 9*S; c1, c2 = np.array([255, 206, 96], np.float32), np.array([255, 246, 214], np.float32)
    for es in ((e-k, e+k) if k else (e,)):
        q = np.abs(G-es); m = np.exp(-(q/kal)**2)*(yy[:, None] <= g*1.05)*(1-_s(max(0, (u-.80)/.20))); f = f*(1-m[..., None])+(c1 if u > .34 else c2)*m[..., None]
    if u < .42: gl = max(0, 1-abs(u-.24)/.18); f = f+(np.exp(-(np.abs(G-e)/(260*S)))*(yy[:, None] <= g*1.05))[..., None]*np.array([170, 170, 230], np.float32)*gl
    return np.clip(f, 0, 255).astype(np.uint8)
def yagmur(A, B, u, t, S, n=64):
    """Yağmur iplikleri: kare dikey ipliklere ayrılır, iplikler aşağı akar, arkasında yeni resim."""
    A, B = np.asarray(A), np.asarray(B); h, w = A.shape[:2]; r = _r(531); K = np.linspace(0, w, n+1).astype(int); o = B.copy()
    for i in range(n):
        a = r.uniform(0, .42); q = max(0, min(1, (u-a)/(1-.42))); d = int(q*q*(h*1.06)); x0, x1 = K[i], K[i+1]
        if d < h: o[d:, x0:x1] = A[:h-d, x0:x1]; e = max(1, int(2*S)); (o.__setitem__((slice(d, None), slice(x0, x0+e)), (o[d:, x0:x0+e]*.6).astype(np.uint8)) if d else None)
        if 0 < d < h: s_ = int(26*S); y = max(0, d-s_); o[y:d, x0:x1] = (o[y:d, x0:x1]*np.linspace(1, .5, d-y)[:, None, None]).astype(np.uint8)
    return o
_KG = {}
def _kagit(h, w):
    """Mektubun arka yüzü: lifli kâğıt, kenarı koyuca."""
    if (h, w) not in _KG:
        r = np.random.default_rng(5); n = cv2.resize(r.normal(0, 1, (h//3+1, w//9+1)).astype(np.float32), (w, h), interpolation=cv2.INTER_CUBIC)*.016+cv2.resize(r.normal(0, 1, (h//40+2, w//40+2)).astype(np.float32), (w, h), interpolation=cv2.INTER_CUBIC)*.022; _KG[(h, w)] = (np.array([238, 223, 188], np.float32)[None, None]*(1+n[..., None]))
    return _KG[(h, w)]
def katla(A, B, u, t, S, yon=1, muhur=(46, 122, 74)):
    """Kare bir mektup gibi katlanır (üst, alt, iki yan), küçülür; kapağı ve yeşil mührüyle iki kişinin arasından yukarı uçar."""
    A, B = np.asarray(A), np.asarray(B); h, w = A.shape[:2]; k_ = lambda a, b: _s(min(1, max(0, (u-a)/(b-a)))); k1, k2, k3, k4 = k_(0, .20), k_(.13, .33), k_(.28, .44), k_(.38, .54); uc = max(0, (u-.60)/.40); a, c = h//3, h-h//3; e, g = w//3, w-w//3; K = _kagit(h, w); P = np.zeros((h, w, 3), np.float32); M = np.zeros((h, w), np.float32); P[a:c] = A[a:c, :, :3]; M[a:c] = 1; go = lambda k: 1-.38*math.sin(math.pi*k)
    def dik_(src, arka, k, ust):                                                          # k 0: açık, 1: ortanın üstüne kapanmış
        q = 1-2*k; n = int(abs(q)*src.shape[0])
        if n < 1: return
        s = cv2.resize(np.ascontiguousarray((src if q > 0 else arka)[..., :3].astype(np.float32)), (w, n), interpolation=cv2.INTER_AREA)*go(k); y0, y1 = ((a-n, a) if q > 0 else (a, a+n)) if ust else ((c, c+n) if q > 0 else (c-n, c)); P[y0:y1] = s[:y1-y0]; M[y0:y1] = 1; (cv2.line(P, (0, y1 if ust else y0), (w, y1 if ust else y0), (150, 128, 92), max(1, int(3*S))) if q < 0 else None)
    dik_(A[c:], K[c:], k2, False); dik_(A[:a], K[:a], k1, True)
    if k1 > .5 and k2 > .5: dik_(A[c:], K[c:], k2, False)
    def yan_(k, sol):
        n0 = e if sol else w-g; q = 1-2*k; n = int(abs(q)*n0); src = P[a:c, :e].copy() if sol else P[a:c, g:].copy(); (P[a:c].__setitem__((slice(None), slice(0, e) if sol else slice(g, w)), 0), M.__setitem__((slice(a, c), slice(0, e) if sol else slice(g, w)), 0))
        if n < 1: return
        s = cv2.resize(np.ascontiguousarray(src if q > 0 else K[a:c, :n0]), (n, c-a), interpolation=cv2.INTER_AREA)*go(k); x0, x1 = ((e-n, e) if q > 0 else (e, e+n)) if sol else ((g, g+n) if q > 0 else (g-n, g)); P[a:c, x0:x1] = s; M[a:c, x0:x1] = 1; (cv2.line(P, (x1 if sol else x0, a), (x1 if sol else x0, c), (150, 128, 92), max(1, int(3*S))) if q < 0 else None)
    if k3 > 0: yan_(k3, True)
    if k4 > 0: yan_(k4, False)
    if k3 > .5 and k4 > 0 and k4 < .5: pass
    b_ = _s(min(1, max(0, (u-.50)/.08)))
    if b_ > 0:                                                                             # zarfın kapağı (V) ve yeşil mühür; çapraz bağ küçük boyda haç okunuyordu
        m = tuple(float(v) for v in muhur); x = w//2; y = int(a+(c-a)*.56); [cv2.line(P, (q_, a), (int(q_+(x-q_)*b_), int(a+(y-a)*b_)), (150, 128, 92), max(1, int(7*S)), cv2.LINE_AA) for q_ in (e, g)]; [cv2.circle(P, (x, y), int(q*S*b_), tuple(v*f for v in m), -1, cv2.LINE_AA) for q, f in ((54, .62), (45, 1.06), (30, .84))]
    z = lerp(1., .66, k_(.10, .56))*lerp(1., .30, uc**1.2); an = yon*(-9*k_(.35, .6)+34*uc); X = w/2+yon*w*.05*math.sin(uc*5); Y = h/2+h*.05*math.sin(math.pi*min(1, uc*3))-h*.80*uc**1.9; R = cv2.getRotationMatrix2D((w/2, h/2), an, z); R[0, 2] += X-w/2; R[1, 2] += Y-h/2
    p = cv2.warpAffine(P, R, (w, h), flags=cv2.INTER_AREA if z < .6 else cv2.INTER_LINEAR); m = cv2.warpAffine(M, R, (w, h)); g_ = cv2.GaussianBlur(np.roll(np.roll(m, int(18*S), 0), int(12*S), 1), (0, 0), 16*S); f = B[..., :3].astype(np.float32)*(1-.5*g_*(1-m))[..., None]; return np.clip(f*(1-m[..., None])+p*m[..., None], 0, 255).astype(np.uint8)
def gozkapagi(A, B, u, t, S):
    """Göz kapanır, açılır: iki kapak, kirpikler; A'dan B'ye bakışın içinden geçilir."""
    A, B = np.asarray(A), np.asarray(B); h, w = A.shape[:2]; o = (A if u < .46 else B).copy(); q = _s(min(1, u/.40)) if u < .46 else 1-_s(max(0, (u-.52)/.48)); X = np.linspace(-1, 1, w); kub = 1-.55*X**2; us = lerp(-.25, .56, q)*h*np.where(q > .97, 1., kub*q+1*(1-q)*0+(1-q)*.6+q*(1-kub)*q); al = h-lerp(-.32, .46, q)*h*(kub*(1-q)+q)
    y = np.arange(h)[:, None]; K = np.array([92, 52, 36], np.float32); f = o.astype(np.float32)
    for e, z in ((us[None, :], 1), (al[None, :], -1)):
        d = (e-y)*z; m = np.clip(d/2+.5, 0, 1); ton = np.clip(d/(h*.5), 0, 1); c = K*(1-.45*ton)[..., None]; f = f*(1-m[..., None])+c*m[..., None]; kr = np.exp(-(np.abs(d)/(9*S))**2)*(q > .02); f = f*(1-kr[..., None])+np.array([22, 12, 14], np.float32)*kr[..., None]; go = np.clip(1+d/(70*S), 0, 1)*(d < 0)*.6; f *= (1-go*q)[..., None]
    return np.clip(f, 0, 255).astype(np.uint8)
def disk(A, B, u, t, S, a=(960, 540, 497), b=(200, 100, 60), tur=1, ay=.0, yay=0.):
    """A'daki yuvarlak yerinden kopar, havada döner, küçülüp B'deki yuvarlağın yerine oturur (akçe ay olur)."""
    A, B = np.asarray(A), np.asarray(B); h, w = A.shape[:2]; q = _s(min(1, u/.92)); r = math.exp(lerp(math.log(a[2]), math.log(b[2]), q)); x, y = lerp(a[0], b[0], q**1.15)+yay*math.sin(math.pi*q), lerp(a[1], b[1], q)-150*math.sin(math.pi*q); k = r/a[2]; c = math.cos(2*math.pi*tur*_s(min(1, u/.90))); f = _s(min(1, max(0, (u-.05)/.50)))
    z = 1+.25*f; M = np.float32([[z, 0, (1-z)*a[0]*S], [0, z, (1-z)*a[1]*S]]); Z = cv2.warpAffine(A, M, (w, h), borderMode=cv2.BORDER_REFLECT); mm = np.zeros((h, w), np.float32); cv2.circle(mm, (int(a[0]*S), int(a[1]*S)), int(a[2]*S), 1., -1, cv2.LINE_AA)
    o = Z.astype(np.float32)*(1-f)+B.astype(np.float32)*f; kx = k*max(.04, abs(c)); T = np.float32([[kx, 0, (x-kx*a[0])*S], [0, k, (y-k*a[1])*S]]); D = cv2.warpAffine(A, T, (w, h), flags=cv2.INTER_AREA).astype(np.float32); m = cv2.warpAffine(mm, T, (w, h)); D = np.clip(D*(1+.55*(1-abs(c))*math.sin(math.pi*min(1, u/.9))), 0, 255)
    g = cv2.GaussianBlur(np.roll(m, int(16*S), 0), (0, 0), 14*S)*(1-q); o *= (1-.45*g*(1-m))[..., None]; m = (m*(1-_s(max(0, (u-.82)/.18))))[..., None]; return np.clip(o*(1-m)+D*m, 0, 255).astype(np.uint8)
def isikli_ust(o, U, L, t, S):
    """Işıklı karenin üstüne kumaş katı koyar."""
    import ortak; m = np.asarray(U.dizi()[0])[..., 3].astype(np.float32)/255; h, w = np.asarray(o).shape[:2]; c = np.asarray(ortak.isikla(U, L, t, S)).astype(np.float32)[:h, :w]; m = m[:h, :w, None]; return np.clip(np.asarray(o).astype(np.float32)*(1-m)+c*m, 0, 255).astype(np.uint8)
KAR_L = None
def kar(A, B, u, t, S, renk1='f4f6f8', renk2='dfe6f0', L=None):
    """Kar (ya da köpük, buhar) yığını kareyi örter, geçince ardından B çıkar."""
    import ortak as O; X, Y = np.meshgrid(np.arange(np.asarray(A).shape[1])/S, np.arange(np.asarray(A).shape[0])/S); q = lerp(-900, 3000, u); m = np.clip((q-90+.25*(540-Y)-X)/420+.5+.42*np.sin(X*.006+Y*.004+t)+.25*np.sin(X*.013-Y*.011-t*2), 0, 1)[..., None]; o = np.asarray(A)*(1-m)+np.asarray(B)*m; U = O.Bez(S, saydam=True)
    for i in range(16): r = O._r(696, i); x, y = q+r.uniform(-300, 300), -60+1240*((i*.618) % 1); O.bulut(U, x-90+.25*(540-y), y+70, r.uniform(.9, 1.5), O.kar(O.rgb(renk1), O.rgb(renk2), r.random()), .95, tohum=i+200, ic=O.rgb('ffffff'), h=70, n=6)
    return isikli_ust(o, U, L or O.isik_((.40, -.70, .54), (.98, .98, 1.08), (.32, .34, .42), (.10, .10, .13), [], None, 1.05, ruz=0.), t, S)

def erit(A, B, u, t, S): u = _s(u); return (A*(1-u)+B*u).astype(np.uint8)

def _duz(P, n=128):
    """Çokgeni saat yönünde, tepe ışınından başlatıp eşit aralıkla örnekler; iki şekil noktası noktasına eşleşsin."""
    P = np.array(P, np.float64)
    if (np.roll(P[:, 0], -1)-P[:, 0])@(np.roll(P[:, 1], -1)+P[:, 1]) > 0: P = P[::-1]
    Q = np.vstack([P, P[:1]]); d = np.r_[0, np.cumsum(np.hypot(*np.diff(Q, axis=0).T))]; s = np.linspace(0, d[-1], 4*n, endpoint=False); R = np.stack([np.interp(s, d, Q[:, i]) for i in (0, 1)], 1); lo, hi = R.min(0), R.max(0); m = (lo+hi)/2
    k = int(np.argmin(np.where(R[:, 1] < m[1], np.abs(R[:, 0]-m[0]), 1e9))); return np.roll(R, -k, 0)[::4]
def _delik(I, P, S, ters=False):
    """Resimden parçayı çıkarır: yeri çevresinin rengiyle dolar (parça havadayken altında kopyası durmasın). ters: parça kalır, dışı parçanın kendi rengiyle dolar."""
    h, w = I.shape[:2]; m = np.zeros((h, w), np.uint8); cv2.fillPoly(m, [np.round(P*S*16).astype(np.int32)], 255, cv2.LINE_AA, 4); e = np.ones((int(9*S)|1,)*2, np.uint8); m = 255-cv2.erode(m, e) if ters else cv2.dilate(m, e); k = max(1, int(round((8 if ters else 16)*S))); a = cv2.resize(m, (w//k, h//k), interpolation=cv2.INTER_AREA).astype(np.float32)/255; s = cv2.resize(I.astype(np.float32), (w//k, h//k), interpolation=cv2.INTER_AREA); g = 1-a; g[g < .98] = 0
    T, G = np.zeros_like(s), np.zeros_like(a)
    for sg in (2, 5, 12, 30): q = 10.**(-sg/4); T += q*cv2.GaussianBlur(s*g[..., None], (0, 0), sg); G += q*cv2.GaussianBlur(g, (0, 0), sg)
    d = cv2.resize(T/np.maximum(G, 1e-12)[..., None], (w, h), interpolation=cv2.INTER_CUBIC); m = cv2.GaussianBlur(m, (0, 0), max(.6, 2*S)).astype(np.float32)[..., None]/255; return I*(1-m)+d*m
_IZ = {}
def _tasi_iz(ad, k, u, P):
    """Sahnenin kendi kamerası yürürken parça yerinden kaymasın: gecis_izi.json'daki ölçülmüş kayma (gecis_izi.py) çokgene uygulanır."""
    if not _IZ:
        import json, os; y = os.path.join(os.path.dirname(os.path.abspath(__file__)), 'gecis_izi.json'); _IZ.update(json.load(open(y)) if os.path.exists(y) else {}); _IZ[''] = 1
    if ad not in _IZ: return P
    L = _IZ[ad][k]; U = [q[0] for q in L]; M = np.array([np.interp(u, U, [q[1][i] for q in L]) for i in range(6)]).reshape(2, 3); return P@M[:, :2].T+M[:, 2]
def _sik(P, n=14, yum=5):
    P = np.array(P, np.float64); Q = np.roll(P, -1, 0); k = np.linspace(0, 1, n, endpoint=False)[None, :, None]; R = (P[:, None]*(1-k)+Q[:, None]*k).reshape(-1, 2); z = np.exp(-(np.arange(-12, 13)/yum)**2/2); z /= z.sum(); return np.stack([np.convolve(np.r_[R[-12:, i], R[:, i], R[:12, i]], z, 'valid') for i in (0, 1)], 1)
def bicim(A, B, u, t, S, pa=None, pb=None, kalk=46, bas=.04, son=.90, don=0., genis=230, iz='', ta=None, tb=None, tam=False):
    """Dönüşüm: A'daki bir şey (pa) yerinden kalkar, biçim değiştirerek B'deki başka bir şey (pb) olur; dünya onun çevresinde değişir."""
    A, B = np.asarray(A)[..., :3], np.asarray(B)[..., :3]; h, w = A.shape[:2]; a, b = (_sik(pa), _sik(pb)) if tam else (_duz(pa), _duz(pb)); a, b = _tasi_iz(iz, 'a', u, a), _tasi_iz(iz, 'b', u, b); ka, kb = a if ta is None else _tasi_iz(iz, 'a', u, _duz(ta)), b if tb is None else _tasi_iz(iz, 'b', u, _duz(tb)); q = _s(min(1, max(0, (u-bas)/(son-bas)))); hv = math.sin(math.pi*q); g = _s(min(1, max(0, (u-(.06 if tam else .26))/(.24 if tam else .44)))); P = a*(1-q)+b*q; P[:, 1] -= kalk*hv
    if don: c_ = P.mean(0); e = don*hv; P = (P-c_)@np.array([[math.cos(e), math.sin(e)], [-math.sin(e), math.cos(e)]])+c_
    c = P.mean(0)*S; Y, X = np.ogrid[:h, :w]; uz = np.sqrt((X-c[0])**2+((Y-c[1])*1.15)**2, dtype=np.float32); en = max(math.hypot(c[0]-i*w, (c[1]-j*h)*1.15) for i in (0, 1) for j in (0, 1)); ge = genis*S; r = lerp(-ge, en+ge, min(1, max(0, (u-.12)/.70))**1.25); f = np.clip((r-uz)/ge*.5+.5, 0, 1); f = (f*f*(3-2*f))[..., None]      # yeni dünya parçanın çevresinden yayılır
    o = _delik(B, b, S) if tam else _delik(A, a, S)*(1-f)+_delik(B, b, S)*f; m = np.zeros((h, w), np.uint8); cv2.fillPoly(m, [np.round(P*S*16).astype(np.int32)], 255, cv2.LINE_AA, 4); m = m.astype(np.float32)/255
    def kutu(I, p):
        l0, h0, l1, h1 = p.min(0), p.max(0), P.min(0), P.max(0); k = (h1-l1)/np.maximum(h0-l0, 1e-3); k, l0, l1 = (np.ones(2), h0, h1) if tam else (k, l0, l1); M = np.float32([[k[0], 0, (l1[0]-k[0]*l0[0])*S], [0, k[1], (l1[1]-k[1]*l0[1])*S]]); return cv2.warpAffine(I, M, (w, h), flags=cv2.INTER_AREA if min(k) < .6 else cv2.INTER_LINEAR, borderMode=cv2.BORDER_REPLICATE if tam else cv2.BORDER_REFLECT).astype(np.float32)
    if tam: B_ = _delik(B, kb, S, True).astype(np.float32); n_ = int(150*S); r_ = np.linspace(1, 0, n_)[:, None, None]; B_[:n_] = B_[:n_]*(1-r_)+np.median(B_[:n_].reshape(-1, 3), 0)*r_       # örtünün üstü bulut rengine düzleşir
    D = (kutu(A if tam else _delik(A, ka, S, True), a)*(1-g) if g < 1 else 0)+(kutu(B_ if tam else _delik(B, kb, S, True), b)*g if g > 0 else 0)
    if hv > .01:                                                                          # havadayken gölgesi düşer, kenarı ışık alır
        gl = cv2.GaussianBlur(np.roll(np.roll(m, int(26*S*hv), 0), int(16*S*hv), 1), (0, 0), max(1, 18*S)); o *= (1-.42*hv*gl*(1-m))[..., None]; ic = cv2.GaussianBlur(m, (0, 0), max(.8, 3.2*S)); D *= (1+.05*hv+.55*hv*np.clip(1-ic, 0, .5)*m)[..., None]
    y = 1-_s(max(0, (u-.92)/.08)); m = (m*y)[..., None]; o = o*(1-m)+D*m
    if u > .86: z = _s((u-.86)/.14); o = o*(1-z)+B*z
    if u < .06: z = 1-u/.06; o = o*(1-z)+A*z
    return np.clip(o, 0, 255).astype(np.uint8)
def kesim(A, B, u, t, S, y0_=905, y1_=862):
    """Terzi makası resmi sağdan sola keser; iki parça kumaş gibi ayrılıp düşer, arkasından yeni resim çıkar."""
    import ortak as O; from s_k import makas
    A, B = np.asarray(A), np.asarray(B); h, w = A.shape[:2]; X = np.arange(w)/S; yo = (y0_+(y1_-y0_)*(1920-X)/1920+16*np.sin(X/210.)+3.2*np.sin(X/23.)+1.6*np.sin(X/7.3)); Y = (np.arange(h)/S)[:, None]
    q = min(1., u/.50); xb = 2010-2330*(q*q*(3-2*q)*.5+q*.5); ac = np.clip((X-xb)/1920, 0, 2); d = 26*np.clip((X-xb)/260, 0, 1)**.7+90*ac**1.6*min(1, u/.5); v = max(0., (u-.42)/.58); v = v**1.9
    du, da = d*.55+v*900, d*.75+v*980; mx, my = np.meshgrid(np.arange(w, dtype=np.float32), np.arange(h, dtype=np.float32)); kiv = 1+.0*X
    ust = cv2.remap(A, mx, (my+(du*S)[None, :]).astype(np.float32), cv2.INTER_LINEAR, borderMode=cv2.BORDER_REFLECT).astype(np.float32); alt = cv2.remap(A, mx, (my-(da*S)[None, :]).astype(np.float32), cv2.INTER_LINEAR, borderMode=cv2.BORDER_REFLECT).astype(np.float32)
    e1, e2 = (yo-du)[None, :], (yo+da)[None, :]; k = (X > xb)[None, :]; m1, m2 = np.clip((e1-Y)*S+.5, 0, 1), np.clip((Y-e2)*S+.5, 0, 1); ac_ = np.where(k, 1., 0.)
    f = B.astype(np.float32); go = np.maximum(np.clip(1-(Y-e1-14)/70, 0, 1)*(Y > e1), np.clip(1-(e2-Y)/26, 0, 1)*(Y < e2)); f = f*(1-.62*go*(1-min(1, v)))[..., None]
    kr1, kr2 = np.clip((e1-Y)/13, 0, 1), np.clip((Y-e2)/13, 0, 1); kn = np.array([246, 232, 200], np.float32)
    ust = ust*(.80+.20*kr1)[..., None]*1.+0; alt = alt*(.92+.08*kr2)[..., None]; ks = lambda R, D: R+(kn-R)*(np.exp(-(D/3.6)**2)*(D > -4)*.85)[..., None]
    ust, alt = ks(ust, e1-Y), ks(alt, Y-e2); f = f*(1-m1[..., None])+ust*m1[..., None]; f = f*(1-m2[..., None])+alt*m2[..., None]; o = np.where((ac_ > 0)[..., None], f, A.astype(np.float32))
    if q < 1:
        U = O.Bez(S, saydam=True); y = float(np.interp(xb, X, yo)) if 0 <= xb <= 1920 else (y0_ if xb > 1920 else y1_); makas(U, xb+150, y+8, 1.55, -1.571+math.atan2(y0_-y1_, 1920)*-1*-1, .03+.17*abs(math.sin(q*math.pi*3.5)))
        o = isikli_ust(o, U, O.isik_((-.35, -.74, .58), (1.12, 1.02, .88), (.32, .30, .36), (.1, .08, .06), [], None, 1.05, ruz=0.), t, S)
    return np.clip(o, 0, 255).astype(np.uint8)

_YN = {}
def yanik(A, B, u, t, S, ox=.46, oy=.62):
    """Bez yanar: ortasından tutuşur, kenarı kor, çevresi kömür; delikten yeni resim görünür."""
    A, B = np.asarray(A), np.asarray(B); h, w = A.shape[:2]
    if (h, w) not in _YN:
        r = _r(577); kk = lambda n: cv2.resize(r.standard_normal((int(n*h/w)+3, n+3)).astype(np.float32), (w, h), interpolation=cv2.INTER_CUBIC); yy, xx = np.mgrid[0:h, 0:w].astype(np.float32); d = np.hypot((xx-ox*w)/w, (yy-oy*h)/w*1.15); d2 = np.hypot((xx-.78*w)/w, (yy-.30*h)/w*1.15)+.16; _YN[(h, w)] = np.minimum(d, d2)+.050*kk(7)+.026*kk(19)+.011*kk(60)+.005*kk(170)
    F = _YN[(h, w)]; lo, hi = np.percentile(F, [.02, 99.98]); e = lerp(lo-.10, hi+.05, u**1.25*.86+.14*u); D = F-e                                        # D<0: yanmış, delik
    ac = np.clip(-D/.0025, 0, 1)[..., None]; ko = np.clip(1-D/.085, 0, 1)*(D > 0); kor = np.exp(-(np.maximum(D, 0)/.0085)**2)*(D > -.0025); ti = .85+.15*np.sin(F*260+t*13); a = A.astype(np.float32); a = a*(1-.93*(ko**1.6))[..., None]; a = a+(kor*ti)[..., None]*np.array([255, 128, 34], np.float32)*1.05+(np.exp(-(np.maximum(D, 0)/.05)**2)*(D > 0))[..., None]*np.array([90, 30, 6], np.float32)*.55
    g = np.exp(-(np.maximum(-D, 0)/.030)**2)[..., None]*(D < 0)[..., None]; b = B.astype(np.float32)*(1-.35*g)+g*np.array([90, 38, 8], np.float32)*.6; return np.clip(a*(1-ac)+b*ac, 0, 255).astype(np.uint8)
