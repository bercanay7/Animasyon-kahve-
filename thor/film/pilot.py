"""Açılış pilotu. python pilot.py T [T..] -> kareler; python pilot.py film A B -> VERI/pilot/parca"""
import sys, os, json, math, subprocess; from cizim import *; import gelin as G, metal, dokuma
V = '/tmp/claude-0/s/168265060195/scratchpad/thor'; Z = json.load(open(V+'/pilot/zaman.json')); D = Z['D']; Z = Z['Z']; FPS = 30
TAC, CEK = [cv2.imread(f'{V}/metal/{a}.png', -1) for a in ('tac', 'cekic')]; SALON = cv2.imread(V+'/film/z2.png').astype(f32)/255*1.10
def duvar_temiz(a):
    """duvardaki kancalı köşeli motifler küçük boyda gamalı haça benziyor: duvar rengiyle kapanır, yerine baklava gelir"""
    for p, bk in (([(820, 60), (872, 60), (872, 114), (820, 114)], [(846, 88)]), ([(774, 126), (872, 126), (872, 156), (840, 163), (830, 182), (774, 182)], [(800, 152), (850, 140)]), ([(544, 164), (597, 164), (597, 208), (544, 208)], [(570, 188)])):
        m = np.zeros(a.shape[:2], np.uint8); cv2.fillPoly(m, [np.array(p)], 1); q = a[m > 0]; k = q[(q[:, 2] > q[:, 1]*1.9) & (q[:, 2] > .4)]; r = np.median(k, 0); n = (cv2.GaussianBlur(np.random.default_rng(5).random(a.shape[:2], f32), (0, 0), 6)-.5)*.9
        a = np.where((m > 0)[..., None], r*(1+n[..., None]), a).astype(f32)
        for x, y in bk: cv2.fillPoly(a, [np.array([(x, y-9), (x+8, y), (x, y+9), (x-8, y)])], tuple(float(v) for v in R('C08A6A')))
    return a
SALON = duvar_temiz(SALON)
K1, K2 = None, None
def kumas(i): 
    global K1, K2
    if i == 1: K1 = K1 or dokuma.Kumas(1920, 1080, 6.6, tohum=3); return K1
    K2 = K2 or dokuma.Kumas(1920, 1080, 8.6, tohum=9); return K2
sg = lambda t, a, b: float(np.clip((t-a)/(b-a), 0, 1)); ss = lambda q: q*q*(3-2*q); yay = lambda t, a, f=3.2, s=5.: 0. if t < a else math.exp(-(t-a)*s)*math.sin((t-a)*f*2*math.pi)
KRAL = np.array([(790, 162), (868, 192), (905, 175), (932, 128), (965, 182), (1005, 186), (1055, 128), (1040, 205), (1034, 285), (1088, 372), (1058, 418), (1125, 415), (1160, 440), (1242, 575), (1236, 680), (1160, 705), (1090, 716), (800, 716), (770, 745), (698, 660), (712, 555), (850, 430), (885, 420), (868, 340), (892, 292), (862, 232)], f32)
YOK = (1., 0., 1.)
def yerlestir(ust, al, M, a): s = np.diag([2., 2., 1.]); s2 = np.diag([.5, .5, 1.]); A = (s2@np.vstack([M, [0, 0, 1]])@s)[:2]; o = cv2.warpAffine(ust, A, (960, 540), flags=cv2.INTER_LINEAR if abs(np.linalg.det(M[:, :2])) > 1.3 else cv2.INTER_NEAREST); m = cv2.warpAffine(al, A, (960, 540), flags=cv2.INTER_LINEAR) > .5; a[m] = o[m]
def kral_kes():
    """gerçek örtüdeki kral; yüzü çizgiyle belirginleşir, masanın altında kalan bacakları örtünün diliyle çizilir"""
    a = np.zeros((760, 960, 3), f32); a[:540] = SALON; m = np.zeros((760, 960), np.uint8); cv2.fillPoly(m, [np.round(KRAL*8).astype(np.int32)], 1, cv2.LINE_8, 4); t = Tuval(YOK, 960, 760); T2 = R('D9AE8E')
    for x, d in ((900, -1), (1050, 1)):
        t.dolu([(x-86, 700), (x+86, 700), (x+72, 1010), (x-72, 1010)], YES, kal=9); t.cizgili([(x-78, 706), (x+78, 706), (x+64, 1002), (x-64, 1002)], (YES, KIR, YES, KREM), 24); t.dolu([(x-50, 1010), (x+50, 1010), (x+36, 1240), (x-36, 1240)], SOM, kal=9); t.dolu([(x-44, 1236), (x+44, 1236), (x+110, 1290), (x+104, 1316), (x-48, 1316)], KAH, KAH, 7); t.cizgi([(x-52, 1016), (x+52, 1016)], KIR, 12)
    m2 = ~((t.a[..., 0] > .99) & (t.a[..., 1] < .01) & (t.a[..., 2] > .99)); a[m2] = t.a[m2]; mm = m > 0; a[:540][mm[:540]] = SALON[mm[:540]]; m[m2] = 1
    t.a = a; t.dolu([(925, 288), (960, 270), (1025, 276), (1042, 300), (1046, 326), (1070, 346), (1048, 358), (1040, 384), (1000, 396), (950, 378), (930, 335)], T2, KAH, 5); t.dolu([(985, 300), (1010, 292), (1030, 304), (1010, 314)], KETEN, KIR2, 4); t.dolu([(1008, 296), (1022, 303), (1010, 311), (1002, 303)], KAH, None); t.cizgi([(980, 284), (1010, 276), (1034, 286)], R('8A4A24'), 6)
    t.dolu([(925, 300), (950, 372), (1002, 376), (1050, 368), (1082, 380), (1068, 436), (1020, 474), (950, 420), (900, 330), (898, 296)], R('C87F33'), KAH, 6); t.cizgi([(1006, 390), (1046, 386)], KIR2, 6)
    for q in range(5): t.cizgi([(930+q*30, 368+q*9), (952+q*27, 408+q*11)], R('9A5520'), 5)
    return t.a, m.astype(f32)
KU, KA = kral_kes()
def don(x, y, sc, rot, px=960, py=430): c, n = math.cos(rot)*sc, math.sin(rot)*sc; return np.array([[c, -n, x-c*px+n*py], [n, c, y-n*px-c*py]])
def bos_salon():
    """kralsız salon: arkasına kırmızı duvar ve baklavalar"""
    t = Tuval(); t.a = SALON.copy(); q = np.array(KRAL); c = q.mean(0); b = c+(q-c)*1.02; renk = tuple(float(v) for v in np.median(SALON[235:255, 550:590].reshape(-1, 3), 0)); renk = R('8C3428')
    def f(t):
        t.dolu(b, renk, None)
        for j in range(8):
            for i in range(7): t.dolu([(760+i*78+39*(j % 2)+dx, 190+j*72+dy) for dx, dy in ((0, -15), (12, 0), (0, 15), (-12, 0))], R('B07A62'), None)
    t.icine(b, f); t.dolu([(700, 704), (1240, 704), (1240, 720), (700, 720)], KAH, None); return t.a
BOS = bos_salon()
def egil(a, x, y, r, aci):
    """gerçek figürün başını eğer: (x,y) boyun, r etki yarıçapı"""
    if abs(aci) < 1e-3: return a
    Y, X = np.mgrid[0:540, 0:960].astype(f32); dx, dy = X*2-x, Y*2-y; w = np.clip(1.25-np.sqrt((dx/r)**2+((dy+r*.75)/r)**2), 0, 1); w = w*w*(3-2*w)*np.clip((40-dy)/90, 0, 1); q = -aci*w; c, n = np.cos(q), np.sin(q); return cv2.remap(a, (x+dx*c-dy*n)/2, (y+dx*n+dy*c)/2, cv2.INTER_NEAREST, borderMode=cv2.BORDER_REPLICATE)
def katman(f): t = Tuval(YOK); f(t); m = ~((t.a[..., 0] > .99) & (t.a[..., 1] < .01) & (t.a[..., 2] > .99)); return t.a, m
def okuz(t, x, y, sc, isir=(), rot=0.):
    t.yer(x, y, sc, rot); E1, E2 = R('8A4526'), R('6B2F1D')
    for a in (-250, -170, 170, 245): t.dolu([(a-26, 60), (a+26, 60), (a+16, 190), (a+22, 214), (a-18, 214), (a-14, 190)], E2, kal=9)
    g = [(-330, -60), (-260, -130), (60, -140), (270, -120), (345, -30), (320, 80), (200, 120), (-210, 120), (-320, 70)]; t.dolu(g, E1, kal=11); t.cizgili([(-290, -50), (-240, -104), (60, -112), (255, -92), (315, -25), (292, 62), (190, 94), (-200, 94), (-290, 52)], (E1, R('A65A30'), E1, E2), 44, .22); t.cizgi(g, KAH, 11, True)
    t.cizgi([(340, -40), (410, -10), (400, 90), (424, 130)], KAH, 13)
    b = [(-300, -150), (-420, -170), (-520, -60), (-540, 30), (-470, 66), (-390, 30), (-300, 40)]; t.dolu(b, E1, kal=11); t.dolu([(-540, 30), (-520, -20), (-450, 0), (-440, 58), (-470, 66)], SOM, KAH, 7); t.cizgi([(-468, -78), (-430, -78)], KAH, 11); t.cizgi([(-452, -92), (-446, -62)], KAH, 8)
    for d in (0, 70): t.dolu([(-430+d, -160), (-470+d, -230), (-440+d, -300), (-412+d, -306), (-428+d, -238), (-392+d, -166)], ALT, KAH, 8)
    for q in isir:                                              # ısırık: diş diş oyuk
        X, Y, r = q; p = [(X+math.cos(k*math.pi/11)*(r if k % 2 else r*.84), Y+math.sin(k*math.pi/11)*(r if k % 2 else r*.84)) for k in range(22)]; t.dolu(p, YOK, None)
    t.yer()
def somon(t, x, y, sc, rot=0., kil=0.):
    t.yer(x, y, sc, rot)
    if kil:
        t.cizgi([(-110, 0), (90, 0)], KREM, 10); [t.cizgi([(q-10, -30+abs(q)*.1), (q, 0), (q-10, 30-abs(q)*.1)], KREM, 7) for q in range(-80, 70, 30)]; t.dolu([(90, -34), (150, 0), (90, 34)], KREM, KAH, 7); t.dolu([(-110, 0), (-160, -34), (-160, 34)], KREM, KAH, 7)
    else:
        p = [(-110, 0), (-40, -46), (60, -44), (140, 0), (60, 44), (-40, 46)]; t.dolu([(-100, 0), (-175, -48), (-155, 0), (-175, 48)], SOM, KAH, 8); t.dolu(p, SOM, KAH, 9); t.disli((-60, -30), (70, -30), KREM, 26, 26); t.dolu([(82, -34), (140, 0), (82, 34)], KREM, KAH, 6); t.dolu([(96, -12), (108, -4), (96, 6), (86, -4)], KAH, None)
    t.yer()
def el(t, x, y, sc=1., yon=1):
    t.yer(x, y, sc, 0, yon); t.dolu([(-46, -30), (10, -52), (58, -30), (64, 20), (20, 50), (-46, 34)], KREM, KAH, 9); [t.cizgi([(18, q), (58, q-4)], KIR, 5) for q in (-18, 2, 22)]; t.yer()
GX, GY, GS = 1430, 425, .565
def salon(t, kral=True, kr=None, gel=1., kas=.35, kor=0., ac=0., sal=0., tk=0., yem=None, eg=(0, 0, 0), on=None, tacy=0., kirp=0., elm=1):
    a = SALON.copy() if kral and kr is None else BOS.copy(); a = egil(a, 455, 440, 150, eg[0]); a = egil(a, 1745, 500, 130, eg[2])
    if kral and kr is None: a = egil(a, 960, 450, 190, eg[1])
    if kr is not None: yerlestir(KU, KA, kr, a)
    T = Tuval(); T.a = a; G.thor(T, GX+sal, GY+tk, GS, kas=kas, kor=kor, kirp=kirp)
    for s in (1, -1):                                             # kollar masaya
        k = [(GX+s*300+sal, 610), (GX+s*395+sal, 640), (GX+s*400, 770), (GX+s*255, 792), (GX+s*225, 726)]; T.dolu(k, MAV, KAH, 9)
    m = np.zeros((540, 960), np.uint8); cv2.fillPoly(m, [np.array([(68, 352), (380, 366), (560, 356), (860, 353), (920, 356), (920, 540), (0, 540), (0, 352)])], 1); T.a[m > 0] = SALON[m > 0]
    for s in (1, -1): el(T, GX+s*250, 756, .85, -s) if yem is None or elm else None
    r, al = G.duvak(GX+sal, GY+tk, GS, ac, sal*.3)
    if yem: L, mm = katman(yem); T.a[mm] = L[mm]; al[mm] = 0
    return T.a, (r, al), (GX+4+sal, GY+tk-154+tacy, 420)
def sonla(a, ortu, tac, k=1, sok=None, zoom=(1., 960, 540), isik=1.):
    F = kumas(k).doku(a, ortu, yas=.75, sok=sok)
    if tac: F = metal.koy(F, TAC, tac[0], tac[1], tac[2], rot=tac[3] if len(tac) > 3 else 0., golge=(7, 20, 13, .6))
    if zoom[0] != 1.: z, x, y = zoom; F = cv2.warpAffine(F.astype(f32), np.float32([[z, 0, x*(1-z)], [0, z, y*(1-z)]]), (1920, 1080), flags=cv2.INTER_LINEAR, borderMode=cv2.BORDER_REFLECT)
    return F*isik
def yakin(kas, kor, ac, tacy=0., tacr=0., duv=1., bak=0., renk=KIR, dy=0., krl=None, elx=None, ks=.90, kirp=0.):
    T = Tuval(renk); baklava(T, SOM if renk == KIR else MAV); X = 960; G.thor(T, X, 640+dy, ks, kas=kas, kor=kor, bak=bak, kirp=kirp); r, al = G.duvak(X, 640+dy, ks, ac); al = al*duv if duv < 1 else al
    if krl is not None: yerlestir(KU, KA, krl, T.a); m = cv2.warpAffine(KA, (np.diag([.5, .5, 1.])@np.vstack([krl, [0, 0, 1]])@np.diag([2., 2., 1.]))[:2], (960, 540)) > .5; al[m] = 0
    if elx: L, mm = katman(lambda t: (t.cizgili([(elx[0]-300, elx[1]+330), (elx[0]-210, elx[1]+400), (elx[0]+6, elx[1]+30), (elx[0]-52, elx[1]-14)], (KAH, KREM), 26, 1.1), t.cizgi([(elx[0]-300, elx[1]+330), (elx[0]-210, elx[1]+400), (elx[0]+6, elx[1]+30), (elx[0]-52, elx[1]-14)], KAH, 9, True), el(t, *elx))); T.a[mm] = L[mm]; al[mm] = 0
    return T.a, (r, al) if duv > 0 else None, (X+6, 640+dy-248*ks/.86+tacy, 670*ks/.9, tacr) if tacy > -900 else None
A = lambda i, e=0: Z[i][e]
SOM_T = [A('A02')+.35+i*.25 for i in range(8)]; ISIR = [A('A01', 1)-.75, A('A01', 1)+.02, A('A01', 1)+.62]
def kare(t):
    s3, s4, s5, s6, s7, s8 = A('A03')-.35, A('A04')-.15, A('A05')-.30, A('A06')-.25, A('A07')-.30, A('A08')-.35
    if t < s3:                                                    # 1: sofra
        cene = 0.; yem = None; al = ss(sg(t, .15, .85)); kab = -8*yay(t, ISIR[0])-8*yay(t, ISIR[1])-8*yay(t, ISIR[2])
        at = 0.
        if t < A('A02')-.25:
            n = sum(t >= q for q in ISIR); I = [(20, -120, 190), (-40, -10, 250), (60, 40, 330)][:n]; at = ss(sg(t, ISIR[2]+.45, ISIR[2]+.85)); oy = 860-250*al+230*at
            yem = lambda T: (okuz(T, GX-30, oy, .62, [(X, Y, r) for X, Y, r in I], .02*math.sin(t*9)*al), [el(T, GX-30+q*205, oy+66*(1 if n < 3 else 0), .9, -q) for q in (1, -1)] if .2 < al and at < .2 else None)
        else:
            def yem(T):
                for i, q in enumerate(SOM_T):
                    x0 = 560+i*118; y0 = 890+44*(i % 2); u = sg(t, q-.30, q)
                    if t < q-.30: somon(T, x0, y0, .52, -.12)
                    elif t < q: somon(T, x0+(GX-x0)*u, y0+(560-y0)*u-260*math.sin(math.pi*u), .52+.06*u, -.12-1.4*u)
                    else: v = sg(t, q+.06, q+.42); somon(T, GX+20+(240-i*62)*v, 600+(905-600+34*(i % 2))*v-170*math.sin(math.pi*v), .44, 6.28*v+.3*math.sin(i*2.), 1)
            kab = sum(-7*yay(t, q, 5, 9) for q in SOM_T)
        e = .5*sg(t, 1.6, 2.4); a, o, tc = salon(t, tk=kab, yem=yem, elm=0 if t < A('A02')-.25 and al > .2 and at < .2 else 1, kirp=float(1.05 < t < 1.17 or abs(t-3.75) < .06), kas=.35, eg=(.10*e+.03*math.sin(t*2.1), .07*math.sin(t*1.3)+.12*e, -.16*e), tacy=kab*.8)
        return sonla(a, o, tc, 1, zoom=(1.+.05*sg(t, 0, s3), 1300, 560))
    if t < s4:                                                    # 2: damat duvağı aralar
        u = ss(sg(t, s3+.25, s3+1.5)); ac = .62*ss(sg(t, s3+1.35, s4-.25)); M = don(330+110*u, 650, 1.62, .02+.10*u, 960, 430); hx = 726; hy = 640+(30-ac*300)*.9+14
        a, o, tc = yakin(.25, 0., ac, krl=M, elx=(hx, hy+700*(1-ss(sg(t, s3+.55, s3+1.1))), 1.25, 1)); return sonla(a, o, tc, 2, zoom=(1.03+.05*sg(t, s3, s4), 900, 560))
    if t < s5:                                                    # 3: gözler, sonra sıçrayış
        t2 = A('A04')+(A('A04', 1)-A('A04'))*.42
        if t < t2:
            g = ss(sg(t, s4+.10, s4+.45)); a, o, tc = yakin(.25+.75*g, g, .80); F = sonla(a, o, tc, 2, zoom=(1.75+.25*sg(t, s4, t2), 966, 545)); return F*(1+.05*g*math.sin(t*31))
        u = sg(t, t2+.08, t2+.95); q = 1-(1-u)**2; x = 960+(250-960)*q; y = 430-300*math.sin(math.pi*u)+30*u; w = max(0., t-t2-.95); y += 46*ss(min(1, w/1.1)); M = don(x, y, 1-.36*q, -(math.pi*2+.62)*q+.18*yay(t, t2+.95, 2.4, 4)-.20*ss(min(1, w/1.1))+.05*yay(t, t2+1.55, 6, 6), 960, 430); c = -.10*ss(sg(t, t2+1.15, t2+1.5))
        a, o, tc = salon(t, kr=M, kas=1., kor=1., ac=.8, kirp=float(abs(t-t2-1.75) < .07), eg=(-.35*ss(sg(t, t2+.35, t2+.7))+c, 0, .22*ss(sg(t, t2, t2+.4)))); sh = 9*yay(t, t2+.95, 7, 6); return np.roll(sonla(a, o, tc, 1, zoom=(1.04, 960, 540)), int(sh), 0)
    if t < s6:                                                    # 4: Thor
        a, o, tc = yakin(1., 1., .80, kirp=float(abs(t-s5-1.55) < .06)); return sonla(a, o, tc, 2, zoom=(1.+.10*ss(sg(t, s5, s6)), 966, 560))
    if t < s7:                                                    # 5: parça parça giydirme
        a1, a2 = A('A06')+(A('A06', 1)-A('A06'))*.50, A('A06', 1)+.10; v = ss(sg(t, a1-.22, a1)); c = sg(t, a2-.26, a2); cy = -900+900*c*c+16*yay(t, a2, 4, 7); b = .9*math.sin(sg(t, s6+.3, s6+1.)*math.pi)-(.9*ss(sg(t, a2+.35, a2+.6)))
        a, o, tc = yakin(.45+.35*sg(t, a2, a2+.3), 0., .80-.80*0, tacy=cy, tacr=2.2*yay(t, a2, 3, 6), duv=v, bak=b, kirp=float(abs(t-a2-.30) < .07 or abs(t-s6-.18) < .05), dy=8*yay(t, a2, 3, 7)); 
        return sonla(a, o, tc if t > a2-.26 else None, 2, zoom=(1.02, 960, 540))
    if t < s8:                                                    # 6: çekiç
        T = Tuval(CIV); baklava(T, MAV, 130, 22); n = A('A07')+(A('A07', 1)-A('A07'))*.55; c = sg(t, n-.20, n); F = kumas(2).doku(T.a, yas=.7); w = 760; y = 1000-1100*(1-c*c)
        if t > n: r = (t-n)*1500; Y, X = np.mgrid[0:1080, 0:1920].astype(f32); d = np.sqrt((X-960)**2+((Y-760)*1.5)**2); q = np.exp(-((d-r)/110)**2)*math.exp(-(t-n)*2.4); gy = (Y-760)/(d+1)*q*26; gx = (X-960)/(d+1)*q*26; F = cv2.remap(F.astype(f32), X-gx, Y-gy, cv2.INTER_LINEAR, borderMode=cv2.BORDER_REFLECT)*(1-.32*q*np.clip((d-r)/110, -1, 1)*2)[..., None]
        F = metal.koy(F, CEK, 960, y, w, rot=0, golge=(10+60*(1-c), 26+150*(1-c), 18+30*(1-c), .62*c), isik=1.05); F = cv2.warpAffine(F.astype(f32), np.float32([[1.+.05*sg(t, n, s8), 0, -960*.05*sg(t, n, s8)], [0, 1.+.05*sg(t, n, s8), -600*.05*sg(t, n, s8)]]), (1920, 1080), borderMode=cv2.BORDER_REFLECT); return F
    u = sg(t, A('A08')+.7, D-1.75); a, o, tc = salon(t, kas=1., kor=1., ac=.8, eg=(.03*math.sin(t*2), .05*math.sin(t*1.4), 0)); Ks = kumas(1); n = Ks.satir.max()+1     # 7: örtü sökülür
    g = Ks.atki[:n]; sira = np.linspace(0, 1, n); f = np.clip((u*1.75-g*.55-.20*np.abs(sira-.5))/1., 0, 1)**1.5; sok = 1920-f*(1920+60); F = sonla(a, o, None, 1, sok=sok if u > 0 else None)
    q = 1-ss(sg(u, .42, .60)); F = metal.koy(F, TAC, tc[0], tc[1]+950*ss(sg(u, .45, .75))**2, tc[2], rot=-14*ss(sg(u, .45, .75)), golge=(7, 20, 13, .6)) if u < .8 else F
    n = D-1.75; c = sg(t, n-.18, n); F = metal.koy(F, CEK, 960+6*yay(t, n, 9, 9), 900-1000*(1-c*c), 560, golge=(10, 26, 22, .7*c), isik=.95) if c > 0 else F; return F*(1-ss(sg(t, D-.30, D-.05)))
if __name__ == '__main__':
    if sys.argv[1] == 'film':
        a, b = float(sys.argv[2]), min(D, float(sys.argv[3])); f0, f1 = round(a*FPS), round(b*FPS); y = f'{V}/pilot/p_{f0:05d}.mp4'; cv2.setNumThreads(1); p = subprocess.Popen(['ffmpeg', '-v', 'error', '-y', '-f', 'rawvideo', '-pix_fmt', 'bgr24', '-s', '1920x1080', '-r', str(FPS), '-i', '-', '-c:v', 'libx264', '-preset', 'veryfast', '-crf', '17', '-pix_fmt', 'yuv420p', y], stdin=subprocess.PIPE)
        for i in range(f0, f1): p.stdin.write((np.clip(kare(i/FPS), 0, 1)*255).astype(np.uint8).tobytes())
        p.stdin.close(); p.wait(); print(y)
    else:
        L = [(np.clip(kare(float(q)), 0, 1)*255).astype(np.uint8) for q in sys.argv[2:]]; L = [cv2.resize(q, (960, 540), interpolation=cv2.INTER_AREA) for q in L]; L += [np.zeros_like(L[0])]*(len(L) % 2); cv2.imwrite(V+'/film/'+sys.argv[1], np.vstack([np.hstack(L[i:i+2]) for i in range(0, len(L), 2)]), [1, 88])
