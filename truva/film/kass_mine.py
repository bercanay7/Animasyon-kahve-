"""164v boyacısı: 162v'nin Limoges boyacısının (y_mine.py, 23 Aralık 20:49 hali) kopyası, 164v için uyarlanmış.
Ek: akan saç teli, çelenk yaprağı, "ton" çarpanı, 164v yüzleri (kass_yuz.py), kesik için tek figür boyama (E ve L dışarıdan verilir).
  python kass_mine.py dene X0 Y0 X1 Y1 KAT CIKTI.jpg | dilim I N | piramit N | zdilim I N | zpiramit N"""
import sys, os, json, time, numpy as np, cv2
import boya
from motor import VERI
cv2.setNumThreads(1); f32 = np.float32; TAHTA = f'{VERI}/tahta'; IS = f'{VERI}/b164'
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
    a = GUR[k]; x = ((x0+np.arange(w, dtype=f32)/kat)/olcek*1.6) % 256; y = ((y0+np.arange(h, dtype=f32)/kat)/olcek*1.6) % 256
    return cv2.remap(a, np.repeat(x[None], h, 0), np.repeat(y[:, None], w, 1), cv2.INTER_LINEAR)
def alan(L4):
    """çizgiyi uzaklık alanına çevirir: D (en yakın çizgi omurgasına uzaklık), W (o çizginin yarı kalınlığı); birim: 1x"""
    from skimage.morphology import skeletonize
    m = L4 < 120; dt = cv2.distanceTransform(m.astype(np.uint8), cv2.DIST_L2, 5); sk = skeletonize(m); d, lab = cv2.distanceTransformWithLabels((~sk).astype(np.uint8), cv2.DIST_L2, 5, labelType=cv2.DIST_LABEL_PIXEL); w = np.zeros(lab.max()+1, f32); w[lab[sk]] = dt[sk]; W = w[lab]
    return cv2.GaussianBlur(d, (0, 0), .8)/4, cv2.GaussianBlur(W, (0, 0), 2.)/4
class Tuval:
    def __init__(s, ad, L4=None, E=None, B=None, onbellek=None, tohum=1, zemin='yesil', orj=(0, 0), sakla=True):
        s.ad, s.tohum, s.zemin = ad, tohum, zemin; s.ox, s.oy = orj; s.sakla = sakla; s.B = B if B is not None else boya.bolge(ad); s.L = L4 if L4 is not None else boya.cizgi4(ad); s.H, s.W = s.L.shape[0]//4, s.L.shape[1]//4
        p = f'{IS}/{onbellek or ad}_alan.npz'; imza = f'{hash((s.L[::9, ::9]).tobytes())}_{hash(json.dumps(s.B, sort_keys=True))}' if False else None
        s.E = E if E is not None else s._etiket(onbellek or ad); s.D, s.Wd = s._alan(onbellek or ad) if sakla else alan(s.L); s._isik()
    def _etiket(s, ad):
        p = f'{IS}/{ad}_E.npz'; im = json.dumps(s.B, sort_keys=True)+str(int(s.L[::7, ::7].astype(np.int64).sum()))
        if os.path.exists(p):
            z = np.load(p, allow_pickle=False)
            if str(z['im']) == im: return z['E'].astype(np.int32)
        E = boya.etiketle(ad, s.B, s.L); np.savez_compressed(p, E=E.astype(np.int16), im=im); return E
    def _alan(s, ad):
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
        s.th = .5*np.arctan2(TB, TA)+np.pi/2; s.vur = None; TA = 0; TB = 0
        for sg_, ag in ((1.7, 1.), (4.5, .30), (12., .06)): A, Bb, C = [cv2.GaussianBlur(v, (0, 0), sg_) for v in (a, b_, c)]; TA = TA+(A-C)*ag; TB = TB+2*Bb*ag
        s.th2 = .5*np.arctan2(TB, TA)+np.pi/2; A, Bb, C = [cv2.GaussianBlur(v, (0, 0), 4.5) for v in (a, b_, c)]; s.TU = cv2.GaussianBlur(np.sqrt((A-C)**2+4*Bb*Bb)/np.maximum(A+C, 1e-3), (0, 0), 2.); s.tar = None
    # ------------------------------------------------ altın vuruşlar
    def vuruslar(s):
        """her kumaş, kaya, yaprak bölgesi için altın dokunuşlar: x, y, yarı boy, yarı en, açı, değer (birim: 1x)"""
        if s.vur is not None: return s.vur
        V = []; h, w = s.E.shape; import scipy.ndimage as nd
        kutu = nd.find_objects(s.E+1); A = {}
        for i, k in enumerate(kutu):
            if k is None: continue
            b = s.B[i-1] if i else dict(sinif=s.zemin, ad='zemin'); sn, alt = b['sinif'], b.get('alt', ''); q = dict(lacivert=(.44, 1., 1.), kahve=(.36, 1.15, 1.), bordo=(.46, .95, 1.), turkuaz=(.52, .9, 1.), koyu=(.55, .7, 1.), zeytin=(.44, 1., 1.), tas=(.38, 1.1, 1.), cati=(.42, 1., 1.), sac=(.34, 1.1, .8), ates=(.62, .9, 1.)).get(sn)
            if sn == 'yesil': q = dict(dag=(.50, .75, 1.1), agac=(.46, .75, .8), kiyi=(.50, .7, 1.), bitki=(.40, .95, .9)).get(alt)
            if sn == 'tas' and alt == 'kaya': q = (.36, 1.1, 1.15)
            r = np.random.default_rng(sum(ord(z)*(j_*7+1) for j_, z in enumerate(b['ad']))+50)
            if q is None or alt in ('yilan', 'kor', 'yaprak') or sn == 'sac': continue
            g0, guc, boy = q; guc *= b.get('altin', 1.); g0 -= (b.get('altin', 1.)-1)*.25; su, sv = 2.75*boy, 1.16*boy; y0, y1, x0, x1 = k[0].start/2, k[0].stop/2, k[1].start/2, k[1].stop/2; m = s.E[k] == i; t2 = s.th[k][m]*2; t0 = .5*np.arctan2(np.sin(t2).mean(), np.cos(t2).mean()); cx, cy = (x0+x1)/2, (y0+y1)/2; rr = np.hypot(x1-x0, y1-y0)/2+3; c, n_ = np.cos(t0), np.sin(t0)
            U, Vv = np.meshgrid(np.arange(-rr, rr, su), np.arange(-rr, rr, sv)); U = U+(np.arange(U.shape[0])[:, None] % 2)*su/2; U = U+r.normal(0, su*.17, U.shape); Vv = Vv+r.normal(0, sv*.17, U.shape); X, Y = cx+U*c-Vv*n_, cy+U*n_+Vv*c; X, Y = X.ravel(), Y.ravel(); xi, yi = np.round(X*2).astype(int), np.round(Y*2).astype(int); o = (xi >= 0) & (yi >= 0) & (xi < w) & (yi < h); X, Y, xi, yi = X[o], Y[o], xi[o], yi[o]; o = s.E[yi, xi] == i; X, Y, xi, yi = X[o], Y[o], xi[o], yi[o]
            g = s.I[yi, xi]*(1+.16*np.clip(gur_nokta(X+s.ox, Y+s.oy, 14., 91), -2, 2))+r.normal(0, .035, len(X)); v = np.clip((g-g0)/(1-g0)*1.55*guc, 0, 1.15); o = v > .06; X, Y, v, xi, yi = X[o], Y[o], v[o], xi[o], yi[o]; th = s.th[yi, xi]; dd = np.angle(np.exp(2j*(th-t0)))/2; th = t0+dd*.85+r.normal(0, .07, len(X)); lu = su*.5*(.34+.92*v)*r.uniform(.85, 1.15, len(X)); lv = sv*.5*(.42+.80*v)*r.uniform(.85, 1.12, len(X)); V.append(np.stack([X, Y, lu, lv, th, v], 1))
        s.vur = np.concatenate(V).astype(f32) if V else np.zeros((0, 6), f32); s.vur[:, 0] += s.ox; s.vur[:, 1] += s.oy; return s.vur
    def tarama_cizgi(s):
        if s.tar is not None: return s.tar
        r = np.random.default_rng(s.tohum+60); I = [i+1 for i, b in enumerate(s.B) if b['sinif'] == 'beyaz' and b.get('alt') != 'basortu']; h, w = s.E.shape; O = []
        if I:
            m = np.isin(s.E, I); ys, xs = np.where(m); g = 1.35; X, Yy = np.meshgrid(np.arange(xs.min()/2, xs.max()/2, g*2.6), np.arange(ys.min()/2, ys.max()/2, g)); X = (X+(np.arange(X.shape[0])[:, None] % 3)*g*.87+r.normal(0, .5, X.shape)).ravel(); Yy = (Yy+r.normal(0, .22, Yy.shape)).ravel(); lut = cv2.GaussianBlur(np.cos(2*s.th), (0, 0), 9), cv2.GaussianBlur(np.sin(2*s.th), (0, 0), 9); th = .5*np.arctan2(lut[1], lut[0])
            for x, y in zip(X, Yy):
                xi, yi = int(x*2), int(y*2)
                if not (0 <= xi < w and 0 <= yi < h) or not m[yi, xi]: continue
                yo = s.Y[yi, xi]; ka = 1-np.clip((s.TU[yi, xi]-.24)/.24, 0, 1)
                if ka < .15 or yo < .22: continue
                for q in range(1 if yo < .52 else 2):
                    P = [(x, y)]; a = th[yi, xi]+(.95 if q else 0); vx, vy = np.cos(a), np.sin(a)
                    for _ in range(int(3+5*r.random()*min(1.4, yo*2))):
                        px, py = P[-1]; px += vx*.9; py += vy*.9; i, j = int(px*2), int(py*2)
                        if not (0 <= i < w and 0 <= j < h) or not m[j, i]: break
                        b = th[j, i]+(.95 if q else 0); c, n = np.cos(b), np.sin(b); sgn = 1 if c*vx+n*vy >= 0 else -1; vx, vy = c*sgn, n*sgn; P.append((px, py))
                    if len(P) > 2: O.append((np.array(P, f32)+np.array((s.ox, s.oy), f32), float(ka*min(1, .35+yo))))
        s.tar = O; return O
    def tarama(s, c):
        kat, x0, y0, h, w = [c[k] for k in ('kat', 'x0', 'y0', 'h', 'w')]; M = np.zeros((h, w), np.uint8)
        for P, a in s.tarama_cizgi():
            if P[0, 0] < x0-9 or P[0, 0] > x0+w/kat+9 or P[0, 1] < y0-9 or P[0, 1] > y0+h/kat+9: continue
            cv2.polylines(M, [np.round((P-(x0, y0))*kat*16).astype(np.int32)], False, int(255*a), max(1, int(round(.17*kat))), cv2.LINE_AA, 4)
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
        O /= np.maximum(T, 1e-3)
        for i in et:
            b = s.B[i-1] if i else {}
            if b.get('ton'): m = np.zeros(s.E.shape, np.uint8); m[e0:e1, f0:f1] = (s.E[e0:e1, f0:f1] == i)*255; m = cv2.GaussianBlur(p(m, 2).astype(f32)/255, (0, 0), .35*kat)[..., None]; O = O*(1-m)+np.clip(O*R(*b['ton']), 0, 1)*m
        O = s.ek_boya(O, c_)
        if toz: O = s.toz(O, c_)
        return np.clip(O, 0, 1)
    def lut(s, q, anahtar, var):      # bölgeye özel değer haritası
        v = [s.B[i-1].get(anahtar, var) if i else var for i in q]; return v[0] if len(set(map(str, v))) == 1 else None
    def altin_renk(s, c):
        g = np.clip(.62+.16*c['n2']+.12*c['n3']+.18*(c['I']-.5), 0, 1); return uc(g, (ALT0, ALT1, ALT2))
    def renk(s, sn, alt, c, q):
        I, Y, L, n1, n2, n3, D, Wd, IC = [c[k] for k in ('I', 'Y', 'L', 'n1', 'n2', 'n3', 'D', 'Wd', 'IC')]; kon, yak = c['kon'], c['yakin']; cam = (1+.055*n1+.045*n2+.03*n3)[..., None]
        if sn in ('beyaz', 'ten'):
            ten = sn == 'ten'; TU = c['TU']; duz = sg(TU, .22, .50) if alt != 'basortu' else 1.; g = np.clip(Y*(1.0 if ten else 1.12)-.04, 0, 1)*.74+np.exp(-IC/(1.5 if ten else 5.5))*(.34 if ten else .34)*np.clip(1.15-1.5*I, .15, 1); g = np.clip(g+.05*n1+.03*n2, 0, 1); T = lerp(R(.885, .868, .880), R(.47, .425, .45), g[..., None]); T = T*(1+.012*n3[..., None])
            if ten: y = np.clip(.20+.45*n2, 0, 1)*np.clip(1-g*1.5, 0, 1); T = T*lerp(R(1, 1, 1), R(.90, .905, .995), y[..., None]*.75)
            if ten: return lerp(T, SIYAH*1.05, (L(.46, .06)*(.34+.60*sg(Wd, .30, .56)))[..., None])
            if alt != 'basortu':      # baskının siyah kütleleri: at üstünde sık tarama (dolu siyah değil)
                NY, NX = s.serit_gur(c['x0'], c['y0'], c['h'], c['w'], c['kat']); th = .5*np.arctan2(s.al(s._s2t(), c['x0'], c['y0'], c['h'], c['w'], c['kat'], 2), s.al(s._c2t(), c['x0'], c['y0'], c['h'], c['w'], c['kat'], 2)); u = np.sin(th)**2; tl = NX*u+NY*(1-u); kal = sg(Wd, 1.15, 2.1)*np.clip((Wd*.90-D)*c['kat']+.5, 0, 1)*(1. if alt != 'kanat' else 0.); T = lerp(T, lerp(R(.20, .172, .19), R(.60, .55, .58), np.clip(.44+.52*tl+.10*n3, 0, 1)[..., None]), (kal*.90)[..., None])
            if alt != 'basortu': T = lerp(T, SIYAH*1.25, (s.tarama(c)*.62)[..., None])
            li = L(.24, .105); agir = 1-.86*sg(Wd, 1.0, 1.8)*sg(IC, 1.2, 3.4) if alt not in ('basortu', 'kanat') else 1.      # kalın kütlenin omurgası çatlak gibi çizilmez
            return lerp(T, SIYAH*1.05, (li*agir*lerp(.62, .95, np.maximum(kon, 0))*np.maximum(lerp(.12, 1., duz), kon*.55*np.exp(-IC/3.)))[..., None])
        if sn == 'deniz':
            g = np.clip(.30+.20*n1+.11*n2+.32*(Y-.32), 0, 1); T = lerp(R(.735, .680, .690), R(.455, .400, .420), g[..., None])*(1+.015*n3[..., None]); return lerp(T, SIYAH, (L(.40, .10)*.93)[..., None])
        if sn == 'serit':
            T = lerp(R(.90, .895, .905), R(.60, .585, .61), np.clip(np.exp(-IC/1.6)*.5+.10*n2+.05, 0, 1)[..., None]); return lerp(T, SIYAH, L(.72, .05)[..., None])
        if sn == 'gok': return s.gok(c)
        if sn == 'kara': return (SIYAH*.8+R(.02, .012, .02)*np.clip(n1+1, 0, 2)[..., None])*cam
        if sn == 'altin':
            T = uc(np.clip(.30+.62*I+.10*n2, 0, 1), (ALT0*.75, ALT1, ALT2*1.04)); return lerp(T*(1-.35*yak[..., None]), SIYAH, (L(.55, .05)*.95)[..., None])
        if sn == 'tugla': return s.duvar(c, alt)
        if sn == 'yesil' and alt in ('', 'dag', 'kiyi'): return s.toprak(c, alt)
        if alt == 'yaprak':      # çelenk: her yaprak koyu yeşil cam, ışıklı kenarında altın
            t = np.clip(.30+.55*I+.25*sg(D, .7, 1.6)-.20*Y+.10*n2, 0, 1); T = uc(t, (R(.055, .085, .05), R(.105, .270, .135), R(.18, .46, .27)))*cam; G = s.altin_renk(c); kn = np.exp(-((D-Wd*.6-.50)/.26)**2)*s.yan(c)*sg(n2+.4*n3, -1.2, .4); T = lerp(T, G*1.05, (kn*.85)[..., None]); T = lerp(T, G, (np.exp(-((D-1.9)/.5)**2)*sg(n3+n2, .3, 1.4)*.5)[..., None]); return lerp(T, SIYAH, (L(.52, .06)*.96)[..., None])
        C = KUMAS[sn]; A = c['AL']; G = s.altin_renk(c)
        t = np.clip(.18+.80*I-.22*Y+.08*n1+.05*n2, 0, 1)
        if alt == 'yilan': return s.yilan_taban(c)
        if alt == 'aksac':      # ak saç ve sakal: gri zemin, beyaz ve altın tel
            T = lerp(R(.42, .40, .42), R(.84, .84, .86), np.clip(.25+1.1*I, 0, 1)[..., None]); T = lerp(T, G*1.08, (np.clip(A*1.1, 0, 1)*sg(n2+.6*n3, .1, 1.1)*.85)[..., None]); return lerp(T, SIYAH*1.1, (L(.50, .06)*.88)[..., None])
        if alt == 'basortu': T = lerp(R(.60, .56, .58), R(.88, .87, .885), np.clip(.2+1.2*I, 0, 1)[..., None]); T = lerp(T, G, (np.clip(np.exp(-np.abs(D-Wd-.55)/.22), 0, 1)*sg(n2, -.6, .4)*.8)[..., None]); return lerp(T, SIYAH, (L(.42, .08)*.9)[..., None])
        if sn == 'ates':
            if alt == 'kor': T = uc(np.clip(.25+.4*I+.22*n2, 0, 1), (R(.05, .04, .10), R(.05, .08, .42), R(.06, .28, .80)))
            else: T = uc(np.clip(.22+.85*I+.10*n1+.08*n2, 0, 1), C); T = lerp(T, R(.42, .80, .97), (sg(I, .62, .95)*.75)[..., None])
            T = T*cam; T = lerp(T, ALT2*1.05, (A*.75)[..., None]); return lerp(T, R(.04, .035, .14), (L(.55, .05)*.92)[..., None])
        if sn == 'sac':      # saç: kahve üstünde tek tek çekilmiş altın teller
            M = s.tel_maske(c); T = uc(np.clip(.06+.44*I-.12*Y, 0, 1), (R(.042, .062, .100), R(.085, .160, .260), R(.140, .285, .420)))*cam; k_ = np.clip(M[..., 0], 0, 1); T = lerp(T, uc(k_, (R(.050, .080, .130), R(.165, .335, .480), R(.40, .640, .780))), (M[..., 1]*.96)[..., None]); return lerp(T, SIYAH*1.02, (L(.46, .04)*np.clip(.50+.55*kon, 0, 1)*.95)[..., None])
        T = uc(t, C)*cam; T = T*(1-.38*yak*np.clip(.4+kon, 0, 1))[..., None]
        if sn == 'lacivert': T = lerp(T, R(.80, .16, .03), (sg(n2*.6+n3*.6+n1*.4, 1.25, 2.0)*.55*np.clip(1-Y*1.6, 0, 1))[..., None])
        if sn == 'cati': A = np.maximum(A, L(.45, .06)*.0)
        T = lerp(T, G, (A*(.93 if sn != 'turkuaz' else .85)*np.clip(1-.25*np.clip(n1-.6, 0, 1), 0, 1))[..., None])
        ince = (1-kon); li = np.clip(L(.60, .04)*kon*.96+L(.46, .05)*ince*(.62 if sn not in ('yesil', 'sac') else .80), 0, 1); X = lerp(T, SIYAH, li[..., None])
        return X
    def duvar(s, c, alt):
        I, Y, L, n1, n2, n3, D, Wd, kon = [c[k] for k in ('I', 'Y', 'L', 'n1', 'n2', 'n3', 'D', 'Wd', 'kon')]; N = c['N']; kat, x0, y0, h, w = [c[k] for k in ('kat', 'x0', 'y0', 'h', 'w')]; cam = (1+.07*n1+.06*n2+.05*n3)[..., None]; g = np.clip(.47+.15*n1-.95*np.clip(Y-.10, 0, 1)+.10*n2, 0, 1); T = uc(g, (R(.115, .090, .120), R(.165, .135, .235), R(.195, .178, .330)))*cam
        T = lerp(T, R(.16, .19, .42), (sg(n3*.55+n2*.45, .9, 2.)*.35*(1-Y))[..., None]); G = s.altin_renk(c); acik = np.clip(1-sg(Y, .33, .62), 0, 1); tire = .30+.70*sg(N(2.6, 41)+.35*N(9, 42), -.9, .1); ince = (1-kon)
        # boş yüzlerde ince altın tuğla sırası (gerçek surdaki gibi kırık, kesik)
        yy = y0+np.arange(h, dtype=f32)[:, None]/kat+1.1*N(60, 45); xx = x0+np.arange(w, dtype=f32)[None]/kat; bo, en = 8.6, 17.; sira = np.floor(yy/bo); fy = np.abs(yy/bo-np.round(yy/bo))*bo; xo = xx+(sira % 2)*en/2+3.1*np.sin(sira*2.7); fx = np.abs(xo/en-np.round(xo/en))*en; kes_ = sg(N(7, 46)+.6*N(3, 47), -.35, .5); dik = np.clip(1-np.abs(yy/bo-sira-.5)*2.6, 0, 1) > .15
        tu = np.maximum(np.clip((.22-fy)*kat+.5, 0, 1)*kes_, np.clip((.26-fx)*kat+.5, 0, 1)*dik*sg(N(9, 48), -.5, .3)); T = lerp(T, G*.95, (tu*sg(D, 1.5, 3.2)*(1-sg(Y, .16, .36))*.62)[..., None])
        T = T*(1-.45*np.exp(-np.clip(D-Wd*.5, 0, None)/.8)*kon)[..., None]; T = lerp(T, SIYAH, (L(.56, .03)*kon*.97)[..., None])      # kalın kontur siyah
        q = cv2.GaussianBlur(D, (0, 0), .6*kat); gx, gy = cv2.Sobel(q, cv2.CV_32F, 1, 0, ksize=3), cv2.Sobel(q, cv2.CV_32F, 0, 1, ksize=3); nn = np.sqrt(gx*gx+gy*gy)+1e-5; yan = sg((gx*.80+gy*.60)/nn, .10, .70); u = np.clip(np.abs(gx)/nn, 0, 1); u = u*u; cx, cy = xx/.42*1.6 % 256, yy/.42*1.6 % 256; NY, NX = s.serit_gur(x0, y0, h, w, kat); tel = NY*u+NX*(1-u)      # kenara dik ince tarama
        e = D-Wd*.62; gen = 2.7+1.1*N(26, 49); band = sg(e, .12, .34)*(1-sg(e, gen*.55, gen+.5))*kon*yan*sg(N(13, 43), -1.35, -.35)*(1-sg(Y, .42, .68)); T = lerp(T, G*1.06, (band*np.clip(.92+.40*tel-.62*sg(e, .5, np.maximum(gen, .8)+.3), 0, 1)*.96)[..., None])      # ışık alan kenarda dolu altın şerit
        T = lerp(T, SIYAH*1.05, (L(.52, .04)*ince*(1-acik)*.80)[..., None]); return lerp(T, G, (L(.50, .10)*ince*acik*tire*.92)[..., None])
    def serit_gur(s, x0, y0, h, w, kat):
        """yatay ve dikey uzayan ince çizgi gürültüsü (altın şeridin içindeki tarama)"""
        k = 'serit'
        if k not in GUR: r = np.random.default_rng(31); a = cv2.GaussianBlur(np.tile(r.normal(size=(512, 512)).astype(f32), (3, 3)), (0, 0), sigmaX=9, sigmaY=1.1)[512:1024, 512:1024]; a = (a-a.mean())/a.std(); GUR[k] = np.pad(a, ((0, 1), (0, 1)), 'wrap')
        a = GUR[k]; f = 3.4; x = (x0+np.arange(w, dtype=f32)/kat)*f; y = (y0+np.arange(h, dtype=f32)/kat)*f; X, Yy = np.repeat((x % 512)[None], h, 0), np.repeat((y % 512)[:, None], w, 1); return cv2.remap(a, X, Yy, cv2.INTER_LINEAR), cv2.remap(a, Yy, X, cv2.INTER_LINEAR)
    def yan(s, c):
        """konturun sağ-alt yanı 1 (ışık soldan gelir, biçimin sol kenarı parlar)"""
        q = cv2.GaussianBlur(c['D'], (0, 0), .45*c['kat']); gx, gy = cv2.Sobel(q, cv2.CV_32F, 1, 0, ksize=3), cv2.Sobel(q, cv2.CV_32F, 0, 1, ksize=3); n = np.sqrt(gx*gx+gy*gy)+1e-5; return sg((gx*.80+gy*.60)/n, .05, .65)
    def toprak(s, c, alt):
        I, Y, L, n1, n2, n3, D, Wd, kon = [c[k] for k in ('I', 'Y', 'L', 'n1', 'n2', 'n3', 'D', 'Wd', 'kon')]; N = c['N']; cam = (1+.045*n1+.05*n2+.045*n3)[..., None]; g = np.clip(.50+.10*n1-.80*np.clip(Y-.14, 0, 1)+.08*n2, 0, 1); T = uc(g, (R(.078, .088, .074), R(.112, .148, .112), R(.142, .212, .152)) if alt != 'dag' else (R(.095, .10, .08), R(.145, .175, .125), R(.20, .27, .185)))*cam; G = s.altin_renk(c); ince = 1-kon
        T = T*(1-.36*np.exp(-np.clip(D-Wd*.5, 0, None)/1.1)*kon)[..., None]; T = lerp(T, SIYAH*.92, (L(.66, .05)*kon*.95)[..., None]); rim = np.exp(-((D-Wd*.70-.55)/.34)**2)*kon*s.yan(c)*sg(N(10, 51), -1.0, .3); T = lerp(T, G, (rim*(.80 if alt else .62))[..., None])
        ser = sg(N(17, 52)+.5*N(5, 53), -1.5, .5); T = lerp(T, SIYAH, (L(.50, .06)*ince*(1-ser)*.6)[..., None]); T = lerp(T, G*.98, (L(.56, .09)*ince*ser*(.84 if alt else .78)*np.clip(1.30-Y*1.15, .25, 1))[..., None])
        if alt: T = lerp(T, G, (c['AL']*.85)[..., None])
        return T
    def _c2t(s):
        if not hasattr(s, '_c2_'): s._c2_, s._s2_ = cv2.GaussianBlur(np.cos(2*s.th).astype(f32), (0, 0), 3.), cv2.GaussianBlur(np.sin(2*s.th).astype(f32), (0, 0), 3.)
        return s._c2_
    def _s2t(s): s._c2t(); return s._s2_
    def gok(s, c):
        """gerçek levhanın kendi göğü (Cleveland 1974.40, CC0), 164v'nin yüksek göğüne dikişsiz büyütülmüş: lacivertten turkuaza, altın bulutçuklar"""
        kat, x0, y0, h, w = [c[k] for k in ('kat', 'x0', 'y0', 'h', 'w')]
        if not hasattr(s, '_gok'): p = f'{IS}/gok164.npy'; s._gok = np.load(p) if os.path.exists(p) else gok_yap()
        A = s._gok
        if kat < 3: k = max(1, int(4/kat)); A = cv2.blur(A, (k, k))
        T = s.al(A, x0, y0, h, w, kat, 4).astype(f32)/255; return lerp(T, SIYAH, (c['L'](.66, .05)*.95)[..., None])
    def teller(s):
        """saç bölgelerinde yön boyunca yürüyen teller: (N, adım, 2) nokta, uzunluk, parlaklık (hepsi birden, vektörel)"""
        if getattr(s, '_tel', None) is not None: return s._tel
        r = np.random.default_rng(s.tohum+90); I = [i+1 for i, b in enumerate(s.B) if b['sinif'] == 'sac']; h, w = s.E.shape; m = np.isin(s.E, I); ys, xs = np.where(m)
        if not len(ys): s._tel = None; return None
        g = .80; X, Yy = np.meshgrid(np.arange(xs.min()/2, xs.max()/2, g), np.arange(ys.min()/2, ys.max()/2, g)); X = (X+r.uniform(-.5, .5, X.shape)*g).ravel(); Yy = (Yy+r.uniform(-.5, .5, Yy.shape)*g).ravel(); xi, yi = np.clip((X*2).astype(int), 0, w-1), np.clip((Yy*2).astype(int), 0, h-1); o = m[yi, xi]; X, Yy, xi, yi = X[o], Yy[o], xi[o], yi[o]; n = len(X); et = s.E[yi, xi]; c2, s2 = cv2.GaussianBlur(np.cos(2*s.th2), (0, 0), 1.6), cv2.GaussianBlur(np.sin(2*s.th2), (0, 0), 1.6); th = .5*np.arctan2(s2, c2); K_ = 12; ad = .75; P = np.zeros((n, 2*K_+1, 2), f32); P[:, K_] = np.stack([X, Yy], 1); bas, son = np.full(n, K_), np.full(n, K_); L_ = r.integers(5, K_+1, (n, 2))
        for yn in (0, 1):
            px, py = X.copy(), Yy.copy(); t = th[yi, xi]; vx, vy = np.cos(t)*(1 if yn else -1), np.sin(t)*(1 if yn else -1); canli = np.ones(n, bool)
            for j in range(1, K_+1):
                px = px+vx*ad; py = py+vy*ad; a, b_ = np.clip((px*2).astype(int), 0, w-1), np.clip((py*2).astype(int), 0, h-1); canli &= (s.E[b_, a] == et) & (j <= L_[:, yn]); t = th[b_, a]; ux, uy = np.cos(t), np.sin(t); q = np.sign(ux*vx+uy*vy); q[q == 0] = 1; vx, vy = .55*vx+.45*ux*q, .55*vy+.45*uy*q; nn = np.hypot(vx, vy)+1e-6; vx, vy = vx/nn, vy/nn; i = K_+j if yn else K_-j; P[:, i] = np.stack([px, py], 1)
                if yn: son[canli] = i
                else: bas[canli] = i
        v = s.I[yi, xi]; u = r.random(n); par = np.where(u < .42, .02+.30*v*r.random(n), np.where(u < .80, .10+.62*v*r.uniform(.6, 1.1, n), .20+1.05*v*r.uniform(.7, 1.1, n))); P += (s.ox, s.oy); s._tel = P, bas, son, np.clip(par, 0, 1), r.uniform(.20, .46, n), r.permutation(n); return s._tel
    def tel_maske(s, c):
        kat, x0, y0, h, w = [c[k] for k in ('kat', 'x0', 'y0', 'h', 'w')]; D = s.teller(); M = np.zeros((h, w), np.uint8); A = np.zeros((h, w), np.uint8)
        if D is None: return np.zeros((h, w, 2), f32)
        P, bas, son, par, kal, sira = D; X, Yy = P[:, 12, 0], P[:, 12, 1]; o = (X > x0-10) & (X < x0+w/kat+10) & (Yy > y0-10) & (Yy < y0+h/kat+10) & (son-bas >= 3); Q = np.round((P-(x0, y0))*kat*16).astype(np.int32); sira = sira[o[sira]]; W_ = np.maximum(1, np.round(kal*kat)).astype(int)
        for i in sira: q = [Q[i, bas[i]:son[i]+1]]; cv2.polylines(M, q, False, int(par[i]*255), int(W_[i]), cv2.LINE_AA, 4); cv2.polylines(A, q, False, 255, int(W_[i]), cv2.LINE_AA, 4)
        return np.dstack([M, A]).astype(f32)/255
    def yilan_taban(s, c): return uc(np.clip(.3+.6*c['I'], 0, 1), (R(.14, .12, .04), R(.42, .42, .10), R(.62, .66, .24)))
    def ek_boya(s, O, c):
        import kass_yuz, kass_at
        I = [i+1 for i, b in enumerate(s.B) if b['ad'].startswith('at_') and b['sinif'] == 'beyaz']      # atı tek hacim yapan yumuşak gölge
        if I:
            kat, x0, y0, h, w = [c[k] for k in ('kat', 'x0', 'y0', 'h', 'w')]; e0, e1, f0, f1 = max(0, int((y0-s.oy)*2)-2), min(s.E.shape[0], int((y0-s.oy+h/kat)*2)+3), max(0, int((x0-s.ox)*2)-2), min(s.E.shape[1], int((x0-s.ox+w/kat)*2)+3)
            if np.isin(s.E[e0:e1, f0:f1], I).any():
                m = np.zeros(s.E.shape, np.uint8); m[e0:e1, f0:f1] = np.isin(s.E[e0:e1, f0:f1], I)*255; m = np.clip(cv2.GaussianBlur(s.al(m, x0, y0, h, w, kat, 2).astype(f32)/255, (0, 0), .30*kat), 0, 1); q = min(1., 2./kat); pw = 48; hh, ww = max(2, int(round((h/kat+2*pw)*kat*q))), max(2, int(round((w/kat+2*pw)*kat*q))); G = np.zeros((hh, ww), f32)      # pencere dışına taşan pay: dilim sınırında iz kalmasın
                for P, en, bul, a in kass_at.GOLGE: t = np.zeros((hh, ww), np.uint8); X = kass_yuz.serit_poligon([((x-x0+pw)*kat*q, (y-y0+pw)*kat*q) for x, y in P], en*kat*q, (.3, .3)); cv2.fillPoly(t, [np.round(X*16).astype(np.int32)], 255, cv2.LINE_AA, 4); G = 1-(1-G)*(1-cv2.GaussianBlur(t.astype(f32)/255, (0, 0), bul*kat*q)*a)
                G = cv2.warpAffine(G, np.array([[1/q, 0, -pw*kat], [0, 1/q, -pw*kat]], f32), (w, h), flags=cv2.INTER_LINEAR)*m; O = O*(1-G[..., None]*R(.93, 1.04, 1.0))
        k_ = getattr(s, 'katman', 'hepsi'); return kass_yuz.at_boya(kass_yuz.boya(O, s, c, kat=k_), s, c, kat=k_)
    def toz(s, O, c):
        """camın içindeki ak tozlar, kıl çizikler, hafif parıltı"""
        kat, x0, y0, h, w = [c[k] for k in ('kat', 'x0', 'y0', 'h', 'w')]; r = np.random.default_rng(int(s.tohum+77)); P = getattr(s, '_toz', None)
        if P is None: n = int(1055*1416/120); P = s._toz = np.stack([r.uniform(0, 1055, n), r.uniform(0, 1416, n), np.exp(r.normal(-1.55, .42, n)), r.uniform(.25, 1, n), r.uniform(0, 1, n)], 1); m = int(1055*1416/5200); s._cizik = np.stack([r.uniform(0, 1055, m), r.uniform(0, 1416, m), r.uniform(0, 6.28, m), r.uniform(2, 8, m), r.uniform(-.25, .25, m), r.uniform(.25, .8, m)], 1)
        M = np.zeros((h, w), np.uint8); q = P[(P[:, 0] > x0-1) & (P[:, 0] < x0+w/kat+1) & (P[:, 1] > y0-1) & (P[:, 1] < y0+h/kat+1)]
        for a, b, e, g, _ in q: cv2.circle(M, (int((a-x0)*kat*16), int((b-y0)*kat*16)), int(max(.42, e*kat)*16), int(255*g), -1, cv2.LINE_AA, 4)
        for a, b, t, l, k, g in s._cizik:
            if x0-9 < a < x0+w/kat+9 and y0-9 < b < y0+h/kat+9: v = np.linspace(0, l, 9); th = t+k*v; cv2.polylines(M, [np.round(np.stack([(a-x0+v*np.cos(th))*kat, (b-y0+v*np.sin(th))*kat], 1)*16).astype(np.int32)], False, int(150*g), max(1, int(.16*kat)), cv2.LINE_AA, 4)
        return lerp(O, R(.74, .76, .79), (M.astype(f32)/255*.72)[..., None])
def gur_nokta(X, Y, olcek, tohum):
    k = (olcek, tohum)
    if k not in GUR: GUR[k] = np.pad(karo_gurultu(256, 1.6, tohum), ((0, 1), (0, 1)), 'wrap')
    a = GUR[k]; return a[(np.asarray(Y)/olcek*1.6 % 256).astype(int), (np.asarray(X)/olcek*1.6 % 256).astype(int)]
def gok_yap(W=1055, H=270):
    """gerçek göğün ayrıntısı (yerel renk farkı) rastgele parçalarla dizilir, dikey renk geçişi ayrı kurulur"""
    from motor import levha
    k, ox, oy, A, _ = [q for q in levha('levha').d if q[0] == 2][0]; X0, X1, Y0, Y1 = 850, 1935, 726, 1052; P = np.ascontiguousarray(A[int((Y0-oy)*k):int((Y1-oy)*k), int((X0-ox)*k):int((X1-ox)*k)]); r = k*2.75/4; P = cv2.resize(P, (int(P.shape[1]/r), int(P.shape[0]/r)), interpolation=cv2.INTER_AREA).astype(f32)/255; hh, ww = P.shape[:2]      # 4 px/birim
    altin = np.clip((P[..., 2]-P[..., 0]*.55-.18)/.15, 0, 1); taban = np.zeros((hh, 1, 3), f32)
    for y in range(hh): q = P[y][altin[y] < .1]; taban[y, 0] = np.median(q, 0) if len(q) > 30 else taban[y-1, 0]
    taban = cv2.GaussianBlur(np.repeat(taban, 3, 1), (0, 0), 26, borderType=cv2.BORDER_REPLICATE)[:, 1:2]; al_ = cv2.GaussianBlur(np.clip((altin-.25)/.5, 0, 1), (0, 0), .8)[..., None]; dz = P-taban; dz = np.where(dz < 0, dz*.45, dz); dz[..., 2] = np.minimum(dz[..., 2], np.maximum(dz[..., 0], 0)*.9+.05); F = np.dstack([dz*(1-al_), P*al_, al_]); g, d = np.zeros((H*4, W*4, 7), f32), np.full((H*4, W*4, 1), 1e-4, f32); rn = np.random.default_rng(12); pay = 22*4; pw, ph = int(ww*.80), int(hh*.86)
    for y in range(-30, H*4, ph-pay):
        for x in range(-int(rn.integers(40, 400)), W*4, pw-pay):
            sx, sy = int(rn.integers(0, ww-pw)), int(rn.integers(0, hh-ph)); q = F[sy:sy+ph, sx:sx+pw]; q = q[:, ::-1] if rn.random() < .5 else q; wy = np.clip(np.minimum(np.arange(ph), np.arange(ph)[::-1])/pay, 0, 1)[:, None]; wx = np.clip(np.minimum(np.arange(pw), np.arange(pw)[::-1])/pay, 0, 1)[None]; m = (np.minimum(wy, wx)**2)[..., None].astype(f32)+1e-4; a0, b0, a1, b1 = max(0, y), max(0, x), min(H*4, y+ph), min(W*4, x+pw)
            if a1 <= a0 or b1 <= b0: continue
            sl = (slice(a0-y, a1-y), slice(b0-x, b1-x)); g[a0:a1, b0:b1] += q[sl]*m[sl]; d[a0:a1, b0:b1] += m[sl]
    u = np.clip(np.arange(H*4)/(238*4), 0, 1)**1.05*(hh-1); g = g/d; o = (taban[u.astype(int)]+g[..., :3])*(1-g[..., 6:])+g[..., 3:6]; o = (np.clip(o, 0, 1)*255+.5).astype(np.uint8); np.save(f'{IS}/gok164.npy', o); return o
def tuval(z=False):
    import kass_boya as K
    if z: return Tuval('164v_z', L4=cv2.imread(f'{IS}/cizgi4_z.png', 0), E=np.load(f'{IS}/etiket_z.npy').astype(np.int32), B=json.load(open(f'{IS}/bolge_z.json')))
    return Tuval('164v', L4=K.cizgi(), E=K.etiket().astype(np.int32), B=K.bolgeler())
if __name__ == '__main__':
    k = sys.argv[1]; t = time.time()
    if k == 'dene': T = tuval(); print(f'kuruldu {time.time()-t:.1f}s'); v = list(map(float, sys.argv[2:7])); im = T.pencere(*v[:4], kat=v[4]); cv2.imwrite(sys.argv[7], (im*255+.5).astype(np.uint8), [1, 92]); print(sys.argv[7], im.shape, f'{time.time()-t:.1f}s')
    if k in ('dilim', 'zdilim'):      # dilim N i j ... : 4x yatay dilimler
        z = k[0] == 'z'; T = tuval(z); n = int(sys.argv[2])
        for i in map(int, sys.argv[3:]): a, b = int(1416*i/n), int(1416*(i+1)/n); p_ = max(0, a-6); q_ = min(1416, b+6); im = T.pencere(0, p_, 1055, q_, kat=4)[(a-p_)*4:(b-p_)*4]; np.save(f"{IS}/dil{'_z' if z else ''}_{i}.npy", (im*255+.5).astype(np.uint8)); print(k, i, im.shape, f'{time.time()-t:.1f}s', flush=True)
    if k in ('piramit', 'zpiramit'):
        z = k[0] == 'z'; n = int(sys.argv[2]); O = np.vstack([np.load(f"{IS}/dil{'_z' if z else ''}_{i}.npy") for i in range(n)]); ad = '164v_z' if z else '164v'; cv2.imwrite(f'{TAHTA}/{ad}_mine.png', O, [cv2.IMWRITE_PNG_COMPRESSION, 1]); np.save(f'{TAHTA}/{ad}_etiket.npy', np.load(f"{IS}/{'etiket_z' if z else 'etiket2'}.npy")); boya.piramit(ad, O)
    if k == 'zcok':
        T = tuval(True)
        for q in sys.argv[2:]: v = q.split(','); im = T.pencere(*map(float, v[:4]), kat=float(v[4])); cv2.imwrite(f'{IS}/{v[5]}.jpg', (im*255+.5).astype(np.uint8), [1, 92]); print(v[5], im.shape, f'{time.time()-t:.1f}s', flush=True)
    if k == 'cok':      # cok "x0,y0,x1,y1,kat,cikti" ...
        T = tuval()
        for q in sys.argv[2:]: v = q.split(','); im = T.pencere(*map(float, v[:4]), kat=float(v[4])); cv2.imwrite(f'{IS}/{v[5]}.jpg', (im*255+.5).astype(np.uint8), [1, 92]); print(v[5], im.shape, f'{time.time()-t:.1f}s', flush=True)
