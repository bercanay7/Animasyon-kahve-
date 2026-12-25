"""F düğün, G yaşlı kadın, H çekiç, I son"""
from sahne import *; from bol1 import BOY, KAPI, ucus; from bol2 import lokigelin, serit, _sayfa, _kalem
def saman(T, t, t0, n=46, y0=-60, tav=700):
    for i in range(n):
        g = np.random.default_rng(i+11); x = g.uniform(40, 1880); u = sg(t, t0+g.uniform(0, 2.2), t0+g.uniform(.0, .01)+2.9+g.uniform(0, .8)); son_ = tav+g.uniform(-14, 210); y = y0+(son_-y0)*u**1.4 if u > 0 else -99; q = g.uniform(-3, 3)+u*g.uniform(-4, 4)
        if u > 0: T.yer(x+60*math.sin(u*5+i), y, 1., q if u < 1 else .15*g.uniform(-1, 1)); T.cizgi([(-46, 0), (46, 0)], KAH, 15); T.cizgi([(-42, 0), (42, 0)], (ALT, R('E2C27A'))[i % 2], 8); T.yer()
def F1(t, a, b):
    """telaş: kral masanın üstünde koşar, saman yağar"""
    k = S('F01', 'kalkın'); f = S('F01', "freyja"); n = (t-a)*5.5; X = 960+330*math.sin((t-a)*1.5); yon = 1 if math.cos((t-a)*1.5) > 0 else -1; hop = 46*abs(math.sin(n)); eg = (.16*abs(yay(t, k+.1, 1.5, 1.2)), 0, -.18*abs(yay(t, k+.3, 1.5, 1.2)))
    A_, _, _ = salon(t, gelin=False, kralvar=False, eg=eg); kk = 60*math.sin(n*1.0); ustune(A_, lambda T: thrym(T, X, 352-hop, .56, 'korku' if t > f-.1 else 'sirit', kol=(((-270, -60-kk), (-330, -260-kk*1.6)), ((270, -60+kk), (330, -260+kk*1.6))), rot=.08*math.sin(n), ayna=yon)); ustune(A_, lambda T: saman(T, t, k+.2)); return kumasa(A_, 1, zoom=(1.03+.05*sg(t, a, b), 960, 520))
def inek(t, x, y, sc, faz, r=R('26202A')):
    t.yer(x, y, sc); r2 = tuple(v*.6 for v in r)
    for i, a in enumerate((-190, -130, 130, 185)): t.dolu([(a-24, 40), (a+24, 40), (a+20, 230), (a-20, 230)], r2, KAH, 8)
    g = [(-270, -110), (-200, -160), (200, -160), (270, -110), (262, 40), (190, 80), (-190, 80), (-262, 40)]; t.dolu(g, r, kal=11); [t.dolu([(q-46, -60), (q, -100), (q+50, -40), (q+10, 10), (q-40, 0)], KETEN, None) for q in (-150, 30)]; t.dolu([(-60, 80), (40, 80), (24, 124), (-44, 124)], SOM, KAH, 7)
    n = 12*math.sin(faz); b = [(210, -180+n), (270, -240+n), (380, -230+n), (420, -130+n), (400, -60+n), (320, -50+n), (250, -90+n)]; t.dolu(b, r, kal=11); t.dolu([(340, -110+n), (424, -120+n), (404, -58+n), (330, -56+n)], SOM, KAH, 8); t.dolu([(318, -186+n), (346, -198+n), (366, -180+n), (342, -168+n)], KETEN, KIR2, 5); t.dolu([(338, -190+n), (350, -186+n), (340, -176+n)], KAH, None)
    for d in (0, 74): t.dolu([(270+d, -232+n), (246+d, -300+n), (276+d, -370+n), (300+d, -376+n), (284+d, -306+n), (312+d, -236+n)], R('E0B24C'), KAH, 9)
    t.yer()
def F2(t, a, b):
    h = S('F02', 'hazinem')-.12; f = S('F02', 'bir')-.12
    if t < h: T = Tuval(R('8D9660')); baklava(T, R('A9A56B'), 128, 20); T.dolu([(0, 860), (1920, 860), (1920, 1080), (0, 1080)], YES, KAH, 10); [inek(T, 60+i*560-(t-a)*130, 790+40*(i % 2), .98, t*4+i*1.3, (R('26202A'), R('7A3A22'))[i % 2]) for i in range(5)]; return kumasa(T.a, 1, zoom=(1.03, 960, 560))
    if t < f:
        T = Tuval(CIV); baklava(T, MAV, 130, 20); rn = np.random.default_rng(2)
        for i in range(90): u = gir(t, h+.0+i*.006, .35); x = 960+rn.normal(0, 300); y = 860-max(0, 330-abs(x-960)*.75)*rn.random(); yy = y-900*(1-u); r = rn.uniform(26, 44); c = (ALT, R('E0B24C'), ALT, KIR, R('C9CDCF'))[i % 5]; T.dolu([(x+math.cos(q)*r, yy+math.sin(q)*r*.8) for q in np.linspace(0, 2*math.pi, 9)[:-1]] if i % 3 else [(x, yy-r), (x+r*.8, yy), (x, yy+r), (x-r*.8, yy)], c, KAH, 7)
        T.dolu([(430, 830), (1490, 830), (1450, 1080), (470, 1080)], R('6B3A22'), KAH, 12); [T.dolu([(x, 830), (x+54, 830), (x+50, 1080), (x+4, 1080)], ALT, KAH, 8) for x in (520, 930, 1340)]; return kumasa(T.a, 1, zoom=(1.03, 960, 620))
    A_, _, _ = salon(t, gelin=False, yuz='opucuk' if t > S('F02', 'eksik')-.1 else 'sirit', eg=(0, .05*math.sin(t*3), 0)); p = sprite('freyja', 560); co = BOY(); h_, w_ = p.shape[:2]; x, y = 1430//2, 100; m = (p[:252, :, 3] > 127).astype(f32); co[y:y+252, x-w_//2:x-w_//2+w_] = m; co[352:] = 0; z = ss(sg(t, f, f+.5)); return kumasa(A_, 1, coz=co*z, zoom=(1.04+.05*sg(t, f, b), 1200, 520))
def F3(t, a, b):
    """sofra: kemikler; gelin sıradaki yemeğe bakar"""
    k = S('F03', 'öküzü')-.1; k2 = S('F03', 'somonları')-.1; h = gir(t, a, .55)
    def on(T):
        z = gir(t, k, .25); z > .02 and iskelet(T, 610, 880-260*(1-z), .72)
        for i in range(8): z = gir(t, k2+i*.05, .22); z > .02 and somon(T, 1090+(i % 4)*190+40*(i//4), 850+(i//4)*110-300*(1-z), .52, .12*math.sin(i*2.), 2)
    A_, o, tc = salon(t, on=on, bak=-.9*sg(t, k, k+.2)*(1-sg(t, k2, k2+.2)), baky=0 if 0 else 0, sal=0, tk=560*(1-h), kirp=kirpma(t), eg=(.08*sg(t, k, k+.3), .10*sg(t, k, k+.3), -.12*sg(t, k2, k2+.3)), yuz='sakin' if t < k else 'korku') if False else salon(t, on=on, bak=-.9*sg(t, k, k+.2)*(1-sg(t, k2, k2+.2)), tk=560*(1-h), kirp=kirpma(t), eg=(.08*sg(t, k, k+.3), .10*sg(t, k, k+.3), -.12*sg(t, k2, k2+.3)), yuz='sirit' if t < k else 'sakin')
    return kumasa(A_, 1, o, met_=[tac(tc)], zoom=(1.03+.06*sg(t, a, b), 1100, 620))
def F4(t, a, b):
    """örtünün üstündeki nakışlar yenir; sonra üç fıçı"""
    k = S('F04', 'üstüne')-.15
    if t < k:
        IK = [(180, 0), (420, 1), (660, 2), (1260, 0), (1500, 1), (1740, 2), (300, 2), (540, 0), (1380, 2), (1620, 0)]; T0 = [a+.35+i*.27 for i in range(10)]; ag = max([math.sin(math.pi*sg(t, q+.14, q+.40)) for q in T0]); kab = sum(-7*yay(t, q+.32, 6, 10) for q in T0)
        def ik(T, x, y, c, s, r=0.): T.yer(x, y, s, r); [lambda: (T.dolu([(0, -58), (48, 0), (0, 58), (-48, 0)], KIR, KAH, 9), T.dolu([(0, -26), (22, 0), (0, 26), (-22, 0)], ALT, None)), lambda: (T.dolu([(-60, 24), (-40, -30), (0, -52), (40, -30), (60, 24)], ALT, KAH, 9), T.dolu([(-70, 20), (70, 20), (56, 50), (-56, 50)], MAV, KAH, 8))][c](); T.yer()
        IK = [(x, c if c != 2 else 1) for x, c in IK]
        def on(T):
            T.dolu([(-20, 800), (1940, 792), (1940, 1100), (-20, 1100)], KREM, KAH, 10); T.disli((0, 1060), (1920, 1060), CIV, 30, 40, 1); T.cizgi([(0, 1036), (1920, 1032)], KIR, 9)
            for i, (x, c) in enumerate(IK):
                y = 880+(i >= 6)*90; u = sg(t, T0[i], T0[i]+.32)
                if u < 1: ik(T, x+(960-x)*ss(u), y+(560-y)*ss(u)-120*math.sin(math.pi*u), c, .92-.3*u, 5*u)
                else: T.cizgi([(x-30, y+10), (x-8, y+14)], R('B9A98A'), 6); T.cizgi([(x+10, y+4), (x+26, y+8)], R('B9A98A'), 6)
        A_, o, tc = yakin(.35, 0., 0., Y=470+kab, sc=.78, agiz=ag, on=on, bak=.9*math.sin(t*4)); o[1][270:325, 400:560] *= (1-ag); return kumasa(A_, 2, o, met_=[tac(tc, kab*.5)], zoom=(1.03, 960, 540))
    u_ = [S('F04', 'üç')-.1, S('F04', 'fıçı')+.1, S('F04', 'bal')+.15]; tk = 0.; T = 0
    def fici(T, x, y, s, r, dolu_=True): T.yer(x, y, s, r); p = [(-130, -190), (130, -190), (165, 0), (130, 190), (-130, 190), (-165, 0)]; T.dolu(p, R('8A4526'), KAH, 11); T.cizgili(p, (R('8A4526'), R('A65A30')), 44, 0); T.cizgi(p, KAH, 11, True); [T.dolu([(-150+abs(q)*.1, q-14), (150-abs(q)*.1, q-14), (150-abs(q)*.1, q+14), (-150+abs(q)*.1, q+14)], ALT, KAH, 7) for q in (-110, 110)]; T.yer()
    j = sum(t >= q for q in u_)-1
    def on(T):
        for i, q in enumerate(u_):
            v = sg(t, q, q+.5); w = sg(t, q+.5, q+.85); x0 = (300, 1620, 960)[i]
            if w > 0: x1 = (250, 1670, 520)[i]; fici(T, 960+(x1-960)*w, 550+(980-550)*w-260*math.sin(math.pi*w), .62, w*(6.28+1.4)*(1 if i % 2 else -1))
            elif v > 0: fici(T, x0+(960-x0)*ss(min(1, v*2)), 1200-650*ss(min(1, v*2)), 1., -.9*ss(max(0, v*2-1))); s_ = 960
            else: fici(T, x0, 1230, 1., 0)
    A_, o, tc = yakin(.3, 0., .25, Y=640, sc=.82, agiz=.7*(0 <= j and t-u_[j] < .5), on=on, kirp=float(t > u_[2]+.95 and t < u_[2]+1.15), bak=0.); return kumasa(A_, 2, o, met_=[tac(tc)], zoom=(1.02+.06*sg(t, k, b), 960, 540))
def F5(t, a, b):
    k = S('F05', 'böyle'); A_, o, tc = salon(t, yuz='korku' if t < k else ('sirit' if t > S('F05', 'görmedim') else 'sakin'), krM=KM(rot=-.10*sg(t, a, a+.3)+.12*ss(sg(t, k, k+.4))+.04*math.sin(t*6)*(k < t < b-.5)), bak=-.9, kas=.5, kirp=kirpma(t), eg=(.12*sg(t, a+.4, a+.8), 0, -.2)); return kumasa(A_, 1, o, met_=[tac(tc)], zoom=(1.42+.05*sg(t, a, b), 1270, 430))
def F6(t, a, b):
    """hizmetçi masanın altından fırlar"""
    n = S('F06', 'hemen')-.15; s8 = S('F06', 'sekiz'); c = S('F06', 'buraya')
    if s8-.12 <= t < c-.15:                                                        # sekiz gece: yakın plan, aylar birer birer doğar
        T = Tuval(R('1D2B40')); baklava(T, R('2A3D5A'), 130, 18)
        for i in range(8):
            z = gir(t, s8+i*.16, .30); X, Y = 168+i*226, 250-150*math.sin(math.pi*i/7)+90*(1-z)
            if z > .03: T.yer(X, Y, z); T.dolu([(math.cos(q)*88, math.sin(q)*88) for q in np.linspace(0, 2*math.pi, 17)[:-1]], KETEN, KAH, 11); T.icine([(math.cos(q)*80, math.sin(q)*80) for q in np.linspace(0, 2*math.pi, 17)[:-1]], lambda T: T.dolu([(math.cos(q)*84-(i-3.5)*34, math.sin(q)*84) for q in np.linspace(0, 2*math.pi, 17)[:-1]], R('9AA5AB'), None)); T.yer()
        A_ = T.a; lokigelin(A_, 960, 2350, 1950, t, kirp=kirpma(t, s8+1.3), bas=.09*math.sin(t*6)); return kumasa(A_, 2, zoom=(1.02+.05*sg(t, s8, c), 960, 560))
    h = gir(t, n, .30); y = 1080+900*(1-h)-14*max(0, yay(t, n+.3, 3, 5))
    A_, o, tc = salon(t, yuz='sakin' if t < c else 'opucuk', krM=KM(dx=-120, rot=.05*math.sin(t*2)), bak=-1., kas=.9*sg(t, c, c+.3)+.3, kirp=kirpma(t+.4), eg=(.1, 0, -.2)); g = A_.copy(); lokigelin(A_, 1130, y+330, 1130, t, kirp=kirpma(t, c+.8), bas=.06*math.sin(t*8)*(n < t < b-.4)+.10*sg(t, c, c+.4)); mk = (A_ != g).any(-1); o[1][mk] = 0; A_[MASA & (np.arange(540)[:, None] > 392)] = A_[MASA & (np.arange(540)[:, None] > 392)]
    return kumasa(A_, 1, o, met_=[tac(tc)], zoom=(1.04+.04*sg(t, a, b), 1100, 560))
def F7(t, a, b):
    """aynı an bu kez duvağın içinden: gelinin gözünden kral"""
    e = S('F07', 'eğildi'); g = S('F07', 've')-.12; f = S('F07', 'geri')-.05; ac = ss(sg(t, e-.2, g-.05)); u = sg(t, f, f+.9); T = Tuval(KIR); baklava(T, SOM, 128, 18); T.a = np.vstack([cv2.resize(BOS[60:350, 60:560], (960, 540), interpolation=cv2.INTER_LINEAR)]).copy()*(.75) if 1 else T.a
    y0 = ss(sg(t, a, e+.2)); sc = 1.6+1.5*y0; sc = sc*(1-u)**1.6+.20*u if u > 0 else sc; X = 960-190*(1-y0)*(1-u)-60*u; Y = 700+(-60 if 0 else 0)-200*math.sin(math.pi*u)-140*u+20*math.sin(t*4)*(u == 0); T.a = egil(T.a, 790, 1080, 420, .16*ss(sg(t, f+.7, f+1.1))) if u > .6 else T.a; u < .96 and kral(T.a, don(X, Y+60*(1-u), sc, .04*math.sin(t*5)*(u == 0)-5.2*u, 1000, 350), 'opucuk' if t < g+.05 else 'korku')
    r = Tuval(KETEN); al = np.zeros((540, 960), f32); hy = 1080-1500*ac; T_ = Tuval((0., 0., 0.)); T_.dolu([(-40, -40), (1960, -40), (1960, hy), (-40, hy)], (.46,)*3, None); [T_.cizgi([(x, -40), (x+40*math.sin(x), hy)], (.74,)*3, 16) for x in range(60, 1920, 190)]; [T_.dolu([(x+95*(j % 2)+dx, hy-130-j*190+dy) for dx, dy in ((0, -22), (18, 0), (0, 22), (-18, 0))], (.96,)*3, None) for j in range(7) for x in range(60, 1920, 190) if hy-130-j*190 > -20]; T_.cizgi([(-40, hy), (1960, hy)], (1.,)*3, 30); r.cizgi([(-40, hy-8), (1960, hy-8)], KIR, 13); al = T_.a[..., 0]
    F = kumasa(T.a, 2, (r.a, al), zoom=(1.03, 960, 540)); return F*(1+.35*math.exp(-(t-g)*7)*(t > g))
def F8(t, a, b):
    """yalnız gözler: karanlıkta iki ateş; kralın sesi titrer"""
    k = S('F08', 'ateş'); u = ss(sg(t, a, k+.4)); T = Tuval(R('140E10')); sc = 1.35+.75*u; f = .5+.5*math.sin(t*9); G.thor(T, 960, 560+104*sc-10, sc, giysi='er', govde=False, kas=1., kor=1.); Yy, Xx = np.mgrid[0:540, 0:960].astype(f32); m = np.zeros((540, 960), f32)
    for s in (1, -1): d = np.sqrt(((Xx*2-(960+s*108*sc))/(150*sc))**2+((Yy*2-(560-10))/(92*sc))**2); m = np.maximum(m, np.clip(1.9-d*1.15, 0, 1))
    m = np.clip(m*(.86+.14*f), 0, 1)[..., None]; A_ = T.a*m+np.array(R('140E10'), f32)*(1-m); T.a = A_
    if t > k-.3:
        q = ss(sg(t, k-.3, k+.4))
        for s in (1, -1): [alev_(T, 960+s*(108+dx)*sc, 556-26*abs(dx)/44*sc*0, (60+34*math.sin(t*11+i*2+s))*sc*q*.9, 20*sc, t*12+i*2) for i, dx in enumerate((-44, 0, 44))]
    return kumasa(T.a, 3, zoom=(1.02+.05*sg(t, a, b), 960, 540), yas=.4, isik=1.05+.12*f*u)
def alev_(t, x, y, h, w, faz):
    for i, c in enumerate((KIR, TURUN, R('F2B24A'))): k = 1-.30*i; s = 9*math.sin(faz+i); t.dolu([(x-w*k, y), (x-w*.6*k+s*.4, y-h*.5*k), (x+s, y-h*k), (x+w*.6*k+s*.3, y-h*.5*k), (x+w*k, y)], c, None)
def F9(t, a, b):
    k = S('F09', 'sekiz'); T = Tuval(R('B9845A')); baklava(T, R('CFA071'), 128, 20); A_ = T.a; lokigelin(A_, 900, 2010, 1900, t, kirp=float(k+.2 < t < S('F09', 'gözünü')+.1 or abs(t-S('F09', 'kırpmadı')-.25) < .08 or abs(t-S('F09', 'kırpmadı')-.5) < .08), bas=.10*math.sin((t-a)*4)*(t < b-.4)); return kumasa(A_, 2, zoom=(1.04+.05*sg(t, a, b), 930, 330))
def F10(t, a, b):
    """kral yerine döner; gözler hâlâ yanıyor, o önüne bakar"""
    k = S('F10', 'ona'); u = ss(sg(t, a+.1, k+.2)); X = -330*(1-u); hp = 24*abs(math.sin(u*14))*(u < 1); A_, o, tc = salon(t, krM=KM(dx=X, dy=-hp, rot=.05*math.sin(u*14)*(u < 1)-.05*sg(t, k, k+.4)), yuz='korku' if t < k-.3 else ('sakin' if t < k+1.0 else 'sirit'), ac=.8-.8*ss(sg(t, k-.2, k+.9)), kas=1., kor=1., bak=-.9, kirp=0., eg=(-.3*(1-u), 0, -.1)); return kumasa(A_, 1, o, met_=[tac(tc)], zoom=(1.04+.10*ss(sg(t, k, b)), 1250, 480))
# ---------- G: yaşlı kadın ----------
def kapisalon(T):
    T.a[:] = R('8E2A24'); [T.dolu([(x+64*(j % 2)+dx, 170+j*110+dy) for dx, dy in ((0, -16), (12, 0), (0, 16), (-12, 0))], R('B07A62'), None) for j in range(6) for x in range(60, 1920, 128)]
    T.dolu([(0, 830), (1920, 826), (1920, 1080), (0, 1080)], R('4A1E1A'), KAH, 11); T.disli((0, 828), (1920, 824), ALT, 22, 48, 1); T.dolu([(1120, 830), (1120, 210), (1560, 200), (1560, 830)], R('5A3324'), KAH, 14); T.dolu([(1176, 830), (1176, 270), (1504, 262), (1504, 830)], R('D9B27A'), KAH, 10)
    T.icine([(1180, 830), (1180, 274), (1500, 266), (1500, 830)], lambda T: (T.dolu([(1150, 640), (1230, 520), (1290, 560), (1390, 430), (1520, 600), (1520, 840), (1150, 840)], R('4E7A76'), KAH, 8), T.dolu([(1340, 500), (1390, 430), (1440, 495), (1400, 520)], KREM, None), T.dolu([(1150, 740), (1520, 720), (1520, 840), (1150, 840)], YES, KAH, 8)))
    T.dolu([(1560, 200), (1690, 150), (1690, 900), (1560, 830)], R('6B3A22'), KAH, 12); [T.dolu([(1564, y), (1686, y-34), (1686, y+2), (1564, y+36)], ALT, KAH, 7) for y in (330, 640)]          # açık tahta kapı; kemer niş okunduğu için düz
def G1(t, a, b):
    """eşikte küçük bir kadın"""
    z = S('G01', 'şiir'); u = sg(t, a+.4, z+.6); T = Tuval(); kapisalon(T); T.dolu([(1180, 834), (1500, 832), (1210, 1080), (700, 1080)], R('8A5A38'), None); A_ = T.a; X = 1340-330*ss(u); ad = math.sin(t*7)*(0 < u < 1); oyuncu(A_, 'kizkardes', X, 850+90*ss(u), 600+150*ss(u), kirp=kirpma(t), egik=.03*ad, bas=.05+.05*math.sin(t*1.7)); G2_ = ss(sg(t, z-.2, z+.5))
    return kumasa(A_, 1, zoom=(1.02+.12*sg(t, a, b)+.16*G2_, X, 560), isik=1.)
def halkalar(T, x, y, s, isil=0.):
    for i, dy in enumerate((-70, 0, 70)): T.dolu([(x-104*s, y+(dy-26)*s), (x+104*s, y+(dy-34)*s), (x+108*s, y+(dy+22)*s), (x-108*s, y+(dy+30)*s)], KIR, KAH, 9); [T.dolu([(x+(q*52)*s+dx*s, y+(dy-2+dz)*s) for dx, dz in ((0, -17), (14, 0), (0, 17), (-14, 0))], ALT, None) for q in (-1, 0, 1)]; T.cizgi([(x-96*s, y+(dy-20)*s), (x+96*s, y+(dy-28)*s)], R('E58A6A'), 6)
def G2(t, a, b): return np.ascontiguousarray(_G2(t, a, b)[:, ::-1])          # kadın kapı tarafında, sağda (G1 ve G3 ile aynı)
def _G2(t, a, b):
    """kolundaki halkalar"""
    k = S('G02', 'kolundaki')-.15; T = Tuval(R('8E2A24')); baklava(T, R('B07A62'), 128, 18); e = gir(t, a+.05, .5)
    if t < k: G.thor(T, 1330, 560, .92, giysi='gelin', kas=.45, bak=-.8, baky=.6, kirp=kirpma(t)); A_ = T.a; r, al = G.duvak(1330, 560, .92, .55); mk = oyuncu(A_, 'kizkardes', 480, 1900, 1500, kirp=kirpma(t+.6), bas=.06*math.sin(t*4)-.04, ayna=False); al[mk] = 0; return kumasa(A_, 2, (r, al), met_=[tac(G.tacyer(1330, 560, .92))], zoom=(1.02+.04*sg(t, a, k), 900, 560))
    T = Tuval(R('8E2A24')); baklava(T, R('B07A62'), 128, 18); p = [(1990, 300), (1180, 470), (620, 620)]; G.uzuv(T, p, 420, MAV, 13, CIV); T.yer(560, 640, 2.6); G.pence(T, 0, 0, 1.25); T.yer(1010, 520, 2.02, -.23+math.pi/2); halkalar(T, 0, 0, 1.); T.yer(); h = gir(t, S('G02', 'kırmızı')-.1, .6); ustune(T.a, lambda T: (G.uzuv(T, [(560, 1250), (700, 980), (900+20*math.sin(t*3), 800-60*h)], 110, KAH, 10, R('3A3440')), T.yer(915+20*math.sin(t*3), 780-60*h, 1.25, -.5), G.pence(T, 0, 0, 1.), T.yer())); return kumasa(T.a, 2, zoom=(1.02+.05*sg(t, k, b), 1000, 560))
def G3(t, a, b):
    """seni severim: kadın yukarı bakar, gelin duvağın içinde kıpırdamaz"""
    T = Tuval(); kapisalon(T); T.dolu([(0, 830), (1920, 826), (1920, 1080), (0, 1080)], R('4A1E1A'), KAH, 11); G.tam(T, 640, 1130, .43, 'gelin', halka=True, kas=.5, bak=.8, baky=.8, kirp=kirpma(t+.2)); r, al = G.duvak(640, 1130-2060*.43, .43, .1, 5*math.sin(t)); A_ = T.a; mk = oyuncu(A_, 'kizkardes', 1120, 1070, 770, kirp=kirpma(t), bas=-.16*ss(sg(t, a+.2, a+.8))+.02*math.sin(t*3), ayna=True); al[mk] = 0; return kumasa(A_, 1, (r, al), met_=[tac(G.tacyer(640, 1130-2060*.43, .43))], zoom=(1.02+.09*ss(sg(t, a, b)), 860, 520))
# ---------- H: çekiç ----------
def H1(t, a, b):
    k = S('H01', 'çekici'); c = S('H01', 'kucağına'); A_, o, tc = salon(t, krM=KM(dy=-22*gir(t, k-.1, .3), rot=.05*math.sin(t*7)*(t > k)), yuz='sirit', kas=.3+.6*ss(sg(t, k, k+.5)), bak=-.9 if t < c else 0., ac=0., eg=(.12*sg(t, k, k+.3), 0, -.1), kirp=float(abs(t-k-.4) < .07)); return kumasa(A_, 1, o, met_=[tac(tc)], zoom=(1.03+.12*ss(sg(t, a, b)), 1210, 500))
def H2(t, a, b):
    """çekiç yerin altından çıkar, devlerin elinde gelir, kucağa iner"""
    m = S('H02', 'çekici')+.25; n = S('H02', 'getirtti')+.1
    if t < m:
        u = ss(sg(t, a, m)); H = 300; kay = (1-u)*(8*H+140); T = Tuval(R('8E2A24')); C = [('8C6B3C', 'C39F5C'), ('6B3A22', 'A65A30'), ('4E5A44', '7E7F58'), ('8E2A24', 'CF7C62'), ('3A4A5C', '3F6C88'), ('5A3324', '8A4526'), ('26303E', '4E7A76'), ('201A22', '5A3A44')]
        for i, (p, q) in enumerate(C):
            y = 420+i*H-kay
            if -H < y < 1100: T.dolu([(0, y), (1920, y), (1920, y+H), (0, y+H)], R(p), None); T.disli((0, y+2), (1920, y+2), R(q), 70, 64, 1); T.cizgi([(0, y), (1920, y)], KAH, 9); [T.dolu([(80+j*160+60*(i % 2), y+148), (110+j*160+60*(i % 2), y+170), (80+j*160+60*(i % 2), y+192), (50+j*160+60*(i % 2), y+170)], R(q), None) for j in range(12)]
        y = 420+8*H-kay; y < 1080 and T.dolu([(0, y), (1920, y), (1920, 3000), (0, 3000)], R('120F14'), KAH, 9); return metal.koy(kumasa(T.a, 1), CEK, 960+5*math.sin(t*30), 820, 470, golge=(0, 34, 34, .8), isik=.75+.3*u)
    T = Tuval(KIR2); T.cizgili([(0, 0), (1920, 0), (1920, 1080), (0, 1080)], (KIR, KIR2, KIR, CIV), 150, 0); T.dolu([(520, -20), (1400, -20), (1480, 1100), (440, 1100)], KREM, KAH, 12); T.icine([(530, -10), (1390, -10), (1470, 1090), (450, 1090)], lambda T: [T.dolu([(520+i*150+75*(j % 2), 90+j*180-70), (570+i*150+75*(j % 2), 90+j*180), (520+i*150+75*(j % 2), 90+j*180+70), (470+i*150+75*(j % 2), 90+j*180)], (SOM, ALT)[j % 2], KIR2, 7) for j in range(7) for i in range(8)]); T.dolu([(0, -20), (1920, -20), (1920, 90), (0, 90)], ALT, KAH, 11)
    c = sg(t, m+.1, n); c = c*c; sk = 10*max(0, yay(t, n, 4, 7)); hh = 120*ss(sg(t, n+.15, n+.75))
    for s in (1, -1): G.uzuv(T, [(960+s*1050, 330), (960+s*700, 560), (960+s*(470-hh*1.3), 700)], 220, MAV, 12, CIV); T.yer(960+s*(640-hh*.75), 604, 1.08, -s*.50+math.pi/2); halkalar(T, 0, 0, 1.); T.yer(960+s*(440-hh*1.3), 706, 2.1, 0, s); G.pence(T, 0, 0, 1.); T.yer()
    y = -120+(960+120)*c; F = kumasa(T.a, 2); d_ = lambda T: [(G.uzuv(T, [(960+s*620, y-1200), (960+s*430, y-820), (960+s*250, y-430)], 170, R('4F6158'), 11), T.yer(960+s*236, y-400, 1.9), G.pence(T, 0, 0, 1.), T.yer()) for s in (1, -1)]
    F = dalga(F, 960, 760, t, n, 30, 1500); F = metal.koy(F, CEK, 960, y+sk, 640, golge=(8+40*(1-c), 24+120*(1-c), 20+26*(1-c), .7), isik=1.05+.4*math.exp(-abs(t-n-.05)*8)); return F
def H3(t, a, b):
    """yürek göğsünde güldü: göğüs yakın plan, kumaş içeriden vurur; sonra duvağın altındaki ağız. (parlayan kalp + önden örtülü figür Kutsal Kalp okunuyordu, kalp çizilmez)"""
    g = S('H03', 'güldü')-.1; y = S('H03', 'yüreği')-.2; dl = a+.05
    if t < g+.02:
        vur = max(0, math.sin((t-y)*7.2))**6*(t > y); T = Tuval(MAV); T.cizgili([(500, 0), (1420, 0), (1360, 1080), (560, 1080)], (KIR, ALT, KIR, KREM), 96, 0.); T.cizgi([(500, 0), (560, 1080)], KAH, 12); T.cizgi([(1420, 0), (1360, 1080)], KAH, 12); G.thor(T, 960, -420-10*vur, 1.75, giysi='gelin', govde=False, kas=.5, kolye=0.)
        for i in range(9): v = (i-4)/4.; X, Yy = 960+v*560, 640-230*v*v-46*vur*(1-abs(v))*(1 if i % 2 else .6); T.dolu([(X, Yy-74), (X+54, Yy), (X, Yy+80), (X-54, Yy)], ALT if i % 2 else KREM, KAH, 11)
        F = kumasa(T.a, 2, zoom=(1.03+.05*sg(t, a, g), 1000, 620)); Yy, Xx = np.mgrid[0:1080, 0:1920].astype(f32); d = np.sqrt((Xx-1130)**2+((Yy-690)*1.15)**2); q = np.exp(-(d/330)**2)
        if vur > .01: F = cv2.remap(F.astype(f32), Xx-(Xx-1130)*q*.20*vur, Yy-(Yy-690)*q*.20*vur, cv2.INTER_LINEAR, borderMode=cv2.BORDER_REFLECT)
        w = np.clip(1.35-d/1150, .34, 1)[..., None]; k = .66+.34*sg(t, y, g); return F*w*(k+.30*vur*q[..., None])
    gul = abs(math.sin((t-g)*15))*math.exp(-(t-g)*.8); s = ss(sg(t, g, g+.4)); A_, o, tc = yakin(.75, 1., .22, Y=250-9*gul, sc=1.42, agiz=-1.15*s, renk=R('3A1412'), baklavali=False, kolye=1.); return kumasa(A_, 2, o, zoom=(1.02+.05*sg(t, g, b), 960, 430), isik=.86)
def coz_oyuncu(ad_m, u, tohum=0, yon=1):
    """bir figür satır satır sökülür: maskesi içinde aşağıdan yukarı"""
    ys = np.where(ad_m.any(1))[0]; y0, y1 = (ys.min(), ys.max()) if len(ys) else (0, 1); g = cv2.GaussianBlur(np.random.default_rng(tohum).random((540, 960), f32), (0, 0), 6); g = (g-g.min())/(g.max()-g.min()); Y = np.arange(540)[:, None].astype(f32); return np.where(ad_m, np.clip((u*1.5-(y1-Y)/(y1-y0+1)-g*.35+.0)/.16, 0, 1), 0).astype(f32)
def iplik(T, x, y, u, r, n=7, tohum=0):
    """söküleni çeken iplikler: figürden çekicin gittiği yöne savrulur"""
    g = np.random.default_rng(tohum)
    for i in range(n): a = g.uniform(-.5, .5); L = u*g.uniform(300, 900); x0_ = x+g.uniform(-60, 60); y0_ = y+g.uniform(-160, 160); p = [(x0_+L*q*1.3, y0_+math.sin(q*5.5+i+u*7)*70*q+a*L*q) for q in np.linspace(0, 1, 22)]; T.cizgi(p, KAH, 12); T.cizgi(p, r[i % len(r)], 6)
def H4(t, a, b):
    """Thrym: tek vuruş; kral sökülür"""
    n = S('H04', "thrym'i")+.12; u = sg(t, n+.10, n+1.4); z = ss(sg(t, a, n-.35)); X = GX-100*z; tk = -90*z; on, e, ac_, mas = thorvur(t, n, -1, X, tk); A_, o, tc = salon(t, kralvar=False, kas=1., kor=1., ac=.8, sal=X-GX, tk=tk, elm=0, kollar=False, kork=t > n-.3, bak=-.6, eg=(-.2*sg(t, n, n+.2), 0, .1), on=lambda T: on(T)); m = mas()[0] | (o[1] > .3)
    E = Tuval(YOK); mk = kral(E.a, KM(dx=-46*sg(t, n, n+.12), rot=-.18*ss(sg(t, n, n+.2))), 'sirit' if t < n-.42 else 'korku'); iz = katman(lambda T: yay_izi(T, t, n, -1, X, tk=tk))[1]; g = mk & ~MASA & ~m & ~iz; A_[g] = E.a[g]; co = coz_oyuncu(g, u, 3); A0 = A_.copy(); T = Tuval(); T.a = A_; 0 < u < 1 and iplik(T, 900, 480, u*(1-u)*3, (KREM, KAH, KIR, ALT), 9, 5); T.a[m] = A0[m]; F = kumasa(T.a, 1, o, coz=co, met_=[tac(tc)]); F = dalga(F, 900, 460, t, n, 34, 1700); F = cekicli(F, e, ac_, yon=-1)
    F = cv2.warpAffine(F.astype(f32), np.float32([[1.06, 0, -60], [0, 1.06, -30]]), (1920, 1080), borderMode=cv2.BORDER_REFLECT); return F*(1+.40*math.exp(-(t-n)*10)) if t > n else F
def H5(t, a, b):
    """soyu: Thor masa boyunca yürür, dört vuruş; her vuruşta salonun bir parçası çözgüye döner"""
    n0 = S('H05', 'bütün')-.1; N = [n0, n0+.50, n0+1.0, n0+1.5]; HED = [(445, -1, 900), (1745, 1, 1290), (1250, 1, 800), (700, -1, 1160)]; i = sum(t > q+.12 for q in N[:-1]); tk = -90
    p0 = GX-100 if i == 0 else HED[i-1][2]; t0 = a if i == 0 else N[i-1]+.10; X = p0+(HED[i][2]-p0)*ss(sg(t, t0, N[i]-.12)); L = (N[i-1], HED[i-1][1], X) if i else None; on, e, ac_, mas = thorvur(t, N[i], HED[i][1], X, tk, L); A_, o, tc = salon(t, kralvar=False, kas=1., kor=1., ac=.8, sal=X-GX, tk=tk-26*abs(math.sin(math.pi*sg(t, t0, N[i]-.12))), elm=0, kollar=False, kork=True, bak=.6*HED[i][1], on=lambda T: on(T)); m, alt, ga = mas(); m = m | (o[1] > .3)
    co = BOY(); E_ = Tuval(YOK); k_ = kral(E_.a, KM(dx=-46, rot=-.18), 'korku') & ~MASA; co[k_] = 1.; Yy, Xx = np.mgrid[0:540, 0:960].astype(f32); g = cv2.GaussianBlur(np.random.default_rng(7).random((540, 960), f32), (0, 0), 12); g = (g-g.min())/(g.max()-g.min())
    for (x, _, _), n in zip(HED, N): d = np.sqrt((Xx*2-x)**2+((Yy*2-420)*.8)**2); co = np.maximum(co, np.clip((sg(t, n, n+.9)*640-d*.62-g*160)/60, 0, 1)*(t > n))
    alt &= co > .5; A_[alt] = ga[alt]; m = m | alt; eski = m; m = pusul(m, 34) if co[395:, max(0, int(X/2)-150):int(X/2)+150].mean() > .5 else m; co = np.where(m, 0, np.where(eski, 1., co)).astype(f32); A0 = A_.copy(); T = Tuval(); T.a = A_; [iplik(T, x, 480, (lambda u: u*(1-u)*3.2)(sg(t, n, n+.8)), (KREM, KAH, KIR, MAV), 6, j+20) for j, ((x, _, _), n) in enumerate(zip(HED, N)) if n < t < n+.8]; T.a[m] = A0[m]; F = kumasa(T.a, 1, o, coz=co, met_=[tac(tc)])
    for (x, _, _), n in zip(HED, N): F = dalga(F, x, 460, t, n, 26, 1700) if n < t < n+.5 else F; F = F*(1+.28*math.exp(-(t-n)*12)) if n < t < n+.6 else F
    F = cekicli(F, e, ac_, yon=HED[i][1]); return cv2.warpAffine(F.astype(f32), np.float32([[1.06, 0, -60], [0, 1.06, -30]]), (1920, 1080), borderMode=cv2.BORDER_REFLECT)
def telzemin(T, coz=None): return np.ones((540, 960), f32)
def H6(t, a, b):
    """en son yaşlı kadın: çıplak çözgünün üstünde tek başına; çekicin gölgesi"""
    k = S('H06', 'yaşlı'); n = S('H06', 'kadını', 1)+.55; T = Tuval(KAH); u = sg(t, n, n+1.); A_ = T.a; mk = oyuncu(A_, 'kizkardes', 1010, 930, 640, kirp=float(abs(t-k-.3) < .07), bas=-.10*ss(sg(t, k-.3, k+.4))); co = np.where(mk, 0., 1.).astype(f32); T.a = A_; t0 = T.a.copy(); T.dolu([(1000-86, 924), (1000+110, 924), (1000+110, 938), (1000-86, 938)], KAH, None); F = kumasa(T.a, 1, coz=co, zoom=None); g = ss(sg(t, k-.1, n)); sh = np.zeros((1080, 1920), f32); h, w = CEK.shape[:2]; W_ = int(520+900*g); al = cv2.resize(CEK[..., 3], (W_, int(h*W_/w))).astype(f32)/255; X, Y = int(1010-W_/2+500*(1-g)), int(560-al.shape[0]/2-500*(1-g)); y0, y1, x0, x1 = max(0, Y), min(1080, Y+al.shape[0]), max(0, X), min(1920, X+W_); 
    if y1 > y0 and x1 > x0: sh[y0:y1, x0:x1] = al[y0-Y:y1-Y, x0-X:x1-X]
    sh = cv2.warpAffine(sh, cv2.getRotationMatrix2D((1010, 560), 34-16*g, 1.), (1920, 1080)); sh = cv2.GaussianBlur(sh, (0, 0), 14)[..., None]; F = F*(1-.72*sh*sg(t, k-.1, k+.4)); return F*(1-(t >= n))
def H7(t, a, b):
    """halka düşer, döner, durur"""
    k = S('H07', 'çekiç')-.05; F = kumas(1).tel().copy()*.95; u = sg(t, a+.15, a+.75); y = 700-900*(1-u*u); w = t-(a+.75); z = 20*abs(math.sin(w*9))*math.exp(-w*2.6) if w > 0 else 0; q = math.exp(-max(0, w)*1.5); ey = .30+.55*abs(math.cos(max(0, w)*(5+3*w)))*q if w > 0 else .8; X = 860+110*sg(t, a+.75, a+2.2)
    T = Tuval(YOK); p = [(X+math.cos(v)*150, y-z+math.sin(v)*150*ey) for v in np.linspace(0, 2*math.pi, 29)[:-1]]; T.cizgi(p, KAH, 62, True); T.cizgi(p, KIR, 44, True); [T.dolu([(X+math.cos(v)*150+dx, y-z+math.sin(v)*150*ey+dy) for dx, dy in ((0, -11), (10, 0), (0, 11), (-10, 0))], ALT, None) for v in np.linspace(0, 2*math.pi, 13)[:-1]]; m = cv2.resize((~bosmu(T.a)).astype(np.uint8), (1920, 1080), interpolation=cv2.INTER_NEAREST) > 0; G_ = kumas(1).doku(T.a, yas=.6); K = kumas(1); mm = cv2.remap((~bosmu(T.a)).astype(np.uint8), K.mx/2, K.my/2, cv2.INTER_NEAREST) > 0; sh = cv2.GaussianBlur(np.roll(mm.astype(f32), (int(26+(700-y)*.2), 14), (0, 1)), (0, 0), 14)[..., None]; F = F*(1-.6*sh); F = np.where(mm[..., None], G_, F)
    c = sg(t, k-.2, k); F = metal.koy(F, CEK, 1300, 900-1000*(1-c*c), 520, golge=(12, 30, 22, .7*c), isik=1.) if c > 0 else F; F = dalga(F, 1300, 760, t, k, 22, 1600); z = 1.+.09*sg(t, a, b); return cv2.warpAffine(F.astype(f32), np.float32([[z, 0, 1050*(1-z)], [0, z, 700*(1-z)]]), (1920, 1080), borderMode=cv2.BORDER_REFLECT)
# ---------- I: son ----------
def I1(t, a, b):
    """şiirin son dizeleri yazılır; altta bir an görünen gelini satır yazmaz"""
    s_ = S('I01', 'son'); e = A('I01', 1); i2 = A('I02'); T = Tuval(R('5A3324')); D1_, D2_ = ['hon skell of hlaut', 'fyr skillinga,', 'en högg hamars', 'fyr hringa fjölð.'], ['Svá kom Óðins sonr', 'endr at hamri.']; n1, n2 = sum(map(len, D1_)), sum(map(len, D2_)); u = (n1*sg(t, a-.4, s_-.1)*.35+n1*.65+n2*sg(t, s_, e))/(n1+n2); yer = _sayfa(T, D1_+D2_, u, ('#4', '#5'))
    if t < e+.35: q = ss(sg(t, e, e+.35)); _kalem(T, (yer[0]+900*q, yer[1]+500*q), t, float(t < s_-.1 or s_ < t < e))
    g1 = S('I02', 'gelinlik')-.1; g2 = S('I02', 'yok')+.05
    if t > g1:
        E = Tuval(YOK); G.tam(E, 1400, 1062, .30, 'gelin', kas=.8, bak=.6*math.sin(t*3)); r, al = G.duvak(1400, 1062-2060*.30, .30, .8); m2 = ~bosmu(E.a); u = sg(t, g2, g2+.9); g = cv2.GaussianBlur(np.random.default_rng(4).random((540, 960), f32), (0, 0), 5); g = (g-g.min())/(g.max()-g.min()); h = gir(t, g1, .3); kal = m2 & (g > u*1.02) & (np.arange(540)[:, None] > 540-420*h); T.a[kal] = E.a[kal]; ov = (al > .3) & (g > u*1.02) & (h > .98); T.a[ov] = np.array(KETEN, f32); tc = [tac(G.tacyer(1400, 1062-2060*.30, .30), a=float(h > .98)*(1-sg(u, .0, .35)))] if h > .98 and u < .35 else []
    else: tc = []
    z = ss(sg(t, i2-.2, b)); w = ss(sg(t, s_+.2, s_+1.3))*(1-ss(sg(t, g1-.75, g1-.1))); return kumasa(T.a, 1, met_=tc, zoom=(1.02+.05*z+.55*w, 960-430*w, 700+60*w))
def tek_thor(t, x, sc, y, kas, bak=0., ac=0., kor=0., kirp=0., sal=0., baky=0., adim=0., isik=1., cek=None, zoom=None, egik=0., duv=True, kol=None):
    """çıplak çözgünün üstünde yalnız gelin"""
    T = Tuval(YOK); G.tam(T, x, y, sc, 'gelin', kas=kas, bak=bak, kor=kor, kirp=kirp, baky=baky, adim=adim, kol=kol); m = ~bosmu(T.a); r, al = G.duvak(x, y-2060*sc, sc, ac, sal); m |= al > .3; T.a[bosmu(T.a)] = KAH; co = np.where(m, 0., 1.).astype(f32); F = kumasa(T.a, 1, (r, al), coz=co, met_=[tac(G.tacyer(x, y-2060*sc, sc))]); F = metal.koy(F, CEK, *cek, golge=(10, 22, 16, .6), isik=.95) if cek else F
    if zoom: z, zx, zy = zoom; F = cv2.warpAffine(F.astype(f32), np.float32([[z, 0, zx*(1-z)], [0, z, zy*(1-z)]]), (1920, 1080), borderMode=cv2.BORDER_REFLECT)
    return F*isik
def I3(t, a, b):
    """eve dönüş: gelin kapıya yürür, tanrılar bekler; ağızları kapalı"""
    from bol2 import meclis; u = sg(t, a+.2, b-.8); T = Tuval(R('33455C')); dag(T, 860, 380, 560, [R('3C5A5E'), R('4E7A76'), KREM], faz=300); T.dolu([(0, 850), (1920, 850), (1920, 1080), (0, 1080)], YES, KAH, 10); KAPI(T); A_ = T.a; oyuncu(A_, 'freyja', 226, 1010, 420, kirp=kirpma(t)); oyuncu(A_, 'heimdall', 330, 1010, 400, kirp=kirpma(t+.7)); T.a = A_; X = 1750-760*ss(u); ad = math.sin(t*6.5)*(0 < u < 1); G.tam(T, X, 1030-12*abs(ad), .37, 'gelin', kas=.5, bak=-1., adim=ad*.6, kirp=kirpma(t), kol=(((-560, 640), (-420, 930)), ((560, 640), (600, 930)))); r, al = G.duvak(X, 1030-12*abs(ad)-2060*.37, .37, .8, 14*ad); return kumasa(T.a, 1, (r, al), met_=[tac(G.tacyer(X, 1030-12*abs(ad)-2060*.37, .37)), met(CEK, X+600*.37, 1030-12*abs(ad)-2060*.37+930*.37+78, 176, golge=(8, 14, 10, .6))], zoom=(1.03+.04*sg(t, a, b), 700, 640))
def I4(t, a, b):
    """çekiç alındı, Thrym öldü, kadın? üç boşluk"""
    q1 = S('I04', 'çekicini')-.1; q2 = S('I04', 'thrym')-.1; q3 = S('I04', 'peki')-.1; T = Tuval(R('8E2A24')); [T.dolu([(x+64*(j % 2)+dx, 60+j*110+dy) for dx, dy in ((0, -16), (12, 0), (0, 16), (-12, 0))], R('B07A62'), None) for j in range(10) for x in range(60, 1920, 128)]; A_ = T.a; co = BOY(); m = []
    E = Tuval(YOK); k1 = kral(E.a, don(960, 480, .72), 'sakin'); u2 = sg(t, q2+.1, q2+.9); A_[k1] = E.a[k1]; co = np.maximum(co, coz_oyuncu(k1, u2*1.02, 5)); k2 = oyuncu(A_, 'kizkardes', 1560, 1010, 720, kirp=kirpma(t)); u3 = sg(t, S('I04', 'öldü')-.1, S('I04', 'öldü')+1.0); co = np.maximum(co, coz_oyuncu(k2, u3*1.02, 6)); z = gir(t, q1, .3); F = kumasa(A_, 1, coz=co); F = metal.koy(F, CEK, 360, 900-900*(1-z), 480, golge=(12, 28, 20, .65), isik=1.) if z > .01 else F
    s = 1.02+.04*sg(t, a, b)+.27*ss(sg(t, q3, b)); F = cv2.warpAffine(F.astype(f32), np.float32([[s, 0, 1500*(1-s)], [0, s, 640*(1-s)]]), (1920, 1080), borderMode=cv2.BORDER_REFLECT); return F
def I5(t, a, b):
    """iki belki: solda dev, sağda tanık"""
    k = S('I05', 'belki', 0, 1); u = ss(sg(t, k-.15, k+.5)); T = Tuval(KAH); co = np.ones((540, 960), f32); A_ = T.a; X = 700; mk = oyuncu(A_, 'kizkardes', X, 1000, 800, kirp=kirpma(t), bas=-.05-.10*u, ton=None); T.a = A_; m = mk
    if u > 0: E = Tuval(YOK); G.tam(E, 1420, 1040, .40, 'gelin', kas=.6, bak=-.9, kirp=kirpma(t+.5)); m2 = ~bosmu(E.a); r, al = G.duvak(1420, 1040-2060*.40, .40, .8); xs = np.arange(960)[None]; g = (al > .3) | m2; T.a[m2] = E.a[m2]; ys = np.arange(540)[:, None]; gg = g & (ys > 540*(1-u*1.05)); m = m | gg; al = np.where(gg, al, 0).astype(f32); o = (r, al)
    else: o = None
    co[m] = 0; return kumasa(T.a, 1, o, coz=co, met_=[tac(G.tacyer(1420, 1040-2060*.40, .40), a=sg(u, .85, 1.))] if u > .85 else [], zoom=(1.02+.05*sg(t, a, b), 1000, 520))
def I6(t, a, b):
    """son söz: gelin çıplak çözgünün üstünde bize döner; duvak iner, gözler altından yanar"""
    s_ = A('I06'); e = A('I06', 1); d = ss(sg(t, e+.15, e+1.35)); z = ss(sg(t, a, e+1.6)); sc = .68+.09*z; Y = 590+25*z; T = Tuval(YOK); G.thor(T, 960, Y, sc, giysi='gelin', kas=.45+.55*sg(t, s_, e), kor=float(t > s_-.02), bak=-.9*(1-ss(sg(t, s_-.32, s_-.12))), kirp=float(abs(t-s_+.10) < .07)); m = ~bosmu(T.a); r, al = G.duvak(960, Y, sc, .8-.8*d); m |= al > .3; T.a[bosmu(T.a)] = KAH; co = np.where(m, 0., 1.).astype(f32)
    if d > .5: E = np.zeros((540, 960), f32); [cv2.ellipse(E, (int((960+s*108*sc)/2), int((Y-104*sc)/2)), (int(52*sc), int(28*sc)), 0, 0, 360, 1., -1) for s in (1, -1)]; al = al*(1-.75*cv2.GaussianBlur(E, (0, 0), 5)*sg(d, .5, 1.))
    return kumasa(T.a, 2, (r, al), coz=co, met_=[tac(G.tacyer(960, Y, sc))], zoom=(1.+.04*sg(t, a, b), 960, 560))*(1-ss(sg(t, b-.45, b-.05)))
_FOTO = {}
def K1(t, a, b):
    """kapanış kartı: figürlerin alındığı gerçek örtüler"""
    from PIL import Image, ImageDraw, ImageFont; D = (b-a)/3.
    if not _FOTO:
        for k, (ad, x0, y0, x1, y1) in enumerate((('OK-17385', .115, .605, .655, .862), ('OK-01707', .40, .362, .80, .537), ('OK-08318', *FREY))): f = cv2.imread(f'{V}/tam/{ad}.jpg'); H_, W_ = f.shape[:2]; f = f[int(y0*H_):int(y1*H_), int(x0*W_):int(x1*W_)]; q = 1180/f.shape[1]; _FOTO[k] = cv2.resize(f, None, fx=q, fy=q, interpolation=cv2.INTER_CUBIC).astype(f32)/255
        im = Image.new('L', (1920, 260), 0); d = ImageDraw.Draw(im); f1 = ImageFont.truetype(FONT+'CrimsonPro-Regular.ttf', 56); f2 = ImageFont.truetype(FONT+'CrimsonPro-Regular.ttf', 46); d.text((960, 60), 'Heimdall, Loki, Thrym ve Freyja gerçek örtülerdeki figürlerden alındı.', 240, f1, 'mm'); d.text((960, 142), 'Norveç, 1600\'ler ve 1700\'ler. Ulusal Müze, Oslo', 205, f2, 'mm'); _FOTO['y'] = np.asarray(im).astype(f32)/255
    F = np.zeros((1080, 1920, 3), f32)+np.array([.030, .035, .050], f32)
    for i in range(3):
        c0, c1 = a+D*i, a+D*(i+1); al = ss(sg(t, c0-.2+.4*(i == 0), c0+.25+.6*(i == 0)))*(1-ss(sg(t, c1-.2-.6*(i == 2), c1+.25-.35*(i == 2))))
        if al > 0: f = _FOTO[i]; h = min(f.shape[0], 720); y = int((f.shape[0]-h)*(.35+.3*sg(t, c0, c1))); c = f[y:y+h]; F[70:70+h, 370:1550] += c*al*.95
    ya = ss(sg(t, a+.4, a+1.))*(1-ss(sg(t, b-.8, b-.1))); F[815:1075] += (_FOTO['y']*ya)[..., None]*np.array([.80, .88, .95], f32); return F
FREY = (.385, .125, .80, .34)          # üst soldaki haleli figür karta girmez
FONT = os.path.dirname(os.path.abspath(__file__))+'/../font/'
def thorvur(t, n, yon, X, tk, L=None):
    """masanın arkasında çekiç savuran Thor: ön kat işlevi, el ve açı, maskesi"""
    e, a = vurus(t, n, yon, X, tk, .30) if L else vurus(t, n, yon, X, tk)
    if L: q = ss(sg(t, L[0]+.12, L[0]+.27)); e0, a0 = vurus(min(t, L[0]+.29), L[0], L[1], L[2], tk); e = e0*(1-q)+e*q; a = a0*(1-q)+a*q
    y1 = GY+tk+170; so = X+yon*215; sd = X-yon*215
    def on(T, iz=True):
        if iz: yay_izi(T, t, n, yon, X, tk=tk)
        G.uzuv(T, [(so, y1), ((so+e[0])/2+yon*-40, (y1+e[1])/2+50), tuple(e)], 120, MAV, 9, CIV); el(T, e[0], e[1], .95, yon); G.uzuv(T, [(sd, y1), (sd-yon*115, y1+150), (sd-yon*47, 752)], 110, MAV, 9, CIV); el(T, sd-yon*35, 756, .85, yon)
    def maske(): E = Tuval(YOK); G.thor(E, X, GY+tk, GS, kas=1., kor=1.); on(E, False); k_ = katman(lambda T: on(T, False))[1]; m = ~bosmu(E.a); return m & (~MASA | k_), m & MASA & ~k_, E.a
    return on, e, a, maske
PLAN = [(A('F01')-.70, F1, 'oru', .55), (A('F02')-.30, F2, 'kes'), (A('F03')-.40, F3, 'oru', .5), (A('F04')-.35, F4, 'kes'), (A('F05')-.35, F5, 'kes'), (A('F06')-.12, F6, 'kes'), (A('F07')-.40, F7, 'kes'), (A('F08')-.45, F8, 'kes'), (A('F09')-.20, F9, 'kes'), (A('F10')-.35, F10, 'kes'), (A('G01')-.75, G1, 'oru', .55), (A('G02')-.35, G2, 'kes'), (A('G03')-.25, G3, 'kes'), (A('H01')-.70, H1, 'kes'), (A('H02')-.25, H2, 'kes'), (A('H03')-.45, H3, 'kes'), (A('H04')-.55, H4, 'kes'), (A('H05')-.45, H5, 'kes'), (A('H06')-.60, H6, 'kes'), (A('H07')-.45, H7, 'kes'), (A('I01')-1.0, I1, 'oru', .6), (A('I03')-.40, I3, 'oru', .55), (A('I04')-.50, I4, 'oru', .55), (A('I05')-.40, I5, 'kes'), (A('I06')-.45, I6, 'kes'), (A('I06', 1)+3.4, K1, 'kes')]
