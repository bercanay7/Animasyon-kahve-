"""J04-J24: Çamurlu. İki üç bey, tek başına dövüş, çamur; Terzi Saruca'nın makası atın sırmasını söker. Yara yok, yalnız iplik."""
from ortak import *
from yardim import *
from beyler_ import *
from oyuncu import baslik_
from s_h import kf, kd, donen
from s_e1 import gen
from s_k import makas
import n_uc, gecisler
K4 = lambda s, son=False: ykel('J04', s, son)
K1 = lambda s, son=False: ykel('J21', s, son)
K2 = lambda s, son=False: ykel('J22', s, son)
K3 = lambda s, son=False: ykel('J24', s, son)
def T0(): return y0('J04')-1.6
def Tb(): return K4('yine')-.45                                                            # dövüş
def Tc(): return y0('J21')-.55                                                             # sürüş ve çamur
def Tk(): return K2('atın')-.35                                                            # makas yakın
def KES(): return K2('kesti')+.22
def Tu(): return KES()+.55                                                                 # sökülen at
def Ty(): return Tu()+1.22                                                                 # Musa'nın yüzü
def Tm(): return K3("Mehmed'e")-.42                                                        # Mehmed'e
CX_, CY_ = 2560, 960                                                                       # atın saplandığı yer
def _cam(b):
    b.tasi(-1500, 0); P = egri([(1690, 838), (1760, 800), (1880, 812), (2010, 772), (2600, 780), (3200, 764), (3700, 806), (3900, 900), (3700, 1080), (2900, 1140), (2240, 1146), (2060, 1092), (1930, 1106), (1850, 1040), (1730, 1052), (1660, 992), (1752, 944), (1610, 902)]); b.parca(P, rgb('6a4830'), 'kadife', 30, 70, -16); [b.parca(daire(x, y, q, q*.42), rgb('6a4830'), 'kadife', 24, 14, -6) for x, y, q in ((1570, 968, 34), (1600, 850, 24), (1690, 1100, 42), (1545, 1040, 18), (1800, 1128, 24))]; r = _r(191); [b.kivrim([(x-90, y), (x, y+26+8*r.random()), (x+90, y-6)], 24, -11, P) for x, y in ((1700+r.uniform(0, 2000), 800+r.uniform(0, 280)) for _ in range(30))]
    for k, (x, y, q) in enumerate(((1840, 880, 90), (2240, 1000, 130), (2880, 846, 110), (3140, 980, 150), (3480, 880, 100))):
        r = _r(192, k); E = lambda m: egri([(x+q*m*math.cos(a)*(1+.34*u), y+q*m*.24*math.sin(a)*(1+.5*v)) for a, u, v in [(a, r.uniform(-1, 1), r.uniform(-1, 1)) for a in np.linspace(0, 6.283, 10)[:-1]]]); D = E(1.); b.parca(D, rgb('5d6672'), 'atlas', 26, 9, -7, ton=(x, y-q*.26, x, y+q*.26, rgb('8b8f8c'))); b.kordon(D, rgb('4a2f1d'), 11, h=8, met=0)      # su birikintisi: göğün donuk yansıması, düzgün oval değil
        b.save(); b.kirp(D); [b.ip(egri([(x+dx*q-q*.34, y+dy*q), (x+dx*q, y+dy*q-3), (x+dx*q+q*.34, y+dy*q)], False), rgb('c9c4ae'), 3.2, .55, 1.5, .3) for dx, dy in ((-.3, -.07), (.28, .05), (-.05, .14))]; b.restore()
def sahne_(b, cx, cy, z, camur=True):
    b.save(); b.tasi((960-cx)*.05, (600-cy)*.1); bas(b, 'ucgok', n_uc._g, pay=220); b.restore(); b.save(); kamera(b, 960+(cx-960)*.42, lerp(600, cy, .4), 1+(z-1)*.4); gen(b, 'ucuz', n_uc._u, 4200, 1200, .6, -400, 0); b.restore(); b.save(); kamera(b, cx, cy, z); gen(b, 'ucon', n_uc._on, 4200, 1200, .7, -300, 0); (gen(b, 'camyer', _cam, 2500, 1200, .7, 1500, 0) if camur else None)
def kilic_(b, x, y, a, s=1.):
    b.save(); b.tasi(x, y); b.don(a); b.olc(s); P = egri([(-7, 0, 's'), (-8, -90), (-2, -170), (22, -236, 's'), (12, -160), (9, -80), (8, 0, 's')]); b.parca(P, rgb('dfe5ec'), 'atlas', 90, 7, 7, ton=(-8, 0, 12, 0, (255, 255, 255))); b.parca(dik(-26, -4, 26, 6, 4), ALTIN, 'sirma', 96, 6, 6); b.parca(dik(-6, 4, 6, 34, 5), rgb('6a3a26'), 'iplik', 94, 6, 6); b.restore()
def kilic_tut(q, p, dirsek, a, s=1., ten=None):
    """Kabza yumruğun içinde: kılıç çizilir, yumruk üstüne yeniden çizilir. p: bilek, dirsek: aynı koordinatta."""
    an = math.atan2(p[1]-dirsek[1], p[0]-dirsek[0]); fx, fy = p[0]+math.cos(an)*17, p[1]+math.sin(an)*17; kilic_(q, fx+math.sin(a)*19*s, fy-math.cos(a)*19*s, a, s); el(q, p[0]+math.cos(an)*8, p[1]+math.sin(an)*8, an, 1.15, ten or KIM['musa']['y']['ten'], True, 112)
SAF = [('mehmed', 0, 0), (None, 190, 0), ('bey0', 400, 1), (None, 560, 1), ('bey2', 760, 0), ('bey3', 980, 1), (None, 1150, 0), ('evrenos', 1350, 1), ('bey4', 1580, 0), (None, 1740, 1), ('bey5', 1930, 0), (None, 2110, 1)]
def karsi(b, t):
    """Karşıda uçsuz sıra; Musa'nın yanında üç atlı."""
    a, k = T0(), K4('Koca'); cx, cy, z = kf(t, (a-.3, (2700, 560, .98)), (K4('Çamurlu')+.2, (2300, 560, .94)), (K4('ordudan')-.2, (1300, 590, .94)), (K4('yanında')-.05, (330, 600, .96)), (K4('yanında')+.35, (350, 600, .96)), (K4('bey')+.1, (700, 610, 1.16)), (Tb()+.4, (730, 610, 1.24))); sahne_(b, cx, cy, z, False); f = t*7
    for ad, dx, r_ in sorted(SAF, key=lambda q: q[2]*0-q[1]):
        X, Y = 1760+dx, 890+44*(1-r_)
        if ad: atli(b, ad, X, Y+10, .76, -1, 0, .08, 0, at_=dict(col=(KIR, DORU, YAGIZ, rgb('9a6a44'))[dx//190 % 4], ortu=kar(KIM[ad]['kaf'], SIYAH, .25)), ifade=dict(bak=(.8, 0), goz=1.*kirp_goz(t, a+1.2+dx*.0011)), bin=dict(pelerin=kar(KIM[ad]['kaf'], SIYAH, .15), ruz=.25, kol_=((30, 44), (96, 24))), t=t+dx)
        else: er(b, X, Y-6, .64, -1, dx*.1, 0, MEH, 60+dx//100, t, .08, mizrakli=True)
    for i in range(5): u = 1-sm(t, k+.2, k+.21) if False else 1.; bos_atli(b, 60-250*i, 880+26*(i % 2), .74, 1, u)
    [er(b, 700-170*(i+1), 880+22*(i % 2), .66, 1, i*2., 0, MUS, i+70, t, .08, mizrakli=True) for i in (2, 1, 0)]
    ka = sm(t, Tb()-.5, Tb()+.1); atli(b, 'musa', 720, 946, .86, 1, 0, .08, 0, sah=.0, at_=dict(col=DORU, ortu=rgb('7a4a1c')), ifade=dict(cat=.6, bak=(kf(t, (K4('yanında')-.2, (.85,)), (K4('iki'), (-.8,)), (K4('kalmıştı'), (-.8,)), (Tb()-.2, (.9,)))[0], .05), goz=1.*kirp_goz(t, K4('kalmıştı')+.2)), bin=dict(pelerin=rgb('c98f1e'), ruz=.25, kol_=((lerp(30, 20, ka), lerp(40, -60, ka)), (lerp(100, 70, ka), lerp(8, -110, ka))), elde=lambda q, p: kilic_tut(q, p, (-34+lerp(30, 20, ka), -130+lerp(40, -60, ka)), .15, .9*ln(ka, 0, .30)+.01)) if ka > 0 else dict(pelerin=rgb('c98f1e'), ruz=.25, kol_=((30, 40), (100, 8))), t=t)
    b.restore()
    for m, u0, x, y, by in (('5 Temmuz 1413', y0('J04')-.1, 960, 180, 124), ('Çamurlu', K4('1413')+.1, 960, 288, 92)): u = sm(t, u0, u0+.9); cik = 1-sm(t, K4('ordudan')-.25, K4('ordudan')+.25); (b.kat(cik), yazi(b, m, x, y, by, rgb('6a2412'), u, 'atlas', 60, kont=rgb('fff3cf')), b.restore()) if t > u0 and cik > 0 else None
def dovus(b, t):
    a, e = Tb(), Tc(); u = t-a; cx, cy, z = kf(t, (a-.3, (1000, 640, 1.42)), (e+.5, (1120, 630, 1.60))); d = 7*math.sin(t*31)*math.exp(-3*((u*1.6) % 1)); sahne_(b, cx, cy+d, z, False); f = t*9; v = [K4('Musa')+.05, K4('dövüştü')-.05, K4('dövüştü')+.42]; X = 1040+30*u
    for i, (x, y, yo, s) in enumerate(((1560, 858, -1, .66), (560, 866, 1, .66), (1780, 872, -1, .68), (330, 878, 1, .66))): er(b, x-yo*0+18*math.sin(t*3+i), y, s, yo, f*.6+i, .4, (MEH, KIM['bey0']['kaf'], KIM['bey3']['kaf'], MEH)[i], 60+i, t, .5, mizrakli=True)
    vur = max([math.exp(-4*max(0, t-q))*sm(t, q-.05, q+.01) for q in v]+[0]); kal = max([sm(t, q-.34, q-.07)*(1-sm(t, q-.05, q+.01)) for q in v]+[0]); an = .45+1.30*vur-.40*kal*(1-vur); yo = donen(t, (0, 1), (v[1]-.33, -1), (v[2]-.33, 1))
    atli(b, 'musa', X, 948, .98, yo, f, .5, .3, sah=.16+.12*math.sin(t*5), at_=dict(col=DORU, ortu=rgb('7a4a1c'), goz=1.1), ifade=dict(cat=1., bak=(.85, 0), agiz=.35), bin=dict(pelerin=rgb('c98f1e'), ruz=.9, kol_=((lerp(52, 40, vur), lerp(-20, 26, vur)), (lerp(118, 136, vur), lerp(-92, 14, vur))), elde=lambda q, p: kilic_tut(q, p, (-34+lerp(52, 40, vur), -130+lerp(-20, 26, vur)), an, 1.)), t=t)
    for i, (x, y, yo, s) in enumerate(((1470, 990, -1, .86), (620, 1002, 1, .84))): er(b, x+22*math.sin(t*3.6+i*2)-yo*40*vur, y, s, yo, f*.7+i, .4, (KIM['bey2']['kaf'], MEH)[i], 64+i, t, .5, mizrakli=True)
    for q in v:
        w = ln(t, q, q+.35)
        if 0 < w < 1: ox = X+(210 if yo > 0 else -210); [b.isik(serit(ornek([(ox+30*math.cos(k*1.05), 560+30*math.sin(k*1.05)), (ox+(60+130*w)*math.cos(k*1.05), 560+(60+130*w)*math.sin(k*1.05))], 5), 7*(1-w)+1), (255, 236, 170), .95*(1-w), 1.5) for k in range(6)]
    [bulut(b, 460+230*i+40*math.sin(t*1.3+i), 1040-(i % 3)*34, .44+.1*(i % 2), kar(rgb('b89a62'), rgb('dcc79a'), (i*.37) % 1), .9, 'kece', tohum=i+360, ic=rgb('eedcb4'), h=130, n=6) for i in range(6)]; b.restore()
def gx(q): s_ = K1('saplandı'); return kd(q, (Tc()-.4, 700), (s_-.55, 2330), (s_-.1, 2520), (s_+.4, CX_), (s_+99, CX_))
DIK_ = rgb('8a3418')
def dikis5(b, a, c, w, k=1., h=80, n=5):
    """Saruca'nın o akşamki dikişi, küçük boyda: a'dan c'ye kolun üst yüzünde n kısa ilmek."""
    dx, dy = c[0]-a[0], c[1]-a[1]; L = math.hypot(dx, dy); nx, ny = -dy/L*w/2, dx/L*w/2
    for i in range(n): u = (i+.5)/n; x, y = a[0]+dx*u, a[1]+dy*u; b.kordon(yol([(x-nx, y-ny), (x+nx, y+ny)]), DIK_, 4.6*k, h=h, met=0)
def MKOL(b, x, y): b.save(); b.tasi(x, y); b.olc(.92); dikis5(b, (-84, -382), (-110, -336), 30, 1.15, 60); b.restore()          # ayaktaki Musa'nın kolundaki dikiş
def at_binek(b, t, u, bat, el=0., yum=0., sagis=0.):
    """Çamurdaki at. u: sırması sökülür, düz beze iner."""
    x = gx(t); v = min(1., abs(gx(t+.03)-gx(t-.03))/.06/900.); f = t*10; s = 1.0; ck = bat*(1-u)*(t < Tm()); b.save(); b.tasi(x, CY_+72*bat); b.don(.10*bat+.03*math.sin(t*5.2)*ck+.05*u); b.olc(s, s*(1-.22*sm(u))); A = dict(faz=f*(1-.55*bat), yur=max(.10, v)+.30*ck, kos=v*(1-bat), t=t, bas=.25*bat+.35*u, tohum=2)
    DZ = kar(DORU, rgb('b9a284'), .42); at(b, 0, 0, 1, 1, col=DZ, yele=kar(DZ, SIYAH, .12), ortu=kar(DZ, FIL, .2), ortud=kar(DZ, SIYAH, .1), dizgin=kar(DZ, SIYAH, .2), goz=.35*(1-u), **A) if u > 0 else None
    if u < 1:
        if u > 0: R_ = 60+640*u; q = skia.Path(); q.addRect(skia.Rect.MakeLTRB(-900, -900, 900, 300)); q.addCircle(-150, -80, R_); q.setFillType(skia.PathFillType.kEvenOdd); b.save(); b.kirp(q)
        at(b, 0, 0, 1, 1, col=DORU, ortu=rgb('7a4a1c'), dizgin=KIZIL, goz=1.+.06*bat, boyun=.12, **A); (b.restore() if u > 0 else None)
    K = KIM['musa']; y = dict(K['y']); y.update(cat=lerp(.8, -.2, yum), bak=(lerp(.85, -.75, sagis), lerp(.1, .75, sagis)), kas=.5*yum, goz=lerp(1.05, .95, yum)*kirp_goz(t, K1('terzisi')+.2, K2('Musa')+.3), gul=1.7*yum*(1-u), agiz=.3*bat*(1-sm(t, K1('saplandı')+.4, K1('saplandı')+.9))); kl = ((lerp(30, -56, el), lerp(66, 66, el)), (lerp(92, -128, el), lerp(92, 118, el))); (dizgin_(b, kl[1], .12, A['bas'], 0., KIZIL, 6*math.sin(f)) if el < .05 and u <= 0 else None)
    binici(b, y, baslik_('musa'), kaf=K['kaf'], kusak=K['kusak'], faz=f, t=t, pelerin=rgb('c98f1e') if el < .02 else None, ruz=.15+.85*v, kol_=kl, egil=-.10*el+.06*u, elde=lambda q, p: dikis5(q, (-34+kl[0][0]*.45, -130+kl[0][1]*.45), (-34+kl[0][0]*1.05, -130+kl[0][1]*1.05), 24)); (b.kat(1-sm(el, .02, .22)), binici(b, y, baslik_('musa'), kaf=K['kaf'], kusak=K['kusak'], faz=f, t=t, pelerin=rgb('c98f1e'), ruz=.15+.85*v, kol_=kl, egil=-.10*el+.06*u), b.restore()) if .02 <= el < .22 else None; b.restore()
def on_camur(b, x, y, u, t):
    b.kat(min(1, u*2.5)); P = egri([(x-560, y+150, 's'), (x-470, y+60-14*u), (x-300, y+26-30*u), (x-120, y+40-22*u), (x+60, y+18-34*u), (x+260, y+34-18*u), (x+450, y+58-10*u), (x+560, y+150, 's'), (x+240, y+190), (x-260, y+190)]); b.parca(P, rgb('5a3a26'), 'kadife', 100, 60, 34); [b.kivrim([(x-440+110*i, y+60), (x-380+110*i, y+92+8*math.sin(t*3+i)), (x-320+110*i, y+56)], 22, 14, P) for i in range(8)]; b.restore()
def alet(b):
    """Terzinin kuşağında: iki makara, sarkan mezura, küçük makas."""
    for x, c in ((-52, MUS), (-20, MEH)): b.parca(dik(x-11, -246, x+11, -206, 4), c, 'iplik', 40, 9, 9); [b.parca(dik(x-14, y-4, x+14, y+4, 3), rgb('8a5a30'), 'iplik', 44, 5, 5) for y in (-246, -206)]
    b.ip(egri([(60, -240), (84, -180), (58, -120), (76, -70)], False), rgb('e8d9a8'), 8, 1., 5)
def saruca(b, x, y, s, yon, t, yur=0., egil=0., elde=False, **k):
    k.setdefault('kol1', ((-16, 82), (26, 146))); k.setdefault('kol2', ((26, 82), (62, 138))); ifd = k.pop('ifade', dict(bak=(.7, 0), kas=.2)); boydan(b, 'saruca', x, y, s, yon, ifade=ifd, t=t, faz=t*7.4, yur=yur, egil=egil, on=alet, **k)
def saplan(b, t):
    s_, ya, eg = K1('saplandı'), K1('Yanında'), K2('eğildi'); bat = sm(t, s_-.12, s_+.95); x = gx(t); C = [(Tc()-.3, (gx(Tc())+260, 640, 1.10)), (s_-.6, (2450, 640, 1.12)), (s_+.3, (2600, 690, 1.40)), (ya-.2, (2600, 680, 1.36)), (ya+.9, (2340, 650, 1.24)), (y1('J21')+.6, (2360, 660, 1.36)), (eg+.1, (2400, 690, 1.50)), (K2('Musa')+.2, (2500, 640, 1.80)), (K2('sandı')+.2, (2470, 660, 1.94)), (Tk()+.4, (2430, 760, 2.10))]
    cx, cy, z = kf(t, *C) if t > Tc()+.9 else ((x+240+20, 640, 1.10)); gc = sm(t, Tc()+.5, s_-.6); cx2 = lerp(x+260, kf(t, *C)[0], gc); _, cy, z = kf(t, *C); sahne_(b, cx2, cy, z)
    # peşindekiler ufukta
    [er(b, x-900-170*i, 800+12*(i % 2), .40, 1, t*9+i, 1., (MEH, KIM['bey0']['kaf'], MEH, KIM['bey3']['kaf'])[i], 60+i, t, 1.) for i in range(4)] if t < s_+.2 else None
    sx = kd(t, (ya-.3, 1560), (y1('J21')+.5, 2286), (eg-.2, 2310)); sy = 990; g = sm(t, eg-.05, eg+.65); yr = 1-sm(t, y1('J21')+.2, y1('J21')+.6); um = sm(t, K2('yardım')-.25, K2('sandı')+.1); at_binek(b, t, 0, bat, el=sm(t, K2('Musa')-.05, K2('yardım')+.2), yum=um, sagis=sm(t, ya+.5, ya+1.0))
    if g <= .02: on_camur(b, x-20, CY_+18, bat, t)
    if t > ya-.35: saruca(b, sx-46*g, sy+30+176*g, .98, 1, t, yr, egil=.30*g+.04*yr, ifade=dict(bak=(.75, lerp(-.35, .8, g)), kas=.15, goz=.95*kirp_goz(t, ya+1.1)), bas=.18*g, kol1=((lerp(-16, 40, g), lerp(82, 84, g)), (lerp(26, 104, g), lerp(146, 150, g))), kol2=((lerp(26, 56, g), 78), (lerp(62, 118, g), lerp(138, 128, g))))
    if g > .02: on_camur(b, x-20, CY_+18+26*(1-g), bat, t)
    for i in range(11):                                                                    # sıçrayan çamur
        w = ln(t, s_-.05+.02*(i % 4), s_+.75+.03*(i % 5))
        if 0 < w < 1: an = -1.57+(i-5)*.24; v = 330+60*(i % 3); X = x+90+math.cos(an)*v*w; Y = CY_-10+math.sin(an)*v*w+760*w*w; r_ = (20+7*(i % 3))*(1-.5*w); b.parca(egri([(X-r_, Y), (X, Y-r_*1.2), (X+r_, Y), (X, Y+r_*.8)]), rgb('5a3a26'), 'kadife', 120, 9, 9)
    ad = kel_ad(t, K1('terzisi')-.15, eg-.15); (adlik(b, 'Terzi Saruca', sx-10, 430, rgb('8e3b46'), ad, 40) if ad > 0 else None); b.restore()
def kel_ad(t, a, e): return sm(t, a, a+.5)*(1-sm(t, e-.3, e))
def _yk(b): gok(b, 1300, -260, rgb('9cb89a'), rgb('d9cf96'), 30, None, 14, tohum=192, ton=.05); q = egri([(-80, 640), (600, 610), (1400, 640), (2000, 600), (2000, 1200, 's'), (-80, 1200, 's')]); b.parca(q, rgb('6a4830'), 'kadife', 20, 60, 26); [b.kivrim([(120*i-60, 800+40*(i % 4)), (120*i, 830+40*(i % 4)), (120*i+70, 798+40*(i % 4))], 26, 14, q) for i in range(17)]
def yakin(b, t):
    """Makas ile sırma: bir şırt sesi."""
    a, k = Tk(), KES(); z = kf(t, (a-.2, (1000, 520, 1.06)), (k, (1030, 500, 1.24)), (Tu()+.5, (1030, 470, 1.28))); b.save(); kamera(b, *z); bas(b, 'camyk', _yk, 1.2, pay=170); u = sm(t, k, k+.9); DZ = kar(DORU, rgb('b9a284'), .42)
    P = egri([(870, -80, 's'), (900, 120), (960, 300), (1000, 430), (1030, 560), (1046, 760), (1030, 960, 's'), (1190, 960, 's'), (1180, 760), (1190, 560), (1230, 430), (1380, 260), (1560, 60), (1640, -80, 's')]); b.parca(P, DORU, 'kadife', 60, 80, 54); [b.ip(demet(ornek(A, 12), ornek(B, 12), 60, _r(193, i), .03, (.6, 1.), 5), kar(DORU, FIL, .22), 3, .9, 3) for i, (A, B) in enumerate((([(980, 40), (1080, 240)], [(1080, 60), (1150, 260)]), ([(1260, 60), (1200, 260)], [(1340, 100), (1240, 300)])))]
    if u > 0: b.save(); b.kirp(daire(1040, 520, 900*u)); b.parca(P, DZ, 'keten', 62, 80, 30, dokuH=.5); b.restore()
    b.parca(egri([(-80, 850, 's'), (300, 800), (820, 846), (1100, 806), (1500, 850), (2000, 800, 's'), (2000, 1200, 's'), (-80, 1200, 's')]), rgb('5a3a26'), 'kadife', 100, 60, 34)
    # sırma: baldırdan topuğa inen tek kalın tel
    Y = np.linspace(-60, 830, 70); X = np.interp(Y, [-60, 120, 300, 430, 560, 830], [960, 984, 1034, 1070, 1090, 1104]); kes = 520.; A = np.stack([X, Y], 1); q = ln(t, k, k+.7)
    if q <= 0: b.C.drawPath(yol(A+np.array([10, 12])), _p(Color=renk((0, 0, 0), .35), Style=skia.Paint.kStroke_Style, StrokeWidth=22, MaskFilter=bul(7))); b.kordon(yol(A), rgb('f0b63a'), 22, h=30, met=.8)
    else:
        w = np.linspace(0, 1, 60); ust = np.stack([np.interp(w, [0, 1], [960, 1072])+60*q*np.sin(w*22+t*3)*w, -60+w*(kes+60)*(1-.72*sm(q))], 1); al = np.stack([np.interp(w, [0, 1], [1082, 1104])-150*q*w[::-1]+44*q*np.sin(w*15-t*2)*(1-w), lerp(kes, 800, sm(q))+w*(830-lerp(kes, 800, sm(q)))+30*q*np.cos(w*15)*(1-w)], 1); [b.kordon(yol(c), rgb('f0b63a'), 20, h=30, met=.8) for c in (ust, al)]
    # el ile makas soldan
    gi = sm(t, a-.1, k-.45); ge = sm(t, k+.35, k+1.0); mx = lerp(lerp(180, 742, gi), 300, ge); my = 520; ac = .30*(1-sm(t, k-.12, k+.02))+.03; kol(b, [(mx-900, 1050), (mx-560, 800), (mx-236, my+26)], 190, 118, KIM['saruca']['kaf'], h=130, ten=KIM['saruca']['y']['ten'], els=3.4, a=-.30, tut=True); makas(b, mx, my, 1.36, 1.571, ac); el(b, mx-228, my+24, -.30, 3.4, KIM['saruca']['y']['ten'], True, 150)
    pr = math.exp(-7*max(0, t-k))*(t >= k); (b.isik(daire(1078, kes, 90), (255, 236, 170), .8*pr, 24) if pr > .03 else None); b.restore()
def sokul(b, t):
    """At düz beze iner; Musa'nın eli boşta kalır."""
    a = Tu(); u = sm(t, a-.2, a+1.25); cx, cy, z = kf(t, (a-.2, (2440, 660, 1.62)), (Ty()+.4, (2470, 690, 1.46))); sahne_(b, cx, cy, z); el = 1-.35*sm(t, a+1.0, a+1.8); at_binek(b, t, max(.001, u), 1, el=el, yum=1-sm(t, a, a+.35), sagis=1.); on_camur(b, CX_-20, CY_+18, 1, t)
    # sökülen altın iplik çamurun üstünde kıvrılır
    n = int(30+190*u); w = np.arange(n)/220.; ex = 2300+360*w; P = np.stack([ex+24*np.sin(w*9+1)*w, 1010+19*np.sin(w*10)+7*np.sin(w*19+2)], 1); P = np.concatenate([[(CX_-150+20*math.sin(t*6), CY_-10+20*u)], P]) if u < .98 else P; b.C.drawPath(yol(P+np.array([4, 8])), _p(Color=renk((0, 0, 0), .35), Style=skia.Paint.kStroke_Style, StrokeWidth=5, MaskFilter=bul(3))); b.ip(yol(P), rgb('e0aa3c'), 4.6, 1., 4, .6)
    saruca(b, 2190-30*sm(t, a+.3, a+1.2), 1020, .98, 1, t, 0, ifade=dict(bak=(.75, lerp(.7, 0, sm(t, a+.3, a+.9))), kas=-.1, goz=.8*kirp_goz(t, a+1.3), cat=.1), kol2=((26, 80), (70, 120))); b.restore()
def bakis(b, t):
    """Yakın: Musa'nın eli hâlâ uzanık. Önce Saruca'ya bakar, sonra onun diktiği koluna; aynı el o dikişin üstünden tutar."""
    a, e, tu = Ty(), Tm()+.5, K3('tuttu'); sahne_(b, 2520, 600, 1.75); b.restore(); b.save(); kamera(b, lerp(975, 950, ln(t, a, e)), 548, lerp(1.20, 1.32, ln(t, a, e))); f = sm(t, a+.35, a+1.25); g = sm(t, tu-.42, tu+.02); d = 7*math.sin(t*40)*math.exp(-7*max(0, t-tu))*(t > tu)
    bk = kf(t, (a, (1., -.45)), (a+.62, (1., -.45)), (a+.90, (.75, 1.35)), (tu-.22, (.75, 1.35)), (tu+.10, (1., -.40)))
    yarim(b, 'musa', 1170+d, 500+5*math.sin(t*1.9), 1.46, -1, .17*f*(1-sm(t, tu-.12, tu+.12))-.03, uz=760, bak=bk, cat=lerp(.55, -.85, f), kas=lerp(.75, .5, f), gul=lerp(-.2, -1.1, f), agiz=.34*(1-sm(t, a+.5, a+1.1))+.12*sm(t, tu, tu+.2), goz=lerp(1.12, .78, f*(1-sm(t, tu-.1, tu+.1)))*kirp_goz(t, a+.76))
    el, dx = lerp(0, 1, f), d; P = [(975+dx, 800), (720+dx, 905+18*el), (lerp(372, 430, el)+dx, lerp(806, 962, el))]; kol(b, P, 176, 112, MUS, h=130, ten=KIM['musa']['y']['ten'], els=3.3)
    b.kordon(egri([(758+dx, 884+14*el), (800+dx, 860+14*el), (850+dx, 838+14*el), (892+dx, 812+14*el)], False), kar(MUS, SIYAH, .5), 5, h=5, met=0)
    [b.kordon(yol([(778+22*i+q+dx-8, 838-9*i+14*el), (778+22*i+q+dx+9, 838-9*i+58+14*el)]), rgb('8a3418'), 9, h=9, met=0) for i in range(5) for q in (-6, )]      # Saruca'nın o akşamki dikişi
    if g > 0: hx, hy = lerp(-160, 690, g)+dx, lerp(560, 846, g)+10*el; kol(b, [(-420, 300), (lerp(-300, 250, g), lerp(420, 520, g)), (hx, hy)], 190, 122, KIM['saruca']['kaf'], h=150, ten=KIM['saruca']['y']['ten'], els=3.6, tut=True)
    b.restore()
def gotur(b, t):
    """Saruca Musa'yı kolundan tutar, Mehmed'e yürür."""
    a, e = Tm(), y1('J24'); X = kd(t, (a-.6, 2010), (e+.9, 2560)); yr = 1-sm(t, e+.5, e+1.0); cx, cy, z = kf(t, (a-.3, (2230, 640, 1.22)), (e+1.6, (2700, 640, 1.34))); sahne_(b, cx, cy, z, True); f = t*7
    for i, (dx, r_) in enumerate(((-420, MEH), (-640, KIM['bey0']['kaf']))): er(b, X+dx, 900+18*i, .70, 1, f+i, .3, r_, 61+i, t, .5*yr+.06, mizrakli=True)
    for i, (dx, ad) in enumerate(((620, 'evrenos'), (420, 'bey2'), (230, 'bey3'))): atli(b, ad, 2900+dx, 908, .74, -1, 0, .08, 0, at_=dict(col=(KIR, DORU, YAGIZ)[i], ortu=kar(KIM[ad]['kaf'], SIYAH, .25)), ifade=dict(bak=(.7, .3), goz=.9), bin=dict(pelerin=kar(KIM[ad]['kaf'], SIYAH, .15), ruz=.2, kol_=((30, 44), (96, 24))), t=t+i)
    boydan(b, 'mehmed', 2890, 1000, .92, -1, ifade=dict(bak=(.85, 0), goz=1.*kirp_goz(t, e+.2), kas=.2), t=t)
    boydan(b, 'musa', X+104, 1002, .92, 1, ifade=dict(bak=(.75, lerp(.7, .1, sm(t, K3("Mehmed'e"), e))), cat=.1, kas=.35, goz=.95), t=t, faz=t*6.4, yur=.6*yr, kol1=((-40, 76), (-34, 150)), kol2=((22, 82), (50, 146)), bas=.08); MKOL(b, X+104, 1002); saruca(b, X-70, 1012, .92, 1, t, .6*yr, ifade=dict(bak=(.8, 0), kas=-.1), kol1=((62, 70), (148, 92)), kol2=((22, 82), (40, 146))); b.restore()
CL = isik_((.34, -.78, .54), (1.34, 1.12, .80), (.35, .35, .38), (.15, .12, .06), [], (1300, 160, 1600, ((255, 244, 200), (244, 214, 150), (150, 180, 186)), (0, .42, 1), .75), 1.0, ruz=.45)
CK = isik_((-.45, -.66, .60), (1.12, 1.0, .82), (.30, .31, .36), (.10, .08, .06), [(1080, 520, 320, 620, (.30, .24, .12))], (700, 200, 1500, ((250, 240, 200), (220, 200, 150), (110, 120, 120)), (0, .42, 1), .5), 1.02, ruz=.2)
CS = isik_((.44, -.66, .58), (1.06, .92, .80), (.31, .32, .40), (.10, .08, .07), [], (1400, 260, 1600, ((250, 226, 186), (214, 184, 156), (110, 126, 150)), (0, .42, 1), .55), 1.0, ruz=.3)
def _c(f, L):
    def g(t, S): b = Bez(S); f(b, t); return np.asarray(isikla(b, L(t) if callable(L) else L, t, S))
    return g
F = [_c(karsi, CL), _c(dovus, CL), _c(saplan, lambda t: harman(CL, CS, sm(t, K1('Yanında'), K2('eğildi')))), _c(yakin, CK), _c(sokul, CS), _c(bakis, CS), _c(gotur, CS)]
def erit(A, B, u): u = sm(u); return (A*(1-u)+B*u).astype(np.uint8)
def kare(t, S=1.):
    P = [(Tb(), .30, 'savur'), (Tc(), .5, 'savur'), (Tk(), 0, ''), (Tu(), 0, ''), (Ty(), 0, ''), (Tm(), .5, 'savur')]           # yakın planlar kesmeyle gelir, yer değişimleri savrulmayla
    for i, (q, d, ne) in enumerate(P):
        if t < q: return F[i](t, S)
        if t < q+d: u = (t-q)/d; A, B = F[i](t, S), F[i+1](t, S); return gecisler.savur_(A, B, u, t, S) if ne == 'savur' else erit(A, B, u)
    return F[-1](t, S)
