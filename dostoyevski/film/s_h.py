"""H: Trampet. Altın kapanır, boya geri gelir. Tüfekler kalkar, yeni kâğıt okunur, hasırın altından mahkûm elbiseleri çıkar."""
from s_g import *
from meydan import _gokm, _kentm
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
    b = Lake(S); a = s0('H01'); T = t-a; son_ = max([v for v in VUR if v <= T], default=-9); d = T-son_; vu = math.exp(-d*9) if d >= 0 else 0; n = sum(v <= T for v in VUR); an = sm(t, kel('H01', 'Trampetin'), kel('H01', 'Trampetin')+1.); du = sm(t, kel('H01', 'Durun')-.1, kel('H01', 'Durun')+.5); arka_s(b, t, 760, 520, 1.6, kub=-900); q = 2*math.sin(t*1.5)-7*vu*(1-an); X = 540; z = 1.42+.08*an
    gbust(b, X, 440+q, z, 1, ten=KISI['dos']['ten'], uz=800); bas_(b, X+8, 444+q, z, 1, .05-.05*an, 'dos', golge=.3, goz=(.75+.45*an)*goz_kirp(t, 4), bak=(.85, .55-.35*an), kas=.2+.55*an, agiz=.05+.13*du); nefes(b, X+200, 560, t, 1.4, a=.5+.4*du, tohum=3)
    DX, DY = 1430, 300; TX, TY, TS = 1430, 800, .80; bas_a = 2*math.sin(t*1.5); bust(b, DX, DY+bas_a, 1.12, -1, ASKER, NAR, None, KISI['er3']['ten'], yaka='dik', uz=560, apolet=False); bas_(b, DX-5, DY+4+bas_a, 1.12, -1, .06+.05*vu*(1-an), 'er3', golge=.35, goz=.55*goz_kirp(t, 61), bak=(.4, .9-.5*du), kas=.1, gul=-.1); b.save(); b.tasi(DX-5, DY+4+bas_a); b.olc(-1.12, 1.12); b.don(.06+.05*vu*(1-an)); kasket(b); b.restore(); EL = []
    for k in (0, 1):                                                                       # trampetçinin elleri: çubuk inince alçalır
        us = ((n+k) % 2); y_ = us*min(1, d*7) if d >= 0 and us else us if us else .15*min(1, max(0, d)*4); hx, hy = ((DX-150, 606-84*y_), (DX+170, 606-84*y_))[k]; EL.append((hx, hy, y_)); bkol(b, DX, DY+bas_a, 1.12, -1, 1 if k == 0 else -1, ((252, 512), (-262, 512))[k], ((DX-hx-4)/1.12, (hy-DY-bas_a)/1.12) if k == 0 else ((DX-hx+30)/1.12, (hy-DY-bas_a)/1.12), ASKER, None, w0=140, w1=100, tohum=4+k)
    b.save(); b.tasi(TX, TY+4*vu); b.olc(TS); onbp(b, 'tambur', _tambur, -470, -140, 470, 470)
    if vu > .02: b.isik(daire(0, 0, 300, 74), (255, 226, 170), .5*vu, 30)
    r = rg(71, n)
    for i in range(40): x0 = r.uniform(-330, 330); vy = r.uniform(240, 620); dd = max(0, d); h = vy*dd-900*dd*dd; h = max(0, h); fir(b, daire(x0*(1+.35*dd), r.uniform(-66, 66)-h, r.uniform(3, 7.5)), (252, 252, 255), .95)
    for k in (0, 1): # bagetler
        us = ((n+k) % 2); y_ = lerp(-10, -250, us*min(1, d*7) if d >= 0 else us) if us else lerp(-4, -40, min(1, d*4)); b.save(); tx, ty = (-70+150*k, y_); hx, hy = (EL[k][0]-TX)/TS, (EL[k][1]-TY-4*vu)/TS; b.boya(kalem([(tx, ty), ((tx+hx)/2, (ty+hy)/2), (hx+(hx-tx)*.10, hy+(hy-ty)*.10)], 13, 20), rgb('8a4a28'), h=6, kab=9, doku=None); b.boya(daire(tx, ty, 17, 14), rgb('7a3a20'), h=6, kab=9, doku=None); b.restore()
    b.restore(); [el(b, hx+(26 if k else -26), hy-20, 1.9 if k else 1.2, 1.12, -1 if k else 1, 'tut', KISI['er3']['ten']) for k, (hx, hy, _) in enumerate(EL)]
    kar_yag(b, t, 90, 61, 56, (2, 6), -30, .9); cerceve(b, .0001 if T < 4.2 else max(.0001, sm(t, a+4.2, a+5.6))); return b, dict(ASKER_L, dikkat=.5*(1-sm(T, 0, .5)))
def tufek(b, x, y, s, a):
    """Tüfek; (x, y) tetik eli, a: 0 dik, pi/2 sağa doğrultulmuş."""
    b.save(); b.tasi(x, y); b.olc(s); b.don(a); b.boya(egri([(-34, 270, 's'), (-26, 120), (-22, 0), (-20, -300, 's'), (18, -300, 's'), (22, -20), (36, 60), (44, 276, 's')]), rgb('6a3a22'), h=10, kab=20, doku='tem', aci=1.5); b.boya(kalem([(0, -60), (0, -820)], 26, 20), rgb('aab4c6'), h=9, kab=9, doku=None, ton=(-12, 0, 12, 0, rgb('5a6478'))); [b.altin(dik(-24, yy, 24, yy+20, 4), dolu=True, h=5) for yy in (-120, -300)]; b.boya(kalem([(1, -770), (4, -1040)], 15, 2), rgb('dfe6f2'), h=6, kab=5, doku=None, ton=(-6, 0, 8, 0, rgb('9aa6ba'))); b.altin(dik(-13, -822, 13, -796, 4), dolu=True, h=5); b.boya(egri([(20, 18), (52, 10), (54, -36), (22, -40)]), rgb('8a8fa0'), h=5, kab=6, doku=None); b.restore()
def nisanci(b, x, y, s, k, t, u, tit=0., **ifd):
    """Yandan nişan alan er; u: 0 doğrultulmuş, 1 namlu gökte."""
    a = lerp(math.pi/2+.015*math.sin(t*1.3+x), .30, u)+tit*(.006*math.sin(t*23)+.004*math.sin(t*37)); px, py = x+lerp(300, 236, u)*s, y+lerp(178, 392, u)*s; yo = np.array([math.sin(a), -math.cos(a)]); H1, H2 = np.array([px, py])+yo*6*s, np.array([px, py])+yo*250*s
    ba = lerp(.13, -.05, u); O2 = (x+150*s, y+300*s); kol(b, [O2, ((O2[0]+H2[0])/2+lerp(20, 60, u)*s, max(O2[1], H2[1])+lerp(110, 30, u)*s), tuple(H2+np.array([0, 34*s*(1-u)]))], 118*s, 82*s, kar(ASKER, (6, 4, 8), .25), None, 1., tohum=5)
    bust(b, x, y, s, 1, ASKER, NAR, None, KISI[k]['ten'], yaka='dik', uz=1500, apolet=False); bas_(b, x+5*s+14*s*(1-u), y+4+14*s*(1-u), s, 1, ba, k, golge=.3, **ifd); b.save(); b.tasi(x+5*s+14*s*(1-u), y+4+14*s*(1-u)); b.olc(s); b.don(ba); kasket(b); b.restore(); tufek(b, px, py, s, a)
    el(b, *H2, a+lerp(.5, 1.3, u), .95*s, 1, 'tut', KISI[k]['ten']); O1 = (x-150*s, y+290*s); kol(b, [O1, ((O1[0]+H1[0])/2-lerp(30, 0, u)*s, max(O1[1], H1[1])+lerp(170, 120, u)*s), tuple(H1)], 124*s, 86*s, ASKER, 'tut', 1.*s, ten=KISI[k]['ten'], yon=-1, tohum=6)
def namlu(t, S):
    """H01-H02: namlular boşluğa bakıyor; komutla birlikte göğe kalkar. Arkada yalnız gök."""
    b = Lake(S); a = s0('H02'); z = 1.+.05*sm(t, a-2.5, a+1.8); cx, cy, zz = 700, 262, 2.3; b.save(); kamera(b, cx, cy, zz); kat(b, 'gokm', _gokm); b.restore(); b.save(); b.tasi(960, 620); b.olc(z); b.tasi(-960, -620)
    for i, (x, y, s, k) in enumerate(((890, 250, .74, 'h2'), (610, 330, .92, 'gard'), (290, 440, 1.16, 'er'))):
        u = sm(t, a+.10+.10*i+(.25 if i == 2 else 0), a+.75+.12*i+(.35 if i == 2 else 0)); u = u+.05*math.sin(math.pi*min(1, max(0, (t-a-.75-.12*i)/.4))); so = i == 2; nisanci(b, x, y+2*math.sin(t*1.5+i), s, k, t, u, 1. if so else .15, goz=(lerp(1.05, .30 if a+1.5 < t < a+2.0 else .95, u) if so else lerp(.55, .8, u))*goz_kirp(t, 90+i), bak=(lerp(.95, .5, u), lerp(-.05, -.35, u)), kas=.75 if so else .1, agiz=.16*u if so else .02, allik=.5*so)
    b.restore(); nefes(b, 470, 640, t, 1.7, a=.8, sure=1.7, tohum=9); kar_yag(b, t, 120, 162, 60, (2, 7), -26, .95); cerceve(b, .0001 if t < s0('H01')+4.2 else max(.0001, sm(t, s0('H01')+4.2, s0('H01')+5.6))); return b, dict(ASKER_L)
def havaya(t, S):
    """H02a: çuvallar çekilir, ipler çözülür. Direktekiler yeniden görür."""
    b = Lake(S); c = kel('H02', 'Direktekileri'); e = kel('H02', 'Yeni')+.5; z = lerp(2.35, 2.55, sm(t, c-.6, e)); b.save(); kamera(b, 1636, 762, z); meydan_arka(b, t, 1636, z, kub=-900)
    for i, ((x, y), k) in enumerate(zip(DIREK, ('momb', 'gri', 'pet'))):              # her birinin yanında bir er: çuvalı iki eliyle çeker
        p = c-.35+(0., .62, .27)[i]; h = 2-sm(t, p, p+.55)-sm(t, p+.65, p+1.3); ip = sm(t, p+.75, p+1.6); s = .345; bagli(b, k, x, y, s, t, max(0, h-1), i+1, ip=ip, son=sm(t, p+.5, p+1.4)); basci(b, x-58, y+10, .35, t, h, (x, y, s), ('er4', 'er3', 'er2')[i])
    b.restore(); kar_yag(b, t, 130, 62, 50, (2, 6), -30, .95); cerceve(b); return b, dict(ASKER_L)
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
    for i, k in enumerate(('gri', 'keske', 'durov')):
        X = 700+900*i-cx*900/760; q = 2.5*math.sin(t*1.4+i)
        if not -400 < X < W+400: continue
        kn = 0 if i == 0 else (sm(t, kel('H03', '"Keşke'), kel('H03', '"Keşke')+.15)*(1-sm(t, kel('H03', 'dedi')-.1, kel('H03', 'dedi'))) if i == 1 else sm(t, kel('H03', '"Bağış'), kel('H03', '"Bağış')+.15)*(1-sm(t, kel('H03', 'diye')-.1, kel('H03', 'diye')))); kn *= max(0, .5+.5*math.sin(t*11.5))*(.6+.4*math.sin(t*4.1)); s = 1.55; gbust(b, X, 480+q, s, 1, ten=KISI[k]['ten'], uz=800); bas_(b, X+8, 484+q, s, 1, (.02, .10, -.03)[i], k, golge=(.55, .4, .3)[i], goz=(1.25, .62*goz_kirp(t, 51), .9*goz_kirp(t, 52))[i], bak=((.0, -.05), (.3, .7), (.8, -.1))[i], kas=(.55, .35, .1)[i], cat=(0, .1, .5)[i], agiz=(.08, .44*kn, .46*kn)[i], gul=(-.1, -.4, -.35)[i])
        if i: nefes(b, X+190, 600+q, t, 1.4, a=.6, tohum=3+i)
    kar_yag(b, t, 90, 64, 40, (2, 6), -30, .9); cerceve(b); return b, dict(ASKER_L)
def hasir(t, S):
    """H04: hasırı iki er kaldırır: sağdaki ucunu kaldırıp bırakır, soldaki kendine çeker. Altından elbiseler çıkar."""
    b = Lake(S); a = s0('H04'); u0 = sm(t, a-.1, a+.5); u = .05*u0+.95*sm(t, a+.45, a+2.5); z = 1.42+.08*sm(t, a, s1('H04')+1); arka_s(b, t, 1060, 560, z, kub=-900, gx=-900); b.save(); b.tasi(960, 700); b.olc(1+.05*sm(t, a+1, s1('H04')+1)); b.tasi(-960, -700); X, Y, s = 985, 962, 1.6
    ch = math.sin(u*13)*(1 if .06 < u < .99 else 0); lx, ly = X-392*s, Y-(205-34*ch)*s; f = lambda bx, by, o, yn, P: ((P[0]-bx)/o*yn, (P[1]-by)/o+1857); o = 1.08*OLC; bir = sm(u, .14, .30); g = lambda P, R, v: (lerp(P[0], R[0], v), lerp(P[1], R[1], v))
    R1, R2 = f(1738, 1012, o, -1, (X+350*s, Y-(190+60*u0)*s)), f(1738, 1012, o, -1, (X+318*s, Y-(236+60*u0)*s)); R1, R2 = g(R1, (40, 760), bir), g(R2, (150, 750), bir)
    adam(b, 1738, 1012, 1.08, -1, 'er', ASKER, 'dik', ic=NAR, apolet=False, uz=1350, baslik=kasket, kol1=(((-184+R1[0])/2-20, max(298, R1[1])*.6+(298+R1[1])*.2+70), R1), kol2=(((170+R2[0])/2+20, max(296, R2[1])*.6+(296+R2[1])*.2+60), R2), el1='tut', el2='tut', basa=.10, ifade=dict(goz=(.8+.35*sm(u, .5, 1))*goz_kirp(t, 38), bak=(.7, .5), kas=.2+.5*sm(u, .5, 1), agiz=.12*sm(u, .6, 1)))
    hasir_araba(b, X, Y, s, max(.0001, u), kal=u0*(1-sm(u, .10, .30)))
    e_ = .05*ch; L1, L2 = f(196, 1016, o, 1, (lx+14, ly+66)), f(196, 1016, o, 1, (lx+26, ly-34-40*max(0, -ch))); adam(b, 196, 1016, 1.08, 1, 'gard', ASKER, 'dik', ic=NAR, apolet=False, uz=1350, baslik=kasket, egil=-.03-e_, kol1=(((-184+L1[0])/2-30, (298+L1[1])/2+120), L1), kol2=(((170+L2[0])/2+10, (296+L2[1])/2+110), L2), el1='tut', el2='tut', basa=.08, ifade=dict(goz=.75*goz_kirp(t, 39), bak=(.7, .45), kas=.15))
    b.restore(); kar_yag(b, t, 110, 65, 50, (2, 6), -30, .9); cerceve(b); return b, dict(ASKER_L)
PLAN = [('trampet', s0('H01')-.4, trampet, None), ('namlu', kel('H01', 'Durun')-.30, namlu, dict(sure=.5, aci=0.)), ('havaya', kel('H02', 'Direktekileri')-.75, havaya, dict(sure=.6, aci=1.57)), ('ferman', kel('H02', 'Yeni')-.7, ferman, dict(sure=1.1, merkez=(1500, 760), en=440)), ('yuzler', s0('H03')-.6, yuzler, dict(sure=1.1, aci=3.)), ('hasir', s0('H04')-.6, hasir, dict(sure=1.1, aci=1.57))]
