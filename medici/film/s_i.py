"""I: Fatih'in oğlu. 1481–1489"""
from canli import *; from figur import _p; from esya import _kanat
from s_ab import golge
from s_c import _salon, pencereler, nokta, bos_, acan, kese
from s_d import iplik
from s_h import taban, df_katil, df_medal, fatih_madalya, SD
from s_ef import muhur, sutunlar, _cd
def sutun3(): return df_katil()+df_medal()+acan(2, 'fatih')+ad_yaz(2, 'KATİL')
# --- boş kavuk, iki oğul
def yastik(x, y, w=420, tas='kizil'): return [_p([(x-w/2, y), (x-w/2-14, y+46), (x-w/2+6, y+92), (x, y+104), (x+w/2-6, y+92), (x+w/2+14, y+46), (x+w/2, y), (x, y-10)], tas, 5900, -.05, (1.57, .5, .2), n=7, dikis=1.)]+[Parca(daire(x+q*(w/2+4), y+46, 16), 'altin', 5901+q, dikis=.7) for q in (-1, 1)]
def s_ogullar(t):
    a = b('I01'); fo = sz('I01', 'öldü')-.2; sa = sz('I01', 'savaştı')-.2; v = ara(t, sz('I01', 'İki')-.4, sz('I01', 'oğlu')+.2); O = list(_cd)+[Parca(kutu(660, 700, 600, 500), 'agac', 40, ton=-.3, dikis=1.1), Parca(kutu(630, 676, 660, 40), 'altin', 41, ton=-.2, dikis=1.)]+yastik(960, 600)
    ka = ad_(kavuk(), 'yelken', ('kalsedon',)); O += T(ka, tasi(955, 640)@olc(2.05)); cek = 26*math.sin((t-sa)*7)*ara(t, sa-.1, sa+.3)
    if v > 0:
        for kim, x, q, rn in (('cem', 330, True, 'turkuaz'), ('buyuk', 1590, False, 'malakit')):
            sg = 1 if q else -1; O += yari(kim, t, x-sg*420*(1-v), 380, 2.0, q, kas=-.7*ara(t, sa-.4, sa), agiz=.25*ara(t, sa-.2, sa+.2)); O += T(kol((-470, 330), (-280, 230), (-60, 30), rn, (150, 140, 96), elo=2.6, tut=.3+.5*ara(t, sa-.5, sa), manset='altin'), tasi(960-sg*(230-20*ara(t, sa-.5, sa))-sg*420*(1-v)+cek*.4, 520)@olc(sg, 1))
    return O
ekle(b('I01', -.75), s_ogullar, 1.6, kam=[(b('I01'), 960, 560, 1.5), (sz('I01', 'öldü')+.4, 960, 550, 1.45), (sz('I01', 'taht'), 960, 540, 1.0), (s('I01', -8.), 960, 540, 1.08)])
_rod = ufuk([('gok', .1), ('kalsedon', .1), ('mercan', -.05), ('siena', .1)], -20, 760, 291)+[_p([(-60, 860), (40, 700), (300, 610), (760, 600), (1010, 700), (1110, 860)], 'malakit', 292, -.2, (1.57, .4, .1), n=8, dikis=1.)]
def _rodos():
    O = list(_rod); D = lambda x, y, w, h, s: [Parca(kutu(x-w/2, y-h, w, h), 'siena', s, .1, .9, -.22, (.05, .5, .15), dikis=1.)]+[Parca(kutu(x-w/2-10, y-h-34, w+20, 40), 'siena', s+1, ton=-.10, dikis=1.)]+[Parca(kutu(x-w/2-8+i*(w-8)/4, y-h-60, 26, 28), 'siena', s+2+i, ton=-.12, dikis=.8) for i in range(5)]
    return O+D(130, 850, 150, 420, 5910)+D(870, 850, 170, 440, 5930)+[Parca(kutu(130, 520, 700, 340), 'siena', 5950, .1, 1.1, -.30, dikis=1.)]+[Parca(kutu(150+i*74, 494, 40, 30), 'siena', 5951+i, ton=-.2, dikis=.8) for i in range(9)]+[_p([(-60, 850), (500, 836), (1140, 850), (1240, 930), (-60, 940)], 'boz', 5970, -.2, (1.57, .3, .1), n=7, dikis=1.)]
_rd = _rodos(); _rd = _rd[:len(_rod)-1]+dalga(0., 690, 960, 6)+_rd[len(_rod)-1:]; RX, RY = 500, 852
def s_rodos(t):
    a = sz('I01', 'Kaybeden'); u = ss((t-a+.6)/2.6); gi = sz('I01', 'şövalyelerine')-.3; w = ss((t-gi)/1.7); ka = sz('I01', 'Bırakmadılar')-.35; ac = ara(t, gi-.6, gi+.3)*(1-ss((t-ka)/.55)); O = list(_rd)+kapi(RX, RY, 190, 280, ac, ac, 1., s=6200, kton=-.1)+(kapi_isigi(RX, RY, 190, ac*.6, 60, 1.) if ac > .02 else [])
    k = .34-.02*w; x = 1200-(1200-RX)*w; C_ = tasin(tam('cem', t*1.2, 1. if 0 < w < 1 else 0.), x, 888-24*w-738*k, k); ic = 1-ara(t, ka-1.2, ka-.4); ic = max(ic, .0)
    if w > 0: O += gorun(C_, ic)
    O += dalga(t, 905, 1140, 4); O += T(gemi(.95)+(T(tam('cem', t), tasi(66, -236)@olc(.25)) if w <= 0 else []), tasi(2050-690*u, 960+6*math.sin(t*1.6))); return O
ekle(sz('I01', 'Kaybeden')-.55, s_rodos, 1.5, kam=[(sz('I01', 'Cem'), 1330, 700, 1.35), (sz('I01', 'geçip')+.3, 1180, 680, 1.2), (sz('I01', 'sığındı'), 760, 700, 1.4), (sz('I01', 'gidersin'), 600, 720, 1.6), (s('I01', .6), RX, 730, 2.0)])
isim(sz('I01', 'Cem')-.1, sz('I01', 'geçip')+.6, 'CEM SULTAN')
# --- dört zarf, sonra tersten yazılan
KP = (960, 800)
_sv = duvar(-60, -60, 1980, 800, 'siena', 250, 116, 301, -.42)+doseme(800, 1140, 960, 560, 'gri', 'boz', 3, 16, 360, 302, -.38)
def pul_zarf(kim, w=620, h=400, s=0, ters=False):
    from s_g import pul
    return zarf(w, h, None)+T(pul(A(0, h*.10), bas_(kim) if not ters else T(bas_(kim), don(math.pi)), 92, {'papa': 'kizil', 'kral': 'yesil', 'kral2': 'lapis', 'misir': 'porfir', 'buyuk': 'malakit'}[kim], s), np.eye(3))
IZ = [('papa', 'Papa', (-420, 300), (560, 850), -.16), ('kral', 'Macar', (960, -420), (800, 930), .06), ('kral2', 'Napoli', (2350, 300), (1340, 850), .14), ('misir', 'Mısır', (2350, 900), (1140, 950), -.05)]
def s_mektuplar(t):
    a = b('I02'); O = list(_sv); vr = [sz('I02', w)+.30 for _, w, *_ in IZ]; vu = sum(3*math.exp(-((t-x)/.05)**2) for x in vr); O += T(kapi(*KP, 400, 640, 0, 0, 1., s=6200, kton=-.1), tasi(vu, 0))+kapi_isigi(*KP, 400, .12, 300, 1.)
    di = ara(t, sz('I02', 'beyler')-.2, sz('I02', 'düştü')); O += [Parca(kutu(860, 330, 200, 64), 'kara', 62, ton=-.4, dikis=1.)]+kafes(960, 394, 200, 64, 6, s=80)
    gz = kirp(T(golge(bas_('cem', bak=.0), .35), tasi(965, 372)@olc(1.15)), kutu(862, 332, 196, 60)); O += gz+kafes(960, 394, 200, 64, 6, s=80)
    for i, (kim, w, P0, P1, r) in enumerate(IZ):
        v = ss((t-sz('I02', w)+.35)/.7)
        if v <= 0: continue
        j = di*26*math.sin(t*9+i*2.1); P = A(*P0)*(1-v)+A(*P1)*v+A(j+di*(960-P1[0])*.25, j*.3); O += T(pul_zarf(kim, s=20*i), tasi(*P)@don(r+(1-v)*.6+di*.25*math.sin(t*8+i*1.7))@olc(.60, .52))
    if t > b('I03', -.7):
        g = sz('I03', 'tersinden')-.9; v = ss((t-g)/1.1); do_ = sz('I03', 'içinden')-.2; r = R(6); pr = ara(t, do_, s('I03', -1.2)); OO = []
        for j in range(5):
            for i in range(17-j): v2 = (pr*1.05-(j*17+i*1.0)/85)*9; X = 960-(17-j)*29+i*58+r.random()*8; OO += [p for p in dus(yatik(X, 1030-j*36, 36, s=600+j*40+i*3), v2, -430)] if v2 > 0 else []
        for j in range(5, 8):
            for i in range(17-j): v2 = (pr*1.05-(j*13+i*1.0)/118)*9; X = 960-(17-j)*29+i*58; OO += dus(yatik(X, 1030-j*36, 36, s=800+j*40+i*3), v2, -430) if v2 > 0 else []
        sal = .04*math.sin(t*9)*(0 < pr < 1); Z_ = T(T(pul_zarf('buyuk', s=90, ters=True), don(math.pi)), tasi(960, -300+560*v)@don(sal)@olc(.80)); O += OO+Z_
        if 0 < pr < 1: O += [p for q in range(9) for u in [((t*1.6+q/9) % 1)] for p in sikke(960+(q % 5-2)*52*(1+u*1.6), 420+560*u*u, 26, s=900+q*2, yuz_=False)]
    return O
ekle(b('I02', -.75), s_mektuplar, 1.6, kam=[(b('I02'), 960, 560, 1.12), (sz('I02', 'Papa'), 900, 640, 1.0), (sz('I02', 'raporunda'), 960, 640, 1.0), (sz('I02', 'düştü'), 960, 720, 1.2), (b('I03', .4), 960, 560, 1.0), (sz('I03', 'altın'), 960, 600, 1.05), (sz('I03', 'Orada'), 960, 620, 1.12), (s('I03', .5), 960, 600, 1.25)])
# --- Lorenzo araya girer
def s_araya(t):
    a = b('I04'); L0 = sz('I04', "Lorenzo'nun")-.2; O = list(_salon)+pencereler((560, 1360), 420, 200, 340); v = ara(t, L0-.3, L0+.5); O += yari('papa', t, 250, 410, 1.8, True, agiz=.6*konusur(t, 'I04')*(t < L0))+yari('kral3', t, 1680, 410, 1.8, bak=-.2)
    u1 = ss((t-L0-.7)/1.6); u2 = ss((t-L0-1.1)/1.6); O += gorun(yari('lorenzo', t, 960, 400+120*(1-v), 2.05, bak=-.2, ters=t > L0+1.05), v)
    if v > 0: O += T(zarf(), tasi(870-420*u1, 860-170*math.sin(math.pi*u1)-60*u1)@don(-.1)@olc(.34))+T(zarf(620, 400, 'altin'), tasi(1090+400*u2, 860-170*math.sin(math.pi*u2)-60*u2)@don(.1)@olc(.34))
    return O
ekle(b('I04', -.7), s_araya, 1.5, kam=[(b('I04'), 760, 540, 1.1), (sz('I04', 'istedi'), 860, 540, 1.05), (sz('I04', "Lorenzo'nun")+.5, 960, 540, 1.2), (s('I04', .5), 960, 560, 1.05)])
# --- iki oğul, iki kapı
def s_iki_ogul(t):
    a = b('I05'); k0 = sz('I05', 'kardinal')-.5; u = otur((t-k0)/.8); g = sz('I05', 'Dört')-.2; w = ss((t-g-.5)/2.6); by = sz('I05', 'Aynı')-.2; O = duvar(-60, -60, 1980, 880, 'porfir', 250, 116, 311, -.55)+doseme(880, 1140, 960, 620, 'gri', 'karanlik', 3, 18, 330, 312, -.35)
    O += kapi(480, 880, 460, 700, 1, 1, 1., s=6300, kton=-.1, icton=.0)+kapi(1440, 880, 460, 700, ara(t, g, g+.7), ara(t, g, g+.7), 1., ufuk([('gok', .1), ('kalsedon', .1), ('siena', .1)], 100, 900, 313)+[q for i in range(4) for q in ev(1230+i*110, 880, 96, 190+(i*47) % 130, 6400+i*20, ['siena', 'mercan', 'fildis'][i % 3], ton=-.1)], s=6330, kton=-.1)
    O += tasin(tam('cocukleo', t, kollar=[((-40, 250), (-90, 300), .3), ((-50, 250), (-96, 306), .3)], bk=yuz_k(t, 'cocukleo', bak=-.6*(1-u), kas=.5*(1-u))), 480, 1010-738*.62, .62, True)
    if t > k0-.05: O += T(sapka(1.25), tasi(478, 1010-738*.62-34-250*(1-u)))
    if w > 0: O += T(atli('cem', t, 1. if w < 1 else 0., 'fildis', -.15), tasi(2150-690*w, 1050)@olc(.62))
    q = ara(t, by, sz('I05', 'mıydı')); br = ara(t, sz('I05', 'Belgesi')-.1, sz('I05', 'yok')+.5)
    if q > 0:
        C = egri([(560, 520), (960, 400), (1360, 520)], False, 16); n = 22
        for i in range(n): 
            if i/n < q: c0, c1 = C[int((i+.15)/n*(len(C)-1))], C[int((i+.8)/n*(len(C)-1))]; e = ((i*7) % n)/n; O += [Parca(serit([c0, c1], 8, 2), 'altin', 5990+i, ton=.15, dikis=.6, a=1-ara(br, e*.6, e*.6+.4)).t(tasi(0, 260*ara(br, e*.6, e*.6+.4)**2))]
    return O
ekle(b('I05', -.75), s_iki_ogul, 1.6, kam=[(b('I05'), 640, 560, 1.2), (sz('I05', 'kardinal'), 480, 580, 1.55), (sz('I05', 'yaptı')+.2, 480, 580, 1.6), (sz('I05', "Fatih'in"), 1300, 600, 1.2), (sz('I05', 'girdi')+.2, 1380, 620, 1.35), (sz('I05', 'pazarlığın'), 960, 560, 1.0), (s('I05', .5), 960, 540, 1.05)])
# --- diz çökmedi
def s_cem_papa(t):
    a = b('I06'); m = sz('I06', 'babasının')-.3; u = ss((t-m)/1.1); y = sz('I06', 'Tıpkısıydı')-.4; w = ss((t-y)/.8); O = list(_salon)+pencereler((960,), 380, 200, 320); O += [Parca(kutu(1300, 900, 520, 60), 'fildis', 45, ton=-.2, dikis=1.), Parca(kutu(1240, 956, 640, 60), 'fildis', 46, ton=-.25, dikis=1.)]
    O += gorun(tasin(sandalye(1.2, 3), 1560, 900)+tasin(oturan('papa', t, kas=.6*ara(t, a+1., a+1.6), bak=-.1), 1560, 900-612*.80, .80), 1)
    O += yari('cem', t, 600+0*w, 420, 2.3, True, bak=-.2, kas=-.15)
    if u > 0: M = T(fatih_madalya(250), olc(-1, 1)); O += T(M, tasi(1300-190*w+700*(1-u), 440))
    return O
ekle(b('I06', -.7), s_cem_papa, 1.5, kam=[(b('I06'), 1000, 560, 1.0), (sz('I06', 'çökmedi'), 860, 540, 1.08), (sz('I06', 'yüzünü'), 920, 480, 1.22), (s('I06', .6), 850, 450, 1.42)])
# --- defter 4 ve dönüş
def df_cem(): return kirp(oyuk(uygula(tasi(goz_yer(3)+14, 268)@olc(.88), siluet(tam('cem'))), kenar=.6, ad='bosluk3'), goz_ic(3))
def df_yigin(u=1.):
    x = goz_yer(3); O = []; r = R(12)
    for i in range(int(46*u)): j = i//9; q = i % 9; O += yatik(x-104+q*26+(j % 2)*13, 742-j*20, 21, s=i*3)
    return O+[p for i in range(int(12*ara(u, .5, 1))) for p in yatik(x-150+i*27, 772+(i*7 % 3)*12, 21, s=300+i*3)]
def sutun4(u=1.): return df_cem()+acan(3, 'papa')+df_yigin(u)+ad_yaz(3, 'CEM')
def s_d4(t):
    c = b('I07'); v = kon(t, c-.1, .5); pr = ara(t, sz('I07', 'Oğlu'), sz('I07', 'ödüyordu')+.3); O = taban(3+(v > 0))+sutun3(); return O+(dus(df_cem(), v, -60) if v > 0 else [])+acan(3, 'papa')+df_yigin(pr)+gorun(ad_yaz(3, 'CEM'), ara(t, c, c+.5))
ekle(b('I07', -.8), s_d4, 1.6, sinir=SD, kam=[(b('I07'), 1580, 470, 1.15), (sz('I07', 'Oğlu')-.3, 1800, 540, 1.12), (sz('I07', 'ödüyordu')+.4, 1830, 566, 1.0)])
def s_tabut(t):
    a = sz('I07', 'Cem'); u = (t-a+.6)/4.5; O = ufuk([('gece', .05), ('porfir', .0), ('mercan', -.2), ('siena', -.1)], -20, 720, 321)+dalga(t, 690, 1140, 7); G_ = gemi(1.5, .8, arma='kara')
    TB = [Parca(A((-150, 0), (150, 0), (132, -66), (-132, -66)), 'agac', 6000, .1, .8, .05, (1.57, .4, .1), dikis=1.), Parca(A((-132, -66), (132, -66), (104, -96), (-104, -96)), 'yesil', 6001, ton=-.1, dikis=.9)]+T(ad_(kavuk('fildis', 'turkuaz'), 'k'), tasi(-112, -86)@olc(.46)); return O+T(G_[:11]+G_[11:]+T(TB, tasi(30, -92)@olc(1.25)), tasi(1500-760*u, 900+8*math.sin(t*1.4))@don(.015*math.sin(t*1.1)))
ekle(sz('I07', 'Cem')-.45, s_tabut, 1.3, kam=[(sz('I07', 'memleketine'), 1120, 640, 1.2), (s('I07', .6), 960, 620, 1.35)])
# --- akraba olmak
def s_akraba(t):
    a = b('I08'); v = ara(t, sz('I08', 'kızını')-.5, sz('I08', 'oğluna')); de = ara(t, sz('I08', 'Dedesi')-.2, sz('I08', 'Dedesi')+.5)*(1-ara(t, sz('I08', 'Torunu')-.1, sz('I08', 'Torunu')+.5)); ak = sz('I08', 'akraba')-.3; O = list(_salon)+pencereler((960,), 400, 220, 340)
    O += yari('lorenzo', t, 260, 390, 2.0, True, agiz=.0, bak=-.1)+yari('papa', t, 1660, 390, 2.0, bak=-.1, kas=.7*ara(t, sz('I08', 'Evet')-.2, sz('I08', 'oğlu')))
    if de > 0: O += gorun(masa(960, 960, 760, 200, 'malakit', 41)+[p for i in range(7) for p in yigin(720+i*80, 938, 4+(i*3) % 6, 28, s=i*30)], de)+[p.kop(a=p.a*de) for p in iplik((620, 720), (900, 930), 1, 40, 12, 5)+iplik((1300, 720), (1020, 930), 1, 40, 12, 6)]
    y = 690; O += iplik((430, 760), (960-0, y), v, 70, 12, 0)+iplik((1490, 760), (960, y), v, 70, 12, 1)
    if v > 0: O += T(kol((-600, 560), (-330, 330), (-52, 10), 'mercan', (130, 118, 80), elo=2.5, tut=.65, manset='altin', ton=.08), tasi(936-380*(1-v), y))+T(kol((-600, 560), (-330, 330), (-52, 10), 'porfir', (136, 122, 84), elo=2.6, tut=.4, manset='fildis', ton=.06), tasi(984+380*(1-v), y+6)@olc(-1, 1))
    w = otur((t-ak)/.7); return O+(T(sapka(1.0), tasi(960, y-96-300*(1-w))) if t > ak else [])
ekle(b('I08', -.75), s_akraba, 1.6, kam=[(b('I08'), 780, 560, 1.08), (sz('I08', 'Evet'), 1180, 540, 1.2), (sz('I08', 'Dedesi')+.3, 960, 640, 1.05), (sz('I08', 'bulmuştu'), 960, 600, 1.25), (s('I08', .6), 960, 600, 1.6)])
