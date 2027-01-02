"""E: Çağrı. Satır bu kez saraydan çıkar. Anne mektupta bir şey arar; eli tereddüt etmez. Atlar taşa yanaşmaz."""
from ortak import *
from kapi import *
from s_b import tepeler, _panorama2, ev, kivil, iz_, sirt_y, mevsim, minyat, KISI, GIY
from s_a import latin, sini, kase, tutulan
from esya import tahtaat
# ---- E01: kapı beş kış açılmaz; sonra 'Gel' der, ulak çıkar
def kapi4(t, S):
    a, g = s0('E01')-3.1, kel('E01', 'Gel'); b = Tuval(S); y = ln(t, a+.3, g-.9)*5; w = sm(.5-.5*math.cos(2*math.pi*y)); ac = .86*yay_(ln(t, g-.1, g+1.1), .3); v = ln(t, g+.35, g+2.1); gl = lerp(.46, .64, sm(t, a, g)); k = dict(golge=gl, ton=rgb('46408c'), renk_i=rgb('ffc890'), ic=lambda q: q.yika(dik(560, 60, 1360, 980), rgb('6a5488'), .55)); z = lerp(1.0, 1.10, sm(t, a, g+1.))
    def cik(q): x = lerp(430, 2250, v**1.15); atli(q, x, 1010, .84, 1, t*11.5, 'ulak', DORU, YAGIZ, t=t, kos=1., yuz=dict(bak=(.9, .1), huz=.3), kuyruk=.5); zarf(q, x+54, 1010-.84*376+5*math.sin(t*11.5), .35, .66)
    b.save(); kamera(b, 960, lerp(550, 520, sm(t, a, g)), z); kapi(b, t, ac, cik=cik if 0 < v < 1 else None, **k)
    if w > .004 and t < g-.3: b.kat(w); kapi(b, t, 0., kis=1, golge=gl*.72, ton=rgb('4a62c4')); b.restore()
    b.restore(); return b, dict(isik=960, doy=lerp(.52, .90, sm(t, g, g+1.)))
def cagri(t, S):
    """Ulak Amasya'ya iner; uzaktaki sırtta babasının ordusu yürür."""
    a, e = CG, s0('E02')-.4; b = Tuval(S); u = ln(t, a-.4, e+.3); x = lerp(1440, 2860, 1-(1-u)**1.2); z = 1.06; b.save(); kamera(b, min(3590-960/z, x+190), 690, z); levha(b, 'panorama2', _panorama2, 3700, 2200, -100, -650, .9)
    for i in range(64):
        xi = 1180+36*i+70*(t-a); yi = float(np.interp(xi, [q[0] for q in _S41], [q[1] for q in _S41])); minik(b, xi+6*math.sin(i*2.3), yi+8+1.5*math.sin(t*6+i), .52, None, t*6+i*1.7, i % 4 != 0, tohum=i*5)
    iz_(b, x-70, 1330, t); y = sirt_y(x)+34; atli(b, x, y, .46, 1, t*12.5, 'ulak', DORU, YAGIZ, t=t, kos=1., yuz=dict(bak=(.9, .1), huz=.2), kuyruk=.6); zarf(b, x+24, y-176+4*math.sin(t*12.5), .5, .40); b.restore(); b.yika(tum(), rgb('f0b060'), .34); return b, dict(isik=900, doy=.92)
_S41 = sirt_yolu(41, 800, 110, -400, 3900); CG = max(kel('E01', 'Sefere')+.7, kel('E01', 'Gel')+1.75)
# ---- E02: mektup onun elinde; kenardaki resimde o gün
def _yer2(b): b.boya(tum(), rgb('d8a65c')); d_ = dik(-100, -100, W+100, H+100); b.desen(d_, nokta(rgb('b98240'), 46), 0, 0, 1.9, a=.6); b.yika(d_, SEPYA, .18)
def tutanel(b, x, y, yon, s=1.75, a=-.30):
    """Kâğıdı kenarından tutan el; kol aşağıdan gelir."""
    b.save(); b.tasi(x, y); b.olc(s*yon, s); yen(b, (-380, 470), (-240, 230), (-90, 8), 170, 84, *mk()[:2], .95, tohum=5+yon, kol_agzi=mk()[2]); el(b, -98, 4, a, 1.05, 'kalem', 1, KISI['mus']['ten']); b.restore()
def elresmi(q, t, uz_, op):
    """Kenardaki resim: babası elini uzatır, oğlu öper."""
    q.boya(tum(), rgb('c9502f')); q.desen(tum(), karanfil(rgb('e0a03c'), rgb('7f9a6a')), 340, 180, .62); q.boya(dik(300, 560, 840, 700), LACIVERT); q.desen(dik(300, 560, 840, 700), saz(rgb('d9a25a'), LAL), 300, 560, .5); q.kontur(dik(290, 558, 850, 720), 3.4, en=50)
    kisi(q, 700, 330+nef(t)*.4, .44, -1, 'baba', dict(bak=(.6, lerp(.3, .8, op)), gul=.25+.3*op, goz=goz_kirp(t, 2)), egil=.25, sag=dict(b=(lerp(110, 322, uz_), lerp(480, 318, uz_)-52*op), a=-.05, p='uzat'), alt='bagdas')
    kisi(q, lerp(446, 470, op), lerp(352, 402, op)+nef(t, 1)*.4, .42, 1, 'mus', dict(bak=(.7, lerp(.1, .9, op)), gul=.3, goz=lerp(1., .08, op)*goz_kirp(t, 5)), egil=lerp(.15, 1.75, op), sol=dict(b=(lerp(150, 132, op), lerp(470, 246, op)), a=-.35*op, p='ver', on=1), alt='bagdas')
def elmek(t, S):
    a, e = s0('E02')-.5, s1('E02'); ba, uz = kel('E02', 'babası'), kel('E02', 'uzatmıştı'); b = Tuval(S); pu = sm(t, ba-.55, e+.2); op = sm(t, uz-.35, e+.55); n = 4*math.sin(t*1.2); b.save(); kamera(b, lerp(930, 600, pu), lerp(560, 420, pu), lerp(.98, 1.92, pu)); sakla(b, 'yer2', _yer2, 1.2); b.save(); b.tasi(900, 590+n); b.don(-.012+.006*math.sin(t*.9)); b.tasi(-900, -590); kagit(b, 900, 590, 1240, 1000, 0., altin_=True); uz_ = sm(t, ba-.3, uz)
    minyat(b, 322, 168, 800, 676, lambda q: elresmi(q, t, uz_, op)); [yaziz(b, 870, 1420-(90 if i == 0 else 0), 236+92*i, 25, 88+i, 1.) for i in range(4)]; soz(b, 'gel', 1150, 742, 210, ln(t, a-.1, a+.75)); b.restore(); tutanel(b, 322, 800+n, 1); tutanel(b, 1478, 800+n, -1); b.restore(); return b, dict(isik=lerp(900, 560, pu), doy=.97)
# ---- E03: annesinin eli
def _annep(b):
    d = dik(-100, -100, W+100, H+100); b.boya(d, rgb('c9b2a6')); b.desen(d, lale(rgb('a8687a'), rgb('8a9a6a'), rgb('c9b2a6')), 10, 20, 1.7, a=.7); b.yika(d, SEPYA, .28); q = kemer(1220, 1830, 20, 800, .5); b.boya(q, ZUMRUT); b.desen(q, nokta(None, 30), 0, 0, 1.3); b.kontur(q, 7, en=80); i = kemer(1282, 1768, 92, 790, .5); b.boya(i, rgb('fff3cf'), ton=(0, 90, 0, 790, rgb('f6dca0'))); b.save(); b.kirp(i); dag(b, 6, 640, 40, rgb('d9cf9a'), rgb('f3e6bd'), cizgi=.3); servi(b, 1690, 800, 330, rgb('9fb08a')); b.restore(); b.kontur(i, 6, en=80); k = dik(-100, 800, W+100, 840); b.boya(k, SAFRAN); b.kontur(k, 5, en=80); h = dik(-100, 840, W+100, H+100); b.boya(h, LACIVERT); b.desen(h, saz(rgb('c99a4a'), LAL), 0, 830, 1.5)
def _tepsi(b): b.boya(tum(), NAR); d = dik(-100, -100, W+100, H+100); b.desen(d, saz(rgb('d9a25a'), LACIVERT), 60, 0, 2.2); b.yika(d, SEPYA, .35); e = daire(960, 640, 860, 420); b.yika(daire(980, 690, 880, 430), SEPYA, .6, 24); b.boya(e, rgb('c9793f'), ton=(100, 220, 1800, 1060, rgb('e2a667'))); [b.hat(firca([(960+835*math.cos(i*.1047-.05), 640+408*math.sin(i*.1047-.05)), (960+760*math.cos(i*.1047), 640+368*math.sin(i*.1047)), (960+835*math.cos(i*.1047+.05), 640+408*math.sin(i*.1047+.05))], 5), SEPYA, .7) for i in range(60)]; b.kontur(e, 7, en=100)
def zehir(t, S):
    """Aynı el iki kez: çocuğun kâsesini örter ve önünden çeker, genç adamınkini de. Üçüncüde kâse yok, mektup var; gidecek eli bileğinden tutar."""
    a, m, k, e = s0('E03')-.45, lerp(s0('E03'), kel('E03', 'Bu kez'), .42), kel('E03', 'Bu kez')-.35, s0('E04')-.5; g_ = kel('E03', 'gitme')+.05; b = Tuval(S); b.save(); kamera(b, lerp(960, 1040, sm(t, k, e)), lerp(610, 600, sm(t, k, e)), 1.05+.16*sm(t, k, e)); sakla(b, 'tepsi', _tepsi, 1.25)
    for i, (t0, t1, s_, kim, an, xs, ys) in enumerate(((a, m, 1.12, 'musc', 'anne', 1068, 530), (m, k, 1.72, 'mus', 'annei', 1130, 496))):
        if not t0 <= t < t1+.12: continue
        u = (t-t0)/(t1-t0); gi = 1. if i == 0 else sm(u, -.10, .20); ce = ln(u, .55, 1.0); ce = ce*ce*(3-2*ce); bx, by = lerp(1000, 880, gi)-1250*ce, lerp(-240, 650, gi)+110*ce; v = sm(u, .30, .48); D_ = mk()
        b.save(); b.tasi(bx, by); b.olc(1.95); (kase(b, 0, 0, 1.) if i == 0 else kase(b, 0, 0, 1., AK, NAR, rgb('b5763a'))); b.restore(); buhar(b, bx, by-85, t, .75*(1-v)*gi, 220)
        g = sm(u, .02, .30); ge = sm(u, .66, 1.0); du = .5*sm(u, .42, .56); x, y = lerp(2170, xs, g)+(150*du+960*ge), ys-34*du+70*ge+4*math.sin(t*2.3)          # kadrajın dışından girer, dışına çıkar: iki el aynı kenarda yer değiştirmez
        b.save(); b.tasi(x, y); b.olc(-s_, s_); yen(b, (-760, 190), (-400, 90), (-96, 2), 170, 84, AK if i == 0 else D_[0], None if i == 0 else D_[1], .95, tohum=6, kol_agzi=D_[2]); el(b, -104, 0, .06, .94, 'kalem', 1, KISI[kim]['ten'], elde=lambda q: tutulan(q, math.pi+lerp(.42, .10, du), 1.05)); b.restore()
        if v > 0: b.save(); b.tasi(lerp(-240, 985, v)+(bx-880), lerp(1060, 578, v)+(by-650)*gi); b.olc(1.85); yen(b, (-560, 420), (-300, 190), (-96, 4), 176, 84, MOR, karanfil(HARDAL, CAGLA), .95, tohum=5, kol_agzi=GUL if i == 0 else KULRENGI); el(b, -104, 0, -.02, 1., 'uzat', 1, KISI[an]['ten']); b.restore()
    if t >= k-.1:
        g1, g2, tt = sm(t, k-.1, k+.56), sm(t, k+.66, g_+.05), 20*math.sin(min(1, max(0, (t-g_-.15)*.9))*math.pi)*(t > g_+.15)+14*sm(t, g_+1.5, g_+2.2); lx, ly = lerp(2420, 790, g1), lerp(560, 650, g1); b.save(); b.tasi(lx, ly); b.don(lerp(.30, -.07, g1)); kagit(b, 0, 0, 640, 420, 0., altin_=True); [yaziz(b, -250, 250-(70 if i == 0 else 0), -128+56*i, 17, 88+i, 1.) for i in range(2)]; yazi(b, 'gel', 0, 130, 150); b.restore()
        x, y = lerp(lx+190, 1310, g2)+tt, lerp(ly+10, 548, g2); D_ = mk(); b.save(); b.tasi(x, y); b.olc(-1.72, 1.72); yen(b, (-760, 190), (-400, 90), (-96, 2), 170, 84, D_[0], D_[1], .95, tohum=6, kol_agzi=D_[2]); el(b, -104, 0, .06, .94, pz('dur', 'uzat', g2, .12, .05), 1, KISI['mus']['ten']); b.restore()
        v = sm(t, g_-.42, g_+.04)
        if v > 0: b.save(); b.tasi(lerp(-200, x+268, v), lerp(1180, y+42, v)); b.olc(1.85); yen(b, (-760, 560), (-400, 300), (-96, 40), 176, 84, MOR, karanfil(HARDAL, CAGLA), .95, tohum=5, kol_agzi=KULRENGI); el(b, -104, 40, -.42, 1., 'tut', 1, KISI['annei']['ten']); b.restore()
    b.restore(); return b, dict(isik=1000, doy=.95)
# ---- E04: ellerini öper. Annenin öbür eli beklemez
def anneop(t, S):
    a, e = s0('E04'), s1('E04'); m = kel('E04', 'Babam'); b = Tuval(S); op = sm(t, e+.1, e+.8); gb = sm(t, a+.10, a+.55)*(1-sm(t, m-.80, m-.25)); ko = sm(t, e+.5, e+1.15); kon = abs(math.sin(t*7.))*(kel('E04', 'Babam')+.1 < t < kel('E04', 'yaparım')+.5); b.save(); kamera(b, 900, 560, lerp(1.04, 1.28, sm(t, a, e+1.5))); sakla(b, 'annep', _annep, 1.1); isik_(b, 1525, 420, 800, rgb('fff0c0'), .3)
    M = (600, lerp(452, 500, op)+nef(t)); gs = .92; X1, Y1_, s1_ = 1130, 440, 1.24; f = lambda X, Y: (-(X-X1)/s1_/gs, ((Y-Y1_)/s1_-128)/gs+150); hx, hy = lerp(800, 752, op), lerp(800, 628, op)
    yk_ = sm(t, a-.5, a+.4)*(1-sm(t, kel('E04', 'Babam')-.2, kel('E04', 'Babam')+.7)); kd = abs(math.sin(t*8.5))*(kel('E04', 'da')-.3 < t < kel('E04', 'dedi')+.35)                       # dostları: arkasında, eğilmiş
    for j, (k_d, x, y, s_) in enumerate((('dost2', 40, 470, 1.0), ('dost1', 268, 416, 1.08))): kisi(b, x+34*yk_, y+nef(t, 3+j), s_, 1, k_d, dict(bak=(.95, lerp(.5, .15, yk_)), huz=.8, cat=.2*yk_, gul=-.45, agiz=.3*kd*(j == 1), goz=goz_kirp(t, 5+j)), egil=.2+.7*yk_, sag=dict(b=(lerp(70, 245, yk_*j), lerp(500, 372, yk_*j)), a=-.2*yk_*j, p=pz('dur', 'ver', yk_*j, .3)), alt='bagdas', golge=(-30, 26, .38, 24))
    kisi(b, *M, 1.22, 1, 'mus', dict(bak=(lerp(lerp(.75, -1.05, gb), .5, op), lerp(lerp(-.1, .25, gb), .9, op)), goz=lerp(1., .1, op)*goz_kirp(t, 4), gul=.35-.20*gb, huz=.25*op, agiz=.25*kon), egil=lerp(.1-.55*gb, 1.75, op), alt='bagdas', golge=(-30, 26, .42, 24))
    kisi(b, X1, Y1_+nef(t, 1), s1_, -1, 'annei', dict(bak=(.6, lerp(.3, .8, op)), cat=.3*(1-op), huz=.6, goz=.9*goz_kirp(t, 3), gul=-.15), egil=.3+.5*ko, sol=dict(b=f(hx, hy), a=-.02, p='uzat'), alt='bagdas', golge=(36, 26, .42, 24))
    fm = lambda X, Y: ((X-M[0])/1.22, (Y-M[1])/1.22-128+150); b.save(); b.tasi(*M); b.olc(1.22); b.tasi(0, 128-150); w = fm(hx-60, hy+64); yen(b, (-134, 244), (-96, 430), w, 128, 66, *mk()[:2], .95, tohum=7, kol_agzi=mk()[2]); el(b, *w, lerp(-.15, -.55, op), 1.02, 'ver', 1, KISI['mus']['ten']); b.restore()
    x1, y1 = lerp(1010, 812, ko), lerp(860, 618, ko); b.save(); b.tasi(X1, Y1_); b.olc(-s1_, s1_); b.tasi(0, 128); b.olc(gs); b.tasi(0, -150); w = f(x1, y1); yen(b, (-134, 244), (lerp(-170, 20, ko), lerp(430, 330, ko)), w, 128, 66, MOR, None, .95, tohum=7, kol_agzi=KULRENGI); el(b, *w, lerp(.2, .22, ko), .96, pz('uzat', 'dur', ko, .5), 1, KISI['annei']['ten']); b.restore(); b.restore(); return b, dict(isik=700, doy=.95)
# ---- E05: binek taşı
def _avluk(b): b.boya(tum(), GOK1, ton=(0, 0, 0, 620, GOK2)); dag(b, 51, 430, 90, rgb('a9b9cc'), rgb('ead9b8'), 1200, 1.4); w = dik(-100, 380, W+100, 812); b.boya(w, rgb('dfd0ac')); b.desen(w, altigen(GOK, rgb('efe8d2'), LAL), 0, 380, .9, a=.45); b.yika(w, SEPYA, .2); b.kontur(w, 6, en=100); u = dik(-100, 360, W+100, 396); b.boya(u, rgb('b4553c')); b.kontur(u, 5, en=80); q = kemer(180, 480, 430, 812, .5); b.boya(q, LACIVERT); b.desen(q, bulut(), 0, 0, .9); b.kontur(q, 6, en=70); i = kemer(216, 444, 476, 812, .5); b.boya(i, rgb('5a3a34')); b.kontur(i, 5, en=70); [servi(b, x, 372, h) for x, h in ((1500, 260), (1640, 190), (760, 210))]; z = dik(-100, 806, W+100, H+100); b.boya(z, rgb('d9c69a'), ton=(0, 806, 0, 1080, rgb('c3ab78'))); b.kontur(dik(-100, 804, W+100, H+200), 5, en=90); r = rg(4); [b.tel(daire(float(x), float(y), 46, 13), SEPYA, 2.6, .35) for x, y in zip(r.uniform(0, 1900, 46), r.uniform(840, 1070, 46))]
def tas_(b, x, y, s=1.):
    """Binek taşı: iki basamak."""
    b.save(); b.tasi(x, y); b.olc(s); b.yika(daire(20, 8, 190, 26), SEPYA, .5, 12)
    for x0, x1, h in ((-150, 150, 64), (-20, 150, 138)): p = egri([(x0, 0, 's'), (x0+6, -h, 's'), (x1, -h-3, 's'), (x1+4, 0, 's')]); b.boya(p, rgb('b9b2a4')); b.yika(egri([(x0, 0), (x0+5, -h), (x0+50, -h), (x0+40, 0)]), SEPYA, .4, 9); q = egri([(x0+4, -h, 's'), (x0+24, -h-24, 's'), (x1-8, -h-26, 's'), (x1, -h-3, 's')]); b.boya(q, rgb('d9d3c4')); b.kontur(p, 5.5, en=70); b.kontur(q, 5, en=70)
    b.restore()
KISI['dost1'] = dict(KISI['ibr'], renk=CAGLA, burun=7, en=0, yas=.4); GIY['dost1'] = (rgb('5f7a6a'), lambda: lale(HARDAL, KUM, rgb('5f7a6a')), KUM, None, NAR); KISI['dost2'] = dict(KISI['rus'], renk=rgb('7a5a8a'), sakal='kisa', biyik=1.); GIY['dost2'] = (rgb('8a5f48'), None, KUM, None, LACIVERT)
KISI['torun'] = dict(KISI['musc'], sarikr=rgb('cdbf9f'), renk=CAGLA, burun=-9, kk=.5); GIY['torun'] = (rgb('8fa884'), lambda: nokta(rgb('e6dcb8')), KUM, None, HARDAL)
def toz_(b, x, y, u, s=1., yon=1, tohum=1):
    """Toynağın altından kalkan toz: yassı bulut ve iki üç kıvrım; açılıp dağılır. u: geçen sn."""
    if not 0 < u < 1.5: return
    r = rg(77, tohum); so = (1-sm(u, .3, 1.45))*sm(u, 0., .16)
    for i in range(6):
        h = float(r.uniform(.5, 1.)); d = 1-math.exp(-u*3.2*h); px = x+yon*s*(20+140*float(r.uniform(.2, 1.)))*d; py = y-s*(4+44*float(r.uniform(.1, 1.)))*d; w = s*(14+40*h*d); b.boya(daire(px, py, w*1.5, w*.66), rgb('eadcb6'), .55*so*h, blur=.28*w)
        if i % 2 == 0: b.hat(firca([(px-w*.9, py+w*.25), (px-w*.2, py-w*.62), (px+w*.85, py-w*.1), (px+w*.35, py+w*.18)], 3.4, uc=(.15, .1)), SEPYA, .55*so*min(1., u*6))
def _at_x(t, Y):
    """Atın yolu: [(an, x), ..]; aralar yumuşak."""
    for (t0, x0), (t1, x1) in zip(Y, Y[1:]):
        if t <= t1: return lerp(x0, x1, sm(t, t0, t1))
    return Y[-1][1]
def _at_dur(t, Y, k, x0, s):
    """Yürür, k anında ön ayaklarını gerip durur, sonra adım adım geri çekilir. Toynaklar yere kilitli."""
    x = _at_x(t, Y); g = adimla((x0-x)/s, 176., 30.); d = sm(t, k-.10, k+.08); c = sm(t, k+.52, k+.86); r = t-k; F = ((-80, 0), (-112, 0), (206, 0), (178, 0)); kay = 15*(1-math.exp(-max(0., r)*7)); v = d*(1-c); Y_ = [(lerp(a[0], f[0]+(kay if i > 1 else 0), v), a[1]*(1-v)) for i, (a, f) in enumerate(zip(g, F))]; return x, Y_, v, c, r
def taslar(t, S, son=None):
    """Mustafa binek taşının üstünde bekler. İki at da taşa varmadan ön ayaklarını gerer, başını atar, geri çekilir; taşla at arasında boşluk kalır."""
    a, e = s0('E05'), s1('E05'); y1 = kel('E05', 'yanaşmadı'); k2 = kel('E05', 'Başka'); y2 = kel('E05', 'o da'); b = Tuval(S); b.save(); yk = t >= k2-.2; KA = ((YAGIZ, MUREKKEP, rgb('b9ab92')), (DORU, rgb('3a2618'), GOK))[int(yk)]; s = 1.36
    if not yk: d = y1-.42; Y = [(kel('E05', 'Atını')-.75, 2480), (d-.06, 1476), (d, 1470), (d+.5, 1470), (d+1.5, 1770), (d+3.2, 1830)]
    else: d = y2+.16; Y = [(k2-.55, 2200), (d-.12, 1424), (d, 1408), (d+.46, 1408), (d+1.35, 1730), (d+3.0, 1790)]
    x, AY, v, c, r = _at_dur(t, Y, d, Y[0][1], s); tt = math.exp(-max(0., r)*9)*math.sin(max(0., r)*52)*(r > 0)
    if yk: u = sm(t, k2-.2, d); q = sm(t, d+.30, d+1.25); kamera(b, lerp(lerp(1040, 1000, u), 1040, q), lerp(lerp(792, 800, u), 600, q)+5*tt, lerp(lerp(1.74, 1.84, u), 1.16, q))
    else: kamera(b, lerp(985, 1060, sm(t, d-1.5, d+1.2)), 560+4*tt, 1.0+.06*sm(t, a-1, k2))
    sakla(b, 'avluk', _avluk, 1.35); kisi(b, 296, 512+nef(t)*.4, .27, 1, 'annei', dict(bak=(.9, .1)), alt='ayak'); kisi(b, 380, 612+nef(t, 1)*.3, .19, 1, 'torun', dict(bak=(.9, -.1)), alt='ayak'); tas_(b, 640, 1006, 1.25)
    uz = sm(t, d-.9, d-.1)*(1-sm(t, d+.55, d+1.3)); dus = sm(t, d+.4, d+1.2); ir = sm(t, d-.02, d+.14)*(1-sm(t, d+.3, d+.8))
    kisi(b, 712-9*ir, 333+nef(t)*.9, .45, 1, 'mus', dict(bak=(.85, lerp(lerp(.45, .2, uz), .72, dus)), cat=.35*dus, kas=.8*ir, gul=.05-.2*dus, goz=goz_kirp(t, 4)), egil=.35*uz-.25*ir, sag=dict(b=(lerp(70, 262, uz), lerp(540, 392, uz)), a=.1, p='uzat'), alt='ayak')
    sv = math.exp(-max(0., r-.45)*1.1)*sm(r, 0, .2); at_ = sm(t, d-.02, d+.16); sal_ = math.sin(max(0., r)*8.4)*sv; kok = (sm(t, d-1.0, d-.25)*(1-sm(t, d-.06, d+.12))) if yk else 0.; yur_ = abs(math.sin((Y[0][1]-x)/s/176.*2*math.pi)); bas_a = lerp(.05+.05*yur_+.12*kok, -.62+.16*sal_, at_)*(1-.55*sm(r, 1.5, 2.8)); by_ = lerp(.10*yur_+1.05*kok, -.02, at_); gb = .75*at_*(1-.5*sm(r, 1.2, 2.4))
    # dizgin halkası (çenede)
    hx0, hy0 = x-s*(208-60*by_-58*gb), 1012-s*(392-130*by_+16*gb)+s*20*v; bx, by = hx0-.92*s*(86*math.cos(bas_a)-112*math.sin(bas_a)), hy0+.92*s*(86*math.sin(bas_a)+112*math.cos(bas_a))
    # seyis atın öbür yanında: yürürken başın yanında, at durunca kolundan çekilir, topuklarını dayayıp geri asılır
    dn = d+(.34 if yk else -.02); ge = ln(t, dn, dn+.16); cek = (.55+.25*math.sin(t*13)*sv)*(1-.45*sm(r, 1.5, 2.6)); sx = max(880, lerp(x-s*(372 if yk else 392), max(bx-(205 if yk else 150), 905 if yk else 960), sm(t, dn-.1, dn+(.62 if yk else .30))));          # yedekte çeken atın önünde yürür; yüzü görünür
    sy, ss = 531, .44; kk = ['kapici', 'seyis'][int(yk)]; yn = -math.cos(math.pi*ge); yn = math.copysign(max(.55, abs(yn)), yn); ho = lambda X, Y_: ((X-sx)/ss/yn, (Y_-sy)/ss)
    if yn < 0: kisi(b, sx, sy+nef(t, 4)+5*abs(math.sin(t*9))*(1-v), ss, yn, kk, dict(bak=(.6, .1-.6*v), kas=.5*v), egil=.15-.9*v, sag=dict(b=(-196, lerp(474, 428, v)), a=2.72, p='tut', d=(-216, lerp(374, 350, v))), alt='ayak', faz=t*9, yur=1.-v); wx = sx+ss*yn*(-196-52); wy = sy+ss*(lerp(474, 428, v)+2); b.hat(firca([(wx, wy), ((wx+bx)/2, (wy+by)/2+18), (bx, by)], 7, uc=(.9, .9), n=30), NAR)
    else:
        hb = ho(bx-46, by+84); hb = (max(130, min(345, hb[0])), max(140, min(430, hb[1]))); hw = (sx+ss*(hb[0]+34)*yn, sy+ss*(hb[1]-4))
        kisi(b, sx, sy+5*v, ss, yn, kk, dict(bak=(.75, -.5), cat=.7, agiz=.35*sv, kas=.3), egil=-1.25*cek, sag=dict(b=hb, a=-.45, p='tut'), sol=dict(b=(hb[0]-34, hb[1]+40), a=-.45, p='tut'), alt='ayak', faz=r*9, yur=.5*sv)
        b.hat(firca([hw, ((hw[0]+bx)/2, (hw[1]+by)/2+26*math.exp(-r*6)), (bx, by)], 7, uc=(.9, .9), n=30), NAR); toz_(b, sx+26, 1032, t-dn-.1, .7, -1, 21+int(yk)); toz_(b, sx+40, 1032, r-.72, .6, -1, 23)
    at(b, x, 1012, s, -1, 0., KA[0], KA[1], 0., bas=bas_a, boyun=by_, t=t, ortu=KA[2], kulak=lerp(.0, .95, at_)*(1-.4*sm(r, 1.6, 2.6)), agiz=.9*sv*at_, soluk=max(.25, sv), goz=1., kuyruk=lerp(0, .9, sv), yer=AY, yas=.125*v+.03*c*sv, cok=20*v, geri=gb)
    for i, (dx, g) in enumerate(((212, 0.), (184, .05), (-80, .02))): toz_(b, x-s*dx, 1014, r-g, 1.0, -1 if i < 2 else 1, i+5*int(yk))
    for i, g in enumerate((.72, 1.0, 1.3)): toz_(b, x-s*(150-130*(i % 2)), 1016, r-g, .6, 1, 9+i)
    b.restore(); return b, dict(isik=900, doy=.9)
# ---- E07: alın alına; yerden biner; kadraj anneyle kalır
def _gokalin(b): b.boya(tum(), GOK1, ton=(0, 0, 0, 900, GOK2)); dag(b, 51, 620, 120, rgb('a9b9cc'), rgb('ead9b8'), 1400, 1.); dag(b, 52, 800, 80, rgb('e0c39a'), rgb('f0e3bd'), 1400, 1., 30)
def alin_(b, t, a, e, kol=True, gi=1.):
    """Alın alına: adam solda, at sağda. gi: yaklaşma 0-1."""
    n = 5*math.sin(t*1.5); hx, hy = lerp(1500, 1128, gi), lerp(330, 262, gi)+n*.5; b.save(); b.tasi(hx, hy); b.olc(-3.05, 3.05); q = egri([(-16, -12), (-60, 20), (-150, 150), (-330, 420), (-60, 420), (-20, 250), (20, 110), (-6, 60)]); b.boya(q, YAGIZ); b.save(); b.kirp(q); b.yika(egri([(-60, 100), (20, 90), (-20, 250), (-60, 420), (-160, 420)]), MUREKKEP, .5, 12); b.restore(); b.kontur(q, 2.2, en=60); rr = rg(6); b.restore()
    b.save(); b.tasi(hx, hy); b.olc(-1, 1); tp_ = ornek([(-16, -12), (-60, 20), (-150, 150), (-330, 420)], 24)*3.05          # yele: enseden boyna düşen, üst üste binen tutamlar
    for i in range(21, -1, -1): q0 = tp_[i]; u_ = i/23; sa_ = 9*math.sin(t*1.2+i*.5); w0 = 74-16*abs((i % 3)-1); q_ = [(q0[0]+20, q0[1]-34), (q0[0]+52+10*(i % 2)+sa_*.5, q0[1]+40), (q0[0]+50+sa_, q0[1]+128+18*(i % 3)), (q0[0]+16+1.6*sa_, q0[1]+206+34*(i % 3))]; b.hat(firca(q_, w0, uc=(.10, .03), bas=(.45, 1., .75, .08)), MUREKKEP); [b.hat(firca([(x_+o_, y_) for x_, y_ in q_], 4, uc=(.3, .1)), rgb('6f6a78'), .55) for o_ in (-9, 8)]
    b.restore()
    at_bas(b, hx, hy, 3.05, 0, YAGIZ, MUREKKEP, goz=.16 if gi > .8 else 1., kulak=.15+.1*math.sin(t*1.7), dizgin=NAR, soluk=.4+.4*math.sin(t*1.5)) if 0 else (b.save(), b.tasi(hx, hy), b.olc(-1, 1), at_bas(b, 0, 0, 3.05, lerp(.1, .60, gi), YAGIZ, MUREKKEP, goz=lerp(1., .30, sm(gi, .6, 1.))*goz_kirp(t, 7), kulak=.15+.1*math.sin(t*1.7), dizgin=NAR, soluk=.4+.4*math.sin(t*1.5)), b.restore())
    kisi(b, lerp(560, 700, gi), 470+n, 1.62, 1, 'mus', dict(bak=(.8, lerp(0, .5, gi)), goz=lerp(1, .08, sm(gi, .5, .95)), gul=.25, huz=.35*gi), egil=lerp(.1, 1.35, gi)); 
    if kol: b.save(); b.tasi(lerp(900, 1080, gi), lerp(900, 742, gi)+n*.6); b.olc(1.62); yen(b, (-420, 190), (-250, 190), (-96, 10), 150, 84, *mk()[:2], .95, tohum=7, kol_agzi=mk()[2]); el(b, -104, 8, -.45, 1.05, 'uzat', 1, KISI['mus']['ten']); b.restore()
def alin(t, S):
    a, e = s0('E07'), s1('E07'); b = Tuval(S); b.save(); kamera(b, 980, 500, lerp(1., 1.1, sm(t, a-1, e))); sakla(b, 'gokalin', _gokalin, 1.1); alin_(b, t, a, e, gi=sm(t, a-.5, a+1.1)); b.restore(); return b, dict(isik=1000, doy=.92)
def uzengi(t, S):
    """Eteğin ucundan çıkan ayak üzengiye basar; at yürür."""
    a = kel('E07', 'atına'); b = Tuval(S); k = a+.35; v = sm(t, a-.55, k); yr = sm(t, k+.5, k+1.3); b.save(); kamera(b, 960, 560, 1.0+.05*sm(t, a-1, a+2)); sakla(b, 'gokalin', _gokalin, 1.1); dy = 18*math.exp(-3*max(0, t-k))*math.sin(9*max(0, t-k))+7*math.sin(t*6)*yr; b.tasi(70*yr*max(0, t-k-.5), 0); at(b, 900, 2080+dy, 5.6, 1, 1.2+t*5*yr, YAGIZ, MUREKKEP, yr, t=t, ortu=rgb('b9ab92'), ortud=nokta(NAR), golge=False)
    sl = .07*math.sin(t*3)*(1-v)+.02*math.sin(t*6)*yr; b.save(); b.tasi(880, 470+dy); b.don(sl); b.hat(firca([(0, -260), (0, 60)], 20, uc=(1, 1), us=.1), NAR); x, y = lerp(-430, 0, v), lerp(820, 262, v)                 # üzengi kayışı; ayak
    b.save(); b.tasi(x, y); b.don(lerp(.30, -.04, v)); b.olc(2.3); p = egri([(-44, -14), (-40, -90), (40, -90), (42, -44), (92, -14), (110, 8), (96, 18), (-40, 18)]); b.boya(p, HARDAL); b.yika(egri([(-60, 20), (-50, -100), (-14, -100), (-10, 20)]), SEPYA, .45, 7); b.kontur(p, 3.6, en=60); kivrim(b, [(-30, 8), (40, 6), (100, 8)], 3.)
    sv = 9*math.sin(t*5)*(.4+.6*yr); g = egri([(-120, -560), (-150, -260), (-136+sv, -62), (-40+sv, -44), (50+sv, -56), (118+sv, -78), (110, -260), (96, -560)]); kumas(b, g, *mk()[:2], 1.1); [kivrim(b, [(-80+62*i, -540), (-84+64*i+sv*.6, -260), (-78+58*i+sv, -66)], 3.6, rgb('b9ab92')) for i in range(4)]; b.restore()
    q = egri([(-112, 306, 's'), (-96, 150), (0, 58, 's'), (96, 150), (112, 306, 's')], False); b.tel(q, MUREKKEP, 27); b.tel(q, HARDAL, 18); b.altin(q, 1., 11); d = dik(-136, 300, 136, 334, 12); b.altin(d); b.kontur(d, 5); b.restore(); b.restore(); return b, dict(isik=900, doy=.92)
_YOL = [(900, 1200), (1180, 1010), (1500, 910), (1610, 840), (1450, 770), (1270, 725), (1330, 672), (1240, 628), (1190, 600)]
def _uzak(b): tepeler(b, 2400, -200, 1300); dag(b, 53, 640, 110, rgb('d9c08f'), rgb('f0e3bd'), 1400, 1.6, 40, x0=-400, x1=2600); dag(b, 54, 800, 90, rgb('b9c48c'), rgb('e6e2b4'), 1400, 1.4, 90, x0=-400, x1=2600); q = serit(ornek(_YOL, 90), np.interp(np.linspace(0, 1, 90), [0, .4, .7, 1], [210, 90, 34, 5])); b.boya(q, rgb('f3e6c4')); b.kontur(q, 4, en=90)
YG = ornek(_YOL, 300)
def gidis(t, S):
    """Babası uzakta bir noktaya döner. Çocuk oyuncak atını kaldırır, tam orada sürer."""
    a = s0('E08')-.9; e = s0('F01')-.7; b = Tuval(S); m = s1('E08')+.9; u = ln(t, a-.6, m+.9); z = lerp(1., 1.16, sm(t, a, e)); b.save(); kamera(b, lerp(960, 900, sm(t, a, e)), lerp(540, 560, sm(t, a, e)), z); sakla(b, 'uzak', _uzak, 1.15); v = 1-(1-u)**1.5; p = ara_(YG, (40+259*v)/299); s = float(np.interp(v, [0, .35, .7, .9, 1], [.52, .26, .09, .03, .012]))
    if s > .05: atli(b, float(p[0]), float(p[1]), s, 1 if YG[min(299, int(44+259*v))][0] >= p[0] else -1, t*7, 'mus', YAGIZ, MUREKKEP, t=t, yuz=dict(bak=(.5, 0)))
    r = lerp(0, 9, sm(s, .13, .03)) if s < .13 else 0; so = 1-sm(t, m+.9, m+1.7)
    if r > 0 and so > 0: px, py = float(p[0]), float(p[1])-170*s; isik_(b, px, py, 120, AK, .55*sm(s, .13, .03)*so); b.boya(daire(px, py, r*.8, r), AK, so); b.tel(daire(px, py, r*.8, r), SEPYA, 1.6, .6*so)
    kl = sm(t, m+.5, m+1.9); kn = sm(t, m+1.7, m+2.5)*(1-sm(t, e-.4, e+.2)); hp = abs(math.sin(t*5.4)); hx, hy = lerp(150, 318, kl)+16*math.sin(t*2.7)*kn, lerp(262, -42, kl)-26*hp*kn
    kisi(b, 430, 470+nef(t)*1.6, 1.85, 1, 'annei', dict(bak=(.95, lerp(.5, lerp(.1, .6, kl), u)), huz=.75, gul=-.2, goz=.95*goz_kirp(t, 3)), egil=.1, sag=dict(b=(lerp(70, 120, sm(u, .5, .8)), lerp(520, 300, sm(u, .5, .8))), a=-1.1*sm(u, .5, .8), p='dur'))
    kisi(b, 850, 772+nef(t, 2)*1.2, 1.30, 1, 'torun', dict(bak=(.9, lerp(-.15, -.45, kl)), gul=lerp(-.05, .28, kn), goz=goz_kirp(t, 6)), sag=dict(b=(58, 470), a=.1), sol=dict(b=(hx, hy), a=lerp(-.5, -.75, kl), p='kalem', on=1), ara=lambda q: tahtaat(q, hx+44, hy-40, .92, a=lerp(.10, .02, kl)-.15*math.cos(t*5.4)*kn, eski=.9, golge=False)); b.restore(); adi(b, 'Mehmed', 1340, 640, t, kel('E08', 'Mehmed')-.1, 2.6, boy=82); return b, dict(isik=1300, doy=lerp(.9, .5, sm(t, a, e)))
k_ = kel
PLAN = [('kapi4', s0('E01')-3.1, kapi4, dict(sure=1.2, x=960, y=900)), ('cagri', CG, cagri, None), ('elmek', s0('E02')-.5, elmek, dict(sure=.9, x=1400, y=620)), ('zehir', s0('E03')-.45, zehir, None), ('anneop', s0('E04')-.5, anneop, None), ('taslar', s0('E05')-.9, taslar, dict(sure=1.1, x=1810, y=330)), ('alin', s0('E07')-.7, alin, None), ('uzengi', k_('E07', 'atına')-.35, uzengi, None), ('gidis', s0('E08')-.9, gidis, None)]
