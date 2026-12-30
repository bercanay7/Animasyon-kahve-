"""H07: İsa Bursa'nın kapısında, gece. Gülerek ister; içeride ışıklar yukarı, kaleye çekilir, pencereler alttan üste söner, kapının gözü kapanır. Sonra kızıl olan şehir."""
from ortak import *
from yardim import *
from s_h import kf, bursa
import s_i, s_k
from s_d import alev
from s_e1 import gen
K7 = lambda s, son=False: ykel('H07', s, son)
def T0(): return y0('H07')-1.5
def T_ka(): return K7('kapıyı')+.05                                                        # kapının gözü kapanır
def T_at(): return K7('şehri')+.05                                                         # meşale surun üstünden uçar
def T_ya(): return K7('ateşe')+.02                                                         # damlar tutuşur
GX, GY, GS = 1340, 906, 1.22                                                               # kapının dibi, şehrin ölçüsü
IX, IY = 640, 1000
def _dag(b): b.save(); b.tasi(1180, 1010); b.olc(GS); bursa(b, gece=1., tohum=4, kat='dag'); b.restore()
def _sehir(isikli):
    def f(b):
        b.save(); b.tasi(1180, 1010); b.olc(GS); e = b.isik; b.isik = e if isikli else (lambda *a, **k: None)
        try: bursa(b, gece=1., tohum=4, kat='ev')
        finally: b.isik = e
        b.restore()
    return f
def _yer(b):
    P = [(-60, 470), (700, 452), (1500, 470), (2300, 450)]; q = tepe(b, P, rgb('3e4258'), h=24, kabH=26); tarla(b, q, P, 143, rgb('464a5e'), rgb('343e50'), 10, 190, .8, .3); Y_ = egri([(1470, 440, 's'), (1612, 440, 's'), (1580, 520), (1380, 640), (1230, 900, 's'), (380, 900, 's'), (820, 660), (1330, 545), (1458, 490)]); b.parca(Y_, rgb('565268'), 'keten', 25, 12, 4, dokuH=.5); [b.dikis(egri(q, False), rgb('7c7890'), 14, 12, 2.6) for q in ([(1500, 470), (1360, 566), (960, 690), (620, 890)], [(1572, 470), (1480, 566), (1240, 690), (1080, 890)])]
PEN = [(-300, -232), (-196, -300), (-96, -262), (60, -316), (176, -262), (286, -214), (-30, -404), (120, -430), (-150, -420), (220, -360)]
def isiklar(b, t):
    """Kaleye çekilen halk: sokak sokak yukarı çıkan küçük ışıklar."""
    a = K7('Halk')-.55
    for i in range(16):
        u = ln(t, a+.09*i, a+1.9+.09*i)
        if u <= 0 or u >= 1: continue
        x0 = -300+590*((i*.618) % 1); x = lerp(x0, 30+60*((i*.37) % 1), u)+26*math.sin(u*9+i); y = lerp(-90, -600, u); z = sm(u, 0, .1)*(1-sm(u, .86, 1)); r = 8.5-3.2*u; b.parca(daire(x, y, r), (255, 214, 130), 'atlas', 60, 6, 4, a=z); b.isik(daire(x, y, r*1.1), (255, 196, 96), .95*z, 2); b.isik(daire(x, y, r*4), (255, 140, 50), .35*z, 12)
def goz_kapi(b, t):
    """Kapının kanatları ve gözü: göz aydınlık bir yarık; sürgüsü yana kayıp kapanır."""
    K = egri([(-62, 64, 's'), (-62, -80), (-42, -128), (0, -150), (42, -128), (62, -80), (62, 64, 's')]); b.save(); b.kirp(K); b.parca(dik(-70, -160, 70, 70), rgb('4a3020'), 'iplik', 16, 10, 5, aci=1.57); [b.kivrim([(x, -160), (x, 70)], 6, -7) for x in (-42, -21, 21, 42)]; [b.parca(daire(x, y, 5), rgb('8a7448'), 'sirma', 30, 5, 5) for y in (-104, -18, 34) for x in (-52, -31, -10, 10, 31, 52)]
    k = sm(t, T_ka(), T_ka()+.28); g = 1-k; b.parca(dik(-26, -76, 26, -50, 5), rgb('1c1210'), 'bez', 24, 5, -4); (b.isik(dik(-26, -76, 26, -50, 5), (255, 176, 90), .42*g, 2), b.isik(daire(0, -62, 60), (255, 150, 60), .30*g, 22)) if g > .01 else None
    if g > .05:                                                                            # içeriden bakan: gözleri dolaşır
        b.save(); b.kirp(dik(-26, -76, 26, -50, 5)); w = math.sin(t*1.7); yarim(b, 'aga', 0, -58, .30, 1, 0., uz=60, bak=(.7*w, .2), kas=.5+.3*math.sin(t*2.3), cat=.35, goz=1.05*kirp_goz(t, K7('anlaştık')+.2, K7('Halk')-.1)); b.restore()
    b.parca(dik(lerp(-88, -32, k), -82, lerp(-34, 32, k), -44, 5), rgb('6a4a30'), 'iplik', 34, 8, 6); b.restore()
YN = [(-250, -196, 1.0, .10), (-150, -214, 1.24, 0.), (-46, -226, 1.42, .16), (66, -226, 1.30, .32), (172, -214, 1.10, .50), (268, -186, .95, .72), (-330, -160, .80, .66), (352, -150, .74, .95)]
def yangin_ard(b, t):
    """Damların arkasından yükselen alev ve duman."""
    a = T_ya(); y = ln(t, a, a+2.6)
    if y <= 0: return
    for i in range(7): q = ((t-a)*.15+i/7.) % 1; bulut(b, -330+110*i+170*q, -400-430*q, .6+1.0*q, rgb('3a2c38'), .72*sm(y, .15, .6)*(1-q)*sm(q, 0, .15), tohum=i+930, ic=rgb('7a3a2a'), h=30, n=6)
    b.isik(daire(0, -260, 520, 330), (255, 96, 24), .34*sm(y, 0, .7), 120)
    for i, (x, yy, s, d) in enumerate(YN): u = sm(t, a+d*.75, a+d*.75+.8); alev(b, x, yy, s*u, t+i, 20+i, u)
def yangin_on(b, t):
    """Önde yalnız kıvılcım: kopan iplik uçları."""
    a = T_ya(); y = ln(t, a, a+2.6); r = _r(907)
    if y <= 0: return
    for i in range(54):
        v = r.uniform(120, 260); f = r.uniform(0, 1); x0 = r.uniform(-400, 400); q = ((t-a)*v/620+f) % 1; al = sm(y, .1, .5)*(1-q)*sm(q, 0, .1); (b.isik(daire(x0+34*math.sin(t*2+i)+120*q, -240-560*q, 3.4), (255, 170, 70), al, 1) if al > .03 else None)
EL_ = [0., 0.]
def dunya_(b, q, x, y, cx, cy, z):
    """q'nun içindeki (x, y) noktasının kameradan önceki dünya yeri."""
    p = q.C.getTotalMatrix().mapXY(x, y); return [(p.x()/b.S-W/2)/z+cx, (p.y()/b.S-H/2)/z+cy]
def mesale(b, x, y, a, t, s=1.): b.save(); b.tasi(x, y); b.don(a); b.olc(s); b.parca(dik(-7, -10, 7, 120, 4), rgb('6a4426'), 'iplik', 90, 7, 7, aci=1.57); b.restore(); alev(b, x+36*math.sin(a)*s, y-36*math.cos(a)*s, .36*s, t, 5); b.save(); b.tasi(x, y); b.don(a); b.olc(s); b.parca(egri([(-17, -4, 's'), (-29, -48, 's'), (0, -42), (29, -48, 's'), (17, -4, 's')]), rgb('4a2e1e'), 'kece', 190, 12, 8); b.kordon(egri([(-28, -46), (0, -40), (28, -46)], False), ALTIN, 4, h=4); b.restore()
def kam(t): return kf(t, (T0(), (980, 560, 1.06)), (K7('dayandı')+.2, (1000, 566, 1.12)), (K7('Kardeşimle')+.2, (706, 588, 2.30)), (K7('dedi')+.30, (712, 584, 2.42)), (K7('Halk')+.1, (1220, 500, 1.30)), (K7('çekildi')+.1, (1260, 450, 1.34)), (T_ka()-.05, (1330, 760, 2.05)), (T_ka()+.9, (1326, 762, 2.12)), (K7('İsa')-.05, (700, 588, 2.36)), (K7('babasının')-.15, (706, 586, 2.44)), (T_at()-.10, (900, 560, 1.50)), (T_ya()+.5, (1040, 520, 1.12)), (y1('H07')+2.6, (1000, 530, 1.05)))
def sahne(t, S):
    b = Bez(S); cx, cy, z = kam(t); ya = sm(t, T_ya(), T_ya()+1.6); T = T_ka(); b.save(); b.tasi((960-cx)*.10, (560-cy)*.12); bas(b, 'ggok', s_i._g_gok, 1., pay=120); yildizlar(b, 60, 44, 480, t=t) if ya < .9 else None; b.restore(); b.save(); kamera(b, cx, cy, z)
    b.save(); b.tasi(GX-1180, GY-1010); gen(b, 'kpdag', _dag, 2140, 1120, 1.); b.save(); b.tasi(1180, 1010); b.olc(GS); yangin_ard(b, t); b.restore(); gen(b, 'kpsehir0', _sehir(0), 2140, 1120, 1.2); son = K7('Halk')-.2; q = ln(t, son, T+.15); yk = lerp(1100, -60, q)          # pencereler alttan üste söner
    if q < 1: b.save(); b.kirp(dik(-40, -200, 2200, yk)); gen(b, 'kpsehir1', _sehir(1), 2140, 1120, 1.2); b.restore()
    pa = sm(t, T_ya()+.3, T_ya()+1.6); (gen(b, 'kpsehir1', _sehir(1), 2140, 1120, 1.2, a=pa) if pa > .01 else None)        # içeriden tutuşan pencereler
    b.restore(); b.save(); b.tasi(GX, GY); b.olc(GS)
    b.save(); b.tasi(-236, -96); s_k.turbe(b, 0, 0, .30, .85, 0.); b.isik(daire(0, -60, 40), (255, 196, 110), .30+.45*sm(t, K7('babasının')-.1, K7('babasının')+.3), 14); s_k.selvi(b, -118, 6, .42); s_k.selvi(b, 122, 8, .38); b.restore()
    isiklar(b, t); yangin_on(b, t); goz_kapi(b, t); b.restore(); gen(b, 'kpyer', _yer, 2400, 900, .9, -200, 470)
    # İsa: gelir, durur, ister; sonra yüzü kapanır
    g = sm(t, T0()-.4, K7('dayandı')); dur = sm(t, K7('dayandı')-.7, K7('dayandı')+.1); X = lerp(80, IX, g); ist = sm(t, K7('Kardeşimle')-.25, K7('Kardeşimle')+.15)*(1-sm(t, T+.1, T+.6)); bek = sm(t, K7('Halk')+.2, K7('çekildi')); kap = sm(t, T+.2, T+.9); at_u = ln(t, T_at()-.38, T_at()+.05); geri = sm(t, T_at()-.75, T_at()-.38)*(1-sm(t, T_at()-.30, T_at()+.02)); yo = 1; ayr = sm(t, T_ya()+1.1, T_ya()+2.8)
    ko = abs(math.sin(t*9.3))*(K7('Kardeşimle')-.05 < t < K7('dedi')-.15)*(1-.8*(K7('anlaştık')+.5 < t < K7('açın')-.05)); elx, ely = lerp(lerp(lerp(96, 60, geri), 150, sm(t, T_at()-.30, T_at()+.02)), 70, sm(t, T_at()+.35, T_at()+1.3)), lerp(lerp(lerp(-30, -104, geri), -60, sm(t, T_at()-.30, T_at()+.02)), 60, sm(t, T_at()+.35, T_at()+1.3)); yurur = (1-dur)
    atli(b, 'isa', X, IY, 1.05, yo, t*5.5, max(.08, yurur), 0., at_=dict(col=AL, ortu=rgb('24406e'), boyun=.08+.05*math.sin(t*1.1), kulak=.5*kap), ifade=dict(bak=(lerp(.85, .75, kap), lerp(lerp(-.15, -.45, bek), .0, kap)), gul=lerp(2.6*ist, -1.0, kap), kas=lerp(lerp(.2, .75, ist), .1, kap), cat=lerp(lerp(.1, -.55, ist), .55, kap), goz=lerp(1.0, .82, kap)*kirp_goz(t, T0()+1.1, K7('dedi')+.2, T+.45, T_at()+.8), agiz=.45*ko), bin=dict(pelerin=rgb('234a8a'), ic=None, ruz=.25+.5*yurur, uzak=((30, 60), (40, 92)), kol_=((34, 30), (elx, ely)), elde=(lambda q, p: mesale(q, p[0], p[1]-6, lerp(.10, -.9, geri), t, .82)) if t < T_at() else (lambda q, p: EL_.__setitem__(slice(None), dunya_(b, q, p[0], p[1]-6, cx, cy, z)))), t=t)
    u = ln(t, T_at(), T_ya()+.05)
    if 0 < u < 1: mx, my = lerp(IX+215, GX-196*GS, u), lerp(IY-560, GY-262*GS, u)-330*math.sin(math.pi*u)*.8; ek = 1-sm(t, T_at(), T_at()+.22); mx, my = lerp(mx, EL_[0], ek), lerp(my, EL_[1], ek); mesale(b, mx, my, 9.*u+.10*ek, t, lerp(.86, .55, u))
    b.restore(); f = lambda x, y: ((x-cx)*z+960, (y-cy)*z+540); ti = 1+.07*math.sin(t*11)*math.sin(t*3.7); m = 1. if t < T_at() else 1-sm(t, T_ya()-.05, T_ya()+.5); ux = 0 < u < 1; L = dict(GECE_L); nok = []
    if m > .01: nok.append((*f(*(lerp(X+170, mx, 1-ek), lerp(IY-560, my, 1-ek)) if ux else ((X+170, IY-560) if t < T_at() else (GX-196*GS, GY-262*GS))), 130*z, 560*z, (1.05*ti*m, .60*ti*m, .24*ti*m)))
    if ya > 0: nok += [(*f(GX, GY-330), 330*z, 1250*z, (1.75*ya*ti, .66*ya*ti, .20*ya*ti))]
    L = harman(GECE_L, YAN_L, ya); return b, dict(L, nok=nok), None
GECE_L = isik_((.40, -.68, .56), (.60, .64, .96), (.22, .24, .40), (.07, .06, .11), [], (1500, 210, 1300, ((210, 200, 235), (120, 110, 180), (40, 36, 90)), (0, .32, 1), .6), 1.18, ruz=.5, parla=.7)
YAN_L = isik_((.30, -.66, .62), (.62, .38, .34), (.24, .15, .20), (.12, .05, .03), [], (1340, 420, 1400, ((255, 150, 70), (190, 60, 40), (50, 16, 34)), (0, .40, 1), .75), 1.14, ruz=.6, parla=.7)
kare = kareci(sahne)
