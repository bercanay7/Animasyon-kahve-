"""E: Çağrı. Satır bu kez saraydan çıkar. Anne mektupta bir şey arar; eli tereddüt etmez. Atlar taşa yanaşmaz."""
from ortak import *
from s_b import zarf, levha, tepeler, _panorama, ev, kivil, GOK1, GOK2, KISI, GIY
from s_a import latin, sini, kase
KISI['seyis'] = dict(KISI['kapici'], sakal='yok', biyik=1., renk=GOK, en=-2, burun=6); GIY['seyis'] = (rgb('7a8a5c'), lambda: nokta(KUM), KUM, None, NAR)
# ---- E01: satır saraydan çıkar
YE = [(500, 740), (700, 470), (940, 210), (1250, 330), (1640, 130), (1990, 300), (2340, 150), (2660, 400), (2960, 340), (3120, 560), (3172, 684)]
def cagri(t, S):
    a, e = s0('E01'), s0('E02')-.4; b = Tuval(S); v = ln(t, a-2.6, e-.9); v = v*v*(3-2*v)*.5+v*.5; Q = ornek(YE, 200); q = Q[min(199, int(199*v))]; kx = lerp(900, 2870, sm(v)); z = lerp(1.05, .86, math.sin(v*math.pi))*lerp(1, 1.35, sm(v, .86, 1)); b.save(); kamera(b, min(3585-960/z, lerp(kx, 3000, sm(v, .86, 1))), lerp(500, 620, sm(v, .8, 1)), z); levha(b, 'panorama', _panorama, 3700, 2200, -100, -650, .9)
    p, u = kivil(YE, max(.02, v), t, 17, 300, 10.); b.hat(p, MUREKKEP, .94); zarf(b, *u, .14*math.sin(t*2.1), 1.15); b.restore(); return b, dict(isik=900, doy=lerp(.5, .95, v))
# ---- E02: kapıyı o açar
def _kapid(b):
    d = dik(-100, -100, W+100, H+100); b.boya(d, rgb('dccdaa')); r = rg(9)
    for y in range(-60, 960, 92):
        for x in range(-140+(y//92 % 2)*100, 2060, 204): q = egri([(x, y, 's'), (x+198, y-3, 's'), (x+200, y+86, 's'), (x+2, y+88, 's')]); b.boya(q, kar(rgb('dccdaa'), rgb('c0a67c'), float(r.uniform(0, .5)))); b.tel(q, SEPYA, 3.4, .5)
    q = kemer(560, 1360, 20, 990, .46); b.boya(q, LACIVERT); b.desen(q, bulut(), 0, 0, 1.25); b.kontur(q, 8, en=90); b.boya(dik(-100, 980, W+100, H+100), rgb('b9a784')); b.kontur(dik(-100, 978, W+100, H+200), 6, en=100)
def _iceri(b): b.boya(tum(), rgb('e9c98a')); d = dik(-100, -100, W+100, H+100); b.desen(d, karanfil(rgb('c86a54'), rgb('8a9a6a')), 0, 0, 1.3, a=.8); b.yika(d, SEPYA, .22); isik_(b, 960, 420, 620, a=.5); b.boya(dik(400, 900, 1500, 1200), NAR); b.desen(dik(400, 900, 1500, 1200), saz(rgb('d9a25a'), LACIVERT), 0, 880, 1.)
def kanat(b, x0, x1, y0, y1, ac, yon):
    """Ahşap kapı kanadı; ac 1: içeri açılmış."""
    w = (x1-x0)*(1-.86*ac); xa = x0 if yon > 0 else x1; X = lambda u: xa+w*u*yon; k = 46*ac; Y = lambda u, y: y+(k if y < (y0+y1)/2 else -k*.35)*u; p = egri([(X(0), y0, 's'), (X(1), Y(1, y0), 's'), (X(1), Y(1, y1), 's'), (X(0), y1, 's')]); b.boya(p, rgb('8a5a36')); b.save(); b.kirp(p); b.yika(p, SEPYA, .25+.35*ac)
    for j in range(5):
        h = (y1-y0)/5; ya = y0+h*j+18; yb = y0+h*(j+1)-18; q = egri([(X(.12), Y(.12, ya), 's'), (X(.88), Y(.88, ya), 's'), (X(.88), Y(.88, yb), 's'), (X(.12), Y(.12, yb), 's')]); b.boya(q, rgb('a8743c')); b.kontur(q, 4); m = egri([(X(.5), ya+10, 's'), (X(.8), (ya+yb)/2, 's'), (X(.5), yb-10, 's'), (X(.2), (ya+yb)/2, 's')]); b.boya(m, rgb('c48a4e')); b.kontur(m, 3.4)
    b.restore(); b.kontur(p, 7, en=90); hx, hy = X(.86), (y0+y1)/2; b.altin(daire(hx, hy, 15*(1-.6*ac), 15)); b.tel(daire(hx, hy+26, 20*(1-.6*ac), 26), HARDAL, 7); b.tel(daire(hx, hy, 15*(1-.6*ac), 15), MUREKKEP, 3)
def kapiac(t, S):
    a, e = s0('E02'), s1('E02'); b = Tuval(S); ac = yay_(ln(t, a-.15, a+1.15), .5); z = lerp(1., 1.75, sm(t, a+1., e+1.)); b.save(); kamera(b, lerp(960, 990, sm(t, a+1, e)), lerp(540, 480, sm(t, a+1., e+1.)), z); sakla(b, 'kapid', _kapid, 1.5); ic = kemer(620, 1300, 92, 984, .46); b.save(); b.kirp(ic); sakla(b, 'iceri', _iceri, 1.5); yu = sm(t, a-.2, a+1.3); s = lerp(.60, .68, yu); m = sm(t, a+.9, a+2.0)
    kisi(b, 960, 262+nef(t)*.8, s, -1, 'mus', dict(bak=(lerp(.5, .35, m), lerp(0, .75, m)), gul=lerp(.1, .75, sm(t, kel('E02', 'Şimdi')-.2, e)), kas=.35*m, goz=goz_kirp(t, 4)), sag=dict(b=(lerp(60, 150, m), lerp(560, 372, m)), a=lerp(.5, -.15, m), p='ver'), sol=dict(b=(lerp(160, 230, m), lerp(560, 392, m)), a=-.1, p='ver', on=1), alt='ayak', golge=(14, 10, .4, 16))
    if m > 0: kx, ky = 960-205*s-10, 262+345*s; b.kat(m); b.save(); b.tasi(kx, ky); b.olc(.50); kagit(b, 0, 0, 380*m+8, 268, -.10+.04*math.sin(t*2), rgb('f4e6c8'), 4, 1. if m > .6 else 0., 210, 10, altin_=False); b.restore(); b.restore()
    kanat(b, 620, 960, 60, 990, ac, 1); kanat(b, 960, 1300, 60, 990, ac, -1); b.restore(); b.kontur(ic, 7, en=90); w = 1-sm(t, a+.9, a+1.9)
    if w > 0: P = [(-420, 420), (-60, 300), (240, 520), (560, 430), (lerp(760, 830, ac), 500)]; p, u = kivil(P, 1., t, 20, 130, 9.); b.hat(p, MUREKKEP, .94*w)
    b.restore(); return b, dict(isik=960, doy=.97)
# ---- E03: anne mektubu ışığa tutar; her gün aynı söz
def _annep(b):
    d = dik(-100, -100, W+100, H+100); b.boya(d, rgb('c9b2a6')); b.desen(d, lale(rgb('a8687a'), rgb('8a9a6a'), rgb('c9b2a6')), 10, 20, 1.7, a=.7); b.yika(d, SEPYA, .28); q = kemer(1220, 1830, 20, 800, .5); b.boya(q, ZUMRUT); b.desen(q, nokta(None, 30), 0, 0, 1.3); b.kontur(q, 7, en=80); i = kemer(1282, 1768, 92, 790, .5); b.boya(i, rgb('fff3cf'), ton=(0, 90, 0, 790, rgb('f6dca0'))); b.save(); b.kirp(i); dag(b, 6, 640, 40, rgb('d9cf9a'), rgb('f3e6bd'), cizgi=.3); servi(b, 1690, 800, 330, rgb('9fb08a')); b.restore(); b.kontur(i, 6, en=80); k = dik(-100, 800, W+100, 840); b.boya(k, SAFRAN); b.kontur(k, 5, en=80); h = dik(-100, 840, W+100, H+100); b.boya(h, LACIVERT); b.desen(h, saz(rgb('c99a4a'), LAL), 0, 830, 1.5)
def annee(t, S):
    a, e = s0('E03'), s1('E03'); b = Tuval(S); b.save(); kamera(b, 1000, 520, 1.02+.08*sm(t, a-1, e)); sakla(b, 'annep', _annep, 1.1); isik_(b, 1525, 420, 900, rgb('fff0c0'), .45); kx, ky = 1270+6*math.sin(t*.9), 430+5*math.sin(t*1.3); tr = .5+.5*math.sin((t-a)*1.9); ic_ = lambda q: None
    kisi(b, 420, 560+nef(t, 2), 1.06, 1, 'mus', dict(bak=(.85, -.2), gul=.3, goz=goz_kirp(t, 8)), golge=(-46, 26, .4, 24), sag=dict(b=(60, 500), a=.2)); sx = 1.30; X0, Y0 = 830, 430; gs = .92
    f = lambda X, Y: ((X-X0)/sx/gs, ((Y-Y0)/sx-128)/gs+150)
    kisi(b, X0, Y0+nef(t)*1.2, sx, 1, 'annei', dict(bak=(.95, -.25+.5*tr), cat=.55, huz=.55, goz=.95*goz_kirp(t, 3)), egil=.1, sol=dict(b=f(kx-40, ky-104), a=-.15, p='kalem'), golge=(-40, 26, .42, 24)); kagit(b, kx+40, ky, 300, 380, .06+.03*math.sin(t*1.1), rgb('fff2cc'), 6, 1., 230, 8, altin_=False, golge=False); isik_(b, kx+40, ky, 260, rgb('fff3cf'), .35)
    b.save(); b.tasi(X0, Y0+nef(t)*1.2); b.olc(sx); b.tasi(0, 128); b.olc(gs); b.tasi(0, -150); w = f(kx-70, ky+120); yen(b, (-134, 244), (40, 440), w, 128, 66, MOR, GIY['annei'][1] and GIY['annei'][1](), .95, tohum=7, kol_agzi=KULRENGI); el(b, *w, -.35, .96, 'kalem', 1, KISI['annei']['ten']); b.restore(); b.restore(); return b, dict(isik=1500, doy=.9)
def _tepsi(b): b.boya(tum(), NAR); d = dik(-100, -100, W+100, H+100); b.desen(d, saz(rgb('d9a25a'), LACIVERT), 60, 0, 2.2); b.yika(d, SEPYA, .35); e = daire(960, 640, 860, 420); b.yika(daire(980, 690, 880, 430), SEPYA, .6, 24); b.boya(e, rgb('c9793f'), ton=(100, 220, 1800, 1060, rgb('e2a667'))); [b.hat(firca([(960+835*math.cos(i*.1047-.05), 640+408*math.sin(i*.1047-.05)), (960+760*math.cos(i*.1047), 640+368*math.sin(i*.1047)), (960+835*math.cos(i*.1047+.05), 640+408*math.sin(i*.1047+.05))], 5), SEPYA, .7) for i in range(60)]; b.kontur(e, 7, en=100)
def zehir(t, S):
    """Çocuğun eli kâseye uzanır; annesininki önce davranır, üstünü örter. El büyür, hareket aynı kalır."""
    a = kel('E03', 'Oğluna'); z = kel('E03', 'Zehirden'); e = s1('E03'); b = Tuval(S); b.save(); kamera(b, 960, 600, 1.05+.08*sm(t, a, e+.6)); sakla(b, 'tepsi', _tepsi, 1.15); b.save(); b.tasi(900, 640); b.olc(1.9); kase(b, 0, 0, 1.); b.restore(); buhar(b, 900, 560, t, .7, 220); n = 2; T = np.linspace(a-.3, z+.1, n+1)
    for i in range(n):
        u = (t-T[i])/(T[1]-T[0])
        if 0 <= u < 1 or (i == n-1 and u >= 1):
            uu = min(u, 1) if i < n-1 else u; g = sm(uu, -.05, .30)*(1-(sm(uu, .78, 1.) if i < n-1 else 0)); s = [1.05, 1.75][i]; x = lerp(1900, 1190+40*i, g); ge = 1-.10*sm(uu, .5, .7); b.save(); b.tasi(x+(1-ge)*700, 560+30*i); b.olc(-s, s); yen(b, (-700, 170), (-400, 90), (-96, 2), 170, 84, AK, None, .95, tohum=6, kol_agzi=AK); el(b, -104, 0, .06, .94, 'uzat', 1, KISI['musc' if i == 0 else 'mus']['ten']); b.restore()
            v = sm(uu, .22, .50)*(1-(sm(uu, .84, 1.) if i < n-1 else 0)); b.save(); b.tasi(lerp(-200, 800, v), lerp(1000, 520, v)); b.olc(1.85); yen(b, (-560, 420), (-300, 190), (-96, 4), 176, 84, MOR, karanfil(HARDAL, CAGLA), .95, tohum=5, kol_agzi=GUL); el(b, -104, 0, -.08, 1., 'uzat', 1, KISI['anne' if i < 1 else 'annei']['ten']); b.restore()
    b.restore(); return b, dict(isik=1000, doy=.95)
# ---- E04: ellerini öper. Annenin öbür eli beklemez
def anneop(t, S):
    a, e = s0('E04'), s1('E04'); m = kel('E04', 'Babam')-1.0; b = Tuval(S); op = sm(t, m-.5, m+.2)*(1-sm(t, kel('E04', 'Babam')-.35, kel('E04', 'Babam')+.25)); op2 = sm(t, e+.1, e+.8); op = max(op, op2); ko = sm(t, e+.5, e+1.15); kon = abs(math.sin(t*7.))*(kel('E04', 'Babam')+.1 < t < kel('E04', 'yaparım')+.5); b.save(); kamera(b, 900, 560, lerp(1.04, 1.28, sm(t, a, e+1.5))); sakla(b, 'annep', _annep, 1.1); isik_(b, 1525, 420, 800, rgb('fff0c0'), .3)
    M = (600, lerp(452, 500, op)+nef(t)); gs = .92; X1, Y1_, s1_ = 1130, 440, 1.24; f = lambda X, Y: (-(X-X1)/s1_/gs, ((Y-Y1_)/s1_-128)/gs+150); hx, hy = lerp(800, 786, op), lerp(800, 664, op)
    yk_ = sm(t, a-.5, a+.4)*(1-sm(t, kel('E04', 'Babam')-.2, kel('E04', 'Babam')+.7)); kd = abs(math.sin(t*8.5))*(kel('E04', 'da')-.3 < t < kel('E04', 'dedi')+.35)                       # dostları: arkasında, eğilmiş
    for j, (k_d, x, y, s_) in enumerate((('dost2', 40, 470, 1.0), ('dost1', 268, 416, 1.08))): kisi(b, x+34*yk_, y+nef(t, 3+j), s_, 1, k_d, dict(bak=(.95, lerp(.5, .15, yk_)), huz=.8, cat=.2*yk_, gul=-.45, agiz=.3*kd*(j == 1), goz=goz_kirp(t, 5+j)), egil=.2+.7*yk_, sag=dict(b=(lerp(70, 245, yk_*j), lerp(500, 372, yk_*j)), a=-.2*yk_*j, p='ver' if yk_*j > .3 else 'dur'), alt='bagdas', golge=(-30, 26, .38, 24))
    kisi(b, *M, 1.22, 1, 'mus', dict(bak=(lerp(.75, .5, op), lerp(-.1, .9, op)), goz=lerp(1., .1, op)*goz_kirp(t, 4), gul=.35, huz=.25*op, agiz=.25*kon), egil=lerp(.1, 1.75, op), alt='bagdas', golge=(-30, 26, .42, 24))
    kisi(b, X1, Y1_+nef(t, 1), s1_, -1, 'annei', dict(bak=(.6, lerp(.3, .8, op)), cat=.3*(1-op), huz=.6, goz=.9*goz_kirp(t, 3), gul=-.15), egil=.3+.5*ko, sol=dict(b=f(hx, hy), a=-.02, p='uzat'), alt='bagdas', golge=(36, 26, .42, 24))
    fm = lambda X, Y: ((X-M[0])/1.22, (Y-M[1])/1.22-128+150); b.save(); b.tasi(*M); b.olc(1.22); b.tasi(0, 128-150); w = fm(hx-60, hy+64); yen(b, (-134, 244), (-96, 430), w, 128, 66, AK, cintemani(AK, rgb('efe8da')), .95, tohum=7, kol_agzi=rgb('fbf7ee')); el(b, *w, lerp(-.15, -.55, op), 1.02, 'ver', 1, KISI['mus']['ten']); b.restore()
    x1, y1 = lerp(1010, 812, ko), lerp(860, 618, ko); b.save(); b.tasi(X1, Y1_); b.olc(-s1_, s1_); b.tasi(0, 128); b.olc(gs); b.tasi(0, -150); w = f(x1, y1); yen(b, (-134, 244), (lerp(-170, 20, ko), lerp(430, 330, ko)), w, 128, 66, MOR, None, .95, tohum=7, kol_agzi=KULRENGI); el(b, *w, lerp(.2, .22, ko), .96, 'dur' if ko > .5 else 'uzat', 1, KISI['annei']['ten']); b.restore(); b.restore(); return b, dict(isik=700, doy=.95)
# ---- E05: binek taşı
def _avluk(b): b.boya(tum(), GOK1, ton=(0, 0, 0, 620, GOK2)); dag(b, 51, 430, 90, rgb('a9b9cc'), rgb('ead9b8'), 1200, 1.4); w = dik(-100, 380, W+100, 812); b.boya(w, rgb('dfd0ac')); b.desen(w, altigen(GOK, rgb('efe8d2'), LAL), 0, 380, .9, a=.45); b.yika(w, SEPYA, .2); b.kontur(w, 6, en=100); u = dik(-100, 360, W+100, 396); b.boya(u, rgb('b4553c')); b.kontur(u, 5, en=80); q = kemer(180, 480, 430, 812, .5); b.boya(q, LACIVERT); b.desen(q, bulut(), 0, 0, .9); b.kontur(q, 6, en=70); i = kemer(216, 444, 476, 812, .5); b.boya(i, rgb('5a3a34')); b.kontur(i, 5, en=70); [servi(b, x, 372, h) for x, h in ((1500, 260), (1640, 190), (760, 210))]; z = dik(-100, 806, W+100, H+100); b.boya(z, rgb('d9c69a'), ton=(0, 806, 0, 1080, rgb('c3ab78'))); b.kontur(dik(-100, 804, W+100, H+200), 5, en=90); r = rg(4); [b.tel(daire(float(x), float(y), 46, 13), SEPYA, 2.6, .35) for x, y in zip(r.uniform(0, 1900, 46), r.uniform(840, 1070, 46))]
def tas_(b, x, y, s=1.):
    """Binek taşı: iki basamak."""
    b.save(); b.tasi(x, y); b.olc(s); b.yika(daire(20, 8, 190, 26), SEPYA, .5, 12)
    for x0, x1, h in ((-150, 150, 64), (-20, 150, 138)): p = egri([(x0, 0, 's'), (x0+6, -h, 's'), (x1, -h-3, 's'), (x1+4, 0, 's')]); b.boya(p, rgb('b9b2a4')); b.yika(egri([(x0, 0), (x0+5, -h), (x0+50, -h), (x0+40, 0)]), SEPYA, .4, 9); q = egri([(x0+4, -h, 's'), (x0+24, -h-24, 's'), (x1-8, -h-26, 's'), (x1, -h-3, 's')]); b.boya(q, rgb('d9d3c4')); b.kontur(p, 5.5, en=70); b.kontur(q, 5, en=70)
    b.restore()
KISI['dost1'] = dict(KISI['ibr'], renk=CAGLA, burun=7, en=0, yas=.4); GIY['dost1'] = (rgb('5f7a6a'), lambda: lale(HARDAL, KUM, rgb('5f7a6a')), KUM, None, NAR); KISI['dost2'] = dict(KISI['rus'], renk=rgb('7a5a8a'), sakal='kisa', biyik=1.); GIY['dost2'] = (rgb('8a5f48'), None, KUM, None, LACIVERT)
KISI['torun'] = dict(KISI['musc'], sarikr=rgb('cdbf9f'), renk=CAGLA, burun=-9, kk=.5); GIY['torun'] = (rgb('8fa884'), lambda: nokta(rgb('e6dcb8')), KUM, None, HARDAL)
def taslar(t, S, son=None):
    """Mustafa binek taşının üstünde bekler. At yaklaşır, ayak direr, başını savurup geri gider. İki kez."""
    a, e = s0('E05'), s1('E05'); y1 = kel('E05', 'yanaşmadı'); k2 = kel('E05', 'Başka'); y2 = kel('E05', 'O da'); b = Tuval(S); b.save(); kamera(b, 980, 560, 1.0+.05*sm(t, a-1, e+1)); sakla(b, 'avluk', _avluk, 1.05); kisi(b, 300, 530+nef(t)*.4, .23, 1, 'annei', dict(bak=(.9, .1)), alt='ayak'); kisi(b, 372, 626+nef(t, 1)*.3, .17, 1, 'torun', dict(bak=(.9, -.1)), alt='ayak'); tas_(b, 640, 1006, 1.25)
    sec = lambda u, v: sm(t, u, u+.5)*(1-sm(t, v, v+.5)); uz = max(sec(y1-1.0, y1+.5), sec(y2-1.0, y2+.35)); dus = sm(t, y2+.5, y2+1.3); kisi(b, 712, 278+nef(t)*.9, .50, 1, 'mus', dict(bak=(.85, lerp(.35, .6, dus)), cat=.3*sm(t, y1, y1+.5), gul=.05, goz=goz_kirp(t, 4)), sag=dict(b=(lerp(70, 250, uz), lerp(540, 400, uz)), a=.1, p='uzat'), alt='ayak', golge=(14, 8, .35, 12))
    for i, (col, yel, t0, tt, t1, or_, su) in enumerate(((YAGIZ, MUREKKEP, a-1.3, y1-.35, k2-.75, rgb('b9ab92'), 0), (DORU, rgb('3a2618'), k2-.2, y2-.15, 1e9, GOK, 1))):
        if t < t0-.1 or t > t1+2.6: continue
        g = ln(t, t0, tt); g = 1-(1-g)**1.6; x = lerp(2520, 1440, g); r = max(0., t-tt); ge = 250*(1-math.exp(-r*1.5)); gi = max(0., t-t1); x += ge+900*gi*gi*.5+260*gi; ku = math.exp(-r*.9)*(r > 0); ba = -.62*(1-math.exp(-r*7))*math.exp(-max(0, r-1.3)*1.0)+.17*math.sin(r*9)*ku if r > 0 else 0.; yr = 1. if g < 1 else .9*math.exp(-r*1.3)+min(1., gi); hy = 1012-16*abs(math.sin(r*5))*ku
        sx = max(x-520-170*(1-math.exp(-r*2))*(gi <= 0), 905); kol = min(1, r*4)
        b.save(); b.tasi(x, hy); b.don(-.05*ku*(r > 0)*min(1, r*6)); b.tasi(-x, -hy); at(b, x, hy, 1.36, -1, t*6.4 if g < 1 else tt*6.4-r*5*math.exp(-r*.5)-gi*6, col, yel, yr, bas=ba, t=t, ortu=or_, kulak=min(1, r*4)*.9*math.exp(-max(0, r-2)*.6), agiz=.8*ku, soluk=ku, goz=1., kuyruk=.9*ku); b.restore()
        kisi(b, sx, 590+nef(t, i), .385, 1 if r > 0 or gi > 0 else -1, ['kapici', 'seyis'][i], dict(bak=(.6 if r > 0 else -.5, -.1), cat=.6*min(1, r*3), agiz=.2*ku), egil=-.6*kol*(gi <= 0), sag=dict(b=(lerp(60, 262, kol), lerp(430, 320, kol)), a=-.25, p='tut'), sol=dict(b=(lerp(60, 236, kol), lerp(450, 352, kol)), a=-.25, p='tut'), alt='ayak', faz=t*6, yur=.6*(g < 1 or gi > 0))
        if r > 0 and gi <= 0: bx, by = x-1.36*(296-150*ba), hy-1.36*(316-90*ba); hx, hh = sx+.385*330, 590+.385*310; b.hat(firca([(hx, hh), ((hx+bx)/2, (hh+by)/2+34*math.exp(-r*5)), (bx, by)], 6.5, uc=(.9, .9), n=30), NAR)
    b.restore(); return b, dict(isik=900, doy=.9)
# ---- E06: Halep'te yazan el; olay sayfadaki küçük resme çekilir
def _masah(b): b.boya(tum(), rgb('5d4a3a')); d = dik(-100, -100, W+100, H+100); b.desen(d, altigen(rgb('6a5644'), rgb('7a654e'), rgb('8a4a3a')), 0, 0, 2.2, a=.7); b.yika(d, SEPYA, .3)
def halep(t, S):
    a, e = s0('E06'), s1('E06'); u = sm(t, a-.7, a+.5); z = lerp(1, .40, u); b = Tuval(S); sakla(b, 'masah', _masah)
    if u > .02: b.kat(min(1, u*1.6)); kagit(b, lerp(960, 920, u), 560, 1260, 1340, .014, rgb('efe2c6'), altin_=False); b.restore()
    k = ('tas_kucuk', S)
    if k not in SAK: q, _ = taslar(a-.7, S); SAK[k] = [i.withDefaultMipmaps() for i in q.resim()[:1]]+[q.yu[1].makeImageSnapshot().withDefaultMipmaps()]
    x0, y0 = lerp(0, 920-.40*W/2, u), lerp(0, 90, u); b.save(); b.tasi(x0, y0); b.olc(z); b.kirp(dik(0, 0, W, H)); b.koy(SAK[k], 0, 0, S); b.restore(); b.kontur(dik(x0, y0, x0+W*z, y0+H*z), 5*u+.1, SEPYA, en=80); w = ln(t, a+.2, e+.5); uc = (430, 640)
    for i in range(4): v = max(0, min(1, w*4-i)); uc = latin(b, 430, 1420-70*(i == 3), 640+84*i, 30, 51+i, v) if v > 0 else uc
    if u > .5: g = sm(u, .5, 1); b.save(); b.tasi(0, 700*(1-g)); el_yazan(b, uc[0]+4, uc[1]+2+4*math.sin(t*17), 1.5, rgb('6a3a34'), None, rgb('e9e0cf'), KISI['cih']['ten']); b.restore()
    return b, dict(isik=900, doy=.8)
# ---- E07: alın alına; yerden biner; kadraj anneyle kalır
def _gokalin(b): b.boya(tum(), GOK1, ton=(0, 0, 0, 900, GOK2)); dag(b, 51, 620, 120, rgb('a9b9cc'), rgb('ead9b8'), 1400, 1.); dag(b, 52, 800, 80, rgb('e0c39a'), rgb('f0e3bd'), 1400, 1., 30)
def alin_(b, t, a, e, kol=True, gi=1.):
    """Alın alına: adam solda, at sağda. gi: yaklaşma 0-1."""
    n = 5*math.sin(t*1.5); hx, hy = lerp(1500, 1128, gi), lerp(330, 262, gi)+n*.5; b.save(); b.tasi(hx, hy); b.olc(-3.05, 3.05); q = egri([(-16, -12), (-60, 20), (-150, 150), (-330, 420), (-60, 420), (-20, 250), (20, 110), (-6, 60)]); b.boya(q, YAGIZ); b.save(); b.kirp(q); b.yika(egri([(-60, 100), (20, 90), (-20, 250), (-60, 420), (-160, 420)]), MUREKKEP, .5, 12); b.restore(); b.kontur(q, 2.2, en=60); rr = rg(6); b.restore()
    b.save(); b.tasi(hx, hy); b.olc(-1, 1); [b.hat(firca([(-20-30*i, -10+46*i), (30-34*i+10*math.sin(t*1.2+i), 60+58*i), (10-40*i+18*math.sin(t*1.2+i), 150+66*i)], 34, uc=(.8, .05)), MUREKKEP) for i in range(12)]; b.restore()
    at_bas(b, hx, hy, 3.05, 0, YAGIZ, MUREKKEP, goz=.16 if gi > .8 else 1., kulak=.15+.1*math.sin(t*1.7), dizgin=NAR, soluk=.4+.4*math.sin(t*1.5)) if 0 else (b.save(), b.tasi(hx, hy), b.olc(-1, 1), at_bas(b, 0, 0, 3.05, lerp(.1, .60, gi), YAGIZ, MUREKKEP, goz=lerp(1., .30, sm(gi, .6, 1.))*goz_kirp(t, 7), kulak=.15+.1*math.sin(t*1.7), dizgin=NAR, soluk=.4+.4*math.sin(t*1.5)), b.restore())
    kisi(b, lerp(560, 700, gi), 470+n, 1.62, 1, 'mus', dict(bak=(.8, lerp(0, .5, gi)), goz=lerp(1, .08, sm(gi, .5, .95)), gul=.25, huz=.35*gi), egil=lerp(.1, 1.35, gi), golge=(-40, 26, .35, 30)); 
    if kol: b.save(); b.tasi(lerp(900, 1080, gi), lerp(900, 742, gi)+n*.6); b.olc(1.62); yen(b, (-420, 190), (-250, 190), (-96, 10), 150, 84, AK, None, .95, tohum=7, kol_agzi=rgb('fbf7ee')); el(b, -104, 8, -.45, 1.05, 'uzat', 1, KISI['mus']['ten']); b.restore()
def alin(t, S):
    a, e = s0('E07'), s1('E07'); b = Tuval(S); b.save(); kamera(b, 980, 500, lerp(1., 1.1, sm(t, a-1, e))); sakla(b, 'gokalin', _gokalin, 1.1); alin_(b, t, a, e, gi=sm(t, a-.5, a+1.1)); b.restore(); return b, dict(isik=1000, doy=.92)
def uzengi(t, S):
    """Eteğin ucundan çıkan ayak üzengiye basar; at yürür."""
    a = kel('E07', 'Ata'); b = Tuval(S); k = a+.35; v = sm(t, a-.55, k); yr = sm(t, k+.5, k+1.3); b.save(); kamera(b, 960, 560, 1.0+.05*sm(t, a-1, a+2)); sakla(b, 'gokalin', _gokalin, 1.1); dy = 18*math.exp(-3*max(0, t-k))*math.sin(9*max(0, t-k))+7*math.sin(t*6)*yr; b.tasi(70*yr*max(0, t-k-.5), 0); at(b, 900, 2080+dy, 5.6, 1, 1.2+t*5*yr, YAGIZ, MUREKKEP, yr, t=t, ortu=rgb('b9ab92'), ortud=nokta(NAR), golge=False)
    sl = .07*math.sin(t*3)*(1-v)+.02*math.sin(t*6)*yr; b.save(); b.tasi(880, 470+dy); b.don(sl); b.hat(firca([(0, -260), (0, 60)], 20, uc=(1, 1), us=.1), NAR); x, y = lerp(-430, 0, v), lerp(820, 262, v)                 # üzengi kayışı; ayak
    b.save(); b.tasi(x, y); b.don(lerp(.30, -.04, v)); b.olc(2.3); p = egri([(-44, -14), (-40, -90), (40, -90), (42, -44), (92, -14), (110, 8), (96, 18), (-40, 18)]); b.boya(p, HARDAL); b.yika(egri([(-60, 20), (-50, -100), (-14, -100), (-10, 20)]), SEPYA, .45, 7); b.kontur(p, 3.6, en=60); kivrim(b, [(-30, 8), (40, 6), (100, 8)], 3.)
    sv = 9*math.sin(t*5)*(.4+.6*yr); g = egri([(-120, -560), (-150, -260), (-136+sv, -62), (-40+sv, -44), (50+sv, -56), (118+sv, -78), (110, -260), (96, -560)]); kumas(b, g, AK, cintemani(AK, rgb('efe8da')), 1.1); [kivrim(b, [(-80+62*i, -540), (-84+64*i+sv*.6, -260), (-78+58*i+sv, -66)], 3.6, rgb('b9ab92')) for i in range(4)]; b.restore()
    q = egri([(-112, 306, 's'), (-96, 150), (0, 58, 's'), (96, 150), (112, 306, 's')], False); b.tel(q, MUREKKEP, 27); b.tel(q, HARDAL, 18); b.altin(q, 1., 11); d = dik(-136, 300, 136, 334, 12); b.altin(d); b.kontur(d, 5); b.restore(); b.restore(); return b, dict(isik=900, doy=.92)
def _uzak(b): tepeler(b, 2400, -200, 1300); dag(b, 53, 640, 110, rgb('d9c08f'), rgb('f0e3bd'), 1400, 1.6, 40, x0=-400, x1=2600); dag(b, 54, 800, 90, rgb('b9c48c'), rgb('e6e2b4'), 1400, 1.4, 90, x0=-400, x1=2600); q = serit(ornek([(900, 1200), (1120, 1000), (1420, 900), (1300, 830), (1500, 770), (1640, 690), (1600, 640), (1680, 590)], 90), np.interp(np.linspace(0, 1, 90), [0, .4, .7, 1], [210, 90, 34, 5])); b.boya(q, rgb('f3e6c4')); b.kontur(q, 4, en=90)
YG = ornek([(900, 1180), (1120, 1000), (1420, 900), (1300, 830), (1500, 770), (1640, 690), (1600, 640), (1680, 590)], 300)
def gidis(t, S):
    a = s0('E08')-.9; e = s0('F01')-.7; b = Tuval(S); u = ln(t, a-.6, e+.6); z = lerp(1., 1.10, sm(u)); b.save(); kamera(b, lerp(960, 900, sm(u)), 540, z); sakla(b, 'uzak', _uzak, 1.1); v = 1-(1-u)**1.5; p = YG[min(299, int(40+259*v))]; s = float(np.interp(v, [0, .35, .7, .9, 1], [.52, .26, .09, .03, .012]))
    if s > .05: atli(b, float(p[0]), float(p[1]), s, 1 if YG[min(299, int(44+259*v))][0] >= p[0] else -1, t*7, 'mus', YAGIZ, MUREKKEP, t=t, yuz=dict(bak=(.5, 0)))
    r = lerp(0, 9, sm(s, .13, .03)) if s < .13 else 0
    if r > 0: isik_(b, float(p[0]), float(p[1])-170*s, 120, AK, .55*sm(s, .13, .03)); b.boya(daire(float(p[0]), float(p[1])-170*s, r*.8, r), AK); b.tel(daire(float(p[0]), float(p[1])-170*s, r*.8, r), SEPYA, 1.6, .6)
    kisi(b, 820, 742+nef(t, 2)*1.2, 1.30, 1, 'torun', dict(bak=(.9, -.15), gul=-.05, goz=goz_kirp(t, 6)), sag=dict(b=(70, 520), a=.2), golge=(-30, 24, .36, 24))
    kisi(b, 430, 470+nef(t)*1.6, 1.85, 1, 'annei', dict(bak=(.95, lerp(.5, .1, u)), huz=.75, gul=-.2, goz=.95*goz_kirp(t, 3)), egil=.1, sag=dict(b=(lerp(70, 120, sm(u, .5, .8)), lerp(520, 300, sm(u, .5, .8))), a=-1.1*sm(u, .5, .8), p='dur'), golge=(-40, 30, .4, 30)); b.restore(); return b, dict(isik=1300, doy=lerp(.9, .5, sm(u)))
k_ = kel
PLAN = [('cagri', s0('E01')-2.7, cagri, None), ('kapiac', s0('E02')-.5, kapiac, None), ('annee', s0('E03')-.8, annee, None), ('zehir', k_('E03', 'Oğluna')-.3, zehir, None), ('anneop', s0('E04')-.8, anneop, None), ('taslar', s0('E05')-.9, taslar, dict(sure=1.1, x=1500, y=800)), ('halep', s0('E06')-.7, halep, None), ('alin', s0('E07')-.7, alin, None), ('uzengi', k_('E07', 'Ata')-.35, uzengi, None), ('gidis', s0('E08')-.9, gidis, None)]
