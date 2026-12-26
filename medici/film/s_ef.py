"""E: Bir savaş. F: Fatih'in kapısı."""
from canli import *; from figur import _p; from esya import _kanat
import s_ab; from s_ab import golge, fatih_bas, oda_duvar, KX, KY, zarf_yolu, _S, oda, ZA, _duv
from s_c import _salon, pencereler, kese, nokta, defter, bos_, acan
from s_d import iplik
def yarif(t, x, y, k, ters=False, agiz=0., bak=0., kas=0., egik=0., goz=1., kollar=()):
    """Fatih bel plan, iki yöne de bakabilir"""
    kaf = yuz(burun=.9, kemer_=.75, goz=goz*kirpar(t, 2), bak=bak, kas=kas, agiz=agiz)+sakal('agac', .35, .04)+ad_(kavuk(), 'yelken', ('kalsedon',)); F = tek(boyun()+govde('kizil', 'agac', 1.12, 'lapis', 'altin')+T(kaf, don(-egik, 16, 60)), 'K|fatih|yari')
    for w in kollar: F += w
    return T(F, tasi(x, y+3*math.sin(t*1.3))@olc(-k if ters else k, k))
# --- papa mührü basar
def muhur(r=100, s=0, ez=1.): return [_p([(r*(1.0+.10*math.sin(a*5+1)+.05*math.sin(a*9))*math.cos(a), r*(1.0+.10*math.sin(a*5+1)+.05*math.sin(a*9))*math.sin(a)*ez) for a in np.linspace(0, 6.28, 25)[:-1]], 'kizil', 2600+s, .0, (.7, .55, .4), n=4, dikis=1.), Parca(daire(0, 0, r*.72, r*.72*ez, 40), 'kizil', 2601+s, ton=-.22, yon=(-2.3, .4, .3), dikis=.8)]+[_p([(r*(.13*math.cos(q)+c*math.cos(a)), r*ez*(.13*math.sin(q)+c*math.sin(a))) for q in np.linspace(0, 6.28, 9)[:-1]], 'kizil', 2610+s+i, .16 if i < 5 else -.05, dikis=.5) for i, (a, c) in enumerate([(-1.57+6.2832*k/5, .36) for k in range(5)]+[(0, 0)])]
def s_papa(t):
    a = b('E01'); bs = a+.35; v = ara(t, bs-.35, bs); O = list(_salon)+pencereler((300, 1000), 400, 200, 340); zi = 5*math.exp(-max(0, t-bs)*7)*math.sin((t-bs)*50)*(t > bs)
    i1 = sz('E01', 'Öldürülen')-.2; i2 = sz('E01', 'asılan')-.2; g1 = ara(t, i1, i1+.5)*(1-ara(t, sz('E01', 'değil'), sz('E01', 'değil')+.6)); g2 = ara(t, i2, i2+.5)
    for x, kim, g, rn in ((300, 'kardes', g1, 'lapis'), (1000, 'rahip', g2, 'kizil')):
        M = tasi(x, 150)@olc(.72); S_ = siluet(tam(kim)); O += [Parca(kemer(x, 640, 330, 600, .5), 'fildis', 40, ton=-.35, dikis=1.), Parca(kemer(x, 632, 290, 562, .5), 'karanlik', 41, ton=-.1, dikis=.8)]+([Parca(kemer(x, 632, 290, 562, .5), rn, 42, ton=.0, dikis=0, a=.75*g)] if g > .01 else [])+kirp(oyuk(uygula(M, S_), kenar=.6), kemer(x, 632, 290, 562, .5))
    O += [Parca(kutu(-60, 800, 2040, 340), 'malakit', 50, .1, 1.3, -.25, (1.57, .4, .1), dikis=1.)]
    q = yari('papa', t, 1430, 330+zi, 2.05, kas=-1.*ara(t, a-.1, a+.3), agiz=.5*abs(math.sin(t*8))*(t > bs)*(t < sz('E01', 'Ordusunu')-.4), bak=.1*g1-.2*g2, egik=.06)
    O += T(zarf(720, 420, None), tasi(860, 900+zi*2)@olc(1, .5)); O += T(muhur(84, 0, .52), tasi(860, 924+zi*2)) if t > bs-.06 else []
    y = 700+160*v-120*ara(t, bs+.5, bs+1.2); return O+q+T([Parca(kutu(-34, 0, 68, 70), 'altin', 60, 1.5, dikis=.9), Parca(kutu(-46, 58, 92, 26), 'altin', 61, ton=-.2, dikis=.8), Parca(egri([(-30, 0), (-22, -70), (0, -96), (22, -70), (30, 0)], n=6), 'agac', 62, dikis=.8)], tasi(860, y-20))+tek(T(kol((640, -190), (330, -60), (30, 10), 'fildis', (160, 150, 104), elo=2.7, tut=.95, manset='altin', ton=-.05), tasi(880, y-60)), 'K|papa|yari')
ekle(b('E01', -.9), s_papa, 1.9, kam=[(b('E01'), 1080, 640, 1.3), (sz('E01', 'Öldürülen'), 900, 560, 1.02), (sz('E01', 'asılan'), 1040, 520, 1.12), (sz('E01', 'Ordusunu')-.3, 1000, 540, 1.16)])
# --- mızraklar tepelerin ardından
_tp0 = ufuk([('gece', .05), ('porfir', .0), ('mercan', -.10)], -20, 640, 113)
_tp1 = [_p([(-60, 640), (300, 520), (760, 600), (1240, 480), (1700, 560), (1980, 500), (1980, 1000), (-60, 1000)], 'porfir', 114, -.25, (1.57, .4, .1), n=8, dikis=.9)]
_tp2 = [_p([(-60, 760), (420, 660), (900, 740), (1500, 620), (1980, 690), (1980, 1140), (-60, 1140)], 'yesil', 115, -.30, (1.57, .4, .1), n=8, dikis=.9)]
_tp3 = [_p([(-60, 930), (600, 860), (1200, 910), (1980, 840), (1980, 1140), (-60, 1140)], 'siena', 116, -.30, (1.57, .3, .1), n=8, dikis=.9)]
def adli_zarf(t, t0, k=1., ad_s='LORENZO', w=620, h=400):
    O = zarf(w, h, None); H_ = harfler(ad_s, 0, h*.34, 78, 'kizil', 'Cinzel_900Black.ttf', y0=5400)
    for i in range(8): v = otur((t-t0-i*.05)/.3); G_ = [q for q in H_ if q.ad == f'harf{i}']; O += [q.t(olc(1+.5*(1-v), cx=q.P[:, 0].mean(), cy=q.P[:, 1].mean())).kop(a=min(1, v*3), ad=f'lz{i}') for q in G_] if v > 0 else []
    return T(O, olc(k))
def s_ordu(t):
    a = sz('E01', 'Ordusunu'); O = list(_tp0); m = lambda i, d: ara(t, a-.3+d+(i*7 % 13)*.07, a+.9+d+(i*7 % 13)*.07); y1 = lambda x: 560+40*math.sin(x*.004)
    O += [p for i in range(30) for p in mizrak(20+i*66, 720+260*(1-m(i, 0))+7*math.sin(t*5+i), 330+30*math.sin(i*2.1), i*3, .03*math.sin(i*3))]+_tp1+[p for i in range(24) for p in mizrak(-10+i*84, 900+330*(1-m(i, .5))+9*math.sin(t*5+i*2), 400+40*math.sin(i*1.7), 100+i*3, .04*math.sin(i*2))]+_tp2
    O += T(vecchio(0, 0, 1.0), tasi(260, 900))+[q for i in range(5) for q in ev(330+i*92, 905-(i % 2)*12, 84, 90+(i*31) % 50, 2700+i*20, ['siena', 'tugla', 'paesina'][i % 3], ton=-.2, isik=True)]+_tp3
    h = sz('E01', 'haber')-.6; u = ss((t-h)/1.5); y = 640-260*math.sin(math.pi*u)*(1-u)+140*u; O += T(adli_zarf(t, sz('E01', "Lorenzo'yla")-.15), tasi(2100-1140*u, y+5*math.sin(t*2))@don(-.12*(1-u))@olc(.9)) if u > 0 else []; return O
ekle(sz('E01', 'Ordusunu')-.55, s_ordu, 1.5, kam=[(sz('E01', 'Ordusunu'), 1060, 560, 1.06), (sz('E01', 'saldı'), 960, 600, 1.0), (sz('E01', "Lorenzo'yla"), 960, 700, 1.3)])
def s_esik(t):
    a = b('E02'); O = oda_duvar(-.34)+kapi(KX, KY, 380, 610, 0, 0, 1., kton=-.2)+kapi_isigi(KX, KY, 380, .3, 330, 1.); M = zarf_yolu(t, a+.2, a+2.2); return O+T(adli_zarf(1e9, 0), M)
ekle(b('E02', -.7), s_esik, 1.4, kam=[(b('E02'), 640, 680, 1.55), (s('E02', .5), 740, 760, 1.95)])
# --- üç yüz yurttaş
def _uc_yuz():
    O = duvar(-60, -60, 1980, 470, 'siena', 220, 104, 121, -.5)+pencereler((240, 600, 960, 1320, 1680), 330, 150, 280)+[Parca(kutu(-60, 460, 2040, 700), 'tugla', 122, .1, 1.4, -.45, (1.57, .4, .1), dikis=1.)]; r = R(31); n = 0; T_ = ['yesil', 'siena', 'lapis', 'gri', 'porfir', 'malakit', 'fildis', 'tugla']
    for j in range(10):
        k = .44+.052*j; y = 500+j*66; O += [Parca(kutu(-60, y-4, 2040, 9), 'agac', 123+j, ton=-.3, dikis=.4)]
        for i in range(30):
            x = 24+i*64.5+(j % 2)*30; d = abs(x-960); ic = d < 235-j*6 and j > 1
            if ic: x = (960-235-(i % 7)*9 if x < 960 else 960+235+(i % 7)*9)-(0)
            O += T(mini(T_[int(r.random()*8)], 800+n, ['sac', 'sac', 'sac', 'fildis', 'kara'][int(r.random()*5)], 'ten' if r.random() < .6 else 'ten2', -.08), tasi(x, y)@olc(-k if x < 960 else k, k)); n += 1
    return O
_uy = _uc_yuz()
def s_salon3(t):
    a = sz('E03', 'Elinizdeyim')-.4; w = ara(t, a, a+.7); O = list(_uy)+[Parca(daire(960, 1035, 210, 46, 50), 'fildis', 130, ton=-.15, dikis=1.)]; k = .66
    return O+tasin(tam('lorenzo', t, kollar=[((-80-14*w, 230+14*w), (-110-62*w, 320-6*w), .3-.3*w), ((80*w-20, 236+14*w), (40+128*w, 320-2*w), .3-.3*w)], bk=yuz_k(t, 'lorenzo', agiz=konusur(t, 'E03') if t > a else 0, kas=.8, bak=-.2)), 960, 1035-738*k, k)
ekle(b('E03', -.65), s_salon3, 1.6, kam=[(b('E03'), 960, 560, 1.0), (sz('E03', 'topladı'), 960, 600, 1.08), (sz('E03', 'Elinizdeyim')+.4, 960, 800, 1.75), (s('E03', .6), 960, 780, 1.9)])
def s_vermez(t):
    a = sz('E04', 'Ve')-.35; c = sz('E04', 'vermedi')+.35; W_k, H_k = 560, 760; X, Y = 960, 1000; O = duvar(-60, -60, 1980, 1000, 'paesina', 230, 108, 131, -.42)+doseme(1000, 1140, 960, 860, 'gri', 'boz', 2, 16, 330, 132, -.35)
    ic = ufuk([('gece', .0), ('porfir', .0), ('mercan', -.1)], 200, 900, 133)+[p for i in range(9) for p in mizrak(720+i*62, 1000, 520+40*math.sin(i*2), i*3, .03*math.sin(i*2+t))]; O += kapi(X, Y, W_k, H_k, 1, 1, 1., ic, s=5400, kton=.0); K = kemer(X, Y, W_k, H_k, .5); r = R(17); T_ = ['yesil', 'siena', 'lapis', 'gri', 'porfir', 'malakit', 'fildis', 'tugla', 'mercan']; n = 0; Q = []
    for j in range(10):
        for i in range(-1, 7):
            x0 = X-W_k/2+(i+.5*(j % 2))*96; y0 = Y-(j+1)*78; e = r.random(); tm = a+(c-a)*(j+.6*e)/10.6; v = (t-tm)/.38; tn = -.1+.12*r.random(); ts = T_[int(r.random()*9)]; P = kutu(x0, y0, 96, 78)
            if v > 0: Q += dus([Parca(P, ts, 2800+n, r.random()*3, .8, tn, (.7, .35, .12), dikis=1.)], v, -260) if v < 1 else [Parca(P, ts, 2800+n, None, .8, tn, (.7, .35, .12), dikis=1.)]
            n += 1
    return O+kirp(Q, K)
ekle(b('E04', -.5), s_vermez, 1.2, kam=[(b('E04'), 960, 560, 1.0), (sz('E04', 'vermedi')+.5, 960, 600, 1.12), (b('E05', -.4), 960, 600, 1.15)])
# --- iki kış
def _tarla():
    O = []; r = R(14); y = [560, 640, 745, 885, 1140]
    for j in range(4):
        for i in range(-5, 13):
            f = lambda x, yy: 960+(x-960)*(.42+.62*(yy-560)/520); xa, xb = -340+i*300+(j % 2)*120, -340+(i+1)*300+(j % 2)*120; O.append((Parca(A((f(xa, y[j]), y[j]), (f(xb, y[j]), y[j]), (f(xb, y[j+1]), y[j+1]), (f(xa, y[j+1]), y[j+1])), ['yesil', 'siena', 'malakit', 'altin', 'yesil', 'tugla'][int(r.random()*6)], 2900+j*20+i+5, r.random()*3, 1., -.18-.1*r.random(), (.8, .3, .1), dikis=1.), r.random()))
    return O
_tr = _tarla(); _gk = ufuk([('gok', -.2), ('kalsedon', -.25), ('gri', -.2)], -20, 460, 141)+[_p([(-60, 470), (400, 380), (900, 450), (1500, 370), (1980, 440), (1980, 640), (-60, 640)], 'malakit', 142, -.35, (1.57, .4, .1), n=8, dikis=.9)]
def s_kis(t):
    a = sz('E05', 'Köyler')-.2; vb = sz('E05', 'veba')-.1; ks = sz('E05', 'kasa')-.4; kq = ara(t, b('E05'), b('E05', 1.6)); O = [p.kop(ton=p.ton+.12*kq) for p in _gk]+[Parca(kutu(-60, 555, 2040, 640), 'kara', 1, ton=-.4, dikis=0, parla=.2)]
    for p, e in _tr:
        v = ara(t, a+e*1.6, a+e*1.6+.6); O += [p.kop(ton=p.ton+.22*kq, tas=p.tas) if v <= 0 else p.t(tasi(0, -150*v)@don(.5*v*(e-.5), *p.P.mean(0))).kop(a=1-v, kalk=1.3*v)] if v < 1 else []
    for i, (x, y) in enumerate([(230, 640), (520, 600), (1380, 610), (1660, 660), (880, 590)]):
        E_ = T(ev(0, 0, 80, 62, 3000+i*20, ['siena', 'paesina', 'tugla'][i % 3], ton=-.15), tasi(x, y)@olc(1.3)); v = ara(t, a+.5+i*.28, a+1.2+i*.28); P = np.vstack([A((x, y), (x, y-81)), A((x-7, y-81), (x+10, y-102), (x+94, y-102), (x+111, y-81)), A((x+104, y-81), (x+104, y))]); O += oyuk(P, kenar=.5) if v > 0 else []; O += [p.t(tasi(0, -90*v)).kop(a=1-v, kalk=v) for p in E_] if v < 1 else []
    for i in range(12):
        x = 180+i*142; y = 800+70*math.sin(i*1.9); M = tasi(x, y)@olc(-.72 if i % 2 else .72, .72); L = mini(['yesil', 'siena', 'gri', 'lapis', 'porfir'][i % 5], 1200+i, 'sac'); c = vb+((i*5) % 12)*.09; v = ara(t, c, c+.3) if i % 4 else 0.; O += oyuk(uygula(M, siluet(L)), kenar=.45, a=min(1, v*2)) if v > 0 else []; O += gorun(T(L, M), 1-v)
    k = ara(t, ks-.5, ks+.1)
    if k > 0:
        n = lambda q: int(q*(1-ara(t, sz('E05', 'boşaldı')-.35, sz('E05', 'boşaldı')+.45))); SX, SY = 960, 1010+320*(1-k); O += [Parca(A((SX-330, SY-190), (SX+330, SY-190), (SX+300, SY-330), (SX-300, SY-330)), 'agac', 50, ton=-.35, dikis=1.), Parca(A((SX-330, SY-190), (SX+330, SY-190), (SX+310, SY-160), (SX-310, SY-160)), 'kara', 51, ton=-.4, dikis=.6)]
        for i in range(9): O += yigin(SX-250+i*62, SY-168+(i % 2)*10, max(0, n(5+(i*3) % 4)), 38, s=i*30) if n(6) > 0 else []
        O += [Parca(kutu(SX-330, SY-176, 660, 210), 'agac', 52, .05, 1., -.12, dikis=1.1)]+[Parca(kutu(SX-330+i*318, SY-176, 24, 210), 'gri', 53+i, ton=-.1, dikis=.8) for i in range(3)]+[Parca(kutu(SX-34, SY-130, 68, 74), 'altin', 57, ton=-.1, dikis=.9), Parca(daire(SX, SY-98, 9), 'kara', 58, dikis=.4)]
    return O+(kar(t, 70, 5, kq) if kq > 0 else [])
ekle(b('E05', -.7), s_kis, 1.6, kam=[(b('E05'), 960, 620, 1.1), (sz('E05', 'veba'), 960, 720, 1.22), (sz('E05', 'boşaldı')+.6, 960, 820, 1.4)])
# --- defter 2
from s_c import df_cosimo, df_florin
def sutun1(): return df_cosimo()+df_florin()+acan(0, 'yonetici')+ad_yaz(0, 'COSIMO')
def df_lorenzo(): return goze(tam('lorenzo'), 1, .90, -6)
def df_savas():
    x = goz_yer(1); return kirp([p for i in range(5) for p in mizrak(x-48+i*24, 800, 118, 700+i*3, .10*(i-2))]+T([_p([(-42, 0), (-38, -40), (0, -62), (38, -40), (42, 0), (20, -8), (0, -4), (-20, -8)], 'gri', 720, .05, (.6, .5, .4), dikis=.9)], tasi(x, 748)), daire(x, 696, 82, n=40))
def karart(L, u, x):
    """sütunun altın kenarı kararır"""
    return [p.kop(ton=p.ton-.9*u, tas='kara' if u > .6 and p.tas == 'altin' else p.tas) if p.tas in ('altin', 'kizil') and abs(p.P[:, 0].mean()-x) < 270 else p for p in L]
_ds = None
def s_d2(t):
    v = kon(t, sz('E06', 'İstenen')-.1, .6); g = ara(t, sz('E06', 'Bedel')-.1, sz('E06', 'savaş')); f = kon(t, sz('E06', 'savaş')-.35, .55); D_ = karart(list(defter_sayfa()), g, goz_yer(1))
    O = D_+[p for i in range(7) if i > 1 for p in bos_(i)]+sutun1(); return O+(dus(df_lorenzo(), v, -60) if v > 0 else bos_(1))+dus(df_savas(), f, -120)+gorun(ad_yaz(1, 'LORENZO'), ara(t, sz('E06', 'Lorenzo')-.1, sz('E06', 'Lorenzo')+.3))+acan(1, 'halk')
SD = (-380, -38, 4400, 1164)
ekle(b('E06', -.8), s_d2, 1.7, sinir=SD, kam=[(b('E06'), 580, 470, 1.0), (sz('E06', 'İstenen'), 830, 410, 1.5), (sz('E06', 'Verilmedi'), 830, 440, 1.4), (sz('E06', 'savaş')-.3, 830, 560, 1.06), (s('E06', .6), 830, 566, 1.0)])
# ==== F
def galata_kulesi(x, y, k=1.):
    O = [Parca(kutu(-70, -420, 140, 420), 'paesina', 3100, .1, .9, -.12, (.05, .5, .15), dikis=1.)]+[Parca(serit([(-70, -90*j), (70, -90*j)], 3, 2), 'kara', 3101+j, dikis=0, a=.5) for j in range(1, 5)]+[Parca(kutu(-82, -470, 164, 56), 'paesina', 3110, ton=.0, dikis=1.)]+[Parca(kemer(-48+i*32, -426, 16, 34), 'altin', 3111+i, dikis=.6) for i in range(4)]+[Parca(A((-92, -470), (92, -470), (0, -660)), 'gri', 3116, .1, ton=-.2, yon=(.1, .5, .2), dikis=1.)]+[Parca(kemer(-30+(j % 2)*50, -120-j*90, 16, 36), 'kara', 3117+j, dikis=.5) for j in range(3)]
    return T(O, tasi(x, y)@olc(k))
EVK = (560, 960)
def s_galata(t):
    a = b('F01'); O = ufuk([('gece', .05), ('gece', .0), ('porfir', -.05), ('mercan', -.2)], -20, 700, 151)+gok_yildiz(t)+[p for i in range(11) for p in ev(20+i*180, 640-60*math.sin(i*.6), 130, 90+(i*37) % 60, 3200+i*20, ['siena', 'fildis', 'paesina'][i % 3], ton=-.35, isik=True)]+galata_kulesi(1330, 700, .92)+[Parca(kutu(-60, 620, 2040, 360), 'porfir', 153, .1, 1.3, -.5, dikis=.8)]
    for i in range(8): O += T(ev(0, 0, 100, 150+((i*41) % 70), 3400+i*20, ['mercan', 'siena', 'fildis', 'tugla'][i % 4], ton=-.28, isik=i % 2 == 0), tasi(-40+i*262, 960)@olc(2.1))
    O += [Parca(kutu(-60, 950, 2040, 240), 'gri', 152, .1, 1.3, -.4, (1.57, .4, .1), dikis=1.)]; u = ss((t-a+.4)/3.2); ac = ara(t, a+1.3, a+2.2)*(1-ara(t, sz('F01', 'güvende')-.2, sz('F01', 'güvende')+.6)); X, Y = EVK; O += kapi(X, Y, 176, 300, ac, ac, 1., s=5500, kton=-.2)+(kapi_isigi(X, Y, 176, ac*.8, 180, 1.) if ac > .01 else [])
    k = .46+.0*u; O += gorun(tasin(golge(tam('katil', t*1.2, 1. if 0 < u < .97 else 0.), .85), 1500-(1500-X)*u, 985-20*ara(u, .85, 1)-738*k*(1-.12*ara(u, .85, 1)), k*(1-.12*ara(u, .85, 1))), 1-ara(t, sz('F01', 'canının'), sz('F01', 'canının')+.5)); return O
def gok_yildiz(t, n=26, s=6): r = R(s); return [Parca(yildiz_(r.random()*1900, 20+r.random()*300, 5+5*r.random()), 'altin', 3150+i, ton=.2, dikis=0, a=.5+.5*math.sin(t*1.5+i)) for i in range(n)]
ekle(b('F01', -1.4), s_galata, 1.9, kam=[(b('F01', -.6), 1140, 560, 1.06), (b('F01', 1.5), 900, 640, 1.2), (s('F01', .3), 620, 760, 1.75)])
def s_goz(t):
    """karşı pencerede bir göz"""
    a = b('F02'); ac = ara(t, a-.2, a+.5)*(1-ara(t, sz('F02', 'buldu')+.3, sz('F02', 'buldu')+.7)); bk = -.8+1.6*ara(t, a+.3, a+1.3); O = duvar(-60, -60, 1980, 1140, 'tugla', 300, 130, 161, -.5)+[Parca(kutu(420, 140, 1080, 760), 'agac', 162, ton=-.3, dikis=1.2), Parca(kutu(480, 200, 960, 640), 'kara', 163, ton=-.4, dikis=.8)]
    G_ = [_p([(620, 560), (800, 400), (1010, 360), (1200, 440), (1320, 560), (1180, 660), (980, 700), (780, 660)], 'ten2', 164, -.45, (.6, .3, .2), n=8, dikis=.8), _p([(700, 545), (840, 455), (1000, 430), (1150, 480), (1240, 552), (1120, 620), (980, 645), (820, 615)], 'fildis', 165, -.05, (1.5, .3, .1), n=8, dikis=.9)]; c = (975+110*bk, 540); G_ += kirp([Parca(daire(*c, 108), 'agac', 166, ton=-.05, yon=(.8, .6, .4), dikis=1.), Parca(daire(*c, 50), 'kara', 167, dikis=.8), Parca(daire(c[0]-26, c[1]-30, 17), 'fildis', 168, ton=.4, dikis=0)], G_[1].P)+[Parca(serit([(690, 540), (840, 440), (1000, 412), (1160, 464), (1256, 552)], (6, 20, 20, 16, 5), 9), 'kara', 169, dikis=.5)]
    G_ = [p for q in (-1, 1) for p in T(G_, tasi(960+q*205, 545)@olc(.56)@tasi(-975, -545))]+[_p([(938, 520), (928, 600), (912, 668), (960, 690), (1008, 668), (992, 600), (982, 520)], 'ten2', 164, -.62, (0, .4, .2), n=7, dikis=.6)]; O += kirp(G_, kutu(480, 200, 960, 640))
    for q in (-1, 1): w = 480*(1-.80*ac); O += [Parca(kutu(960+q*480-(w if q > 0 else 0), 200, w, 640), 'yesil', 170+q, 1.5, .9, -.35, dikis=1.1)]+[Parca(kutu(960+q*480-(w if q > 0 else 0)+w*.1, 250+j*84, w*.8, 14), 'yesil', 172+j, ton=-.6, dikis=.4) for j in range(7)]
    return O
ekle(b('F02', -.55), s_goz, 1.0, 'dal', pen=kemer(560, 958, 170, 290, .5), kam=[(b('F02'), 960, 540, 1.0), (sz('F02', 'buldu')+.4, 975, 530, 1.3)])
# --- çinili oda: Fatih solda durur, gölge karşısında
_cd = list(_duv)+doseme(930, 1140, 960, 700, 'fildis', 'turkuaz', 3, 18, 300, 4, -.35)
def sutunlar(X, y0=-60, y1=940): return [p for i, x in enumerate(X) for p in [Parca(kutu(x-44, y0, 88, y1-y0), 'mercan', 3600+i, 1.5, 1., -.25, (0, .5, .25), dikis=1.), Parca(kutu(x-64, y1-34, 128, 40), 'fildis', 3603+i, ton=-.1, dikis=.9), Parca(kutu(x-64, y0+90, 128, 44), 'fildis', 3606+i, ton=.0, dikis=.9)]]
KTX, KTK = 1430, .98
def yen_(t, X, ters, kim='asker'): return tasin(tam(kim, t, renk='yesil', ton=-.2, kollar=[((-80, 200), (-190, 190), .8), ((-90, 230), (-180, 240), .6)], bk=yuz_k(t+X, 'asker')), X, 1060-738*.96, .96, ters)
def s_yakala(t):
    y = sz('F02', 'yakalattı')-.3; v = ara(t, y, y+.5); O = _cd+sutunlar((140, 1790)); K_ = golge(tam('katil', t, bk=yuz_k(t, 'katil', goz=1, kas=.9*v), egik=.16*v), .9); O += T(K_, tasi(KTX, 1040-738*KTK+10*v)@olc(KTK))
    if v > 0: O += gorun(yen_(t, KTX+230-40*v, False), v)
    return O+yarif(t, 520, 380, 2.05, True, kas=-.45*v, bak=.1, agiz=.3*math.exp(-((t-y)/.22)**2))
ekle(sz('F02', 'Bin')-.3, s_yakala, 1.4, kam=[(sz('F02', 'baharında'), 800, 520, 1.12), (sz('F02', 'Mehmed'), 620, 480, 1.3), (sz('F02', 'yakalattı')+.3, 1160, 560, 1.15), (s('F02', .5), 1100, 560, 1.12)])
def s_hep(t):
    """güçlü olan hep istedi: üç zarf kapıya gelir; sonra kapıdan ilk kez bir zarf çıkar"""
    a = b('F03'); c = sz('F03', 'Bu')-.1; O = oda_duvar(-.26); ac = ara(t, c, c+1.); O += kapi(KX+340, KY, 420, 640, ac, ac, 1., s=5600, kton=-.1)+kapi_isigi(KX+340, KY, 420, .2+.7*ac, 330, 1.)
    for i in range(3): v = ss((t-a-.1-i*.55)/.7); x0 = (-200, 2100, -200)[i]; x1 = (560, 1330, 760)[i]; O += T(zarf(620, 400), tasi(x0+(x1-x0)*v, 880+i*34+60*(1-v))@don((-.12, .10, -.03)[i])@olc(.40, .30)) if v > 0 else []
    u = ss((t-sz('F03', 'güçlü', 1)+.2)/2.2); P = egri([(KX+340, 520), (KX+420, 560), (KX+300, 480), (KX-60, 330)], False, 12); q = P[int(u*(len(P)-1))]; O += T(zarf(620, 400, 'altin'), tasi(q[0], q[1])@don(.12*math.sin(t*2))@olc(.12+.75*u)) if u > .02 else []; return O
ekle(b('F03', -.6), s_hep, 1.3, kam=[(b('F03'), 960, 700, 1.15), (sz('F03', 'Bu'), 960, 640, 1.1), (sz('F03', "Floransa'nın"), 900, 500, 1.15), (sz('F03', 'resmî')+.3, 800, 430, 1.3)])
_h2 = Har(20.2, 41.6, 74); FLO2, IST2, ROM2, NAP2 = _h2.B(11.25, 43.78), _h2.B(28.97, 41.01), _h2.B(12.5, 41.9), _h2.B(14.25, 40.85)
YF = [IST2, _h2.B(24.5, 39.2), _h2.B(20.2, 37.6), _h2.B(17.6, 41.0), _h2.B(14.2, 43.4), FLO2]
def spot(P, r, s=0, renk='siena'): return [Parca(daire(P[0]+r*.62*math.cos(i*1.05), P[1]+r*.62*math.sin(i*1.05), r*.40, n=7), [renk, 'tugla', 'fildis'][i % 3], 3700+s+i, ton=.05, dikis=.8) for i in range(6)]+[Parca(daire(*P, r*.44, n=8), 'tugla', 3710+s, ton=.05, dikis=.9)]
def s_yolla(t):
    a = sz('F03', 'resmî'); u = ss((t-a-.3)/3.6); O = list(_h2.parca())+nokta(IST2, 3)+spot(FLO2, 26); P, an = yolda(YF, u); O += yol_tas(YF, 'altin', u, 8, ton=.0)
    O += T(zarf(620, 400), tasi(FLO2[0]-10, FLO2[1]-84)@olc(.13))      # Floransa'nın mektubu daha evde
    O += T(zarf(620, 400, 'altin'), tasi(P[0], P[1]-40)@don(.05*math.sin(t*4))@olc(.24)); return O
ekle(sz('F03', 'resmî')-.1, s_yolla, 1.4, 'don', kam=[(sz('F03', 'resmî')+.4, 1330, 560, 1.3), (sz('F03', 'saldı'), 960, 560, 1.05), (sz('F03', 'Floransa', 1), 640, 460, 1.35), (s('F03', .5), 480, 420, 1.6)])
yerde(sz('F03', 'resmî')+.7, sz('F03', 'saldı')+.5, 'İstanbul', IST2, 84); yerde(sz('F03', 'Floransa', 1)-.5, s('F03', .3), 'Floransa', FLO2, 92)
def s_boyut(t):
    a = sz('F05', 'Floransa'); ps = sz('F05', 'papayla')-.2; g = ara(t, sz('F05', "Fatih'in")-.6, sz('F05', 'ondan')+.6); O = [p.kop(ton=p.ton+(.10*g if p.tas == 'kizil' else -.30*g)) for p in _h2.parca()]+spot(FLO2, 26)
    for i in range(9): q = -.3+i*.32; v = ara(t, ps+i*.07, ps+i*.07+.4); d = A(math.cos(q), math.sin(q)); m = ara(t, sz('F05', 'kaybediyordu')-.3, sz('F05', 'kaybediyordu')+.5); P = FLO2+d*(112-34*m+3*math.sin(t*6+i)); O += gorun(T(mizrak(0, 0, 70, 3800+i*3), tasi(*(P+d*70*.5))@don(q-1.571)@olc(.8)), v) if v > 0 else []
    return O+gorun(T(fatih_bas(t, 0, 0, 1.), tasi(IST2[0]-40, IST2[1]-128)@olc(.62)), 0)+nokta(IST2, 3)
yerde(b('F05', .1), sz('F05', 'kaybediyordu')+.2, 'Floransa', FLO2, -92); yerde(sz('F05', 'papayla')-.2, sz('F05', 'kaybediyordu')+.8, 'Roma', ROM2, 62, 56); yerde(sz('F05', "Fatih'in")+.2, s('F05', .2), 'İstanbul', IST2, -50, 72)
ekle(b('F05', -.55), s_boyut, 1.0, 'cik' if 0 else 'don', kam=[(b('F05'), 480, 420, 1.7), (sz('F05', 'şehirdi'), FLO2[0]+20, FLO2[1]+40, 2.6), (sz('F05', 'kaybediyordu')+.4, FLO2[0]+30, FLO2[1]+62, 2.4), (sz('F05', "Fatih'in")+1.2, 1040, 560, 1.06), (s('F05', .4), 1180, 560, 1.12)])
# --- üç belki
def terazi(k=1., eg=0., s=0):
    c, n = math.cos(eg), math.sin(eg); L, R_ = A(-120*c, -150-120*n), A(120*c, -150+120*n); O = [Parca(serit([(0, 110), (0, -160)], (15, 9), 4), 'altin', 3850+s, ton=-.1, dikis=.8), Parca(kutu(-70, 104, 140, 22), 'altin', 3851+s, ton=-.2, dikis=.8), Parca(serit([L, (0, -156), R_], (7, 13, 7), 6), 'altin', 3852+s, dikis=.8), Parca(daire(0, -166, 15), 'altin', 3853+s, dikis=.7)]
    for j, Q in enumerate((L, R_)): O += [Parca(serit([Q, Q+A(d, 104)], 3, 2), 'altin', 3854+s+j, ton=-.3, dikis=0) for d in (-46, 46)]+[Parca(np.vstack([daire(Q[0], Q[1]+104, 58, 30, 14, 0, math.pi)]), 'altin', 3858+s+j, ton=-.12, dikis=.8)]
    return T(O+[p for j, (Q, n_) in enumerate(((L, 4), (R_, 2))) for p in yigin(Q[0], Q[1]+100, n_, 26, s=j*20+s)], olc(k))
def el_sikisma(k=1.): return T(T(kol((-330, 90), (-210, 56), (-52, 8), 'mercan', (84, 80, 62), elo=3.3, tut=.75, manset='fildis'), tasi(20, 0)@olc(-1, 1))+T(kol((-330, 90), (-210, 56), (-52, 8), 'kizil', (84, 80, 62), elo=3.3, tut=.55, manset='altin'), tasi(-20, 0)), olc(k))
def devrik_tac(t, u): return T(uctac(.74), tasi(30*u, 26*u)@don(.05+1.25*u+.05*math.sin(t*3)*u))
MB = [(860, 330), (1240, 330), (1620, 330)]
def s_belki(t):
    O = _cd+[]; T0 = [sz('F06', 'Floransalılar')-.2, sz('F06', 'Belki', 1)-.1, sz('F06', 'Belki', 2)-.1]; T1 = T0[1:]+[s('F06', .8)]; dg = -1
    for i, (x, y) in enumerate(MB):
        g = ara(t, T0[i], T0[i]+.4)*(1-.82*ara(t, T1[i]-.15, T1[i]+.35)); v = ara(t, T0[i]-.1, T0[i]+.4); dg = i if t > T0[i] else dg
        O += [Parca(daire(x, y, 176, n=60), 'altin', 3900+i, ton=-.30+.25*g, dikis=1.1), Parca(daire(x, y, 152, n=60), 'gece', 3903+i, ton=-.25+.15*g, dikis=.8)]
        if v > 0:
            I_ = [lambda: T(el_sikisma(.52), tasi(x, y+6)), lambda: T(terazi(.80, .16*math.sin((t-T0[1])*2.2)*math.exp(-max(0, t-T0[1])*.35)), tasi(x, y+22)), lambda: T(devrik_tac(t, ara(t, sz('F06', 'düşmanı')-.2, sz('F06', 'düşmanı')+.6)), tasi(x, y+6)@olc(.9))][i](); O += kirp([p.kop(ton=p.ton-.55*(1-g), a=p.a*min(1, v*2)) for p in dus(I_, v, -60)], daire(x, y, 152, n=60))
    e = A(MB[max(0, dg)][0], 0); bk = [.2, .5, .8][max(0, dg)]; X = 1000+110*max(0, dg)+6*math.sin(t); return O+kolla(yarif(t, 370, 400, 2.1, True, bak=-bk*.6, egik=-.05, kas=.25), uzan((505, 700), (X-110, 806+6*math.sin(t*1.6)), 'kizil', (158, 144, 100), 150, elo=2.7, tut=.08, manset='altin'))
ekle(b('F06', -.75), s_belki, 1.6, kam=[(b('F06'), 900, 540, 1.02), (sz('F06', 'Belki', 1), 980, 520, 1.1), (sz('F06', 'Belki', 2), 1100, 520, 1.12), (s('F06', .4), 1160, 520, 1.16)])
# --- hançer gölgesi
def s_hancer(t):
    hn = sz('F07', 'hançerlenen')-.6; kp = sz('F07', 'kapı')-.3; ev_ = sz('F07', 'aynı'); son = sz('F07', 'olur'); O = _cd+sutunlar((90,)); X = 1330; h = ara(t, hn, hn+1.2); ge = ara(t, son+.05, s('F07', .8)); g = h*(1-ge)
    ac = ara(t, kp, kp+.9)*(1-.9*ge); O += kapi(1600, 940, 330, 600, ac, ac, 1., s=5700, kton=-.15)+kapi_isigi(1600, 940, 330, .1+.8*ac, 200, 1.)
    if g > .01:
        y1 = ara(t, kp, kp+.8); y2 = ara(t, ev_-.1, sz('F07', 'evine')+.4); xh, yh = A(1190, 330)*(1-y1)+(A(1600, 660)*(1-y2)+A(1215, 640)*y2)*y1; bh = 1.75*(1-y1)+(1.45*(1-y2)+2.0*y2)*y1; L = T(hancer(bh, 9), tasi(xh, yh)@don(.75+.25*y2)@tasi(0, 104*bh)); O += [Parca(p.P, 'kara', 3950+i, ton=-.4, dikis=0, a=.90*g, parla=0) for i, p in enumerate(L) if i != 1]
    O += [p.kop(ton=p.ton-.05) for d in (0,) for p in perde_(1760, 1960, t, 26*g)]
    return O+yarif(t, 560, 400, 2.15, True, kas=-.3*ara(t, ev_, ev_+.6), bak=-.1+.3*ara(t, hn, hn+.4), egik=.04-.08*ara(t, sz('F07', 'evine')-.1, sz('F07', 'evine')+.4), goz=1-.55*ara(t, sz('F07', 'İbadet')-.2, sz('F07', 'İbadet')+.3)*(1-ara(t, kp, kp+.3)))
def perde_(x0, x1, t, sal): from s_d import perde; return perde(x0, x1, -40, 960, 4, 'lapis', 60, t*(1+sal*.08), -.15)
ekle(b('F07', -.75), s_hancer, 1.7, kam=[(b('F07'), 640, 470, 1.36), (sz('F07', 'hükümdardı'), 700, 480, 1.3), (sz('F07', 'hançerlenen'), 960, 500, 1.1), (sz('F07', 'açan'), 1040, 540, 1.04), (s('F07', .5), 960, 530, 1.12)])
# --- dağ, deniz, yine dağ
def _pano():
    O = ufuk([('gok', .05), ('gok', .12), ('kalsedon', .0), ('siena', .05)], -20, 860, 181, x0=-60, x1=5900); r = R(21)
    for k_, (xa, xb) in enumerate(((-60, 2100), (3700, 5900))):
        X = np.linspace(xa, xb, 9)
        for j, (y, a_, ts, tn) in enumerate(((560, 230, 'gri', -.10), (690, 190, 'malakit', -.25), (820, 90, 'yesil', -.10))): P = [(x, y-a_*(r.random() if i % 2 else -.1)) for i, x in enumerate(X)]; P = (P[:-1]+[(xb, 1010+30*j)]) if k_ == 0 else [(xa, 1010+30*j)]+P[1:]; O.append(_p(P+[(xb, 1160), (xa, 1160)], ts, 3980+k_*5+j, tn, (1.57, .4, .1), n=7, sert=(0, 8, 9, 10), dikis=1.))
        O += [_p([(xa, 930 if k_ == 0 else 1090), (xa+260, 926), ((xa+xb)/2, 900), (xb-260, 926), (xb, 930 if k_ else 1090), (xb, 1160), (xa, 1160)], 'siena', 3990+k_, -.12, (1.57, .3, .1), n=7, sert=(0, 4, 5, 6), dikis=1.)]+[q for i in range(6) for q in servi(xa+140+i*340+r.random()*90, 930, 190+r.random()*120, 4000+k_*30+i*3)]
    return O
_pn = _pano(); PB = b('F08')
def pano_x(t): u = min(1, max(0, (t-PB+.6)/(sz('F08', 'Elinde')+.2-PB+.6))); return 700+4300*(u*u*(3-2*u)*.35+u*.65)
def s_pano(t):
    x = pano_x(t); O = [p for p in _pn if p.P[:, 0].max() > x-1300 and p.P[:, 0].min() < x+1300]; O = [p for p in O if p.P[:, 0].min() < 2000 or p.P[:, 0].max() > 3800 or 1]; D_ = [T(dalga(t+j*3, 800, 1140), tasi(1980+j*0, 0)@olc(.98, 1)) for j in (0,)][0]; O = [p for p in O if p.P[:, 1].max() < 720]+(kirp(D_, kutu(1900, 700, 2000, 500)) if 700 < x < 5000 else [])+[p for p in O if p.P[:, 1].max() >= 720]
    dz = ara(x, 1960, 2080)*(1-ara(x, 3660, 3800)); Z_ = T(zarf(300, 194), tasi(-176, 226)@don(.1)); at = lambda: T(atli('duk', t, 1.25, renk='mercan', kollar=(((-70, 210), (-140, 236), .85),), elde=Z_), tasi(x, 1010)@olc(-.86, .86))
    if dz < 1: O += gorun(at(), 1-dz)
    if dz > 0: O += gorun(T(T(gemi(1.35), olc(-1, 1))+T(zarf(), tasi(30, -470)@olc(.24)), tasi(x, 930+9*math.sin(t*2.2))@don(.03*math.sin(t*1.8))), dz)
    return O
ekle(PB-.75, s_pano, 1.5, sinir=(-38, -38, 5880, 1118), kam=lambda t: (pano_x(t)+40, 640, 1.18))
def s_verir(t):
    vr = sz('F08', 'Fatih')-.1; ve = sz('F08', 'verdi')-.1; O = _cd+sutunlar((140, 1790)); u = ara(t, ve, ve+1.6); M = tasi(KTX, 1040-738*KTK)@olc(KTK); K_ = golge(tam('katil', t, bk=yuz_k(t, 'katil', kas=.9), egik=.2), .9)
    if u > 0: O += oyuk(uygula(M, siluet(tam('katil', 0, egik=.2))), kenar=.7*u)
    if u < 1: O += [p.t(tasi(150*u*u, -30*u)).kop(a=p.a*(1-ara(u, .35, 1)), kalk=u*1.4) for p in T(K_, M)]
    a = sz('F08', 'Elinde'); zq = ss((t-a+.2)/1.0); el_ = ara(t, vr, vr+.6); F_ = yarif(t, 520, 380, 2.05, True, bak=-.1+.25*el_, kas=.1, egik=.03, agiz=.18*math.exp(-((t-ve)/.2)**2))
    O += T(kagit(300, 340, 0, 5)+yazi_satiri(-110, -120, 220, 10, 5)+harfler('BU ADAMI', 0, 10, 46, 'kizil', 'Cinzel_900Black.ttf', y0=5500)+harfler('BİZE VER', 0, 70, 46, 'kizil', 'Cinzel_900Black.ttf', y0=5520), tasi(1024+(1-zq)*700, 716-60*zq)@don(.06)) if zq > 0 else []
    return O+kolla(F_, uzan((652, 668), (846+10*el_, 868-10*el_+4*math.sin(t*1.4)), 'kizil', (152, 140, 98), 130, elo=2.6, tut=.95-.9*el_, manset='altin'))
ekle(sz('F08', 'Elinde')-.45, s_verir, 1.3, kam=[(sz('F08', 'Elinde')+.4, 940, 600, 1.12), (sz('F08', 'ver'), 980, 640, 1.28), (sz('F08', 'Fatih')+.2, 900, 600, 1.1), (sz('F08', 'verdi')+1.2, 1200, 580, 1.2)])
TS = ZA['bos']+3.2
def s_oda2(t):
    a = b('F09'); O = oda(TS, ZA); g = sz('F09', 'O')-.2; kn = sz('F09', 'rahat')-.1; u = ara(t, a+1.4, a+2.4)*(1); w = ara(t, kn, kn+1.2); O += [p.kop(a=p.a*min(1, u*2), kalk=.5*(1-u)) for p in T(s_ab.mektup_ac(1e9, dict(ZA, suclu=0, ad_=0), 1., np.eye(3)), tasi(620-260*w, 560+470*w)@don(-.035-.2*w)@olc(1.02-.5*w, (1.02-.5*w)*(1-.0*w)))] if u > 0 else []; return O
ekle(b('F09', -.85), s_oda2, 1.9, kam=[(b('F09'), 1180, 520, 1.15), (sz('F09', 'mektubu')+.4, 1000, 540, 1.05), (sz('F09', 'buydu'), 780, 560, 1.25), (sz('F09', 'rahat'), 960, 550, 1.1), (sz('F09', 'katili'), 1360, 480, 1.5), (s('F09', .8), 1420, 500, 1.65)])
