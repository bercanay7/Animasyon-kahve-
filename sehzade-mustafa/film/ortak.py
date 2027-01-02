"""Sahnelerin ortak aletleri: saat, kamera, saklanan zemin, mürekkep geçişi, altın yazı."""
from yer import *
from yer import _L
from yer import _p_
from saat import *
SAK = {}
def lerp(a, b, u): return a+(b-a)*u
def sakla(b, ad, ciz, pay=1.):
    """Durağan parçayı bir kez çizer (pay: yakın plan için fazladan çözünürlük), sonra resim olarak koyar."""
    k = (ad, b.S, pay)
    if k not in SAK:
        if len(SAK) > 7: SAK.pop(next(iter(SAK)))
        S = b.S*pay; y = Tuval(S, W+160, H+160, saydam=True); y.alt = True; y.tasi(80, 80); ciz(y); SAK[k] = [i.withDefaultMipmaps() for i in y.resim()]
    b.save(); b.tasi(-80, -80); b.koy(SAK[k], 0, 0, b.S*pay); b.restore()
def kamera(b, cx, cy, z, x=960., y=540., a=0.): b.tasi(x, y); b.don(a) if a else None; b.olc(z); b.tasi(-cx, -cy)
def goz_kirp(t, tohum=1, ara=3.7):
    """Göz kırpma çarpanı (1 açık)."""
    i = int((t+tohum*.77)//ara); q = (t+tohum*.77)-i*ara-.3-1.7*float(rg(tohum, i).random()); return 1-.94*max(0., 1-abs(q)/.085) if abs(q) < .085 else 1.
def nef(t, k=0.): return math.sin(t*1.55+k)
def sal(t, a, b, n=1.): return math.sin((t-a)/(b-a)*math.pi*n) if a < t < b else 0.
def anah(t, K):
    """Anahtar kareler: [(an, değer), …] arasında yumuşak geçer."""
    for (a, u), (b_, v) in zip(K, K[1:]):
        if t < b_: return lerp(u, v, sm(t, a, b_))
    return K[-1][1]
def yay_(u, k=1.7): u = max(0., min(1., u)); return 1+(k+1)*(u-1)**3+k*(u-1)**2
_YF = {}
def yazi(b, m, x, y, boy, u=1., a=1., orta=True, font='EBGaramond_500Medium.ttf', ara=0., renk_=None, cev=False):
    f = _YF.setdefault((font, boy), skia.Font(skia.Typeface.MakeFromFile(os.path.join(YER, 'font', font)), boy)); G = f.textToGlyphs(m); E_ = [w+ara for w in f.getWidths(G)]; X = x-(sum(E_)-ara)/2 if orta else x; n = len(G)
    for i, (g, w) in enumerate(zip(G, E_)):
        p = f.getPath(g); v = sm(u*(n*.30+1)-i*.30)
        if p is not None and v > 0 and m[i] != ' ':
            p.offset(X, y); (b.altin(p, a*v) if renk_ is None else b.boya(p, renk_, a*v)); (b.tel(p, MUREKKEP, 1.4, .7*a*v) if cev else None)
        X += w
# ---- mürekkep geçişi: yeni resim ıslak kâğıtta bir noktadan yayılır, önünde boya birikir
@njit(cache=True, fastmath=True, parallel=True)
def _yay(A, B, KK, S, mx, my, R, en, rk, rg_, rb, guc):
    h, w = A.shape[:2]; n = KK.shape[0]; o = np.empty_like(A)
    for y in prange(h):
        for x in range(w):
            X = x/S; Y = y/S; k1 = KK[int(Y*.55) % n, int(X*.55) % n, 1]; k2 = KK[int(Y*1.9+700) % n, int(X*1.9+300) % n, 1]; k3 = KK[int(Y) % n, int(X) % n, 0]
            d = math.sqrt((X-mx)**2+(Y-my)**2)+95*k1+34*k2+4*k3-R; q = -d/en; q = 0. if q < 0 else 1. if q > 1 else q; q = q*q*(3-2*q); e = math.exp(-(d/26.)**2)*guc+math.exp(-((d+30)/90.)**2)*.35*guc; e = e if e < 1 else 1.
            for c, r in ((0, rk), (1, rg_), (2, rb)): v = A[y, x, c]*(1-q)+B[y, x, c]*q; o[y, x, c] = int(v*(1-e*(1-r))+.5)
    return o
def yayil(A, B, u, S, x=960., y=540., c=MUREKKEP, en=46., guc=.85):
    """A, B: basılmış kareler (uint8). (x,y): ilk damlanın yeri."""
    if u <= 0: return A
    if u >= 1: return B
    R = max(math.hypot(a-x, b_-y) for a in (0, W) for b_ in (0, H))+260; u = u*u*(3-2*u)*.55+u*.45; return _yay(A, B, K, float(S), float(x), float(y), float(-230+(R+230)*u), float(en), c[0]/255., c[1]/255., c[2]/255., float(guc*min(1, (1-u)*6)))
def erit(A, B, u): return cv2.addWeighted(A, 1-sm(u), B, sm(u), 0)
__all__ = [n for n in globals() if not n.startswith('_')]+['_L', '_p_']
