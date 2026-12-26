"""E: ilk gece, elin gölgesi. F: kapıdaki baba."""
from sahne import *; from donus import *; from isik import _xx; import s_ab, s_cd
E1, E2, E3, E4, E5, E6, E7, E8, ES = [Z[f'E0{i}'][0] for i in range(1, 9)]+[AN['Eson']]; EV = AN['evet']; GO = sz('E01', 'Gece'); KA5 = sz('E05', 'kaldırdı'); SA5 = sz('E05', 'sabah'); GERI = sz('E08', 'sonra'); FARK = Z['A01'][0]-E4; DS0 = B['E']
def _kapak(t):
    """uykusuz göz: ağır ağır iner, yarıda birden açılır; hiç kapanmaz"""
    u = 0.
    for a, d, m in ((GO+.4, 1.75, .62), (GO+2.2, 1.65, .70), (E2-.95, 1.15, .42)):
        p = (t-a)/d
        if 0 < p < 1: u = max(u, m*(ss(p/.80) if p < .80 else 1-ss((p-.80)/.10)))
    return u
GLG = E5-.15; CNO = sz('E05', 'Cin'); CN0, CN1 = CNO-.28, CNO+.50; KPN = ES-1.05; CIZ0, CIZ1 = KPN+.02, ES-.30              # kın kapanır; çeliğin son çizgisi kapı aralığı olur
CZX, CZY = KLC+16., 950.
def cizgi_isik(t):
    """kapanan kından kalan parlak çizgi: önce kınla balçak arasında, sonra boydan boya kapı aralığı"""
    u = ss((t-CIZ0)/(CIZ1-CIZ0-.08)); a, b = kar(CZY-24, 86, u), kar(CZY+22, 968, u); w = kar(5, 3.4, u); x = kar(CZX, 960, u); return ekran_sekil([(x-w, b), (x-w*.6, a), (x+w*.6, a), (x+w, b)], (.95, .95, 1.) if u < .5 else (1., .94, .84), 1., 1.3, 26, 1.5)
def _cin5(p, kol=0., t=None): cin(p, 74, CN1 if t is None else t, 1., kol, 1., (0, -.9), bilek=.42)
def E(t):
    g = sabah(t, SA5-.1, 1.4); gir = ss((t-DS0)/1.2); k = kam(t, [(DS0, anahtar(DS0, s_cd.KD)), (E1+.1, dict(pitch=-3.5, f=.98, dz=-20, yaw=-3)), (GO-.3, dict(f=1.02)), (GO+1.0, dict(pitch=31, f=.96, yaw=2)), (E2-.4, dict(pitch=29.5, yaw=-1)), (E2+.7, dict(pitch=-6, yaw=-15, f=1.12, dz=0)), (E3-.1, dict(f=1.18, yaw=-16)), (E3+.8, dict(pitch=-6, yaw=-1, f=1.22, dz=6)), (EV+1.4, dict(f=1.38)), (E4+.6, dict(pitch=4.5, yaw=-4, f=.94, dz=-70)), (E5-.1, dict(f=.98)), (E5+.9, dict(pitch=14.2, yaw=1, f=.83, dz=-124)), (KA5+.4, dict(pitch=14.6)), (SA5-.5, dict(pitch=7.5, yaw=2, f=.92, dz=-100)), (SA5+.6, dict(pitch=6.5)), (E6-.5, dict(pitch=-5, yaw=-13, f=1.1, dz=0)), (E7-.1, dict(yaw=-14, f=1.16)), (E7+.7, dict(pitch=-6, yaw=-1, f=1.24, dz=6)), (E8-.3, dict(f=1.44, dz=12)), (E8+.8, dict(pitch=-13, f=1.12, dz=0)), (KPN, dict(pitch=-12, f=1.22))], .8)
    k0 = onay(t, EV, 2, 7.)
    if k0: k = kam(t, [(EV, dict(pitch=-6+k0, yaw=-1, f=kar(1.22, 1.38, ss((t-E3-.8)/(EV+.6-E3))), dz=6))], .8)
    T = Tuval(); res = ben = None; mas = E4-.6 < t < SA5+1.5; yuk = 150*(1-ss((t-DS0-.05)/1.3))
    kr_ = ss((t-E2+.5)/.9); one = ss((t-E6+.3)/.6)*(1-ss((t-E7-.4)/.8)); kardes(T, k, t, Y=DY-95*(1-kr_)+4*one-yuk, Z_=DZ_-26*one, gul=.55*one+.12*kr_, kas=.7*ss((t-E2)/.4)*(1-ss((t-E3)/.6))+.5*one, bak=(.5*kr_*(1-one), 0), isik=1.05, kirp=max(1-kr_, kirpma(t, 1.9, 4.3)))
    if not mas:
        if t < DS0+1.7:                                                   # iki yüz beneğe dağılır, fenerin delikleri tavana konar
            u = (t-DS0+.05)/.9
            if u < 1: p = Perde(); s_cd.fisilti(p, t); res = un(dusur(k, p), ss(u))
            w = np.clip((t-DS0-_h[:, 0]*.45)/1.2, 0, 1); w = (w*w*(3-2*w))[:, None]; th = _h[:, 2]*6.283+t*1.8; P = duvar(s_cd.FEN_P)[0]*(1-w)+BOS*w+np.stack([np.cos(th), np.sin(th), -.6*np.abs(np.sin(th))], -1)*30*np.sin(np.pi*w); ben = benek(k, P, 1.5, guc=ss((t-DS0+.05)/.3)*(.8+.2*np.sin(t*1.7+_h[:, 1]*20)))
        else: ben = bosta(k, t, 1-g)
    else:
        p = s_ab.ilk_masal(min(t+FARK, s_ab.BIR+1.1)); u = (t-E4+.9)/1.9; ben = topla(k, 'A', p, u, t) if t < E5 else None; a = p.al().copy(); b = None
        if t >= GLG and t < CN1:                                          # önce elin gölgesi büyür, sonra o gölge cin olur
            if t < CN0: b = levha(lambda q: _golge(q, t, 1., ss((t-GLG)/.95)))
            else: r = morf(*_hazir5('g', lambda q: _golge(q, CN0, 1., 1.), kapa=9), *_hazir5('c', _cin5), ss((t-CN0)/(CN1-CN0)), .3, .35); a = ustune(a, r); ben = topla_isik(ben, savrul(k, r[2], a.shape[1]/800., (t-CN0)/(CN1-CN0), t, 420))
        elif t >= CN1: b = levha(lambda q: _cin5(q, ss((t-KA5+.12)/.6), t))
        if b is not None: m = cv2.GaussianBlur((b.max(-1) > 3).astype(f32), (0, 0), .8)[..., None]*(ss((t-GLG)/.3) if t < CN0 else 1); a = (a*(1-m)+b*m).astype(np.uint8)
        res = un(dusur(k, a)*ss((u-.62)/.5), g)
    ku = ss((t-E4+.5)/.8); in_ = ss((t-SA5-.7)/1.3); gu = .15*ss((t-E3)/1.)+.55*ss((t-sz('E07', 'asıl'))/1.)*(1-.4*ss((t-E8)/1.)); x, y, s = kadin(T, k, t, Y=SY-yuk, kirp=0. if E3 < t < EV+1.5 else kirpma(t), gul=gu, kas=.35*ss((t-E3-.4)/.5)*(1-ss((t-E4)/.8)))
    if ku*(1-in_) > .01:
        if t < E5-.35: el(T, x-330*s, y+kar(640, -10, ku)*s, 1.2*s, rot=-.34+.07*math.sin(t*2.1), ayna=-1, poz='acik', yen=SEH_R['kaf'], isik=1.35)
        el_ = ss((t-E5+.45)/.55)
        if el_ > 0: el(T, x+335*s, y+(kar(600, -30, el_)+640*in_)*s, 1.25*s, rot=.10+_sal(t), poz='acik', yen=SEH_R['kaf'], isik=1.4)
    c_ = ss((t-E8-.2)/1.6)*(1-.82*ss((t-GERI+.1)/.6))*(1-ss((t-KPN+.28)/.28)); eller(T, t, y=kar(34, 26, gir)-190*ss((t-E8)/.9), cik=96*c_, bas=.4*ss((t-GERI+.3)/.3)*(1-ss((t-GERI-1.)/.5)), it=34*c_, isik=kar(.75, 1., gir))
    im = goz_kapagi(kare_(k, T, t, res, ben, kar(.38, .9, gir) if not mas else .75, g*.95), _kapak(t))
    if t > KPN-.1: im = soldur(im, .97*ss((t-CIZ0)/(CIZ1-CIZ0-.1))); im = perdele(im, cizgi_isik(t)*ss((t-KPN+.1)/.12))
    return im
_K5 = {}
def _hazir5(ad, f, **k):
    if ad not in _K5: a = levha(f); _K5[ad] = (a, kontur(a, **k))
    return _K5[ad]
def _sal(t): return .10*math.sin(t*2.2)
def _golge(p, t, al, buy=1.):
    """cinin yerinde aynı küçük elin duvara düşen büyük ışığı: parmaklar cinin saçıdır"""
    with p.yer(kar(118, 74, buy), kar(150, 330, buy), kar(.55, 2.35, buy), -_sal(t)), p.kat(.92*al):
        p.dol(egri([(-30, -128), (-22, -60), (22, -60), (30, -128)], True, .2), ((0, -128), (0, -60), TUR, AMB)); p.dol(egri([(-23, -66), (-30, -20), (-26, 14), (24, 16), (30, -16), (22, -66)], True), ((0, -60), (0, 20), AMB, SARI))
        for i, (a, h) in enumerate(((-.30, 62), (-.10, 72), (.08, 68), (.27, 52))): x = -20+i*13.4; q = uzuv([(x, 4), (x+math.sin(a)*h*.5, 10+h*.5), (x+math.sin(a)*h, 12+h)], [15, 13, 9]); p.dol(q, ((0, 0), (0, 80), SARI, AK)); p.cz([(x-4, 14+h*.42), (x+5+math.sin(a)*h*.4, 13+h*.42)], 1., KOY, al=.5)
        p.dol(uzuv([(22, -30), (42, -8), (54, 14)], [20, 15, 10]), ((20, -30), (54, 14), SARI, AK)); p.cz([(-26, -40), (0, -46), (25, -40)], 1.4, KOY, al=.6); p.cz([(-24, -8), (-4, -14), (18, 2)], 1.2, KOY, al=.5); p.cz([(-20, -2), (0, -2), (22, 8)], 1., KOY, al=.4)
# ------------------------------------------------------------------ F
F1, F2, FS = Z['F01'][0], Z['F02'][0], AN['Fson']; KEF = sz('F01', 'Kolunun'); DEM = sz('F02', 'demedi')
KZ0, KZ1 = FS-1.75, FS-.35                                            # bez kolundan kayar, açılır, bakışı kaplar
def bez_doku(t):
    """bakışı kaplayan keten: dokuma, yumuşak kıvrımlar (0..1)"""
    global _KT
    if _KT is None: g = lambda sx, sy, th: (lambda n: n/n.std())(cv2.GaussianBlur(np.random.default_rng(th).standard_normal((PH, PW)).astype(f32), (0, 0), sigmaX=max(.5, sx*OLC), sigmaY=max(.5, sy*OLC))); _KT = g(1., 26, 1)*.030+g(26, 1., 2)*.024, g(70, 420, 3)
    d, kv = _KT; w = 1-ss((t-KZ1+.35)/.9); return np.clip(.86+d+kv*.085*w+.05*w*np.sin(_xx/PW*17+t*2.2+kv*.8), 0, 1.1)[..., None]
_KT = None
def bez_isik(t):
    """gün ışığından geceye: keten kararır, odanın duvarı olur (bgr u8)"""
    n = ss((t-KZ1+.45)/.95); return (np.clip(bez_doku(t)*(1-n)**1.5*np.array([.86, .95, 1.], f32)*(1-.10*n), 0, 1)*255).astype(np.uint8)
def _bez_olcu(t, X, Y, z): u = np.clip((t-KZ0-.18)/(KZ1-KZ0-.18), 0, 1); return u, kar(X-52*z, 960, ss(u*1.5)), kar(66*z, 1240, ss(u)**1.35), kar(Y+158*z, -330, ss((u-.30)/.70))
def _bez_sinir(t, X, Y, z):
    """açılan kefen: iki ucundan tutulmuş çarşaf gibi önce aşağı dökülür, sonra yanlara ve yukarı gerilir (ekran birimi)"""
    u, a0, hw, ty = _bez_olcu(t, X, Y, z); e = math.sin(math.pi*min(1, u*1.02)); by = kar(Y+226*z, 1420, ss(u*2.4)); s = np.linspace(-1, 1, 44); d = np.linspace(0, 1, 30)
    ust = np.stack([a0+hw*s, ty+kar(6, 118, e)*(1-s**2)+9*e*np.sin(s*10+t*7)], -1); alt = np.stack([a0+hw*(1.0+.10*e)*s, by+24*e*np.sin(s*17-t*8)], -1)[::-1]; yan = lambda c, d: np.stack([a0+c*hw*(1+.10*e*d)+16*e*np.sin(d*8+t*6+c), kar(ty, by, d)], -1)
    return np.vstack([ust, yan(1, d)[1:-1], alt, yan(-1, d)[::-1][1:-1]])
def _bez_kivrim(t, X, Y, z):
    """dökülen kumaşın dikey kıvrımları: gerildikçe kaybolur"""
    u, a0, hw, ty = _bez_olcu(t, X, Y, z); q = (np.arange(PW)/OLC-a0)/hw; e = 1-ss((u-.45)/.55); k = np.cos(q*15+1.2*np.sin(q*4))*.6+np.cos(q*37+2)*.4; return (1-e*(.17+.17*k))[None, :, None].astype(f32)
def F(t):
    """sabah ışığında kapı aralığı; vezir, kolunun altında katlı bez. Kapı çeliğin çizgisinden açılır; bez kayıp bakışı kaplar, masalın duvarı olur"""
    ka = ss((t-CIZ1-.02)/1.35); isik_ = kar(.05, 1., ss((t-CIZ1-.05)/1.2)); b = anahtar(t, [(CIZ1, dict(z=.98, x=960, y=560)), (F1, dict(z=1.0)), (KEF-.3, dict(z=1.06)), (KEF+1.3, dict(z=1.62, x=930, y=560)), (F2-.6, dict(z=1.68)), (F2+.5, dict(z=1.40, x=950, y=500)), (KZ0, dict(z=1.50)), (KZ1, dict(z=1.56))]); sl = ss((t-CIZ1)/1.5); z = b['z']; X, Y = 960+(960-b['x'])*z+5*math.sin(t*.5)*sl, 540+(560-b['y'])*z+4*math.sin(t*.7)*sl
    s, c = _yuzey(); p = skia.Paint(); p.setShader(skia.GradientShader.MakeLinear([skia.Point(0, 0), skia.Point(0, 900)], [skia.Color(150, 160, 206), skia.Color(255, 206, 170)])); c.drawPaint(p); im = _dizi(s)*1.0
    T = Tuval()
    with T.yer(X, Y, z):                                                  # avlu duvarı, uzakta kemerler
        T.dol(egri([(-900, 60), (900, 40), (900, 460), (-900, 460)], True, .05), R('b99a8c'), .0, .62); T.cz([(-900, 62), (0, 52), (900, 42)], 12, R('8f6f66'), .9, .9, 0., .5); T.dol(egri([(-900, 330), (900, 330), (900, 700), (-900, 700)], True, .05), R('c7a892'), .0, .66)
    with Boya(T, X+155*z, Y+330*z, 1.9*z, 0., .42).ac() as q: agac(q, 0, 0, 1., t*.5)
    with Boya(T, X-190*z, Y+330*z, 1.45*z, 0., .40).ac() as q: agac(q, 0, 0, 1., t*.5+2)
    # vezir: ışığa karşı, koyu ama gözü ve bezi seçilir
    kay = ss((t-DEM-.25)/.35); kal = ss((t-DEM-.95)/.5); kd = 1+34*kay*(1-.72*kal)+1.5*math.sin(t*1.4); eg = kar(-.24, .02, ss((t-DEM-1.1)/1.2))
    with Boya(T, X, Y+420*z, 3.15*z, .16, .40).ac() as q: adam(q, 0, 0, 1., 1, t, 0, 0, rk={**VEZ, 'kaf': (R('3a2a5e'), R('58407e'))}, baslik='kavuk', sakal='uzun', kefen=kd if t < KZ0+.24 else False, bas_eg=eg, goz=kar(.35, 1., ss((t-DEM-1.1)/.8)), kol1=[(16, 118), (31, 92), (kar(20, 4, kay*(1-.3*kal)), kar(70, 60, kay))], kol2=[(-16, 118), (-38, 96), (kar(-30, -24, kay), 82)])
    with T.yer(X, Y, z):
        ic = egri([(-250, 430), (-250, -170), (-232, -290), (-150, -390), (0, -450), (150, -390), (232, -290), (250, -170), (250, 430)], False, .5); ic.close(); d = skia.Path(); d.addRect(skia.Rect(-2200, -1500, 2200, 430)); q = skia.Op(d, ic, skia.PathOp.kDifference_PathOp); T.dol(q, R('6a6058'), .1, ((-250, 0), (250, 0), .20, .24) if False else .22, .1); T.dol(egri([(-2200, 428), (2200, 428), (2200, 1300), (-2200, 1300)], True, .02), R('4a2c40'), .08, .26); T.dol(egri([(-250, 430), (250, 430), (470, 900), (-470, 900)], True, .03), R('8a6a70'), .1, .75, al=.75)
        K = [(-250, 430), (-250, -170), (-232, -290), (-150, -390), (0, -450), (150, -390), (232, -290), (250, -170), (250, 430)]; T.cz(K, 34, R('1f4a66'), .95, .95, .1, .5); T.cz([(x*1.07, y*1.045+(20 if y > 0 else 0)) for x, y in K], 7, ALT, .9, .9, .1, .6); T.cz([(x*.94, y*.965) for x, y in K], 5, ALT, .9, .9, .1, .8)
        for a in (-1, 1):                                                 # kapı kanatları: kapalıdan açığa döner
            ac_ = kr([(250, 440), (250, 120), (250, -170), (232, -290), (150, -390), (1.6, -452), (1.6, 60), (1.6, 436)], [(262, 440), (262, 120), (262, -170), (286, -286), (366, -384), (522, -436), (522, 60), (520, 520)], ka); q = egri([(a*x, y) for x, y in ac_], True, .16); T.dol(q, R('5a3424'), .1, .16+.18*ka)
            m_ = lambda x, y, f: (a*kar(250-(x-262)/260*248, x, ka), y); T.cz([m_(280, 420, 0), m_(280, -166, 0), m_(302, -276, 0), m_(376, -366, 0), m_(504, -418, 0), m_(506, -200, 0), m_(505, 420, 0)], 5, ALT, .9, .9, .1, .4); [T.dol(egri([m_(392, y0-46, 0), m_(432, y0+2, 0), m_(392, y0+50, 0), m_(352, y0+2, 0)], True, .02), R('7a4a2c'), .1, .42) for y0 in (-180, -20, 140, 300)]
    im = uzerine(im, T, .3, .95, .6, t); im = im+yay_buyuk(np.maximum(0, im-.35), 40)*.30; T = Tuval(); eller(T, t, y=kar(-162, 20, ss((t-CIZ1-.1)/1.3)), isik=.9)
    im = im*isik_
    im = bitir(im, t); u = 1-ss((t-CIZ1-.05)/.5); im = perdele(im, cizgi_isik(min(t, CIZ1))*u) if u > 0 else im
    if t > KZ0+.18: m = poli(_bez_sinir(t, X, Y, z), 1.6); go = cv2.GaussianBlur(np.roll(m[..., 0], (int(26*OLC), int(10*OLC)), (0, 1)), (0, 0), 24*OLC)[..., None]; im = np.clip(im.astype(f32)*(1-.45*go*(1-m))*(1-m)+bez_isik(t).astype(f32)*_bez_kivrim(t, X, Y, z)*m, 0, 255).astype(np.uint8)
    return el_ustu(im, T, t, isik_, .3, .95*(1-ss((t-KZ1+.45)/.95)))
def el_ustu(im, T, t, isik_=1., fener=.8, gun=0.):
    """bitmiş karenin üstüne kralın elleri: her dönüşümde yerinde kalırlar"""
    a, l = T.al(); m = a[..., 3]; ys = np.nonzero(m.any(1))[0]
    if not len(ys): return im
    y0 = max(0, ys[0]-20); f = bitir(uzerine(np.zeros((PH, PW, 3), f32), T, fener, gun, .6, t)*isik_, t); al = cv2.GaussianBlur(cv2.remap(m, KAYX, KAYY, cv2.INTER_LINEAR), (0, 0), .4).astype(f32)[..., None]/255; o = im.copy(); o[y0:] = (im[y0:]*(1-al[y0:])+f[y0:]*al[y0:]).astype(np.uint8); return o
