"""F08'in ikinci yarısı: perdenin içi. Bayezid anlatır; anlattığı, perdenin kumaşında dikili bir resim gibi yürür (L01'in planı: altın kuşak, sonra atını sulayan turuncu).
Turuncuya gelince susar, perdenin bir kıvrımını çekip üstünü örter. Filmin oyunu (örtmece) burada, bir babanın elinde başlar. Dışarıda Musa'nın gölgesi."""
from ortak import *
from yardim import *
from s_h import kf
import n_kosova
from esya import BORDO
K8 = lambda s, son=False: ykel('F08', s, son)
def T0(): return K8('Belki babası')-.75
def T_or(): return K8('Hiç')-.55                                                           # kıvrım çekilir
PX, PY, PW, PH = 250, 104, 800, 450                                                        # dikili resim
def _perde(b):
    b.parca(dik(-200, -200, 2120, 1280), rgb('6a1626'), 'kadife', 4, 1, 0, kal=.8); r = _r(877)
    for i in range(19): x = -90+116*i+r.uniform(-18, 18); (b.kivrim([(x, -120), (x+r.uniform(-14, 14), 380), (x+r.uniform(-18, 18), 760), (x+r.uniform(-20, 20), 1200)], 46, 20) if not PX-30 < x < PX+PW+30 else b.kivrim([(x, PY+PH+60), (x+r.uniform(-14, 14), 820), (x+r.uniform(-18, 18), 1200)], 46, 20))
    D = dilim([(-200, 40), (960, 62), (2120, 40)], 19, 40); p = egri([(-200, -200, 's'), (2120, -200, 's')]+[(a, c) if i % 8 else (a, c, 's') for i, (a, c) in enumerate(D[::-1])]); b.parca(p, rgb('3f0a18'), 'kadife', 30, 22, 12, kal=1.2); b.kordon(egri([(a, c) if i % 8 else (a, c, 's') for i, (a, c) in enumerate(D)], False), ALTIN, 7, h=4)
def _golge(b, t):
    """Musa'nın dışarıdaki gölgesi, perdenin üstünde."""
    x, y = 420+3*math.sin(t*.7), 1010+3*math.sin(t*1.5); p = egri([(x-250, 1200, 's'), (x-236, y-10), (x-170, y-104), (x-66, y-132), (x-70, y-176), (x-116, y-214), (x-120, y-262), (x-66, y-318), (x-22, y-352), (x+10, y-338), (x+62, y-320), (x+112, y-262), (x+104, y-214), (x+82, y-196), (x+96, y-178), (x+70, y-168), (x+58, y-132), (x+160, y-104), (x+226, y-10), (x+240, 1200, 's')]); b.boya(p, (18, 4, 14), .60, 11)
def orten(t):
    """Kıvrımın ön kenarının yeri: resmin sağından soluna."""
    return lerp(PX+PW+150, PX-70, sm(t, T_or(), K8('sanmam')+.35))
def ic(b, t):
    a = T0(); e = y1('F08'); cx, cy, z = kf(t, (a, (960, 540, 1.10)), (a+1.2, (960, 540, 1.02)), (K8('kardeşini')-.3, (900, 500, 1.10)), (T_or(), (930, 500, 1.10)), (e+.6, (1010, 540, 1.16))); b.save(); kamera(b, cx, cy, z); bas(b, 'icperde', _perde, 1.2, pay=200); _golge(b, t)
    # dikili resmin kenarı
    q = dik(PX-13, PY-13, PX+PW+13, PY+PH+13, 26); rs = sm(t, a+.35, a+.95); b.kat(rs) if rs < 1 else b.save(); b.parca(q, rgb('d9c59a'), 'keten', 12, 10, 7); b.dikis(dik(PX-7, PY-7, PX+PW+7, PY+PH+7, 22), ALTIN, 15, 9, 3.6); b.parca(dik(PX, PY, PX+PW, PY+PH, 18), rgb('8a7450'), 'bez', 14, 8, -3); b.restore()
    # Bayezid: anlatır, turuncuya gelince susar
    kr, so = K8('kardeşini')-.25, T_or(); ko = max(0, math.sin((t-a)*8.3)*math.sin((t-a)*3.1+.6)); an = sm(t, K8('Belki babası')+.5, K8('Belki babası')+.8)*(1-sm(t, K8('anlattı.')+.25, K8('anlattı.')+.5)); su = sm(t, K8('anlattı mı')+.1, K8('anlattı mı')+.35)*(1-sm(t, K8('mı?')+.45, K8('mı?')+.75)); ba = sm(t, kr, kr+.4); in_ = sm(t, K8('sanmam')+.3, K8('sanmam')+1.0)
    bk = (lerp(lerp(.85, .95, ba), .55, in_), lerp(lerp(.35, -.55, ba), .85, in_)); T = KIM['bayezid']
    # omuza uzanan el: perdenin aralığından dışarı
    kol(b, [(1190, 830), (900, 985), (640, 905)], 128, 78, rgb('5e1626'), 'kadife', 60, ten=T['y'].get('ten', TEN), manset=ALTIN, els=2.3, a=math.pi-.1)
    b.parca(egri([(320, 1200, 's'), (330, 900), (372, 700), (420, 560, 's'), (590, 640), (612, 840), (596, 1200, 's')]) if False else yol([(0, 0), (1, 0), (1, 1)], True), BORDO, 'bez', 1, 1, 0)
    yarim(b, 'bayezid', 1390, 560+2*math.sin(t*1.3), 1.16, -1, .03-.03*ba+.06*in_, uz=640, bak=bk, kas=lerp(lerp(.3, .75, ba), .1, in_), cat=lerp(.05, -.45, ba), goz=lerp(lerp(.92, 1.06, ba), .62, in_)*kirp_goz(t, a+1.3, K8('günü')+.1, K8('de')+.1, so+.35), gul=lerp(.8*an, -.8, ba), agiz=.55*ko*an+.34*su*(.6+.4*math.sin(t*9)))
    fener(b, 1120, 860, 2.1, 1.)
    b.restore(); return cx, cy, z
def kivrim_(b, t, cam):
    """Örten kıvrım ve onu çeken el: resmin üstünde, ayrı katman."""
    X = orten(t)
    if X > PX+PW+140: return
    cx, cy, z = cam; b.save(); kamera(b, cx, cy, z); g = lambda y: 14*math.sin(y*.011+t*.9)+10*math.sin(y*.023); Y = np.linspace(-40, 700, 12); R = PX+PW+150
    p = egri([(R, -40, 's')]+[(X+g(y), y, 's') if i in (0, 11) else (X+g(y), y) for i, y in enumerate(Y)]+[(R, 700, 's')]); b.parca(p, rgb('6d1828'), 'kadife', 80, 30, 26, kal=.9); w = R-X; [b.kivrim([(X+w*f, -40), (X+w*f+12*math.sin(i+t*.7), 330), (X+w*f, 700)], 40, 20, p) for i, f in enumerate((.10, .27, .45, .63, .82))]; b.kordon(egri([(X+g(y), y) for y in Y], False), ALTIN, 7, h=6)
    T = KIM['bayezid']; hy = 560; kol(b, [(1300, 900), (X+300, 800), (X+26, hy)], 122, 74, rgb('5e1626'), 'kadife', 130, ten=T['y'].get('ten', TEN), manset=ALTIN, els=2.3, a=math.pi+.55, tut=True); b.restore()
def L_(t, q):
    cx, cy, z = q; ti = 1+.05*math.sin(t*11)*math.sin(t*3.7); return isik_((-.10, -.62, .72), (.50, .40, .38), (.17, .14, .19), (.10, .05, .03), [((1120-cx)*z+960, (880-cy)*z+540, 190*z, 900*z, (1.15*ti, .66*ti, .27*ti))], None, 1.10, ruz=.5, parla=.7)
def _alt(t, S): b = Bez(S); q = ic(b, t); return b, L_(t, q), None
_k = kareci(_alt); _U = {}
def ani(t, S):
    """L01'in kendisi: kuşak Bayezid'e geçer, sonra kamera atını sulayana kayar."""
    u = kd_(t, [(T0(), ykel('L01', 'taht')-.2), (K8('tahta'), ykel('L01', 'taht')), (K8('anlattı.')+.5, n_kosova.y0_kar()-.05), (K8('O gün'), n_kosova.y0_kar()+.1), (K8('kardeşini')+.1, ykel('L01', 'vardı', True)+.35), (y1('F08')+3, ykel('L01', 'vardı', True)+1.5)]); return np.asarray(n_kosova.kare(u, S))
def kd_(t, P): return float(np.interp(t, [p[0] for p in P], [p[1] for p in P]))
def kare(t, S=1.):
    o = np.asarray(_k(t, S)).astype(np.float32); h, w = o.shape[:2]; q = kam_(t); cx, cy, z = q; rs = sm(t, T0()+.5, T0()+1.1)
    if rs > 0:
        A = ani(t, max(.5, .5*S) if S >= .5 else S); f = lambda x, y: (((x-cx)*z+960)*S, ((y-cy)*z+540)*S); (x0, y0_), (x1, y1_) = f(PX, PY), f(PX+PW, PY+PH); W_, H_ = x1-x0, y1_-y0_; k = W_/A.shape[1]; M = np.float32([[k, 0, x0], [0, k, y0_]]); a = cv2.warpAffine(A, M, (w, h), flags=cv2.INTER_AREA).astype(np.float32)
        yy, xx = np.mgrid[0:h, 0:w].astype(np.float32); r_ = 18*z*S; D = np.hypot(np.maximum(np.abs(xx-(x0+x1)/2)-W_/2+r_, 0), np.maximum(np.abs(yy-(y0_+y1_)/2)-H_/2+r_, 0))-r_; m = np.clip(.5-D, 0, 1); ic_ = np.clip(-D/(20*z*S), 0, 1); a = a*(.62+.30*ic_)[..., None]*np.array([1.03, .96, .84], np.float32); m = (m*rs)[..., None]; o = o*(1-m)+a*m
    o = np.clip(o, 0, 255).astype(np.uint8)
    if orten(t) <= PX+PW+140:                                                              # kıvrım en üstte: kendi ışığıyla
        b = Bez(S, saydam=True); kivrim_(b, t, q); al = b.dizi()[0][..., 3].astype(np.float32)[:h, :w]/255; b2 = Bez(S); ic(b2, t); kivrim_(b2, t, q); u = np.asarray(isikla(b2, L_(t, q), 0. if False else t, S))[:h, :w].astype(np.float32); m = al[..., None]; g = cv2.GaussianBlur(al, (0, 0), 14*S)[..., None]*(1-m); o = np.clip(o*(1-.55*g)*(1-m)+u*m, 0, 255).astype(np.uint8)
    return o
def kam_(t): a = T0(); e = y1('F08'); return kf(t, (a, (960, 540, 1.10)), (a+1.2, (960, 540, 1.02)), (K8('kardeşini')-.3, (900, 500, 1.10)), (T_or(), (930, 500, 1.10)), (e+.6, (1010, 540, 1.16)))
