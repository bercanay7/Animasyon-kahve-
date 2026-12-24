"""D meclis ve yasa, E giydirme ve yol"""
from sahne import *; from bol1 import BOY, KAPI, simsek
def _yuz(c, x, y, s, sac, sakal=None, ten=(.59, .71, .87), kasr=None):
    """örtüdeki taçlı figürün yüzü: yaka sakal gibi okunuyordu; saç, ten, göz ayrı çizilir"""
    d = lambda p, r, k=2: (cv2.fillPoly(c, [np.round(np.array([(x+a*s, y+b*s) for a, b in p])*16).astype(np.int32)], r, cv2.LINE_8, 4), k and cv2.polylines(c, [np.round(np.array([(x+a*s, y+b*s) for a, b in p])*16).astype(np.int32)], True, KAH, k, cv2.LINE_8, 4)); l = lambda p, r, k=1: cv2.polylines(c, [np.round(np.array([(x+a*s, y+b*s) for a, b in p])*16).astype(np.int32)], False, r, k, cv2.LINE_8, 4)
    k2 = tuple(v*.62 for v in sac); d([(-26, -33), (26, -33), (40, -14), (43, 20), (34, 46), (-34, 46), (-43, 20), (-40, -14)], sac); [l([(q*30, -24), (q*36, 10), (q*32, 42)], k2, 2) for q in (-1, 1)]
    d([(-12, 24), (12, 24), (15, 46), (-15, 46)], tuple(v*.88 for v in ten), 0); d([(-25, -31), (25, -31), (28, -8), (25, 14), (13, 30), (0, 35), (-13, 30), (-25, 14), (-28, -8)], ten)
    if sakal: d([(-27, 0), (-18, 12), (0, 9), (18, 12), (27, 0), (27, 24), (15, 48), (0, 56), (-15, 48), (-27, 24)], sakal); [l([(q*8, 18), (q*6, 46)], tuple(v*.66 for v in sakal), 1) for q in (-2, -1, 0, 1, 2)]; l([(-7, 20), (7, 20)], KAH, 2)
    else: d([(-7, 21), (0, 18), (7, 21), (0, 25)], KIR, 0)
    for q in (-1, 1): d([(q*4, -7), (q*11, -12), (q*19, -7), (q*11, -3)], KETEN, 0); l([(q*4, -8), (q*11, -13), (q*19, -8)], KIR2, 2); d([(q*11-2.6, -10), (q*11+2.6, -10), (q*11+2.6, -4), (q*11-2.6, -4)], KAH, 0); l([(q*4, -17), (q*20, -20)], kasr or k2, 2)
    l([(0, -6), (-4, 8), (4, 8)], KIR, 1)
_ME = []
def meclis():
    if not _ME:
        a = levha('OK-08318', (.1156, .552, .8687, .8794), 1205, 610, 4, 1.06); h = cv2.cvtColor((a*255).astype(np.uint8), cv2.COLOR_BGR2HSV).astype(f32); h[..., 1] = np.clip(h[..., 1]*1.42, 0, 255); a = cv2.cvtColor(h.astype(np.uint8), cv2.COLOR_HSV2BGR).astype(f32)/255
        for x, y, s, sac, sk in ((143, 127, 1., R('8A4526'), None), (358, 138, 1., R('B9B4A6'), R('CFCABB')), (521, 128, 1., ALT, None), (730, 125, 1., R('3B2A22'), R('4A332A')), (913, 130, 1., R('A8401C'), None), (1078, 178, .92, R('5A3A28'), None)): _yuz(a, x, y, s, sac, sk)
        _ME.append(a); _ME.append(np.hstack([a[:, :1010], a[:, 990::-1]]))
    return _ME
def pano(x, uzun=0, y=18): L = meclis()[uzun]; x = int(np.clip(x, 0, L.shape[1]-960)); return L[y:y+540, x:x+960].copy()
def D1(t, a, b):
    """gerçek örtüdeki taçlı kadınlar boyunca kayış"""
    u = ss(sg(t, a, b)); x = 240*u; A_ = pano(x)
    for i, (X, y) in enumerate(((143, 127), (358, 138), (521, 128), (730, 125), (913, 130))): A_ = egil(A_, (X-x)*2, (y-18+40)*2, 120, .13*math.sin(t*(2.1+.3*i)+i*1.7)*(1 if i % 2 else -1))
    return kumasa(A_, 1, zoom=(1.03+.05*u, 960, 400), yas=.55)
def D2(t, a, b):
    """Heimdall borusunu çalar, fikri söyler"""
    k = S('D02', 'heimdall'); o = S('D02', 'gelinliği'); th = S('D02', 'thor')-.12
    if t < th:
        A_ = pano(120)*.55+np.array(CIV, f32)*.45; h = gir(t, a, .5); uf = sum(max(0, yay(t, q, 2, 4)) for q in (k-.35, k+.15)); oyuncu(A_, 'heimdall', 860, 1070+500*(1-h), 1010*(1+.02*uf), kirp=kirpma(t), bas=.10*uf+.05*math.sin(t*11)*(t > o-.1))
        def on(T):
            for i in range(5):                                                      # boru sesi: ağızdan savrulan zikzak iplikler
                q = -1.0+i*.42; w = ss(sg(t, k-.5+.05*i, k+.35+.05*i)); so = sg(t, k+.5, k+1.1)
                if w > 0 and so < 1: d_ = np.array([math.cos(q), math.sin(q)]); n_ = np.array([-d_[1], d_[0]]); L_ = [np.array([1075, 118])+d_*(60+660*z)+n_*(26 if j % 2 else -26)*(1 if j else 0) for j, z in enumerate(np.linspace(so*w, w, 9))]; T.cizgi(L_, KAH, 24); T.cizgi(L_, (ALT, KREM)[i % 2], 12)
        ustune(A_, on); return kumasa(A_, 1, zoom=(1.02+.05*sg(t, a, th), 1000, 480), yas=.6)
    y = gir(t, th, .16); A_, o_, tc = yakin(.1+.5*sg(t, b-.8, b-.4), 0., 0., giysi='er', duv=0, renk=R('55603F'), sc=.92, goz=1.35-.25*sg(t, b-.8, b-.4), bak=.9*math.sin(sg(t, th+.5, th+1.6)*math.pi*2), kirp=float(abs(t-th-.35) < .07)); return kumasa(A_, 2, zoom=(1.14-.10*y+.03*sg(t, th, b), 960, 520))
def D3(t, a, b):
    """gelinlik elden ele geri döner"""
    k = S('D03', 'dönüp'); e = S('D03', 'buldu')+.05; u = ss(sg(t, a+.3, e)); A_ = pano(1040-1040*u, 1); T = Tuval(); T.a = A_; th = 420-2*0+ (1-sg(t, e-1.2, e))*-900; A_ = T.a
    if t > e-1.3: T.a = A_; G.tam(T, 430-900*(1-gir(t, e-1.3, .9)), 1070, .40, 'er', kas=.2+.5*sg(t, e, e+.2), goz=1.3-.2*sg(t, e+.4, e+.6), kirp=float(abs(t-e-.3) < .07), bak=.6*(t < e), baky=1.*sg(t, e+.1, e+.3), kol=(((-560, 640), (-300, 700)), ((560, 640), (300, 700)))); A_ = T.a
    X = 1500-1070*u; Y = 520+70*math.sin(u*math.pi*5)-(u*170); s_ = 1.
    def on(T):
        if t < e: d = [(X-200, Y-70), (X+40, Y-96+18*math.sin(t*9)), (X+260, Y-60+26*math.sin(t*8+1)), (X+470, Y-84+34*math.sin(t*7+2)), (X+450, Y+40+34*math.sin(t*7+2)), (X+250, Y+90+26*math.sin(t*8+1)), (X+30, Y+70+18*math.sin(t*9)), (X-210, Y+80)]; T.dolu(d, KETEN, KAH, 10); [T.cizgi([(p[0]*(1-q)+r[0]*q, p[1]*(1-q)+r[1]*q) for p, r in zip(d[:4], d[7:3:-1])], R('C3B492'), 7) for q in (.3, .6)]; T.disli(d[7], d[6], KIR, 26, 34, -1); T.disli(d[6], d[5], KIR, 26, 34, -1); T.disli(d[5], d[4], KIR, 26, 34, -1)
        else: w = yay(t, e, 4, 6); y = 520+26*w; [G.uzuv(T, [(430+s*150, 380), (430+s*262, 500), (430+s*176, y+6)], 74, KIR2, 9, R('7A3A2C')) for s in (1, -1)]; keten(T, 430, y, 380, 150, 14*w); [(T.yer(430+s*180, y-4, .44), G.pence(T, 0, 0, 1.), T.yer()) for s in (1, -1)]
    ustune(A_, on); return kumasa(A_, 1, zoom=(1.03, 960, 540), yas=.5)
def D4(t, a, b):
    """dev yumrukları geçer, kılı kıpırdamaz; keten yaklaşınca büzülür"""
    k = S('D04', 'bundan'); n = ss(sg(t, k-.35, k+.35)); T = Tuval(GECE_ := R('2A3A33')); baklava(T, R('384B41'), 140, 24)
    for i in range(3): v = sg(t, a+.1+i*.42, a+1.0+i*.42); s = 1 if i % 2 == 0 else -1; X = 960+s*(1500-1500*0)*(1-2*v); 0 < v < 1 and (T.yer(X, 340+150*i, 2.6, 0, s), G.uzuv(T, [(520, 40), (260, 20), (60, 0)], 120, R('4E5E4C'), 6), G.pence(T, 0, 0, 1.6), T.yer())
    G.thor(T, 960, 600+40*n, .84-.05*n, giysi='er', kas=.8*(1-n), goz=1+.55*n, bak=.8*n, baky=-.5*n, kirp=float(abs(t-a-.9) < .06), agiz=.18*n, daginik=.35*n); A_ = T.a
    def on(T):
        if n > 0: X = 1560-330*n+10*math.sin(t*3); Y = 210; T.dolu([(X-170, -20), (X+170, -20), (X+200+12*math.sin(t*3), 420), (X-190+12*math.sin(t*3), 440)], KETEN, KAH, 10); [T.cizgi([(X+q, 0), (X+q*1.15+12*math.sin(t*3), 420)], R('C3B492'), 7) for q in (-90, 0, 90)]; T.disli((X-190+12*math.sin(t*3), 440), (X+200+12*math.sin(t*3), 420), KIR, 34, 40, 1)
    ustune(A_, on); return kumasa(A_, 2, zoom=(1.+.05*sg(t, a, b), 960, 520))
def serit(T, y, h, m, kay, r=KAH):
    """örtülerdeki yazı şeridi"""
    T.dolu([(-20, y), (1940, y), (1940, y+h), (-20, y+h)], KREM, KAH, 9); u = h*.60/7; W_ = len(m)*u*5.8+u*6; x = -(kay % W_)
    while x < 1920: yazi(T, m, x, y+h*.20, h*.60, r); x += W_; T.dolu([(x-u*4.2, y+h/2-14), (x-u*4.2+11, y+h/2), (x-u*4.2, y+h/2+14), (x-u*4.2-11, y+h/2)], KIR, None)
def D5(t, a, b):
    """o söz: argr"""
    k = S('D05', 'erkek'); n = gir(t, k-.1, .5); T = Tuval(CIV); baklava(T, MAV, 130, 22); G.thor(T, 960, 640, .80, giysi='er', kas=.5-.2*n, bak=-.9 if t < k else .9*math.cos((t-k)*3.4), agiz=.30*(.5+.5*math.sin(t*15))*(t < S('D05', 'dedi', 1)), kirp=kirpma(t), goz=1.12)
    for i, (y, v) in enumerate(((36, 1), (930, -1))): serit(T, y-240*(1-n) if v > 0 else y+240*(1-n), 128, 'ARGR', (t-a)*150*v+400)
    return kumasa(T.a, 2, zoom=(1.+.05*sg(t, a, b), 960, 560))
def D6(t, a, b):
    """şiir, yazma sayfası"""
    k = S('D06', 'izlandalılar'); T = Tuval(R('5A3324')); T.dolu([(250, -40), (1690, -60), (1720, 1140), (230, 1130)], R('E2D2AC'), KAH, 12); T.disli((262, 0), (242, 1080), R('CDB987'), 18, 60, -1); T.disli((1690, 0), (1712, 1080), R('CDB987'), 18, 60, 1); u = sg(t, a+.2, b-.5); n = 9*u; rn = np.random.default_rng(4)
    for j in range(9):
        x = 360.; y = 130+j*108; son = 360+1220*np.clip(n-j, 0, 1)
        while x < son: w = rn.uniform(40, 130); x1 = min(x+w, son, 1580); T.cizgi([(x, y), (x1, y)], KAH if rn.random() > .07 else KIR, 17); rn.random() < .5 and T.cizgi([(x+w*.4, y), (x+w*.4, y-30)], KAH, 11); rn.random() < .35 and T.cizgi([(x+w*.7, y), (x+w*.6, y+28)], KAH, 11); x += w+26
    T.dolu([(330, 70), (470, 70), (470, 210), (330, 210)], KIR, KAH, 9); T.dolu([(400, 90), (450, 140), (400, 190), (350, 140)], ALT, KAH, 7); j = min(8, int(n)); px, py = 360+1220*(n-j if n < 9 else 1), 130+j*108
    T.yer(px, py+8*math.sin(t*23)*(u < 1), 1., -.10); G.uzuv(T, [(900, 1100), (470, 520), (120, 110)], 190, MAV, 10, CIV); T.dolu([(0, 0), (26, -40), (250, -330), (300, -300), (60, 6)], KETEN, KAH, 9); G.pence(T, 90, 60, 1.5); T.yer(); return kumasa(T.a, 1, zoom=(1.02+.06*sg(t, a, b), 960, 420))
def adam(T, x, y, sc, r1, r2, yon=1, kol=None, etek=False, agiz=0., kizgin=0., balta=0., isaret=False):
    """yasa sahnesinin İzlandalısı: örtü dilinde yandan küçük adam"""
    T.yer(x, y, sc, 0, yon)
    if etek: T.dolu([(-90, -330), (90, -330), (170, -20), (-170, -20)], KIR, kal=11); T.cizgili([(-84, -324), (84, -324), (162, -28), (-162, -28)], (KIR, KREM, KIR, MAV), 30, 0); T.dolu([(-60, -24), (40, -24), (40, 0), (-60, 0)], KAH, KAH, 6)
    else: [T.dolu([(s*20-34, -340), (s*20+44, -340), (s*48+26, -20), (s*48-26, -20)], r2, kal=10) or T.dolu([(s*48-30, -34), (s*48+30, -34), (s*48+66, 0), (s*48-32, 0)], KAH, KAH, 6) for s in (-1, 1)]
    g = [(-120, -660), (110, -660), (130, -480), (110, -320), (-110, -320), (-130, -480)]; T.dolu(g, r1, kal=11); T.cizgili(g, (r1, r1, r2), 34, .6); T.cizgi(g, KAH, 11, True); T.dolu([(-116, -390), (116, -390), (114, -344), (-114, -344)], KAH, None)
    k = kol or ((150, -500), (60, -380)); G.uzuv(T, [(70, -620), k[0], k[1]], 84, r1, 10, r2)
    if balta: T.cizgi([(k[1][0]-10, k[1][1]+90), (k[1][0]+30, k[1][1]-270)], KAH, 22); T.dolu([(k[1][0]+24, k[1][1]-280), (k[1][0]+130, k[1][1]-330), (k[1][0]+150, k[1][1]-150), (k[1][0]+30, k[1][1]-190)], R('A9B0B4'), KAH, 9)
    if isaret: T.dolu([(k[1][0]+20, k[1][1]-34), (k[1][0]+112, k[1][1]-26), (k[1][0]+112, k[1][1]-2), (k[1][0]+20, k[1][1]+2)], G.TEN, KAH, 9)
    T.yer(x+yon*k[1][0]*sc, y+k[1][1]*sc, sc*.72); G.pence(T, 0, 0, 1.); T.yer(x, y, sc, 0, yon)
    T.dolu([(-96, -900), (60, -910), (100, -840), (134, -780), (98, -760), (90, -690), (0, -640), (-90, -680), (-116, -800)], G.TEN, kal=10); T.dolu([(-104, -700), (20, -700), (104, -740), (110, -660), (30, -590), (-70, -620)], R('6B3A22'), KAH, 8)
    T.dolu([(-120, -760), (-130, -900), (-60, -970), (50, -960), (90, -890), (-20, -890), (-60, -780)], R('6B3A22'), KAH, 9); T.dolu([(20, -830), (54, -850), (84, -832), (54, -812)], KETEN, KIR2, 6); T.dolu([(56, -842), (72, -834), (58, -822)], KAH, None); T.cizgi([(16, -868+18*kizgin*0), (90, -876+22*kizgin)], KAH, 11)
    if agiz > .05: T.dolu([(60, -716), (104, -730), (100, -716+40*agiz), (66, -706+30*agiz)], R('4A1512'), KAH, 6)
    else: T.cizgi([(64, -712), (102, -722)], KAH, 7)
    T.yer()
def yurt(T): T.a[:] = R('B9C4BC'); dag(T, 700, 330, 520, [R('3C5A5E'), R('4E7A76'), KREM], faz=60); T.dolu([(0, 690), (1920, 690), (1920, 1080), (0, 1080)], R('8D9660'), KAH, 10); [T.dolu([(120+i*330+(j % 2)*160, 790+j*90-15), (132+i*330+(j % 2)*160, 790+j*90), (120+i*330+(j % 2)*160, 790+j*90+15), (108+i*330+(j % 2)*160, 790+j*90)], (KIR, ALT)[i % 2], None) for j in range(4) for i in range(-1, 7)]
def D7(t, a, b):
    """söz ağızdan çıkar, söyleyen kumaşın dışına düşer"""
    s1 = S('D07', 'söyleyen'); s2 = S('D07', 'kanun'); s3 = S('D07', 'öldürebilirdi'); T = Tuval(); yurt(T); w = ss(sg(t, s2-.1, s2+1.3)); u = sg(t, s1-.35, s1+.5); x = 560-0*w; sal = math.sin(t*15)
    X = 620-430*w; adam(T, X, 1000-10*abs(math.sin(t*9))*(0 < w < 1), .88, R('4E7A76'), CIV, 1 if t < s2+.2 else -1, ((170, -560), (230, -700)) if t < s2 else ((120, -500), (40, -400)), agiz=float(s1-.4 < t < s1+.45)*(.5+.5*sal))
    ba = sg(t, s3-.35, s3+.1); adam(T, 1340-120*ba, 1000, .92, R('8E2A24'), R('5A3324'), -1, ((230, -640), (200, -560-60*ba)) if t > S('D07', 'erkek', 0, 1)-.2 else None, kizgin=sg(t, s1+.4, s1+.7), balta=float(t > S('D07', 'erkek', 0, 1)-.2))
    if 0 < u: v = min(1, u); xx = 760+330*v; yy = 210-60*math.sin(math.pi*v); q = 1-sg(t, s2+.2, s2+.9); q > .05 and yazi(T, 'ARGR', 960-250*v-60*(1-v), 250-90*v, 60+110*v, KIR if q > .5 else KIR2, 9+9*v)
    xs = np.arange(960)[None].repeat(540, 0).astype(f32); g = cv2.GaussianBlur(np.random.default_rng(8).random((540, 960), f32), (0, 0), 9); g = (g-.5)*300; sn = -80+400*w; coz = np.clip((sn+g-xs)/70, 0, 1).astype(f32) if w > 0 else None
    if coz is not None: m = np.zeros((540, 960), np.uint8); cv2.rectangle(m, (int(X/2-62), 90), (int(X/2+78), 505), 1, -1); T2 = Tuval(YOK); adam(T2, X, 1000-10*abs(math.sin(t*9))*(0 < w < 1), .88, R('4E7A76'), CIV, 1 if t < s2+.2 else -1, ((170, -560), (230, -700)) if t < s2 else ((120, -500), (40, -400))); coz[~bosmu(T2.a)] = 0
    return kumasa(T.a, 1, coz=coz, zoom=(1.02+.04*sg(t, a, b), 960, 600))
def D8(t, a, b):
    """etekli adam, üç yıl, işaret eden parmaklar"""
    u = S('D08', 'üç'); d = S('D08', 'davayı'); h = S('D08', 'herkes'); T = Tuval(); yurt(T); q = ss(sg(t, u, u+1.6)); adam(T, 960, 1020, .74, R('C39F5C'), KAH, 1 if math.sin(t*1.7) > 0 else -1, etek=True)
    for i in range(3): z = gir(t, u+i*.24, .25); z > .02 and (T.yer(730+i*230, 140, z*.92), T.dolu([(-86, -100), (86, -100), (86, 90), (-86, 90)], KREM, KAH, 11), [T.cizgi([(-60+j*40, -70), (-60+j*40, 60)], KIR, 12) for j in range(4)], T.yer())
    for i, (x, s) in enumerate(((230, 1), (1690, -1), (470, 1), (1450, -1), (60, 1), (1860, -1))): z = gir(t, (d if i < 2 else h)-.15+.16*(i % 4)*(i > 1), .4); z > .02 and adam(T, x-s*420*(1-z), 1040+20*(i % 2), .74+.05*(i % 2), [R('4E7A76'), R('8E2A24'), R('3F6C88'), R('7E7F58'), R('6B2F1D'), R('4E5A44')][i], [CIV, KAH, KAH, KAH, KAH, KAH][i], s, ((176, -486+10*(i % 3)), (236, -566-26*(i % 3)+14*math.sin(t*9+i))), isaret=True, agiz=.5+.5*math.sin(t*13+i*2), kizgin=1.)
    return kumasa(T.a, 1, zoom=(1.+.07*sg(t, a, b), 960, 640))
def D9(t, a, b):
    k = S('D09', 'onu'); T = Tuval(R('2F5250')); baklava(T, PET, 130, 22); G.thor(T, 560, 610, .74, giysi='er', kas=.2, bak=.9, baky=.2, goz=1.12, kirp=kirpma(t+.5)); h = gir(t, a, .5); oyuncu(T.a, 'loki', 1360+500*(1-h), 2080, 1800, bas=-.05+.13*ss(sg(t, k-.1, k+.3))*(1-ss(sg(t, k+.6, k+1.)))+.05*math.sin(t*2), kirp=kirpma(t, k+.3)); return kumasa(T.a, 2, zoom=(1.02+.05*sg(t, a, b), 1100, 480))
def D10(t, a, b):
    """bu salonda devler: taçlı kadınların yerine birer birer dev oturur"""
    k = S('D10', 'yakında'); e = S('D10', 'oturur')
    if t < S('D10', 'çekicini')-.12:
        T = Tuval(R('2F5250')); baklava(T, PET, 130, 22); oyuncu(T.a, 'loki', 960, 2900, 2700, bas=.03*math.sin(t*3)); ustune(T.a, lambda T: (T.yer(1052, 715-8*yay(t, a+.2, 3, 6), 1., .05), T.dolu([(-34, -170), (34, -170), (40, 60), (-40, 60)], G.TEN, KAH, 10), G.pence(T, 0, 110, 1.8), T.yer())); return kumasa(T.a, 2, zoom=(1.08, 960, 430))
    A_ = pano(230); L = [(250, 0), (590, 1), (1000, 2), (1370, 3), (1690, 0)]; T = Tuval(); T.a = A_; kr = 0
    for i, (x, j) in enumerate(L):
        t0 = k-.15+i*.27; z = sg(t, t0, t0+.35)
        if z > 0: E = T.a.copy(); T2 = Tuval(); T2.a = E.copy(); T2.dolu([(x-250, 0), (x+250, 0), (x+250, 1080), (x-250, 1080)], R('5A2A24'), None); dev(T2, x, 1130, .74+.05*(i % 2), renk=(R('4F6158'), R('66604A'), R('5C6B52'), R('55606B'))[j], goz=1., bak=.7*math.sin(t*2+i), kol=0, sal=.02*math.sin(t*2+i)); yy = int(540*(1-ss(z))); xa, xb = max(0, x//2-126), min(960, x//2+126); T.a[yy:, xa:xb] = T2.a[yy:, xa:xb]
    return kumasa(T.a, 1, zoom=(1.03+.05*sg(t, a, b), 960, 560), yas=.6, isik=1-.25*sg(t, k, e+.3))
def D11(t, a, b):
    """evet yok; sonraki satırda örtü ve taç iner"""
    k = S('D11', 'bir'); g = S('D11', 'giydiriyorlar'); n = g+.28; v = ss(sg(t, g-.25, g+.12)); c = sg(t, n-.22, n); T = 0
    A_, o, tc = yakin(.45*(1-v)+.5, 0., 0., giysi='er' if t < g-.05 else 'gelin', duv=v if v > 0 else 0, renk=R('A9833F'), sc=.86, Y=610+10*max(0, yay(t, n, 3, 7)), agiz=-.0, bak=.8*math.sin(sg(t, a+.2, a+1.9)*math.pi*2)*(t < k), baky=0, kirp=float(abs(t-a-1.4) < .06 or abs(t-n-.35) < .08 or abs(t-n-.62) < .06), kolye=0.); m = []
    if c > 0: m = [tac(tc, -900*(1-c*c)+20*max(0, yay(t, n, 4, 7)), 2.4*yay(t, n, 3, 6))]
    return kumasa(A_, 2, o, met_=m, zoom=(1.+.05*sg(t, a, b), 960, 560))
# ---------- E: giydirme ----------
def E1(t, a, b):
    """sarma: keten kumaş bedeni dolanır, kolye boncuk boncuk dizilir"""
    k = S('E01', 'kolyesini'); u = sg(t, a+.2, S('E01', 'sardılar', 1)+.1); q = sg(t, k-.1, k+.9); T = Tuval(KIR); frizz(T, 0, 90, SOM, KREM); baklava(T, SOM, 128, 18); G.tam(T, 960, 1290, .50, 'gelin' if u > .5 else 'er', kas=.55, kirp=kirpma(t), kolye=q, kol=(((-640, 520), (-820, 260)), ((640, 520), (820, 260))), bak=.7*math.sin(t*2.3)); A_ = T.a
    def on(T):
        if 0 < u < 1:
            for s in (1, -1):
                for j in range(4):
                    z = np.clip(u*1.5-j*.14, 0, 1)
                    if 0 < z < 1: y = 560+j*118; x = 960+s*(900-1800*z); T.dolu([(x-s*620*min(1, z*2), y-34), (x, y-46), (x+s*30, y+46), (x-s*620*min(1, z*2), y+34)], KETEN, KAH, 9); T.cizgi([(x-s*600*min(1, z*2), y+20), (x, y+30)], KIR, 7); el(T, x, y, 1.05, -s)
        else:
            for s in (1, -1): z = 1-sg(t, k+.9, k+1.3); el(T, 960+s*(250+500*(1-z)), 590, 1.1, -s)
    ustune(A_, on); return kumasa(A_, 1, zoom=(1.02+.06*sg(t, a, b), 960, 470))
def E2(t, a, b):
    """anahtarlar, taşlar, başlık: üç yakın plan"""
    g = S('E02', 'göğsüne')-.12; h = S('E02', 'başına')-.12
    if t < g:
        T = Tuval(KIR); sal = .16*math.sin((t-a)*6.5)*math.exp(-(t-a)*.55); T.cizgili([(0, 330), (1920, 330), (1920, 1080), (0, 1080)], (KIR, KIR2, KIR, CIV), 118, 0); T.dolu([(560, 330), (1360, 330), (1440, 1080), (480, 1080)], KREM, KAH, 11); T.icine([(570, 340), (1350, 340), (1430, 1080), (490, 1080)], lambda T: [T.dolu([(520+i*150+75*(j % 2), 470+j*180-70), (570+i*150+75*(j % 2), 470+j*180), (520+i*150+75*(j % 2), 470+j*180+70), (470+i*150+75*(j % 2), 470+j*180)], (SOM, ALT)[j % 2], KIR2, 7) for j in range(4) for i in range(8)]); T.dolu([(0, 0), (1920, 0), (1920, 200), (0, 200)], MAV, KAH, 10); T.dolu([(0, 190), (1920, 190), (1920, 350), (0, 350)], ALT, KAH, 12); [T.dolu([(80+i*160, 270-44), (80+i*160+40, 270), (80+i*160, 270+44), (80+i*160-40, 270)], (KIR, CIV)[i % 2], KAH, 8) for i in range(13)]
        for i, x in enumerate((760, 960, 1160)):
            q = sal*(1+.3*i)+.03*math.sin(t*5+i); T.yer(x, 330, 1.25, q); T.cizgi([(0, 0), (0, 190)], KAH, 22); T.cizgi([(0, 0), (0, 190)], ALT, 9); p = [(math.cos(z)*62, 250+math.sin(z)*62) for z in np.linspace(0, 2*math.pi, 11)]; T.cizgi(p, KAH, 44, True); T.cizgi(p, R('C9CDCF'), 24, True); T.dolu([(-20, 310), (20, 310), (20, 540), (-20, 540)], R('C9CDCF'), KAH, 9); [T.dolu([(16, 450+j*46), (74-14*((i+j) % 2), 450+j*46), (74-14*((i+j) % 2), 476+j*46), (16, 476+j*46)], R('C9CDCF'), KAH, 8) for j in range(2)]; T.yer()
        return kumasa(T.a, 1, zoom=(1.02+.09*sg(t, a, g), 960, 640))
    if t < h:
        T = Tuval(MAV); T.cizgili([(500, 0), (1420, 0), (1360, 1080), (560, 1080)], (KIR, ALT, KIR, KREM), 96, 0.); T.cizgi([(500, 0), (560, 1080)], KAH, 12); T.cizgi([(1420, 0), (1360, 1080)], KAH, 12); G.thor(T, 960, -330, 1.75, giysi='gelin', govde=False, kas=.5)
        for i, (x, y, r, c) in enumerate(((960, 690, 168, KIR), (590, 610, 118, CIV), (1330, 610, 118, YES))):
            z = gir(t, g+.10+i*.20, .20); w = 1+.0*z
            if z > .02: rr = r*(1.9-.9*z); T.dolu([(x+math.cos(q)*rr*1.18, y+math.sin(q)*rr*1.18) for q in np.linspace(0, 2*math.pi, 17)[:-1]], ALT, KAH, 12); T.disli((x-rr, y), (x+rr, y), KREM, 1, 60); T.dolu([(x+math.cos(q)*rr*.86, y+math.sin(q)*rr*.86) for q in np.linspace(0, 2*math.pi, 9)[:-1]], c, KAH, 10); T.dolu([(x-rr*.5, y-rr*.35), (x-rr*.1, y-rr*.6), (x-rr*.05, y-rr*.3), (x-rr*.4, y-rr*.05)], KETEN, None)
        return kumasa(T.a, 2, zoom=(1.02+.09*sg(t, g, h), 960, 640))
    n = S('E02', 'gelin')+.15; c = sg(t, n-.24, n); A_, o, tc = yakin(.55, 0., 0., sc=.86, Y=620+12*max(0, yay(t, n, 3, 7)), duv=sg(t, h, h+.25), kirp=float(abs(t-n-.3) < .08)); return kumasa(A_, 2, o, met_=[tac(tc, -900*(1-c*c), 2*yay(t, n, 3, 6)) if c > 0 else None], zoom=(1.+.05*sg(t, h, b), 960, 560))
def lokigelin(a, x, y, boy, t, kirp=False, bas=0., esarp=True, rev=0.):
    """hizmetçi Loki: kendi üst bedeni + örtüden kesilen etek + başörtüsü"""
    oyuncu(a, 'loki', x, y, boy, kirp=kirp, bas=bas); oyuncu(a, 'etek', x+.02*boy, y, .55*boy)
    def on(T):
        hx, hy = eldeki('loki', x, y, boy, .59, .085); s = boy/900; T.yer(hx+bas*150*s, hy, s, bas); T.dolu([(-84, 40), (-78, -56), (-34, -100), (30, -100), (76, -58), (84, 40), (58, 6), (46, -36), (0, -52), (-46, -36), (-58, 6)], KREM, KAH, 7); T.disli((-60, 8), (0, -50), KIR, 9, 17, -1); T.disli((0, -50), (60, 8), KIR, 9, 17, -1); T.dolu([(-20, 118), (20, 118), (34, 170), (0, 146), (-34, 170)], KREM, KAH, 6); T.yer()
    esarp and ustune(a, on)
def E3(t, a, b):
    k = S('E03', 'onu'); m = S('E03', 'bence'); T = Tuval(R('B9845A')); baklava(T, R('CFA071'), 128, 20); T.dolu([(0, 930), (1920, 926), (1920, 1080), (0, 1080)], R('6E2A22'), KAH, 10); w = ss(sg(t, m-.2, m+.4)); G.tam(T, 1500, 1060, .39, 'gelin', kas=.9, bak=-1., kirp=kirpma(t+.3)); A_ = T.a; r, al = G.duvak(1500, 1060-2060*.39, .39, .7); rv = abs(math.sin((t-a-.3)*3.2))*(a+.3 < t < k-.2)
    lokigelin(A_, 720, 1060+46*rv, 960, t, kirp=kirpma(t, m+1.2), bas=.10*math.sin(t*2.6)+.12*w); al[ustune(A_, lambda T: None)] = 0; return kumasa(A_, 1, (r, al), met_=[tac(G.tacyer(1500, 1060-2060*.39, .39))], zoom=(1.03+.07*w, 860, 420))
def keci(t, x, y, sc, faz, ayna=1):
    r, r2 = KETEN, R('B9A98A'); t.yer(x, y, sc, .04*math.sin(faz*2), ayna)
    for i, a in enumerate((-120, -84, 90, 126)): q = 70*math.sin(faz+(0, 2.6, 1.2, 3.8)[i]); t.dolu([(a-18, -110), (a+18, -110), (a+q+14, -6), (a+q+26, 4), (a+q-14, 4)], r2 if i % 2 else r, KAH, 8)
    g = [(-170, -200), (-120, -236), (90, -236), (160, -200), (146, -110), (0, -92), (-150, -104)]; t.dolu(g, r, kal=10); t.disli((-140, -112), (140, -112), r2, 34, 28, 1); t.cizgi([(-168, -196), (-206, -236), (-196, -262)], KAH, 18); b = [(110, -210), (140, -330), (200, -360), (290, -300), (300, -268), (230, -258), (176, -170)]; t.dolu(b, r, kal=10); t.dolu([(262, -262), (290, -262), (268, -180)], r2, KAH, 6); t.dolu([(196, -322), (214, -314), (200, -304)], KAH, None)
    for d in (0, 34): t.dolu([(150+d, -344), (120+d, -430), (40+d, -470), (62+d, -430), (110+d, -388), (128+d, -336)], ALT, KAH, 8)
    t.dolu([(96, -238), (126, -238), (140, -120), (110, -110)], KIR, KAH, 7); t.yer()
def alev(t, x, y, h, w, faz, r=(KIR, TURUN, R('F2B24A'))):
    for i, c in enumerate(r): k = 1-.30*i; s = 26*math.sin(faz+i); t.dolu([(x-w*k, y), (x-w*.5*k, y-h*.42*k), (x-w*.62*k+s*.4, y-h*.62*k), (x+s, y-h*k), (x+w*.34*k+s*.3, y-h*.55*k), (x+w*.72*k, y-h*.66*k), (x+w*k, y)], c, KAH if i == 0 else None, 7)
def E4(t, a, b):
    """yol: keçiler, yarılan dağlar, yanan yer"""
    y1 = S('E04', 'yarıldı'); y2 = S('E04', 'alev')-.1; d = ss(sg(t, y1-.1, y1+.5)); f = ss(sg(t, y2-.2, y2+.6)); k = (t-a)*900; g = lambda p, q: tuple(np.array(p)*(1-f)+np.array(q)*f); T = Tuval(g(R('CDB987'), R('5A1E1A')))
    for i in range(-1, 5):
        X = 260+i*520-(k*.30) % 520; h = 470
        for s in (-1, 1): dx = s*70*d; T.yer(X+dx, 800, 1., s*.16*d); q = [(0, 0), (0, -h), (s*52, -h), (s*52, -h*.8), (s*104, -h*.8), (s*104, -h*.6), (s*156, -h*.6), (s*156, -h*.4), (s*208, -h*.4), (s*208, -h*.2), (s*260, -h*.2), (s*260, 0)]; T.dolu(q, g(R('4E7A76'), R('4A1F1E')), KAH, 9); T.dolu([(0, -h*.5), (0, -h), (s*52, -h), (s*52, -h*.8), (s*100, -h*.8)], g(KREM, R('E2561E')), None); T.yer()
        d < .04 and (T.cizgi([(X, 792), (X, 580)], R('4E7A76'), 14), T.cizgi([(X, 560), (X, 344)], KREM, 14))
        d > .1 and T.cizgi([(X, 800), (X+16, 640), (X-20, 520), (X+10, 330)], R('F2B24A'), 16*d)
    T.dolu([(0, 800), (1920, 800), (1920, 1080), (0, 1080)], g(YES, R('3A1512')), KAH, 11); [T.dolu([(x-(k % 160)+0, 900), (x-(k % 160)+70, 900), (x-(k % 160)+60, 914), (x-(k % 160)-10, 914)], g(R('5C5F3C'), R('7A2A1A')), None) for x in range(0, 2200, 160)]
    A_ = T.a; zem = T.a.copy(); zp = -16*abs(math.sin(t*8)); ab = lambda T: (T.dolu([(330, 560+zp), (900, 540+zp), (930, 800+zp), (380, 820+zp)], R('8A4526'), KAH, 12), T.cizgili([(345, 580+zp), (890, 560+zp), (916, 786+zp), (392, 804+zp)], (R('8A4526'), ALT, R('8A4526'), KIR), 50, .1), T.cizgi([(900, 700+zp), (1300, 760)], KAH, 24))
    T.a = A_; G.tam(T, 690, 1100+zp, .36, 'gelin', kas=.9, kirp=kirpma(t), kol=(((-520, 640), (-300, 820)), ((520, 640), (300, 820)))); A_ = T.a; lokigelin(A_, 420, 930+zp, 620, t, kirp=kirpma(t+.5), bas=.09*math.sin(t*8)); A_[395:, 140:475] = zem[395:, 140:475]; T.a = A_; ab(T)
    for x in (480, 800):
        T.yer(x, 880, 1., k/130.); T.dolu([(math.cos(q)*128, math.sin(q)*128) for q in np.linspace(0, 2*math.pi, 17)[:-1]], ALT, KAH, 13); T.dolu([(math.cos(q)*92, math.sin(q)*92) for q in np.linspace(0, 2*math.pi, 17)[:-1]], g(YES, R('3A1512')), KAH, 8); [T.cizgi([(0, 0), (math.cos(q)*104, math.sin(q)*104)], KAH, 22) or T.cizgi([(0, 0), (math.cos(q)*104, math.sin(q)*104)], ALT, 10) for q in np.linspace(0, 2*math.pi, 9)[:-1]]; T.dolu([(-24, 0), (0, -24), (24, 0), (0, 24)], KIR, KAH, 7); T.yer()
    for i, x in enumerate((1330, 1590)): keci(T, x+14*math.sin(t*5+i), 1000-34*abs(math.sin(t*8+i*.8)), .98, t*15+i)
    T.cizgi([(1010, 760+zp), (1340, 790), (1600, 790)], KIR, 9); r, al = G.duvak(690, 1100+zp-2060*.36, .36, .4, 26*math.sin(t*6))
    if f > 0:
        E = Tuval(YOK); [alev(E, 60+i*170-(k*1.25) % 170, 1100, (150+90*math.sin(i*2.1+t*7))*f, 88, t*11+i*1.7) for i in range(13)]; m = ~bosmu(E.a); T.a[m] = E.a[m]; al[m] = 0
    F = kumasa(T.a, 1, (r, al), met_=[tac(G.tacyer(690, 1100+zp-2060*.36, .36))], zoom=(1.02, 960, 600)); return np.roll(F, int(4*math.sin(t*23)*d*(1-.7*f)), 0)
def E5(t, a, b):
    """gelin geliyordu: ateşin içinden yürüyen siluet"""
    T = Tuval(R('4A1512')); [T.dolu([(0, 560+i*60), (1920, 560+i*60), (1920, 640+i*60), (0, 640+i*60)], c, None) for i, c in enumerate((R('6E1F18'), R('8E2A24'), KIR, TURUN))]; T.dolu([(0, 800), (1920, 800), (1920, 1080), (0, 1080)], R('2A100E'), None); u = sg(t, a, b); sc = .19+.27*u**1.6; Y = 830+330*u**1.6
    [alev(T, 60+i*190, 830, 250+110*math.sin(i*1.7+t*5), 110, t*8+i*1.3) for i in range(11)]; G.tam(T, 960, Y, sc, 'gelin', kas=1., kor=1., adim=math.sin(t*5)*.5, kol=(((-560, 640), (-520, 980)), ((560, 640), (520, 980)))); r, al = G.duvak(960, Y-2060*sc, sc, .8, 20*math.sin(t*5)); E = Tuval(YOK); [alev(E, -40+i*240, 1130, 230+90*math.sin(i*2.3+t*6), 150, t*9+i*2.1) for i in range(10)]; m = ~bosmu(E.a); T.a[m] = E.a[m]; al[m] = 0
    F = kumasa(T.a, 1, (r, al), met_=[tac(G.tacyer(960, Y-2060*sc, sc))]); return F*(1-.0*u)
PLAN = [(A('D01')-.55, D1, 'oru', .55), (A('D02')-.30, D2, 'kes'), (A('D03')-.25, D3, 'kes'), (A('D04')-.25, D4, 'kes'), (A('D05')-.20, D5, 'kes'), (A('D06')-.55, D6, 'oru', .55), (A('D07')-.40, D7, 'oru', .5), (A('D08')-.40, D8, 'kes'), (A('D09')-.40, D9, 'kes'), (A('D10')-.18, D10, 'kes'), (A('D11')-.45, D11, 'kes'), (A('E01')-.60, E1, 'oru', .55), (A('E02')-.22, E2, 'kes'), (A('E03')-.40, E3, 'oru', .5), (A('E04')-.45, E4, 'oru', .55), (A('E05')-.45, E5, 'kes')]
