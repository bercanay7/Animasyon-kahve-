"""B: karanlık odada nesne, üç isim. Örnek sahne: kamera, ışık ve yerleşme dili buradan öğrenilir.
Kamera = göz: çabuk sıçrar, yavaş yerleşir, hiç tam durmaz (el salınımı). Işık camın üstünde gezer; altın yalnız ışık değince parlar."""
from motor import *
from zaman import A, hikaye
L = lambda: levha('levha')
T0 = A('B01')-.45; tV, tU, tI = A('B02@Vergilius'), A('B02@usta'), A('B02@Üstünde'); tT, tP, tS = A('B03@şehrin'), A('B03@Biri#2'), A('B03$')
OBJE = (2215, 2370, .233); TRO, PRI, SVN = (2262, 748), (936, 1664), (1262, 1735)
def kam_(t):
    y = [(T0-.5, (2215, 2520, .30)), (T0+1.6, (2215, 2400, .236), cik), (tV+.2, (2215, 2360, .246), io), (tU+.1, (2080, 2060, .39), git), (tI-.30, (2040, 1980, .42), io), (tI+.50, (1740, 1420, .64), git), (tT-.10, (1715, 1400, .665), io),
         (tT+.42, (2255, 850, 3.1), git), (tP-.06, (2275, 842, 3.35), io), (tP+.48, (930, 1850, 2.55), git), (tS+.10, (925, 1838, 2.72), io), (tS+1.02, (1545, 1440, 2.9), git), (tS+1.5, (1570, 1420, 3.0), io), (tS+2.3, (1660, 1330, 5.2), gir)]
    x, y_, z = yol(t, y); g = 5/max(z, .3); a, b = el(t, 1.6, 3); return x+a*g*.35, y_+b*g*.35, z
def tik(t, t0, s=.9): u = (t-t0)/s; return 0. if u < 0 or u > 1 else math.sin(math.pi*u**.6)**2          # bir şeridin üstünden geçen parıltı
@functools.lru_cache(1)
def tozlar(): r = np.random.default_rng(12); return r.uniform(0, 1, (60, 5))
def kare(t, don=None):
    k = kam_(t); K = L().ciz(k, kenar=cv2.BORDER_REPLICATE); F, E = K; X, Y, z = k; q = lambda x, y: ((x-X)*z*S+W/2, (y-Y)*z*S+H/2)
    # oda: nesnenin çevresi karanlık, yalnız kadifenin kenarı seçilir
    (a, b), (c, d) = q(292, 252), q(4142, 4478); y = np.minimum(np.minimum(xx-a, c-xx), np.minimum(yy-b, d-yy))/(max(6., 60*z)*S); F *= (.03+.97*np.clip(y+.5, 0, 1))[..., None]; E[..., 0] *= np.clip(y+.5, 0, 1)
    ac = sg(t, T0-.1, tV+.7); lx = kf(t, [(T0-.5, -1.7), (tV, .1), (tI, -.3), (tT, .2), (tT+.6, -.5), (tP, .5), (tP+.7, -.4), (tS, .3), (tS+1.4, -.6)]); ly = kf(t, [(T0, -.9), (tV+.5, -.45), (tS, -.35)])
    los = np.exp(-(((uu-lx)*1.0)**2+((vv-ly)*.9)**2)/kf(t, [(T0, .22), (tV+.6, 1.6), (tU, 3.5)])); F *= (kf(t, [(T0-.2, .0), (T0+1.2, .10), (tV+.8, .55), (tU+.2, .84)])+los*kf(t, [(T0-.2, 0.), (T0+.5, .85), (tV+.6, .40), (tU, .16), (tT, .12)]))[..., None]
    isikla(K, t, lx, ly, guc=.25+1.15*ac, altin=(1.25-.50*sg(t, tU-.6, tU+.4)), cam=.9-.45*float(sg(t, tU-.3, tU+.5)))
    for (sx, sy), t0 in ((TRO, tI+.42), (PRI, tI+.72), (SVN, tI+1.0)):       # "üç isim": üç şerit sırayla ışır
        g = tik(t, t0)
        if g > 0: ex, ey = q(sx, sy); F += (np.exp(-(((xx-ex)/(190*z*S+20*S))**2+((yy-ey)/(95*z*S+16*S))**2)*1.3)*g*.40)[..., None]*np.array((.95, .97, 1.), f32); isik_noktasi(F, ex/S+kf(t, [(t0, -90*z), (t0+.8, 110*z)]), ey/S-22*z, 9, .9*g, (1., .98, .95))
    for i, (u, v, h, r_, f) in enumerate(tozlar()):                              # ışık huzmesinde toz
        if z > .9: break
        x = (u+.012*math.sin(t*(.2+h*.3)+i)+t*.004*(h-.5)) % 1; y_ = (v-t*.006*(.4+f)) % 1; d = math.exp(-((x*2-1-lx)**2+(y_*2-1-ly)**2)/.8)*(.25+.75*abs(math.sin(t*(.5+f)+i))); isik_noktasi(F, x*1920, y_*1080, 1.1+1.5*r_, .16*d*ac, (.8, .92, 1.))
    F = parla(F, .84, 18, .34)
    if z > 1.5: F = odak(F, 0, 0, .62, 4.5, sg(z, 1.5, 2.6))
    F = yolbul(F, kam_, t, 30, .55); s = sg(t, tS+1.5, tS+2.2); return bitir(F, int(t*30), ken=1., a=1.)
