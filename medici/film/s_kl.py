"""K: Dört yıldız, 1610. L: Kapı, yine, 1632."""
from canli import *; from figur import _p; from esya import _kanat
from s_ab import golge, _flo, oda, oda_duvar, ZA, KX, KY, AX, AY, AK, adam_M, basi_don, fatih_bas
from s_c import _salon, pencereler, nokta, bos_, acan, tuy_kalem, kese
from s_d import iplik, ks_, korkuluk
from s_ef import SD, muhur, sutun1
from s_h import taban, sutun2, _vn
from s_i import sutun3, sutun4
from s_j import sutun5, portre, mermer
def taht(k=1.): return T([Parca(egri([(40, 0), (30, -330), (60, -430), (110, -470), (160, -430), (170, 0)], n=6, sert=(0, 5)), 'altin', 7000, -.02, .7, -.12, (.2, .5, .2), dikis=1.1), Parca(egri([(58, -20), (52, -320), (76, -400), (110, -430), (144, -400), (150, -20)], n=6, sert=(0, 5)), 'kizil', 7001, ton=-.08, dikis=.9), Parca(kutu(-130, -10, 300, 44), 'altin', 7002, ton=-.1, dikis=1.), Parca(kutu(-118, -34, 260, 30), 'kizil', 7003, ton=.0, dikis=.9), Parca(kutu(-118, 30, 34, 230), 'altin', 7004, ton=-.2, dikis=.9), Parca(kutu(126, 30, 34, 230), 'altin', 7005, ton=-.25, dikis=.9), Parca(kutu(-100, 60, 240, 160), 'porfir', 7006, ton=-.2, dikis=.8)], olc(k))
def s_duka(t):
    u = ara(t, sz('K01', 'seçim')-.1, sz('K01', 'Medici')+.1); d = ara(t, sz('K01', 'Medici')-.4, sz('K01', 'şehrin')); O = list(_salon)+pencereler((960,), 420, 190, 340); a_, on = torba(400, 520, .62, .2); O += [Parca(kutu(170, 520, 480, 30), 'agac', 7010, ton=-.1, dikis=1.), Parca(kutu(220, 548, 24, 60), 'agac', 7011, ton=-.3, dikis=.8), Parca(kutu(580, 548, 24, 60), 'agac', 7012, ton=-.3, dikis=.8)]+[p.kop(ton=p.ton-.18) for p in a_+on]
    O += [Parca(serit(P, (.6, 2.2, .6), 7), 'fildis', 7013+i, ton=.1, dikis=0, a=.6) for i, P in enumerate([[(180, 330), (250, 400), (330, 440)], [(180, 400), (240, 425), (330, 440)], [(180, 500), (250, 470), (330, 440)], [(212, 366), (222, 420), (216, 486)], [(256, 398), (262, 430), (258, 468)]])]+[Parca(daire(330+i*26, 517-(i*7 % 3)*2, 9, 4), 'gri', 7020+i, ton=.2, dikis=0, a=.7) for i in range(8)]
    O += [Parca(kutu(1180, 900, 560, 50), 'fildis', 7030, ton=-.2, dikis=1.), Parca(kutu(1120, 946, 680, 60), 'fildis', 7031, ton=-.26, dikis=1.)]; q = (1430, 900-262*.98)
    O += (gorun(tasin(sandalye(1.1, 7), 1460, 900), 1-u) if u < 1 else [])+(dus(T(taht(.98), tasi(*q)), u, -200) if u > 0 else [])
    return O+(gorun(T(oturan('dukb', t, (((-50, 240), (-126, 262), .5),)), tasi(1440, q[1]-352*.98-120*(1-d))@olc(.98)), d) if d > 0 else [])
ekle(b('K01', -.75), s_duka, 1.7, kam=[(b('K01'), 960, 540, 1.0), (sz('K01', 'torba'), 640, 520, 1.45), (sz('K01', 'yok', 1), 760, 540, 1.3), (sz('K01', 'Medici')+.2, 1300, 580, 1.2), (s('K01', .5), 1380, 540, 1.3)])
# --- öğretmen ve boru
def teleskop(k=1., u=1., s=0):
    """(0,0) göz ucu, +x yönünde uzar; u: camlar takıldı"""
    O = [Parca(A((0, -20), (190, -26), (190, 26), (0, 20)), 'kizil', 7040+s, .0, .6, -.15, (1.57, .5, .25), dikis=1.), Parca(A((180, -30), (400, -38), (400, 38), (180, 30)), 'agac', 7041+s, .0, .6, -.02, (1.57, .5, .25), dikis=1.), Parca(A((390, -42), (560, -50), (560, 50), (390, 42)), 'kizil', 7042+s, .0, .6, -.1, (1.57, .5, .25), dikis=1.)]
    O += [Parca(kutu(x-w/2, -h, w, 2*h), 'altin', 7043+s+i, ton=.0, yon=(1.57, .5, .3), dikis=.9) for i, (x, w, h) in enumerate([(4, 18, 27), (186, 22, 35), (396, 24, 47), (556, 20, 56)])]
    for i, (x, r) in enumerate([(-8, 22), (572, 48)]): O += [Parca(daire(x+(i*2-1)*160*(1-u), 0, r*.30, r, 28), 'gok', 7050+s+i, ton=.35, dikis=.9, a=min(1, u*2))] if u > 0 else []
    return T(O, olc(k))
OGR = [p.kop(ton=p.ton) for p in sirt('kara', .14, 'gri')[1]]
TX, TY, TA = 905, 560, -.62
def ucu(): return (TX+572*1.0*math.cos(TA), TY+572*math.sin(TA))
_gece = gok_(9)+[_p([(-60, 900), (300, 840), (800, 870), (1300, 820), (1980, 870), (1980, 1180), (-60, 1180)], 'yesil', 7060, -.5, (1.57, .4, .1), n=8, dikis=1.)]
def s_ogretmen(t):
    cu = ara(t, sz('K02', 'iki')-.1, sz('K02', 'cam')+.4); O = list(_gece)+T([Parca(serit([(0, 0), (-90, 420)], (12, 15), 4), 'agac', 7061, 1.5, dikis=.9), Parca(serit([(0, 0), (96, 420)], (12, 15), 4), 'agac', 7062, 1.5, dikis=.9), Parca(serit([(0, 0), (6, 440)], (12, 15), 4), 'agac', 7063, 1.5, ton=-.1, dikis=.9)], tasi(1090, 440))
    y = ucu(); O += [isik_(yildiz_(1560, 130, 20+4*math.sin(t*2)), 1., 'fildis', .7)]; O += T(teleskop(1., cu), tasi(TX, TY)@don(TA)); return O+T(OGR, tasi(840, 500+nefes(t))@olc(1.05))+korkuluk(-100, 2040, 1090, 170, 22, 'boz', 40)
ekle(b('K02', -.75), s_ogretmen, 1.7, kam=[(b('K02'), 960, 560, 1.0), (sz('K02', 'öğretmen'), 860, 560, 1.12), (sz('K02', 'camı') if any(w[0] == 'camı' for w in W_['K02']) else sz('K02', 'cam'), 1120, 460, 1.25), (sz('K02', 'göğe'), 1300, 320, 1.6)])
def jupiter(x, y, r, s=0, don_=0.):
    B_ = [(-1, -.72, 'agac', -.1), (-.72, -.42, 'fildis', -.05), (-.42, -.16, 'mercan', -.12), (-.16, .10, 'fildis', .06), (.10, .40, 'siena', .04), (.40, .68, 'fildis', -.08), (.68, 1, 'agac', -.12)]; D_ = daire(x, y, r, n=70); O = [Parca(D_, 'siena', 7080+s, dikis=1.2)]
    for i, (a, c, ts, tn) in enumerate(B_): X = np.linspace(-1.05, 1.05, 15); w = lambda q, f: q+.022*np.sin(X*7+f+don_*3); O += kirp([Parca(np.vstack([np.stack([x+X*r, y+w(a, i)*r], -1), np.stack([x+X[::-1]*r, y+(c+.022*np.sin(X[::-1]*7+i+1+don_*3))*r], -1)]), ts, 7081+s+i, .05, .9, tn, dikis=.7)], D_)
    O += kirp([Parca(daire(x+(.35-.9*((don_*.12) % 1)+.3)*r, y+.26*r, r*.17, r*.10, 26), 'kizil', 7090+s, ton=.05, dikis=.7), Parca(np.vstack([daire(x, y, r*1.02, n=30, a0=-1.2, a1=1.9), daire(x-r*.42, y-r*.16, r*1.02, n=30, a0=1.7, a1=-1.1)]), 'kara', 7091+s, dikis=0, a=.42, parla=0)], D_); return O
AYL = [(1.55, 1.9, .3, 13), (2.05, 1.25, 1.9, 15), (2.75, .8, 3.6, 18), (3.6, .5, 5.0, 16)]
def aylar(t, x, y, r, a=(1, 1, 1, 1), eg=.16):
    arka, on = [], []
    for i, (R_, w, f, q) in enumerate(AYL): th = w*t*.55+f; X, Y = x+R_*r*math.cos(th), y+eg*R_*r*math.sin(th)-.05*R_*r*math.cos(th); (on if math.sin(th) > 0 else arka).extend(gorun([Parca(daire(X, Y, q*r/150, n=26), 'fildis', 7100+i, ton=.25, yon=(.8, .5, .3), dikis=.8), Parca(daire(X-3, Y-4, q*.3*r/150, n=10), 'fildis', 7105+i, ton=.8, dikis=0)], a[i]))
    return arka, on
_gk = gok_(12, 1140, 'gece', 110)
def s_jupiter(t):
    a0 = sz('K02', 'dört')-.1; al = [ara(t, a0+i*.22, a0+i*.22+.35) for i in range(4)]; ark, on = aylar(t, 960, 500, 150, al); O = list(_gk); yo = ara(t, sz('K02', 'Dört')-.2, sz('K02', 'güne'))
    if yo > 0: O += [Parca(serit(daire(960, 500, R_*150, .18*R_*150, 60, 0, 2*math.pi*yo), 2.2, 2), 'altin', 7110+i, ton=.1, dikis=0, a=.65).t(don(-.05, 960, 500)) for i, (R_, *_) in enumerate(AYL)]
    O += ark+jupiter(960, 500, 150, 0, t*.5)+on
    return O
ekle(sz('K02', 'göğe')+.2, s_jupiter, 1.6, 'dal', pen=lambda t: daire(*ucu(), 46), kam=[(sz('K02', 'göğe'), 960, 500, 1.0), (sz('K02', 'Jüpiter'), 960, 500, 1.25), (sz('K02', 'ışık'), 960, 500, 1.0), (sz('K02', 'kimsenin'), 960, 520, .97), (sz('K02', 'Adını'), 960, 505, 1.12), (s('K02', .6), 960, 505, 1.22)])
# --- ad gökte kalır
_AR = [(-84, -66), (84, -66), (-66, 34), (66, 34)]
_ant = [q for i, x in enumerate((470, 700, 1220, 1450)) for q in [('d', x, i)]]
def sutun_(x, y, s, v, kir=0.):
    O = []; n = 5
    for j in range(n):
        q = v*1.3-.12*(n-1-j)-kir; w = max(0., q); M = tasi(x+(60+26*j)*w*(1 if (s+j) % 2 else -1), y-j*62+min(620*w*w, 40+j*64 if w > 0 else 0)*1.)@don(1.5*w*(1 if (s+j) % 2 else -1)); O += T([Parca(kutu(-34, -62, 68, 62), 'fildis', 7120+s*20+j, ton=-.12, yon=(0, .5, .2), dikis=1.)], M)
    w = max(0., v*1.3-.05-kir); return O+T([Parca(kutu(-52, -28, 104, 30), 'fildis', 7118+s*20, ton=-.05, dikis=1.)], tasi(x+80*w, y-5*62+min(700*w*w, 330 if w > 0 else 0))@don(.9*w))
def s_adgok(t):
    a = b('K03'); O = list(_gk); u = ara(t, a-.2, a+1.2); k = 1.7; C = (960, 372); v = max(0., min(1., (t-sz('K03', 'sonunda')+.2)/1.3))
    O += [Parca(serit(egri([(C[0]+x*k, C[1]+y*k) for x, y in [(-132, -162), (0, -177), (132, -162), (139, -40), (97, 98), (0, 178), (-97, 98), (-139, -40)]], n=9, sert=(0, 2, 5))[:max(3, int(72*u))], 3.5, 2), 'altin', 7200, ton=.25, dikis=.4)] if u > .03 else []
    for i, (x, y) in enumerate(_AR): R_, w, f, q = AYL[i]; th = w*a*.55+f; X0, Y0 = 960+R_*150*math.cos(th), 500+.16*R_*150*math.sin(th); r = q+(46-q)*u; O += [Parca(daire(X0+(C[0]+x*k-X0)*u, Y0+(C[1]+y*k-Y0)*u, r, n=30), 'fildis' if u < .5 else 'mercan', 7201+i, ton=.25*(1-u), yon=(.8, .5, .3), dikis=1.), isik_(yildiz_(X0+(C[0]+x*k-X0)*u, Y0+(C[1]+y*k-Y0)*u, 26+6*math.sin(t*2+i)), u, 'fildis', .8)]
    O += gorun(harfler('MEDICI', 960, 822, 118, 'altin', 'Cinzel_900Black.ttf'), ara(t, a+.1, a+1.)) if t < sz('K03', 'İnsan') or 1 else []
    g = ara(t, sz('K03', 'İnsan')-.5, sz('K03', 'elinin')+.3); O += T([_p([(-60, 1010), (960, 985), (1980, 1010), (1980, 1200), (-60, 1200)], 'boz', 7210, -.3, (1.57, .4, .1), dikis=1.)]+[p for _, x, i in [('d', 190, 0), ('d', 420, 1), ('d', 1500, 2), ('d', 1730, 3)] for p in sutun_(x, 1000, i, v, .05*i)], tasi(0, 420*(1-g))); return O
ekle(b('K03', -.7), s_adgok, 1.5, kam=[(b('K03'), 960, 540, 1.0), (sz('K03', 'İnsan'), 960, 540, 1.0), (sz('K03', 'yıkılır'), 960, 600, 1.05), (s('K03', .5), 960, 480, 1.14)])
# --- dost ve kenara itilen teleskop
_vpen = kirp(T(_vn, tasi(-20, -40)@olc(1.)), kemer(960, 760, 1100, 700, .25))
def s_dost(t):
    a = b('K04'); g = sz('K04', 'Yine')-.1; u = ss((t-g)/2.2); it = ara(t, sz('K04', 'teleskobunu')-.3, sz('K04', 'koyar')+.2); yz = t > sz('K04', 'Bir')-.2; O = duvar(-60, -60, 1980, 1140, 'malakit', 250, 116, 401, -.45)+[Parca(kemer(960, 784, 1160, 760, .25), 'fildis', 7300, ton=-.15, dikis=1.1)]+_vpen
    O += [Parca(kutu(955, 80, 10, 690), 'fildis', 7301, ton=-.3, dikis=.6)]; O += gorun(T(OGR, tasi(620-820*u, 340+8*abs(math.sin(t*5))*(0 < u < 1))@olc(1.35)), 1-ara(u, .85, 1.))
    DS = yari('dost', t, 1610, 360, 2.0, bak=-.2-.5*yz, egik=.1*yz, kas=.4*ara(u, .3, 1)); O += DS; O += masa(960, 860, 1560, 330, 'kizil', 11)
    tx = 600+240*it; O += T(teleskop(.72), tasi(tx, 806)@don(-.02+.10*it)); 
    if yz: q = 10*math.sin(t*9); O += T(kagit(300, 210, 3, 7), tasi(1240, 852)@olc(1, .45))+kolla(DS, uzan((1482, 640), (1196+q+40*((t*.7) % 1), 826+q*.3), 'malakit', (134, 122, 80), 56, elo=2.2, tut=.95, manset='altin', ton=.10))[len(DS):]+T(tuy_kalem(1.2), tasi(1180+q+40*((t*.7) % 1), 848+q*.3)@don(.5))
    if t > sz('K04', 'Dükün')-.4: e = ara(t, sz('K04', 'Dükün')-.3, sz('K04', 'işi')+.3); O += uzan((-260-520*(1-e), 1130), (tx-20-520*(1-e), 800), 'mercan', (156, 144, 98), 60, elo=2.7, tut=.1, manset='altin')
    return O
ekle(b('K04', -.7), s_dost, 1.5, kam=[(b('K04'), 900, 520, 1.0), (sz('K04', 'gitti'), 900, 540, 1.06), (sz('K04', 'arkasından'), 1300, 560, 1.3), (sz('K04', 'daha'), 960, 660, 1.2), (s('K04', .4), 1000, 720, 1.35)])
# --- A'nın kapısı: içeri girer
def s_giris(t):
    a = b('K05'); u = ss((t-a+.4)/3.); ac = ara(t, a-1.2, a-.2)*(1-ara(t, a+2.6, a+3.6)); kr = ara(t, a+2.6, a+4.2); O = [p.kop(ton=p.ton-.34-.48*kr) for p in oda_duvar(-.18)]; O += kapi(KX, KY, 380, 610, .75*ac, .75*ac, 1., s=60, kton=-.25-.25*kr)+kapi_isigi(KX, KY, 380, .1+.6*ac, 330, 1.)
    x0, y0, k0 = KX, KY-706*.72, .72; O += T([p.kop(ton=p.ton-.65*kr-.1) for p in OGR], tasi(x0+(AX-x0)*u, y0+(AY-y0)*u-abs(math.sin(t*5.2))*7*(0 < u < 1))@olc(k0+(AK-k0)*u)); return O
ekle(b('K05', -.6), s_giris, 1.4, kam=[(b('K05'), 760, 540, 1.2), (s('K05', -.6), 1060, 540, 1.05), (s('K05', .9), 1010, 550, 1.05)])
# ---- L
_dL = b('L01')-b('A01')
ZL = dict(vur=tuple(x+_dL for x in ZA['vur']), gel=sz('L01', 'Uzak')-.1, adam=b('L02'), kagit=b('L03', -.2), ad_=sz('L03', 'Adının'), suclu=sz('L03', 'suçlu')-.35, yuz=b('L04', .45))
_ON = {}
def galileo_don(t):
    """arkası dönük adam başını sonuna kadar çevirir, taşları renklenir"""
    u = (t-ZL['yuz'])/1.5; rn = ara(t, ZL['yuz']+.8, sz('L05', 'Galileo')+.4); M = adam_M(); O = []
    if u < .5: v = ss(u*2); q = basi_don(OGR, v); O += [p.kop(ton=p.ton-.55) if p.P[:, 1].max() > 100 else p.t(tasi(6*v, 0)@olc(1-.5*v, 1)).kop(ton=p.ton-.55) for p in q]
    else: v = ss(min(1, u*2-1)); F = onden(rn, goz=ara(t, ZL['yuz']+1.4, ZL['yuz']+2.0)*kirpar(t), bak=(0, 0), isilti=ara(t, sz('L05', 'Galileo'), sz('L05', 'Galileo')+.6), kas=.4); O += [p if p.P[:, 1].max() > 160 else p.t(tasi(-7*(1-v), 0)@olc(.5+.5*v, 1)) for p in F]
    return T(O, M)
def s_l(t):
    O = oda(t, ZL)
    if t >= ZL['yuz']: O = O+galileo_don(t); k = 1-ara(t, sz('L05', 'Bu'), sz('L05', 'Bu')+.9); 
    return O
ekle(903.95, s_l, .8, kam=[(904, 1010, 550, 1.05), (ZL['vur'][0]-.2, 640, 690, 1.95), (ZL['gel'], 640, 690, 1.9), (ZL['gel']+2., 720, 700, 1.45), (ZL['adam']+1.3, 1020, 560, 1.06), (ZL['kagit']+.2, 1010, 560, 1.05), (ZL['suclu']+.1, 800, 560, 1.18), (b('L04'), 860, 560, 1.15), (ZL['yuz']+1.2, 1380, 400, 1.75), (sz('L05', 'Bu', 1), 1440, 350, 2.4), (s('L05', 1.2), 1466, 335, 3.1)])
isim(sz('L05', 'Galileo'), s('L05', 1.5), 'GALILEO')
# --- yatak
_yod = duvar(-60, -60, 1980, 860, 'mercan', 260, 120, 411, -.55)+doseme(860, 1140, 960, 560, 'agac', 'siena', 3, 18, 330, 412, -.35)
def yatak(t, bx=1180, goz=1., bak=0., agiz=0., yok=False):
    O = [Parca(egri([(bx+470, 900), (bx+470, 360), (bx+520, 300), (bx+580, 360), (bx+580, 940)], n=6, sert=(0, 4)), 'agac', 7400, 1.5, .8, .0, (.1, .5, .15), dikis=1.1), Parca(egri([(bx+250, 660), (bx+300, 520), (bx+400, 470), (bx+476, 500), (bx+480, 700)], n=7), 'fildis', 7401, ton=.05, yon=(.8, .4, .15), dikis=1.)]
    ort = egri([(bx-420, 860), (bx-430, 690), (bx-330, 640), (bx-60, 618), (bx+130, 600), (bx+260, 618), (bx+330, 690), (bx+470, 720)], False, 7); ust = np.vstack([ort, A((bx+900, 720), (bx+900, -400), (bx-900, -400), (bx-900, 860))])          # yorganın üstünde kalan yer: geçişte gövde yorganın önüne çıkmasın
    if not yok: O += [q for p in T(tek(boyun()+T(govde('fildis', None, 1.), olc(1, .7, 0, 80))+bas_('galileo', goz=goz*kirpar(t, 3), bak=bak, agiz=agiz, kas=.5), 'K|galileo|yatan'), tasi(bx+330, 500+nefes(t, 1, 2))@don(.42)@olc(1.32)) for q in (kirp([p], ust) if p.P[:, 1].max() > 640 else [p])]
    O += [Parca(egri([(bx-420, 860), (bx-430, 690), (bx-330, 640), (bx-60, 618), (bx+130, 600), (bx+260, 618), (bx+330, 690), (bx+470, 720), (bx+474, 900), (bx-420, 900)], n=7, sert=(0, 8, 9)), 'lapis', 7410, .1, .9, -.05, (1.2, .5, .15), dikis=1.1)]+[Parca(serit(P, (.8, 8, 2), 8), 'lapis', 7411+i, ton=-.4, dikis=0, a=.7) for i, P in enumerate([[(bx-300, 650), (bx-280, 760), (bx-300, 890)], [(bx-60, 624), (bx-20, 740), (bx-60, 890)], [(bx+140, 606), (bx+200, 740), (bx+170, 890)]])]
    return O+[Parca(kutu(bx-460, 850, 1000, 50), 'agac', 7420, ton=-.05, dikis=1.), Parca(egri([(bx-460, 960), (bx-470, 640), (bx-440, 600), (bx-410, 640), (bx-410, 960)], n=5, sert=(0, 4)), 'agac', 7421, 1.5, ton=.02, dikis=1.)]
def bakla(x, y, a, s=0, ince=False): return [Parca(np.vstack([daire(0, 0, 36, 21, 26), daire(0, 0, 22, 9, 26)[::-1]]), 'gri', 7430+s, ton=.12, yon=(1.57, .5, .3), dikis=.9).t(tasi(x, y)@don(a))] if not ince else [Parca(egri([(-26, -6), (26, -6), (26, 6), (-26, 6)], n=4), 'gri', 7431+s, ton=-.05, dikis=.8).t(tasi(x, y)@don(a))]
def zincir(P, u, s=0):
    C = egri(P, False, 16); L_ = np.r_[0, np.cumsum(np.hypot(*np.diff(C, axis=0).T))]; n = int(L_[-1]/36); O = []
    for i in range(int(n*u)): d = i*36; j = min(len(C)-2, int(np.searchsorted(L_, d))); q = C[j]; e = C[j+1]-C[max(0, j-1)]; O += bakla(q[0], q[1], math.atan2(e[1], e[0]), s+i*3, i % 2 == 1)
    return O
def s_yatak(t):
    O = list(_yod)+pencereler((300,), 420, 200, 320); em = sz('L06', 'Emir')-.4; zi = sz('L06', 'zincire')-.2; du = sz('L06', "Dünya'nın")-.5; dk = 1-ara(t, em-.4, em+.4); hk = ara(t, sz('L06', 'hasta')-.5, sz('L06', 'yataktan'))*(1-ara(t, du-.7, du))
    v = ara(t, du, du+.6)*dk
    if v > 0: th = (t-du)*1.7; cx, cy, r = 620, 330, 190; e = (cx+r*math.cos(th), cy+.42*r*math.sin(th)); g_ = [Parca(daire(cx, cy, 58, n=40), 'altin', 7440, ton=.2, dikis=1.)]+[Parca(A((cx+66*math.cos(q-.12), cy+66*math.sin(q-.12)), (cx+96*math.cos(q), cy+96*math.sin(q)), (cx+66*math.cos(q+.12), cy+66*math.sin(q+.12))), 'altin', 7441+j, ton=.1, dikis=.7) for j, q in enumerate(np.linspace(0, 6.28, 13)[:-1])]; d_ = [Parca(daire(*e, 36, n=34), 'lapis', 7460, ton=.1, yon=(.8, .5, .3), dikis=1.)]+kirp([Parca(egri([(e[0]-26+18*math.sin(th*2+j), e[1]-14+j*20), (e[0]-4+18*math.sin(th*2+j), e[1]-22+j*20), (e[0]+12+18*math.sin(th*2+j), e[1]-4+j*20), (e[0]-8+18*math.sin(th*2+j), e[1]+6+j*20)], n=5), 'yesil', 7461+j, ton=.1, dikis=.5) for j in range(2)], daire(*e, 36, n=34)); y_ = [Parca(serit(daire(cx, cy, r, .42*r, 60, 0, 6.29), 2.6, 2), 'fildis', 7465, dikis=0, a=.6)]; O += gorun(y_+(g_+d_ if math.sin(th) > 0 else d_+g_), v)
    O += [Parca(kutu(1790, 700, 190, 200), 'agac', 7470, ton=-.1, dikis=1.), Parca(kutu(1776, 684, 220, 24), 'agac', 7471, ton=.05, dikis=.9)]+T(teleskop(.36), tasi(1786, 660)@don(-.05))
    k = sz('L06', 'Cevabın'); O += yatak(t, 1180, 1., -.3+.0*t, .0)
    w = ara(t, em, em+.8)
    if w > 0: O += T(kagit(420, 520, 9, 9), tasi(330-420*(1-w), 780)@don(-.12)@olc(.86, .70))+T(muhur(44, 95), tasi(400-420*(1-w), 890))+zincir([(340, 800), (480, 900), (600, 960), (700, 930), (735, 860)], ara(t, zi, zi+1.6), 0)
    return O
ekle(b('L06', -.8), s_yatak, 1.7, kam=[(b('L06'), 1120, 560, 1.05), (sz('L06', 'hasta'), 1330, 580, 1.45), (sz('L06', 'Suçu'), 1240, 560, 1.3), (sz('L06', "Dünya'nın"), 860, 460, 1.18), (sz('L06', 'Emir'), 820, 600, 1.1), (sz('L06', 'zincire')+.8, 620, 720, 1.35), (sz('L06', 'Cevabın')-.2, 1100, 600, 1.1), (s('L06', .6), 1450, 500, 1.9)])
# --- genç dük
_dod = duvar(-60, -60, 1980, 860, 'lapis', 260, 120, 421, -.62)+doseme(860, 1140, 960, 560, 'fildis', 'gri', 3, 18, 330, 422, -.45)
def dort_yildiz(t, a, cx=1500, cy=250): return [p for i, (x, y) in enumerate([(-110, 20), (-30, -40), (50, 26), (120, -30)]) for p in gorun([isik_(yildiz_(cx+x, cy+y, 24+5*math.sin(t*2.1+i*1.7)), 1., 'fildis', .8), Parca(daire(cx+x, cy+y, 9, n=20), 'fildis', 7500+i, ton=.5, dikis=.6)], a)]
def s_duk(t, pen_ek=[], ver=0.):
    fa = ara(t, sz('L07', 'babasının')-.6, sz('L07', 'babasının')+.1); yl = ara(t, sz('L07', 'adını')-.2, sz('L07', 'göğe')+.4); pp = ara(t, sz('L07', 'karşısında')-.4, sz('L07', 'papa')+.5); O = list(_dod)+[Parca(kemer(1450, 700, 620, 640, .2), 'fildis', 7510, ton=-.2, dikis=1.1)]+kirp(gok_(15, 900, 'gece', 60)+pen_ek, kemer(1450, 690, 560, 600, .2))+dort_yildiz(t, .35+.65*yl, 1500, 230)
    O += gorun(portre(560, 270, 'dukb', 260, 320, 50, 'malakit'), fa*(1-pp)) if fa*(1-pp) > .02 else []
    if pp > 0: px = 330-640*(1-ss(pp)); O += yari('papa3', t, px, 420, 2.2, True, kas=-.6, bak=.1)+T(uctac(1.45), tasi(px+6, 420-56*2.2*.9))
    zg = 40*ara(t, sz('L07', 'karşısında'), sz('L07', 'papa')+.4)+4*math.sin(t*1.5); DK = yari('duk', t, 1300, 380, 2.1, bak=-.2-.4*pp, kas=.7*pp, egik=.03)
    return O+T(zarf(), tasi(820+zg-760*ver, 760+40*ver)@don(-.08)@olc(.56))+kolla(DK, uzan((1160, 656), (960+zg, 770), 'gece', (150, 138, 92), 130, elo=2.5, tut=.9*(1-min(1, ver*4)), manset='altin', ton=.14))
ekle(b('L07', -.75), s_duk, 1.6, kam=[(b('L07'), 1040, 640, 1.2), (sz('L07', 'yaşında'), 1180, 500, 1.22), (sz('L07', 'babasının'), 940, 480, 1.05), (sz('L07', 'göğe'), 1260, 400, 1.3), (sz('L07', 'karşısında'), 1000, 520, 1.05), (s('L07', .5), 960, 540, 1.0)])
# --- zarf elden ele
_uz = duvar(-60, -60, 3900, 860, 'lapis', 260, 120, 431, -.62)+doseme(860, 1140, 1900, 560, 'fildis', 'gri', 3, 40, 330, 432, -.45, sag=4000)
def s_elden(t):
    d0 = sz('L08', 'Sonra')-.3; u = ss((t-d0)/1.3); g1 = sz('L08', 'Dük', 1)-.6; w = ss((t-g1)/1.5); O = list(_uz)+pencereler((960, 2100), 420, 190, 340)
    dr = math.sin((t-b('L08'))*2.4)*16*(1-u); DK = yari('duk', t, 420, 380, 2.0, True, bak=-.2, kas=-.4+.8*u, agiz=0); KT = yari('katip', t, 1760, 400, 1.9, bak=.4-.9*(u >= 1), egik=.10, agiz=.0); O += KT+(DK if u >= 1 else [])
    O += masa(1420, 880, 820, 300, 'yesil', 13); X, Y = (820-dr, 760) if u <= 0 else (820+(1210-820)*u, 760+80*u-120*math.sin(math.pi*u)); yaz = ara(t, sz('L08', 'cevabı')-.4, sz('L08', 'yazdı'))
    if u >= 1: O += T(kagit(330, 420, 0, 8), tasi(1210, 852)@olc(1.1, .42))+T([p for i in range(5) for v in [ara(t, sz('L08', 'cevabı')+i*.62, sz('L08', 'cevabı')+i*.62+.6)] if v > 0 for p in yazi_satiri(-130, -120+i*50, 260*v, 14, 70+i)], tasi(1210, 852)@olc(1.1, .42)) if t < g1 else []
    if u >= 1 and t < g1+.2: q = (t-sz('L08', 'cevabı'))/.62; f_ = max(0, q-min(4, int(max(0, q)))) if q < 5 else 1.; f_ = min(1, f_); kx, ky = 1067+286*f_, 802+int(max(0, min(4, q)))*21; O += kolla(KT, uzan((1636, 660), (kx+17, ky-20), 'gri', (128, 116, 76), 50, elo=2.1, tut=.95, manset='fildis', ton=.05))[len(KT):]+T(tuy_kalem(1.3), tasi(kx, ky)@don(.45))
    O += T(yatak(t, 2900, 1.-.75*ara(t, sz('L08', 'üzgün')-.6, sz('L08', 'üzgün')+.2), -.3), np.eye(3))
    if u < 1: O += T(zarf(), tasi(X, Y)@don(-.1)@olc(.42))+kolla(DK, uzan((552, 650), ((X if u < .5 else 1025-420*(2*u-1))-110, 780), 'gece', (142, 132, 88), 120, elo=2.4, tut=.9*(1-u), manset='altin', ton=.14))
    if t > g1: zx, zy = 1210+(2850-1210)*w, 800-190*math.sin(math.pi*w)-150*w; O += T(zarf(620, 400, 'altin'), tasi(zx, zy)@don(-.3*math.sin(math.pi*w)-.10*w)@olc(.40, .40-.10*w))
    return O
ekle(b('L08', -.7), s_elden, 1.4, sinir=(-38, -38, 3860, 1118), kam=[(b('L08'), 620, 560, 1.15), (sz('L08', 'direndi'), 620, 560, 1.2), (sz('L08', 'cevabı'), 1420, 600, 1.2), (sz('L08', 'gerekiyor')+.4, 1400, 680, 1.45), (sz('L08', 'önleyemediği'), 2820, 620, 1.1), (s('L08', .6), 2980, 580, 1.35)])
# --- tahtırevan
def tahtirevan(t, icerik='dolu', hiz=1., s=0):
    """iki katır arasında; taban ortası (0, 0). icerik: dolu, bos"""
    q = 5*math.sin(t*10*hiz)*min(1, hiz); O = [Parca(serit([(-620, -196+q), (620, -196+q)], (13, 13), 3), 'agac', 7600+s, ton=-.35, dikis=.9)]+T(at_(t, hiz, 'agac', -.10, None, 200), tasi(-440, 0)@olc(.72))+T(at_(t+.4, hiz, 'gri', -.15, None, 240), tasi(470, 0)@olc(.72))
    K = [Parca(egri([(-200, -420), (-190, -130), (190, -130), (200, -420)], n=4, sert=(0, 1, 2, 3)), 'kizil', 7601+s, .1, .8, -.05, (.1, .45, .15), dikis=1.1), Parca(kutu(-206, -150, 412, 26), 'altin', 7602+s, dikis=.9), Parca(egri([(-224, -416), (-150, -470), (0, -500), (150, -470), (224, -416)], n=8, sert=(0, 4)), 'lapis', 7603+s, ton=-.05, yon=(1.57, .4, .2), dikis=1.1), Parca(kutu(-226, -428, 452, 22), 'altin', 7604+s, dikis=.9), Parca(daire(0, -508, 15, n=20), 'altin', 7605+s, dikis=.8)]
    P = kemer(-10, -178, 236, 230, .1); K += [Parca(kemer(-10, -170, 260, 250, .1), 'altin', 7606+s, dikis=.9), Parca(P, 'gece' if icerik == 'dolu' else 'boz', 7607+s, ton=-.1 if icerik == 'dolu' else .05, dikis=.9)]
    if icerik == 'dolu': K += kirp(T(boyun()+T(govde('kara', None, 1., 'fildis', ton=.16), olc(1, .8, 0, 80))+bas_('galileo', **yuz_k(t, 'galileo', bak=-.3, kas=.5)), tasi(-10, -296)@olc(.98)), P)
    else: K += kirp([Parca(kutu(-140, -262, 280, 100), 'kizil', 7612+s, ton=-.22, dikis=.8), _p([(-122, -262), (-116, -288), (-62, -286), (-10, -268), (42, -286), (98, -288), (104, -262), (100, -238), (-10, -226), (-118, -238)], 'lapis', 7613+s, .06, n=6, dikis=.9), _p([(-52, -270), (-10, -262), (32, -270), (-10, -248)], 'lapis', 7614+s, -.35, n=6, dikis=0)], P)
    pr = 9*math.sin(t*2.4+1); K += [Parca(egri([(-128, -406), (-92+pr*.3, -300), (-104+pr, -176), (-140, -176), (-140, -406)], n=5, sert=(3, 4)), 'mercan', 7608+s, ton=-.1, dikis=.9), Parca(egri([(108, -406), (74+pr*.3, -300), (88+pr, -176), (120, -176), (120, -406)], n=5, sert=(3, 4)), 'mercan', 7609+s, ton=-.18, dikis=.9)]
    return O+T(K, tasi(0, q))+[Parca(serit([(-620, -176+q), (620, -176+q)], (13, 13), 3), 'agac', 7610+s, ton=-.1, dikis=.9)]
def s_taht(t):
    a = b('L09'); O = duvar(-60, -60, 1980, 880, 'gri', 270, 124, 441, -.30)+[Parca(kutu(-60, 870, 2040, 320), 'boz', 7620, .1, 1.2, .05, (1.57, .3, .1), dikis=1.)]+kapi(960, 880, 420, 680, .0, .0, 1., s=7630, kton=-.15); u = otur((t-a+.5)/1.6); mk = sz('L09', 'masrafını')-.35
    O += T(tahtirevan(t, 'dolu', 1.-.999*min(1, u*1.0)), tasi(960+900*(1-u), 1010)@olc(1.15)); p = kon(t, mk, .5); O += dus(T(kese(0, 0, 1.7), tasi(1290, 1030)), p, -330); return O+T(kol((1000, -420), (480, -210), (40, 10), 'gece', (160, 136, 84), elo=2.3, tut=.9*(1-ara(t, mk, mk+.2)), manset='altin', ton=.12), tasi(1290+500*(1-ara(t, mk-.7, mk-.1))+900*ara(t, mk+.5, mk+1.3), 760)) if t > mk-.8 else O
ekle(b('L09', -.7), s_taht, 1.4, kam=[(b('L09'), 960, 640, 1.05), (sz('L09', 'verdi'), 960, 700, 1.25), (sz('L09', 'masrafını'), 1120, 760, 1.35), (s('L09', .5), 1080, 760, 1.4)])
_kr = ufuk([('gri', .0), ('kalsedon', -.12), ('gri', .16), ('fildis', -.15)], -20, 760, 451)+[_p([(-900, 780), (-300, 740), (500, 770), (1300, 730), (2100, 770), (3000, 740), (3000, 1180), (-900, 1180)], 'fildis', 7650, .10, (1.57, .3, .1), n=8, dikis=1.)]
def s_sinir(t):
    a = b('L10'); du = sz('L10', 'kaldı')+.1; u = ss((t-a+1.)/(du-a+1.)); gi = sz('L10', 'Galileo')-.3; w = min(1, max(0, (t-gi)/2.3)); dn = sz('L10', 'Tahtırevan', 1)-.3; v = max(0, t-dn); O = ufuk([('gri', .0), ('kalsedon', -.12), ('gri', .16), ('fildis', -.15)], -20, 760, 451, x0=-900, x1=3000)+_kr[4:]
    O += [p for i, x in enumerate((-700, -420, 80, 420, 1240, 1500, 1980, 2300, 2650)) for p in servi(x, 800, 240+50*(i % 3), 460+i, 'gri')]; O += [q for i, (x, y, z) in enumerate(((752, 790, .42), (724, 846, .58), (676, 936, .84), (596, 1076, 1.22))) for q in (Parca(kutu(x-34*z, y-74*z, 68*z, 78*z), 'gri', 7660+i*3, .1, .5, -.08, (.2, .4, .15), dikis=.9), Parca(egri([(x-38*z, y-70*z), (x-20*z, y-88*z), (x+20*z, y-88*z), (x+38*z, y-70*z)], n=5), 'fildis', 7661+i*3, ton=.12, dikis=.8))]
    if w > 0: O += tasin(tam('galileo', t*.8, 1., egik=.12, kollar=[((-60, 220), (-110, 330), .9)]), 790-480*w, 960-738*.52, .52)
    X = 1420+700*(1-u)+max(0, v-.4)*200; don__ = math.cos(math.pi*min(1, max(0, (t-dn+.1)/.7))); don__ = don__ if abs(don__) > .12 else .12*(1 if don__ >= 0 else -1); O += T(tahtirevan(t, 'dolu' if t < gi else 'bos', 1. if u < 1 or v > .3 else 0.), tasi(X, 990)@olc(don__*.86, .86)); return O+[p.t(tasi(q, 0)) for q in (-900, 1000) for p in kar(t, 46, int(q > 0))]+kar(t, 60, 3)
ekle(b('L10', -.7), s_sinir, 1.4, sinir=(-860, -38, 2960, 1118), kam=[(b('L10'), 1300, 680, 1.12), (sz('L10', 'kaldı'), 1200, 700, 1.15), (sz('L10', 'geçti'), 860, 700, 1.12), (sz('L10', 'Tahtırevan', 1), 1300, 720, 1.2), (sz('L10', 'boş'), 1560, 740, 1.45), (s('L10', .8), 1850, 750, 1.75)])
# --- defter 6
def df_gal(): return kirp(oyuk(uygula(tasi(goz_yer(5)+14, 262)@olc(.88), siluet(tam('galileo'))), kenar=.6, ad='bosluk5'), goz_ic(5))
def df_bakir(): x = goz_yer(5); return yatik(x-26, 716, 17, 'tugla', 1, .0)+yatik(x+18, 722, 17, 'tugla', 5, -.05)+yatik(x-2, 706, 17, 'tugla', 9, .06)
def sutun6(): return df_gal()+df_bakir()+acan(5, 'duk')+ad_yaz(5, 'GALILEO')
def tumu(n=6): return taban(n)+(sutun3() if n > 2 else [])+(sutun4() if n > 3 else [])+(sutun5() if n > 4 else [])+(sutun6() if n > 5 else [])
def s_d6(t):
    c = b('L11'); v = kon(t, c-.05, .5); f = kon(t, sz('L11', 'aylık')-.35, .55); O = taban(6)+sutun3()+sutun4()+sutun5()+(dus(df_gal(), v, -60) if v > 0 else bos_(5)); return O+dus(df_bakir(), f, -160)+acan(5, 'duk')+gorun(ad_yaz(5, 'GALILEO'), ara(t, sz('L11', 'Galileo')-.2, sz('L11', 'Galileo')+.3))
ekle(b('L11', -.8), s_d6, 1.5, sinir=SD, kam=[(b('L11'), 2830, 440, 1.25), (sz('L11', 'Bedel'), 2830, 566, 1.05), (sz('L11', 'masraf'), 2830, 600, 1.25), (s('L11', 1.2), 1900, 540, .52)])
