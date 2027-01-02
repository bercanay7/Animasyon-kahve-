"""I: Boş kalan yer, keseden çıkan kâğıt, tek kişilik sofra."""
from ortak import *
from esya import *
from s_a import zemin, yatay, el_koy, tutulan, perde_sal, KISI, GIY
from s_b import levha
from s_d import _cihoda, kurk
from kisi import dirsek
from s_l import sirtbaba, ESKI, KOLR
import s_h
# ---- I06: kese. Kimsenin belinde değil artık; kara bir örtünün üstünde, bağı çözük
def _ortuk(b):
    b.boya(tum(), rgb('3f3a40')); d = dik(-100, -100, W+100, H+100); b.desen(d, karanfil(rgb('6a6266'), rgb('565a58')), 0, 30, 2.3, a=.8); b.yika(d, MUREKKEP, .30); [kivrim(b, P, 6, MUREKKEP, .5) for P in ([(-60, 250), (420, 330), (700, 250)], [(1240, 130), (1560, 250), (1980, 190)], [(-60, 900), (500, 980), (980, 940)], [(1300, 860), (1620, 940), (1980, 880)])]; [b.yika(egri(P), MUREKKEP, .35, 30) for P in ([(-60, 260), (420, 350), (700, 260), (420, 440), (-60, 360)], [(1240, 140), (1560, 270), (1980, 200), (1560, 380)])]
def katli(b, x, y, a, s, ac=0.):
    """İkiye katlanmış kâğıt; ac: kapağı aralanır, içindeki kırmızı görünür."""
    b.save(); b.tasi(x, y); b.don(a); b.olc(s); b.save(); b.tasi(8, 12); b.yika(dik(-150, -92, 150, 92, 6), rgb('17131a'), .6, 12); b.restore(); ic = egri([(-150, -90, 's'), (0, -94), (150, -88, 's'), (152, 0), (148, 92, 's'), (0, 94), (-148, 90, 's'), (-152, 0)]); b.boya(ic, rgb('f2e4c4')); b.save(); b.kirp(ic); b.yika(daire(0, 30, 118, 34), NOTC, .30, 10); yazi(b, 'gitme', 0, 58, 104, 1., renk_=NOTC); b.restore(); b.kontur(ic, 5, SEPYA, en=60)
    h = lerp(92, -56, ac); k = egri([(-150, -90, 's'), (0, -94), (150, -88, 's'), (152+14*math.sin(ac*math.pi), (h-90)/2), (148+20*math.sin(ac*math.pi), h, 's'), (0, h+4), (-148-20*math.sin(ac*math.pi), h, 's'), (-152-14*math.sin(ac*math.pi), (h-90)/2)]); b.boya(k, kar(rgb('e9d8b2'), rgb('c9b48a'), .7*ac)); b.save(); b.kirp(k); b.yika(dik(-160, h-26, 160, h+10), SEPYA, .35, 8); (b.yika(daire(0, 20, 100, 26), NOTC, .22*(1-ac), 12) if ac < 1 else None); b.restore(); b.kontur(k, 5, SEPYA, en=60); b.restore()
def ipler(b, x, y):
    """Kesenin büzgü ipi: iki yana yatar, ucunda püskül."""
    for sn, P in ((-1, [(x-84, y), (x-150, y-6), (x-196, y+44), (x-204, y+120)]), (1, [(x+84, y), (x+146, y+2), (x+184, y+56), (x+186, y+140)])):
        f = firca(P, 9, uc=(.9, .8), us=.1); b.hat(f, rgb('b98a3e')); b.kontur(f, 2.6, en=40); X, Y = P[-1]; b.hat(firca([(X, Y-6), (X+2*sn, Y+18)], 17, uc=(.9, .9), us=.1), rgb('8a5a2c'))
        [b.hat(firca([(X-7+4.6*j, Y+14), (X-12+7.6*j+2*sn, Y+62)], 4.6, uc=(.9, .4), us=.2), (HARDAL, rgb('a8742c'))[j % 2]) for j in range(4)]
def kese6(t, S):
    """Bir el ağzını açar, içinden katlı kâğıdı alır, örtünün üstüne bırakır. Kâğıt kendiliğinden aralanır."""
    a = s0('I06'); k = kel('I06', 'bir kâğıt'); o = kel('I06', 'Okun'); e = s1('I06'); b = Tuval(S); gel = sm(t, a-.9, a+.1); al = sm(t, a+.5, k-.05); cek = sm(t, k-.05, o-.35); bir = sm(t, o-.3, o+.1); gi = sm(t, o+.15, o+1.1); ara = .92*sm(t, o+.35, e+.5); b.save(); kamera(b, lerp(870, 1010, sm(t, k-.6, e+.4)), 545, lerp(1.10, 1.26, sm(t, a-3.8, e+1.2))); sakla(b, 'ortuk', _ortuk, 1.25)
    KX, KY = 690, 380; kese_(b, KX, KY, 1.75, lerp(.12, 1., al)*(1-.35*gi), 0., 0.); ipler(b, KX, KY+46)
    px, py = lerp(KX+6, 1230, cek), lerp(KY+110, 560, cek)-130*math.sin(cek*math.pi); g = .62+.38*cek; ic = 1-sm(cek, .06, .30)
    if t > a+.3:
        b.save(); (b.kirp(dik(-200, -200, W+200, KY+18)) if cek < .02 else None); katli(b, px, lerp(py-150*al, py, min(1, cek*3)) if cek < .34 else py, lerp(1.52, .07, cek), lerp(.52, 1.18, cek), ara); b.restore()
    hx, hy = lerp(lerp(1500, KX+70, gel), px+lerp(30, 150, cek), cek), lerp(lerp(-160, KY-96, gel), py-lerp(80, 30, cek), cek); hx, hy = hx+620*gi, hy-420*gi
    if gi < 1 and gel > 0: b.save(); b.tasi(hx, hy); b.olc(-1.75, 1.75); b.don(-.55+.35*cek); yen(b, (-560, -60), (-330, -40), (-96, 2), 168, 82, rgb('6f6a72'), None, .95, tohum=12, kol_agzi=rgb('a59c8e')); el(b, -104, 0, .10, 1.05, 'kalem', 1, KISI['gor']['ten']); b.restore()
    isik_(b, 1150, 420, 760, rgb('fff0cf'), .20); karart(b, .42, rgb('1c1824'), [(lerp(760, 1120, sm(t, k-.6, e)), 540, 900, .95)]); b.restore(); return b, dict(isik=960, doy=.10, yerel=(lerp(1400, 1235, sm(t, k, e+.4)), 590, 330, 210, lerp(.1, .95, sm(ara, .3, .9)), 1))
# ---- I07-I08: oğlunun kâğıdı okuduğu kadrajın aynısı; bu kez babanın arkasındayız. Yüzü görünmez
def _okuoda(b):
    b.boya(tum(), rgb('7a5a56')); d = dik(-100, -100, W+100, H+100); b.desen(d, cintemani(rgb('7a5a56'), rgb('9a7a66')), 0, 0, 1.9); b.yika(d, MUREKKEP, .35); [b.yika(dik(x-26, -100, x+26, H+100), MUREKKEP, .45, 22) for x in (250, 900, 1560)]; z = dik(-100, 880, W+100, H+100); b.boya(z, rgb('6a3a38')); b.desen(z, saz(rgb('a8834e'), LACIVERT), 0, 880, 1.5); b.kontur(dik(-120, 876, W+120, H+200), 5, en=90)
def babaokur(t, S):
    a = kel('I07', 'Babası')-.3; o = kel('I07', 'okumuş'); y = kel('I07', 'yüzü'); d = kel('I07', 'Oğlunu'); g = kel('I07', 'o yine'); e = s1('I07'); b = Tuval(S); ac = yay_(ln(t, a+.1, o+.15), .6) if t > a+.1 else 0.; f = 1+.04*math.sin(t*9)+.03*math.sin(t*23); pu = sm(t, y-.2, e+1.8); ind = sm(t, g+.1, e+1.9); tr = (1.6*math.sin(t*23)+1.1*math.sin(t*31))*sm(t, o, d)
    b.save(); kamera(b, lerp(960, 1020, pu), lerp(540, 520, pu)+70*ind, lerp(1.0, 1.24, pu)); sakla(b, 'okuoda', _okuoda, 1.25); mumlu(b, 1700, 690, 1900*f); isikver(b, 1700, 690, 1500*f); mum(b, 1730, 900, 2.0, .75, t, maden=rgb('8f7a50')); isik_(b, 1730, 680, 520*f, a=.40); nx, ny = 1130, 520+230*ind+tr; notk(b, nx, ny, 900, 590, .02+.05*ind, 1., 1., False, max(.06, ac))
    if ac < .97: yy = ny-295+590*min(1, ac); q = dik(nx-466, yy-22, nx+466, yy+26, 20); b.boya(q, rgb('e2cfa4')); b.yika(dik(nx-466, yy+4, nx+466, yy+30), SEPYA, .45, 7); b.kontur(q, 4, en=80)
    yy = ny-295+590*min(1, max(.06, ac)); hx, hy = 1012-10*ind, max(yy+40, 500); yen(b, (700, 1330), (900, 1270+40*ind), (hx, hy), 200, 126, NAR, KOLR(), 1.4, tohum=4, kol_agzi=rgb('8a7a5c')); el(b, hx+8, hy-14, -1.05, 1.95, 'kis', 1, KISI['babay']['ten'])
    sirtbaba(b, 430, 560+nef(t*.8)*2.2+26*ind, 1.95, t, .5+.5*sm(t, o-.3, o+.6)+1.1*ind, ind); b.yika(egri([(-200, -200), (300, -200), (240, 500), (330, 1300), (-200, 1300)]), rgb('1c1224'), .55, 90); b.restore(); z_ = lerp(1., 1.24, pu); return b, dict(isik=1560, doy=.10, yerel=(960+(nx-lerp(960, 1020, pu))*z_, 540+(ny+10-lerp(540, 520, pu)-70*ind)*z_, 520*z_, 300*z_, .95, 1))
# ---- sessizlik: 1526'nın sofrası, aynı kadraj. İki yer boş. Kâğıt üçüncü kaşığın yanında
def teksofra(t, S):
    a = s1('H06')+2.2; e = s0('J03')-1.3; k = a+1.5; b = Tuval(S); u = sm(t, k, e+.3); z = lerp(3.0, 1.0, u); b.save(); kamera(b, lerp(1235, 960, u), lerp(950, 540, u), z); zemin(b, t, .03, .16); b.boya(dik(-200, 1076, W+200, H+300), rgb('5a2420'))
    ic = sm(t, a+.3, a+1.3); sini(b, 960, 975, 800, 130); kase(b, 930, 915, 1.05); [(b.yika(firca([(x-90, y+6), (x, y+18), (x+80, y+20)], 22, uc=(.4, .2)), SEPYA, .5, 8), kasik(b, x, y, r, 1.05)) for x, y, r in ((520, 952, math.pi+.05), (1470, 958, .12))]
    b.yika(firca([(1060, 1002), (1180, 1030), (1290, 1030)], 34, uc=(.4, .2)), SEPYA, .5, 9); kasik(b, 1250, 1000, math.pi+.10, 1.1); hx = lerp(1180, 1340, ic)
    b.save(); b.tasi(hx, 946-26*(1-ic)); [q.skew(-.34, 0) for q in b.k]; b.olc(1., .50); katli(b, 0, 0, .05, .50, .92); b.restore()                       # kâğıt sininin üstüne yatar
    gi = sm(t, a+1.0, a+2.0)
    if gi < 1: b.save(); b.tasi(hx+20-640*gi, 950-26*(1-ic)+120*gi); b.olc(.66); yen(b, (-620, 170), (-360, 110), (-96, 2), 168, 82, NAR, KOLR(), .95, tohum=6, kol_agzi=rgb('8a7a5c')); el(b, -104, 0, -.04, 1.05, 'uzat', 1, KISI['babay']['ten']); b.restore()
    sirtbaba(b, 560, 560+nef(t*.8)*1.2, .98, t, 1.0, .6); b.restore(); karart(b, .30, rgb('231c2a'), [(lerp(960, 1060, u), 560, 1100, .9)]); fx, fy = 960+(1340-lerp(1235, 960, u))*z, 540+(938-lerp(950, 540, u))*z; return b, dict(isik=700, doy=.08, yerel=(fx, fy+10*z, 120*z, 56*z, .95, 1))
# ---- I10: omzuna attığı kol, yerinde kimse yok
def bosyer(t, S):
    """'cihan'daki kare: baba, kolu en küçük oğlunun omzunda. Oğul silinir; kol boşlukta kalır, sonra mindere iner."""
    a, k, o, e = s0('I10')-1.1, kel('I10', 'Cihangir'), kel('I10', 'öldü'), s1('I10'); b = Tuval(S); yo = sm(t, o-.25, o+1.05); d = sm(t, o+1.5, e+1.5); f = 1+.03*math.sin(t*9)+.02*math.sin(t*21); ya = sm(t, a, e+1.8); b.save(); kamera(b, lerp(930, 985, ya), lerp(520, 545, ya), lerp(1.34, 1.14, ya)); sakla(b, 'cihoda', _cihoda, 1.35); bx, by = 700, 394+10*d+nef(t*.8)*1.5; cx, cy = 1174, 508+nef(t, 2)*1.1
    b.kat(yo); b.yika(egri([(cx-150, 905), (cx-60, 800), (cx+80, 786), (cx+220, 830), (cx+250, 905), (cx+60, 960)]), MUREKKEP, .42, 24); [kivrim(b, P, 4, a=.6) for P in ([(cx-120, 880), (cx-20, 842), (cx+60, 850)], [(cx+40, 838), (cx+130, 850), (cx+210, 892)])]; b.restore()      # minderde kalan iz
    kisi(b, bx, by, 1.30, 1, 'babae', dict(bak=(lerp(.85, .55, d), lerp(lerp(.35, .55, yo), .95, d)), gul=lerp(-.35, -1.25, max(yo, d)), kas=-.3, huz=lerp(.7, 1.7, max(yo*.7, d)), goz=lerp(.82, .26, d)*goz_kirp(t, 2, 5.2)), egil=.55+.75*d, alt='bagdas', golge=(-46, 24, .42, 26))
    hx, hy = lerp(cx+168, cx+44, d), lerp(cy+236, 866, d)+2*math.sin(t*1.4); p = serit(ornek([(bx+150, by+270), (lerp(bx+330, bx+300, d), by+250+66*d), (hx-118, hy-38)], 24), np.linspace(150, 106, 24)); kumas(b, p, NAR, cintemani(NAR), .95, kay=(bx+150, by+270))
    if yo > 0: b.kat(min(1, yo*1.6)); b.save(); b.tasi(hx-90, hy-26); b.olc(1.24); el(b, -40, 0, lerp(.50, .16, d), 1.05, 'dur', 1, KISI['babay']['ten']); b.restore(); b.restore()
    kurk(b, bx, by+(128-150)*1.3, 1.30)
    if yo < 1:                                                                             # en küçük oğul; kamburu, başı babasının omzuna yakın
        b.kat(1-yo); b.save(); b.tasi(0, -26*yo); km = egri([(cx+40, cy+150), (cx+120, cy+96), (cx+196, cy+140), (cx+232, cy+250), (cx+210, cy+380), (cx+60, cy+400)]); kumas(b, km, GOK, nokta(AK), .95, kay=(cx, cy+100)); kivrim(b, [(cx+150, cy+140), (cx+186, cy+220), (cx+184, cy+320)], 3.4); kisi(b, cx, cy, 1.14, -1, 'cih', dict(bak=(lerp(.35, .1, sm(t, k-.5, k+.6)), lerp(.2, .85, sm(t, k-.5, k+.6))), gul=-.35, huz=1.1, kas=-.1, goz=lerp(.95, .7, sm(t, k-.5, k+.6))*goz_kirp(t, 6)), egil=1.05, alt='bagdas', golge=(40, 24, .42, 24), sag=dict(b=(86, 470), a=.2, p='dur')); b.save(); b.kirp(km); b.tasi(cx+168, cy+236); b.olc(-1.24, 1.24); yen(b, (-195, -139), (-100, -72), (8, 6), 104, 74, NAR, cintemani(NAR), .95, tohum=6, kol_agzi=GIY['babay'][2]); b.restore(); b.save(); b.kirp(daire(cx+214, cy+176, 74, 84)); b.kontur(km, 4.6, en=70); b.restore(); b.save(); b.tasi(cx+168, cy+236); b.olc(-1.24, 1.24); el(b, 0, 0, .62, 1.05, 'dur', 1, KISI['babay']['ten']); b.restore(); b.restore(); b.restore()          # babanın kolu sırtından dolanır: yen omzun kenarında belirir
    isik_(b, 420, 1060, 760*f, rgb('ffb870'), .22); b.restore(); karart(b, .42, rgb('242030'), [(860, 640, 1000*f, .9)]); z = lerp(1.34, 1.14, ya); return b, dict(isik=700, doy=.08, yerel=(960+(cx+30-lerp(930, 985, ya))*z, 540+(cy+120-lerp(520, 545, ya))*z, 250*z, 430*z, .62*(1-yo), 2))
k_ = kel
PLAN = [('kese6', s0('I06')-2.6, kese6, None), ('babaokur', k_('I07', 'Babası')-.3, babaokur, None), ('teksofra', s1('H06')+2.2, teksofra, None), ('bosyer', s0('I10')-1.1, bosyer, dict(sure=.9, erit=1, x=960, y=540))]
