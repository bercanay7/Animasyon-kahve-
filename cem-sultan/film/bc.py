"""B11–B24 ve C: savaş, kaçış, Rodos."""
from parca import *
MONT = lambda F, t, a, b: F
# ── B ──
b11, b12, b13, b14, b15, b16, b17, b19, b20, b21, b22, b23, b24 = C('B11')-.28, C('B12')-.3, C('B13')-.35, C('B14')-.3, C('B15')-.3, C('B16')-.3, C('B17')-.45, C('B19')-.45, C('B20')-.25, C('B21')-.5, C('B22')-.3, C('B23')-.3, C('C01')-.45
@plan(b11, b12)
def f_b11(t):
    ts = A('B11@kaçarken')-.12
    if t < ts: return sah(t, 45, [(b11, (1500, 1250, 1.35)), (ts, (1650, 1950, 1.62), lambda u: u)], acil=b11, r=.006*math.sin(t*23)*math.exp(-(t-b11)*1.4))
    F = zemin(t); k = (t-ts)*820; kir(F, 900+k, 690); ty = A('B11@soyuldu'); d = sg(t, ty-.1, ty+.5)
    for i in range(16):
        u = t-(ty-.25)-i*.035
        if u > 0: r = random.Random(i); koy(F, AKCE, 800-u*r.uniform(500, 1150), 640-u*r.uniform(150, 520)+u*u*1300, .15, rot=u*7+i, sx=.3+.7*abs(math.cos(u*8+i)), golge=.4)
    q = kaftan(); u = max(0, t-ty+.1)
    dortnal(F, 960+30*math.sin(t*3), 1000, 1.18, t, cem=True)
    if u > 0: s = .34; bas(F, q, MT(q, 550, 600, 860-u*900, 480-u*260+u*u*500, s, r=-u*2.4), golge=.45)
    F = kaynat(F, t); return isik(F, 960, 520, .75, .6)
@plan(b12, b13)
def f_b12(t):
    tv = A('B12@çıkarıp'); tn = A('B12@adamlarından')-.2; F = zemin(t, 120); s = kf(t, [(b12, (2010, 1700, 2.25)), (tn, (2070, 1760, 2.1)), (b13, (2050, 1800, 2.35), lambda u: u)]); cek(F, t, 65, [(b12, (2010, 1700, 2.25)), (tn, (2070, 1760, 2.1)), (b13, (2050, 1800, 2.35), lambda u: u)], acil=b12)
    q = kaftan(); u = ou(sg(t, tv-.35, tv+.55)); k = s[2]/2.3
    if u > 0: bas(F, q, MT(q, 550, 330, lerp(1500, 935, u), lerp(420, 800, u)-190*math.sin(u*math.pi), 1.42*k, r=lerp(.9, -.03, u)+.008*math.sin(t*1.7)), golge=.55, off=(18, 22))
    F = kaynat(F, t); F *= np.array((.80, .66, .58), f32); r = random.Random(9); K_ = np.zeros((H, W), f32)
    for i in range(80): x, y = r.uniform(0, W), (r.uniform(0, H)+t*r.uniform(40, 90)) % H; cv2.circle(K_, (int((x+t*22+12*math.sin(t+i)) % W), int(y)), r.choice((2, 3, 3, 4)), .85, -1, cv2.LINE_AA)
    cizgi(F, K_, 1., (.80, .88, .93)); isik(F, 930, 480, .62, .8); kunye(F, t, A('B12@sinan')-.1, tv+.9, 'Sinan Bey', x=1500, y=880); return F
@plan(b13, b14)
def f_b13(t):
    tm = A('B13@mısır')-.25
    if t < tm:
        F = zemin(t); k = (t-b13)*150; kir(F, 300+k, 650, v=2)
        for X, s, f in ((420, .30, 0.), (800, .33, 1.3), (1210, .30, 2.5), (1560, .27, .7)): katir_yuru(F, X+k*.35, 958, s, t*4.6+f, altin=False)
        F = kaynat(F, t); return isik(F, 960, 500, .75, .55)
    F = sah(t, 50, [(tm, (1480, 1720, 1.45)), (b14, (1130, 1560, 1.28))], acil=tm, isk=(900, 500, .8, .6)); yazi(F, 'KAHİRE', 250, 150, 112, 'bebas', sg(t, tm+.1, tm+.3), serit=True); return F
@plan(b14, b15)
def f_b14(t):
    F = odaF(t, kf(t, [(b14, 1.0), (b15, 1.5, lambda u: u*.5+io(u)*.5)]), 960, kf(t, [(b14, 560), (b15, 690)]), pab=1.); F = kaynat(F, t); isik(F, 960, 600, .55, .85); yazi(F, 'İSTANBUL', 260, 150, 112, 'bebas', sg(t, A('B14@istanbul')-.1, A('B14@istanbul')+.1)*(1-sg(t, b15-1.4, b15-1.1)), serit=True); return kunye(F, t, b14+.35, A('B14@istanbul')-.12, 'Oğuz')
@plan(b15, b16)
def f_b15(t):
    ty = A('B15@yine')-.1; F = zemin(t); yon = 1 if t < ty else -1; k = (t-b15)*420 if yon > 0 else (ty-b15)*420-(t-ty)*900; kir(F, 600+k, 640, v=1); u = t-b15; v = t-ty
    for i, (dx, y, s) in enumerate(((0, 905, .62), (430, 900, .58), (-420, 912, .60), (-160, 1010, .84), (480, 1020, .88))):
        X = (lerp(-300, 900, ou(min(1, u/1.3)))+u*60 if yon > 0 else 960+(ty-b15)*60-v*v*900-v*260)+dx; dortnal(F, X, y, s*(1 if yon > 0 else .96), t+i*.13, yon)
    F = kaynat(F, t); isik(F, 960, 520, .8, .55); return yazi(F, '1482', 250, 150, 130, 'bebas', sg(t, b15+.3, b15+.5)*(1-sg(t, ty-.1, ty+.05)), serit=True)
@plan(b16, b17)
def f_b16(t):
    p, q = BAY(t), CEM57(); S1 = zemin(t, 90); bas(S1, p, MT(p, 1495, 1600, 470, 540, 2.5+.04*(t-b16))); S1 = kaynat(S1, t); isik(S1, 470, 480, .5, .75); S2 = zemin(t, 330); bas(S2, q, MT(q, 1960, 1960, 1450, 560, 1.85+.04*(t-b16))); S2 = kaynat(S2, t+.2); isik(S2, 1450, 500, .5, .7); F = zemin(t); ikili(F, S1, S2, 985)
    for i, T0 in enumerate((b16+.35, b16+1.15, b16+1.95, b16+2.6)):
        u = sg(t, T0, T0+.85)
        if 0 < u < 1: z = belge(5, 700, 560, seed=30+i); yn = 1 if i % 2 == 0 else -1; X = lerp(-200, 2120, io(u)) if yn > 0 else lerp(2120, -200, io(u)); bas(F, z, MT(z, 350, 280, X, 640-230*math.sin(u*math.pi), .62, r=yn*lerp(-.5, .45, u)), golge=.6, off=(18, 26), ton=1.14)
    return F
@plan(b17, b19)
def f_b17(t):
    F = zemin(t, 90); p = BAY(t); s = kf(t, [(b17, 3.0), (b19, 3.45, lambda u: u)]); bas(F, p, MT(p, 1475, 1590, 560, 560, s)); F = kaynat(F, t); isik(F, 600, 500, .62, .82); return satirlar(F, t, [('Taht bana yazılmış.', 400, A('B17@taht')-.1), ('Sen niye razı', 560, C('B18')-.1), ('olmuyorsun?', 660, A('B18@razı')+.05)], x=1070, b=92, hiza='l', serit=True)
def gul_kul(t, t0, tk, t1, soz=(), son=False):
    """gül döşeği; tk anında güller küle döner, altından Cem'in yüzü çıkar"""
    F = zemin(t, 300); g = gul(); r = random.Random(3); u = t-tk; F2 = F
    if u > 0:
        F *= f32(.50); p = CEM65(); s = 2.75+.035*(t-tk); bas(F, p, MT(p, 2030, 1690, 960, 400, s), a=sg(t, tk, tk+.7), ton=.5); F = kaynat(F, t); isik(F, 960, 470, .62, .75)
    for i in range(48):
        gx, gy = i % 8, i//8; x = gx*272+(gy % 2)*136-40+r.uniform(-18, 18); y = gy*214+10+r.uniform(-16, 16); q = r.uniform(0, 6); s = r.uniform(1.12, 1.32); ac = ob(sg(t, t0+r.uniform(0, .5), t0+r.uniform(.55, .9))); d = u-r.uniform(0, .9)-(5-gy)*.08
        if d <= 0: bas(F, g, MT(g, 150, 150, x, y, s*max(.01, ac), r=q+.02*math.sin(t+i)), golge=.3, off=(6, 8))
        elif d < 2.4: e = yaprak(); [bas(F, e, MT(e, 60, 60, x+math.cos(j*2.1+q)*70*min(1, d*2)+30*math.sin(d*2+j), y+math.sin(j*2.1+q)*40+d*d*170+d*60, .42*(1-d/2.8), r=q+j+d*2.2, sx=max(.15, abs(math.cos(d*3+j)))), golge=0, ton=lerp(.9, .35, min(1, d))) for j in range(2)]
    if u > 0:
        K_ = np.zeros((H, W), f32)
        for i in range(150): x = r.uniform(0, W); v = r.uniform(50, 130); y = (r.uniform(0, H)+u*v) % H; cv2.circle(K_, (int((x+20*math.sin(u*.8+i)) % W), int(y)), r.choice((2, 2, 3, 4)), min(1., u)*.7, -1, cv2.LINE_AA)
        cizgi(F, K_, 1., (.55, .60, .64))
    else: isik(F, 960, 520, .85, .5)
    return F
@plan(b19, b21)
def f_b19(t):
    tk = A('B19@ben')-.35; F = gul_kul(t, b19, tk, b21)
    if t < tk: return satirlar(F, t, [('Sen gül döşeğinde', 430, A('B19@sen')-.1), ('gülerek yatarken,', 560, A('B19@gülerek')-.1)], b=104, serit=True)
    if t < b20: return satirlar(F, t, [('ben külün içinde', 730, A('B19@ben')-.05), ('yatıyorum.', 850, A('B19@yatıyorum')-.1)], b=104, serit=True)
    F *= 1-.55*sg(t, b20, b20+.3); return buyuk(F, 'SEBEP NE?', t, C('B20')-.08, y=560, b=330, renk=KREM)
def kiyi(F, t, uf=560): deniz(F, t, uf); p = BULUT(); bas(F, p, MT(p, 1250, 780, 900-t*4 % 60, 200, 1.6), a=.6); return F
@plan(b21, b22)
def f_b21(t):
    F = zemin(t); kiyi(F, t, 600); p = TEPE(); bas(F, p, MT(p, 1190, 3286, 380, 1380, 1.75), golge=.3); u = sg(t, b21, b21+1.5); dortnal(F, lerp(-300, 640, ou(u)), 800, .62, t, 1, sg(t, b21+1.3, b21+1.55), cem=True); F = kaynat(F, t); return isik(F, 900, 520, .85, .5)
@plan(b22, b23)
def f_b22(t):
    F = zemin(t); kiyi(F, t, 600); p = TEPE(); u = sg(t, b22+.1, b22+1.0)
    SX = [490, 700, 860, 955, 1040, 1130, 1220, 1300, 1400, 1500]; SY = [3160, 3112, 3084, 3070, 3020, 2950, 2870, 2835, 2812, 2826]
    for i in range(6): X = 110+i*128; y = 1380+(np.interp(1190+(X-380)/1.75, SX, SY)-3286)*1.75; dortnal(F, X, y+lerp(230, 34, ou(sg(t, b22+.05*i, b22+.8+.05*i))), .34, t+i*.2, 1, .6)
    bas(F, p, MT(p, 1190, 3286, 380, 1380, 1.75), golge=.3); q = ATLI(); dortnal(F, 1000, 1010, .80, t, 1, 1., cem=True); F = kaynat(F, t); return isik(F, 820, 520, .85, .5)
@plan(b23, b24)
def f_b23(t):   # çanta: kâğıt geri sarar, mühür kalkar, yazı silinir
    F = zemin(t, 0, 60, .62); F *= np.array((.62, .74, .92), f32); d = deri(); z = 1.12+.015*(t-b23); m = cv2.warpAffine(d.ink, np.array(((1.25*z, 0, 960-1312*z), (0, 1.45*z, 540-600*z)), f32), (W, H)); F *= (1-.8*m)[..., None]
    for y, x, e, q, p, k in yigin(150, 1780, 1010, 200, 330, 12): koy(F, SIK, 960+(x-960)*z, 540+(y-540)*z, .46*z, rot=q, sy=e, par=p, golge=.4, off=(4, 6))
    ty = A('B23@yazılmamıştı')-.35; u = io(sg(t, ty, ty+.55)); v = sg(t, ty+.25, ty+1.0); e = zarf(); b = bosk(); s = .98*z; r = -.045+.004*math.sin(t*.9); c, n = math.cos(r)*s, math.sin(r)*s; M = np.array(((c, -n, 900-c*540+n*360), (n, c, 545-n*540-c*360)), f32)
    if v < 1: bas(F, e, M, golge=.6, off=(22, 30), ton=1.16)
    if v > 0: bas(F, b, MT(b, 550, 400, 900, 545, s*lerp(.96, 1.05, v), r=r), a=v, golge=.6, off=(22, 30), ton=1.16)
    F = kaynat(F, t, 5)
    if u < 1: koy(F, MUH, 905, 557-u*u*760, lerp(.56, 1.0, u)*z, rot=r+.25+u, golge=.65, off=(12+40*u, 16+60*u))
    isik(F, 900, 540, .56, .85); return buyuk(F, '5 AY SONRA', t, A('B24@beş')-.1, y=480, b=220, x=900) if t < A('B24@yazılacaktı')-.1 else yazi(buyuk(F, '5 AY SONRA', t, 0, y=480, b=220, x=900), 'yazılacak', 900, 660, 130, 'serif', sg(t, A('B24@yazılacaktı')-.1, A('B24@yazılacaktı')+.15))
# ── C: Rodos ──
c1, c2, c3, c4, c5, c6, c7, c8, c9, c10, c11, c12, c13, c14, c15, cson = [C(k)-e for k, e in (('C01', .45), ('C02', .3), ('C03', .3), ('C04', .3), ('C05', .4), ('C06', .3), ('C07', .5), ('C08', .5), ('C09', .3), ('C10', .3), ('C11', .3), ('C12', .45), ('C13', .3), ('C14', .3), ('C15', .3), ('D01', .5))]
@plan(c1, c2)
def f_c1(t):
    F = sah(t, 9, [(c1, (1440, 2150, 1.12)), (c2, (1440, 1080, 1.22), lambda u: io(u))], acil=c1, isk=(960, 500, .9, .45)); return yazi(F, 'RODOS', 240, 150, 130, 'bebas', sg(t, A('C01@rodos')-.1, A('C01@rodos')+.1), serit=True)
@plan(c2, c3)
def f_c2(t):
    tk = A('C02@fatih')-.2
    if t < tk: F = sah(t, 61, [(c2, (1480, 1500, 1.5)), (tk, (1560, 1430, 1.8), lambda u: u)], acil=c2); return kunye(F, t, c2+.3, tk-.05, 'Rodos şövalyeleri')
    F = zemin(t, 40); cek(F, t, 23, [(tk, (1500, 1150, 1.15)), (c3, (1650, 1250, 1.3), lambda u: u)]); r = random.Random(4)
    for i in range(7):
        u = t-tk-.15-i*.3
        if 0 < u < .75: v = u/.75; X = lerp(-60, 1100+i*90, v); Y = lerp(700, 420+60*(i % 3), v)-330*math.sin(v*math.pi); l = np.zeros((H, W), f32); cv2.circle(l, (int(X), int(Y)), 24, 1., -1, cv2.LINE_AA); cizgi(F, l)
        if u > .75: sek = 12*math.sin((u-.75)*60)*math.exp(-(u-.75)*9); X, Y = 1100+i*90, 420+60*(i % 3); l = np.zeros((H, W), f32); g = random.Random(i); [cv2.line(l, (X, Y), (int(X+math.cos(a)*L), int(Y+math.sin(a)*L)), 1., 5, cv2.LINE_AA) for a, L in ((g.uniform(0, 6.3), g.uniform(20, 70)) for _ in range(9))]; cizgi(F, l, max(0, 1-(u-.75)*1.4))
    F = kaynat(F, t); return isik(F, 1000, 500, .85, .5)
@plan(c3, c4)
def f_c3(t):
    ty = A('C03@yazılı')-.45; F = sah(t, 68, [(c3, (990, 2150, 1.65)), (ty, (1000, 2130, 1.8), lambda u: u), (c4, (1000, 2130, 1.9))], acil=c3); u = ou(sg(t, ty, ty+.6)); b = belge()
    if u > 0: F *= 1-.45*u; bas(F, b, MT(b, 500, 600, 960, lerp(1900, 620, u), .92, r=lerp(.35, .03, u)), golge=.6, off=(24, 30), ton=1.16)
    return F
@plan(c4, c5)
def f_c4(t):
    F = zemin(t, 260, 0, .55); F *= np.array((.8, .9, 1.), f32); b = belge(3, 1500, 1100, seed=21); y = lerp(0, -30, sg(t, c4, c5)); bas(F, b, MT(b, 750, 550, 960, 545+y, 1.10, r=.012), golge=.6, off=(24, 30), ton=1.16); K_ = np.zeros((H, W), f32); cv2.rectangle(K_, (230, 210), (1660, 1010), 1., -1); F = F*(1-K_[..., None])+(kagit(100, 200, 1.16)*K_[..., None]); F = kaynat(F, t, 4); isik(F, 960, 520, .75, .6)
    satirlar(F, t, [('İstediğin zaman gelir,', 400, A('C04@istediğin')-.1), ('istediğin zaman gidersin.', 580, A('C04@gelir')+.25)], b=132); u = sg(t, A('C04@diyordu')-.25, A('C04@diyordu')+.1)
    if u > 0: koy(F, KURSUN, 1330, 800, lerp(1.0, .52, in2(u)), a=min(1, u*3), golge=.6)
    return F
@plan(c5, c6)
def f_c5(t):
    F = zemin(t); deniz(F, t, 520); g = GEMI(); bas(F, g, MT(g, 1500, 2400, 1440+6*math.sin(t), 900+7*math.sin(t*1.4), .52, r=.012*math.sin(t*1.1)), golge=.2); p = TEPE(); bas(F, p, MT(p, 1190, 3286, 420, 1330, 1.5), golge=.3); e = SULEY(); u = ou(sg(t, c5-.1, c5+.8)); bas(F, e, MT(e, 1540, 1900, lerp(-300, 560, u)+(t-c5)*8, 660, kf(t, [(c5, .72), (c6, .80, lambda v: v)]), r=.01*math.sin(t*5)*(1-u)), golge=.55, off=(20, 18)); F = kaynat(F, t); isik(F, 760, 500, .85, .5); return kunye(F, t, A('C05@süleyman')-.1, c6-.1, 'Süleyman, Cem’in elçisi', x=860, y=130)
@plan(c6, c7)
def f_c6(t):
    e = SULEY(); q = CEM65(); S1 = zemin(t, 90); bas(S1, e, MT(e, 1590, 1340, 500, 370, 2.0+.05*(t-c6))); S1 = kaynat(S1, t); isik(S1, 500, 470, .5, .7); S2 = zemin(t, 330); bas(S2, q, MT(q, 2030, 1690, 1470, 520, 2.1+.04*(t-c6))); S2 = kaynat(S2, t+.2); isik(S2, 1470, 480, .5, .7); F = zemin(t); ikili(F, S1, S2, 1000); return buyuk(F, 'BİNME', t, A('C06@binme')-.08, y=812, b=190, x=500, serit=True)
@plan(c7, c8)
def f_c7(t):
    F = zemin(t); kiyi(F, t, 600); g = GEMI(); u = in2(sg(t, C('C07')+.35, c8+1.2)); s = lerp(.62, .50, u); X = lerp(1120, 1700, u); bas(F, g, MT(g, 1500, 2400, X, 905+8*math.sin(t*1.4), s, r=.014*math.sin(t*1.1)), golge=.25); F2 = np.zeros((H, W), f32); D = deniz_ink(); F2[880:] = D[320:320+200, 200:200+W]; K_ = np.zeros((H, W), f32); K_[885:] = 1; K_ = cv2.GaussianBlur(K_, (0, 0), 3); F = F*(1-K_[..., None])+kagit(30, 200)*K_[..., None]; cizgi(F, F2); p = TEPE(); bas(F, p, MT(p, 1190, 3286, 150, 1330, 1.3), golge=.3); F = kaynat(F, t); return isik(F, 1100, 520, .85, .5)
@plan(c8, c9)
def f_c8(t):
    ta, tb = A('C08@birinin')-.2, A('C08@nedenini')-.55
    if t < ta: return sah(t, 72, [(c8, (1080, 1650, 1.12)), (ta, (1120, 1500, 1.22), lambda u: u)], acil=c8, isk=(960, 460, .75, .75))
    if t < tb: return sah(t, 72, [(ta, (1230, 2300, 1.9)), (tb, (1270, 2180, 2.15), lambda u: u)], isk=(960, 520, .6, .8))
    p = cem_goz(kf(t, [(tb, -1.), (tb+.5, -1.), (tb+.75, .9)]), kf(t, [(tb, .8), (tb+.5, .8), (tb+.75, .1)]), max(0, 1-abs(t-tb-.6)/.09)); F = zemin(t, 40); bas(F, p, MT(p, 1262, 1290, 1120, 540, 2.5+.12*(t-tb))); F = kaynat(F, t); return isik(F, 960, 540, .6, .82)
@plan(c9, c10)
def f_c9(t):
    ts = A('C09@kralların')-.2
    if t < ts:
        F = sah(t, 72, [(c9, (1560, 1500, 2.1)), (ts, (1600, 1520, 2.25), lambda u: u)], a=.35); k = kadeh(); bas(F, k, MT(k, 210, 300, 960, 560, 1.35, r=.02*math.sin(t*1.3)), golge=.6, off=(20, 26), ton=1.12); u = (t-A('C09@zehre')+.05)/.45
        if u > 0:
            l = np.zeros((H, W), f32); y = lerp(-60, 240, min(1, u)**2)
            if u < 1: cv2.ellipse(l, (960, int(y)), (17, 26), 0, 0, 360, 1., -1, cv2.LINE_AA)
            else: v = (u-1)*.45; [cv2.ellipse(l, (960, 238), (int(30+260*(v+d)), int(8+66*(v+d))), 0, 180, 360, max(0, 1-(v+d)*1.6), 5, cv2.LINE_AA) for d in (0, .12) if v > d*.5]
            cizgi(F, l)
        F = kaynat(F, t); return isik(F, 960, 520, .55, .8)
    return sah(t, 72, [(ts, (1560, 1640, 2.3)), (c10, (1380, 1650, 2.0))], isk=(960, 500, .7, .7))
@plan(c10, c11)
def f_c10(t):
    ta, tb = A('C10@önündekilerden')-.2, A('C10@yedi')-.35
    if t < ta: p = cem_goz(.2, .1, max(0, 1-abs(t-c10-1.1)/.09)); F = zemin(t, 40); bas(F, p, MT(p, 1262, 1262, 1180, 520, 2.1+.10*(t-c10), r=.03*math.sin((t-A('C10@gerek'))*7)*math.exp(-max(0, t-A('C10@gerek'))*1.5)*(t > A('C10@gerek')))); F = kaynat(F, t); return isik(F, 960, 520, .6, .75)
    if t < tb: a = t*2.6; F = sah(t, 72, [(ta, (1380+14*0, 1880, 3.0)), (tb, (1360, 1900, 3.35), lambda u: u)], isk=(960, 560, .55, .75), r=.012*math.sin(a), X=960+12*math.cos(a), Y=540+8*math.sin(a)); return F
    p = cem_goz(0, .9, 1-sg(t, tb+.9, tb+1.0)*.0-.0 if tb+.55 < t < tb+.72 else 0); F = zemin(t, 40); u = t-tb; bas(F, p, MT(p, 1262, 1330, 1120, 560+9*math.sin(u*9)*(u > .3), 2.7)); F = kaynat(F, t); return isik(F, 960, 560, .6, .8)
@plan(c11, c12)
def f_c11(t):
    F = sah(t, 122, [(c11, (1190, 1750, 1.3)), (c12, (1010, 1900, 1.95))], acil=c11, isk=(960, 520, .7, .7)); return kunye(F, t, c11+.4, c12-.15, 'Caoursin · bu resimler onun kitabından', y=790)
CICEK = lambda: gul()
@plan(c12, c13)
def f_c12(t):
    tk = A('C12@sokaklara')-.25
    if t < tk:
        F = zemin(t, 20); cek(F, t, 68, [(c12, (960, 1150, 1.35)), (tk, (820, 1120, 1.55), lambda u: u)], acil=c12); z = kf(t, [(c12, (960, 1150, 1.35)), (tk, (820, 1120, 1.55), lambda u: u)])
        for i, (px, py) in enumerate(((620, 1420), (300, 1440), (880, 1420), (420, 1450), (760, 1440))):
            u = t-A('C12@toplarla')+.35-i*.17
            if 0 < u < 1.4:
                X, Y = 960+(px-z[0])*z[2], 540+(py-z[1])*z[2]; l = np.zeros((H, W), f32); m = np.zeros((H, W), f32); g = random.Random(i); q_ = []
                for j in range(13): a = g.uniform(-2.5, -.6); R_ = (40+130*ou(min(1, u)))*g.uniform(.3, 1.1); c = (int(X+math.cos(a)*R_*1.3), int(Y+math.sin(a)*R_)); rr = int(18+58*ou(min(1, u*1.3))); cv2.circle(m, c, rr, 1., -1, cv2.LINE_AA); q_.append((c, rr))
                M8 = (m > .5).astype(np.uint8); l = (cv2.dilate(M8, np.ones((5, 5), np.uint8))-cv2.erode(M8, np.ones((3, 3), np.uint8))).astype(f32); [cv2.ellipse(l, c, (int(rr*.82), int(rr*.82)), 0, 20, 110, 1., 4, cv2.LINE_AA) for c, rr in q_]; [cv2.line(l, (int(X+26*math.cos(a)), int(Y+26*math.sin(a))), (int(X+(60+50*(k % 2))*math.cos(a)), int(Y+(60+50*(k % 2))*math.sin(a))), max(0, 1-u*4), 7, cv2.LINE_AA) for k, a in enumerate(np.linspace(-2.8, -.3, 9))]; v = max(0, 1-max(0, u-.7)/.7); carp(F, 1-m*v); F += kagit(5, 5, 1.12)*(m*v)[..., None]; cizgi(F, l, v)
        F = kaynat(F, t); return isik(F, 960, 500, .85, .5)
    F = zemin(t, 20); cek(F, t, 68, [(tk, (960, 2230, 1.36)), (c13, (960, 2210, 1.46), lambda u: u)]); r = random.Random(8); g = gul()
    for i in range(46): T0 = tk-.5+r.uniform(0, 1.7); u = (t-T0)/1.1; x, y, s = r.uniform(0, W), 760+r.uniform(0, 310), r.uniform(.2, .38); u > 0 and bas(F, g, MT(g, 150, 150, x+(1-min(1, u))*60*math.sin(i), lerp(-80, y, min(1, u)), s, r=i+(1-min(1, u))*3), golge=.35, off=(5, 7))
    F = kaynat(F, t); return isik(F, 960, 520, .85, .5)
@plan(c13, c14)
def f_c13(t): return sah(t, 29, [(c13, (1500, 900, 1.35)), (c14, (1560, 870, 1.55), lambda u: u)], acil=c13, r=.012*math.sin(t*1.6), isk=(960, 460, .85, .5))
RF2 = [(7.27, 43.7), (4.5, 44.6), (1.75, 45.95)]; RF = [(28.2, 36.4), (24, 35.2), (18, 36), (11.5, 38), (8.6, 41.3), (7.27, 43.7)]; FM = [(1.75, 45.95), (7, 47.6), (13, 48.2), (19.05, 47.5)]; MI = [(19.05, 47.5), (22.5, 45), (26, 43), (28.9, 41.2)]
def ara(p, n=12): q = np.array(p, float); k = np.linspace(0, len(q)-1, n*(len(q)-1)); return [(np.interp(v, range(len(q)), q[:, 0]), np.interp(v, range(len(q)), q[:, 1])) for v in k]
@plan(c14, c15)
def f_c14(t):
    F = zemin(t, 80); f = hrt(F, t, [(c14, (16.8, 42.7, .56)), (c15, (16.5, 42.9, .58), lambda u: u)]); ta, tb, tc = A('C14@fransa')-.6, A('C14@macaristan')-.55, A('C14@ülkesine')-.45
    yol(F, [f(p) for p in ara(RF+RF2[1:])], sg(t, c14+.1, ta+.7), k=12, kesik=60); yol(F, [f(p) for p in ara(FM)], sg(t, tb, tb+.75), k=8, kesik=16); yol(F, [f(p) for p in ara(MI)], sg(t, tc, tc+.75), k=8, kesik=16); F = kaynat(F, t); isik(F, 960, 540, .9, .4)
    for ad, k, T0 in (('RODOS', 'rodos', c14+.1), ('FRANSA', 'fransa', ta+.4), ('MACARİSTAN', 'macar', tb+.6), ('İSTANBUL', 'istanbul', tc+.6)): a = sg(t, T0, T0+.2); nokta(F, f(k), a); ad_(F, ad, f(k), a, 96, -72)
    return F
@plan(c15, cson)
def f_c15(t):
    F = zemin(t, 80); f = hrt(F, t, [(c15, (16.5, 42.9, .58)), (c15+1.1, (4.6, 47.3, 1.05)), (cson, (4.4, 47.4, 1.12), lambda u: u)]); v = 1-sg(t, c15, c15+.6); yol(F, [f(p) for p in ara(RF+RF2[1:])], 1., k=12, kesik=60)
    if v > 0: yol(F, [f(p) for p in ara(FM)], 1., a=v); yol(F, [f(p) for p in ara(MI)], 1., a=v)
    p = f('fransa'); T0 = c15+1.0; u = sg(t, T0, T0+.28); K = KULE()
    if u > 0: s = .42; bas(F, K, MT(K, 900, 1640, p[0], p[1]-900*(1-in2(u))+9*math.sin((t-T0)*50)*math.exp(-max(0, t-T0-.28)*8), s), golge=.6)
    F = kaynat(F, t); isik(F, 960, 520, .8, .6); return buyuk(F, '7 YIL', t, A('C15@yedi')-.05, y=420, b=300, x=1440, serit=True)
