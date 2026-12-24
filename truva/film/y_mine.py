"""Limoges boyacısı: ahşap baskı çizgisini gerçek levhanın (Cleveland 1974.40) diliyle boyar.
boya.py'den farkı: altın GÖLGEYE değil IŞIĞA konur (forma dik nokta sıraları, parlak sırtta som altın), çizgi uzaklık alanından her ölçekte ince ve keskin çizilir, yüz ve at yumuşak gri-lavanta modellidir.
Renkler levhadan ölçüldü. Aynı boya/AD.json ile çalışır ("alt", "altin", "desen", "karanlik" anahtarlarını da okur).
  T = Tuval('162v'); im = T.pencere(x0,y0,x1,y1,kat)      # birim: 1x baskı; kat: birim başına piksel
  python y_mine.py dene 162v x0 y0 x1 y1 [kat]            # y162/m.jpg
  python y_mine.py boya 162v [bas] [son]                  # bütün levha 4x, parça parça (60 sn sınırına sığar), sonra: python y_mine.py piramit 162v"""
import sys, os, json, time, numpy as np, cv2
import boya
from motor import VERI
cv2.setNumThreads(1); f32 = np.float32; TAHTA = f'{VERI}/tahta'; IS = '/tmp/claude-0/s/168265060195/scratchpad/y162'
R = lambda *q: np.array(q, f32)
SIYAH = R(.105, .088, .092); ALT0, ALT1, ALT2 = R(.17, .33, .48), R(.29, .52, .67), R(.47, .68, .79)
# koyu kıvrım, orta, ışık
KUMAS = dict(lacivert=(R(.15, .065, .06), R(.46, .125, .095), R(.62, .19, .13)), kahve=(R(.055, .085, .17), R(.09, .22, .45), R(.12, .33, .60)), bordo=(R(.10, .065, .115), R(.19, .135, .29), R(.25, .20, .42)),
             turkuaz=(R(.19, .12, .06), R(.52, .36, .13), R(.68, .54, .22)), koyu=(R(.09, .08, .08), R(.18, .14, .14), R(.25, .20, .20)), zeytin=(R(.06, .08, .08), R(.11, .21, .205), R(.16, .33, .32)),
             yesil=(R(.075, .085, .07), R(.115, .17, .13), R(.15, .27, .20)), tas=(R(.07, .09, .11), R(.12, .19, .22), R(.17, .30, .35)), cati=(R(.09, .075, .13), R(.13, .15, .33), R(.15, .23, .48)), sac=(R(.05, .08, .12), R(.10, .19, .29), R(.16, .33, .47)), ates=(R(.03, .04, .25), R(.04, .13, .66), R(.10, .42, .92)))
def lerp(a, b, u): return a+(b-a)*u
def sg(x, a, b): u = np.clip((x-a)/(b-a), 0, 1); return u*u*(3-2*u)
def uc(s, C):      # üç duraklı renk
    s = s[..., None]; return np.where(s < .5, lerp(C[0], C[1], np.clip(s*2, 0, 1)), lerp(C[1], C[2], np.clip(s*2-1, 0, 1)))
def karo_gurultu(n, sig, tohum):
    r = np.random.default_rng(tohum); g = cv2.GaussianBlur(np.tile(r.normal(size=(n, n)).astype(f32), (3, 3)), (0, 0), sig)[n:2*n, n:2*n]; return (g-g.mean())/g.std()
GUR = {}
def gur(x0, y0, h, w, kat, olcek, tohum):
    """dünya konumuna bağlı yumuşak gürültü (olcek: birim)"""
    k = (olcek, tohum)
    if k not in GUR: GUR[k] = np.pad(karo_gurultu(256, 1.6, tohum), ((0, 1), (0, 1)), 'wrap')
    a = GUR[k]; x = (((x0+np.arange(w)/kat)/olcek*1.6) % 256).astype(f32); y = (((y0+np.arange(h)/kat)/olcek*1.6) % 256).astype(f32)
    return cv2.remap(a, np.repeat(x[None], h, 0), np.repeat(y[:, None], w, 1), cv2.INTER_LINEAR)
def alan(L4):
    """çizgiyi uzaklık alanına çevirir: D (en yakın çizgi omurgasına uzaklık), W (o çizginin yarı kalınlığı); birim: 1x"""
    from skimage.morphology import skeletonize
    m = L4 < 120; dt = cv2.distanceTransform(m.astype(np.uint8), cv2.DIST_L2, 5); sk = skeletonize(m); d, lab = cv2.distanceTransformWithLabels((~sk).astype(np.uint8), cv2.DIST_L2, 5, labelType=cv2.DIST_LABEL_PIXEL); w = np.zeros(lab.max()+1, f32); w[lab[sk]] = dt[sk]; W = w[lab]
    return cv2.GaussianBlur(d, (0, 0), .8)/4, cv2.GaussianBlur(W, (0, 0), 2.)/4
AT_YON = [(350, 690, 78), (352, 740, 66), (345, 800, 58), (335, 860, 50), (322, 930, 52), (330, 990, 44), (380, 700, 74), (385, 760, 66), (392, 830, 58), (392, 890, 62), (410, 950, 62), (412, 1010, 50), (395, 1060, 38), (452, 940, 128), (462, 1000, 122), (452, 1060, 132), (472, 830, 102), (478, 890, 118), (515, 826, 28), (560, 806, 12), (610, 800, 22), (650, 830, 42), (680, 880, 64), (535, 990, 96), (560, 1040, 100), (515, 1050, 104), (622, 950, 96), (645, 1000, 92), (606, 1040, 82), (640, 1075, 76), (665, 1040, 84), (625, 1120, 104), (650, 1160, 100), (570, 1120, 78), (585, 1180, 76), (372, 1100, 42), (376, 1200, 30), (405, 1140, 60), (440, 1120, 138), (442, 1250, 150), (400, 640, 72), (430, 645, 84), (460, 642, 104), (370, 630, 78), (490, 640, 104), (715, 1010, 74), (745, 1060, 100), (712, 1110, 70), (380, 1370, 150), (470, 1370, 30), (550, 1245, 150), (670, 1255, 30)]
def yon_alani(L, h, w, k=16):
    """elle verilen tarama yönleri (x, y, derece) -> 2x açı alanı"""
    A = np.array(L, f32); yy, xx = np.mgrid[0:h//k+2, 0:w//k+2].astype(f32); d = 1/((xx[..., None]*k/2-A[:, 0])**2+(yy[..., None]*k/2-A[:, 1])**2+60)**1.4; t = np.radians(A[:, 2])*2; c, s = (d*np.cos(t)).sum(-1), (d*np.sin(t)).sum(-1); n = np.hypot(c, s); f = lambda q: cv2.resize((q/n).astype(f32), None, fx=k, fy=k, interpolation=cv2.INTER_LINEAR)[k//2:k//2+h, k//2:k//2+w]; return .5*np.arctan2(f(s), f(c))
def dalga_ciz(L4, E, B, tohum=1, ara=4.7):
    """denizin çapraz taramasını siler, gerçek levhadaki gibi öbek öbek kıvrılan uzun dalga çizgileri çizer"""
    import y_duzelt as z; I = [i+1 for i, b in enumerate(B) if b['sinif'] == 'deniz']
    if not I: return L4
    m2 = np.isin(E, I).astype(np.uint8); m = cv2.resize(cv2.erode(m2, np.ones((5, 5), np.uint8)), (L4.shape[1], L4.shape[0]), interpolation=cv2.INTER_NEAREST) > 0; ys, xs = np.where(m2 > 0); x0, x1, y0, y1 = xs.min()/2, xs.max()/2, ys.min()/2, ys.max()/2; C = np.full(L4.shape, 255., f32); r = np.random.default_rng(tohum+9); y = y0
    def f(x, y): return 3.3*np.sin(x/21.+y*.055+1.2*np.sin(y*.031))*(.55+.45*np.sin(x/57.+y*.021))+1.5*np.sin(x/9.5-y*.08+2*np.sin(y*.05))*(.4+.6*np.sin(x/33.-y*.03)**2)+1.7*np.sin(x/83.+y*.012)
    while y < y1+3:
        x = x0-r.uniform(0, 40)
        while x < x1:
            b = r.uniform(18, 78); q = np.arange(x, x+b, 3.); yy = y+f(q, y)+r.normal(0, .25); en = r.uniform(.72, 1.25); z._ciz(C, np.stack([q, yy+np.linspace(0, r.normal(0, .8), len(q))], 1), [en*.45, en, en*.9, en*.35]); x += b+r.uniform(-7, 5)
        y += ara*r.uniform(.86, 1.12)*(.80+.34*np.clip((y-y0)/max(1, y1-y0), 0, 1))
    return np.where(m, C, L4).astype(np.uint8)
def kesin(E, B):
    """'kati' bölge çokgeninin dışına taşmaz: taşan yer en yakın komşuya geçer, içi tam dolar"""
    if not any(b.get('kati') for b in B): return E
    ham = np.zeros(E.shape, np.int32); yuv = {}
    for i, b in enumerate(B):
        P = np.array(b['cokgen'], f32)
        if b.get('kati'):
            yuv[i+1] = 1
            if b['kati'] != 'duz': from y_yuz import egri; P = egri(np.vstack([P, P[:1]]), 8)
        cv2.fillPoly(ham, [np.round(P*2).astype(np.int32)], i+1)
    E = E.copy(); bos = np.zeros(E.shape, bool)
    for i in yuv: bos |= (E == i)
    if bos.any():
        _, lab = cv2.distanceTransformWithLabels(bos.astype(np.uint8), cv2.DIST_L2, 5, labelType=cv2.DIST_LABEL_PIXEL); lut = np.zeros(lab.max()+1, np.int32); lut[lab[~bos]] = E[~bos]; E[bos] = lut[lab[bos]]
    for i in yuv: E[ham == i] = i
    return E
def yumusat(E, sig=1.9, ozel={}):
    """etiket sınırındaki tırtığı giderir: bulanık oy çokluğu"""
    import scipy.ndimage as nd; h, w = E.shape; en = np.zeros((h, w), f32); O = np.zeros((h, w), np.int32); p = 9
    for i, k in enumerate(nd.find_objects(E+1)):
        if k is None: continue
        sl = (slice(max(0, k[0].start-p), min(h, k[0].stop+p)), slice(max(0, k[1].start-p), min(w, k[1].stop+p))); g = cv2.GaussianBlur((E[sl] == i).astype(f32), (0, 0), ozel.get(i, sig)); u = g > en[sl]; en[sl][u] = g[u]; O[sl][u] = i
    return O
class Tuval:
    def __init__(s, ad, L4=None, E=None, B=None, onbellek=None, tohum=1, zemin='yesil', deniz=False, ox=0, oy=0):
        s.ad, s.tohum, s.zemin, s.ox, s.oy = ad, tohum, zemin, ox, oy; s.B = B if B is not None else boya.bolge(ad); s.L = L4 if L4 is not None else boya.cizgi4(ad); s.H, s.W = s.L.shape[0]//4, s.L.shape[1]//4
        p = f'{IS}/{onbellek or ad}_alan.npz'; imza = f'{hash((s.L[::9, ::9]).tobytes())}_{hash(json.dumps(s.B, sort_keys=True))}' if False else None
        s.E = E if E is not None else s._etiket(onbellek or ad); s.L = dalga_ciz(s.L, s.E, s.B, tohum) if deniz else s.L; s.D, s.Wd = s._alan(onbellek or ad); s._isik()
    def yerel(s): return [dict(b, cokgen=[[x-s.ox, y-s.oy] for x, y in b['cokgen']]) for b in s.B]
    def _etiket(s, ad):
        if ad == 'yok': return yumusat(kesin(boya.etiketle(s.ad, s.yerel(), s.L), s.yerel()), ozel={i+1: b['puruz'] for i, b in enumerate(s.B) if b.get('puruz')})
        p = f'{IS}/{ad}_E.npz'; im = json.dumps(s.B, sort_keys=True)+str(int(s.L[::7, ::7].astype(np.int64).sum()))
        if os.path.exists(p):
            z = np.load(p, allow_pickle=False)
            if str(z['im']) == im: return z['E'].astype(np.int32)
        E = yumusat(kesin(boya.etiketle(ad, s.B, s.L), s.B), ozel={i+1: b['puruz'] for i, b in enumerate(s.B) if b.get('puruz')}); np.savez_compressed(p, E=E.astype(np.int16), im=im); return E
    def _alan(s, ad):
        if ad == 'yok': return alan(s.L)
        p = f'{IS}/{ad}_DW.npz'; im = str(int(s.L[::5, ::5].astype(np.int64).sum()))+str(int(s.L[1::7, 2::7].astype(np.int64).sum()))
        if os.path.exists(p):
            z = np.load(p)
            if str(z['im']) == im: return z['D'].astype(f32), z['W'].astype(f32)
        D, W = alan(s.L); np.savez(p, D=D.astype(np.float16), W=W.astype(np.float16), im=im); return D, W
    def _isik(s):
        """2x alanlar: ışık (0..1), bölge içi tarama yoğunluğu, yön"""
        h, w = s.E.shape; ink = 1-cv2.resize(s.L, (w, h), interpolation=cv2.INTER_AREA).astype(f32)/255; s.ink2 = ink; I = np.zeros((h, w), f32); Y = np.zeros((h, w), f32); IC = np.zeros((h, w), f32); n = len(s.B); G = lambda q, sg_: cv2.GaussianBlur(q, (0, 0), sg_, borderType=cv2.BORDER_CONSTANT)
        import scipy.ndimage as nd
        kutu = nd.find_objects(s.E+1)
        for i in range(n+1):
            if i >= len(kutu) or kutu[i] is None: continue
            sy, sx = kutu[i]; p = 14; sl = (slice(max(0, sy.start-p), min(h, sy.stop+p)), slice(max(0, sx.start-p), min(w, sx.stop+p))); m = (s.E[sl] == i).astype(f32)
            if m.sum() < 20: continue
            t = ink[sl]*m; y1 = G(t, 2.2)/np.maximum(G(m, 2.2), .08); y3 = G(t, 6.5)/np.maximum(G(m, 6.5), .08); bos = np.clip(1-(G(t, .8)-.2)/.45, 0, 1)*m; H = .45*G(bos, 2.)+.8*G(bos, 4.4)+1.15*G(bos, 9.)+.9*G(m, 18.)
            gx, gy = cv2.Sobel(H, cv2.CV_32F, 1, 0, ksize=3, scale=.125), cv2.Sobel(H, cv2.CV_32F, 0, 1, ksize=3, scale=.125); yon = np.clip((gx*.72+gy*.70)*7.5, -1, 1); ic = cv2.distanceTransform((m > 0).astype(np.uint8), cv2.DIST_L2, 5)/2
            q = np.clip(.62-1.05*y3-.55*y1+.55*yon+.10*np.clip(ic/5, 0, 1), 0, 1); u = m > 0; I[sl][u] = q[u]; Y[sl][u] = (.45*y1+.55*y3)[u]; IC[sl][u] = np.minimum(ic, 40)[u]
        s.I, s.Y, s.IC = cv2.GaussianBlur(I, (0, 0), 1.1), Y, IC
        q = cv2.GaussianBlur(ink, (0, 0), 1.4); gx, gy = cv2.Sobel(q, cv2.CV_32F, 1, 0, ksize=3), cv2.Sobel(q, cv2.CV_32F, 0, 1, ksize=3); a, b_, c = gx*gx, gx*gy, gy*gy; TA = 0; TB = 0
        for sg_, ag in ((4., 1.), (11., .55), (26., .25)): A, Bb, C = [cv2.GaussianBlur(v, (0, 0), sg_) for v in (a, b_, c)]; TA = TA+(A-C)*ag; TB = TB+2*Bb*ag
        s.th = .5*np.arctan2(TB, TA)+np.pi/2; s.vur = None; A, Bb, C = [cv2.GaussianBlur(v, (0, 0), 4.5) for v in (a, b_, c)]; s.TU = cv2.GaussianBlur(np.sqrt((A-C)**2+4*Bb*Bb)/np.maximum(A+C, 1e-3), (0, 0), 2.); s.tar = None
    # ------------------------------------------------ altın vuruşlar
    def vuruslar(s):
        """her kumaş, kaya, yaprak bölgesi için altın dokunuşlar: x, y, yarı boy, yarı en, açı, değer (birim: 1x)"""
        if s.vur is not None: return s.vur
        r = np.random.default_rng(s.tohum+50); V = []; h, w = s.E.shape; import scipy.ndimage as nd
        kutu = nd.find_objects(s.E+1); A = {}
        for i, k in enumerate(kutu):
            if k is None: continue
            b = s.B[i-1] if i else dict(sinif=s.zemin, ad='zemin'); sn, alt = b['sinif'], b.get('alt', ''); q = dict(lacivert=(.44, 1., 1.), kahve=(.36, 1.15, 1.), bordo=(.46, .95, 1.), turkuaz=(.52, .9, 1.), koyu=(.55, .7, 1.), zeytin=(.44, 1., 1.), tas=(.38, 1.1, 1.), cati=(.42, 1., 1.), sac=(.34, 1.1, .8), ates=(.62, .9, 1.)).get(sn)
            if sn == 'yesil': q = dict(dag=(.50, .75, 1.1), agac=(.46, .75, .8), kiyi=(.50, .7, 1.), yol=(.60, .62, 1.05), bitki=(.40, .95, .9)).get(alt)
            if sn == 'tas' and alt == 'kaya': q = (.36, 1.1, 1.15)
            if q is None or alt in ('yilan', 'kor'): continue
            g0, guc, boy = q; guc *= b.get('altin', 1.); g0 -= (b.get('altin', 1.)-1)*.25; su, sv = 2.35*boy, 1.42*boy; y0, y1, x0, x1 = k[0].start/2, k[0].stop/2, k[1].start/2, k[1].stop/2; m = s.E[k] == i; t2 = s.th[k][m]*2; t0 = .5*np.arctan2(np.sin(t2).mean(), np.cos(t2).mean()); cx, cy = (x0+x1)/2, (y0+y1)/2; rr = np.hypot(x1-x0, y1-y0)/2+3; c, n_ = np.cos(t0), np.sin(t0)
            U, Vv = np.meshgrid(np.arange(-rr, rr, su), np.arange(-rr, rr, sv)); U = U+(np.arange(U.shape[0])[:, None] % 2)*su/2; U = U+r.normal(0, su*.17, U.shape); Vv = Vv+r.normal(0, sv*.17, U.shape); X, Y = cx+U*c-Vv*n_, cy+U*n_+Vv*c; X, Y = X.ravel(), Y.ravel(); xi, yi = np.round(X*2).astype(int), np.round(Y*2).astype(int); o = (xi >= 0) & (yi >= 0) & (xi < w) & (yi < h); X, Y, xi, yi = X[o], Y[o], xi[o], yi[o]; o = s.E[yi, xi] == i; X, Y, xi, yi = X[o], Y[o], xi[o], yi[o]
            g = s.I[yi, xi]*(1+.16*np.clip(gur_nokta(X+s.ox, Y+s.oy, 14., 91), -2, 2))+r.normal(0, .035, len(X)); v = np.clip((g-g0)/(1-g0)*1.55*guc, 0, 1.15); o = v > .06; X, Y, v, xi, yi = X[o], Y[o], v[o], xi[o], yi[o]; th = s.th[yi, xi]; dd = np.angle(np.exp(2j*(th-t0)))/2; th = t0+dd*.85+r.normal(0, .07, len(X)); lu = su*.5*(.34+.92*v)*r.uniform(.85, 1.15, len(X)); lv = sv*.5*(.42+.80*v)*r.uniform(.85, 1.12, len(X)); V.append(np.stack([X+s.ox, Y+s.oy, lu, lv, th, v], 1))
        s.vur = np.concatenate(V).astype(f32) if V else np.zeros((0, 6), f32); return s.vur
    def tarama_cizgi(s):
        if s.tar is not None: return s.tar
        r = np.random.default_rng(s.tohum+60); I = [i+1 for i, b in enumerate(s.B) if b['sinif'] == 'beyaz' and b.get('alt') != 'basortu']; h, w = s.E.shape; O = []
        if I:
            m = np.isin(s.E, I); ys, xs = np.where(m); g = 1.35; X, Yy = np.meshgrid(np.arange(xs.min()/2, xs.max()/2, g*2.6), np.arange(ys.min()/2, ys.max()/2, g)); X = (X+(np.arange(X.shape[0])[:, None] % 3)*g*.87+r.normal(0, .5, X.shape)).ravel(); Yy = (Yy+r.normal(0, .22, Yy.shape)).ravel(); ag = np.clip(s.TU-.15, 0, 1)*m+1e-4; lut = cv2.GaussianBlur(np.cos(2*s.th)*ag, (0, 0), 24), cv2.GaussianBlur(np.sin(2*s.th)*ag, (0, 0), 24); th = .5*np.arctan2(lut[1], lut[0]) if not getattr(s, 'yonler', None) else yon_alani([(a-s.ox, b-s.oy, c) for a, b, c in s.yonler], h, w)
            for x, y in zip(X, Yy):
                xi, yi = int(x*2), int(y*2)
                if not (0 <= xi < w and 0 <= yi < h) or not m[yi, xi]: continue
                yo = s.Y[yi, xi]; ka = 1-np.clip((s.TU[yi, xi]-.24)/.24, 0, 1)
                if ka < .15 or yo < .22: continue
                for q in range(1 if yo < .60 else 2):
                    P = [(x, y)]; a = th[yi, xi]+(.62 if q else 0); vx, vy = np.cos(a), np.sin(a)
                    for _ in range(int(4+8*r.random()*min(1.4, yo*2))):
                        px, py = P[-1]; px += vx*.9; py += vy*.9; i, j = int(px*2), int(py*2)
                        if not (0 <= i < w and 0 <= j < h) or not m[j, i]: break
                        b = th[j, i]+(.62 if q else 0); c, n = np.cos(b), np.sin(b); sgn = 1 if c*vx+n*vy >= 0 else -1; vx, vy = c*sgn, n*sgn; P.append((px, py))
                    if len(P) > 2: O.append((np.array(P, f32)+(s.ox, s.oy), float(ka*min(1, .35+yo)*(.7 if q else 1.))))
        s.tar = O; return O
    def tarama(s, c):
        kat, x0, y0, h, w = [c[k] for k in ('kat', 'x0', 'y0', 'h', 'w')]; M = np.zeros((h, w), np.uint8)
        for P, a in s.tarama_cizgi():
            if P[0, 0] < x0-9 or P[0, 0] > x0+w/kat+9 or P[0, 1] < y0-9 or P[0, 1] > y0+h/kat+9: continue
            cv2.polylines(M, [np.round((P-(x0, y0))*kat*16).astype(np.int32)], False, int(255*a), max(1, int(round(.13*kat))), cv2.LINE_AA, 4)
        return M.astype(f32)/255
    def yer_cizgi(s):
        """toprakta karışık taranmış gölgeler: tümseği izleyen ince altın çizgiler"""
        if getattr(s, 'yer', None) is not None: return s.yer
        r = np.random.default_rng(s.tohum+61); I = [i+1 for i, b in enumerate(s.B) if b['sinif'] == 'yesil' and b.get('alt', '') in ('', 'dag', 'kiyi', 'yol')]+([0] if s.zemin == 'yesil' else []); h, w = s.E.shape; m = np.isin(s.E, I); O = []; ag = np.clip(s.TU-.2, 0, 1)*m+1e-4; c, n = cv2.GaussianBlur(np.cos(2*s.th)*ag, (0, 0), 26)+2e-3, cv2.GaussianBlur(np.sin(2*s.th)*ag, (0, 0), 26); th = .5*np.arctan2(n, c); X, Yy = np.meshgrid(np.arange(0, w/2, 7.), np.arange(0, h/2, 1.75)); X = (X+r.uniform(-3.4, 3.4, X.shape)).ravel(); Yy = (Yy+r.normal(0, .16, Yy.shape)).ravel(); i, j = (X*2).astype(int), (Yy*2).astype(int); o = (i >= 0) & (j >= 0) & (i < w) & (j < h); X, Yy, i, j = X[o], Yy[o], i[o], j[o]; ka = 1-np.clip((s.TU[j, i]-.28)/.22, 0, 1); yo = s.Y[j, i]; o = m[j, i] & (ka > .2) & (yo > .16) & (r.random(len(X)) > .12)
        for x, y, k_, yo_ in zip(X[o], Yy[o], ka[o], yo[o]):
            P = [(x, y)]; q = th[int(y*2), int(x*2)]; vx, vy = np.cos(q), np.sin(q)
            for _ in range(int(r.uniform(4, 12))):
                px, py = P[-1]; px += vx*1.3; py += vy*1.3; a, b = int(px*2), int(py*2)
                if not (0 <= a < w and 0 <= b < h) or not m[b, a]: break
                q = th[b, a]; cc, nn = np.cos(q), np.sin(q); sg_ = 1 if cc*vx+nn*vy >= 0 else -1; vx, vy = cc*sg_, nn*sg_; P.append((px, py))
            if len(P) > 2: O.append((np.array(P, f32)+(s.ox, s.oy), float(k_*np.clip(1.15-yo_*1.1, .25, 1)*r.uniform(.5, 1))))
        s.yer = O; return O
    def yer_tarama(s, c):
        kat, x0, y0, h, w = [c[k] for k in ('kat', 'x0', 'y0', 'h', 'w')]; M = np.zeros((h, w), np.uint8)
        for P, a in s.yer_cizgi():
            if P[0, 0] < x0-18 or P[0, 0] > x0+w/kat+18 or P[0, 1] < y0-18 or P[0, 1] > y0+h/kat+18: continue
            cv2.polylines(M, [np.round((P-(x0, y0))*kat*16).astype(np.int32)], False, int(255*a), max(1, int(round(.21*kat))), cv2.LINE_AA, 4)
        return M.astype(f32)/255
    def altin_maske(s, x0, y0, h, w, kat):
        V = s.vuruslar(); o = (V[:, 0] > x0-4) & (V[:, 0] < x0+w/kat+4) & (V[:, 1] > y0-4) & (V[:, 1] < y0+h/kat+4); V = V[o]; M = np.zeros((h, w), np.uint8)
        if not len(V): return M.astype(f32)
        a = np.linspace(0, 2*np.pi, 9)[:-1]; rr = np.random.default_rng(int(x0*7+y0*13)+5) if False else np.random.default_rng(5); bz = rr.uniform(.72, 1.22, (257, 8))[(np.abs(V[:, 0]*37+V[:, 1]*91)).astype(int) % 257]; ca, sa = np.cos(a)*bz, np.sin(a)*bz; c, n_ = np.cos(V[:, 4]), np.sin(V[:, 4]); px = ((V[:, 0]-x0)[:, None]+(V[:, 2]*c)[:, None]*ca-(V[:, 3]*n_)[:, None]*sa)*kat; py = ((V[:, 1]-y0)[:, None]+(V[:, 2]*n_)[:, None]*ca+(V[:, 3]*c)[:, None]*sa)*kat; Q = np.round(np.stack([px, py], -1)*16).astype(np.int32); L = np.clip(150+V[:, 5]*100, 0, 255).astype(int)
        for q, l in zip(Q, L): cv2.fillConvexPoly(M, q, int(l), cv2.LINE_AA, 4)
        return M.astype(f32)/255
    # ------------------------------------------------ pencere
    def al(s, A, x0, y0, h, w, kat, k0, ip=cv2.INTER_LINEAR):
        """k0 px/birim alanından pencere"""
        M = np.array([[kat/k0, 0, -(x0-s.ox)*kat+(kat/k0-1)/2], [0, kat/k0, -(y0-s.oy)*kat+(kat/k0-1)/2]], f32); return cv2.warpAffine(A, M, (w, h), flags=ip, borderMode=cv2.BORDER_REPLICATE)
    def pencere(s, x0, y0, x1, y1, kat=4, toz=True):
        h, w = int(round((y1-y0)*kat)), int(round((x1-x0)*kat)); p = lambda A, k0, ip=cv2.INTER_LINEAR: s.al(A, x0, y0, h, w, kat, k0, ip); D, Wd = p(s.D, 4, cv2.INTER_CUBIC), p(s.Wd, 4); I, Y, IC, TU = p(s.I, 2), p(s.Y, 2), p(s.IC, 2), p(s.TU, 2); N = lambda o, t: gur(x0, y0, h, w, kat, o, s.tohum*10+t)
        n1, n2, n3 = np.clip(N(24, 1), -2, 2), np.clip(N(5.5, 2), -2, 2), np.clip(N(1.1, 3), -2.2, 2.2); L = lambda k, c, a=1.: np.clip((k*Wd+c-D)*kat*a+.5, 0, 1); kon = sg(Wd, .62, 1.0); yakin = np.exp(-np.clip(D-Wd*.6, 0, None)/1.0); AL = s.altin_maske(x0, y0, h, w, kat)
        e0, e1, f0, f1 = max(0, int((y0-s.oy)*2)-2), min(s.E.shape[0], int((y1-s.oy)*2)+3), max(0, int((x0-s.ox)*2)-2), min(s.E.shape[1], int((x1-s.ox)*2)+3); et = np.unique(s.E[e0:e1, f0:f1]); S = {}
        for i in et: b = s.B[i-1] if i else dict(sinif=s.zemin); S.setdefault((b['sinif'], b.get('alt', '')), []).append(int(i))
        O = np.zeros((h, w, 3), f32); T = np.zeros((h, w, 1), f32); c_ = dict(D=D, Wd=Wd, TU=TU, I=I, Y=Y, IC=IC, n1=n1, n2=n2, n3=n3, L=L, kon=kon, yakin=yakin, AL=AL, kat=kat, x0=x0, y0=y0, h=h, w=w, N=N)
        for (sn, alt), q in S.items():
            m = np.zeros(s.E.shape, np.uint8); m[e0:e1, f0:f1] = np.isin(s.E[e0:e1, f0:f1], q)*255; m = cv2.GaussianBlur(p(m, 2).astype(f32)/255, (0, 0), .30*kat); m = np.clip((m-.5)*2.2+.5, 0, 1)[..., None]
            if m.max() <= 0: continue
            X = s.renk(sn, alt, c_, q); O += X*m; T += m
        O /= np.maximum(T, 1e-3); O = s.ek_boya(O, c_)
        if toz: O = s.toz(O, c_)
        return np.clip(O, 0, 1)
    def lut(s, q, anahtar, var):      # bölgeye özel değer haritası
        v = [s.B[i-1].get(anahtar, var) if i else var for i in q]; return v[0] if len(set(map(str, v))) == 1 else None
    def altin_renk(s, c):
        g = np.clip(.62+.16*c['n2']+.12*c['n3']+.18*(c['I']-.5), 0, 1); return uc(g, (ALT0, ALT1, ALT2))
    def renk(s, sn, alt, c, q):
        I, Y, L, n1, n2, n3, D, Wd, IC = [c[k] for k in ('I', 'Y', 'L', 'n1', 'n2', 'n3', 'D', 'Wd', 'IC')]; kon, yak = c['kon'], c['yakin']; cam = (1+.055*n1+.045*n2+.03*n3)[..., None]
        if sn in ('beyaz', 'ten'):
            ten = sn == 'ten'; TU = c['TU']; duz = sg(TU, .32, .58)*(1-.85*sg(Y, .44, .66)) if alt != 'basortu' else 1.; g = np.clip(Y*(1.0 if ten else 1.12)-.04, 0, 1)*.74+np.exp(-IC/(1.5 if ten else 5.5))*(.34 if ten else .34)*np.clip(1.15-1.5*I, .15, 1); g = np.clip(g+.05*n1+.03*n2, 0, 1); T = lerp(R(.885, .868, .880), R(.47, .425, .45), g[..., None]); T = T*(1+.012*n3[..., None])
            if ten: y = np.clip(.20+.45*n2, 0, 1)*np.clip(1-g*1.5, 0, 1); T = T*lerp(R(1, 1, 1), R(.90, .905, .995), y[..., None]*.75)
            if ten: return lerp(T, SIYAH*1.05, (L(.48, .06)*.93)[..., None])
            if alt != 'basortu': T = T*(1-.30*(1-duz)*sg(Y, .22, .62))[..., None]; T = lerp(T, SIYAH*1.6, (s.tarama(c)*.50)[..., None])
            li = L(.24, .105); return lerp(T, SIYAH*1.05, (li*lerp(.62, .95, np.maximum(kon, 0))*np.maximum.reduce([lerp(.0, 1., duz)*np.ones_like(kon), kon*.95*np.exp(-(IC/3.)**2), kon*(1-sg(Y, .46, .60))*.95]))[..., None])
        if sn == 'deniz':
            g = np.clip(.30+.20*n1+.11*n2+.32*(Y-.32), 0, 1); T = lerp(R(.735, .680, .690), R(.455, .400, .420), g[..., None])*(1+.015*n3[..., None]); return lerp(T, SIYAH, (L(.40, .10)*.93)[..., None])
        if sn == 'serit':
            T = lerp(R(.90, .895, .905), R(.60, .585, .61), np.clip(np.exp(-IC/1.6)*.5+.10*n2+.05, 0, 1)[..., None]); return lerp(T, SIYAH, L(.72, .05)[..., None])
        if sn == 'gok': return s.gok(c)
        if sn == 'kara': return (SIYAH*.8+R(.02, .012, .02)*np.clip(n1+1, 0, 2)[..., None])*cam
        if sn == 'altin':
            T = uc(np.clip(.30+.62*I+.10*n2, 0, 1), (ALT0*.75, ALT1, ALT2*1.04)); return lerp(T*(1-.35*yak[..., None]), SIYAH, (L(.55, .05)*.95)[..., None])
        if sn == 'tugla': return s.duvar(c, alt)
        if sn == 'yesil' and alt in ('', 'dag', 'kiyi', 'yol'): return s.toprak(c, alt)
        C = KUMAS[sn]; A = c['AL']; G = s.altin_renk(c)
        t = np.clip(.18+.80*I-.22*Y+.08*n1+.05*n2, 0, 1)
        if alt == 'yilan': return s.yilan_taban(c)
        if alt == 'aksac':      # ak saç ve sakal: gri zemin, beyaz ve altın tel
            T = lerp(R(.36, .335, .355), R(.84, .83, .85), np.clip(.12+1.15*I, 0, 1)[..., None]); return lerp(T, SIYAH*1.2, (L(.42, .03)*.85)[..., None])
        if alt == 'basortu': T = lerp(R(.60, .56, .58), R(.88, .87, .885), np.clip(.2+1.2*I, 0, 1)[..., None]); T = lerp(T, G, (np.clip(np.exp(-np.abs(D-Wd-.55)/.22), 0, 1)*sg(n2, -.6, .4)*.8)[..., None]); return lerp(T, SIYAH, (L(.42, .08)*.9)[..., None])
        if sn == 'ates':
            if alt == 'kor': T = uc(np.clip(.25+.4*I+.22*n2, 0, 1), (R(.05, .04, .10), R(.05, .08, .42), R(.06, .28, .80)))
            else: T = uc(np.clip(.22+.85*I+.10*n1+.08*n2, 0, 1), C); T = lerp(T, R(.42, .80, .97), (sg(I, .62, .95)*.75)[..., None])
            T = T*cam; T = lerp(T, ALT2*1.05, (A*.75)[..., None]); return lerp(T, R(.04, .035, .14), (L(.55, .05)*.92)[..., None])
        T = uc(t, C)*cam; T = T*(1-.38*yak*np.clip(.4+kon, 0, 1))[..., None]
        if sn == 'lacivert': T = lerp(T, R(.80, .16, .03), (sg(n2*.6+n3*.6+n1*.4, 1.25, 2.0)*.55*np.clip(1-Y*1.6, 0, 1))[..., None])
        if sn == 'cati': A = np.maximum(A, L(.45, .06)*.0)
        T = lerp(T, G, (A*(.93 if sn != 'turkuaz' else .85)*np.clip(1-.25*np.clip(n1-.6, 0, 1), 0, 1))[..., None])
        ince = (1-kon); li = np.clip(L(.60, .04)*kon*.96+L(.46, .05)*ince*(.62 if sn not in ('yesil', 'sac') else .80), 0, 1); X = lerp(T, SIYAH, li[..., None])
        return X
    def duvar(s, c, alt):
        I, Y, L, n1, n2, n3, D, Wd, kon = [c[k] for k in ('I', 'Y', 'L', 'n1', 'n2', 'n3', 'D', 'Wd', 'kon')]; N = c['N']; cam = (1+.07*n1+.06*n2+.05*n3)[..., None]; g = np.clip(.46+.24*n1*.6-.95*np.clip(Y-.10, 0, 1)+.10*n2, 0, 1); T = uc(g, (R(.130, .098, .145), R(.200, .160, .295), R(.235, .215, .415)))*cam
        T = lerp(T, R(.17, .20, .46), (sg(n3*.55+n2*.45, .9, 2.)*.35*(1-Y))[..., None]); G = s.altin_renk(c); acik = np.clip(1-sg(Y, .36, .60), 0, 1); tire = sg(N(2.6, 41)+.35*N(9, 42), -.55, .35); ince = (1-kon)
        T = T*(1-.45*np.exp(-np.clip(D-Wd*.5, 0, None)/.8)*kon)[..., None]; T = lerp(T, SIYAH, (L(.62, .03)*kon*.97)[..., None])      # kalın kontur siyah
        rim = np.exp(-((D-Wd*.62-.55)/.33)**2)*kon*s.yan(c)*sg(N(11, 43), -1.0, .3); T = lerp(T, G*1.05, (rim*.92)[..., None])      # konturun ışık yanında altın
        T = lerp(T, SIYAH*1.05, (L(.55, .04)*ince*(1-acik)*.85)[..., None]); return lerp(T, G, (L(.46, .15)*ince*acik*tire*.92)[..., None])
    def yan(s, c):
        """konturun sağ-alt yanı 1 (ışık soldan gelir, biçimin sol kenarı parlar)"""
        q = cv2.GaussianBlur(c['D'], (0, 0), .45*c['kat']); gx, gy = cv2.Sobel(q, cv2.CV_32F, 1, 0, ksize=3), cv2.Sobel(q, cv2.CV_32F, 0, 1, ksize=3); n = np.sqrt(gx*gx+gy*gy)+1e-5; return sg((gx*.80+gy*.60)/n, .05, .65)
    def toprak(s, c, alt):
        I, Y, L, n1, n2, n3, D, Wd, kon = [c[k] for k in ('I', 'Y', 'L', 'n1', 'n2', 'n3', 'D', 'Wd', 'kon')]; N = c['N']; cam = (1+.09*n1+.07*n2+.05*n3)[..., None]; g = np.clip(.50+.20*n1-.85*np.clip(Y-.12, 0, 1)+.10*n2, 0, 1); T = uc(g, (R(.085, .092, .080), R(.120, .150, .118), R(.150, .225, .165)) if alt != 'dag' else (R(.095, .10, .08), R(.145, .175, .125), R(.20, .27, .185)))*cam; G = s.altin_renk(c); ince = 1-kon
        dz = lerp(.05, 1., sg(c['TU'], .30, .55)); kon = kon*dz; T = T*(1-.40*np.exp(-np.clip(D-Wd*.5, 0, None)/1.1)*kon)[..., None]; T = lerp(T, SIYAH*.92, (L(.70, .05)*kon*.95)[..., None]); rim = np.exp(-((D-Wd*.72-.60)/.36)**2)*kon*sg(N(10, 51), -.9, .5); T = lerp(T, G, (rim*(.80 if alt else .72))[..., None])
        ser = sg(N(17, 52)+.5*N(5, 53), -1.0, 1.1); T = lerp(T, SIYAH, (L(.50, .06)*ince*(1-ser)*.75*dz)[..., None]); T = lerp(T, G, (s.yer_tarama(c)*.62)[..., None]); T = lerp(T, G, (L(.42, .07)*ince*ser*dz*(.80 if alt else .66)*np.clip(1.25-Y*1.1, .25, 1))[..., None])
        if alt: T = lerp(T, G, (c['AL']*.85)[..., None])
        return T
    def gok(s, c):
        """gerçek levhanın kendi göğü (Cleveland 1974.40, CC0): lacivertten turkuaza, altın bulutçuklar"""
        from motor import levha
        kat, x0, y0, h, w = [c[k] for k in ('kat', 'x0', 'y0', 'h', 'w')]; k, ox, oy, A, _ = [q for q in levha('levha').d if q[0] == (4 if kat > 5 else 2)][0]; X0, X1, Y0, Y1 = 716, 1950, 730, 1040; x = x0+np.arange(w, dtype=f32)/kat; y = y0+np.arange(h, dtype=f32)/kat; go, gk, gh = getattr(s, 'gokyer', (2.75, 40., 128.)); per = (X1-X0)/go; u = (x+gk) % (2*per); u = np.where(u > per, 2*per-u, u); wx = (X0+u*go-ox)*k; v = np.abs(y/gh); v = np.where(v > 1, np.maximum(2-v, .62), v); wy = (Y0+v*(Y1-Y0)-oy)*k; a0, a1, b0, b1 = int(wy.min())-2, int(wy.max())+3, int(wx.min())-2, int(wx.max())+3; P = np.ascontiguousarray(A[a0:a1, b0:b1]); r = k*go/kat
        if r > 1.4: P = cv2.GaussianBlur(P, (0, 0), r*.42)
        T = cv2.remap(P, np.repeat((wx-b0)[None], h, 0).astype(f32), np.repeat((wy-a0)[:, None], w, 1).astype(f32), cv2.INTER_LINEAR, borderMode=cv2.BORDER_REPLICATE).astype(f32)/255; return lerp(T, SIYAH, (c['L'](.75, .05)*.95)[..., None])
    def yilan_taban(s, c): return uc(np.clip(.3+.6*c['I'], 0, 1), (R(.14, .12, .04), R(.42, .42, .10), R(.62, .66, .24)))
    def ek_boya(s, O, c):
        import y_yuz; O = y_yuz.at_yuz(O, s, c); O = y_yuz.boya(O, s, c); return y_yuz.teller(O, s, c)
    def toz(s, O, c):
        """camın içindeki ak tozlar, kıl çizikler, hafif parıltı"""
        kat, x0, y0, h, w = [c[k] for k in ('kat', 'x0', 'y0', 'h', 'w')]; r = np.random.default_rng(int(s.tohum+77)); P = getattr(s, '_toz', None)
        if P is None: n = int(s.W*s.H/62); P = s._toz = np.stack([s.ox+r.uniform(0, s.W, n), s.oy+r.uniform(0, s.H, n), np.exp(r.normal(-1.55, .42, n)), r.uniform(.25, 1, n), r.uniform(0, 1, n)], 1); m = int(s.W*s.H/5200); s._cizik = np.stack([s.ox+r.uniform(0, s.W, m), s.oy+r.uniform(0, s.H, m), r.uniform(0, 6.28, m), r.uniform(2, 8, m), r.uniform(-.25, .25, m), r.uniform(.25, .8, m)], 1)
        M = np.zeros((h, w), np.uint8); q = P[(P[:, 0] > x0-1) & (P[:, 0] < x0+w/kat+1) & (P[:, 1] > y0-1) & (P[:, 1] < y0+h/kat+1)]
        for a, b, e, g, _ in q: cv2.circle(M, (int((a-x0)*kat*16), int((b-y0)*kat*16)), int(max(.42, e*kat)*16), int(255*g*min(1., (e*kat/.62)**1.5)), -1, cv2.LINE_AA, 4)
        for a, b, t, l, k, g in s._cizik:
            if x0-9 < a < x0+w/kat+9 and y0-9 < b < y0+h/kat+9: v = np.linspace(0, l, 9); th = t+k*v; cv2.polylines(M, [np.round(np.stack([(a-x0+v*np.cos(th))*kat, (b-y0+v*np.sin(th))*kat], 1)*16).astype(np.int32)], False, int(150*g), max(1, int(.16*kat)), cv2.LINE_AA, 4)
        return lerp(O, R(.74, .76, .79), (M.astype(f32)/255*.72)[..., None])
def gur_nokta(X, Y, olcek, tohum):
    k = (olcek, tohum)
    if k not in GUR: GUR[k] = np.pad(karo_gurultu(256, 1.6, tohum), ((0, 1), (0, 1)), 'wrap')
    a = GUR[k]; return a[(np.asarray(Y)/olcek*1.6 % 256).astype(int), (np.asarray(X)/olcek*1.6 % 256).astype(int)]
# ---------------------------------------------------------------- 162v'ye özel: yılanlar ve şerit
SERIT = [(23, 480), (18, 456), (15.5, 430), (18.5, 405), (26, 382), (29.5, 358), (25, 329)]
def yilanlar(T, O, x0, y0, kat):
    """levhadaki iki yılan. Üstte kalacak bölgeler (kol, saç, el) sonradan geri konur"""
    import yilan as Y; ilk = O.copy(); h, w = O.shape[:2]; adlar = {b['ad']: i+1 for i, b in enumerate(T.B)}; k = dict(x0=x0, y0=y0, kat=kat)
    Y.yilan_px(O, [(262, 616), (290, 615), (314, 605), (333, 586), (347, 560), (361, 533), (379, 512), (403, 490)], 6.0, 5.2, renk='yesil', sirt=-1, kuy=True, **k)
    Y.yilan_px(O, [(146, 560), (163, 553), (183, 556), (196, 574), (206, 598), (222, 612), (250, 615)], 7.2, 6.0, renk='yesil', sirt=-1, **k)
    Y.yilan_px(O, [(155, 487), (164, 503), (161, 526), (150, 545), (153, 562), (165, 580), (172, 600), (174, 624)], 7.6, 7.4, renk='yesil', sirt=-1, bas_=(np.pi+.05, .16, True), ibik=1., tohum=3, **k)
    Y.yilan_px(O, [(193, 641), (186, 639), (178, 637)], 6.6, 6.4, renk='mavi', sirt=1, bas_=(.42, .12, False), ibik=0., tohum=5, **k)
    Y.yilan_px(O, [(80, 572), (86, 594), (108, 606), (140, 613), (166, 627), (187, 648), (200, 674), (204, 700), (196, 722), (178, 739), (163, 753), (157, 772), (164, 791), (184, 812)], 7.8, 6.4, renk='mavi', sirt=-1, kuy=True, **k)
    ust = ['l_kol', 'l_onkol', 'l_bilek', 'l_sac2', 'l_sakal', 'l_kusak', 'o1_kol', 'o1_sac', 'o1_yuz', 'o1_onkol']; m = T.al((np.isin(T.E, [adlar[a] for a in ust if a in adlar])*255).astype(np.uint8), x0, y0, h, w, kat, 2).astype(f32)/255; m = np.clip((cv2.GaussianBlur(m, (0, 0), .5*kat)-.22)*3.2, 0, 1)[..., None]; return O*(1-m)+ilk*m
def tuval162(yilan=True):
    import y_bolge, y_duzelt
    L = y_duzelt.duzelt(boya.cizgi4('162v'), y_duzelt.ORTAK); T = Tuval('162v', L4=L, B=y_bolge.tam(), onbellek='tam', deniz=True); T.yonler = AT_YON; return T
def pencere162(T, x0, y0, x1, y1, kat, yilan=True, serit=True):
    p = 9; O = T.pencere(x0-p, y0-p, x1+p, y1+p, kat); c = dict(kat=kat, x0=x0-p, y0=y0-p, h=O.shape[0], w=O.shape[1])
    if serit: import y_yuz, y_zemin; O = y_zemin.cicekler(O, T, c, y_zemin.CICEK['v']); O = y_yuz.yol_serit(O, c, SERIT, 14.6, 'LOOCOON', 17., pay=(.05, .05))
    if yilan: O = yilanlar(T, O, x0-p, y0-p, kat)
    q = int(round(p*kat)); h, w = int(round((y1-y0)*kat)), int(round((x1-x0)*kat)); return np.clip(O[q:q+h, q:q+w], 0, 1)
def parcali(ad, kur, pen, W, H, kat=4, kare=260, sure=50.):
    """bütün levhayı kareler halinde boyar; süre dolunca durur, yeniden çağrılınca kaldığı yerden sürer -> tahta/AD_mine.npy (memmap)"""
    t = time.time(); yol = f'{IS}/{ad}_boya.npy'; dr = f'{IS}/{ad}_boya.json'; D = json.load(open(dr)) if os.path.exists(dr) else []; A = np.lib.format.open_memmap(yol, 'r+' if os.path.exists(yol) and D else 'w+', np.uint8, (H*kat, W*kat, 3)); K = [(x, y) for y in range(0, H, kare) for x in range(0, W, kare)]; T = None
    for x, y in K:
        if [x, y] in D: continue
        if time.time()-t > sure: break
        T = T or kur(); x1, y1 = min(W, x+kare), min(H, y+kare); im = pen(T, x, y, x1, y1, kat); A[y*kat:y1*kat, x*kat:x1*kat] = (im*255+.5).astype(np.uint8); D.append([x, y]); json.dump(D, open(dr, 'w'))
    A.flush(); print(ad, len(D), '/', len(K), f'{time.time()-t:.0f}s'); return len(D) == len(K)
if __name__ == '__main__':
    k, ad = sys.argv[1:3]; t = time.time()
    if k == 'dene': T = Tuval(ad); print(f'kuruldu {time.time()-t:.1f}s'); v = list(map(float, sys.argv[3:])); im = T.pencere(*v[:4], kat=v[4] if len(v) > 4 else 4); o = f'{IS}/m.png'; cv2.imwrite(o, (im*255+.5).astype(np.uint8)); print(o, im.shape, f'{time.time()-t:.1f}s')
    elif k == 'kur162': tuval162(); print(f'kuruldu {time.time()-t:.1f}s')
    elif k == 'dene162': T = tuval162(); print(f'kuruldu {time.time()-t:.1f}s'); v = list(map(float, sys.argv[3:7])); im = pencere162(T, *v, kat=float(sys.argv[7])); cv2.imwrite(sys.argv[8], (im*255+.5).astype(np.uint8), [1, 92]); print(im.shape, f'{time.time()-t:.1f}s')
    elif k == 'boya' and ad == '162v': parcali('162v', tuval162, pencere162, 1069, 1405)
    elif k == 'bitir':
        A = np.load(f'{IS}/{ad}_boya.npy', mmap_mode='r'); boya.piramit(ad, np.array(A)); print('piramit', ad, f'{time.time()-t:.0f}s')
