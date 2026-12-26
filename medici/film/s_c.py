"""C: Bin florin. Cosimo, 1433."""
from canli import *; from figur import _p
_salon = duvar(-60, -60, 1980, 720, 'siena', 260, 120, 11, -.62)+doseme(720, 1130, 960, 520, 'fildis', 'tugla', 6, 16, 330, 12, -.42)
_psalon = duvar(-60, -60, 1980, 720, 'kizil', 360, 156, 12, -.50)+[Parca(kutu(-60, 96, 2040, 14), 'altin', 900, ton=-.35, dikis=.7), Parca(kutu(-60, 640, 2040, 80), 'fildis', 901, .1, 1., -.38, (1.57, .3, .1), dikis=.9)]+doseme(720, 1130, 960, 520, 'fildis', 'gri', 6, 16, 330, 13, -.36)     # papanın salonu
_ksalon = duvar(-60, -60, 1980, 720, 'gri', 230, 112, 14, -.52)+doseme(720, 1130, 960, 520, 'gri', 'karanlik', 6, 16, 330, 15, -.30)      # asker odası
def pencereler(X, y, w=150, h=300, gun=0.): return [p for x in X for p in [Parca(kemer(x, y+10, w+34, h+30, .4), 'fildis', 3+x, ton=-.35, dikis=.9), Parca(kemer(x, y, w, h, .4), 'gok', 4+x, ton=-.1+gun, dikis=.8), Parca(kutu(x-4, y-h+8, 8, h-8), 'fildis', 5+x, ton=-.4, dikis=.5)]]
_flo = floransa(); _DAM = [(120+i*118, 300+46*math.sin(i*1.9)) for i in range(16)]
_flo33 = floransa(yarim_=True)
def s_sehir(t): return _flo33
ekle(B['C']+.15, s_sehir, 2.2, kam=[(B['C'], 960, 540, 1.0), (b('C01', 1.2), 960, 540, 1.02), (sz('C01', 'Bu')+.3, 1330, 640, 1.9), (sz('C01', 'Yöneticilerin'), 1325, 800, 4.2)])
kunye(b('C01', -.4), b('C01', 2.9), '1433, Floransa', 210)
# --- torba: seçilen oturur, kalkar
KIS = ['rakip', 'usta', 'gardiyan', 'bellini', 'yonetici']; RNK = ['lapis', 'yesil', 'mercan', 'porfir', 'malakit']
def cektir(t, t0, hx, hy, i, tb=(960, 610)):
    """torbadan çıkan pusula kavis çizip yerine varır; (parça, varış 0..1)"""
    u = ara(t, t0, t0+.75); x = tb[0]+(hx-tb[0])*u; y = tb[1]+(hy-tb[1])*u-260*math.sin(math.pi*u)*(1-.4*u); return T(pusula(110, 44, i), tasi(x, y)@don(-.5+1.0*u+.2*math.sin(t*6))) if 0 < u < 1 else [], ara(t, t0+.7, t0+1.05)
def s_torba(t):
    O = list(_salon)+pencereler((300, 960, 1620), 400); arka, on = torba(960, 1010, 1.15, 1.); t1 = sz('C01', 'torbadan'); X = [250, 560, 1360, 1670]
    al = sz('C01', 'oturuyor'); ka = sz('C01', 'kalkıyor')
    for i, x in enumerate(X):
        O += tasin(sandalye(.8, i*10), x, 900, 1., ters=x < 960)
        a = t1+.1+i*.42; u = ara(t, a+.7, a+1.1); q = 1-ara(t, ka-.1+i*.14, ka+.45+i*.14); c = ka+.75+i*.28; w = ara(t, c, c+.45)
        if u*q > 0: O += T(oturan(KIS[i], t, renk=RNK[i], ton=-.1), tasi(x, 900-612*.8-(1-u)*150-(1-q)*130)@olc(-.8 if x < 960 else .8, .8)) if u*q > .99 else gorun(T(oturan(KIS[i], t, renk=RNK[i], ton=-.1), tasi(x, 900-612*.8-(1-u)*150-(1-q)*190)@olc(-.8 if x < 960 else .8, .8)), u*q)
        if w > 0: j = (i+2) % 5; O += gorun(T(oturan(['halk', 'rahip', 'mik', 'duk', 'cocukleo'][i], t, renk=RNK[j], ton=-.15), tasi(x, 900-612*.8-(1-w)*150)@olc(-.8 if x < 960 else .8, .8)), w)
    O += arka
    for i, x in enumerate(X): O += cektir(t, t1+.1+i*.42, x, 560, i)[0]+cektir(t, ka+.2+i*.28, x, 560, i+5)[0]
    return O+on
ekle(sz('C01', 'Yöneticilerin')-.35, s_torba, 1.3, 'dal', pen=kemer(1330-10.2, 880, 44*1.02, 78*1.02), kam=[(sz('C01', 'Yöneticilerin'), 960, 660, 1.25), (sz('C01', 'Seçilen'), 960, 600, 1.0), (s('C01', .5), 960, 600, 1.06)])
# --- masa ve altın çizgiler
def cati_sirasi(kay=0., s=2000): return [p for i, (x, y) in enumerate(_DAM) for p in ev(x-50+kay*(880-x)*.55, y+150+kay*(560-y)*.35, 88, 96+30*(i % 3), s+i*20, ['siena', 'paesina', 'tugla', 'fildis'][i % 4], ton=-.30, isik=True)]
def cizgiler(t, a, kay=0., tit=0.):
    O = []
    for i, (x, y) in enumerate(_DAM):
        u = ara(t, a+i*.07, a+i*.07+.8); 
        if u <= 0: continue
        P0 = A(880, 742); P1 = A(x-6+kay*(880-x)*.55, y+140+kay*(560-y)*.35); sar = (60-52*tit)*math.sin(i*1.3+1); m = (P0+P1)/2+A(0, abs(sar)+4*tit*math.sin(t*31+i)); C = egri([P0, m, P0+(P1-P0)*1.0], False, 12); O.append(Parca(serit(C[:max(3, int(len(C)*u))], 5, 0), 'altin', 1500+i, ton=.15, dikis=.5))
    return O
def s_masa(t):
    a = b('C02'); kay = ara(t, b('C05', 2.0), s('C05', .3)); tit = ara(t, b('C05', .6), b('C05', 2.)); O = ufuk([('gece', .0), ('porfir', .02), ('mercan', -.18), ('siena', -.05)], -20, 520, 13)+[_p([(-60, 560), (300, 470), (800, 520), (1300, 460), (1980, 520), (1980, 900), (-60, 900)], 'yesil', 14, -.35, (1.57, .4, .1), n=8, dikis=.9)]
    O += cati_sirasi(kay)+duvar(-60, 720, 1980, 1140, 'porfir', 260, 110, 15, -.55)
    if t > b('C05', -2): O += [Parca(kutu(-60, -60, 2040, 780), 'kara', 2, ton=-.5, dikis=0, a=.35*tit, parla=0)]
    O += cizgiler(t, sz('C02', 'herkesin'), kay, tit)
    q = ara(t, sz('C02', 'müşterisi')-.6, sz('C02', 'müşterisi')+.5)*(1-ara(t, b('C05', -1), b('C05')))
    if q > 0: C = egri([(880, 742), (620, 640), (330, 470)], False, 14); O += [Parca(serit(C[:max(3, int(len(C)*q))], 15, 0), 'altin', 1540, ton=.2, dikis=.8)]+dus(T(uctac(1.45), tasi(300, 460)), kon(t, sz('C02', 'papalık')-.35), -160)
    O += masa(860, 800, 900, 300, 'malakit', 1)+[p for i, (x, n) in enumerate([(640, 7), (700, 12), (760, 5), (980, 9), (1040, 4)]) for p in yigin(x, 782, n, 26, s=i*40)]
    if t > b('C05', -1.5):    # rakipler hesap yapıyor
        r = ara(t, b('C05', -.6), b('C05', .6)); O += yari('rakip', t, 210-300*(1-r), 560, 1.9, True, agiz=konusur(t, 'C05'), kas=-.6, bak=.3)
    bakis = -.8*ara(t, b('C02', 1.), b('C02', 1.6))*(1-ara(t, sz('C02', 'müşterisi'), sz('C02', 'müşterisi')+.5)); say = 14*math.sin(t*3.1)*(1 if t < b('C05', -1) else .3)
    return O+tasin(tam('cosimo', t, kollar=[((-70, 236), (-176+say, 268-abs(say)*.6), .8), ((-90, 226), (-196-say, 250), .5)], bk=yuz_k(t, 'cosimo', bak=bakis), egik=.05), 1390, 330+nefes(t), 1.0)
ekle(b('C02', -.75), s_masa, 1.7, kam=[(b('C02'), 960, 600, 1.0), (sz('C02', 'Adı'), 1060, 560, 1.14), (sz('C02', 'müşterisi')-.8, 1000, 560, 1.1), (s('C02', .4), 860, 560, 1.06)])
isim(sz('C02', 'Cosimo')-.1, s('C02', -.7), 'COSIMO')
# --- harita: altın mektuba döner
_h = Har(6.4, 47.3, 54); LON, ROM, BRU, PAR, BAR, KOL = [_h.B(*p) for p in ((-.1, 51.6), (12.5, 41.9), (3.2, 51.2), (2.3, 48.9), (-1.5, 43.6), (7., 51.)) ]; FLO = _h.B(11.25, 43.8)
YOL = [LON, _h.B(1.6, 50.2), _h.B(4.8, 47.5), _h.B(7.2, 45.4), _h.B(10., 44.), ROM]
def kese(x, y, k=1., s=0): a, o = torba(0, 0, .36*k, .35, s, 'agac', .02); return T(o+sikke(0, -46*k, 20*k, s=s), tasi(x, y))
def nokta(P, s=0): return [Parca(daire(*P, 15), 'kara', 60+s, dikis=.8), Parca(daire(*P, 9), 'altin', 61+s, ton=.2, dikis=.5)]
def s_harita(t):
    O = _h.parca()+[p for i, P in enumerate((LON, ROM)) for p in nokta(P, i)]; a = b('C03')
    for i, P in enumerate((BRU, PAR, BAR, KOL)):
        O += nokta(P, 5+i); O += yol_tas([P, (P+ROM)/2+A(30*(-1)**i, -40), ROM], 'altin', ara(t, a+.2+i*.2, a+2.+i*.2), 6, ton=-.05)
        for k in range(4): u = (t-a-1.2-i*.2-k*.9)/2.4; O += sikke(*yolda([P, (P+ROM)/2+A(30*(-1)**i, -40), ROM], ss(u))[0], 15, s=i*10+k, yuz_=False) if 0 < u < 1 and t < sz('C03', 'Cosimo') else []
    ag = sz('C03', 'Altın'); O += yol_tas(YOL, 'kizil', ara(t, ag-.2, ag+1.2), 8, ton=-.1)
    ha = sz('C03', 'haydut'); u = .42*ara(t, ag, ha+1.)-.42*ara(t, sz('C03', 'Cosimo')-.2, sz('C03', 'Cosimo')+1.3)
    for i, v in enumerate((.36, .52, .66)): P, _ = yolda(YOL, v); O += dus(T(hancer(.42, i), tasi(P[0]+(-30 if i % 2 else 34), P[1]+18)@don(.5 if i % 2 else -.5)), kon(t, ha-.1+i*.16)*(1-ara(t, sz('C03', 'Cosimo'), sz('C03', 'Cosimo')+.8)) if t < sz('C03', 'Cosimo')+.8 else 0, -80)
    ya = sz('C03', 'yatırıyorsun'); ka = sz('C03', 'kâğıt'); go = sz('C03', "Roma'da")-.6; va = sz('C03', 'gösterip'); al = sz('C03', 'altınını'); P, an = yolda(YOL, u)
    if t < ka+.3: O += gorun(T(kese(0, 0, 1.5), tasi(P[0], P[1]+20+3*math.sin(t*7)*(u > .01))), ara(t, ag-.4, ag)*(1-ara(t, ka-.2, ka+.3)))
    if t > ka-.2:
        w = ss((t-go)/(va-go)); Q = LON*(1-w)+ROM*w+A(0, -300*math.sin(math.pi*w)); k = .22*otur((t-ka+.2)/.5)*(1+1.0*math.sin(math.pi*w)); yu = 1-ara(t, al-.2, al+.3); O += gorun(T(zarf(), tasi(Q[0], Q[1]-28)@don(.35*math.cos(math.pi*w)*(0 < w < 1)+.06*math.sin(t*5))@olc(k)), yu)
    if t > al-.2: O += dus(T(kese(0, 0, 1.9, 9), tasi(ROM[0], ROM[1]+26)), kon(t, al-.1), -60)
    return O
ekle(b('C03', -.8), s_harita, 1.7, kam=[(b('C03'), 960, 540, 1.0), (sz('C03', 'Altın'), 900, 500, 1.08), (sz('C03', 'Parayı')-.6, LON[0]+150, LON[1]+190, 1.55), (sz('C03', 'kâğıt')+.4, LON[0]+130, LON[1]+170, 1.62), (sz('C03', 'gösterip'), ROM[0]-90, ROM[1]-130, 1.35), (s('C03', .6), ROM[0]-60, ROM[1]-70, 1.6)])
yerde(sz('C03', 'Londra')-.3, sz('C03', "Roma'da")-.4, 'Londra', LON, 74); yerde(sz('C03', "Roma'da")-.1, s('C03', .3), 'Roma', ROM, 100)
# --- kapıyı açan verir
_dis = duvar(-60, -60, 1980, 900, 'paesina', 280, 128, 17, -.30)+doseme(900, 1140, 960, 640, 'gri', 'boz', 3, 16, 360, 18, -.35)
def s_guven(t):
    ac = ara(t, sz('C04', 'kapıyı')-.4, sz('C04', 'kapıyı')+.7); O = list(_dis)+kapi(960, 900, 430, 700, ac*.9, ac*.9, 1., kton=-.05)+kapi_isigi(960, 900, 430, ac*.8, 230, 1.)
    u = ara(t, b('C04', .4), b('C04', 2.4)); y = nefes(t); v = otur((t-sz('C04', 'veriyordu' if 0 else 'onu')+.3)/.8)
    if v > 0: O += T(kol((330, -40), (170, 60), (18, 40), 'kizil', (110, 100, 70), uz=1500, elo=2.1, tut=.35, manset='altin')+T(kese(0, 0, 1.7), tasi(-96, 40)), tasi(1010+(1-v)*220, 560+y))if v > .02 else []
    L = T(kol((-420, 150), (-230, 130), (-70, 40), 'yesil', (110, 100, 70), uz=1500, elo=2.1, tut=.75, manset='fildis'), tasi(0, 0)); K = T(zarf(300, 194), tasi(30, 22)@don(-.1)); return O+T(K+L, tasi(330+260*u, 600+y))
ekle(b('C04', -.75), s_guven, 1.6, kam=[(b('C04'), 960, 560, 1.0), (sz('C04', 'kapıyı')-.4, 900, 580, 1.14), (s('C04', .5), 960, 580, 1.28)])
ekle(b('C05', -.75), s_masa, 1.6, kam=[(b('C05'), 760, 560, 1.12), (b('C05', 2.2), 900, 560, 1.0), (s('C05', .5), 1040, 580, 1.12)])
# --- rakibin adamı
def s_kura(t):
    O = list(_salon)+pencereler((420, 1500), 380); arka, on = torba(960, 1090, 1.7, 1.); ci = sz('C06', 'çıktı'); u = ara(t, sz('C06', 'torbadan')-.5, ci); bo = sz('C06', 'borcunu')
    O += arka; y = 640-340*u; P = T(pusula(330, 130, 3, .08), tasi(1000, y)@don(-.08*u)); O += P if u > .02 else []
    O += [q for q in on]; O += T(kol((520, -330), (330, -190), (70, -70), 'malakit', (130, 120, 84), uz=1500, elo=2.5, tut=.9, manset='altin', ton=-.2), tasi(1060, y+44+8*math.sin(t*2)))
    if t > bo-.5: O += [p for i in range(5) for p in dus(yigin(470+i*76, 1000-(i % 2)*16, 6+3*(i % 3), 36, s=100+i*30), kon(t, bo-.3+i*.12), -260)]
    return O
ekle(b('C06', -.7), s_kura, 1.6, kam=[(b('C06'), 960, 640, 1.0), (sz('C06', 'çıktı'), 1000, 470, 1.3), (sz('C06', 'borcunu')-.3, 960, 500, 1.22), (sz('C06', 'borcunu')+1.4, 800, 640, 1.06)])
def _sokak(ton=0.): return ufuk([('gok', -.25), ('kalsedon', -.3), ('siena', -.15), ('yesil', -.3)], -20, 960, 19)+[q for i in range(9) for q in T(ev(0, 0, 74, 118+34*((i*7) % 3), 2300+i*20, ['siena', 'paesina', 'tugla'][i % 3], ton=-.30+ton), tasi(640+i*166, 945-(i % 2)*10)@olc(2.35))]+T(vecchio(0, 0, 2.05), tasi(330, 940))+doseme(940, 1140, 700, 620, 'gri', 'boz', 3, 18, 330, 20, -.3)
_sk = _sokak()
def s_sokak(t):
    c = sz('C06', 'Gitme'); g = b('C06'); gi = [w[1] for w in W_['C06'] if w[0].startswith('Gitti')][0]; kp = ara(t, gi+.6, gi+1.2); O = list(_sk); X, Y = 330-10*2.05, 940
    O += kapi(X, Y, 104, 176, 1-kp, 1-kp, .0, kton=-.2, s=5000)
    x = 1500-420*ara(t, sz('C06', 'çağırdılar')-.8, c-.4)-(1080-X-20)*ss((t-c-2.2)/(gi+.7-c-2.2)); yu = 1. if (t < c-.5 or t > c+2.2) else 0.; k = .62-.22*ara(t, c+2.2, gi+.6); ic = 1-ara(t, gi+.3, gi+.7)
    ak = tam('usta', t, 0, 'yesil', -.2, kollar=[((-90, 210), (-190, 196), 0), ((-100, 190), (-200, 150), 0)] if t > c-.6 else None, bk=yuz_k(t, 'usta', agiz=konusur(t, 'C06') if c-.1 < t < gi-.2 else 0, kas=.8)); O += tasin(ak, 860-60*ara(t, gi-.4, gi+.8), 1010-738*.62, .62, True)
    return O+gorun(tasin(tam('cosimo', t, yu, bk=yuz_k(t, 'cosimo', kas=.3, bak=0)), x, 1010-60*ara(t, c+2.2, gi+.6)-738*k, k), ic)
def tasin2(*a): return tasin(*a)
ekle(sz('C06', 'Cosimo')-.9, s_sokak, 1.6, kam=[(sz('C06', 'Cosimo'), 1000, 640, 1.05), (sz('C06', 'Gitme'), 1010, 680, 1.5), (sz('C06', 'olursun')+.3, 900, 690, 1.4), (s('C06', .9), 420, 720, 1.7)])
# --- kule
_KU = 960
def kule_dis():
    O = ufuk([('gece', .0), ('gece', .05), ('porfir', -.05), ('mercan', -.22), ('yesil', -.45)], -900, 1700, 23, x0=-700, x1=2620)+[p for i in range(22) for p in T(ev(0, 0, 74, 120+44*((i*5) % 3), 2600+i*20, ['siena', 'paesina', 'tugla'][i % 3], ton=-.38, isik=True), tasi(-640+i*160, 1510-(i*53) % 60)@olc(2.1))]
    return O
_kd = kule_dis(); _kb = duvar(_KU-250, -60, _KU+250, 1560, 'paesina', 150, 78, 25, -.22)
def s_kule(t, el=None):
    c = b('C07'); O = list(_kd)+list(_kb); si = [sz('C07', 'silah')+x for x in (0, .8, 1.7, 2.6)]; ca = sz('C07', 'çan')
    O += [Parca(kutu(_KU-300, -92, 600, 40), 'paesina', 26, ton=.0, dikis=1.)]+[Parca(kutu(_KU-296+i*74, -140, 46, 50), 'paesina', 27+i, ton=-.1, dikis=.8) for i in range(8)]
    O += [Parca(kutu(_KU-190, -500, 34, 410), 'paesina', 40, ton=-.1, dikis=.9), Parca(kutu(_KU+156, -500, 34, 410), 'paesina', 41, ton=-.2, dikis=.9), Parca(A((_KU-230, -500), (_KU+230, -500), (_KU, -700)), 'yesil', 42, ton=-.2, dikis=1.)]+T(can_(.92, .34*math.sin((t-ca)*5)*ara(t, ca-.3, ca+.3)), tasi(_KU, -470))
    O += [Parca(kutu(_KU-206, 90, 412, 400), 'altin', 30, ton=-.62, yon=(.6, .5, .1), dikis=1.1), Parca(kutu(_KU-206, 430, 412, 60), 'agac', 31, ton=-.4, dikis=.9)]+[Parca(kutu(_KU-196, 150, 92, 120), 'gece', 32, ton=.05, dikis=.9)]+kafes(_KU-150, 270, 92, 120, 3)
    O += tasin(sandalye(.50, 5), _KU+70, 470)+tasin(oturan('cosimo', t, egik=.12+.03*math.sin(t*2), **dict(bak=-.5, kas=.5)), _KU+70, 470-612*.5, .5)
    # meydan
    K = kapi(_KU, 1500, 190, 300, 0, 0, 1., kton=-.2, s=5100, icton=.1); O += K; r = R(4); m = ara(t, sz('C07', 'silah')-.4, sz('C07', 'silah')+.5)
    for i in range(54):
        x = -680+i*62+r.random()*20; 
        if abs(x-_KU) < 130: continue
        h = 380+r.random()*170; v = 14*math.sin(t*6+i*1.7)*math.exp(-((t-si[i % 4])/.5)**2); ya_ = yat(t, i); O += mizrak(x+30, 1650+(1-m)*200, h+v, i*5, (.04*math.sin(i)+ya_*(1.35 if i % 2 else -1.35))) if ya_ < .98 else []
    O += kalabalik(40, -640, 2560, 1700, 1.35, 6, ('gri', 'siena', 'porfir', 'yesil', 'gri'), t=t, bosluk=(19, 20))
    z = sz('C07', 'Bu')-.9; u = ara(t, z-.6, z+.6); O += T(zarf(), tasi(_KU+(1-u)*900, 1440+(1-u)*120-130*math.sin(math.pi*u))@don(-.05)@olc(.36)) if u > 0 and t < b('C08') else []
    return O
def yat(t, i): return ara(t, sz('C10', 'Ölüm')-.2+(i*7 % 34)*.045, sz('C10', 'Ölüm')+.5+(i*7 % 34)*.045)
ekle(b('C07', -.85), s_kule, 1.5, 'dal', pen=kutu(330-20.5-30, 780, 60, 150), sinir=(-660, -900, 2580, 1690), kam=[(b('C07', -.8), 990, 290, 1.9), (b('C07', 2.0), 990, 290, 1.8), (sz('C07', 'silah')+.4, 960, 1290, 1.0), (sz('C07', 'çan')-.5, 960, 1270, 1.0), (sz('C07', 'çan')+.9, 960, -110, .86), (sz('C07', 'Rakiplerin')-.2, 960, -90, .88), (sz('C07', 'Bu')-.6, 960, 1290, 1.15), (s('C07', .4), 960, 1350, 1.4)])
# --- gardiyan ve ekmek
def ekmek(x, y, u, k=1., s=0):
    """u: kalan"""
    P = np.stack([x+k*110*np.cos(np.linspace(math.pi, 2*math.pi*(.5+.5*u), 22)), y+k*62*np.sin(np.linspace(math.pi, 2*math.pi*(.5+.5*u), 22))], -1); P = np.vstack([P, [P[-1][0]-8*k, y-24*k*(u < 1)], [P[-1][0]-3*k, y]]) if u < .99 else P
    return [Parca(P, 'siena', 1700+s, .2, .6, -.18, (.9, .45, .2), dikis=.9)]+[Parca(serit([(x-70*k+i*44*k, y-44*k), (x-54*k+i*44*k, y-20*k)], (1, 5*k, 1), 4), 'siena', 1702+s+i, ton=.25, dikis=0) for i in range(4) if x-54*k+i*44*k < P[:, 0].max()-8]
def tabak(x, y, r=120, tas='kalsedon', s=0): return [Parca(daire(x, y, r, r*.26, 40), tas, 1710+s, ton=-.12, yon=(1.57, .3, .1), dikis=.9), Parca(daire(x, y-3, r*.74, r*.18, 36), tas, 1711+s, ton=-.28, dikis=.6)]
_oda = duvar(-60, -60, 1980, 860, 'boz', 240, 116, 31, -.62)+doseme(860, 1140, 960, 640, 'gri', 'karanlik', 3, 16, 330, 32, -.5)
def s_oda(t):
    c = b('C08'); g0 = sz('C08', 'Dört'); g1 = sz('C08', 'yemedi'); gun = (t-g0)/(g1+.3-g0)*4; gece = .5-.5*math.cos(6.283*max(0, min(4, gun))); O = [p.kop(ton=p.ton-.16*gece) for p in _oda]
    O += [Parca(kutu(300, 130, 250, 280), 'fildis', 40, ton=-.5, dikis=1.), Parca(kutu(320, 150, 210, 240), 'gok', 41, ton=.25-.05*gece, dikis=.8), Parca(kutu(320, 150, 210, 240), 'gece', 42, ton=-.1, dikis=0, a=gece)]+kafes(425, 390, 210, 240, 4, s=30)
    O += [isik_(A((330, 400), (520, 400), (900, 1140), (430, 1140)), .20*(1-gece), 'altin', .4)]
    ge = sz('C08', 'gardiyan')-.6; r = ara(t, ge, ge+1.2); sa = sz('C08', 'ağlayarak')-.3; sr = ss((t-sa)/1.1); ye = sz('C08', 'yemekten'); ka = [ye+.3, ye+1.5]; kas_ = max([math.exp(-((t-x)/.38)**2) for x in ka]+[0])
    ay = ara(sr, .45, 1.)                                                                              # ikisi de kalkar, masanın önünde sarılır
    if r > 0: O += tasin(sandalye(.95, 9, ton=-.1), 520-(1-ss(r))*900, 1030, 1., True)+gorun(tasin(oturan('gardiyan', t, (((-60-10*kas_, 240-60*kas_), (-150+70*kas_, 230-168*kas_), .8), ((-80, 250), (-170, 262), .4)), egik=.05+.10*kas_, agiz=.5*kas_, bak=-.2), 520-(1-ss(r))*900, 1030-612*.95, .95, True), 1-ara(sr, 0, .5))
    O += tasin(sandalye(.95), 1400, 1030); CX = 1400-300*min(1, sr*2)
    ag = ara(t, sz('C08', 'ağlayarak')-.5, sz('C08', 'ağlayarak')+.3); cos = oturan('cosimo', t, (((-80-20*sr, 230-10*sr), (-150-120*sr, 262-46*sr), .3), ((-90, 240), (-180-60*sr, 250-10*sr), .2)), egik=.10+.10*ag, bak=-.9 if t < ge else .1, kas=.8*(t < ye)+.6*ag, goz=1-.45*ag, agiz=.25*ag)
    M = lambda y: masa(960, 800, 640, 250, 'agac', 5, -.12)+tabak(1010, 768, 120)+ekmek(1010, 760, max(.22, 1-.78*max(0, min(1, gun/4))-.0), 1., 3)+tabak(830, 778, 84, 'gri', 5)+[p for i in range(3) for p in top_(806+i*24, 758-(i == 1)*12, 15, 'fildis', 40+i)]+mum(700, 776, 74, t, 3, max(gece, r))
    G = tasin(cos, CX, 1030-612*.95, .95)
    if ag > 0 and sr < .5: G += [Parca(egri([(CX-24, 460+k*46+((t*60+k*23) % 46)), (CX-30, 474+k*46+((t*60+k*23) % 46)), (CX-24, 480+k*46+((t*60+k*23) % 46)), (CX-18, 474+k*46+((t*60+k*23) % 46))], n=4), 'kalsedon', 90+k, ton=.4, dikis=.3, a=ag) for k in range(1)]
    if sr <= .02: return O+G+M(0)
    nf = 5*math.sin(t*3); GX_ = 556; HX = GX_+118+420*(1-ay)
    SG = tasin(tam('gardiyan', t, kollar=[((-96, 214), (-168, 236), .3)], egik=.16, bk=yuz_k(t, 'gardiyan', goz=.35, kas=.4)), GX_, 1064-738*.95, .95, True)
    SC = tasin(tam('cosimo', t, kollar=[((-104, 200+nf*.3), (-196, 212+nf*.3), .25)], egik=.30, bk=yuz_k(t, 'cosimo', goz=.12, kas=.9, agiz=.2)), HX, 1078-738*.95, .95)
    return O+M(0)+gorun(G, 1-ara(sr, .1, .5))+gorun(SG, ara(sr, .35, .8))+gorun(SC, ay)
ekle(b('C08', -.75), s_oda, 1.7, kam=[(b('C08'), 1180, 620, 1.35), (sz('C08', 'Dört'), 1040, 700, 1.5), (sz('C08', 'yemedi'), 1000, 700, 1.42), (sz('C08', 'gardiyan'), 960, 620, 1.05), (sz('C08', 'yemekten')+.2, 760, 600, 1.22), (sz('C08', 'ağlayarak'), 900, 580, 1.15), (s('C08', .5), 760, 520, 1.4)])
# --- küçük kâğıt
def s_kagit(t):
    a = sz('C09', 'eline')-.2; u = ss((t-a)/1.3); O = list(_oda); O += etiket([Parca(kutu(-60, 470, 2040, 90), 'agac', 50, .05, 1., -.05, (1.57, .4, .1), dikis=1.1), Parca(kutu(-60, 556, 2040, 34), 'agac', 51, .05, 1., -.40, dikis=.9), Parca(kutu(-60, 590, 2040, 600), 'kara', 52, ton=-.4, dikis=0, a=.55, parla=0)], 'M|masa|uzun')
    O += tabak(1150, 452, 130, s=20)+ekmek(1150, 446, .3, 1.1, 12)+mum(700, 474, 120, t, 5)
    for kim, x, te in (('cosimo', 1520, False), ('usta', 330, True)): O += [p for p in yari(kim, t, x, 158, 1.56, te, agiz=.35*(kim == 'cosimo')*ara(t, b('C09', .6), b('C09', 1.2)), bak=-1.*ara(t, a-.6, a), renk='yesil' if te else None) if p.P[:, 1].min() < 470]
    O = [p if not (p.P[:, 1].max() > 472 and p.P[:, 1].min() < 470 and p.tas in ('kizil', 'yesil', 'kara', 'fildis') and np.ptp(p.P[:, 1]) > 200) else p.kop(kes=kutu(-60, -60, 2040, 532)) for p in O]
    y = 760; hx = 1040-150*u; O += T(kol((620, 60), (330, 40), (60, 20), 'kizil', (150, 140, 96), uz=1500, elo=3., tut=.7*(1-u)+.55*u, manset='kara', ton=-.15), tasi(hx, y))+T(pusula(170, 76, 9, .1), tasi(hx-70 if u < .55 else 640+(hx-70-640)*(1-ara(u, .55, 1)), y+8)@don(.1))
    return O+T(kol((-620, 80), (-330, 60), (-60, 20), 'yesil', (150, 140, 96), uz=1500, elo=3., tut=.2+.7*ara(u, .5, .7), manset='fildis', ton=-.15, ten='ten2'), tasi(560+130*ara(t, a-.4, a+.6)-160*ara(u, .6, 1), y+12))
ekle(b('C09', -.75), s_kagit, 1.7, kam=[(b('C09'), 1400, 360, 1.5), (b('C09', 1.9), 1390, 360, 1.5), (sz('C09', 'eline'), 960, 560, 1.0), (sz('C09', 'sıkıştırdı')+.3, 900, 540, 1.04)])
BAS_ = [(1560-i*112, 300+i*62) for i in range(11)]
def s_merdiven(t):
    a = sz('C09', 'Kâğıdı')-.2; fl = sz('C09', 'florin'); O = duvar(-60, -60, 1980, 1140, 'paesina', 220, 106, 35, -.55)
    for i, (x, y) in enumerate(BAS_): O += [Parca(kutu(x-56, y+40, 112*1.0, 1200), 'gri', 60+i, .1, 1., -.25-.02*i, (.1, .3, .1), dikis=.9), Parca(kutu(x-62, y+28, 124, 18), 'fildis', 80+i, ton=-.2, dikis=.8)]
    O += [Parca(kutu(-60, 1002, 460, 200), 'gri', 95, ton=-.35, dikis=.9), Parca(kutu(-60, 990, 466, 18), 'fildis', 96, ton=-.2, dikis=.8)]
    u = min(1., max(0., (t-a)/(fl+.1-a)))*10.6; i = int(min(10, u)); f = min(1., u-i); p0 = A(*BAS_[i]); p1 = A(*BAS_[i+1]) if i < 10 else A(330, 950); P = p0+(p1-p0)*f-A(0, 70*math.sin(math.pi*f)); q = ara(t, fl-.1, fl+.35)
    O += tasin(tam('yonetici', t, kollar=[((-90, 220), (-200, 250), .2), ((-100, 220), (-190, 236), .2)], bk=yuz_k(t, 'yonetici', bak=-.7, agiz=.3*q)), 130, 990-738*.8, .8, True)
    if q < 1: O += gorun(T(pusula(150, 64, 11, .1), tasi(P[0], P[1]-14)@don(-.35*math.sin(math.pi*f))), 1-q)
    r = R(9)
    for i in range(34): v = kon(t, fl-.05+i*.035, .5); x = 300+(i % 6)*42+r.random()*8; y = 976-(i//6)*21; O += dus(yatik(x, y, 25, s=i*3), v, -340)
    return O
ekle(sz('C09', 'Kâğıdı')-.95, s_merdiven, 1.5, 'don', kam=[(sz('C09', 'Kâğıdı'), 1240, 440, 1.3), (sz('C09', 'florin')-.4, 560, 780, 1.3), (s('C09', .5), 420, 760, 1.3)])
def s_kule2(t): return s_kule(t)
ekle(b('C10', -.55), s_kule2, 1.6, sinir=(-660, -900, 2580, 1690), kam=[(b('C10'), 960, 1290, 1.0), (sz('C10', 'Ölüm'), 960, 1290, 1.02), (s('C10', .4), 960, 1120, .82)])
# --- notlar
def tuy_kalem(k=1., s=0): return T([_p([(0, 0), (-10, -44), (-22, -120), (-8, -230), (30, -300), (26, -200), (14, -110), (6, -44)], 'fildis', 1750+s, .05, (.2, .4, .15), dikis=.7), Parca(serit([(0, 4), (-4, -100), (18, -280)], (3, 4, 1), 7), 'agac', 1751+s, ton=-.2, dikis=0)], olc(k)@don(.35))
def s_not(t):
    a = sz('C11', 'on'); O = duvar(-1700, -560, 1980, 760, 'siena', 300, 130, 37, -.66)+[Parca(kutu(-1700, 760, 3700, 860), 'malakit', 5, .1, 1.3, -.25, (1.57, .4, .1), dikis=1.)]
    n = 1; r = R(2); O += [p for i in range(5) for p in yigin(1020-(i % 3)*58-(i//3)*30, 880+(i//3)*44, 5, 30, s=i*20)]
    for j in range(16):
        v = kon(t, a-.15+j*.11, .5)
        if v > 0: X = 790-j*135; O += [p for i in range(6) for p in dus(yigin(X-(i % 3)*46+(i//3)*22, 850+(i//3)*46-(j % 2)*40, 6+int(5*r.random()), 26, s=200+j*80+i*20), v-(i % 3)*.12, -300)]
        else: r.random()
    x = 1330+16*math.sin(t*7)+(t-b('C11'))*7 if t < s('C11') else 1390; O += T(kagit(420, 300, 0, 5), tasi(1330, 940)@olc(1, .62))+[p for i in range(4) for p in yazi_satiri(1170, 880+i*28, 300*min(1, max(0, (t-b('C11'))/1.8-i*.8)), 9, 700+i)]
    return O+yari('cosimo', t, 1610, 330, 2.0, egik=.10, bak=-1.+1.2*ara(t, a-.5, a), agiz=konusur(t, 'C11') if t > sz('C11', 'Cesaretleri')-.1 else 0, kas=.4*ara(t, a-.4, a))+T(kol((330, 0), (230, 130), (30, 66), 'kizil', (130, 120, 82), elo=2.2, tut=.85, manset='kara'), tasi(x+10, 830+5*math.sin(t*11)))+T(tuy_kalem(1.), tasi(x-60, 922+5*math.sin(t*11)))
ekle(b('C11', -.6), s_not, 1.6, sinir=(-1660, -520, 1958, 1560), kam=[(b('C11'), 1360, 600, 1.3), (sz('C11', 'İsteselerdi'), 1240, 620, 1.18), (s('C11', .6), 330, 560, .62)])
# --- defter 1
def df_cosimo(): return kirp(oyuk(uygula(tasi(goz_yer(0)+14, 250)@olc(.86), siluet(tam('cosimo'))), kenar=.6, ad='bosluk'), goz_ic(0))
def df_florin(): x = goz_yer(0); return yigin(x-26, 726, 5, 30, s=1)+yigin(x+30, 716, 8, 30, s=30)+yigin(x+6, 744, 3, 30, s=60)
def defter(t, dolu): return list(defter_sayfa())+[p for i in range(7) if i not in dolu for p in bos_(i)]+[p for i in dolu for p in dolu[i]]
_bs = sirt()[0]
def bos_(i): return kirp(oyuk(uygula(tasi(goz_yer(i), 250)@olc(.62), _bs), kenar=.35, ad=f'bosluk{i}'), goz_ic(i))
def s_d1(t):
    v = kon(t, sz('C12', 'İstenen')-.1, .6); f = kon(t, sz('C12', 'florin')-.35, .6); return defter(t, {0: dus(df_cosimo(), v, -60)+dus(df_florin(), f, -120)+(acan(0, 'yonetici') if t > b('C12') else [])+gorun(ad_yaz(0, 'COSIMO'), ara(t, sz('C12', 'Cosimo')-.1, sz('C12', 'Cosimo')+.3))})
ekle(b('C12', -.9), s_d1, 1.7, sinir=(-380, -38, 4400, 1164), kam=[(b('C12'), 480, 470, 1.12), (sz('C12', 'İstenen'), 330, 400, 1.55), (sz('C12', 'florin')-.2, 420, 560, 1.05), (s('C12', .6), 430, 566, 1.0)])
# --- sınır
def _yol(kis=0.):
    G = [('gok', -.05), ('kalsedon', .05), ('siena', .12)]; O = ufuk(G, -20, 620, 43)+[_p([(-60, 600), (240, 470), (560, 560), (940, 420), (1330, 560), (1700, 450), (1980, 540), (1980, 900), (-60, 900)], 'malakit', 44, -.22, (1.57, .4, .1), n=8, dikis=.9), _p([(-60, 730), (400, 650), (900, 720), (1400, 640), (1980, 710), (1980, 1000), (-60, 1000)], 'yesil', 45, .04, (1.57, .4, .1), n=8, dikis=.9), _p([(-60, 880), (500, 850), (1100, 880), (1980, 840), (1980, 1140), (-60, 1140)], 'siena', 46, -.12, (1.57, .3, .1), n=8, dikis=.9)]
    return O+servi(560, 880, 560, 47)+servi(1500, 860, 420, 50)+servi(1610, 862, 330, 53)+T([_p([(896, 900), (904, 752), (930, 716), (990, 716), (1016, 752), (1024, 900)], 'fildis', 56, -.12, (.2, .5, .15), sert=(0, 5), dikis=1.)]+harfler('I', 960, 858, 92, 'kizil', 'Cinzel_900Black.ttf'), tasi(-20, 14))
_yl = _yol()
def s_sinir(t):
    g = sz('C13', 'geri'); d = sz('C13', 'saatte')-.2; sr = sz('C13', 'sürülenler')-1.2; w = ara(t, sz('C13', 'Sürgüne'), sz('C13', 'geçtiği')+1.2); k_ = ara(t, sz('C13', 'tam')-1.4, sz('C13', 'tam')-.4)*(1-ara(t, sz('C13', 'tam')+.6, sz('C13', 'tam')+1.6)); O = [p.kop(ton=p.ton+.5*k_ if p.tas in ('malakit', 'yesil', 'siena') else p.ton-.2*k_) for p in _yl] if k_ > .01 else list(_yl); KR = kar(t*1.6, 90, 3, k_) if k_ > .01 else []
    if t < d-1.0: x = 1500-1500*ss((t-sz('C13', 'Sürgüne')+1.6)/(sz('C13', 'tam')-sz('C13', 'Sürgüne')+1.9)); return O+[p.kop(ton=p.ton-.0) for p in T(atli('cosimo', t, 1., egik=.16, bak=-.8, kas=.6), tasi(x, 1010)@olc(.86))]+KR
    O += KR; x = -260+1000*ss((t-d+1.0)/3.0)+(t-d)*60; O += T(atli('cosimo', t, 1., egik=-.02, agiz=.25), tasi(x, 1010)@olc(-.86, .86))
    if t > sr: X = 2050-(t-sr)*250; O += [p for i in range(3) for p in tasin(tam(['rakip', 'usta', 'gardiyan'][i], t+i*.4, 1., ['malakit', 'gri', 'porfir'][i], -.3, egik=.16, bk=yuz_k(t+i, 'rakip', bak=-.9, kas=.4)), X+i*190, 1070-738*.62, .62)]
    return O
ekle(b('C13', -.75), s_sinir, 1.7, kam=[(b('C13'), 960, 560, 1.0), (sz('C13', 'tam'), 900, 640, 1.16), (sz('C13', 'saatte'), 800, 640, 1.2), (s('C13', .5), 960, 620, 1.05)])
# --- torba aynı torba
def s_torba2(t):
    a = b('C14', .6); O = list(_salon)+pencereler((300, 1620), 400); sa = sz('C14', 'sahibi')-1.6; q = ara(t, sa, sa+1.6)
    g = tam('cosimo', t); S_ = [Parca(p.P, 'kara', 1, ton=-.5, dikis=0, a=.62*q, parla=0) for p in [Parca(siluet(g), 'kara')]]; O += T(S_, tasi(1420, 60)@olc(1.2-.12*(1-q), 1.2-.12*(1-q)))
    O += tasin(sandalye(1.1), 1420, 1010); arka, on = torba(700, 1060, 1.5); O += arka
    for i in range(7):
        u = ss((t-a-i*.75)/1.3)
        if 0 < u < 1: X = 700+(i % 2*2-1)*620*(1-u); O += T(pusula(190, 78, 30+i, .08, 'altin')+[Parca(kutu(-95, 20, 190, 9), 'altin', 1, ton=.1, dikis=.5)], tasi(X, 560-330*math.sin(math.pi*u*.8)+90*u)@don((i % 2-.5)*(1-u)))
    O += on; O += T(kol((-560, -360), (-330, -330), (-80, -210), 'gri', (120, 110, 76), uz=1500, elo=2.3, tut=.8, manset='kizil', ton=-.3), tasi(620, 760+10*math.sin(t*4)))if t < sz('C14', 'kralı')-1 else []
    return O
ekle(b('C14', -.75), s_torba2, 1.7, kam=[(b('C14'), 700, 640, 1.2), (sz('C14', "Floransa'nın")-.4, 760, 620, 1.12), (sz('C14', 'sahibi')-1., 1300, 560, 1.15), (s('C14', .8), 1330, 540, 1.24)])
# --- binalar kalır
def s_bina(t):
    a = sz('C15', 'Elli'); k = ara(t, a-.4, a+.8); O = []
    for i, p in enumerate(_flo):
        x = p.P[:, 0].mean(); y = p.P[:, 1].mean(); gok = p.tas in ('gok', 'kalsedon') and np.ptp(p.P[:, 0]) > 1300; on_ = p.tas in ('fildis', 'paesina', 'tugla', 'siena', 'altin') and np.ptp(p.P[:, 0]) < 700; v = ara(t, a+.5+x/1920*2.2, a+1.3+x/1920*2.2)
        O.append(p.kop(ton=max(-.9, p.ton-(.55 if gok else .5)*k+(.5*v if on_ else 0))))
    n = 14; g = ara(t, sz('C15', 'kalmaz') if 0 else a+.4, a+2.6); O += [Parca(kutu(-60, 1046, 2040, 130), 'gri', 1900, .1, 1.2, -.12-.4*k, (1.57, .3, .1), dikis=1.)]+[Parca(kutu(-60+i*170, 1046, 166, 20), 'fildis', 1901+i, ton=-.25-.4*k, dikis=.7) for i in range(12)]; O += gorun([p for i in range(n) for p in T(mini(['kizil', 'lapis', 'yesil', 'siena', 'porfir'][i % 5], 400+i, 'sac', ton=-.1-.3*k), tasi(70+i*138, 1075+6*math.sin(t*2+i))@olc(.92))], 1-g); return O
ekle(b('C15', -.9), s_bina, 1.8, kam=[(b('C15'), 960, 620, 1.05), (sz('C15', 'Elli'), 960, 600, 1.05), (s('C15', -.4), 900, 560, 1.16), (AN['Cson']+1., 840, 560, 1.5)])
