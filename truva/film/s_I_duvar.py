"""I01: surun İÇ yüzü. Biz şehrin içindeyiz; küçük kapının kemerinden dışarısı (gerçek levhanın dünyası) görünür. Tuğlalar tek tek sökülür, duvar bize doğru yıkılır.
Duvarın kendi dünyası: 640 x 360 birim (kam=(320,180,3) tam kare). Kemer ortası (236, 226), açıklık yarı eni 41, tepesi y 185, eşik y 322.
  duvar(K, kam, t, VURUS, SOKUM, dis)   K: dışarısının karesi (F, E): sökülen yerlerden görünür. Döner: açıklık maskesi (ekran, 0..1)
  kazmacilar(K, kam, t, A_)       duvarı açan üç adam (s_I'deki eski kazmacilar'ın yerine). A_: s_I'nin globals()'ı, anlar oradan okunur
  yakin_el(t, A_)                 tYIL+.14 .. tKEN-.05: tuğlayı söken iki el, tam kare; dışında None
  python s_I_duvar.py kazma | yakin   sI_kz_* parçalarını üretir
  python s_I_duvar.py kur     parçaları üretir (sI_duvar, sI_yer, sI_parmak, sI_uzanan_1..3)"""
import sys, math, functools, numpy as np, cv2
from motor import *
import motor, oyun as O
CX, KY0, RI, RO, YER_ = 236., 226., 41., 55., 322.      # kemerin ortası, yay başlangıcı, iç/dış yarıçap, eşik
BO, EN = 14., 31.
@functools.lru_cache(None)
def tuglalar():
    """[(x0, y0, en, tür)] tür 0 tuğla; kemer taşları ayrı: tas()"""
    r = np.random.default_rng(41); o = []; y = -8.; i = 0
    while y < YER_:
        x = -34+(i % 2)*EN/2+r.uniform(-3, 3)
        while x < 660: w = EN*r.uniform(.80, 1.20); o.append((float(x), float(y), float(w))); x += w
        y += BO; i += 1
    return o
@functools.lru_cache(None)
def taslar():
    """kemerin taşları: yayda 9, iki söğede dörder; her biri çokgen (dünya)"""
    o = []; A = np.linspace(math.pi, 2*math.pi, 10)
    for a, b in zip(A, A[1:]): t = np.linspace(a, b, 8); o.append(np.vstack([np.stack([CX+RO*np.cos(t), KY0+RO*np.sin(t)], 1), np.stack([CX+RI*np.cos(t[::-1]), KY0+RI*np.sin(t[::-1])], 1)]))
    for s in (-1, 1):
        for k in range(4): y0, y1 = KY0+k*24, KY0+(k+1)*24; d = RO+(3 if k % 2 else -2); o.append(np.array([(CX+s*RI, y0), (CX+s*d, y0), (CX+s*d, y1), (CX+s*RI, y1)]))
    return o
ACIK = np.vstack([[(CX-RI, YER_+40)], np.stack([CX+RI*np.cos(np.linspace(math.pi, 2*math.pi, 40)), KY0+RI*np.sin(np.linspace(math.pi, 2*math.pi, 40))], 1), [(CX+RI, YER_+40)]])
# ---------------------------------------------------------------- yıkım
@functools.lru_cache(8)
def plan(V, SOK):
    """her tuğlanın kopma anı, hızı. V: ((an,(x,y),yarıçap)..) vuruşlar; SOK: ((an,(x,y))..) elle çekilen tek tuğlalar"""
    r = np.random.default_rng(9); o = []
    for x, y, w in tuglalar():
        cx, cy = x+w/2, y+BO/2; T = 1e9; kay = (cx, cy)
        for t0, (a, b), R in V:
            d = math.hypot((cx-a)/1.12, cy-b); g = R*(1+.16*math.sin(3.1*math.atan2(cy-b, cx-a)+a)+.10*r.uniform(-1, 1))
            if d < g and t0+d/520.+max(0, d-60)/330. < T: T = t0+d/520.+max(0, d-60)/330.; kay = (a, b)
        el = 0
        for t0, (a, b) in SOK:
            if x <= a < x+w and y <= b < y+BO: T = min(T, t0); el = 1
        u = np.array((cx-kay[0], cy-kay[1])); u = u/max(10., np.hypot(*u)); o.append((T+(0 if el else r.uniform(0, .09)), x, y, w, float(u[0]*r.uniform(40, 170)+r.uniform(-30, 30)), float(-r.uniform(30, 150)+u[1]*40), float(r.uniform(-6, 6)), int(r.integers(0, 8)), float(r.uniform(1.0, 1.9)), el))
    k = []
    for i, P in enumerate(taslar()):
        cx, cy = P.mean(0); T = min([t0+math.hypot(cx-a, cy-b)/520.+.05 for t0, (a, b), R in V if math.hypot((cx-a)/1.12, cy-b) < R*1.02] or [1e9]); k.append((T+r.uniform(0, .10), float(cx), float(cy), i))
    return o, k
def maske_(t, V, SOK, k=2, son=(-24., -20., 664., 372.)):
    """duvarın kalan yeri: k px/birim, uint8 (255 duvar)"""
    x0, y0, x1, y1 = son; m = np.full((int((y1-y0)*k), int((x1-x0)*k)), 255, np.uint8); B, T = plan(V, SOK); q = lambda P: [np.round((np.asarray(P, float)-(x0, y0))*k*16).astype(np.int32)]
    for b in B:
        if t >= b[0]: cv2.rectangle(m, (int(round((b[1]-x0)*k)), int(round((b[2]-y0)*k))), (int(round((b[1]+b[3]-x0)*k)), int(round((b[2]+BO-y0)*k))), 0, -1)
    kal = [(n, P) for n, P in enumerate(taslar()) if t < T[n][0]]; [cv2.fillPoly(m, q(P), 255, cv2.LINE_AA, 4) for _, P in kal]; cv2.fillPoly(m, q(ACIK), 0, cv2.LINE_AA, 4); return m, son, k
def _ekrana(m, son, k, kam): X, Y, z = kam; z = z*S; M = np.array([[z/k, 0, (son[0]-X)*z+W/2], [0, z/k, (son[1]-Y)*z+H/2]], np.float64); return cv2.warpAffine(m, M, (W, H), flags=cv2.INTER_LINEAR, borderMode=cv2.BORDER_CONSTANT, borderValue=255).astype(f32)*f32(1/255)
VP = (300., 205.)      # duvarın kalınlığının kaçtığı nokta
def duvar(K, kam, t, V, SOK=(), isik=1., sars=(0., 0.), centik=0., ucan=1.):
    """K üstünde dışarısı hazır; duvarı, kalınlığını, içeri sızan ışığı ve düşen tuğlaları ekler. centik: 0..10 parlayan çentik sayısı"""
    F, E = K; m, son, k = maske_(t, V, SOK); kam = (kam[0]+sars[0], kam[1]+sars[1], kam[2]); al = _ekrana(m, son, k, kam); ac = 1-al; q = .945; ka = (VP[0]+(kam[0]-VP[0])/q, VP[1]+(kam[1]-VP[1])/q, kam[2]*q); al2 = _ekrana(m, son, k, ka); dis = F.copy()
    G = max(1., 30*S*kam[2]/3); kc = cv2.resize(ac, (W//4, H//4), interpolation=cv2.INTER_AREA); g1 = cv2.resize(cv2.GaussianBlur(kc, (0, 0), G/4*.45), (W, H), interpolation=cv2.INTER_LINEAR); g2 = cv2.resize(cv2.GaussianBlur(kc, (0, 0), G/4*2.4), (W, H), interpolation=cv2.INTER_LINEAR)
    # kalınlık: aynı duvarın biraz ötedeki kopyası, gün ışığında
    koy(K, 'sI_duvar', 0, 0, ka, maske=al2, ton=(1.02, 1.10, 1.20)); ic = np.clip(ac*al2, 0, 1)[..., None]; F *= 1+ic*.35*isik
    # ön yüz: karanlık, açıklığın çevresi ışık alır
    N = kara(); koy(N, 'sI_duvar', 0, 0, kam); D, DE = N; amb = np.clip(.34+isik*(1.05*g1+.95*g2), 0, 1.45)[..., None]; D = D*amb*np.array((.98, .96, 1.), f32)
    if centik > 0: D = centikler(D, DE, kam, centik, amb)
    a = al[..., None]; F *= 1-a; F += D*a; E *= 1-a; DE[..., 0] *= np.clip(.30+isik*(1.0*g1+.8*g2), 0, 1.3); E += DE*a
    ken = cv2.GaussianBlur(al, (0, 0), max(.6, 1.1*S*kam[2])); F += (np.clip(ken*(1-ken)*4-.2, 0, 1)*al*.34*isik)[..., None]*np.array((.62, .86, 1.), f32)      # kırık kenarda ışık çizgisi
    # içeri uzanan ışık huzmesi: aşağı ve bize doğru
    hz = np.zeros_like(kc)
    for i in range(7): s_ = 1+.10*i; hz += cv2.warpAffine(kc, np.array([[s_, 0, W/8*(1-s_)], [0, s_, H/8*(1-s_)*.55]], f32), (W//4, H//4), flags=cv2.INTER_LINEAR)*(.86**i)
    hz = cv2.resize(cv2.GaussianBlur(hz, (0, 0), G/4*.6), (W, H), interpolation=cv2.INTER_LINEAR)/5; F += (hz*al*.13*isik)[..., None]*np.array((.92, .97, 1.), f32)
    return ac
def centik_yeri(i): return 398+i*11.6, 198+1.5*math.sin(i*2.3)
def centikler(D, DE, kam, n, amb=1.):
    """on yılın on çentiği: altın, taşa kazınmış"""
    X, Y, z = kam; z = z*S; r = np.random.default_rng(8)
    for i in range(10):
        a, b, c = r.uniform(-1, 1, 3); x, y = centik_yeri(i); u = kis(n-i, 0, 1.)
        P = np.array([(x+a*1.0, y+b*1.6), (x+.6*c, y+14), (x+a*-1.2, y+29+c*2)]); e = (egri(P, 16)-(X, Y))*z+(W/2, H/2); cizgi(D, e+np.array((1.1, 1.0))*z*.55, 2.4*z, (.03, .025, .03), .85, uc=(.3, .1)); g = .22+1.15*u*(1+1.6*math.exp(-3.2*max(0, n-i-1)) if n > i else 0); cizgi(D, e, 1.75*z, np.array(ALTIN)*g, 1., E=DE if u > .5 else None, uc=(.35, .1))
        if .02 < n-i < 3: isik_noktasi(D, *(e[len(e)//2]/S), 26*kam[2]/4, .55*math.exp(-2.4*(n-i-.5)))
    return D
def dusen(K, kam, t, V, SOK=(), a=1., ton=(.80, .80, .84)):
    """kopan tuğlalar bize doğru büyüyerek düşer, yerde kalır"""
    B, T = plan(V, SOK); X, Y, z = kam
    for i, b in enumerate(B):
        u = t-b[0]
        if u <= 0 or u > 3.2 or (i % 5 > 2 and not b[9]): continue
        cx, cy = b[1]+b[3]/2, b[2]+BO/2; h = YER_+6+(i*29 % 34)-cy; g = 780.; vy = max(0., b[5]*.2)+8.; b = list(b); b[4] = b[4]*.26; b[8] = b[8]*.30; b[6] = b[6]*.6; Td = (-vy+math.sqrt(max(1., vy*vy+2*g*max(4., h))))/g; n = min(u, Td); yk = b[8]*(1-math.exp(-1.7*n))*.55; x, y, r = cx+b[4]*n, cy+vy*n+.5*g*n*n, b[6]*n
        if u > Td: s = u-Td; v2 = -.24*(vy+g*Td); T2 = -2*v2/g; q = min(s, T2); x += b[4]*.4*q; y = cy+h+v2*q+.5*g*q*q; r += b[6]*.4*q
        sc = b[3]/27.*(1+yk); koy(K, f'c_tugla_{b[7]}', 236+(x-236)*(1+yk*.5), y+yk*14, kam, sc=sc, rot=r, golge=.4, gx=4, gy=9, gb=7, ton=ton, a=a*float(1-sg(u, 2.6, 3.2)))
    for T_, cx, cy, i in T:
        u = t-T_
        if u <= 0 or u > 3: continue
        n = min(u, 1.1); koy(K, f'c_tugla_{i % 8}', cx+(cx-CX)*.5*n, min(YER_+16, cy-40*n+320*n*n), kam, sc=1.0+.5*n, rot=(i-8)*.5*n, ton=(1.2, 1.4, 1.55), golge=.4, gx=4, gy=9, gb=7, a=a*float(1-sg(u, 2.4, 3)))
    return K
# ---------------------------------------------------------------- duvarı elleriyle açan üç Truvalı
# poz: (alt elin yana ve yukarı yeri, sapın açısı, gövdenin yatması, çökme, kalça kayması, arka ayak, ön ayak); yana: yüzün baktığı yön +, adamın kendi birimi (boy ~ 300)
KZ = dict(tasi=(56., 168., 66., .02, 4., 0., -20., 18.),       # önünde taşır, yürür
          kalk=(14., 326., 163., -.30, 15., -16., -36., 32.),    # (a) kazma omuz üstünden arkada, dirsekler iki yana kırık, gövde geriye yay, dizler kırık
          inis=(66., 288., 104., .04, 8., 4., -36., 36.),        # (b) tepeden iner
          sapla=(94., 158., 66., .30, 24., 16., -40., 38.),      # (c) saplanır, gövde öne eğik
          cek=(82., 162., 63., .04, 18., 0., -38., 36.))         # (d) söker, geri çeker
SAP_ = 118.                                                      # kazmanın demiri sapın ucundan bu kadar ötede
def _kz(L, t):
    """L: [(an, poz adı, eğri)]"""
    return kf(t, [(a, KZ[p] if isinstance(p, str) else p, e) for a, p, e in L])
def _tik(u): return kis(u)**2.4                                         # iniş: ağır başlar, hızla saplanır
def adam_kazma(K, kam, t, x0, y0, s, sc, poz, giysi, bas, bacak, tohum=0, agiz=.4, bakis=(.9, 0.), dx=0., yuru=None, bas_rot=0., kas=1.):
    """yüz iki kolun önünde kalır (baş en son bir kez daha konur). Döner: kazmanın ucu (dünya)"""
    import s_I_insan as IN, s_I_esik as ES
    eu, ev, aci, yat, cok, kal, ar, on = poz; sl = math.sin(t*6.3+tohum*2.1); yat += .035*sl; ev += 2.5*sl; cok += 2.*abs(sl); X = x0+dx; W_ = lambda u, v: (X+s*u*sc, y0-v*sc); a = math.radians(aci); d = np.array((math.cos(a), math.sin(a))); e = np.array((eu, ev)); h1, h2 = e, e+d*40
    ay = ((s*ar, 0.), (s*on, 0.)) if s > 0 else ((s*on, 0.), (s*ar, 0.)); ay = yuru if yuru is not None else ay; ES.temas(K, kam, [(X+q[0]*sc, y0, 21*sc, 5*sc, .75) for q in ay]); rot = -a if s > 0 else -(math.pi-a); b = W_(*(e-d*9)); arka = aci > 122
    if arka: koy(K, 'sI_kz_kazma', b[0], b[1], kam, sc=sc, rot=rot, sy=float(s), golge=.25, gx=3, gy=5, gb=5)      # omuz üstündeyken kazma başın arkasında
    p1, p2 = W_(*h1), W_(*h2); q = dict(sc=sc, yat=s*yat, cok=cok, kal=s*kal, ayak=ay, diz=s, sol=p2 if s > 0 else p1, sag=p1 if s > 0 else p2, dirsek=(1, -1), yon=s, bakis=(bakis[0]*s, bakis[1]), agiz=agiz, kas=kas, tohum=tohum, golge=.2, bas_rot=s*bas_rot); B = IN.insan(K, kam, t, X, y0, giysi, bas, bacak, **q)
    if not arka: koy(K, 'sI_kz_kazma', b[0], b[1], kam, sc=sc, rot=rot, sy=float(s), golge=.25, gx=3, gy=5, gb=5)
    IN.bas_koy(K, kam, t, bas, B['bas'][0], B['bas'][1], sc, s, B['bas'][2], (bakis[0]*s, bakis[1]), O.kirpma(t, tohum), agiz, kas, golge=.30); IN.yumruklar(K, kam, [B['sol'], B['sag']], sc); return W_(*(e-d*9+d*SAP_+np.array((d[1], -d[0]))*56))
def kazmacilar(K, kam, t, A_):
    """A_: s_I'nin anları (tDUS, tGED, tKEN, tELL, tACT). lacivert ve bordo kazma vurur, zeytin elleriyle tuğla söker, omzunun üstünden arkaya atar. Üçü hep ayrı evrede; vuruş anları eskisi gibi"""
    import s_I_insan as IN, s_I_esik as ES, kass_oyna as KO
    G, K_, E_, C = A_['tGED']+.05, A_['tKEN']+.02, A_['tELL']+.04, A_['tACT']; g0 = A_['tDUS']+.25; sark = lambda i: max(.30, KO.sarki(t, i)); kac = lambda i: float(sg(t, C+.42+.06*i, C+1.0+.06*i))
    if t < g0: return
    for i, (s, sc, y0, tx, ty, giysi, bas, bacak, bas_, L) in enumerate((
        (1, .50, 330., 402., 213., 'lacivert', 'sI_bas_s3', 'bordo', g0, [(g0+.42, 'tasi', io), (G-.12, 'kalk', io), (K_-.13, 'kalk', io), (K_-.06, 'inis', _tik), (K_, 'sapla', _tik), (K_+.12, 'sapla', io), (K_+.32, 'cek', io), (C-.20, 'kalk', io), (C-.02, 'inis', _tik), (C+.05, 'sapla', _tik), (C+.24, 'sapla', io), (C+.55, 'cek', io)]),
        (-1, .49, 328., 474., 211., 'bordo', 'sI_bas_a2', 'lacivert', g0+.12, [(g0+.62, 'tasi', io), (G+.02, 'cek', io), (E_-.30, 'kalk', io), (E_-.10, 'inis', _tik), (E_, 'sapla', _tik), (E_+.14, 'sapla', io), (E_+.34, 'cek', io), (C+.02, 'kalk', io), (C+.13, 'inis', _tik), (C+.20, 'sapla', _tik), (C+.36, 'sapla', io), (C+.70, 'cek', io)]))):
        a = math.radians(KZ['sapla'][2]); d = np.array((math.cos(a), math.sin(a))); uc = np.array(KZ['sapla'][:2])-d*9+d*SAP_+np.array((d[1], -d[0]))*56; x0 = tx-s*uc[0]*sc; y0 = ty+uc[1]*sc if abs(ty+uc[1]*sc-y0) < 13 else y0
        u = kis((t-bas_)/.62); dx = -s*(230*(1-float(cik(u)))+300*kac(i)); yur = IN.adimlar(dx, 30, 7, i*.3) if u < 1 or kac(i) > .01 else None; vz = max(O.zarf(t, h-.03, .03, .10, .25) for h in ((K_, C+.05) if i == 0 else (E_, C+.20)))
        adam_kazma(K, kam, t, x0, y0, s, sc, _kz(L, t), giysi, bas, bacak, i, max(sark(i), .9*vz), (.9, -.15+.4*vz), dx, yur, .10*math.sin(t*6.3+i))
    # ---- zeytin: iki eliyle tuğlayı kavrar, asılır, söker, omzunun üstünden arkaya atar
    s, sc, y0 = -1, .52, 341.; bx = 440.; u = kis((t-g0-.02)/.55); X = bx+46+300*(1-float(cik(u)))+300*kac(2)*1.; T_ = ((G, (452., 212.)), (C-.10, (474., 206.))); n = 0 if t < G+.62 else 1; tk, (hx, hy) = T_[n]; w = t-tk
    al = float(sg(w, -.34, -.16)) if n else 1.; ce = float(gir(kis((w+.16)/.16))) if w < 0 else 1.; at_ = float(sg(w, .10, .36)); don = float(sg(w, .46, .62)) if n == 0 else 0.
    ey0 = (hy+6)*1.; dv = np.array((hx, ey0)); go = np.array((X-10, y0-222*sc)); om = np.array((X+38, y0-318*sc)); bosta = np.array((X-26, y0-206*sc)); h = (bosta*(1-al)+dv*al) if w < -.16 else dv+(go-dv)*(.16*kis((w+.16)/.16)) if w < 0 else (dv+(go-dv)*.16)*(1-float(cik(kis(w/.12))))+go*float(cik(kis(w/.12)))
    if w > .10: h = go+(om-go)*at_+np.array((0, -66*math.sin(math.pi*at_))); h = h+(bosta-h)*don+np.array((-8., -62.))*math.sin(math.pi*don)
    tit = 1.2*math.sin(t*70)*(1 if -.16 < w < 0 else 0); h = h+(tit, 0); yat = -.26*al*(1-ce)*(w < 0)+(.30*(1-at_)+.10*at_)*(w >= 0)*(1-don)+.16*ce*(w < 0); yur = IN.adimlar(X-bx-46, 30, 7, .5) if u < 1 or kac(2) > .01 else None; ay = yur if yur is not None else ((-34., 0.), (32., 0.)); ES.temas(K, kam, [(X+q[0]*sc, y0, 21*sc, 5*sc, .75) for q in ay]); tut = -.10 < w < .33; brot = .10*tit+(2.6*at_ if w > .1 else 0.); br = f'c_tugla_{(3, 5)[n]}'
    e1, e2 = h+np.array((-9., 3.)), h+np.array((11., 1.)); B = IN.insan(K, kam, t, X, y0, 'zeytin', 'c_cocuk_1_bas', 'kahve', sc=sc, yat=yat, cok=10+12*ce*(w < .1), kal=12*ce*(w < .1), ayak=ay, diz=s, sol=tuple(e1), sag=tuple(e2), dirsek=(1, -1), yon=s if at_ < .5 or don > .5 else -s*.0-1, bakis=(-.9, .2) if w < .1 else (-.2, -.8), agiz=max(sark(2), .85*O.zarf(t, tk-.02, .03, .12, .3)), kas=1., tohum=2, golge=.2)
    if 0 <= w < .33: koy(K, br, h[0], h[1]-3, kam, sc=1.12, rot=brot, golge=.35, gx=3, gy=5, gb=5, ton=(1.05, 1.05, 1.12))
    for m_, (t_, _) in enumerate(T_):                   # omuzdan arkaya uçan tuğlalar, her biri kendi saatinde
        v = t-t_-.33; ty_ = om[1]-290*v+470*v*v
        if 0 <= v < 1.2 and ty_ < 352: koy(K, f'c_tugla_{(3, 5)[m_]}', bx+46+38+270*v, ty_, kam, sc=1.12+.5*v, rot=2.6+7*v, golge=.4, gx=4, gy=8, gb=6, ton=(1.05, 1.05, 1.12))
    IN.bas_koy(K, kam, t, 'c_cocuk_1_bas', B['bas'][0], B['bas'][1], sc, -1, B['bas'][2], (-.9, .2) if w < .1 else (-.2, -.8), O.kirpma(t, 2), max(sark(2), .85*O.zarf(t, tk-.02, .03, .12, .3)), 1., golge=.30); IN.yumruklar(K, kam, [B['sol'], B['sag']], sc); return K
def kz_kazma():
    """sI_kz_kazma: uzun saplı, demiri altın kazma (koyu duvarda okunur). (0,0) sapın ucu, demir x=118'de, uçları y=+-58"""
    from portre_el import Bos
    from portre_boya import R, yaz_parca, egri_ac, yum, bula, gurultu, ALTIN_K
    P = Bos(-14, -76, 142, 76); T = P.T; P.taban((.05, .04, .045)); SAPC = [([(-4, 0), (40, 1.2), (84, -.8), (128, 0)], [9.4, 8.6, 8.8, 9.6], (.9, .9))]; P.ic([(SAPC[0][0], [13.6, 12.8, 13., 13.8], (.95, .95))], .97, t=1); m = T.firca(SAPC, titre=.06).astype(f32)/255; yv = np.clip(P.Y/4.6, -1, 1); T.sur(m, (R(.10, .24, .43)*(1.12-.42*(yv+.25)**2)[..., None])*(1+.16*np.sin(P.X*.55+2*np.sin(P.X*.13)+P.Y*1.6)[..., None]*.5)); P.ic([([(x, -2.6), (x+9, -1.6), (x+20, -2.4)], [.2, .8, .2], (.1, .1)) for x in range(4, 100, 17)], .75, R(.05, .09, .16), 3)
    U = np.linspace(-1, 1, 41); om = lambda k_: [(118-9*abs(u)**1.9+k_*((1-abs(u)**1.4)*9.4 if u < 0 else 9.4-4.2*u+5.4*max(0, u-.55)), 61*u if u < 0 else 50*u) for u in U]; DE = om(1.)+om(-1.)[::-1]; P.ic([(DE+DE[:1], 4.6, (1, 1))], .97, t=5); m = T.maske(DE, duz=True); dt = cv2.distanceTransform((m > .5).astype(np.uint8), cv2.DIST_L2, 5)/8; ust = np.clip((P.X-(118-9*np.abs(np.clip(P.Y/61, -1, 1))**1.9))/9.4, -1, 1); q = np.clip(.62+.42*ust+.05*gurultu(P.h, P.w, 30, 7), 0, 1); C = np.stack([np.interp(q, (0, .45, .8, 1), c) for c in ((.12, .34, .55, .82), (.26, .58, .80, .96), (.40, .78, .96, 1.))], 2).astype(f32); T.sur(m, C); P.ic([([(118-9*abs(y/61)**1.9-3, y), (118-9*abs(y/61)**1.9+1.5, y+1.2)], [.9, .3], (.2, .1)) for y in np.arange(-44, 45, 4.4) if abs(y) > 8], .7, R(.06, .13, .24), 9)
    P.ic([([(111, -7.5), (111, 7.5)], 2., (.5, .5)), ([(125, -7.5), (125, 7.5)], 2., (.5, .5))], .9, t=11); C, _ = P.dokusu(5, .5); A = P.genis(np.maximum(T.firca(SAPC, titre=.06).astype(f32)/255, m), 1.9); yaz_parca('sI_kz_kazma', T, (0, 0), dict(kaynak='çizim'), C=C, A=A)
# ---------------------------------------------------------------- yakın plan: tuğlayı söken iki el ("gediği")
def yakin_el(t, A_):
    """tYIL+.14 .. tKEN-.05: iki el üstünde altın çentik olan tuğlaya asılır, tGED+.05'te söker (sesi oradaki tuğla sesi), delikten gün ışığı vurur. Bu aralığın dışında None. Döner: kare (float BGR)"""
    a, b = A_['tYIL']+.14, A_['tKEN']-.05
    if not a <= t < b: return None
    w = t-(A_['tGED']+.05); g = float(sg(w, -.42, 0)); z = 8.*(1.+.035*kis((t-a)/(b-a))); sx, sy = O.sars(t, [(A_['tGED']+.05, 10.)]); kam = (120+sx/8, 67.5+sy/8, z); K = kara(); F, E = K; X, Y = (xx/S-960)/z+kam[0], (yy/S-540)/z+kam[1]
    ac = float(sg(w, .0, .10)); r2 = ((X-120)/62)**2+((Y-46)/40)**2
    if w > -.02: pr = math.exp(-max(0., w-.08)/.13); F[:] = levha('levha_z').ciz((1800., 2566., 2.6*kam[2]/8.))[0]*np.array((1.7, 1.9, 1.75), f32)+(np.array((.80, .94, 1.), f32)*(.10+.95*pr)*np.clip(1.25-.55*r2, .15, 1.2)[..., None])      # önce parlama, sonra dışarıdaki çayır
    else: F[:] = np.array((.86, .95, 1.), f32)
    koy(K, 'sI_kz_yduvar', 0, 0, kam); is_ = .55*g*(w < 0)+1.*ac; hal = np.exp(-np.clip(np.maximum((np.abs(X-120)-52)/26, (np.abs(Y-58)-23)/22), 0, None)**1.3); F += (hal*(.10*g+.42*ac))[..., None]*np.array((.62, .84, 1.), f32)
    ti = (.45*g*math.sin(t*83), .35*g*math.sin(t*71+1)) if w < 0 else (0., 0.); c = float(cik(kis(w/.16))) if w > 0 else 0.; du = max(0., w-.13); dx, dy = ti[0]+3*c+60*du*du, ti[1]+1.6*g*(w < 0)+(9*c+36*du+330*du*du if w > 0 else 0.); sc = 1+.012*g+.10*c+.35*du; rt = .010*math.sin(t*37)*g*(w < 0)+.030*c+.35*du; G = dict(sc=sc, rot=rt)
    if w < .02:                                        # derzden sızan ışık
        for P, k in (([(68.5, 34), (68, 58), (68.6, 82)], .9), ([(171.6, 34), (172, 58), (171.4, 82)], .9), ([(69, 82.4), (120, 82.8), (171, 82.3)], .8)): e = (egri(np.array(P)+(0, 1.2*g), 30)-(kam[0], kam[1]))*z*S+(W/2, H/2); cizgi(F, e, (1.+7.*g)*k*S, (.80, .94, 1.), min(1., .15+g), uc=(.3, .3))
    koy(K, 'sI_kz_yel', 120+dx, 58+dy, kam, golge=.45, gx=6, gy=10, gb=9, **G); koy(K, 'sI_kz_ytugla', 120+dx, 58+dy, kam, golge=.30+.45*c, gx=6, gy=14, gb=12+16*c, **G); koy(K, 'sI_kz_yel_bas', 120+dx, 58+dy, kam, golge=.35, gx=3, gy=7, gb=6, **G)      # parmaklar derzde, başparmaklar tuğlanın yüzünde
    r = np.random.default_rng(6)
    for i in range(34):                                # dökülen harç
        t0 = -.40+.42*r.random() if i < 16 else .01+.05*r.random(); v = w-t0; x0, y0 = 70+100*r.random(), (82. if r.random() < .6 else 36.); vx, vy = (r.random()-.5)*46, -10-50*r.random()*(i >= 16); q = .8+2.4*r.random()**2
        if 0 < v < .7: x, y = x0+vx*v, y0+vy*v+230*v*v; e = np.array(((x-kam[0])*z*S+W/2, (y-kam[1])*z*S+H/2)); u_ = np.array((math.cos(9*v+i), math.sin(9*v+i)))*q*z*S*.5; cizgi(F, np.array([e-u_, e, e+u_]), q*z*S*.9, (.46, .60, .74), 1., uc=(.5, .5))
    isikla(K, t, -.1, -.4, guc=.8, altin=.9, cam=.3); return parla(F, .86, 20, .45)
def kz_yakin():
    """sI_kz_yduvar (deliği saydam duvar), sI_kz_ytugla, sI_kz_yel (iki el, zeytin yen), sI_kz_yel_bas (yalnız başparmaklar, tuğlanın önüne). 240 x 135 birim = 1920 x 1080"""
    from portre_el import Bos
    from portre_boya import R, bula, yum, puruz, gurultu, mine_dokusu, egri_ac
    from el_ciz import El, boya_el, boya_halka, RAMPA
    r = np.random.default_rng(3)
    def tugla(P, x, y, w, h, tn, t): T = P.T; q = [(x+.6, y+.5), (x+w*.5, y+r.uniform(-.2, .5)), (x+w-.6, y+.6), (x+w-.3, y+h*.5), (x+w-.8, y+h-.6), (x+w*.5, y+h-r.uniform(0, .5)), (x+.7, y+h-.5), (x+.3, y+h*.5)]; m = yum(bula(T.maske(q, duz=True), 9), .42, .58); yv = (P.Y-y)/h; C = R(.105, .070, .185)*tn*(1.35-.75*yv+.10*gurultu(P.h, P.w, 60, t)+.08*gurultu(P.h, P.w, 14, t+1))[..., None]; T.sur(m, np.clip(C, 0, 1)); P.altin_cizgi([([(x+3, y+1.6), (x+w*.4, y+1.3), (x+w-4, y+1.7)], [.3, .75, .3], (.2, .2)), ([(x+w-1.7, y+3), (x+w-1.4, y+h-4)], [.6, .4], (.2, .2))], t, .9); n = int(w/4.6); P.altin_cizgi([([(x+4+i*4.6+r.uniform(-.4, .4), y+h-r.uniform(9, 15)), (x+5+i*4.6, y+h-2.4)], [.25, .8], (.1, .4)) for i in range(n) if r.random() < .62], t+3, .72); P.ic([([(x+5+i*4.6, y+h-r.uniform(12, 20)), (x+6.4+i*4.6, y+h-2.)], [.2, .9], (.1, .4)) for i in range(n)], .55, R(.04, .03, .06), t+5); return m
    P = Bos(-14, -10, 254, 146); T = P.T; P.taban((.035, .028, .040)); T.C *= (1+.2*gurultu(P.h, P.w, 12, 1))[..., None]
    for i, y in enumerate((-64., -15., 34.5, 84., 133.5)):
        off = 68. if i % 2 == 0 else 14.
        for j in range(-2, 4): x = off+j*107.; (tugla(P, x, y, 104, 46.5, r.uniform(.72, 1.15), 11+i*7+j) if not (i == 2 and abs(x-68) < 1) else None)
    CE = lambda x, y0, y1, t: [([(x+r.uniform(-1, 1), y0), (x+r.uniform(-1, 1), (y0+y1)/2), (x+r.uniform(-1, 1), y1)], [2.4, 5.2, 1.8], (.3, .1))]
    for x in (18, 52, 188, 222): q = CE(x, 14, 102, 0); P.ic([(np.asarray(q[0][0])+(1.4, 1.2), [4.4, 7.6, 3.6], (.3, .1))], .85, t=71); P.altin_cizgi(q, 73, 1.12)
    del_ = T.maske([(67.4, 34), (120, 33.4), (172.6, 34), (173, 58), (172.4, 82), (120, 82.6), (67.4, 82), (67, 58)], duz=True); de = bula(del_, 1.2); ke = np.clip(bula(del_, 9)*2.2, 0, 1)*(1-de); T.C *= (1+.55*ke)[..., None]; C, _ = P.dokusu(5, .6); cv2.imwrite(f'{KLASOR}/sI_kz_yduvar.png', (np.clip(np.dstack([C, 1-de]), 0, 1)*255+.5).astype(np.uint8)); json.dump(dict(olcek=8., x0=-14., y0=-10., mil=[0., 0.]), open(f'{KLASOR}/sI_kz_yduvar.json', 'w'))
    P = Bos(60, 26, 180, 90); T = P.T; P.taban((.035, .028, .040)); m = tugla(P, 68, 34.5, 104, 46.5, 1.42, 91); q = CE(120, 33, 82, 0); P.ic([(np.asarray(q[0][0])+(1.4, 1.2), [6.4, 8.2, 6.], (.9, .9))], .85, t=71); P.altin_cizgi([(q[0][0], [4.6, 5.6, 4.4], (.9, .9))], 73, 1.15); C, _ = P.dokusu(5, .6); cv2.imwrite(f'{KLASOR}/sI_kz_ytugla.png', (np.clip(np.dstack([C, P.genis(m, 1.2)]), 0, 1)*255+.5).astype(np.uint8)); json.dump(dict(olcek=8., x0=60., y0=26., mil=[120., 58.]), open(f'{KLASOR}/sI_kz_ytugla.json', 'w'))
    ZY = (np.array([0, .30, .62, 1.]), ((.16, .115, .07, .03), (.42, .31, .19, .075), (.36, .26, .155, .06))); YEN = [([(3.0, 1.42), (3.3, 1.50), (3.7, 1.52), (8., 1.72), (14., 2.0), (22., 2.4)], .08, .5)]
    def yen_d(P, g, cember, mk, C_): P.ic([(X, 5.0, (.5, .5)) for X, _ in g.parcala(cember(3.5), .25, 5)], .95, t=61); P.altin_cizgi([(X, 3.0, (.5, .5)) for X, _ in g.parcala(cember(3.5), .25, 5)], 63, 1.05); P.ic([(X, [.2, 1.5, .3], (.1, .1)) for a, f0, f1 in ((6.2, -80, 10), (8.4, -20, 70), (10.8, -70, 30), (13.5, 0, 90)) for X, _ in g.parcala(cember(a, f0, f1, 40), .3, 5)], .85, R(.05, .07, .05), 65)
    KV = dict(par=[(-6, 26, 34, 18), (-1, 28, 38, 20), (4, 30, 40, 20), (9, 34, 42, 22)], bas=((-.60, .70, -.38), (-.42, .88, -.20), (-.20, .96, -.10)), tirnak=(-.75, -.1, .62), bilek=(-6, 16))      # tuğlayı iki yanından kavrar: parmaklar derzin içinde, başparmaklar yüzünde
    P = Bos(-40, 10, 280, 200); T = P.T; P.taban((.05, .04, .05)); A = np.zeros((P.h, P.w), f32); BM = A.copy()
    for sol, x, y, al, do_ in ((True, 30., 80., 232., 35.), (False, 210., 78., -230., -33.)):
        E = El(KV, 'erkek', not sol, kol=22., ekler=YEN); g = E.bak(T, (x, y), olcek=4.9, al=al, eg=8., don=do_, isik=(-.30, -.50, .95)); boya_el(P, g, RAMPA, tarama=.52, sik=1.35, tar_esik=.36, kontur=2.4, ic_kontur=1.2, t=401 if sol else 431, atma=.25, amb=.36, dif=.80, kenar=.42); boya_halka(P, g, 0, ZY, yen_d, tarama=.4, sik=1.8, t=451, amb=.30, dif=.9, parlak=.0, kontur=2.6, esik=.45, ao=.4); A = np.maximum(A, P.genis(yum(g.tuvale(T, g.m.astype(f32)), .35, .65), 1.6)); b_ = P.genis(yum(g.tuvale(T, (g.kim == 5).astype(f32)), .35, .65), 1.5); BM = np.maximum(BM, b_*(yum(P.X, 62, 70) if sol else yum(178-P.X, 0, 8)))
    C, _ = P.dokusu(7, .66)
    for ad, a_ in (('sI_kz_yel', A), ('sI_kz_yel_bas', BM*A)): cv2.imwrite(f'{KLASOR}/{ad}.png', (np.clip(np.dstack([C, a_]), 0, 1)*255+.5).astype(np.uint8)); json.dump(dict(olcek=8., x0=-40., y0=10., mil=[120., 58.], kaynak='çizim (el_model)'), open(f'{KLASOR}/{ad}.json', 'w'))
    print('yakin plan parcalari')
# ---------------------------------------------------------------- üretim
def kur(adlar):
    import kass_kes as KS, kass_cizim as KC
    from motor import egri as eg
    def yap_duvar(C):
        r = C.r; C.bolge('duvar', 'tugla', [(-24, -20), (664, -20), (664, YER_+8), (-24, YER_+8)])
        for i, (x, y, w) in enumerate(tuglalar()):
            if r.random() < .34: C.bolge(f't{i}', 'tugla', [(x, y), (x+w, y), (x+w, y+BO), (x, y+BO)], ton=[float(v) for v in r.uniform(.66, 1.24)*np.array((1, 1, 1))+r.uniform(-.06, .06, 3)])
        for x, y, w in tuglalar():
            C.firca([(x, y+r.uniform(-.5, .5)), (x+w/2, y+r.uniform(-.7, .7)), (x+w, y+r.uniform(-.5, .5))], 1.35*r.uniform(.8, 1.25), (.9, .9), n=22); C.firca([(x+r.uniform(-.5, .5), y+.4), (x+r.uniform(-.8, .8), y+BO/2), (x+r.uniform(-.5, .5), y+BO-.4)], 1.2*r.uniform(.8, 1.25), (.9, .9), n=14)
            if r.random() < .34: [C.firca([(x+w*u, y+BO*.60), (x+w*u+1.6, y+BO*.92)], .7, (.4, .3), n=8) for u in np.linspace(.14, .88, 7)]
            if r.random() < .10: a = x+w*r.uniform(.2, .7); C.firca([(a, y+1), (a+r.uniform(-3, 3), y+BO*.5), (a+r.uniform(-5, 5), y+BO-1)], [.9, .6, .3], (.8, .1), n=16)
        for i, P in enumerate(taslar()): C.dolu(f'k{i}', 'altin', P, 1.5, ton=[.80, .82, .84]); c = P.mean(0); [C.firca([c+(-6+3*j, 4), c+(-4.6+3*j, 7.4)], .6, (.4, .3), n=8) for j in range(4)]
        C.sil(ACIK); cv2.fillPoly(C.E, [np.round(C.T(ACIK)*2*16).astype(np.int32)], 0, cv2.LINE_8, 4); C.firca(ACIK[1:-1], 1.6, (1, 1), n=200); C.firca([(CX-RI, KY0), (CX-RI, YER_+8)], 1.6, (1, 1)); C.firca([(CX+RI, KY0), (CX+RI, YER_+8)], 1.6, (1, 1))
    KS.KESIK['sI_duvar'] = dict(fig=[], mil=(0, 0), ek=yap_duvar, kutu=(-24, -20, 664, 332), olcek=4, delik=400, kontur=.1)
    def yap_yer(C):
        r = C.r; P = np.vstack([[(x, YER_-3+2.2*math.sin(x*.045)+1.3*math.sin(x*.13+1)) for x in np.linspace(-24, 664, 80)], [(664, 440), (-24, 440)]]); C.bolge('yer', 'yesil', P); C.firca(P[:80], 1.4, (1, 1), n=300)
        for i in range(40): x, y = r.uniform(-20, 640), YER_+r.uniform(6, 90); L = r.uniform(18, 60); C.firca([(x, y), (x+L*.5, y-1.6), (x+L, y+.6)], [.4, 1.2, .4], (.1, .1), n=40)
        for i in range(8): x, y = r.uniform(0, 640), YER_+r.uniform(10, 60); [C.firca([(x+j*2, y), (x+j*2.6-2, y-6-abs(2-j)*-1.2)], .8, (.7, .1), n=10) for j in range(5)]
    KS.KESIK['sI_yer'] = dict(fig=[], mil=(0, 0), ek=yap_yer, kutu=(-24, 306, 664, 440), olcek=4, delik=4000, kontur=.1)
    def parmak(C):      # tuğlanın kenarından içeri kıvrılan dört parmak: kenar x=0, uçlar solda
        for i, (y, l) in enumerate(((10.6, 13.), (3.8, 16.4), (-3.2, 17.4), (-10.0, 15.6))): B = KC.boru([(8, y*.86), (0, y), (-l*.6, y*1.02), (-l, y*1.0+1.4)], [6.6, 6.8, 6.4, 5.0], 40, .3); C.dolu(f'p{i}', 'ten', B, 1.1); C.firca([(-l*.42, y-2.4), (-l*.46, y), (-l*.42, y+2.2)], .6, (.3, .3), n=12); C.firca([(-l-1.8, y-1.0), (-l+1.6, y-1.5), (-l+2.2, y+1.4), (-l-.6, y+2.8)], .55, (.4, .4), n=16)
    KS.KESIK['sI_parmak'] = dict(fig=[], mil=(0, 0), ek=parmak, kutu=(-30, -26, 24, 26), olcek=10, delik=60, ada=60, kontur=1.05)
    def uzanan(no, sinif):      # duvarın dışından uzanan kol ve el sırtı (açıklığın içinde görünür): el (0,0), kol sağa aşağı
        def f(C):
            C.dolu('el', 'ten', eg(np.array([(-3, -14), (10, -14.6), (20, -9), (23, 0), (20, 8.6), (10, 13.4), (-3, 13), (-3, -14)], float), 60), 1.2); [C.firca([(-1, v), (6, v*.94), (11, v*.8)], [.9, .7, .3], (.8, .1), n=16) for v in (-6.8, .2, 6.8)]
            C.kol('kol', sinif, (118, 58), (70, 16+no*5), (24, 0), (36, 30, 17)); 
        return f
    for i, s_ in enumerate(('kahve', 'bordo', 'lacivert')): KS.KESIK[f'sI_uzanan_{i+1}'] = dict(fig=[], mil=(0, 0), ek=uzanan(i, s_), kutu=(-20, -40, 150, 100), olcek=6, delik=200)
    for a in adlar or ('sI_duvar', 'sI_yer', 'sI_parmak', 'sI_uzanan_1', 'sI_uzanan_2', 'sI_uzanan_3'): KS.yap(a)
if __name__ == '__main__':
    if sys.argv[1] == 'kur': kur(sys.argv[2:])
    if sys.argv[1] == 'kazma': kz_kazma()
    if sys.argv[1] == 'yakin': kz_yakin()
