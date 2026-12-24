"""B: karanlık odada iki nesne. Levha karanlıktan çıkar. "O günü Vergilius yazdı": 1502 baskısının sayfası, resmin altındaki dize altınla dolar (timeo danaos & dona ferentes: Laokoon'un sözü).
"Bir usta da resmini yaptı": baskı fırına girer, ağaç çizgileri eriyip minenin rengine döner. "Üç isim": resim kararır, üç şerit sırayla büyür; üçüncüyü camın parıltısı örter. İkisi okunur, kamera üçüncünün karanlığından geçip gider.
Kamera = göz: çabuk sıçrar, yavaş yerleşir, hiç tam durmaz. Işık camın üstünde gezer; altın yalnız ışık değince parlar."""
from motor import *
from zaman import A, hikaye
import s_B_sayfa as SY
L = lambda: levha('levha')
T0 = A('B01')-.45; tV, tYZ, tU, tR, tYP, tI = A('B02@Vergilius'), A('B02@yazdı'), A('B02@bir'), A('B02@resmini'), A('B02@yaptı'), A('B02@Üstünde'); tT, tP, tS = A('B03@şehrin'), A('B03@Biri#2'), A('B03$')
tSY = A('B02')-.13                                       # sayfaya kesme
tYUK = tYZ+.62                                           # dizeden resme çıkış
tER, tEB = tR-.14, tYP+.22                               # fırın: baskı erir, mine donar
SER = dict(TRO=[(2122, 778), (2128, 760), (2140, 735), (2150, 724), (2200, 719), (2260, 717), (2330, 708), (2380, 703), (2396, 703), (2402, 712), (2401, 735), (2396, 752), (2380, 764), (2340, 770), (2280, 775), (2220, 781), (2170, 787), (2130, 790)],
           PRI=[(795, 1692), (800, 1680), (820, 1650), (838, 1631), (870, 1630), (910, 1636), (960, 1645), (1010, 1649), (1050, 1649), (1070, 1643), (1064, 1655), (1052, 1690), (1046, 1705), (1020, 1708), (970, 1703), (920, 1693), (870, 1688), (830, 1686), (805, 1693)],
           SVN=[(1162, 1790), (1157, 1775), (1165, 1757), (1185, 1740), (1220, 1718), (1260, 1695), (1300, 1671), (1340, 1654), (1360, 1651), (1369, 1662), (1371, 1696), (1345, 1712), (1310, 1732), (1270, 1747), (1230, 1768), (1205, 1783), (1185, 1803), (1168, 1826)])
SER = {k: np.array(v, f32) for k, v in SER.items()}; ORT = {k: (v.min(0)+v.max(0))/2 for k, v in SER.items()}
tU1, tU2, tU3 = A('B02@üç')-.10, A('B02@isim')+.06, A('B02@var')+.06                  # üç şerit sırayla
KAM = [(T0-.5, (2215, 2500, .285)), (T0+1.0, (2215, 2400, .248), cik), (tSY-.02, (2215, 2370, .262), io), (tSY-.01, (2236, 4540, 1.13), lambda u: float(u > .5)), (tYUK, (2306, 4552, 1.19), lambda u: u),      # bütün dize kadrajda; kamera yalnız sokulur
       (tYUK+.46, (2285, 2370, .325), git), (tI-.30, (2255, 2330, .350), io), (tI+.22, (1640, 1290, .72), git), (tT-.34, (1652, 1284, .738), io), (tT+.02, (2262, 806, 3.0), git), (tP-.16, (2274, 800, 3.18), io), (tP+.10, (926, 1822, 2.60), git), (tS+.06, (920, 1814, 2.70), io),
       (tS+.34, (1258, 1748, 2.70), git), (tS+.54, (1266, 1744, 2.76), io), (tS+.82, (1556, 1422, 3.0), git), (tS+1.5, (1570, 1420, 3.0), io), (tS+2.3, (1660, 1330, 5.2), gir)]
def kam_(t): x, y_, z = yol(t, KAM); g = 5/max(z, .3); a, b = el(t, 1.6, 3); return x+a*g*.35, y_+b*g*.35, z
@functools.lru_cache(1)
def tozlar(): r = np.random.default_rng(12); return r.uniform(0, 1, (60, 5))
def cerceve_(K, k):                                      # oda: levhanın çevresi karanlık, yalnız kadifenin kenarı seçilir
    F, E = K; X, Y, z = k; q = lambda x, y: ((x-X)*z*S+W/2, (y-Y)*z*S+H/2); (a, b), (c, d) = q(292, 252), q(4142, 4478); y = np.minimum(np.minimum(xx-a, c-xx), np.minimum(yy-b, d-yy))/(max(6., 60*z)*S); F *= (.03+.97*np.clip(y+.5, 0, 1))[..., None]; E[..., 0] *= np.clip(y+.5, 0, 1); return K
def mine(k): return cerceve_(L().ciz(k, kenar=cv2.BORDER_REPLICATE), k)
def poz(k, P): X, Y, z = k; return np.stack([(P[..., 0]-X)*z*S+W/2, (P[..., 1]-Y)*z*S+H/2], -1)
def buyuk_serit(F, k, ad, s, a, kay=(0., 0.), orten=0., t=0.):
    """şerit resimden s kat büyüyüp öne çıkar; orten: camın parıltısı üstünü kapatır (okunmaz)"""
    if a <= .01: return F
    o = ORT[ad]; m = poz(k, o)+np.array(kay)*S; z2 = k[2]*s; hw, hh = (np.ptp(SER[ad], 0)/2+14)*z2*S; x0, y0, x1, y1 = max(0, int(m[0]-hw-24*S)), max(0, int(m[1]-hh-24*S)), min(W, int(m[0]+hw+24*S)), min(H, int(m[1]+hh+24*S))
    if x1-x0 < 4 or y1-y0 < 4: return F
    d = min([q for q in L().d if q[0] >= z2*S*.98] or [L().d[0]], key=lambda q: q[0]); kk, ox, oy, R, _ = d; q = z2*S/kk; M_ = np.float32([[1/q, 0, (o[0]-ox)*kk-(m[0]-x0)/q], [0, 1/q, (o[1]-oy)*kk-(m[1]-y0)/q]]); b = np.array([M_ @ (0, 0, 1), M_ @ (x1-x0, y1-y0, 1)]); u0, v0 = np.maximum(0, np.floor(b.min(0)-3)).astype(int); u1, v1 = np.ceil(b.max(0)+4).astype(int); P = np.ascontiguousarray(R[v0:v1, u0:u1]); M_[:, 2] -= (u0, v0)
    I = cv2.warpAffine(P, M_, (x1-x0, y1-y0), flags=cv2.INTER_CUBIC | cv2.WARP_INVERSE_MAP, borderMode=cv2.BORDER_REPLICATE).astype(f32)/255; pol = (SER[ad]-o)*z2*S+(m-(x0, y0)); g = np.zeros((y1-y0, x1-x0), np.uint8); cv2.fillPoly(g, [np.round(pol*8).astype(np.int32)], 255, cv2.LINE_AA, 3); al = g.astype(f32)/255; go = cv2.GaussianBlur(al, (0, 0), 11*S)
    f = F[y0:y1, x0:x1]; f *= 1-.75*a*go[..., None]
    I = np.clip(I*np.array((1.04, 1.02, 1.)), 0, 1.15)
    if orten > 0:
        w = al.shape[1]; u = np.arange(w, dtype=f32)/w; p = np.exp(-((u-.46-.05*math.sin(t*2.2))/.34)**2)[None, :, None]*orten; I = cv2.GaussianBlur(I, (0, 0), max(.6, 9*S*orten)); I = I*(1-p)+np.array((1.12, 1.10, 1.06))*p
    f *= 1-(al*a)[..., None]; f += I*(al*a)[..., None]; return F
def sec(t, t0): u = kis((t-t0)/.34); return 0. if u <= 0 else 1+.12*math.sin(math.pi*u)*(1-u)*2.2-(1-cik(u))          # öne çıkış: hafif taşar, oturur
def kare(t, don=None):
    k = kam_(t); X, Y, z = k; ort = 0.
    if tSY <= t < tEB:                                   # sayfa, sonra fırın
        g = io((t-tYUK-.18)/.62); yan = kis((t-tV+.16)/(tYZ+.44-tV)); yan = .22*io(yan)+.78*yan; isk = kf(t, [(tSY-.02, .16), (tSY+.30, 1.02), (tV-.05, 1.), (tV+.5, .44), (tYZ+.5, .36), (tYUK+.35, .98), (tER, 1.)]); lx = kf(t, [(tSY, -1.3), (tSY+.45, -.25), (tYZ+.4, .30), (tYUK+.5, 0.)]); ly = -.25
        F, E = SY.sayfa(k, g, yan); F *= (isk*(.30+.78*np.exp(-(((uu-lx)*.72)**2+((vv-ly)*.72)**2))))[..., None]
        if yan > 0 and z > .8: isikla((F, E), t, lx, ly, guc=0., altin=1.25, cam=0.); u_ = SY.DIZE[0]-30+(SY.DIZE[1]-SY.DIZE[0]+60)*yan; ux, uy = SY.dunya(np.array((u_, 1957.))); ex, ey = poz(k, np.array((float(ux), float(uy)))); a_ = float(sg(t, tV-.20, tV-.02))*(1-float(sg(t, tYZ+.40, tYZ+.58))); isik_noktasi(F, ex/S, ey/S, 30, .85*a_, (.45, .80, 1.)); isik_noktasi(F, ex/S, ey/S, 7, 1.1*a_, (.9, .98, 1.))
        sin_ = np.clip(np.minimum(xx-poz(k, np.array((330., 0.)))[0], poz(k, np.array((4110., 0.)))[0]-xx)/(40*S)+.5, 0, 1); sin_ = (1-(1-sin_)*.92*float(sg(t, tER-.30, tER+.05)*(1-sg(t, tEB-.24, tEB))))[..., None]      # fırın yalnız resmin üstünde: çevre önceden kararır
        K = (F, E)
        if t > tER:
            u = (t-tER)/(tEB-tER); K2 = mine(k); isikla(K2, t, .1, -.4, guc=1.35, altin=.9, cam=.55); F = eri(F, SY.bukum(K2[0], k, g), u, 5, (.7, -.35)); K = (F, K2[1])
        F *= sin_
    else:
        K = mine(k); F, E = K; ac = float(sg(t, T0-.15, T0+.95)); lx = kf(t, [(T0-.3, -1.2), (T0+.7, -.1), (tSY, .5), (tSY+.01, .1), (tI, -.2), (tT, .2), (tT+.3, -.5), (tP, .5), (tP+.4, -.4), (tS, -.1), (tS+.9, -.6)]); ly = kf(t, [(T0-.2, -.9), (T0+.8, -.45), (tS, -.35)])
        if t < tSY: los = np.exp(-(((uu-lx)*1.0)**2+((vv-ly)*.9)**2)/kf(t, [(T0-.3, .22), (T0+.9, 2.2)])); F *= ((kf(t, [(T0-.2, .0), (T0+.7, .55), (tSY-.3, .72), (tSY, .10)])+los*kf(t, [(T0-.25, 0.), (T0+.35, .95), (T0+1., .45), (tSY-.12, .3), (tSY, .0)])))[..., None]
        sehir = float(sg(t, tT-.34, tT-.06)*(1-sg(t, tP-.10, tP+.10)))      # TROIA yakın planında yaldız taşar, tuğla çizgisi kaybolurdu: orada ışık kısılır
        isikla(K, t, lx, ly, guc=.25+1.15*ac if t < tSY else 1.35, altin=1.25 if t < tSY else .85*(1-.62*sehir), cam=.9 if t < tSY else .5)
    F = K[0]
    if t < tSY:                                          # gözbebeğindeki parıltı çerçevenin yaldızına dönüşür; huzmede toz
        p = kis((t-T0)/.55); isik_noktasi(F, 690+60*io(p), 385-250*io(p), 26-14*p, 1.1*(1-p)**.7, (.92, .97, 1.)) if p < 1 else None
        for i, (u, v, h, r_, f) in enumerate(tozlar()): x = (u+.012*math.sin(t*(.2+h*.3)+i)+t*.004*(h-.5)) % 1; y_ = (v-t*.006*(.4+f)) % 1; d = math.exp(-((x*2-1-lx)**2+(y_*2-1-ly)**2)/.8)*(.25+.75*abs(math.sin(t*(.5+f)+i))); isik_noktasi(F, x*1920, y_*1080, 1.1+1.5*r_, .16*d*ac, (.8, .92, 1.))
    F = parla(F, .84, 18, .34*(1-.6*float(sg(t, tT-.34, tT-.06)*(1-sg(t, tP-.10, tP+.10)))))
    if tI-.2 < t < tT:                                   # üç isim: resim kararır, şeritler sırayla öne çıkar
        F *= 1-.72*float(sg(t, tI-.05, tI+.42))*(1-float(sg(t, tT-.30, tT-.06))); c = 1-float(sg(t, tT-.30, tT-.10))
        for ad, t0, s, kay, o in (('TRO', tU1, 2.05, (0, 34), 0.), ('PRI', tU2, 2.05, (24, -34), 0.), ('SVN', tU3, 1.85, (72, -64), .92)): b = sec(t, t0); F = buyuk_serit(F, k, ad, 1+(s-1)*b, min(1., b*1.6)*c, (kay[0]*b, kay[1]*b), o, t)
    if t > tP-.1:                                        # üçüncü şerit: Priamos'un yanında karanlıkta ve bulanık; kamera üstünden geçerken gölge düşer
        P = poz(k, SER['SVN']); c = P.mean(0); r = np.ptp(P, 0).max()*.62; m = np.exp(-(((xx-c[0])/r)**2+((yy-c[1])/r)**2)**2)[..., None]
        if m.max() > .02: B_ = cv2.resize(cv2.GaussianBlur(cv2.resize(F, (W//4, H//4), interpolation=cv2.INTER_AREA), (0, 0), 7.5*S), (W, H), interpolation=cv2.INTER_LINEAR); F = F*(1-m)+B_*m*(.42-.26*float(sg(t, tS, tS+.3)))
    if z > 1.5 and not tSY <= t < tEB: F = odak(F, 0, 0, .62, 4.5, sg(z, 1.5, 2.6))
    F = yolbul(F, kam_, t, 30, .5); return bitir(F, int(t*30), ken=1., a=1.)
