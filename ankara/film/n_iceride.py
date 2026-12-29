"""F08'in ikinci yarısı: perdenin içi. Bayezid anlatır; anlattığı, perdenin kumaşında dikili bir resim gibi yürür (L01'in planı: altın kuşak, sonra atını sulayan turuncu).
Turuncuya gelince susar, perdenin bir kıvrımını çekip üstünü örter. Filmin oyunu (örtmece) burada, bir babanın elinde başlar. Dışarıda Musa'nın gölgesi."""
from ortak import *
from yardim import *
from s_h import kf
import n_kosova
from at import sacak
K8 = lambda s, son=False: ykel('F08', s, son)
def T0(): return K8('Belki babası')-.75
def T_or(): return K8('Hiç')-.55                                                           # kıvrım çekilir
PX, PY, PW, PH = 250, 104, 800, 450                                                        # dikili resim
def _perde(b):
    b.parca(dik(-200, -200, 2120, 1280), rgb('6a1626'), 'kadife', 4, 1, 0, kal=.8); r = _r(877)
    for i in range(19): x = -90+116*i+r.uniform(-18, 18); (b.kivrim([(x, -120), (x+r.uniform(-14, 14), 380), (x+r.uniform(-18, 18), 760), (x+r.uniform(-20, 20), 1200)], 46, 20) if not PX-30 < x < PX+PW+30 else b.kivrim([(x, PY+PH+60), (x+r.uniform(-14, 14), 820), (x+r.uniform(-18, 18), 1200)], 46, 20))
    D = dilim([(-200, 40), (960, 62), (2120, 40)], 19, 40); p = egri([(-200, -200, 's'), (2120, -200, 's')]+[(a, c) if i % 8 else (a, c, 's') for i, (a, c) in enumerate(D[::-1])]); b.parca(p, rgb('3f0a18'), 'kadife', 30, 22, 12, kal=1.2); b.kordon(egri([(a, c) if i % 8 else (a, c, 's') for i, (a, c) in enumerate(D)], False), ALTIN, 7, h=4)
def _golge(b, t):
    """Musa'nın dışarıdaki gölgesi, perdenin üstünde: yüksek üsküf, sarık, omuz."""
    x, y = 420+3*math.sin(t*.7), 1010+3*math.sin(t*1.5); p = egri([(x-250, 1200, 's'), (x-236, y-10), (x-170, y-104), (x-66, y-128), (x-62, y-166), (x-84, y-206), (x-112, y-238), (x-104, y-286), (x-58, y-310), (x-46, y-360), (x-14, y-416), (x+14, y-414), (x+40, y-360), (x+52, y-310), (x+100, y-286), (x+106, y-238), (x+80, y-210), (x+94, y-184), (x+72, y-168), (x+58, y-128), (x+160, y-104), (x+226, y-10), (x+240, 1200, 's')]); b.boya(p, (14, 2, 10), .74, 9)
def orten(t):
    """Örten perdenin ön kenarı: Bayezid'in arkasından resmin soluna."""
    return lerp(1168, PX-34, sm(t, T_or(), K8('sanmam')+.30))
def ortu_yol(t): X = orten(t); g = lambda y: 9*math.sin(y*.011+t*.9)+6*math.sin(y*.023); Y = np.linspace(20, PY+PH+66, 10); return X, g, Y
def ortu_(b, t):
    """Resmin kendi perdesi: kıvrım kıvrım, altı saçaklı; ipi çekilince kapanır."""
    X, g, Y = ortu_yol(t); R = 1420.; al = Y[-1]; n = 15; w = (R-X)/n; kw = min(30., w*.46); A = [(X+g(al)+w*i, al+(12 if i % 2 else -5)) for i in range(n+1)]
    p = egri([(R, 20, 's')]+[(X+g(y), y, 's') if i in (0, 9) else (X+g(y), y) for i, y in enumerate(Y)]+A[1:-1]+[(R, al, 's')]); b.parca(p, rgb('74192b'), 'kadife', 40, 26, 18, kal=1.1); [b.kivrim([(X+w*(i+.5), 30), (X+w*(i+.5)+5*math.sin(i+t*.8), 330), (X+w*(i+.5)+3*math.sin(i*2), al-6)], kw, 13+5*(i % 3), p, .9) for i in range(n)]; b.kordon(egri([(R, 20), (R, 300), (R, al)], False), ALTIN, 7, h=8)
    sacak(b, [(a, c+4) for a, c in A], ALTIN, 26, 60, 11); b.kordon(egri(A, False), ALTIN, 8, h=8); b.kordon(egri([(X+g(y), y) for y in Y], False), ALTIN, 7, h=8)
def ic(b, t):
    a = T0(); cx, cy, z = kam_(t); b.save(); kamera(b, cx, cy, z); bas(b, 'icperde', _perde, 1.2, pay=200); _golge(b, t)
    q = dik(PX-13, PY-13, PX+PW+13, PY+PH+13, 26); rs = sm(t, a+.35, a+.95); b.kat(rs) if rs < 1 else b.save(); b.parca(q, rgb('d9c59a'), 'keten', 12, 10, 7); b.dikis(dik(PX-7, PY-7, PX+PW+7, PY+PH+7, 22), ALTIN, 15, 9, 3.6); b.parca(dik(PX, PY, PX+PW, PY+PH, 18), rgb('8a7450'), 'bez', 14, 8, -3); b.restore(); ust(b, t); b.restore()
def ip_(t): return 1118, lerp(566, 636, sm(t, T_or(), T_or()+.45))-26*sm(t, K8('sanmam')+.5, K8('sanmam')+1.1)
def ust(b, t):
    """Resmin önündekiler: örten perde, Bayezid, ip, fener."""
    ortu_(b, t); a = T0(); ipx, ipy = ip_(t); b.ip(egri([(ipx+8, 0), (ipx+4, 300), (ipx, ipy)], False), ALTIN, 7, 1., 3., .5); D = dilim([(-200, 40), (960, 62), (2120, 40)], 19, 40); p = egri([(-200, -200, 's'), (2120, -200, 's')]+[(x, c) if i % 8 else (x, c, 's') for i, (x, c) in enumerate(D[::-1])]); b.parca(p, rgb('3f0a18'), 'kadife', 60, 22, 12, kal=1.2); b.kordon(egri([(x, c) if i % 8 else (x, c, 's') for i, (x, c) in enumerate(D)], False), ALTIN, 7, h=4)
    kr = K8('kardeşini')-.25; ko = max(0, math.sin((t-a)*8.3)*math.sin((t-a)*3.1+.6)); an = sm(t, K8('Belki babası')+.5, K8('Belki babası')+.8)*(1-sm(t, K8('anlattı.')+.25, K8('anlattı.')+.5)); su = sm(t, K8('anlattı mı')+.1, K8('anlattı mı')+.35)*(1-sm(t, K8('mı?')+.45, K8('mı?')+.75)); ba = sm(t, kr, kr+.4); in_ = sm(t, K8('sanmam')+.3, K8('sanmam')+1.0)
    bk = (lerp(lerp(.85, .95, ba), .55, in_), lerp(lerp(.35, -.55, ba), .85, in_)); T = KIM['bayezid']; uz_ = sm(t, K8('mı?')+.55, T_or()-.02); 
    b.parca(daire(ipx, ipy+6, 14), ALTIN, 'sirma', 96, 10, 8); sacak(b, [(ipx-11, ipy+16), (ipx+11, ipy+16)], ALTIN, 54, 8, 4)
    kol(b, [(1190, 850), (900, 985), (640, 905)], 128, 78, rgb('5e1626'), 'kadife', 60, ten=T['y'].get('ten', TEN), manset=ALTIN, els=2.3, a=math.pi-.1)
    yarim(b, 'bayezid', 1390, 560+2*math.sin(t*1.3), 1.16, -1, .03-.03*ba+.06*in_, uz=640, bak=bk, kas=lerp(lerp(.3, .75, ba), .1, in_), cat=lerp(.05, -.45, ba), goz=lerp(lerp(.92, 1.06, ba), .62, in_)*kirp_goz(t, a+1.3, K8('günü')+.1, K8('de')+.1, T_or()+.35), gul=lerp(.8*an, -.8, ba), agiz=.55*ko*an+.34*su*(.6+.4*math.sin(t*9)))
    if uz_ > .01: hx, hy = lerp(1330, ipx+4, uz_), lerp(1090, ipy-14, uz_); kol(b, [(1590, 1120), (lerp(1430, 1330, uz_), lerp(1120, 960, uz_)), (hx, hy)], 124, 74, rgb('661a2c'), 'kadife', 130, ten=T['y'].get('ten', TEN), manset=ALTIN, els=2.2, a=math.atan2(-120, -150), tut=True)
    fener(b, 1010, 872, 1.9, 1.)
def L_(t, q):
    cx, cy, z = q; ti = 1+.05*math.sin(t*11)*math.sin(t*3.7); return isik_((-.10, -.62, .72), (.50, .40, .38), (.17, .14, .19), (.10, .05, .03), [((1010-cx)*z+960, (880-cy)*z+540, 200*z, 960*z, (1.15*ti, .66*ti, .27*ti))], None, 1.10, ruz=.5, parla=.7)
def _alt(t, S): b = Bez(S); ic(b, t); return b, L_(t, kam_(t)), None
_k = kareci(_alt); _U = {}
def ani(t, S):
    """L01'in kendisi: kuşak Bayezid'e geçer, sonra kamera atını sulayana kayar."""
    u = kd_(t, [(T0(), ykel('L01', 'taht')-.2), (K8('tahta'), ykel('L01', 'taht')), (K8('anlattı.')+.5, n_kosova.y0_kar()-.05), (K8('O gün'), n_kosova.y0_kar()+.1), (K8('kardeşini')+.1, ykel('L01', 'vardı', True)+.35), (y1('F08')+3, ykel('L01', 'vardı', True)+1.5)]); return np.asarray(n_kosova.kare(u, S))
def kd_(t, P): return float(np.interp(t, [p[0] for p in P], [p[1] for p in P]))
def kare(t, S=1.):
    o = np.asarray(_k(t, S)).astype(np.float32); h, w = o.shape[:2]; q = kam_(t); cx, cy, z = q; rs = sm(t, T0()+.5, T0()+1.1)
    if rs > 0:
        A = ani(t, max(.5, .5*S) if S >= .5 else S); f = lambda x, y: (((x-cx)*z+960)*S, ((y-cy)*z+540)*S); (x0, y0_), (x1, y1_) = f(PX, PY), f(PX+PW, PY+PH); W_, H_ = x1-x0, y1_-y0_; k = W_/A.shape[1]; M = np.float32([[k, 0, x0], [0, k, y0_]]); a = cv2.warpAffine(A, M, (w, h), flags=cv2.INTER_AREA).astype(np.float32)
        b = Bez(S, saydam=True); b.save(); kamera(b, cx, cy, z); ust(b, t); b.restore(); al = b.dizi()[0][:h, :w, 3].astype(np.float32)/255; go = np.clip(1-.42*cv2.GaussianBlur(al, (0, 0), 16*z*S), 0, 1); yy, xx = np.mgrid[0:h, 0:w].astype(np.float32); r_ = 18*z*S; D = np.hypot(np.maximum(np.abs(xx-(x0+x1)/2)-W_/2+r_, 0), np.maximum(np.abs(yy-(y0_+y1_)/2)-H_/2+r_, 0))-r_; m = np.clip(.5-D, 0, 1); ic_ = np.clip(-D/(20*z*S), 0, 1); a = a*(.62+.30*ic_)[..., None]*np.array([1.03, .96, .84], np.float32); a = a*go[..., None]; m = (m*rs*(1-al))[..., None]; o = o*(1-m)+a*m
    o = np.clip(o, 0, 255).astype(np.uint8)
    return o
def kam_(t): a = T0(); e = y1('F08'); return kf(t, (a, (960, 540, 1.10)), (a+1.2, (960, 540, 1.02)), (K8('kardeşini')-.3, (900, 500, 1.10)), (T_or(), (930, 500, 1.10)), (e+.6, (1010, 540, 1.16)))
