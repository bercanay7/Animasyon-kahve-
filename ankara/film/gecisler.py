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
    A, B = np.asarray(A), np.asarray(B); h, w = A.shape[:2]; x0, y0_, x1, y1_ = [q*S for q in k]; u = _s(u); bw, bh = x1-x0, y1_-y0_; Z = max(w/bw, h/bh); z = math.exp(math.log(Z)*(1-u)); f = (z-1)/(Z-1); mx, my = (x0+x1)/2, (y0_+y1_)/2      # z=Z iken pencere kareyi doldurur
    cx, cy = lerp(w/2, mx, f), lerp(h/2, my, f); M = np.float32([[z, 0, w/2-cx*z], [0, z, h/2-cy*z]]); o = cv2.warpAffine(B, M, (w, h), flags=cv2.INTER_LINEAR, borderMode=cv2.BORDER_REPLICATE)
    r = max(bw/w, bh/h)*z; N = np.float32([[r, 0, (mx-cx)*z+w/2-w*r/2], [0, r, (my-cy)*z+h/2-h*r/2]]); a = cv2.warpAffine(A, N, (w, h), flags=cv2.INTER_AREA if r < .6 else cv2.INTER_LINEAR, borderMode=cv2.BORDER_REPLICATE)
    m = np.zeros((h, w), np.float32); p0 = (int((x0-cx)*z+w/2), int((y0_-cy)*z+h/2)); p1 = (int((x1-cx)*z+w/2), int((y1_-cy)*z+h/2)); cv2.rectangle(m, p0, p1, 1., -1); q = max(1, int(3*S*z)); m = cv2.blur(m, (q, q)); m = (m*(1-sm(u, .80, 1.)))[..., None]; return (o*(1-m)+a*m+.5).astype(np.uint8)
def dal(A, B, u, t, S, k=(793, 84, 1210, 440)):
    """Tersi: kamera A'nın içindeki bir yere dalar, orada B vardır."""
    return pencere(B, A, 1-u, t, S, k)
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
        q = np.abs(G-es); m = np.exp(-(q/kal)**2)*(yy[:, None] <= g*1.05); f = f*(1-m[..., None])+(c1 if u > .34 else c2)*m[..., None]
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
