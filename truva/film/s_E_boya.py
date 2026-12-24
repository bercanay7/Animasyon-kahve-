"""E sahnesinin boyanan parçaları (portre_boya.Ressam ile, bağlı ellerle aynı elden): python s_E_boya.py alt|el|kep|hepsi
  sE_alt_0..5     genç adamın alt gövdesi: dizde kısa gömlek, çıplak bacaklar, tam ayak. 0 ayakta (yürür), 5 topuklarının üstüne çökmüş; aradakiler düşüş. Mil (1262,2690), yer y=2690
  sE_camur_0..5   aynı pozun çamuru: tene sıvanmış, yarı saydam
  sE_coban_el     ipi tutan çobanın yumruğu ve turuncu yeni (8x). Mil (0,0) kavrama noktası, kol sağa
  sE_ust          pelerin + yenler + bağlı eller (4x), l_sinon_eller değişince ust_taze() yeniler. Mil bel (1262,2322)
  sE_kep          havaya fırlayan küçük kep. Mil ortası
POZ[i] = gövdenin (üst parçanın) o pozdaki kayması ve dönmesi: s_E.py okur."""
import sys, time, math, json, numpy as np, cv2
from portre_boya import *
R3 = lambda *q: np.array(q, f32)
class Bos(Ressam):
    """kaynaksız boş boya yüzeyi (kutu: birim)"""
    def __init__(s, x0, y0, x1, y1, k=8): s.k = k; s.T = T = Tuval(x0, y0, x1, y1, k); s.h, s.w = T.h, T.w; yy, xx = np.mgrid[0:s.h, 0:s.w].astype(f32); s.X, s.Y = xx/k+x0, yy/k+y0; s.kn = gurultu(s.h, s.w, 72*k/8, 77); s.cn = gurultu(s.h, s.w, 1.6, 5)*.55+gurultu(s.h, s.w, 4, 6)*.45; s.A = np.zeros((s.h, s.w), f32); s.SM = np.zeros((s.h, s.w), f32)
# ---------- iskelet: kalça -> diz -> bilek -> ayak. "ön" yan: yön d için n=(-dy,dx) (ayakta sola, yani baktığı yana)
UYL = (190., (0, .3, .6, .85, 1), (44, 46, 41, 36, 33), (44, 43, 37, 32, 29)); BAL = (148., (0, .14, .34, .6, .85, 1), (31, 28, 24.5, 20.5, 17.5, 17), (29, 33, 34, 26, 17.5, 16.5))
AY0 = [(-10, 17), (8, 24), (24, 42), (36, 60), (46, 74), (54, 82), (60, 80), (58, 60), (50, 34), (44, 8), (40, -16), (32, -25), (18, -23), (4, -18), (-10, -16.5)]      # yere basan ayak: (baldır yönünde, öne doğru)
AY1 = [(-12, 17), (10, 20), (40, 23), (72, 25), (106, 27), (124, 21), (124, 8), (104, -3), (74, -7), (50, -13), (38, -25), (22, -32), (6, -27), (-4, -20), (-12, -16)]      # dizüstünde arkaya uzanan ayak: tabanı yukarı
def aci(g): g = math.radians(g); return np.array((math.sin(g), math.cos(g)))      # 0 aşağı, + sağa
def boru(A, d, uz, S, f, b, n=26, bas=.0, son=.0):
    """A'dan d yönünde uzayan etli parça: ön ve arka kalınlığı ayrı; bas/son: uçların yuvarlanması"""
    u = np.linspace(-bas, 1+son, n); c = A+np.outer(np.clip(u, 0, 1)*uz, d); N = np.array((-d[1], d[0])); q = lambda K: np.interp(np.clip(u, 0, 1), S, K); F_, B_ = q(f), q(b); r = np.ones(n)
    if bas: r = r*np.sqrt(np.clip(1-(np.clip(-u, 0, None)/bas)**2, 0, 1)); c = c+np.outer(np.clip(u, None, 0)*uz, d)
    if son: r = r*np.sqrt(np.clip(1-(np.clip(u-1, 0, None)/son)**2, 0, 1)); c = c+np.outer(np.clip(u-1, 0, None)*uz, d)
    return np.vstack([c+N*(F_*r)[:, None], (c-N*(B_*r)[:, None])[::-1]])
class Bacak:
    def __init__(s, H, uy, ba, ay, mo, uzu=1., uzb=1.): s.H = np.array(H, float); s.du, s.db = aci(uy), aci(ba); s.lu, s.lb = UYL[0]*uzu, BAL[0]*uzb; s.D = s.H+s.du*s.lu; s.B = s.D+s.db*s.lb; s.ay, s.mo, s.k0 = math.radians(ay), mo, .34
    def kay(s, dx, dy): v = np.array((dx, dy)); s.H, s.D, s.B = s.H+v, s.D+v, s.B+v; return s
    def yer(s, u, v, par='b'):                             # baldır ya da uyluk eksenindeki nokta: u boyunca 0..1, v öne doğru birim
        A, d, L = (s.D, s.db, s.lb) if par == 'b' else (s.H, s.du, s.lu); return A+d*u*L+np.array((-d[1], d[0]))*v
    def ayak(s):
        P = np.array(AY0, float)*(1-s.mo)+np.array(AY1, float)*s.mo; c, n = math.cos(s.ay), math.sin(s.ay); P = np.column_stack([P[:, 0]*c-P[:, 1]*n, P[:, 0]*n+P[:, 1]*c]); d = s.db; N = np.array((-d[1], d[0])); return s.B+np.outer(P[:, 0], d)+np.outer(P[:, 1], N)
    def alt(s): return max(float(s.ayak()[:, 1].max()), float(boru(s.D, s.db, s.lb, *BAL[1:])[:, 1].max()), s.D[1]+31)
    def cokgen(s): k = s.k0; S_ = np.array(UYL[1]); return boru(s.H+s.du*s.lu*k, s.du, s.lu*(1-k), np.clip((S_-k)/(1-k), 0, 1), UYL[2], UYL[3], bas=.10, son=.22), boru(s.D, s.db, s.lb, *BAL[1:], bas=.17, son=.05), s.ayak()
def pozlar(u):
    """u 0 ayakta .. 1 çökmüş -> (yakın bacak, uzak bacak, gövde kayması (tx,ty), dönme)"""
    L = lambda a, b, p=1.: a+(b-a)*u**p; rt = L(0, -.055); y = Bacak((1275, 2296), L(-5, -57), L(36, 88, .8), L(-20, 0), yum(u, .35, 1.), L(.92, 1.)); z = Bacak((1186, 2296), L(-13, -50), L(3, 87, .8), L(0, 0), yum(u, .35, 1.), L(.92, .80), L(.92, .90)); tx = L(0, 50); ty = 2690-max(y.alt(), z.alt()+L(16, 10)); y.kay(tx, ty); z.kay(tx, ty); y.k0, z.k0 = .84-.27*u-.24, .80-.24*u-.16; return y, z, (tx, ty), rt
N_ = 6
def gov(P, tx, ty, rt): P = np.asarray(P, float); c, s = math.cos(rt), math.sin(rt); v = P-(1262, 2322); return np.column_stack([v[:, 0]*c-v[:, 1]*s, v[:, 0]*s+v[:, 1]*c])+(1262+tx, 2322+ty)      # üst gövdenin noktası o pozda
POZ = [(float(q[2][0]), float(q[2][1]), float(q[3])) for q in (pozlar(i/(N_-1)) for i in range(N_))]
# ---------- ten
def ten_(P, m, G, t=3, pembe=()):
    d = cv2.distanceTransform((m > .5).astype(np.uint8), cv2.DIST_L2, 5)/P.k; kn = np.exp(-d/2.4); y = np.clip(G*.95+kn*.30+.05*gurultu(P.h, P.w, 7.5*P.k, t), 0, 1); u = np.array([0, .30, .62, 1.]); C = np.dstack([np.interp(y, u, c).astype(f32) for c in ((.885, .765, .585, .355), (.868, .738, .540, .306), (.880, .748, .560, .330))])
    for x, y_, r, g in pembe: C = C*(1-(np.exp(-((P.X-x)**2+(P.Y-y_)**2)/(r*r))*g)[..., None]*(1-R3(.80, .80, .99)))
    P.T.sur(m, C)
def yan(P, A, d, L, f, b):                                 # parçanın enine konumu -1 (arka) .. 1 (ön), boyuna 0..1
    X, Y = P.X-A[0], P.Y-A[1]; u = (X*d[0]+Y*d[1])/L; v = X*-d[1]+Y*d[0]; return np.clip(np.where(v > 0, v/f, v/b), -1.3, 1.3), u
def bacak_boya(P, B, koyu=0., t=0):
    T = P.T; U_, B_, A_ = B.cokgen(); mu, mb, ma = T.maske(U_, duz=True), T.maske(B_, duz=True), T.maske(A_); m = np.maximum.reduce([mu, mb, ma]); m = yum(bula(m, 2.2*P.k), .34, .66)*(m > 0)*1.; m = np.maximum(m, np.maximum.reduce([mu, mb, ma])); isik = np.array((-.62, -.78))      # ışık sol üstten
    def golge(A, d, L, f, b, yumr=0.): v, u = yan(P, A, d, L, f, b); N = np.array((-d[1], d[0])); il = float(N @ isik); return np.clip(.40-.46*v*np.sign(il)*abs(il)**.5-.10*(1-np.abs(v)), 0, 1)+yumr*np.exp(-((u-.34)/.16)**2)*np.exp(-((v+.55)/.35)**2), u
    gu, uu_ = golge(B.H, B.du, B.lu, 40, 38); gb, ub = golge(B.D, B.db, B.lb, 24, 28, .18); w = np.clip(mb-mu*np.clip((1-uu_)*7, 0, 1), 0, 1); w = bula(w, 2.*P.k); G = gu*(1-w)+gb*w
    fo = lambda p, rx, ry=None, a=0.: np.exp(-(((P.X-p[0])*math.cos(a)+(P.Y-p[1])*math.sin(a))/rx)**2-((-(P.X-p[0])*math.sin(a)+(P.Y-p[1])*math.cos(a))/(ry or rx))**2); dizk = B.yer(-.02, 12); G = G*(1-.75*fo(dizk, 17))+.30*fo(B.yer(.17, 14), 15, 9, math.atan2(*B.db[::-1])+math.pi/2)
    wa = bula(np.clip(ma-mb, 0, 1), 1.6*P.k); aa = B.ayak(); aor = aa.mean(0); ga = np.clip(.26+.34*np.clip((P.Y-aor[1])/22, -1, 1)*(1-.0*B.mo), 0, 1); G = G*(1-wa)+ga*wa; kiv = bula(mu*mb, 3*P.k)*float(np.clip((abs(np.arctan2(*B.du)-np.arctan2(*B.db)))/1.2, 0, 1))
    q = np.array(B.D)-np.array((-B.du[1], B.du[0]))*30; G = np.clip(G+.55*fo(q+B.db*26, 26, 13, math.atan2(B.db[1], B.db[0]))*kiv.max(), 0, 1); G = np.clip(G+koyu, 0, 1)
    d = cv2.distanceTransform((m < .5).astype(np.uint8), cv2.DIST_L2, 5)/P.k; P.T.sur(yum(2.3*(1+.20*P.kn)-d, -.15, .15), MUREKKEP, .95); ten_(P, m, G, 3+t, [(*dizk, 20, .20), (*B.yer(.98, 0), 18, .14), (*aa[5], 20, .22)])
    ic = lambda L, a=.9, r=MUREKKEP, s=11, y=.05: P.ic(L, a, r, s+t, .12, y); e = [tuple(B.yer(u_, v_)) for u_, v_ in ((-.13, 24), (-.06, 31), (.04, 33), (.13, 28))]; ic([(e, [.3, 1.3, 1.4, .3], (.1, .1))], .72); ic([([tuple(B.yer(u_, v_)) for u_, v_ in ((.02, 4), (.10, 8), (.14, 17), (.13, 25))], [.2, 1.1, 1.2, .3], (.1, .1)), ([tuple(B.yer(u_, v_)) for u_, v_ in ((-.10, 6), (-.03, 2), (.04, 3))], [.2, .9, .2], (.1, .1))], .60, R3(.24, .19, .23), 13, .10)
    ic([([tuple(B.yer(u_, v_)) for u_, v_ in ((.16, -14), (.34, -20), (.52, -15), (.66, -8))], [.1, .9, .8, .1], (.1, .1))], .42, R3(.34, .28, .32), 15, .25); ic([([tuple(B.yer(u_, v_)) for u_, v_ in ((.93, 4), (.98, 9), (1.04, 6), (1.05, -1))], [.2, 1., 1., .2], (.1, .1))], .62, R3(.22, .17, .21), 17, .10)
    # parmaklar: ayak ucunda beş boğum
    uc = aa[4:8]; ek = (uc[0]+uc[3])/2; yn = (uc[1]+uc[2])/2-ek; yn = yn/np.linalg.norm(yn); dk = np.array((-yn[1], yn[0])); s_ = 1 if (aa[7]-aa[4]) @ dk > 0 else -1; L = []
    for i, (p, uz) in enumerate(((-.62, 15), (-.18, 17), (.22, 15), (.58, 12))): g_ = np.linalg.norm(aa[7]-aa[4])*.40; c = ek+dk*s_*p*g_; L.append(([tuple(c+yn*14), tuple(c+yn*(14-uz*.5)+dk*s_*.8), tuple(c+yn*(14-uz))], [1.5, 1.1, .2], (.6, .1)))
    ic(L, .86, MUREKKEP, 19, .05); ic([([tuple(c) for c in (aa[9]+(aa[4]-aa[9])*.10, aa[8]+(aa[3]-aa[8])*.18, aa[7]+(aa[4]-aa[7])*.16)], [.1, .9, .1], (.1, .1))], .40, R3(.34, .28, .32), 21, .20); return m
# ---------- gömlek: ön kenar, etek ucu, arka kenar ayrı örneklenir; katlar belden uca iner
ON0, UC0, AR0 = [(1176, 2262), (1158, 2290), (1141, 2334), (1124, 2384), (1108, 2430), (1097, 2455)], [(1097, 2455), (1104, 2465), (1121, 2453), (1148, 2442), (1176, 2449), (1202, 2446), (1216, 2459), (1230, 2456), (1246, 2443), (1276, 2437), (1306, 2442), (1334, 2436), (1358, 2438), (1375, 2428)], [(1375, 2428), (1376, 2396), (1370, 2350), (1364, 2306), (1364, 2262)]
def ornek(P, n): P = egri_ac(np.asarray(P, float), 20); s = np.r_[0, np.cumsum(np.linalg.norm(np.diff(P, axis=0), axis=1))]; t = np.linspace(0, s[-1], n); return np.column_stack([np.interp(t, s, P[:, c]) for c in (0, 1)])
def etek(u, tx, ty, rt, y, z):
    """ön kenar uzak uyluğun üstünden iner, etek ucu iki uyluğu keser, arkası baldıra düşer. Ayakta levhanın kendi eteği."""
    g = lambda P: gov(P, tx, ty, rt); w = float(yum(u, .05, .75)); sz, sy = .80-.24*u, .84-.27*u; F = z.yer(sz, 52, 'u'); k = g([(1366, 2404)])[0]; ko = np.array((k[0]+10*u, min(k[1]+40*u, y.B[1]-34))) if u > .5 else k
    A0, B0, C0 = g(ON0), g(UC0), g(AR0); A1 = np.vstack([g([(1176, 2262), (1156, 2290)]), z.yer(.02, 54, 'u'), z.yer(.30, 54, 'u'), F]); b_ = [F, z.yer(sz+.05, 30, 'u'), z.yer(sz+.05, 6, 'u'), y.yer(sy-.05, 48, 'u'), y.yer(sy+.01, 26, 'u'), y.yer(sy+.03, -6, 'u'), y.yer(sy+.02, -36, 'u')]; sk = b_[-1]; b_ += [sk+(ko-sk)*q+np.array((0, 9*math.sin(q*math.pi)+(4 if i % 2 else -3))) for i, q in enumerate((.25, .5, .75))]+[ko]; C1 = np.vstack([ko, g([(1378, 2360), (1372, 2320), (1366, 2290), (1364, 2262)])])
    return [ornek(a, n)*(1-w)+ornek(c, n)*w for a, c, n in ((A0, A1, 24), (B0, np.array(b_), 60), (C0, C1, 24))]
def etek_boya(P, u, tx, ty, rt, y, z):
    T = P.T; on, uc, ar = etek(u, tx, ty, rt, y, z); cok = np.vstack([on, uc[1:], ar[1:]]); ek = np.vstack([gov([(1176, 2262), (1156, 2292), (1364, 2262), (1368, 2330)], tx, ty, rt), [on[5], on[12], z.yer(.36, 0, 'u'), y.yer(.40, 6, 'u'), y.yer(.30, 40, 'u')]]).astype(f32); m = np.maximum(T.maske(cok, duz=True), T.maske(cv2.convexHull(ek)[:, 0], duz=True)); m = yum(bula(m, 1.*P.k), .3, .7); dm = cv2.distanceTransform((m < .5).astype(np.uint8), cv2.DIST_L2, 5)/P.k; T.sur(yum(2.4*(1+.2*P.kn)-dm, -.15, .15), MUREKKEP, .95); bel = lambda a: ar[-1]+(on[0]-ar[-1])*(1-a); uct = lambda a: uc[int(np.clip(a, 0, 1)*59)]
    def kat(a, b, yay_=0., s0=0., s1=1.): A, B = bel(a), uct(b); n = np.array((-(B-A)[1], (B-A)[0]))/max(1, np.linalg.norm(B-A)); t = np.linspace(s0, s1, 7); q = A+np.outer(t, B-A)+np.outer(np.sin(t*math.pi)*yay_, n); return [tuple(v) for v in q]
    kap = 26*u; G = P.isik([], [(kat(.06, .06, 6-kap*.2, .30, 1.), [6, 11, 14, 13, 9], 1., 3.), (kat(.17, .20, 4+kap*.5, .34, .98), [3, 8, 11, 9, 4], .80, 3.4), (kat(.40, .44, kap*.7, .42, .98), [4, 12, 15, 13, 6], .72, 4), (kat(.80, .80, -4-kap*.2, .40, .95), [3, 9, 12, 8], .48, 4), (kat(.95, .97, -2, .45, 1.), [3, 6, 7, 4], .40, 3)])
    fo = lambda q, w_, y: bula(T.firca([(q, w_, (.2, .3))], titre=0).astype(f32)/255, y*P.k); go = np.clip(fo(kat(.115, .13, 5+kap*.3, .30, 1.), 12, 4)*.8+fo(kat(.29, .33, 2+kap*.6, .34, 1.), 15, 5)*.75+fo(kat(.55, .60, kap*.5, .36, 1.), 17, 5)*.75+fo(kat(.70, .72, 0, .4, 1.), 12, 5)*.55+.35*yum(P.Y, uc[30][1]-50, uc[30][1]+10)*u, 0, 1); P.kumas(m, (.105, .085, .205), G*m, go, .05*np.ones_like(P.X), (4.4, 2.15), 21, .45, 1., .13)
    P.ic([(kat(a, b, y_, s0, s1), w, (.1, .1)) for a, b, y_, s0, s1, w in ((.115, .125, 5+kap*.3, .30, .98, [.6, 2., 2.2, 1.2]), (.285, .325, 2+kap*.6, .36, .97, [.5, 2.2, 2.4, 1.]), (.33, .36, 3+kap*.6, .55, .98, [.3, 1.4, .6]), (.545, .59, kap*.5, .38, .98, [.5, 2.2, 2.2, 1.]), (.70, .72, 0, .42, .95, [.4, 1.8, 1.6, .5]), (.88, .90, -3, .45, .97, [.4, 1.6, 1.6, .6]))], .86, R3(.070, .052, .066), 23, .12, .12)
    P.altin_cizgi([(np.array([uc[i]-(0, 3.4) for i in range(1, 59, 4)]), 2.0, (.4, .4))], 25, .92); return m, uc
# ---------- çamur: tene sıvanmış, yarı saydam
def camur_boya(P, u, y, z, ma, me, uc, t=5):
    """-> (BGR, alfa). Kalınlığı değişen ıslak çamur: yere değen yerde kalın ve kapalı, yukarıda ince, altından ten görünür; elle sürülmüş izler, süzülen damlalar, gömlekte sıçrıntı"""
    h, w, k = P.h, P.w, P.k; r = np.random.default_rng(t); H_ = 2690-P.Y; n1, n2, n3, n4 = [gurultu(h, w, q*k, t+i) for i, q in enumerate((30, 12, 4.6, 1.5))]; yk = 118*(1-u)+58*u; wx, wy = P.X+4.5*n1+2.2*np.roll(n2, 40, 0), P.Y+4.5*np.roll(n1, 90, 1)+2.2*n2
    K_ = np.clip(1-H_/yk, 0, 1)**.75*1.35+.17*n1+.10*n2; D = np.zeros((h, w), np.uint8)
    for j, (B, ad) in enumerate(((y, 8), (z, 5))):
        c = B.yer(-.02, 14); dk = np.hypot(wx-c[0], wy-c[1])/(27.-5*u); K_ = np.maximum(K_, np.clip(1.62-1.15*dk, 0, 1.15)+.10*n2)      # dizler: düştüğü yer
        for i in range(ad): q0 = r.uniform(-.02, .50); q1 = q0+r.uniform(.18, .45); v = r.uniform(-20, 19); e_ = r.uniform(4, 12); P.T.firca([([tuple(B.yer(a, v+r.uniform(-4, 4))) for a in np.linspace(q0, q1, 4)], [e_*.7, e_, e_*.8, e_*.2], (.7, .2))], D, t+i*3+j, .3)
        for i in range(6): p = B.yer(r.uniform(.0, .75), r.uniform(-20, 20)); L_ = r.uniform(10, 36); P.T.firca([([(p[0], p[1]), (p[0]+r.uniform(-.8, .8), p[1]+L_*.5), (p[0], p[1]+L_)], [1.5, 1.8, 3.4], (.4, .9))], D, t+20+i, .05)
    izb = cv2.remap(bula(D.astype(f32)/255, 1.3*k), ((wx-P.T.x0)*k).astype(f32), ((wy-P.T.y0)*k).astype(f32), cv2.INTER_LINEAR); K_ = np.maximum(K_, izb*(.62+.20*n2+.10*n1)); K_ = K_+.055*n3+.03*n4; M0 = yum(K_, .15, .27); M = M0*ma; S_ = np.zeros((h, w), np.uint8)
    for _ in range(70):                                    # gömleğe sıçrayanlar
        a = r.random(); c = uc[int(a*59)]; x, y_ = c[0]+r.normal(0, 6), c[1]-abs(r.normal(0, 1))*(70*(1-u)+56*u); rr = r.uniform(.8, 4.4); cv2.ellipse(S_, ((float((x-P.T.x0)*k), float((y_-P.T.y0)*k)), (float(rr*2*k), float(rr*2*k*r.uniform(.9, 1.7))), float(r.uniform(-20, 20))), 255, -1, cv2.LINE_AA)
    he = np.interp(P.X, *np.array(sorted(map(tuple, uc))).T); et = yum(1.-np.clip(he-P.Y, 0, None)/(18+8*n1+5*n2), .1, .75)*me; M2 = np.maximum(bula(S_.astype(f32)/255, .35*k), et*.85)*me; ka = np.clip(np.maximum(K_*M0*(1-me), M2*.75), 0, 1.4)
    al = np.maximum(M*(1-np.exp(-2.5*np.clip(K_, 0, 2))), M2*.84); hh = bula((ka+.05*n3*np.maximum(M0*(1-me), M2)).astype(f32), 1.1*k); nx, ny = cv2.Sobel(hh, cv2.CV_32F, 1, 0)*k, cv2.Sobel(hh, cv2.CV_32F, 0, 1)*k; il = np.clip(nx*.55+ny*.8, -1, 1); koy = np.clip(ka/1.1, 0, 1)[..., None]
    C = R3(.125, .195, .285)*(1-koy)+R3(.050, .082, .130)*koy; C = C*(1+.10*n2+.09*n3+.06*n4)[..., None]; C = C*(1+.80*np.clip(il, 0, 1)-.45*np.clip(-il, 0, 1))[..., None]; pr = bula((yum(il+.06*n3, .30, .60)*yum(ka, .45, .9)).astype(f32), .3*k)*.62; C = C*(1-pr[..., None])+R3(.62, .70, .76)*pr[..., None]; return np.clip(C, 0, 1).astype(f32), np.clip(al, 0, .965).astype(f32)
def alt_govde(k=4, L=None):
    for i in (L or range(N_)):
        t0 = time.time(); u = i/(N_-1); y, z, (tx, ty), rt = pozlar(u); P = Bos(1040, 2230, 1470, 2716, k); P.taban(); mz = bacak_boya(P, z, .20, 40); my = bacak_boya(P, y, 0., 0); T0 = P.T.C.copy(); me, uc = etek_boya(P, u, tx, ty, rt, y, z)
        # eteğin bacağa düşen gölgesi
        g = bula(cv2.warpAffine(me, np.float32([[1, 0, 2*k], [0, 1, 8*k]]), (P.w, P.h)), 4*k)*np.clip(np.maximum(mz, my)-me, 0, 1); P.T.C *= (1-.42*g)[..., None]; tum = np.maximum.reduce([mz, my, me]); P.A = P.genis(tum, 1.9); C, A = P.dokusu(7, .66); yaz_parca(f'sE_alt_{i}', P.T, (1262, 2690), C=C, A=A)
        C2, A2 = camur_boya(P, u, y, z, np.clip(np.maximum(mz, my)-me, 0, 1), me, uc); yaz_parca(f'sE_camur_{i}', P.T, (1262, 2690), C=C2, A=A2); print(i, [round(v, 2) for v in POZ[i]], round(time.time()-t0, 1), 'sn', flush=True)
# ---------- üst gövde: pelerin, yenler, bağlı eller (kaynak parça yenilenirse kendini yeniler)
UST_KAY = ('l_sinon_eller', 'p_sinon_govde', 'l_sinon_govde')
def ust(k=4):
    import os
    from s_E_parca import yerles, ust_uste, coz
    X0, Y0, w, h = 1062., 1952., 1480, 1640; yy, xx = np.mgrid[0:h, 0:w].astype(f32); X, Y = (xx+.5)/k+X0, (yy+.5)/k+Y0; T = Tuval(X0, Y0, X0+w/k, Y0+h/k, k)
    SOL = [(1112, 2150), (1122, 2200), (1125, 2226), (1133, 2246), (1147, 2260), (1168, 2269), (1190, 2277), (1210, 2286), (1230, 2297), (1250, 2290), (1262, 2262), (1240, 2200), (1180, 2150)]; SAG = [(1402, 2150), (1402, 2200), (1396, 2230), (1385, 2251), (1370, 2267), (1352, 2278), (1334, 2287), (1318, 2286), (1290, 2272), (1262, 2262), (1290, 2200), (1340, 2150)]; PEL = [(1100, 2130), (1100, 2212), (1130, 2208), (1158, 2190), (1190, 2186), (1222, 2194), (1262, 2244), (1284, 2242), (1312, 2226), (1330, 2196), (1392, 2180), (1404, 2130)]; EL = [(1205, 2272), (1206, 2300), (1206, 2327), (1217, 2333), (1217, 2349), (1226, 2358), (1245, 2357), (1262, 2348), (1270, 2341), (1283, 2345), (1296, 2347), (1311, 2349), (1319, 2341), (1320, 2316), (1328, 2310), (1328, 2288), (1322, 2268), (1290, 2246), (1262, 2240), (1222, 2255)]
    m = np.maximum.reduce([T.maske(q, y) for q, y in ((SOL, .5), (SAG, .5), (PEL, .5), (EL, 2.6))]); h_ = coz(yerles('l_sinon_eller', k, X0, Y0, w, h, np.ones((h, w, 1), f32))); h_ = ((h_[..., :3].min(2) > 88) & (h_[..., 3] > 128) & (Y > 2236) & (X > 1190) & (X < 1345)).astype(np.uint8); h_ = cv2.dilate(cv2.morphologyEx(h_, cv2.MORPH_OPEN, np.ones((5, 5), np.uint8)), cv2.getStructuringElement(cv2.MORPH_ELLIPSE, (int(9*k)|1,)*2)); m = np.maximum(m, cv2.GaussianBlur(h_.astype(f32), (0, 0), 1.6*k)*1.); G = yerles('l_sinon_govde', k, X0, Y0, w, h, (1-yum(Y, 2196, 2222))[..., None]); e = yerles('l_sinon_eller', k, X0, Y0, w, h, (m*yum(Y, 2146, 2172))[..., None]); p = yerles('p_sinon_govde', k, X0, Y0, w, h, (1-yum(Y, 2150, 2185))[..., None]); p *= np.maximum(1-yum(Y, 2085, 2120), np.clip(np.maximum(G[..., 3], e[..., 3])/255, 0, 1))[..., None]; im = np.clip(coz(ust_uste(ust_uste(G, e), p))+.5, 0, 255).astype(np.uint8)
    for u_, b in (('.png', cv2.imencode('.png', im)[1].tobytes()), ('.json', json.dumps(dict(olcek=k, x0=X0, y0=Y0, mil=[1262., 2322.], boyun=[1256., 2008.])).encode())): g = f'{KLASOR}/sE_ust.{os.getpid()}.tmp'; open(g, 'wb').write(b); os.replace(g, f'{KLASOR}/sE_ust{u_}')
    e8, j8 = cv2.imread(f'{KLASOR}/l_sinon_eller.png', -1), json.load(open(f'{KLASOR}/l_sinon_eller.json')); k8 = j8['olcek']; m8 = cv2.warpAffine(m, np.float32([[k8/k, 0, (X0-j8['x0'])*k8], [0, k8/k, (Y0-j8['y0'])*k8]]), (e8.shape[1], e8.shape[0]), flags=cv2.INTER_LINEAR); e8[..., 3] = (e8[..., 3]*np.clip(m8, 0, 1)).astype(np.uint8)
    for u_, b in (('.png', cv2.imencode('.png', e8)[1].tobytes()), ('.json', json.dumps(dict(olcek=k8, x0=j8['x0'], y0=j8['y0'], mil=[1262., 2322.])).encode())): g = f'{KLASOR}/sE_eller8.{os.getpid()}.tmp'; open(g, 'wb').write(b); os.replace(g, f'{KLASOR}/sE_eller8{u_}')
    print('sE_ust', im.shape)
def ust_taze():
    import os, time
    t = lambda q: os.path.getmtime(f'{KLASOR}/{q}.png') if os.path.exists(f'{KLASOR}/{q}.png') else 0
    for _ in range(6):                                      # el parçası o an yazılıyorsa bekler; olmazsa eldeki sE_ust ile sürer
        if t('sE_ust') >= max(map(t, UST_KAY)): return
        try: return ust()
        except Exception as x: print('sE_ust bekliyor', repr(x)[:80]); time.sleep(.5)
    if not t('sE_ust'): ust()
# ---------- çobanın yumruğu (rahibin mızrak kavrayan eli, levhanın kendi çizgisi) ve turuncu yeni
def coban_el():
    t0 = time.time(); P = Ressam(2712, 2124, 3012, 2536); T, U = P.T, P.U; O_, d_, n_ = np.array([2780., 2212.]), np.array([.53, .848]), np.array([-.848, .53]); Q = lambda *q: [tuple(O_+a*d_+b*n_) for a, b in q]
    EL = [(2763, 2142.4), (2765, 2140.4), (2769, 2140.2), (2774, 2143), (2779, 2147.6), (2785, 2152.6), (2791, 2157.4), (2796, 2163.6), (2800, 2172), (2803.4, 2182), (2805.4, 2192), (2805.6, 2202)]+Q((14, -23), (24, -20), (36, -18.6), (50, -19.6), (70, -22), (96, -25), (96, 27), (70, 23.6), (50, 20.6), (36, 19), (24, 20), (12, 22.6), (2, 25))+[(2753.4, 2216), (2750.6, 2211.6), (2748, 2210.2), (2743.6, 2207.8), (2739.6, 2202.8), (2737.4, 2196.6), (2737.6, 2192.6), (2735.6, 2187.6), (2735.8, 2182), (2738.4, 2177.4), (2740.2, 2173.6), (2740.4, 2168.4), (2743.4, 2164.6), (2747.4, 2162.6), (2749.4, 2158.8), (2750.4, 2153.6), (2753.6, 2150.8), (2758.4, 2151), (2762.4, 2153), (2763.4, 2148)]
    me = T.maske(EL); ham_el = T.maske([(2763, 2142), (2769, 2140), (2785, 2152), (2796, 2163), (2804, 2184), (2805, 2200), (2800, 2212), (2790, 2220), (2774, 2222), (2757, 2217), (2750, 2211), (2738, 2198), (2735.6, 2184), (2741, 2168), (2750, 2154), (2757, 2150), (2763, 2152)], 1.); CY = bolge_rengi(U, np.clip(ham_el*1.6, 0, 1), 8, 1., 2.); s_ = (P.X-O_[0])*d_[0]+(P.Y-O_[1])*d_[1]; t_ = (P.X-O_[0])*n_[0]+(P.Y-O_[1])*n_[1]
    P.taban(); ARKA = Q((58, -29), (54, -18), (53, 0), (54, 18), (58, 30), (74, 33), (90, 30), (92, 0), (90, -29), (74, -32)); T.sur(puruz(T.maske(ARKA), 1), R(.030, .050, .085)*(1+.12*P.cn)[..., None]); P.ic([(EL+EL[:1], 2.4, (1, 1))], .92, t=2)
    y = np.clip(.16+.62*yum(t_, 2, 22)+.34*yum(-t_, 11, 21)+.10*yum(s_, 40, 60)+.05*gurultu(P.h, P.w, 50, 3), 0, 1); u = np.array([0, .30, .62, 1.]); KL = np.dstack([np.interp(y, u, c).astype(f32) for c in ((.89, .77, .59, .365), (.873, .742, .545, .316), (.886, .753, .565, .340))]); g = yum(s_, 3, 17)[..., None]; T.sur(me, np.clip((CY-.5)*1.08+.52, 0, 1)*(1-g)+KL*g); T.sur(me*np.exp(-((s_-2)/7)**2)*np.exp(-((t_-3)/13)**2), R(.62, .60, .74), .28)
    I = lambda L, a=.94, r=MUREKKEP, t=11, p=.12, y=.06: P.ic(L, a, r, t, p, y)
    I([([(2762.6, 2149), (2764.4, 2155), (2767, 2160), (2771.6, 2162.4), (2776, 2164.6), (2777.4, 2168.6), (2774.6, 2172), (2770.4, 2174.4)], [1.2, 2., 2.6, 3.4, 3.6, 3., 2., .6], (.2, .1)), ([(2748.4, 2160.6), (2752.6, 2166), (2757.6, 2170.4), (2763, 2172.6), (2768, 2174.6)], [1.4, 2.2, 2.4, 2.4, 1.6], (.2, .2)), ([(2768, 2174), (2770.4, 2179), (2769.4, 2184), (2766, 2186.6)], [1.6, 1.9, 1.6, .8], (.3, .2)), ([(2741.4, 2174.6), (2746.4, 2179), (2752.6, 2183), (2759, 2186.4), (2764.6, 2187)], [1.2, 2.1, 2.3, 2.2, 1.2], (.2, .2)), ([(2764.6, 2187.6), (2765, 2192), (2762, 2195.6), (2757.6, 2197.4), (2754, 2198.6), (2754.6, 2203), (2752.4, 2207.4), (2749, 2210)], [.8, 1.9, 2.2, 2.2, 2.2, 2., 1.8, .8], (.2, .1)), ([(2737.6, 2192), (2742, 2196), (2746.6, 2199), (2750.6, 2200.4)], [1.2, 2., 2., .8], (.2, .1))])
    I([([(2757, 2176), (2761, 2177.6), (2765.4, 2180.4)], [.5, 1.1, .4], (.2, .1)), ([(2757.6, 2181), (2761.6, 2181.6), (2765, 2183.4)], [.4, .9, .3], (.2, .1)), ([(2766.6, 2196), (2771, 2201), (2775.6, 2206.6), (2781, 2211.6), (2787, 2214.6)], [.4, 1.5, 1.7, 1.3, .2], (.1, .1)), ([(2766, 2188.6), (2770.6, 2191.4), (2776, 2192)], [.3, .9, .2], (.1, .1))], .60, R(.20, .15, .20), 12, .12, .16); I([([(2771, 2176), (2776, 2177.6), (2781, 2176.6)], [.2, .7, .1], (.1, .1)), (Q((14, -6), (18, 2), (17, 11)), [.2, .9, .2], (.1, .1)), (Q((26, -5), (40, -6), (54, -7)), [.1, .7, .1], (.1, .1)), (Q((28, 4), (42, 4), (54, 5)), [.1, .6, .1], (.1, .1))], .42, R(.30, .24, .29), 13, .1, .22)
    YEN = Q((52, -31), (58, -20), (60.6, -6), (60.6, 8), (58, 21), (52, 32.4), (66, 37), (84, 36), (112, 38), (140, 43), (176, 48), (216, 52), (262, 55), (266, 20), (266, -20), (262, -55), (216, -52), (176, -48), (146, -45), (118, -41), (98, -37), (70, -35)); RIM = Q((52, -31), (58, -20), (60.6, -6), (60.6, 8), (58, 21), (52, 32.4)); RIM2 = Q((61, -33), (67, -20), (69.6, -6), (69.6, 8), (67, 21), (61, 34))
    G = P.isik([], [(Q((66, -26), (92, -29), (134, -33), (184, -37), (230, -41), (262, -42)), [7, 15, 12, 16, 13, 14], 1., 4), (Q((74, 6), (104, 9), (146, 14), (196, 18), (246, 17)), [3, 9, 6, 11, 7], .56, 4), (Q((170, 41), (212, 44), (256, 47)), [3, 7, 6], .40, 3.5)]); my = T.maske(YEN); P.ic([(YEN+YEN[:1], 3., (1, 1))], .95, t=4); P.kumas(my, (.060, .205, .470), G*my, None, math.radians(38)*np.ones_like(P.X), (5., 2.4), 41, .45, 1., .15)
    P.ic([(Q((76, 34), (90, 22), (100, 6), (106, -10), (110, -26)), [.6, 2., 2.4, 2., .5], (.1, .1)), (Q((112, 37), (124, 26), (142, 22), (164, 24)), [1.4, 2.4, 2., .4], (.2, .1)), (Q((118, -40), (128, -20), (132, 0), (130, 16)), [1.2, 2.4, 2., .4], (.2, .1)), (Q((178, 47), (182, 26), (194, 8), (212, -4)), [1.2, 2.4, 2., .4], (.2, .1)), (Q((176, -47), (184, -30), (200, -20)), [1., 2., .4], (.2, .1)), (Q((240, 53), (246, 34), (258, 18)), [1.2, 2.4, .6], (.2, .1))], .90, R(.040, .060, .105), 43, .12, .10); P.ic([(RIM, 4.6, (.4, .4))], .92, t=45); P.altin_cizgi([(RIM, 2.7, (.4, .4)), (RIM2, 1.5, (.3, .3))], 46, 1.); P.A = P.genis(np.maximum.reduce([me, my, T.maske(ARKA)]), 1.8); C, A = P.dokusu(7, .66)
    tx, ty = 2763., 2178.; aci_ = math.radians(-42); c, s = math.cos(aci_), math.sin(aci_); px, py = (tx-T.x0)*8, (ty-T.y0)*8; W_, H_ = 3200, 1800; ox, oy = 420, 560; M = np.float32([[c, -s, ox-(c*px-s*py)], [s, c, oy-(s*px+c*py)]]); X = np.dstack([C*A[..., None], A]); X = cv2.warpAffine(X, M, (W_, H_), flags=cv2.INTER_CUBIC); A2 = np.clip(X[..., 3], 0, 1); C2 = np.clip(X[..., :3]/np.maximum(A2, 1e-3)[..., None], 0, 1); V = Tuval(-ox/8, -oy/8, (W_-ox)/8, (H_-oy)/8, 8); yaz_parca('sE_coban_el', V, (0, 0), C=C2, A=A2); print(round(time.time()-t0), 'sn')
# ---------- kep: camgöbeği tepe, altın kıvrık kenar, kızıl tüy
def kep(k=8):
    P = Bos(-90, -84, 84, 52, k); T = P.T; P.taban(); TEP = [(-47, 8), (-50, -8), (-42, -26), (-22, -39), (4, -43), (28, -36), (45, -20), (50, -4), (47, 10), (0, 16)]; KEN = [(-57, 6), (-40, -2), (-14, -6), (14, -6), (40, -2), (57, 6), (58, 16), (44, 24), (16, 29), (-16, 29), (-44, 24), (-58, 16)]; TUY = [(-30, -20), (-46, -40), (-62, -58), (-80, -70), (-84, -64), (-78, -52), (-66, -38), (-50, -22), (-36, -12)]; mt, mk, my = T.maske(TEP), T.maske(KEN), T.maske(TUY)
    P.ic([(TUY+TUY[:1], 2.6, (1, 1))], .95, t=1); P.kumas(my, (.10, .10, .42), P.isik([], [([(-34, -18), (-52, -38), (-76, -62)], [3, 7, 4], .5, 2)]), None, .8, (4., 2.), 5, .4, .8, .1); P.ic([([(-32, -17), (-52, -36), (-78, -64)], [1.4, 1.2, .5], (.3, .1))]+[([(-36-6*i, -20-7*i), (-34-7*i, -30-7*i)], [.9, .2], (.3, .1)) for i in range(6)]+[([(-36-6*i, -20-7*i), (-46-6*i, -20-6*i)], [.9, .2], (.3, .1)) for i in range(5)], .8, R(.05, .04, .13), 7)
    P.ic([(TEP+TEP[:1], 3., (1, 1))], .95, t=9); P.kumas(mt, (.44, .27, .055), P.isik([], [([(-40, -14), (-24, -31), (2, -37), (24, -31)], [4, 9, 9, 3], .95, 3), ([(8, -14), (24, -18), (38, -10)], [3, 6, 3], .45, 3)]), np.clip(yum(P.X, 10, 52)*.45+yum(P.Y, -12, 6)*.35, 0, 1), -.35, (4.4, 2.1), 11, .5, 1., .13); P.ic([([(4, -42), (-4, -26), (-6, -8)], [.6, 1.8, .6], (.1, .1)), ([(4, -42), (22, -26), (28, -8)], [.6, 1.8, .6], (.1, .1)), ([(4, -42), (-22, -28), (-32, -8)], [.5, 1.5, .5], (.1, .1))], .8, R(.10, .07, .03), 13); P.altin_cizgi([([(1, -44), (7, -44)], [4., 4.], (1, 1))], 15)
    P.ic([(KEN+KEN[:1], 3., (1, 1))], .95, t=17); P.kumas(mk, (.055, .115, .24), P.isik([([(-50, 4), (0, -4), (50, 4), (40, 12), (0, 6), (-40, 12)], 2.5, .95)], [([(-44, 18), (-10, 23), (26, 22)], [2, 5, 2], .5, 2)]), None, .05, (4.2, 2.), 19, .5, 1., .13); P.altin_cizgi([([(-56, 13), (-42, 20.6), (-15, 25.4), (15, 25.4), (42, 20.6), (56, 13)], 1.7, (.4, .4))], 21); P.A = P.genis(np.maximum.reduce([mt, mk, my]), 1.7); C, A = P.dokusu(23, .62); yaz_parca('sE_kep', T, (0, 8), C=C, A=A)
def sac(k=8):
    """çocuğun kepsiz saçı: tepeden enseye üst üste binen kısa bukleler (kep havalanınca görünür; kepin altından da taşar)"""
    P = Bos(-92, -62, 92, 108, k); T = P.T; P.taban(); r = np.random.default_rng(12); Bk = []
    CEV = np.float32([(60, 22), (63, 2), (52, -16), (30, -29), (2, -34), (-28, -30), (-52, -14), (-66, 12), (-69, 42), (-64, 70), (-52, 88), (-32, 86), (-20, 70), (-12, 50), (-6, 34), (4, 24), (22, 17), (38, 13), (50, 16)])
    for b in range(-3, 9):                                  # petek dizisi: aralık yarıçapın 1.8 katı, hiçbir bukle ötekini kesmez
        for a in range(-5, 6):
            x, y = a*20.5+(10.2 if b % 2 else 0)-2, b*17.6+4; u = cv2.pointPolygonTest(CEV.reshape(-1, 1, 2), (float(x), float(y)), True)
            if u > -5.5: Bk.append((x+r.normal(0, .9), y+r.normal(0, .9), r.uniform(11., 12.4)*(1. if u > 2 else .88), -1. if x < 0 else 1.))
    th = np.linspace(0, 2*math.pi, 26); hal = lambda x, y, q, e=1.: [(x+q*math.cos(v)*e, y+q*math.sin(v)) for v in th]; m = np.maximum.reduce([T.maske(hal(x, y, q)) for x, y, q, _ in Bk]); P.kumas(m, (.065, .165, .32), P.isik([], [([(-30, -12), (-6, -28), (24, -24)], [5, 9, 4], .5, 4)]), np.clip(yum(P.Y, 20, 90)*.35, 0, 1), .3, (4.2, 2.), 5, .3, .9, .06); K, G = [], []
    for x, y, q, s_ in Bk:
        f = r.uniform(-.5, .5)+(2.6 if s_ < 0 else .5); u = np.linspace(0, 1, 13); a = f+s_*u*2*math.pi*1.22; ro = q*(1.-.78*u); K.append(([(x+c*math.cos(v), y+c*math.sin(v)) for c, v in zip(ro, a)], [2.2, 1.9, 1.6, 1.3, .8], (.1, .1))); a2 = a+s_*.10; r2 = ro*.80; G.append(([(x+c*math.cos(v), y+c*math.sin(v)) for c, v in zip(r2[:10], a2[:10])], [.6, 2.0, 2.4, 1.6, .6], (.1, .1)))
    P.ic(K, .92, R(.075, .045, .03), 7); P.altin_cizgi(G, 9); P.A = P.genis(m, 1.7); C, A = P.dokusu(11, .6); yaz_parca('sE_sac', T, (0, 8), C=C, A=A)
if __name__ == '__main__':
    if sys.argv[1] == 'altN': alt_govde(L=[int(v) for v in sys.argv[2:]]); sys.exit()
    for q in (['alt', 'el', 'kep', 'sac', 'ust'] if sys.argv[1] == 'hepsi' else sys.argv[1:]): dict(alt=alt_govde, el=coban_el, kep=kep, ust=ust, sac=sac)[q]()
