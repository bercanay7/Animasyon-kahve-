"""L: Gecenin kendisi. İki kâğıt, iki ışık, iki gölge; aynı gecede oğul ile baba."""
from ortak import *
from esya import *
from golge import *
from s_a import yatay, tutulan, KISI, GIY
from s_b import minyat, _bahcem, _kirmizi, DB_
from s_d import kurk, _has
from s_e import tutanel, elresmi
from s_f import _cadiri, sal_
from kisi import sirt, sirt_bas
ESKI = rgb('e9e1d0'); KOLR = lambda: cintemani(NAR)
def fl(t): return 1+.04*math.sin(t*9)+.03*math.sin(t*23)
def sirtbaba(b, x, y, s, t, egil=0., dus=0.):
    """Arkadan yaşlı padişah: kürk, kırmızı kaftan, sorguçlu kavuk."""
    b.save(); b.tasi(x, y+10*dus); b.olc(s); sirt(b, 0, 0, 1., NAR, ESKI, LAL, alt='yok', D=KOLR(), ten=KISI['babay']['ten'], egil=egil, bas_yok=True); L = _L(b); p = egri([(-84, 48), (-112, 96), (-206, 196), (-252, 330), (-256, 560, 's'), (256, 560, 's'), (252, 330), (206, 196), (112, 96), (84, 48), (0, 70)]); b.boya(p, rgb('7a5a40')); b.save(); b.kirp(p); r = rg(33)
    for i in range(230): u, v = float(r.uniform(-258, 258)), float(r.uniform(50, 560)); b.hat(firca([(u, v), (u+.05*u+float(r.uniform(-8, 8)), v+26)], 4.5, uc=(.8, .05)), rgb('3c2a1e') if i % 3 else rgb('b08a64'), .6)
    b.yika(egri([(-84, 40), (84, 40), (110, 110), (0, 140), (-110, 110)]), MUREKKEP, .35, 12); b.restore(); b.kontur(p, 5*L, en=110); b.save(); b.tasi(0, 8*dus); tu = firca([(34, -236), (64, -330), (40, -420)], 30, bas=(.25, 1., .06)); b.save(); b.don(egil*.1); b.hat(tu, MUREKKEP); b.restore(); sirt_bas(b, egil, ESKI, LAL, KISI['babay']['ten'], sac=rgb('6f675e')); b.restore(); [b.hat(firca([(u, -58), (u*.99, 0), (u*.95, 74)], 4, uc=(.5, .3)), rgb('474039') if i % 3 else rgb('948b80'), .7) for i, u in enumerate(range(-64, 68, 8))]; yk2 = egri([(-96, 46), (0, 72), (96, 46), (150, 130), (0, 190), (-150, 130)]); b.save(); b.kirp(p); b.boya(yk2, rgb('7a5a40'), blur=5); [b.hat(firca([(float(u), float(v)), (float(u)*1.05, float(v)+26)], 4.5, uc=(.8, .05)), rgb('3c2a1e') if i % 3 else rgb('b08a64'), .6) for i, (u, v) in enumerate(zip(r.uniform(-110, 110, 90), r.uniform(52, 130, 90)))]; b.restore(); b.hat(firca([(-84, 48), (0, 70), (84, 48)], 5*L, uc=(.8, .8)), MUREKKEP); b.restore()
# ---- F14: iki kâğıt, arada bir mum. Hangi söz okunursa alev ona eğilir
def _masa(b):
    """Alçak ceviz masa, arkasında çadır bezi."""
    _cadiri(b); b.yika(dik(-100, 380, W+100, 520), MUREKKEP, .45, 30); q = egri([(-120, 470, 's'), (2040, 470, 's'), (2040, 1200, 's'), (-120, 1200, 's')]); b.boya(q, rgb('8a5c3c'), ton=(0, 470, 0, 1080, rgb('6b4630'))); b.save(); b.kirp(q); r = rg(701); [kivrim(b, [(-100, 500+34*i+4*i*i*.22), (620, 508+34*i+4*i*i*.22), (1300, 498+34*i+4*i*i*.22), (W+100, 506+34*i+4*i*i*.22)], 3.6, SEPYA, .42, uc=(.6, .6)) for i in range(16)]; [b.hat(firca([(float(x), float(y)), (float(x)+float(w_), float(y)+4)], 3, uc=(.1, .1)), SEPYA, .35) for x, y, w_ in zip(r.uniform(-60, 1900, 50), r.uniform(490, 1090, 50), r.uniform(60, 240, 50))]; b.restore(); b.kontur(dik(-130, 468, 2050, 1300), 6, en=110); b.boya(dik(-130, 470, 2050, 480), rgb('c48a5a'), .7)
def ikikagit(t, S):
    a, e = s0('F14'), s1('F14'); k, b1, b2, g1, g2 = (kel('F14', q) for q in ('Elinde', 'Biri', 'Öbürü', 'Gitme', 'Gel')); b = Tuval(S); f = fl(t); gc = sm(t, a-.9, a+1.1); X, Y = 960, 250
    eg = -34*sm(t, b1-.1, g1)*(1-sm(t, b2-.4, b2+.2))+34*sm(t, b2-.1, g2)*(1-sm(t, e+.5, e+1.2)); cx = anah(t, [(b1-.3, 960), (g1, 880), (b2-.2, 880), (g2, 1040), (e+1.2, 1040)]); b.save(); kamera(b, cx, 560, 1.06+.03*ln(t, a, e+1)); sakla(b, 'masa7', _masa, 1.1); mumlu(b, X, Y+190, lerp(3600, 1500, gc)*f); isikver(b, X, Y+190, lerp(3000, 1500, gc)*f); mum(b, X, 620, 1.8, .95, t, eg=eg)
    u1, u2 = yay_(ln(t, k-.55, k+.35), .8), yay_(ln(t, k-.30, k+.65), .8); y1, y2 = 690+720*(1-u1)+4*math.sin(t*1.2), 680+760*(1-u2)+4*math.sin(t*1.1+1)
    isikta(b, lambda: notk(b, 500, y1, 700, 470, -.07, 1., ln(t, g1-.60, g1+.30), True, 1.))
    def sag_():
        kagit(b, 1420, y2, 700, 560, .05, altin_=True); b.save(); b.tasi(1420, y2); b.don(.05); [yaziz(b, -270, 270-(90 if i == 0 else 0), -178+72*i, 20, 88+i, 1.) for i in range(3)]; soz(b, 'gel', 0, 168, 200, ln(t, g2-.60, g2+.30)); b.restore()
    isikta(b, sag_); isikta(b, lambda: (tutanel(b, 176, y1+118, 1, 1.62), tutanel(b, 1754, y2+112, -1, 1.62))); isik_(b, X+eg*1.6, Y+80, 420*f, rgb('ffc983'), .36); b.restore(); return b, dict(isik=960, doy=.95)
# ---- F17: gitme diyen kâğıt
def katla(t, S):
    """Uyarıyı katlar, kuşağındaki keseye koyar."""
    a, k, ks, e = s0('F17')-.8, kel('F17', 'katladı'), kel('F17', 'kesesine'), s1('F17'); so = sm(t, e+.55, s0('D20')-.95); b = Tuval(S); f = fl(t); kt = sm(t, k-.45, ks-.10); in_ = sm(t, ks-.05, ks+.75); X, Y = 1500, 690; CY, CZ = lerp(590, 640, sm(t, k, ks+.5)), lerp(1.24, 1.38, sm(t, a, e+.4)); b.save(); kamera(b, 940, CY, CZ); sakla(b, 'cadiri', _cadiri, 1.25); mumlu(b, X, Y, 1700*f); isikver(b, X, Y, 1650*f); mum(b, X, Y+205, 2.0, .9, t); nx, ny = lerp(286, 96, in_)-50*kt*(1-in_), lerp(300, 452, in_)+20*kt*(1-in_); h = lerp(112, 42, kt)
    def ara(q):
        kese_(q, 84, 486, .74, sm(t, k, ks-.2)*(1-sm(t, ks+.8, ks+1.3)), 0., 1.2*math.sin(t*1.9)); q.save(); (q.kirp(dik(-400, -300, 700, 492)) if in_ > .2 else None); q.tasi(nx, ny); q.don(lerp(-.06, .10, in_)); q.olc(lerp(1., .46, in_)); p = egri([(-150, -h, 's'), (0, -h-4), (150, -h+3, 's'), (153, 0), (148, h, 's'), (0, h+5), (-148, h, 's'), (-153, 0)]); q.boya(p, rgb('f2dfb4'), ton=(-150, 0, 150, 0, rgb('fbeecb'))); q.save(); q.kirp(p)
        if kt < .98: [q.yika(firca([(-112, -h*.62+h*.42*j), (0, -h*.64+h*.42*j), (110-34*(j == 3), -h*.60+h*.42*j)], 8, uc=(.5, .5)), NOTC if j == 1 else SEPYA, (.5 if j == 1 else .28)*(1-sm(kt, .75, .98)), 3) for j in range(4)]
        q.restore(); (q.hat(firca([(-148, h-3), (0, h+2), (147, h-3)], 7, uc=(.7, .7)), rgb('c9b083')) if kt > .5 else None); q.kontur(p, 4.4, SEPYA, en=60); q.restore()
    kisi(b, 800, 372+nef(t)*1.2, 1.30, 1, 'mus', dict(bak=(.5, .85), gul=-.05, huz=.3, goz=.74*goz_kirp(t, 4)), egil=.36, alt='bagdas', golge=(-50, 28, .45, 28), sol=dict(b=(lerp(252, 206, kt), lerp(372, 430, kt)), a=-.35, p='kalem', on=1), sag=dict(b=(nx-150*(1-.55*in_), ny+lerp(54, -52, in_)), a=lerp(-.35, .9, in_), p='kalem'), ara=ara); isik_(b, X, Y, 420*f, rgb('ffc983'), .34); b.restore()
    if so > 0: kr, gt = sm(so, .0, .45), sm(so, .30, 1.); b.boya(tum(), rgb('15111f'), kr); fx, fy = lerp(960+(1502-940)*CZ, 960, gt), lerp(540+(506-CY)*CZ, 556, gt); isik_(b, fx, fy, lerp(330, 46, gt)*f, rgb('ffcf8a'), .85*kr); b.boya(egri([(fx, fy-lerp(70, 4.4, gt)), (fx+lerp(19, 4.4, gt), fy+lerp(8, 0, gt)), (fx, fy+lerp(44, 4.4, gt)), (fx-lerp(19, 4.4, gt), fy+lerp(8, 0, gt))]), rgb('fff3cf'), kr)
    return b, dict(isik=1400, doy=.95)
# ---- F15-D25: gel diyen kâğıt aleve tutulur. Omzunun üstünden kelimeye gireriz; arkasında, onun göremediği bir elin gölgesi yazıyor
def _lif(b):
    """Kâğıdın lifleri; yalnız ışık geçtiğinde görünür."""
    [b.yika(firca([(356+86*j, 100), (352+86*j+5*math.sin(j*2.3), 560), (357+86*j, 1020)], 3.4, uc=(1, 1), us=.1), rgb('8a5a30'), .32, 1.4) for j in range(15)]; [b.yika(firca([(320, 122+14.5*j), (960, 122+14.5*j+2.4*math.sin(j*1.9)), (1600, 122+14.5*j)], 1.7, uc=(1, 1), us=.1), rgb('8a5a30'), .17, .8) for j in range(62)]; [b.yika(firca([(float(u), float(v)), (float(u)+float(g), float(v)+float(g)*.5)], 2.6, uc=(.2, .2)), rgb('7a4a28'), .34, .8) for u, v, g in zip(*(rg(720).uniform(lo, hi, 46) for lo, hi in ((340, 1560), (130, 1000), (-46, 46))))]
def gelisik(t, S):
    a, g, ar, v, e = s0('F15')-1.1, kel('F15', 'Gel'), kel('F15', 'Arkasında'), s0('D25'), s1('F15'); b = Tuval(S); f = fl(t); p = sm(t, a+.9, g+.2); z = .42*(1/.42)**p*(1+.05*ln(t, g, v+2)); cx, cy = lerp(412, 960, p), lerp(655, 560, p); q_ = lambda X, Y: (960+(X-cx)*z, 540+(Y-cy)*z); so = sm(t, v-1.25, v+.35)
    gx = anah(t, [(ar-.3, 960), (ar+.55, 560), (e-.1, 1390), (v-1.2, 1180), (v+.2, 960), (v+9, 960)]); gy = 560+10*math.sin(t*1.1); r = lerp(lerp(430, 360, sm(t, ar-.3, ar+.4)), 640, so)*f; yk = 1-sm(p, .45, .95)
    b.boya(tum(), rgb('15111f'))
    if yk > 0:                                                                             # çadır, mum: kâğıda girdikçe kararır
        X0, Y0 = q_(960, 560); b.save(); kamera(b, lerp(960, 1010, p), 540, lerp(1.06, 1.5, p)); sakla(b, 'cadiri', _cadiri, 1.2); mumlu(b, 1160, 500, 1900*f); isikver(b, 1160, 500, 1500*f); b.restore(); mum(b, X0, Y0+372*z/.42, 2.0*z/.42, .9, t); isik_(b, X0, Y0, 620*f, rgb('ffc983'), .5); b.boya(tum(), rgb('15111f'), 1-yk)
    b.save(); b.tasi(960, 540); b.olc(z); b.tasi(-cx, -cy); b.save(); b.tasi(960, 560); b.don(.006*math.sin(t*.9)); b.tasi(-960, -560); kg = egri([(330, 120, 's'), (960, 112), (1592, 124, 's'), (1600, 560), (1590, 1010, 's'), (960, 1002), (334, 1012, 's'), (322, 560)]); b.boya(kg, rgb('7a5640')); b.save(); b.kirp(kg); isik_(b, gx, gy, r*1.9, rgb('ffb45a'), .60); isik_(b, gx, gy, r, rgb('ffe7ae'), .95)
    if p > .4: b.save(); b.kirp(daire(gx, gy, r*1.02)); _lif(b); b.restore()
    al = .55*sm(p, .5, 1.)*(1-so); (b.yika(dik(gx-16, gy+120, gx+16, 1030), rgb('5a3018'), .30*al, 12), b.boya(egri([(gx-26, gy+120), (gx-16, gy+56), (gx+5*math.sin(t*3.1), gy-70-16*math.sin(t*11), 's'), (gx+18, gy+58), (gx+26, gy+120), (gx, gy+142)]), rgb('fff6dc'), .55*al, 14)) if al > 0 else None
    if so > 0:                                                                             # arkadaki kâğıt: ters yazı ve yazan elin gölgesi
        b.save(); b.tasi(960, 0); b.olc(-1, 1); b.tasi(-960, 0); gl = rgb('4a2418')
        uc = yaz_el(b, t, [(v-1.3+i, v-.3+i, 470, 1450-(110 if i == 0 else 0), 290+236*i-40*(i == 1), 40, 180+i) for i in range(3)], .26, 40, c=gl, a=.62*so)
        b.save(); b.kat(.62*so); b.tasi(10, 8); el_yazan(b, uc[0], uc[1]+3*math.sin(t*17), 1.75, rgb('2a130e'), None, rgb('2a130e'), rgb('2a130e')); b.restore(); b.restore(); b.restore()
    b.restore(); b.kontur(kg, 5, rgb('1c1420'), en=120); mr = rgb('20141a'); [yaziz(b, 430, 1490-(150 if i == 0 else 0), 232+96*i, 27, 88+i, 1., mr, .95) for i in range(2)]; yazi(b, 'gel', 960, 660, 340, 1., renk_=mr, ara=6); [yaziz(b, 430+(240 if i else 0), 1490, 826+96*i, 27, 92+i, 1., mr, .95) for i in range(2)]; b.restore()
    for x, yn in ((338, 1), (1584, -1)):                                                   # arkadan bakarken tek kolu görünür; öbür el ancak kâğıda yaklaşınca yandan girer
        p2 = sm(p, .52, .92); D0, O0 = (-240, 230), (-380, 470)
        if yn < 0: x += 980*(1-p2)
        if yn < 0 and p2 <= 0: continue
        b.save(); b.tasi(x, 800); b.olc(1.7*yn, 1.7); yen(b, O0, D0, (-90, 8), 170, 84, *mk()[:2], .95, tohum=5+yn, kol_agzi=mk()[2]); el(b, -98, 4, -.30, 1.05, 'kalem', 1, KISI['mus']['ten']); b.restore()
    ga = .62*sm(p, .5, .95); b.yika(egri([(-200, 620), (250, 640), (420, 800), (300, 1000), (-200, 1300)]), rgb('1a1222'), ga, 40); b.yika(egri([(2120, 620), (1670, 640), (1500, 800), (1620, 1000), (2120, 1300)]), rgb('1a1222'), ga, 40); b.restore()
    if p < .97: X1, Y1 = q_(-850-620*p, 612); b.save(); b.tasi(X1, Y1); sirt(b, 0, nef(t)*1.4, 1.95*z/.42, alt='yok', egil=.5); b.restore(); b.yika(egri([(-200, -200), (X1+40, -200), (X1-20, 500), (X1+60, 1300), (-200, 1300)]), rgb('1c1224'), .45, 90)
    _kapak(b, sm(t, a+.05, a+.6)); return b, dict(isik=960, doy=.95)
# ---- D20: o nokta ovanın öbür ucundaki ışık. Uyuyan çadırların arasından ona gideriz
def _geceyol(b):
    d = dik(-100, -100, W+100, 700); b.boya(d, rgb('1b1b33'), ton=(0, 0, 0, 600, rgb('443f5c'))); r = rg(702); [b.boya(daire(float(x), float(y), float(s)), rgb('f3e6c4'), float(al)) for x, y, s, al in zip(r.uniform(-60, 1980, 130), r.uniform(-40, 470, 130), r.uniform(1.1, 3.2, 130), r.uniform(.4, .95, 130))]; dag(b, 703, 540, 56, rgb('2b2a44'), rgb('37334c'), 900, 1.); q = dik(-100, 560, W+100, H+100); b.boya(q, rgb('3a3444'), ton=(0, 560, 0, 1080, rgb('1d1927'))); b.kontur(dik(-120, 559, W+120, H+200), 3, en=90)
UYK = []
def _uyku():
    if not UYK:
        r = rg(704, 2)
        for _ in range(900):
            X, Z_ = float(r.uniform(-3600, 3600)), 700+7700*float(r.uniform(0, 1))**.8
            if abs(X) < 300 or any(abs(X-x) < 460 and abs(Z_-z) < 420 for x, z, _ in UYK): continue
            UYK.append((X, Z_, int(r.integers(0, 99))))
            if len(UYK) > 62: break
    return UYK
def uzakisik(t, S):
    a, e = s0('D20')-1.1, s0('D21')-.35; b = Tuval(S); f = fl(t); u = ln(t, a+.7, e); u = u*u*(3-2*u); D = 9000*(215/9000)**u; zc = 9000-D; sakla(b, 'geceyol', _geceyol, 1.); YH = 560; R_ = [rgb('4a3f4e'), rgb('443f55'), rgb('4f4448'), rgb('3f4156')]
    for X, Z_, k in sorted(_uyku(), key=lambda q: -q[1]):
        dz = Z_-zc
        if dz < 140: continue
        s = 1000/dz; x = 960+X*s; y = YH+150*s
        if x < -190*s or x > W+190*s: continue
        cadir(b, x, y, s, R_[k % 4], tepe=s > .3, kon=.8, sal=.25*math.sin(t*1.1+k))
        if k % 7 == 0: isik_(b, x+230*s, y, 150*s*f, rgb('ff9a4a'), .5); b.boya(daire(x+230*s, y-4*s, 7*s+1, 9*s+1), rgb('ffc070'))
    s = 1000/D; y = YH+150*s; isik_(b, 960, y-70*s, 430*s+46, rgb('ffb870'), .62); cadir(b, 960, y, s, rgb('a83228'), cintemani(rgb('a83228')) if s > .5 else None, 0., lerp(.62, .26, sm(s, .25, 1.6))+.04*math.sin(t*8), 1., buyuk=True); isik_(b, 960, y-60*s, 250*s+22, rgb('ffd08a'), .45); b.boya(daire(960, y-34*s, 4.4), rgb('fff3cf'), max(0., 1-3*(s-.11)))
    return b, dict(isik=960, doy=.92)
# ---- D21: otağ. Duvardaki gölge kaşığı hâlâ uzatıyor
def _otagi(b):
    b.boya(tum(), rgb('a24a3c')); d = dik(-100, -100, W+100, H+100); b.desen(d, cintemani(rgb('a24a3c'), rgb('cf8f5a')), 0, 0, 1.9); [b.yika(egri([(x-10, -100), (x+66, -100), (x+88, H+100), (x+4, H+100)]), MUREKKEP, .34, 20) for x in (120, 620, 1180, 1700)]; k = dik(-100, 900, W+100, H+100); b.boya(k, LACIVERT); b.desen(k, saz(rgb('d9a25a'), NAR), 0, 890, 1.4); b.kontur(dik(-100, 896, W+100, 918), 5, en=80)
def babagece(t, S):
    a, y_, g_, e = s0('D21')-.5, kel('D21', 'yeni'), kel('D21', 'bu geceye'), s1('D21'); b = Tuval(S); f = fl(t); X, Y = 790, 760; uz = sm(t, a+.1, y_+.5); al = sm(t, a-.6, a+.5); gi = sm(t, g_-.1, e+.5); in_ = sm(t, g_+.3, e+1.2); b.save(); kamera(b, 1000, 540, 1.03+.04*ln(t, a, e+1)); sakla(b, 'otagi', _otagi, 1.1); mumlu(b, X+160, Y-160, 2400*f); w_ = uz*(1-in_); bg_ = lambda ks_: koy_(yol_b(t, 0., 0., 'hunkar', dict(B=(lerp(236, 396, w_), lerp(560, 262, w_)), a=lerp(1.1, .02, w_), poz='kalem', kas=lerp(.9, -.05, w_) if ks_ else None)), 1040+4*math.sin(t*5), 430, .86*(1+.006*math.sin(t*11)), .86); kat_golge(b, .82*al, ([(bg_(True), 1-sm(gi, .2, .8))] if gi < .8 else [])+([(bg_(False), 1.)] if gi > .2 else [])+([(koy_(yol_k(.25*sm(t, y_-.1, y_+1.)), 1772+3*math.sin(t*4.4), 610, -.74*(1+.006*math.sin(t*11+1)), .74), 1-gi)] if gi < 1 else []), 6.)
    isikver(b, X, Y, 1500*f); mum(b, X, Y+215, 2.0, .7, t); sirtbaba(b, 380, 560+nef(t)*1.6, 1.34, t, egil=.35+.45*in_); isik_(b, X, Y, 420*f, rgb('ffc983'), .34); b.restore(); return b, dict(isik=900, doy=.95)
# ---- D09: babası da babasını tahttan indirmişti. Yaşlı padişah kendi duvarındaki gölge oyununu seyreder
def _duvarh(b):
    b.boya(tum(), rgb('b07a72')); d = dik(-100, -100, W+100, H+100); b.desen(d, karanfil(rgb('d3a184'), rgb('8f8f74')), 20, 0, 1.9); [b.yika(egri([(x-10, -100), (x+60, -100), (x+80, H+100), (x+4, H+100)]), MUREKKEP, .22, 22) for x in (60, 1840)]; k = dik(-100, 926, W+100, 956); b.boya(k, HARDAL); b.kontur(k, 5, en=80); h = dik(-100, 956, W+100, H+100); b.boya(h, NAR); b.desen(h, saz(rgb('d9a25a'), LACIVERT), 0, 940, 1.5)
def TAHT_():
    """Çizilen altın tahtın (s_a.taht_) yandan gölgesi: iki direk, üstlerinde topuz, arada kemerli arkalık; altta dolu oturak (kolçak çubuğu bedenden uzanan kol gibi okunuyordu)."""
    return birles([dik(-448, -56, -408, 780), dik(-198, -56, -158, 780), daire(-428, -84, 31), daire(-178, -84, 31), egri([(-428, 780, 's'), (-428, 46, 's'), (-366, 12), (-303, -2), (-240, 12), (-178, 46, 's'), (-178, 780, 's')]), egri([(-448, 560, 's'), (-60, 566), (300, 560), (336, 590), (342, 780, 's'), (-448, 780, 's')])])
def _asker_g(n=9):
    r = rg(731); L = []
    for i in range(n):
        x, y = 90*i, float(r.uniform(0, 70)); L += [egri([(x-54, 420, 's'), (x-50, y+60), (x-20, y+34), (x-30, y-10), (x-34, y-60), (x-10, y-96), (x+24, y-82), (x+30, y-20), (x+24, y+34), (x+52, y+62), (x+56, 420, 's')]), firca([(x+62, 420), (x+64, y-250)], 11, uc=(1, 1), us=.1), egri([(x+52, y-244, 's'), (x+64, y-310, 's'), (x+76, y-244, 's')])]
    return birles(L)
def tahtgolge(t, S):
    a, yv, ak, ti, e = kel('D09', 'Babası')-.6, kel('D09', 'Yavuz'), kel('D09', 'askerle'), kel('D09', 'tahttan'), s1('D09'); b = Tuval(S); f = fl(t); gi = sm(t, a+.1, yv+.5); ra = sm(t, ak-.35, ak+.45)*(1-sm(t, e+.1, e+.9)); it = sm(t, ti-.25, ti+.45); dus = sm(t, ti+.05, e-.1); otu = sm(t, ti+.5, e+.35); yeni = sm(t, e+.75, e+1.85); b.save(); kamera(b, 960, 540, 1.02+.05*ln(t, a, e+3)); sakla(b, 'duvarh', _duvarh, 1.1); mumlu(b, 960, 640, 2500*f)
    sl = 4*math.sin(t*5); T_ = koy_(TAHT_(), 560+sl, 470, .80); P = [T_]; yu = sm(t, ti+.42, e+.50); dn = sm(t, e+.20, e+.56); sx = lerp(-.84, .82, dn); sx = math.copysign(max(.09, abs(sx)), sx)
    if dus < 1: P.append(koy_(yol_b(t, 0., 0., 'yasli', False), 560+sl-430*dus, 470+880*dus*dus, .78, a=-.5*dus))
    X = lerp(lerp(2150, 1390, gi), 560, yu); ad_ = math.sin(math.pi*yu); Yy = lerp(430, 470, dn)-16*ad_*abs(math.sin((t-ti)*9)); yvz = lambda k: koy_(yol_b(t, it*(1-sm(yu, 0, .35)), 0., 'yavuz', yu < .5), X+sl, Yy, k, .84, a=-.05*ad_)
    def oz(C, u): C.saveLayer(None, skia.Paint(ImageFilter=skia.ImageFilters.Blur(6, 6))); C.clipPath(yvz(-.84), True); C.drawPath(yvz(.82), skia.Paint(AntiAlias=True, Color=renk(KG, u))); C.restore()
    oz_ = [(oz, 1.)] if 0 < dn < 1 else []                       # dönerken gövdesi ve sarığı incelmez: yalnız yüzü bir yandan öbür yana geçer
    kat_golge(b, .80, [(birles(P), 1.)]+(oz_+[(yvz(sx), 1.)] if gi > 0 else [])+([(koy_(_asker_g(), 1560+sl, 640+740*(1-ra), 1.), 1.)] if ra > 0 else []), 6.)
    (golge_b(b, lerp(2250, 1390, yeni)+sl, 430, .84, -1, t, 0., .80, 0., 'ak', 6., kol=False) if yeni > 0 else None)
    isik_(b, 960, 700, 620*f, rgb('ffc983'), .34); isikver(b, 960, 560, 1700*f); sirtbaba(b, 960, 806+nef(t)*1.6+10*yeni, .84, t, egil=.1+.25*yeni); b.restore(); return b, dict(isik=960, doy=lerp(.80, .6, yeni))
# ---- D11: o babanın yerine geç. Gözleri kapanır, açıldığında iki el bizim
def _kucak(b):
    b.boya(tum(), rgb('3f5a6a')); d = dik(-100, -100, W+100, H+100); b.desen(d, nokta(HARDAL, 40), 0, 0, 1.4); b.yika(d, MUREKKEP, .30); p = egri([(-120, 1220, 's'), (-90, 800), (90, 520), (430, 420), (740, 520), (960, 690), (1180, 520), (1490, 420), (1830, 520), (2010, 800), (2040, 1220, 's')]); b.yika(egri([(-140, 1200), (40, 480), (960, 600), (1880, 480), (2060, 1200)]), MUREKKEP, .5, 40); kumas(b, p, NAR, cintemani(NAR, rgb('a8743a')), 2.1, kay=(0, 420)); [kivrim(b, P, 5) for P in ([(960, 700), (940, 860), (980, 1080)], [(300, 470), (420, 640), (400, 900)], [(1620, 470), (1510, 640), (1540, 900)], [(960, 800), (760, 900), (520, 940)], [(960, 800), (1160, 900), (1400, 940)])]
    r = rg(741)
    for i in (1, -1):
        b.save(); (b.tasi(1920, 0), b.olc(-1, 1)) if i < 0 else None; q = egri([(-140, 300, 's'), (60, 420), (170, 640), (210, 900), (200, 1220, 's'), (-140, 1220, 's')]); b.boya(q, rgb('7a5a40')); b.save(); b.kirp(q); [b.hat(firca([(u, v), (u+float(r.uniform(-8, 12)), v+40)], 6.5, uc=(.8, .05)), rgb('3c2a1e') if k % 3 else rgb('b08a64'), .6) for k, (u, v) in enumerate(zip(map(float, r.uniform(-120, 220, 110)), map(float, r.uniform(300, 1180, 110))))]; b.restore(); b.kontur(q, 6, en=90); b.restore()
def _kapak(b, ac):
    """Göz kapakları."""
    if ac >= 1: return
    u, v = lerp(610, -220, ac), lerp(610, 1330, ac); k = 130*ac; [(b.boya(egri(P), rgb('120b10')), b.yika(firca(Q, 60, uc=(1, 1), us=.1), rgb('120b10'), .75, 16)) for P, Q in (([(-300, -500, 's'), (-300, u+k, 's'), (300, u-.35*k), (960, u-k), (1620, u-.35*k), (2220, u+k, 's'), (2220, -500, 's')], [(-300, u+k), (300, u-.35*k), (960, u-k), (1620, u-.35*k), (2220, u+k)]), ([(-300, 1600, 's'), (-300, v-k, 's'), (300, v+.35*k), (960, v+k), (1620, v+.35*k), (2220, v-k, 's'), (2220, 1600, 's')], [(-300, v-k), (300, v+.35*k), (960, v+k), (1620, v+.35*k), (2220, v-k)]))]
def yerine(t, S):
    a, g, k1, k2, e = s0('D11')-.9, kel('D11', 'geç'), kel('D11', 'Bir yanın'), kel('D11', 'öbür'), s1('D11'); b = Tuval(S); kp = kel('D11', 'yerine')+.05
    if t < kp+.14:
        b.save(); kamera(b, 960, 540, 1.0+.16*sm(t, a, kp)); sakla(b, 'duvarh', _duvarh, 1.1); by = 470+nef(t)*1.6; kisi(b, 940, by, 1.72, 1, 'babay', dict(bak=(.02, .04), goz=.95*(1-sm(t, kp-.16, kp+.10)), huz=.45), egil=0., golge=(-56, 30, .45, 30)); kurk(b, 940, by+(128-150)*1.72, 1.72); b.restore(); karart(b, .30, rgb('262238'), [(900, 500, 1000, .8)]); _kapak(b, 1-sm(t, kp-.16, kp+.10)); return b, dict(isik=900, doy=.6)
    i2 = kel('D11', 'İkisi'); ac = sm(t, kp+.16, kp+.62)*(1-.97*math.exp(-((t-k2+.12)/.085)**2))*(1-sm(t, e+1.2, e+1.75)); ik = sm(t, i2-.25, i2+.9); d_ = sm(t, k2-.15, k2+.10)*(1-.5*ik); b.save(); kamera(b, lerp(lerp(850, 1060, sm(t, k2-.1, k2+1.2)), 950, ik), 570+5*math.sin(t*1.25), lerp(1.10, 1.0, ik)); sakla(b, 'kucak', _kucak, 1.1); nf = nef(t*.8, 2)
    b.save(); b.tasi(90, -10); gv = egri([(1180, 250), (1380, 70), (1700, -40), (2060, -80), (2120, 420), (1800, 560), (1500, 540), (1290, 470)]); b.yika(daire(1560, 520, 430, 60), SEPYA, .5, 24); kumas(b, gv, GOK, nokta(AK), 1.5, kay=(1180, 250)); [kivrim(b, P, 4.5) for P in ([(1400, 90), (1460, 260), (1430, 460)], [(1640, 0), (1700, 200), (1680, 420)])]
    b.save(); b.tasi(1180, 400+nf*1.6); b.don(-1.12); b.olc(1.46); bas(b, 0, 0, 1., 1, 0., KISI['cih'], goz=.0, gul=.20, huz=.1); b.restore(); ok = 16*math.sin(t*2.1)*sm(t, k2+.2, k2+.8)
    yen(b, (2010, 1230), (1870, 900), (1600+ok, 590), 300, 168, NAR, cintemani(NAR, rgb('a8743a')), 2.0, tohum=12, kol_agzi=rgb('8a7a5c')); el(b, 1596+ok, 578, -2.50, 1.95, 'dur', -1, KISI['babay']['ten']); b.restore()
    sk = 90*sm(t, k2, k2+2.)*(1-ik); px, py, pa = 440+40*ik, 450+sk, -.07-.08*(1-ik)*sm(t, k2, k2+2.); kagit(b, px, py, 570, 620, pa, rgb('efe2c4'), altin_=False); b.save(); b.tasi(px, py); b.don(pa); [yaziz(b, -220, 228-(80 if i == 0 else 0), -222+74*i, 20, 80+i, 1., rgb('5a4a3c'), .8) for i in range(4)]; yazi(b, 'Mustafa', 14, 158, 118, 1., renk_=rgb('5a3a2c')); b.hat(firca([(-150, 200), (14, 212), (206, 192)], 7, uc=(.1, .1)), rgb('5a3a2c'), .8); b.restore()
    yen(b, (-170, 1230), (-60, 980), (px-280, py+262), 300, 168, NAR, cintemani(NAR, rgb('a8743a')), 2.0, tohum=9, kol_agzi=rgb('8a7a5c')); el(b, px-284, py+254, -.60, 1.95, 'kalem', 1, KISI['babay']['ten']); etiket(b, 'Cihangir', 1330, 742, ln(t, k2+.25, k2+1.), 84, -.05); b.restore()
    karart(b, lerp(.56, .34, ik), rgb('1e1a30'), [(lerp(500, 1330, d_), lerp(540, 460, d_), lerp(900, 1150, ik), .97)]); isik_(b, lerp(380, 1420, d_), 420, 900, rgb('ffd9a0') if d_ > .5 else rgb('e9dcc0'), .26); _kapak(b, ac); return b, dict(isik=lerp(500, 1400, d_), doy=lerp(.62, .66, d_))
# ---- D14: yan yana iki gölge. Kendi eli ikinci mumu söndürür
def ikigolge(t, S):
    a, k, e = s0('D14')-.8, kel('D14', 'severdi'), s1('D14'); b = Tuval(S); f = fl(t); k += .12; so = sm(t, k, k+.22); g_ = lerp(0, 1, sm(t, k-.95, k-.08))*(1-sm(t, k+.35, k+1.25)); b.save(); kamera(b, 980, 560, 1.03+.05*ln(t, a, e+1)); sakla(b, 'otagi', _otagi, 1.1); mumlu(b, lerp(960, 640, so), 620, lerp(2200, 1650, so)*f); golge_b(b, 560+4*math.sin(t*5), 390, .96, 1, t, .0, .84, 0., 'hunkar', 6., kol=False); (golge_b(b, 1360+4*math.sin(t*4.4), 400, .96, -1, t, .0, .84*(1-so), 0., 'kavuk', 6., kol=False) if so < 1 else None)
    X1, X2, Y = 760, 1180, 1010; isikver(b, lerp(960, X1, so), 800, 1500*f); mum(b, X1, Y, 1.9, .8, t); mum(b, X2, Y, 1.9, .8, t+2, yan=1-so); isik_(b, X1, 750, 380*f, rgb('ffc983'), .32); (isik_(b, X2, 750, 380*f*(1-so), rgb('ffc983'), .32*(1-so)) if so < 1 else None); (buhar(b, X2+8*math.sin(t*2), 740, t, .9*sm(t, k+.1, k+.4)*(1-sm(t, e+.9, e+1.8)), 360, 3, c=rgb('b9aeb4')) if so > 0 else None)
    if g_ > 0: isikta(b, lambda: yatay(b, lerp(2050, X2+2, g_), lerp(930, 712, g_), 1.75, -1, NAR, cintemani(NAR), rgb('8a7a5c'), KISI['babay']['ten'], 'kalem', a=.02, tohum=9))
    b.restore(); return b, dict(isik=lerp(960, 760, so), doy=lerp(.95, .7, so))
# ---- D13-D24: sual. Aynı el, aynı kırmızı, aynı kenar resmi: bu kez bir tüccar ile bir köle
KISI['tuc'] = dict(KISI['dost1'] if 'dost1' in KISI else KISI['kapici'], sakal='uzun', sac=rgb('5a4a3c'), tel=rgb('3a2c22'), serpus='kavuk', renk=rgb('7a5a3a')); GIY['tuc'] = (rgb('5f7a52'), lambda: nokta(rgb('c9b06a')), KUM, None, rgb('8a4a2c'))
KISI['kul'] = dict(KISI['musc']); GIY['kul'] = (rgb('9a7450'), None, KUM, None, rgb('5a3c28'))
def _ev(b):
    b.boya(dik(280, 90, 860, 700), rgb('e8c98a'), ton=(0, 130, 0, 560, rgb('f3e0ae'))); dag(b, 705, 330, 30, rgb('b9a1b0'), rgb('dcc6c4'), 600, .6, x0=280, x1=860); dag(b, 706, 420, 18, rgb('a8b07a'), rgb('cdd09a'), 600, .5, 50, x0=280, x1=860); b.boya(dik(280, 560, 860, 700), rgb('c9a868')); b.kontur(dik(270, 558, 870, 720), 3, en=60); w_ = dik(508, 150, 860, 570); b.boya(w_, rgb('dcb98c')); b.desen(w_, altigen(GOK, rgb('e8d6b4'), LAL), 508, 150, .42, a=.5); b.yika(w_, SEPYA, .12); b.kontur(w_, 3.4, en=60); c = egri([(490, 152, 's'), (560, 112), (700, 96), (870, 112, 's'), (870, 156, 's')]); b.boya(c, rgb('6f8fa8')); b.kontur(c, 3.4, en=40); k = kemer(676, 796, 262, 566, .5); b.boya(k, LAL); b.kontur(k, 3.4, en=50); i = kemer(692, 780, 284, 570, .5); b.boya(i, rgb('33251f')); b.kontur(i, 3, en=40); servi(b, 340, 566, 200)
def anahtar(b, x, y, s=1., a=0.):
    b.save(); b.tasi(x, y); b.don(a); b.olc(s); h = skia.Op(daire(-30, 0, 20, 20), daire(-30, 0, 10, 10), skia.kDifference_PathOp); p = birles([h, dik(-12, -5, 62, 5), dik(44, 0, 52, 22), dik(56, 0, 64, 18)]); b.altin(p); b.kontur(p, 3.2, en=40); b.restore()
def sual(t, S):
    a, e = s0('D13'), s1('D24'); ad, q0, em, cn, cz, cv, ol, k0, ol2 = kel('D13', 'Ama oğlunun'), s0('D23'), kel('D23', 'kölesine'), kel('D23', 'canına'), kel('D23', 'cezası'), kel('D23', 'Cevap'), kel('D23', 'Ölüm'), s0('D24'), kel('D24', 'babasının'); b = Tuval(S); f = fl(t)
    cx, cy, z = (anah(t, K_) for K_ in ([(ad-.2, 940), (s1('D13'), 1030), (q0-.2, 1030), (q0+1., 566), (cz-.1, 566), (cz+1., 1060), (k0-.3, 1060), (k0+1.0, 668), (e+2, 690)], [(ad-.2, 540), (s1('D13'), 470), (q0-.2, 470), (q0+1., 404), (cz-.1, 404), (cz+1., 640), (k0-.3, 660), (k0+1.0, 470), (e+2, 505)], [(ad-.2, 1.0), (s1('D13'), 1.36), (q0-.2, 1.36), (q0+1., 2.02), (cz-.1, 2.10), (cz+1., 1.42), (k0-.3, 1.48), (k0+1.0, 1.72), (e+2, 1.86)])); b.save(); kamera(b, cx, cy, z); sakla(b, 'kirmizi', _kirmizi, 1.1); b.yika(tum(), rgb('3a2c50'), .34); kagit(b, 900, 590, 1240, 1180, -.012, altin_=True)
    kl = sm(t, k0+.1, k0+.8); ve = sm(t, em-.75, em+.1); gz = sm(t, cn-.5, cn+.9)*(1-sm(t, k0-.5, k0)); tg = sm(t, cv-.2, cv+.7); dn = sm(t, cn-.75, cn-.30); tx = lerp(404, 376, sm(t, cn-.5, cv)); ck = sm(t, k0+.35, kel('D24', 'bilmem')+.3); kh = sm(t, kel('D24', 'adı olmayan')-.1, kel('D24', 'köleydi')+.5)
    def ciz(q):
        _ev(q)
        if gz > 0: q.save(); q.kirp(dik(300, 110, 830, 650)); golge_k(q, lerp(700, 606, gz), lerp(430, 338, gz), lerp(.34, .80, gz), -1, t, sm(t, cn+.1, cz), .74*gz, 1.6, rgb('2a1624')); q.restore()
        if tg < 1: q.kat(1-tg) if tg > 0 else None; q.save(); q.tasi(tx, 0); q.olc(lerp(1., -1., dn) if abs(dn-.5) > .04 else .08, 1); q.tasi(-tx, 0); kisi(q, tx, 300+nef(t)*.5, .40, 1, 'tuc', dict(bak=(lerp(.7, .9, gz), lerp(.5, -.1, gz)), gul=lerp(.3, -.5, gz), huz=.7*gz, goz=1.0*goz_kirp(t, 3)), egil=.1, sag=dict(b=(lerp(160, lerp(292, 120, gz), ve), lerp(470, lerp(360, 480, gz), ve)), a=-.1, p='kalem', e=(lambda c: anahtar(c, 120, 26, .9, .2)) if t < em+.15 else None), alt='ayak', golge=(14, 8, .4, 10)); q.restore(); q.restore() if tg > 0 else None
        if ck < 1: kisi(q, 738, lerp(404, 392, kl)+nef(t, 2)*.4, .33, -1, 'kul', dict(bak=(.4, lerp(.95, -.05, kl)), goz=lerp(.12, 1.05, kl)*goz_kirp(t, 9), huz=.5, gul=-.15), egil=lerp(1.9, .0, kl), sag=dict(b=(lerp(150, 190, ve), lerp(470, 404, ve)), a=-.15, p='kalem', e=(lambda c: anahtar(c, 120, 26, 1.1, .2)) if em+.15 <= t else None), alt='ayak', golge=(10, 8, .4, 10))
        if ck > 0:                                                                         # köle, o sofradaki çocuk olur; sonra üstüne kölenin rengi çöker, yüzü kalır
            CY = 470+nef(t, 2)*.4; ge = lambda giy: kisi(q, 738, CY, .36, -1, 'musc', dict(bak=(.35, -.12), goz=1.05*goz_kirp(t, 9), gul=lerp(.10, -.25, kh), huz=.35*kh), egil=-.05, sag=dict(b=(150, 330), a=-.55, p='kalem', e=lambda c: tutulan(c, -.9, 1.25)), alt='ayak', golge=(10, 8, .4, 10), giy=giy)
            R = 30+330*ck; q.save(); (q.kirp(daire(738, 420, R*.8, R)) if ck < 1 else None); _ev(q); ge(None); q.restore()
            if kh > 0: q.save(); q.kirp(egri([(560, 740, 's'), (560, lerp(730, 508, kh)+6*math.sin(t*1.7)), (700, lerp(724, 500, kh)), (800, lerp(734, 512, kh)), (900, lerp(728, 506, kh)), (900, 740, 's')])); ge((rgb('9a7450'), None, rgb('b89a6c'), None, rgb('5a3c28'))); q.restore()
    b.save(); b.tasi(900, 590); b.don(-.012); b.tasi(-900, -590); minyat(b, 322, 130, 800, 650, ciz); b.restore()
    st = [(a-.5, a+1.6, 870, 1300), (a+1.5, a+3.4, 870, 1420), (a+3.5, ad+.1, 1120, 1420), (kel('D13', 'vermemiş')-.1, s1('D13')+.5, 870, 1040), (q0+1., cz+1.3, 870, 1420)]; uc = yaz_el(b, t, [(p, q, x0, x1, 238+96*(i if i < 3 else 2 if i == 3 else 3), 27, 160+i) for i, (p, q, x0, x1) in enumerate(st)], .30)
    sa = sm(t, ad+.05, ad+.8)*(1-sm(t, kel('D13', 'vermemiş')-.1, s1('D13')+.4)); (yazi(b, 'Mustafa', 984, 446, 74, 1., .92*sa, renk_=rgb('b98a62')) if sa > 0 else None)
    sl_ = 1-sm(t, k0-.3, k0+.75); soz(b, 'ölüm', 1140, 830, 190, ln(t, ol-.75, ol+.25), rgb('1c1218'), sl_) if t > ol-.75 and sl_ > 0 else None     # kadraj çocuğa dönerken söz söner; yarım harf kalmaz
    d_ = sm(t, cz+.4, cz+1.4); hv = sm(t, ad+.05, ad+.5)*(1-sm(t, kel('D13', 'vermemiş')-.3, kel('D13', 'vermemiş')))
    if d_ < 1: el_yazan(b, uc[0]+900*d_-20*hv, uc[1]+760*d_-34*hv+3*math.sin(t*17)*(hv < .1 and d_ <= 0), 1.62, NAR, cintemani(NAR), rgb('8a7a5c'), KISI['babay']['ten'])
    kn = kel('D24', 'adı olmayan'); etiket(b, '', 712, 690, ln(t, kn-.35, kn+.45), 50, -.035, w=236); pg, pc = sm(t, kn+.1, kn+1.2), sm(t, e+.9, e+1.9)
    if 0 < pg and pc < 1: el_yazan(b, lerp(lerp(1500, 654, pg), 1500, pc)+5*math.sin(t*2.3)*pg, lerp(lerp(1130, 664, pg), 1130, pc)-10*abs(math.sin(t*1.7))*pg, 1.62, NAR, cintemani(NAR), rgb('8a7a5c'), KISI['babay']['ten'])
    b.restore(); return b, dict(isik=lerp(900, 600, sm(t, q0, q0+1)), doy=.72)
# ---- D22: ağıt. İlk mektubun sayfası; kenardaki bahçede çocuk yok
def agit(t, S):
    a, o, k, e = s0('D22'), kel('D22', 'On yıl'), kel('D22', 'ona'), s1('D22'); b = Tuval(S); z = sm(t, a-.6, o+.6); b.save(); kamera(b, lerp(600, 930, sm(t, k-1., k+.9)), lerp(400, 540, sm(t, k-1., k+.9)), lerp(1.78, 1.08, sm(t, k-1., k+.9))+.06*ln(t, a, e+1)); sakla(b, 'kirmizi', _kirmizi, 1.1); kagit(b, 900, 590, 1240, 1180, -.012, altin_=True)
    def ciz(q): _bahcem(q); q.yika(daire(700, 622, 130, 18), SEPYA, .5, 8); kisi(q, 650, 376+nef(t)*.5, .40, -1, 'baba', dict(bak=(.45, .95), gul=-.45, huz=.9, goz=.6*goz_kirp(t, 2)), egil=.9, sag=dict(b=(150, 486), a=.1, p='ver'), sol=dict(b=(190, 470), a=-.1, p='ver'), alt='bagdas')
    b.save(); b.tasi(900, 590); b.don(-.012); b.tasi(-900, -590); minyat(b, 322, 130, 800, 650, ciz); b.restore(); ke = k+1.4; L_ = [(k-1.1, k-.45, 1170, 1420, 250), (k-.4, k+.15, 870, 1110, 250), (k+.25, k+.8, 1170, 1420, 372), (k+.85, ke, 900, 1110, 372)]
    uc = yaz_el(b, t, [(*q, 27, 210+i, dict(o=1. if i < 3 else .62)) for i, q in enumerate(L_)], .17, 20)
    d_ = sm(t, ke+.3, ke+1.5); el_yazan(b, uc[0]+20*d_, uc[1]+34*d_+3*math.sin(t*17)*(d_ <= 0), 1.62, LAL, DB_(), rgb('d8c49a'), KISI['baba']['ten']); b.restore(); return b, dict(isik=700, doy=.16)
# ---- D18: gel. Aynı eli iki ışık yalar; yazdığı kelime değişmez. Sonra aynı kâğıt oğlunun elinde
def gelyaz(t, S):
    a, oz, ol, ke, e = s0('D18'), kel('D18', 'Özleyen'), kel('D18', 'öldürecek'), kel('D18', 'Gel'), s1('D18'); b = Tuval(S); f = fl(t); sg, so = sm(t, oz-.3, oz+.5), sm(t, ol-.35, ol+.45); ge = sm(t, e+.15, e+1.1); b.save(); kamera(b, lerp(940, 1060, sm(t, oz-.8, ke)), lerp(560, 640, sm(t, oz-.8, ke)), lerp(1.0, 1.42, sm(t, oz-.8, ke))*(1-.24*ge)); sakla(b, 'kirmizi', _kirmizi, 1.1)
    if ge > 0: b.yika(tum(), rgb('2a1c30'), .45*ge)
    kagit(b, 900, 590, 1240, 1000, -.012, altin_=True); b.save(); b.tasi(900, 590); b.don(-.012); b.tasi(-900, -590); minyat(b, 322, 168, 800, 676, lambda q: elresmi(q, t, 1., 1.)); uc = (1420, 520); [yaziz(b, 870, 1420-(90 if i == 0 else 0), 236+92*i, 25, 88+i, 1.) for i in range(3)]; v = ln(t, a-.6, oz-.4); uc = yaziz(b, 870, 1420, 236+92*3, 25, 91, v) if v > 0 else uc; u = ln(t, ke-.75, ke+.35); soz(b, 'gel', 1150, 742, 210, u) if u > 0 else None; b.restore()
    if u > 0 or t > oz-.4: g = sm(t, oz-.4, oz+.4); w_ = min(1., u*3.2); X2, Y2 = lerp(1290, 1010, w_), 700+12*math.sin(w_*19); uc = (lerp(uc[0], X2, g), lerp(uc[1], Y2-26*(1-min(1, u*12)), g))
    gi = sm(t, ke+.45, ke+1.45); uc = (uc[0]+760*gi, uc[1]+620*gi); dx = lerp(0, 54, sg)*(1-so)-54*so
    if gi < 1 and sg > 0: b.save(); b.tasi(dx, 26); b.kat(.30*sg*(1-gi)); el_yazan(b, uc[0], uc[1], 1.62, rgb('2a1a2c'), None, rgb('2a1a2c'), rgb('2a1a2c')); b.restore(); b.restore()
    if gi < 1: el_yazan(b, uc[0], uc[1]+3*math.sin(t*17)*(0 < v < 1 or 0 < u < .3), 1.62, NAR, cintemani(NAR), rgb('8a7a5c'), KISI['babay']['ten'])
    if ge > 0: [tutanel(b, x-yn*240*(1-ge), 800+300*(1-ge), yn) for x, yn in ((322, 1), (1478, -1))]
    b.restore(); il = sg*(1-so)*(1-ge); (isik_(b, -100, 300, 1500, rgb('ffb45a'), .40*il) if il > 0 else None); (b.yika(egri([(W+200, -200), (700, -200), (420, H+200), (W+200, H+200)]), rgb('e9b27a'), .28*il, 90) if il > 0 else None)
    so_ = so*(1-ge)
    if so_ > 0: b.yika(tum(), rgb('3b4a78'), .50*so_); isik_(b, W+100, 200, 1500, rgb('a9c2ee'), .30*so_)
    if ge > 0: karart(b, .52*ge, rgb('231a34'), [(1320, 420, 1150*f, .95)]); isik_(b, 1500, 300, 760*f, rgb('ffc983'), .30*ge)
    return b, dict(isik=1000, doy=.95)
# ---- F16: uyuyan oğlu; üstünü örten el silinir
def _yatak(b):
    b.boya(tum(), rgb('6f7a92')); d = dik(-100, -100, W+100, H+100); b.desen(d, lale(rgb('8a6f8a'), rgb('8a9a8a'), rgb('6f7a92')), 10, 20, 1.7, a=.6); h = dik(-100, 470, W+100, H+100); b.boya(h, rgb('7a3a44')); b.desen(h, saz(rgb('c99a6a'), LACIVERT), 0, 470, 1.5); b.kontur(dik(-120, 468, W+120, H+200), 5, en=90); m = egri([(180, 620), (420, 560), (1500, 570), (1830, 640), (1880, 860), (1760, 1010), (300, 1020), (130, 880)]); b.yika(egri([(160, 700), (1900, 700), (1920, 1060), (200, 1080)]), SEPYA, .5, 26); b.boya(m, rgb('efe4cc'), ton=(0, 560, 0, 1020, rgb('d2c2a2'))); [kivrim(b, [(260+150*i, 590+10*(i % 2)), (250+150*i, 800), (270+150*i, 1010)], 3, rgb('a8603f'), .55) for i in range(11)]; b.kontur(m, 6, en=110); y = egri([(250, 560), (420, 470), (700, 470), (800, 560), (790, 690), (640, 740), (380, 740), (240, 680)]); kumas(b, y, rgb('d98f7a'), nokta(AK), .95, kay=(250, 470)); kivrim(b, [(330, 540), (470, 590), (560, 560)], 4); kivrim(b, [(640, 690), (560, 650), (600, 600)], 4)
def _sac(b):
    """Sarıksız baş: dağınık çocuk saçı."""
    sc = KISI['torun']['sac']; p = egri([(-94, 6), (-104, -60), (-84, -128), (-34, -168), (24, -172), (70, -142), (88, -92), (84, -60, 's'), (66, -86), (52, -62, 's'), (30, -96), (10, -74, 's'), (-14, -98), (-36, -66, 's'), (-54, -78), (-66, -34), (-74, 8)]); b.boya(p, sc); r = rg(721); b.save(); b.kirp(p); [b.hat(firca([(float(u)*.5-4, -170), (float(u)*.9, -120), (float(u), -54)], 4, uc=(.6, .1)), kar(sc, rgb('8a6a4c'), .55), .6) for u in r.uniform(-96, 90, 26)]; b.restore(); b.kontur(p, 4., en=70)
def uyuyan(t, S):
    a, k, e = s0('F16')-.9, kel('F16', 'O çadıra'), s1('F16'); b = Tuval(S); or_ = sm(t, a+.7, a+1.9); gi = sm(t, k+.2, kel('F16', 'babasız')+.4); b.save(); kamera(b, lerp(930, 840, sm(t, a, e+1)), lerp(600, 640, sm(t, a, e+1)), lerp(1.04, 1.30, sm(t, a, e+1.2))); sakla(b, 'yatak', _yatak, 1.25); nf = nef(t*.72, 1)
    b.save(); b.tasi(560, 586+nf*.8); b.don(-.96); b.olc(1.42); bas(b, 0, 0, 1., 1, 0., dict(KISI['torun'], serpus='takke'), goz=.0, gul=.18, huz=.05, allik=.7); _sac(b); b.restore(); b.yika(daire(1120, 630, 130, 22), SEPYA, .4, 14); tahtaat(b, 1120, 548, .60, a=-.06, eski=.9, golge=False)
    q = egri([(640, lerp(800, 702, or_)+nf*2), (760, lerp(748, 668, or_)+nf*3), (900, 640+nf*4), (1160, 600+nf*4), (1480, 610+nf*2), (1720, 690), (1790, 880), (1640, 980), (900, 990), (690, 960), (600, lerp(930, 860, or_))]); b.yika(egri([(620, 900), (1700, 900), (1780, 1010), (700, 1040)]), SEPYA, .5, 20); kumas(b, q, rgb('c98a4a'), karanfil(rgb('a83a34'), rgb('f0dcae')), .95, kay=(640, 600)); [kivrim(b, P, 4) for P in ([(760, lerp(790, 720, or_)), (900, 760), (1040, 880)], [(1000, 660), (1200, 700), (1320, 860)], [(1380, 640), (1540, 720), (1600, 900)])]; b.hat(firca([(640, lerp(800, 702, or_)+nf*2), (760, lerp(748, 668, or_)+nf*3), (900, 640+nf*4)], 26, uc=(.8, .7), us=.2), rgb('e6dcb8')); b.kontur(firca([(640, lerp(800, 702, or_)+nf*2), (760, lerp(748, 668, or_)+nf*3), (900, 640+nf*4)], 26, uc=(.8, .7), us=.2), 3.4, en=50)
    if gi < 1: b.kat(1-gi) if gi > 0 else None; gl = sm(t, a-.1, a+.9); yatay(b, lerp(1560, 905, gl)-22*or_, lerp(360, lerp(716, 648, or_), gl)+nf*3-20*gi, 1.75, -1, *mk(), KISI['mus']['ten'], 'tut', a=-.56, tohum=8); b.restore() if gi > 0 else None
    for x0 in (1130, 1330): b.boya(egri([(x0, 60, 's'), (x0+150, 40, 's'), (x0+60, 420, 's'), (x0-90, 440, 's')]), rgb('dfe8fa'), .42, 7)
    isik_(b, 1180, 240, 700, rgb('c9d8f5'), .30); b.restore(); karart(b, .44+.16*gi, rgb('232a48'), [(620, 560, 820, .95), (1200, 260, 520, .5)]); return b, dict(isik=600, doy=lerp(.78, .5, gi))
# ---- F11: kese. Duvarda Paşa'nın gölgesi bir kez daha söner
def yuz11(t, S):
    a, k, ib, bi, y, c, e = s0('F11')-.9, kel('F11', 'kâğıt'), kel('F11', 'İbrahim'), kel('F11', 'biliyordu'), kel('F11', 'Yine'), kel('F11', 'Bu canı'), s1('F11'); b = Tuval(S); f = fl(t); pu = sm(t, y-.2, c+1.6); ad = sm(t, y-.5, y+.7); X, Y = 560, 700; b.save(); kamera(b, lerp(960, 1040, pu), lerp(560, 420, pu), lerp(1.02, 1.42, pu)+.04*ln(t, c, e+1)); sakla(b, 'cadiri', _cadiri, 1.25); mumlu(b, X+120, Y-80, 2050*f); ga = sm(t, ib-.3, ib+.4)*(1-sm(t, bi+.1, bi+.35)); (golge_b(b, 1620+4*math.sin(t*4.3), 380, .92, -1, t, 0., .80*ga, 0., 'kavuk', 6., kol=False) if ga > 0 else None); isikver(b, X, Y, 1600*f); mum(b, X, Y+205, 2.0, .85, t)
    dk = sm(t, a+.5, k+.1)*(1-sm(t, y-.1, y+.8)); ko = abs(math.sin(t*6.9))*(.5+.5*math.sin(t*10.7)) if c-.05 < t < e-.1 else 0.; w = sm(t, y-.3, y+.5); g2 = sm(t, ib-.2, ib+.5)*(1-w); gu = sm(t, kel('F11', 'İsterse')-.2, e)
    kisi(b, 1080, 370+nef(t)*1.5, 1.22, -1, 'mus', dict(bak=(lerp(lerp(.45, -.75, g2), .8, w), lerp(lerp(.9, -.1, g2), .0, w)), goz=lerp(.8, 1., max(w, g2))*goz_kirp(t, 4, 4.2), agiz=.28*ko, gul=lerp(-.1, .28*gu, w), huz=.35), egil=lerp(.3*(1-g2), -.06, w), alt='bagdas', golge=(50, 28, .45, 28), ara=lambda q: kese_(q, 96, 486, .74, 0., 0., 1.0*math.sin(t*1.7)), sag=dict(b=(lerp(40, 66, dk), lerp(510, 496, dk)), a=lerp(.15, .35, dk), p='dur'), sol=dict(b=(170, 560), a=.1)); isik_(b, X, Y, 420*f, rgb('ffc983'), .34)
    if ad > 0: [sirt(b, x, y_+860*(1-ad)+nef(t, x), s_, c_, rgb('d9cdb2'), tp, alt='yok', egil=.9) for x, y_, s_, c_, tp in ((560, 800, 1.34, rgb('5f6b4e'), rgb('7a4a30')), (1500, 830, 1.40, rgb('5d6b7a'), rgb('3f5a6a')))]
    b.restore(); return b, dict(isik=700, doy=.95)
# ---- F09: aynı söz iki ağızda. Yüz yüze durur gibiler; arada karanlık var
def ikiyuz(t, S):
    a, c, d0, bk, sz, e = s0('F09')-.9, kel('F09', 'Babam'), kel('F09', 'dedi'), kel('F09', 'Bir kış'), kel('F09', 'Benim'), s1('F09'); b = Tuval(S); f, f2 = fl(t), fl(t+1.7); ac = sm(t, bk-.35, bk+1.0); w = sm(t, a+.7, c); ko = abs(math.sin(t*7.7))*(.5+.5*math.sin(t*11.3)); m1 = ko*sm(t, c-.10, c+.02)*(1-sm(t, d0-.14, d0-.02)); m2 = ko*sm(t, sz-.10, sz+.02)*(1-sm(t, e-.18, e-.06)); b.save(); kamera(b, lerp(1374, 960, ac), lerp(500, 540, ac), lerp(1.55+.08*ln(t, a, bk), 1.0, ac)); s_ = 1.36
    def yari(x0, x1, ad, ciz, X, Y, kim, xk, yn, yz, al):
        b.save(); b.kirp(dik(x0, -200, x1, H+200)); sakla(b, ad, ciz, 1.2); mumlu(b, X, Y, 1350*al); isikver(b, X, Y, 1300*al); mum(b, X, Y+215, 1.9, .9, t+(yn > 0)); kim(); isik_(b, X, Y, 380*al, rgb('ffc983'), .34); isikkes(); b.restore()
    def ogul(): kisi(b, 1480, 440+nef(t)*1.5, s_, -1, 'mus', dict(bak=(lerp(.4, .85, w), lerp(.8, -.05, w)), goz=goz_kirp(t, 4), agiz=.30*m1, gul=.22*w, huz=.25), egil=lerp(.5, -.1, w)+.2*m1*math.sin(t*2.7), golge=(56, 30, .5, 30))
    def ata(): by = 440+nef(t, 1)*1.5; kisi(b, 440, by, s_, 1, 'babay', dict(bak=(.85, -.05), goz=goz_kirp(t, 7), agiz=.30*m2, gul=.05, huz=.3, cat=.15), egil=.05+.2*m2*math.sin(t*2.9), golge=(-56, 30, .5, 30)); kurk(b, 440, by+(128-150)*s_, s_)
    b.boya(dik(-400, -300, 960, H+300), rgb('0e0a14'))
    if ac > 0: yari(-200, 956, 'otagi', _otagi, 800, 720, ata, 440, 1, None, f2*(.25+.75*ac)); b.yika(dik(-200, -200, 956, H+200), rgb('0e0a14'), 1-ac)
    yari(964, W+200, 'cadiri', _cadiri, 1120, 720, ogul, 1480, -1, None, f); b.yika(dik(904, -200, 1016, H+200), rgb('0e0a14'), 1., 22); b.boya(dik(922, -200, 998, H+200), rgb('15101c'), 1., 4); b.restore(); return b, dict(isik=960, doy=.95)
# ---- F19: iki fener gibi iki çadır. Oğlununki söner; babanınki sabaha kadar yanar
def _ikic(b):
    d = dik(-100, -100, W+100, 760); b.boya(d, rgb('1d1d36'), ton=(0, 0, 0, 660, rgb('4a4462'))); r = rg(711); [b.boya(daire(float(x), float(y), float(s)), rgb('f3e6c4'), float(al)) for x, y, s, al in zip(r.uniform(-60, 1980, 120), r.uniform(-40, 480, 120), r.uniform(1.1, 3.2, 120), r.uniform(.4, .95, 120))]; dag(b, 712, 610, 60, rgb('2d2b46'), rgb('3a3650'), 900, 1.); q = dik(-100, 690, W+100, H+100); b.boya(q, rgb('3c3646'), ton=(0, 690, 0, 1080, rgb('221e2c'))); b.kontur(dik(-120, 688, W+120, H+200), 4, en=90); ordugah(b, 713, 694, 760, 16, .14, .24, [rgb('4a3f4e'), rgb('443f55'), rgb('4f4448')], 0., x0=-40, x1=1960)
def ikicadir(t, S):
    a, bb, e = s0('F19')-.8, kel('F19', 'birbirlerine'), s1('F19'); g = s0('G02')-.9; so0 = e+2.6; so = sm(t, so0, so0+.5); gu = sm(t, e+5.2, g+.3); b = Tuval(S); f, f2 = fl(t), fl(t+1.3); b.save(); kamera(b, 960, 560, lerp(1.16, 1.0, sm(t, a, e+1.))+.03*sm(t, e+1, g)); sakla(b, 'ikic', _ikic, 1.15)
    if gu > 0: b.boya(dik(-100, -100, W+100, 690), rgb('8f8fb4'), .80*gu, ton=(0, 60, 0, 640, rgb('f0b890'))); b.kat(.9*gu); dag(b, 712, 610, 60, rgb('8a7f9a'), rgb('b9a3a8'), 900, 1.); b.restore(); b.boya(dik(-100, 690, W+100, H+100), rgb('a3978f'), .62*gu, ton=(0, 690, 0, 1080, rgb('7a6f74')))
    for x, c, tur, yn, xs, al, ff in ((500, rgb('b03a2c'), 'yasli', 1, 590, 1., f2), (1420, rgb('dcc08e'), 'ak', -1, 1330, 1-so, f)):
        y, s = 900, 2.2; ck = kar(c, rgb('2a2540'), lerp(.46, .10, gu)); (isik_(b, xs, y-150, 700*ff, rgb('ffb870'), .34*al*(1-.7*gu)) if al > 0 else None); cadir(b, x, y, s, ck, None, 0., 0., True, 1., ic=kar(ck, rgb('2a2540'), .25), buyuk=yn > 0)
        if al > 0:
            b.save(); b.kirp(birles([egri([(x-150*s, y-118*s, 's'), (x-96*s, y-174*s), (x-40*s, y-234*s), (x, y-284*s, 's'), (x+40*s, y-234*s), (x+96*s, y-174*s), (x+150*s, y-118*s, 's')]), dik(x-155*s, y-122*s, x+155*s, y+4*s)])); g_ = al*(1-.62*gu); isik_(b, xs, 700, 520*ff, rgb('ff9c4a') if yn > 0 else rgb('ffc46a'), .80*g_); isik_(b, xs+yn*70, 770, 300*ff, rgb('ffe9b4'), .85*g_); eg_ = .9*sm(t, so0-.9, so0) if yn < 0 else .25; golge_b(b, xs, 716+nef(t, yn)*.8+14*eg_, .275, yn, t, 0., .86*al*(1-.35*gu), 0., tur, 1.6, kol=False, egil=eg_); b.restore()
    w0, w1, w2 = e+.2, e+2.5, e+6.4; gx = lerp(-300, 950, ln(t, w0, w1)) if t < w1 else 950+1500*max(0, t-w2)/2.75; yr = sm(t, w0, w0+.1)*(1-sm(t, w1-.25, w1+.1))+sm(t, w2-.05, w2+.3)
    if t > w0 and gx < 2300:                                                               # ikisinin arasından geçen tek kişi: durur, sönen ışığa, sonra yanana bakar
        sa = sm(t, w1+.25, w1+.95)*(1-sm(t, w1+2.0, w1+2.9))+sm(t, w2-.5, w2); bx_ = lerp(.15, .9, sa)-1.15*sm(t, w1+2.0, w1+2.9)*(1-sm(t, w2-.5, w2)); yb = -21*abs(math.sin(t*6.6))*yr; gy = 486+yb; fx, fy = gx+176+13*math.sin(t*6.6-.7)*yr, gy+338+7*math.sin(t*13.2-.4)*yr; dn_ = math.cos(math.pi*(ln(t, w1+2.28, w1+2.42)-ln(t, w2-.37, w2-.23))); yo_ = math.copysign(max(.5, abs(dn_)), dn_); gd = sm(t, w0, w0+1.1)*(1-sm(t, w2+1.2, w2+2.4)); al_ = sm(t, w1+1.75, w1+2.35)*(1-sm(t, w2-.3, w2+.2)); fy += 67*al_
        b.yika(dik(-200, 760, W+200, H+300), rgb('0e0c16'), .55*(1-.5*gu)*gd, 90); isik_(b, fx, fy+40, 560*f, rgb('ffc27a'), .34*(1-.6*gu)*sm(gd, 0, .35)); asker_(b, gx, gy+nef(t), .72, yo_, kar(rgb('5d6478'), rgb('1a1826'), .30), 77, bak=(abs(bx_) if yo_ < 0 else max(.1, bx_), lerp(.1, -.05, sa)), yuz=dict(huz=.55*sm(t, w1+.5, w1+1.4), goz=goz_kirp(t, 3)), egil=.05*math.sin(t*6.6)*yr, alt='ayak', yur=yr, faz=t*6.6, sag=dict(b=((150-16*al_)/yo_, 470+93*al_), a=.25+.5*al_, p='tut') if yo_ > 0 else dict(b=(204/yo_, 502), d=(194/yo_, 380), a=1.72, p='tut'), sol=None, golge=None)
        b.hat(firca([(fx-12, fy-6), (fx-2, fy+30)], 4), MUREKKEP); q = egri([(fx-26, fy+36, 's'), (fx+22, fy+36, 's'), (fx+28, fy+110, 's'), (fx-32, fy+110, 's')]); b.boya(q, rgb('ffe3a0')); b.boya(daire(fx-2, fy+76, 9, 15), rgb('fff6dc')); b.kontur(q, 4.2); [b.hat(firca([(fx-2+d, fy+36), (fx-2+d*1.2, fy+110)], 3.2), MUREKKEP) for d in (-9, 9)]; b.boya(dik(fx-34, fy+106, fx+30, fy+120), rgb('6a4a2e')); b.boya(egri([(fx-30, fy+38, 's'), (fx-2, fy+14, 's'), (fx+26, fy+38, 's')]), rgb('6a4a2e')); isik_(b, fx-2, fy+74, 300*f, rgb('ffd28a'), .62*(1-.4*gu)*sm(gd, 0, .35))
    b.restore(); return b, dict(isik=960, doy=lerp(.92, .8, gu))
k_ = kel
PLAN = [('ikikagit', s0('F14')-.9, ikikagit, None), ('katla', s0('F17')-.55, katla, None), ('uzakisik', s0('D20')-1.1, uzakisik, dict(sure=.5, erit=True)), ('babagece', s0('D21')-.95, babagece, dict(sure=.9, erit=True)), ('ikigolge', s0('D14')-.8, ikigolge, None), ('tahtgolge', kel('D09', 'Babası')-.6, tahtgolge, dict(sure=1.0, x=1450, y=560, c=rgb('3a2c34'))), ('yerine', s0('D11')-.9, yerine, None), ('gelisik', s0('F15')-1.1, gelisik, None), ('sual', s0('D13')-.9, sual, None), ('agit', s0('D22')-1.2, agit, dict(sure=1.2, erit=True)), ('gelyaz', s0('D18')-1.1, gelyaz, None),
 ('uyuyan', s0('F16')-1.1, uyuyan, dict(sure=1.1, erit=True)), ('yuz11', s0('F11')-.9, yuz11, None), ('ikiyuz', s0('F09')-.9, ikiyuz, None), ('ikicadir', s0('F19')-.8, ikicadir, dict(sure=1., erit=True))]
