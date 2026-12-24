"""N05-N06: adı dökülmüş boş şerit. Kıyıdaki şerit hiç kaybolmaz: aynı mine bize yaklaşır, doğrulur, karenin enini doldurur. Her sözde bir oyunu var:
"En son kimin hikâyesine inandın": meşale ışığı vurur, minenin üstüne anlatanın gölgesi düşer; ağzı sözle birlikte oynar, dudağından ince altın bir iplik çıkar, şeridi boydan boya geçer (masalın ipliği).
"içine bakmadan?": rüzgâr alır, meşale söner, iplik kopar; alt kenar kalkar: ardında karanlıkta miğferli bir yüz bize bakıyor. Mine iner.
Sessizlik (ip gıcırtısı): iki ip şeridi çeker, perde gibi kaldırır: ardında tanıdık kapak, iki altın menteşesiyle, kapalı. Düşer. Işık nefes alır gibi kabarır, iner.
"Aklına bir isim geldiyse": mineden mürekkep yüze çıkar, harfler birbirini siler, hiçbir ad tamamlanmadan söner.
"onu çoktan içeri almışsın": aynı mine kapağın aralığındaki ışığa döner (isik_serit, s_N.son_kare)."""
from s_N_gece import *
from zaman import A, Z
import ic2 as IC, at_goz
from at import at
t5 = A('N05'); tSOR = A('N05$'); tGIC = tSOR+1.35; t6 = A('N06'); tONU = A('N06@onu'); tDOK = A('N04$')+.55; tDON5 = min(t5-.62, tDOK+3.1)
tKIM = A('N05@kimin'); tHIK = A('N05@hikâyesine'); tINA = A('N05@inandın'); tICI = A('N05@içine'); tISI = A('N06@isim'); tGEL = A('N06@geldiyse'); tYER = t5+.20      # tYER: şerit yerine oturur
KAM1 = (960., 540., 1.); SXX, SYY = .605, .95; MX, MY = 1741., 362.; A0, A1 = 30., 3442.      # ekran pikseli / parça pikseli (2x); parçanın mili; minenin iki ucu
def zrf(t, t0, a, b, c): return sg(t, t0, t0+a)*(1-sg(t, t0+a+b, t0+a+b+c))
def cekis(t):
    """ipler şeridi yukarı çeker (sessizlik): takıla takıla, sonra bırakır. 0..1"""
    w = t-tGIC
    if w <= 0: return 0.
    w2 = w-2.37; return (.26*float(sg(w, .04, .34))+.14*float(sg(w, .52, .66))+.60*float(sg(w, .80, 1.45)))*(1-gir((w-1.95)/.42))+(.07*math.exp(-6*w2)*abs(math.sin(8.5*w2)) if w2 > 0 else 0.)
def bos_yer(t):
    """x, y, dönme: iki iple asılı; rüzgârda ve ip gıcırdayınca hafif sallanır"""
    s = 0.
    for t0, g, f, d in ((tICI, .012, .80, .75), (tGIC, .010, .56, .62)):
        w = t-t0
        if w > 0: s += g*math.exp(-d*w)*math.sin(2*math.pi*f*w)*min(1., w*4)
    s *= 1-float(sg(t, tONU-.5, tONU-.1)); return 960-260*s, 532+3*math.sin(t*.7)-176*cekis(t), .003*math.sin(t*.6)+s
def kanat(t, u):
    """alt kenarın bize doğru kalkması (radyan); u 0..1 soldan sağa (dizi)"""
    kal = max(.34, tSOR-.12-(tICI+.12)); w = t-.13*u; r1 = zrf(w, tICI-.10, .22, kal, .20); d1 = 1.32*r1+.06*np.sin(2*math.pi*4.6*t-5.5*u)*r1; w1 = t-.13*u-(tICI+.32+kal); d1 = d1+.26*np.exp(-6.5*np.clip(w1, 0, None))*np.abs(np.sin(9.5*w1))*(w1 > 0)
    dur = .035*(1+np.sin(t*1.9+u*4.2))*float(1-sg(t, tONU-.5, tONU-.1)); return np.clip(d1+1.30*cekis(t)*(.92+.16*u)+dur, 0, 1.42)
@functools.lru_cache(1)
def serit_egri(): a = parca('s_serit_bos').d[0][1][..., 3]; X = np.arange(300, 3300, 30); q = [np.where(a[:, x] > 128)[0] for x in X]; return np.polyfit(X/3504, [v.min() for v in q], 6), np.polyfit(X/3504, [v.max() for v in q], 6)
def kenar(p): q = np.clip(p/3504, .02, .985); pt, pb = serit_egri(); return np.polyval(pt, q), np.polyval(pb, q)
def geo(t): x, y, r = bos_yer(t); b = 1+.02*kis((t-t5)/8); return x*S, y*S, r, SXX*b*S, SYY*b*S
@functools.lru_cache(2)
def _doku(i):
    """mine beyazı: levhanın şeridi; ince çatlak ağı ve camın içinde kabarcık"""
    R = parca('s_serit_bos').d[i][1].astype(f32)/255; h, w = R.shape[:2]; f = 2**i; r = np.random.default_rng(12); al = R[..., 3:]; C = R[..., :3]/np.maximum(al, .02); L = C.mean(2, keepdims=True); altin = np.clip((C[..., 2:]-C[..., :1]-.10)*6, 0, 1); C = C*altin+(L+(C-L)*.45)*(1-altin)*1.03
    n = cv2.resize(cv2.GaussianBlur(r.normal(size=(120, 584)).astype(f32), (0, 0), 1.5), (w, h), interpolation=cv2.INTER_CUBIC); n2 = cv2.resize(cv2.GaussianBlur(r.normal(size=(120, 584)).astype(f32), (0, 0), 1.5), (w, h), interpolation=cv2.INTER_CUBIC); yk = lambda q, e: np.clip(1-np.abs(q)/(np.hypot(*np.gradient(q)[::-1])*e+1e-6), 0, 1); ct = np.maximum(yk(n-.12, 1.5/f**.5), .7*yk(n2+.10, 1.2/f**.5))*(cv2.GaussianBlur(np.abs(n+n2), (0, 0), 30/f) > .22); C *= (1-.20*ct*(1-altin[..., 0]))[..., None]
    pu = cv2.GaussianBlur((r.random((h, w)) > 1-.00010*f*f).astype(f32), (0, 0), max(.7, 2.2/f)); C *= (1-.5*np.clip(pu/pu.max()*1.6, 0, 1))[..., None]; return np.dstack([np.clip(C, 0, 1.05)*al, al]).astype(f32)
def duzey(): i = 0 if S > .7 else 1; return i, float(2**i)
# ---------- mürekkep
SIRA_H = ((4, 7, 5, 2, 6, 1, 3), (6, 3, 7, 5, 1, 4, 2), (1, 5, 6, 4, 7, 2, 6), (7, 2, 4, 6, 3, 5, 1), (3, 6, 1, 7, 5, 4, 2), (5, 4, 7, 1, 2, 6, 3)); GEC_H = (.16, .04, .20, 0., .10, .08); PER = .185
@functools.lru_cache(16)
def _harf(i, f): a = parca(f's_harf_{i}').d[0][1][..., 3].astype(f32)/255; b = cv2.resize(a, None, fx=1.02*SYY/SXX/f, fy=1.02/f, interpolation=cv2.INTER_AREA); p = int(70/f); return cv2.copyMakeBorder(b, p, p, p, p, cv2.BORDER_CONSTANT)
def murekkep(R, f, t):
    son = max(tGEL+.14, t6+.75)
    if not t6-.04 < t < son+.5: return R
    R = R.copy(); G = .55+.40*float(sg(t, t6, tISI+.12))
    for i in range(6):
        w = t-(t6-.03)-GEC_H[i]; bat = float(sg(t, son+.03*i, son+.26+.03*i))
        for k_ in (int(w/PER), int(w/PER)-1):
            y = (w-k_*PER)/(1.75*PER)
            if w <= 0 or k_ < 0 or not 0 < y < 1: continue
            e = math.sin(math.pi*y)**.8; a = G*e*(1-bat); m = cv2.GaussianBlur(_harf(SIRA_H[i][k_ % 7], f), (0, 0), max(.6, (24*(1-e)+2.2+30*bat)/f)); cx = 480+i*510+18*math.sin(i*2.3); tp, bt = kenar(np.array(cx)); cy = (tp+bt)/2+10*math.sin(i*1.7); h_, w_ = m.shape; x0, y0 = int(cx/f-w_/2), int(cy/f-h_/2); y1 = min(R.shape[0], y0+h_); ys = max(0, -y0); g = R[y0+ys:y1, x0:x0+w_]; q = (m[ys:ys+g.shape[0], :g.shape[1]]*a)[..., None]; g[..., :3] = g[..., :3]*(1-q)+g[..., 3:]*q*np.array((.11, .075, .06), f32)
    return R
# ---------- ışık, gölge, iplik
def isigi(t, X):
    """minenin üstündeki ışık (n,3): ay beyazı, nefes alır; meşale soldan gelir, sözü dinler, rüzgârda söner; ad akla gelirken ağarır"""
    g = float(sg(t, tDON5+.35, tKIM-.02))*(1-float(sg(t, tICI-.06, tICI+.07))); xl = yol(t, [(tDON5+.3, (-600, 0, 1)), (tKIM+.05, (900, 0, 1), cik), (tICI, (1080, 0, 1), io)])[0]*S; w = g*(.62+.10*gur(t, 6, 7.))*np.exp(-((X-xl)/(980*S))**2)
    ak = float(sg(t, t6-.25, tISI+.2)); ses = float(sg(t, tSOR+.1, tSOR+.7))*(1-ak); nef = .5-.5*math.cos(2*math.pi*(t-tSOR-.2)/2.35); b = .80-.30*float(sg(t, tICI, tICI+.2))*(1-ses)-ses*(.26-.30*nef); par = .16*ses*np.exp(-((X/S-(-300+2500*kis((t-tSOR-.3)/max(1., t6-.3-tSOR))))/260)**2)
    s = np.array((1.06, .99, .93), f32)*b*(1-ak)+np.array((1., 1., 1.), f32)*ak; return s*(1-.55*w[:, None]/(1+w[:, None]))+np.array((.60, .86, 1.06), f32)*w[:, None]+par[:, None]*np.array((1., .97, .93), f32)
def golge_yer(t):
    b = kf(t, [(tKIM-.2, 780.), (tKIM+.3, 830.), (tICI, 890.)]); x = yol(t, [(tKIM-.24, (1900, 0, 1)), (tKIM+.30, (1452, 0, 1), cik), (tICI, (1410, 0, 1), io)])[0]; ag = min(1., portre.soz_agzi(t, 'N05')*1.2); return x, 532+.022*b, b, ag, .05*ag-.03*float(sg(t, tINA-.1, tICI))
def golge(t):
    a = float(sg(t, tKIM-.20, tKIM+.10))*(1-float(sg(t, tICI-.09, tICI+.03)))
    if a < .01: return None
    x, y, b, ag, bs = golge_yer(t); G = kara(); portre.sinon(G, x, y, b, bakis=(-1., 0.), agiz=ag, bas=bs, nefes=1.); return cv2.GaussianBlur(np.clip(G[0].max(2)*14, 0, 1), (0, 0), 3.4*S)*a*.86
def altin_iplik(K, t):
    """anlatanın dudağından çıkan iplik: söz uzadıkça uzar, dalgalanır; rüzgâr koparır"""
    u1 = io((t-tHIK+.05)/max(.5, tICI-.18-tHIK)); u0 = float(sg(t, tICI-.10, tICI+.22)); a = 1-float(sg(t, tICI+.05, tICI+.30))
    if u1 <= .01 or a <= 0: return
    x, y, b, ag, bs = golge_yer(t); lx, ly, _ = portre.yeri('sinon', 'dudak', x, y, b, bas=bs, nefes=1.); q = np.linspace(0, 1, 90); g = np.clip(q*5, 0, 1); ruz = float(sg(t, tICI-.12, tICI+.3)); X_ = lx-6-(lx-70)*q; Y_ = ly+g*(30*np.sin(q*9-t*4.2)+16*np.sin(q*19-t*6.5+1.))-46*q*(1-q)*2-260*ruz*q**.7*np.sin(q*5+t*9)**2; P = np.stack([X_-420*ruz*q, Y_], 1)*S; n = max(2, int(90*u1)); i0 = int(min(n-2, 90*u0))
    cizgi(K[0], P[:n]+(3*S, 7*S), 7*S, (.30, .27, .28), .30*a, uc=(.6, .3)); iplik(K, P[::3]/S, u0, u1, 6.4, t, a); isik_noktasi(K[0], P[n-1][0]/S, P[n-1][1]/S, 9, .8*a*(u1 < .99), (.35, .78, 1.)); isik_noktasi(K[0], lx-4, ly, 6, .35*a, (.35, .78, 1.))
# ---------- ardı
def agiz_maske(t):
    """minenin dinlenme yeri: kalkınca görünen açıklık"""
    xc, yc, r, sX, sY = geo(tSOR+.9); p = np.linspace(-200, 3700, 80); tp, bt = kenar(p); X = xc+(p-MX)*sX; m = np.zeros((H, W), np.uint8); cv2.fillPoly(m, [np.round(np.vstack([np.stack([X, yc+(tp-MY)*sY+20*S], 1), np.stack([X, yc+(bt-MY)*sY-15*S], 1)[::-1]])*8).astype(np.int32)], 255, cv2.LINE_AA, 3); return cv2.GaussianBlur(m.astype(f32)/255, (0, 0), 2.4*S), np.stack([X, yc+(bt-MY)*sY-15*S], 1)
def ardi(K, t):
    """ilkinde karanlıkta miğferli bir yüz (atın içindeki bordo sorguçlu asker) bize bakar, kırpar; ikincisinde ay ışığında kapalı kapak: iki altın menteşe, altın sürgü"""
    g1, g2 = float(zrf(t, tICI-.12, .08, tSOR+.34-tICI, .12)), float(zrf(t, tGIC, .10, 2.45, .15))
    if max(g1, g2) < .01: return
    F = K[0]; m, alt = agiz_maske(t)
    if g1 > 0: R = IC.ic(t, olay=[(tICI-2, (900, 560)), (tICI+.22, 'biz')], isik=.42, karanlik=.38, kam=(1640., 480., 2.42), kapak=0., salla=0., pala=False, serit=.3, goz_isik=.95); F += R*(m*g1*1.25)[..., None]
    else: k = (1986., 3022., 2.05); G = levha('levha').ciz(k); at(G, k, bakis=at_goz.SAG, ac=0., gozler=0., t=t); isikla(G, t, -.3+.5*cekis(t), -.4, guc=.9, altin=1.1, cam=.4); F += G[0]*np.array((.86, .76, .70), f32)*(m*g2*(.50+.45*cekis(t))*np.exp(-(((xx/S-1060)/560)**4)))[..., None]
    F *= 1-.0; cizgi(F, alt, 3.4*S, (.24, .40, .52), .8*max(g1*.5, g2), uc=(1., 1.))
# ---------- ipler
def ipler(K, t, a=1.):
    if a <= .01: return
    xc, yc, r, sX, sY = geo(t); ger = float(sg(t, tGIC, tGIC+.2))*(1-float(sg(t, tGIC+2.2, tGIC+3.)))
    for p, yon in ((560., -1), (2920., 1)): tp, _ = kenar(np.array(p)); x = (xc+(p-MX)*sX)/S; y = (yc+(float(tp)-MY)*sY+(p-MX)*sX*r)/S; O.ip(K, KAM1, [(960+yon*688, -40), (x, y+26)], kalin=13, gergin=1., t=t, titre=2.2*ger, a=a, renk=(.44, .55, .62), golge=0., tohum=yon)
def dugum(K, t, a=1.):
    if a <= .01: return
    xc, yc, r, sX, sY = geo(t); F = K[0]
    for p in (560., 2920.): tp, _ = kenar(np.array(p)); x = xc+(p-MX)*sX; y = yc+(float(tp)-MY)*sY+(p-MX)*sX*r+30*S; Q = np.array([(x+math.cos(q)*15*S, y+math.sin(q)*15*S) for q in np.linspace(0, 6.283, 26)]); cizgi(F, Q, 11*S, (.05, .045, .05), a); cizgi(F, Q, 6.4*S, (.36, .60, .74), a)
# ---------- mine
VG = np.arange(-4, 38)*.03
def bez(K, t, R, f, gol=None):
    """alt kenarı kalkmış hâliyle (sütun sütun kıvrılır, bize doğru büyür)"""
    F, E = K; xc, yc, r, sX, sY = geo(t); x0, x1 = max(0, int(xc+(A0-MX)*sX-190*S)), min(W, int(xc+(A1-MX)*sX+190*S)); y0, y1 = max(0, int(yc-330*S)), min(H, int(yc+350*S)); w_, h_ = x1-x0, y1-y0; n = int(kis(w_/(10*S), 8, 200)); Xc = x0+(np.arange(n)+.5)*w_/n-.5; p = MX+(Xc-xc)/sX; tp, bt = kenar(p); u = np.clip((p-A0)/(A1-A0), 0, 1); ph = kanat(t, u); th = ph*np.clip(VG[:, None], 0, 1.11)**.35; c, s = np.cos(th), np.sin(th); cum = lambda q: np.vstack([np.zeros((1, n)), np.cumsum((q[1:]+q[:-1])*.015, 0)]); C = cum(c); C -= C[4]; D = cum(s); D -= D[4]
    h = (bt-tp)*sY; Y = yc+(tp-MY)*sY+(Xc-xc)*r+C*h; m = 1/(1-np.clip(D, 0, None)*h/(2100*S)); Ys = yc+(Y-yc)*m; sat = np.arange(y0, y1); V = np.empty((h_, n), f32); Mm = np.empty((h_, n), f32)
    for j in range(n): q = Ys[:, j]; v = np.interp(sat, q, VG); v = np.where(sat < q[0], VG[0]-(q[0]-sat)/h[j], np.where(sat > q[-1], VG[-1]+(sat-q[-1])/h[j], v)); V[:, j] = v; Mm[:, j] = np.interp(sat, q, m[:, j])
    gol_ = 1-.42*np.sin(ph[None]*np.clip(V, 0, 1.1)**.35)+np.sin(ph)[None]*(.10*np.exp(-((V-.12)/.12)**2)+.9*np.exp(-((V-.975)/.040)**2))      # kalkan mine kararır, altın kenarı parlar
    b = lambda q: cv2.resize(q.astype(f32), (w_, h_), interpolation=cv2.INTER_LINEAR); V, Mm, gol_ = b(V), b(Mm), b(gol_); X = np.arange(x0, x1, dtype=f32)[None]; Xp = W/2+(X-W/2)/Mm; P_ = MX+(Xp-xc)/sX; T_, B_ = np.interp(X[0], Xc, tp)[None].astype(f32), np.interp(X[0], Xc, bt)[None].astype(f32)
    o = cv2.remap(R, (P_/f).astype(f32), ((T_+V*(B_-T_))/f).astype(f32), cv2.INTER_LINEAR, borderMode=cv2.BORDER_CONSTANT); o *= (((V > -.055) & (V < 1.055))*np.clip((P_-A0+16)/8, 0, 1)*np.clip((A1+10-P_)/8, 0, 1))[..., None]; al = o[..., 3:]; L = isigi(t, X[0])[None]*gol_[..., None]
    if gol is not None: L = L*(1-gol[y0:y1, x0:x1, None])
    fs = F[y0:y1, x0:x1]; go = cv2.GaussianBlur(al[..., 0], (0, 0), 12*S); fs *= (1-.6*np.roll(go, int(20*S), 0)*(1-al[..., 0]))[..., None]; fs *= 1-al; fs += o[..., :3]*L; E[y0:y1, x0:x1, 0] *= 1-al[..., 0]
# ---------- kıyıdaki şeritten bu şeride: aynı mine yaklaşır, doğrulur
@functools.lru_cache(1)
def _kenarlar():
    """PRIAMVS şeridinin üst ve alt kenarı (parça pikseli, 20x); alt kenarın sağ ucu kıvrımın altında kaldığından elle"""
    a = parca('s_serit_priamvs').d[0][1][..., 3] > 128; X = list(range(30, 1870, 80)); T = [(13., 13.)]+[(float(x), float(np.where(a[:, x])[0][0])) for x in X]+[(1882., 645.)]; X = list(range(125, 1470, 80)); return np.array(T), np.array([(112., 592.)]+[(float(x), float(np.where(a[:, x])[0][-1])) for x in X]+[(1612., 947.), (1763., 1043.)])
def _esit(P, n): Q = egri(P, 200); d = np.r_[0, np.cumsum(np.hypot(*np.diff(Q, axis=0).T))]; v = np.linspace(0, d[-1], n); return np.stack([np.interp(v, d, Q[:, 0]), np.interp(v, d, Q[:, 1])], 1)
def gecis(K, t):
    import s_N_son as SN
    from scipy.interpolate import LinearNDInterpolator
    F = K[0]; e = io((t-tDON5-.13)/(tYER-tDON5-.13)); x, y, en = SN.ser_yer(t); y += 4*math.sin(t*.9); rt = SN.ser_rot(t); p = parca('s_serit_priamvs'); sc = en/96.; c, s = math.cos(rt), math.sin(rt); n = 41; u = np.linspace(-.04, 1.04, n)
    def A_(P): Q = _esit(P, 101); Q = np.stack([np.interp(u, np.linspace(0, 1, 101), Q[:, 0]), np.interp(u, np.linspace(0, 1, 101), Q[:, 1])], 1); Q[u < 0] += (Q[2]-Q[4])*.5; Q[u > 1] += (Q[-3]-Q[-5])*.5; W_ = (Q/20+(p.x0, p.y0)-np.array(p.mil))*sc; return np.stack([x+W_[:, 0]*c-W_[:, 1]*s, y+W_[:, 0]*s+W_[:, 1]*c], 1)*S
    xc, yc, r, sX, sY = geo(t); pp = A0+u*(A1-A0); tp, bt = kenar(pp); B_ = lambda q: np.stack([xc+(pp-MX)*sX, yc+(q-MY)*sY+(pp-MX)*sX*r], 1); eg = e**1.0; TA, TB = _kenarlar(); U, D = A_(TA)*(1-eg)+B_(tp)*eg, A_(TB)*(1-eg)+B_(bt)*eg; i_, f = duzey(); R = _doku(i_)
    if e < .55: ku = float(1-sg(e, .05, .5)); sr = kara(); q = D[int(n*.93)]/S; koy(sr, 'sN_kuyruk', q[0], q[1], KAM1, sc*(1+1.3*e)*max(.05, ku), rot=rt-1.2*(1-ku)); a = np.clip(sr[0].max(2)*16, 0, 1)[..., None]*min(1., ku*3); F *= 1-a; F += sr[0]*a      # uç kıvrımı dönerek kapanır
    v = np.linspace(-.12, 1.12, 9); P = (U[None]*(1-v[:, None, None])+D[None]*v[:, None, None]).reshape(-1, 2); uv = np.stack([np.tile(u, 9), np.repeat(v, n)], 1); q = 8*S; x0, y0, x1, y1 = max(0, int(P[:, 0].min())), max(0, int(P[:, 1].min())), min(W, int(P[:, 0].max())+1), min(H, int(P[:, 1].max())+1); gx, gy = np.arange(x0, x1+q, q), np.arange(y0, y1+q, q); M = LinearNDInterpolator(P, uv)(*np.meshgrid(gx, gy)); M = np.where(np.isnan(M), -1., M).astype(f32); yy_, xx_ = np.mgrid[y0:y1, x0:x1].astype(f32); M = cv2.remap(M, (xx_-x0)/q, (yy_-y0)/q, cv2.INTER_LINEAR); u_, v_ = M[..., 0], M[..., 1]; pk = A0+u_*(A1-A0); tq, bq = kenar(pk); o = cv2.remap(R, (pk/f).astype(f32), ((tq+v_*(bq-tq))/f).astype(f32), cv2.INTER_LINEAR, borderMode=cv2.BORDER_CONSTANT)
    m = np.zeros((H, W), np.uint8); ic_ = (u >= 0) & (u <= 1); cv2.fillPoly(m, [np.round(np.vstack([U[ic_], D[ic_][::-1]])*8).astype(np.int32)], 255, cv2.LINE_AA, 3); al = cv2.erode(m, np.ones((3, 3), np.uint8))[y0:y1, x0:x1].astype(f32)[..., None]/255*(o[..., 3:] > .2)*(u_ < .998)[..., None]; L = isigi(t, np.arange(x0, x1, dtype=f32))[None]*(1+.26*(1-e)); g = F[y0:y1, x0:x1]; g *= 1-al; g += o[..., :3]*L*al
    er = 1-float(sg(t, tDON5, tDON5+.13))
    if er > 0: q_ = kara(); SN.ser_koy(q_, t, SN.YOK(range(1, 8))); a = np.clip(q_[0].max(2)*16, 0, 1)[..., None]*er; F *= 1-a; F += q_[0]*a
def serit_kare(t):
    if t < tYER:
        import s_N_son as SN
        K = SN.ad_kare(t) if t < tDON5+.25 else kara(); ipler(K, t, float(sg(t, tYER-.35, tYER))); gecis(K, t); dugum(K, t, float(sg(t, tYER-.35, tYER)))
    else: K = kara(); ardi(K, t); ipler(K, t); i, f = duzey(); bez(K, t, murekkep(_doku(i), f, t), f, golge(t)); dugum(K, t)
    altin_iplik(K, t); return K
@functools.lru_cache(1)
def _mine(): o = _doku(duzey()[0]); m = o[..., 3] > .95; return (o[..., :3][m]).mean(0).astype(f32)      # dokunun bittiği uçlarda minenin kendi rengi
def isik_serit(F, t, P, e, renk, guc=1.):
    """aynı mine: e 0'da asılı şerit, 1'de kapağın aralığı (P). kenarları düzleşir, dokusu ışığa döner"""
    xc, yc, r, sX, sY = geo(t); XL, XR = (xc+(A0-MX)*sX)*(1-e)+P[[0, 3], 0].mean()*e, (xc+(A1-MX)*sX)*(1-e)+P[[1, 2], 0].mean()*e; yt1, yb1 = P[0, 1], max(P[3, 1], P[0, 1]+1.6*S)
    y0, y1 = max(0, int(min(yt1, yc-330*S))-4), min(H, int(max(yb1, yc+330*S))+5); x0, x1 = max(0, int(XL)-4), min(W, int(XR)+5); X, Y = xx[y0:y1, x0:x1], yy[y0:y1, x0:x1]; u = (X-XL)/(XR-XL); sx = A0+u*(A1-A0); tp, bt = (q.astype(f32)[None] for q in kenar(sx[0]))
    yt = (yc+(tp-MY)*sY+(X[:1]-xc)*r)*(1-e)+yt1*e; yb = (yc+(bt-MY)*sY+(X[:1]-xc)*r)*(1-e)+yb1*e; pay_ = .055*(1-e); v = (Y-yt)/(yb-yt); sy = tp+v*(bt-tp); i, f = duzey(); o = cv2.remap(_doku(i), (sx/f).astype(f32), (sy/f).astype(f32), cv2.INTER_LINEAR, borderMode=cv2.BORDER_CONSTANT)
    vk = np.clip(v, 0, 1); ic_ = np.clip(np.minimum(X-XL-(1-e)*108*(1-vk)*sX, XR-(1-e)*80*vk*sX-X)+.5, 0, 1)*np.clip(np.minimum(Y-yt, yb-Y)+.5, 0, 1); al = o[..., 3]*(1-e)*((v > -pay_) & (v < 1+pay_))*(1-min(1., 5*e)*(1-ic_))+ic_*(1-(1-e)**3); al = np.minimum(al, 1); c = o[..., :3]/np.maximum(o[..., 3:], .25)+(1-np.clip(o[..., 3:]*4, 0, 1))*_mine(); c = c*(1-.75*e)+np.array((1.02, 1.01, 1.), f32)*.75*e; c = c*renk*guc; al = al[..., None]; g = F[y0:y1, x0:x1]; g *= 1-al; g += c*al; return F
