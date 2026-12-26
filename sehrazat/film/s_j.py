"""J: gün ışığında yaşayan kadın, sofra, karanlık pencereler, fener. K: balıkçı ve son sabah."""
from sahne import *; from donus import *; import s_i, s_cd
J1, J2, J3, J4, J5 = [Z[f'J0{i}'][0] for i in range(1, 6)]; JS = AN['Json']; KEN = sz('J05', 'bir', -1) if False else sz('J05', 'kendisi')
JS0 = J2-.40; KK = J3+1.55; KC = J3+2.95                      # halının baklavaları kalkar; karanlık pencereye varış, ayrılış
def _kam_j(t): return kam(t, [(J1-1., dict(pitch=-3.2, f=1.22, dz=8, yaw=0)), (J1+.6, dict(pitch=-2.6, f=1.10)), (J2-1.6, dict(pitch=-2., f=1.04, dz=-8)), (J2+.2, dict(pitch=-7.5, f=1.02, dz=0)), (J2+1.4, dict(pitch=-9))])
DUS = sz('J01', 'pişman')+.30                                         # kral pişman olur: parmaklar açılır, kılıç düşer
def _birak(T, t):
    w = t-DUS; y = 26+360*(1-ss((t-J1-.05)/.7))-200*ss((t-J1-.45)/1.0)
    if w <= 0: eller(T, t, y=y+8*ss((w+.2)/.2), x=0); return
    v = -166+90*w+2300*w*w; v < 330 and kilic(T, y=v); w < .10 and eller(T, t, y=-166-60*w, x=0, nesne=False); w >= .10 and eller(T, t, 'bos', y=kar(-185, 40, ss((w-.35)/1.1)))
def J_gun(t):
    """telefonun içine girilir: sabah ışığı bu kez ne kadını ne masalı siler"""
    k = _kam_j(t); g = .96*ss((t-J1+1.6)/1.5); T = Tuval(); res = None; tel = 1-ss((t-J1+1.0)/1.25)
    kadin(T, k, t, gul=.25+.45*ss((t-sz('J01', 'yaşadı')+.6)/1.), bak=(0, 0)); tel < .02 and _birak(T, t); im = kare_(k, T, t, res, bosta(k, t, .55*(1-.5*g)), .9, g, resim_g=5.5, ust=_baklava(t, k, None, T))
    return s_i.I_tel(t, tel, im) if tel > .001 else im
_J = np.random.default_rng(3).uniform(0, 1, N_K); BAKS = dict(x=960., y=600., z=1.12); KZ = s_cd._sec[0]; KB_ = (*s_cd._pc(KZ, 3.42),)
def _sofra_yeri():
    """üstü açık damlar: her birine bir sofra"""
    L = []
    for i, (x, yb, w, h, u, tip, _) in enumerate(EV):
        y = yb-h
        if tip or w < 40 or not (560 < x and x+w < 1480 and 570 < y < 860): continue
        if any(a < x+w*.95 and a+c > x+w*.05 and b-d < y+2 and b > y-w*.30 for a, b, c, d, *_q in EV[i+1:]): continue
        if ((PK[:, 0] > x) & (PK[:, 0] < x+w) & (np.abs(PK[:, 1]-y+w*.1) < w*.16)).sum() > 1: continue
        L.append((x+w*.06, y, w*.88))
    r = np.random.default_rng(2); L = [L[j] for j in r.permutation(len(L))]; O = []
    for q in L:
        if all(abs(q[0]+q[2]/2-a-c/2) > (q[2]+c)*.55 or abs(q[1]-b) > 26 for a, b, c in O): O.append(q)
    return O[:30]
SOF = _sofra_yeri(); _BK = [(x, z) for z in (190., 310., 430.) for x in (-180., -90., 0., 90., 180.)]; _BR = np.random.default_rng(14).uniform(0, 1, (len(SOF), 3))
def _masa(x, y, w): return np.array([(x, y-.02*w), (x+.07*w, y-.17*w), (x+.93*w, y-.17*w), (x+w, y-.02*w)])
def _varma(): return JS0+1.05+_BR[:, 0]*.95
def _baklava(t, k, bk, T=None):
    """halının baklavaları ışır, kalkar, damlara sofra diye iner (ekran ışığı)"""
    if t < JS0-.5 or t > JS0+2.2: return None
    s, c = _yuzey(); vr = _varma()
    for i, (x, y, w) in enumerate(SOF):
        X, Z_ = _BK[i % 15]; b = .74 if i < 15 else .42; A = k.pr([(X-45*b, 1., Z_), (X, 1., Z_+60*b), (X+45*b, 1., Z_), (X, 1., Z_-60*b)])[:, :2]; u = min(1., max(0., (t-vr[i]+1.15)/1.15)); v = ss(u); g = ss((t-JS0+.45)/.5)*(1-ss((t-vr[i])/.25)); P = A
        if bk is not None and u > 0: B_ = (_masa(x, y, w)-bk[:2])*math.exp(bk[2])+(960, 540); P = A*(1-v)+B_*v; m = P.mean(0); a = 1.6*math.sin(math.pi*v)*(_BR[i, 1]-.5); d = P-m; P = m+np.stack([d[:, 0]*math.cos(a)-d[:, 1]*math.sin(a), d[:, 0]*math.sin(a)+d[:, 1]*math.cos(a)], -1)-(0, 120*math.sin(math.pi*v))
        c.drawPath(cok(P), skia.Paint(AntiAlias=True, Color4f=skia.Color4f(.62, kar(.24, .40, v), kar(.12, .20, v), .85*g))); m = P.mean(0); ic = 1-ss((v-.45)/.4); [ic > .02 and c.drawPath(cok(m+(P-m)*q), skia.Paint(AntiAlias=True, Color4f=skia.Color4f(*r_, g*ic))) for q, r_ in ((.66, (.20, .32, .62)), (.44, (.86, .22, .16)), (.17, (1., .74, .34)))]
        if v > .4: [c.drawCircle(*map(float, (P[0]+P[1])/2*(1-q)+(P[2]+P[3])/2*q), .055*np.linalg.norm(P[3]-P[0]), skia.Paint(AntiAlias=True, Color4f=skia.Color4f(*((1., .42, .20), (.26, .40, .10), (1., .86, .52))[(i+int(q*10)) % 3], g*ss((v-.4)/.3)))) for q in (.17, .34, .5, .66, .83)]
        c.drawPath(cok(P), skia.Paint(AntiAlias=True, Style=skia.Paint.kStroke_Style, StrokeWidth=3, Color4f=skia.Color4f(1., .86, .55, g)))
    I = _dizi(s)
    if T is not None: m = T.al()[0][..., 3:4]; I = I*(1-cv2.resize(m, (I.shape[1], I.shape[0]), interpolation=cv2.INTER_AREA).reshape(I.shape[0], I.shape[1], 1)/255.)          # desen kadının ve ellerin arkasında ışır
    return I*1.3+yay_buyuk(I, 16)*.8
def _sofralar(t, g):
    """damlardaki sofralar: örtü, tabaklar, çevresinde oturanlar"""
    vr = _varma()
    def f(c):
        for i, (x, y, w) in enumerate(SOF):
            a = ss((t-vr[i]+.05)/.3)*g
            if a <= .01: continue
            K = lambda r, q, b, al=1.: skia.Paint(AntiAlias=True, Color=skia.Color(r, q, b, int(255*a*al)))
            for j in range(5): px = x+w*(.12+.19*j); h = w*(.030*abs(math.sin(t*2.3+i+j*1.9))); c.drawPath(egri([(px-.065*w, y-.14*w), (px-.05*w, y-.25*w-h), (px+.05*w, y-.25*w-h), (px+.065*w, y-.14*w)], True, .4), K(*((150, 66, 40), (60, 104, 110), (150, 96, 40), (120, 58, 84))[(i+j) % 4])); c.drawCircle(px, y-.29*w-h, .045*w, K(226, 150, 96)); c.drawCircle(px, y-.315*w-h, .040*w, K(*((60, 26, 20), (200, 170, 120), (90, 40, 60))[(i*2+j) % 3]))
            c.drawPath(cok(_masa(x, y, w)), K(196, 128, 62)); [c.drawOval(skia.Rect(x+w*(.17+.17*j)-.045*w, y-.115*w, x+w*(.17+.17*j)+.045*w, y-.065*w), K(*((120, 26, 14), (58, 70, 20), (112, 52, 18))[(i+j) % 3])) for j in range(5)]
    return f
def _bak(t):
    """şenlikten karanlık bir pencereye, oradan bin pencereye: tek çizgide"""
    b = anahtar(t, [(JS0, dict(x=1010, y=742, z=1.50, c=2.1)), (JS0+1.3, dict(x=1008, y=744, z=1.62, c=1.72)), (J3-.15, dict(x=990, y=735, z=1.36, c=1.5))]); x, y, z, c = b['x'], b['y'], b['z'], b['c']; xk, yk, zk = KB_; G_ = (960., 600., 1.12, 1.12)
    def yak(p, u): z1 = kar(p[2], zk, u); q = (math.exp(-z1)-math.exp(-zk))/(math.exp(-p[2])-math.exp(-zk)); return xk+(p[0]-xk)*q, yk+(p[1]-yk)*q, z1, p[3]*math.exp(.8*(z1-p[2]))
    if t < KC: return yak((x, y, z, c), ss((t-J3+.15)/(KK-J3+.15)))
    return yak(G_, 1-ss((t-KC)/(J4-.75-KC)))
def J_sehir(t):
    """sofralar; sonra aynı şehirde karanlık bir pencere: C'deki kız, soğuk ışıkta; sonra bin pencere"""
    x, y, zl, c = _bak(t); z = math.exp(zl); bk = (x, y, zl); w0 = ss((t-JS0)/1.15); GN = sz('J02', 'gün'); gun = max(.62*(1-ss((t-JS0-.7)/1.5)), .55*math.exp(-((t-GN-.1)/.42)**2)); kis = 1-ss((t-J3-.1)/1.6); ya = ss((zl-1.9)/.9)
    sn = ss((t-JS0-1.)/1.4)*(.14+.86*kis); so = ss((t-J4+.35)/1.1); al = ss((t-J4+.35)/1.3); ps = ss_((t-KC-.25-_J*1.7)/.6); gos = .95*(1-al) if t > KC else 0.; ps = ps*(.8+.2*np.sin(t*2+_J*30)); ps[KZ] = 1-ya
    im = sehir(t, None, np.full(len(PB), 1-.55*(1-kis))*(1-.97*ya), saray=.9*(.5+.5*kis)*(1-ya), vezir=1-ya, gun=gun, bak=(x, y, z), senlik=sn*(1-ya), gos=gos, parla=ps, ek=_sofralar(t, .25+.75*kis) if t < J4 and ya < 1 else None, ek0=s_cd._tas(bk, PK[KZ], 0.) if zl > 1.9 else None)
    if zl > 1.9:                                                          # soğuk ışıkta, saçını tarıyor
        L = s_cd.yakin(np.zeros((PH, PW, 3), f32), 57.2+(t-J3)*.9, bk, PK[KZ], s_cd.KIR[0], lambda p, q: s_cd.pencere_kizi(p, 0, q, s_cd.KIR[0])); y_ = (L@np.array([.30, .50, .20], f32))[..., None]; im = im+(y_*np.array([.46, .66, 1.05], f32)*.62+L*.10)*ss((t-J3-.75)/.8)
    el_ = ss((zl-1.75)/.8); T = Tuval(); c < 2.6 and cerceve(T, c, isik=.9); el_ < 1 and eller(T, t, 'bos', y=kar(40, 20, w0)+330*el_, isik=.62); im = uzerine(im, T, .62, t=t); ust = _baklava(t, _kam_j(min(t, JS0+1.2)), bk)
    if t > J4-.35:                                                        # pencereler yerinden ayrılır, fenerin delikleri olur
        w = np.clip((t-J4+.3-_J*1.3)/2.0, 0, 1); w = w*w*(3-2*w); im = im*(1-so*.999); im = im+_fener_oda(t, ss((t-J4-.6)/1.6))*so; P0 = (PK[:, :2]-(x, y))*z+(960, 540); L_ = _fb(t); P1 = (FP[:, :2]-(FX, FY))*L_[2]+(L_[0], L_[1]); P = P0+(P1-P0)*w[:, None]; P[:, 1] -= np.sin(np.pi*w)*70; P[:, 0] += np.sin(np.pi*w)*40*np.sin(_J*40); m = float(w.mean()); I = ekran_benek(P, kar(PK[:, 2]*z*.95, (.7+3.1*FP[:, 2])*FP[:, 3]*L_[2], w), .95*al, (kar(.62, 1., m), kar(.72, .74, m), kar(.95, .40, m))); im = im+I*2.0+yay_buyuk(I, 8)*.6
    im = bitir(im, t, ust)
    return im if w0 >= 1 else np.clip(J_gun(t).astype(f32)*(1-w0)+im.astype(f32)*w0, 0, 255).astype(np.uint8)
def ss_(x): x = np.clip(x, 0, 1); return x*x*(3-2*x)
def _fb(t):
    b = anahtar(t, [(J4-.5, dict(x=960, y=572, z=1.16)), (J5, dict(x=960, y=570, z=1.22)), (KEN-.4, dict(y=600, z=1.30)), (JS-1.6, dict(y=770, z=1.72)), (JS+.4, dict(y=790, z=1.80))]); return b['x'], b['y']+3*math.sin(t*.6), b['z']
def _fener_oda(t, a):
    """fenerin durduğu oda: aynı delikler duvarda da; gövde koyu, içi yanık"""
    k = kam(t, [(J4, dict(yaw=13, pitch=-1, f=1.25)), (JS, dict(yaw=13.6, pitch=1.4, f=1.4))]); ga = ss((t-J5+.4)/2.2); im, _ = zemin(k, bosta(k, t, .45*ga, 2.2), None, .30*a, t=t); x, y, z = _fb(t); T = Tuval()
    im = cv2.GaussianBlur(im, (0, 0), 5*OLC+.3)*.8
    with T.yer(x-FX*z, y-FY*z, z): T.dol(elips(FX, FY+330, 330, 40), R('08050a'), .02, .05, al=.75*a); fener_govde(T, a, .55)
    eller(T, t, 'bos', y=kar(300, 66, ss((t-J4-1.6)/1.2)), isik=.55); im = uzerine(im, T, .8, t=t); return im
PRT0, PRT1 = JS-.62, JS+.62                                             # son deliğin içinden Şehrazat görünür
def J_fener(t):
    x, y, z = _fb(t); im = _fener_oda(t, ss((t-J4-.6)/1.6)); P = (FP[:, :2]-(FX, FY))*z+(x, y); g = .80+.20*np.sin(t*2.2+_J*40); I = ekran_benek(P, (.7+3.1*FP[:, 2])*FP[:, 3]*z, .95*g, (1., .74, .40)); im = im+I*2.0+yay_buyuk(I, 8)*.6+yay_buyuk(I, 60)*.6
    s = ss((t-KEN+.1)/1.5); 
    if s > 0:                                                             # en üstte bir delik daha
        X, Y = (SON_DELIK[0]-FX)*z+x, (SON_DELIK[1]+22-FY)*z+y; I = ekran_benek([(X, Y)], 8.5*z*s, 1., (1., .86, .58)); im = im+I*np.array([1., .75, .45], f32)*3.2+yay_buyuk(I, 10)*np.array([1., .62, .30], f32)*3.2*s+yay_buyuk(I, 70)*np.array([1., .55, .22], f32)*16.*s*(1+.08*math.sin(t*1.7))
    im = bitir(im, t); u = (t-PRT0)/(PRT1-PRT0)
    if u <= 0: return im
    a = np.linspace(0, 6.283, 90, endpoint=False); r = kar(8.5*z, 1330, ss(u)**2.); v = ss(u); P = np.stack([kar(X, 960, v)+r*np.cos(a), kar(Y, 470, v)+r*np.sin(a)], -1); m = poli(P, 1.5); ic = K_(t).astype(f32); pr = 1-ss(u/.45); ic = ic*(1-pr)+np.array([150, 214, 255], f32)*pr
    im = np.clip(im.astype(f32)*(1-m)+ic*m, 0, 255).astype(np.uint8); return perdele(im, ekran_cizgi(P, 5+r*.014, (1., .78, .42), 1-ss((u-.7)/.3)))
# ---------------------------------------------------------------- K
K1, K2, K3, K4, K5 = [Z[f'K0{i}'][0] for i in range(1, 6)]; S2 = AN['sabah2']; BIT = AN['bit']; MUH = sz('K02', 'mühürlü'); KIR_ = sz('K02', 'kırmış'); FIR = sz('K02', 'fırlamış'); BAK = sz('K04', 'bakmış'); SCN = sz('K04', 'sonra'); GUL = sz('K04', 'Gülümsemiş'); NAS = sz('K03', 'Nasıl')
KX, KY = 34., 108.
MA0, MA1, CD0, CD1 = MUH-.55, MUH+.45, FIR-.42, FIR+.42; _VK = {}
def _hk(ad, f, **k):
    if ad not in _VK: a = levha(f); _VK[ad] = (a, kontur(a, **k))
    return _VK[ad]
def _torba(p, q, y, t):
    """sudan çekilen dolu ağ: içinde ne olduğu belli değil"""
    g = egri([(q-62, y+132), (q-96, y+74), (q-88, y+16), (q-40, y-22), (q+30, y-24), (q+84, y+10), (q+94, y+70), (q+58, y+126), (q, y+140)], True); p.dol(g, ((q-90, y+40), (q+90, y+90), R('1c4a5a'), R('3f8a8e')))
    with p.icinde(g): balik(p, q-34, y+34, .72, t, .9, 1, (R('2f7a80'), R('6fb0a0'))); balik(p, q+30, y+88, .8, t+2, .9, -1, (R('2f7a80'), R('6fb0a0'))); [p.cz([(q-150+i*24+d*(-60), y-40), (q-150+i*24+d*10, y+50), (q-150+i*24+d*80, y+150)], 2.6, AK, .9, .9, al=.85) for i in range(13) for d in (-1, 1)]
    p.cz(g, 4.5, AK, .9, .9)
def _kupu(p, t, kk=0.): kup(p, KX, KY-18, 1., 1., 1-kk, .05*math.sin(t*22)*(1-kk)*ss((t-MUH-1.2)/.4))
def _cinK(p, t):
    with p.yer(KX, KY+126, .60): cin(p, 0, t, 1., 0., 1., (kar(-.9, 0, ss((t-NAS+.6)/.6)), -.7), 1., agiz=.25+.75*konus(t) if K3 < t < Z['K03'][1] else .4, kilic=0., v=0, dalli=0., bilek=.35+.36*ss((t-NAS+.3)/.9)*(1-.6*ss((t-SCN)/1.2)), kuy=8.)
def _duman(p, t):
    """küpün ağzından yükselen duman: önce ince, sonra tavana dolar"""
    b = ss((t-KIR_-.10)/1.5); s_ = lambda y: 16*math.sin(t*2.2+y*.022)*min(1, y/60); n = 9; Y_ = np.linspace(0, 40+250*b, n); G_ = [12+(46+62*b)*(i/(n-1))**1.1*(1-.55*ss((i/(n-1)-.8)/.2))+7*math.sin(t*3+i*1.7) for i in range(n)]
    with p.yer(KX, KY+130, 1.): q = duman([(s_(y), y) for y in Y_], G_); p.dol(q, ((0, 0), (0, 40+250*b), SARI, NARC), min(1, b*6)); [p.cz([(s_(y)+w*g_*.5, y) for y, g_ in zip(Y_, G_)], 3.2, r, .1, .1, al=.8*min(1, b*6)) for w, r in ((-.5, AMB), (0., SARI), (.5, MERC))]
def _balikci(t):
    p = Perde(); gel = ss((t-K2+.4)/1.2); cek = ss((t-K2-.3)/(MA0-K2-.4)); kk = ss((t-KIR_+.05)/.25); S_ = None
    with p.kat(gel):
        dalga(p, 104, t*.8, R('16305c'), LACI, 7, 1., -420, 420, 60, .9); [p.dol(elips(-360+i*61, 300+(i*83 % 37), 1.7), AK, .8) for i in range(13)]
        if KIR_+.08 < t < CD0: _duman(p, t)
        if t >= CD1: _cinK(p, t)
        if t < MA0: _torba(p, kar(236, KX, cek), kar(66, KY-18, cek)+5*math.sin(t*4)*(1-cek*.6), t)
        if t >= MA1: _kupu(p, t, kk)
        if 0 < t-KIR_ < 1.2: w = t-KIR_; [p.dol(egri([(KX+(i-2)*46*w-6, KY+134+(150-46*abs(i-2))*w-190*w*w), (KX+(i-2)*46*w+7, KY+140+(150-46*abs(i-2))*w-190*w*w), (KX+(i-2)*46*w, KY+126+(150-46*abs(i-2))*w-190*w*w)], True, .2), MERC, 1-w/1.2) for i in range(5)]; p.dol(elips(KX, KY+136, 60*w+14, 34*w+10), AK, .9*math.exp(-w/.16), 8)
    a = p.al()
    if MA0 <= t < MA1: u = (t-MA0)/(MA1-MA0); r = morf(*_hk('tor', lambda q: _torba(q, KX, KY-18, MA0)), *_hk('kup', lambda q: _kupu(q, MA1)), ss(u), .2, .4); a = ustune(a, r); S_ = (r[2], u)
    if CD0 <= t < CD1: u = (t-CD0)/(CD1-CD0); r = morf(*_hk('dum', lambda q: _duman(q, CD0)), *_hk('cin', lambda q: _cinK(q, CD1)), ss(u), .3, .4); a = ustune(a, r); S_ = (r[2], u)
    o = Perde()
    with o.kat(gel):
        ip = 1-ss((t-MA0-.10)/.35); q = kar(236, KX, cek); y = kar(66, KY-18, cek); ip > .02 and [o.cz([(-190, 206-i*7), ((-190+q)/2, 190-i*12+5*math.sin(t*3+i)), (q-62+i*8, y+130-i*5)], 3., AK, .8, .8, al=ip) for i in range(3)]
        dalga(o, 90, t, LACI, R('2f7f90'), 8, 2.4, -300, 420, 40, .96); o.dol(egri([(-440, 30), (-440, 118), (-300, 122), (-190, 114), (-120, 92), (-78, 62), (-60, 30)], True, .5), ((0, 122), (0, 44), R('a8703c'), R('4a2c2a')))         # kıyı
        ko = ss((t-CD0+.1)/.5); gu = ss((t-GUL+.1)/.5); hl = ss((t-MA1+.1)/.6); eg = (.13*math.sin(t*2.6)-.10)*(1-hl)
        kol = kr([(16, 118), (40, 104), (56, 96+5*math.sin(t*2.6))], [(16, 118), (36, 94), kar_p((52, 84), (17, 109), ko*(1-gu))], hl); k2 = kr([(-14, 118), (22, 100), (48, 90)], [(-16, 118), (-31, 92), (-22, 70)], hl)
        bk = -.34*ss((t-BAK+.4)/.4)*(1-ss((t-SCN+.1)/.4))+.20*max(ko*(t < K4), ss((t-SCN+.1)/.4))
        adam(o, -238, 118, 1.12, 1, t, 0, eg-.05*ko*(1-gu), rk={**BLK, 'gul': gu}, baslik='bere', kol1=kol, kol2=k2, kork=.9*ko*(1-ss((t-K4+.3)/.8)), agiz=.0, bas_eg=bk)
    b = o.al(); m = cv2.GaussianBlur((b.max(-1) > 3).astype(f32), (0, 0), .8)[..., None]; return (a*(1-m)+b*m).astype(np.uint8), S_
def kar_p(a, b, u): return (kar(a[0], b[0], u), kar(a[1], b[1], u))
def K_(t):
    g = sabah(t, S2, 1.7); k = kam(t, [(JS-1, dict(pitch=-5, f=1.35, dz=14, yaw=0)), (K1+1.7, dict(f=1.46, dz=18)), (K2+.9, dict(pitch=8.5, f=.98, dz=-40, yaw=-2)), (MUH-.4, dict(pitch=8.6, f=1.04)), (MUH+.8, dict(pitch=8., f=1.30, yaw=-6, dz=-30)), (KIR_-.1, dict(pitch=8.6, f=1.66, yaw=-6.5)), (KIR_+.5, dict(f=1.70)), (FIR+.8, dict(pitch=14.5, f=.92, dz=-70, yaw=0)), (NAS-.5, dict(pitch=14.8, f=.96)), (NAS+.9, dict(pitch=19.5, f=1.22, dz=-50, yaw=1)), (K4-.2, dict(pitch=19.6, f=1.26)), (BAK-.1, dict(pitch=15.5, f=1.02, dz=-50, yaw=-4)), (SCN-.1, dict(pitch=18.6, f=1.10, yaw=-3)), (GUL, dict(pitch=11, f=1.36, yaw=-14, dz=-10)), (GUL+.8, dict(f=1.44)), (sz('K04', 'Demiş')-.3, dict(pitch=11, f=1.42)), (sz('K04', 'Demiş')+.9, dict(pitch=-5.5, f=1.34, dz=12, yaw=0)), (S2, dict(f=1.42)), (S2+2.5, dict(pitch=-5, f=1.16, dz=0)), (BIT, dict(pitch=-4.6, f=1.06, dz=-8))])
    T = Tuval(); res = None; mas = K2-.5 < t < S2+1.7
    bn = None
    if mas: a_, S_ = _balikci(t); res = un(dusur(k, a_), g); bn = savrul(k, S_[0], a_.shape[1]/800., S_[1], t, 420) if S_ else None
    s_ = ss((t-sz('K04', 'Demiş')-.2)/.9); goz = s_*ss((t-S2+1.6)/.8)*(1-ss((t-S2-2.2)/.9))
    if t < K2+.3 or s_ > 0: _sonuk(T, k, 1., 1-ss(g*1.4))
    if g > .3: kardes(T, k, t, X=-112, Y=72, Z_=236., gul=.3, isik=1.)
    x, y, s = kadin(T, k, t, Y=SY-130*ss((t-K2+.1)/1.)*(1-ss((t-sz('K04', 'Demiş')+.4)/1.1)), kas=.95*ss((t-K1-.1)/.5)*(1-ss((t-K2+.2)/.6)), gul=.25*(t < K2)+.80*s_*(1-.45*ss((t-S2-1)/1.5)), bak=(.75*goz, .12*goz), agiz=konus(t)*(1-g), kirp=kirpma(t, .6, 4.1))
    h = ss((t-K2+.3)/.8)*(1-ss((t-K2-.8)/.6))
    if h > .02: el(T, x+335*s, y+kar(640, 30, h)*s, 1.2*s, rot=.40+.06*math.sin(t*2), poz='yassi', yen=SEH_R['kaf'], isik=1.3)
    eller(T, t, 'bos' if t < K2 or t > K2 else 'kilic', y=40)
    return kare_(k, T, t, res, topla_isik(bn, bosta(k, t, (1-g)*(1 if not mas else .0)+.35*(1-g)*s_)), .85, .96*g)
def _sonuk(T, k, a, yan=0.):
    """fener yerde: gece delikleri yanar (yan 1), sabah hepsi kara (yan 0)"""
    x, y, z = k.pr([88., 26., 392.]); s = k.f/z*86/640
    with T.yer(x-FX*s, y-(FY+318)*s, s):
        T.dol(elips(FX+10, FY+322, 190, 26), R('150a1c'), .02, .1, al=.7*a); T.dol(elips(FX, FY, 10), ALT, al=0); fener_govde(T, a, .9-.35*yan); D_ = tuple(kar(p_, q_, yan) for p_, q_ in ((22, 255), (14, 224), (10, 150))); D_ = R('%02x%02x%02x' % tuple(int(q_) for q_ in D_))
        for px, py, c, d in FP: T.dol(elips(px, py, (.7+3.1*c)*d*1.15), D_, .05, .1, .85*yan, .9*a)
        T.dol(elips(SON_DELIK[0], SON_DELIK[1]+22, 8.5), D_, .05, .1, .95*yan, a)
