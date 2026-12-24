"""D05-D06: mızrak atın karnına saplanır. Yarık tahtanın damarı boyunca uzar, beyaz boya pul pul kalkar, altından ham tahta çıkar; kıymıklar dikilir, dökülür; sap titrer. Halka yok."""
from motor import *
from s_D_kisi import UC, EKS, GIR, IC
AC = -.21; GV, NV = np.array((math.cos(AC), math.sin(AC))), np.array((-math.sin(AC), math.cos(AC)))      # damarın yönü, dikmesi
SOL, SAG_ = 172., 128.      # yarığın iki yana boyu (birim)
TAHTA, TAHTA_K, YARIK, CIZ = [np.array(q, f32) for q in ((.40, .62, .80), (.20, .38, .58), (.045, .040, .060), (.085, .070, .085))]
def ek(kam, P): X, Y, z = kam; return (np.asarray(P, np.float64)-(X, Y))*z*S+(W/2, H/2)
def pol(K, P, renk, a=1.):
    """P: ekran pikseli çokgeni"""
    P = np.asarray(P, np.float64); x0, y0 = np.maximum(np.floor(P.min(0)).astype(int)-2, 0); x1, y1 = min(W, int(P[:, 0].max())+3), min(H, int(P[:, 1].max())+3)
    if x1-x0 < 1 or y1-y0 < 1: return
    m = np.zeros((y1-y0, x1-x0), np.uint8); cv2.fillPoly(m, [np.round((P-(x0, y0))*16).astype(np.int32)], 255, cv2.LINE_AA, 4); w = (m.astype(f32)*f32(a/255))[..., None]; f = K[0][y0:y1, x0:x1]; f *= 1-w; f += w*np.asarray(renk, f32)
    if K[1] is not None: K[1][y0:y1, x0:x1, 0] *= 1-w[..., 0]
@functools.lru_cache(1)
def _yarik():
    r = np.random.default_rng(23); s = np.unique(np.r_[-np.sort(-r.uniform(4, SOL, 22)), 0, r.uniform(4, SAG_, 17), -SOL, SAG_]); o = np.cumsum(r.normal(0, 1.5, len(s))); i0 = int(np.argmin(np.abs(s))); o = o-o[i0]; o = o-.55*o*np.abs(s)/SOL; L = np.where(s < 0, SOL, SAG_); w = 5.4*np.clip(1-np.abs(s)/L, 0, 1)**.62*r.uniform(.62, 1.25, len(s))
    pul = 10.*np.clip(1-np.abs(s)/(L*.86), 0, 1)**.55*np.where(np.arange(len(s)) % 2, 1.25, .55)*r.uniform(.6, 1.35, len(s)); pu2 = 8.*np.clip(1-np.abs(s)/(L*.72), 0, 1)**.55*np.where(np.arange(len(s)) % 2, .5, 1.3)*r.uniform(.6, 1.35, len(s))
    ky = [(-34, -1, -2.55, 30, 5.2), (-15, -1, -1.95, 40, 6.), (9, 1, .75, 27, 5.), (22, -1, -1.05, 34, 5.4), (-52, 1, 2.75, 20, 4.2), (40, 1, .35, 22, 4.4), (-4, 1, 1.75, 24, 5.)]; return s, o, w, pul, pu2, ky
def yarik(K, kam, u, ek_=0.):
    """u: saplanalı geçen süre. Yarık önce çat diye, sonra damar boyunca sürünerek uzar; ek_: iniltide biraz daha"""
    g = .52*cik(kis(u/.07))+.33*cik(kis((u-.07)/.60))+.15*ek_; s, o, w, p1, p2, ky = _yarik(); L = np.where(s < 0, SOL, SAG_); ic = np.abs(s) <= L*g; s, o, w, p1, p2 = s[ic], o[ic], w[ic], p1[ic], p2[ic]; f = np.clip((g-np.abs(s)/np.where(s < 0, SOL, SAG_))/.12, 0, 1)*min(1, u/.05); w = w*f; p1, p2 = p1*f, p2*f; q = kam[2]*S; C = GIR+np.outer(s, GV)+np.outer(o, NV); N = lambda d: ek(kam, C+np.outer(d, NV))
    if len(s) < 3: return
    dis = np.vstack([N(-w-p1), N(w+p2)[::-1]]); pol(K, dis+np.array((.5, 1.1))*q, CIZ, .85); pol(K, dis, TAHTA)      # pulun kalktığı yer: ham tahta, altında ince gölge
    for a in (-.72, -.40, .42, .74): z = np.where(a < 0, -w-p1*abs(a), w+p2*abs(a)); cizgi(K[0], N(z), max(.6, .62*q), TAHTA_K, .75)
    cizgi(K[0], N(-w-p1), max(.7, .85*q), CIZ, .9); cizgi(K[0], N(w+p2), max(.7, .6*q), CIZ, .7); pol(K, np.vstack([N(-w), N(w)[::-1]]), YARIK); cizgi(K[0], N(w*.92), max(.6, .7*q), TAHTA*1.12, .8)
def kiymik(K, kam, u, on, rot):
    ky = _yarik()[5]; q = kam[2]*S; g = kis(u/.05)
    for i, (s0, yan, a, L, w) in enumerate(ky):
        if (i in (1, 2, 6)) != on: continue
        a = a+rot*2.2*math.exp(-2*u)+.05*math.sin(u*40+i)*math.exp(-5*u); b = GIR+GV*s0+NV*yan*3.; d = np.array((math.cos(a), math.sin(a))); n = np.array((-d[1], d[0])); P = [b-n*w*.5, b+d*L*.55*g-n*w*.42, b+d*L*g, b+d*L*.60*g+n*w*.18, b+n*w*.5]; e = ek(kam, P); pol(K, e+np.array((1.6, 2.6))*q, CIZ, .35); pol(K, e, TAHTA*1.06); pol(K, ek(kam, [P[4], P[3], P[2], b+d*L*.5*g]), TAHTA_K); cizgi(K[0], np.vstack([e, e[:1]]), max(.7, .9*q), CIZ, .95)
def saplan3(K, kam, u, rot, ek_=0.):
    """u: saplanalı geçen süre (sn). rot: sapın titremesi (girdiği yerin çevresinde)"""
    yarik(K, kam, u, ek_); kiymik(K, kam, u, False, rot); c, n = math.cos(rot), math.sin(rot); d = np.array((EKS[0]*c-EKS[1]*n, EKS[0]*n+EKS[1]*c)); N = np.array((-d[1], d[0])); m = np.zeros((H, W), np.uint8); G = GIR; ag = np.array([G+N*v-d*(4.5*(1-(v/15.)**2)) for v in np.linspace(-15, 15, 9)]); cv2.fillPoly(m, [np.round(ek(kam, np.vstack([ag, [G+N*70+d*6, G+N*70+d*1700, G-N*70+d*1700, G-N*70+d*6]]))*16).astype(np.int32)], 255, cv2.LINE_AA, 4)
    u0 = G-d*IC; p = parca('l_mizrak'); v = np.array(p.mil)-UC; koy(K, p, u0[0]+v[0]*c-v[1]*n, u0[1]+v[0]*n+v[1]*c, kam, rot=rot, golge=.40, gx=-5, gy=10, gb=5, maske=m.astype(f32)/255); kiymik(K, kam, u, True, rot); return K
def dokul(K, kam, u, n=30, hiz=1., tohum=33, omur=1.15):
    """çarpınca sıçrayan beyaz boya pulları ve ince uzun tahta kıymıkları"""
    if not 0 < u < omur: return
    r = np.random.default_rng(tohum); q = kam[2]*S
    for i in range(n):
        a, b, c, d, e_ = r.random(5); th = -.95+(a-.5)*2.6; h = (190+620*b*b)*hiz; o = GIR+GV*(r.uniform(-60, 50) if hiz < .9 else r.uniform(-14, 14)); P0 = o+np.array((math.cos(th)*h*u, math.sin(th)*h*u+(780+320*d)*u*u)); don = th+u*(6+12*d)*(1 if e_ > .5 else -1); yas = abs(math.cos(u*(9+9*e_)+i)); al = min(1., (omur-u)*4); tah = i % 5 < 3; k_ = np.array((math.cos(don), math.sin(don))); kn = np.array((-k_[1], k_[0]))
        if h*u < 7: continue
        L, w = (10+26*c, 2.2+2.6*d) if tah else (3.4+9*c, 3.+6*c); Q = [P0-k_*L*.5, P0-kn*w*(.4+.6*yas)*.5+k_*L*.05, P0+k_*L*.5, P0+kn*w*(.4+.6*yas)*.5-k_*L*.1]; e = ek(kam, Q)
        if e[:, 0].max() < 0 or e[:, 0].min() > W or e[:, 1].min() > H: continue
        pol(K, e, (TAHTA*(.80+.30*yas) if tah else np.array((.93, .915, .92), f32)*(.66+.34*yas)), al); cizgi(K[0], np.vstack([e, e[:1]]), max(.6, .8*q), CIZ, al*.85)
