"""A: kapı. B: kurye ve defter. Kapı odası L bölümünde aynısıyla döner."""
from plan import *; from figur import _p; from esya import _kanat
KX, KY = 620, 760            # kapının yeri
def oda_duvar(ton=-.62): return duvar(-60, -60, 1980, KY, 'porfir', 230, 104, 1, ton)+doseme(KY, 1130, KX, KY-150, 'gri', 'karanlik', 7, 18, 330, 1, ton*.75)
AX, AY, AK = 1470, 330, .92    # adamın başı, boyu
def adam_M(k=AK): return tasi(AX, AY)@olc(k)
_S, _O = sirt()
def basi_don(L, u):
    """arkası dönük baş yarıya kadar döner: teller kayar, bir kulak saklanır, yanaktan ince bir dilim görünür"""
    O = []
    for p in L:
        c = p.P.mean(0); ust = p.P[:, 1].max() < 72
        if ust and p.tas == 'karanlik' and len(p.P) < 60 and abs(c[0]) < 45 and np.ptp(p.P[:, 0]) < 60: p = p.t(tasi(-15*u*(1-abs(c[0])/90), 0))
        elif ust and c[0] > 40: p = p.t(tasi(-26*u, 0)@olc(1-.4*u, 1, 44, 0))
        elif ust and c[0] < -40: p = p.t(tasi(30*u, 2*u))
        O.append(p)
    if u > .05: O.insert(max(0, len(O)-8), _p([(-34, -46), (-45-5*u, -24), (-47-5*u, -10), (-47-11*u, 6), (-46-5*u, 14), (-45-6*u, 26), (-38, 44), (-20, 50), (-14, -40)], 'karanlik', 21, .30*u, (.1, .4, .3), dikis=.6))
    return O
def tikla(t, L): return sum(math.exp(-((t-x)/.05)**2) for x in L)
def zarf_yolu(t, a, c):
    """kapının altından bize kayar"""
    u = ara(t, a, c); y = KY+10+(860-KY)*u**1.5; k = .10+.42*u**1.4; return tasi(KX+(760-KX)*u, y)@olc(k, k*(.34+.36*u))@don(-.10*u-.2*(1-u))
def oda(t, z, son=None):
    """z: sözcük saatleri. t0 vuruş, gel zarf, adam, kagit, suclu, dost, karan, sor, bos"""
    v = tikla(t, z['vur']); ac = ara(t, z['dost']-.4, z['dost']+1.4)*(1-ara(t, z['sor']+.7, z['sor']+1.7)) if 'dost' in z else 0.; ac2 = ara(t, z['karan']-.3, z['karan']+1.2)*(1-ara(t, z['sor']+.7, z['sor']+1.7)) if 'dost' in z else 0.
    aydin = .10+.30*ara(t, z['adam']-1.2, z['adam']+.6)+.25*ac; kar_ = -.95+aydin*.95
    O = [p.kop(ton=min(.2, p.ton+kar_)) for p in oda_duvar(-.18)]
    ic = [Parca(kutu(KX, KY-700, 300, 720), 'kara', 1, ton=-.5, dikis=0)]
    O += T(kapi(KX, KY, 380, 610, .62*ac, .62*ac2, 1., ic if ac2 > .02 else None, kton=-.55+aydin*.7), tasi(2.5*v, 0)); O = O if v < .02 else O
    O += kapi_isigi(KX, KY, 380, .10+.5*ac, 330, 1.)
    u = ara(t, z['adam']-1.0, z['adam']+.9)      # ışık adama uzanır
    if u > 0: O += [isik_(A((KX+40, KY+6), (KX+188, KY+6), (KX+188+(AX+190-KX-188)*u, KY+6+150*u), (KX+40+(AX-170-KX-40)*u, KY+6+215*u)), .24*u, 'altin', .3)]
    kapa = 1-ara(t, z['sor']+.5, z['sor']+1.5) if 'sor' in z else 1.; bd = ara(t, z['sor']-.5, z['sor']+.6) if 'sor' in z else 0.
    M = adam_M(); bos = 0 if 'bos' not in z else ara(t, z['bos']-.2, z['bos']+.9)
    if bos > 0: O += oyuk(uygula(M, _S), kenar=.6*bos, a=min(1, bos*2))
    if bos < 1 and t < z.get('yuz', 1e9): q = T([p.kop(ton=p.ton-.85+.80*u*kapa) for p in basi_don(_O, bd)], M); O += q if bos <= 0 else [p.t(tasi(0, -30*bos)).kop(a=1-ara(bos, .2, .9), kalk=bos) for p in q]
    # mektup
    if t < z['kagit']+.9 and t > z['gel']-.05:
        M_ = zarf_yolu(t, z['gel'], z['gel']+1.9); w = ara(t, z['kagit']-.5, z['kagit']+.5); q = T(zarf(), M_); c = np.vstack([p.P for p in q]).mean(0); O += [p.t(tasi((560-c[0])*w, (600-c[1])*w)@olc(1+.9*w, 1+1.9*w, *c)).kop(kalk=.35+.4*w, a=1-ara(w, .75, 1)) for p in q]
    w = ara(t, z['kagit']-.05, z['kagit']+.8)*(1-ara(t, z['dost']+.7, z['dost']+1.6) if 'dost' in z else 1.)
    if w > 0: O += [p.kop(a=p.a*min(1, w*2), kalk=.5*(1-w)) for p in mektup_ac(t, z, w)]
    return O
def mektup_ac(t, z, w, M=None, soz='SUÇLU', ad_a=1.):
    M = tasi(560, 560)@don(-.035)@olc(1.02, .35+.65*w) if M is None else M; O = T(kagit(640, 800, 0), M); y = yazi_satiri(-190, -190, 380, 26, 7, 'agac', -.45); n = int(len(y)*ara(t, z['ad_']-.1, z['ad_']+.9)) if ad_a < 2 else len(y)
    O += T([p for i in range(4) for p in yazi_satiri(-240, -320+i*30, 480*(1 if i < 3 else .5), 8, 60+i)], M)+T(y[:n], M)+T([Parca(serit([(-215, -140), (0, -136), (215, -140)], (1, 3, 1), 5), 'agac', 7, ton=-.3, dikis=0)], M)
    H_ = harfler(soz, 0, 52, 142, 'kizil', 'Cinzel_900Black.ttf')
    for i in range(6):
        v = otur((t-z['suclu']-i*.055)/.32); G_ = [q for q in H_ if q.ad == f'harf{i}']
        if v > 0 and G_: c = np.vstack([q.P for q in G_]).mean(0); O += T([q.t(olc(1+.7*(1-v), cx=c[0], cy=c[1])).kop(kalk=(1-v)*1.5, a=min(1, v*3), ad='suclu%d' % i) for q in G_], M)
    return O+T([p for i in range(4) for p in yazi_satiri(-240, 170+i*34, 480*(1 if i < 3 else .4), 8, 80+i)], M)
ZA = dict(vur=(.35, .72, 1.09), gel=sz('A01', 'Uzak')-.1, adam=b('A02'), kagit=b('A03', -.2), ad_=sz('A03', 'Adının'), suclu=sz('A03', 'suçlu')-.35, dost=sz('A04', 'Verirsen'), karan=sz('A04', 'Vermezsen'), sor=b('A05'), bos=b('A06', .3))
def s_a(t): return oda(t, ZA)
ekle(0, s_a, 0, kam=[(0, 640, 690, 2.0), (1.2, 640, 690, 1.95), (ZA['gel']+2.2, 720, 700, 1.45), (ZA['adam']+1.6, 1020, 560, 1.06), (ZA['kagit']+.2, 1010, 560, 1.05), (ZA['suclu']-.5, 820, 560, 1.18), (ZA['suclu']+.6, 760, 560, 1.22), (ZA['dost']+.6, 770, 560, 1.22), (ZA['dost']+2., 860, 520, 1.12), (ZA['karan']+2, 960, 540, 1.04), (ZA['sor']-1.2, 1180, 500, 1.28), (ZA['sor']+1., 1330, 440, 1.62), (ZA['bos']+2.8, 1440, 500, 1.72), (b('B01'), 1470, 520, 1.95)])
# ---- B
_bg = 372/344*.66
def bos_goz(i, kenar=.5): return kirp(oyuk(uygula(tasi(goz_yer(i), 250)@olc(.62), _S), kenar=kenar, ad='bosluk' if i == 0 else f'bosluk{i}'), goz_ic(i))
_DB = list(defter_sayfa())+[p for i in range(7) for p in bos_goz(i)]
def s_defter(t): return _DB
ekle(b('B01', -.9), s_defter, 1.9, kam=[(b('B01'), 330, 330, 1.9), (sz('B01', 'Geçmişten')+.2, 480, 420, 1.35), (sz('B01', 'üç'), 1100, 420, 1.12), (s('B01'), 2500, 420, 1.12), (b('B02', 1.), 2830, 400, 1.16)], yeni=(.1, .5), sinir=(-380, -38, 4400, 1118))
_arma = T(arma(1.75), tasi(700, 500))
def s_arma(t): return gok_(3, 1140, 'karanlik', 0, -.25)+_arma+harfler('MEDICI', 1320, 560, 150, 'fildis', 'Cinzel_900Black.ttf')
ekle(b('B02', -.5), s_arma, 1.6, 'dal', pen=goz_ic(5), kam=[(b('B02'), 700, 500, 1.35), (b('B02', 1.4), 960, 520, 1.0), (b('B02', 4), 960, 520, 1.05)])
_flo = floransa()
def s_flo(t): return _flo
ekle(sz('B02', 'Floransalı')-.3, s_flo, 1.9, kam=[(b('B02', 2), 960, 520, 1.12), (s('B02', 1), 940, 560, 1.0)])
_duv = cinili(-40, -20, 1980, 1140)
def goz_(t, L): return 1-max([math.exp(-((t-x)/.085)**2) for x in L]+[0])
def fatih_bas(t, x, y, k, bak=0., kas=0., egik=0., kirpma=(), goz=1.):
    by = 3*math.sin(t*1.3); kaf = yuz(burun=.9, kemer_=.75, goz=goz_(t, kirpma)*goz, bak=bak, kas=kas)+sakal('agac', .35, .04)+ad_(kavuk(), 'yelken', ('kalsedon',)); F = boyun()+govde('kizil', 'agac', 1.12, 'lapis', 'altin')+T(kaf, don(-egik, 16, 60)); return T(etiket(F, 'fatih'), tasi(x, y+by)@olc(k))
def pencere(x, y, w, h, ic, cer='fildis'): return [Parca(kemer(x, y+18, w+48, h+48, .9), cer, 3, .1, 1., -.1, (.1, .3), dikis=1.1, ad='#pencere'), Parca(kemer(x, y, w, h, .9), 'kizil', 4, .1, dikis=.8, ad='#pencere')]+kirp(ic, kemer(x, y-18, w-42, h-44, .9))
_ist = istanbul()
def haliclik(t, gx=1330, hiz=9, t0=0): return _ist+dalga(t, 800, 1080)+T(gemi(.8), tasi(gx-(t-t0)*hiz, 884+4*math.sin(t*1.5)))
_ks = siluet(tam('katil'))
def s_b03(t):
    c0 = sz('B03', 'katildi'); O = _duv+pencere(960, 760, 420, 560, T(haliclik(t, 1200, 9, 45), tasi(160, 170)@olc(.72)))
    O += doseme(930, 1120, 960, 700, 'fildis', 'turkuaz', 3, 18, 300, 4, -.35)
    M = tasi(400, 1010)@olc(-1.0, 1.0)@tasi(0, -738); u = ara(t, c0-.5, c0+.3)
    k_ = golge(tam('katil', bk=dict(goz=goz_(t, (c0+1.2,)))), .93-.0*u, 'karanlik'); O += T(k_, M)
    return O+fatih_bas(t, 1480, 400, 2.0, bak=-.5*ara(t, b('B03', 1.8), b('B03', 2.6)), kas=-.3*u, kirpma=(b('B03', 1.2), b('B03', 4.4)))
def golge(L, k=.9, tas='karanlik', dikis=.5):
    """kişiyi tek taş gölgeye çevirir; k: koyuluk"""
    return [p.kop(tas=tas, ton=-.55*k+.25*max(-.4, min(.4, p.ton)), dikis=p.dikis*dikis, parla=.4) for p in L]
ekle(b('B03', -.8), s_b03, 1.9, kam=[(b('B03'), 1240, 520, 1.16), (b('B03', 2.6), 1180, 520, 1.1), (sz('B03', 'İçerideki'), 960, 550, 1.0), (s('B03', .6), 820, 560, 1.06)])
UC = [(400, 'İSTENEN'), (960, 'KAPIYI AÇAN'), (1520, 'BEDEL')]
def el_kapi(x, y, k): return kirp(T(_kanat(520, 900), tasi(x-430, y+420))+T(kol((240, 330), (150, 210), (10, 60), 'lapis', (120, 110, 78), elo=2.6, tut=.95, manset='altin'), tasi(x, y)), kemer(x, y+230, 420, 520, .5))
def s_uc(t):
    O = [Parca(kutu(-60, -60, 2040, 1240), 'fildis', 1, .1, 1.2, -.05, dikis=0)]; Tm = [sz('B04', 'Kim'), sz('B04', 'kapıyı'), sz('B04', 'bedeli')]
    for i, (x, s_) in enumerate(UC):
        O += [Parca(kemer(x, 690, 452, 560, .5), 'altin', 20+i, .1, .7, -.12, (.8, .4, .25), dikis=1.), Parca(kemer(x, 680, 424, 534, .5), 'karanlik', 30+i, .1, 1., -.15, dikis=.8)]; v = otur((t-Tm[i]+.25)/.6)
        if v <= 0: continue
        if i == 0: I_ = oyuk(uygula(tasi(x, 330)@olc(1.02), _S), kenar=.6)
        elif i == 1: I_ = el_kapi(x, 450, 1)
        else: I_ = sikke(x, 430, 150)
        I_ = kirp(I_, kemer(x, 680, 424, 534, .5)); O += [p.t(tasi(0, (1-v)*-90)).kop(kalk=(1-v)*1.2, a=min(1, v*3)*p.a) for p in I_]; O += [p.kop(a=min(1, v*3)) for p in harfler(s_, x, 800, 62 if i != 1 else 56, 'agac', 'Cinzel_900Black.ttf', y0=5100+i*20, ton=-.2)]
    return O
ekle(b('B04', -.7), s_uc, 1.7, kam=[(b('B04'), 960, 520, 1.0), (s('B04', 1), 960, 530, 1.05)])
def s_baslik(t):
    O = [Parca(kutu(-60, -60, 2040, 1240), 'fildis', 1, .1, 1.2, -.05, dikis=0)]+[Parca(serit([(260, y), (960, y+dy), (1660, y)], (2, 9, 2), 8), 'altin', 5+i, ton=-.2, dikis=.5) for i, (y, dy) in enumerate([(270, -26), (800, 26)])]
    for j, (s_, y, bo) in enumerate([('BU ADAMI', 500, 190), ('BİZE VER', 710, 190)]):
        H_ = harfler(s_, 960, y, bo, 'kizil', 'Cinzel_900Black.ttf', y0=5300+j*30); H_ = [p.kop(ad=f'k{j}{p.ad}') for p in H_]
        O += H_
    return O
ekle(b('B05', -.8), s_baslik, 1.8, kam=[(b('B05'), 960, 540, 1.0), (s('B05', 1.2), 960, 540, 1.07)])
