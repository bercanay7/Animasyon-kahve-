"""Kumsal levhası: gerçek levhanın (levha_z) göğü, denizi, kayası ve şehri aynen durur; çayırın yerine kayanın ışıklı yüzündeki usulle (krem altın üstüne sıra sıra koyu vuruş, gölgede tersi) kum boyanır.
  python s_C_kumsal.py kur                       -> VERI/duzey/sC_kumsal (2x .. .25x), koordinat levha ile aynı; x -70'e kadar ayna ile uzar
  python s_C_kumsal.py bak CIKTI x y z [...]     hızlı bakış
Kumda ne var: kıyıda köpük ve ıslak bant; beş tekne izi (kıyıdan bize doğru, IZ); sönmüş ocaklar (OCAK), kazıklar; rüzgâr dalgası; altın kum tanesi (yalnız taneler parlar, ışık gezince)."""
import sys, os, json, math, numpy as np, cv2
cv2.setNumThreads(1)
from motor import levha, VERI, ekle_hesapla
f32 = np.float32; K = 2; X0, X1, Y0, Y1 = -330, 3240, 1000, 2960; AYN = 713; KAPI_E = 2659.5; SAG_ = 2726
KIYI = [(713, 1770), (760, 1768), (800, 1767), (850, 1770), (880, 1776), (905, 1788), (930, 1803), (955, 1823), (980, 1848), (1000, 1862), (1030, 1872), (1060, 1885), (1090, 1898), (1115, 1917), (1140, 1937), (1165, 1953), (1200, 1961), (1240, 1959), (1280, 1949), (1320, 1933), (1360, 1915), (1400, 1897), (1440, 1878), (1480, 1857), (1496, 1846)]
DIP_ = [(1500, 1852), (1530, 1875), (1560, 1895), (1600, 1912), (1650, 1924), (1700, 1929), (1750, 1926), (1800, 1917), (1850, 1899), (1900, 1868), (1950, 1830), (1990, 1795), (2020, 1765), (2046, 1738), (2060, 1740), (2080, 1770), (2100, 1800), (2130, 1840), (2160, 1872), (2200, 1900), (2250, 1928), (2300, 1950), (2340, 1961), (2400, 1972), (2450, 1979), (2500, 1983), (2600, 1986), (2660, 1988), (2719, 1986), (2819, 1983), (2869, 1979), (2919, 1972), (2979, 1961), (3019, 1950), (3069, 1928), (3119, 1900), (3159, 1872), (3189, 1840), (3219, 1800), (3239, 1770), (3259, 1740), (3290, 1738)]
IZ = [(806, 1772, 2212), (936, 1806, 2262), (1078, 1893, 2300), (1236, 1960, 2318), (1392, 1901, 2246)]      # (kıyıdaki x, y, izin bittiği y)
VP = (1130., 1330.)                                    # izlerin kaçış noktası
OCAK = [(1610, 2050, 34), (1930, 2150, 44), (1010, 2150, 40), (2290, 2230, 50)]
def sg(x, a, b): u = np.clip((np.asarray(x, f32)-a)/(b-a), 0, 1); return u*u*(3-2*u)
def gur(h, w, olcek, tohum, n=3):
    r = np.random.default_rng(tohum); o = np.zeros((h, w), f32); g = 1.
    for i in range(n): s = max(2., olcek/2**i); q = cv2.GaussianBlur(r.normal(size=(int(h/s)+5, int(w/s)+5)).astype(f32), (0, 0), .9); o += cv2.resize(q/q.std(), (w, h), interpolation=cv2.INTER_CUBIC)*g; g *= .5
    return o/o.std()
def per(y): return np.clip((np.asarray(y, np.float64)-1640)/620., .16, 2.2)      # derinliğe göre büyüklük (y=2260'ta 1)
def boy_(y): return .93*(np.asarray(y, np.float64)-1736)                      # o derinlikte duran insanın boyu (levhanın üst sırasıyla aynı düzlem)
def izx(x0, y0, y): return VP[0]+(x0-VP[0])*(y-VP[1])/(y0-VP[1])
class Tuval:
    def __init__(s, h, w): s.h, s.w = h, w; s.m = {}
    def P(s, p): return np.round((np.asarray(p, np.float64)-(X0, Y0))*K*16).astype(np.int32)
    def kat(s, ad): return s.m.setdefault(ad, np.zeros((s.h, s.w), np.uint8))
    def dolu(s, ad, p, d=255): cv2.fillPoly(s.kat(ad), [s.P(p)], int(d), cv2.LINE_AA, 4)
    def vurus(s, ad, p, en, d=255):
        """iki ucu incelen fırça vuruşu; p dünya noktaları"""
        p = np.asarray(p, np.float64); n = len(p); t = np.gradient(p, axis=0); t /= np.maximum(np.hypot(t[:, 0], t[:, 1]), 1e-6)[:, None]; w = en*.5*np.sin(math.pi*np.clip(np.linspace(.03, .97, n), 0, 1))**.6; N = np.stack([-t[:, 1], t[:, 0]], 1)*w[:, None]; s.dolu(ad, np.vstack([p+N, (p-N)[::-1]]), d)
    def al(s, ad): return s.m[ad].astype(f32)/255 if ad in s.m else np.zeros((s.h, s.w), f32)
def kur():
    h, w = (Y1-Y0)*K, (X1-X0)*K; q = [q for q in levha('levha_z').d if q[0] == 2][0]; k, ox, oy, A = q[:4]; sag = np.ascontiguousarray(A[(Y0-oy)*K:(Y1-oy)*K, (AYN-ox)*K:(SAG_-ox)*K]); n_ = (X1-SAG_)*K; j0 = int((2*KAPI_E-SAG_-AYN)*K); sag = np.hstack([sag, sag[:, j0-n_:j0][:, ::-1]]);      # kapının sağında sur, soldakinin eşi: yarım kule yüz gibi okunuyordu
    sol = sag[:, 1:(AYN-X0)*K+1][:, ::-1]; Z = np.hstack([sol, sag])[:, :w].astype(f32)/255; assert Z.shape[:2] == (h, w), Z.shape; e_ = (AYN-X0)*K; g_ = 46*K; dk = np.clip(1.25-np.abs(np.arange(-g_, g_, dtype=f32))/(g_*.62), 0, 1)[None, :, None]; dk = dk*dk*(3-2*dk); kop = Z[:, e_+g_//2:e_+g_//2+2*g_].copy(); Z[:, e_-g_:e_+g_] = Z[:, e_-g_:e_+g_]*(1-dk)+kop*dk      # aynanın ekseninde simetrik leke kalmasın
   
    r = np.random.default_rng(1534); T = Tuval(h, w); DIPS = [(2*AYN-x, y) for x, y in DIP_[::-1] if x < 1860]; ust = DIPS+[(2*AYN-x, y) for x, y in KIYI[::-1]]+KIYI[1:]+DIP_; ust = [p for p in ust if p[0] > X0-40]; kum = [(X0-40, ust[0][1])]+ust+[(X1+40, Y1+40), (X0-40, Y1+40)]; T.dolu('kum', kum); KM = T.al('kum'); yy, xx = np.mgrid[0:h, 0:w].astype(f32); yy = yy/K+Y0; xx = xx/K+X0; pr = np.clip((yy-1640)/620., .16, 2.2)
    su = np.zeros((h, w), np.uint8); kiy = np.array([p for p in ust if -71 <= p[0] <= 1497]); cv2.polylines(su, [T.P(kiy)], False, 255, 2, cv2.LINE_8, 4); kiyi_d = cv2.distanceTransform(255-su, cv2.DIST_L2, 5)/K                       # kıyı çizgisine uzaklık
    du = np.zeros((h, w), np.uint8); cv2.polylines(du, [T.P(DIP_), T.P(DIPS)], False, 255, 2, cv2.LINE_8, 4); dip_d = cv2.distanceTransform(255-du, cv2.DIST_L2, 5)/K                                  # kayanın ve surun dibine uzaklık
    # ---------- kumun yükseltisi: uzun yatık tümsekler; ışık soldan ve denizden
    v = 300*np.log(np.clip(yy-1500, 60, None)/300.); Hs = np.sin(xx/310.+v/64.+1.3*np.sin(v/90.+xx/900.))*.62+np.sin(xx/173.-v/41.+2.1)*.30+np.sin(xx/560.+v/120.+.7)*.75; g1 = gur(h//4, w//4, 90, 11); g1 = cv2.resize(g1, (w, h), interpolation=cv2.INTER_CUBIC); Hs = Hs+.15*g1; dHx = cv2.Sobel(Hs, cv2.CV_32F, 1, 0, ksize=5)*K*22*pr; dHy = cv2.Sobel(Hs, cv2.CV_32F, 0, 1, ksize=5)*K*13*pr
    dHx, dHy = [cv2.GaussianBlur(q, (0, 0), 6) for q in (dHx, dHy)]; L = .86-.13*np.tanh(dHx*.40)-.19*np.tanh(dHy*.40); L = np.where(L < .60, .60-(.60-L)*.50, L)
    L -= .42*np.exp(-dip_d/(26.))*(dip_d < 200)+.16*np.exp(-dip_d/110.)*(dip_d < 500)                                                                                               # kayanın, surun dibinde gölge
    L -= .10*sg(yy, 2420, 2960); L = np.clip(L, .05, 1)
    # ---------- tekne izleri: iki yana yığılmış kum, ortada omurganın yarığı, yarıkta kütük izleri
    for i, (xa, ya, yb) in enumerate(IZ):
        for y in np.arange(ya+3, yb, 1.5):
            pass
        Y = np.arange(ya-4, yb+1, 5.); C = np.stack([izx(xa, ya, Y)+5*np.sin(Y/47.+i), Y], 1); en = 30*per(Y)**.9*np.clip((yb-Y)/90., .12, 1)**.5; ic = np.zeros((h, w), np.uint8); cv2.fillPoly(ic, [T.P(np.vstack([C-np.stack([en, 0*en], 1), (C+np.stack([en, 0*en], 1))[::-1]]))], 255, cv2.LINE_AA, 4)
        x0, x1, y0, y1 = [int(v) for v in ((C[:, 0].min()-120-X0)*K, (C[:, 0].max()+120-X0)*K, (ya-30-Y0)*K, (yb+40-Y0)*K)]; x0, y0 = max(0, x0), max(0, y0); sl = (slice(y0, y1), slice(x0, x1)); cx = np.interp(yy[sl][:, 0], C[:, 1], C[:, 0])[:, None]; eh = np.interp(yy[sl][:, 0], C[:, 1], en)[:, None]; u = (xx[sl]-cx)/np.maximum(eh, 2.); m = cv2.GaussianBlur(ic[sl].astype(f32)/255, (0, 0), 2.); son = sg(yb-yy[sl], -6, 40)*sg(yy[sl]-ya, -8, 14)
        prof = -.50*np.exp(-((u-.05)/.16)**2)-.20*np.exp(-((u+.55)/.30)**2)+.26*np.exp(-((u-.95)/.22)**2)+.20*np.exp(-((u+1.12)/.20)**2)-.26*np.exp(-((u-1.42)/.20)**2)-.10*(np.abs(u) < 1)*(1-np.abs(u)); L[sl] = np.clip(L[sl]+prof*son, .04, 1.05)
        for j, y in enumerate(np.arange(ya+20, yb-16, 27)): e = float(np.interp(y, C[:, 1], en)); c = float(np.interp(y, C[:, 1], C[:, 0])); p_ = float(per(y)); T.vurus('koyu', [(c-e*.86, y+3*p_), (c, y+6*p_), (c+e*.80, y+2*p_)], 3.4*p_, 190); T.vurus('acik', [(c-e*.80, y+8*p_), (c, y+11*p_), (c+e*.74, y+7*p_)], 2.6*p_, 200)      # altına sürülen kütüklerin izi
    # ---------- vuruşlar: rüzgâr dalgasını izleyen sıralar
    al_ = lambda x, y: (int(np.clip((y-Y0)*K, 0, h-1)), int(np.clip((x-X0)*K, 0, w-1))); y = 1756.
    while y < Y1+30:
        p_ = float(per(y)); ara = 4.6+9.5*p_**1.05; x = X0-40-r.uniform(0, 30)
        while x < X1+40:
            b = r.uniform(9, 26)*(.30+1.05*p_); yy0 = y+ (7+15*p_)*math.sin(x/(150+120*p_)+y/53.)+r.normal(0, ara*.20); j, i = al_(x+b/2, yy0)
            if KM[j, i] > .5:
                l = float(L[j, i]); eg = -float(dHx[j, i])*.10
                if l > .47:
                    olas = np.clip((1.06-l)*2.05, .10, 1.);
                    if r.random() < olas: T.vurus('koyu', [(x, yy0), (x+b*.5, yy0+b*(eg*.5-.05)), (x+b, yy0+b*eg)], (1.3+3.0*(1-l)*2.0)*(.45+.75*p_), 235*np.clip(.45+(1-l)*1.5, 0, 1))
                    if r.random() < .30: T.vurus('acik', [(x+2, yy0+2.6*p_+1), (x+b*.5, yy0+2.6*p_+1+b*(eg*.5-.05)), (x+b*.9, yy0+2.6*p_+1+b*eg)], (1.0+1.6*p_), 150)
                elif r.random() < .86: T.vurus('altin2', [(x, yy0), (x+b*.4, yy0-b*.10), (x+b*.8, yy0-b*.16)], (1.8+2.2*p_)*(.5+l), 235)
            x += b+r.uniform(2, 11)*(.4+.9*p_)
        y += ara
    for i in range(5200):                             # altın kum taneleri
        x, y = r.uniform(X0, X1), 1765+(Y1-1765)*r.random()**1.25; j, i_ = al_(x, y)
        if KM[j, i_] > .5: p_ = float(per(y)); T.dolu('altin', cv2.ellipse2Poly((0, 0), (100, 60), int(r.uniform(0, 180)), 0, 360, 45)/100.*r.uniform(.8, 2.3)*(.5+.8*p_)+(x, y), 255)
    # ---------- tümseklerin sırt çizgisi: levhadaki tepelerin koyu yumuşak konturu
    SIRT = [[(1500, 2005), (1680, 2032), (1880, 2012), (2090, 1962), (2210, 1948)], [(-70, 2020), (240, 1968), (520, 2004), (760, 2060)], [(700, 2420), (980, 2372), (1330, 2398), (1640, 2456), (1900, 2452)], [(1720, 2292), (1990, 2236), (2300, 2262), (2560, 2330), (2713, 2336)], [(-70, 2560), (380, 2470), (820, 2520), (1160, 2620)], [(1250, 2720), (1720, 2640), (2210, 2688), (2620, 2790), (2960, 2800)]]
    from masal_arac import egri as _eg
    for i, p in enumerate(SIRT):
        q = _eg(p, 160); a = np.stack([q[:, 0], q[:, 1]], 1); pm = float(per(a[:, 1].mean())); T.vurus('sirt', a, 7.5*pm, 235)
        for j in range(3, len(a)-3, 2): b = (16+30*abs(math.sin(j*.23+i)))*pm*(.4+.6*math.sin(math.pi*j/len(a))); T.vurus('koyu', [a[j], a[j]+(b*.18, b*.45), a[j]+(b*.55, b*.95)], 2.6*pm, 215)
    # ---------- ocaklar: taş çember, kül; kazık ve kopuk ip
    KUL = []
    for i, (cx, cy, R) in enumerate(OCAK):
        T.dolu('kul', [(cx+R*1.02*math.cos(a), cy+R*.36*math.sin(a)) for a in np.linspace(0, 6.283, 30)], 235)
        for j in range(5): a = r.uniform(0, 6.28); d = r.uniform(0, .5)*R; T.vurus('komur', [(cx+d*math.cos(a)-R*.42, cy+d*.3*math.sin(a)), (cx+d*math.cos(a), cy+d*.3*math.sin(a)-R*.06), (cx+d*math.cos(a)+R*.44, cy+d*.3*math.sin(a)+r.uniform(-4, 4))], R*.13, 250)
        for a in np.sort(r.uniform(0, 6.283, 15)): px, py = cx+R*1.12*math.cos(a), cy+R*.42*math.sin(a); s_ = R*r.uniform(.15, .22); KUL.append((py, px, s_, r.random()))
    KAZIK = [(1505, 2118, 60), (1748, 2142, 66), (1140, 2128, 58), (1326, 2182, 70), (2108, 2256, 84)]
    # ---------- renk
    kr, gl, dk = np.array((.450, .640, .770), f32), np.array((.215, .345, .450), f32), np.array((.095, .125, .135), f32); n1 = gur(h//2, w//2, 60, 21); n1 = cv2.resize(n1, (w, h), interpolation=cv2.INTER_LINEAR); n2 = cv2.resize(gur(h//2, w//2, 7, 22, 2), (w, h), interpolation=cv2.INTER_LINEAR); l = np.clip(L+.030*n1+.012*n2, 0, 1.05)[..., None]; C = np.where(l > .47, gl+(kr-gl)*np.clip((l-.47)/.38, 0, 1)**.85, dk+(gl-dk)*np.clip(l/.47, 0, 1)); C = C*(1+.10*np.clip(l-.85, 0, .3)*3.)
    isl = np.exp(-np.clip(kiyi_d-6, 0, None)/(15+12*pr))*(kiyi_d < 190)*(xx < 1500)*(xx > -74); C = C*(1-.55*isl[..., None])+np.array((.330, .345, .385), f32)*.55*isl[..., None]                          # ıslak kum denizin rengini tutar
    ku = T.al('kul')[..., None]; ku = cv2.GaussianBlur(ku, (0, 0), 3.)[..., None]*.85; C = C*(1-ku)+np.array((.15, .14, .15), f32)*(1+.25*n2[..., None])*ku
    a = cv2.GaussianBlur(T.al('koyu'), (0, 0), .7)[..., None]*(.80-.45*isl[..., None]); C = C*(1-a)+np.array((.115, .165, .205), f32)*a; a = cv2.GaussianBlur(T.al('sirt'), (0, 0), 3.2)[..., None]*.62; C = C*(1-a)+np.array((.085, .11, .125), f32)*a; a = T.al('komur')[..., None]*.9; C = C*(1-a)+np.array((.06, .055, .06), f32)*a
    a = cv2.GaussianBlur(T.al('acik'), (0, 0), .8)[..., None]*.55; C = C*(1-a)+np.array((.600, .790, .895), f32)*a; E1 = np.maximum(T.al('altin'), T.al('altin2')*.9); a = E1[..., None]*.92; C = C*(1-a)+np.array((.42, .72, .92), f32)*a
    # ---------- kıyı: köpük
    kk = _eg(kiy, 900); d = np.gradient(kk, axis=0); d /= np.maximum(np.hypot(d[:, 0], d[:, 1]), 1e-6)[:, None]; N = np.stack([d[:, 1], -d[:, 0]], 1); s_ = np.arange(len(kk)); Tk = Tuval(h, w)
    for ofs, en, g, f in ((-2., 9., 1., .11), (13., 5., .9, .17), (30., 3.6, .7, .13), (52., 2.6, .5, .09)):
        o = kk+N*(ofs+(4.5+ofs*.10)*np.sin(s_*f)+2.5*np.sin(s_*f*2.7+1))[:, None]; j = 0
        while j < len(o)-12: b = int(r.uniform(26, 90)); q = o[j:j+b]; Tk.vurus('siyah', q+(0, 1.6), en+3.0, 230*g) if len(q) > 4 else None; Tk.vurus('ak', q, en, 255*g) if len(q) > 4 else None; j += b+int(r.uniform(2, 16)*(1+ofs/20))
        for j in range(6, len(o)-6, 11): c = o[j]+N[j]*en*.8; R_ = r.uniform(2.5, 6.); Tk.vurus('ak', [(c[0]+R_*math.cos(a_), c[1]+R_*.6*math.sin(a_)) for a_ in np.linspace(3.3, 6.1, 8)], 1.8, 235*g)
    m = KM[..., None]; O = Z*(1-m)+np.clip(C, 0, 1)*m; kn = np.zeros((h, w), np.uint8); cv2.polylines(kn, [T.P(DIP_), T.P(DIPS)], False, 255, 7, cv2.LINE_AA, 4); a = cv2.GaussianBlur(kn.astype(f32)/255, (0, 0), 3.2)[..., None]*.8; O = O*(1-a)+np.array((.07, .06, .065), f32)*a
    a = cv2.GaussianBlur(Tk.al('siyah'), (0, 0), .8)[..., None]*.72; O = O*(1-a)+np.array((.12, .115, .13), f32)*a; a = cv2.GaussianBlur(Tk.al('ak'), (0, 0), .8)[..., None]*.95; O = O*(1-a)+np.array((.93, .925, .925), f32)*a
    def fir(P, en, renk, g=1.):                        # küçük eşyalar doğrudan
        t = Tuval(h, w) if False else None; p = np.asarray(P, np.float64); a0, b0 = ((p.min(0)-en-6-(X0, Y0))*K).astype(int); a1, b1 = ((p.max(0)+en+6-(X0, Y0))*K).astype(int); a0, b0 = max(0, a0), max(0, b0); a1, b1 = min(w, a1), min(h, b1); mm = np.zeros((b1-b0, a1-a0), np.uint8); q = _eg(p, 24) if len(p) > 2 else p; dd = np.gradient(q, axis=0); dd /= np.maximum(np.hypot(dd[:, 0], dd[:, 1]), 1e-6)[:, None]; ww = np.interp(np.linspace(0, 1, len(q)), np.linspace(0, 1, len(np.atleast_1d(en))), np.atleast_1d(en))/2; nn = np.stack([-dd[:, 1], dd[:, 0]], 1)*ww[:, None]; cv2.fillPoly(mm, [np.round(((np.vstack([q+nn, (q-nn)[::-1]])-(X0, Y0))*K-(a0, b0))*16).astype(np.int32)], 255, cv2.LINE_AA, 4); al = mm.astype(f32)[..., None]/255*g; O[b0:b1, a0:a1] = O[b0:b1, a0:a1]*(1-al)+np.asarray(renk, f32)*al
    def tas(px, py, s, v):
        a_ = np.linspace(0, 6.283, 13); g = 1+.16*np.sin(a_*3+v*9); e = lambda k_, dx, dy: [(px+dx+k_*s*g[i]*math.cos(a_[i]), py+dy+k_*s*.74*g[i]*math.sin(a_[i])) for i in range(13)]
        for k_, dx, dy, c in ((1.22, 0, 0, (.07, .06, .065)), (1., 0, 0, (.22, .26, .30)), (.72, -s*.14, -s*.16, (.42, .50, .55)), (.34, -s*.26, -s*.26, (.70, .82, .88))): mm = np.array(e(k_, dx, dy)); x0, y0 = ((mm.min(0)-3-(X0, Y0))*K).astype(int); x1, y1 = ((mm.max(0)+3-(X0, Y0))*K).astype(int); q = np.zeros((y1-y0, x1-x0), np.uint8); cv2.fillPoly(q, [np.round(((mm-(X0, Y0))*K-(x0, y0))*16).astype(np.int32)], 255, cv2.LINE_AA, 4); al = q.astype(f32)[..., None]/255; O[y0:y1, x0:x1] = O[y0:y1, x0:x1]*(1-al)+np.array(c, f32)*al
    for i, (x, y, b) in enumerate(KAZIK):
        eg = .22*math.sin(i*2.3+1); u = (x+b*eg, y-b); fir([(x-3, y+3), (x+b*.9, y+b*.24)], np.array((8., 2.)), (.17, .22, .26), .6); fir([(x, y+2), u], np.array((15., 11.)), (.075, .06, .07)); fir([(x, y), u], np.array((10., 7.)), (.16, .30, .46)); fir([(x-2, y-4), (u[0]-1.6, u[1]+3)], np.array((3., 2.)), (.45, .70, .86)); q = [(u[0]+2, u[1]+b*.16), (u[0]+b*.30, u[1]+b*.52), (x+b*.62, y-2), (x+b*1.05, y+6), (x+b*1.3, y+1)]; fir(q, 6.5, (.075, .06, .07)); fir(q, 4., (.42, .62, .74))
    for py, px, s, v in sorted(KUL): tas(px, py, s, v)
    O = np.clip(O, 0, 1); im = (O*255+.5).astype(np.uint8); e = ekle_hesapla(im); g = (np.clip(E1*KM, 0, 1)*235).astype(np.uint8); e[..., 0] = np.where(KM > .5, np.maximum(g, (e[..., 0]*.10).astype(np.uint8)), e[..., 0]); LV = []; k = K
    while k >= .25:
        n = f'sC_kumsal_{str(k).replace(".", "_")}'; np.save(f'{VERI}/duzey/{n}_r.npy', im); np.save(f'{VERI}/duzey/{n}_e.npy', e); LV.append(dict(olcek=k, x0=X0, y0=Y0, renk=f'{n}_r.npy', ek=f'{n}_e.npy')); print(n, im.shape, flush=True); im = cv2.resize(im, None, fx=.5, fy=.5, interpolation=cv2.INTER_AREA); e = cv2.resize(e, None, fx=.5, fy=.5, interpolation=cv2.INTER_AREA); k = k/2 if k > 1 else k*.5
    json.dump(LV, open(f'{VERI}/duzey/sC_kumsal.json', 'w'), indent=1)
def bak(o, *a):
    from motor import bitir, isikla, parla; from k_levha import duzey_ciz; T = []; a = list(map(float, a))
    for i in range(0, len(a), 3): Kk = duzey_ciz(levha('sC_kumsal'), tuple(a[i:i+3]), cv2.BORDER_REFLECT_101); isikla(Kk, 1., -.3, -.6, guc=.8, altin=1., cam=.7); T.append(bitir(parla(Kk[0], .88, 14, .25)))
    n = 1 if len(T) == 1 else 2
    while len(T) % n: T.append(np.zeros_like(T[0]))
    cv2.imwrite(o, np.vstack([np.hstack(T[i:i+n]) for i in range(0, len(T), n)]), [1, 90]); print(o)
if __name__ == '__main__': kur() if sys.argv[1] == 'kur' else bak(*sys.argv[2:])
