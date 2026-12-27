"""M: Bir beden kadar evren, 1633–1642. N: Hiçbir şey götürülmeyecek, 1737."""
from canli import *; from figur import _p; from esya import _kanat
from s_ab import golge, _flo, fatih_bas
from s_c import _salon, pencereler, nokta, bos_, acan, tuy_kalem
from s_d import iplik, ks_, korkuluk
from s_ef import SD, muhur
from s_g import pul, giysi
from s_h import taban, fatih_madalya
from s_i import pul_zarf
from s_j import mermer, portre, keski, tokmak, lahit, _yontu, heykelb
from s_kl import jupiter, aylar, tumu, teleskop, _gk, AYL
def diz(kim, t, kollar=(((-60, 230), (-130, 214), .8),), egik=.2, ton=None, **y_):
    """diz çökmüş kişi, sola bakar; baş (0,0), diz ve yer y=470"""
    q = KIM[kim]; r = q['renk']; tn = q['ton'] if ton is None else ton; te = q['y'].get('ten', 'ten'); O = []
    O += [_p([(-66, 290), (-92, 380), (-98, 462), (-40, 474), (150, 474), (236, 468), (228, 432), (120, 404), (92, 330)], r, 86, tn-.08, (.7, .45, .15), n=8, sert=(3, 5), dikis=.9), Parca(serit([(-40, 330), (-62, 400), (-58, 466)], (.6, 7, 4), 7), r, 87, ton=tn-.5, dikis=0, a=.6), Parca(serit([(60, 340), (40, 420), (150, 462)], (.6, 7, 2), 7), r, 88, ton=tn-.5, dikis=0, a=.6)]
    O += boyun(te)+[_p([(4, 66), (-34, 86), (-60, 128), (-68, 220), (-72, 312), (-30, 352), (70, 352), (92, 320), (82, 210), (68, 118), (36, 76)], r, 89, tn, (.15, .5, .14), n=9, dikis=.9)]
    if q['ic']: O += [_p([(-22, 82), (-34, 100), (-48, 200), (-52, 312), (-24, 330), (-18, 200), (-6, 96)], q['ic'], 95, .02, (.1, .4, .1), n=7, dikis=.6)]
    O += T(bas_(kim, **yuz_k(t, kim, **y_)), don(-egik, 14, 56))
    for i, w in enumerate(kollar): O += kol((22-30*i, 134), *w[:2], r, (62, 54, 36), 400, tn+.04-.1*i, tut=w[2], elo=1.08, ten=te)
    return tek(O, f'K|{kim}|diz')
_hol = duvar(-60, -60, 1980, 800, 'karanlik', 300, 140, 471, -.15)+doseme(800, 1140, 960, 560, 'gri', 'karanlik', 5, 18, 330, 472, -.45)+[p for x in (150, 1770) for p in [Parca(kutu(x-70, -60, 140, 900), 'gri', 8000+x, .1, .8, -.38, (.1, .5, .15), dikis=1.), Parca(kutu(x-96, 800, 192, 56), 'gri', 8001+x, ton=-.42, dikis=.9)]]
_YZ = [(620+R(77+i).random()*680, 120+R(177+i).random()*420, 10+14*R(277+i).random()) for i in range(26)]
def s_diz(t):
    a = b('M01'); O = list(_hol)+[Parca(kutu(560, 60, 800, 540), 'altin', 8010, ton=-.3, dikis=1.), Parca(kutu(580, 80, 760, 500), 'gece', 8011, .1, 1., -.05, dikis=.9)]+[Parca(serit(daire(960, 330, 90+70*i, 55+44*i, 50, 0, 6.29), 2, 2), 'altin', 8012+i, ton=0, dikis=0, a=.5) for i in range(4)]; L0 = sz('M01', 'lanetlediğini')-1.4
    for i, (x, y, r) in enumerate(_YZ): v = 1-ara(t, L0+i*.13, L0+i*.13+.5); O += gorun([isik_(yildiz_(min(1310, max(610, x)), y, r*(1+.1*math.sin(t*3+i))), 1., 'fildis', .7)], v) if v > 0 else []
    O += [isik_(A((900, 800), (1020, 800), (1500, 1100), (560, 1100)), .20, 'altin', .3)]; k = .80; Y = 1000-470*k
    return O+T(diz('galileo', t, (((-84, 214), (-150, 170), .9), ((-80, 224), (-146, 190), .9)), .16, agiz=konusur(t, 'M01'), kas=.7, bak=-.3), tasi(990, Y)@olc(k))+T(kagit(170, 220, 5, 11), tasi(990-176*k, Y+128*k)@don(-.1)@olc(.62))
ekle(b('M01', -.8), s_diz, 1.8, kam=[(b('M01'), 960, 540, 1.0), (sz('M01', 'yanlış'), 960, 600, 1.15), (sz('M01', 'okudu'), 950, 700, 1.6), (s('M01', .8), 930, 720, 1.75)])
# --- gözleri söner
def s_goz(t):
    so = sz('M02', 'gözleri')+.1; g = 1-ara(t, so, so+1.1); O = [p.kop(ton=p.ton-.35*(1-g)) for p in duvar(-60, -60, 1980, 1140, 'boz', 250, 116, 481, -.45)]+[Parca(kemer(560, 720, 460, 560, .3), 'gri', 8100, ton=-.2, dikis=1.1)]+kirp([p.kop(a=p.a, ton=p.ton-.5*(1-g)) for p in gok_(21, 900, 'gece', 60)], kemer(560, 710, 410, 510, .3))+kafes(560, 712, 410, 512, 5, s=20)
    O += [p.kop(ton=p.ton-.25*(1-g)) for p in yari('galileo', t, 1260, 400, 2.4, bak=-.4, goz=max(.02, g), kas=.6, egik=.06)]; M_ = mum(860, 900, 200, t, 3, max(.0, g)); return O+[Parca(kutu(560, 896, 640, 40), 'agac', 8110, ton=-.1, dikis=1.)]+M_+([Parca(kutu(-60, -60, 2040, 1240), 'kara', 8111, dikis=0, a=.55*(1-g), parla=0)] if g < 1 else [])
ekle(b('M02', -.75), s_goz, 1.6, kam=[(b('M02'), 860, 540, 1.0), (sz('M02', 'gözleri'), 1160, 460, 1.4), (sz('M02', 'söndü')+.9, 1200, 420, 1.9)])
_otg = siluet(oturan('galileo', 0, (((-50, 240), (-126, 262), .5),)))
_sam = [(960+(i/240-.5)*2300+60*math.sin(i*2.1), 560+(i/240-.5)*-620+(R(900+i).normal())*70, 1.5+4.5*R(1200+i).random()**3) for i in range(240)]
def evren(t, k=1.):
    O = [Parca(kutu(-2500, -2500, 7000, 6000), 'gece', 8199, dikis=0)]+list(_gk)+[isik_(yildiz_(x, y, r*1.5), .85, 'fildis', .7) for x, y, r in _sam]; ark, on = aylar(t, 700, 420, 110); O += ark+jupiter(700, 420, 110, 0, t*.5)+on
    return O+[Parca(daire(1420, 700, 64, n=40), 'altin', 8200, ton=.15, dikis=1.), Parca(daire(1420+190*math.cos(t*.8), 700+66*math.sin(t*.8), 22, n=26), 'lapis', 8201, ton=.15, dikis=.9), Parca(serit(daire(1420, 700, 190, 66, 60, 0, 6.29), 2, 2), 'altin', 8202, dikis=0, a=.5)]+T([p for i, (x, y) in enumerate([(0, 0), (90, -60), (190, -40), (260, 40)]) for p in [isik_(yildiz_(x, y, 20), .95, 'fildis', .8)]], tasi(1240, 210))
OTX, OTY = 960, 560
def s_evren(t):
    a = sz('M02', 'Şimdi')-.2; c = sz('M02', 'sığdığı')+.5; u = ara(t, a, c); K = 16*(1.02/16)**u; kz = 1.-.24*u; O = []
    if u > .02: O += duvar(-60, -60, 1980, 900, 'karanlik', 250, 116, 491, -.3)+doseme(900, 1140, 960, 640, 'gri', 'karanlik', 3, 16, 330, 492, -.55)+tasin(sandalye(1.32, 3), OTX+18, OTY+(612-250)*1.02)
    P = uygula(tasi(OTX, OTY)@olc(K)@tasi(-10, -250), _otg); et_ = (lambda L: etiket(L, 'M|yildiz|adam')) if u > .9 else list; return O+et_(kirp(T(evren(t), tasi(960+188*u, 540+31*u)@olc(kz)@tasi(-960, -540)), P)+([Parca(serit(np.vstack([P, P[:1]]), 3.5, 1), 'fildis', 8210, ton=.2, dikis=0, a=.8)] if u > .3 else []))
ekle(sz('M02', 'dostuna')-.5, s_evren, 1.6, kam=[(sz('M02', 'Gökyüzünü'), 760, 470, 1.5), (sz('M02', 'büyütmüştüm')+.3, 960, 540, 1.0), (sz('M02', 'Şimdi'), 960, 540, 1.0), (s('M02'), 960, 560, 1.05), (s('M02', .8), 960, 560, 1.12)])
# --- görkemli mezar: önce altın çizgi, sonra papa
_BUS = boyun()+[_p([(-34, 80), (-58, 104), (-52, 132), (46, 132), (56, 104), (34, 80), (0, 90)], 'fildis', 8303, dikis=.8)]
def mezar(x, y, kim=None, k=1., s=0, ters=False):
    """kendi tasarımımız: kaide, lahit, üstünde baş"""
    O = [Parca(kutu(-230, -60, 460, 60), 'gri', 8300+s, ton=-.1, dikis=1.), Parca(kutu(-200, -330, 400, 274), 'fildis', 8301+s, .1, .8, -.12, (.1, .45, .15), dikis=1.), Parca(kutu(-236, -362, 472, 38), 'fildis', 8302+s, ton=-.02, dikis=1.)]+lahit(0, -470, 1.2, 60+s)
    if kim: O += etiket(T([p.kop(ton=max(-.10, p.ton)) for p in mermer(_BUS+bas_(kim), .0)], tasi(0, -540-136)@olc(1.05)), f'M|bust|{kim}')
    return T(O, tasi(x, y)@olc(-k if ters else k, k))
_kil = duvar(-60, -60, 1980, 860, 'fildis', 290, 134, 501, -.42)+doseme(860, 1140, 960, 520, 'tugla', 'fildis', 4, 18, 330, 502, -.35)+pencereler((960,), 480, 200, 360)
_mzc = [serit(np.vstack([q, q[:1]]), 6.5, 1) for q in [kutu(-230, -60, 460, 60), kutu(-200, -330, 400, 274), kutu(-236, -362, 472, 38), kutu(-170, -470, 340, 108), egri([(-180, -470), (-150, -520), (0, -550), (150, -520), (180, -470)], n=6, sert=(0, 4)), uygula(tasi(0, -676)@olc(1.05), siluet(boyun()+bas_('galileo')))]]
def yildizli(P, t, s=0, o=(-900, -500)): return etiket(kirp(T(evren(t), tasi(*((P.min(0)+P.max(0))/2))@olc(max(np.ptp(P[:, 0])/1100, np.ptp(P[:, 1])/900))@tasi(*o)), P)+[Parca(serit(np.vstack([P, P[:1]]), 2.6, 1), 'fildis', 8320+s, ton=.2, dikis=0, a=.8)], 'M|yildiz|adam')
def s_mezar(t):
    a = b('M03'); g0 = sz('M03', 'karşısında')-.2; hs = sz('M03', 'hoş')-.2; v = 1-ara(t, hs, hs+1.); pp = ara(t, sz('M03', 'Papa')-.2, sz('M03', 'hoş')+.3)*(1-ara(t, sz('M03', 'yine')-.3, sz('M03', 'yine')+.6)); O = list(_kil)+mezar(420, 960, 'mik', .95)
    O += [Parca(uygula(tasi(1500, 960)@olc(-.95, .95), P[:max(4, int(len(P)//2*ara(t, g0+i*.3, g0+i*.3+1.2)))] if 0 else P), 'altin', 8330+i, ton=.12, dikis=.9, a=v*ara(t, g0+i*.32, g0+i*.32+.7)) for i, P in enumerate(_mzc)] if v > 0 else []
    if pp > 0: px = 1560+620*(1-ss(pp)); O += yari('papa3', t, px, 440, 2.0, kas=-.7, bak=-.1)+T(uctac(1.35), tasi(px-6, 440-56*2.0*.9))
    dk = ara(t, sz('M03', 'Dük', 1)-.3, sz('M03', 'Dük', 1)+.4); return O+(gorun(yari('duk', t, 960, 460, 1.7, bak=.5, kas=.8, egik=.14), dk) if dk > 0 else [])
ekle(b('M03', -.75), s_mezar, 1.6, kam=[(b('M03'), 960, 560, 1.05), (sz('M03', "Michelangelo'nun"), 760, 560, 1.12), (sz('M03', 'görkemli')+.4, 1160, 560, 1.12), (sz('M03', 'Papa'), 1100, 540, 1.02), (sz('M03', 'bekledi'), 960, 540, 1.1)])
_kul = ufuk([('gece', -.05), ('porfir', -.1)], -20, 900, 511)+duvar(420, -60, 1500, 900, 'fildis', 250, 116, 512, -.40)+[Parca(kutu(-60, 860, 2040, 330), 'gri', 8400, .1, 1.2, -.38, (1.57, .3, .1), dikis=1.)]
_TUG = [(j, i, 700+i*86-(j % 2)*43, 876-(j+1)*50) for j in range(12) for i in range(7)]
def tuglalar(v, geri=False):
    """v: 0 açık, 1 örülü. her tuğla sırayla"""
    N_ = kemer(960, 880, 420, 610, .3); O = []; n = len(_TUG)
    for q, (j, i, x, y) in enumerate(_TUG): w = min(1., max(0., (v*1.12-q/n)*9)); O += [Parca(kutu(x, y, 82, 46), 'tugla', 8420+q, None, .8, -.18+.08*math.sin(q*2.3), (.1, .3, .1), dikis=.8, a=min(1, w*2), kalk=1.2*(1-otur(w))).t(tasi(0, -150*(1-otur(w))))] if w > 0 else []
    return etiket(kirp(O, N_), 'tugla')
def hucre(t, v, g=1.):
    N_ = kemer(960, 880, 420, 610, .3); P = uygula(tasi(960, 872-738*.74)@olc(.74), siluet(tam('galileo'))); O = list(_kul)+[Parca(kemer(960, 884, 470, 660, .3), 'gri', 8401, ton=-.12, dikis=1.1), Parca(N_, 'kara', 8402, ton=-.3, dikis=1.)]
    return O+gorun(yildizli(P, t), 1-ara(v, .01, .10))+[Parca(daire(x_, y_, 3.4+1.2*math.sin(t*2+x_), n=10), 'fildis', 8480+i, ton=.5, dikis=0, a=ara(v, .02, .12), parla=0) for i, (x_, y_) in enumerate(((842, 470), (930, 410), (1010, 500), (1082, 430), (880, 590), (985, 640), (1068, 600), (836, 720), (945, 760), (1050, 740)))]+tuglalar(max(0, (v-.10)/.90))
def kirp_iki(L, N_): return L
def s_hucre(t):
    a = sz('M03', 'kulesinin')-.6; v = min(1, max(0, (t-a-.3)/3.3)); O = hucre(t, v); k = ara(t, sz('M03', 'odaya')+.1, sz('M03', 'koydular')+.5); return O+T(can_(1.15, .05*math.sin(t*2)), tasi(960, 120))*0+([Parca(kutu(-60, -60, 2040, 1240), 'kara', 8410, dikis=0, a=.66*k, parla=0)] if k > 0 else [])
ekle(sz('M03', 'çan')-.7, s_hucre, 1.2, kam=[(sz('M03', 'kulesinin'), 960, 560, 1.0), (s('M03', .4), 960, 640, 1.4)])
# ---- N
def s_sok(t):
    a = b('N01'); v = 1-ara(t, sz('N01', 'duvarı')-1.2, sz('N01', 'söktüler')+.5); O = hucre(t, v); g = 1-ara(t, a-.7, a+.4); O += [p for i, x in enumerate((330, 470, 610, 1310, 1450, 1590)) for p in mum(x, 1000+20*(i % 2), 130, t, i, ara(t, a+.2*i, a+.5+.2*i))]; return O+([Parca(kutu(-60, -60, 2040, 1240), 'kara', 8410, dikis=0, a=.62*g, parla=0)] if g > 0 else [])
ekle(b('N01', -.8), s_sok, .9, kam=[(b('N01'), 960, 640, 1.4), (sz('N01', 'duvarı'), 960, 600, 1.12), (sz('N01', 'söktüler')+.5, 960, 620, 1.15)])
BO = (-672, -120)
PRF = [('bellini', 'porfir'), ('usta', 'yesil'), ('katip', 'kara'), ('dost', 'lapis')]
def s_tasi(t):
    a = sz('N01', "Galileo'yu")-.5; u = ss((t-a+.4)/3.1); ot = ara(t, sz('N01', "Michelangelo'nun")+.2, sz('N01', 'karşısına')); O = list(_kil)+mezar(420, 960, 'mik', .95)+mezar(1500, 960, None, .95, 40, True); y = 14*abs(math.sin(t*4.6))*(0 < u < 1); X = 2150-1250*u; cek = ara(t, sz('N01', 'tam'), sz('N01', 'tam')+1.)
    tasiyan = lambda i: tasin(tam(PRF[i][0], t+i*.3, 1. if u < 1 else 0., renk=PRF[i][1], ton=-.05, kollar=[((-64, 236), (-84, 208+(y-[0, 0, 20, 20][i])/-.62), .95)]), X+[-250, 250, -120, 120][i]-900*0, 1000-738*.62+[0, 0, 20, 20][i], .62)
    bx, by = X, 548-y; P = uygula(tasi(bx+(1500-bx)*ot, by*(1-ot)+(960-676*.95)*ot-120*math.sin(math.pi*ot))@olc(1.12-.10*ot), siluet(_BUS+bas_('galileo')))
    O += tasiyan(0)+tasiyan(1); O += [Parca(kutu(bx-330, by+118, 660, 26), 'agac', 8500, ton=-.1, dikis=1.)]+yildizli(P, t, 5, BO) if ot <= 0 else [Parca(kutu(bx-330, by+118, 660, 26), 'agac', 8500, ton=-.1, dikis=1., a=1-ara(ot, .5, .95))]*(ot < .95)
    return O+tasiyan(2)+tasiyan(3)+(yildizli(P, t, 5, BO) if ot > 0 else [])
ekle(sz('N01', "Galileo'yu")-.5, s_tasi, 1.4, kam=[(sz('N01', 'profesörler'), 1200, 620, 1.12), (sz('N01', 'tam'), 960, 560, 1.0), (s('N01', .6), 960, 540, 1.04)])
# --- her şeyi isteyen mektup
def s_hersey(t):
    a = b('N02'); O = list(_flo); bu = sz('N02', 'büyükleri')-.5; hr = sz('N02', 'Bu')-.3; w = ara(t, hr, hr+2.6)
    if t > bu:
        for i, kim in enumerate(('avr1', 'avr2', 'avr3', 'avr4')): v = kon(t, bu+i*.2, .5); q = 1-ara(t, hr-.6, hr+.2); O += gorun(dus(pul(A([260, 640, 1280, 1660][i], 250), bas_(kim, bak=.0), 118, ['porfir', 'lapis', 'yesil', 'kizil'][i], i*3), v, -160), q)
        z = (t-sz('N02', 'çoktan')+.2)/3.; X = [260, 640, 1280, 1660]; n = min(2.999, max(0, z*3)); i = int(n); f = ss(n-i); 
        if 0 < z and t < hr: O += T(zarf(), tasi(X[i]+(X[i+1]-X[i])*f, 460-90*math.sin(math.pi*f))@olc(.34))
    if w > 0: O += [Parca(kutu(-60, -60, 2040, 1240), 'kara', 8610, dikis=0, a=.52*w, parla=0)]; O += T(zarf(), tasi(960, -420+800*w+6*math.sin(t*1.4))@don(-.03)@olc(2.1))
    return O
def s_tahtbos(t):
    """son dük gider, tacı boş tahtta kalır"""
    from s_kl import taht; from s_c import _salon
    c = sz('N02', 'öldü')-.25; v = ara(t, c, c+.55); O = list(_salon)+pencereler((560, 1360), 440, 200, 360)+[Parca(kutu(700, 900, 560, 50), 'fildis', 8600, ton=-.2, dikis=1.), Parca(kutu(640, 946, 680, 60), 'fildis', 8601, ton=-.26, dikis=1.)]; q = (950, 900-262*.98); hx, hy = 960, q[1]-352*.98
    O += T(taht(.98), tasi(*q))+(gorun(T(oturan('sonduk', t, (((-50, 240), (-126, 262), .5),), egik=.06), tasi(hx, hy)@olc(.98)), 1-v) if v < 1 else []); d = min(1, max(0, (t-c-.1)/.62)); z = d*d if d < 1 else 1-.05*abs(math.sin((t-c-.72)*9))*math.exp(-(t-c-.72)*4)
    return O+T(tac_(), tasi(hx-10*z, hy+(q[1]-32+34*1.5-hy)*z)@don(.5*math.sin(math.pi*d)+.06*z)@olc(1.0+.5*z))
ekle(b('N02', -.75), s_tahtbos, 1.6, kam=[(b('N02'), 960, 560, 1.15), (sz('N02', 'öldü')+.5, 960, 600, 1.35), (sz('N02', 'yoktu')+.4, 960, 600, 1.5)])
ekle(sz('N02', 'Avrupa')-.55, s_hersey, 1.4, kam=[(sz('N02', 'büyükleri'), 960, 540, 1.0), (sz('N02', 'sormadan'), 960, 540, 1.04), (s('N02', .6), 960, 540, 1.0)])
# --- madde
def tablo_deniz(x, y, w, h, s=0): return cerceve(x, y, w, h, T(ufuk([('mercan', -.1), ('altin', .1), ('deniz', .0), ('deniz', -.15)], 0, 600, 520+s, x0=-60, x1=900)+T(gemi(.9), tasi(430, 430)), tasi(x-w/2-10, y-h/2)@olc(w/800)), s=s)
def tablo_cicek(x, y, w, h, s=0): from s_g import dal_; return cerceve(x, y, w, h, T([p for i in range(3) for p in T(dal_(0, 0, 1., 5+i), don(-1.2-.35*(i-1)))]+[_p([(-60, 0), (-80, 90), (-40, 170), (40, 170), (80, 90), (60, 0)], 'lapis', 8700+s, n=6, dikis=.9)], tasi(x, y+h*.18)@olc(w/420)), s=s, zem='fildis')
def tablo_dag(x, y, w, h, s=0): return cerceve(x, y, w, h, T(ufuk([('gok', .1), ('kalsedon', .1), ('malakit', -.1), ('yesil', -.1)], 0, 600, 530+s, x0=-60, x1=900)+[q for i in range(3) for q in servi(180+i*230, 560, 330+40*i, 8710+i)], tasi(x-w/2-10, y-h/2)@olc(w/800)), s=s)
def kitap(x, y, n, s=0, k=1.): return [p for i in range(n) for p in [Parca(kutu(x+i*40*k, y-(150+18*((i*5) % 4))*k, 37*k, (150+18*((i*5) % 4))*k), ['kizil', 'yesil', 'lapis', 'siena', 'porfir'][(i+s) % 5], 8720+s*10+i, .1, .7, -.1, (0, .5, .15), dikis=.9), Parca(kutu(x+i*40*k+4*k, y-120*k, 29*k, 8*k), 'altin', 8740+s*10+i, dikis=.4)]]
def s_madde(t):
    a = b('N03'); ot = sz('N03', 'oturdu')-.4; md = sz('N03', 'madde')-.4; mz = sz('N03', 'götürülmeyecek')-.25; O = duvar(-60, -60, 1980, 1140, 'yesil', 270, 124, 541, -.50); w = [ara(t, sz('N03', q)-.3, sz('N03', q)+.4) for q in ('Resimler', 'heykeller', 'kitaplar')]
    O += [p.kop(ton=p.ton-.5*(1-w[0])) for p in tablo_deniz(420, 230, 300, 230, 60)+tablo_cicek(780, 230, 220, 270, 90)]+[p.kop(ton=p.ton-.5*(1-w[1])) for p in T(heykelb(0, 1100, 470, .95, False, 90, .0, burun=.8, kemer_=.3), np.eye(3))]+[p.kop(ton=p.ton-.5*(1-w[2])) for p in [Parca(kutu(1300, 372, 480, 28), 'agac', 8750, ton=-.05, dikis=1.)]+kitap(1320, 372, 11)]
    ge = ara(t, a+.4, sz('N03', 'Anna')); AM = yari('annamaria', t, 1420, 470, 2.0, bak=-.2, kas=-.3, agiz=.0, egik=.04+.05*ara(t, md, md+.5), onde=dantel()); O += AM
    kr = ara(t, sz('N03', 'Yeni')-.3, sz('N03', 'sahiplerle')+.4); O += gorun(yari('avr2', t, 330-200*(1-kr), 470, 1.9, True, bak=-.1, kas=.5*w[2]), kr) if kr > 0 else []
    O += masa(960, 900, 1760, 300, 'kizil', 15); K_ = tasi(900, 960)@olc(1.15, .46); O += T(kagit(560, 420, 0, 13), K_)+T([p for i in range(3) for p in yazi_satiri(-220, -150+i*36, 420, 11, 90+i)], K_)
    n = ara(t, md, md+1.); O += T([p for i, q in enumerate((n,)+tuple(w)) for p in (yazi_satiri(-220, -30+i*44, 420*q, 17, 100+i, 'kizil', -.1) if q > .05 else [])], K_)
    if md-.3 < t < mz-.6: z = (t*.8) % 1; O += kolla(AM, uzan((1290, 734), (706+330*z, 916+40*max(w)), 'porfir', (138, 124, 80), 110, tut=.95, manset='fildis', ton=.14))[len(AM):]+T(tuy_kalem(1.4), tasi(690+330*z, 936+40*max(w))@don(.5))
    if t > mz-.6: v = ara(t, mz-.6, mz-.1)-.55*ara(t, mz+.15, mz+.5); O += (T(muhur(66, 150, .55), tasi(1080, 1030)) if t > mz else [])+kolla(AM, uzan((1290, 734), (1120, 830+130*v), 'porfir', (138, 124, 82), 110, elo=2.4, tut=.95, manset='fildis', ton=.14))[len(AM):]+T([Parca(kutu(-20, -90, 40, 90), 'agac', 8760, dikis=.9), Parca(kutu(-42, -4, 84, 26), 'altin', 8761, dikis=.9)], tasi(1086, 880+128*v))
    return O
ekle(b('N03', -.75), s_madde, 1.7, kam=[(b('N03'), 1360, 520, 1.3), (sz('N03', 'Maria'), 1380, 480, 1.4), (sz('N03', 'masaya')+.3, 960, 560, 1.0), (sz('N03', 'yazdırdı'), 960, 720, 1.3), (sz('N03', 'Resimler'), 960, 540, 1.02), (sz('N03', 'burada'), 960, 540, 1.0), (sz('N03', 'götürülmeyecek'), 1040, 800, 1.55), (s('N03', .5), 1040, 800, 1.6)])
yanda(sz('N03', 'Anna')-.05, sz('N03', 'Yeni')-.1, 'ANNA MARIA', 520, 760, 84, (250, 224, 160))
# --- salon
def tac_mucevher(x, y, k=1., s=0): return T([Parca(daire(0, 0, 60, n=8), 'altin', 8800+s, dikis=.9), Parca(daire(0, 0, 40, n=8), ['kizil', 'malakit', 'lapis', 'mercan'][s % 4], 8801+s, ton=.1, yon=(.8, .5, .4), dikis=.9), Parca(A((-22, -14), (0, -30), (6, -6), (-12, 4)), 'fildis', 8802+s, ton=.6, dikis=0, a=.6)], tasi(x, y)@olc(k))
def ibrik(x, y, u, k=1., s=0): return T([_p([(-50, -150), (-34, -110), (-74, -40), (-60, 20), (-40, 40), (40, 40), (60, 20), (74, -40), (34, -110), (50, -150)], 'gri', 8810+s, .22, (.2, .5, .35), n=6, sert=(0, 9), dikis=1.).t(tasi(0, 40)@olc(1+.7*u, 1-.88*u)@tasi(0, -40)), Parca(daire(0, 44, 60+120*u, 6+12*u, 30), 'gri', 8811+s, ton=.30, yon=(1.57, .4, .3), dikis=.8)], tasi(x, y)@olc(k))
def salon_(t, w):
    """tablolarla dolu salon; w: aydınlanma 0..1 (her eser sırayla)"""
    O = duvar(-60, -60, 1980, 760, 'kizil', 330, 150, 551, -.48)+doseme(760, 1140, 960, 560, 'fildis', 'gri', 4, 18, 330, 552, -.30); E = [tablo_deniz(300, 260, 340, 260, 100), tablo_cicek(680, 270, 250, 320, 130), portre(960, 290, 'cosimo', 210, 270, 160), tablo_dag(1290, 260, 330, 260, 190), portre(1640, 290, 'lorenzo', 230, 300, 220, 'lapis'), heykelb(0, 480, 830, .95, True, 170, .04, burun=.8, kemer_=.2), heykelb(0, 960, 850, 1.05, False, 180, .04, burun=.9, kemer_=.5, yas=.6), heykelb(0, 1450, 830, .95, False, 170, .04, burun=.6)]
    for i, q in enumerate(E): v = min(1, max(0, w*1.5-i*.07)); O += [p.kop(ton=p.ton-.62*(1-v)) for p in q]
    return O
def s_eser(t):
    a = b('N04'); e = ara(t, sz('N04', 'eritildi')-.4, sz('N04', 'eritildi')+.8); am = sz('N04', 'Ama')-.3; w = ara(t, am, sz('N04', 'çoğu')); O = salon_(t, .25+.75*w if t > am else .25*0+.1); k = 1-ara(t, am-.1, am+.7)
    if k > 0: O += gorun([Parca(kutu(250, 900, 1420, 60), 'agac', 8850, ton=-.1, dikis=1.)]+[p for i, x in enumerate((420, 640, 860)) for p in ibrik(x, 862, min(1, e*1.2-.1*i) if e > .1*i else 0, 1.15, i*3)]+[p for i, x in enumerate((1080, 1240, 1400, 1560)) for v in [1-ara(t, sz('N04', 'gizlice')-.3+i*.24, sz('N04', 'gizlice')+.15+i*.24)] for p in gorun(tac_mucevher(x, 846, .9, i), v)], k)
    return O
ekle(b('N04', -.7), s_eser, 1.4, kam=[(b('N04'), 760, 760, 1.35), (sz('N04', 'gizlice'), 1180, 760, 1.35), (sz('N04', 'Ama'), 960, 540, 1.0), (sz('N04', 'heykellerin'), 960, 540, 1.04), (s('N04', .5), 960, 500, 1.15)])
# --- son göz
def df_hepsi():
    x = goz_yer(6); return kirp(T(salon_(0., 1.), tasi(x, 330)@olc(.36)@tasi(-960, -400)), goz_ic(6))
_dh = None
def sutun7():
    global _dh
    _dh = _dh or df_hepsi(); return list(_dh)+acan(6, 'annamaria')+ad_yaz(6, 'HER ŞEY')
def s_d7(t):
    c = b('N05'); return tumu(6)+[p for p in sutun7()[:0]]+(dus(list(sutun7()), kon(t, c-.3, .6), -40) if t > c-.3 else bos_(6)+acan(6, 'annamaria'))
ekle(b('N05', -.8), s_d7, 1.6, sinir=SD, kam=[(b('N05'), 3330, 460, 1.2), (sz('N05', 'kesin'), 3330, 566, 1.02), (sz('N05', 'Keşke'), 3080, 430, 1.35), (sz('N05', 'Galileo'), 2830, 430, 1.6), (s('N05', .8), 2830, 420, 1.75)])
