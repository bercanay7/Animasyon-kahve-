"""J: Katlı kenardaki satır; filmin başından bir dakika önce. K: perdenin önü boş kalır."""
from ortak import *
from s_a import zemin, PRC, latin, ok_, yatay, perde_sal, _masa, KISI, GIY, DB
from s_g import perdeg, PRG, DAL, bahar
from kisi import dirsek
# ---- J03: tek kişilik sofra üç kişilik resme döner; resim elçinin sayfasındadır. Sayfanın katlı üst kenarı açılır
from s_b import levha, kivil, zarf
from s_a import rsayfa, rkat, sofra, RX, RY, RW, KT, RSY, RSZ, RMY
from s_l import TAHT_
from golge import *
from esya import tahtaat
def satirb(t, S):
    a, k2, k3, e = s0('J03')-1.3, kel('J03', 'sofrayı'), kel('J03', 'bir satır'), s1('J03'); b = Tuval(S); z0 = 1/RSZ; v = sm(t, a+1.25, k2+1.0); u = sm(t, k3-1.0, k3+.6); ka = 1-sm(t, k3-.05, k3+1.15); z = math.exp(lerp(math.log(z0), 0., v)); w = (1/z-1/z0)/(1-1/z0)
    b.save(); kamera(b, lerp(lerp(RX, 960, w), 900, u), lerp(lerp(RSY+RSZ*H/2, 540, w), 232, u), z*lerp(1., 1.52, u)+.03*ln(t, a, e)); b.boya(dik(-600, -600, W+600, H+600), rgb('6a4630')); [b.hat(firca([(-600, y_+20), (700, y_-8), (1400, y_+14), (W+600, y_)], 5, uc=(.6, .6)), MUREKKEP, .35) for y_ in (-176, -296)]; sakla(b, 'masa', _masa, 1.); rsayfa(b); k = ('sofra_kucuk', S); ta = s0('A10')
    if k not in SAK: q = donuk_saat(lambda: sofra(ta-1.7, S, cyz=dict(bak=(.5, -.5), gul=.4), ye=1., bos=1), ta-1.7); SAK[k] = [i.withDefaultMipmaps() for i in q.resim()[:1]]+[q.yu[1].makeImageSnapshot().withDefaultMipmaps()]
    x0, y0 = RX-RSZ*W/2, RSY; b.save(); b.tasi(x0, y0); b.olc(RSZ); b.kirp(dik(0, 0, W, H)); b.koy(SAK[k], 0, 0, S); b.restore(); b.kontur(dik(x0, y0, x0+W*RSZ, y0+H*RSZ), 5.1, SEPYA, en=80)
    for i in range(4): latin(b, 430, 1370-60*(i == 3), RMY+78*i, 30, 31+i, 1.)
    latin(b, 560, 1240, RMY+78*4+46, 40, 77, 1., rgb('7c1a1c')); rkat(b, ka, 1.); isik_(b, 900, 40, 620, rgb('ffe7b0'), .42*sm(t, k3+.2, e+.6)); b.restore(); return b, dict(isik=lerp(960, 900, u), doy=.95)
# ---- J04: bir dakika öncesi; kaşıklar gelmemiş
SR = 800, 1140
def _bahcek(b):
    """Perdenin ardı: öğle ışığında bahçe. Çocuk altın bir zeminin önünde değil, bahçeden odaya girer."""
    b.boya(tum(), rgb('6fb3a8'), ton=(0, 150, 0, 540, rgb('e2edcc'))); bulut_(b, 1040, 232, .62, rgb('f6e6c0'), 1., rgb('b98a4a')); dag(b, 175, 486, 46, rgb('86b49c'), rgb('cfe0b4'), 1000, 1., 24); q = dik(700, 566, 1240, 900); b.boya(q, rgb('b9c983'), ton=(0, 566, 0, 740, rgb('93ab66'))); b.kontur(dik(600, 564, 1340, 1000), 3.6, en=80)
    p = egri([(1010, 566, 's'), (1034, 566, 's'), (1052, 640), (1120, 800, 's'), (880, 800, 's'), (980, 650)]); b.boya(p, rgb('efdcae')); b.kontur(p, 3.2, en=50); r = rg(176); [ot_(b, float(x), float(y), .62, r) for x, y in zip(list(r.uniform(900, 985, 7))+list(r.uniform(1062, 1136, 7)), r.uniform(588, 680, 14))]
def salon(b, t, ac, sl):
    from s_a import duvar_
    sakla(b, 'oda', duvar_, 1.15); ic = kemer(800, 1140, 150, 760, .5); b.save(); b.kirp(ic); sakla(b, 'bahcek', _bahcek, 1.4); isik_(b, 985, 420, 420, rgb('fff3cf'), .35); q = dik(780, 706, 1160, 800); b.boya(q, rgb('a8683a')); b.kontur(q, 4); yield
    perde(b, 790, 1150, 140, 742, ZUMRUT, karanfil(SAFRAN, rgb('9cc08a')), sl, ac, 7, t); b.restore(); b.kontur(ic, 5*_L(b), en=70); b.save(); [k_.clipPath(ic, skia.ClipOp.kDifference, True) for k_ in b.k]; kafes_isik(b, 420, 120, 620, 560, .55, .30); b.restore(); yield
def girdi(t, S):
    a, e = s0('J04')-1.9, s0('J05')-.5; op = s0('J04')-.35; b = Tuval(S); u = sm(t, op, op+1.1); gr = sm(t, op+.7, op+2.2); q = max(0, t-op-1.1); b.save(); kamera(b, lerp(960, 975, gr), lerp(540, 470, gr), lerp(1.0, 1.36, sm(t, op-.2, e+.5))); G = salon(b, t, .92*u, .10+.8*u*math.exp(-q*.5)); next(G)
    yu_ = sm(gr, 0, .06)*(1-sm(gr, .94, 1.)); es = .42                                                                               # eşik: bundan sonra perdenin ve kemerin önündedir
    def cocuk():
        b.kat(sm(u, .15, .5)); s = lerp(.40, .53, gr); Yt = lerp(744, 846, gr); xc = lerp(1016, 980, gr); (b.yika(daire(xc+6, Yt+2, 150*s, 20*s), SEPYA, .55, 7) if gr > es else None); kisi(b, xc, Yt-1122*s*.72-76*s+3*abs(math.sin(t*7))*yu_, s, -1, 'musc', dict(bak=(.5, -.35), gul=.25, goz=1.05*goz_kirp(t, 9)), sag=dict(b=(92, 262), a=-.5, p='kalem'), ara=lambda q: tahtaat(q, 136, 222, 1.0, a=.10, golge=False), alt='ayak', yur=yu_, faz=t*7, golge=None); b.restore()
    (cocuk() if u > .15 and gr <= es else None); next(G); (cocuk() if u > .15 and gr > es else None); d = sm(t, op+.5, op+1.3)
    kisi(b, 400, 410+nef(t), .92, 1, 'baba', dict(bak=(lerp(.5, .9, d), lerp(.5, -.05, d)), gul=.1+.5*d, kas=.5*d, goz=lerp(1, 1.1, d)*goz_kirp(t, 2)), egil=-.2*d, sag=dict(b=(110, 500), a=.1), golge=(46, 26, .42, 24)); kisi(b, 1540, 425+nef(t, 1), .88, -1, 'ibr', dict(bak=(lerp(.4, .8, d), lerp(.5, .0, d)), gul=.3, goz=goz_kirp(t, 5)), sag=dict(b=(110, 500), a=.1), golge=(-46, 26, .42, 24)); sini(b, 960, 985, 800, 120); b.restore(); return b, dict(isik=lerp(500, 1000, u), doy=1.)
# ---- J05: çocuğun boyundan: bir dağ doğrulur
def cicekli(b, x, y, k, t=0., sal=1.):
    """Şairin dizesindeki ağaç; burada bahçede, daha kimse ona benzetilmemişken."""
    r = rg(173); C_ = []; b.save(); b.tasi(x, y); b.olc(k); b.tasi(-960, -800)
    for p0, m, p1, w, d, t0 in DAL:
        sw = 3*d*math.sin(t*1.3+d)*sal; q = serit(ornek([(960+p0[0]+sw*.7, 800+p0[1]), (960+m[0]+sw*.85, 800+m[1]), (960+p1[0]+sw, 800+p1[1])], 12), np.linspace(w, w*.66, 12)); b.hat(q, rgb('6e4a38'))
        if d >= 2: C_.append((960+p1[0]+sw, 800+p1[1]))
    for i, (x_, y_) in enumerate(C_):
        for j in range(3 if i % 2 else 2):
            dx, dy, s_ = float(r.normal(0, 26)), float(r.normal(0, 22)), float(r.uniform(16, 28)); bahar(b, x_+dx, y_+dy, s_*1.13, i, rgb('fffaf2') if (i+j) % 4 else rgb('f8dcd4'))
    b.restore()
def _karsi(b):
    """Odanın karşı duvarı: bahçeye açılan pencere, nişte karanfiller."""
    d = dik(-240, -600, W+240, 1400); b.boya(d, rgb('dfe4e0')); b.desen(d, altigen(GOK, rgb('eef0ea'), LAL), 40, -60, 1.35); b.yika(d, SEPYA, .24); k = dik(-240, -430, W+240, -366); b.boya(k, LACIVERT); b.desen(k, bulut(), 0, -428, .74); b.kontur(k, 5, en=80); u = dik(-240, -600, W+240, -430); b.boya(u, rgb('f0dfc0')); b.desen(u, saz(rgb('c98a7a'), rgb('d9b27a')), 0, -520, 1.2, a=.5)
    dis = kemer(214, 826, -300, 676, .5); b.yika(kemer(190, 870, -280, 700, .5), SEPYA, .45, 22); b.boya(dis, LAL); b.desen(dis, nokta(None, 30), 0, 0, 1.3); b.kontur(dis, 6.5, en=80); ic = kemer(276, 764, -226, 636, .5); b.save(); b.kirp(ic); b.boya(ic, rgb('4b9c98'), ton=(0, -226, 0, 520, rgb('d2e8c8'))); bulut_(b, 420, -70, .9, rgb('f6e2b0'), 1., rgb('b98a4a')); bulut_(b, 690, 60, .7, rgb('f6e2b0'), 1., rgb('b98a4a')); dag(b, 174, 430, 60, rgb('7fb09a'), rgb('cfe0b4'), 1000, 1., 24); q = dik(200, 520, 840, 760); b.boya(q, rgb('bcc983'), ton=(0, 520, 0, 700, rgb('93ab66'))); b.kontur(dik(100, 518, 940, 900), 4, en=80); r = rg(41); [ot_(b, float(x), float(y), .8, r) for x, y in zip(r.uniform(270, 770, 16), r.uniform(545, 630, 16))]; cicekli(b, 352, 606, .78); b.restore(); b.kontur(ic, 6.5, en=80); e_ = dik(196, 636, 844, 684); b.boya(e_, SAFRAN); b.kontur(e_, 5, en=80)
    n = kemer(1446, 1690, 70, 480, .5); b.yika(kemer(1430, 1716, 82, 500, .5), SEPYA, .4, 18); b.boya(n, LACIVERT); b.desen(n, bulut(), 0, 0, .9); m = kemer(1478, 1658, 112, 470, .5); b.boya(m, rgb('8a3a30'), ton=(1478, 0, 1658, 0, rgb('c0604a'))); b.kontur(n, 5.5, en=80); b.kontur(m, 5, en=80); v = egri([(1536, 468, 's'), (1524, 420), (1546, 380), (1552, 346), (1546, 330, 's'), (1590, 330, 's'), (1584, 346), (1590, 380), (1612, 420), (1600, 468, 's')]); S_ = [(1568, 334, 1522, 232), (1568, 334, 1568, 206), (1568, 334, 1614, 238)]
    for x0, y0, x1, y1 in S_: b.hat(firca([(x0, y0), ((x0+x1)/2, (y0+y1)/2-6), (x1, y1)], 5), rgb('5f7a44')); [b.boya(egri([(x1, y1+12), (x1+21*math.sin(g-.34), y1-25*math.cos(g-.34)), (x1+21*math.sin(g+.34), y1-25*math.cos(g+.34))]), rgb('e2553f') if h % 2 else rgb('f07a58')) for h, g in enumerate((-1.1, -.55, 0, .55, 1.1))]; b.boya(daire(x1, y1+8, 8, 10), rgb('6f8f4e'))
    b.boya(v, AK); b.save(); b.kirp(v); [b.hat(firca([(1510, y), (1568, y+9), (1626, y)], 5), GOK) for y in (360, 404, 444)]; b.restore(); b.kontur(v, 4.4, en=50); rf = dik(1452, 468, 1684, 492); b.boya(rf, SAFRAN); b.kontur(rf, 4.5, en=70)
    b.boya(yol([(330, 636), (760, 636), (1750, 1400), (900, 1400)], True), rgb('fff0c4'), .16, blur=46)
def petal(b, t, t0, n=22, yuz=None, arka=False):
    """Pencereden odaya dolan birkaç çiçek yaprağı. yuz(t): yüzün yeri; yolu yüzden geçen yapraklar arkada kalır (arka=True yalnız onları çizer)."""
    yer_ = lambda i, t, u: (470+1150*u+60*math.sin(t*1.2+i*2.1), 190+((i*97) % 240)+520*u*u+44*math.sin(t*1.7+i))
    for i in range(n):
        t1 = t0+i*.34; u = (t-t1)/5.2
        if 0 < u < 1:
            if yuz is not None:
                ge = any(math.hypot((p[0]-f[0])/150, (p[1]-f[1])/185) < 1 for p, f in ((yer_(i, t1+5.2*h/40, h/40), yuz(t1+5.2*h/40)) for h in range(41)))
                if ge != arka: continue
            x, y = yer_(i, t, u); a_ = min(1, u*7, (1-u)*5); s_ = .9+((i*37) % 10)*.07; b.save(); b.tasi(x, y); b.don(t*1.5+i*1.3); b.olc(s_*(1 if i % 3 else -1), s_*(.55+.45*abs(math.cos(t*1.9+i)))); q = egri([(-12, 0), (0, -8), (13, 0), (0, 8)]); b.boya(q, rgb('fffaf2') if i % 3 else rgb('f8dcd4'), a_); b.tel(q, rgb('b98a80'), 1.8, .8*a_); b.restore()
def kalkti(t, S):
    """Babası ayağa kalkar, kollarını açar; çocuk koşar. Sarılma: baba eğilir, yanağı sarığa değer, iki kol sırtta kapanır."""
    a = s0('J05')-.5; k = kel('J05', 'ayağa')-.5; e = s1('J05'); b = Tuval(S); r = ln(t, k, k+3.4); rr = r*r*(3-2*r); yu = sm(t, e+1.5, e+3.9); bu = sm(t, e+2.7, e+4.9); til = rr*300; ss = 1.5*math.sin(t*1.5)
    b.save(); ya = sm(t, e+2.3, e+8.6); kamera(b, lerp(lerp(900, 950, rr), 930, ya), lerp(lerp(600, 545, rr), 620, ya), lerp(1.17, 1.02, rr)+.24*ya); levhaj(b, til); isik_(b, 520, 200+til, 720, rgb('fff2c8'), .22+.20*rr); karart(b, .14+.34*bu, rgb('54382f'), [(820, 560, 900, .95)]); s = lerp(1.14, 1.34, rr); on = .55*sal(t, k-.3, k+1.2); y = lerp(585, 318, rr)+118*bu; hx = lerp(1130, 1062, bu)
    b.yika(egri([(hx-420, 1200), (hx-330, y+200), (hx, y-60), (hx+360, y+200), (hx+460, 1200)]), rgb('3a2430'), .30, 60)
    yuz_ = lambda q: (lerp(1130, 1062, sm(q, e+2.7, e+4.9)), lerp(585, 318, sm(q, k, k+3.4))+118*sm(q, e+2.7, e+4.9)+30); petal(b, t, e+1.2, yuz=yuz_, arka=True)     # yüzünün önünden hiçbir yaprak geçmez
    el1 = sm(t, e+.7, e+2.0); sar = sm(t, e+3.5, e+5.0); yk_ = sm(t, k+1, e+2); eg = 1.1*on*(1-rr)+.25*rr+2.3*bu
    yk = sm(yu, 0, .05)*(1-sm(yu, .93, 1.)); cs = lerp(1.10, .78, yu); cx, cy = lerp(520, 850, yu), lerp(720, 648, yu)+5*abs(math.sin(t*5.5))*yk+nef(t, 2)
    sag_, sol_ = KISI['baba']['ten'], KISI['baba']['golge']; yo = y+nef(t)*1.5; son_ = lambda q: (q[0], q[1])
    g1, dk = sm(sar, 0., .36), sm(sar, .40, .72); Lx, Ly = lerp(hx-235*s, cx-6, g1), lerp(yo+498*s, cy+240, g1)   # uzak kolun bileği: açıkken solda; sarılırken el çocuğun arkasında kaybolur, sonra dirsek solundan çıkar
    DX, DY = lerp(cx-40, cx-150, dk), cy+276
    kisi(b, hx, yo, s, -1, 'baba', dict(bak=(lerp(.85, 1.0, rr), lerp(.25, .95, rr)), gul=lerp(lerp(.3, 1.15, yk_), 1.6, bu), huz=lerp(.55*yk_, 1.3, bu), kas=.35*(1-rr)+.15*bu, goz=lerp(lerp(1.05, .85, rr), .06, sm(t, e+4.4, e+5.6))*goz_kirp(t, 2, 4.6)), egil=eg, sag=None, sol=dict(b=((hx-Lx)/s, (Ly-yo)/s+22), a=lerp(.15, .5, sar), p=pz('dur', 'ver', el1, .4)) if sar < .40 else None, alt='ayak', golge=None)
    def kolc():                                                                            # yakın kol: otururken minderin arkasında, sonra çocuğun sırtında
        O = (hx+134*s, yo+(244-22)*s); q0 = (hx-lerp(lerp(70, 110, on), 215, el1)*s, yo+(lerp(500, 455, el1)-22)*s); B = (lerp(q0[0], cx+28, sar), lerp(q0[1], cy+176+ss, sar)); D_ = dirsek(O, B, 195*s, 185*s, -1); B_, ta = yen(b, O, D_, B, 128*s, 66*s, LAL, DB(), .95*s, tohum=7, kol_agzi=rgb('d8c49a')); aci = lerp(lerp(math.pi-.2, math.pi-.30, el1), math.pi+.10, sar); el(b, B_[0]-10*s*math.cos(ta), B_[1]-10*s*math.sin(ta), aci, 1.02*s, pz('dur', 'ver', el1, .1, .04) if sar < .25 else pz('ver', 'dur', sar, .35), -1, sag_, sol_)
    def kolu_():                                                                           # uzak kol: çocuğun solundan dolanıp sırtına gelen ön kol
        v = sm(sar, .60, 1.)
        if v <= 0: return
        D_ = (DX, DY); u_ = (lerp(cx-120, cx-50, v), lerp(cy+290, cy+262-ss, v)); Q = ornek([D_, (D_[0]*.5+u_[0]*.5, D_[1]+lerp(0, 10, v)), u_], 24); b.save(); b.kat(sm(v, 0., .22)); p = serit(Q, np.linspace(96*s*.86, 66*s*.9, 24)); q = daire(D_[0]+6, D_[1], 44*s*.86, 50*s*.86); p = skia.Op(p, q, skia.kUnion_PathOp) or p; kumas(b, p, LAL, DB(), .95*s, kay=D_); kivrim(b, [(D_[0]+10, D_[1]-34), (D_[0]+22, D_[1]), (D_[0]+14, D_[1]+30)], 3.2, a=.7); kq = serit(Q[20:], np.full(4, 66*s*.94)); b.boya(kq, rgb('d8c49a')); b.kontur(kq, 3.4, en=20); el(b, u_[0]-8, u_[1], -.06, 1.0*s, 'dur', 1, sag_, sol_); b.restore()
    if el1 <= 0: kolc()
    if sar >= .40: O_ = (hx-112*s, yo+226*s); D_ = (DX, DY); p = serit(ornek([O_, (lerp(O_[0], D_[0], .6)-26, lerp(O_[1], D_[1], .45)), D_], 24), np.linspace(124*s, 92*s, 24)); kumas(b, p, LAL, DB(), .95*s, kay=O_)      # üst kol çocuğun arkasından geçer
    mn = dik(-200, lerp(905, 1290, rr), W+200, 1700); b.boya(mn, NAR); b.desen(mn, saz(rgb('d9a25a'), LACIVERT), 0, lerp(905, 1290, rr), 1.7); b.kontur(mn, 6, en=90)     # minder
    dt = t-(e+1.66); ka_ = sm(t, e+1.55, e+2.7); hb = lerp(118, 102, sm(t, e+2.6, e+3.6))                                   # oyuncak at: göğsüne bastırmış; koşarken bırakır, at kareden düşer
    if 0 <= dt < 1.: tahtaat(b, 520+1.1*.66*176+46*dt, 720+1.1*(118+.66*102)+1500*dt*dt, .73, a=-.10+2.4*dt, golge=False)
    b.save(); b.tasi(cx, cy); b.olc(cs); b.tasi(0, 118); b.olc(.66); b.tasi(0, -160)
    if dt < 0: tahtaat(b, 176, 262+3*math.sin(t*1.4), 1., a=-.10+.03*math.sin(t*1.4), golge=False)
    sirt(b, 0, 0, 1., AK, alt='ayak', faz=t*5.5, yur=.9*yk, bas_yok=True, kol=(lerp(lerp(140, 300, ka_), 232, sar), lerp(lerp(420, 250, ka_), -34, sar), 'dur', lerp(lerp(-.6, -.45, ka_), -1.25, sar)), kol2=(lerp(-120, -70, ka_), lerp(430, 320, ka_), 'tut', .2)); b.restore()
    if sar > 0: kolu_(); kolc()
    b.save(); b.tasi(cx, cy); b.olc(cs); sirt_bas(b, -.5-.9*rr+.3*yu+2.2*bu); b.restore()
    if el1 > 0 and sar <= 0: kolc()
    petal(b, t, e+1.2, yuz=yuz_); isik_(b, 700, 420, 900, rgb('ffe9b4'), .16*bu); b.restore(); return b, dict(isik=lerp(700, 1150, rr), doy=1.)
def levhaj(b, til): b.save(); b.tasi(0, til); levha(b, 'karsi', _karsi, 2240, 1760, -160, -460, 1.26); b.restore()
# ---- J06-K01: tek plan. Ak giymiş çocuk perdeye yürürken adam olur; aralıkta babası oturuyordur. Sonra perdenin önü boş kalır
from kisi import sirt, sirt_bas
def prd(b, c, D, ac, t, sl, a=1.):
    b.kat(a) if a < 1 else None
    for yn in (1, -1):
        b.save()
        if yn < 0: b.tasi(W, 0); b.olc(-1, 1)
        perde(b, -60, 1010, -60, H+40, c, D, sl, ac, 9, t+(0 if yn > 0 else 1.3), w=6, tohum=7); b.restore()
    b.restore() if a < 1 else None
def buyur(b, t, g, x, Y, k, yr, kol=None):
    """Çocuktan adama: başla gövdenin oranı kayar, ayaklar yerde kalır."""
    h = lerp(.54, .628, g)*k; r, n = lerp(.66, 1., g), lerp(118, 160, g); yh = Y-h*(n+r*950)+7*abs(math.sin(t*6.2))*yr; b.yika(daire(x, Y, 300*h*lerp(.72, 1, g), 34*h), SEPYA, .6, 12); b.save(); b.tasi(x+8*math.sin(t*3.1)*yr, yh+nef(t)); b.olc(h); b.save(); b.tasi(0, n); b.olc(r); b.tasi(0, -160); sirt(b, 0, 0, 1., None, alt='ayak', faz=t*6.2, yur=.8*yr, kol=kol, bas_yok=True); b.restore(); sirt_bas(b, 0.); b.restore()
YUR0 = s0('J06')-1.3
def sonyuru(t, S):
    a, e = YUR0, s1('J06'); w1 = e+1.3; g = sm(t, kel('J06', 'o sabah')-.3, kel('J06', 'gitti')+.5); kz = sm(t, kel('J06', 'beyaz')-.2, e+.9); kl = e+2.4; gr = kl+3.4; du = gr+1.5; sen = kel('K01', 'sen')-.1; yum = sm(t, s0('K02')-3.3, s0('K02')-1.8); b = Tuval(S); b.boya(tum(), MUREKKEP); w = ln(t, a-.3, w1); w_ = w*(1.15-.15*w); k = lerp(1.34, 1., w_); Y = lerp(1136, 1036, w_); yr = 1-sm(t, w1-.3, w1+.1)+.5*sm(t, kl-.9, kl-.6)*(1-sm(t, kl+.1, kl+.5))+sm(t, gr-.1, gr+.2)*(1-sm(t, gr+1.5, gr+1.9)); ic = sm(t, gr, gr+1.4); cag = sm(t, sen, sen+1.5)*(1-yum)
    ak = sm(t, s1('K01')+1.4, KART_AT-.9); z = lerp(1.0, 1.05, sm(t, a, kl))+.07*sm(t, du, s0('K02')); in_ = .64*sm(t, du+.5, s0('K01')+1.1)+.36*ak; z_ = math.exp(lerp(0, math.log(1.90), in_))+.05*ln(t, KART_AT, SONU)     # soru sorulurken düşmüş at görünür, altyazının üstünde kalır
    wz = (1-1/z_)/(1-1/1.90); b.save(); kamera(b, lerp(960, 1282, wz), lerp(lerp(560, 600, sm(t, du, s1('K01')+2)), 936, wz), z*z_); ac = .62*sm(t, kl, kl+1.2)*(1-sm(t, du, du+.7))+.055*cag; q = t-du-.5; sl = .30*math.exp(-max(0., t-a)*.5)+.12+.30*sm(t, kl, kl+.6)+(1.3*math.exp(-max(0, q)*.34)-.30)*sm(q, 0, .5)
    if ac > .004:
        b.boya(dik(200, -60, 1720, 940), rgb('7a3a2c')); isik_(b, 1130, 430, 760, rgb('ffcf86'), .74); b.boya(dik(200, 860, 1720, 940), rgb('5a2422'))
        if t < du+.8: b.yika(birles([koy_(TAHT_(), 1120, 486, -.58, .58), koy_(yol_b(t, 0., 0., 'yasli', False), 1120, 486, -.565, .565)]), rgb('2a1018'), .92, 3.)
    hd = kel('J06', 'sabah')+.1; br = sm(t, hd-.02, hd+.55); kol = (176, 448, pz('tut', 'dur', br, .2), -.5, None, 1-br) if br < 1 else None; x = lerp(960, 800, sm(t, kl-.9, kl+.5)); fig = lambda: buyur(b, t, g, x+120*ic, lerp(Y, 914, ic), k*lerp(1., .90, ic), yr, kol)
    onde = t <= gr+.35; ayak = lambda: (b.save(), b.kirp(dik(300, 926, 1620, 1200)), fig(), b.restore()) if gr+.35 < t < gr+1.45 else None       # ayakları eşikten en son geçer
    if not onde and t < du+.9: fig(); b.yika(dik(200, -60, 1720, 940), MUREKKEP, .45*sm(t, gr+.35, gr+1.5))
    if kz < 1: prd(b, ZUMRUT, karanfil(SAFRAN, rgb('9cc08a')), ac, t, sl)
    if kz > 0: prd(b, LAL, cintemani(LAL), ac, t, sl, kz)
    b.boya(dik(-900, 930, W+900, H+900), NAR); b.desen(dik(-900, 930, W+900, H+900), saz(rgb('d9a25a'), LACIVERT), 0, 940, 1.3); b.yika(dik(-900, 924, W+900, 966), MUREKKEP, .5, 10); b.kontur(dik(-62, -66, W+62, 932), 9, en=80)
    il = max(sm(t, kl, kl+1.2)*(1-sm(t, du, du+.5)), .8*cag); (b.yika(egri([(960-lerp(30, 300, min(1, ac*1.6)), 930), (960+lerp(30, 300, min(1, ac*1.6)), 930), (960+lerp(120, 620, min(1, ac*1.6)), 1160), (960-lerp(120, 620, min(1, ac*1.6)), 1160)]), rgb('ffe2a4'), 0.), isik_(b, 960, 1010, lerp(300, 640, min(1, ac*1.8)), rgb('ffd68a'), .55*il)) if il > 0 else None
    v = ln(t, hd, hd+.42)                          # oyuncak at: elinden kayar, halıda kalır
    if v <= 0: tx, ty = x+(150*.66+34)*.54*k, Y-250*k; fig() if onde else None; tahtaat(b, tx, ty, .52*k, a=.12+.06*math.sin(t*6.2), golge=False)
    else:
        tx0, ty0 = lerp(960, 960, 0)+(150*.66+34)*.54*lerp(1.34, 1., ln(hd, a-.3, w1)), lerp(1136, 1036, ln(hd, a-.3, w1))-250*lerp(1.34, 1., ln(hd, a-.3, w1)); tx, ty = lerp(tx0, 1330, v), lerp(ty0, 1000, v*v)-16*abs(math.sin(min(math.pi, max(0., t-hd-.42)*13)))*math.exp(-max(0., t-hd-.42)*5); al_ = lambda: tahtaat(b, tx, ty, .54, a=lerp(.12, 1.72, v), golge=sm(v, .80, 1.))
        (fig() if onde else ayak()); (al_() if ak <= 0 else kapanis(b, t, tx, ty, ak))
    b.restore(); karart(b, .26*kz*(1-ak), rgb('2a1420'), [(960, 620, 1150, .95)]); return b, dict(isik=960, doy=1.)
# ---- K02: aynı yerde akşam olur. Kuryenin eli düşmüş oyuncak atı doğrultur, yanına yeni bir mektup bırakır; feneri orada kalır
def atg():
    """Oyuncak atın gölgesi: tahtaat'ın dış biçimi, tek parça."""
    if 'atg' not in SAK:
        bc = lambda x0, x1, w0, w1: egri([(x0-w0, 28, 's'), (x0+w0, 28, 's'), (x1+w1, 92), (x1+w1*.6, 98, 's'), (x1-w1, 98, 's'), (x1-w1-1, 90)])
        SAK['atg'] = birles([egri([(-92, 2), (-96, -24), (-78, -44), (-40, -44), (6, -40), (30, -58), (44, -96), (56, -122), (58, -140, 's'), (72, -126), (98, -112), (122, -84), (126, -66), (112, -56), (90, -64), (78, -58), (74, -28), (70, 6), (52, 30), (0, 34), (-60, 32)]), firca([(-86, -24), (-112, -6), (-120, 34), (-112, 62)], 26, uc=(.5, .1), bas=(.5, 1., .9, .2)), firca([(58, -128), (34, -92), (16, -46)], 26, uc=(.5, .3)), egri([(-48, -40), (-44, -62), (-26, -50), (-8, -48), (8, -62), (14, -38)])]+[bc(*q) for q in ((-44, -40, 14, 9), (42, 60, 13, 9), (-66, -76, 15, 10), (52, 42, 14, 10))])
    return SAK['atg']
KURYE = rgb('8a5f3c')                       # filmdeki ulağın rengi: mektupları hep o taşıdı
def _sondur(b, p, a, blur):
    """Gölge düşen yerde altın da söner."""
    if a > 0: b.A.drawPath(p, skia.Paint(AntiAlias=True, Color=skia.ColorSetRGB(*(int(255*(1-a)),)*3), BlendMode=skia.BlendMode.kModulate, MaskFilter=skia.MaskFilter.MakeBlur(skia.kNormal_BlurStyle, blur)))
def kapanis(b, t, tx, ty, ak):
    """Oyuncak at (tx,ty)'de yatıyor. Kol sağdan, fenerin geldiği yandan uzanır."""
    k, m = KART_AT, KART_KAGIT; s = .54; fe = sm(t, k-2.3, k-.8); ti = 1+.03*math.sin(t*9.1)+.02*math.sin(t*14.3+1); kal = sm(t, k-1.02, k-.06); dus = max(0., t-k); a = lerp(1.72, 0, kal)+.07*math.exp(-dus*6)*math.sin(dus*21)*(t > k); x, y = lerp(tx, tx-16, kal), ty-4*kal-34*math.sin(math.pi*kal)
    b.yika(dik(-900, 934, W+900, H+900), rgb('3a1018'), .55*ak)
    g = koy_(atg(), x-196, 930-96*1.02*lerp(.35, 1., kal)+30*(1-kal), 1.02, 1.02, a); b.yika(g, rgb('150c1a'), .70*fe, 5.+1.2*ti); _sondur(b, g, .72*fe, 5.)                                       # perdedeki gölge: küçük at doğrulunca koca bir at olur
    b.yika(egri([(x-30, y+50), (x+40, y+54), (x-150, y-14), (x-250, y-18)]), rgb('150c1a'), .5*fe, 9)
    tahtaat(b, x, y, s, a=a, golge=max(1-sm(kal, 0, .10), sm(kal, .90, 1.)))
    q = sm(t, m-.95, m-.02); bir = sm(t, m+.10, m+1.45); ca, sa = math.cos(a), math.sin(a)
    if t >= m-1.0: lx, ly = lerp(1960, 1478, q), lerp(1000, 1046, q)-26*math.sin(math.pi*q); zarf(b, lx, ly, -.05+.14*(1-q), .66)
    ten = KISI['baba']['ten']; kolu = lambda X, Y, p, a_: yatay(b, X, Y, .72, -1, KURYE, nokta(rgb('a97a50'), 24), rgb('d8c49a'), ten, p, a=a_, tohum=4)
    gi, ck = sm(t, k-1.85, k-1.10), sm(t, k+.14, k+1.38)
    if 0 < gi and ck < 1: gx, gy = x+s*(-6*ca+46*sa), y+s*(-6*sa-46*ca); kolu(gx-34*ca*.4-30*abs(sa)+720*(1-gi)+760*ck, gy+12+60*(1-gi)-46*ck, 'tut', lerp(.02, .50, kal)-.3*ck)
    if t >= m-1.0 and bir < 1: kolu(lx-26+700*bir, ly+8-40*bir, pz('kalem', 'dur', bir, .04, .03), .16-.1*bir)
    if ak > 0: mumlu(b, 1436, 984, 560*ti, rgb('100c22'), .96*ak, .16, .46, rgb('ffdca6'), rgb('a05a48')); isik_(b, 1420, 1006, 300*ti, rgb('ffcf86'), .26*fe)
k_ = kel
PLAN = [('satirb', s0('J03')-1.3, satirb, dict(sure=1.2, erit=1)), ('girdi', s0('J04')-1.9, girdi, dict(sure=1.4, x=900, y=235)), ('kalkti', s0('J05')-.5, kalkti, None), ('sonyuru', YUR0, sonyuru, dict(sure=1.2, erit=1))]
