"""N05-N06: adı dökülmüş boş şerit, karanlıkta iki iple asılı. Her sözde başka bir oyunu var:
"En son kimin hikâyesine inandın": meşale ışığı üstünden geçer, bezin yüzüne anlatanın gölgesi düşer; gölgenin ağzı sözle birlikte oynar; "inandın" dendikçe büyür, bezi kaplar.
"içine bakmadan?": rüzgâr alır, meşale söner, alt kenarı soldan sağa kalkar: ardında, karanlıkta üç çift göz bize bakıyor. Bez iner.
Sessizlik (ip gıcırtısı): bez bu kez kendiliğinden, atın kapağı gibi ağır ağır açılır. İçerisi boş; sarkan ip hâlâ sallanıyor: az önce inmişler.
"Aklına bir isim geldiyse": bezin içinden mürekkep yüze çıkar, harfler birbirini siler, hiçbir ad tamamlanmadan söner.
"onu çoktan içeri almışsın": aynı bez kapağın aralığındaki ışığa döner (isik_serit, son_kare).
bos(K, t): hepsi; isik_serit(F, t, P, e, ..): aralığa dönüşüm; ipler(K, t, a)."""
from s_K_gece import *
from zaman import A, Z
from ic import boya_goz
t5 = A('N05'); tSOR = A('N05$'); tGIC = tSOR+1.35; t6 = A('N06'); tONU = A('N06@onu'); tDOK = A('N04$')+.55; tDON5 = min(t5-.62, tDOK+3.1); tDN2 = tDON5+.55
tKIM = A('N05@kimin'); tINA = A('N05@inandın'); tICI = A('N05@içine'); tISI = A('N06@isim'); tGEL = A('N06@geldiyse')
BSC = .85; MX, MY = 1741., 362.; A0, A1 = 30., 3442.      # MX,MY: parçanın mili, kendi pikselinde (2x). A0..A1: bezin iki ucu
KAM1 = (960., 540., 1.)
def zrf(t, t0, a, b, c): return sg(t, t0, t0+a)*(1-sg(t, t0+a+b, t0+a+b+c))
def bos_yer(t):
    """x, y, sx, dönme: kenarından görünürken döner, yüzünü bize verir; sonra asılı durur; rüzgârda ve ip gıcırdayınca sallanır"""
    u = kis((t-tDN2)/1.25); s = 0.
    for t0, g, f, d in ((tICI, .020, .80, .75), (tGIC, .034, .56, .62)):
        w = t-t0
        if w > 0: s += g*math.exp(-d*w)*math.sin(2*math.pi*f*w)*min(1., w*4)
    s *= 1-float(sg(t, tONU-.5, tONU-.1))
    return 960-300*s, 540-118*(1-cik(u))+2.5*math.sin(t*.7), max(.02, math.sin(cik(u)*math.pi/2)), -.035*(1-cik(u))+.005*math.sin(t*.6)+s
def kanat(t, u):
    """alt kenarın bize doğru kalkması (radyan); u 0..1 soldan sağa (dizi)"""
    kal = max(.34, tSOR-.12-(tICI+.12)); w = t-.17*u; r1 = zrf(w, tICI-.10, .22, kal, .20); d1 = 1.30*r1+.07*np.sin(2*math.pi*4.6*t-5.5*u)*r1; w1 = t-.17*u-(tICI+.32+kal); d1 = d1+.30*np.exp(-6.5*np.clip(w1, 0, None))*np.abs(np.sin(9.5*w1))*(w1 > 0)      # rüzgâr: dalga dalga kalkar, iner, bir iki çarpar
    w = t-tGIC; r2 = (.30*float(sg(w, .04, .34))+.12*float(sg(w, .52, .66))+.58*float(sg(w, .80, 1.45)))*(1-gir((w-1.95)/.42)) if w > 0 else 0.; w2 = w-2.37; d2 = 1.24*r2*(.90+.20*u)+(.20*math.exp(-6*w2)*abs(math.sin(8.5*w2)) if w2 > 0 else 0.)      # ip gıcırdar: takıla takıla açılır, düşer
    dur = .055*(1+np.sin(t*1.9+u*4.2))*float(1-sg(t, tONU-.5, tONU-.1)); return np.clip(d1+d2+dur, 0, 1.42)
@functools.lru_cache(1)
def serit_egri():
    """bezin üst ve alt kenarı (kendi pikselinde, 2x)"""
    a = parca('s_serit_bos').d[0][1][..., 3]; X = np.arange(300, 3300, 30); q = [np.where(a[:, x] > 128)[0] for x in X]; return np.polyfit(X/3504, [v.min() for v in q], 6), np.polyfit(X/3504, [v.max() for v in q], 6)
def geo(t): x, y, sx, r = bos_yer(t); return x*S, y*S, sx, r, BSC*.5*(1+.02*kis((t-t5)/8))*S
def kenar(p): q = np.clip(p/3504, .02, .985); pt, pb = serit_egri(); return np.polyval(pt, q), np.polyval(pb, q)
@functools.lru_cache(2)
def _doku(i): return parca('s_serit_bos').d[i][1].astype(f32)/255
def duzey(): i = 0 if S > 1.4 else 1 if S > .7 else 2; return i, float(2**i)
# ---------- mürekkep
SIRA_H = ((4, 7, 5, 2, 6, 1, 3), (6, 3, 7, 5, 1, 4, 2), (1, 5, 6, 4, 7, 2, 6), (7, 2, 4, 6, 3, 5, 1), (3, 6, 1, 7, 5, 4, 2), (5, 4, 7, 1, 2, 6, 3)); GEC_H = (0., .10, .04, .16, .08, .20); PER = .185
@functools.lru_cache(16)
def _harf(i, f): a = parca(f's_harf_{i}').d[0][1][..., 3].astype(f32)/255; b = cv2.resize(a, None, fx=1.02/f, fy=1.02/f, interpolation=cv2.INTER_AREA); p = int(70/f); return cv2.copyMakeBorder(b, p, p, p, p, cv2.BORDER_CONSTANT)
def murekkep(R, f, t):
    son = max(tGEL+.14, t6+.75)
    if not t6-.04 < t < son+.5: return R
    R = R.copy(); G = .50+.42*float(sg(t, t6, tISI+.12))
    for i in range(6):
        w = t-(t6-.03)-GEC_H[i]; bat = float(sg(t, son+.03*i, son+.26+.03*i))
        for k_ in (int(w/PER), int(w/PER)-1):
            y = (w-k_*PER)/(1.75*PER)
            if w <= 0 or k_ < 0 or not 0 < y < 1: continue
            e = math.sin(math.pi*y)**.8; a = G*e*(1-bat); m = cv2.GaussianBlur(_harf(SIRA_H[i][k_ % 7], f), (0, 0), max(.6, (24*(1-e)+2.2+30*bat)/f)); cx = 470+i*515+18*math.sin(i*2.3); tp, bt = kenar(np.array(cx)); cy = (tp+bt)/2+10*math.sin(i*1.7); h_, w_ = m.shape; x0, y0 = int(cx/f-w_/2), int(cy/f-h_/2); y1 = min(R.shape[0], y0+h_); ys = max(0, -y0); g = R[y0+ys:y1, x0:x0+w_]; q = (m[ys:ys+g.shape[0], :g.shape[1]]*a)[..., None]; g[..., :3] = g[..., :3]*(1-q)+g[..., 3:]*q*np.array((.11, .075, .06), f32)
    return R
# ---------- ışık, gölge
def isigi(t, X):
    """bezin üstündeki ışık: (n,3). soğuk karanlık; meşale soldan gelir, sözü dinler, rüzgârda söner; ad akla gelirken bez kendiliğinden ağarır"""
    g = float(sg(t, tDN2+.10, tKIM-.05))*(1-float(sg(t, tICI-.06, tICI+.07))); xl = yol(t, [(tDN2, (-500, 0, 1)), (tKIM+.05, (930, 0, 1), cik), (tICI, (1180, 0, 1), io)])[0]*S; w = g*(1.02+.13*gur(t, 6, 7.))*np.exp(-((X-xl)/(690*S))**2)
    ak = float(sg(t, t6-.25, tISI+.2)); b = .46+.10*float(sg(t, tDN2, tDN2+.6))-.10*float(sg(t, tICI, tICI+.2))+.18*float(sg(t, tSOR+.2, tSOR+1.3)); s = np.array((1.10, .97, .86), f32)*b*(1-ak)+np.array((1., 1., 1.), f32)*ak; return s*(1-.5*w[:, None]/(1+w[:, None]))+np.array((.56, .84, 1.06), f32)*w[:, None]
def golge(t):
    """anlatanın gölgesi: ağzı sözle birlikte oynar; "inandın" dendikçe büyür, bezi kaplar"""
    a = float(sg(t, tKIM-.20, tKIM+.08))*(1-float(sg(t, tICI-.09, tICI+.03)))
    if a < .01: return None
    x, _, b = yol(t, [(tKIM-.22, (1430, 0, 285)), (tKIM+.30, (1200, 0, 318), cik), (max(tKIM+.45, tINA-.12), (1165, 0, 350), io), (max(tKIM+.6, tICI-.02), (1010, 0, 760), io)]); ag = min(1., portre.soz_agzi(t, 'N05')*1.2); G = kara(); portre.sinon(G, x, 540+(.155-.125*kis((b-350)/330))*b, b, bakis=(-1., 0.), agiz=ag, bas=.05*ag-.04*float(sg(t, tINA-.1, tICI)), nefes=1.); return cv2.GaussianBlur(np.clip(G[0].max(2)*14, 0, 1), (0, 0), (2.6+b/170)*S)*a*(.88-.08*float(sg(t, tINA, tICI)))
# ---------- karanlıktaki gözler
GOZL = ((-470, 53, 82, -.05), (-8, 62, 72, .05), (452, 52, 88, .02))      # bezin ortasına göre x, y, göz eni, eğim (1080p)
def cift(F, x, y, en, r_, b, kp, ara=.74, renk=(.98, .95, .92), a=1.):
    """karanlıkta bir çift göz (1080p birimi): x,y iki gözün ortası, en: tek gözün eni"""
    for yon in (-1, 1):
        e = en*S*(1.04 if yon < 0 else .94); px, py = (x+yon*en*ara*math.cos(r_))*S, (y+yon*en*ara*math.sin(r_))*S; ss = 3 if e < 40 else 2 if e < 200 else 1; r = int(e)+3; X0, Y0 = int(px)-r, int(py)-r; a0, b0, a1, b1 = max(0, X0), max(0, Y0), min(W, X0+2*r), min(H, Y0+2*r)
        if a1-a0 < 3 or b1-b0 < 3: continue
        q = np.zeros((2*r*ss, 2*r*ss, 4), f32); boya_goz(q, (px-X0)*ss, (py-Y0)*ss, e*ss, r_, b[0], b[1], kp, 1., -.15, -yon); q = (cv2.resize(q, (2*r, 2*r), interpolation=cv2.INTER_AREA) if ss > 1 else q)[b0-Y0:b1-Y0, a0-X0:a1-X0]*a; f = F[b0:b1, a0:a1]; f *= 1-q[..., 3:]; f += q[..., :3]*np.array(renk, f32)
def ici(K, t):
    """bezin ardındaki oyuk (bez inikken tümüyle örtülür). ilkinde yalnız gözler seçilir; ikincisinde ay ışığı boş tahtaya ve sallanan ipe vurur"""
    g = .16*zrf(t, tICI-.1, .1, tSOR+.3-tICI, .2)+.95*zrf(t, tGIC-.1, .5, 2.2, .3)
    if g < .01: return
    F = K[0]; xc, yc, sx, r, s_ = geo(t); koy(K, 'l_surgu_tahta', 0, 0, (70, -20, 3.4)); F *= g*np.array((1.02, .84, .74), f32)*(.42+.58*np.exp(-((xx/S-980)/520)**2))[..., None]; w = t-tGIC; O.ip(K, KAM1, [(1060, 380), (1060+46*math.sin(w*3.1)*math.exp(-.22*max(0, w)), 700)], kalin=15, gergin=1., t=t, renk=tuple(np.array((.60, .74, .84))*g), golge=.4) if w > -.1 else None
    p = np.linspace(A0+175, A1-175, 60); tp, bt = kenar(p); X = xc+(p-MX)*s_*sx; y0, y1 = (yc+(q-MY)*s_+(p-MX)*s_*sx*r for q in (tp, bt)); m = np.zeros((H, W), np.uint8); cv2.fillPoly(m, [np.round(np.vstack([np.stack([X, y0+16*S], 1), np.stack([X, y1-13*S], 1)[::-1]])*8).astype(np.int32)], 255, cv2.LINE_AA, 3); F *= cv2.GaussianBlur(m.astype(f32)/255, (0, 0), 2.2*S)[..., None]; cizgi(F, np.stack([X, y1-13*S], 1), 3.2*S, (.24, .40, .52), .8*min(1., g*1.3), uc=(.1, .1))
def gozcukler(K, t):
    if not tICI-.2 < t < tSOR+.45: return
    for i, (gx, gy, en, r_) in enumerate(GOZL): t0 = tICI+.02+.12*i; b = O.gec(t, [(tICI-1, ((.9, .1), (-.8, -.2), (-.9, .2))[i]), (t0+.13, (0., .05))], .11, 0, .05); cift(K[0], 960+gx, 540+gy, en, r_, b, max(O.zarf(t, t0+(.42, .28, .36)[i], .05, .02, .07), float(sg(t, tSOR+.12, tSOR+.2))))
# ---------- ipler
def ipler(K, t, a=1.):
    """iki ip yukarıdan iner, bezin üst köşelerine bağlanır"""
    if a <= .01: return
    xc, yc, sx, r, s_ = geo(t); ger = float(sg(t, tGIC, tGIC+.2))*(1-float(sg(t, tGIC+2.2, tGIC+3.)))
    for p, yon in ((150., -1), (3322., 1)):
        tp, bt = kenar(np.array(p)); x = (xc+(p-MX)*s_*sx)/S; y = (yc+(float(tp)-MY)*s_+(p-MX)*s_*sx*r)/S; O.ip(K, KAM1, [(960+yon*690*(.55+.45*sx), -30), (x, y+20)], kalin=9.5, gergin=1., t=t, titre=1.6*ger, a=a, renk=(.40, .50, .56), golge=0., tohum=yon)
def dugum(K, t, a=1.):
    xc, yc, sx, r, s_ = geo(t); F = K[0]
    for p in (150., 3322.):
        tp, _ = kenar(np.array(p)); x = xc+(p-MX)*s_*sx; y = yc+(float(tp)-MY)*s_+(p-MX)*s_*sx*r+20*S; Q = np.array([(x+math.cos(q)*11*S*max(.3, sx), y+math.sin(q)*11*S) for q in np.linspace(0, 6.283, 22)]); cizgi(F, Q, 8*S, (.05, .045, .05), a); cizgi(F, Q, 4.4*S, (.34, .44, .50), a)
# ---------- bez
VG = np.arange(-4, 38)*.03
def bez(K, t, R, f, gol=None):
    """asılı bezi alt kenarı kalkmış hâliyle çizer (sütun sütun kıvrılır, bize doğru büyür)"""
    F, E = K; xc, yc, sx, r, s_ = geo(t); x0, x1 = max(0, int(xc+(A0-MX)*s_*sx-165*S*sx-8)), min(W, int(xc+(A1-MX)*s_*sx+165*S*sx)+8); y0, y1 = max(0, int(yc-235*S)), min(H, int(yc+260*S)); w_, h_ = x1-x0, y1-y0
    if w_ < 4: return
    n = int(kis(w_/(9*S), 8, 180)); Xc = x0+(np.arange(n)+.5)*w_/n-.5; p = MX+(Xc-xc)/(s_*sx); tp, bt = kenar(p); u = np.clip((p-A0)/(A1-A0), 0, 1); ph = kanat(t, u); th = ph*np.clip(VG[:, None], 0, 1.11)**.35; c, s = np.cos(th), np.sin(th); cum = lambda q: np.vstack([np.zeros((1, n)), np.cumsum((q[1:]+q[:-1])*.015, 0)]); C = cum(c); C -= C[4]; D = cum(s); D -= D[4]
    h = (bt-tp)*s_; Y = yc+(tp-MY)*s_+(Xc-xc)*r+C*h; m = 1/(1-np.clip(D, 0, None)*h/(1300*S)); Ys = yc+(Y-yc)*m; sat = np.arange(y0, y1); V = np.empty((h_, n), f32); Mm = np.empty((h_, n), f32)
    for j in range(n): q = Ys[:, j]; v = np.interp(sat, q, VG); v = np.where(sat < q[0], VG[0]-(q[0]-sat)/h[j], np.where(sat > q[-1], VG[-1]+(sat-q[-1])/h[j], v)); V[:, j] = v; Mm[:, j] = np.interp(sat, q, m[:, j])
    gol_ = 1-.46*np.sin(ph[None]*np.clip(V, 0, 1.1)**.35)+np.sin(ph)[None]*(.10*np.exp(-((V-.12)/.12)**2)+1.1*np.exp(-((V-.975)/.045)**2));      # kalkan bez kararır, altın kenarı parlar
    b = lambda q: cv2.resize(q.astype(f32), (w_, h_), interpolation=cv2.INTER_LINEAR); V, Mm, gol_ = b(V), b(Mm), b(gol_); X = np.arange(x0, x1, dtype=f32)[None]; Xp = W/2+(X-W/2)/Mm; P_ = MX+(Xp-xc)/(s_*sx); T_, B_ = np.interp(X[0], Xc, tp)[None].astype(f32), np.interp(X[0], Xc, bt)[None].astype(f32)
    o = cv2.remap(R, (P_/f).astype(f32), ((T_+V*(B_-T_))/f).astype(f32), cv2.INTER_LINEAR, borderMode=cv2.BORDER_CONSTANT); o *= (((V > -.055) & (V < 1.055))*np.clip((P_-A0+16)/8, 0, 1)*np.clip((A1+10-P_)/8, 0, 1))[..., None]; al = o[..., 3:]; L = isigi(t, X[0])[None]*gol_[..., None]*(.86+.16*sx)
    if gol is not None: L = L*(1-gol[y0:y1, x0:x1, None])
    fs = F[y0:y1, x0:x1]; fs *= 1-al; fs += o[..., :3]*L; E[y0:y1, x0:x1, 0] *= 1-al[..., 0]
def bos(K, t):
    i, f = duzey(); a = float(sg(t, tDN2+.25, tDN2+1.1)); ici(K, t); gozcukler(K, t); ipler(K, t, a); bez(K, t, murekkep(_doku(i), f, t), f, golge(t)); dugum(K, t, a); return K
def isik_serit(F, t, P, e, renk, guc=1.):
    """aynı bez: e 0'da asılı şerit, 1'de kapağın aralığı (P). kenarları düzleşir, dokusu ışığa döner"""
    xc, yc, _, r, s_ = geo(t); XL, XR = (xc+(A0-MX)*s_)*(1-e)+P[[0, 3], 0].mean()*e, (xc+(A1-MX)*s_)*(1-e)+P[[1, 2], 0].mean()*e; yt1, yb1 = P[0, 1], max(P[3, 1], P[0, 1]+1.6*S)
    y0, y1 = max(0, int(min(yt1, yc-230*S))-4), min(H, int(max(yb1, yc+230*S))+5); x0, x1 = max(0, int(XL)-4), min(W, int(XR)+5); X, Y = xx[y0:y1, x0:x1], yy[y0:y1, x0:x1]; u = (X-XL)/(XR-XL); sx = A0+u*(A1-A0); tp, bt = (q.astype(f32)[None] for q in kenar(sx[0]))
    yt = (yc+(tp-MY)*s_+(X[:1]-xc)*r)*(1-e)+yt1*e; yb = (yc+(bt-MY)*s_+(X[:1]-xc)*r)*(1-e)+yb1*e; pay_ = .055*(1-e); v = (Y-yt)/(yb-yt); sy = tp+v*(bt-tp); i, f = duzey(); o = cv2.remap(_doku(i), (sx/f).astype(f32), (sy/f).astype(f32), cv2.INTER_LINEAR, borderMode=cv2.BORDER_CONSTANT)
    vk = np.clip(v, 0, 1); ic_ = np.clip(np.minimum(X-XL-(1-e)*108*(1-vk)*s_, XR-(1-e)*80*vk*s_-X)+.5, 0, 1)*np.clip(np.minimum(Y-yt, yb-Y)+.5, 0, 1); al = o[..., 3]*(1-e)*((v > -pay_) & (v < 1+pay_))*(1-min(1., 5*e)*(1-ic_))+ic_*e; c = o[..., :3]/np.maximum(o[..., 3:], .25); c = c*(1-.75*e)+np.array((1.02, 1.01, 1.), f32)*.75*e; c = c*renk*guc; al = al[..., None]; g = F[y0:y1, x0:x1]; g *= 1-al; g += c*al; return F
