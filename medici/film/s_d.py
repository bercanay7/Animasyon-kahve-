"""D: Kubbenin altında. 1478, iki kardeş."""
from canli import *; from figur import _p; from esya import _kanat
from s_ab import golge, _ist, _S
from s_c import tasin2, _salon, _psalon, _ksalon, pencereler, tuy_kalem
DR = 26
def dilimler(cx, cy, r0, r1, n=8, a0=0., a1=math.pi, s=0, ton=0., tas1='tugla', tas2='siena'):
    """kubbenin içi: ortadan açılan dilimler"""
    O = []; a = np.linspace(a0, a1, n+1)
    for i in range(n):
        O += [Parca(halka(cx, cy, r0, r1, a[i], a[i+1], 12), tas1 if i % 2 else tas2, 2100+s+i, .1, .9, ton-.05*(i % 3), (a[i]+.4, .35, .12), dikis=.9)]
        for j, v in enumerate((.42, .70)): O += [Parca(halka(cx, cy, r0+(r1-r0)*v, r0+(r1-r0)*(v+.05), a[i]+.05, a[i+1]-.05, 8), 'altin' if j else 'lapis', 2130+s+i*2+j, ton=ton-.1, dikis=.6)]
    O += [Parca(serit([(cx+r0*math.cos(q), cy+r0*math.sin(q)), (cx+r1*math.cos(q), cy+r1*math.sin(q))], (9, DR, DR), 3), 'fildis', 2160+s+i, ton=ton-.12, dikis=.8) for i, q in enumerate(a)]
    return O+[Parca(daire(cx, cy, r0*1.06, n=40), 'fildis', 2180+s, ton=ton-.1, dikis=.9), Parca(daire(cx, cy, r0*.82, n=40), 'gok', 2181+s, ton=ton+.1, dikis=.7)]
# --- iki kardeş, bir sikke
_kub = dilimler(960, 1240, 250, 1500, 12, math.pi, 2*math.pi, 0, -.38)
def s_iki(t):
    O = list(_kub); k0 = b('D01', 7.6); u = ara(t, k0, k0+1.2); kp = ara(t, sz('D03', 'aynı')-99 if 0 else 1e9, 1e9+1)
    O += [Parca(daire(960, 560, 512, n=90), 'altin', 30, .1, .8, -.30, (.8, .45, .2), dikis=1.2), Parca(daire(960, 560, 470, n=90), 'altin', 31, .1, .9, -.55, (.8, .35, .3), dikis=.9)]
    D_ = daire(960, 560, 470, n=90); si = sz('D01', 'Şiir'); ko = sz('D01', 'burnu'); q = ara(t, si-.4, si+.3); r = ara(t, ko-.3, ko+.4)*(1-ara(t, k0-.3, k0+.4))
    L = yari('lorenzo', t, 740, 430, 1.75, egik=.10*r, agiz=.12*r, goz=1-.55*r, bak=-.4*q*(1-r)); K = gorun(yari('kardes', t+3, 1180, 430, 1.75, True, agiz=.22+.1*math.sin(t*3), kas=.4), u)
    O += kirp(K+L, D_)
    if q > 0 and r < 1: O += gorun(T(kagit(300, 210, 0, 9), tasi(420, 880)@don(-.10))+[p for i in range(3) for p in T(yazi_satiri(-120, -50+i*44, 230*min(1, max(0, (t-si)/.9-i*.6)), 9, 720+i), tasi(420, 880)@don(-.10))]+kolla(L, uzan((622, 668), (436+44*math.sin(t*6), 884+4*math.sin(t*13)), 'mercan', (118, 108, 70), 30, elo=1.9, tut=.95, manset='fildis', ton=.05))[len(L):]+T(tuy_kalem(1.), tasi(420+44*math.sin(t*6), 904+4*math.sin(t*13))@don(.35)), q*(1-r))
    if r > 0: O += gorun(T(gul(1.), tasi(530, 560+40*(1-r))@don(-.35+.05*math.sin(t*2))), r)
    if u > 0:
        h = sz('D01', 'gözbebeği')-.8; w = ara(t, h, h+.9); O += T(kalabalik(17, 1080, 1900, 1130+230*(1-w), 1.15, 41, ters=False, t=t*2.4), tasi(0, 0)) if w > 0 else []
    return O
def gul(k=1.): return T([Parca(serit([(0, 260), (-14, 140), (0, 20)], (5, 6, 5), 8), 'yesil', 1800, dikis=.6), _p([(-8, 150), (-60, 110), (-92, 128), (-58, 160)], 'yesil', 1801, .1, dikis=.6)]+[Parca(egri([(0, 0), (34*math.cos(a), 34*math.sin(a)), (58*math.cos(a+.5), 58*math.sin(a+.5)), (30*math.cos(a+1.1), 30*math.sin(a+1.1))], n=6), 'mercan', 1803+i, ton=.05-.1*(i % 2), dikis=.7) for i, a in enumerate(np.linspace(0, 6.28, 7)[:-1])]+[Parca(daire(0, 0, 17), 'kizil', 1812, dikis=.7)], olc(k))
ekle(b('D01', -1.3), s_iki, 2.0, 'dal', pen=lambda t: daire(838, 470, 120, 130), kam=[(b('D01'), 700, 500, 1.62), (b('D01', 3.), 700, 520, 1.5), (sz('D01', 'burnu'), 700, 560, 1.42), (sz('D01', 'Bir')-.1, 900, 560, 1.1), (sz('D01', 'Halkın'), 1100, 580, 1.12), (s('D01', .4), 960, 560, 1.0)])
isim(sz('D01', 'Lorenzo')-.1, sz('D01', 'burnu')+.4, 'LORENZO')
# --- papanın hesabı kopar
PZ = (960, 330)
def iplik(P0, P1, u, sark, kal=13, s=0, t=0., ton=.18): P0, P1 = A(*P0), A(*P1); C = egri([P0, (P0+P1)/2+A(0, sark), P1], False, 14); return [Parca(serit(C[:max(3, int(len(C)*u))], kal, 0), 'altin', 1560+s, ton=ton, dikis=.8)] if u > .02 else []
def s_hesap(t):
    O = list(_psalon)+pencereler((960,), 420, 260, 420); kv = sz('D02', 'kavga'); kp = sz('D02', 'kapatıp')-.1; gi = sz('D02', 'rakip')+.1
    of = ara(t, kv-.3, kv+.3); O += tasin(sandalye(1.15, 3), 960, 880)+tasin(oturan('papa', t, (((-60, 200), (-120, 160-20*of), .4+.5*of), ((-90, 230), (-190, 215-60*of), .3)), kas=-1.*of, agiz=.55*of*abs(math.sin(t*9))*(1-ara(t, kv+1.2, kv+1.5)), bak=.0), 960, 880-612*.86, .86, ters=t > gi-.2)
    kop = ara(t, kp, kp+.5); L0 = A(860, 640); O += T(uctac(1.0), tasi(960, 178)) if t < sz('D02', 'Lorenzo') and 0 else []
    if kop < 1: O += iplik(A(826, 506)*(1-kop)+A(430, 840)*kop, (400, 800), 1, 60+220*kop+6*math.sin(t*20)*of, 13, 0)
    g = ara(t, gi, gi+1.1); O += iplik((1094, 506), (1560, 800), g, 60, 13, 1) if g > 0 else []
    O += masa(330, 830, 620, 300, 'malakit', 11)+masa(1620, 830, 620, 300, 'porfir', 13)
    for i in range(5): O += yigin(210+i*66, 808, 4+(i*3) % 5, 26, s=i*30)
    for i in range(5): O += [p for p in dus(yigin(1490+i*66, 808, 2+int(7*g)+(i*3) % 3, 26, s=300+i*30), 1)]
    O += tasin(tam('lorenzo', t, kollar=[((-90, 220), (-170, 190-60*of), .2), ((-90, 230), (-180, 240), .3)], bk=yuz_k(t, 'lorenzo', kas=.6*of, agiz=.5*of*abs(math.cos(t*8))*(1-ara(t, kv+1.2, kv+1.5)))), 170, 1080-738*.98, .98, True)
    r = tam('banker', t, kollar=[((-90, 220), (-190, 240), .2+.6*g), ((-90, 230), (-180, 250), .3)], bk=yuz_k(t, 'banker', agiz=.22*g, bak=-.3)); O += tasin(r, 1790, 1080-738*.98, .98)
    for k in range(5): v = (t-gi-1.0-k*.22)/.8; O += sikke(*(egri([(1094, 506), (1310, 720), (1560, 800)], False, 20)[int(39*min(1, max(0, v)))]-A(0, 14)), 22, s=k*3) if 0 < v < 1 else []
    return O
ekle(b('D02', -.75), s_hesap, 1.6, kam=[(b('D02'), 760, 600, 1.12), (sz('D02', 'Lorenzo'), 620, 580, 1.25), (sz('D02', 'Papa', 2), 900, 580, 1.08), (s('D02', .4), 1180, 600, 1.12)])
# --- üç el, bir sikke
def cift_sikke(k=1., ayrik=0.):
    L = [Parca(daire(0, 0, 210, n=70), 'altin', 1830, .1, .8, -.05, (.8, .45, .25), dikis=1.2), Parca(daire(0, 0, 184, n=70), 'altin', 1831, .1, .9, -.32, (.8, .35, .3), dikis=.8)]
    ic = daire(0, 0, 184, n=70); L += kirp(doktur(T(bas_('lorenzo'), tasi(-78, 14)@olc(1.5))+T(bas_('kardes'), tasi(78, 14)@olc(-1.5, 1.5)), 'altin', .12), ic); return T(L, olc(k))
_mas = [Parca(kutu(-60, -60, 2040, 1240), 'agac', 1, .1, 1.4, -.42, (1.57, .4, .12), dikis=1.)]+[Parca(kutu(-60, 210+i*300, 2040, 7), 'kara', 2+i, dikis=0, a=.5) for i in range(3)]
def uc_kol(u, tut=.2, ters=1): return [T(kol((-900, 60), (-440, 30), (-60, 6), 'siena', (190, 176, 118), uz=900, elo=3.3, tut=tut, manset='kara', ton=-.12), tasi(560-300*(1-u), 700)@don(-.22)), T(kol((-900, 60), (-440, 30), (-60, 6), 'malakit', (190, 176, 118), uz=900, elo=3.3, tut=tut, manset='altin', ton=-.12, ten='ten2'), tasi(1360+300*(1-u), 700)@olc(-1, 1)@don(-.22)), T(kol((-900, 60), (-440, 30), (-60, 6), 'kizil', (190, 176, 118), uz=900, elo=3.3, tut=tut, manset='fildis', ton=-.05), tasi(960, 330-300*(1-u))@don(1.571))]
def s_uckol(t):
    a = b('D03'); ku = [sz('D03', 'rakip'), sz('D03', 'yeğeni'), sz('D03', 'başpiskopos')]; O = list(_mas); an = sz('D03', 'aynı'); y = ara(t, an, an+.35); c = T(cift_sikke(1.12), tasi(960, 620))
    if y > 0:   # ortadan ikiye ayrılır
        for i, q in enumerate((-1, 1)): M = tasi(q*34*y, 0)@don(q*.06*y, 960, 620); Kes = uygula(M, A((960, 300), (960+26, 420), (960-22, 540), (960+20, 660), (960-14, 780), (960, 940), (960+q*400, 940), (960+q*400, 300))); O += kirp(T(c, M), Kes)
    else: O += c
    for i, q in enumerate(uc_kol(1, .25+.6*ara(t, sz('D03', 'Karar'), sz('D03', 'Karar')+.5))):
        u = ara(t, ku[i]-.5, ku[i]+.5); d = [(-900, 200), (900, 200), (0, -900)][i]; O += T(q, tasi(d[0]*(1-u), d[1]*(1-u))) if u > 0 else []
    return O
ekle(b('D03', -.75), s_uckol, 1.6, kam=[(b('D03'), 960, 560, 1.0), (sz('D03', 'Karar'), 960, 570, 1.06), (sz('D03', 'İki'), 960, 600, 1.3), (s('D03', .4), 960, 600, 1.42)])
# --- perde arkası
def perde(x0, x1, y0, y1, n, tas='porfir', s=0, t=0., ton=-.1): X = np.linspace(x0, x1, n+1); return [Parca(egri([(X[i], y0), (X[i]+4*math.sin(t+i), (y0+y1)/2), (X[i]+7*math.sin(t*.8+i), y1), ((X[i]+X[i+1])/2, y1+10), (X[i+1]+7*math.sin(t*.8+i+1), y1), (X[i+1]+4*math.sin(t+i+1), (y0+y1)/2), (X[i+1], y0)], n=5, sert=(0, 2, 4, 6)), tas, 1850+s+i, 1.4, .8, ton-.10*(i % 2), (.1, .4, .2), dikis=.8) for i in range(n)]
def s_perde(t):
    O = list(_psalon); a = b('D04'); O += [Parca(kutu(880, 60, 900, 800), 'altin', 40, ton=-.30, dikis=1., yon=(1.57, .4, .2))]; el_ = sz('D04', 'Kimsenin'); h = ara(t, el_-.3, el_+.4)*(1-ara(t, sz('D04', 'dedi')+.2, sz('D04', 'Yalnız')+.3)); w = .5+.5*math.sin(t*5.5)
    q = oturan('papa', t, (((-70, 200-60*h), (-130, 240-170*h+10*w*h), .5-.5*h), ((-90, 240), (-180, 250), .3)), agiz=.5*(konusur(t, 'D04') if t > el_ else 0))
    O += T([Parca(p.P, 'kara', 41, ton=-.4, dikis=0, a=.82, parla=0) for p in [Parca(siluet(q+sandalye(1., 1) and q)), ]], tasi(1380, 900-612*.98)@olc(.98))+T([Parca(siluet(sandalye(1.1, 1)), 'kara', 41, ton=-.4, dikis=0, a=.82, parla=0)], tasi(1380, 900)) if 0 else T(golge(sandalye(1.1, 1)+T(q, tasi(0, -612*.98)@olc(.98)), .9, 'kara'), tasi(1380, 900))
    O += [p.kop(a=.40) for p in perde(870, 1790, 40, 880, 12, 'porfir', 0, t)]+[Parca(kutu(850, 20, 960, 34), 'altin', 60, ton=-.1, dikis=.9)]+perde(850, 960, 40, 890, 2, 'porfir', 30, t, .0)+perde(1700, 1810, 40, 890, 2, 'porfir', 40, t, .0)
    c = sz('D04', 'Yalnız'); u = ss((t-c)/2.4); ac = ara(t, c-.4, c+.3); O += kapi(330, 900, 330, 590, ac*.8, ac*.8, .0, kton=-.25)
    x = 760-430*u; k = .80; q = tam('banker', t, 1. if 0 < u < 1 else 0., 'karanlik', -.05, kollar=[((60, 220), (120, 300), .95), ((-60, 230), (-90, 320), .5)], bk=yuz_k(t, 'banker')); H = hanc(122, 304, -.6, 1., 4); O += gorun(kirp(T(golge(q, .55)+H, tasi(x, 1000-60*u-738*k)@olc(k)), kutu(-60, -60, 2040, 1300)), 1-ara(u, .84, 1)) if t > a else []
    return O
ekle(b('D04', -.7), s_perde, 1.5, kam=[(b('D04'), 1180, 560, 1.2), (sz('D04', 'dedi'), 1120, 560, 1.22), (sz('D04', 'Yalnız')+.3, 760, 600, 1.05), (s('D04', .5), 520, 640, 1.35)])
# --- asker bırakır, iki siyah kol alır
def s_kilic(t):
    vz = sz('D05', 'asker'); gi = sz('D05', 'yapamam')+.1; ye = sz('D05', 'Yerine'); O = list(_ksalon)+pencereler((520, 1400), 430, 200, 380)+masa(900, 760, 980, 300, 'agac', 21, -.18); bir = ara(t, vz-.1, vz+.8); kal = ara(t, ye+.7, ye+1.7); k = .98
    x = 1340-1700*ss((t-gi)/3.0); yur = 1. if t > gi and x > -300 else 0.; H0 = A(-150, 226)*(1-bir)+A(-196, 388)*bir; G0 = A(1340, 1050-738*k)+H0*k; P = G0 if t < gi else A(1340, 1050-738*k)+A(-196, 388)*k; ge = 1-ara(t, vz+.9, vz+1.6)
    P = P+A(0, -230*kal); a_ = (math.pi+.66)*(1-bir)+1.571*bir; w2 = kili(P[0], P[1], a_+.03*math.sin(t*2)*kal, .95, 3)
    if x > -300:
        q = tam('asker', t, yur, kollar=[(tuple(A(-70, 225)*(1-bir*ge)+A(-90, 262)*bir*ge) if bir < 1 or ge > 0 else (-70, 225), tuple(A(-150, 226)*(1-bir)+A(-196, 380)*bir*ge+A(-90, 330)*bir*(1-ge)), .95*ge+.3*(1-ge)), ((-80, 240), (-100, 330), .4)] if not yur else None, bk=yuz_k(t, 'asker', agiz=konusur(t, 'D05') if sz('D05', 'Böyle')-.1 < t < gi else 0, bak=-.7*bir*(1-ara(t, gi, gi+.3)), kas=.5*bir))
        M = tasin(q, x, 1050-738*k, k); O += (M+w2 if t < gi else w2+M)
    else: O += w2
    for i, (X, q, R_) in enumerate(((P[0]-6, 1, .95), (P[0]-440, -1, .55))):
        v = ara(t, ye+.1+i*.25, ye+.9+i*.2); O += T(kol((q*760, 330), (q*420, 210), (q*40, 40), 'kara', (120, 110, 76), uz=1500, elo=2.3, tut=R_, manset='gri', ton=.16), tasi(X+q*700*(1-v), P[1]+6+260*(1-v))) if v > 0 else []
    return O
ekle(b('D05', -.75), s_kilic, 1.6, kam=[(b('D05'), 1200, 500, 1.35), (sz('D05', 'kiliseye'), 1160, 520, 1.25), (sz('D05', 'vazgeçti'), 1080, 620, 1.2), (sz('D05', 'dediği'), 960, 580, 1.05), (s('D05', .5), 960, 560, 1.25)])
# --- kubbenin altı
def _katedral():
    O = [Parca(kutu(-60, -60, 2040, 1000), 'paesina', 1, .1, 1.3, -.42, dikis=.9)]+dilimler(960, -150, 110, 560, 9, .12, math.pi-.12, 40, -.10)
    for i, x in enumerate((250, 960, 1670)): O += [Parca(kemer(x, 830, 500 if i != 1 else 560, 500 if i != 1 else 520, .55), 'fildis', 2200+i, ton=-.28, dikis=1.), Parca(kemer(x, 830, 420 if i != 1 else 480, 455 if i != 1 else 478, .55), 'karanlik', 2210+i, ton=-.05, yon=(1.57, .3, .1), dikis=.9)]+[p for j in range(3) for p in [Parca(kemer(x-120+j*120, 700-(j == 1)*0, 64, 230+(j == 1)*50, .7), 'gok' if j != 1 else 'lapis', 2220+i*4+j, ton=.0, dikis=.8), Parca(kemer(x-120+j*120, 700, 30, 180, .7), 'altin' if (i+j) % 2 else 'mercan', 2240+i*4+j, ton=-.05, dikis=.6)]]
    for i, x in enumerate((-20, 605, 1315, 1940)): O += [Parca(kutu(x-46, 330, 92, 560), 'fildis', 2260+i, 1.5, 1., -.12, (0, .5, .25), dikis=1.)]+[Parca(kutu(x-46, 400+j*110, 92, 24), 'yesil', 2270+i*6+j, ton=-.1, dikis=.6) for j in range(5)]+[Parca(kutu(x-62, 306, 124, 34), 'fildis', 2300+i, ton=.05, dikis=.9), Parca(kutu(x-60, 866, 120, 34), 'fildis', 2310+i, ton=-.1, dikis=.9)]
    return O+doseme(880, 1140, 960, 620, 'fildis', 'mercan', 3, 18, 340, 61, -.30)
_kat = _katedral(); LX, KX_ = 640, 1210
def ks_(kim, x, y, k, ters=False): return oyuk(uygula(tasi(x, y)@olc(-k if ters else k, k), siluet(tam(kim))), kenar=.6)
def cemaat(t, on=True): return kalabalik(24, -40, 1960, 960, 1.05, 71, ('kizil', 'yesil', 'siena', 'gri', 'malakit', 'porfir'), t=t)+(kalabalik(20, -60, 1980, 1050, 1.35, 72, ('mercan', 'lapis', 'siena', 'yesil', 'gri', 'fildis'), t=t+2, bosluk=(5, 6, 7, 11, 12, 13)) if on else [])
def s_kubbe(t):
    O = list(_kat)+cemaat(t); kr = sz('D06', 'Kardeşi')-.2; w = ara(t, kr, kr+.7); k = .86; O += tasin(tam('lorenzo', t, bk=yuz_k(t, 'lorenzo', bak=-.2+1.*w)), LX, 1110-738*k, k, True)
    if w > 0: O += gorun(ks_('kardes', KX_, 1110-738*k, k), w)
    return O
ekle(b('D06', -.8), s_kubbe, 1.7, kam=[(b('D06'), 960, 330, 1.35), (b('D06', 1.4), 960, 380, 1.3), (sz('D06', 'altı', 1), 960, 560, 1.0), (sz('D06', 'orada'), 760, 700, 1.4), (sz('D06', 'evde'), 1130, 720, 1.42), (s('D06', .5), 1190, 740, 1.6)])
kunye(b('D06', -.1), b('D06', 3.4), '26 Nisan 1478, Pazar')
# --- üç adam yürür
def _uzun_sokak():
    r = R(8); O = ufuk([('gok', .0), ('kalsedon', -.05), ('siena', .0), ('yesil', -.2)], -20, 960, 91, x0=-400, x1=4400); x = -300; i = 0
    while x < 4300: w = 230+r.random()*130; O += T(ev(0, 0, w/2.6, (330+r.random()*230)/2.6, 2400+i*20, ['siena', 'paesina', 'tugla', 'fildis'][i % 4], ton=-.16), tasi(x, 900)@olc(2.6)); x += w*1.13+20; i += 1
    return O+[Parca(kutu(-400, 890, 4900, 330), 'gri', 2990, .1, 1.3, -.25, (1.57, .4, .1), dikis=1.)]+[Parca(serit([(-300+j*210, 892), (-420+j*210, 1160)], 4, 2), 'kara', 2991+j, dikis=0, a=.5) for j in range(24)]
_us = _uzun_sokak(); YB = b('D07', -.9)
def s_uc_adam(t):
    kay = 1700-(t-YB)*175; O = [p for p in T(_us, tasi(-kay, 0)) if p.P[:, 0].max() > -80 and p.P[:, 0].min() < 2000]; k = .92; gu = .35+.35*abs(math.sin(t*7.5)) if sz('D07', 'şakalaştılar')-.2 < t < sz('D07', 'Kollarını')+1 else .12
    kl = ara(t, sz('D07', 'Kollarını')-.4, sz('D07', 'dolayıp')+.3); y = 1080-738*k
    O += tasin(tam('gardiyan', t+.3, 1., 'yesil', -.15, kollar=[((60+30*kl, 220-20*kl), (120+100*kl, 260-10*kl), .3), ((-70, 230), (-120, 300), .3)], bk=yuz_k(t, 'gardiyan', agiz=gu*.7, bak=.4)), 690+100*kl, y, k)
    O += tasin(tam('kardes', t, 1., bk=yuz_k(t, 'kardes', agiz=gu, kas=.7, goz=.8), egik=-.10*(gu > .2)), 940, y+4, k)
    return O+tasin(tam('katil', t+.6, 1., kollar=[((-90-4*kl, 220+26*kl), (-150-62*kl, 250+52*kl), .3+.3*kl), ((-70, 230), (-120, 300), .3)], bk=yuz_k(t, 'katil', agiz=gu*.55, bak=-.2, kas=.1)), 1210-118*kl, y, k)
ekle(YB, s_uc_adam, 1.7, kam=[(b('D07'), 960, 560, 1.0), (sz('D07', 'güldürdüler'), 950, 520, 1.25), (sz('D07', 'dolayıp'), 1000, 560, 1.4), (sz('D07', 'sarıldılar')+.7, 1030, 580, 1.9)])
def s_yokla(t):
    """yakın: kumaşın üstünde gezen parmaklar"""
    a = sz('D07', 'Üstünde'); O = [Parca(kutu(-60, -60, 2040, 1240), 'gece', 1, .1, 1.2, -.3, dikis=0)]; y0 = 5*math.sin(t*2)
    O += [_p([(160, -80), (90, 260), (60, 640), (80, 1180), (2060, 1180), (2090, 620), (2060, 240), (2000, -80)], 'lapis', 10, .10, (.2, .35, .15), n=9, sert=(0, 3, 4, 7), dikis=1.2)]+[Parca(serit([(560+i*210, -80), (520+i*220+y0, 520), (560+i*215, 1180)], (3, 13, 5), 9), 'lapis', 11+i, ton=-.42, dikis=0, a=.65) for i in range(7)]
    O += [_p([(660, -80), (610, 300), (640, 700), (700, 1180), (520, 1180), (440, 700), (430, 300), (500, -80)], 'fildis', 20, -.02, (.1, .4, .1), n=8, sert=(0, 3, 4, 7), dikis=.9)]+[Parca(daire(545-abs(i-3)*4, 60+i*150, 17), 'altin', 22+i, dikis=.7) for i in range(7)]
    O += [Parca(serit([(50, 770), (900, 806), (2100, 730)], 58, 12), 'agac', 30, .1, .7, -.15, (1.4, .5, .2), dikis=1.), Parca(kutu(560, 748, 120, 88), 'altin', 31, dikis=.9), Parca(kutu(588, 772, 64, 40), 'agac', 32, ton=-.3, dikis=.6)]
    g = (t-a+.6); yk = sz('D07', 'Yoktu'); dur = 1-ara(t, yk-.5, yk-.2); X = 1130+130*math.sin(g*1.7)*dur-40; Y = 470+70*math.sin(g*2.6+.6)*dur+(8*math.exp(-((t-yk-.05)/.07)**2)); tu = .28+.22*math.sin(g*5)*dur
    return O+T(kol((900, -330), (520, -170), (70, -14), 'porfir', (230, 210, 140), uz=1200, elo=4.6, tut=tu, manset='kara', ton=-.18, ten='ten2'), tasi(X, Y))
ekle(sz('D07', 'Üstünde')-.75, s_yokla, 1.2, kam=[(sz('D07', 'Üstünde'), 1000, 520, 1.0), (sz('D07', 'Yoktu')-.4, 1000, 500, 1.18), (s('D07', .6), 1000, 500, 1.24)])
# --- ilk hançer
def s_ilk(t):
    v0 = sz('D08', 'indi'); O = list(_kat); k = .86; an = sz('D08', 'hançer'); O += [Parca(serit([(960, -120), (960, 436)], 9, 3), 'agac', 929, ton=-.1, dikis=.7)]; O += T(can_(.62, .5*math.sin((t-b('D08'))*7)*math.exp(-max(0, t-b('D08'))*.45)), tasi(960, 430)); C = cemaat(t); q = 0 if t < v0 else math.exp(-(t-v0)*2.6); y = 1110-738*k
    bos = t > v0+.02; C += tasin(tam('lorenzo', t, bk=yuz_k(t, 'lorenzo', bak=-.2 if not bos else 1., kas=.8*bos)), LX, y, k, True)
    kt = tam('katil', t, kollar=[((-60, 170-60*ara(t, an-.2, an+.5)+60*ara(t, v0-.15, v0)), (-110, 220-140*ara(t, an-.2, an+.5)+130*ara(t, v0-.15, v0)), .95), ((-70, 230), (-130, 300), .4)], bk=yuz_k(t, 'katil', kas=-.8)); h = ara(t, an-.2, an+.5)-ara(t, v0-.15, v0)
    G = golge(kt, .75, 'karanlik')+hanc(-112, 214-140*h, .75+.35*h, 1., 2); C += tasin(G, KX_+230-50*ara(t, v0-.2, v0), y, k)
    if not bos: C += tasin(tam('kardes', t, bk=yuz_k(t, 'kardes', bak=-.1)), KX_, y, k)
    else: C += ks_('kardes', KX_, y, k)
    if q > .01: r = R(int(3)); C = [p.t(tasi(*(46*q*(r.random(2)-.5)*2))@don(.10*q*(r.random()-.5), *p.P.mean(0))).kop(kalk=p.kalk+q*.8) if p.ad != 'bosluk' else p for p in C]; O = [p.t(tasi(*(16*q*(r.random(2)-.5)*2))) for p in O]
    return O+C
ekle(b('D08', -.7), s_ilk, 1.3, kam=[(b('D08'), 960, 470, 1.15), (sz('D08', 'hançer'), 1150, 640, 1.25), (sz('D08', 'indi')-.1, 1200, 700, 1.55), (sz('D08', 'Vuran'), 1190, 720, 1.75)])
def s_vuran(t):
    a = sz('D08', 'Vuran'); g = ara(t, sz('D08', 'evden')-.6, sz('D08', 'evden')+.8)*(1-.80*ara(t, sz('D08', 'unutma')+.2, s('D08', .9))); O = [Parca(kutu(-60, -60, 2040, 1240), 'kara', 1, ton=-.4, dikis=0, parla=0)]
    q = yari('katil', t, 1030, 440, 3.1, kas=-.5, bak=-.1+1.1*ara(t, sz('D08', 'Yaptığını')-.1, sz('D08', 'Yaptığını')+.4), agiz=0); ko = ara(1-g, .30, .85); return O+[p.kop(ton=p.ton-.42*(1-g)-.10*(p.P[:, 0].mean() > 1080), parla=p.parla*g) for p in q]+([p.kop(a=p.a*ko, ad=f"{q[0].ad.split(':')[0]}:g{i}") for i, p in enumerate(golge(q))] if ko > 0 else [])
ekle(sz('D08', 'Vuran')-.55, s_vuran, 1.2, 'dal', pen=daire(KX_-4, 1110-738*.86+250, 44, 110), kam=[(sz('D08', 'Vuran'), 960, 540, 1.0), (s('D08', .8), 930, 500, 1.16)])
# --- kaçış
def _yan():
    O = [Parca(kutu(-60, -60, 3700, 1000), 'paesina', 1, .1, 1.3, -.45, dikis=.9)]
    for i in range(6): x = 900+i*520; O += [Parca(kemer(x, 830, 420, 640, .55), 'fildis', 2400+i, ton=-.30, dikis=1.), Parca(kemer(x, 830, 350, 590, .55), 'karanlik', 2410+i, ton=-.05, dikis=.9), Parca(kemer(x, 640, 90, 300, .7), 'lapis' if i % 2 else 'gok', 2420+i, ton=-.05, dikis=.8), Parca(kemer(x, 640, 40, 230, .7), 'altin' if i % 2 else 'mercan', 2430+i, ton=-.05, dikis=.6), Parca(kutu(x+260-40, 300, 80, 590), 'fildis', 2440+i, 1.5, 1., -.12, (0, .5, .25), dikis=1.)]+[Parca(kutu(x+220, 380+j*120, 80, 24), 'yesil', 2450+i*6+j, ton=-.1, dikis=.6) for j in range(4)]
    return O+doseme(880, 1140, 1800, 500, 'fildis', 'mercan', 3, 60, 360, 62, -.30, sag=3760)
_yn = _yan(); GX = 420
def s_kac(t):
    a = b('D09'); kc = sz('D09', 'çekti'); od = sz('D09', 'odaya')+.3; ka = sz('D09', 'Kapıyı'); kp = ss((t-ka+.1)/.75); O = list(_yn); vur = 3.*math.exp(-((t-ka-.68)/.06)**2)
    O += T(kapi(GX, 900, 400, 660, 1-kp, 1-kp, .6 if kp < 1 else 0., s=5200, kton=-.05), tasi(vur, 0)); u = ss((t-kc-.1)/(od-kc)); x = 2900-(2900-GX-30)*u; kos = 0 < u < 1; k = .92-.10*ara(u, .9, 1); y = 1070-60*ara(u, .85, 1)-738*k
    # sunak: örtülü masa, iki mum
    O += masa(1700, 800, 460, 110, 'fildis', 31, -.05)+mum(1560, 778, 110, t, 1)+mum(1840, 778, 110, t, 2)
    f = t*9; dk = ara(t, a+.6, a+2.0); eld = (-170, 235) if t > kc-.2 else (-30, 128)
    q = tam('lorenzo', t*2.1, 2.3 if kos else 0., egik=.05*kos, kollar=[((-90, 210), eld, .95), ((60, 220), (110, 300), .5)] if kos or t > kc-.3 else [((-60, 190), (-14, 108), .6), ((-80, 240), (-130, 310), .5)], bk=yuz_k(t, 'lorenzo', kas=-.6, agiz=.3, bak=.0))
    PL = []                                                                                          # pelerin: omuzdan çıkan beş dilim, uçları açık, arkaya savrulur
    for j in range(5): e = kos*(.55+.45*ara(t, kc, kc+.5)); yl = 40*e*math.sin(f*.9+j*.8); PL += [(egri([(10+8*j, 92+3*j), (56+30*j*(.5+.5*e), 210+20*j), (74+44*j+(90+34*j)*e, 400-26*j*e+yl*.5), (70+46*j+(230+58*j)*e, 640-70*j*e+yl)], False, 7))]
    et = [PL[0][-1]]                                                                                    # etek ucu: beş kıvrımın arası dalgalı tek kumaş
    for j in range(4): m = (PL[j][-1]+PL[j+1][-1])/2; dg = m-A(26, 98); et += [m+dg/np.hypot(*dg)*(20 if j % 2 else -26), PL[j+1][-1]]
    PL = [Parca(np.vstack([PL[0]-A(16, 0), egri(et, False, 6), (PL[4]+A(12, -14))[::-1]]), 'kizil', 60, ton=-.08, yon=(.4, .4, .12), dikis=1.)]+[Parca(serit(PL[j][5:], (1, 6, 11), 4), 'kizil', 62+j, ton=-.5, dikis=0, a=.55) for j in (1, 2, 3)]
    if u < 1 or kp < .5:
        w = 1-ara(u, .985, 1)*ara(t, ka, ka+.3); L = PL+q
        if t > kc-.15: L += kili(-172, 236, 1.25, .62, 7)
        O += gorun(T(tasin(L, x, y, k), don(-.10*kos, x, y+738*k)), w)
    for i, (dx, t_) in enumerate(((330, 0.), (560, .5))):
        X = (2900+dx) if u <= 0 else 2900+dx-min(1150-i*150, 520*max(0, t-kc-.35-i*.2)); vv = ara(t, sz('D09', 'boynundan')-.3+i*.3, sz('D09', 'boynundan')+i*.3)*(1-ara(t, sz('D09', 'boynundan')+.35+i*.3, sz('D09', 'yaralayabildi')+.4+i*.2)); hrk = u > 0 and X > 2900+dx-1100
        r_ = tam('rahip', t*1.7+t_, 2. if hrk else 0., kollar=[((-80, 200-60*vv), (-150-20*vv, 230-110*vv), .95), ((-70, 230), (-130, 290), .5)], bk=yuz_k(t+i, 'rahip', kas=-.8)); O += tasin(r_+hanc(-154-20*vv, 230-110*vv, .5+.9*vv, .9, 5+i), X-150*vv, 1080-738*.90, .90)
    return O
def _kacam(t):
    kc = sz('D09', 'çekti'); od = sz('D09', 'odaya')+.3; u = ss((t-kc-.1)/(od-kc)); x = 2900-(2900-GX-30)*u; return (max(960/1.1-20, x-60-190*u*(1-u)*4+ara(u, .8, 1)*80), 610, 1.12+.10*ara(u, .85, 1))
ekle(b('D09', -.9), s_kac, 1.6, sinir=(-38, -38, 3600, 1118), kam=_kacam)
# --- karanlık oda
_ko = duvar(-60, -60, 1980, 860, 'porfir', 250, 118, 71, -.66)+doseme(860, 1140, 420, 700, 'gri', 'karanlik', 3, 16, 330, 72, -.62)
def s_yara(t):
    O = [p.kop(ton=p.ton-.12) for p in _ko]+kapi(330, 860, 400, 640, 0, 0, 1., kton=-.62, s=5300)+kapi_isigi(330, 860, 400, .10, 330, 1.)+[isik_(A((130, 866), (530, 866), (1500, 1140), (300, 1140)), .13, 'altin', .3)]
    em = sz('D10', 'yarayı')-.5; w = ara(t, em, em+.8)*(1-ara(t, sz('D10', 'Aynı')-.3, sz('D10', 'Aynı')+.6)); so = sz('D10', 'Kardeşim'); d = lambda L, z: [p.kop(ton=p.ton-z) for p in L]
    O += d(yari('gardiyan', t+2, 690, 470, 1.5, bak=-1., kas=.6, renk='yesil', goz=.8), .30)+d(yari('usta', t, 1790, 420, 1.7, True, bak=-1., kas=.6, renk='lapis', goz=.8), .30)
    O += d(yari('lorenzo', t, 1130, 400, 2.25, agiz=max(konusur(t, 'D10') if t > so-.1 else 0, .16*abs(math.sin(t*3.4)) if t > sz('D10', 'Lorenzo') else 0), kas=1., bak=-.2, egik=.04), .22)
    O += [Parca(serit([(1106, 520), (1122, 536), (1146, 545)], (1, 9, 1), 5), 'mercan', 90, ton=.10, dikis=.5)]
    O += d(yari('halk', t, 1500-226*w, 620-74*w, 2.15, egik=.06*w, goz=1-.8*w, kas=.4, renk='siena', ton=-.15), .30); return O
ekle(b('D10', -.8), s_yara, 1.6, 'dal', pen=kutu(GX-12, 420, 24, 440), kam=[(b('D10'), 1230, 540, 1.12), (sz('D10', 'emdi'), 1250, 520, 1.3), (sz('D10', 'Lorenzo'), 1080, 470, 1.35), (so_ := sz('D10', 'Kardeşim')-.3, 960, 480, 1.35), (s('D10', .6), 700, 600, 1.2)])
# --- org balkonu, sonra yukarıdan
def _orgk():
    O = [Parca(kutu(-60, -60, 2040, 1240), 'paesina', 1, .1, 1.3, -.42, dikis=.9)]+dilimler(960, -330, 120, 640, 9, .3, math.pi-.3, 70, -.2)+[Parca(kutu(420, 150, 1080, 560), 'agac', 20, .1, 1., -.35, dikis=1.)]
    for i in range(15): h = 300+190*abs(math.sin(i*.45+.35)); O += [Parca(np.vstack([kutu(452+i*70, 690-h, 52, h-46)[:3], [(478+i*70, 690), (452+i*70, 644)]]), 'gri' if i % 2 else 'altin', 30+i, 1.5, .8, .02, (0, .55, .3), dikis=.8), Parca(daire(478+i*70, 640, 11, 7), 'kara', 50+i, dikis=.4)]
    return O
_or = _orgk()
def korkuluk(x0, x1, y, h=150, n=16, tas='agac', s=0): return [Parca(kutu(x0-20, y-h, x1-x0+40, 26), tas, 1900+s, ton=.0, dikis=.9), Parca(kutu(x0-40, y-10, x1-x0+80, 60), tas, 1901+s, ton=-.2, dikis=1.)]+[Parca(egri([(x-10, y-h+24), (x-18, y-h*.55), (x-7, y-14), (x+7, y-14), (x+18, y-h*.55), (x+10, y-h+24)], n=5), tas, 1903+s+i, ton=-.05, dikis=.7) for i, x in enumerate(np.linspace(x0+20, x1-20, n))]
def s_org(t):
    a = b('D11'); u = ss((t-a+.4)/1.5); q = ara(t, sz('D11', 'aşağı')-.3, sz('D11', 'aşağı')+.3); g = ara(t, sz('D11', 'gördü')-.1, sz('D11', 'gördü')+.2)
    O = list(_or); O += T(yari('halk', t, 0, 0, 1.25, egik=.52*q, agiz=.45*g, kas=1.*g, bak=-1.2*q, renk='siena', ton=-.1, kollar=[kol((-62, 134), (-120, 212), (-176, 214), 'siena', (62, 54, 36), 400, -.04, tut=.7)]), tasi(1250-240*u, 560+230*(1-u)+20*q)); return O+korkuluk(330, 1590, 860)+[Parca(kutu(-60, 910, 2040, 260), 'fildis', 1990, .1, 1., -.35, dikis=1.)]
ekle(b('D11', -.8), s_org, 1.4, kam=[(b('D11'), 960, 560, 1.05), (sz('D11', 'baktı'), 980, 600, 1.35), (sz('D11', 'gördü')+.4, 990, 640, 1.6)])
def ustten(renk, s=0, a=0., k=1., sac_=None, ton=0., adim=0.):
    """tepeden insan: omuz ovali, baş, iki ayak ucu; a yön"""
    r = R(s+90); sc = sac_ or ['agac', 'kara', 'boz', 'siena'][int(r.random()*4)]; f = 16*math.sin(adim); L = [Parca(daire(-30+f, -17, 15, 9, 14), 'agac', 3, ton=-.3, dikis=.5), Parca(daire(-30-f, 17, 15, 9, 14), 'agac', 3, ton=-.3, dikis=.5), Parca(egri([(-26, -30), (-20, -64), (8, -72), (30, -44), (36, 0), (30, 44), (8, 72), (-20, 64), (-26, 30), (-32, 0)], n=6), renk, 5, .2, .6, ton, (.7, .5, .2), dikis=.9), Parca(serit([(-18, -34), (10, 0), (-18, 34)], (1, 5, 1), 6), renk, 6, ton=ton-.35, dikis=0), Parca(daire(-7, 0, 29, 26, 26), sc, 8, ton=.02, yon=(.8, .5, .3), dikis=.8)]
    return T(L, don(a)@olc(k))
def _zem():
    O = []; r = R(12)
    for i in range(-1, 14):
        for j in range(-1, 9):
            x, y = i*160, j*160; t1 = [('fildis', -.12), ('mercan', -.30), ('yesil', -.20), ('siena', -.18)][(i*3+j*5) % 4]; O.append(Parca(kutu(x, y, 160, 160), t1[0], 1, r.random()*3, 1., t1[1]+.06*r.random(), dikis=.9))
            if (i+j) % 2: O.append(Parca(A((x+80, y+18), (x+142, y+80), (x+80, y+142), (x+18, y+80)), ['fildis', 'gri', 'altin'][(i+2*j) % 3], 2, ton=-.2, dikis=.8))
    return O
_zm = _zem(); _YM = tasi(1130, 760)@don(1.35)@olc(.64)@tasi(0, -330)
def _yatan():
    """tepeden, sırtüstü yatan genç: bir kolu başının yanında, öteki kalçasında, bacakları ayrık"""
    from shapely.geometry import Polygon as Pg; from shapely.ops import unary_union
    L = [daire(0, 0, 50, 56, 30)]+[daire(46*math.cos(a), -8+50*math.sin(a), 20, n=14) for a in np.linspace(math.pi, 2*math.pi, 7)]+[egri([(-26, 40), (-96, 92), (-104, 150), (-82, 330), (-104, 500), (-30, 520), (0, 500), (34, 520), (108, 496), (82, 330), (104, 150), (96, 92), (26, 40)], n=5)]
    L += [serit(egri(P, False, 6), w, 2) for P, w in (([(-84, 120), (-196, 214), (-150, 356), (-146, 388)], (62, 56, 36, 34)), ([(84, 118), (206, 70), (214, -62), (206, -96)], (62, 56, 36, 34)), ([(-58, 480), (-86, 620), (-112, 742)], (74, 58, 44)), ([(56, 480), (72, 600), (46, 736)], (74, 58, 44)))]+[daire(-122, 756, 24, 40, 16), daire(40, 752, 24, 40, 16)]
    return np.array(unary_union([Pg(q).buffer(.5) for q in L]).buffer(9).buffer(-9).simplify(.6).exterior.coords)[:-1]
_yat = uygula(_YM, _yatan()); _pel = [_p(uygula(_YM, np.array(q, float)), 'lapis', 14+i, tn, (1.2, .5, .15), n=7, dikis=.9) for i, (q, tn) in enumerate((([(-70, 90), (-190, 250), (-262, 470), (-214, 640), (-60, 600), (90, 640), (196, 560), (150, 360), (120, 120), (0, 70)], -.22), ([(-120, 240), (-226, 470), (-190, 610), (-120, 560), (-130, 400)], -.36)))]
def s_ustten(t):
    a = sz('D11', "Lorenzo'yu"); u = ss((t-a+.6)/5.2); yol = egri([(1900, 250), (1500, 330), (1130, 290), (760, 330), (420, 620), (60, 900)], False, 24); P, an = yolda(yol, .10+.72*u); O = list(_zm)+_pel+oyuk(_yat, kenar=.7); L = []; sk = ara(t, sz('D11', 'sardılar')-.5, sz('D11', 'sardılar')+.3)
    for i in range(11):
        q = i/11*6.283+.2; r = 150+70*(1-sk)*(1+.5*math.sin(i*2.3)); d = A(math.cos(q)*r*1.12, math.sin(q)*r); L += T(ustten(['yesil', 'siena', 'gri', 'lapis', 'malakit', 'porfir', 'siena'][i % 7], i, an+math.pi, 1., adim=t*7+i), tasi(P[0]+d[0], P[1]+d[1]))
    return O+T(ustten('mercan', 20, an+math.pi, 1.08, 'kara', adim=t*7), tasi(*P))+L
from harita import yolda
ekle(sz('D11', 'gördü')+.55, s_ustten, 1.4, kam=[(sz('D11', "Lorenzo'yu"), 1240, 480, 1.18), (sz('D11', 'Yerde'), 1000, 540, 1.05), (s('D11', .5), 960, 560, 1.0)])
# --- meydan
def _meydan():
    O = ufuk([('gok', -.1), ('kalsedon', -.12), ('siena', -.1), ('yesil', -.25)], -20, 860, 95); W_x = []
    for i in range(8): O += T(ev(0, 0, 92, 150+((i*37) % 60), 2500+i*20, ['siena', 'tugla', 'paesina'][i % 3], ton=-.2, cam=False), tasi(560+i*180, 850-(i % 2)*8)@olc(1.75))
    return O+T(vecchio(0, 0, 2.0), tasi(260, 880))+doseme(850, 1140, 1000, 560, 'gri', 'boz', 3, 20, 360, 96, -.20)
_md = _meydan(); PEN = [(560+i*180+44+j*76, 850-(i % 2)*8-1.75*(150+((i*37) % 60))+70+q*108) for i in range(8) for q in range(2) for j in range(2)]
def pancur(x, y, ac, isik=1., k=1., s=0): return T([Parca(kemer(0, 0, 40, 74, .3), 'altin' if ac > .1 else 'agac', 600+s, ton=.1*isik-.5*(1-isik) if ac > .1 else -.3, dikis=.8)]+[Parca(A((q*20, 0), (q*20, -66), (q*20-q*20*(1-1.8*ac), -66), (q*20-q*20*(1-1.8*ac), 0)), 'yesil', 601+s, ton=-.3, dikis=.7) for q in (-1, 1)], tasi(x, y)@olc(k))
def s_meydan(t):
    O = list(_md); hs = [sz('D12', 'Halk'), sz('D12', 'Özgürlük')]; km = sz('D12', 'Kimse'); Z0 = hs+[]
    for i, (x, y) in enumerate(PEN): c = hs[0]+.35+((i*11) % len(PEN))*.115; O += pancur(x, y, 1-ara(t, c, c+.22), 1, 1.05, i*3)
    r = R(5)
    for i in range(9): x0 = 420+i*175; kc = hs[0]+.2+r.random()*2.2; d = 1 if i % 2 else -1; v = max(0, t-kc); O += gorun(T(mini(['yesil', 'siena', 'gri', 'lapis', 'porfir'][i % 5], 60+i, 'sac'), tasi(x0+d*v*230, 930+10*abs(math.sin(v*9)))@olc(-1.12*d, 1.12)), 1-ara(v, 1.6, 2.2)) if v < 2.2 else []
    at = ara(t, sz('D12', 'atına')-.8, sz('D12', 'meydanda')); x = 1900-880*at; hz = 1. if 0 < at < 1 else 0.
    ag = max([math.exp(-((t-h-.22)/.28)**2) for h in hs]+[0]); bk = -.5+1.1*math.sin((t-km)*2.2)*(t > km); O += T(atli('yasli', t, hz, 'fildis', -.20, kollar=(((-70, 200-60*ag), (-140, 215-120*ag), .1),), agiz=.7*ag, kas=-.3+.9*(t > km), bak=bk), tasi(x, 1075)@olc(.98)); return O
ekle(b('D12', -.8), s_meydan, 1.7, kam=[(b('D12'), 1200, 620, 1.12), (sz('D12', 'bağırdı'), 1000, 620, 1.12), (sz('D12', 'Halk')+.3, 980, 600, 1.12), (sz('D12', 'Kimse')+.6, 960, 560, 1.0)])
# --- şehir hesabını görür
_cp = duvar(-60, -60, 1980, 560, 'paesina', 190, 92, 97, -.38)+[Parca(kutu(-60, 548, 2040, 34), 'fildis', 98, ton=-.35, dikis=1.)]+[Parca(kutu(-60, 582, 2040, 620), 'gri', 99, .1, 1.4, -.45, (1.57, .4, .1), dikis=1.)]
_mb = {}
def s_uc_gun(t):
    O = list(_cp); a = sz('D13', 'Üç'); so = [sz('D13', 'penceresinden')-.9+i*.34 for i in range(7)]
    for i in range(7):
        x = 150+i*270; g = 1-ara(t, so[(i*3) % 7] if i != 3 else sz('D13', 'astılar')-.2, (so[(i*3) % 7] if i != 3 else sz('D13', 'astılar')-.2)+.25); O += [Parca(kemer(x, 440, 150, 330, .4), 'fildis', 100+i, ton=-.3, dikis=1.), Parca(kemer(x, 432, 112, 290, .4), 'kara', 110+i, ton=-.3, dikis=.8)]+([Parca(kemer(x, 432, 112, 290, .4), 'altin', 120+i, ton=.25, dikis=0, a=g*(.88+.12*math.sin(t*9+i)))] if g > .01 else [])+[Parca(kutu(x-3, 150, 6, 280), 'fildis', 130+i, ton=-.5, dikis=.3)]
    n = 72; r = R(77); sira = r.permutation(n); d1 = sz('D13', 'öldü')+.5; d2 = sz('D13', 'karıştı')+.4
    for j in range(3):
        for i in range(24):
            q = j*24+i; e = sira[q]; tm = a+(d1-a)*e/40 if e < 40 else sz('D13', 'Suçluyla')+(d2-sz('D13', 'Suçluyla'))*(e-40)/32; k = 1.0+.22*j; x = 30+i*82+(j % 2)*36; y = 760+j*165; M = tasi(x, y)@olc(-k if q % 2 else k, k); w = ara(t, tm, tm+.3)
            if q not in _mb: _mb[q] = mini(['kizil', 'yesil', 'siena', 'lapis', 'gri', 'mercan', 'malakit'][int(r.random()*7)] if 0 else ['kizil', 'yesil', 'siena', 'lapis', 'gri', 'mercan', 'malakit'][(q*5+j) % 7], 700+q, 'sac')
            if w > 0: O += oyuk(uygula(M, siluet(_mb[q])), ad='bosluk', kenar=.35, a=min(1, w*2), y=300+q)
            if w < 1: O += gorun(T(_mb[q], tasi(0, -40*w)@M), 1-w)
    return O
ekle(b('D13', -.8), s_uc_gun, 1.7, kam=[(b('D13'), 960, 820, 1.3), (sz('D13', 'öldü')+.3, 960, 800, 1.18), (sz('D13', 'Başpiskoposu')+.5, 960, 420, 1.3), (sz('D13', 'astılar')+.5, 960, 420, 1.36), (sz('D13', 'suçlunun'), 960, 640, 1.02), (s('D13', .6), 960, 680, 1.1)])
# --- ırmak, kadırga, İstanbul
def _irmak(): return ufuk([('gok', -.15), ('mercan', -.25), ('siena', -.15)], -20, 560, 101)+[_p([(-60, 560), (300, 430), (700, 540), (1150, 420), (1600, 540), (1980, 450), (1980, 900), (-60, 900)], 'malakit', 102, -.30, (1.57, .4, .1), n=8, dikis=.9), _p([(-60, 660), (500, 600), (1100, 660), (1980, 590), (1980, 900), (-60, 900)], 'yesil', 103, -.10, (1.57, .4, .1), n=8, dikis=.9)]+[q for i, (x, h) in enumerate([(160, 260), (240, 190), (820, 220), (1500, 280), (1590, 200)]) for q in servi(x, 700, h, 104+i*3)]+[_p([(-60, 700), (600, 690), (1300, 705), (1980, 690), (1980, 830), (-60, 830)], 'siena', 130, -.15, (1.57, .3, .1), n=8, dikis=.9)]
_ir = _irmak()
def s_irmak(t):
    a = b('D14'); x = 120+(t-a)*175; O = list(_ir)+dalga(t, 830, 1140, 5); sr = sz('D14', 'askerlerin'); k = .56; X = 1480+(t-sr)*40; G = lambda: tasin(golge(tam('katil', t*1.25, 1.), .85), x, 822-738*k, k, True)
    A_ = [p for i in range(7) for p in tasin(tam('asker', t+i*.31, 1., ['gri', 'agac', 'gri'][i % 3], -.1), X-560+i*150, 818-738*k, k, True)+mizrak(X-560+i*150+34, 818-40, 420, i*3+400, .04)]
    return O+G()+A_
ekle(b('D14', -.8), s_irmak, 1.7, kam=[(b('D14'), 480, 620, 1.35), (sz('D14', 'Irmak'), 820, 620, 1.3), (sz('D14', 'karıştı')+.3, 1200, 620, 1.2)])
def s_kadirga(t):
    a = sz('D14', 'kadırgaya'); u = ss((t-a+1)/(s('D14')-a+2.2)); O = list(_ist) if 0 else [p for p in _ist]; gx = 420+760*u; O += dalga(t, 800, 1140); S_ = golge(tam('katil', t), .9); O += T(gemide(gemi(1.0), T(S_, tasi(74, -176)@olc(-.20, .20)))+kurek(t), tasi(gx, 940+6*math.sin(t*1.5))@don(.012*math.sin(t*1.2))@olc(-1.0, 1.0)); return O
ekle(sz('D14', 'kadırgaya')-.6, s_kadirga, 1.5, kam=[(sz('D14', 'bindi'), 560, 800, 1.7), (sz('D14', 'uzak'), 820, 700, 1.3), (s('D14', .8), 960, 540, 1.0)])
