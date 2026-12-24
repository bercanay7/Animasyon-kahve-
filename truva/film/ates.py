"""Mine alevi: 1502 baskısının (166r) alev uçlarına oturan, dalgalanan diller. Boyanışı aynı ustanın yanan Troya levhasından (Met 25.39.1): ak dil, yanında mercan-turuncu vuruş, kırmızı siyah çizgi.
  alev(K, kam, 'g_alev_1', t)                     baskıdaki yerinde yanar (166r / 166r_z üstünde)
  alev(K, kam, 'g_alev_4', t, x=900, y=300, olc=2.)  taban ortası (x,y)'ye taşınır, büyür; başka levhada da kullanılır
  mesale(K, kam, x, y, t, boy=46)                 meşale alevi: (x,y) meşalenin ucu; g_mesale döndürülürse uc(x, y, rot) verir
  sehir(K, kam, t, g=1.)                          166r'nin bütün şehir alevleri; g 0..1 tutuşma (sırayla başlar)
  kor(K, kam, t, L=None, g=1.)                    alevlerin çevreye vurduğu sıcak ışık: alevden ÖNCE çağır
  kivilcim(K, kam, t, L=None, n=60)               yükselen kıvılcım (altın toz)
Bütün konumlar dünya birimi (1x baskı pikseli). K = levha(...).ciz(kam) çıktısı (kare, ek), BGR 0..1; yerinde değişir."""
import math, numpy as np, cv2
f32 = np.float32
# dil: (taban x, taban y, uç x, uç y, en, kıvrım)
ALEVLER = {
    'g_alev_1': [(214, 444, 219, 372, 20, .10), (207, 445, 197, 330, 27, -.10), (246, 440, 273, 371, 19, .16), (232, 442, 247, 386, 18, .12), (199, 446, 191, 392, 13, -.12), (223, 444, 229, 398, 15, -.08), (256, 438, 268, 408, 12, .15)],
    'g_alev_2': [(140, 545, 119, 442, 15, -.14), (128, 520, 67, 396, 21, .08), (134, 545, 110, 456, 17, .10), (141, 534, 148, 466, 12, .14), (122, 508, 96, 470, 12, -.1), (135, 547, 128, 490, 13, -.06)],
    'g_alev_3': [(40, 556, 32, 496, 15, -.12), (56, 555, 62, 508, 12, .12), (49, 557, 54, 493, 17, .08), (44, 557, 42, 524, 12, -.08)],
    'g_alev_4': [(402, 404, 380, 344, 17, -.06), (392, 402, 356, 305, 25, .10), (446, 382, 432, 348, 13, -.1), (420, 392, 392, 307, 27, .08), (466, 381, 476, 352, 13, .14), (456, 382, 452, 325, 22, -.08), (412, 418, 404, 368, 14, -.1), (438, 383, 445, 352, 12, .1)],
    'g_alev_5': [(662, 329, 642, 264, 14, -.16), (689, 329, 693, 292, 11, .12), (678, 330, 667, 257, 22, -.08), (668, 330, 657, 296, 13, .08)],
    'g_alev_6': [(660, 496, 638, 474, 11, .12), (674, 502, 627, 420, 27, .10), (712, 503, 720, 470, 13, .1), (692, 503, 680, 450, 21, -.08), (706, 503, 703, 443, 20, .10), (684, 504, 664, 462, 16, -.1)],
    'g_alev_7': [(1112, 384, 1091, 283, 18, -.10), (1146, 382, 1140, 260, 24, .08), (1126, 386, 1079, 168, 36, .055), (1160, 374, 1167, 323, 16, .14), (1138, 386, 1152, 338, 17, -.1), (1118, 386, 1108, 330, 17, .1)],
    'g_alev_8': [(8, 934, 0, 868, 15, -.12), (38, 932, 48, 860, 15, .14), (24, 935, 21, 838, 24, -.06), (13, 935, 10, 890, 13, .1), (32, 934, 34, 886, 13, -.08)],
    'k1': [(141, 442, 119, 382, 18, -.14), (134, 441, 128, 412, 11, .1)], 'k2': [(6, 561, 0, 525, 13, -.1), (15, 559, 21, 542, 9, .12)], 'k3': [(674, 637, 659, 596, 15, -.14), (704, 636, 713, 594, 17, .14), (690, 637, 687, 587, 17, -.06)], 'k4': [(80, 636, 68, 589, 13, -.12), (87, 636, 88, 573, 15, .1)],
    'k5': [(1048, 355, 1028, 324, 11, -.12), (1080, 357, 1065, 330, 12, -.1), (1090, 356, 1078, 316, 13, .1)], 'yer': [(68, 1010, 66, 962, 15, -.1), (78, 1000, 122, 924, 17, .22), (74, 1006, 92, 927, 18, .16)]}
ALEVLER['g_alev_9'] = MESALE = [(714, 927, 703, 884, 12, -.14), (719, 927, 730, 880, 13, .15), (716.5, 928, 716, 868, 19, -.06), (715, 928, 711, 896, 11, .1)]
SEHIR = ['g_alev_7', 'k5', 'g_alev_5', 'g_alev_4', 'g_alev_1', 'k1', 'g_alev_2', 'g_alev_3', 'k2', 'g_alev_6', 'k3', 'k4', 'g_alev_8']      # çizim sırası: uzaktan yakına
CIZGI, KIRMIZI, MERCAN, SARI, AK = [np.array(q, f32) for q in ((.030, .022, .115), (.045, .10, .62), (.13, .40, .93), (.36, .74, 1.), (.84, .965, 1.))]
def _g(s, a): return float(np.random.default_rng(s*7919+a*104729+17).random())
def _dil(b, u, en, kv, t, f, n=34):
    """ekran pikselinde bir dilin orta çizgisi ve yarı eni; uç dalgalanır. f: 0..1 kişilik"""
    s = np.linspace(0, 1, n); d = u-b; L = float(np.hypot(*d))+1e-6; e = d/L; N = np.array([-e[1], e[0]]); w = 2*math.pi; hz = .9+.5*f; boy = 1+.11*math.sin(w*(hz*.83*t+f*3.1))+.06*math.sin(w*(hz*1.9*t+f*7.7)); yon = 1 if f > .5 else -1
    sal = kv*np.sin(math.pi*s)*(1+.25*math.sin(w*(hz*.5*t+f*5)))+(.050+.03*f)*yon*np.sin(w*s*.95)+s**1.6*(.075*np.sin(w*(hz*t-.80*s+f*11))+.040*np.sin(w*(hz*2.1*t-1.6*s+f*5.3)))+yon*.07*s**4*(1+.6*math.sin(w*(hz*1.1*t+f*4)))
    P = b[None]+e[None]*(s*L*boy)[:, None]+N[None]*(sal*L)[:, None]; g = np.sin(math.pi*s**.66)**1.10; g = np.maximum(g, .46*np.clip(1-s/.30, 0, 1)**.7); g = g*(1-.35*s**3); return P, g*en*.5*(1+.10*math.sin(w*(hz*1.3*t+f*2.2)))
def _cok(P, W, a=1., kay=0., s0=0., s1=1., ek=0., sivri=False):
    """orta çizginin iki yanından çokgen; a: en çarpanı, kay: yana kayma (en oranı), ek: sabit piksel payı, sivri: iki ucu incelen vuruş"""
    n = len(P); u = np.linspace(s0*(n-1), s1*(n-1), max(8, int((s1-s0)*n*1.3))); g = np.arange(n); Q = np.stack([np.interp(u, g, P[:, 0]), np.interp(u, g, P[:, 1])], 1); w = np.interp(u, g, W); d = np.gradient(P, axis=0); d = np.stack([np.interp(u, g, d[:, 0]), np.interp(u, g, d[:, 1])], 1); d /= np.maximum(np.linalg.norm(d, axis=1, keepdims=True), 1e-6); N = np.stack([-d[:, 1], d[:, 0]], 1); c = Q+N*(w*kay)[:, None]; h = w*a
    if sivri: h = h*np.sin(math.pi*np.linspace(.02, .98, len(u)))**.75
    h = (h+ek)[:, None]
    if ek: c = c.copy(); c[-1] += d[-1]*ek*1.5
    return np.vstack([c+N*h, (c-N*h)[::-1]])
def _cogalt(L, th):
    """ana dillerin yanına ince diller: önce arkadakiler, sonra analar, sonra öndekiler"""
    ar, on = [], []
    for j, (bx, by, ux, uy, en, kv) in enumerate(L):
        if en < 9: continue
        d = np.array((ux-bx, uy-by), float); B = float(np.hypot(*d)); N = np.array((-d[1], d[0]))/B
        for q in range(2 if en < 16 else 3): r = [_g(th+j*7+q, 200+i) for i in range(6)]; y = (1 if q % 2 else -1)*(.35+.75*r[0]); f = .50+.34*r[1]; k = np.array((bx, by))+N*en*y*.45; v = k+d*f+N*en*y*(.25+.45*r[2]); (ar if r[3] < .55 else on).append((k[0], k[1]+(.03*B if r[3] >= .55 else 0), v[0], v[1], en*(.42+.22*r[4]), (r[5]-.5)*.36))
    return ar, on
def _bas(F, E, L, pk, t, a=1., tohum=0, buyu=None):
    """L: ekran pikselinde diller [(bx,by,ux,uy,en,kıvrım)]; pk: birim başına piksel. Her dilin bir yanı ak, bir yanı mercan; çizgi kırmızı siyah; taban birbirine karışır"""
    if not L or a <= 0: return
    H, W = F.shape[:2]; D = []; b_ = [1.]*len(L) if buyu is None else list(buyu); ar, on = _cogalt(L, tohum) if len(L) > 1 else ([], []); go = float(np.mean(b_)); T_ = [(q, go, j+100) for j, q in enumerate(ar)]+[(q, b_[j], j) for j, q in enumerate(L)]+[(q, go, j+200) for j, q in enumerate(on)]
    for (bx, by, ux, uy, en, kv), g, j in T_:
        if g <= .02: continue
        b, u = np.array((bx, by), float), np.array((ux, uy), float); u = b+(u-b)*g; f = _g(tohum, j); D.append((*_dil(b, u, en*.74*(.35+.65*g), kv, t, f), _g(tohum, j+50), b, u))
    if not D: return
    A = np.vstack([q[0] for q in D]); m = max(float(q[1].max()) for q in D)+6; x0, y0 = max(0, int(A[:, 0].min()-m)), max(0, int(A[:, 1].min()-m)); x1, y1 = min(W, int(A[:, 0].max()+m)+1), min(H, int(A[:, 1].max()+m)+1)
    if x1-x0 < 2 or y1-y0 < 2: return
    o = 2 if pk < 1.3 and (x1-x0)*(y1-y0) < 9e4 else 1; w, h = (x1-x0)*o, (y1-y0)*o; C = np.zeros((h, w, 3), f32); AL = np.zeros((h, w), f32); kal = max(.55, .46*pk)*o
    def doldur(q, sl=None):
        X, Y = (0, 0) if sl is None else (sl[1].start, sl[0].start); wh = (h, w) if sl is None else (sl[0].stop-Y, sl[1].stop-X); m_ = np.zeros(wh, np.uint8); cv2.fillPoly(m_, [np.round(((q-(x0, y0))*o-(X, Y))*16).astype(np.int32)], 255, cv2.LINE_AA, 4); return m_.astype(f32)/255
    for P, wd, f, b, u in D:
        dis = _cok(P, wd, 1., 0., ek=kal/o); q0 = (dis-(x0, y0))*o; X0, Y0 = np.maximum(np.floor(q0.min(0)).astype(int)-3, 0); X1, Y1 = min(w, int(q0[:, 0].max())+4), min(h, int(q0[:, 1].max())+4)
        if X1-X0 < 2 or Y1-Y0 < 2: continue
        sl = (slice(Y0, Y1), slice(X0, X1)); yan = 1 if f > .5 else -1; en = float(wd.max())*o; B = u-b; Bk = float(B@B)+1e-6; gx = (np.arange(X0, X1, dtype=f32)[None]/o+x0-b[0]); gy = (np.arange(Y0, Y1, dtype=f32)[:, None]/o+y0-b[1]); pr = (gx*B[0]+gy*B[1])/Bk; tb = np.clip((pr+.03)/.15, 0, 1); tb = tb*tb*(3-2*tb)
        def kat(a_, k_, s0, s1, sg, sv=False): z = doldur(_cok(P, wd, a_, k_, s0, s1, sivri=sv), sl); return cv2.GaussianBlur(z, (0, 0), sg) if sg > .3 else z
        q = doldur(dis, sl); ic = doldur(_cok(P, wd, 1.), sl); uc = np.clip((pr-.55)/.5, 0, 1)[..., None]; c = MERCAN*(1-uc)+KIRMIZI*uc
        for renk, a_, k_, s0, s1, sg, gz in ((SARI, .78, yan*.24, 0, .93, .10*en, .95), (AK, .46, yan*.50, 0, .84, .07*en, 1.)): z = (kat(a_, k_, s0, s1, sg)*ic*gz)[..., None]; c = c*(1-z)+renk*z
        if en > 3.2*o:                               # levhadaki gibi dil boyunca ince mercan vuruşlar
            for k_, s0, s1, a_, gz in ((yan*.30, .16, .84, .070, .75), (yan*.62, .08, .56, .055, .55), (-yan*.55, .10, .74, .060, .85), (-yan*.20, .22, .92, .050, .70)): z = (kat(a_*1.5, k_, s0, s1, .3, True)*ic*gz)[..., None]; c = c*(1-z)+np.array((.075, .19, .74), f32)*z
        ln = np.clip((pr-.10)/.22, 0, 1); q = np.maximum(ic, q*ln); c = CIZGI*(1-ic[..., None])+c*ic[..., None]; tn = (1-tb)[..., None]; c = c*(1-tn*.7)+SARI*tn*.7*ic[..., None]+c*0; q = q*tb; C[sl] = C[sl]*(1-q[..., None])+c*q[..., None]; AL[sl] = AL[sl]*(1-q)+q
    if o > 1: C = cv2.resize(C, (x1-x0, y1-y0), interpolation=cv2.INTER_AREA); AL = cv2.resize(AL, (x1-x0, y1-y0), interpolation=cv2.INTER_AREA)
    AL = AL[..., None]*a; f_ = F[y0:y1, x0:x1]; f_ *= 1-AL; f_ += C*a
    if E is not None: e = E[y0:y1, x0:x1]; e *= 1-AL; e += AL*np.array((0, .5, .5), f32)
def _ekran(kam, boyut=None):
    from motor import W, H, S; X, Y, z = kam; z = z*S; return lambda x, y: ((x-X)*z+W/2, (y-Y)*z+H/2), z
def _dizi(ad): return ALEVLER[ad] if isinstance(ad, str) else ad
def _orta(L): x = np.array([(q[0], q[1]) for q in L], float); return float(x[:, 0].mean()), float(x[:, 1].max())
def hazir(ad, x=None, y=None, olc=1.):
    """alevi taşır ve büyütür: dünya biriminde dil listesi"""
    L = _dizi(ad); cx, cy = _orta(L); X, Y = (cx if x is None else x), (cy if y is None else y); return [(X+(a-cx)*olc, Y+(b-cy)*olc, X+(c-cx)*olc, Y+(d-cy)*olc, e*olc, f) for a, b, c, d, e, f in L]
def alev(K, kam, ad, t, x=None, y=None, olc=1., a=1., g=1., tohum=None, hiz=1.):
    """g: 0..1 tutuşma (diller tabandan büyür). tohum: aynı alevi ikinci kez koyarken değiştir"""
    F, E = K; T, z = _ekran(kam); L = hazir(ad, x, y, olc); th = (abs(hash_(ad)) % 997 if tohum is None else tohum); M = [(*T(p, q), *T(r, s), e*z, k) for p, q, r, s, e, k in L]; n = len(M); b = None if g >= 1 else [float(np.clip(g*(1.35+.25*(n > 3))-.35*((j*2+1) % n)/max(1, n-1), 0, 1)) for j in range(n)]; _bas(F, E, M, z, t*hiz+th*.37, a, th, b); damla(K, kam, L, t*hiz, a*min(1, g*g), th); return K
def hash_(s): return sum((i+3)*ord(c)*31 for i, c in enumerate(s)) if isinstance(s, str) else 5
def damla(K, kam, L, t, a=1., tohum=0, n=2):
    """dil ucundan kopan küçük alev damlası (baskıdaki gibi)"""
    F, E = K; T, z = _ekran(kam); buyuk = sorted(L, key=lambda q: -q[4])[:3]
    for j in range(n):
        om = .95+.5*_g(tohum, 70+j); p = t/om+_g(tohum, 80+j); c = int(math.floor(p)); p -= c
        if _g(tohum+c*13, 90+j) > .62: continue
        q = buyuk[int(_g(tohum+c*7, 60+j)*len(buyuk))]; h = math.hypot(q[2]-q[0], q[3]-q[1]); r = q[4]*.20*math.sin(math.pi*min(1, p*1.05))**.7; x = q[2]+h*(.05*math.sin(6*p+c)+.06*p); y = q[3]-h*(-.06+.34*p)
        if r*z > .8: X, Y = T(x, y); _bas(F, E, [(X, Y+r*2.2*z, X+r*.5*z, Y-r*2.6*z, r*2.1*z, .12)], z, t+j, a*(1-p**3), tohum+c)
def mesale(K, kam, x, y, t, boy=60., a=1., g=1., ruzgar=0., tohum=4, isik=1.):
    """meşalenin ucundaki alev. boy: dünya birimi; ruzgar: -1..1 (meşale hızla gidince ters yöne yatır)"""
    o = boy/60.; cx, cy = _orta(MESALE); L = [(x+(p-cx)*o, y+(q-cy)*o, x+(r-cx+ruzgar*(cy-s)*.75)*o, y+(s-cy)*o*(1-.18*abs(ruzgar)), e*o, k) for p, q, r, s, e, k in MESALE]
    if isik > 0: hale(K, kam, x, y-boy*.45, boy*1.5, .42*isik*g*a*(1+.12*math.sin(t*17)+.10*math.sin(t*7.3)))
    F, E = K; T, z = _ekran(kam); _bas(F, E, [(*T(p, q), *T(r, s), e*z, k) for p, q, r, s, e, k in L], z, t*1.25, a, tohum, [g]*4); damla(K, kam, L, t, a*g, tohum, 1); return K
def uc(x=690., y=981., rot=0., sc=1.):
    """g_mesale (x,y)'ye konup rot kadar dönünce meşalenin ucu: mesale(K, kam, *uc(x, y, rot), t)"""
    c, s = math.cos(rot)*sc, math.sin(rot)*sc; return x+26.5*c+55.*s, y+26.5*s-55.*c
def hale(K, kam, x, y, r, g=.4, renk=(.10, .36, .86)):
    """alevin çevresindeki ışık (toplamalı)"""
    F = K[0]; T, z = _ekran(kam); X, Y = T(x, y); r *= z; R = int(r*2.4)+2; H, W = F.shape[:2]; x0, y0, x1, y1 = max(0, int(X)-R), max(0, int(Y)-R), min(W, int(X)+R), min(H, int(Y)+R)
    if x1-x0 < 2 or y1-y0 < 2 or g <= 0: return K
    yy, xx = np.mgrid[y0:y1, x0:x1].astype(f32); d = ((xx-X)**2+(yy-Y)**2)/(r*r); F[y0:y1, x0:x1] += (np.clip(np.exp(-d*1.5)-.0008, 0, None)*g)[..., None]*np.array(renk, f32); return K
def kor(K, kam, t, L=None, g=1., guc=1.):
    """alevlerin duvarlara, damlara vurduğu sıcak ışık: çizgiyi parlatır, camı kızartır. L: alev adları"""
    F = K[0]; T, z = _ekran(kam); H, W = F.shape[:2]; q = 8; h, w = H//q+1, W//q+1; yy, xx = np.mgrid[0:h, 0:w].astype(f32); I = np.zeros((h, w), f32)
    for j, ad in enumerate(L or SEHIR):
        D = _dizi(ad); cx, cy = _orta(D); ust = min(p[3] for p in D); b = cy-ust; X, Y = T(cx, cy-b*.30); r = max(b, 50)*1.25*z/q; I += np.exp(-(((xx-X/q)/r)**2+((yy-Y/q)/(r*.95))**2))*min(1.3, .45+b/150)*(1+.10*math.sin(t*(6+j*.7)+j*2)+.07*math.sin(t*(13+j)+j))
    I = cv2.resize(np.clip(I, 0, 1.6), (W, H), interpolation=cv2.INTER_CUBIC)[..., None]*g*guc; I = I*(1-.80*np.clip((F@np.array((.114, .587, .299), f32))[..., None]*1.5-.12, 0, 1)); F *= 1+I*np.array((.05, .55, 1.65), f32); F += I*np.array((.012, .045, .150), f32); return K
def sehir(K, kam, t, g=1., a=1., isik=1.):
    """bütün şehir yanar. g 0..1: evler sırayla tutuşur"""
    if g <= 0: return K
    if isik: kor(K, kam, t, g=min(1, g)**1.2, guc=isik)
    n = len(SEHIR)
    for j, ad in enumerate(SEHIR): alev(K, kam, ad, t, a=a, g=float(np.clip(g*2.2-1.2*((j*5) % n)/(n-1), 0, 1)))
    return K
def kivilcim(K, kam, t, L=None, n=70, a=1., tohum=2):
    """alevlerden yükselen altın kıvılcım; uzaklaştıkça söner"""
    F = K[0]; T, z = _ekran(kam); L = L or SEHIR; H, W = F.shape[:2]
    for j in range(n):
        om = 2.2+2.4*_g(tohum, j); p = t/om+_g(tohum, j+500); c = int(math.floor(p)); p -= c; D = _dizi(L[int(_g(tohum+c*3, j+900)*len(L))]); q = D[int(_g(tohum+c*5, j+1300)*len(D))]; h = 60+110*_g(tohum+c, j+77); x = q[2]+math.sin(p*5+j)*9+(_g(tohum+c, j+31)-.5)*46*p; y = q[3]+12-h*p; X, Y = T(x, y); r = max(.9, z*(.34+.5*_g(tohum, j+7))*(1-p*.6)); R = int(r*4)+2; ix, iy = int(X), int(Y)
        if not (R < ix < W-R and R < iy < H-R): continue
        yy, xx = np.mgrid[iy-R:iy+R+1, ix-R:ix+R+1].astype(f32); d = ((xx-X)**2+(yy-Y)**2)/(r*r); s = math.sin(math.pi*min(1, p*1.1))**.6*a; F[iy-R:iy+R+1, ix-R:ix+R+1] += ((np.exp(-d*1.4)*.95+np.exp(-d*.25)*.16)*s)[..., None]*np.array((.22, .62, 1.), f32)
    return K
def bas(O, k, kok, adlar, t=0.):
    """durağan alev: k ölçeğinde bir görüntü parçasına (BGR 0..1, kökü kok) çizer; levha ve kesik üretimi için"""
    for ad in adlar: L = [((p-kok[0])*k, (q-kok[1])*k, (r-kok[0])*k, (s-kok[1])*k, e*k, v) for p, q, r, s, e, v in _dizi(ad)]; th = abs(hash_(ad)) % 997; _bas(O, None, L, k, t+th*.37, 1., th)
    return O
def kesik(ad, t=0., k=8, pay=8):
    """alevi saydam zeminde verir: BGRA uint8, x0, y0"""
    L = _dizi(ad); A = np.array([(q[0], q[1]) for q in L]+[(q[2], q[3]) for q in L]); e = max(q[4] for q in L); x0, y0 = np.floor(A.min(0)-pay-e*.5-.12*(A[:, 1].max()-A[:, 1].min())); x1, y1 = np.ceil(A.max(0)+pay+e*.4); w, h = int((x1-x0)*k), int((y1-y0)*k); a, b = np.zeros((h, w, 3), f32), np.ones((h, w, 3), f32); bas(a, k, (x0, y0), [ad], t); bas(b, k, (x0, y0), [ad], t); al = np.clip(1-(b-a).mean(2), 0, 1); c = a/np.maximum(al, 1e-3)[..., None]; ys, xs = np.where(al > .01); p = 4; Y0, Y1, X0, X1 = max(0, ys.min()-p), min(h, ys.max()+p), max(0, xs.min()-p), min(w, xs.max()+p); c = np.where(al[..., None] > .02, c, CIZGI)
    return np.dstack([np.clip(c*255+.5, 0, 255), al*255+.5]).astype(np.uint8)[Y0:Y1, X0:X1], x0+X0/k, y0+Y0/k
