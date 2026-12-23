"""D: iki kâğıt. E: kule."""
from parca import *
d1, d2, d3, d5, d6, d7, d8, d9, d10, d11, d13, d14, d15, d16, d17, d18, d19, d20, d21, d22, d23, dson = [C(k)-e for k, e in (('D01', .5), ('D02', .3), ('D03', .45), ('D05', .4), ('D06', .3), ('D07', .3), ('D08', .35), ('D09', .3), ('D10', .3), ('D11', .4), ('D14', 2.35), ('D14', .35), ('D15', .3), ('D16', .3), ('D17', .45), ('D18', .3), ('D19', .3), ('D20', .45), ('D21', .3), ('D22', .3), ('D23', .3), ('E01', .6))]
AUB = 'Pierre d’Aubusson, şövalyelerin başı'
@plan(d1, d2)
def f_d1(t):
    F = zemin(t, 40); cek(F, t, 85, [(d1, (1500, 1700, 1.12)), (d2, (1520, 1690, 1.18), lambda u: u)], a=.28); F = kaynat(F, t); isik(F, 960, 500, .8, .55); buyuk(F, '7 ARALIK 1482', t, C('D01')-.1, y=470, b=270, serit=False); return buyuk(F, 'CEM RODOS’A GELELİ DÖRT AY OLMUŞ', t, C('D01')+.9, y=690, b=104)
@plan(d2, d3)
def f_d2(t):
    tk = A('D02@bayezid')-.25
    if t < tk: F = sah(t, 85, [(d2, (1900, 1560, 1.75)), (tk, (1900, 1500, 1.95), lambda u: u)], acil=d2); kunye(F, t, d2+.3, tk-.05, AUB, y=850); return F
    F = sah(t, 85, [(tk, (1250, 1750, 1.9)), (d3-1.6, (1290, 1760, 2.0)), (d3, (1620, 1580, 1.25))]); kunye(F, t, tk+.2, d3-1.4, 'Bayezid’in elçisi'); return F
@plan(d3, d5)
def f_d3(t):
    F = zemin(t, 200); tb, tp, tg = A('D04@şövalyeler')-.1, A('D04@padişah')-.1, A('D04@kırk')-.2; e = kf(t, [(tb+.1, 0.), (tb+.8, -.15, lambda u: ob(u, 2.2)), (tg, -.15), (tg+1.7, 0.)])+.006*math.sin(t*1.6); U = terazi(F, t, e, cy=190, L=520, ip=430)
    if t > tb-.2: u = ou(sg(t, tb-.2, tb+.25)); q = CEM72B(); bas(F, q, MT(q, 1212, 1800, U[0][0], U[0][1]+10-(1-u)*600, .44, r=e*.4), golge=.4, off=(8, 8))
    if t > tg-.2: kefe_altin(F, U[1][0], U[1][1], 95*sg(t, tg-.1, tg+1.6), 95, .30, dus=1)
    F = kaynat(F, t); isik(F, 960, 500, .85, .5)
    yazi(F, 'BIRAKMAYACAK', 440, 835, 96, 'bebas', sg(t, A('D04@bırakmayacak')-.05, A('D04@bırakmayacak')+.15), serit=True); yazi(F, 'HER YIL 45.000 ALTIN', 1480, 835, 96, 'bebas', sg(t, tg, tg+.2), serit=True); return F
@plan(d5, d6)
def f_d5(t):
    tk = A('D05@edirne')-.15; F = sah(t, 112, [(d5, (1300, 1620, 1.15)), (d6, (1400, 1430, 1.5))], acil=d5); return yazi(F, 'EDİRNE', 260, 150, 130, 'bebas', sg(t, tk, tk+.2), serit=True)
def cantali(t, z=1.12):
    F = zemin(t, 0, 60, .62); F *= np.array((.62, .74, .92), f32); d = deri(); m = cv2.warpAffine(d.ink, np.array(((1.25*z, 0, 960-1312*z), (0, 1.45*z, 540-600*z)), f32), (W, H)); F *= (1-.8*m)[..., None]; return F
@plan(d6, d7)
def f_d6(t):
    F = cantali(t); z = kf(t, [(d6, 1.0), (d7, 1.10, lambda u: u)]); bas(F, zarf(), mektupM(960, 545, 1.02*z), golge=.6, off=(22, 30), ton=1.16); F = kaynat(F, t, 5); tv = A('D06@mühürlü')-.1; v = sg(t, tv-.12, tv+.1)
    if v > 0: koy(F, MUH, 965, 557, lerp(1.5, .56, in2(v))*z, rot=.2, a=min(1, v*3), golge=.65, off=(12, 16))
    return isik(F, 960, 540, .56, .85)
@plan(d7, d8)
def f_d7(t):
    F = zemin(t); k = (t-d7)*230; kir(F, 1500+k, 640, v=1); kuleler(F, [('d', 1640-k*.13, 948, 420), ('c', 1810-k*.13, 960, 330), ('d', 1475-k*.13, 958, 290)]); F = kaynat(F, t); kurye_golge(F, t, 520+(t-d7)*24, 1110, 1.5); isik(F, 960, 540, .85, .5); return yazi(F, 'İSTANBUL', 1640, 150, 120, 'bebas', sg(t, A('D07@istanbul')-.1, A('D07@istanbul')+.1), serit=True)
@plan(d8, d9)
def f_d8(t):
    F = cantali(t); F *= .8; z = 1.45+.05*(t-d8); ty = A('D08@kırıyor')-.05; u = sg(t, ty, ty+.35); bas(F, zarf(), mektupM(960, 545, 1.02*z), golge=.6, off=(22, 30), ton=1.16); F = kaynat(F, t, 5); sol, sag = muh_yari(); sars = 5*math.sin(t*70)*(ty-.3 < t < ty)
    koy(F, sol, 965-150*ou(u)*z*.6+sars, 557+60*u*u, .60*z, rot=.2-.38*ou(u), golge=.65, off=(12, 16)); koy(F, sag, 965+165*ou(u)*z*.6+sars, 557+90*u*u, .60*z, rot=.2+.45*ou(u), golge=.65, off=(12, 16))
    if u > 0: r = random.Random(2); [koy(F, MUH, 965+r.uniform(-1, 1)*620*ou(u), 557+r.uniform(-1, 1)*330*ou(u), r.uniform(.015, .04), rot=i, golge=.4, off=(3, 4)) for i in range(16)]
    return isik(F, 960, 540, .56, .85)
@plan(d9, d10)
def f_d9(t): F = odaF(t, kf(t, [(d9, 1.15), (d10, 1.75, lambda u: u)]), 960, kf(t, [(d9, 600), (d10, 740)])); F = kaynat(F, t); return isik(F, 960, 600, .52, .88)
@plan(d10, d11)
def f_d10(t):   # ters baskı
    tb = CE('D10')+.55; F = odaF(t, 1.75, 960, 740, pab=1-sg(t, tb, tb+.9)); F[:470] = kagit(210, 0)[:470]; F = kaynat(F, t); ters(F); F *= .92; l = [('Cem’in oğlunu boğdurasın,', 190, A('D10@cem')-.1), ('kimse de bilmesin.', 350, A('D10@kimse')-.1)]; satirlar(F, t, l, b=130, renk=KREM); return kara(F, t, d11-1.0, d11-.15)
@plan(d11, d13)
def f_d11(t):
    F = cantali(t, 1.2); F *= f32(.85); b = bosk(); u = ou(sg(t, d11, d11+.7)); bas(F, b, MT(b, 550, 400, 960, lerp(1700, 480, u), 1.30, r=lerp(.3, -.015, u)), golge=.6, off=(24, 30), ton=1.12); F = kaynat(F, t, 5); isik(F, 960, 500, .66, .75); a = sg(t, C('D12')-.35, C('D12')-.1); buyuk(F, 'ÜÇ AY GEÇMEDEN', t, d11+.75, y=460, b=170, a=1-a)
    return satirlar(F, t, [('Çocuk hasta, iyileşmiyor.', 340, C('D12')-.1), ('Ölürse nereye gömelim?', 540, C('D13')-.1)], b=118)
@plan(d13, d14)
def f_d13(t): F = odaF(t, kf(t, [(d13, 1.75), (d14, 1.55, lambda u: u)]), 960, 740, pab=0); F = kaynat(F, t); return kara(isik(F, 960, 600, .5, .92), t, d13+1e-3, d13, d13, d13+.4) if t < d13+.4 else isik(F, 960, 600, .9, .3)
@plan(d14, d15)
def f_d14(t):
    ty = A('D14@yeğenine')-.15; S1 = zemin(t, 40); [sutun(S1, i, X, H*io(sg(t, d14-.1+i*.08, d14+.75+i*.08))) for i, X in enumerate((90, 330, 570, 800))]; isik(S1, 480, 500, .6, .6); S2 = np.zeros((H, W, 3), f32)+np.array((.045, .040, .044), f32); e = zarf(); v = sg(t, ty, ty+.2)
    if v > 0: bas(S2, e, mektupM(1450, 560, .62, .05), a=v, golge=0, ton=.95); koy(S2, MUH, 1453, 567, .34, rot=.3, a=v, golge=.5)
    F = zemin(t); ikili(F, S1, S2, 985); yazi(F, 'KARDEŞİNE', 470, 180, 150, 'bebas', sg(t, d14+.25, d14+.45), serit=True); return yazi(F, 'YEĞENİNE', 1450, 180, 150, 'bebas', v, KREM)
def uzak(t, para=0., z=1., cx=1300, cy=520):
    F = zemin(t); deniz(F, t, 560); p = BULUT(); bas(F, p, MT(p, 1250, 780, 860, 190, 1.6), a=.6); uzak_kule(F, t, 1420); q = CEM57T(); bas(F, q, MT(q, 1950, 3230, 1345, 548, .040), golge=0); F = kaynat(F, t)
    if para > 0:
        pts = egri((120, 1010), (1380, 560), -.10, 40); r = random.Random(3)
        for i in range(46):
            u = (i/46+t*.10) % 1
            if u < para: x, y = pts[min(39, int(u*39))]; koy(F, AKCE, x, y+r.uniform(-8, 8)*(1-u), lerp(.24, .045, u), rot=t*2+i, sx=.35+.65*abs(math.cos(t*4+i)), golge=.4, off=(6*(1-u)+1, 9*(1-u)+1))
    if z != 1: M = np.array(((z, 0, 960-cx*z), (0, z, 540-cy*z)), f32); M[0, 2] = cl(M[0, 2], W-W*z, 0); M[1, 2] = cl(M[1, 2], H-H*z, 0); F = cv2.warpAffine(F, M, (W, H))
    return isik(F, 960, 520, .85, .5)
@plan(d15, d16)
def f_d15(t):
    tk = A('D15@çocuk')-.2; tc = A('D15@cem')-.25
    if t < tk: return sah(t, 112, [(d15, (1360, 1700, 1.65)), (tk, (1390, 1660, 1.9), lambda u: u)], acil=d15)
    if t < tc: F = odaF(t, 2.3+.1*(t-tk), 960, 790); F = kaynat(F, t); isik(F, 960, 560, .5, .85); return F
    F = uzak(t, 0, kf(t, [(tc, 1.0), (d16, 1.10, lambda u: u)])); return F
@plan(d16, d17)
def f_d16(t):
    ta, tk = A('D16@kardeşine')-.1, A('D16@ona')-.25
    if t < tk: F = sah(t, 83, [(d16, (1870, 1330, 2.0)), (tk, (1880, 1300, 2.5), lambda u: u)], acil=d16, isk=(960, 480, .62, .75)); return F
    return uzak(t, sg(t, tk+.2, tk+2.0), kf(t, [(tk, 1.10), (d17, 1.5)]))
@plan(d17, d18)
def f_d17(t): p = cem_goz(kf(t, [(d17, .2), (d17+.6, 0.)]), kf(t, [(d17, 0.), (d17+.6, 1.)]), sg(t, d17+1.0, d17+1.5)*.92); F = zemin(t, 40); bas(F, p, MT(p, 1262, 1290, 1120, 540+10*sg(t, d17+.8, d18), 2.5+.1*(t-d17))); F = kaynat(F, t); return isik(F, 960, 540, .6, .84)
@plan(d18, d19)
def f_d18(t):
    F = cantali(t); F *= .75; b = belge(9); u = sg(t, d18, d19+.4)*9; Q = P(b.ink.copy(), b.mask, b.o, b.k); n = int(u); y = lambda i: int(130+i*(1200-260)/9)-52; Q.ink[y(n)+104:1160, 100:900] = 0; Q.ink[y(n):y(n)+104, int(110+800*(u-n)):900] = 0; z = 1.35; cy = kf(t, [(d18, 330.), (d19, 640.)]); bas(F, Q, MT(b, 500, cy, 960, 540, z, r=.02), golge=.6, off=(24, 30), ton=1.12); return isik(kaynat(F, t, 5), 960, 520, .66, .7)
@plan(d19, d20)
def f_d19(t):   # tek kıl, hazineden ağır basar
    F = zemin(t, 200); tk, tz = A('D19@tek')-.2, A('D19@karun')-.5; ty = A('D19@değişmezdim'); e = kf(t, [(tk, 0.), (tk+.9, -.05), (tz, -.05), (tz+.9, .15), (ty-.2, .15), (ty+.9, -.16, lambda u: ob(u, 1.4)), (d20, -.16)])+.005*math.sin(t*1.6); U = terazi(F, t, e, cy=210, L=520, ip=410)
    if t > tk: u = sg(t, tk, tk+.8); x, y = U[0]; Y = lerp(y-520, y-6, io(u)); i = np.zeros((H, W), f32); q = [(x-190+400*k/60+34*math.sin(k/60*9), Y-10-150*math.sin(k/60*math.pi)*(.55+.45*math.sin(k/60*7+.6))-10*math.sin(k/9+t*1.5)*(1-u)) for k in range(61)]; cv2.polylines(i, T.q(q), False, 1., 11, cv2.LINE_AA, 3); cizgi(F, i, min(1, u*3))
    kefe_altin(F, U[1][0], U[1][1], 130*sg(t, tz, tz+1.0), 130, .32, seed=8, dus=1); F = kaynat(F, t); isik(F, 960, 500, .85, .5); yazi(F, 'OĞUZ HAN’IN TEK KILI', 440, 860, 88, 'bebas', sg(t, tk+.2, tk+.4), serit=True); return yazi(F, 'KARUN’UN HAZİNESİ', 1480, 860, 88, 'bebas', sg(t, tz+.3, tz+.5), serit=True)
@plan(d20, d21)
def f_d20(t): F = zemin(t); kir(F, 2000+(t-d20)*260, 760); katir_yuru(F, 960+(t-d20)*16, 1690, 1.34, t*4.3); F = kaynat(F, t); F *= np.array((.86, .80, .80), f32); return isik(F, 900, 470, .66, .72)
@plan(d21, d22)
def f_d21(t):
    F = zemin(t, 60); cek(F, t, 61, [(d21, (1500, 1500, 1.3)), (d22, (1500, 1480, 1.4), lambda u: u)], a=.45); u = io3(sg(t, A('D21@sandıkları')-.1, A('D21@sandıkları')+.6)); s = 1.05; kp, sn = kapak(), sandik()
    bas(F, kp, np.array(((s, 0, 960-450*s), (0, s*lerp(1, -.75, u), 640-280*s*lerp(1, -.75, u)-lerp(0, 60, u))), f32), golge=.4)
    if u > .3: [koy(F, SIK, 960+x, 700+min(y, 0)*1.0, .5, rot=q, sy=e, par=p, golge=.4, off=(4, 6)) for y, x, e, q, p, k in yigin(170, 0, 10, 175, 150*min(1, (u-.3)*2), 21) if abs(x) < 390]
    bas(F, sn, np.array(((s, 0, 960-450*s), (0, s, 640-260*s)), f32), golge=.5, off=(18, 20)); F = kaynat(F, t); return isik(F, 960, 560, .75, .6)
@plan(d22, d23)
def f_d22(t):   # altının üstünde kırık mühür
    F = zemin(t, 30, 0, .4); z = 1.0+.05*(t-d22); r = random.Random(4); L = [(r.uniform(-60, H+60), r.uniform(-60, W+60), r.uniform(.45, 1), r.uniform(0, 6), r.uniform(.6, 1.1)) for _ in range(330)]
    for y, x, e, q, p in L: koy(F, SIK, 960+(x-960)*z, 540+(y-540)*z, .78*z, rot=q, sy=e, par=p, golge=.45, off=(6, 9))
    sol, sag = muh_yari(); u = ou(sg(t, A('D22@biliyordum')-.45, A('D22@biliyordum')-.05))
    if u > 0: koy(F, sol, 850, lerp(-300, 540, u), .62, rot=-.4, golge=.7, off=(16, 20)); koy(F, sag, 1080, lerp(-420, 575, u), .62, rot=.7, golge=.7, off=(16, 20))
    return isik(F, 960, 540, .6, .8)
@plan(d23, dson)
def f_d23(t):
    F = f_d22(d23-.01); u = io(sg(t, d23, d23+1.2)); kurye_golge(F, t, lerp(-600, 330, u), 1420, 3.0, .74, 0); return kara(F, t, dson-.7, dson-.05)
# ── E: kule ──
e1, e2, e3, e4, e5, e6, e7, e8, e9, e10, e11, e12, e13, e14, e15, e16, e17, eson = [C(k)-e for k, e in (('E01', .6), ('E02', .3), ('E03', .3), ('E04', .3), ('E05', .3), ('E06', .4), ('E07', .1), ('E08', .3), ('E09', .5), ('E10', .5), ('E11', .3), ('E12', .3), ('E13', .5), ('E14', .3), ('E15', .3), ('E16', .3), ('E17', .5), ('F01', .7))]
RF = [(28.2, 36.4), (24, 35.2), (18, 36), (11.5, 38), (8.6, 41.3), (7.27, 43.7), (4.5, 44.6), (1.75, 45.95)]
def ara(p, n=12): q = np.array(p, float); k = np.linspace(0, len(q)-1, n*(len(q)-1)); return [(np.interp(v, range(len(q)), q[:, 0]), np.interp(v, range(len(q)), q[:, 1])) for v in k]
@plan(e1, e2)
def f_e1(t): F = zemin(t, 80); f = hrt(F, t, [(e1, (26, 37.5, 1.0)), (e2, (5.5, 45.5, 1.0))]); yol(F, [f(p) for p in ara(RF)], 1.); F = kaynat(F, t); [(nokta(F, f(k)), ad_(F, a, f(k), 1., 110, -84)) for a, k in (('RODOS', 'rodos'), ('FRANSA', 'fransa'))]; return isik(F, 960, 540, .85, .5)
def adam(F, x, y, s, t, i, sx=1, a=1., bos=False, cem=False):
    q = CEM57T() if cem else TURK75(); dx, dy = (1950, 3230) if cem else (1100, 3080)
    if bos: q = P(np.zeros_like(q.ink), q.mask, q.o, q.k); return bas(F, q, MT(q, dx, dy, x, y, s, sx=sx), golge=.55, off=(5, 5), ton=1.18)
    return bas(F, q, MT(q, dx, dy, x, y-abs(math.sin(t*5+i))*16*s*3, s, sx=sx, r=.03*math.sin(t*5+i)), a=a, golge=.4, off=(6, 6))
@plan(e2, e3)
def f_e2(t):
    tk = A('E02@bir')-.25
    if t < tk:
        F = zemin(t); k = (t-e2)*330; kir(F, k*.8, 600, v=1); kuleler(F, [(n, 700+i*620-k, 912, h) for i, (n, h) in enumerate((('d', 620), ('a', 480), ('c', 700), ('b', 520), ('d', 560), ('c', 640)))]); n = 7-int(cl((t-e2-1.2)/.55, 0, 5))
        for i in range(7):
            if i < n: adam(F, 760-i*105, 1015+8*(i % 2), .165, t, i)
            else: w = sg(t, e2+1.2+(6-i)*.55, e2+1.7+(6-i)*.55); w < 1 and adam(F, 760-i*105-w*260, 1015+8*(i % 2), .165, t, i, a=1-w)
        adam(F, 890, 1025, .19, t, 3, sx=-1, cem=True); F = kaynat(F, t); return isik(F, 900, 560, .85, .5)
    F = zemin(t, 100); ty = A('E02@birden')-.12; bos = t >= ty; r = random.Random(3)
    for i in range(29): sr = 0 if i < 10 else 1 if i < 20 else 2; j = i-(0, 10, 20)[sr]; x = 170+j*138+(sr % 2)*66; y = 500+sr*245; adam(F, x, y, .150, t if not bos else 0, i, bos=bos)
    adam(F, 1690, 985, .27, t*.3, 1, cem=True); F = kaynat(F, t); isik(F, 960, 540, .95, .4); return buyuk(F, '29', t, A('E02@yirmi')-.05, y=250, b=330, x=1720, serit=False)
@plan(e3, e4)
def f_e3(t): F = zemin(t); kir(F, 500, 700); u = io(sg(t, e3+.05, e4-.35)); g = kesit().ink.shape[0]-60; z = .400; kule_ic(F, t, 750, g-470/z*1.0, z, cem=None, bekci=False, ust=u*1.02); F = kaynat(F, t); return isik(F, 960, 520, .8, .5)
KG0 = lambda: kesit().ink.shape[0]-60
@plan(e4, e5)
def f_e4(t):
    F = zemin(t, 130); g = KG0(); tu, tc = A('E04@en')-.4, A('E04@cem')-.35; cy = kf(t, [(e4, g-1.0*KAT), (tu, g-6.9*KAT), (tc, g-6.9*KAT), (tc+1.1, g-3.45*KAT), (e5, g-3.45*KAT)]); z = kf(t, [(e4, .95), (tc, 1.0), (tc+1.1, 1.75), (e5, 1.9, lambda u: u)]); cx = kf(t, [(tc, 750), (tc+1.1, 900)])
    kule_ic(F, t, cx, cy, z, no=[(n, 1.) for n in range(7)] if t < tc+.6 else []); F = kaynat(F, t); isik(F, 960, 520, .8, .55); return buyuk(F, '4. KAT', t, tc+1.0, y=190, b=150, x=330, serit=True)
@plan(e5, e6)
def f_e5(t):
    F = zemin(t); kir(F, 1200+(t-e5)*10, 740, v=2); K = KULE(); z = kf(t, [(e5, .84), (e6, .92, lambda u: u)]); bas(F, K, MT(K, 900, 1640, 1290, 990, z), golge=.55, off=(-16, 20)); kuleler(F, [('a', 1560, 985, 300), ('c', 1730, 990, 230)]); F = kaynat(F, t); isik(F, 1100, 520, .85, .5); yazi(F, 'ZİZİM KULESİ', 430, 330, 170, 'bebas', sg(t, A('E05@bugün')-.1, A('E05@bugün')+.1), serit=True); yazi(F, 'Bourganeuf, Fransa', 430, 500, 84, 'serif', sg(t, e5+.6, e5+.9), serit=True); return yazi(F, 'Batı Cem’e Zizim diyordu', 430, 640, 62, 'serif', sg(t, A('E05@onun')-.2, A('E05@onun')+.1), serit=True)
@plan(e6, e7)
def f_e6(t):
    ti = A('E06@gizlice')-.25; tk = A('E06@kopyalattı')-.3
    if t < ti:
        F = zemin(t, 130); q = anahtar(); v = io3(sg(t, tk, tk+.6)); bas(F, q, MT(q, 600, 210, 960, 540-190*v, 1.05, r=-.05), golge=.55, off=(16, 20), ton=1.12)
        if v > 0: bas(F, q, MT(q, 600, 210, 960, 540+210*v, 1.05, r=-.05), a=1., golge=.55, off=(16, 20), ton=1.12)
        F = kaynat(F, t); isik(F, 960, 540, .7, .65); kunye(F, t, e6+.4, tk+.8, 'Hüseyin Bey'); return F
    F = zemin(t, 130); g = KG0(); kule_ic(F, t, 820, g-3.5*KAT, 1.35); u = io(sg(t, ti+.15, e7-.35)); q = anahtar(); p = [(2050, 1100), (1750, 900), (1560, 560), (1150, 600)]; x, y = [np.interp(u*3, range(4), [w[j] for w in p]) for j in (0, 1)]; bas(F, q, MT(q, 600, 210, x, y, .20, r=lerp(1.2, 3.1, u)), golge=.5, ton=1.2); F = kaynat(F, t); return isik(F, 1000, 540, .7, .6)
@once
def balta(): s = T(160, 1500, 22); s.alan([(70, 260), (92, 260), (92, 1490), (70, 1490)], 6); s.alan([(81, 10), (100, 150), (92, 290), (70, 290), (62, 150)], 7); s.alan([(92, 170), (150, 140), (156, 300), (92, 270)], 7); s.alan([(70, 180), (20, 200), (70, 260)], 7); return s.P()
def plan_cizim(t, u1, u2, u3):   # kaçış planı; u1 yürüyüş, u2 silah kapma, u3 atlara koşu
    F = zemin(t, 260, 0, 1.06); Y = 930; K = KULE(); bas(F, K, MT(K, 900, 1640, 150, Y-20, .72), golge=.3); n = np.zeros((H, W), f32); cv2.line(n, (0, Y+4), (W, Y+10), 1., 8, cv2.LINE_AA); cizgi(F, n, .9); X = lerp(480, 860, u1); S = .335
    for i, (x, y) in enumerate(((1560, Y-14), (1800, Y+8))): q = ATLI(); x2 = x+in2(sg(u3, .45, 1))*1100; bas(F, q, MT(q, 900, 2700, x2, y, .44, r=-.10), golge=.35)
    kac = in2(sg(u3, 0, .5)); b = balta(); yuru = t if u3 > 0 or 0 < u1 < 1 else 0
    for i, dx in enumerate((-250, 250)):
        q = MUHAF(); v = io(sg(u2, .1, .8)); bas(F, b, MT(b, 80, 900, lerp(X+dx+66, X+(470 if i else -470)+kac*700, v), lerp(660, 650, v)-150*math.sin(v*math.pi), .44, r=lerp(0, .16 if i else -.16, v)+v*6.28*(1 if i else -1)), golge=.35)
        bas(F, q, MT(q, 1230, 3150, X+dx-(70 if u3 > 0 and dx < 0 else 0), Y, S, sx=1 if dx < 0 else -1, r=(.03*math.sin(yuru*5+i) if u2 <= 0 else .09*(-1 if dx < 0 else 1)*min(1, u2*3))), golge=.4)
    if u3 < .62: adam(F, X+kac*700, Y, S, yuru, 0, cem=True, sx=-1)
    if u2 > 0 and u3 < .62: [adam(F, X+dx*lerp(2.0, 1, io(min(1, u2*1.6)))+kac*700, Y+2, .31, t, i, sx=1 if dx < 0 else -1 if u3 <= 0 else 1) for i, dx in enumerate((-480, 480))]
    return F
def ok(F, a, b, u):   # yerde, ayakların altında ilerleyen ok
    if u <= 0: return F
    x = lerp(a, b, u); y = 1010; i = np.zeros((H, W), f32); cv2.line(i, (int(a), y), (int(x), y), 1., 14, cv2.LINE_AA); cv2.fillPoly(i, [np.array([(int(x)+44, y), (int(x)-8, y-32), (int(x)-8, y+32)])], 1., cv2.LINE_AA); return cizgi(F, i)
@plan(e7, e8)
def f_e7(t):
    ta, tb = A('E07@adamları')-.2, A('E07@hep')-.2; u1, u2, u3 = io(sg(t, e7, ta)), sg(t, ta, ta+1.4), sg(t, tb+.3, e8-.3); F = plan_cizim(t, u1, u2, u3); t < ta and ok(F, 330, 900, sg(t, e7+.2, ta-.4)); t > tb and ok(F, 900, 1500, sg(t, tb, tb+.9)); F = kaynat(F, t)
    z = kf(t, [(e7, 1.12), (ta, 1.12), (ta+.6, 1.10), (tb, 1.12), (tb+.6, 1.0), (e8, 1.0)]); M = np.array(((z, 0, 960-900*z if z > 1.07 else (960-960*z)), (0, z, H-H*z)), f32); M[0, 2] = cl(960-900*z, W-W*z, 0); F = cv2.warpAffine(F, M, (W, H)); isik(F, 960, 540, .9, .4); L = ((e7+.3, ta, '1 · GEZİNTİ'), (ta+.15, tb, '2 · SİLAHLAR'), (tb+.15, e8, '3 · ATLAR')); [yazi(F, s, 960, 112, 120, 'bebas', sg(t, a, a+.15), serit=True) for a, b, s in L if a <= t < b]; return F
@plan(e8, e9)
def f_e8(t):
    tk = (e8+e9)/2; F = sah(t, 57, [(e8, (900, 1660, 2.2)), (tk, (900, 1650, 2.35), lambda u: u)], acil=e8) if t < tk else sah(t, 57, [(tk, (2060, 1700, 2.2)), (e9, (2060, 1690, 2.35), lambda u: u)]); kunye(F, t, e8+.2, e9-.1, 'Cem’in adamları'); return F
@once
def leke():
    g = np.zeros((H, W), f32); r = random.Random(7)
    for i in range(60): a = r.uniform(0, 6.3); R_ = r.uniform(0, 330); cv2.circle(g, (int(960+R_*1.5*math.cos(a)), int(600+R_*.8*math.sin(a))), int(r.uniform(60, 190)), 1., -1)
    d = cv2.distanceTransform((g < .5).astype(np.uint8), cv2.DIST_L2, 5)-cv2.distanceTransform((g > .5).astype(np.uint8), cv2.DIST_L2, 5); return d+cv2.GaussianBlur(np.random.default_rng(3).normal(0, 1, (H, W)).astype(f32), (0, 0), 26)*420
@plan(e9, e10)
def f_e9(t):   # içki masasında söylenen: kadeh planın üstüne devrilir
    F = plan_cizim(0, 1, 1, .02); F = kaynat(F, t); ty = A('E09@söyledi')-.35; u = sg(t, ty, ty+.3); v = ou(sg(t, ty+.2, e10-.2)); l = leke(); m = np.clip((lerp(-420, 330, v)-l)/3+.5, 0, 1) if v > 0 else None
    if m is not None: F *= (1-.93*m)[..., None]; F += (MUR*.6)*m[..., None]
    k = kadeh(); X = lerp(1250, 1200, u); bas(F, k, MT(k, 210, 520 if u <= 0 else 420, X, lerp(620, 520, u), .95, r=-1.75*in2(u)+(.05*math.sin(t*5) if u <= 0 else 0)), golge=.6, off=(18, 24), ton=1.14); isik(F, 1000, 540, .8, .55); return F
@plan(e10, e11)
def f_e10(t):
    tk = A('E10@aşağıdaki')-.2
    if t < tk: p = cem_goz(kf(t, [(e10, 0.), (e10+1.2, -.7)]), kf(t, [(e10, 0.), (e10+1.2, .9)]), max(0, 1-abs(t-e10-2.2)/.09)); F = zemin(t, 40); bas(F, p, MT(p, 1180, 1262, 1080, 520, 2.1+.05*(t-e10))); F = kaynat(F, t); return isik(F, 900, 500, .62, .8)
    F = zemin(t, 130); g = KG0(); kule_ic(F, t, 640, g-1.92*KAT, .90, sinan=3.0, altbekci=1., bekci=False); F = kaynat(F, t); isik(F, 960, 540, .85, .5); return yazi(F, 'SİNAN BEY', 230, 190, 110, 'bebas', sg(t, A('E10@sinan')-.05, A('E10@sinan')+.15), serit=True)
@plan(e11, e12)
def f_e11(t):
    F = zemin(t, 130); g = KG0(); t1, t2, t3 = A('E11@indi')+1.25, A('E11@sonra')-.1, e12-.15; s = kf(t, [(e11, 3.), (t1, 0., lambda u: u), (t2, 0.), (t3, 3., lambda u: u)]); cy = kf(t, [(e11, g-2.9*KAT), (t1, g-.9*KAT), (t2, g-.9*KAT), (t3, g-3.3*KAT)]); kule_ic(F, t, 640, cy, 1.15, sinan=s, altbekci=1., bekci=False, no=[(n, 1.) for n in range(4)]); F = kaynat(F, t); isik(F, 960, 540, .75, .55); return yazi(F, 'SİNAN BEY', 230, 190, 110, 'bebas', 1, serit=True)
@plan(e12, e13)
def f_e12(t): F = sah(t, 65, [(e12, (2060, 1700, 2.0)), (e13, (2040, 1680, 2.6), lambda u: u)], acil=e12, isk=(960, 480, .6, .82)); return kara(F, t, C('E13')-1.3, C('E13')-.55)
@plan(e13, e14)
def f_e13(t):
    F = zemin(t, 20); cek(F, t, 9, [(e13, (1250, 1150, 1.12)), (e14, (1200, 1080, 1.25), lambda u: u)], acil=e13); F = kaynat(F, t); r = random.Random(6)
    for i in range(70): T0 = e13+.4+i*.035; u = (t-T0)/.5; x, y = r.uniform(420, 1000), r.uniform(300, 700); u > 0 and koy(F, SIK, x, lerp(-60, y, min(1, u)**2), .20, rot=i, sy=.5 if u >= 1 else abs(math.cos(u*9)), golge=.4, off=(4, 5))
    isik(F, 960, 500, .85, .5); return yazi(F, 'RODOS', 1680, 150, 130, 'bebas', sg(t, A('E13@rodosa')-.1 if any(q['id'] == 'E13' and q['w'].startswith('rodosa') for q in WORDS) else e13+.8, e13+1.3), serit=True)
@plan(e14, e15)
def f_e14(t): F = zemin(t, 150); d = DUVAR(); bas(F, d, MT(d, 1110, 635, 985-(t-e14)*9, 540, 2.95), a=.5); isik(F, 960, 480, .7, .7); q = ANNE(); s = 3.3+.12*(t-e14); bas(F, q, MT(q, 1365, 2690, 1080, 1110, s*.95, r=.008*math.sin(t*1.2)), golge=.55, off=(20, 18)); F = kaynat(F, t); kunye(F, t, e14+.35, e15-.1, 'Cem’in annesi, Kahire'); return isik(F, 1000, 500, .8, .5)
def gemi_para(F, t, t0, X, Y, n=60):
    r = random.Random(5)
    for i in range(n):
        T0 = t0+i*.028; u = (t-T0)/.42; x = X+r.gauss(0, 130)
        if 0 < u < 1: koy(F, SIK, x, lerp(-60, Y, u*u), .30, rot=u*6+i, sx=.3+.7*abs(math.cos(u*8+i)), golge=.35)
@plan(e15, e16)
def f_e15(t):
    tg = A('E15@yirmi')-.35; F = zemin(t, 20); g = GEMI(); u = sg(t, A('E15@bir')-.2, tg-.2); z = kf(t, [(e15, .68), (e16, .74, lambda q: q)]); bas(F, g, MT(g, 1500, 2300, 960, 1010, z), acil=u, a=1., golge=0 if u < .2 else .4); gemi_para(F, t, tg, 960, 760); F = kaynat(F, t); isik(F, 960, 520, .85, .5); return buyuk(F, '20.000 ALTIN', t, A('E15@yirmi')-.05, y=190, b=190, x=1500, serit=True)
@plan(e16, e17)
def f_e16(t): F = zemin(t, 20); g = GEMI(); u = sg(t, e16+.5, e16+1.5); q = P(g.ink*(np.clip((1-u)*1.0, 0, 1)), g.mask, g.o, g.k); bas(F, q, MT(g, 1500, 2300, 960, 1010, .74), golge=.4, ton=1.05+.06*u); F = kaynat(F, t); return isik(F, 960, 520, .85, .5)
@plan(e17, eson)
def f_e17(t):
    tA, tB, tC = A('E17@ağabeyi')-.05, A('E17@annesi')-.1, A('E18@kasasına')-.4; F = zemin(t, 40); cek(F, t, 85, [(e17, (1900, 1500, 1.35)), (eson, (1900, 1470, 1.5), lambda u: u)], acil=e17, Y=400); F = kaynat(F, t); isik(F, 960, 420, .8, .65); u = io3(sg(t, tC, tC+.55)); s = .80; sn, kp = sandik(), kapak(); Y0 = 845; n = 150*sg(t, tA+.3, tC-.2)
    for sol, T0 in ((1, tA), (0, tB)):
        p = egri((-60 if sol else W+60, 330), (960+(-90 if sol else 90), Y0-20), .20 if sol else -.20, 30); r = random.Random(sol+3)
        for i in range(30):
            q = (i/30+t*.55) % 1; ac = T0+q*.9 < t < tC-.05+q*.5
            if ac: x, y = p[min(29, int(q*29))]; koy(F, SIK, x+r.uniform(-26, 26), y+r.uniform(-20, 20), .30, rot=t*6+i, sx=.35+.65*abs(math.cos(t*7+i)), golge=.4)
            else: r.uniform(0, 1); r.uniform(0, 1)
    if u < 1: bas(F, kp, np.array(((s, 0, 960-450*s), (0, s*lerp(-.75, 1, u), Y0-50-280*s*lerp(-.75, 1, u)-lerp(60*s, 0, u)+50*u)), f32), golge=.3)
    if u < .9: [koy(F, SIK, 960+x*.8, Y0+30+min(y, 0)*.8*(1-u), .42, rot=q, sy=e, par=pp, golge=.4, off=(4, 6)) for y, x, e, q, pp, k in yigin(150, 0, 10, 170, 120, 21)[:int(n)] if abs(x) < 390]
    bas(F, sn, np.array(((s, 0, 960-450*s), (0, s, Y0-260*s)), f32), golge=.5, off=(18, 20))
    if u >= 1: bas(F, kp, np.array(((s, 0, 960-450*s), (0, s, Y0-280*s+8)), f32), golge=.3)
    yazi(F, 'TUTULSUN', 330, 170, 150, 'bebas', sg(t, A('E17@tutulsun')-.1, A('E17@tutulsun')+.1), serit=True); return yazi(F, 'BIRAKILSIN', 1590, 170, 150, 'bebas', sg(t, A('E17@bırakılsın')-.1, A('E17@bırakılsın')+.1), serit=True)
