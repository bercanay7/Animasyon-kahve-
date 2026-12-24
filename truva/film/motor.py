"""Mine motoru: tek levhanın içinde gezen kamera, camda gezen ışık, parlayan altın, kesilmiş parçalar.
Dünya birimi = Cleveland'ın tam boy dosyasının pikseli (4430 x 4661; resmin içi 700..3870 x 700..4075).
Kare: BGR float32, 0..1. Bütün konumlar dünya biriminde; kam=(x,y,z): ekran ortasına gelen nokta ve 1080p'de birim başına piksel."""
import cv2, numpy as np, os, json, math, functools
from PIL import Image, ImageDraw, ImageFont
cv2.setNumThreads(1)
f32 = np.float32
VERI = os.environ.get('TRUVA_VERI', '/tmp/claude-0/s/168265060195/scratchpad/truva')      # büyük dosyalar depoda değil
H = int(os.environ.get('BOY', 1080)); W = H*16//9; S = H/1080
yy, xx = np.mgrid[0:H, 0:W].astype(f32)
uu, vv = (xx/W-.5)*2, (yy/H-.5)*2                     # -1..1 ekran koordinatı
# ---------- eğriler
def kis(x, a=0., b=1.): return a if x < a else b if x > b else x
def sg(x, a, b):                                      # yumuşak geçiş 0..1
    u = np.clip((x-a)/(b-a), 0, 1) if b != a else (np.asarray(x) >= a)*1.; return u*u*(3-2*u)
def io(u): u = kis(u); return u*u*u*(u*(6*u-15)+10)
def cik(u): u = kis(u); return 1-(1-u)**3               # hızlı başlar, yumuşak durur
def gir(u): u = kis(u); return u**3
def git(u, s=2.2): u = kis(u); return u**s/(u**s+(1-u)**s)      # göz sıçraması: ortada hızlı
def yay(t, f=2.2, d=5.): return 0. if t < 0 else math.exp(-d*t)*math.sin(2*math.pi*f*t)       # tık sonrası titreme
def kf(t, L, e=io):                                   # L: [(t, deger|tuple[, egri])]
    if t <= L[0][0]: return L[0][1]
    for a, b in zip(L, L[1:]):
        if t <= b[0]:
            u = (b[2] if len(b) > 2 else e)((t-a[0])/max(1e-6, b[0]-a[0])); p, q = a[1], b[1]
            return tuple(x+(y-x)*u for x, y in zip(p, q)) if isinstance(p, tuple) else p+(q-p)*u
    return L[-1][1]
def serbest(e): f = lambda u: e(u); f.serbest = True; return f      # bu geçiş keskinleştirilmesin (mızrağın uçuşu, geri sarma)
def kesme(u): return 0. if u < .5 else 1.              # düz kesme: yol() parçasının ortasında, bulanıksız
kesme.serbest = True
UZAK, HIZLI, NET = 2600., 1400., 26.                    # px (1080p): bundan uzak atlama düz kesme olur; bundan hızlı geçiş savrulmadır; karede bundan çok kayan görüntü çamurdur
@functools.lru_cache(4096)
def _keskin(e, T, D, lz, b0, b1):
    """Savrulmanın çamur karelerini en çok 5'e indirir (uçta kesişen yarım savrulmada 3'e): hareket ortada (ya da kesmenin dibinde) toplanır, iki uçtaki kadraj daha uzun okunur."""
    n = max(4, round(T*30)); M = D+700*lz; tek = 1 if b1 > .4 and b0 < .4 else -1 if b0 > .4 and b1 < .4 else 0
    def f(k):
        if tek > 0: return lambda p: p**k
        if tek < 0: return lambda p: 1-(1-p)**k
        return lambda p: p**k/(p**k+(1-p)**k) if 0 < p < 1 else p
    for k in (1., 1.4, 1.9, 2.5, 3.2, 4.):
        q = f(k); P = [q(kis(e(j/n))) for j in range(n+1)]
        if sum(abs(b-a)*M > NET for a, b in zip(P, P[1:])) <= (3 if tek else 5): return q
    return q
def yol(t, L, e=git):
    """Kamera yolu: [(t, (x,y,z)[, egri])]. Zoom logaritmik gider; uzaklaşırken/yaklaşırken bakılan nokta kaymaz. Hızlı geçişler kısalır, çok uzak atlama düz kesmedir (_keskin)."""
    if t <= L[0][0]: return L[0][1]
    for a, b in zip(L, L[1:]):
        if t <= b[0]:
            g = b[2] if len(b) > 2 else e; T = max(1e-6, b[0]-a[0]); u = g((t-a[0])/T); (x0, y0, z0), (x1, y1, z1) = a[1], b[1]; r = z1/z0; D = math.hypot(x1-x0, y1-y0)*math.sqrt(z0*z1); lz = abs(math.log(r))
            if T < 1.2 and (D+700*lz)/T > HIZLI and not hasattr(g, 'serbest'):
                b0, b1 = (g(.02)-g(0.))/.02, (g(1.)-g(.98))/.02
                if D > UZAK and b0 < .4 and b1 < .4: v = (t-a[0])/T; m = 26/D; u = m*io(v*2) if v < .5 else 1-m*(1-cik(v*2-1))
                else: u = _keskin(g, round(T, 3), round(D), round(lz, 2), round(b0, 1), round(b1, 1))(kis(u))
            z = z0*r**u; w = u if abs(r-1) < 1e-3 else (1-r**(-u))/(1-1/r)      # sabit noktalı zoom: konum 1/z ile doğrusal
            return x0+(x1-x0)*w, y0+(y1-y0)*w, z
    return L[-1][1]
def gur(t, tohum=0, f=1.):                             # yumuşak gürültü -1..1
    r = 0.
    for k, (g, a) in enumerate(((1, .55), (2.13, .3), (4.7, .15))): r += a*math.sin(2*math.pi*(t*f*g*.37+tohum*1.7+k*2.1))*math.cos(2*math.pi*(t*f*g*.21+tohum*.9+k))
    return r
def el(t, g=1., tohum=0): return gur(t, tohum, .5)*g, gur(t, tohum+7, .43)*g      # elde kamera salınımı (dünya birimi/z ile bölünür)
# ---------- levha: çok düzeyli, disk eşlemli
class Levha:
    """duzey: [(ölçek, x0, y0, renk.npy, ek.npy)] büyükten küçüğe; ek kanalları: altın, nx, ny (uint8)"""
    def __init__(s, ad): s.ad = ad; j = json.load(open(f'{VERI}/duzey/{ad}.json')); s.d = [(q['olcek'], q['x0'], q['y0'], np.load(f"{VERI}/duzey/{q['renk']}", mmap_mode='r'), np.load(f"{VERI}/duzey/{q['ek']}", mmap_mode='r')) for q in j]
    def sec(s, z, x0, y0, x1, y1):
        ic = [q for q in s.d if q[1] <= x0+.5 and q[2] <= y0+.5 and x1-.5 <= q[1]+q[3].shape[1]/q[0] and y1-.5 <= q[2]+q[3].shape[0]/q[0]] or s.d      # kadraj levhadan taşarsa da yakınlığa uygun düzey (eskiden en kaba düzeye düşer, zemin bulanırdı)
        u = [q for q in ic if q[0] >= z*.98]; return min(u, key=lambda q: q[0]) if u else max(ic, key=lambda q: q[0])
    def ciz(s, kam, rot=0., ek=True, kenar=cv2.BORDER_REFLECT_101):
        x, y, z = kam; z = z*S; c, n = math.cos(rot), math.sin(rot); hw, hh = W/2/z, H/2/z; r = abs(hw*c)+abs(hh*n), abs(hw*n)+abs(hh*c); k, ox, oy, A, B = s.sec(z, x-r[0], y-r[1], x+r[0], y+r[1])
        a0, b0 = max(0, int((x-r[0]-ox)*k)-3), max(0, int((y-r[1]-oy)*k)-3); a1, b1 = min(A.shape[1], int((x+r[0]-ox)*k)+4), min(A.shape[0], int((y+r[1]-oy)*k)+4)
        if a1-a0 < 2 or b1-b0 < 2: return np.zeros((H, W, 3), f32), np.zeros((H, W, 3), f32)+f32(.5)
        q = z/k; adim = max(1, int(1/q)) if q < .5 else 1; P = np.ascontiguousarray(A[b0:b1:adim, a0:a1:adim]); m = q*adim
        M = np.array([[m*c, -m*n, W/2-m/adim*((x-ox)*k-a0)*c+m/adim*((y-oy)*k-b0)*n], [m*n, m*c, H/2-m/adim*((x-ox)*k-a0)*n-m/adim*((y-oy)*k-b0)*c]], f32)
        ip = cv2.INTER_CUBIC if m > 1.15 else cv2.INTER_LINEAR; F = cv2.warpAffine(P, M, (W, H), flags=ip, borderMode=kenar).astype(f32)*f32(1/255)
        return F, (cv2.warpAffine(np.ascontiguousarray(B[b0:b1:adim, a0:a1:adim]), M, (W, H), flags=cv2.INTER_LINEAR, borderMode=kenar).astype(f32)*f32(1/255) if ek else None)
@functools.lru_cache(None)
def levha(ad='levha'): return Levha(ad)
# ---------- parça: kesilmiş figür (RGBA + altın/normal)
class Parca:
    """PNG (BGRA) + aynı adlı json: {"olcek":2,"x0":..,"y0":..,"mil":[x,y]}: x0,y0 levhadaki yeri (dünya birimi), mil: dönme noktası (dünya birimi)"""
    def __init__(s, ad):
        p = f'{KLASOR}/{ad}'; im = cv2.imread(p+'.png', cv2.IMREAD_UNCHANGED); j = json.load(open(p+'.json')) if os.path.exists(p+'.json') else {}
        s.ad, s.k, s.x0, s.y0 = ad, j.get('olcek', 1), j.get('x0', 0), j.get('y0', 0); a = im[..., 3:4].astype(f32)/255; s.h, s.w = im.shape[:2]; s.mil = j.get('mil', [s.x0+s.w/s.k/2, s.y0+s.h/s.k/2]); s.j = j; s.en, s.boy = s.w/s.k, s.h/s.k
        s.d = []; R = np.dstack([im[..., :3].astype(f32)*a, a*255]); E = ekle_hesapla(im[..., :3]).astype(f32); E = np.dstack([E*a, a*255])[..., :3]; k = s.k
        while True:
            s.d.append((k, (R+.5).astype(np.uint8), (E+.5).astype(np.uint8)))
            if min(R.shape[:2]) < 60: break
            R = cv2.resize(R, None, fx=.5, fy=.5, interpolation=cv2.INTER_AREA); E = cv2.resize(E, None, fx=.5, fy=.5, interpolation=cv2.INTER_AREA); k = k*.5
KLASOR = os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', 'parca')
@functools.lru_cache(None)
def parca(ad): return Parca(ad)
def ekle_hesapla(im):
    """altın maskesi ve ışık için yüzey eğimi (uint8 3 kanal)"""
    q = im.astype(f32); hsv = cv2.cvtColor(im, cv2.COLOR_BGR2HSV); h, s, v = [hsv[..., i].astype(f32) for i in range(3)]
    g = np.clip(1-np.abs(h-22)/11, 0, 1)*np.clip((s-45)/60, 0, 1)*np.clip((v-85)/85, 0, 1); L = q @ np.array([.114, .587, .299], f32); L = cv2.GaussianBlur(L, (0, 0), 1.1)
    nx = cv2.Sobel(L, cv2.CV_32F, 1, 0, ksize=3)*.55; ny = cv2.Sobel(L, cv2.CV_32F, 0, 1, ksize=3)*.55
    return np.dstack([g*255, np.clip(127.5+nx, 0, 255), np.clip(127.5+ny, 0, 255)]).astype(np.uint8)
def matris(kam, x, y, sc=1., rot=0., sx=1., sy=1., ayna=False, egim=0.):
    """parça pikselinden ekrana: (x,y) dünya noktası mile oturur"""
    X, Y, z = kam; return (X, Y, z*S, x, y, sc, rot, sx*(-1 if ayna else 1), sy, egim)
def koy(K, p, x=None, y=None, kam=None, sc=1., rot=0., sx=1., sy=1., ayna=False, a=1., ton=None, golge=0., gx=10, gy=14, gb=9, egim=0., bul=0., dolu=None, maske=None, kukla=None):
    """K: (kare, ek). Parçayı mili (x,y)'ye gelecek biçimde koyar (x,y verilmezse levhadaki kendi yeri). golge: 0..1 düşen gölge. ton: BGR çarpanı.
    dolu: (BGR, oran) düz renge boyar. bul: bulanıklık px. maske: ekran boyunda 0..1. kukla: ([(px,py)..], [(qx,qy)..]) parçanın KENDİ yerindeki dünya birimiyle iğneler ve gittikleri yer."""
    if isinstance(p, str): p = parca(p)
    F, E = K; x = p.mil[0] if x is None else x; y = p.mil[1] if y is None else y; X, Y, z = kam; z *= S; q = z*sc; d = p.d[0]
    for c in p.d:
        if c[0] >= q*.98: d = c
    k, R, Ek = d; m = q/k; cs, sn = math.cos(rot), math.sin(rot); ax, ay = m*sx*(-1 if ayna else 1), m*sy; mx, my = (p.mil[0]-p.x0)*k, (p.mil[1]-p.y0)*k; tx, ty = (x-X)*z+W/2, (y-Y)*z+H/2
    M = np.array([[ax*cs, -ay*sn+ay*egim*cs, 0], [ax*sn, ay*cs+ay*egim*sn, 0]], np.float64); M[:, 2] = (tx, ty)-M[:, :2] @ (mx, my)
    h, w = R.shape[:2]; ek = 0
    if kukla is not None: P, Q = (np.asarray(kukla[0], f32)-(p.x0, p.y0))*k, (np.asarray(kukla[1], f32)-(p.x0, p.y0))*k; ek = float(np.abs(P-Q).max())*1.25+2
    C = M[:, :2] @ np.array([[-ek, w+ek, -ek, w+ek], [-ek, -ek, h+ek, h+ek]], np.float64)+M[:, 2:]; pay = int(3*bul*S+4+(gb*3+max(abs(gx), abs(gy)))*S*(golge > 0)); x0, y0 = max(0, int(C[0].min())-pay), max(0, int(C[1].min())-pay); x1, y1 = min(W, int(C[0].max())+pay+1), min(H, int(C[1].max())+pay+1)
    if x1-x0 < 2 or y1-y0 < 2 or a <= 0: return K
    M[:, 2] -= (x0, y0); ip = cv2.INTER_CUBIC if m > 1.2 else cv2.INTER_LINEAR
    if kukla is None: r = cv2.warpAffine(R, M, (x1-x0, y1-y0), flags=ip); e = cv2.warpAffine(Ek, M, (x1-x0, y1-y0), flags=cv2.INTER_LINEAR)
    else:                                            # kaba ızgarada katı bükme, ekrana tek örnekleme
        kb, (gh, gw), adim = kaba_harita(h, w, P, Q, ek); kat = max(1, min(24, int(math.ceil(max(adim)*m/9)))); kb, adim = incelt(kb, kat), (adim[0]/kat, adim[1]/kat); T = M @ np.array([[adim[0], 0, -ek], [0, adim[1], -ek], [0, 0, 1]], np.float64); mp = cv2.warpAffine(kb, T, (x1-x0, y1-y0), flags=cv2.INTER_LINEAR, borderMode=cv2.BORDER_REPLICATE); r = cv2.remap(R, mp[..., 0], mp[..., 1], ip, borderMode=cv2.BORDER_CONSTANT); e = cv2.remap(Ek, mp[..., 0], mp[..., 1], cv2.INTER_LINEAR, borderMode=cv2.BORDER_CONSTANT)
    r = r.astype(f32)*f32(1/255); e = e.astype(f32)*f32(1/255)
    if bul > 0: r = cv2.GaussianBlur(r, (0, 0), bul*S); e = cv2.GaussianBlur(e, (0, 0), bul*S)
    al = r[..., 3:4]*a; c = r[..., :3]*a; e = e*a
    if maske is not None: u = maske[y0:y1, x0:x1, None]; al = al*u; c = c*u; e = e*u
    if ton is not None: c = c*np.asarray(ton, f32)
    if dolu is not None: c = c*(1-dolu[1])+al*np.asarray(dolu[0], f32)*dolu[1]
    f = F[y0:y1, x0:x1]
    if golge > 0:
        g = cv2.GaussianBlur(cv2.warpAffine(al[..., 0], np.array([[1, 0, gx*S], [0, 1, gy*S]], f32), (x1-x0, y1-y0)), (0, 0), gb*S)[..., None]; f *= 1-g*golge
    f *= 1-al; f += c; E[y0:y1, x0:x1] = E[y0:y1, x0:x1]*(1-al)+e; return K
def incelt(g, kat):
    """kaba ızgarayı kayan noktayla inceltir. warpAffine ara değeri 1/32 hücre adımıyla okur: hücre ekranda büyükse kukla mozaik mozaik görünüyordu (kalabalık ekibi buldu)"""
    if kat < 2: return g
    def en(v, n, e): t = np.linspace(0, n-1, (n-1)*kat+1); i = np.minimum(t.astype(int), n-2); f = (t-i).astype(f32); f = f[:, None, None] if e == 0 else f[None, :, None]; return np.take(v, i, e)*(1-f)+np.take(v, i+1, e)*f
    return en(en(g, g.shape[0], 0), g.shape[1], 1).astype(f32)
def kaba_harita(h, w, p, q, ek, n=20, us=1.4):
    """hareketli en küçük kareler (katı): gidilen yerden kaynağa; kaba ızgara"""
    hh, ww = h+2*ek, w+2*ek; gh = max(4, int(round(n*hh/max(hh, ww)))+1); gw = max(4, int(round(n*ww/max(hh, ww)))+1); gy, gx = np.meshgrid(np.linspace(-ek, h+ek, gh), np.linspace(-ek, w+ek, gw), indexing='ij'); V = np.stack([gx, gy], -1).reshape(-1, 1, 2)
    D = V-q[None]; A = 1/np.maximum((D**2).sum(-1), 1.)**us; A /= A.sum(1, keepdims=True); qs = (A[..., None]*q[None]).sum(1); ps = (A[..., None]*p[None]).sum(1); Q = q[None]-qs[:, None]; P = p[None]-ps[:, None]
    c = (A*(Q*P).sum(-1)).sum(1); s = (A*(Q[..., 0]*P[..., 1]-Q[..., 1]*P[..., 0])).sum(1); n_ = np.maximum(np.hypot(c, s), 1e-9); c, s = c/n_, s/n_; d = V[:, 0]-qs; r = np.stack([c*d[:, 0]-s*d[:, 1], s*d[:, 0]+c*d[:, 1]], -1)+ps
    return r.reshape(gh, gw, 2).astype(f32), (gh, gw), (ww/(gw-1), hh/(gh-1))
# ---------- ışık ve bitiriş
_g = np.random.default_rng(3); GREN = [cv2.GaussianBlur(_g.normal(size=(H+64, W+64)).astype(f32), (0, 0), .75*max(1, S))*1.6 for _ in range(6)]
KEN = np.clip(1-(uu**2*.62+vv**2*.55)**1.35*.62, 0, 1)[..., None].astype(f32)
def isikla(K, t, lx=0., ly=-.5, guc=1., altin=1., cam=.5, renk=(.42, .80, 1.), don=False):
    """altın ve cam parlaması: ışık ekranın (lx,ly) noktasından gelir (-1..1), t ile yavaş gezer"""
    F, E = K; lx = lx+.35*math.sin(t*.31); ly = ly+.12*math.sin(t*.23+1); dx, dy = (lx-uu)*1.25, (ly-vv)*.8; n = 1/np.sqrt(dx*dx+dy*dy+.55); nx, ny = (E[..., 1]-.5)*5.2, (E[..., 2]-.5)*5.2
    sp = np.clip(.62*n+(nx*dx+ny*dy)*n*.75, 0, 1.6); sp = sp*sp; sp = sp*sp; g = E[..., 0]; F += (g*sp*1.25*altin*guc)[..., None]*np.array(renk, f32)
    if cam > 0:                                      # camın üstünden geçen geniş, yumuşak yansıma
        b = np.exp(-((uu*.86+vv*.5-lx*1.1+nx*.10)/.30)**2)*np.exp(-((vv-ly*.4)/1.5)**2); F += (b*.075*cam*guc)[..., None]*np.array((1., .93, .86), f32)
    return K
def parla(F, esik=.78, b=16, g=.5):                    # parlak yerlerden taşan ışık
    k = cv2.resize(F, (W//4, H//4), interpolation=cv2.INTER_AREA); k = np.clip(k-esik, 0, None); k = cv2.GaussianBlur(k, (0, 0), b*S/4); F += cv2.resize(k, (W, H), interpolation=cv2.INTER_LINEAR)*g/(1-esik); return F
def odak(F, cx=0., cy=0., r=.75, b=5., oran=1.):       # makro mercek: merkezin dışı yumuşar
    k = cv2.GaussianBlur(cv2.resize(F, (W//2, H//2), interpolation=cv2.INTER_AREA), (0, 0), b*S/2); k = cv2.resize(k, (W, H), interpolation=cv2.INTER_LINEAR); m = (sg(np.sqrt(((uu-cx)*1.25)**2+((vv-cy)*.95)**2), r, r+.75)*oran)[..., None]; F *= 1-m; F += k*m; return F
def ton(F, renk=(1, 1, 1), kont=1., doy=1., kar=0.):    # renk çarpanı, kontrast, doygunluk, karartma
    if doy != 1.: L = (F @ np.array([.114, .587, .299], f32))[..., None]; F = L+(F-L)*doy
    F = F*np.asarray(renk, f32)*(1-kar); return np.clip((F-.32)*kont+.32, 0, None) if kont != 1. else F
def gece(F, g=1.):                                     # ay ışığı: lacivert, beyazlar gümüş
    if g <= 0: return F
    L = (F @ np.array([.20, .55, .25], f32))[..., None]; N = L*np.array((.98, .66, .44), f32)*.72+F*np.array((.20, .13, .09), f32); return F*(1-g)+N*g
def bitir(F, i=0, ken=1., gren=.018, a=1.):
    F = F*(1-ken+ken*KEN); g = GREN[i % 6]; ox, oy = (i*37) % 64, (i*53) % 64; F += (g[oy:oy+H, ox:ox+W]*gren)[..., None]*(.35+.65*np.sqrt(np.clip(F.mean(2, keepdims=True), 0, 1))); F = np.clip(F, 0, None); F = np.where(F > .82, .82+(1-np.exp(-(F-.82)/.18))*.18, F)
    return np.clip(F*a*255+.5, 0, 255).astype(np.uint8)
def kara(): return np.zeros((H, W, 3), f32), np.dstack([np.zeros((H, W), f32), np.full((H, W), .5, f32), np.full((H, W), .5, f32)])
# ---------- beyaz şerit (levhadaki gibi)
FT = {}
def font(ad, b):
    if (ad, b) not in FT: FT[ad, b] = ImageFont.truetype(os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', 'font', ad+'.ttf'), b)
    return FT[ad, b]
@functools.lru_cache(200)
def _serit(s, b, tohum):
    """gerçek levhanın şeritleri gibi: beyaz mine, üst ve alt kenarda altın kahve fırça, elle yazılmış koyu harfler (BGRA, çarpılmış)"""
    o = 2 if b < 90 else 1; B = b*o; f = font('serit', B); r = np.random.default_rng(tohum*7+len(s)); ar = B*.13; G = [f.getlength(c) for c in s]; tw = sum(G)+ar*max(0, len(s)-1) if s else B*6.5; w, h = int(tw+B*1.9), int(B*1.62); pw, ph = w+int(B*.8), h+int(B*1.1); ox, oy = B*.4, B*.55; X = np.arange(pw, dtype=f32); u = np.clip((X-ox)/w, 0, 1); d = B*.10*np.sin(u*math.pi*1.15+.4+tohum)+B*.05*np.sin(u*9+tohum*2)
    yy_ = np.arange(ph, dtype=f32)[:, None]-oy-d[None]; egik = (yy_/h-.5)*B*.42; sol = (X[None]-ox-B*.12+egik)/(B*.05); sag = (ox+w-B*.12-X[None]+egik*.6)/(B*.05); ust, alt = yy_/(B*.035), (h-yy_)/(B*.035); al = np.clip(np.minimum(np.minimum(sol, sag), np.minimum(ust, alt))+.5, 0, 1).astype(f32); v = yy_/h
    n = cv2.resize(cv2.GaussianBlur(r.normal(size=(ph//int(B*.3+2)+4, pw//int(B*.3+2)+4)).astype(f32), (0, 0), 1), (pw, ph), interpolation=cv2.INTER_CUBIC); C = np.zeros((ph, pw, 3), f32)+np.array((.955, .955, .960), f32); g = np.clip(np.abs(v-.47)*2, 0, 1)**2.6; C *= (1-.20*g-.035*np.clip(n, -1.5, 1.5))[..., None]; C = C*(1-g[..., None]*.10)+np.array((.80, .70, .70), f32)*g[..., None]*.10
    def fir(vm, k0, k1, kal):                          # kenardaki altın kahve fırça
        kv = vm+.02*np.sin(u*7+tohum+vm*9); e = np.clip(1-np.abs(v-kv[None])/(kal*(.65+.5*np.clip(np.sin(np.clip((u-k0)/(k1-k0), 0, 1)*math.pi), 0, 1)**.6)[None]), 0, 1)*((u > k0) & (u < k1))[None]; return np.clip(e*3, 0, 1)*(.72+.16*np.clip(n, -1, 1))
    for e in (fir(.075, .05, .985, .075), fir(.925, .015, .95, .080)): C = C*(1-e[..., None])+np.array((.33, .56, .72), f32)*e[..., None]*(1+.10*n[..., None])
    L = Image.new('L', (pw, ph), 0); x = ox+(w-tw)/2
    for c, q in zip(s, G):
        k = Image.new('L', (int(q+B*.8), int(B*1.8)), 0); ImageDraw.Draw(k).text((B*.4, B*.9), c, font=f, fill=255, anchor='lm', stroke_width=max(1, int(B*.012))); k = k.rotate(float(r.normal(0, 1.6)), resample=Image.BICUBIC); i = int(np.clip(x+q/2, 0, pw-1)); L.paste(255, (int(x-B*.4), int(oy+d[i]+h*.505-B*.9+r.normal(0, B*.018))), k); x += q+ar
    T = np.asarray(L).astype(f32)/255; T = T*(.93+.07*np.clip(n, -1.4, .9)); C = C*(1-T[..., None])+np.array((.115, .10, .105), f32)*T[..., None]; ku = np.clip(1-np.minimum(np.minimum(sol, sag), np.minimum(ust, alt))/2.2, 0, 1)*al; C *= (1-.45*ku)[..., None]; R = np.dstack([C*al[..., None], al])
    return cv2.resize(R, (pw//o, ph//o), interpolation=cv2.INTER_AREA) if o > 1 else R
def serit(F, s, x, y, b=44, ac=1., rot=0., a=1., tohum=0):
    """beyaz ad şeridi; x,y ekran pikseli (1080p), ac 0..1 soldan açılır"""
    if a <= 0 or ac <= 0: return F
    r = _serit(s, int(b*S), tohum); h, w = r.shape[:2]; q = r if ac >= 1 else r*(1-sg(np.arange(w), w*(ac*1.12-.12), w*(ac*1.12)+1))[None, :, None].astype(f32); M = cv2.getRotationMatrix2D((w/2, h/2), math.degrees(-rot), 1); M[:, 2] += (x*S-w/2, y*S-h/2); q = cv2.warpAffine(q, M, (W, H), flags=cv2.INTER_LINEAR)
    g = cv2.GaussianBlur(np.roll(q[..., 3], (int(7*S), int(5*S)), (0, 1)), (0, 0), 8*S)[..., None]; F *= 1-g*.5*a; F *= 1-q[..., 3:]*a; F += q[..., :3]*a; return F
# ---------- deniz: çizgili suyun kıpırtısı
def dalga(K, kam, t, maske=None, g=5., boy=230., hiz=.55):
    """kareyi dünya konumuna bağlı dalgayla kaydırır. maske: ekran boyunda 0..1 (deniz nerede). g: genlik (dünya birimi)"""
    F, E = K; X, Y, z = kam; z *= S; x, y = (xx-W/2)/z+X, (yy-H/2)/z+Y; a = 2*math.pi/boy
    dy = np.sin(x*a+t*hiz*6.3+np.sin(y*a*1.3)*1.2)*.6+np.sin(x*a*2.3-t*hiz*4.1+y*a)*.28; dx = np.cos(x*a*.8+y*a*1.7+t*hiz*3.3)*.45; m = (1. if maske is None else maske)*g*z; mx, my = (xx+dx*m).astype(f32), (yy+dy*m).astype(f32)
    F[:] = cv2.remap(F, mx, my, cv2.INTER_LINEAR, borderMode=cv2.BORDER_REPLICATE); E[:] = cv2.remap(E, mx, my, cv2.INTER_LINEAR, borderMode=cv2.BORDER_REPLICATE); return K
# ---------- dünya -> ekran
def ek_(kam, x, y): X, Y, z = kam; return (x-X)*z*S+W/2, (y-Y)*z*S+H/2      # gerçek kare pikseli
def egri(P, n=60):
    """noktalardan geçen yumuşak eğri (Catmull-Rom)"""
    P = np.asarray(P, np.float64); Q = np.vstack([2*P[0]-P[1], P, 2*P[-1]-P[-2]]); o = []
    for i in range(1, len(Q)-2):
        u = np.linspace(0, 1, max(3, n//(len(P)-1)), endpoint=i == len(Q)-3)[:, None]; a, b, c, d = Q[i-1:i+3]; o.append(.5*((2*b)+(-a+c)*u+(2*a-5*b+4*c-d)*u*u+(-a+3*b-3*c+d)*u**3))
    return np.vstack(o)
def cizgi(F, P, kalin, renk, a=1., ic=None, E=None, golge=0., uc=(1., 1.), parlak=0., t=0.):
    """ekran pikselinde (gerçek kare) kalınlığı değişebilen yumuşak çizgi. kalin: px (sayı ya da dizi). E verilirse altın olarak işaretlenir."""
    P = np.asarray(P, f32); n = len(P); k = np.broadcast_to(np.asarray(kalin, f32), (n,)).copy()
    if n < 2: return F
    s = np.linspace(0, 1, n); k *= np.minimum(1, uc[0]+(1-uc[0])*np.clip(s*6, 0, 1))*np.minimum(1, uc[1]+(1-uc[1])*np.clip((1-s)*6, 0, 1)); pay = int(k.max()*2+12*S+6); x0, y0 = max(0, int(P[:, 0].min())-pay), max(0, int(P[:, 1].min())-pay); x1, y1 = min(W, int(P[:, 0].max())+pay), min(H, int(P[:, 1].max())+pay)
    if x1-x0 < 3 or y1-y0 < 3: return F
    d = np.gradient(P, axis=0); d /= np.maximum(np.linalg.norm(d, axis=1, keepdims=True), 1e-6); nn = np.stack([-d[:, 1], d[:, 0]], 1)*(k/2)[:, None]; q = np.vstack([P+nn, (P-nn)[::-1]])-(x0, y0); m = np.zeros((y1-y0, x1-x0), np.uint8); cv2.fillPoly(m, [np.round(q*16).astype(np.int32)], 255, cv2.LINE_AA, 4)
    for j in (0, n-1): cv2.circle(m, tuple(int(v*16) for v in P[j]-(x0, y0)), int(max(.5, k[j]/2)*16), 255, -1, cv2.LINE_AA, 4)
    al = m.astype(f32)[..., None]*f32(a/255); f = F[y0:y1, x0:x1]
    if golge > 0: f *= 1-cv2.GaussianBlur(np.roll(al[..., 0], (int(6*S), int(4*S)), (0, 1)), (0, 0), 5*S)[..., None]*golge
    f *= 1-al; f += al*np.asarray(renk, f32)
    if E is not None: e = E[y0:y1, x0:x1]; g = cv2.GaussianBlur(m.astype(f32), (0, 0), max(.8, float(k.max())*.28)); nx = cv2.Sobel(g, cv2.CV_32F, 1, 0)*.004; ny = cv2.Sobel(g, cv2.CV_32F, 0, 1)*.004; e *= 1-al; e += al*np.dstack([np.ones_like(nx), np.clip(.5+nx, 0, 1), np.clip(.5+ny, 0, 1)])
    return F
ALTIN = (.34, .70, .92)
def iplik(K, P, u0=0., u1=1., kalin=5., t=0., a=1., renk=ALTIN, uc_isik=1.):
    """altın iplik: P ekran noktaları (1080p birimi), u0..u1 görünen aralık; ucu parlar"""
    F, E = K; Q = egri(P, 160)*S; L = np.r_[0, np.cumsum(np.linalg.norm(np.diff(Q, axis=0), axis=1))]; L /= max(L[-1], 1e-6); i = (L >= u0) & (L <= u1); Q = Q[i]
    if len(Q) < 3: return K
    cizgi(F, Q, kalin*S, renk, a, E=E, golge=.35, uc=(.3, .5))
    if uc_isik > 0 and u1 < 1: isik_noktasi(F, *(Q[-1]/S), 26*uc_isik, 1.1*a)
    return K
def isik_noktasi(F, x, y, r=30, g=1., renk=(.55, .86, 1.)):      # 1080p birimi
    x, y, r = x*S, y*S, r*S; R = int(r*4)+2; x0, y0, x1, y1 = max(0, int(x)-R), max(0, int(y)-R), min(W, int(x)+R), min(H, int(y)+R)
    if x1 <= x0 or y1 <= y0: return F
    d = ((xx[y0:y1, x0:x1]-x)**2+(yy[y0:y1, x0:x1]-y)**2)/(r*r); F[y0:y1, x0:x1] += ((np.exp(-d*1.6)*.8+np.exp(-d*.28)*.22)*g)[..., None]*np.array(renk, f32); return F
# ---------- göz: minedeki gibi beyaz ak, siyah çizgi
def goz(K, x, y, en, bakis=(0., 0.), kirp=0., rot=0., a=1., ak=(.93, .93, .94), iris=(.10, .08, .09), acik=.52, kas=0., cizgi_=1., ustkapak=(.80, .79, .82), ayna=False):
    """ekran konumunda (1080p birimi) göz boyar. en: göz genişliği. bakis: -1..1 (sağ +, aşağı +). kirp: 0 açık, 1 kapalı. kas: >0 kaş çizer"""
    F, E = K; x, y, en = x*S, y*S, en*S; o = 4 if en < 220 else 2; R = int(en*.95)+4; x0, y0 = int(x)-R, int(y)-R; n = 2*R; g = n*o
    if x0 >= W or y0 >= H or x0+n <= 0 or y0+n <= 0 or a <= 0: return K
    c, s = math.cos(rot), math.sin(rot); T = lambda P: (((np.asarray(P, np.float64)*((-1 if ayna else 1), 1)) @ np.array([[c, s], [-s, c]])*en+(x-x0, y-y0))*o*8).astype(np.int32); u = np.linspace(-.5, .5, 26); h = acik*(1-kirp)
    ust = np.stack([u, -h*.62*np.cos(u*math.pi)**.8-.02+u*.05], 1); alt = np.stack([u[::-1], h*.40*np.cos(u[::-1]*math.pi)**.9+.02+u[::-1]*.05], 1); M = lambda: np.zeros((g, g), np.uint8); m = M(); cv2.fillPoly(m, [T(np.vstack([ust, alt]))], 255, cv2.LINE_AA, 3); ir = M(); r = .215; bx, by = bakis[0]*.24, bakis[1]*.12-.03*acik; cv2.circle(ir, tuple(int(v) for v in T([(bx, by)])[0]), int(r*en*o*8), 255, -1, cv2.LINE_AA, 3); ir = cv2.bitwise_and(ir, m); pr = M(); cv2.circle(pr, tuple(int(v) for v in T([(bx-.07, by-.08)])[0]), int(.052*en*o*8), 255, -1, cv2.LINE_AA, 3); pr = cv2.bitwise_and(pr, ir); ln = M(); w = max(1, int(en*o*.052*cizgi_)); cv2.polylines(ln, [T(ust)], False, 255, int(w*1.9), cv2.LINE_AA, 3); cv2.polylines(ln, [T(alt)], False, 200, max(1, int(w*.8)), cv2.LINE_AA, 3)
    if kas > 0: v = np.linspace(-.55, .55, 20); cv2.polylines(ln, [T(np.stack([v, -.44-.10*np.cos(v*2.6)+v*.10*(kas-1)], 1))], False, 230, int(w*1.7), cv2.LINE_AA, 3)
    ka = M(); v = np.linspace(-.54, .54, 26); cv2.fillPoly(ka, [T(np.vstack([np.stack([v, -acik*.86*np.cos(v*2.7)-.05], 1), np.stack([v[::-1], acik*.52*np.cos(v[::-1]*2.7)+.05], 1)]))], 255, cv2.LINE_AA, 3)
    kc = lambda q: cv2.resize(q, (n, n), interpolation=cv2.INTER_AREA).astype(f32)[..., None]/255; m, ir, pr, ln, ka = map(kc, (m, ir, pr, ln, ka)); ka = cv2.GaussianBlur(ka, (0, 0), max(.6, en*.03))[..., None]; X0, Y0, X1, Y1 = max(0, x0), max(0, y0), min(W, x0+n), min(H, y0+n); sl = (slice(Y0-y0, Y1-y0), slice(X0-x0, X1-x0)); f = F[Y0:Y1, X0:X1]; G = lambda al, renk: (f.__imul__(1-al[sl]*a), f.__iadd__(al[sl]*a*np.asarray(renk, f32)))
    G(ka, ustkapak); G(m, ak); G(ir, iris); G(pr, (.95, .95, .95)); G(ln, (.07, .06, .08)); e = E[Y0:Y1, X0:X1]; q = np.maximum(ka, ln)[sl]*a; e *= 1-q; e += q*np.array((0, .5, .5), f32); return K
# ---------- hareket bulanıklığı (hızlı göz sıçramasında)
def hareket(F, dx, dy, r=1., guc=.5):
    """dx,dy: kare başına ekran kayması (px, 1080p); r: kare başına zoom oranı. Yalnız hızlıysa iş yapar; tek karede 2200 pikselden çok kayma kesmedir, bulanmaz."""
    if math.hypot(dx, dy) > 2200: return F
    dx, dy = dx*S*guc, dy*S*guc; L = math.hypot(dx, dy)
    if L > 3:
        n = int(min(L*1.5, 200*S)) | 1;      # uçları yumuşayan pencere; düz kutu parlak noktaları tireye çeviriyordu
        q = 2 if n > 40 else 1; k = np.zeros((n//q | 1,)*2, f32); c = k.shape[0]//2; vx, vy = dx/L*c, dy/L*c; cv2.line(k, (int(round(c-vx)), int(round(c-vy))), (int(round(c+vx)), int(round(c+vy))), 1., 1, cv2.LINE_AA); ky, kx = np.mgrid[-c:c+1, -c:c+1]; k *= (.5+.5*np.cos(np.pi*np.minimum(1, np.hypot(kx, ky)/(c+.6)))).astype(f32); k /= k.sum(); F = cv2.resize(cv2.filter2D(cv2.resize(F, (W//q, H//q), interpolation=cv2.INTER_AREA), -1, k, borderType=cv2.BORDER_REPLICATE), (W, H), interpolation=cv2.INTER_LINEAR) if q > 1 else cv2.filter2D(F, -1, k, borderType=cv2.BORDER_REPLICATE)
    d = (r-1)*guc
    if abs(d) > .006:                                # yakınlaşma bulanıklığı. Hızlıysa iki geçiş: 5x5 = 25 örnek (tek geçişte 6 örnek hızlı dalışta basamak basamak görünüyordu)
        def gecis(F, d, n):
            o = np.zeros_like(F)
            for j in range(n): s = math.exp(d*(j/(n-1)-.5)*2); o += cv2.warpAffine(F, np.array([[s, 0, W/2*(1-s)], [0, s, H/2*(1-s)]], f32), (W, H), flags=cv2.INTER_LINEAR, borderMode=cv2.BORDER_REPLICATE)
            return o/n
        F = gecis(F, d, 5) if abs(d) < .03 else gecis(gecis(F, d*.8, 5), d*.2, 5)
    return F
def yolbul(F, yol_, t, fps=30, guc=.5):                 # yol(t) işlevinden hızı ölçer, bulanıklığı uygular; kaymanın hepsi yarım karede oluyorsa kesmedir
    a, o, b = yol_(t-.5/fps), yol_(t), yol_(t+.5/fps); u = lambda p, q: math.hypot(p[0]-q[0], p[1]-q[1])*q[2]+700*abs(math.log(q[2]/p[2])); d1, d2 = u(a, o), u(o, b)
    if max(d1, d2) > 260 and min(d1, d2) < .05*max(d1, d2): return F
    return hareket(F, (b[0]-a[0])*b[2], (b[1]-a[1])*b[2], b[2]/a[2], guc)
# ---------- mine erimesi: fırında yeniden akan yüzey (geçiş)
def eri(A, B, u, tohum=0, yon=(0, 1)):
    """A'dan B'ye: yüzey ısınır, akar, yeni resim donar. u 0..1. A,B: BGR 0..1"""
    if u <= 0: return A
    if u >= 1: return B
    r = np.random.default_rng(tohum); g = cv2.resize(cv2.GaussianBlur(r.normal(size=(H//40+3, W//40+3)).astype(f32), (0, 0), 1.6), (W, H), interpolation=cv2.INTER_CUBIC); g = (g-g.min())/(g.max()-g.min()); ince = cv2.resize(cv2.GaussianBlur(r.normal(size=(H//10+3, W//10+3)).astype(f32), (0, 0), 1.2), (W, H), interpolation=cv2.INTER_CUBIC)*1.2; T = np.clip(g*.75+(vv*yon[1]+uu*yon[0]+1)*.125, 0, 1); k = sg(u*1.5-T*.5, .18, .82)
    ak = np.sin(np.clip(u, 0, 1)*math.pi)*(70*S)*(g*.8+.2); f = lambda I, s: cv2.remap(I, (xx+ince*ak*.35).astype(f32), (yy-ak*s).astype(f32), cv2.INTER_LINEAR, borderMode=cv2.BORDER_REFLECT); O = f(A, 1.)*(1-k[..., None])+f(B, -.6)*k[..., None]; kor = np.exp(-((k-.5)/.21)**2)*math.sin(u*math.pi)**.6; O = O*(1-.55*kor[..., None])+kor[..., None]*np.array((.10, .36, .95), f32)*.85+(kor**6)[..., None]*np.array((.35, .55, .5), f32)*.5; return O
