"""D'nin ressamı: 3B iskelet -> kumaşın düşüşü -> tek parça mine resmi. Kesik parça oynatmaz; her pozu baştan boyar (ic2_boya.Tuval: kabartma, altın tuğla tarama, kara kontur), sonra levhanın ışığında pişirir.
Birim: levha birimi (rahibin boyu 860). Kişinin kendi ekseni: f ileri, l sol yanı, u yukarı; (0,0,0) leğenin yerdeki izi.
  G = Goz(yaw=50, uz=1100, xr=0)          bakış: yaw 0 sola yandan, 90 bize dönük; uz: kameraya uzaklık (perspektif)
  iskelet(poz) -> eklemler (3B)           poz: dict(pel, egil, yana, burk, ayakS, ayakG, elS, elG ...)   S: sol (yakın), G: sağ (uzak, mızraklı)
  ciz(poz, G, kiyafet, kutu, k) -> (BGRA, bilgi)     bilgi: boyun, el, omuz yerleri (birim)
Deneme: python s_D_3b.py CIKTI.jpg"""
import sys, math, numpy as np, cv2
from scipy.spatial import cKDTree
from ic2_boya import Tuval, yol, sik, G as GB, R, ss, f32, ALTIN, LIF
from ic2_giyim import uzuv, el as el_ciz, yumruk, parmak, avuc
V3 = lambda *q: np.array(q, np.float64)
GOZY = 781.      # göz yüksekliği (birim): ufuk rahibin başı hizasında
class Goz:
    def __init__(s, yaw=50., uz=1100., xr=0.): a = math.radians(yaw); s.F, s.L, s.uz, s.xr = V3(-math.cos(a), math.sin(a)), V3(math.sin(a), math.cos(a)), uz, xr
    def dz(s, P): P = np.asarray(P, np.float64); return P[..., 0]*s.F[1]+P[..., 1]*s.L[1]      # bize yakınlık
    def __call__(s, P):
        P = np.asarray(P, np.float64); x = P[..., 0]*s.F[0]+P[..., 1]*s.L[0]; p = 1/(1-s.dz(P)/s.uz); return np.stack([x*p+s.xr*(p-1), -P[..., 2]*p+GOZY*(p-1)], -1)
    def olc(s, P): return 1/(1-s.dz(P)/s.uz)
class Boya(Tuval):
    """levhanın altını: ışık alan yanda dolu altın, enine iğne çizikleriyle taranmış; ışık azaldıkça çizgiye, noktaya dönüp söner"""
    def tara(s, sl, h, yon, ara, buk, titre=.10, sert=.15, faz=None, lif=None, tugla=0.):
        if not tugla: return Tuval.tara(s, sl, h, yon, ara, buk, titre, sert, faz, lif, tugla)
        X, Y = s.X[sl], s.Y[sl]; a = math.radians(yon); c, n = math.cos(a), math.sin(a); u = (-X*n+Y*c if faz is None else faz(X, Y))+buk*h; v = X*c+Y*n if lif is None else lif(X, Y); f = u/ara+.9*titre*s.b2[sl]+.5*titre*s.b1[sl]; r = np.floor(f); H = lambda p, q: np.mod(np.sin(p*127.1+q*311.7+s.tohum)*43758.5453, 1.); w = v/(ara*tugla)+.5*(r % 2)+.35*H(r, 3.)+.10*s.b2[sl]; k = np.floor(w); L = cv2.remap(LIF, np.mod(v*2.3, 512).astype(f32), np.mod(u*3.1, 512).astype(f32), cv2.INTER_LINEAR)
        return np.clip(.03+.88*np.maximum((np.abs(f-r-.5)*2)**1.25, .60*(np.abs(w-k-.5)*2)**1.3)+.22*(H(r, k)-.40)+.10*L, 0, 1).astype(f32)
def birim(v): v = np.asarray(v, np.float64); return v/max(1e-9, np.linalg.norm(v))
def iki(a, b, L1, L2, kutup):
    """iki kemikli uzuv: a kökten b uca; kutup: dirsek ya da dizin baktığı yön. Döner: (orta eklem, uç)"""
    d = b-a; D = np.linalg.norm(d); D2 = min(D, (L1+L2)*.995); D2 = max(D2, abs(L1-L2)*1.02+1); e = d/max(D, 1e-9); b = a+e*D2; x = (L1*L1-L2*L2+D2*D2)/(2*D2); h = math.sqrt(max(0, L1*L1-x*x)); k = np.asarray(kutup, np.float64); k = k-e*(k @ e); return a+e*x+birim(k)*h, b
UYL, BAL, UST, ON = 160., 152., 124., 126.
DUR = dict(pel=(0, 0, 322), egil=.10, yana=0., burk=0., ayakS=(-30, 46, 30), ayakG=(48, -46, 30), burunS=0., burunG=0., elS=(30, 96, -210), elG=(150, -60, 40), dirS=(-1, .5, -.2), dirG=(-.1, -.5, -1), dizS=(1, .3, 0), dizG=(1, -.3, 0), ruz=(0, 0), dal=0., faz=0., omS=0., omG=0.)
def iskelet(poz):
    p = {**DUR, **poz}; pel = V3(*p['pel']); e, y, b = p['egil'], p['yana'], p['burk']; d = birim((math.sin(e), math.sin(y), math.cos(e)*math.cos(y))); fr = birim((math.cos(e), 0, -math.sin(e))); la = birim(np.cross(d, fr)); la = la if la[1] > 0 else -la
    fb, lb = fr*math.cos(b)-la*math.sin(b), la*math.cos(b)+fr*math.sin(b)      # burk > 0: sol omuz öne
    C = pel+d*232; J = dict(pel=pel, d=d, f=fb, l=lb, f0=fr, l0=la, C=C, boyun=pel+d*286+fb*16, bel=pel+d*42, omS=C+lb*88+d*p['omS'], omG=C-lb*88+d*p['omG'], kalS=pel+la*36-d*8, kalG=pel-la*36-d*8)
    for y_ in 'SG':
        J['ayak'+y_] = V3(*p['ayak'+y_]); J['diz'+y_], a = iki(J['kal'+y_], J['ayak'+y_], UYL, BAL, V3(*p['diz'+y_])); J['ayak'+y_] = a; h = p['el'+y_]; hedef = J['om'+y_]+fb*h[0]+lb*(h[1] if y_ == 'S' else h[1])+V3(0, 0, 1)*h[2]; q = p['dir'+y_]; J['dir'+y_], J['el'+y_] = iki(J['om'+y_], hedef, UST, ON, fb*q[0]+lb*q[1]+V3(0, 0, 1)*q[2]); J['burun'+y_] = p['burun'+y_]
    J['ruz'], J['dal'], J['faz'] = V3(*p['ruz']), p['dal'], p['faz']; return J
# ---------- etek: belden aşağı salınan bez; bacağın üstünden taşar, dizden aşağı sarkar, rüzgârla geride kalır
def kivrimlar(kiv, tohum): r = np.random.default_rng(tohum); return [((i+.5+.38*r.uniform(-1, 1))/kiv, r.uniform(.65, 1.25)) for i in range(kiv)]
def etek(J, boy, bol, nf=128, m=26, rb=(60, 48), dalga=1., kiv=9, tohum=3, amp=13.):
    """-> P (nf, m+1, 3): açı x boy ızgarası; açı 0 ileri, 90 sola"""
    fi = np.linspace(0, 2*math.pi, nf, endpoint=False); c, s = np.cos(fi), np.sin(fi); bel = J['bel']; ds = boy/m; U = np.stack([c, s], 1); L = []
    for y in 'SG':
        k, d, a = J['kal'+y], J['diz'+y], J['ayak'+y]; t = np.linspace(0, 1, 12)[:, None]; L += [np.hstack([k+(d-k)*t, 34-8*t]), np.hstack([d+(a-d)*t, 26-9*t])]
    L = np.vstack(L); H = L[:, :2]-bel[:2]; ek = H @ U.T+L[:, 3:4]      # her bacak noktasının her yöndeki uzanımı
    r = np.sqrt((rb[1]*c)**2+(rb[0]*s)**2); h = np.full(nf, bel[2]); h += (J['f0'][2]*c*rb[1]+J['l0'][2]*s*rb[0]); P = [np.stack([r*c, r*s, h], 1)]; r0 = r.copy()
    for j in range(1, m+1):
        ust = L[:, 2:3] >= (h-ds*.8)[None]-6; e = np.where(ust, ek*(1-.10*np.clip((L[:, 2:3]-h[None])/140, 0, 1)), 0).max(0); hed = np.maximum(e, r0+bol*(j/m)**1.15); hed = (hed+np.roll(hed, 1)+np.roll(hed, -1)+.6*np.roll(hed, 2)+.6*np.roll(hed, -2))/4.2; dr = np.clip(hed-r, -ds*.35, ds*.94); r = r+dr; h = h-np.sqrt(np.maximum(ds*ds-dr*dr, (ds*.22)**2)); P.append(np.stack([r*c, r*s, h], 1))
    P = np.stack(P, 1); v = np.linspace(0, 1, m+1)[None, :, None]; rz = J['ruz']; P[..., 0:1] += rz[0]*v**1.7; P[..., 1:2] += rz[1]*v**1.7; P[..., 2:3] += .30*np.hypot(*rz)*v**2.4*np.clip(.5-.5*np.cos(fi-math.atan2(rz[1], rz[0])), 0, 1)[:, None, None] if np.hypot(*rz) > 1 else 0
    w = J['dal']*dalga*v[..., 0]**1.6*(np.sin(5*fi[:, None]-J['faz']+4.2*v[..., 0])+.6*np.sin(9*fi[:, None]+J['faz']*1.7+2)); P[..., 0] += w*c[:, None]; P[..., 1] += w*s[:, None]; P[..., 2] += .35*w
    ef = fi/(2*math.pi); kd = np.zeros(nf)
    for f0, g_ in kivrimlar(kiv, tohum): kd += g_*np.exp(-(((ef-f0+.5) % 1-.5)/(.34/kiv))**2)
    kd = (kd-kd.mean())[:, None]*amp*(.15+.85*v[..., 0]**1.1); P[..., 0] += kd*c[:, None]; P[..., 1] += kd*s[:, None]; P[..., 2] += .22*kd
    if J.get('tutam'):      # etek avuçta toplanmış: o yanda ucu yukarı çekilir
        fa, gu, kal = J['tutam']; w = np.exp(-((((fi-fa+math.pi) % (2*math.pi))-math.pi)/1.05)**2)[:, None]*gu*(boy/196.); P[..., 2] += w*v[..., 0]**1.25; P[..., 0] += w*.22*np.sin(np.clip(v[..., 0], 0, 1)*math.pi)*c[:, None]; P[..., 1] += w*.22*np.sin(np.clip(v[..., 0], 0, 1)*math.pi)*s[:, None]
    if J.get('tutam'):
        fa, gu, kal = J['tutam']; ia, ja = int(round((fa % (2*math.pi))/(2*math.pi)*nf)) % nf, int(round(.80*m)); H_ = P[ia, ja].copy() if J.get('tut_nokta') is None else J['tut_nokta']-np.array((*bel[:2], 0.)); J.setdefault('tut_nokta', None)
        if J['tut_nokta'] is None: J['tut_nokta'] = H_+np.array((*bel[:2], 0.))
        w2 = (.62*np.exp(-((((fi-fa+math.pi) % (2*math.pi))-math.pi)/.50)**2))[:, None]*np.exp(-((v[..., 0]-.80)/.24)**2); P += (H_-P)*w2[..., None]
    P[..., :2] += bel[:2]; P[..., 2] = np.maximum(P[..., 2], 9+7*np.sin(fi*6+1)[:, None]*v[..., 0]); return P
class Izgara:
    """yüzey ızgarasını (nf, m+1, 3) tuvale basar: ön ve arka maskeler, açı ve boy haritaları"""
    def __init__(s, T, g, P, boy, cev):
        import scipy.ndimage as nd
        s.P = P; nf, m1 = P.shape[:2]; Q = g(P); s.Q = Q; ker = 4; A = np.vstack([P, P[:1]]); uf, um = np.linspace(0, nf, nf*ker+1), np.linspace(0, m1-1, (m1-1)*3+1); X = np.stack([nd.map_coordinates(np.vstack([P[-3:], P, P[:4]])[..., c], np.meshgrid(uf+3, um, indexing='ij'), order=3, mode='nearest') for c in range(3)], -1); q = (g(X)-(T.x0, T.y0))*T.k; dz = g.dz(X); h, w = T.h, T.w; a, b, c_, d = q[:-1, :-1], q[1:, :-1], q[1:, 1:], q[:-1, 1:]; e1, e2 = c_-a, d-b; yon = e1[..., 0]*e2[..., 1]-e1[..., 1]*e2[..., 0]; D = (dz[:-1, :-1]+dz[1:, 1:])/2; s.on, s.ar, s.fi, s.v = np.zeros((h, w), np.uint8), np.zeros((h, w), np.uint8), np.zeros((h, w), f32), np.zeros((h, w), f32); sira = np.argsort(D.ravel()); H = np.stack([a, b, c_, d], 2); H = H+np.sign(H-H.mean(2, keepdims=True))*.55; H = np.round(H*16).astype(np.int32).reshape(-1, 4, 2); yon = yon.ravel(); n2 = D.shape[1]
        gor = (H[..., 0].max(1) > 0) & (H[..., 0].min(1) < w*16) & (H[..., 1].max(1) > 0) & (H[..., 1].min(1) < h*16)
        for i in sira:
            if not gor[i]: continue
            if yon[i] > 0: cv2.fillConvexPoly(s.on, H[i], 255, cv2.LINE_8, 4); cv2.fillConvexPoly(s.fi, H[i], float((i//n2+.5)/ker/nf), cv2.LINE_8, 4); cv2.fillConvexPoly(s.v, H[i], float((i % n2+.5)/n2), cv2.LINE_8, 4)
            else: cv2.fillConvexPoly(s.ar, H[i], 255, cv2.LINE_8, 4)
        s.boy, s.cev = boy, cev; s.T = T
    def cevre(s, m):
        """maskeden yumuşak çokgenler (birim)"""
        T = s.T; m = cv2.morphologyEx(m, cv2.MORPH_CLOSE, np.ones((5, 5), np.uint8)); b = cv2.GaussianBlur(m, (0, 0), 1.6*max(1, T.k)); C, _ = cv2.findContours((b > 127).astype(np.uint8), cv2.RETR_EXTERNAL, cv2.CHAIN_APPROX_NONE); o = []
        for c in C:
            if cv2.contourArea(c) < 60*T.k*T.k: continue
            q = c[:, 0].astype(np.float64); n = len(q); t = np.exp(-.5*(np.arange(-6, 7)/2.6)**2); t /= t.sum(); q = np.stack([np.convolve(np.r_[q[-6:, i], q[:, i], q[:6, i]], t, 'valid') for i in (0, 1)], 1)[::2]; o.append(q/T.k+(T.x0, T.y0))
        return sorted(o, key=lambda c: -len(c))
    def oku(s, M, X, Y): T = s.T; return cv2.remap(M, ((X-T.x0)*T.k).astype(f32), ((Y-T.y0)*T.k).astype(f32), cv2.INTER_LINEAR, borderMode=cv2.BORDER_REPLICATE)
    def cizgi(s, fi, v0=0., v1=1., n=14):
        """açısı sabit boy çizgisi (2B, birim) ve ne kadar öne baktığı"""
        nf, m1 = s.P.shape[:2]; a = (fi % 1)*nf; i = int(a) % nf; u = a-int(a); P = s.Q[i]*(1-u)+s.Q[(i+1) % nf]*u; t = np.linspace(v0, v1, n)*(m1-1); return np.stack([np.interp(t, np.arange(m1), P[:, c]) for c in (0, 1)], 1)
    def on_mu(s, fi, v=.7):
        nf, m1 = s.P.shape[:2]; i, j = int((fi % 1)*nf) % nf, int(v*(m1-1)); a, b, c, d = s.Q[i-1, j-1], s.Q[(i+1) % nf, j-1], s.Q[(i+1) % nf, min(m1-1, j+1)], s.Q[i-1, min(m1-1, j+1)]; e1, e2 = c-a, d-b; return e1[0]*e2[1]-e1[1]*e2[0] > 0
    def etekucu(s, v=1.):
        """etek ucunun öne bakan yayı (2B)"""
        nf, m1 = s.P.shape[:2]; j = int(round(v*(m1-1))); F = np.array([s.on_mu((i+.5)/nf, v) for i in range(nf)]); o, i0 = [], next((i for i in range(nf) if F[i] and not F[i-1]), 0)
        for t in range(nf+1):
            i = (i0+t) % nf
            if not F[i]: break
            o.append(s.Q[i, j])
        return np.array(o)
# ---------- renkler ve pişirme
LAPIS, TURUNCU, BORDO, YESIL, KAHVE, CAM, TEN, KOYU = R(.52, .125, .090), R(.050, .205, .56), R(.110, .060, .30), R(.10, .22, .085), R(.055, .13, .30), R(.60, .40, .075), R(.74, .70, .715), R(.10, .05, .06)
MUR = R(.075, .055, .062); ALT = R(.40, .665, .83)
def pisir(s, isik=(-.60, -.50, .62), alt=.50, gen=.44, wz=.20, koyu=.16):
    """yüzey katmanlarından BGRA (0..255). Levhadaki ışık: soldan ve üstten; kıvrımın ışıklı yanı altın, gerisi derin renkli cam"""
    nx, ny = s.N[..., 0], s.N[..., 1]; nz = np.sqrt(np.maximum(1-nx*nx-ny*ny, 0)); l = np.array(isik, f32); l /= np.linalg.norm(l); lam = nx*l[0]+ny*l[1]+nz*l[2]; O = .20+.80*s.O; te = np.clip(1-2*s.Q, 0, 1); al = np.clip(2*s.Q-1, 0, 1); ma = 1-te
    es = (lam*(.30+.70*O)-alt)/gen+.42*al; g = np.clip((es-s.T)/wz+.5, 0, 1)*ma; ay = np.clip(lam, 0, 1); gd = np.clip(.34+.74*ay*O, 0, 1.1); k = koyu*(.4+.6*s.O)+1.10*ay**1.25*O; kt = .42*(.40+.60*s.O)+.86*np.clip(lam*.9+.12, 0, 1)*O; hx, hy, hz = l[0], l[1], l[2]+1; hn = 1/math.sqrt(hx*hx+hy*hy+hz*hz); sp = np.clip((nx*hx+ny*hy+nz*hz)*hn, 0, 1)**60*s.P*ma*(1-g)*O; F = np.empty((*nx.shape, 3), f32)
    for i in range(3): v = s.C[..., i]*(k*ma*(1-g)+kt*te)+ALT[i]*gd*g+sp*(.55, .46, .44)[i]; F[..., i] = v*s.M+MUR[i]*(1-s.M)
    F = np.where(F > .86, .86+(1-np.exp(-(F-.86)/.14))*.14, F); return np.dstack([np.clip(F*255+.5, 0, 255), np.clip(s.A*255+.5, 0, 255)]).astype(np.uint8)
# ---------- parçalar
def bez_cizgi(s, P, w=2.2, derin=6., gen=7., a=.92, ic=None):
    """kıvrım: kara çukur çizgi, yanında ışık alan sırt"""
    P = [tuple(p) for p in P]; s.oluk(P, gen, -derin, uc=(.25, .35), ao=.30, ic=ic); s.cizgi(P, [w*.35, w, w*.85, w*.25], a, uc=(.3, .5), ic=ic)
def bacak(s, g, J, y, renk, pabuc=KAHVE*.55):
    k, d, a = J['kal'+y], J['diz'+y], J['ayak'+y]; o = float(g.olc(d)); u1, u2 = g(d)-g(k), g(a)-g(d); katli = u1 @ u2 < .10*np.hypot(*u1)*np.hypot(*u2); kw = dict(q=.5, ara=4.6, par=.35, kont=2.1, gr=8, golge=.5)
    if katli:      # diz bize dönük bükülü: baldır arkada kalır, uyluk onun üstüne ayrı boyanır
        pabuc_(s, g, J, y, pabuc, o); e2 = birim(a-d); uzuv(s, [tuple(p) for p in g(np.array([d-e2*10, d+(a-d)*.42, a]))], [44*o, 50*o, 31*o], renk, **kw); e1 = birim(d-k); uzuv(s, [tuple(p) for p in g(np.array([k, (k+d)/2, d-e1*4, d+e1*15, d+e1*25]))], [70*o, 66*o, 56*o, 44*o, 20*o], renk, **kw); return
    P = g(np.array([k, (k+d)/2, d, d+(a-d)*.42, a])); uzuv(s, [tuple(p) for p in P], [70*o, 66*o, 54*o, 50*o, 31*o], renk, **kw); pabuc_(s, g, J, y, pabuc, o)
def pabuc_(s, g, J, y, pabuc, o):
    a = J['ayak'+y]
    b = birim(V3(1, .16 if y == 'S' else -.16, 0)); t = J['burun'+y]; ile = b*math.cos(t)+V3(0, 0, 1)*math.sin(t); asa = birim(np.cross(np.cross(ile, V3(0, 0, -1)), ile)) if abs(ile[2]) < .98 else -b; asa = V3(0, 0, -1)*math.cos(t)+b*math.sin(t)
    yv = birim(np.cross(V3(0, 0, 1), b)); q = lambda f, u, w=0.: tuple(g(a+ile*f+asa*u+yv*w)); N_ = [(-23, 12, 11), (-24, -4, 12), (-10, -24, 14), (16, -21, 14), (38, -5, 16), (62, 5, 17), (80, 13, 9), (88, 20, 3), (80, 26, 8), (60, 28, 17), (28, 28, 17), (-6, 28, 14)]; Z_ = zarf_([q(f, u, w*v) for f, u, w in N_ for v in (-1, 1)]); C_ = birles(s, [Z_])[0]; n3 = V3(g.F[1], g.L[1], .25); dis = 1 if yv @ n3 > 0 else -1
    s.sek(C_, pabuc, 13, us=.6, yon=8, ara=4.2, q=.5, par=.5, kont=2.2, golge=.45, gr=6); s.cizgi([q(-23, 20, 12*dis), q(4, 22, 14*dis), q(40, 22, 17*dis), q(70, 21, 13*dis), q(86, 21, 2)], [.6, 1.6, 1.6, 1.2, .4], .85); s.cizgi([q(10, -20, 0), q(34, -4, 0), q(62, 6, 0)], [.4, 1.4, .3], .6)
    H_ = [(-17+34*(1-math.cos(v))/2, -19-4*math.sin(v), 14*math.sin(v)*dis) for v in np.linspace(0, math.pi, 7)]; s.serit([q(*v) for v in H_], 7*o, ALTIN*1.1, ara=3.4, kont=1.3, gr=3)
def etek_ciz(s, g, J, iz, renk, kiv, kenar=8., cicek=0, tohum=3, on=True, ara=5.2, kab=20., par=.42, ic_renk=None, derin=1.):
    """on=False: arkada kalan iç yüz. kiv: kıvrım sayısı"""
    if not on:
        for C in iz.cevre(cv2.bitwise_or(iz.on, iz.ar))[:1]: s.sek(C, (renk*.30 if ic_renk is None else ic_renk), 8, us=.8, q=.5, par=.05, kont=2.2, golge=0, koyu=.6, genis=26, tugla=0., yaprak=9.)
        return
    r = np.random.default_rng(tohum); fz, bz = iz.fi, iz.v; Cs = iz.cevre(iz.on); rol = np.zeros((s.h, s.w), f32); KV = kivrimlar(kiv, tohum); F = [q[0] for q in KV]
    for f0, g_ in KV: d = (fz-f0+.5) % 1-.5; w = .31/kiv*(.85+.3*g_); rol += np.exp(-(d/w)**2)*np.clip(bz*1.4+.02, 0, 1)*13*g_*derin
    rol = cv2.GaussianBlur(rol, (0, 0), 1.6*s.k); faz = lambda X, Y: iz.oku(iz.v, X, Y)*iz.boy; lif = lambda X, Y: iz.oku(iz.fi, X, Y)*iz.cev
    for C in Cs[:3]: s.sek(C, renk, kab, us=.6, ara=ara, buk=.10, q=.5, par=par, kont=2.4, golge=.45, gr=9, koyu=.32, genis=18, faz=faz, lif=lif, tugla=2.0, rol=rol)
    ic = (cv2.erode(iz.on, np.ones((3, 3), np.uint8)) > 0).astype(f32)
    if cicek:      # altın serpme çiçek: beze bağlı
        for i in range(cicek):
            f, v = r.random(), .30+.64*r.random()
            if not iz.on_mu(f, v): continue
            p = iz.cizgi(f, v, v+.001, 2)[0]
            for t_ in range(5): a = t_*2*math.pi/5+i; e = p+np.array((math.cos(a), math.sin(a)*.8))*5.4; s.boya([tuple(p+(e-p)*.35), tuple(e)], [3.4, 2.4], ALTIN*1.4, .95, kuru=0., uc=(.9, .9), ic=ic, q=1., t=0.)
    for i, f0 in enumerate(F):
        f = f0+.5/kiv*(1+.3*r.uniform(-1, 1))
        if iz.on_mu(f, .75): a = .18+.25*r.random(); bez_cizgi(s, iz.cizgi(f, a, .985), 2.0+r.random(), 6*derin, 6.5, ic=ic)
    if kenar:
        E = iz.etekucu(1.)
        if len(E) > 4: s.serit([tuple(p) for p in E[::3]]+[tuple(E[-1])], kenar, ALTIN*1.05, kab=3.4, ara=3.6, kont=1.5, golge=.3, gr=3)
def zarf_(Ps, n=60):
    """2B nokta kümesinin dış zarfı"""
    return cv2.convexHull(np.asarray(Ps, f32).reshape(-1, 1, 2))[:, 0].astype(np.float64)
def halka3(M, a, b, ra, rb, n=40): t = np.linspace(0, 2*math.pi, n, endpoint=False)[:, None]; return M+a*np.cos(t)*ra+b*np.sin(t)*rb
def birles(s, L):
    """çokgenleri maske üstünde birleştirir, yumuşak dış çevre döner"""
    m = np.zeros((s.h, s.w), np.uint8)
    for P in L: cv2.fillPoly(m, [np.round((np.asarray(P)-(s.x0, s.y0))*s.k*16).astype(np.int32)], 255, cv2.LINE_AA, 4)
    i = Izgara.__new__(Izgara); i.T = s; return i.cevre(m)[0], m.astype(f32)/255
def govde(s, g, J, renk):
    """ceket: omuzdan bele; omuz eğimi ensedeki yakadan kola iner"""
    d, f, l, C = J['d'], J['f'], J['l'], J['C']; om = lambda y, r: g(halka3(J['om'+y]-d*2, g_sag(g), V3(0, 0, 1), r, r)); bel = g(halka3(J['bel']-d*6, J['l0'], J['f0'], 63, 50)); gog = g(halka3(C-d*78, l, f, 90, 60)); ust = g(halka3(C-d*4, l, f, 84, 48)); ense = g(halka3(J['boyun']-d*34, l, f, 46, 42))
    P, m = birles(s, [zarf_(np.vstack([om('S', 43), om('G', 43), gog, ust])), zarf_(np.vstack([gog, bel])), zarf_(np.vstack([ense, ust, om('S', 18), om('G', 18)]))]); on = g(C+f*50); s.sek(P, renk, 60, us=.62, yon=math.degrees(math.atan2(*(g(J['bel'])-g(C))[::-1]))+96, ara=5.2, buk=.38, q=.5, par=.42, kont=2.6, golge=.5, gr=11, koyu=.34, genis=22, tugla=2.0); return m
def g_sag(g): return V3(g.F[0], g.L[0], 0)/max(1e-9, math.hypot(g.F[0], g.L[0]))      # ekranda sağa bakan yatay yön
def yuzey(J, a, u, r):
    """ceketin üstünde nokta: a ön ortadan açı (rad, sola +), u: omuz çizgisinden aşağı 0..1 (bel)"""
    d, f, l = J['d'], J['f']*(1-u)+J['f0']*u, J['l']*(1-u)+J['l0']*u; ra, rb = (92*(1-u)+63*u), (58*(1-u)+50*u); return J['C']+(J['bel']-J['C'])*u+l*math.sin(a)*ra*r+f*math.cos(a)*rb*r
def ceket_ayrinti(s, g, J, m, renk, yaka=True):
    ic = m; Y = lambda *L: [tuple(g(yuzey(J, a, u, 1.))) for a, u in L]
    for P, w, dr in ((Y((1.25, .10), (.95, .34), (.50, .62), (.10, .96)), 2.6, 9), (Y((1.45, .30), (1.05, .56), (.62, .97)), 2.4, 8), (Y((-1.0, .16), (-.62, .40), (-.30, .70), (-.16, .98)), 2.5, 9), (Y((-1.25, .42), (-.90, .66), (-.60, .97)), 2.1, 7), (Y((1.75, .24), (1.60, .55), (1.35, .96)), 2.2, 7), (Y((.55, .16), (.32, .40), (.02, .70)), 1.7, 6)): bez_cizgi(s, P, w, dr, 8., ic=ic)
    s.serit(Y((.06, -.02), (.03, .35), (0, .70), (0, .98)), 8, ALTIN*1.02, kab=3, ara=3.8, kont=1.4, golge=.35, gr=4)
    B = [tuple(g(J['bel']+J['l0']*math.sin(a)*66+J['f0']*math.cos(a)*53)) for a in np.linspace(-1.9, 1.9, 9)]; B = [q for q, a in zip(B, np.linspace(-1.9, 1.9, 9)) if g.dz(J['bel']+J['l0']*math.sin(a)*66+J['f0']*math.cos(a)*53) > g.dz(J['bel'])-14]; s.serit(B, 19, TURUNCU*.9, kab=7, ara=4.2, kont=2., golge=.6, gr=7, q=.7)
    if yaka:      # geniş devrik yaka: omuzlara yayılır, altın kenarlı
        d, f, l, b = J['d'], J['f'], J['l'], J['boyun']-J['d']*30; t = np.linspace(-2.5, 2.5, 13); D = [b+l*math.sin(a)*(82+8*math.cos(a*3))+f*math.cos(a)*(62+10*math.cos(a))-d*(16+30*max(0, math.cos(a))+8*abs(math.sin(a))) for a in t]; I = [b+l*math.sin(a)*42+f*math.cos(a)*38+d*12 for a in t]; on = [i for i in range(13) if g.dz(D[i]) > g.dz(b)-34]; D, I = [tuple(g(D[i])) for i in on], [tuple(g(I[i])) for i in on]
        s.sek([(*I[0], 1), *I[1:-1], (*I[-1], 1), (*D[-1], 1), *D[::-1][1:-1], (*D[0], 1)], renk*1.12, 13, us=.6, yon=8, ara=4.4, q=.5, par=.4, kont=2.2, golge=.7, gr=9, gy=6, tugla=2.0); s.serit(D, 7.5, ALTIN*1.08, kab=3.2, ara=3.6, kont=1.4, golge=.35, gr=4)
def kol(s, g, J, y, ceket, yen, kap=True, hand=None):
    """turuncu yenli kol, ceketin kısa ve geniş kolunun içinden çıkar. hand: 'yumruk' | 'acik' | None"""
    O_, D_, E_ = J['om'+y], J['dir'+y], J['el'+y]; P3 = [O_, O_+(D_-O_)*.55, D_, D_+(E_-D_)*.5, E_]; P = [tuple(q) for q in g(np.array(P3))]; o = float(g.olc(D_)); uz = lambda W: [w*o for w in W]
    c3 = O_+(D_-O_)*.60; e = birim(D_-O_); a_ = birim(np.cross(e, V3(g.F[1], g.L[1], .12))); b_ = birim(np.cross(e, a_)); ag = g(halka3(c3, a_, b_, 47, 40)); s.sek(ag, KOYU*.7, 4, q=.5, par=0., kont=1.8, golge=.5, gr=8, tugla=0., yaprak=9.)
    uzuv(s, P, uz([58, 66, 70, 58, 43]), yen, q=.5, ara=4.6, par=.40, kab=.46, kont=2.3, golge=.55, gr=9); Q = yol(P, False, 14); n = len(Q); T = np.gradient(Q, axis=0); T /= np.maximum(np.hypot(*T.T), 1e-6)[:, None]; N = np.stack([-T[:, 1], T[:, 0]], 1); W = np.interp(np.linspace(0, 1, n), np.linspace(0, 1, 5), uz([58, 66, 70, 58, 43]))
    ic_ = np.cross(np.append(g(D_)-g(O_), 0), np.append(g(E_)-g(D_), 0))[2]; yan = 1 if ic_ > 0 else -1      # dirseğin iç yanı
    for u, h in ((.40, .74), (.47, .92), (.54, .98), (.61, .86), (.70, .55), (.80, .42)): i = int(u*(n-1)); j = min(n-1, i+int(.05*n)); bez_cizgi(s, [Q[i]+N[i]*yan*W[i]*.48, Q[(i+j)//2]+N[i]*yan*W[i]*(.48-.34*h), Q[j]+N[j]*yan*W[j]*(.48-.80*h)], 1.7, 5, 5.)
    i = int(.94*(n-1)); s.serit([Q[i]-N[i]*W[i]*.56, Q[i]+T[i]*3, Q[i]+N[i]*W[i]*.56], 11*o, ALTIN*1.08, ara=3.6, kont=1.6, gr=4)
    if hand: el_koy(s, g, J, y, hand, o)
    if kap:      # ceketin kolu: omuzdan şişip bilezikte büzülen bol kol; kökü gövdeyle kaynaşır
        A3 = O_-J['d']*2; mid = O_+(D_-O_)*.36; p0, p1 = g(A3), g(c3); L = max(1., np.hypot(*(p1-p0))); t = (p1-p0)/L; nn = np.array((-t[1], t[0])); so = lambda X, Y: ss((X-p0[0])*t[0]+(Y-p0[1])*t[1], -26*o, 14*o)
        H, _ = birles(s, [zarf_(np.vstack([g(halka3(A3, g_sag(g), V3(0, 0, 1), 42, 42)), g(halka3(mid, a_, b_, 57, 50))])), zarf_(np.vstack([g(halka3(mid, a_, b_, 57, 50)), g(halka3(c3, a_, b_, 49, 42))]))])
        rol = np.zeros((s.h, s.w), f32); q = (s.X-p0[0])*nn[0]+(s.Y-p0[1])*nn[1]; b_y = np.clip(((s.X-p0[0])*t[0]+(s.Y-p0[1])*t[1])/L, 0, 1)
        for v, a in ((-36, 6), (-15, 8), (8, 7), (29, 8), (45, 5)): rol += a*np.exp(-((q-v*o*(.55+.55*np.sin(b_y*math.pi*.8)))/(7.5*o))**2)*np.sin(np.clip(b_y*1.15, 0, 1)*math.pi)**.6
        s.sek(H, ceket*1.04, 30, us=.55, yon=math.degrees(math.atan2(t[1], t[0]))+90, ara=5., buk=.4, q=.5, par=.45, kont=2.4, golge=.5, gr=9, koyu=.3, solma=so, tugla=2.0, rol=rol)
        for v, w in ((-.62, 1.8), (-.16, 1.6), (.36, 1.9), (.78, 1.5)): bez_cizgi(s, [p0+nn*v*30*o+t*L*.16, p0+nn*v*50*o+t*L*.55, p1+nn*v*45*o-t*4], w, 6, 6.)
        on = [q for q in halka3(c3, a_, b_, 50, 43, 48)]; k_ = [i for i in range(48) if (on[i]-c3) @ (V3(g.F[1], g.L[1], 0)) > -4]; i0 = next((k_[i] for i in range(len(k_)) if (k_[i]-1) % 48 not in k_), k_[0]); arc = [on[(i0+i) % 48] for i in range(len(k_))]; A2 = g(np.array(arc)); M_ = A2.mean(0); A2 = A2+t*(9*o*np.sin(np.linspace(0, math.pi, len(A2))))[:, None]*(1 if (A2[len(A2)//2]-M_) @ t > -6 else -1); s.serit([tuple(q) for q in A2[::3]]+[tuple(A2[-1])], 8.5*o, ALTIN*1.06, kab=3.4, ara=3.6, kont=1.5, golge=.5, gr=5)
def el_koy(s, g, J, y, cins, o):
    """bilekten sonra el. yumruk: sapı kavrar (sapın yönü J['sap'+y], derece); acik: parmaklar açık"""
    E_, D_ = g(J['el'+y]), g(J['dir'+y]); e = birim(E_-D_); a = math.atan2(e[1], e[0]); c = E_+e*20*o; b = 12.4*o; J['tut'+y] = c
    if cins == 'yumruk': rot = J.get('sap'+y, math.pi/2); yumruk(s, *c, b, rot=rot-math.pi/2, yan=J.get('yan'+y, 1), renk=TEN)
    else:
        n = np.array((-e[1], e[0]))*(1 if y == 'S' else -1)*J.get('avuc'+y, 1); q = lambda u, v: tuple(E_+e*u*o+n*v*o); ac = J.get('acik'+y, 1.); q0 = q; dr = .60+.40*min(1., ac/.7); q = lambda u, v: q0(u, v*(1 if u < 45 else dr))      # acik küçükse parmaklar bitişir
        el_ciz(s, [q(2, -15), q(16, -21), q(36, -23), q(47, -14), q(48, 6), q(40, 20), q(20, 20), q(2, 14)], [([q(43, 17), q(58, 24+4*ac), q(68, 30+7*ac)], 11*o), ([q(47, 7), q(67, 11+2*ac), q(84, 14+4*ac)], 12.4*o), ([q(47, -5), q(70, -4), q(90, -5)], 12.8*o), ([q(43, -16), q(64, -19-3*ac), q(82, -23-6*ac)], 12*o)], ([q(14, -17), q(26, -33-3*ac), q(40, -44-6*ac)], 13*o, -1), kab=12*o, cizgiler=[([q(16, -8), q(28, 2), q(34, 14)], [.3*o, 1.1*o, .3*o], .4)], kont=1.7)
RAHIP = dict(ceket=LAPIS, yen=TURUNCU, ic=BORDO, corap=KAHVE*1.25)
def ciz(poz, g, kutu, k, giy=RAHIP, elS='acik', elG='yumruk', etekli=True, tohum=1, kolsira=('G', 'S'), ustu=True):
    """-> (BGRA, bilgi). kutu: (x0,y0,x1,y1) birim"""
    J = iskelet(poz); [J.__setitem__(a, poz[a]) for a in ('tutam', 'sapS', 'sapG', 'yanS', 'yanG', 'avucS', 'avucG', 'acikS', 'acikG') if a in poz]; s = Boya(kutu, k, tohum); uzak, yakin = kolsira
    if etekli:
        P2 = etek(J, 196, 62, dalga=1.25, rb=(66, 55), kiv=10, tohum=9, amp=14); P1 = etek(J, 262, 46, kiv=9, tohum=5, amp=11); I1, I2 = Izgara(s, g, P1, 262, 620), Izgara(s, g, P2, 196, 660); etek_ciz(s, g, J, I1, giy['ic'], 8, on=False); sir = sorted('SG', key=lambda y: g.dz(J['diz'+y])+g.dz(J['ayak'+y]))
        for y in sir: bacak(s, g, J, y, giy['corap'])
        etek_ciz(s, g, J, I1, giy['ic'], 9, 7, cicek=54, tohum=5, derin=.8); etek_ciz(s, g, J, I2, giy['ceket'], 10, 9, tohum=9)
    if ustu:
        if J.get('tut_nokta') is not None: J['dirS'], J['elS'] = iki(J['omS'], J['tut_nokta']+birim(np.append(J['tut_nokta'][:2]-J['bel'][:2], 0))*12+V3(0, 0, 14), UST, ON, J['f']*-1+J['l']*.8+V3(0, 0, .15))
        kl = lambda y: kol(s, g, J, y, giy['ceket'], giy['yen'], hand=elS if y == 'S' else elG); on = (g.dz(J['el'+uzak]) > g.dz(J['C'])+46 and poz.get('onde') is None) or poz.get('onde')
        if not on: kl(uzak)
        m = govde(s, g, J, giy['ceket']); ceket_ayrinti(s, g, J, m, giy['ceket'])
        if on: kl(uzak)
        kl(yakin)
    b = {a: [float(v) for v in g(J[a])] for a in ('boyun', 'omS', 'omG', 'dirS', 'dirG', 'elS', 'elG', 'bel', 'ayakS', 'ayakG')}; [b.__setitem__(a, [float(v) for v in J[a]]) for a in ('tutS', 'tutG') if a in J]; [b.__setitem__('yer'+y, [float(v) for v in g(J['ayak'+y]*(1, 1, 0)+J['f0']*(18, 18, 0))]+[float(J['ayak'+y][2])]) for y in 'SG']; b['bas'] = float(math.atan2(g(J['boyun'])[0]-g(J['bel'])[0], -(g(J['boyun'])[1]-g(J['bel'])[1]))); return pisir(s), b
def goster(im, zemin=(46, 52, 40)): a = im[..., 3:].astype(f32)/255; return (im[..., :3]*a+np.array(zemin, f32)*(1-a)).astype(np.uint8)
