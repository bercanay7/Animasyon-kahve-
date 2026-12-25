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
        LK = cv2.imread(V+'/kadro/loki.png', -1); bas_ = lambda c, x, y: (cv2.fillPoly(c, [np.array([(x-34, y-30), (x-40, y-62), (x-18, y-48), (x, y-70), (x+18, y-48), (x+40, y-62), (x+34, y-30)], np.int32)], ALT, cv2.LINE_8), cv2.polylines(c, [np.array([(x-34, y-30), (x-40, y-62), (x-18, y-48), (x, y-70), (x+18, y-48), (x+40, y-62), (x+34, y-30)], np.int32)], True, KAH, 2, cv2.LINE_8))
        for X0, X1, x, ton, sac, sk in ((262, 456, 359, 96, R('B9B4A6'), R('CFCABB')), (632, 828, 730, 62, R('3B2A22'), R('5A3A28'))):      # erkek tanrılar: örtüdeki şalvarlı ve ceketli adamın gövdesi, kendi bölmesinde
            cv2.rectangle(a, (X0, 0), (X1, 610), R('2F5250') if ton == 62 else R('7A2A22'), -1); [cv2.fillPoly(a, [np.array([(qx+15*(j % 2)+dx, 30+j*46+dy) for dx, dy in ((0, -7), (5, 0), (0, 7), (-5, 0))], np.int32)], R('4E7A76') if ton == 62 else R('B0604A'), cv2.LINE_8) for j in range(13) for qx in range(X0+16, X1-8, 34)]; [(cv2.rectangle(a, (qx, 0), (qx+9, 610), KREM, -1), cv2.rectangle(a, (qx, 0), (qx+9, 610), KAH, 2)) for qx in (X0, X1-9)]
            i = LK.copy(); h = cv2.cvtColor(i[..., :3], cv2.COLOR_BGR2HSV); h[..., 0] = np.where((h[..., 0] < 22) | (h[..., 0] > 165), (h[..., 0].astype(int)+ton) % 180, h[..., 0]).astype(np.uint8); h[..., 1] = (h[..., 1]*(.40 if ton == 62 else .50)).astype(np.uint8); h[..., 2] = (h[..., 2]*(.86 if ton == 62 else .92)).astype(np.uint8); i[..., :3] = cv2.cvtColor(h, cv2.COLOR_HSV2BGR); [i.__setitem__((slice(q0, q1), slice(r0, r1)), LK[q0:q1, r0:r1]) for q0, q1, r0, r1 in ((262, 312, 0, 27), (218, 250, 176, 216))]; k = 575/i.shape[0]; q = cv2.resize(i, None, fx=k, fy=k, interpolation=cv2.INTER_AREA); hh, ww = q.shape[:2]; y0, x0 = 612-hh, x-int(ww*.56); al = q[..., 3] > 127; al[:int(hh*.185)] = False; r = a[y0:y0+hh, x0:x0+ww]; r[al[:r.shape[0]]] = q[..., :3][al][:].astype(f32)/255
            _yuz(a, x, 96, 1.06, sac, sk); bas_(a, x, 96)
        for x, y, s, sac, sk in ((143, 120, 1., R('8A4526'), None), (521, 121, 1., ALT, None), (913, 122, 1., R('A8401C'), None), (1078, 178, .92, R('5A3A28'), None)): _yuz(a, x, y, s, sac, sk)
        _ME.append(a); _ME.append(np.hstack([a[:, :1010], a[:, 990::-1]])); _yuz(_ME[1], 1010+990-913, 122, 1., R('5A3A28'), None)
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
    """gelinlik elden ele geri döner, Thor'un kucağına düşer"""
    k = S('D03', 'dönüp'); e = S('D03', 'buldu')+.05; u = ss(sg(t, a+.3, e)); T = Tuval(); T.a = pano(1040-1040*u, 1); w = yay(t, e, 4, 6); X = 1500-1070*u; Y = 330+90*math.sin(u*math.pi*4)*(1-u)
    if t > e-1.3: G.tam(T, 430-900*(1-gir(t, e-1.3, .9)), 1070, .40, 'er', kas=.2+.5*sg(t, e, e+.2), goz=1.3-.2*sg(t, e+.4, e+.6), kirp=float(abs(t-e-.3) < .07), bak=.6*(t < e), baky=1.*sg(t, e+.1, e+.3), kol=(((-560, 640), (-250, 560)), ((560, 640), (250, 560))) if t > e-.1 else None)
    ustune(T.a, lambda T: (gelinlik(T, X, (Y if t < e else 440+20*w), .86-.12*u, .5*math.sin(u*math.pi*4)*(1-u)+(.0 if t < e else .06*w), 3*math.sin(t*6)*(t < e)), [(T.yer(430+s*92, 446+20*w, .46), G.pence(T, 0, 0, 1.), T.yer()) for s in (1, -1)] if t > e else None)); return kumasa(T.a, 1, zoom=(1.03, 960, 540), yas=.5)
def D4(t, a, b):
    """iki dev yumruğu burnunun dibinde durur, kılı kıpırdamaz; gelinlik görününce büzülür"""
    k = S('D04', 'bundan'); n = ss(sg(t, k-.35, k+.35)); T = Tuval(R('2F4A40')); nis(T, R('46604F'), KREM, pen=False); G.thor(T, 960+7*n*math.sin(t*41), 600+70*n, .84-.09*n, giysi='er', kas=.8-1.75*n, goz=1+.75*n, bak=.8*n, baky=-.3*n, agiz=.34*n*(1+.3*math.sin(t*33)), daginik=.6*n)
    def on(T):
        for s, t0 in ((1, a+.15), (-1, a+.62)):
            v = gir(t, t0, .28); g = ss(sg(t, k-.4, k)); X = 960+s*(1500-1130*v+900*g)+s*10*yay(t, t0+.28, 5, 6)
            if v > 0 and g < 1: G.uzuv(T, [(X+s*980, 640), (X+s*420, 600), (X+s*90, 560)], 300, R('4E5E4C'), 12, R('3A4A3C')); T.yer(X, 560, 3.3, 0, s); G.pence(T, 0, 0, 1.); T.yer()
        if n > 0: gelinlik(T, 1560-250*n+10*math.sin(t*3), 60+90*n, 1.10, .04*math.sin(t*2.6), 2*math.sin(t*2.6))
    ustune(T.a, on); return kumasa(T.a, 2, zoom=(1.+.05*sg(t, a, b), 960, 520))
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
    """şiirin o kıtası: argan"""
    T = Tuval(R('5A3324')); z_ = S('D06', 'sözü')-.25; u = sg(t, a+.3, z_-.2); y = _sayfa(T, ['Þá kvað þat Þórr,', 'þrúðugr áss:', '"Mik munu æsir', 'argan kalla,', 'ef ek bindask læt', 'brúðar líni."'], u, ('argan',)); w = ss(sg(t, z_-.2, z_+.35)); w < 1 and _kalem(T, (y[0]+1100*w, y[1]+700*w), t, float(u < 1)); return kumasa(T.a, 1, zoom=(1.02+.07*sg(t, a, b)+1.25*w, 700-370*w, 520-60*w))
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
    """söz Thor'a söylenir; söyleyen kumaşın dışına düşer, Thor'un eli çekice gider, çekiç yok"""
    s1 = S('D07', 'söyleyen'); s2 = S('D07', 'kanun'); e2 = S('D07', 'erkek', 0, 1)-.2; s3 = S('D07', 'öldürebilirdi'); T = Tuval(); yurt(T); w = ss(sg(t, s2-.1, s2+1.3)); u = sg(t, s1-.35, s1+.5); sal = math.sin(t*15); X = 560-370*w; ag = float(s1-.4 < t < s1+.45)*(.5+.5*sal); adm = lambda T_: adam(T_, X, 1000-10*abs(math.sin(t*9))*(0 < w < 1), .80, R('4E7A76'), CIV, 1 if t < s2+.2 else -1, ((170, -560), (230, -700)) if t < s2 else ((120, -500), (40, -400)), agiz=ag); adm(T); el2 = ss(sg(t, e2, e2+.4)); kav = 40*math.sin(t*9)*(t > s3-.1)*(t < s3+.7)
    G.tam(T, 1330, 1040, .40, 'er', kas=.2+.75*sg(t, s1+.3, s1+.6), kor=0., bak=-.9 if t < s3 else 0., kirp=kirpma(t), kol=(((-600, 620), (-420, 930)), ((600, 620-40*el2), (420+600*el2, 930-380*el2+kav*.6))))
    if 0 < u: v = min(1, u); q = 1-sg(t, s2+.2, s2+.9); q > .05 and yazi(T, 'ARGR', 900-260*v, 250-90*v, 50+90*v, KIR if q > .5 else KIR2, 8+8*v)
    xs = np.arange(960)[None].repeat(540, 0).astype(f32); g = cv2.GaussianBlur(np.random.default_rng(8).random((540, 960), f32), (0, 0), 9); g = (g-.5)*300; co = np.clip((-80+400*w+g-xs)/70, 0, 1).astype(f32) if w > 0 else BOY()
    if w > 0: T2 = Tuval(YOK); adm(T2); co[~bosmu(T2.a)] = 0
    if el2 > .7: co = cekicbos(co, 1748, 215+kav*.5, .82, math.pi+.10)
    return kumasa(T.a, 1, coz=co, zoom=(1.02+.13*sg(t, a, b), 1180, 560))
def D8(t, a, b):
    """gelinlikli Thor, üç yıl, işaret eden parmaklar"""
    u = S('D08', 'üç'); T = Tuval(); yurt(T); G.tam(T, 960, 1050, .375, 'gelin', kas=.15, goz=1.25, bak=.9*math.sin(t*3.2), kirp=kirpma(t), kolye=0., daginik=.0)
    for i, (x, s) in enumerate(((330, 1), (1590, -1), (90, 1), (1830, -1), (560, 1), (1370, -1))): z = gir(t, a+.35+.22*i, .4); z > .02 and adam(T, x-s*420*(1-z), 1030+22*(i % 2), .70+.05*(i % 2), [R('4E7A76'), R('8E2A24'), R('3F6C88'), R('7E7F58'), R('6B2F1D'), R('4E5A44')][i], [CIV, KAH, KAH, KAH, KAH, KAH][i], s, ((176, -486+10*(i % 3)), (236, -566-26*(i % 3)+14*math.sin(t*9+i))), isaret=True, agiz=.5+.5*math.sin(t*13+i*2), kizgin=1.)
    for i in range(3): z = gir(t, u+i*.26, .25); z > .02 and (T.yer(1300+i*190, 130, z*.8), T.dolu([(-100, -90), (100, -90), (100, 90), (-100, 90)], KREM, KAH, 11), T.dolu([(-100, -90), (100, -90), (100, -46), (-100, -46)], KIR, KAH, 8), yazi(T, 'I'*(i+1), -30*(i+1)-6*(i == 0), -30, 100, KAH, 15), T.yer())
    return kumasa(T.a, 1, zoom=(1.+.07*sg(t, a, b), 960, 560))
def D9(t, a, b):
    k = S('D09', 'onu'); T = Tuval(R('2F5250')); nis(T, R('46706A'), KREM, pen=False); G.thor(T, 560, 610, .74, giysi='er', kas=.2, bak=.9, baky=.2, goz=1.12, kirp=kirpma(t+.5)); h = gir(t, a, .5); oyuncu(T.a, 'loki', 1360+500*(1-h), 2080, 1800, bas=-.05+.13*ss(sg(t, k-.1, k+.3))*(1-ss(sg(t, k+.6, k+1.)))+.05*math.sin(t*2), kirp=kirpma(t, k+.3)); return kumasa(T.a, 2, zoom=(1.02+.05*sg(t, a, b), 1100, 480))
def D10(t, a, b):
    """sus: işaret parmağı dudağın üstünde; sonra bu salonda devler oturur"""
    k = S('D10', 'yakında'); e = S('D10', 'oturur')
    if t < S('D10', 'çekicini')-.12:
        T = Tuval(R('2F5250')); nis(T, R('46706A'), KREM, pen=False); oyuncu(T.a, 'loki', 960, 2900, 2700, bas=.03*math.sin(t*3)); g = ss(sg(t, a, a+.25)); hy = 792+300*(1-g); T = T
        ustune(T.a, lambda T: (G.uzuv(T, [(1560, 1240), (1400, 960), (1140, hy+90)], 190, R('B0501C'), 11, R('8A3A16')), T.dolu([(1062, hy-150), (1086, hy-178), (1112, hy-150), (1118, hy+20), (1052, hy+30)], G.TEN, KAH, 10), T.cizgi([(1072, hy-142), (1100, hy-142)], KIR, 5), T.dolu([(1016, hy+6), (1130, hy-22), (1190, hy+26), (1186, hy+110), (1100, hy+140), (1018, hy+96)], G.TEN, KAH, 11), [T.cizgi([(1022, hy+34+j*30), (1092, hy+24+j*30)], KIR, 6) for j in range(3)], T.dolu([(1130, hy+96), (1196, hy+60), (1236, hy+130), (1160, hy+170)], KREM, KAH, 9))); return kumasa(T.a, 2, zoom=(1.08, 960, 430))
    A_ = pano(230); L = [(250, 0), (590, 1), (1000, 2), (1370, 3), (1690, 0)]; T = Tuval(); T.a = A_
    for i, (x, j) in enumerate(L):
        t0 = k-.15+i*.27; z = sg(t, t0, t0+.35)
        if z > 0: T2 = Tuval(); T2.a = T.a.copy(); T2.dolu([(x-250, 0), (x+250, 0), (x+250, 1080), (x-250, 1080)], R('5A2A24'), None); dev(T2, x, 1130, .74+.05*(i % 2), renk=(R('4F6158'), R('66604A'), R('5C6B52'), R('55606B'))[j], goz=1., bak=.7*math.sin(t*2+i), kol=0, sal=.02*math.sin(t*2+i), sac_=(0, 2, 1, 3, 0)[i]); yy = int(540*(1-ss(z))); xa, xb = max(0, x//2-126), min(960, x//2+126); T.a[yy:, xa:xb] = T2.a[yy:, xa:xb]
    return kumasa(T.a, 1, zoom=(1.03+.05*sg(t, a, b), 960, 560), yas=.6, isik=1-.12*sg(t, k, e+.3))
def D11(t, a, b):
    """evet yok; sonraki satırda iki kol gelinliği göğsüne yapıştırır (taç E2'ye saklanır)"""
    k = S('D11', 'bir'); g = S('D11', 'giydiriyorlar'); n = g+.10; v = gir(t, g-.18, .28); q = float(t > n)*math.exp(-(t-n)*1.6) if t > n else 0.; sal = 12*max(0, yay(t, n, 4, 7)); Yb = 1290-440*v+sal
    def on(T):
        if v <= 0: return
        gelinlik(T, 960, Yb, 1.62, 0., 1.6*yay(t, n, 3, 5), .2)
        for s in (1, -1): G.uzuv(T, [(960+s*1050, Yb+230), (960+s*640, Yb+150), (960+s*250, Yb+60)], 170, YES if s > 0 else SOM, 11, KREM); T.yer(960+s*206, Yb+40, 1.55, 0, -s); G.pence(T, 0, 0, 1.); T.yer()
    A_, o, tc = yakin(.55, 0., 0., giysi='er', duv=0, renk=R('A9833F'), sc=.86, Y=560+sal, goz=1.+.55*q, daginik=.55*q, on=on, bak=.8*math.sin(sg(t, a+.2, a+1.9)*math.pi*2)*(t < k), baky=.9*sg(t, n+.25, n+.45), kirp=float(abs(t-a-1.4) < .06 or abs(t-n-.62) < .06 or abs(t-n-.95) < .06))
    return kumasa(A_, 2, o, zoom=(1.+.11*sg(t, a, b), 960, 560))
# ---------- E: giydirme ----------
def E1(t, a, b):
    """gelinlik aşağıdan yukarı dokunur; iki el etek ucunu yukarı çeker"""
    k = S('E01', 'kolyesini'); u = ss(sg(t, a+.45, S('E01', 'giydirdiler', 1)-.1)); q = sg(t, k-.1, k+.9); T = Tuval(KIR); nis(T, CIV, KREM); kw = dict(kas=.55, kirp=kirpma(t), kol=(((-640, 520), (-820, 260)), ((640, 520), (820, 260))), bak=.7*math.sin(t*2.3)); A0 = T.a.copy(); G.tam(T, 960, 1290, .50, 'er', **kw); E = Tuval(); E.a = A0; G.tam(E, 960, 1290, .50, 'gelin', kolye=q, **kw); y = 1120-690*u; yy = int(np.clip(y/2, 0, 540)); T.a[yy:] = E.a[yy:]
    def on(T):
        for s in (1, -1):
            if u < 1: w = 250-90*u; G.uzuv(T, [(960+s*1050, y+190), (960+s*640, y+90), (960+s*(w+40), y+14)], 120, YES if s > 0 else SOM, 10, KREM); T.yer(960+s*w, y, 1.1, 0, -s); G.pence(T, 0, 0, 1.); T.yer()
            elif t < k+1.3: z = sg(t, k+.9, k+1.3); xx = 960+s*(230+700*z); G.uzuv(T, [(xx+s*700, 760), (xx+s*330, 690), (xx+s*40, 610)], 110, YES if s > 0 else SOM, 10, KREM); T.yer(xx, 596, 1.1, 0, -s); G.pence(T, 0, 0, 1.); T.yer()
        if 0 < u < 1: T.cizgi([(690, y), (1230, y)], KETEN, 12)
    ustune(T.a, on); return kumasa(T.a, 1, zoom=(1.02+.06*sg(t, a, b), 960, 470))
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
        for i, (x, y, r, c) in enumerate(((560, 640, 88, CIV), (760, 716, 106, YES), (960, 744, 124, KIR), (1160, 716, 106, YES), (1360, 640, 88, CIV))):
            z = gir(t, g+.08+i*.13, .18); w = 1+.0*z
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
    k = S('E03', 'onu'); m = S('E03', 'bence'); T = Tuval(R('B9845A')); baklava(T, R('CFA071'), 128, 20); nis(T, R('7A4A2C'), KREM); T.dolu([(0, 930), (1920, 926), (1920, 1080), (0, 1080)], R('6E2A22'), KAH, 10); w = ss(sg(t, m-.2, m+.4)); G.tam(T, 1500, 1060, .39, 'gelin', kas=.9, bak=-1., kirp=kirpma(t+.3)); A_ = T.a; r, al = G.duvak(1500, 1060-2060*.39, .39, .7); rv = abs(math.sin((t-a-.3)*3.2))*(a+.3 < t < k-.2)
    lokigelin(A_, 720, 1060+46*rv, 960, t, kirp=kirpma(t, m+1.2), bas=.10*math.sin(t*2.6)+.12*w); al[ustune(A_, lambda T: None)] = 0; return kumasa(A_, 1, (r, al), met_=[tac(G.tacyer(1500, 1060-2060*.39, .39))], zoom=(1.03+.22*w, 640, 330))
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
def _sayfa(T, L, u, kir=()):
    """yazma sayfası: şiirin kendi dizeleri (eski İskandinavca); u: yazılan harf oranı, kir: kırmızı yazılan sözcükler"""
    from PIL import Image, ImageDraw, ImageFont; f = ImageFont.truetype(os.path.dirname(os.path.abspath(__file__))+'/../font/CrimsonPro-Regular.ttf', 47); T.dolu([(250, -40), (1690, -60), (1720, 1140), (230, 1130)], R('E2D2AC'), KAH, 12); T.disli((262, 0), (242, 1080), R('CDB987'), 18, 60, -1); T.disli((1690, 0), (1712, 1080), R('CDB987'), 18, 60, 1); n = int(round(sum(len(q) for q in L)*u)); m = [Image.new('L', (960, 540), 0) for _ in (0, 1)]; d = [ImageDraw.Draw(q) for q in m]; yer = (360, 130)
    for j, q in enumerate(L):
        k = q[:max(0, n)]; n -= len(q); x = 176.; y = 36+j*62
        for w in k.split(' '): c = int(any(z == f'#{j}' or z in w for z in kir)); d[c].text((x, y), w, 255, f, stroke_width=1); x += d[c].textlength(w+' ', f)
        if k: yer = (x*2-26, y*2+86)
    for q, r in zip(m, (KAH, R('A8281E'))): T.a[np.asarray(q) > 120] = r
    return yer
def _kalem(T, yer, t, yaz=1.): T.yer(yer[0], yer[1]+8*math.sin(t*23)*yaz, 1., -.10); G.uzuv(T, [(900, 1100), (470, 520), (120, 110)], 190, MAV, 10, CIV); T.dolu([(0, 0), (26, -40), (250, -330), (300, -300), (60, 6)], KETEN, KAH, 9); G.pence(T, 90, 60, 1.5); T.yer()
PLAN = [(A('D01')-.55, D1, 'oru', .55), (A('D02')-.30, D2, 'kes'), (A('D03')-.25, D3, 'kes'), (A('D04')-.25, D4, 'kes'), (A('D05')-.20, D5, 'kes'), (A('D06')-.55, D6, 'oru', .55), (A('D07')-.40, D7, 'oru', .5), (A('D08')-.40, D8, 'kes'), (A('D09')-.40, D9, 'kes'), (A('D10')-.18, D10, 'kes'), (A('D11')-.45, D11, 'kes'), (A('E01')-.60, E1, 'oru', .55), (A('E02')-.22, E2, 'kes'), (A('E03')-.40, E3, 'oru', .5), (A('E04')-.45, E4, 'oru', .55), (A('E05')-.45, E5, 'kes')]
