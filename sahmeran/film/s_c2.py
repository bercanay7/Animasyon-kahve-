"""C'nin üçüncü turu: kesme yok; her resim öbürüne dönüşür. Akan yılanlar, yılanlardan çizilen yüz, eller çarkı, sakalın yılları, bileğe dolanan örgü."""
from s_c import *
CM = dict(r=R('2E7F8C'), desen=(R('F4EBD6'), 54, 'dal'))
def _seller():
    g = np.random.default_rng(23); L = []
    for j in range(35):
        psi = (j-17)*60+g.uniform(-9, 9); yon = 1 if j % 2 else -1; v = g.uniform(150, 260); w = float(g.choice([30, 38, 46, 54], p=[.25, .35, .25, .15]))
        for k in range(2): L.append((psi, yon, v, w, k*1000+g.uniform(-160, 160), float(g.uniform(420, 640)), int(g.integers(0, 6)), float(g.uniform(0, 6.28))))
    return L
SELLER = _seller()
def sel_yolu(q, t, cx, cy, Ra):
    """silindirin çevresinden akan suyun çizgisi: yılan ortadakine değmeden dolanır"""
    psi, yon, v, w, f, boy, _, faz = q; s = np.arange(15)/14*boy; y = ((f+v*t+s) % 100000 if False else (f+v*t) % 2000-560+s)*1.; Y = y-540 if yon > 0 else 540-y; x = np.full_like(Y, abs(psi)+Ra)
    for _ in range(9): D = x*x+Y*Y; fx = x-Ra*Ra*x/D-abs(psi); x = np.maximum(x-fx/(1-Ra*Ra*(Y*Y-x*x)/D**2+1e-3), 2.)
    return np.stack([cx+(1 if psi >= 0 else -1)*x+9*np.sin(s*.021-t*5+faz), cy+Y], 1)
@bellek
def yuz_cizgi():
    """yüzün en uzun çizgileri, (0, 0) çevresinde: yılanların gideceği yerler"""
    k = Kayit(); 
    with k.yer(960, 540): yuz(k, 0, 0, 1., 0.)
    L = sorted(k.L, key=lambda q: -q[2]); O = []
    for P, w, l in L[:46]:
        n = max(1, round(l/430)); I = np.linspace(0, len(P)-1, n+1).astype(int)
        for a, b in zip(I, I[1:]):
            if b-a >= 3: O.append((P[a:b+1]-np.array([960, 540]), w))
    return O[:len(SELLER)]
@bellek
def eslesme():
    """yılan -> çizgi: soldaki sola, sağdaki sağa"""
    H_ = yuz_cizgi(); a = sorted(range(len(H_)), key=lambda i: H_[i][0][:, 0].mean()); b = sorted(range(len(SELLER)), key=lambda i: SELLER[i][0]); n = len(a); s = [b[round(i*(len(b)-1)/(n-1))] for i in range(n)]; return dict(zip(s, a))
def yeniden(P, n=15): d = np.concatenate([[0], np.cumsum(np.linalg.norm(np.diff(P, axis=0), axis=1))]); u = np.linspace(0, d[-1], n); return np.stack([np.interp(u, d, P[:, i]) for i in (0, 1)], 1)
def C2(t):
    """yılanlar ona değmeden akar; kalabalık açılır; açılan yılanlar onun yüzünü çizer"""
    a0 = Z['C02'][0]-.55; ay0 = Z['C03'][0]-.15; g0 = sz('C03', 'ayrıldı')-.05; g1 = sz('C03', 'geldi', uc=1)+.05; son = sz('C03', 'Yüzü')-.3
    uz = yum_(t, sz('C02', 'Hiçbiri')+.1, sz('C02', 'dokunmadı')+.35)*(1-yum_(t, ay0, ay0+.4)); ay = yum_(t, ay0, ay0+1.25); Ra = 215+70*uz+410*ay; z = kar(1.16, 1., yum_(t, a0, a0+2.2)); a, b, s = Cam(), Cam(), Cam(); H = eslesme(); C_ = yuz_cizgi()
    sy, ys = kar(500, 521, yum_(t, g1-.2, son)), kar(1.02, 1.568, yum_(t, g1-.25, son+.02)); cx, cy = 960, kar(540, 500, ay)
    with kam(a, 960, 540, z, .5): a.koy(c_uzak(), -390, -100)
    with kam(b, 960, 540, z):
        if t < g1+.1: b.allik(cx, cy, Ra*1.25, '0E6A62', 120)
        for i, q in enumerate(SELLER):
            P = sel_yolu(q, t, cx, cy, Ra); r, r2 = RK[q[6]]
            if i not in H: v = yum_(t, g0+.2, g1); v < 1 and yilancik(b, [tuple(p) for p in P+np.array([(1 if q[0] >= 0 else -1)*900*v, 0])], q[3], r, r2, dil=1. if (t*1.4+q[7]) % 1 < .16 else 0.); continue
            f = (i*37 % len(SELLER))/len(SELLER)*.34; v = yum_(t, g0+f, g0+f+.78)
            if v <= 0: yilancik(b, [tuple(p) for p in P], q[3], r, r2, dil=1. if (t*1.4+q[7]) % 1 < .16 else 0.); continue
            T, w = C_[H[i]]; T = yeniden(T); T = T if np.linalg.norm(T[0]*ys+[960, sy]-P[0])+np.linalg.norm(T[-1]*ys+[960, sy]-P[-1]) < np.linalg.norm(T[-1]*ys+[960, sy]-P[0])+np.linalg.norm(T[0]*ys+[960, sy]-P[-1]) else T[::-1]
            Q = P*(1-v)+(T*ys+np.array([960, sy]))*v; k = math.sin(v*math.pi)*90; Q = Q+np.stack([k*np.sin(np.arange(15)*.7+q[7]), k*.5*np.cos(np.arange(15)*.6+q[7])], 1)*(1-v); W_i = kar(q[3], 9*ys, v**.8)
            if v < .62: yilancik(b, [tuple(p) for p in Q], W_i, r, r2, bas=1.)
            else: k = hat(v, .62, .9); q_ = boru([tuple(p) for p in Q], [W_i*.6, W_i, W_i, W_i*.7]); b.dol(q_, r) if k < .5 else b.yal(q_)
        ys2 = kar(.70, .30, ay); yy = kar(815, 1120, ay)+260*yum_(t, g1, son)
        if yy < 1300:
            fl = math.cos(math.pi*yum_(t, ay0+.15, ay0+.6)); x_ = 960
            for c in b.T: c.save(); c.translate(x_, yy); c.scale(ys2*max(.06, abs(fl)), ys2)
            if fl > 0: oturan(b, 0, 0, 1., don=.55*math.sin(t*2.1), kafa_=dict(kas=.9-.3*uz, bak=(math.sin(t*2.1), -.1), kirp=1. if 0 < t-a0-1.1 < .12 else 0., agiz=.15), kollar=[dict(P=[(-92, -310), (kar(-160, -230, uz), kar(-200, -205, uz)), (kar(-60, -330, uz), kar(-110, -190, uz))], el_poz='uzan' if uz > .3 else 'tut'), dict(P=[(92, -310), (kar(160, 240, uz), kar(-200, -330, uz)), (kar(60, 300, uz), kar(-110, -440, uz))], el_poz='uzan' if uz > .3 else 'tut', ayna=-1)])
            else: arkadan(b, 0, 0, 1.15, t)
            for c in b.T: c.restore()
    L = ust(b.diz(), bulan(a.diz(), 2.2), .5, 10, 16, 18)
    bo = hat(t, g1-.32, son-.05)
    if t > g0+.75:                                                     # çizgi tamamlanır, sonra boya yüzün içinden dışına yürür
        k = Cizgi(); yuz(k, 960, sy, ys, t); ci = hat(t, g0+.8, g1-.1); K_ = k.diz(); L = ust((K_[0]*0, K_[1]*ci), L) if ci < 1 else ust((K_[0]*0, K_[1]), L)
        if bo > 0: s = Cam(); yuz(s, 960, sy, ys, t, bak=(0, .1), sal=.3*math.sin(t*1.4), kirp=.9*(1-yum_(t, son-.42, son-.1))); S_ = s.diz(); m = yayil(ss(bo), 960, sy+20, 900, 90, 30, 8)[..., None]; L = ust((S_[0]*m, S_[1]*m), L, .3)
    return dict(L=L, isik=(.4*math.sin(t*.9), -.25), parlak=1.1+.6*hat(t, g0, g1), arka=.10)
def tel(c, P, w, r):
    """ince, düz çizgi (saç teli): hızlı"""
    q = cok(P, False); o = dict(AntiAlias=True, Style=skia.Paint.kStroke_Style, StrokeWidth=w, StrokeCap=skia.Paint.kRound_Cap, StrokeJoin=skia.Paint.kRound_Join); c.B.drawPath(q, skia.Paint(Color=r, **o)); c.Y.drawPath(q, skia.Paint(BlendMode=skia.BlendMode.kDstOut, **o))
def halka_sahne(t, hu=1., cicek_u=None, solar=0., z=1., cx=960, cy=540, sal=0., kay=0., sakal=0., don=.5, kafa_=None, kollar=(), yz=None, egik=0., ara_=None, on_=None):
    """halkanın içinde ikisi; hu: gövdenin çemberi tamamlaması; ara_: halka ile insanların arasına çizilen (sakal)"""
    a, b = Cam(), Cam(); x, y, r = 960, 560, 400; a0, a1 = 1.18*math.pi, (1.18+1.54*max(.04, hu))*math.pi; der = math.degrees(a1)-270
    with kam(a, cx, cy, z, .5): a.koy(c_uzak(), -390, -100)
    with kam(b, cx, cy, z), b.yer(960, 560-900, 1., sal), b.yer(-960, -560+900):
        if hu > .02:
            with b.icinde(daire(x, y, r*min(1., .2+hu))): b.dol(daire(x, y, r), R('0A2E3C')); [b.cz(daire(x, y, q), 4, R('1F5A66', 150)) for q in (120, 200, 280, 350)]; b.dol(cok([(500, 850), (1420, 850), (1420, 1000), (500, 1000)]), R('0C4A3A')); b.cz(cok([(500, 850), (1420, 850)], False), 6, uc=1, ucb=1); [cicek(b, 600+i*76, 872+(i % 3)*18, 17, (AK, PEMBE, NARC)[i % 3], n=5) for i in range(11)]
        for i in range(12):
            an = -math.pi/2+i*math.pi/6; v = min(1., max(0., (der-i*30)/26)) if cicek_u is None else min(1., max(0., cicek_u*12-i)); v2 = min(1., max(0., solar*12-i)); X, Y_ = x+(r+118)*math.cos(an), y+(r+118)*math.sin(an)*.96
            if v > 0: cicek(b, X, Y_+v2*30, 50*esnek(v)*(1-.45*v2), (AK, PEMBE, NARC, KIRMIZI)[i % 4] if v2 < .5 else R('7A5A3A'), n=6, rot=an+.1*math.sin(t+i))
        o = halka(b, x, y, r, t, kay, acik=(a0, a1)); E = o.P[-1]; T_ = o.T[-1]; yilanbasi(b, E[0], E[1], .92, math.atan2(T_[1], T_[0]), 1, tac=True, dil=1. if (t*.9) % 1 < .4 else 0.)
        if ara_: ara_(b)
        oturan(b, 1100, 880, .78, -1, sakal, kafa_, don, kollar, egik=egik); on_ and on_(b); yuz(b, 700, 450, .80, t, **{'bak': (.9, .45), 'sal': .2*math.sin(t*1.3), **(yz or {})})
    return ust(b.diz(), bulan(a.diz(), 2.2), .5, 10, 16, 20)
KB = lambda e0='tut', e1='tut', P0=None, P1=None, **q: [dict(P=P0 or [(-92, -310), (-160, -200), (-60, -110)], el_poz=e0), dict(P=P1 or [(92, -310), (160, -200), (60, -100)], el_poz=e1, **q)]
def C4(t):
    """gövdesi çevresini dolanır, geçtiği yerde çiçek açar; sonra halka beşik gibi sallanır"""
    a0 = Z['C04'][0]-.5; hu = ss(hat(t, a0+.25, sz('C04', 'dedi', uc=1)+.75)); u = yum_(t, a0, a0+4); s0 = sz('C04', 'Benim')-.1; sa = .075*math.sin((t-s0)*2.5)*yum_(t, s0, s0+.8); w = 1.18*math.pi+1.54*math.pi*hu; bx, by = math.cos(w), math.sin(w)
    L = halka_sahne(t, hu, z=kar(1.78, 1.36, u), cx=kar(890, 950, u), cy=kar(560, 560, u), sal=sa, kay=t*26, don=.5-.9*max(0, -bx)*0, kafa_=dict(kas=.9*(1-u)+.2, bak=(-bx*.9, by*.9) if hu < .98 else (.8, -.5), gul=1.3*yum_(t, s0+.4, s0+1.1), kirp=1. if 0 < t-a0-2.9 < .13 else 0.), kollar=KB(), yz=dict(agiz=.8*soyler(t, 'C04')*(not sz('C04', 'dedi') <= t < sz('C04', 'dedi', uc=1)), kirp=.12))
    return dict(L=L, isik=(.2*math.sin(t*.8)+sa*4, -.25), parlak=1.15, arka=.08)
YENLER = [(NARC, None), (KIRMIZI, (SARI, 70, 'cicek')), (MAVI, (R('7FA9D0'), 46, 'cizgi')), (YESIL, (SARI, 60, 'dal')), (R('E9AE2B'), (NARC, 56, 'baklava')), (AK, (KIRMIZI, 60, 'dal')), (MOR, (R('9A5A92'), 66, 'baklava')), (LAC, (AK, 60, 'cicek')), (R('8E3A1A'), None), (PEMBE, (KIRMIZI, 60, 'cicek')), (ZUMRUT, (AK, 54, 'cizgi'))]
def C5(t):
    """bir insan: dört yandan eller; çark gibi döner; bilmiyorum: hepsi çekilir, biri kalır"""
    a0 = Z['C05'][0]-.45; g = sz('C05', 'bir')-.25; b0 = sz('C05', 'Kim')-.05; b1 = sz('C05', 'bilmiyorum'); son = Z['C06'][0]-.6; a, b, c = Cam(), Cam(), Cam(); u = hat(t, a0, son); fi = .10*(t-g)+.55*yum_(t, sz('C05', 'öldürecek')-.2, b0+.3)
    with kam(a, 1100, 560, 1.7, .5): a.koy(c_uzak(), -390, -100)
    N = 17
    for i in list(range(1, N))+[0]:
        an = math.pi*.30+i*2*math.pi/N+fi*(1 if i else .10); k = (i*7 % N)/N; gl = esnek(hat(t, g+k*.95, g+k*.95+.42), 1.3); gd = yum_(t, b1-.05+k*.5, b1+.35+k*.5) if i else 0.; v = gl-gd
        if v <= 0: continue
        d = np.array([math.cos(an), math.sin(an)]); rr = 1/math.hypot(d[0]/(455 if i else 400), d[1]/(400 if i else 330))-(0 if i else 50*yum_(t, b1, b1+1.)); tr = 7*math.sin(t*5+i*2)*yum_(t, b0-.1, b0+.2)*(1-gd); Q = np.array([960, 560])+d*(rr+980*(1-v)+tr); O = np.array([960, 560])+d*(rr+1500+980*(1-v)); r, ds = YENLER[(i-1) % len(YENLER)] if i else (R('2E7F8C'), (R('F4EBD6'), 90, 'dal')); s = 1.02+.16*((i*5) % 3-1) if i else 1.34; ct = c if i == 0 else b
        kol2(ct, tuple(O), tuple(Q), s, math.atan2(-d[0], d[1])+.12*math.sin(i*3.), 'uzan' if i % 3 else 'acik', 1 if i % 2 else -1, (190*s, 160*s, 96*s), r, ds, ALTIN if i % 3 else GUMUS, (TEN, R('D9A777'), R('C98F63'), R('F3D3B4'))[i % 4] if i else TEN, avuc=bool(i % 2) if i else True, cizgi=yum_(t, b1+.7, son-.1) if i == 0 else 1.)
    kr = 1-.72*yum_(t, b1+.1, b1+1.0); k = 1-.55*yum_(t, b1+.3, b1+1.3); y = Cam(); w = .55*t+fi*6; yuz(y, 960, 590, 1.16+.05*u, t, bak=(kar(.1, .95*math.cos(w*2.2), yum_(t, g+.4, g+1.)), kar(0., .8*math.sin(w*2.2), yum_(t, g+.4, g+1.)) if t < b1 else kar(.8*math.sin(w*2.2), .9, yum_(t, b1, b1+.3))), kirp=.16+.3*yum_(t, b1+.2, b1+1.2), agiz=.75*soyler(t, 'C05')*(not sz('C05', 'dedi') <= t < sz('C05', 'dedi', uc=1)), kas=.35, sal=.2*math.sin(t))
    L = ust(kis(y.diz(), k), ust(kis(b.diz(), kr), kis(bulan(a.diz(), 4.), k), .5, 10, 16, 18), .5, 10, 16, 20); L = ust(c.diz(), L, .55, 12, 18, 18)
    return dict(L=L, isik=(.35*math.sin(t*1.1), -.3), parlak=1.15, goz=(960+190*yum_(t, b1, b1+1.), 620+225*yum_(t, b1, b1+1.), kar(1500, 430, yum_(t, b1, b1+1.1)), kar(.75, .17, yum_(t, b1, b1+1.1))), vin=1.-.8*yum_(t, b1, b1+1.))
# ---- sakal: çeneden iner, halkayı dolanır, camı kaplar
def _sarmal_yol():
    P = [(1096, 640), (1095, 725), (1074, 796), (1036, 842)]; th = np.linspace(math.radians(84), math.radians(84+360*5.6), 900); r = 318+(th-th[0])/(2*math.pi)*150; Q = np.stack([960+r*np.cos(th), 560+r*np.sin(th)*.97], 1); P0 = ornekle(egri(P+[tuple(Q[0]), tuple(Q[8])], False, 1.), 120); P0 = P0[:int(np.linalg.norm(P0-Q[0], axis=1).argmin())]; P = yeniden(np.vstack([P0, Q[1:]]), 1700); d = np.gradient(P, axis=0); d /= np.linalg.norm(d, axis=1)[:, None]+1e-6; s = np.concatenate([[0], np.cumsum(np.linalg.norm(np.diff(P, axis=0), axis=1))]); return P, np.stack([-d[:, 1], d[:, 0]], 1), s
SAK = _sarmal_yol()
from s_ab import sarmal
def uzun_sakal(b, L_, t, on=False):
    """L_: uzunluk (piksel)"""
    P, N, s = SAK; i1 = int(np.searchsorted(s, L_))
    if i1 < 4: return
    if on: i1 = min(i1, int(np.searchsorted(s, 640)))
    P, N, s = P[:i1], N[:i1], s[:i1]; kal = np.interp(s, (0, 260, 900, 6000), (46, 70, 104, 118))*np.clip((L_-s)/420, .04, 1)**.6*np.clip(.35+s/160, 0, 1); dal_ = 7*np.sin(s*.011-t*2.2)
    P = P+N*dal_[:, None]; K = N*kal[:, None]; b.dol(cok(np.vstack([P+K, (P-K)[::-1]])), R('100C18'))
    for j, v in enumerate((-.97, -.66, -.36, -.08, .2, .48, .76, .97)): tel(b, (P+K*v+N*(5*np.sin(s*.017+j*2-t*1.6))[:, None])[::2], 5. if abs(v) > .9 else 4.4, (R('2B57A8') if abs(v) > .9 else LAC, R('27408A'))[j % 2] if abs(v) < .9 else R('2F62B4'))
    for j in range(46):
        q = 700+j*430
        if on: break
        if q > s[-1]-60: break
        k = min(len(s)-1, int(np.searchsorted(s, q))); v = esnek(hat(L_, q+60, q+900)); X, Y_ = P[k]+N[k]*kal[k]*.25*math.sin(j*2.4)
        if j % 4 == 1: sarmal(b, X, Y_, 1.25*v, j, 0., t)
        elif j % 4 == 3: b.yaldizli(daire(X, Y_, 15*v), w=4)
        else: cicek(b, X, Y_, 40*v, (AK, PEMBE, NARC, KIRMIZI)[(j//2) % 4], n=5+(j % 3 == 0), rot=j+.2*math.sin(t+j))
def C6(t):
    """yıllar: sakal uzar, halkadan taşar, camı kaplar"""
    a0 = Z['C06'][0]-1.1; a1 = Z['C07'][0]-.35; g = sz('C06', 'Camsab')-.35; u = hat(t, g, a1+.1); kb = hat(t, a0+.3, g+.5); L_ = 24000*u**2.35 if u > 0 else 0.; zz = kar(kar(1.62, 1.12, yum_(t, a0, g+.8)), .92, yum_(t, g+.8, a1)); cx, cy = kar(1000, 960, yum_(t, a0, g+1.)), kar(590, 545, yum_(t, a0, g+1.)); uy = yum_(t, sz('C06', 'kaldığını'), sz('C06', 'kaldığını')+.4)*(1-yum_(t, sz('C06', 'Yıllar')-.3, sz('C06', 'Yıllar')))
    gl = .7*abs(math.sin(t*8.5))*yum_(t, a0+.9, a0+1.2)*(1-yum_(t, g-.2, g+.2)); pt = 26*math.sin(t*5); sa = min(.5, .05+.5*hat(t, g-.2, g+.7))*(t > g-.2)
    L = halka_sahne(t, 1., cicek_u=1., solar=max(0., hat(t, g+.6, a1-.5)*1.5-.3), z=zz, cx=cx, cy=cy, kay=t*26+1500*u*u, sakal=sa, don=.5, kafa_=dict(bak=(.7, -.3) if uy < .5 else (0, .6), agiz=gl, gul=1.4 if gl > 0 else .3, kirp=max(uy, 1. if 0 < t-a0-.6 < .12 else 0.), kas=.6+.4*yum_(t, a1-1.1, a1-.7)), kollar=KB(P1=[(92, -310), (180, -240), (170, -330-pt)] if gl > .02 else None, e1='uzan' if gl > .02 else 'tut'), yz=dict(agiz=.5*max(0, math.sin(t*8+2))*(gl > .02), kirp=.12+.5*uy, bak=(.9, .45)), ara_=(lambda b: uzun_sakal(b, L_, t)) if L_ > 0 else None, on_=(lambda b: uzun_sakal(b, L_, t, True)) if L_ > 0 else None)
    return dict(L=L, isik=(.5*math.sin(t*1.6), -.25+.1*math.cos(t*1.6)), parlak=1.2, arka=.04)
_IZ = {}
def _iz(S_, u):
    """çizimin u anındaki ucu"""
    if not _IZ: Q = [yolu(*s) for s in S_]; _IZ['m'] = [skia.PathMeasure(q, False) for q in Q]; _IZ['q'] = Q; _IZ['l'] = [max(18., m.getLength()) for m in _IZ['m']]
    L = _IZ['l']; k = u*(sum(L)+26*len(L)); on = None
    for m, l in zip(_IZ['m'], L):
        if k <= l: p = m.getPosTan(m.getLength()*max(0., k/l))[0]; return p.x(), p.y()
        k -= l; e = m.getPosTan(m.getLength())[0]; on = (e.x(), e.y())
        if k <= 26: return on
        k -= 26
    return on
def C7(t):
    """sakalın karanlığında ev özlemi: parmağıyla ev çizer; kapı açılır, biri el sallar; duman uzar"""
    a0 = Z['C07'][0]-.35; g0 = Z['C07'][0]+.1; c = Cam(); zemin(c, '0E0B18', '141430'); th = np.linspace(-.5, 3.7, 90)+.03*(t-a0)
    for k in range(34): r = 300+k*52; tel(c, np.stack([500+(r+12*np.sin(th*7+k*2.1-t*1.3))*np.cos(th*1.6-1.2), 520+(r+12*np.sin(th*7+k*2.1-t*1.3))*np.sin(th*1.6-1.2)], 1), 4.6, (LAC, R('27408A'), R('1A2B66'))[k % 3])
    EV = [([(1060, 760), (1060, 470), (1480, 470), (1480, 760), (1060, 760)], True), ([(1010, 480), (1270, 270), (1530, 480)], True), ([(1190, 760), (1190, 610), (1225, 566), (1270, 558), (1315, 566), (1350, 610), (1350, 760)], False), ([(1095, 560), (1155, 560), (1155, 630), (1095, 630), (1095, 560)], True), ([(1390, 560), (1450, 560), (1450, 630), (1390, 630), (1390, 560)], True), ([(1400, 370), (1400, 290), (1440, 290), (1440, 400)], True), ([(960, 764), (1150, 758), (1400, 768), (1640, 760)], False), ([(1620, 760), (1600, 600), (1650, 470), (1700, 600), (1680, 760)], False)]
    ev1 = sz('C07', 'evini')+.15; ac = yum_(t, ev1+.1, ev1+.7); son_g = Z['C07'][1]+.45
    if ac > 0:                                                         # kapı açılır: içerisi yaldız, eşikte bir kadın
        kp = egri([(1190, 760), (1190, 610), (1225, 566), (1270, 558), (1315, 566), (1350, 610), (1350, 760)], True, .6)
        with c.icinde(kp): c.dol(kutu(1190, 540, 1190+160*ac, 764), R('E9A93A')); c.allik(1270, 660, 130, 'FFF0B8', 200)
        [c.dol(kutu(x0, 560, x0+60, 630), R('E9A93A', int(255*ac))) for x0 in (1095, 1390)]
        if ac > .4:
            e = .5+.45*math.sin(t*8.5); kd = R('2A1420'); c.dol(egri([(1236, 764), (1244, 690), (1256, 650), (1284, 650), (1297, 690), (1304, 764)], True, .7), YESIL); c.cz(egri([(1236, 764), (1244, 690), (1256, 650), (1284, 650), (1297, 690), (1304, 764)], False, .7), 4); c.konturlu(egri([(1248, 664), (1242, 628), (1270, 600), (1298, 628), (1292, 664), (1270, 676)], True, 1.), R('D9568A'), 4); c.konturlu(daire(1270, 632, 16), TEN, 3); c.dol(daire(1264, 630, 2.4), kd); c.dol(daire(1276, 630, 2.4), kd); c.cz(egri([(1264, 639), (1270, 643), (1276, 639)], False, 1.), 2.4); q = boru([(1290, 676), (1316, 660), (1318+14*e, 622)], [16, 14, 11]); c.konturlu(q, YESIL, 3.5); c.konturlu(daire(1319+15*e, 614, 8), TEN, 3); c.cz(egri([(1257, 622), (1270, 612), (1283, 622)], False, 1.), 4.5); [c.dol(daire(1270+a, 720+b, 3.4), SARI) for a, b in ((-12, 0), (10, 10), (0, -22), (-6, 26), (14, 34))]
    el_yaz(c, EV, hat(t, g0, ev1+.05)**.85, 13); w_ = [math.exp(-(k/2.4)**2) for k in range(-7, 8)]; Y_K = [_iz(EV, hat(t+k*.03, g0, ev1+.05)**.85) for k in range(-7, 8)]; son = tuple(sum(q[i]*w for q, w in zip(Y_K, w_))/sum(w_) for i in (0, 1)) if t > g0 else None      # el, çizginin peşinden yumuşak gider
    du = yum_(t, sz('C07', 'Bir')-.4, son_g+.2)
    if t > ev1: q = egri([(1420, 280), (1448, 226), (1398, 180), (1446, 120), (1540, 90), (1660, 130), (1690, 230), (1600, 290), (1540, 220), (1610, 130), (1780, 60), (1990, 40)], False, 1.); d, _ = parca(q, 0, max(.10*yum_(t, ev1, ev1+.4), du)); P = ornekle(d, 60); P = P+np.stack([5*np.sin(np.arange(60)*.4-t*4), 4*np.cos(np.arange(60)*.35-t*4)], 1)*np.linspace(0, 1, 60)[:, None]; c.yal(boru([tuple(p) for p in P[::4]], [9, 14, 20, 26, 12], 60))
    ay = yum_(t, a0, Z['C08'][0]); kon = sz('C07', 'bırak') <= t <= sz('C07', 'gideyim', uc=1)
    kaftan(c, 500, 830, 700, en=(270, 420), r=R('2E7F8C'), desen=(R('F4EBD6'), 96, 'dal'), ic=SARI, kusak=None, w=9); c.konturlu(egri([(440, 740), (560, 740), (580, 830), (500, 870), (420, 830)], True, .7), TEN, 8); kafa(c, 500, 480, 1.95, .5 if t < sz('C07', 'Bir') else kar(.5, -.35, yum_(t, sz('C07', 'Bir'), sz('C07', 'Bir')+.5)), .04, 1, 'camsab', sakal=.5, bak=(.7, -.1) if t < sz('C07', 'Bir')+.2 else (-.7, -.3), kas=.8, agiz=.9*soyler(t, 'C07')*kon, gul=1.*ac*(t < sz('C07', 'Bir')), kirp=1. if 0 < t-g0-1.5 < .13 or 0 < t-sz('C07', 'Bir')-.1 < .12 else 0.)
    if son and t < ev1+.25: kol2(c, (640, 1010+500*yum_(t, ev1, ev1+.25)), (son[0]-4, son[1]+8+700*yum_(t, ev1, ev1+.25)), .92, 1.02+.0002*(son[1]-500), 'isaret', 1, (180, 140, 88), R('2E7F8C'), (R('F4EBD6'), 78, 'dal'), yon=-1)
    return dict(L=c.diz(), isik=(.1+.3*ay, -.1), parlak=1.25+.3*ac, goz=(1060, 520, 1000, .45))
def C8(t):
    """gidersen yerimi söylersin: örgüsünün biri uzanır, çerçeveden çıkar"""
    a0, a1 = Z['C08'][0]-.45, Z['C09'][0]; u = hat(t, a0, a1); v = yum_(t, a0+.7, a1-.25); c, a = Cam(), Cam(); w = math.sin(t*3)*.6
    with kam(a, 760, 500, 1.7, .5): a.koy(c_uzak(), -390, -100)
    P = [(118, -96), (146, 20), (kar(152, 200, v), kar(150, 170, v)), (kar(140, 330, v), kar(290, 236+20*w, v)), (kar(150, 480, v), kar(400, 170-20*w, v)), (kar(151, 640, v), kar(404, 100, v))]
    with kam(c, 960, 540, 1.+.05*u): yuz(c, 800, 640, 1.72, t, bak=(.8, .05), kirp=.30, kas=-.4, agiz=.75*soyler(t, 'C08'), org=P[:5] if v < .02 else P)
    return dict(L=ust(c.diz(), bulan(a.diz(), 4.), .5, 14, 18, 24), isik=(-.3+.4*u, -.25), parlak=1.05)
def C9(t):
    """söylemem: örgü bileğine dolanır, el kalpte"""
    c, a = Cam(), Cam(); a0 = Z['C09'][0]-.35; u = hat(t, a0, Z['C10'][0]); zemin(a, '0C2438', '0B4A44'); do = yum_(t, a0+.2, a0+.75); sk = 1+.05*math.sin(t*9)*math.exp(-max(0, t-a0-.75)*5)*(t > a0+.75)
    with kam(a, 1200, 560, 1.7, .5): a.koy(c_uzak(), -390, -100)
    with kam(c, 960, 540, 1.+.05*u), c.yer(0, -130):
        kaftan(c, 1060, 880, 1000, en=(330, 500), r=R('2E7F8C'), desen=(R('F4EBD6'), 110, 'dal'), ic=SARI, kusak=None, w=9); c.konturlu(egri([(990, 780), (1130, 780), (1150, 880), (1060, 920), (970, 880)], True, .7), TEN, 8); kafa(c, 1060, 500, 2.3, -.35, 0, 1, 'camsab', sakal=.42, bak=(-.7, -.1) if t < a0+.75 else (.0, .5), kas=.3, agiz=.6*soyler(t, 'C09'))
        v = gir(hat(t, a0-.1, a0+.4)); hx, hy = kol2(c, (1840, 1500), (kar(1200, 985, v), kar(1200, 930, v)), 1.45, -1.05, 'uzan', 1, (250, 220, 140), R('2E7F8C'), (R('F4EBD6'), 90, 'dal'), dirsek=(1600, 1340)); co, si = math.cos(-1.05), math.sin(-1.05); B1 = lambda p, q: (hx+1.45*(p*co-q*si), hy+1.45*(p*si+q*co)); W0 = w0 = 44
        P = [(-60, 956), (240, 1060+14*math.sin(t*3)), (560, 1130), (860, 1150), B1(-70, 150)]; n = ornekle(egri(P, False, 1.), 60); g = hat(t, a0-.2, a0+.35); orgu(c, [tuple(p) for p in n[:max(8, int(60*max(.35, g)))][::4]], w0, 26, 0., g < 1, [(0, w0), (1, w0*.92)])
        for i, (q, g0) in enumerate(((128, .25), (86, .6))):           # bilekteki iki dolanım: kenarlarda arkaya kaçan yay
            w = hat(do, g0, g0+.35)
            if w > 0: K = [B1(-66+132*k/6, q+22-38*k/6-16*math.sin(k/6*math.pi)*sk) for k in range(7)]; K = ornekle(egri(K, False, 1.), 30)[:max(6, int(30*w))]; orgu(c, [tuple(p) for p in K[::max(1, len(K)//6)]], 38, 6, 0., False, [(0, 22), (.2, 38), (.8, 38), (1, 22 if w >= 1 else 34)])
    return dict(L=ust(c.diz(), bulan(a.diz(), 4.), .5, 14, 18, 24), isik=(.3, -.2), parlak=1.05)
def C10(t):
    """uzun uzun baktı: göze gireriz; yarığın içindeki Camsab yolun başındaki Camsab olur"""
    a0 = Z['C10'][0]-.4; a1 = sz('C10', 'Sonra')-.25; u = hat(t, a0, a1); c = Cam(); zemin(c, '0C2438', '0B3A44'); z = kar(3.4, 7.6, u**1.5)
    with c.yer(960-56*z, 560+15*z, z): yuz(c, 0, 0, 1., t, kirp=.10*(1-u)+(1. if 0 < t-a0-1.0 < .1 else .45 if .1 <= t-a0-1.0 < .16 else 0.), bak=(0, 0))
    if not 0 < t-a0-1.0 < .16:
        ku = kar(.62, 1.15, yum_(t, a0+.5, a1)); q = oval(960, 560, 4.6*z*1.9*ku, 18*z); c.dol(q, R('07060A'))
        with c.icinde(q): c.allik(960, 560+4*z, 26*z, 'E9AE2B', 60); c.allik(960, 560-13*z, 9*z, 'FFF0B8', 200); arkadan(c, 960, 560+14*z, .040*z, t) if u > .72 else insan(c, 960, 560+15.5*z, .036*z, 1, 'camsab', 'camsab', kafa_=dict(sakal=.5), kollar=[dict(P=[(-92, -420), (-150, -300), (-80, -210)], el_poz='tut'), dict(P=[(92, -420), (150, -300), (80, -210)], el_poz='tut')])
        c.cz(q, 9); u < .8 and c.dol(daire(960-9.6*z, 560-11.3*z, 3.3*z*(1-u)), AK)
    return dict(L=c.diz(), isik=(-.45+.9*u, -.15), parlak=1.35, vin=.8)

def C10b(t):
    """yolu gösterdi: yılanlar basamak olur; kamera onunla çıkar; kapının ışığı her yeri kaplar"""
    a0 = sz('C10', 'Sonra')-.25; a1 = Z['C11'][0]+1.55; u = yum_(t, a0+.9, a1); N = 15; g = lambda i: gir(hat(t, a0+.05+i*.07, a0+.55+i*.07)); Q = [(960+150*math.sin(i*.42)*(1-i/18), kar(1000, 215, (i/(N-1))**.8), kar(560, 150, i/(N-1))) for i in range(N)]
    p = kar(0., 13.2, hat(t, a0+.9, a1-.2)); i = int(min(p, N-2)); f = p-i; x = kar(Q[i][0], Q[i+1][0], f); y = kar(Q[i][1], Q[i+1][1], f)-10*abs(math.sin(p*math.pi)); s = kar(Q[i][2], Q[i+1][2], f)/560*.72; z = kar(1., 2.5, u**1.3); cx, cy = kar(960, .5*x+480, u), kar(540, y-230*s-20, u); a, b, h = Cam(), Cam(), Cam()
    with kam(a, cx, cy, z, .45): a.koy(c_uzak(), -390, -100)
    kp = egri([(880, 150), (900, 70), (960, 40), (1020, 70), (1040, 150), (1020, 215), (900, 215)], True, 1.); bu = yum_(t, a1-.42, a1+.05)
    with kam(h, cx, cy, z): h.dol(cok([(900, 190), (1020, 190), (1420, 1140), (500, 1140)]), R('F6D98A', 120)); h.dol(cok([(930, 190), (990, 190), (1160, 1140), (760, 1140)]), R('FFF0C0', 90))
    with kam(b, cx, cy, z):
        b.yal(kp, (1., .95, .75)); b.cz(kp, 9)
        for j, (X, Y_, w) in list(enumerate(Q))[::-1]:
            v = g(j); bas = max(0., 1-abs(p-j)*1.3); basamak(b, j, X+(1-v)*(900 if j % 2 else -900), Y_+7*bas*w/560, w, t)
        arkadan(b, x, y, s, t, p)
        if bu > 0:
            with b.yer(960, 130, 1+26*bu**2): b.yer; q = skia.Path(kp); q.offset(-960, -130); b.yal(q, (1., .95, .75)); b.cz(q, 9)
    hu = bulan(h.diz(), 22); return dict(L=ust(b.diz(), ust(hu, bulan(a.diz(), 2.2)), .4*(1-bu), 10, 16, 18), isik=(.25*math.sin(t*1.2), -.35), parlak=1.3+.6*bu, goz=(960, kar(420, 540, u), kar(1000, 2600, bu), kar(.5, 1., bu)))

def C11(t):
    """beni görende pul çıkar: tek damla omurgadan iner, geçtiği yerde pullar domino gibi açılıp kapanır; sonuncusu bize bakar"""
    a0 = Z['C11'][0]+1.55; p0 = sz('C11', 'pul')-.12; dm = sz('C11', 'Su')-.35; vur = dm+.42; c = Cam(); zemin(c, '0C1C34', '0B3E44'); [yildiz(c, x, y, 7, i, (.5, 1., .72)) for i, (x, y) in enumerate(zip(np.random.default_rng(1).uniform(0, W, 40), np.random.default_rng(2).uniform(0, H, 40)))]; Y1 = 1000; sur = 1.75; yd = 300+(Y1-300)*hat(t, vur, vur+sur)**1.25; pul = lambda x_, y_, k, i: (lambda q: (c.yal(q, ALTIN) if i % 3 == 0 else c.dol(q, (YESIL, MAVI, ZUMRUT)[i % 3]), c.cz(q, 6)))(egri([(x_-30*k, y_-22*k), (x_, y_-30*k), (x_+30*k, y_-22*k), (x_+25*k, y_+17*k), (x_, y_+40*k), (x_-25*k, y_+17*k)], True, .9)); G_ = vur+sur+.15
    with kam(c, 960, 560, 1.+.06*hat(t, a0, B['D'])):
        for k in (1, -1): c.konturlu(boru([(960+k*470, 470), (960+k*590, 760), (960+k*600, 1200)], [190, 170, 150]), TEN, 10)
        s = egri([(790, 250), (710, 330), (500, 390), (440, 540), (490, 820), (520, 1180), (1400, 1180), (1430, 820), (1480, 540), (1420, 390), (1210, 330), (1130, 250)], True, .7); c.konturlu(s, TEN, 10); omurlar(c)
        v = esnek(hat(t, p0, p0+.25))*(1-yum_(t, p0+.55, p0+.85)); v > .02 and pul(1040, 560, 1.15*v, 0)
        for j in range(14):
            y_ = 348+j*47; tj = vur+sur*max(0., (y_-318)/(Y1-300))**(1/1.25)
            for i in range(-4, 5):
                if j % 2 and i == 4: continue
                x_ = 960+i*56+(28 if j % 2 else 0); d = abs(x_-960)/56; to = tj+.055*d; v = esnek(hat(t, to, to+.22))*(1-yum_(t, to+.42+.03*d, to+.68+.03*d))*(1.12-.09*d); v > .03 and pul(x_, y_, v, (i*2+j*5) % 9)
        q = birles(*[daire(960+a, 110+b, r) for a, b, r in ((0, 0, 190), (-160, 20, 90), (160, 20, 90), (-110, 130, 80), (0, 160, 84), (110, 130, 80))]); c.konturlu(q, SIYAH, 9); [c.cz(egri([(960+a-30, 100+b+16), (960+a-4, 100+b-24), (960+a+36, 100+b-10), (960+a+20, 100+b+20)], False, 1.), 8, LAC, uc=.3, ucb=.3) for a, b in ((-120, 0), (0, -20), (110, 10), (-60, 110), (60, 120), (0, 60))]
        if dm < t < vur+sur: y = kar(-60, 300, hat(t, dm, vur)**2) if t < vur else yd; k = 1.35; c.konturlu(egri([(960, y-56*k), (960+24*k, y), (960, y+24*k), (960-24*k, y)], True, .9), MAVI, 6); c.dol(oval(952, y+2, 6, 11), AK); t > vur and c.cz(egri([(960, 300), (957, (300+y)/2), (960, y-60)], False, 1.), 7, R('8FC4DE', 190), uc=.4, ucb=.4)
        v = esnek(hat(t, G_, G_+.25))*(1-yum_(t, G_+1.05, G_+1.3))
        if v > .03:                                                    # son pul göz olur
            k = 1.9*v; ac = yum_(t, G_+.25, G_+.4)*(1-yum_(t, G_+.88, G_+1.0)); pul(960, 640, k, 0); b_ = 16*math.sin((t-G_)*7)*ac
            if ac > .05: o = oval(960+b_*.4, 640, 9*k*.7, 27*k*ac*.7); c.dol(o, SIYAH)
            else: c.cz(egri([(960-16*k, 640), (960, 646), (960+16*k, 640)], False, 1.), 6)
    return dict(L=c.diz(), isik=(.4*math.sin(t*1.4), -.2), parlak=1.1+.7*math.exp(-abs(t-vur-.25)*3), arka=.0)
