"""I: Keseden çıkan kâğıt, tek kişilik sofra, boş minder, çarşı; 2014: ekranın başındaki ev ve ertesi gün kapalı kapı."""
from ortak import *
from esya import *
from s_a import zemin, yatay, el_koy, tutulan, perde_sal, KISI, GIY
from s_b import levha
from s_d import _cihoda, kurk
from kisi import sirt, sirt_bas, dirsek
import s_h
ESKI = rgb('e9e1d0'); KOLR = lambda: cintemani(NAR)
# ---- I06: kese. Kimsenin belinde değil artık; kara bir örtünün üstünde, bağı çözük
def _ortuk(b):
    b.boya(tum(), rgb('3f3a40')); d = dik(-100, -100, W+100, H+100); b.desen(d, karanfil(rgb('6a6266'), rgb('565a58')), 0, 30, 2.3, a=.8); b.yika(d, MUREKKEP, .30); [kivrim(b, P, 6, MUREKKEP, .5) for P in ([(-60, 250), (420, 330), (700, 250)], [(1240, 130), (1560, 250), (1980, 190)], [(-60, 900), (500, 980), (980, 940)], [(1300, 860), (1620, 940), (1980, 880)])]; [b.yika(egri(P), MUREKKEP, .35, 30) for P in ([(-60, 260), (420, 350), (700, 260), (420, 440), (-60, 360)], [(1240, 140), (1560, 270), (1980, 200), (1560, 380)])]
def katli(b, x, y, a, s, ac=0.):
    """İkiye katlanmış kâğıt; ac: kapağı aralanır, içindeki kırmızı görünür."""
    b.save(); b.tasi(x, y); b.don(a); b.olc(s); b.save(); b.tasi(8, 12); b.yika(dik(-150, -92, 150, 92, 6), rgb('17131a'), .6, 12); b.restore(); ic = egri([(-150, -90, 's'), (0, -94), (150, -88, 's'), (152, 0), (148, 92, 's'), (0, 94), (-148, 90, 's'), (-152, 0)]); b.boya(ic, rgb('f2e4c4')); b.save(); b.kirp(ic); b.yika(daire(0, 30, 118, 34), NOTC, .30, 10); yazi(b, 'gitme', 0, 58, 104, 1., renk_=NOTC); b.restore(); b.kontur(ic, 5, SEPYA, en=60)
    h = lerp(92, -56, ac); k = egri([(-150, -90, 's'), (0, -94), (150, -88, 's'), (152+14*math.sin(ac*math.pi), (h-90)/2), (148+20*math.sin(ac*math.pi), h, 's'), (0, h+4), (-148-20*math.sin(ac*math.pi), h, 's'), (-152-14*math.sin(ac*math.pi), (h-90)/2)]); b.boya(k, kar(rgb('e9d8b2'), rgb('c9b48a'), .7*ac)); b.save(); b.kirp(k); b.yika(dik(-160, h-26, 160, h+10), SEPYA, .35, 8); (b.yika(daire(0, 20, 100, 26), NOTC, .22*(1-ac), 12) if ac < 1 else None); b.restore(); b.kontur(k, 5, SEPYA, en=60); b.restore()
def kese6(t, S):
    """Bir el ağzını açar, içinden katlı kâğıdı alır, örtünün üstüne bırakır. Kâğıt kendiliğinden aralanır."""
    a = s0('I06'); k = kel('I06', 'bir kâğıt'); o = kel('I06', 'Okun'); e = s1('I06'); b = Tuval(S); gel = sm(t, a-.9, a+.1); al = sm(t, a+.5, k-.05); cek = sm(t, k-.05, o-.35); bir = sm(t, o-.3, o+.1); gi = sm(t, o+.15, o+1.1); ara = .92*sm(t, o+.35, e+.5); b.save(); kamera(b, lerp(820, 1010, sm(t, k-.6, e+.4)), 545, lerp(1.06, 1.24, sm(t, a-2.4, e+1.2))); sakla(b, 'ortuk', _ortuk, 1.25)
    KX, KY = 690, 380; kese_(b, KX, KY, 1.75, lerp(.12, 1., al)*(1-.35*gi), 0., 0.); [b.hat(firca(P, 11, uc=(.9, .5), us=.1), HARDAL) for P in ([(KX-60, KY+40), (KX-210, KY+20), (KX-270, KY+130), (KX-190, KY+210)], [(KX+60, KY+40), (KX+150, KY-60), (KX+110, KY-170)])]
    px, py = lerp(KX+6, 1230, cek), lerp(KY+110, 560, cek)-130*math.sin(cek*math.pi); g = .62+.38*cek; ic = 1-sm(cek, .06, .30)
    if t > a+.3:
        b.save(); (b.kirp(dik(-200, -200, W+200, KY+18)) if cek < .02 else None); katli(b, px, lerp(py-150*al, py, min(1, cek*3)) if cek < .34 else py, lerp(1.52, .07, cek), lerp(.52, 1.18, cek), ara); b.restore()
    hx, hy = lerp(lerp(1500, KX+70, gel), px+lerp(30, 150, cek), cek), lerp(lerp(-160, KY-96, gel), py-lerp(80, 30, cek), cek); hx, hy = hx+620*gi, hy-420*gi
    if gi < 1 and gel > 0: b.save(); b.tasi(hx, hy); b.olc(-1.75, 1.75); b.don(-.55+.35*cek); yen(b, (-560, -60), (-330, -40), (-96, 2), 168, 82, rgb('6f6a72'), None, .95, tohum=12, kol_agzi=rgb('a59c8e')); el(b, -104, 0, .10, 1.05, 'kalem', 1, KISI['gor']['ten']); b.restore()
    isik_(b, 1150, 420, 760, rgb('fff0cf'), .20); karart(b, .42, rgb('1c1824'), [(lerp(760, 1120, sm(t, k-.6, e)), 540, 900, .95)]); b.restore(); return b, dict(isik=960, doy=.10, yerel=(lerp(1400, 1235, sm(t, k, e+.4)), 590, 330, 210, lerp(.1, .95, sm(ara, .3, .9)), 1))
# ---- I07-I08: oğlunun kâğıdı okuduğu kadrajın aynısı; bu kez babanın arkasındayız. Yüzü görünmez
def sirtbaba(b, x, y, s, t, egil=0., dus=0.):
    """Arkadan yaşlı padişah: kürk, kırmızı kaftan, sorguçlu kavuk."""
    b.save(); b.tasi(x, y+10*dus); b.olc(s); sirt(b, 0, 0, 1., NAR, ESKI, LAL, alt='yok', D=KOLR(), ten=KISI['babay']['ten'], egil=egil, bas_yok=True); L = _L(b); p = egri([(-84, 48), (-112, 96), (-206, 196), (-252, 330), (-256, 560, 's'), (256, 560, 's'), (252, 330), (206, 196), (112, 96), (84, 48), (0, 70)]); b.boya(p, rgb('7a5a40')); b.save(); b.kirp(p); r = rg(33)
    for i in range(230): u, v = float(r.uniform(-258, 258)), float(r.uniform(50, 560)); b.hat(firca([(u, v), (u+.05*u+float(r.uniform(-8, 8)), v+26)], 4.5, uc=(.8, .05)), rgb('3c2a1e') if i % 3 else rgb('b08a64'), .6)
    b.yika(egri([(-84, 40), (84, 40), (110, 110), (0, 140), (-110, 110)]), MUREKKEP, .35, 12); b.restore(); kp_ = lambda: (b.boya(p, rgb('7a5a40')), b.save(), b.kirp(p), [b.hat(firca([(u, 50+abs(u)*-.1+8*(i % 3)), (u*1.06, 80+8*(i % 3))], 5, uc=(.8, .05)), rgb('3c2a1e') if i % 3 else rgb('b08a64'), .7) for i, u in enumerate(range(-100, 104, 5))], b.restore()); b.kontur(p, 5*L, en=110); b.save(); b.tasi(0, 8*dus); tu = firca([(34, -236), (64, -330), (40, -420)], 30, bas=(.25, 1., .06)); b.save(); b.don(egil*.1); b.hat(tu, MUREKKEP); b.restore(); sirt_bas(b, egil, ESKI, LAL, KISI['babay']['ten'], sac=rgb('6f675e')); b.restore(); [b.hat(firca([(u, -58), (u*.99, 0), (u*.95, 74)], 4, uc=(.5, .3)), rgb('474039') if i % 3 else rgb('948b80'), .7) for i, u in enumerate(range(-64, 68, 8))]; yk2 = egri([(-96, 46), (0, 72), (96, 46), (150, 130), (0, 190), (-150, 130)]); b.save(); b.kirp(p); b.boya(yk2, rgb('7a5a40'), blur=5); [b.hat(firca([(float(u), float(v)), (float(u)*1.05, float(v)+26)], 4.5, uc=(.8, .05)), rgb('3c2a1e') if i % 3 else rgb('b08a64'), .6) for i, (u, v) in enumerate(zip(r.uniform(-110, 110, 90), r.uniform(52, 130, 90)))]; b.restore(); b.hat(firca([(-84, 48), (0, 70), (84, 48)], 5*L, uc=(.8, .8)), MUREKKEP); b.restore()
def _okuoda(b):
    b.boya(tum(), rgb('7a5a56')); d = dik(-100, -100, W+100, H+100); b.desen(d, cintemani(rgb('7a5a56'), rgb('9a7a66')), 0, 0, 1.9); b.yika(d, MUREKKEP, .35); [b.yika(dik(x-26, -100, x+26, H+100), MUREKKEP, .45, 22) for x in (250, 900, 1560)]; z = dik(-100, 880, W+100, H+100); b.boya(z, rgb('6a3a38')); b.desen(z, saz(rgb('a8834e'), LACIVERT), 0, 880, 1.5); b.kontur(dik(-120, 876, W+120, H+200), 5, en=90)
def babaokur(t, S):
    a = kel('I07', 'Babası')-.3; o = kel('I07', 'okumuş'); y = kel('I07', 'Yüzü'); d = kel('I08', 'Demek'); g = kel('I08', 'O yine'); e = s1('I08'); b = Tuval(S); ac = yay_(ln(t, a+.1, o+.15), .6) if t > a+.1 else 0.; f = 1+.04*math.sin(t*9)+.03*math.sin(t*23); pu = sm(t, y-.2, e+1.8); ind = sm(t, g+.1, e+1.9); tr = (1.6*math.sin(t*23)+1.1*math.sin(t*31))*sm(t, o, d)
    b.save(); kamera(b, lerp(960, 1020, pu), lerp(540, 520, pu)+70*ind, lerp(1.0, 1.24, pu)); sakla(b, 'okuoda', _okuoda, 1.25); karart(b, .58, rgb('231c2a'), [(1560, 560, 1250*f, .95)]); mum(b, 1730, 900, 2.0, .35, t); isik_(b, 1730, 730, 520*f, a=.45); nx, ny = 1130, 520+230*ind+tr; notk(b, nx, ny, 900, 590, .02+.05*ind, 1., 1., False, max(.06, ac))
    if ac < .97: yy = ny-295+590*min(1, ac); q = dik(nx-466, yy-22, nx+466, yy+26, 20); b.boya(q, rgb('e2cfa4')); b.yika(dik(nx-466, yy+4, nx+466, yy+30), SEPYA, .45, 7); b.kontur(q, 4, en=80)
    xx, yh = nx+452, ny-190+lerp(0, 330, min(1, ac)); b.save(); b.tasi(xx, yh); b.olc(-1.75, 1.75); yen(b, (-420, 430), (-250, 210), (-90, 8), 170, 84, NAR, KOLR(), .95, tohum=4, kol_agzi=rgb('8a7a5c')); el(b, -98, 4, -.30, 1.05, 'kalem', 1, KISI['babay']['ten']); b.restore()
    sirtbaba(b, 430, 560+nef(t*.8)*2.2+26*ind, 1.95, t, .5+.5*sm(t, o-.3, o+.6)+1.1*ind, ind); b.yika(egri([(-200, -200), (300, -200), (240, 500), (330, 1300), (-200, 1300)]), rgb('1c1224'), .55, 90); b.restore(); z_ = lerp(1., 1.24, pu); return b, dict(isik=1560, doy=.10, yerel=(960+(nx-lerp(960, 1020, pu))*z_, 540+(ny+10-lerp(540, 520, pu)-70*ind)*z_, 520*z_, 300*z_, .95, 1))
# ---- sessizlik: 1526'nın sofrası, aynı kadraj. İki yer boş. Kâğıt üçüncü kaşığın yanında
def teksofra(t, S):
    a = s1('I08')+1.9; e = s0('H01')-1.1; k = a+1.5; b = Tuval(S); u = sm(t, k, e+.3); z = lerp(3.0, 1.0, u); b.save(); kamera(b, lerp(1235, 960, u), lerp(950, 540, u), z); zemin(b, t, .03, .16)
    ic = sm(t, a+.3, a+1.3); sini(b, 960, 975, 800, 130); kase(b, 930, 915, 1.05); [(b.yika(firca([(x-90, y+6), (x, y+18), (x+80, y+20)], 22, uc=(.4, .2)), SEPYA, .5, 8), kasik(b, x, y, r, 1.05)) for x, y, r in ((520, 952, math.pi+.05), (1470, 958, .12))]
    b.yika(firca([(1060, 1002), (1180, 1030), (1290, 1030)], 34, uc=(.4, .2)), SEPYA, .5, 9); kasik(b, 1250, 1000, math.pi+.10, 1.1); hx = lerp(1180, 1340, ic)
    katli(b, hx, 932-26*(1-ic), .06, .42, .92)
    gi = sm(t, a+1.0, a+2.0)
    if gi < 1: b.save(); b.tasi(hx+20-330*gi, 950-26*(1-ic)+60*gi); b.olc(.66); yen(b, (-620, 170), (-360, 110), (-96, 2), 168, 82, NAR, KOLR(), .95, tohum=6, kol_agzi=rgb('8a7a5c')); el(b, -104, 0, -.04, 1.05, 'uzat', 1, KISI['babay']['ten']); b.restore()
    sirtbaba(b, 560, 560+nef(t*.8)*1.2, .98, t, 1.0, .6); b.restore(); karart(b, .30, rgb('231c2a'), [(lerp(960, 1060, u), 560, 1100, .9)]); fx, fy = 960+(1340-lerp(1235, 960, u))*z, 540+(938-lerp(950, 540, u))*z; return b, dict(isik=700, doy=.08, yerel=(fx, fy, 130*z, 80*z, .95, 1))
# ---- I10: omzuna attığı kol, yerinde kimse yok
def bosyer(t, S):
    a, k, e = s0('I10')-1.1, kel('I10', 'Cihangir'), s1('I10'); b = Tuval(S); d = sm(t, k+.3, e+.9); f = 1+.03*math.sin(t*9)+.02*math.sin(t*21); b.save(); kamera(b, lerp(930, 985, sm(t, a, e+1.5)), lerp(520, 545, sm(t, a, e+1.5)), lerp(1.34, 1.14, sm(t, a, e+1.8))); sakla(b, 'cihoda', _cihoda, 1.35); bx, by = 700, 394+10*d+nef(t*.8)*1.5; cx, cy = 1174, 508
    b.yika(egri([(cx-150, 905), (cx-60, 800), (cx+80, 786), (cx+220, 830), (cx+250, 905), (cx+60, 960)]), MUREKKEP, .42, 24); [kivrim(b, P, 4, a=.6) for P in ([(cx-120, 880), (cx-20, 842), (cx+60, 850)], [(cx+40, 838), (cx+130, 850), (cx+210, 892)])]                # minderde kalan iz
    kisi(b, bx, by, 1.30, 1, 'babae', dict(bak=(lerp(.95, .45, d), lerp(.55, .95, d)), gul=-1.1-.3*d, kas=-.3, huz=1.3+.5*d, goz=lerp(.82, .24, d)*goz_kirp(t, 2, 5.2)), egil=.55+.75*d, alt='bagdas', golge=(-46, 24, .42, 26))
    hx, hy = lerp(cx+150, cx+40, d), lerp(cy+226, 862, d)+2*math.sin(t*1.4); p = serit(ornek([(bx+150, by+270), (lerp(bx+330, bx+300, d), by+250+60*d), (hx-70, hy-18)], 24), np.linspace(150, 104, 24)); kumas(b, p, NAR, cintemani(NAR), .95, kay=(bx+150, by+270)); b.save(); b.tasi(hx-40, hy-6); b.olc(1.24); el(b, -40, 0, lerp(.42, .16, d), 1.05, 'dur', 1, KISI['babay']['ten']); b.restore(); kurk(b, bx, by+(128-150)*1.3, 1.30)
    isik_(b, 420, 1060, 760*f, rgb('ffb870'), .22); b.restore(); karart(b, .42, rgb('242030'), [(860, 640, 1000*f, .9)]); return b, dict(isik=700, doy=.08)
# ---- I02: çarşı. Ekmek hep başının üstünden geçer
KISI['emek'] = dict(KISI['kapici'], sakal='kisa', sac=rgb('d9d3c6'), tel=rgb('9a9184'), renk=rgb('8a7a6a'), burun=11, en=-9, yas=1.1, zayif=.7, kk=1.2); GIY['emek'] = (rgb('8a7f78'), None, KUM, None, rgb('5d5346'))
KISI['firin'] = dict(KISI['kapici'], sakal='yok', biyik=1.4, sac=rgb('3a2618'), tel=MUREKKEP, renk=rgb('b9a88c'), burun=6, en=17, cu=9, kk=1.4); GIY['firin'] = (rgb('c9b48c'), None, AK, None, rgb('8a5a3a'))
def somun(b, x, y, s=1., a=0.):
    """Yuvarlak, çentikli ekmek."""
    b.save(); b.tasi(x, y); b.don(a); b.olc(s); p = egri([(-78, 10), (-70, -22), (-34, -42), (20, -44), (64, -26), (80, 8), (60, 30), (0, 36), (-60, 30)]); b.boya(p, rgb('d99a52'), ton=(0, -44, 0, 36, rgb('b87434'))); b.save(); b.kirp(p); [b.hat(firca([(u, -40), (u+14, -14), (u+6, 14)], 8, uc=(.3, .2)), rgb('f2cf92')) for u in (-46, -14, 18, 48)]; b.restore(); b.kontur(p, 5, en=44); b.restore()
def _carsi(b):
    b.boya(tum(), rgb('c9b694')); r = rg(401)
    for y in range(-80, 760, 92):
        for x in range(-160+(y//92 % 2)*96, 2080, 192): q = egri([(x, y, 's'), (x+186, y-2, 's'), (x+188, y+86, 's'), (x+2, y+88, 's')]); b.boya(q, kar(rgb('d3c19d'), rgb('b8a27c'), float(r.random()))); b.tel(q, MUREKKEP, 3, .35)
    k = kemer(980, 1900, 60, 820, .30); b.boya(k, rgb('4a3a34')); b.save(); b.kirp(k); f = kemer(1560, 1840, 300, 620, .6); b.boya(f, rgb('e08a3c'), ton=('r', 1700, 560, 190, rgb('ffd27a'))); b.kontur(f, 7, en=60); [b.boya(dik(1000, y, 1540, y+16), rgb('7a5238')) for y in (300, 470)]; [somun(b, 1060+130*i, y-26, .72) for y in (300, 470) for i in range(4)]; b.restore(); b.kontur(k, 8, en=90)
    t_ = egri([(930, 40, 's'), (1960, 30, 's'), (1990, 190, 's'), (900, 200, 's')]); b.boya(t_, rgb('a8553c')); b.save(); b.kirp(t_); [b.boya(dik(930+150*i, 0, 1005+150*i, 210), rgb('e6d2a6')) for i in range(8)]; b.yika(dik(900, 150, 2000, 210), SEPYA, .4, 12); b.restore(); b.kontur(t_, 6, en=90)
def carsi(t, S):
    """Adam parasını uzatmış bekler. Ekmekler iki yandan, başının üstünden, hep başkasına gider; gün akşam olur."""
    a, e = s0('I02')-1.2, kel('I02', 'Evinin')-.2; u = ln(t, a, e); b = Tuval(S); b.save(); kamera(b, lerp(930, 860, sm(u)), lerp(540, 520, sm(u)), lerp(1.0, 1.16, sm(u))); sakla(b, 'carsi', _carsi, 1.2); q = (t-a)*1.28; n = int(q)
    bk = lambda i: (-.95 if i % 2 else .95)
    kisi(b, 1420, 372+nef(t, 2), 1.06, -1, 'firin', dict(bak=(.55+.3*math.sin(t*4), -.25), gul=.1, goz=goz_kirp(t, 6)), egil=.1, sag=dict(b=(240+40*math.sin(q*math.pi*2), 190-50*abs(math.sin(q*math.pi))), a=-.35, p='ver'), golge=(-36, 20, .4, 22))
    tz = egri([(990, 800, 's'), (2000, 800, 's'), (2000, 1200, 's'), (970, 1200, 's')]); b.boya(tz, rgb('8a5a38')); b.kontur(tz, 7, en=90); [kivrim(b, [(1000, 860+70*i), (1500, 870+70*i), (1980, 858+70*i)], 4, a=.5) for i in range(5)]; kl = max(0, 7-n-1); [somun(b, 1180+(i % 4)*190, 782-50*(i//4), 1.05) for i in range(kl)]
    bas = -.18+.5*math.sin(q*math.pi*2+.6); kisi(b, 760, 520+nef(t)*1.1, 1.26, 1, 'emek', dict(bak=(.45+.45*math.sin(q*math.pi*2), -.75+.9*sm(u, .72, 1.)), huz=.7+.7*u, gul=-.25-.7*u, kas=-.15, goz=goz_kirp(t, 3)), egil=.15+.9*sm(u, .6, 1.), sag=dict(b=(232, lerp(330, 400, sm(u, .6, 1.))), a=-.30, p='ver', e=lambda c: [(c.altin(daire(60+20*i, -2+5*(i % 2), 10)), c.kontur(daire(60+20*i, -2+5*(i % 2), 10), 2.2)) for i in range(2)]), golge=(-34, 24, .42, 24))
    sp = egri([(470, 1010, 's'), (700, 1000, 's'), (676, 1180, 's'), (500, 1180, 's')]); b.boya(sp, rgb('b98a4e')); [b.hat(firca([(476+4*i, 1030+34*i), (690-4*i, 1022+34*i)], 7, uc=(1, 1), us=.1), rgb('7a5630')) for i in range(4)]; b.kontur(sp, 6, en=60); b.kontur(firca([(486, 1008), (590, 880), (690, 1002)], 9, uc=(1, 1), us=.05), 3, en=40)
    for j in range(n+1):                                                                     # her ekmek: fırıncının elinden, başın üstünden, soldaki ele
        w = q-j
        if not 0 <= w < 1.9: continue
        ta = sm(w, .05, 1.05); gi = sm(w, 1.05, 1.9); x, y = lerp(1128, 250, ta)-620*gi, lerp(452, 340, ta)-300*math.sin(ta*math.pi)+40*gi; c_ = [rgb('6a7a86'), rgb('7a8a6a'), rgb('8a6a5c'), rgb('9a8a5c')][j % 4]; al = sm(w, .55, 1.0)
        yatay(b, lerp(-300, x+30, al) if w < 1.02 else x+30, y+34+30*(1-al), 1.35, 1, c_, None, KUM, kar(KISI['asker']['ten'], rgb('a8744c'), .3*(j % 3)), 'ver', a=-.06, tohum=20+j); somun(b, x, y, 1.02, .15*math.sin(j*2.))
    b.restore(); b.yika(tum(), rgb('3a3450'), .46*sm(u, .45, 1.)); return b, dict(isik=lerp(1500, 900, u), doy=lerp(.34, .16, u))
# ---- I02 sonu: onun kesesi boş
def boskese(t, S):
    a = kel('I02', 'Evinin')-.2; k = kel('I02', 'yıllarca'); e = s1('I02'); b = Tuval(S); b.save(); kamera(b, 960, lerp(520, 560, sm(t, a, e+1)), lerp(1.0, 1.10, sm(t, a, e+1.4))); sakla(b, 'kucukm', s_h._kucukm, 1.45); don_ = sm(t, a+.5, k+.1); sl = math.sin((t-k)*17)*sal(t, k+.15, k+1.0)*9; X, Y = 960+sl, 360
    sini(b, 960, 1000, 900, 150); b.save(); b.tasi(X, Y+70); b.don(math.pi*.98*don_); b.tasi(0, -110); kese_(b, 0, 0, 1.45, lerp(0., 1., don_), 0., 0., rgb('5d4a66')); b.restore()
    for yn, x0 in ((1, X-112), (-1, X+112)): b.save(); b.tasi(x0, Y+30+20*don_); b.olc(1.85*yn, 1.85); yen(b, (-480, 260), (-290, 150), (-96, 2), 160, 78, MOR, None, .95, tohum=14+yn, kol_agzi=KULRENGI); el(b, -102, 0, lerp(-.35, -.05, don_), .98, 'kalem', 1, KISI['anney']['ten']); b.restore()
    v = t-k-.95                                                                              # tek bir iplik düşer
    if v > 0: y_ = min(900, 560+70*v+210*v*v); b.hat(firca([(X-14+16*math.sin(v*5), y_), (X+4, y_+16+6*math.cos(v*5)), (X+22+12*math.sin(v*5), y_+4)], 5, uc=(.6, .2)), HARDAL)
    b.restore(); karart(b, .36, rgb('2a2434'), [(960, 560, 1000, .9)]); return b, dict(isik=960, doy=.16)
# ---- I11: 2014, bir oturma odası. Sırtları bize dönük; ekranda yalnız bizim kırmızı perdemiz
def bas14(b, tur, sac, T, D=None, egil=0.):
    """Arkadan baş; merkezi (0,0). tur: kisa, kir, topuz, uzun, daginik, ortu, bere, at."""
    L = _L(b); tl = kar(sac, MUREKKEP, .45); pr = kar(sac, AK, .28); b.save(); b.don(egil)
    for i in (-1, 1): q = egri([(i*68, -16), (i*88, -24), (i*88, 12), (i*70, 24)]); (b.boya(q, T), b.kontur(q, 3.4*L)) if tur not in ('ortu', 'uzun', 'bere') else None
    bn = egri([(-46, 40), (46, 40), (48, 130), (60, 170), (-60, 170), (-48, 130)]); b.boya(bn, T); b.yika(bn, rgb('a8684a'), .45, 6); b.kontur(bn, 3.8*L)
    if tur in ('kisa', 'kir', 'daginik', 'at', 'topuz'):
        ks = egri([(-74, -40), (-60, -96), (0, -116), (60, -96), (74, -40), (70, 34), (42, 88), (0, 98), (-42, 88), (-70, 34)]); b.boya(ks, T); b.yika(ks, rgb('a8684a'), .25, 8); b.kontur(ks, 3.8*L); al = 56 if tur in ('kisa', 'kir') else 78
        h = egri([(-80, -36), (-66, -104), (0, -130), (66, -104), (80, -36), (76, 24), (50, al), (0, al+10), (-50, al), (-76, 24)]); b.boya(h, sac); b.kontur(h, 4*L); b.save(); b.kirp(h); r = rg(61, len(tur))
        for i in range(44): a = float(r.uniform(0, 6.28)); q = float(r.uniform(.15, 1.)); x0, y0 = 8+66*q*math.cos(a)*.35, -58+60*q*math.sin(a)*.35; b.hat(firca([(x0, y0), (x0+34*math.cos(a), y0+34*math.sin(a)+6), (x0+70*math.cos(a), y0+70*math.sin(a)+26)], 4.5, uc=(.3, .1)), tl if i % 3 else pr, .7)
        if tur == 'kir': b.boya(daire(6, -62, 30, 24), T, .85, 6)
        b.restore()
        if tur == 'daginik': [b.hat(firca([(62*math.cos(a), -46+70*math.sin(a)), (80*math.cos(a)+6, -50+92*math.sin(a)), (88*math.cos(a)+14*(-1)**i, -52+(106+8*(i % 3))*math.sin(a))], 17, uc=(1, .06)), sac) for i, a in enumerate(np.linspace(-2.95, -.2, 13))]; [b.hat(firca([(u, 70), (u+4*(-1)**i, 92), (u-3*(-1)**i, 108+5*(i % 3))], 13, uc=(1, .08)), sac) for i, u in enumerate(range(-44, 50, 15))]
        if tur == 'topuz': tp = egri([(-48, -58), (-38, -100), (0, -116), (38, -100), (48, -58), (34, -22), (0, -12), (-34, -22)]); b.boya(tp, kar(sac, AK, .08)); [kivrim(b, P, 4, tl, .9) for P in ([(-36, -52), (-6, -96), (36, -66)], [(-30, -34), (10, -74), (40, -48)], [(-10, -20), (-20, -62), (14, -84)], [(-38, 50), (-16, 10), (-10, -14)], [(38, 50), (18, 10), (10, -14)], [(0, 70), (0, 30), (0, -10)])]; b.kontur(tp, 4*L)
        if tur == 'at': kq = egri([(-22, 0), (0, -14), (22, 0), (34, 90), (20, 190), (0, 214), (-20, 190), (-34, 90)]); b.boya(kq, sac); [kivrim(b, [(u, 0), (u*1.5, 90), (u*.8, 196)], 3.6, tl, .8) for u in (-14, -5, 5, 14)]; b.kontur(kq, 4*L); b.hat(firca([(-20, 4), (0, 10), (20, 4)], 14, uc=(1, 1), us=.1), NAR)
    elif tur == 'uzun': h = egri([(-82, -36), (-68, -106), (0, -132), (68, -106), (82, -36), (96, 90), (116, 214), (72, 286), (0, 300), (-72, 286), (-116, 214), (-96, 90)]); b.boya(h, sac); b.save(); b.kirp(h); [kivrim(b, [(u*.35, -118), (u*.95, 20), (u*1.25, 290)], 4, tl if i % 3 else pr, .75) for i, u in enumerate(range(-84, 90, 13))]; b.restore(); b.kontur(h, 4.4*L)
    elif tur == 'ortu':
        h = egri([(-90, -22), (-78, -98), (0, -130), (78, -98), (90, -22), (82, 52), (74, 96), (136, 156), (120, 214), (0, 262), (-120, 214), (-136, 156), (-74, 96), (-82, 52)]); b.boya(h, sac); (b.desen(h, D, -150, -140, .62) if D else None); b.save(); b.kirp(h); b.yika(egri([(-92, 62), (0, 92), (92, 62), (110, 120), (0, 138), (-110, 120)]), MUREKKEP, .45, 12); [kivrim(b, P, 4.4, a=.7) for P in ([(-80, 70), (-30, 104), (0, 150)], [(80, 70), (30, 104), (0, 150)], [(-72, 92), (-60, 140), (-30, 232)], [(72, 92), (60, 140), (30, 232)], [(-86, -10), (-40, 50), (-50, 92)], [(86, -10), (40, 50), (50, 92)])]; b.restore(); b.kontur(h, 4.6*L); kn = ornek([(-134, 160), (-118, 214), (0, 262), (118, 214), (134, 160)], 17); [(b.boya(daire(float(q[0]), float(q[1])+5, 7.5), AK), b.kontur(daire(float(q[0]), float(q[1])+5, 7.5), 2.2*L, en=16)) for q in kn]
    elif tur == 'bere':
        ks = egri([(-70, -20), (70, -20), (66, 40), (40, 88), (0, 98), (-40, 88), (-66, 40)]); b.boya(ks, sac); [kivrim(b, [(u, -10), (u*.9, 50), (u*.6, 92)], 4, tl, .7) for u in range(-56, 62, 14)]; b.kontur(ks, 3.8*L); q = egri([(-88, -10, 's'), (-84, -80), (-46, -128), (0, -140), (46, -128), (84, -80), (88, -10, 's'), (0, 6)]); c = D or LACIVERT; b.boya(q, c); [kivrim(b, [(u*.3, -134), (u, -60), (u*1.05, -6)], 4, kar(c, MUREKKEP, .5), .8) for u in range(-78, 84, 13)]; b.kontur(q, 4.4*L); k = egri([(-92, -34), (0, -16), (92, -34), (92, 8), (0, 26), (-92, 8)]); b.boya(k, kar(c, AK, .15)); b.kontur(k, 4.2*L)
    b.restore()
def govde14(b, c, giysi, D=None, T=None):
    """Arkadan omuzlar. giysi: hirka, kapson, yelek, palto, mont, atki."""
    L = _L(b); g = egri([(-50, 138), (-120, 168), (-196, 214), (-232, 330), (-240, 620, 's'), (240, 620, 's'), (232, 330), (196, 214), (120, 168), (50, 138)]); b.boya(g, c); (b.desen(g, D, -240, 130, 1.1) if D else None); b.save(); b.kirp(g); b.yika(egri([(-250, 200), (-190, 220), (-170, 420), (-190, 640), (-260, 640)]), MUREKKEP, .35, 20); b.yika(egri([(-70, 130), (0, 190), (70, 130), (120, 190), (0, 250), (-120, 190)]), MUREKKEP, .30, 14)
    [kivrim(b, P, 4, a=.55) for P in ([(-176, 260), (-150, 380), (-160, 560)], [(176, 260), (150, 380), (160, 560)], [(0, 250), (4, 400), (0, 600)] if giysi in ('palto', 'hirka') else [(-60, 300), (-50, 420), (-56, 560)])]
    if giysi == 'mont': [kivrim(b, [(-240, 250+66*i), (0, 268+66*i), (240, 250+66*i)], 6, a=.8) for i in range(6)]
    b.restore(); b.kontur(g, 5*L, en=90)
    if giysi == 'kapson': k = egri([(-104, 146), (-62, 112), (0, 104), (62, 112), (104, 146), (96, 236), (46, 288), (0, 300), (-46, 288), (-96, 236)]); b.boya(k, kar(c, AK, .07)); b.yika(egri([(-60, 120), (0, 110), (60, 120), (70, 160), (0, 184), (-70, 160)]), MUREKKEP, .55, 8); kivrim(b, [(0, 184), (3, 240), (0, 296)], 4, a=.6); b.kontur(k, 4.6*L)
    if giysi in ('hirka', 'palto', 'yelek', 'mont'): k = egri([(-66, 128), (0, 146), (66, 128), (84, 172), (0, 204), (-84, 172)]); b.boya(k, kar(c, AK if giysi == 'hirka' else MUREKKEP, .18)); b.kontur(k, 4.2*L)
    if giysi == 'atki': k = egri([(-78, 84), (0, 108), (78, 84), (100, 150), (60, 196), (0, 206), (-60, 196), (-100, 150)]); b.boya(k, D and NAR or NAR); [kivrim(b, [(-90, 110+22*i), (0, 132+22*i), (90, 110+22*i)], 4, a=.7) for i in range(4)]; b.kontur(k, 4.6*L)
def kisi14(b, x, y, s, tur, sac, c, giysi, T=None, D=None, Db=None, egil=0., yat=0.):
    T = T or rgb('eabf98'); b.save(); b.tasi(x, y); b.don(yat); b.olc(s); govde14(b, c, giysi, D); bas14(b, tur, sac, T, Db, egil); b.restore()
TV = (640, 196, 1280, 560)                                                                # ekranın yeri; ertesi gün aynı yerde kapı durur
def _odada(b):
    """Gece, kış, bir apartman dairesi. Duvarda vitrinli ünite, ekranın altında dantel."""
    b.boya(tum(), rgb('c9b291')); d = dik(-200, -200, W+200, 700); b.desen(d, karanfil(rgb('b89a78'), rgb('b39a7a')), 0, 0, .8, a=.55); b.yika(d, SEPYA, .15)
    u = dik(420, 20, 1500, 706, 6); b.boya(u, rgb('6e452c')); [b.boya(q, rgb('4a2e20')) for q in (dik(446, 48, 606, 560), dik(1314, 48, 1474, 560), dik(626, 48, 1294, 160), dik(626, 176, 1294, 584))]; b.kontur(u, 6, en=90); [b.kontur(q, 4, en=60) for q in (dik(446, 48, 606, 560), dik(1314, 48, 1474, 560), dik(626, 48, 1294, 160), dik(626, 176, 1294, 584))]
    for x0 in (446, 1314):
        for y in (176, 304, 432): b.boya(dik(x0, y, x0+160, y+9), rgb('8a5a3a'))
        for i in range(5): b.boya(egri([(x0+18+28*i, 128, 's'), (x0+34+28*i, 128, 's'), (x0+32+28*i, 174, 's'), (x0+20+28*i, 174, 's')]), rgb('d9e0dc'), .55)                     # bardaklar
        for i, (w, h) in enumerate(((54, 72), (60, 58))): q = dik(x0+14+72*i, 302-h, x0+14+72*i+w, 302, 3); b.boya(q, rgb('d9b46a')); b.boya(dik(x0+20+72*i, 308-h, x0+8+72*i+w, 296), rgb('efe2c8')); [b.boya(daire(x0+32+72*i+14*j, 330-h, 7, 8), rgb('8a6a52')) for j in range(2)]; b.kontur(q, 3, en=40)    # aile fotoğrafları
        [b.boya(dik(x0+12+17*i, 432-88-(i*37 % 22), x0+27+17*i, 432), [NAR, LACIVERT, ZUMRUT, HARDAL, rgb('7a5a74')][(i*3+x0) % 5]) for i in range(8)]; [b.kontur(dik(x0+12+17*i, 432-88-(i*37 % 22), x0+27+17*i, 432), 2.4, en=30) for i in range(8)]
        v = egri([(x0+66, 560, 's'), (x0+52, 520), (x0+68, 486), (x0+62, 470, 's'), (x0+96, 470, 's'), (x0+90, 486), (x0+106, 520), (x0+92, 560, 's')]); b.boya(v, GOK); b.desen(v, lale(NAR, AK, GOK), x0+40, 470, .3); b.kontur(v, 3.4, en=40)
    sa = daire(960, 104, 40); b.boya(sa, rgb('efe6d2')); b.kontur(sa, 5, en=40); b.hat(firca([(960, 104), (960, 78)], 5)); b.hat(firca([(960, 104), (938, 112)], 5)); al = dik(430, 590, 1490, 700); b.boya(al, rgb('5c3a26')); [b.kontur(dik(440+264*i, 600, 690+264*i, 696), 4, en=50) for i in range(4)]; [b.altin(daire(565+264*i, 640, 7)) for i in range(4)]
    p = dik(1610, -60, 1960, 560); b.boya(p, rgb('1c2238'), ton=(0, 0, 0, 560, rgb('2f3a5c'))); [b.boya(dik(x, y, x+22, y+30), rgb('e9b86a'), .75) for x, y in ((1650, 300), (1700, 300), (1650, 380), (1770, 340), (1770, 420), (1840, 300), (1700, 460))]; b.boya(dik(1752, -60, 1766, 560), rgb('e9e2d2')); b.kontur(p, 7, en=80); [(b.boya(q, rgb('ead9c0')), b.desen(q, lale(SOMON, CAGLA, rgb('ead9c0')), 1560, 0, .9, a=.6), b.kontur(q, 5, en=80), [kivrim(b, [(x+26*i, -40), (x+26*i+6, 300), (x+26*i-4, 590)], 4, a=.4) for i in range(1, 5)]) for q, x in ((dik(1560, -80, 1690, 600), 1560), (dik(1880, -80, 2000, 600), 1880))]
    rd = dik(1600, 610, 1980, 760, 8); b.boya(rd, rgb('e6e0d2')); [b.kontur(dik(1612+44*i, 618, 1648+44*i, 752, 10), 4, en=40) for i in range(9)]; b.kontur(rd, 5, en=80); ta = dik(60, 130, 330, 470, 4); b.boya(ta, rgb('b98a4e')); b.boya(dik(82, 152, 308, 448), rgb('a9c0c4')); b.save(); b.kirp(dik(82, 152, 308, 448)); dag(b, 611, 380, 46, rgb('7f9a8a'), rgb('c9d0b4'), 460, .8, x0=60, x1=330); b.restore(); b.kontur(ta, 5, en=70)
    z = dik(-200, 706, W+200, 1300); b.boya(z, rgb('7a5a44')); h = dik(150, 742, 1780, 1300, 10); b.boya(h, NAR); b.desen(h, saz(rgb('d9a25a'), LACIVERT), 40, 742, 1.25); b.kontur(h, 6, en=90); b.kontur(dik(172, 764, 1758, 1300, 6), 4, en=90)
def bardak(b, x, y, s=1., u=1.):
    """İnce belli bardak."""
    b.save(); b.tasi(x, y); b.olc(s); b.boya(daire(0, 46, 40, 11), rgb('f2efe6')); b.kontur(daire(0, 46, 40, 11), 3, en=30); p = egri([(-20, -40, 's'), (20, -40, 's'), (13, -8), (19, 22), (14, 42, 's'), (-14, 42, 's'), (-19, 22), (-13, -8)]); b.boya(p, rgb('f2e6d4'), .5); q = egri([(-17, lerp(36, -28, u), 's'), (17, lerp(36, -28, u), 's'), (13, -8) if u > .5 else (17, 20), (19, 22), (14, 41, 's'), (-14, 41, 's'), (-19, 22), (-13, -8) if u > .5 else (-17, 20)]); b.boya(q, rgb('a83c1c')); b.kontur(p, 3.4, en=30); b.restore()
def ekran14(b, t, S, t0):
    """Ekran: önce avludaki ağaç, sonra kapalı kırmızı perde. Başka hiçbir şey göstermez."""
    x0, y0, x1, y1 = TV; z = (x1-x0)/W; e = dik(x0, y0, x1, y1, 4); g = sm(t, t0+1.2, t0+2.5); b.save(); b.kirp(e); b.boya(e, rgb('17121a')); b.save(); b.tasi(x0, y0); b.olc(z)
    if g < 1:
        k = (round(t0, 2), 'avluson', S)
        if k not in SAK: q = s_h.avlu(t0, S)[0]; SAK[k] = [i.withDefaultMipmaps() for i in q.resim()[:1]]+[q.yu[1].makeImageSnapshot().withDefaultMipmaps()]
        b.koy(SAK[k], 0, 0, S)
    if g > 0: b.kat(g); b.boya(dik(-40, -40, W+40, H+80), rgb('3a1418')); b.save(); kamera(b, 960, 180, 2.15); [(b.save(), b.tasi(620*j, 0), perde(b, 640, 1280, -140, 640, LAL, cintemani(LAL), .75+.35*math.sin(t*.7), 0, 7, t+1.3*j, w=5), b.restore()) for j in (-1, 1, 0)]; b.restore(); b.restore()
    b.restore(); b.restore(); return g
def ev14(t, S):
    """Ekrandan geri çekiliriz: bir aile, sırtları bize dönük. Sonra kimse kıpırdamaz."""
    t0 = EV0; a, k, se, e = s0('I11'), kel('I11', 'Bir şubat'), kel('I11', 'Belki sen'), s1('I11'); u = sm(t, t0, t0+3.2); u = u*u*(3-2*u); pu = sm(t, k, e+1.6); b = Tuval(S); z = math.exp(lerp(math.log(W/(TV[2]-TV[0])), 0, u))*(1+.10*pu); cx, cy = (TV[0]+TV[2])/2, (TV[1]+TV[3])/2; b.save(); kamera(b, lerp(cx, 960, u), lerp(cy+2, 540, u)-26*pu, z); sakla(b, 'odada', _odada, 1.2); g = ekran14(b, t, S, t0)
    x0, y0, x1, y1 = TV; cr = skia.Op(dik(x0-16, y0-16, x1+16, y1+18, 8), dik(x0, y0, x1, y1, 4), skia.kDifference_PathOp); b.boya(cr, rgb('1c1a20')); b.kontur(cr, 4, en=90); b.boya(dik(900, y1+18, 1020, y1+30), rgb('1c1a20')); dn = egri([(840, 584, 's'), (1080, 584, 's'), (1062, 618), (1030, 606), (1000, 626), (960, 608), (920, 626), (890, 606), (858, 618)]); b.boya(dn, rgb('f2ecdc')); [b.tel(daire(870+36*i, 600, 8), SEPYA, 2, .6) for i in range(6)]; b.kontur(dn, 2.6, en=60)
    f = 1+.05*math.sin(t*2.1+.7)+.03*math.sin(t*3.4); kar_ = lerp(.18, .62, u); karart(b, kar_, rgb('20203a'), [((x0+x1)/2, (y0+y1)/2, 620*f, .95), (250, 1010, 420, .35)]); isik_(b, 960, 620, 820*f, kar(rgb('ffe0b0'), rgb('ff8a6a'), g), .22*u)
    sh = egri([(560, 800, 's'), (1360, 800, 's'), (1400, 838), (1380, 880, 's'), (540, 880, 's'), (520, 838)]); b.yika(daire(960, 890, 470, 30), MUREKKEP, .5, 12); b.boya(sh, rgb('5c3a28')); b.kontur(sh, 5, en=80); [bardak(b, x, 786, .74, uu) for x, uu in ((660, .9), (1260, .35))]; tb = daire(960, 812, 110, 22); b.boya(tb, rgb('f2efe6')); b.kontur(tb, 3.6, en=50); [(b.boya(daire(x, y, 26, 24), rgb('e88a2c')), b.kontur(daire(x, y, 26, 24), 3.2, en=30), b.hat(daire(x-4, y-18, 4), ZUMRUT)) for x, y in ((910, 796), (956, 790), (1004, 796), (936, 768), (982, 766))]
    don_ = sm(t, k+1.2, k+3.); n1, n2 = nef(t*.8)*2.2, nef(t*.8, 2)*2.2; ic = sm(t, se-.2, se+1.2)
    kisi14(b, 690, 716+n2, .98, 'kir', rgb('5a5048'), rgb('7f8a74'), 'yelek', D=None, egil=.02)
    kisi14(b, 1396, 722+n1, .96, 'topuz', rgb('5a3426'), rgb('a86a5c'), 'hirka', egil=-.05-.05*don_)
    kisi14(b, 336, 738+n1*.8, .96, 'ortu', rgb('7f8fb0'), rgb('6a5a74'), 'hirka', Db=lale(rgb('e9d9c0'), rgb('c9a0a0'), rgb('7f8fb0')), egil=.06+.03*don_)
    kisi14(b, 1040, 742+n2*.9-26*ic, 1.03, 'daginik', rgb('2c1e18'), rgb('3f5f86'), 'kapson', egil=-.02, yat=-.015*ic)
    ko = egri([(-60, 956, 's'), (200, 930), (960, 918), (1720, 930), (1980, 956, 's'), (1980, 1300, 's'), (-60, 1300, 's')]); b.boya(ko, rgb('8a5a4a')); b.desen(ko, karanfil(rgb('a87a5c'), rgb('7f7a5c')), 0, 920, 1.1, a=.8); b.kontur(ko, 7, en=110); b.yika(dik(-60, 1010, W+60, 1300), MUREKKEP, .5, 40)
    for hx, hy, tn, yn, c in ((lerp(1560, 1470, ic), lerp(1010, 800, ic), rgb('eabf98'), 1, rgb('a86a5c')),):       # annenin eli ağzına gider
        if ic > .05 and 0: pass
    b.restore(); return b, dict(isik=960, doy=lerp(.60, .74, u), koyu=1.)
# ---- I12: ertesi gün. Ekranın yerinde bir kapı; aynı başlar, üstlerinde palto
def _kapida(b):
    """Alçak kubbeli taş yapının önü; düz lentolu, iki kanatlı tahta kapı. Solda kocamış ağaç, çıplak."""
    b.boya(tum(), rgb('c3c9cc'), ton=(0, -60, 0, 500, rgb('e6e2d6'))); dv = dik(250, 70, 1750, 1300); b.boya(dv, rgb('cdbf9f')); r = rg(621)
    b.save(); b.kirp(dv)
    for y in range(70, 1100, 74):
        for x in range(160+(y//74 % 2)*80, 1800, 160): q = egri([(x, y, 's'), (x+155, y-2, 's'), (x+156, y+70, 's'), (x+2, y+71, 's')]); b.boya(q, kar(rgb('d6c8a8'), rgb('b3a486'), float(r.random()))); b.tel(q, SEPYA, 3, .5)
    b.restore(); b.kontur(dv, 7, en=90); sc = dik(214, 30, 1786, 84, 4); b.boya(sc, rgb('b9a684')); b.kontur(sc, 6, en=90); kb = egri([(330, 32, 's'), (420, -70), (700, -170), (1000, -200), (1300, -170), (1580, -70), (1670, 32, 's')]); b.boya(kb, rgb('93a0a8')); b.kontur(kb, 7, en=90)
    for x0 in (360, 1420): q = kemer(x0, x0+200, 190, 560, .5); b.boya(q, rgb('a8977a')); i = kemer(x0+22, x0+178, 220, 560, .5); b.boya(i, rgb('5f6a72')); [b.hat(firca([(x0+22+39*j, 200), (x0+22+39*j, 560)], 6, uc=(1, 1), us=.05), rgb('3f4448')) for j in range(1, 4)]; [b.hat(firca([(x0+22, 300+70*j), (x0+178, 300+70*j)], 6, uc=(1, 1), us=.05), rgb('3f4448')) for j in range(4)]; b.kontur(q, 6, en=60); b.kontur(i, 4, en=50)
    x0, y0, x1, y1 = TV; so = dik(x0-52, y0-58, x1+52, 1300, 4); b.boya(so, rgb('b8a886')); b.kontur(so, 7, en=90); kapi14k(b); ag = [[(40, 1300), (86, 800), (130, 420), (210, 120), (250, -120)], [(118, 470), (250, 330), (420, 240), (560, 130)], [(150, 380), (60, 250), (-60, 170)], [(196, 190), (330, 90), (430, -60)], [(330, 285), (430, 300), (540, 262)], [(92, 700), (-10, 560), (-90, 500)]]
    for P, w in zip(ag, (120, 52, 46, 40, 24, 40)): b.hat(firca(P, w, uc=(1, .25), bas=(1.1, .8, .5)), rgb('4a3a30'))
    r = rg(622); [b.hat(firca([(x, y), (x+float(r.uniform(-60, 60)), y-50), (x+float(r.uniform(-90, 90)), y-float(r.uniform(70, 130)))], 11, uc=(1, .08)), rgb('4a3a30')) for x, y in ((420, 240), (480, 190), (560, 130), (330, 90), (400, 0), (540, 262), (250, 330), (300, 300), (60, 250), (0, 200), (370, 262), (230, 60))]
def kapi14k(b):
    """Kapının iki kanadı: dik tahtalar, demir kuşaklar, halkalar."""
    x0, y0, x1, y1 = TV; kp = dik(x0, y0, x1, 1300); b.boya(kp, rgb('7a5233')); b.save(); b.kirp(kp); r = rg(623)
    for i in range(8): x = x0+80*i; b.boya(dik(x, y0, x+80, 1300), kar(rgb('865a38'), rgb('66422a'), float(r.random()))); b.tel(dik(x, y0-20, x+80, 1400), MUREKKEP, 4, .75); [kivrim(b, [(x+14+float(r.uniform(0, 50)), y0+40+150*j), (x+20+float(r.uniform(0, 46)), y0+110+150*j), (x+14+float(r.uniform(0, 50)), y0+180+150*j)], 3, SEPYA, .5) for j in range(6)]
    for y in (y0+66, y0+300): b.boya(dik(x0, y, x1, y+30), rgb('3f3a3c')); [b.altin(daire(x0+22+46*j, y+15, 5.5), .8) for j in range(14)]
    b.hat(firca([(960, y0), (960, 1300)], 9, uc=(1, 1), us=.03), MUREKKEP); b.restore(); [(b.tel(daire(x, y0+212, 24), rgb('3f3a3c'), 9), b.kontur(daire(x, y0+186, 12), 4, en=20)) for x in (912, 1008)]; b.kontur(kp, 7, en=90)
KL14 = [(70, 690, .98, 'bere', rgb('3a2a20'), rgb('5c6a74'), 'mont', ZUMRUT), (1830, 700, .98, 'uzun', rgb('6a4028'), rgb('7a5a6a'), 'palto', None), (520, 640, .74, 'kisa', rgb('3a2a20'), rgb('6a6a5c'), 'palto', None), (1196, 642, .72, 'bere', rgb('7a4a2a'), rgb('86705c'), 'mont', rgb('b8883a')), (800, 636, .72, 'uzun', rgb('2c201a'), rgb('5f6f86'), 'mont', None), (1500, 640, .74, 'kir', rgb('8a8276'), rgb('5d5a66'), 'palto', None)]
def kapi14(t, S):
    """Aynı baş aynı yerde. Kapı açılmaz. Sonra soruyla birlikte başların arasından tahtaya yürürüz."""
    a, k, g, e = s0('I12'), kel('I12', 'Türbe'), kel('I12', 'Kapısında'), s1('I12'); q0, q1 = kel('J02', 'Ama')-.6, s1('J02')+.6; pu = ln(t, q0, q1); pu = pu*pu*(3-2*pu); b = Tuval(S); z = (1.10+.03*sm(t, a-1, e))*(8/1.13)**pu; w_ = (1/z-1/1.13)/(1/8-1/1.13) if pu > 0 else 0.; b.save(); kamera(b, lerp(960, KP14[0], w_), lerp(514, KP14[1], w_), z); sakla(b, 'kapida', _kapida, 1.3); (kapi14k(b) if pu > .02 else None); f = sm(t, g-.3, g+1.3)
    L = []
    for i, (x, y, s, tur, sac, c, gi, Db) in enumerate(KL14): L.append((y*s, lambda x=x, y=y, s=s, tur=tur, sac=sac, c=c, gi=gi, Db=Db, i=i: kisi14(b, x, y+nef(t*.8, i)*2, s, tur, sac, c, gi, Db=Db, egil=.05*math.sin(t*.5+i*2)+(.10*f if i in (4, 1) else 0))))
    [q() for _, q in sorted(L[2:], key=lambda p: p[0])]; n1, n2 = nef(t*.8)*2.2, nef(t*.8, 2)*2.2; [q() for _, q in L[:2]]
    kisi14(b, 690, 716+n2, .98, 'kir', rgb('5a5048'), rgb('4f5560'), 'palto', egil=.03); kisi14(b, 336, 738+n1*.8, .96, 'ortu', rgb('7f8fb0'), rgb('5f5468'), 'palto', Db=lale(rgb('e9d9c0'), rgb('c9a0a0'), rgb('7f8fb0')), egil=.06+.06*f)
    hr = 4*math.sin(t*6.5)*f*(.5+.5*math.sin(t*1.3)); kisi14(b, 1396, 722+n1+hr, .96, 'topuz', rgb('5a3426'), rgb('8a4f4a'), 'palto', egil=-.10-.16*f); kisi14(b, 1040, 742+n2*.9, 1.03, 'daginik', rgb('2c1e18'), rgb('3f5f86'), 'kapson', egil=-.02-.10*f)
    if f > 0:                                                                                # genç, annesinin omzuna kolunu atar
        b.save(); b.kat(min(1, f*3)); p = serit(ornek([(1176, 992), (1250, 950), (lerp(1230, 1400, f), lerp(1010, 968, f))], 24), np.linspace(120, 84, 24)); kumas(b, p, rgb('3f5f86'), None, .95); b.tasi(lerp(1260, 1452, f), lerp(1010, 975, f)); b.olc(1.0); el(b, -50, -4, .18, 1.05, 'dur', 1, rgb('eabf98')); b.restore(); b.restore()
    for i, (x, y) in enumerate(((690, 560), (1040, 590), (500, 560), (1396, 590))): h = ((t*.42+i*.31) % 1); b.boya(daire(x+26+60*h, y-10-70*h, 16+44*h, 12+30*h), AK, .26*math.sin(h*math.pi)*(1-pu), 12)   # soğukta nefes
    b.restore(); return b, dict(isik=960, doy=lerp(.34, .42, pu))
EV0 = s0('I11')-2.9; KP14 = (768, 395)                                                    # tahtaların arası: kapı burada masaya döner
k_ = kel
PLAN = [('kese6', s0('I06')-2.6, kese6, None), ('babaokur', k_('I07', 'Babası')-.3, babaokur, None), ('teksofra', s1('I08')+1.9, teksofra, None), ('bosyer', s0('I10')-1.1, bosyer, dict(sure=.9, erit=1, x=960, y=540)), ('carsi', s0('I02')-1.2, carsi, None), ('boskese', k_('I02', 'Evinin')-.2, boskese, None), ('ev14', EV0, ev14, None), ('kapi14', s0('I12')-.9, kapi14, dict(sure=.9, erit=1, x=960, y=540))]
