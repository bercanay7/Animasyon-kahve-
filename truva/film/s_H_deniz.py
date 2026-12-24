"""Çizgili deniz: gerçek levhanın deniz minesi (Cleveland 1974.40, CC0; çizgileri kapatılmış) perspektife yatırılır, üstüne ustanın dalga çizgileri tek tek çizilir. Her çizgi gerçek bir yükseltiyi izler (taş halkası, kabartı, iz); öndeki tümsek arkadakini örter.
  F, E = deniz(yh, zz, t, olay, dal, ada_x)   yh: ufkun ekran y'si (1080p px) · zz: yakınlık · olay(X, D, t) -> yükselti (dünya birimi) ya da None · dal: 1 dalgalı .. 0 çarşaf gibi dümdüz
  yer(X, D, yh, zz, y=0) -> ekran (x, y, px/birim)   X yana, D uzaklık (kameradan), y yukarı; kamera 1 birim yüksekte
  İkinci turun ekleri (verilmezse eski görüntü aynen): sx: deseni ve suyu ekranda yana kaydırır (zz=1 px) · yeni=True: düğmesiz, kayalı, köpüklü ada (parca/sH_ada), uzakta seyrelen çizgiler, kenara kadar uzanan satırlar · golge: [(noktalar (X,D), yarı en birim, güç)] suyun altındaki gölgeler · aks: adanın sudaki yansıması"""
import functools, numpy as np, cv2, math
import motor as M
from motor import f32, S, W, H, levha
FO = 1400.                                            # odak (px, 1080p); kamera yüksekliği 1 birim
@functools.lru_cache(1)
def doku():
    q = [q for q in levha('levha_z').d if q[0] == 2][0]; k, ox, oy, A = q[:4]; x0, y0, x1, y1 = 722, 1252, 1486, 1764; T = np.asarray(A[int((y0-oy)*k):int((y1-oy)*k), int((x0-ox)*k):int((x1-ox)*k)])
    T = cv2.morphologyEx(T, cv2.MORPH_CLOSE, cv2.getStructuringElement(cv2.MORPH_ELLIPSE, (5, 11))); T = cv2.GaussianBlur(T, (0, 0), 2.2).astype(f32)/255; al = cv2.GaussianBlur(T, (0, 0), 90); T = np.clip(T*(al.mean((0, 1))/np.maximum(al, .05))**.6, 0, 1); o = []
    while k > .2: o.append((k, T)); T = cv2.resize(T, None, fx=.5, fy=.5, interpolation=cv2.INTER_AREA); k /= 2
    return o
B0, B1 = .62, .0044                                   # satırın büyütmesi (px/doku birimi) = B0+B1*p
def m_(p): return B0+B1*p
def v_(p): return np.log(1+p*B1/B0)/B1
def p_(v): return (np.exp(v*B1)-1)*B0/B1
def yer(X, D, yh=640., zz=1., y=0., cx=0.): q = FO*zz/D; return 960+(X-cx)*q, yh+(1-y)*q, q
def tersi(sx, sy, yh=640., zz=1.): D = FO*zz/max(1e-3, sy-yh); return (sx-960)*D/(FO*zz), D
ARA = 6.4                                             # çizgi aralığı (doku birimi)
@functools.lru_cache(1)
def cizgiler():
    """her satır için [(u0,u1,kalınlık,eğiklik)] kesik çizgiler; satır v = j*ARA"""
    r = np.random.default_rng(162); L = []
    for j in range(1, 108):
        x = -900-r.uniform(0, 60); o = []
        while x < 1700:
            b = r.uniform(60, 250)*(1 if r.random() > .25 else .45); o.append((x, x+b, r.uniform(.72, 1.25), r.normal(0, .5), r.normal(0, .35))); x += b+(r.uniform(3, 15) if r.random() > .30 else r.uniform(-16, -3))
        L.append((j*ARA+r.normal(0, .30), o))
    return L
@functools.lru_cache(1)
def cizgiler2():
    """aynı satırlar, iki yana uzatılmış (geniş kadrajda kenar boş kalmasın)"""
    r = np.random.default_rng(163); L = []
    for v, o in cizgiler():
        o = list(o)
        for x0, x1 in ((-2300, o[0][0]-5), (o[-1][1]+5, 3000)):
            x = x0
            while x < x1: b = min(x1-x, r.uniform(60, 250)*(1 if r.random() > .25 else .45)); o.append((x, x+b, r.uniform(.72, 1.25), r.normal(0, .5), r.normal(0, .35))); x += b+r.uniform(3, 15)
        L.append((v, o))
    return L
def dalga(u, v, t=0.):
    """ustanın öbek öbek dalgası (doku birimi)"""
    a = 3.6*np.sin(u/24.+v*.055+1.2*math.sin(v*.031)+t*.55)*(.55+.45*np.sin(u/57.+v*.021-t*.2)); b = 1.5*np.sin(u/10.5-v*.08+2*math.sin(v*.05)-t*.9)*(.4+.6*np.sin(u/33.-v*.03)**2); return a+b+1.7*np.sin(u/83.+v*.012+t*.3)
@functools.lru_cache(1)
def gok():
    """gök levhası; pencere kenardan taşınca kaba düzeye düşmez (netlik bir karede sıçramasın)"""
    L = levha('y_deniz')
    class G(M.Levha):
        def __init__(s): s.ad, s.d = L.ad, L.d
        def sec(s, z, *a): u = [q for q in s.d if q[0] >= z*.98]; return min(u, key=lambda q: q[0]) if u else max(s.d, key=lambda q: q[0])
    return G()
def deniz(yh=640., zz=1., t=0., olay=None, dal=0., ada_x=560., gokz=4.6, isik=1., cx=0., ada=1., cizik=1., bul=0., sx=0., yeni=False, golge=None, aks=1.):
    F, E = gok().ciz((ada_x, 150-(yh-540)/(gokz*zz), gokz*zz), kenar=cv2.BORDER_REFLECT_101) if yh > 4 else M.kara(); F = F.copy(); y0 = max(0, int(yh*S)); kg = (ada_x, 150-(yh-540)/(gokz*zz), gokz*zz)
    if yeni and yh > 4: M.koy((F, E), 'sH_gok', kam=kg)
    if yeni and y0 >= H and ada > 0: M.koy((F, E), 'sH_ada', kam=kg, a=ada)
    if y0 >= H: return F, E
    if bul > .05 and y0 > 8: q = cv2.GaussianBlur(cv2.resize(F[:y0], (W//2, y0//2), interpolation=cv2.INTER_AREA), (0, 0), max(.3, bul*S/2)); m_o = min(1., bul/1.5); F[:y0] = F[:y0]*(1-m_o)+cv2.resize(q, (W, y0), interpolation=cv2.INTER_LINEAR)*m_o      # yakındaki başlara odaklanınca gök yumuşar
    n = H-y0; y = (np.arange(y0, H)-yh*S+.5)/S/zz; P = np.broadcast_to(y[:, None], (n, W)).astype(f32); sh = None; LZ = [(v, o, float(p_(v))) for v, o in (cizgiler2() if yeni else cizgiler())]; pm = (1080-yh)/zz; LZ = [q for q in LZ if q[2] < pm*1.9+30]; G = None      # P: tabandaki satır (1080p px, zz=1)
    if olay is not None:
        pc = np.array([q[2] for q in LZ]); ek = np.r_[1.2, (pc[1:]+pc[:-1])/2, pc[-1]*1.08]; pr = np.sort(np.r_[pc, ek]); ci = np.searchsorted(pr, pc); D = FO/pr; xs = np.linspace(0, W, W//(4 if W > 1400 else 3)+1); X = ((xs/S-960)[None]/zz+sx)*(D/FO)[:, None]+cx; h = olay(X, np.broadcast_to(D[:, None], X.shape), t)
        if h is not None and np.abs(h).max() > 1e-4:
            Y_ = pr[:, None]-h*(FO/D)[:, None]; Mi = np.minimum.accumulate(Y_[::-1], 0)[::-1]; G = (pr, ci, Y_, Mi, xs); Mi2 = Mi+np.arange(len(pr))[:, None]*1e-4; dh = np.gradient(h, axis=0)/np.gradient(np.log(D))[:, None]*6; g = np.clip(-dh*.85, -.34, .34)+np.clip(h*.55, -.10, .20); ad = 2 if n > 300 else 1; yy_ = y[::ad]; Pk, Gk = np.empty((len(yy_), len(xs)), f32), np.empty((len(yy_), len(xs)), f32)
            for j in range(len(xs)): Pk[:, j] = np.interp(yy_, Mi2[:, j], pr); Gk[:, j] = np.interp(Pk[:, j], pr, g[:, j])
            P = cv2.resize(Pk, (W, n), interpolation=cv2.INTER_LINEAR); sh = cv2.resize(cv2.GaussianBlur(Gk, (0, 0), 1.6), (W, n), interpolation=cv2.INTER_LINEAR)
    xe = ((np.arange(W, dtype=f32)+.5)/S-960)/zz; mb = m_(P); u = (xe[None]+sx+cx*P)/mb+380; v = v_(P); L = doku(); mm = float(m_(y[-1])*zz*S); k, T = next((q for q in reversed(L) if q[0] >= mm*.5), L[0]); C = cv2.remap(T, u.astype(f32)*k, v.astype(f32)*k, cv2.INTER_LINEAR, borderMode=cv2.BORDER_REFLECT)
    pp = np.clip(P/420., 0, 1); C = C*(1.08+.20*pp)[..., None]*np.array((1.03, .985, .97), f32); uz = np.exp(-P/60.)[..., None]; C = C*(1-.26*uz)+np.array((.56, .44, .38), f32)*.26*uz                              # ufka doğru göğü tutar
    if ada > 0: ax = np.abs(xe-(560-ada_x)*gokz)/(128.*gokz); yan = (np.exp(-(P/(120.*np.clip(1.02-ax[None]**2, .03, 1)))**2)*np.clip(1.10-ax[None]*1.05, 0, 1)*ada)[..., None]; C = C*(1-.40*yan)+np.array((.13, .15, .11), f32)*.40*yan          # adanın sudaki aksi
    if sh is not None: C = C*(1+np.where(sh > 0, sh*1.0, sh*1.15))[..., None]
    if golge:                                         # suyun altından gelen uzun koyu gölge: yüzeyin çizgileri üstünde kalır
        q = 4; gm = np.zeros((n//q+1, W//q+1), np.uint8)
        for Pg, w_, g_ in golge:
            Pg = np.asarray(Pg, np.float64); w_ = np.broadcast_to(w_, (len(Pg),)); f = FO*zz/Pg[:, 1]; px = (960+(Pg[:, 0]-cx)*f-sx*zz)*S/q; py = (yh+f)*S/q-y0/q; o = np.argsort(-Pg[:, 1]); t_ = np.zeros_like(gm)
            for a_, b_ in zip(range(len(Pg)-1), range(1, len(Pg))): cv2.line(t_, (int(px[a_]*8), int(py[a_]*8)), (int(px[b_]*8), int(py[b_]*8)), int(255*min(1, g_)), max(1, int(w_[a_]*f[a_]*S/q*.86)), cv2.LINE_AA, 3)
            gm = np.maximum(gm, t_)
        gm = cv2.GaussianBlur(gm.astype(f32)/255, (0, 0), 3.4*S*zz/1.2); gm = cv2.resize(gm, (gm.shape[1]*q, gm.shape[0]*q), interpolation=cv2.INTER_LINEAR)[:n, :W, None]; C = C*(1-.88*gm)+np.array((.12, .082, .035), f32)*.88*gm
    # çizgiler: tek maskeye, uzaktan yakına
    m = np.zeros((n, W), np.uint8); oy = yh*S-y0
    for i, (v0, O, p0) in enumerate(LZ):
        q = m_(p0); sey = 1.
        if yeni: ar_ = ARA*q*zz; sey = float(M.sg(ar_, 5.2, 8.5)) if i % 2 else float(M.sg(ar_, 2.6, 4.4)) if i % 4 == 2 else 1.
        if sey < .04: continue
        ks = q*zz*S; ta = max(.50, (.40+.52*q))*zz**.7*S*cizik; Y0 = p0*zz*S+oy
        if Y0 > n+260*S: break
        for a, b, kn, eg, eg2 in O:
            xa, xb = ((a-380)*q-cx*p0-sx)*zz*S+W/2, ((b-380)*q-cx*p0-sx)*zz*S+W/2
            if xb < -4 or xa > W+4: continue
            nn = int(np.clip((xb-xa)/(9*S), 5, 60)); w = np.linspace(0, 1, nn); x = xa+(xb-xa)*w; uu_ = a+(b-a)*w; d = dalga(uu_, v0, t)*dal+(eg*(w-.5)+eg2*np.sin(w*5+a))*(.45+.55*dal); yy_ = Y0+d*ks*.82; gor = np.ones(nn)
            if G is not None:
                pr, ci, Y_, Mi, xs = G; jx = np.clip(x/W*(len(xs)-1), 0, len(xs)-1.001); j0 = jx.astype(int); f = jx-j0; r = ci[i]; Yk = Y_[r, j0]*(1-f)+Y_[r, j0+1]*f; Mk = Mi[r, j0]*(1-f)+Mi[r, j0+1]*f; yy_ = yy_+(Yk-p0)*zz*S; gor = np.clip(1-(Yk-Mk)/3., 0, 1)
            th = ta*kn*np.clip(np.minimum(w, 1-w)*5+.18, 0, 1)*gor*.5*sey+.0
            if gor.max() < .05: continue
            Q = np.stack([np.r_[x, x[::-1]], np.r_[yy_-th, (yy_+th)[::-1]]], 1); cv2.fillPoly(m, [np.round(Q*16).astype(np.int32)], 255, cv2.LINE_AA, 4)
    al = m.astype(f32)[..., None]*(1/255.)*(.92*np.clip(.42+P/120., 0, 1))[..., None]; C = C*(1-al)+np.array((.115, .095, .10), f32)*al
    a = np.clip((np.arange(y0, H)-yh*S+.5), 0, 1)[:, None, None]; F[y0:] = F[y0:]*(1-a)+C*a*isik; E[y0:, :, 0] *= 1-a[..., 0]; E[y0:, :, 1:] = E[y0:, :, 1:]*(1-a)+.5*a
    if yeni and ada > 0 and yh > 4:
        if aks > 0: M.koy((F, E), 'sH_ada', None, 152.4, kam=kg, sy=-.42, a=.42*aks*ada, bul=1.2*zz, dolu=((.10, .10, .085), .35))      # ters aks, sonra adanın kendisi suyun üstüne oturur
        M.koy((F, E), 'sH_ada', kam=kg, a=ada, bul=bul*.8)
    return F, E
# ---------- su olayları (yükselti alanları)
def halka(X, D, x0, d0, u, A=.05, hiz=.9, k=9., en=.55, som=.85):
    """taşın halkası: u saniye önce (x0,d0)'a düştü"""
    if u <= 0: return 0.
    r = np.sqrt((X-x0)**2+(D-d0)**2); c = hiz*u; return A*np.cos(k*(r-c))*np.exp(-((r-c*.82)/(en*(.35+.55*u)))**2)*min(1., u*7)*math.exp(-u*som)/(1+.55*u)
def kabarti(X, D, x0, d0, A=.2, r=.8, rd=None): return A*np.exp(-((X-x0)/r)**2-((D-d0)/(rd or r*1.3))**2)
def iz(X, D, x0, d0, A=.06, aci=.30, boy=9., en=.22):
    """yüzenin ardında açılan V (kameraya doğru yüzer: iz uzağa açılır)"""
    g = np.clip(D-d0, 0, None); w = g*aci; e = en*(1+.12*g); d = np.abs(X-x0); return A*(np.exp(-((d-w)/e)**2)-.45*np.exp(-((d-w+e*1.7)/e)**2))*np.exp(-g/boy)*M.sg(D-d0, -.25, .35)
def sicrat(K, x, y, r, u, tohum=0, n=15, a=1., yuk=1., ince=1.):
    """suyu yaran şeyin taç gibi sıçraması: ak damla dilleri, siyah çizgi (ekran, 1080p px); u 0..1"""
    if u <= 0 or u >= 1: return K
    F, E = K; q = np.random.default_rng(tohum+41); T = [(q.random(4), i) for i in range(n)]
    for (a_, b, c, d), i in T:
        th = math.pi*(1.02-1.04*(i+.5)/n)+(a_-.5)*.25; h = r*(.75+1.5*b)*(1.2-.5*abs(math.cos(th)))*yuk; g = u*(1.05+.5*c); yk = h*(2.6*g-2.35*g*g); X = x+r*math.cos(th)*(.80+1.0*g*(.5+d)); Y = y-yk; k = r*(.040+.075*d*d)*(1-.6*u)*ince; yon = math.atan2(-(2.6-4.7*g)*h, r*math.cos(th)*(.5+d)); c_, s_ = math.cos(yon), math.sin(yon); L = k*(3.1-1.6*g)*(1 if ince >= 1 else .62); al = a*min(1, (1-u)*3.2)
        e = M.egri(np.array([(X+c_*L, Y+s_*L), (X-s_*k*.55, Y+c_*k*.55), (X-c_*k*1.6, Y-s_*k*1.6), (X+s_*k*.55, Y-c_*k*.55), (X+c_*L, Y+s_*L)]), 40)*S; x0, y0, x1, y1 = max(0, int(e[:, 0].min())-5), max(0, int(e[:, 1].min())-5), min(W, int(e[:, 0].max())+6), min(H, int(e[:, 1].max())+6)
        if x1-x0 < 2 or y1-y0 < 2: continue
        for gr, rk in ((1, (.09, .075, .08)), (0, (.95, .935, .93))):
            m = np.zeros((y1-y0, x1-x0), np.uint8); pt = np.round((e-(x0, y0))*16).astype(np.int32); cv2.fillPoly(m, [pt], 255, cv2.LINE_AA, 4)
            if gr: cv2.polylines(m, [pt], True, 255, max(1, int(round(3.2*S))), cv2.LINE_AA, 4)
            w = m.astype(f32)[..., None]*f32(al/255); F[y0:y1, x0:x1] = F[y0:y1, x0:x1]*(1-w)+w*np.array(rk, f32)
    return K
