"""H: Trampet. Altın kapanır, boya geri gelir. Tüfekler kalkar, yeni kâğıt okunur, hasırın altından mahkûm elbiseleri çıkar."""
from s_g import *
VUR = [0., .34, .68, .80, .92, 1.36, 1.70, 2.04, 2.16, 2.28, 2.72, 3.06, 3.4, 3.52, 3.64, 4.08, 4.42, 4.76]           # trampet vuruşları (H01'e göre)
def _tambur(b):
    """Pirinç trampet; (0,0) üst derinin ortası."""
    p = egri([(-420, 0, 's'), (-420, 330, 's'), (0, 420), (420, 330, 's'), (420, 0, 's'), (0, 110)]); b.boya(p, rgb('b98a34'), h=12, kab=60, doku='duz', ton=(-420, 0, 420, 0, rgb('6a4416'))); b.altin(p, dolu=True, h=10, a=.9); b.sis(egri([(150, 60), (420, 0), (420, 340), (220, 390)]), rgb('3a1c08'), .55, 40)
    for i in range(9): X = -400+100*i; yy = 104*math.sqrt(max(0, 1-(X/424)**2)); b.cizgi(yol([(X, yy+20), (X+50, 310+80*math.sqrt(max(0, 1-((X+50)/424)**2)))]), (246, 238, 226), 10); b.cizgi(yol([(X+100, 104*math.sqrt(max(0, 1-((X+100)/424)**2))+20), (X+50, 310+80*math.sqrt(max(0, 1-((X+50)/424)**2)))]), (246, 238, 226), 10)
    for y0 in (0, 316):
        q = skia.Op(daire(0, y0+26, 432, 118), daire(0, y0-10, 432, 112), skia.PathOp.kDifference_PathOp); b.boya(q, NAR, h=9, kab=20, doku='tem'); [b.boya(yol([(X-22, y0+118*math.sqrt(max(0, 1-(X/432)**2))+20), (X, y0+118*math.sqrt(max(0, 1-(X/432)**2))-8), (X+22, y0+118*math.sqrt(max(0, 1-(X/432)**2))+20)], True), (246, 238, 226), h=4, kab=6, doku=None) for X in range(-330, 340, 66)]; b.altin(egri([(-432, y0+20), (-300, y0+110), (0, y0+146), (300, y0+110), (432, y0+20)], False), 4)
    b.boya(daire(0, 0, 420, 108), rgb('f2e6cc'), h=6, kab=30, doku='duz', ton=(-300, -80, 300, 80, rgb('cdb28a'))); b.altin(daire(0, 0, 420, 108), 5)
def trampet(t, S):
    """H01: ilk vuruş. Derinin üstünde kar sıçrar; arkada o, sesi tanır."""
    b = Lake(S); a = s0('H01'); T = t-a; son_ = max([v for v in VUR if v <= T], default=-9); d = T-son_; vu = math.exp(-d*9) if d >= 0 else 0; n = sum(v <= T for v in VUR); an = sm(t, kel('H01', 'Trampetin'), kel('H01', 'Trampetin')+1.); du = sm(t, kel('H01', 'Durun')-.1, kel('H01', 'Durun')+.5); arka_s(b, t, 760, 520, 1.6, kub=-900); q = 2*math.sin(t*1.5)-7*vu*(1-an); X = 640; z = 1.45+.06*an
    gbust(b, X, 440+q, z, 1, ten=KISI['dos']['ten'], uz=800); bas_(b, X+8, 444+q, z, 1, .05-.05*an, 'dos', golge=.3, goz=(.75+.45*an)*goz_kirp(t, 4), bak=(.85, .55-.35*an), kas=.2+.55*an, agiz=.05+.13*du); nefes(b, X+200, 560, t, 1.4, a=.5+.4*du, tohum=3)
    DX, DY = 1480, 250; bas_a = 2*math.sin(t*1.5); bust(b, DX, DY+bas_a, 1.12, -1, ASKER, NAR, None, KISI['er3']['ten'], yaka='dik', uz=560, apolet=False); bas_(b, DX-5, DY+4+bas_a, 1.12, -1, .06+.05*vu*(1-an), 'er3', golge=.35, goz=.55*goz_kirp(t, 61), bak=(.4, .9-.5*du), kas=.1, gul=-.1); b.save(); b.tasi(DX-5, DY+4+bas_a); b.olc(-1.12, 1.12); b.don(.06+.05*vu*(1-an)); kasket(b); b.restore(); EL = []
    for k in (0, 1):                                                                       # trampetçinin elleri: çubuk inince alçalır
        us = ((n+k) % 2); y_ = us*min(1, d*7) if d >= 0 and us else us if us else .15*min(1, max(0, d)*4); hx, hy = ((DX-150, 470-58*y_), (DX+196, 470-58*y_))[k]; EL.append((hx, hy, y_)); bkol(b, DX, DY+bas_a, 1.12, -1, 1 if k == 0 else -1, ((290, 440), (-300, 440))[k], ((DX-hx-4)/1.12, (hy-DY-bas_a)/1.12) if k == 0 else ((DX-hx+30)/1.12, (hy-DY-bas_a)/1.12), ASKER, None, tohum=4+k)
    b.save(); b.tasi(1330, 700+5*vu); b.olc(1.12); onbp(b, 'tambur', _tambur, -470, -140, 470, 470)
    if vu > .02: b.isik(daire(0, 0, 300, 74), (255, 226, 170), .5*vu, 30)
    r = rg(71, n)
    for i in range(40): x0 = r.uniform(-330, 330); vy = r.uniform(240, 620); dd = max(0, d); h = vy*dd-900*dd*dd; h = max(0, h); fir(b, daire(x0*(1+.35*dd), r.uniform(-66, 66)-h, r.uniform(3, 7.5)), (252, 252, 255), .95)
    for k in (0, 1): # bagetler
        us = ((n+k) % 2); y_ = lerp(-10, -190, us*min(1, d*7) if d >= 0 else us) if us else lerp(-4, -40, min(1, d*4)); b.save(); tx, ty = (-70+150*k, y_); hx, hy = (EL[k][0]-1330)/1.12, (EL[k][1]-700-5*vu)/1.12; b.boya(kalem([(tx, ty), ((tx+hx)/2, (ty+hy)/2), (hx+(hx-tx)*.10, hy+(hy-ty)*.10)], 13, 20), rgb('8a4a28'), h=6, kab=9, doku=None); b.boya(daire(tx, ty, 17, 14), rgb('7a3a20'), h=6, kab=9, doku=None); b.restore()
    b.restore(); [el(b, hx+(26 if k else -26), hy-20, 1.9 if k else 1.2, 1.12, -1 if k else 1, 'tut', KISI['er3']['ten']) for k, (hx, hy, _) in enumerate(EL)]
    kar_yag(b, t, 90, 61, 56, (2, 6), -30, .9); cerceve(b, .0001 if T < 4.2 else max(.0001, sm(t, a+4.2, a+5.6))); return b, dict(ASKER_L, dikkat=.5*(1-sm(T, 0, .5)))
def havaya(t, S):
    """H02a: nişan bozulur, namlular göğe kalkar; direktekilerin ipi çözülür."""
    b = Lake(S); a = s0('H02'); u = sm(t, a+.1, a+1.); c = kel('H02', 'Direktekileri'); v = sm(t, c, c+1.2); kx = lerp(1130, 1580, sm(t, c-.8, c+.6)); z = lerp(2.75, 2.3, sm(t, c-.8, c+.8)); ky = lerp(700, 770, sm(t, c-.8, c+.6)); b.save(); kamera(b, kx, ky, z); meydan_arka(b, t, kx, z, kub=-900)
    for i, ((x, y), k) in enumerate(zip(DIREK, ('momb', 'gri', 'pet'))):              # her birinin yanında bir er: başlığı geri çeker
        q = sm(t, c+.25*i, c+.9+.25*i); s = .345; direk(b, x+26, y-10, s*4.15); gomlekli(b, k, x, y, s, -1, t, bas_ort=q <= 0, kap=1-q if 0 < q < 1 else 0., kol1=((-200, 540), (lerp(-120, -60, q), lerp(860, 700, q))), kol2=((190, 540), (lerp(120, 60, q), lerp(860, 700, q))), ifade=dict(goz=1.15, bak=(.5, 0), kas=.7, agiz=.1)); b.save(); b.tasi(x, y); b.olc(s*OLC); [b.cizgi(egri([(-196, -1857+yy+500*q*q), (0, -1857+yy+22+560*q*q), (196, -1857+yy+500*q*q)], False), rgb('8a7448'), 13, 1-sm(q, .8, 1), 2) for yy in (700, 724)]; b.restore()
        basci(b, x-70, y+8, .35, t, sm(t, c-.35+.25*i, c+.1+.25*i)*(1-.75*q), ('er4', 'er3', 'er2')[i])
    manga(b, t, 1000, 905, .50, 4, 1-u); b.restore(); kar_yag(b, t, 130, 62, 50, (2, 6), -30, .95); cerceve(b); return b, dict(ASKER_L)
def zincir_(b, P, r=26, a=1.):
    """Altın kenarlı demir zincir, P eğrisi boyunca."""
    Q = ornek(P, 400); d = np.r_[0, np.cumsum(np.hypot(*np.diff(Q, axis=0).T))]; n = max(2, int(d[-1]/(r*1.45))); T = np.linspace(0, d[-1], n)
    for i, w in enumerate(T):
        x, y = np.interp(w, d, Q[:, 0]), np.interp(w, d, Q[:, 1]); x2, y2 = np.interp(min(d[-1], w+4), d, Q[:, 0]), np.interp(min(d[-1], w+4), d, Q[:, 1]); x1, y1 = np.interp(max(0, w-4), d, Q[:, 0]), np.interp(max(0, w-4), d, Q[:, 1]); b.save(); b.tasi(x, y); b.don(math.atan2(y2-y1, x2-x1)); e = daire(0, 0, r, r*.62) if i % 2 == 0 else daire(0, 0, r, r*.20); b.cizgi(e, rgb('30343f'), r*.40, a, 4); b.cizgi(daire(-1, -2, r, r*.62 if i % 2 == 0 else r*.2), rgb('9aa4b6'), r*.10, .8*a, 1); b.restore()
SIB = [egri([(1000, 900), (1120, 760), (1060, 640), (1210, 540), (1300, 440), (1450, 380), (1700, 330)], False), egri([(1180, 940), (1260, 790), (1180, 660), (1290, 560), (1370, 460), (1490, 400), (1700, 345)], False)]+[yol([(1500+44*i, 330), (1500+44*i, 236), (1511+44*i, 218), (1522+44*i, 236), (1522+44*i, 330)]) for i in range(6)]+[egri([(X, Y), (X-34*s, Y), (X-10*s, Y-44*s), (X-26*s, Y-44*s), (X, Y-104*s), (X+26*s, Y-44*s), (X+10*s, Y-44*s), (X+34*s, Y), (X, Y)], False) for X, Y, s in ((960, 640, 1.1), (1420, 640, 1.2), (1560, 560, 1.), (1100, 470, .9), (1700, 640, 1.3), (1660, 460, .8))]
def ferman(t, S):
    """H02b: yeni kâğıt. Sözün altından altın bir yol çıkar: Sibirya. Çerçevedeki altın geri dolmuştur."""
    b = Lake(S); a = kel('H02', 'Yeni'); c = kel('H02', 'Çar'); s_ = kel('H02', 'Dostoyevski'); k = kel('H02', 'Dört'); e = s1('H02'); arka_s(b, t, 520, 520, 1.6, kub=-900, gx=-400); u = sm(t, s_-.4, k+.3); b.sis(dik(860, -60, W+60, H+60), LAKE, .90*u, 60); b.boya(dik(960, -60, W+60, H+60), LAKE, a=.9*u, doku=None, blur=60) if u > .01 else None; kn = (sm(t, a+.4, a+.6)*(1-sm(t, e-.2, e)))*max(0, math.sin(t*13))*(.6+.4*math.sin(t*3.7)); memur_bust(b, 520, 420, 1.42, 1, .10, t, goz=.62*goz_kirp(t, 12), bak=(.35, .7), agiz=.26*kn, golge=.3, cat=.15); b.save(); b.tasi(516, 424); b.olc(1.42); b.don(.10); memur_sapka(b); b.restore()
    kol(b, [(740, 850), (980, 1040), (962, 880)], 160, 112, kar(CEKET, (6, 4, 8), .2), 'tut', 1.25, ten=KISI['memur']['ten'], yon=-1, tohum=6, manset=SUT); P = [(560, 640), (930, 604), (960, 1000), (580, 1030)]; kagit(b, P, 41, satir=9); kol(b, [(330, 760), (380, 1010), (576, 940)], 170, 116, CEKET, 'tut', 1.25, ten=KISI['memur']['ten'], yon=1, tohum=5, manset=SUT)
    if u > 0:
        ciz(b, SIB, sm(t, s_-.2, s_+2.2), 4., 1); z_ = sm(t, k-.2, k+1.4)
        if z_ > 0: P = np.array([(2000, 1010), (1620, 930), (1300, 1000), (1010, 900)], float); Q = ornek(P, 60)[:max(4, int(60*z_))]; zincir_(b, [tuple(v) for v in Q[::6]] if len(Q) > 12 else [tuple(v) for v in Q[::1]], 34)
    kar_yag(b, t, 70, 63, 50, (2, 6), -30, .9, x1=1000 if u > .5 else W+60); cerceve(b); return b, dict(ASKER_L)
def yuzler(t, S):
    """H03: sevinen yok. Birinin bakışı orada kalır."""
    b = Lake(S); a = s0('H03'); k1 = kel('H03', 'Biri,'); k2 = kel('H03', 'Durov'); u = sm(t, k1-.7, k1+.3)+sm(t, k2-.7, k2+.3); cx = 760*u; b.save(); b.tasi(960, 540); b.olc(1.3); b.tasi(-960-cx*.12+60, -480); meydan_arka(b, t, 960+cx*.12, 1.3, kub=-900); b.restore()
    for i, k in enumerate(('gri', 'kas', 'durov')):
        X = 700+900*i-cx*900/760; q = 2.5*math.sin(t*1.4+i)
        if not -400 < X < W+400: continue
        kn = 0 if i == 0 else (sm(t, kel('H03', '"Keşke'), kel('H03', '"Keşke')+.15)*(1-sm(t, kel('H03', 'dedi')-.1, kel('H03', 'dedi'))) if i == 1 else sm(t, kel('H03', '"Bağış'), kel('H03', '"Bağış')+.15)*(1-sm(t, kel('H03', 'diye')-.1, kel('H03', 'diye')))); kn *= max(0, .5+.5*math.sin(t*11.5))*(.6+.4*math.sin(t*4.1)); s = 1.55; gbust(b, X, 480+q, s, 1, ten=KISI[k]['ten'], uz=800); bas_(b, X+8, 484+q, s, 1, (.02, .10, -.03)[i], k, golge=(.55, .4, .3)[i], goz=(1.25, .62*goz_kirp(t, 51), .9*goz_kirp(t, 52))[i], bak=((.0, -.05), (.3, .7), (.8, -.1))[i], kas=(.55, .35, .1)[i], cat=(0, .1, .5)[i], agiz=(.08, .30*kn, .32*kn)[i], gul=(-.1, -.4, -.35)[i])
        if i: nefes(b, X+190, 600+q, t, 1.4, a=.6, tohum=3+i)
    kar_yag(b, t, 90, 64, 40, (2, 6), -30, .9); cerceve(b); return b, dict(ASKER_L)
def hasir(t, S):
    """H04: hasır kalkar. Tabut değil."""
    b = Lake(S); a = s0('H04'); u = sm(t, a+.7, a+2.3); z = 1.9+.12*sm(t, a, s1('H04')+1); arka_s(b, t, 1180, 640, z, kub=-900); X, Y = 960, 960; hasir_araba(b, X, Y, 1.75, u); el_ = 1-sm(t, a+2.4, a+3.2); q = u
    adam(b, 330+0*q, 1010, 1.10, 1, 'gard', ASKER, 'dik', ic=NAR, apolet=False, uz=1350, baslik=kasket, kol1=((-60, 470), (lerp(250, 120, q), lerp(560, 380, q))), kol2=((240, 420), (lerp(400, 250, q), lerp(520, 300, q))), el1='tut', el2='tut', basa=.10, ifade=dict(goz=.7, bak=(.6, .5))); adam(b, 1640, 1010, 1.10, -1, 'er', ASKER, 'dik', ic=NAR, apolet=False, uz=1350, baslik=kasket, ifade=dict(goz=.95+.15*u, bak=(.7, .35), kas=.6*u))
    kar_yag(b, t, 110, 65, 50, (2, 6), -30, .9); cerceve(b); return b, dict(ASKER_L)
PLAN = [('trampet', s0('H01')-.4, trampet, None), ('havaya', s0('H02')-.35, havaya, dict(sure=.7, aci=1.57)), ('ferman', kel('H02', 'Yeni')-.7, ferman, dict(sure=1.1, merkez=(1500, 760), en=440)), ('yuzler', s0('H03')-.6, yuzler, dict(sure=1.1, aci=3.)), ('hasir', s0('H04')-.6, hasir, dict(sure=1.1, aci=1.57))]
