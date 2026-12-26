"""J: İki papa ve bir usta. 1490–1534"""
from canli import *; from figur import _p; from esya import _kanat
from s_ab import golge, _flo
from s_c import _salon, _psalon, pencereler, nokta, bos_, acan, tabak, ekmek
from s_d import iplik, ks_, korkuluk
from s_ef import SD, muhur
from s_g import mesale, pul
from s_h import taban
from s_i import sutun3, sutun4
def mermer(L, ton=0.): return doktur(L, 'kalsedon', ton)
def heykelb(kim, x, y, k=1., ters=False, h=300, ton=0., **y_):
    """kaide üstünde mermer baş"""
    return [Parca(kutu(x-74*k, y-h, 148*k, h), 'gri', 6100+int(x), .1, .8, -.08, (.1, .45, .15), dikis=1.), Parca(kutu(x-92*k, y-h-22*k, 184*k, 30*k), 'fildis', 6101+int(x), ton=-.12, dikis=.9), Parca(kutu(x-92*k, y-20*k, 184*k, 26*k), 'fildis', 6102+int(x), ton=-.18, dikis=.9)]+etiket(T(mermer(boyun()+[_p([(-34, 80), (-58, 104), (-52, 132), (46, 132), (56, 104), (34, 80), (0, 90)], 'fildis', 6103, dikis=.8)]+yuz(**y_)+sac('fildis', 'kivir'), ton), tasi(x, y-h-150*k)@olc(-k if ters else k, k)), f'M|bust|h{int(x)}')
_bahce = ufuk([('gok', .1), ('kalsedon', .1), ('siena', .15), ('yesil', -.1)], -20, 700, 341)+[Parca(kutu(-60, 560, 2040, 260), 'malakit', 342, .1, 1.2, -.38, dikis=1.)]+[Parca(kemer(i*170-20, 600, 176, 90, .0), 'yesil', 343+i, ton=-.28, dikis=.8) for i in range(13)]+[p for i, x in enumerate((90, 700, 1240, 1850)) for p in servi(x, 640, 420+60*(i % 2), 360+i)]+[Parca(kutu(-60, 800, 2040, 380), 'yesil', 380, .1, 1.3, -.18, (1.57, .4, .1), dikis=1.)]+[_p([(500, 1180), (820, 800), (1100, 800), (1500, 1180)], 'fildis', 381, -.18, n=3, sert=(0, 1, 2, 3), dikis=.9)]
_heyk = heykelb(0, 250, 900, 1.15, True, 280, .02, burun=1., kemer_=.4)+heykelb(0, 1700, 900, 1.15, False, 280, -.02, burun=.8, kemer_=-.2, yas=.8)+heykelb(0, 960, 830, .8, False, 230, .0, burun=.7)
def s_bahce(t):
    from s_h import fatih_madalya
    m = sz('J01', "Fatih'in")-.1; O = _bahce+_heyk; us = yari('usta', t, 1330, 330, 2.0, bak=.35, egik=.05); O += kolla(us, uzan((1200, 606+nefes(t)), (905, 772+nefes(t)), 'siena', (146, 134, 90), 110, elo=2.5, tut=.25, manset=None, ton=-.12, ten='ten2'))
    O += yari('cocukmik', t, 740, 560, 1.75, True, bak=.3+.3*math.sin(t), egik=-.04); return O+dus(T(fatih_madalya(300), tasi(960, 250)@olc(.62)), kon(t, m, .6), -260)
ekle(b('J01', -.75), s_bahce, 1.7, kam=[(b('J01'), 960, 540, 1.0), (sz('J01', 'heykellerle'), 960, 540, 1.04), (sz('J01', 'usta'), 1100, 500, 1.18), (sz('J01', 'ustaydı'), 1060, 470, 1.24)])
# --- gülen mermer yüz
def faun(eksik=0., oy=0.):
    """yaşlı, gülen mermer yüz, sola bakar; eksik: düşen diş (0..1)"""
    O = mermer(boyun()+[_p([(-34, 76), (-52, 98), (-46, 118), (52, 118), (58, 96), (34, 76), (0, 88)], 'fildis', 30, dikis=.8)]+yuz(burun=1.75, kemer_=-.9, cene=1.7, yas=1., agiz=.75, kas=.75, goz=.72, kulak=False), .02)
    O += [Parca(serit(P, (.4, w, .4), 7), 'gri', 6240+i, ton=-.2, dikis=0, a=.8) for i, (P, w) in enumerate([([(-17, -9), (-8, -12), (1, -17)], 1.6), ([(-17, -5), (-7, -5), (2, -7)], 1.6), ([(-17, -1), (-8, 2), (0, 3)], 1.5), ([(-30, 20), (-18, 20), (-9, 30), (-10, 40)], 2.), ([(-4, 14), (0, 24), (-2, 36)], 1.4)])]
    U = egri([(-39.5, 30.5), (-31, 33), (-21, 30.5), (-13, 22)], False, 14); D = egri([(-13, 22), (-16, 34), (-26, 42.5), (-38, 42)], False, 14); O += [Parca(np.vstack([U, D]), 'kara', 6202, ton=-.1, dikis=.4)]
    n = 6
    for i in range(n):
        a, c = U[int((i+.04)/n*(len(U)-1))], U[int((i+.94)/n*(len(U)-1))]; d = A(.8, 6.0-.55*i); q = Parca(np.array([a, c, c+d, a+d]), 'fildis', 6210+i, ton=.30, dikis=.25)
        if i == 2 and eksik > 0: q = q.t(tasi(-12*eksik, 86*eksik*eksik)@don(-3*eksik, *(a+d*.5))) if eksik < 1 else None; O += [Parca(np.array([a, c, c+d*.4, (a+c)/2+d*.2, a+d*.45]), 'mercan', 6230, ton=-.2, dikis=.2)] if oy > 0 else []
        if q is not None: O.append(q)
    O += [_p([(-38, 42), (-26, 42.5), (-16, 35), (-15, 39), (-25, 47.5), (-37, 47)], 'kalsedon', 6231, .10, dikis=.3), _p([(-41, 30), (-36, 24.5), (-27, 27.5), (-19, 26.5), (-12, 19), (-11, 23.5), (-21, 32.5), (-31, 34.5)], 'kalsedon', 6232, .12, dikis=.3)]
    r = R(5); O += mermer(kivir('fildis'), -.02)+[q for i, (x, y, w) in enumerate([(14, 40, 9), (8, 52, 9.5), (-4, 60, 10), (-17, 66, 10), (-30, 66, 9), (20, 28, 8), (0, 47, 8), (-10, 74, 8.5), (-24, 77, 8)]) for q in (Parca(daire(x, y, w, n=20), 'kalsedon', 6250+i, .3, .5, .04-.07*(i % 2), (.8, .3, .2), dikis=.4), Parca(serit([(x+w*.6*(1-k/5)*math.cos(i+k*1.3), y+w*.6*(1-k/5)*math.sin(i+k*1.3)) for k in range(5)], (.3, 1.3, .3), 4), 'gri', 6270+i, ton=-.1, dikis=0, a=.7))]
    return O+[_p([(6, 6), (3, -8), (14, -18), (44, -40), (34, -10), (18, 8), (10, 11)], 'kalsedon', 6290, .12, (.6, .4, .2), n=6, sert=(3,), dikis=.5), _p([(10, 1), (9, -7), (17, -14), (34, -28), (26, -10), (16, 1)], 'gri', 6291, -.12, n=6, sert=(3,), dikis=.2)]
def keski(k=1.): return T([Parca(kutu(-9, -150, 18, 96), 'agac', 6300, 1.5, dikis=.8), Parca(kutu(-12, -160, 24, 14), 'gri', 6301, dikis=.6), Parca(A((-7, -56), (7, -56), (10, -8), (0, 0), (-10, -8)), 'gri', 6302, ton=.25, yon=(0, .5, .2), dikis=.7)], olc(k))
def tokmak(k=1.): return T([Parca(kutu(-8, -20, 16, 150), 'agac', 6303, 1.5, dikis=.8), Parca(egri([(-54, -84), (54, -84), (46, -14), (-46, -14)], n=5, sert=(0, 1, 2, 3)), 'agac', 6304, ton=-.15, yon=(0, .5, .2), dikis=1.)], olc(k))
def s_faun(t):
    a = b('J02'); gi = sz('J02', 'mu')+.15; vu = sz('J02', 'Dönüp')-.55; do_ = sz('J02', 'Dönüp')-.1; O = list(_bahce); X, Y, K = 930, 470, 3.7; e = min(1, max(0, (t-vu-.12)/.8))
    O += [Parca(kutu(X-160, 920, 400, 300), 'gri', 6310, .1, .8, -.1, (.1, .45, .15), dikis=1.), Parca(kutu(X-210, 884, 500, 50), 'fildis', 6311, ton=-.12, dikis=1.)]+T(faun(e if t > vu+.12 else 0, 1), tasi(X, Y)@olc(K))
    L_ = ara(t, sz('J02', 'Lorenzo')-.6, sz('J02', 'Lorenzo')+.2)*(1-ara(t, gi, gi+.7))+ara(t, sz('J02', 'Dönüp')+.05, sz('J02', 'geldiğinde')+.4); gul_ = ara(t, sz('J02', 'eksikti')+.2, sz('J02', 'eksikti')+.6); O += yari('lorenzo', t, 1560+700*(1-L_), 330+6*gul_*math.sin(t*16), 2.1, egik=.06, agiz=konusur(t, 'J02') if sz('J02', 'Bu') <= t <= gi else .45*gul_, bak=.2, kas=.4*gul_) if L_ > 0 else []
    vr = math.exp(-((t-vu)/.09)**2); tk = t < sz('J02', 'Lorenzo')-.3; sal = (.5+.5*math.sin(t*9))*tk; CK = yari('cocukmik', t, 280, 470, 1.95, True, bak=-.1, kas=-.2, agiz=.25*gul_)
    geri = 60*(1-ara(t, vu-.6, vu-.2))*(1-tk)+40*ara(t, vu+.3, vu+.9); px, py = X-30*K-geri-6*vr, Y+35.5*K; q = 1-vr; ac = -(.95*(sal if tk else 1. if t < vu+.4 else .55)*q+.02); hx, hy = px-205, py+96
    O += kolla(CK, T(keski(1.1), tasi(px, py)@don(-math.pi/2)), uzan((408, 726), (px-118, py+10), 'yesil', (112, 104, 72), 120, elo=2.0, tut=.95, manset='fildis', ton=.06))
    O += kolla(CK, T(tokmak(1.05), tasi(hx, hy)@don(ac)@tasi(0, -104)), uzan((398, 736), (hx-10, hy+6), 'yesil', (112, 104, 72), 190, elo=2.0, tut=.95, manset='fildis', ton=-.04))[len(CK):]; return O
ekle(b('J02', -.7), s_faun, 1.5, kam=[(b('J02'), 760, 540, 1.2), (sz('J02', 'Lorenzo'), 1000, 540, 1.05), (sz('J02', 'durur'), 1060, 540, 1.08), (sz('J02', 'Dönüp')-.7, 800, 580, 1.5), (sz('J02', 'geldiğinde'), 1020, 540, 1.1), (sz('J02', 'Çocuk'), 960, 560, 1.15), (s('J02', .3), 830, 590, 2.4)])
# --- sofra
SX = dict(mik=(1010, 470, 1.5), leo=(610, 470, 1.5), klem=(270, 480, 1.5), lor=(1520, 350, 1.9))
def portre(x, y, kim, w=230, h=280, s=0, zem='yesil'): return cerceve(x, y, w, h, T(boyun()+T(govde(KIM[kim]['renk'], None, 1., KIM[kim]['ic'], ton=KIM[kim]['ton']), olc(1, .8, 0, 80))+bas_(kim), tasi(x+4, y-24)@olc(w/230*1.05)), zem=zem, s=s)
_yemek = duvar(-60, -60, 1980, 720, 'kalsedon', 300, 138, 344, -.56)+[Parca(kutu(-60, 620, 2040, 100), 'agac', 345, 1.5, .8, -.25, dikis=.9), Parca(kutu(-60, 606, 2040, 16), 'altin', 346, ton=-.3, dikis=.7)]+doseme(720, 1130, 960, 520, 'fildis', 'lapis', 6, 16, 330, 347, -.40)     # Lorenzo'nun yemek odası
def s_sofra(t):
    ol = sz('J05', 'öldü')-.5; ko = sz('J05', 'şehir'); so = t > b('J04')-.3; O = list(_yemek)+dus(portre(1010, 170, 'cosimo', 200, 230), kon(t, b('J04', .5), .6), -160); q = b('J04')
    P1 = sz('J04', 'papa')-.5; g1 = ara(t, P1, P1+.7)*(1-ara(t, b('J05', -.3), b('J05', .4))); oy = ara(t, sz('J04', 'kilisede')-.3, sz('J04', 'öldürülen')+.2)*(1-ara(t, P1-.5, P1))
    if oy > 0: O += [p.kop(a=p.a*oy) for p in oyuk(uygula(tasi(330, 190)@olc(.80), siluet(yari('kardes', 0, 0, 0, 1.)[:14]+bas_('kardes'))), kenar=.7)]
    O += tasin(sandalye(1.5, 3), 1560, 960)+tasin(sandalye(1.2, 13), 1060, 960, 1, True)+tasin(sandalye(1.2, 23), 650, 960, 1, True)+tasin(sandalye(1.2, 33), 300, 960, 1, True)
    kal = lambda i: 1.
    lo = 1-ara(t, ol, ol+.9); O += gorun(yari('lorenzo', t, SX['lor'][0], SX['lor'][1]+70*(1-lo), SX['lor'][2], bak=.0, egik=.05, agiz=0), lo)
    for i, (kim, k) in enumerate((('cocukmik', 'mik'), ('cocukleo', 'leo'), ('cocukklem', 'klem'))):
        x, y, z = SX[k]; v = kal(i); O += gorun(yari(kim, t+i, x-140*(1-v), y, z, kim == 'cocukmik', bak=-.1), v)+([p.kop(a=p.a*(1-ara(t, b('J05', -.4), b('J05', .3)))) for p in dus(T(uctac(.98), tasi(x-4, y-60*z*.78)), kon(t, P1+(.45 if k == 'leo' else .8), .5), -200)] if k != 'mik' and g1 > 0 else [])
    O += masa(960, 860, 1640, 320, 'yesil', 3); X = [(330, 0), (650, 1), (1010, 2), (1480, 3)]
    for x, i in X: O += gorun(tabak(x, 858, 108, 'kalsedon', i*4)+ekmek(x, 846, 0., .8, i), kal(i*.8+.6))
    O += gorun([p for x in (490, 1230) for p in mum(x, 850, 110, t, x)], kal(1))+gorun(top_(830, 836, 22, 'yesil', 5)+top_(872, 842, 20, 'siena', 6), kal(2))
    return O
ekle(b('J03', -.7), s_sofra, 1.6, kam=[(b('J03'), 1180, 560, 1.25), (sz('J03', 'Adı'), 1060, 560, 1.5), (s('J03', .3), 1060, 560, 1.55), (sz('J04', 'Biri'), 700, 560, 1.3), (sz('J04', 'Öteki'), 480, 540, 1.35), (sz('J04', 'doğmuştu'), 480, 500, 1.4), (sz('J04', 'papa')+.4, 640, 470, 1.13), (b('J05', 1.), 960, 540, 1.0), (sz('J05', 'öldü')+.3, 1240, 520, 1.15)])
isim(sz('J03', 'Adı')+.1, s('J03', .55), 'MICHELANGELO', y=126)
# --- kapı dışarı
_kapd = ufuk([('gok', -.1), ('kalsedon', .05), ('siena', -.05), ('malakit', -.3)], -20, 700, 348)+[Parca(kutu(-60, 650, 760, 230), 'yesil', 6399, .1, 1.1, -.25, (1.57, .4, .1), dikis=1.)]+duvar(560, 90, 1980, 860, 'siena', 210, 104, 349, -.24)+[Parca(kutu(566+i*150, 26, 96, 74), 'siena', 6400+i, ton=-.18, dikis=.9) for i in range(10)]+doseme(860, 1140, 1100, 560, 'fildis', 'gri', 6, 26, 330, 350, -.26)
def s_kovuldu(t):
    a = sz('J05', 'İki')-.3; kp = ara(t, sz('J05', 'dışarı')-.05, sz('J05', 'etti')+.25); w = 1-kp; O = _kapd+kapi(1200, 860, 440, 640, .92*w, .92*w, 1., s=6420, kton=-.1)+kapi_isigi(1200, 860, 440, .6*w, 300, 1.)
    for i, (kim, k) in enumerate((('leog', .70), ('klemg', .66), ('halk', .62))):
        x = 1200-215*max(0, t-a-.05-i*.62); v = ara(t, a-.05+i*.62-.3, a+i*.62+.05); O += gorun(tasin(tam(kim, t+i*.4, 1., renk=['mercan', 'lapis', 'yesil'][i], kollar=[((-64, 236), (-96, 268), .8)], bk=yuz_k(t+i, kim, kas=.7, bak=-.2))+(T(arma(.30, 60), tasi(-104, 250)) if i == 0 else []), x, 905+i*16-738*k, k), v)
    return O
ekle(sz('J05', 'İki')-.55, s_kovuldu, 1.3, kam=[(sz('J05', 'İki'), 1060, 560, 1.12), (sz('J05', 'kapı'), 920, 570, 1.05), (sz('J05', 'etti')+.4, 880, 580, 1.08)])
# --- elli taş: otuzu geçti
def s_elli(t):
    e0 = sz('J05', 'elli')-.25; o0 = sz('J05', 'otuz')-1.0; O = duvar(-60, -60, 1980, 1140, 'porfir', 300, 138, 353, -.52)+portre(420, 520, 'cosimo', 420, 560, 20, 'yesil')
    for i in range(50): v = kon(t, e0+i*.016, .3); y = ara(t, o0+i*.035, o0+i*.035+.22) if i < 30 else 0; O += dus([Parca(daire(890+(i % 10)*102, 316+(i//10)*102, 42*(1+.10*math.sin(math.pi*y)), n=36), 'altin' if y > .5 else 'gri', 6430+i, .3, .6, .10 if y > .5 else -.05, (.7, .4, .2), dikis=1.)], v, -60)
    return O
ekle(sz('J05', 'Cosimo')-.5, s_elli, 1.2, kam=[(sz('J05', 'Cosimo'), 640, 530, 1.25), (sz('J05', 'elli')+.4, 960, 535, 1.03), (s('J05', .5), 1040, 535, 1.10)])
# --- sürgün yolu
def s_surgun(t):
    a = b('J06'); O = ufuk([('gok', -.1), ('kalsedon', .0), ('gri', .1), ('yesil', -.3)], -20, 760, 351)+[_p([(-60, 760), (500, 730), (1200, 770), (1980, 740), (1980, 1180), (-60, 1180)], 'boz', 352, .02, (1.57, .3, .1), n=8, dikis=1.)]; v = (t-a+1)*190
    O += [p for i in range(9) for x in [(i*330-v*.5) % 2700-300] for p in servi(2100-x, 800, 260+60*(i % 3), 400+i, ['yesil', 'siena', 'gri', 'fildis'][int(max(0, t-a+.6)*2.2+i*.13) % 4])]
    return O+tasin(tam('klemg', t, 1., ton=.1), 1180, 960-738*.62, .62)+tasin(tam('leog', t+.4, 1., kollar=[((-64, 236), (-96, 268), .8)])+T(arma(.30, 60), tasi(-104, 250)), 900, 975-738*.66, .66)
ekle(b('J06', -.7), s_surgun, 1.5, kam=[(b('J06'), 960, 620, 1.1), (sz('J06', 'Döndüklerinde'), 1000, 660, 1.25)])
MK = kutu(-200, -400, 2400, 1240)
def s_iki_papa(t):
    c = sz('J06', 'para'); s_ = sz('J06', 'saymıyorlardı'); u = ara(t, c-.1, s_+.6); p1 = sz('J06', 'papa')-.35; p2 = sz('J06', 'kardeşin')-.1; O = list(_psalon)+pencereler((330, 1590), 430, 190, 340)+iplik((900, 800), (40, 620), ara(t, p1+.5, p1+1.7), 90, 11, 0)+iplik((1020, 800), (1880, 620), ara(t, p1+.7, p1+1.9), 90, 11, 1)+iplik((960, 800), (150, 300), ara(t, p2+.3, p2+1.4), 60, 9, 2)+iplik((960, 800), (1800, 300), ara(t, p2+.4, p2+1.5), 60, 9, 3)
    ik = ara(t, p2-1.2, p2-.4); x1 = 960-270*ik; O += (gorun(kirp(yari('klemg', t, 1240, 380+80*(1-ik), 1.9, bak=-.1), MK), ik*(1-ara(t, p2-.05, p2+.2)))+gorun(kirp(yari('klem', t, 1240, 380, 1.9, bak=-.1), MK), ara(t, p2+.2, p2+.5))+dus(T(uctac(1.62), tasi(1248, 380-56*1.9*.9)), kon(t, p2), -260) if ik > 0 else [])+gorun(kirp(yari('leog', t, x1, 380, 1.9, True, bak=-.1), MK), 1-ara(t, p1-.05, p1+.2))+gorun(kirp(yari('leo', t, x1, 380, 1.9, True, bak=-.1), MK), ara(t, p1+.2, p1+.5))+dus(T(uctac(1.62), tasi(x1-8, 380-56*1.9*.9)), kon(t, p1), -260)
    O += masa(960, 830, 1080, 320, 'malakit', 5)
    if u > 0: O += [p.kop(a=p.a*min(1, u*1.5)) for p in [Parca(A((436, 762), (1484, 762), (1490+30, 800+330*u+10), (400, 800+330*u+10)), 'fildis', 6500, .1, 1., .02, (1.57, .3, .1), dikis=1.)]+[Parca(kutu(405, 800+330*u-34, 1110, 18), 'altin', 6501, dikis=.7), Parca(kutu(405, 800+330*u-64, 1110, 8), 'altin', 6502, dikis=.5)]]
    for i, (x, n) in enumerate([(560, 7), (640, 11), (720, 5), (1180, 8), (1260, 12), (1340, 6)]): v = ara(t, c+i*.07, c+i*.07+.6); O += [p.t(tasi(0, 380*v*v)).kop(a=1-v) for p in yigin(x, 806, n, 28, s=i*30)] if v < 1 else []
    return O
ekle(sz('J06', 'Döndüklerinde')-.35, s_iki_papa, 1.3, kam=[(sz('J06', 'para'), 960, 660, 1.2), (sz('J06', 'Altı'), 960, 560, 1.05), (sz('J06', 'papa')+.4, 960, 440, 1.3), (sz('J06', 'öldürülen'), 960, 500, 1.1), (s('J06', .5), 960, 480, 1.12)])
# --- kuşatma
def cadir(x, y, k, s, renk): return T([Parca(A((0, -150), (-104, 0), (-34, 0)), renk, 6520+s, .1, .8, -.12, dikis=.9), Parca(A((0, -150), (-34, 0), (34, 0)), 'fildis', 6521+s, ton=-.05, dikis=.9), Parca(A((0, -150), (34, 0), (104, 0)), renk, 6522+s, ton=-.02, dikis=.9), Parca(A((0, -70), (-15, 0), (15, 0)), 'kara', 6523+s, ton=-.2, dikis=.6), Parca(daire(0, -154, 7, n=14), 'altin', 6524+s, dikis=.6)], tasi(x, y)@olc(k))
def bayrak(t, x, y, h=420, k=1., s=0):
    d = 6*math.sin(t*2.2); return [Parca(kutu(x-7, y-h, 14, h), 'agac', 6560+s, 1.5, dikis=.9), Parca(daire(x, y-h-8, 13, n=18), 'altin', 6561+s, dikis=.7), Parca(egri([(x+7, y-h+16), (x+130*k, y-h+24+d), (x+262*k, y-h+14-d), (x+256*k, y-h+110*k-d), (x+262*k, y-h+214*k-d), (x+130*k, y-h+222*k+d), (x+7, y-h+214*k)], n=6, sert=(0, 2, 4, 6)), 'fildis', 6562+s, ton=.02, yon=(0, .3, .1), dikis=1.)]+T(arma(.42*k, 40), tasi(x+132*k, y-h+118*k+d*.6))
def s_kusat(t):
    a = b('J07'); k0 = sz('J07', 'Doğduğu')-.4; O = list(_flo); pp = ara(t, sz('J07', 'Ama')-.3, sz('J07', 'Ama')+.6)
    r = R(9); D = sorted([(700+230*abs(math.cos(i*1.7))**.5+r.random()*60, -20+i*118+r.random()*40, i) for i in range(17)])
    for y, x, i in D: O += dus(cadir(x, y+110, .62+(y-700)/520, i*7, ['kizil', 'siena', 'lapis', 'porfir'][i % 4]), kon(t, k0+.055*((i*7) % 17), .45), -90)
    O += gorun(bayrak(t, 640, 1010, 430, 1.), ara(t, k0, k0+.6)); u = (t-a+.2)/2.4
    if u < 1: O += [p for i in range(4) for p in T(tam(['leo', 'klem', 'halk', 'halk'][i], t+i, 1., renk=['mercan', 'lapis', 'porfir', 'yesil'][i]), tasi(1180-420*u+i*96, 1040-738*.27)@olc(.27))]
    return O+(gorun(yari('klem', t, 1560+300*(1-pp), 420, 2.0, bak=-.1, kas=-.5)+T(uctac(1.7), tasi(1568+300*(1-pp), 420-100+nefes(t, 4))), pp) if pp > 0 else [])
ekle(b('J07', -.75), s_kusat, 1.7, kam=[(b('J07'), 1080, 820, 1.7), (sz('J07', 'Ama'), 1060, 600, 1.1), (sz('J07', 'papa'), 1240, 540, 1.15), (sz('J07', 'Doğduğu'), 1000, 540, 1.0), (s('J07', .5), 860, 560, 1.1)])
# --- sur ve mahzen (dikey kesit): 0..1080 sur, 1080..2160 mahzen
def silte(x, y, w, h, s=0, ez=0.): return [_p([(x-w/2, y-h/2), (x, y-h/2-8), (x+w/2, y-h/2), (x+w/2+8, y), (x+w/2, y+h/2), (x, y+h/2+8), (x-w/2, y+h/2), (x-w/2-8, y)], 'fildis', 6600+s, -.04-.1*ez, (.4, .4, .2), n=6, dikis=1.)]+[Parca(serit([(x-w/2+w*(i+1)/4, y-h/2+4), (x-w/2+w*(i+1)/4+5, y), (x-w/2+w*(i+1)/4, y+h/2-4)], (2, 6, 2), 5), 'boz', 6601+s+i, ton=-.1, dikis=0, a=.6) for i in range(3)]
_surb = ufuk([('gok', -.18), ('gri', .0), ('mercan', -.25), ('siena', -.12)], -20, 900, 361)
_sur = _surb+[Parca(kutu(-60, 820, 2060, 340), 'yesil', 6620, .1, 1.2, -.35, dikis=1.)]+duvar(1160, 420, 2000, 1080, 'gri', 150, 74, 362, -.12)+[Parca(kutu(1170+i*98, 372, 62, 52), 'gri', 6640+i, ton=-.08, dikis=.9) for i in range(9)]+duvar(1240, 40, 1600, 1080, 'fildis', 120, 66, 363, -.22)+[Parca(kutu(1216, 0, 408, 60), 'fildis', 6660, ton=-.12, dikis=1.)]+[Parca(kutu(1222+i*84, -52, 52, 56), 'fildis', 6661+i, ton=-.15, dikis=.9) for i in range(5)]
_mah = duvar(-60, 1080, 1980, 1900, 'boz', 210, 100, 364, -.55)+doseme(1900, 2240, 960, 1700, 'gri', 'karanlik', 3, 14, 340, 365, -.45)+[Parca(kutu(-60, 1064, 2040, 40), 'agac', 6670, ton=-.4, dikis=1.)]
_yontu = T(mermer(boyun()+T(govde('fildis', None, 1.), olc(1, .8, 0, 80))+yuz(burun=.7)+sac('fildis', 'kivir'), .04), np.eye(3))
def s_sur(t):
    a = b('J08'); O = list(_sur); G = [a+.4+i*1.15 for i in range(6)]; S_ = [(1330, 330), (1500, 330), (1420, 470), (1330, 610), (1500, 610)]
    for i, (x, y) in enumerate(S_): e = sum(math.exp(-max(0, t-g-.55)*5)*(t > g+.55) for j, g in enumerate(G) if j % 5 == i); O += T(silte(x, y, 170, 120, i*9, e), tasi(4*e, 0)@olc(1-.12*e, 1+.05*e, x, y))
    for j, g in enumerate(G):
        u = (t-g)/.55; x, y = S_[j % 5]
        if 0 < u < 1: O += T(top_(0, 0, 24, 'kara', j), tasi(-60+(x-70+60)*u, 760+(y-760)*u-260*math.sin(math.pi*u)))
        elif 1 <= u < 3: w = u-1; O += T(top_(0, 0, 24, 'kara', j), tasi(x-74-30*w, y+430*w*w))
    ta = .5+.5*math.sin(t*3); O += tasin(tam('mik', t, kollar=[((-70, 210), (-150, 190-40*ta), .8), ((-80, 220), (-150, 200-40*ta), .8)])+[Parca(uygula(tasi(-168, 178-40*ta)@don(-.5), kutu(-74, -13, 148, 26)), 'fildis', 6690, ton=.05, yon=(1.07, .5, .2), dikis=1.), Parca(daire(-168-74*math.cos(.5), 178-40*ta+74*math.sin(.5), 13, n=16), 'boz', 6691, ton=.1, dikis=.8)], 1800, 424-738*.42, .42)
    O += _mah+[Parca(egri([(780, 1900), (700, 1560), (790, 1330), (1060, 1300), (1250, 1420), (1290, 1900)], n=7, sert=(0, 5)), 'kalsedon', 6700, .1, .9, .0, (.3, .5, .15), dikis=1.)]+kirp(T(_yontu, tasi(1000, 1450)@olc(1.75)), kutu(690, 1100, 600, 800))
    vr = abs(math.sin(t*4.2)); O += kapi_isigi(400, 1900, 100, .5, 100, .5)*0+mum(420, 1900, 210, t, 7); MZ = yari('mik', t, 1590, 1490, 2.0, bak=-.1, egik=.04, kas=-.2); hx, hy = 1300, 1640
    return O+kolla(MZ, T(keski(1.1), tasi(1086, 1536)@don(math.pi/2)), uzan((1462, 1752), (1204, 1540), 'kara', (128, 118, 80), 110, elo=2.2, tut=.95, manset='gri', ton=.14, ten='ten2'), T(tokmak(1.1), tasi(hx, hy)@don(.75*vr)@tasi(0, -110)), uzan((1470, 1762), (hx+10, hy+6), 'kara', (128, 118, 80), 190, elo=2.2, tut=.95, manset='gri', ton=.07, ten='ten2'))
ekle(b('J08', -.75), s_sur, 1.7, sinir=(-38, -60, 1958, 2200), kam=[(b('J08'), 960, 500, 1.0), (sz('J08', "Michelangelo'ya"), 1560, 300, 1.8), (sz('J08', 'Papaya'), 1300, 460, 1.2), (sz('J08', 'gizlice')-.3, 1200, 520, 1.12), (sz('J08', 'papanın'), 1060, 1560, 1.05), (s('J08', .5), 1120, 1520, 1.35)])
# --- kapılar
_kor = duvar(-200, -60, 4100, 860, 'porfir', 240, 112, 371, -.50)+doseme(860, 1140, 1900, 560, 'gri', 'karanlik', 3, 34, 330, 372, -.4, sag=4200)
KPX = [700, 1700, 2700, 3700]
def fener(x, y, k=1., s=0): return T([Parca(serit([(0, -70), (0, -46)], 5, 3), 'gri', 6720+s, dikis=.6), Parca(A((-26, -44), (26, -44), (14, -64), (-14, -64)), 'gri', 6721+s, ton=-.1, dikis=.8), Parca(kutu(-24, -44, 48, 66), 'altin', 6722+s, ton=.35, dikis=.8), Parca(kutu(-3, -44, 6, 66), 'gri', 6723+s, ton=-.2, dikis=.5), Parca(kutu(-28, 20, 56, 12), 'gri', 6724+s, ton=-.1, dikis=.8)], tasi(x, y)@olc(k))
def s_kapilar(t):
    a = b('J09'); O = list(_kor)
    for i, x in enumerate(KPX):
        g = sz('J09', 'düştü')-.5+i*.62; ac = ara(t, g, g+.55); O += kapi(x, 860, 380, 610, .9*ac, .9*ac, 1., s=6740+i*60, kton=-.25)+kapi_isigi(x, 860, 380, .8*ac, 300, 1.)
        if ac > 0: O += gorun(T(golge(tam('asker', t, kollar=[((-60, 210), (-130, 180), .9)]), .8), tasi(x+90, 866-738*.70)@olc(.70)), ac)+gorun(fener(x-4, 866-738*.70+230, 1.05, i*9), ac)
    return O
ekle(b('J09', -.7), s_kapilar, 1.5, sinir=(-160, -38, 4000, 1118), kam=lambda t: (np.interp(ss((t-b('J09')+.3)/5.2), [0, 1], [900, 3560])+0, 560, 1.12))
# --- ev araması; yan evde duvarın içi
_ev = duvar(-60, -60, 1500, 860, 'siena', 230, 108, 381, -.45)+duvar(1500, -60, 1640, 860, 'boz', 120, 80, 382, -.3)+duvar(1640, -60, 3000, 860, 'malakit', 230, 108, 383, -.5)+doseme(860, 1140, 1400, 520, 'agac', 'siena', 3, 30, 330, 384, -.3, sag=3100)
def s_arama(t):
    a = b('J10'); s1 = sz('J10', 'sandıklarını')-.2; bc = sz('J10', 'bacasını')-.4; O = list(_ev); u = ara(t, bc, bc+1.3)
    O += [Parca(kutu(1010, -60, 300, 700), 'tugla', 6900, .1, .8, -.25, dikis=1.), Parca(kutu(1070, -60, 180, 640), 'kara', 6901, ton=-.35, dikis=.9), Parca(kutu(950, 540, 420, 330), 'gri', 6902, ton=-.1, dikis=1.), Parca(kemer(1160, 862, 300, 270, .0), 'kara', 6903, ton=-.3, dikis=.9), Parca(kutu(930, 510, 460, 44), 'fildis', 6904, ton=-.15, dikis=1.)]
    if u > 0: y = 800-860*u; O += kirp([isik_(A((1150, 800), (1200, 800), (1250, y), (1070, y)), .5, 'altin', .4)], np.array([(1070, -60), (1250, -60), (1250, 560), (1310, 600), (1310, 862), (1010, 862), (1010, 600), (1070, 560)]))
    O += [Parca(kutu(500, 700, 340, 190), 'agac', 6910, .1, .8, -.1, dikis=1.1), Parca(kutu(500, 756, 340, 14), 'altin', 6911, ton=-.2, dikis=.6)]; k = ara(t, s1, s1+.5); O += T([Parca(egri([(0, 0), (0, -44), (30, -70), (310, -70), (340, -44), (340, 0)], n=4, sert=(0, 5)), 'agac', 6912, ton=.0, dikis=1.1)], tasi(500, 702)@don(-1.3*k, 340, 0)); O += [q for i in range(5) for v in [ara(t, s1+.4+i*.1, s1+1.+i*.1)] if v > 0 for q in [Parca(kagit_p(520+i*50-150*v*(i-2)*.8, 690-200*math.sin(math.pi*v)+190*v, .4+i+v*2), 'fildis', 6920+i, ton=.0, dikis=.8)]]
    O += kolla(yari('asker', t, 210, 330, 1.9, True, bak=-.3+.5*math.sin(t*2.1), kas=-.5), uzan((336, 580), (560, 566), 'gri', (124, 116, 80), 130, elo=2.3, tut=.95, manset='agac', ton=.08)+fener(576, 626, 1.3, 30))
    ge = ara(t, bc-.7, bc)*(1-ara(t, sz('J10', 'dostunun')-.5, sz('J10', 'dostunun')+.1))                 # ikinci asker feneri bacanın içine uzatır
    if ge > 0: AS = yari('asker', t+2, 1560+500*(1-ge), 420, 1.75, bak=-.9, kas=-.4, egik=.06); O += AS+kolla(AS, uzan((1446+500*(1-ge), 650), (1226+500*(1-ge), 752+6*math.sin(t*3)), 'gri', (120, 112, 78), 60, elo=2.2, tut=.95, manset='agac', ton=.08))[len(AS):]+T(fener(0, 0, 1.2, 60), tasi(1204+500*(1-ge), 806+6*math.sin(t*3))@don(.22+.05*math.sin(t*2.3)))
    # yan ev
    O += pencereler((2700,), 420, 190, 320)+[Parca(kutu(1890, 330, 400, 530), 'kara', 6940, ton=-.3, dikis=1.1)]+[Parca(egri([(1890, 330), (1950, 420), (1910, 560), (1960, 700), (1900, 862), (1860, 862), (1860, 330)], n=5), 'malakit', 6941, ton=-.2, dikis=1.), Parca(egri([(2290, 330), (2236, 440), (2280, 580), (2230, 720), (2286, 862), (2320, 862), (2320, 330)], n=5), 'malakit', 6942, ton=-.2, dikis=1.)]
    O += [Parca(kutu(2040, 862-262*.72, 170, 262*.72), 'gri', 6943, ton=-.25, dikis=1.)]; O += tasin(oturan('mik', t, (((-90, 220), (-150, 280), .7), ((-90, 230), (-160, 290), .7)), egik=.16, bak=-.7*math.sin(t*1.7), kas=.5, ton=.06), 2110, 862-612*.72, .72); return O+masa(2620, 800, 420, 180, 'kizil', 9)+mum(2620, 800, 120, t, 5)
def kagit_p(x, y, a): return uygula(tasi(x, y)@don(a), kutu(-44, -30, 88, 60))
ekle(b('J10', -.6), s_arama, 1.4, sinir=(-38, -38, 2980, 1118), kam=[(b('J10'), 760, 560, 1.0), (sz('J10', 'sandıklarını')+.5, 620, 640, 1.3), (sz('J10', 'bacasını')+.7, 1100, 580, 1.15), (sz('J10', 'Bulamadılar')+.4, 1120, 600, 1.3), (sz('J10', 'dostunun')+.4, 2060, 560, 1.15), (s('J10', .8), 2080, 620, 1.6)])
def s_haber(t):
    a = b('J11'); O = duvar(-60, -60, 1980, 1140, 'malakit', 260, 124, 391, -.5)+[Parca(egri([(380, -60), (330, 300), (420, 620), (340, 1180), (1580, 1180), (1500, 700), (1600, 340), (1520, -60)], n=7, sert=(0, 3, 4, 7)), 'kara', 6950, ton=-.35, dikis=1.2)]; u = ss((t-a+.2)/1.5); al = ara(t, sz('J11', 'geldi')+.1, sz('J11', 'geldi')+.8); kc = sz('J11', 'Mezarları')-.1; v = ara(t, kc, kc+.8)
    O += [isik_(A((1500, 380), (1600, 360), (1600, 700), (1500, 690)), .7*u, 'altin', .3)]; zx = 1700-620*u-60*al; O += T(zarf(), tasi(zx, 500+20*al)@don(-.06-.08*al)@olc(.86))
    O += T(muhur(56, 80), tasi(zx, 520+20*al)) if 0 else []; O += uzan((-240, 1060), (850-260*(1-ara(t, a+.4, a+1.4))-60*al, 560+20*al), 'kara', (190, 176, 118), 60, elo=3.1, tut=.95*al, manset='gri', ton=.16, ten='ten2')
    if v > 0: O += T(keski(2.3), tasi(980, 940+300*(1-v))@don(.9)@tasi(0, 60))+uzan((260, 1400), (1060, 900+300*(1-v)), 'kara', (190, 176, 118), 60, elo=3.1, tut=.95, manset='gri', ton=.12, ten='ten2')
    return O
ekle(b('J11', -.7), s_haber, 1.4, kam=[(b('J11'), 1080, 540, 1.12), (sz('J11', 'geldi'), 960, 540, 1.05), (sz('J11', 'Mezarları')+.5, 960, 660, 1.12), (s('J11', .6), 940, 680, 1.2)])
# --- defter 5
def df_mik(): return goze(tam('mik'), 4, .90, -6)
def lahit(x, y, k=1., s=0): return T([Parca(A((-130, 0), (130, 0), (112, 86), (-112, 86)), 'kalsedon', 6960+s, .1, .8, -.05, (.2, .45, .15), dikis=1.), Parca(kutu(-140, 82, 280, 22), 'fildis', 6961+s, ton=-.12, dikis=.9), Parca(egri([(-142, 0), (-130, -26), (-60, -52), (0, -58), (60, -52), (130, -26), (142, 0)], n=6, sert=(0, 6)), 'fildis', 6962+s, ton=.04, yon=(1.57, .4, .2), dikis=1.), Parca(serit([(-96, 26), (96, 26)], (6, 6), 4), 'boz', 6963+s, ton=-.1, dikis=.5), Parca(serit([(-90, 62), (90, 62)], (6, 6), 4), 'boz', 6964+s, ton=-.1, dikis=.5)], tasi(x, y)@olc(k))
def df_mezar(): return lahit(goz_yer(4), 684, .66)
def sutun5(): return df_mik()+df_mezar()+acan(4, 'klem')+ad_yaz(4, 'MICHELANGELO', boy=40)
def s_d5(t):
    c = b('J12'); v = kon(t, c-.05, .5); f = kon(t, sz('J12', 'mezar')-.25, .55); O = taban(5)+sutun3()+sutun4()+(dus(df_mik(), v, -60) if v > 0 else bos_(4)); return O+dus(df_mezar(), f, -160)+acan(4, 'klem')+gorun(ad_yaz(4, 'MICHELANGELO', boy=40), ara(t, c+.2, c+.7))
ekle(b('J12', -.8), s_d5, 1.5, sinir=SD, kam=[(b('J12'), 2200, 440, 1.2), (sz('J12', 'mezar')-.2, 2300, 556, 1.06), (s('J12', .4), 2320, 566, 1.0)])
# --- iki kardeş, bir kaide
_mez = duvar(-60, -60, 1980, 900, 'fildis', 280, 130, 395, -.42)+doseme(900, 1140, 960, 640, 'gri', 'fildis', 3, 16, 330, 396, -.35)+[Parca(kemer(960, 900, 1180, 860, .0), 'gri', 6980, .1, 1., -.18, dikis=1.), Parca(kemer(960, 900, 1080, 800, .0), 'karanlik', 6981, .1, 1., -.02, dikis=1.)]
def s_kaide(t):
    u = ara(t, sz('J13', "Lorenzo'yla")-.3, sz('J13', 'küçük')+.4); O = list(_mez); I = lambda kim, q, v: etiket([p.kop(a=p.a*v) for p in mermer( T(boyun()+T(govde('kara', None, 1.), olc(1, .8, 0, 80))+bas_(kim), tasi(960+q*158, 420)@olc(q*-1.55*-1 if q > 0 else 1.55, 1.55)@olc(-1 if q > 0 else 1, 1) if 0 else tasi(960+q*158, 420)@olc(-1.55 if q > 0 else 1.55, 1.55)), .06)], f'M|bust|{kim}')
    O += I('lorenzo', -1, u)+I('kardes', 1, ara(t, sz('J13', 'küçük')-.1, sz('J13', 'kardeşi')+.4)); O += [Parca(kutu(520, 720, 880, 190), 'gri', 6985, .1, .9, -.02, (.2, .4, .12), dikis=1.1), Parca(kutu(490, 690, 940, 40), 'fildis', 6986, ton=.02, dikis=1.), Parca(kutu(490, 896, 940, 40), 'fildis', 6987, ton=-.08, dikis=1.)]
    if t < sz('J13', 'bitiremedi')+.8: v = 1-ara(t, sz('J13', 'bitiremedi'), sz('J13', 'bitiremedi')+.8); O += gorun(T(keski(1.6), tasi(820, 690)@don(1.4)@tasi(0, 0))+T(tokmak(1.3), tasi(1180, 660)@don(1.57)), v)
    return O
ekle(b('J13', -.75), s_kaide, 1.7, kam=[(b('J13'), 960, 760, 1.4), (sz('J13', 'bitiremedi'), 960, 720, 1.35), (sz('J13', 'kardeşi'), 960, 560, 1.1), (s('J13', .8), 960, 520, 1.05)])
