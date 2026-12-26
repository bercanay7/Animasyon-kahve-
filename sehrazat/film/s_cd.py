"""C: şehir, sönen pencereler. D: vezirin evi, ışıktan çizilen baba ve iki kız.
C'de kesme yok: kadının dış çizgisi -> kralın penceresi; duvardaki benekler -> şehrin ışıkları; sönen her pencere -> kıvılcım -> bir sonraki pencere -> gökte satır; kalan ışıklar -> yoldaki fenerler; son pencere -> vezir"""
from sahne import *; from donus import *; import s_ab
C0, C2, C3, C4, CS = B['C'], Z['C02'][0], Z['C03'][0], Z['C04'][0], AN['Cson']; SAO = sz('C01', 'öldürttü')+.12
D1, D2, D3, D4, D5, D6, DS = [Z[f'D0{i}'][0] for i in range(1, 7)]+[AN['Dson']]; VZ = dict(rk=VEZ, baslik='kavuk', sakal='uzun'); Y0 = 78.; BOY = 1.42; CX = -200.; VX = 170.; GX = 130.
YAL, KIZ, KOR, VAZ, YAO, BUR = sz('D04', 'yalvardı'), sz('D04', 'kızdı'), sz('D04', 'korkuttu'), sz('D04', 'vazgeçmedi'), sz('D04', 'Ya'), sz('D04', 'burada'); ACI = sz('D05', 'unutmadığı'); PLN = sz('D05', 'planı')
W0 = sz('B03', 'Baştan')-.12; W1 = W0+1.9; SNR = sz('C01', 'Sonra'); ALD = sz('C01', 'aldattığını'); EVL = sz('C02', 'evlendi'); SBH = sz('C02', 'her', 1); ADI = sz('C03', 'O'); YOK = sz('C03', 'yok')
_sec = [46, 36, 448, 86]; KIR = [sz('C02', 'öldürttü')+.10, sz('C02', 'Ölen')+.42, sz('C02', 'düşünüyordu')+.05, C3-.10]    # dört kız, dört pencere; aralar kısalır
_r = np.random.default_rng(5); _KV = _r.uniform(0, 1, (N_K, 4)); _d = np.hypot(*(PK[:, :2]-PK[_sec[3], :2]).T*np.array([[1.], [1.6]])); _d = _d/_d.max(); SON_AN = C3+.42+2.0*_d**.8+_KV[:, 0]*.22; SON_AN[_sec] = KIR; KIR2 = [C3+.45+.26*i for i in range(9)]      # bin pencere: son kızdan dışa yayılan dalga
GIT = C4+.2+_r.uniform(0, 1, len(PB))*(Z['C04'][1]-C4-1.3); UC = _r.uniform(.9, 1.5, len(PB))
def yanan(t): return np.clip((SON_AN-t)/.14, 0, 1)
def _satirlar():
    """sönen ışıkların gökte dizildiği satırlar: okunmayan, yalnız yazı gibi duran beş sıra"""
    r = np.random.default_rng(12); L = []; w_ = [320, 420, 480, 500, 300]; y_ = [84, 130, 176, 222, 268]; top_ = sum(w_)
    for y, w in zip(y_, w_):
        x = 960-(w if w != 300 else 480); son = 960+(w if w != 300 else 120)
        while x < son-26: k = min(son-x, r.uniform(38, 118)); m = max(4, int(k/5.4)); [L.append((x+k*i/m, y+7*math.sin(i*1.25+r.uniform(-.2, .2)+x)*(.4+.6*math.sin(i*.6+x)))) for i in range(m)]; x += k+17
    L = np.array(L); i = np.linspace(0, len(L)-1, N_K).round().astype(int); return L[i]
_ST = _satirlar(); _o = np.empty(N_K, int); _o[np.lexsort((PK[:, 0],))] = np.lexsort((_ST[:, 0],)); ST = _ST[_o]
def kivilcim(t, z):
    """sönen pencerenin ışığı göğe çıkar, satır olur; "yok" sözünde satır silinir -> (x, y, boy, güç)"""
    if t < SON_AN[_sec[3]]-.1 or t > YOK+1.2: return []
    u = np.clip((t-SON_AN)/(1.15+.35*_KV[:, 1]), 0, 1); w = u*u*(3-2*u); x = PK[:, 0]*(1-w)+ST[:, 0]*w+46*np.sin(np.pi*w)*(_KV[:, 2]-.5)*2; y = PK[:, 1]*(1-w)+ST[:, 1]*w-30*np.sin(np.pi*w); sil = np.clip((t-(YOK-.42+(ST[:, 0]-480)/960*.62+_KV[:, 3]*.08))/.42, 0, 1); y = y+46*sil*sil; g = np.where(t > SON_AN, np.minimum(1, u*8), 0)*(.8+.2*np.sin(t*5+_KV[:, 3]*30))*(1-sil)
    return [(a, b, (2.3+.2*c)/max(1, z*.6), d) for a, b, c, d in zip(x, y, w, g) if d > .02]
def _goc(t):
    """kaçan ailelerin ışığı: pencereden çıkar, yolun başına süzülür"""
    u = (t-GIT)/UC; return [(kar(x, YOLU[0][0], e), kar(y, YOLU[0][1]-5, e)-34*math.sin(math.pi*e), kar(3.2, 3.4, e), min(1, w*8)*.95) for (x, y, b), w in zip(PB, u) if 0 < w < 1 for e in (ss(w),)]
def _kam_d(t): return kam(t, [(D1-1., dict(pitch=9.5, dz=-40, f=1.02, yaw=0)), (D1+4.5, dict(yaw=2, f=1.06)), (D2-.2, dict(yaw=1, f=1.06)), (D2+1.6, dict(yaw=-5, f=1.06)), (D3, dict(yaw=-4, f=1.12)), (D4-.3, dict(yaw=1, f=1.18)), (KIZ-.2, dict(yaw=4, f=1.16)), (KIZ+.6, dict(yaw=5, pitch=12.5, f=1.0)), (KOR+.5, dict(yaw=7, pitch=11, f=1.06)), (YAO-.1, dict(yaw=9, f=1.14)), (YAO+1.4, dict(yaw=11, pitch=11.5, f=1.6)), (D5-.4, dict(f=1.7)), (D5+.9, dict(yaw=6, pitch=11.5, f=1.0)), (ACI+.5, dict(f=1.06)), (PLN, dict(pitch=12, yaw=11, f=1.7)), (D6-.3, dict(f=1.85)), (D6+.7, dict(pitch=11.2, f=1.14, yaw=0)), (DS-1.3, dict(f=1.24)), (DS+.3, dict(f=1.8))], .8)
PEN_D = .918, 60+150*.918                                              # vezirin penceresi odanın duvarında: cm/birim, taban
def _son_durak():
    """C'nin son penceresi, D'nin duvarındaki pencereyle aynı yerde ve boyda dursun"""
    k = _kam_d(CS+.15); a, b = k.pr(duvar(np.array([[0., PEN_D[1]], [100., PEN_D[1]]]))[0])[:, :2]; z = (b[0]-a[0])*PEN_D[0]/VEV[2]; return VEV[0]-(a[0]-960)/z, VEV[1]-(a[1]-540)/z, math.log(z)-.10
_HK = np.random.default_rng(23).uniform(0, 1, (130, 5))
def halk(t):
    """sevilen kral: şehir fenerlerini alıp pencerenin altına gelir; "Sonra" sözünde ışıklar çekilir"""
    if not W1-.3 < t < SNR+1.2: return []
    O = []
    for a, b, c, e, f in _HK:
        t0 = W1-.3+1.5*a; u = min(1., max(0., (t-t0)/(1.7+.7*b))); g = min(1, u*7)*(1-ss((t-SNR-.05-.55*e)/.35))
        if g > .02: w = ss(u); x0, x1 = 420+1080*c, 320+1280*((c*.55+f*.45)); O.append((kar(x0, x1, w)+7*math.sin(u*9+a*20), kar(640+150*b, 838+74*e, w)-2.2*abs(math.sin(t*5.5+b*20)), kar(2., 3.6+3.2*e, w), g*(.85+.15*math.sin(t*3+a*30))))
    return O
# ---- yolculuk: durak durak; arada geri çekilip ötekine süzülen tek bakış
_pc = lambda i, z: (PK[i, 0], PK[i, 1]-PK[i, 2]*.2, z)
YOL_ = [(W0, SNR+.05, 960, 540, 0., 0.), (SNR+1.75, SAO+.32, SARAY[0], SARAY[1]-3, 2.62, 0.), (C2+1.0, KIR[0]+.16, *_pc(_sec[0], 3.50), 1.5), (KIR[1]-.42, KIR[1]+.12, *_pc(_sec[1], 3.50), .55), (KIR[2]-.42, KIR[2]+.12, *_pc(_sec[2], 3.50), .5), (KIR[3]-.40, KIR[3]+.10, *_pc(_sec[3], 3.50), .45), (C3+1.85, C4-.05, 960, 452, .20, 0.), (C4+1.7, CS-2.0, 1385, 440, .46, 0.), (CS+.10, CS+3, *_son_durak(), 0.)]
_g = np.linspace(0, 1, 81)
def bakis(t):
    for i, d in enumerate(YOL_):
        if t <= d[1] or i == len(YOL_)-1: v = min(1., max(0., (t-d[0])/(d[1]-d[0]))); return d[2], d[3], d[4]+(.10 if d[4] > 2 else .025)*v
        n = YOL_[i+1]
        if t < n[0]:
            e = d[4]+(.10 if d[4] > 2 else .025); zl = e+(n[4]-e)*_g*_g*(3-2*_g)-n[5]*np.sin(np.pi*_g)**2; h = (_g*(1-_g))**1.5/np.exp(zl); h = np.r_[0, np.cumsum((h[1:]+h[:-1])/2)]; h /= h[-1]; u = (t-d[1])/(n[0]-d[1]); q = np.interp(u, _g, h); return kar(d[2], n[2], q), kar(d[3], n[3], q), float(np.interp(u, _g, zl))
# ---- yakından pencere
class _Isik(Perde):
    def __init__(s, c, q): s.C, s.q, s.B = c, q, []
SAC = R('43190f')
TEN2 = R('d98f58')
def _yuz(p, x, y, s, eg=0., goz=0., bak=0., ten=TEN2, agiz=0., sac=SAC, bant=SARI, orta=0.):
    """pencerelik yakın yüz; goz 0 inik, 1 açık. orta: örgü mü düz mü"""
    with p.yer(x, y, s, eg):
        p.dol(egri([(-40, -58), (-46, -6), (-40, 34), (-22, 56), (4, 60), (28, 50), (42, 22), (45, -14), (40, -58), (20, -30), (-20, -30)], True), sac); p.dol(uzuv([(0, -54), (1, -28)], [22, 20]), ((-10, -50), (12, -30), R('b9683c'), ten)); yz = egri([(-29, 14), (-29, -8), (-20, -28), (-4, -39), (6, -39), (21, -27), (30, -7), (30, 16), (18, 36), (-16, 36)], True); p.dol(yz, ((-34, -10), (30, 20), ten, R('ffdfae')))
        with p.icinde(yz): [p.dol(elips(c*19, -13, 9, 6), MERC, .30, 3) for c in (-1, 1)]
        for c in (-1, 1):
            X = 13.5*c+bak*1.5; p.cz([(X-8.5, 12.5+c*1.), (X, 15.8), (X+8.5, 12.5-c*1.)], 2.6, KOY, .2, .2)
            if goz > .3: p.dol(egri([(X-8, 1.5), (X, 6*goz), (X+8, 1.5), (X, -3.4)], True), AK); p.dol(elips(X+bak*2.4, 1.3, 3.6), KOY)
            p.cz([(X-9, 1.2), (X, (5.5*goz if goz > .3 else -3.4)), (X+9, 1.2)], 2.8, KOY, .3, .3)
        p.cz([(3, 6), (6.5, -9), (1, -11.5)], 1.8, R('a5552e')); p.dol(egri([(-8, -22), (-3, -19.5), (0, -20.5), (3, -19.5), (8, -22), (0, -26-3*agiz)], True), MERC); agiz > .1 and p.dol(elips(0, -22.5, 3.2*agiz, 2.6*agiz), KOY)
        p.dol(egri([(-34, 6), (-33, 30), (-18, 49), (2, 52), (22, 47), (34, 27), (34, 6), (24, 27), (3, 38), (-20, 30)], True), sac); p.cz([(-35, 25), (-18, 43), (3, 47), (23, 41), (36, 22)], 5, bant, .7, .7)
_REN = ((LACI, TURK, SARI), (NARC, MERC, AK), (YESK, YES, AMB), (R('5d2a4a'), PEM, SARI))
def _kol(p, L, r, w=(27, 23, 15)): p.dol(uzuv(L, list(w)), ((L[0][0], L[0][1]), (L[2][0], L[2][1]), r[0], r[1])); p.dol(elips(L[2][0], L[2][1], 9.5, 10.5), TEN2)
def pencere_kizi(p, i, t, a):
    """dört pencere, dört kız: saçını tarayan, okuyan, mum üfleyen, yıldızlara bakan. Birim: pencerenin yarı eni 100"""
    p.C.translate(0, -12); p.C.scale(1.13, 1.13); r = _REN[i]; n = .5+.5*math.sin(t*1.5+i); gv = lambda x=0: p.dol(egri([(x-104, -170), (x-84, -88), (x-54, -56), (x-20, -40), (x+20, -40), (x+54, -56), (x+84, -88), (x+104, -170)], True, .3), ((-80, -160), (60, -40), r[0], r[1])); yk = lambda x=0: p.cz([(x-26, -42), (x-8, -60), (x+2, -64), (x+12, -60), (x+28, -42)], 5, r[2], .5, .5)
    if i == 0:                                                            # tarak saçın ucuna iner, başa döner; "evlendi" sözünde kırmızı duvak iner
        c = (t*.62) % 1.; y = kar(46, -96, ss(c/.72)) if c < .72 else kar(-96, 46, ss((c-.72)/.28)); p.dol(egri([(16, 44), (50, 24), (60, -34), (56, -118), (34, -140), (22, -60)], True), SAC); gv(); yk(); _yuz(p, -4, 34, 1.12, -.10, 0.); p.dol(egri([(22, 60), (46, 34), (56, -30), (52, -118), (36, -136), (30, -40), (34, 10)], True), SAC); [p.cz([(34+d, 40), (46+d*.6, -20), (42+d*.5, -124)], 1.8, R('8a4a2a'), .2, .2) for d in (-5, 1, 7)]; _kol(p, [(66, -92), (98, y*.45-46), (58, y)], r); p.dol(egri([(30, y-6), (60, y-6), (60, y+3), (30, y+3)], True, .1), SARI); [p.cz([(33+4.4*k, y-4), (33+4.4*k, y-15)], 1.7, SARI, .8, .8) for k in range(6)]
        dv = ss((t-EVL+.15)/.9)
        if dv > 0:
            y = kar(128, -78, dv); e = [(-120, y-4), (-66, y+5), (-32, y-7), (0, y+1), (32, y-7), (66, y+5), (120, y-4)]; h = egri(e); h.lineTo(120, 240); h.lineTo(-120, 240); h.close(); q = egri([(-74, -130), (-68, 30), (-48, 92), (-4, 112), (42, 92), (64, 30), (72, -130)], False, .5); q.close(); hw = np.interp(y, [-130, 30, 92, 112], [74, 68, 48, 0])
            with p.icinde(h): p.dol(q, ((0, 110), (0, -80), R('d0342a'), R('8e1a1c')), .80)
            hw > 6 and p.cz([(-hw-2, y+4), (-hw*.5, y-7), (-2, y+1), (hw*.48, y-7), (hw-3, y+4)], 6, SARI, .7, .7)
    elif i == 1:                                                          # kitap; sayfanın ışığı yüzüne vurur
        gv(); yk(); _yuz(p, 0, 30, 1.12, .05*math.sin(t), 0.); [p.dol(egri([(0, -118), (d*36, -104), (d*74, -112), (d*78, -58), (d*38, -50), (0, -66)], True, .3), ((0, -100), (d*70, -80), R('ffe2a6'), AK)) for d in (-1, 1)]; [p.cz([(d*(14+6*(k == 2)), -74-k*10), (d*(62-9*(k % 2)), -67-k*10)], 2.4, R('9a5a30'), .8, .8) for d in (-1, 1) for k in range(4)]; p.cz([(0, -64), (0, -120)], 3, NARC, .8, .8); [p.dol(elips(d*70, -112, 12, 10), TEN2) for d in (-1, 1)]
    elif i == 2:                                                          # mumu üfler
        uf = ss((t-a+.42)/.22); gv(-14); yk(-14); _yuz(p, -16+12*uf, 32-3*uf, 1.10, -.12*uf, 0. if uf > .3 else .8, .8, agiz=uf); p.dol(egri([(46, -170), (46, -66), (66, -66), (66, -170)], True, .1), ((46, -100), (66, -100), AK, SARI)); al_ = 1-ss((t-a+.18)/.16); eg = 16*uf; q = egri([(56, -62), (47, -48), (50+eg*.5, -30), (57+eg, -8+4*math.sin(t*17)), (63+eg*.6, -30), (65, -48)], True); p.dol(elips(57, -36, 52), AMB, .55*al_, 18); p.dol(q, ((56, -62), (56, -8), AK, SARI), al_); _kol(p, [(-74, -104), (-34, -146), (40, -122)], r)
    else:                                                                 # çenesi avucunda, yıldızlara bakar
        p.dol(egri([(-104, -170), (-80, -96), (-46, -70), (46, -70), (80, -96), (104, -170)], True, .3), ((-80, -160), (60, -60), r[0], r[1])); _yuz(p, 0, 22+2*n, 1.16, -.06, 1.05, 1., bant=TURK); [_kol(p, [(d*88, -150), (d*70, -112), (d*31, -30)], r) for d in (-1, 1)]
def _golge(p, t):
    """sarayın penceresi: perdede iki gölge. Kral kimseyi görmez, yalnız gölge görür"""
    G = R('4a1a10'); y = ss((t-ALD+.9)/1.1); n = 1.2*math.sin(t*1.1)
    for d in (-1, 1):
        with p.yer(d*kar(96, 45, y), n*d, 1.02, -.10*d*y, -d):
            p.dol(egri([(-86, -190), (-70, -96), (-40, -62), (-14, -48), (12, -56), (30, -96), (34, -190)], True, .35), G); p.dol(egri([(-16, -58), (-20, -10), (-26, 14), (-16, 40), (6, 47), (25, 36), (29, 20), (28, 9), (36, -3), (29, -7), (30, -14), (24, -29), (10, -34), (8, -58)], True, .4), G)
            if d < 0: p.dol(egri([(-34, 14), (-30, 46), (-4, 66), (24, 54), (34, 28), (14, 34), (-10, 30)], True), G); p.dol(elips(2, 62, 8, 9), G)
            else: p.dol(egri([(14, 48), (-6, 56), (-30, 40), (-46, -24), (-60, -110), (-24, -120), (-10, -40)], True), G); p.cz([(-26, 34), (-6, 50), (20, 42)], 4, AMB, .7, .7)
_PC = lambda: egri([(-100, -150), (-100, 40), (-94, 92), (-62, 140), (0, 190), (62, 140), (94, 92), (100, 40), (100, -150)], False, .35)
def _pencere_ici(p, q, t): p.dol(q, ('o', (0, 70), 250, R('ffc468'), R('a8431a'))); [p.cz([(d*(104-i*13), 200), (d*(92-i*12+3*math.sin(t*.9+i)), 40), (d*(100-i*9), -160)], 13, (NARC, R('8e2a22'))[i % 2], .9, .9) for d in (-1, 1) for i in range(3)]
def yakin(im, t, bk, yer, a, ciz):
    """yakındayken pencerenin içi: figür, ışık, göz gibi kapanan kapaklar. Kapanınca ışık bir kıvılcıma toplanır"""
    cx, cy, zl = bk; z = math.exp(zl); w = ss((zl-1.0)/.9)
    if w <= 0: return im
    x, y, b = yer; X, Y = (x-cx)*z+960, (y-cy)*z+540; S = b*z/100
    if not (-300*S < X < 1920+300*S and -300*S < Y < 1080+300*S): return im
    n = ss((t-a+.30)/.36); s, c = _yuzey(); p = _Isik(c, S*OLC); c.translate(X, Y); c.scale(S, -S); q = _PC(); q.close()
    if n < 1:
        with p.icinde(q):
            _pencere_ici(p, q, t); ciz(p, t); K = R('000000'); o = 14-10*n; g = n*1.02
            if n > 0: u_, v_ = kar(210, o, g), kar(-170, o, g); p.dol(egri([(-130, 230), (-130, kar(150, o, g)), (-60, kar(u_-6, o-1, n)), (0, u_-(4*(1-n))), (60, kar(u_-6, o-1, n)), (130, kar(150, o, g)), (130, 230)], True, .3), K); p.dol(egri([(-130, -190), (-130, kar(-150, o, g)), (0, v_), (130, kar(-150, o, g)), (130, -190)], True, .3), K)
    I = _dizi(s); s2, c2 = _yuzey(); c2.translate(X, Y); c2.scale(S, -S); c2.drawPath(q, skia.Paint(AntiAlias=True, Color=0xFFFFFFFF)); m = _dizi(s2)[..., :1]*w; f = 1-.0*n
    return im*(1-m)+(I*.92*m+(yay_buyuk(I, 14)*.22+yay_buyuk(I, 70)*.50)*w)*f
def _tas(bk, yer, gun):
    """yakındaki duvar: taş sıraları, pencere kemeri, eşik (boyanmış katta)"""
    def f(c):
        w = ss((bk[2]-1.2)/.9)
        if w <= 0: return
        x, y, b = yer; c.save(); c.translate(x, y); c.scale(b/100, -b/100); r = np.random.default_rng(int(x)); F = lambda k, g=1.: skia.Color(*(int(min(255, kar(p, q, gun)*k)) for p, q in zip((40, 50, 88), (206, 160, 140))), int(255*w*g)); P = lambda q, col: c.drawPath(q, skia.Paint(AntiAlias=True, Color=col))
        for j in range(13):
            X = -420-r.uniform(0, 60)
            while X < 420:
                g = r.uniform(70, 130); so = 1-ss((math.hypot(X+g/2, (-300+j*55)*1.1)-130)/280); so > .02 and c.drawRRect(skia.RRect.MakeRectXY(skia.Rect(X+2, -330+j*55+2, X+g-2, -330+j*55+53), 6, 6), skia.Paint(AntiAlias=True, Color=F(.92+r.uniform(-.16, .20), so*.8))); X += g
        for q, k in ((egri([(-132, -160), (-132, 46), (-122, 108), (-82, 166), (0, 226), (82, 166), (122, 108), (132, 46), (132, -160)], True, .35), 1.25), (egri([(-112, -160), (-112, 42), (-105, 97), (-70, 149), (0, 202), (70, 149), (105, 97), (112, 42), (112, -160)], True, .35), .55), (egri([(-150, -186), (150, -186), (150, -150), (-150, -150)], True, .05), 1.45), (egri([(-140, -204), (140, -204), (140, -186), (-140, -186)], True, .05), .5)): P(q, F(k))
        c.restore()
    return f
def _yolcu(t):
    """sönen pencereden çıkıp bir sonrakine giden kıvılcım"""
    D_ = [(SAO+.10, YOL_[2][0]-.30, SARAY, PK[_sec[0]])]+[(KIR[i]+.04, YOL_[3+i][0]-.05, PK[_sec[i]], PK[_sec[i+1]]) for i in range(3)]; O = []
    for a, b, p, q in D_:
        for i in range(14):
            u = (t-.022*i-a)/(b-a)
            if 0 < u < 1: e = ss(u); L = np.hypot(q[0]-p[0], q[1]-p[1]); O.append((kar(p[0], q[0], e), kar(p[1], q[1], e)-L*.16*math.sin(math.pi*e), 1-.06*i, min(1, u*9)*(1-ss((u-.90)/.1))*(1-i/14)**1.3))
    return O
def _sehir_kare(t):
    x, y, zl = bk = bakis(t); z = math.exp(zl); u = (t-W0-.25)/1.35; k_ = yanan(t); kv_ = kivilcim(t, z)
    if u < 1.3:                                                           # duvardaki benekler pencerelere konar
        S = s_ab._kam_b(t).pr(BOS)[:N_K, :2]; w = np.clip(u*1.5-_KV[:, 0]*.5, 0, 1); w = w*w*(3-2*w); q = _ESB; S = (S[q]-(960, 540))/z+(x, y); P_ = S*(1-w[:, None])+PK[:, :2]*w[:, None]; k_ = k_*np.clip((w-.9)/.1, 0, 1); kv_ = [(a, b, 2.4, .9*(1-ss((c-.92)/.08))) for (a, b), c in zip(P_, w) if c < 1]
    kv = np.clip((t-GIT-UC)/4.2, 0, 1); kv = kv[kv > 0]; sf = ss((t-SBH)/.9)*(1-ss((t-KIR[0]-.05)/.5))*.42+sum(.20*math.exp(-((t-a-.02)/.17)**2) for a in KIR[1:]); ya = ss((zl-1.0)/.9); ic = [(SARAY, SAO, _golge)]+[(PK[j], a, (lambda i, a: lambda p, t: pencere_kizi(p, i, t, a))(i, a)) for i, (j, a) in enumerate(zip(_sec, KIR))]; yer = min(ic, key=lambda q: np.hypot(q[0][0]-x, q[0][1]-y)) if t < C3+2.2 else None
    k_ = k_*(1-.97*ya) if t < C3+2.2 else k_; k_ = k_.copy()
    if t < C3+.6: k_[_sec] *= 1-ya
    sn = ss((t-W1-.1)/1.6)*(1-ss((t-SNR+.2)/1.5)); vz = 1-ya if t > C4 else 1.
    im = sehir(t, k_, np.clip((GIT-t)/.4, 0, 1)*(1-.97*ya)*(ss((u-.7)/.5) if u < 1.3 else 1), saray=float(np.clip((SAO-t)/.12, 0, 1))*(1-ya)*(ss((u-.8)/.4) if u < 1.3 else 1), vezir=(ss((u-.8)/.4) if u < 1.3 else 1)*vz, kervan=kv if len(kv) else None, bak=(x+4*math.sin(t*.5)/z, y+3*math.sin(t*.7)/z, z), kivil=kv_+_goc(t)+halk(t), senlik=sn, gun=float(sf), ek0=_tas(bk, yer[0], sf) if yer else (_tas(bk, VEV, 0.) if t > CS-2 else None)); bk2 = (x+4*math.sin(t*.5)/z, y+3*math.sin(t*.7)/z, zl)
    if yer: im = yakin(im, t, bk2, *yer)
    elif t > CS-2: im = yakin(im, t, bk2, VEV, CS+9, _vez_golge)
    O = _yolcu(t)
    if O:
        s, c = _yuzey()
        for a, b, r, g in O: c.drawCircle((a-bk2[0])*z+960, (b-bk2[1])*z+540, 7.5*r, skia.Paint(AntiAlias=True, Color=skia.Color(255, 206, 128, int(255*g))))
        I = _dizi(s); im = im+I*2.4+yay_buyuk(I, 12)*3.2+yay_buyuk(I, 46)*2.4
    return im, zl
def _vez_golge(p, t): pass
_ESB = np.argsort(s_ab._kam_b(W0).pr(BOS)[:N_K, 0])[np.argsort(np.argsort(PK[:, 0]))]
_IC = [(-690, 520), (-700, 60), (-690, -190), (-560, -400), (-300, -540), (0, -640), (300, -540), (560, -400), (690, -190), (700, 60), (690, 520)]
def C(t):
    im, zl = _sehir_kare(t); T = Tuval(); c = math.exp(.8*zl); c < 2.4 and cerceve(T, c, isik=.9); eller(T, t, 'diz', y=-34+330*ss((zl-.10)/.9)+330*(1-ss((t-W1+.35)/.9)), isik=.62); im = bitir(uzerine(im, T, .62, t=t), t)
    if t >= W1: return im
    u = (t-W0)/(W1-W0); a = s_ab.B_(t, 330*ss(u/.5)); P0 = s_ab.kadin_cizgi(t); q = egri(_IC); P1 = np.vstack([ornek(q, 180), np.stack([np.linspace(690, -690, 40), np.full(40, 700)], -1)]); P1 = yonlu(donus_esit(P1+(960, 540), len(P0))); P1 = hizala(P0, P1); w = ss((u-.12)/.80)**1.25; M = P0*(1-w)+P1*w; ic = ss((u-.06)/.34); dis = ss((u-.62)/.38); m = poli(M, 1.4); f = lambda x: x.astype(f32)
    r = (f(a)*(1-dis)+f(im)*dis)*(1-m)+(f(a)*(1-ic)+f(im)*ic)*m; g = ss(u/.12)*(1-ss((u-.72)/.28)); return perdele(np.clip(r, 0, 255).astype(np.uint8), ekran_cizgi(M, kar(4, 26, w), (1., .74, .34), g))
# ------------------------------------------------------------------ D
def _ev_isik(p, x, y, s, al):
    """vezirin evi: ışıktan çizgilerle kapı ve pencere"""
    with p.yer(x, y, s), p.kat(al):
        for q in ([(-120, 0), (-120, 150), (-60, 170), (0, 205), (60, 170), (120, 150), (120, 0)],): p.cz(q, 5, AMB, .8, .8)
        d = egri([(-34, 0), (-34, 66), (-22, 92), (0, 106), (22, 92), (34, 66), (34, 0)], False, .5); d.close(); p.dol(d, ((0, 0), (0, 106), SARI, AMB), .85)
        for a in (-76, 76): w = egri([(a-14, 70), (a-14, 96), (a, 114), (a+14, 96), (a+14, 70)], False, .5); w.close(); p.dol(w, SARI)
_KIT = [(x, 96+r_*66, w, h, c) for r_ in range(4) for x, w, h, c in (lambda g: [(-385+i*25.5+g.uniform(-2, 2), g.uniform(15, 22), g.uniform(36, 54), int(g.integers(0, 6))) for i in range(31)])(np.random.default_rng(40+r_))]
def raf(p, t, al, acil):
    """bin kitaplık raflar; acil 0..1: kitaplar tek tek açılır, içleri ışır"""
    C_ = (NARC, TUR, LACI, YESK, AMB, R('5d2a4a'))
    with p.kat(al):
        for r_ in range(5): p.cz([(-398, 92+r_*66), (0, 91+r_*66), (398, 92+r_*66)], 4.4, AMB, .9, .9, al=.7)
        for i, (x, y, w, h, c) in enumerate(_KIT):
            g = ss(acil*2.2-(i*37 % 124)/124*1.2); p.dol(egri([(x, y-2), (x+w, y-2), (x+w, y+h), (x, y+h)], True, .1), C_[c], .75)
            p.cz([(x+3, y+h*.75), (x+w-3, y+h*.75)], 2., SARI, .9, .9, al=.7)
        for i, (x, y, w, h, c) in enumerate(_KIT):
            g = ss(acil*2.2-(i*37 % 124)/124*1.2)
            if g > 0 and i % 3 == 0:
                X, W_, Y = x+w/2, 24*g, y+h*.30+7*g; q = egri([(X, Y-14), (X-W_*.5, Y-9), (X-W_, Y-11), (X-W_, Y+18), (X-W_*.5, Y+21), (X, Y+15), (X+W_*.5, Y+21), (X+W_, Y+18), (X+W_, Y-11), (X+W_*.5, Y-9)], True, .3); p.dol(q, ((X-W_, Y), (X+W_, Y), SARI, AK), g*(.86+.1*math.sin(t*4+i))); p.cz([(X, Y-13), (X, Y+14)], 2, KOY, al=g); [p.cz([(X+d*W_*.25, Y+10-j*7), (X+d*W_*.82, Y+11-j*7)], 1.6, R('5a2412'), .8, .8, al=g*.8) for d in (-1, 1) for j in range(3)]
def _sac(t, n=N_ISIK):
    """raflardan kızın saçına süzülen, saçında kalan benekler: masal düzleminde yer ve güç"""
    g = _h[:n]; a = ACI+.3+g[:, 0]*3.0; w = np.clip((t-a)/1.5, 0, 1); w = w*w*(3-2*w); i = (g[:, 1]*(len(_KIT)//3)).astype(int)*3; K = np.array([(x+9, y+30) for x, y, *_ in _KIT])[i]; th = g[:, 2]*6.283; rr = np.sqrt(g[:, 3]); sx, sy = GX+BOY*(-12+np.cos(th)*rr*15-rr*np.maximum(0, -np.sin(th))*8), Y0+BOY*(118+np.sin(th)*rr*32); S = np.stack([sx, sy], -1); P = K+(S-K)*w[:, None]; P[:, 1] += np.sin(np.pi*w)*40; return P, np.where(t > a, 1.1*np.sin(np.pi*np.clip((t-a)/1.5, 0, 1))+.10*w*(.6+.8*np.sin(t*3+g[:, 1]*40)**2), 0.)
def profil(p, x, ay, r, sac, ort, kaf, t, soz=0., s=1., al=1.):
    """koca profil yüz; ay=1 sağa bakar. Örtünün önü, yüz ve uzanan el ortadaki fenerin kenarıdır"""
    d = 3.*soz; KS = R('7a3418')
    with p.yer(x, 60*(1-s), s, 0, ay), p.kat(al):
        p.dol(egri([(-420, 50), (-392, 330), (-316, 424), (-206, 456), (-122, 446), (-78, 420), (-66, 396), (-92, 380), (-150, 330), (-200, 200), (-190, 50)], True, .45), ((-420, 0), (-80, 0), ort, ort))         # örtü, arka
        yz = egri([(-300, 50), (-300, 330), (-200, 424), (-116, 412), (-88, 384), (-79, 356), (-80, 334), (-86, 318), (-80, 302), (-68, 286), (-58, 273), (-63, 264), (-78, 260), (-79, 252), (-73, 245), (-78, 238-d*.4), (-75, 230-d), (-83, 221-d), (-82, 209-d), (-93, 197-d), (-116, 193-d*.6), (-152, 194), (-176, 186), (-184, 160), (-188, 110), (-196, 50)], True, .42); p.dol(yz, ((-270, 0), (-60, 0), *r))
        with p.icinde(yz): p.dol(elips(-136, 252, 30, 24), MERC, .22, 14); p.dol(egri([(-150, 196), (-210, 196), (-210, 60), (-186, 60), (-180, 150), (-172, 182)], True), R('c87a48'), .55, 9)
        p.dol(egri([(-312, 50), (-316, 330), (-232, 432), (-134, 424), (-92, 392), (-88, 380), (-122, 378), (-156, 346), (-170, 296), (-176, 240), (-198, 180), (-214, 110), (-222, 50)], True, .45), sac)
        for i in range(7): p.cz([(-104-i*17, 402+i*2), (-162-i*13, 366), (-182-i*14, 280), (-206-i*13, 180), (-232-i*11, 60)], 2.2, KOY, .1, .1, al=.55)
        p.cz([(-330, 414), (-214, 450), (-128, 441), (-84, 414), (-72, 396)], 9, SARI if ort != SARI else TUR, .4, .3); p.cz([(-330, 402), (-216, 437), (-132, 429), (-94, 404)], 2., KOY, .3, .3, al=.6)
        # kaş, göz, burun, dudak
        p.cz([(-148, 330), (-124, 343), (-98, 340), (-90, 332)], 6.5, KOY, .1, .4); g = egri([(-140, 299), (-122, 310), (-104, 309), (-95, 300), (-104, 292), (-122, 291)], True); p.dol(g, AK)
        with p.icinde(g): p.dol(elips(-105, 301, 9, 10), KS); p.dol(elips(-103, 301, 4.6, 6), KOY); p.dol(elips(-101, 304, 1.8, 2.), AK)
        p.cz([(-156, 296), (-140, 302), (-121, 313), (-103, 311), (-91, 301)], 5.6, KOY, .15, .5); p.cz([(-138, 296), (-120, 289), (-102, 291)], 2., KS, .3, .3); p.cz([(-134, 316), (-116, 322), (-100, 318)], 2., KS, .3, .3)
        p.cz([(-84, 276), (-86, 265), (-76, 263)], 2.6, KS, .4, .4); p.dol(egri([(-106, 239), (-90, 249), (-75, 247), (-79, 239-d*.3)], True, .35), R('b8322a')); p.dol(egri([(-106, 239), (-80, 238-d*.6), (-76, 230-d), (-90, 227-d*.8)], True, .35), MERC)
        p.dol(elips(-196, 262, 11, 19), r[0]); p.cz([(-192, 272), (-200, 262), (-194, 252)], 2.2, KS, .3, .3); p.cz([(-196, 243), (-198, 234)], 3, SARI); p.dol(egri([(-198, 236), (-190, 222), (-198, 208), (-206, 222)], True, .2), TURK)
        # boyun, yaka, uzanan kol
        p.dol(egri([(-430, 40), (-420, 96), (-300, 108), (-236, 110), (-196, 92), (-176, 40)], True, .4), kaf); p.cz([(-300, 112), (-236, 113), (-196, 94), (-184, 60)], 8, SARI, .5, .5)
        kl = uzuv([(-260, 50), (-160, 74), (-92, 106)], [84, 60, 40], 20); p.dol(kl, kaf); [p.cz([(-220+i*36, 66+i*8), (-200+i*36, 50+i*12)], 2.2, KOY, al=.5) for i in range(3)]
        p.dol(egri([(-94, 92), (-72, 104), (-58, 118), (-46, 136), (-36, 150), (-52, 154), (-78, 142), (-104, 122)], True, .4), r[1]); p.cz([(-106, 88), (-86, 104), (-98, 128)], 9, SARI, .9, .9)
        for i, (a, b) in enumerate(((-9, 171), (-5, 160), (-8, 149), (-16, 139))): p.dol(uzuv([(-56, 146-i*7), (-30, 154-i*7), (a, b)], [11, 10, 6.5], 12), r[1])
        for i in range(3): p.cz([(-44, 146-i*7), (-28, 150-i*7.5), (-12, 164-i*11)], 1.5, KS, .2, .4, al=.8)
        p.dol(uzuv([(-72, 140), (-62, 162), (-48, 178)], [14, 11, 7.5], 12), r[1])
_FB = [(0, 420), (24, 418), (56, 406), (82, 386), (74, 360), (76, 334), (82, 318), (76, 302), (64, 287), (55, 273), (62, 262), (74, 252), (70, 240), (76, 222), (76, 206), (64, 192), (44, 182), (18, 172), (8, 160), (14, 142), (0, 138)]
VD0, VD1, VX0 = CS+.42, CS+1.42, -150.; _VM = {}
def _pen_d(p, t):
    with p.yer(0, PEN_D[1], PEN_D[0]):
        q = _PC(); q.close()
        with p.icinde(q): _pencere_ici(p, q, t)
def D(t):
    """vezir ve iki kız tek bir sahnede sürer: kimse sönüp yeniden belirmez; vezir küçülür, dev olur, kapı olur"""
    k = _kam_d(t)
    p = Perde(); ben = None; f = lambda a, b, s=.5: ss((t-a)/s)*(1-ss((t-b)/s)); a1 = f(D1-1.2, D2-.4, .6)
    if a1 > 0:                                                            # vezir eve döner
        q = sz('D01', 'Bir'); yol(p, -395, 395, Y0, a1); _ev_isik(p, 232, Y0, 1.25, a1*ss((t-q+.8)/.8)); g = 1-ss((t-D1+.4)/.9)
        if False: q = egri([(-120, 60), (-120, 250), (-70, 330), (0, 372), (70, 330), (120, 250), (120, 60)], False, .5); q.close(); p.dol(q, SARI, g)
    a2 = f(D2-.3, D4-.1, .55); ad = ss((t-sz('D03', 'beni')+.2)/2.0); DI = sz('D02', 'bu')
    if a2 > 0:                                                            # çember
        cz_ = ss((t-DI+.3)/1.3); r = 156*(1+.01*math.sin(t*2)); g = (1-.8*ad)*ss((t-DI-.5)/1.); p.dol(elips(CX, Y0+112, r, r*.97), ((CX-156, 100), (CX+150, 300), AMB, SARI), .22*a2*g, 8); th0 = .9*ad
        if cz_ > .02: p.cz([(CX+r*math.cos(a), Y0+112+r*.97*math.sin(a)) for a in np.linspace(th0+.03, th0+.03+(2*math.pi-2*th0-.06)*cz_, 40)], 5, SARI, .9, .9, al=a2*(1-.5*ad))
        kiz(p, CX-48, Y0+4, BOY*.80, 1, t+1, rk=DUNK, al=a2)
    ae = f(D1-1.2, KOR+.02, .22) if t > D4 else float(t >= VD1); b3 = ss((t-KOR+.2)/.22); ak = 1-ss((t-D5+.35)/.5)
    if ae > 0 and b3 < 1:                                                 # vezir: aynı adam, önce yorgun, sonra yalvarır, sonra dev
        yu = ss((t-VD1)/.4) if VD1 < t < sz('D01', 'döndü')+.3 else 0.; x = kar(kar(VX0, 96, ss((t-VD1)/(sz('D01', 'döndü')-VD1+.6))), VX, ss((t-D2+.3)/1.2)); don = kar(1., -1., ss((t-D2-.3)/.35)); don = don if abs(don) > .08 else .08
        kc = ss((t-D4+.1)/.6); de = ss((t-KIZ+.3)/.45); s_ = BOY*kar(kar(1., .60, kc), 2.2, de); K1 = [(16, 118), (26, 92), (30-5*math.sin(t*4.2)*yu, 66)]; K1 = kr(K1, [(16, 118), (34, 100), (46, 104)], ad); K1 = kr(K1, [(16, 118), (36, 104), (46, 122)], kc); K1 = kr(K1, [(16, 120), (46, 100), (70, 128)], de); K2 = kr(kr([(-16, 118), (-31, 92), (-22, 70)], [(-14, 118), (20, 98), (42, 114)], kc), [(-16, 118), (-46, 100), (-66, 124)], de)
        adam(p, x-30*de, Y0-80*de, s_, don, t, yu, -.05*(t < D2)+.08*kc, kol1=K1, kol2=K2, bas_eg=kar(-.22, -.05, ss((t-D2)/1.))+.12*de, goz=kar(.55, 1., ss((t-D2-.3)/.8)), kork=(.5*ad+.2*kc)*(1-de)-.4*de, agiz=.4*kc+.6*de, al=ae, **VZ)
    if b3 > 0 and ak > 0:                                                 # kapı: vezirin kaftanı kapı kanadı olmuş
        ge = ss((t-VAZ+.3)/.8)
        with p.yer(VX-30, Y0-4, 1.75), p.kat(b3*ak):
            d = egri([(-76, 0), (-76, 100), (-58, 146), (0, 178), (58, 146), (76, 100), (76, 0)], False, .5); d.close(); p.dol(d, KOY); p.dol(d, SARI, .8*ge, 6)
            for a in (-1, 1):
                w = 1-.72*ge; q = egri([(a*66, 2), (a*66, 98), (a*(66-w*20), 140), (a*(66-w*66), 166*w+118*(1-w)), (a*(66-w*66), 2)], True, .15); p.dol(q, ((a*66, 0), (0, 0), NARC, MERC)); [p.dol(egri([(a*(66-w*(16+36*(i % 2))), 24+i*26), (a*(66-w*(30+36*(i % 2))), 36+i*26), (a*(66-w*(16+36*(i % 2))), 48+i*26), (a*(66-w*(4+36*(i % 2))), 36+i*26)], True, .3), SARI, .9) for i in range(4)]
            p.cz([(-82, 0), (-82, 100), (-64, 154), (0, 190), (64, 154), (82, 100), (82, 0)], 14, LACI, .9, .9); p.cz([(-75, 0), (-75, 100), (-58, 148), (0, 180), (58, 148), (75, 100), (75, 0)], 3, SARI, .8, .8)
    a5 = f(D5-.3, D6-.3, .55)
    if a5 > 0:
        raf(p, t, a5*(1-.45*ss((t-PLN+.6)/.8)), ss((t-ACI)/3.2))
    a6_ = f(D2-.3, D6-.3, .55)
    if a6_ > 0:                                                           # Şehrazat: çemberden kitaplığa kadar tek figür
        d1 = ss((t-D4)/(VAZ-D4)); d2 = ss((t-VAZ+.1)/2.2); x = kar(CX+32, 14, ad)+34*d1+(GX-48)*d2; yu = 1. if .02 < ad < .98 or D4 < t < VAZ+1.9 else 0.; ok = ss((t-D5+.2)/.8)
        A1 = kr([(11, 105), (22, 90), (26, 80+6*ad)], [(11, 105), (24, 92), (22, 108)], ok); A2 = kr([(-11, 104), (-20, 87), (1, 77)], [(-11, 104), (-24, 88), (16, 98)], ok); kiz(p, x, Y0+4, BOY, 1, t, yu, rk=SEHK, al=a6_, kol1=A1, kol2=A2)
    if a5 > 0:
        P, g = _sac(t); ben = benek(k, duvar(P)[0], 1.5, guc=g*a5)
    a6 = f(D6-.2, DS+3, .6)
    if a6 > 0:
        so = abs(math.sin(t*7))*(1. if sz('D06', 'Gece')-.3 < t < Z['D06'][1] else .15); ya = kar(46, 10, ss((t-D6)/2.4))+16*ss((t-DS+1.9)/1.4)+2*math.sin(t*.8); p.C.save(); p.C.translate(0, 38); p.C.scale(.80, .80); profil(p, -ya, 1, (TENI, AK), R('5a2416'), SARI, TURK, t, so, 1., a6); profil(p, ya+4, -1, (R('e8a86c'), AK), R('6a3018'), YES, PEM, t+1, 0, .93, a6)
        g = ss((t-DS+1.7)/1.2)
        if g > 0:
            q = egri([(-x*.86, y) for x, y in _FB[::-1]]+[(x*.86, y) for x, y in _FB[1:]], True, .4); p.dol(q, ((0, 134), (0, 416), AMB, SARI), g*.9)
            with p.icinde(q): [p.dol(elips((j-4+(i % 2)*.5)*19, 196+i*17, 3.4), AK, g) for i in range(12) for j in range(9)]; [p.cz([(-90, y), (0, y-5), (90, y)], 7, NARC, .9, .9, al=g) for y in (186, 404)]
        p.C.restore()
    res = p
    if t < VD1:
        if 'v' not in _VM: A = levha(lambda p: _pen_d(p, CS)); B_ = levha(lambda p: adam(p, VX0, Y0, BOY, 1, VD1, 0., .02, kol1=[(16, 118), (26, 92), (30, 66)], kol2=[(-16, 118), (-31, 92), (-22, 70)], bas_eg=-.22, goz=.55, **VZ)); _VM['v'] = (A, kontur(A), B_, kontur(B_))
        a = p.al(); u = (t-VD0)/(VD1-VD0)
        if u <= 0: res = np.maximum(a, levha(lambda p: _pen_d(p, t)))
        else: r = morf(*_VM['v'], ss(u), .35); res = ustune(a, r); ben = savrul(k, r[2], a.shape[1]/800., u, t, 420)
    res = dusur(k, res); T = Tuval(); eller(T, t, y=34+260*(1-ss((t-VD0)/.9)), isik=.75); im = kare_(k, T, t, res, ben, .38, resim_g=3.0); u = (t-DS+.55)/.55
    return im if u <= 0 else cv2.addWeighted(im, 1-.8*ss(u), np.full_like(im, (120, 190, 250)), .8*ss(u), 0)
