"""Sahnelerin ortak parçaları: tüy, dal, karo dolgusu, ışık dalgası, sprite."""
import math, skia, numpy as np
from cini import *; from cizgi import *; from kus import *
def tuy(c, x, y, a, s=1., renkli=1., cizgi=1., nokta=0., ana=TUR, ic=KOB, goz=MER, zemin=None, tah=2.6):
    """Simurg'un tüyü; (x,y) sapın dibi, a uca doğru yön (rad), boy 400*s. nokta: kömür tozu noktaları 0..1."""
    c.save(); c.translate(x, y); c.rotate(math.degrees(a)); c.scale(s, s); tah = tah/max(s, .2)**.75; n = 40; t = np.linspace(0, 1, n); ox = 400*t; oy = -46*np.sin(t*2.2)*t+10*t; P = np.stack([ox, oy], 1); d = np.gradient(P, axis=0); d /= np.hypot(d[:, 0], d[:, 1])[:, None]; N = np.stack([-d[:, 1], d[:, 0]], 1); u = np.clip((t-.16)/.84, 0, 1); k = 62*np.sin(np.pi*u**1.35)**.72*(u > 0)
    U = P+N*(k*.80)[:, None]; V = P-N*k[:, None]; m = 7; dis = np.concatenate([U[m-1:], V[m-1:][::-1][1:]]); y_ = yol(dis, True)
    if renkli > 0:
        c.drawPath(y_, dolgu(ana, renkli)); c.save(); c.clipPath(y_, True)
        for i in range(m, n-1): 
            for z, kk in ((1, k[i]*.80), (-1, k[i])):
                q = P[i]+N[i]*z*kk*1.1-d[i]*(-kk*.55); r = P[i]; c.drawPath(yol([tuple(r), tuple((r+q)/2+N[i]*z*3-d[i]*5), tuple(q)]), kalem(ic if i % 2 else AK, 2.6 if i % 2 else 1.7, renkli*(.85 if i % 2 else .75)))
        e = P[int(n*.76)]; an = math.degrees(math.atan2(d[int(n*.76)][1], d[int(n*.76)][0])); c.save(); c.translate(*e); c.rotate(an)
        for rx, ry, col in ((62, 46, ic), (49, 35, AK), (39, 27, goz), (20, 13, KOB if ic != KOB else LAC)): c.drawPath(yol([(-rx, 0), (-rx*.35, -ry), (rx*.6, -ry*.72), (rx, 0), (rx*.6, ry*.72), (-rx*.35, ry)], True), dolgu(col, renkli))
        c.restore(); c.restore()
    if cizgi > 0:
        c.drawPath(y_, kalem(TAH, tah, cizgi)); serit(c, P, np.linspace(9, 2.4, n)*max(1, tah/2.8), TAH, 1., a=cizgi)
        if renkli > .5: serit(c, P[:-4], np.linspace(4.5, 1., n-4), AK)
    if nokta > 0:
        pn = kalem((58, 52, 48), 5.2/max(s, .3)**.4, .8*min(1, nokta*1.5)); pn.setPathEffect(skia.DashPathEffect.Make([.1, 11/max(s, .3)**.4], 0)); c.drawPath(y_, pn); c.drawPath(yol(P[::4]), pn)
    c.restore()
def yildiz(c, x, y, r, col=AK, a=1.):                                                    # beş yapraklı küçük çiçek (altı köşe yok)
    for i in range(5): q = i*2*math.pi/5-1.57; c.drawCircle(x+math.cos(q)*r*.62, y+math.sin(q)*r*.62, r*.42, dolgu(col, a))
    c.drawCircle(x, y, r*.30, dolgu(MER, a))
def dal(c, P, w=11, col=TUR, g=1., yap=(), t=0., esn=.02, tah=2.4):                      # yap: (sıra oranı, yan, boy, en, renk, iç)
    P = np.asarray(P, float); n = len(P); sap(c, P, w, col, g)
    for j, (u, z, L, en, cc, ic) in enumerate(yap):
        if u > g: continue
        i = min(n-2, max(1, int(u*(n-1)))); d = P[i+1]-P[i-1]; a = math.atan2(d[1], d[0]); yaprak(c, *P[i], a+z*.72+esn*math.sin(t*1.7+j*1.9), L, en, cc, ic, -.45*z, tah, yay((g-u)/.16) if g < 1 else 1., 6)
def yapraklar(n, L=150, tohum=1, bas=.1, son=.95, C=((TUR, KOB), (ZUM, None), (KOB, SOL), (ZUM, TUR))):
    r = np.random.default_rng(tohum); return [(bas+(son-bas)*(i+.5*r.random())/n, 1 if i % 2 else -1, L*r.uniform(.75, 1.2), L*r.uniform(.22, .30), *C[i % len(C)]) for i in range(n)]
def karo(c, d, j, i, col, a=1.): c.drawRect(skia.Rect.MakeXYWH((i+d.i0)*d.T-1, (j+d.j0)*d.T-1, d.T+2, d.T+2), dolgu(col, a))
def dalga(d, x, y, dt, v=900., en=170., g=.16):                                         # dokunuşun duvarda yürüyen ışık halkası
    if dt < 0 or dt > 5: return
    r = np.hypot(d.X-x, d.Y-y)+1; f = (dt*v-r)/en; a = g*np.exp(-f*f)*math.exp(-dt*.7); d.egx += (a*(d.X-x)/r).astype(np.float32); d.egy += (a*(d.Y-y)/r).astype(np.float32)
_S = {}
def sprite(ad, w, h, f):                                                                 # f(canvas): merkez (0,0); bir kez çizilir
    if ad not in _S: s = skia.Surface.MakeRasterN32Premul(w, h); c = s.getCanvas(); c.clear(0); c.translate(w/2, h/2); f(c); _S[ad] = s.makeImageSnapshot().withDefaultMipmaps()
    return _S[ad]
SO = skia.SamplingOptions(skia.FilterMode.kLinear, skia.MipmapMode.kLinear)
def bas(c, im, x, y, s=1., yon=1, a=1., r=0.): c.save(); c.translate(x, y); c.rotate(math.degrees(r)); c.scale(s*yon, s); c.drawImage(im, -im.width()/2, -im.height()/2, SO, skia.Paint(Alpha=int(255*max(0, min(1, a))), AntiAlias=True)); c.restore()
def ucan(tur, faz, n=16, s=1.): k = int(faz*n) % n; return sprite(('uc', tur, k), 520, 420, lambda c: (lambda p: kus(c, tur, 0, 10+p[1], 1., egim=-.12, bacak=False, tah=2.8, **p[0]))(ucus(k/n)))
def ucan_g(tur, faz, n=16):                                                              # gece kuşu: çevresinde ince ay ışığı
    k = int(faz*n) % n
    def f(c):
        im = ucan(tur, faz, n); p = skia.Paint(ColorFilter=skia.ColorFilters.Matrix([0, 0, 0, 0, .66, 0, 0, 0, 0, .76, 0, 0, 0, 0, .93, 0, 0, 0, .9, 0])); [c.drawImage(im, -im.width()/2+6*math.cos(q*.5236), -im.height()/2+6*math.sin(q*.5236), SO, p) for q in range(12)]; c.drawImage(im, -im.width()/2, -im.height()/2, SO)
    return sprite(('ucg', tur, k), 540, 440, f)
def yazi(c, s, x, y, boy, col=AK, a=1., orta=True, F={}):
    import os; yol_ = os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', '..', 'don-kisot', 'film', 'font', 'EBGaramond_500Medium.ttf'); F.setdefault('t', skia.Typeface.MakeFromFile(yol_)); f = skia.Font(F['t'], boy); f.setEdging(skia.Font.Edging.kAntiAlias); c.drawString(s, x-(f.measureText(s)/2 if orta else 0), y, f, dolgu(col, a))
def ara(t, a, b): return sm(t, a, b)
def yayl(t, a, d=.5): u = max(0., (t-a)/d); return 0. if u <= 0 else 1-math.exp(-5*u)*math.cos(6.5*u) if u < 2 else 1.   # hafif sekerek oturma
class Kare:
    """A: ön boya, arka(): dönen karonun arka yüzü, ust(): karo dönse de dönmeyen katman (uçan kuşlar), kar: karo başına karartma (1 söner), al: karo başına ikinci boya payı."""
    def __init__(k, t, cx=960, cy=540, z=1., T=240, sir=1.): k.t = t; k.y = tuval(); k.c = k.y.getCanvas(); k.c.clear(0); k.d = Duvar(cx, cy, z, T, sir); k.d.ekle(k.c); k.yb = k.yu = None; k.kar = None
    def arka(k, cx=None, cy=None): k.yb = tuval(); b = k.yb.getCanvas(); b.clear(0); k.d.ekle(b); return b
    def ust(k): k.yu = tuval(); b = k.yu.getCanvas(); b.clear(0); k.d.ekle(b); return b
    def pisir(k):
        d = k.d; d.B = oku(k.yb) if k.yb is not None else None; im = d.pisir(oku(k.y))
        if k.yu is not None:
            U = oku(k.yu); s = (d.rot, d.don, d.olc, d.bos, d.B); d.rot, d.don, d.olc, d.bos, d.B = s[0]*0, s[1]*0, s[2]*0+1, s[3]*0, None; i2 = d.pisir(U); d.rot, d.don, d.olc, d.bos, d.B = s; a = U[..., 3:].astype(np.float32)/255; im = (im*(1-a)+i2*a).astype(np.uint8)
        if k.kar is not None:
            x = np.clip(np.floor(((np.arange(W)-960)/d.z+d.cx)/d.T).astype(int)-d.i0, 0, d.n[1]-1); y = np.clip(np.floor(((np.arange(H)-540)/d.z+d.cy)/d.T).astype(int)-d.j0, 0, d.n[0]-1); im = (im*(1-np.clip(k.kar[y][:, x], 0, 1))[..., None]).astype(np.uint8)
        return im

def helezon(c, x, y, r, yon=1, col=SOL, a=.62, w=2.6, faz=0., cic=MER):                 # ince sarmal dal, ufak yaprak ve çiçek: duvarın sessiz dolgusu
    u = np.linspace(0, 1, 90); th = faz+yon*(u*4.1*math.pi); R = r*(1-u)**.9; X = x+R*np.cos(th); Y = y+R*np.sin(th); c.drawPath(yol(list(zip(X, Y))[::3]), kalem(col, w, a))
    for i in range(4, 80, 5):
        q = th[i]+(1.1 if (i//5) % 2 else -2.0)*yon; L = 9+11*(1-u[i]); y_ = yol([(0, 0), (L*.5, -L*.30), (L*1.25, 0), (L*.5, L*.30)], True); c.save(); c.translate(X[i], Y[i]); c.rotate(math.degrees(q)); c.drawPath(y_, dolgu(col, a)); c.restore()
    yildiz(c, X[-1], Y[-1], 17, KOB, a*.75); yildiz(c, X[30], Y[30], 11, cic, a*.8)
def dolgu_im(ad, w, h, L, **p): return sprite(ad, w, h, lambda c: [helezon(c, x-w/2, y-h/2, r, yn, **{**p, 'faz': f}) for x, y, r, yn, f in L])
def kam(t, b, K):                                                                       # kamera: b'den başlayıp (t0,t1,x,y,z) hedeflerine yumuşakça geçer
    x, y, z = b
    for t0, t1, x1, y1, z1 in K:
        w = sm(t, t0, t1)
        if w > 0: x += (x1-x)*w; y += (y1-y)*w; z = math.exp(math.log(z)+(math.log(z1)-math.log(z))*w)
    return x, y, z

SIY = skia.Paint(ColorFilter=skia.ColorFilters.Matrix([0, 0, 0, 0, .05, 0, 0, 0, 0, .07, 0, 0, 0, 0, .16, 0, 0, 0, 1, 0]))
def solukluk(m, k=1.): s = 1-m; L = (.30, .55, .15); return skia.Paint(ColorFilter=skia.ColorFilters.Matrix(sum([[k*((s if a == b else 0)+m*L[b]*.86) for b in range(3)]+[0, m*o] for a, o in enumerate((.12, .10, .08))], [])+[0, 0, 0, 1, 0]))   # m: boyası uçmuşluk
def ucan2(tur, faz, ad, boya, n=16): k = int(faz*n) % n; return sprite(('uc'+ad, tur, k), 520, 420, lambda c: (c.saveLayer(None, boya), c.drawImage(ucan(tur, (k+.5)/n), -260, -210), c.restore()))
def golge(tur, faz): return ucan2(tur, faz, 'g', SIY)
def dalga_kit(d, X, Y, dt, v=900., g=.12): dalga(d, X, Y, dt, v, 170., g)
