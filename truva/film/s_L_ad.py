"""L01-L02: adlar. Resim kararır, üç şerit sırayla öne çıkar (B02'deki aynı kadraj); okunan ikisi büyür ve yanar, üçüncü tam ortaya gelirken arkasını döner.
"Üçüncüsü benim": kamera onun şeridine iner; levhanın kendi yazısı SVNON heceyle tutuşur, şerit resimden kopup doğrulur, V kapanıp I olur: SINON. Altında portresi kalır, resim söner."""
from motor import *
from zaman import A, Z
import oyun as O, portre, s_L_yazi as YZ
T0 = Z['SAHNE']['L']; tR = A('L01'); tUC = A('L01@üç'); tIM = A('L01@isim'); tVA = A('L01@var'); tDE = A('L01@demiştim'); tIK = A('L01@İkisini'); tOK = A('L01@okudum'); tBI = A('L01@birini'); tSA = A('L01@sakladım'); t2 = A('L02'); tBE = A('L02@benim'); tSN = A('L02@Sinon'); tS2 = A('L02$'); t3 = A('L03')
LACI = np.array((.10, .045, .03), f32)
def lac(): return LACI*(1-.45*np.clip(uu**2*.5+vv**2*.6, 0, 1))[..., None]                      # K'nin son karesiyle aynı zemin
SER = dict(TRO=[(2122, 778), (2128, 760), (2140, 735), (2150, 724), (2200, 719), (2260, 717), (2330, 708), (2380, 703), (2396, 703), (2402, 712), (2401, 735), (2396, 752), (2380, 764), (2340, 770), (2280, 775), (2220, 781), (2170, 787), (2130, 790)],
           PRI=[(795, 1692), (800, 1680), (820, 1650), (838, 1631), (870, 1630), (910, 1636), (960, 1645), (1010, 1649), (1050, 1649), (1070, 1643), (1064, 1655), (1052, 1690), (1046, 1705), (1020, 1708), (970, 1703), (920, 1693), (870, 1688), (830, 1686), (805, 1693)],
           SVN=[(1162, 1790), (1157, 1775), (1165, 1757), (1185, 1740), (1220, 1718), (1260, 1695), (1300, 1671), (1340, 1654), (1360, 1651), (1369, 1662), (1371, 1696), (1345, 1712), (1310, 1732), (1270, 1747), (1230, 1768), (1205, 1783), (1185, 1803), (1168, 1826)])
SER = {k: np.array(v, f32) for k, v in SER.items()}; ORT = {k: (v.min(0)+v.max(0))/2 for k, v in SER.items()}; ACI = dict(TRO=-.075, PRI=.062, SVN=-.545)
HARF = [(1181, 1774), (1207, 1750), (1248, 1728), (1290, 1711), (1335, 1688)]                    # S V N O N harflerinin levhadaki ortaları
# ---------- kamera: portre -> resmin bütünü (tek kadraj, bütün cümle) -> onun şeridi (tek kadraj)
K0 = (1225., 1955-60/4.9, 4.9); GEN = (1652., 1296., .722); YAK = (1246., 1868., 2.24); tGEN = tR+.02; tVAR_ = min(tUC-.12, tGEN+.98); tIN = t2-.44; tINS = t2+.02
tKOP = tSN+.30; tDUZ = tKOP+.42; tKAP = tDUZ-.02; tTOP = t3-.50                                   # şerit resimden kopar, doğrulur, V kapanır; şerit toplanır, o karanlığa çekilir
def kam_lev(t):
    x, y_, z = yol(t, [(T0, K0), (tGEN, (1225, 1943.2, 4.84), io), (tVAR_, GEN, lambda u: git(u, 2.0)), (tIN, (1650, 1292, .736), io), (tINS, YAK, git), (tKOP+.6, (1247, 1867, 2.33), io)]); c, d = el(t, 1.6*float(sg(t, T0, T0+.6)), 3); return x+c/z, y_+d/z, z
def goz_(t):
    """genç adamın bakışı: önce bize; küçükken resimdeki hâli; "benim"de adına bir göz atar, "Sinon"da yine bize"""
    return O.gec(t, [(T0, (0., 0.)), (tIK, (-1., .1)), (tINS+.10, (0., 0.)), (tBE-.02, (-.1, -1.)), (tSN-.12, (0., 0.))], .15, 0, .05)
def kirp_(t): return max(O.zarf(t, tINS+.02, .06, .02, .10), O.zarf(t, tDE+.1, .06, .02, .10), .22*float(sg(t, tSN+.2, tSN+.5))*(1-float(sg(t, tTOP, tTOP+.3))))
def poz(k, P): X, Y, z = k; P = np.asarray(P, np.float64); return np.stack([(P[..., 0]-X)*z+960, (P[..., 1]-Y)*z+540], -1)       # 1080p
def buyuk(F, ad, c, q, rot=0., a=1., isik=1., orten=0., don=0., t=0., E=None):
    """levhanın kendi şeridi resimden kopar. c: ortası (1080p), q: px/birim, rot: ek dönme, orten: camın parıltısı yazıyı kapatır, don 0..1: yatay ekseni çevresinde döner (yarıdan sonra kara arkası görünür)"""
    if a <= .01: return F
    o = ORT[ad]; sy = math.cos(math.pi*don); arka = sy < 0; sy = math.copysign(max(.035, abs(sy)), sy); cs, sn = math.cos(rot), math.sin(rot); th = ACI[ad]; ct, st = math.cos(th), math.sin(th); R1 = np.array([[ct, st], [-st, ct]]); R2 = np.array([[cs*ct-sn*st, -(cs*st+sn*ct)], [sn*ct+cs*st, cs*ct-sn*st]]); B = R2 @ np.diag([1., sy]) @ R1*q*S      # şeridin kendi ekseninde basıklık
    c = np.asarray(c, np.float64)*S; pol = (SER[ad]-o) @ B.T+c; pay = 26*S; x0, y0 = np.maximum(0, np.floor(pol.min(0)-pay)).astype(int); x1, y1 = np.minimum((W, H), np.ceil(pol.max(0)+pay)).astype(int)
    if x1-x0 < 4 or y1-y0 < 4: return F
    g = np.zeros((y1-y0, x1-x0), np.uint8); cv2.fillPoly(g, [np.round((pol-(x0, y0))*16).astype(np.int32)], 255, cv2.LINE_AA, 4); al = g.astype(f32)/255; go = cv2.GaussianBlur(np.roll(al, (int(9*S), int(6*S)), (0, 1)), (0, 0), 10*S); f = F[y0:y1, x0:x1]; f *= 1-.7*a*go[..., None]
    if arka: r = np.random.default_rng(5); n = cv2.resize(cv2.GaussianBlur(r.normal(size=((y1-y0)//3+3, (x1-x0)//3+3)).astype(f32), (0, 0), 1.2), (x1-x0, y1-y0)); I = np.array((.20, .155, .175), f32)*(1+.55*n)[..., None]*(.7+.5*abs(sy))
    else:
        d = min([v for v in levha('levha').d if v[0] >= q*S*.98] or [levha('levha').d[0]], key=lambda v: v[0]); kk, ox, oy, A_, _ = d; Bi = np.linalg.inv(B)*kk; M_ = np.hstack([Bi, ((o-(ox, oy))*kk-Bi @ (c-(x0, y0)))[:, None]]); kose = np.array([[0, 0], [x1-x0, 0], [0, y1-y0], [x1-x0, y1-y0]], np.float64) @ M_[:, :2].T+M_[:, 2]; u0, v0 = np.maximum(0, np.floor(kose.min(0)-3)).astype(int); u1, v1 = np.ceil(kose.max(0)+4).astype(int); P = np.ascontiguousarray(A_[v0:v1, u0:u1]); M_[:, 2] -= (u0, v0)
        I = cv2.warpAffine(P, M_, (x1-x0, y1-y0), flags=cv2.INTER_CUBIC | cv2.WARP_INVERSE_MAP, borderMode=cv2.BORDER_REPLICATE).astype(f32)/255; I = np.clip(I*np.array((1.04, 1.02, 1.)), 0, 1.15)*(.55+.45*abs(sy))
        if orten > 0: u = np.arange(x1-x0, dtype=f32)/(x1-x0); p = np.exp(-((u-.48-.05*math.sin(t*2.2))/.36)**2)[None, :, None]*orten; I = cv2.GaussianBlur(I, (0, 0), max(.6, 9*S*orten)); I = I*(1-p)+np.array((1.12, 1.10, 1.06))*p
    m = (al*a)[..., None]; f *= 1-m; f += I*isik*m
    if E is not None: e = E[y0:y1, x0:x1]; e *= 1-m; e += m*np.array((0, .5, .5), f32)
    return F
def cik_(t, t0, s=.30): u = kis((t-t0)/s); return 0. if u <= 0 else cik(u)+.10*math.sin(math.pi*u)*(1-u)*2
def uc_serit(F, E, k, t):
    """geniş kadrajdaki üç şerit"""
    if not tUC-.2 < t < tINS: return F
    z = k[2]; son = 1-float(sg(t, tIN-.16, tIN+.12)); L = dict(TRO=(tUC-.05, (0, 34), (1236, 330), tIK-.04), PRI=(tIM+.03, (24, -34), (664, 610), tOK-.06), SVN=(tVA+.03, (72, -64), (1262, 652), tBI-.02))
    for ad in ('TRO', 'PRI', 'SVN'):                      # yerinden kalkan şeridin resimdeki eski yeri kararır (iki kopya görünmesin)
        b = kis(cik_(t, L[ad][0]))*son
        if b > 0: P = poz(k, SER[ad])*S; x0, y0 = np.maximum(0, P.min(0)-8*S).astype(int); x1, y1 = np.minimum((W, H), P.max(0)+8*S+1).astype(int); m = np.zeros((max(1, y1-y0), max(1, x1-x0)), np.uint8); cv2.fillPoly(m, [np.round((P-(x0, y0))*16).astype(np.int32)], 255, cv2.LINE_AA, 4); F[y0:y1, x0:x1] *= 1-(cv2.GaussianBlur(cv2.dilate(m, np.ones((3, 3))), (0, 0), 2*S).astype(f32)/255*.93*b)[:y1-y0, :x1-x0, None]
    for ad in ('TRO', 'PRI', 'SVN'):
        t0, kay, (hx, hy), tb = L[ad]; b = cik_(t, t0); p = poz(k, ORT[ad]); s1 = 1+(1.05 if ad != 'SVN' else .85)*b; c = p+np.array(kay)*b; q = z*s1; rot = 0.; isk = 1.; ort_ = .92*b if ad == 'SVN' else 0.; don = 0.; a = min(1., b*1.8)*son
        if a <= 0: continue
        w = O.vur(t, tb, .30, 0., .05)
        if ad != 'SVN':
            d2 = float(sg(t, tBI-.10, tBI+.18)); c = c+(np.array((hx, hy))-c)*w; q = q+(2.24-q)*w; rot = -ACI[ad]*.55*w; isk = .80+.20*float(sg(t, tb, tb+.2))-.62*d2
        else: g_ = float(sg(t, tSA+.62, tSA+1.05)); w2 = w*(1-g_); c = c+(np.array((hx, hy))-c)*w2; q = q+(2.30-q)*w2; rot = -ACI[ad]*w2; don = float(io((t-tSA+.02)/.46)); isk = 1-.62*g_; a *= 1-.75*g_
        buyuk(F, ad, c, q, rot, a, isk, ort_, don, t, E)
    return F
def levha_kare(t):
    k = kam_lev(t); X, Y, z = k; K = levha('levha').ciz(k, kenar=cv2.BORDER_REPLICATE); F, E = K; g0 = float(sg(t, tR+.02, tR+.34)); q = lambda x, y: ((x-X)*z*S+W/2, (y-Y)*z*S+H/2)
    ag = portre.soz_agzi(t, ['L01', 'L02'])*.7; b = goz_(t); kr = kirp_(t); po = float(sg(z, 1.9, 3.6)) if t < tDE else 0.; bs = float(sg(z, 1.1, 1.6)); bas_ = .30*O.vur(t, tSN+.02, .22, 0, .1)
    if bs > 0 and po < 1 and abs(1225-X)*z < 1300: portre.bas(K, 'sinon', 1256+.6*bas_, 2008, k, rot=-.10*bas_, bakis=b, kirp=kr, agiz=ag, a=bs)
    if z < 1.2: (a, b_), (c, d) = q(292, 252), q(4142, 4478); y = np.minimum(np.minimum(xx-a, c-xx), np.minimum(yy-b_, d-yy))/(max(6., 60*z)*S); F *= (.03+.97*np.clip(y+.5, 0, 1))[..., None]; E[..., 0] *= np.clip(y+.5, 0, 1)      # odanın karanlığı
    kar = .74*float(sg(t, tUC-.16, tUC+.22))*(1-float(sg(t, tINS-.18, tINS+.10)))                # üç ad: resim kararır
    if kar > 0: F *= 1-kar; E[..., 0] *= 1-kar*.9
    F = uc_serit(F, E, k, t); K = (F, E)
    if t > tINS-.2:                                       # yakın plan: yalnız şerit ve yüz aydınlık
        g = float(sg(t, tINS-.1, tINS+.25)); sx, sy = q(1262, 1742); gx, gy = q(1222, 1950); r = z*S; L = np.maximum(np.exp(-np.clip(np.sqrt(((xx-sx)/(150*r))**2+((yy-sy)/(112*r))**2)-.75, 0, None)**2*4), np.exp(-(((xx-gx)/(74*r))**2+((yy-gy)/(86*r))**2))); ko = g*(.45+.43*float(sg(t, tSN-.05, tSN+.35))); F *= (1-ko+ko*L)[..., None]; E[..., 0] *= 1-ko+ko*L
    if g0 < 1: F *= g0; F += lac()*(1-g0); E[..., 0] *= g0
    if po > 0: portre.sinon(K, kam=k, bakis=b, kirp=kr, agiz=ag, a=po, nefes=.5+.5*math.sin(t*1.6)*float(sg(t, T0, T0+.8)), golge=.35, gx=6, gy=10, gb=10)
    isikla(K, t, kf(t, [(T0, 0.), (tIK, -.3), (tIK+.4, .3), (tOK+.2, -.5), (t2+.4, .15)]), -.5, guc=.9, altin=.9-.25*float(sg(t, tSN, tSN+.3)), cam=.4+.2*g0)
    for i, h in enumerate(HARF):                          # "Si-non": harfler heceyle birlikte sırayla tutuşur, sonra yine siyah
        u = t-tSN-.02-i*.09; g = 0. if u < 0 else min(1., u/.05)*math.exp(-2.6*max(0., u-.12))
        if g > .02 and t < tKOP+.3: koy(K, f'sL_harf_{i}', kam=k, a=min(1., g*1.15)); ex, ey = q(*h); isik_noktasi(F, ex/S, ey/S, 26*z, .16*g, (.62, .88, 1.))
    return K, k
# ---------- SINON şeridi: resimden kopar, doğrulur, portrenin başının üstünde durur
SER_C, SER_Q, PORT = (960., 186.), 3.30, (948., 690., 740.)                                      # son yeri, px/birim, altındaki portre (x, y, boy)
def serit_yer(t):
    """-> (ortası, px/birim, dönme)"""
    k = kam_lev(tKOP); p = poz(k, (1264, 1741)); w = O.vur(t, tKOP, tDUZ-tKOP, .0, .06); q0 = 236*k[2]/YZ.dizgi('sinon')[1]; q = q0*(SER_Q/q0)**kis(w, 0, 1.2); return (p[0]+(SER_C[0]-p[0])*w, p[1]+(SER_C[1]-p[1])*w-46*math.sin(math.pi*kis(w))), q, ACI['SVN']*(1-w)-.018*kis(w)
def sinon_serit(K, t):
    if t < tKOP: return
    (cx, cy), q, rot = serit_yer(t); en = YZ.dizgi('sinon')[1]; a = float(sg(t, tKOP, tKOP+.10)); u = 1-float(gir(kis((t-tTOP)/.30))); kp = kis((t-tKAP)/.24)
    if u <= .01: return
    def harf(i, c):
        if i != 1: g = O.zarf(t, tDUZ-.10+.05*i, .06, .05, .5); return dict(dolu=((.55, .86, 1.), .0), dy=-7*g)
        return dict(a=float(sg(kp, .72, .9))) if kp > .72 else None
    n = YZ.serit(K, 'sinon', cx-en/2*q*math.cos(rot), cy-en/2*q*math.sin(rot), q, u, t, rot=rot, dal=.8*kis((t-tKOP)/.5), hiz=2.4, a=a, harf=harf)
    if n and kp < .95 and u > .45: x, y = YZ.yer('sinon', 1); hx, hy, hr = n(x, y); koy(K, 'sL_h_V', hx, hy, YZ.KAM1, sc=q, rot=hr, sx=max(.22, 1-.80*float(io(kp/.8))), a=a*(1-float(sg(kp, .72, .95))))
    if 0 < t-tKAP-.17 < .5: x, y = YZ.yer('sinon', 1); hx, hy, _ = n(x, y) if n else (cx, cy, 0); isik_noktasi(K[0], hx, hy, 60, .5*math.exp(-8*(t-tKAP-.17)), (.7, .92, 1.))
def ad_kare(t):
    """tKOP'tan sonra: resim söner, portre ve şerit kalır. -> K"""
    s = float(sg(t, tKOP-.02, tKOP+.42))
    if s < 1: K, k = levha_kare(t); F, E = K; F *= 1-s; F += lac()*s; E[..., 0] *= 1-s
    else: F, E = kara(); F[:] = lac(); K = (F, E); k = kam_lev(t)
    w = float(io((t-tKOP+.02)/.62)); x0, y0 = poz(k, (1225, 1955)); b0 = 200*k[2]; x, y, b = x0+(PORT[0]-x0)*w, y0+(PORT[1]-y0)*w, b0*(PORT[2]/b0)**w; return K, (x, y, b)
