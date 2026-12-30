"""I: Öteki yazar. O sabah önceden yazılmıştı: çarın masasında küçük bir tiyatro. Saklanan af, saklanan mektup: aynı mühür."""
from s_h import *
from meydan import _gokm, _kentm, _zemin
from s_d import ikili_sapka, suvari
LACI = rgb('24365e'); MASA_L = dict(key=(-.45, -.55, .72), kr=(1.02, .86, .64), ort=(.34, .30, .34), cila=.24, cx=600, esik=.95, kos=.42, parla=.5)
def muhur(b, x, y, s=1., a=0.):
    """Aynı kırmızı balmumu mühür: hem mektupta hem çarın kâğıdında."""
    b.save(); b.tasi(x, y); b.don(a); b.olc(s); q = egri([(math.cos(i*.524)*(50+5*math.sin(i*5)), math.sin(i*.524)*(48+5*math.cos(i*3))) for i in range(12)]); b.sis(daire(5, 8, 52), (20, 6, 6), .5, 8); b.boya(q, NAR, h=12, kab=18, doku=None); b.boya(daire(0, 0, 32), kar(NAR, (255, 190, 170), .12), h=-6, kab=8, doku=None); L = [egri([(0, 16), (-3, 2), (0, -14)], False)]+[egri([(0, -14+7*j), (k*9, -21+7*j), (k*15, -16+7*j), (k*8, -9+7*j), (0, -10+7*j)], False) for j in range(3) for k in (-1, 1)]; [b.cizgi(p, kar(NAR, (255, 220, 200), .45), 2.6, 1, 3) for p in L]; b.isik(egri([(-34, -30), (-10, -42), (-20, -24)]), (255, 210, 200), .35, 4); b.restore()
def biliyor(t, S):
    """I01-I02: sahnenin kenarından eğilen çocuk, aşağıdaki polis şefi, altın fısıltı. Birkaç adım ötede o, dakikalarını saymaktadır."""
    b = Lake(S); a = s0('I01'); f = kel('I01', 'adam'); e = s1('I01'); g = s0('I02'); u = sm(t, g-.3, g+2.0); z = 1.0; dx = 1020*u; b.save(); kamera(b, 620+dx*.35, 520, 1.6); meydan_arka(b, t, 620+dx*.35, 1.6, kub=-900); b.restore(); q = 3*math.sin(t*1.5); kn = sm(t, f+1., f+1.2)*(1-sm(t, e-.1, e+.1))*max(0, .5+.5*math.sin(t*11))*(.6+.4*math.sin(t*3.7)); k0 = sm(t, kel('I01', 'eğilip'), kel('I01', 'eğilip')+.2)*(1-sm(t, f, f+.2))*max(0, math.sin(t*12))
    X = 1240+dx; eg = sm(t, kel('I01', 'eğilip')-.7, kel('I01', 'eğilip')+.4); [gomlekli(b, i, 1500+dx+220*j, 1130, 1.0, -1, t, ifade=dict(goz=.8*goz_kirp(t, 90+j), bak=(.4, .4))) for j, i in enumerate((4, 5, 8))]
    b.boya(dik(620+dx, 960, W+1400, H+60), SIYAHK, h=8, kab=30, doku='kumas'); b.altin(yol([(620+dx, 962), (W+1400, 962)]), 4, .9)
    b.save(); b.tasi(X, 960); b.don(-.24*eg); b.tasi(-X, -960); gbust(b, X, 480+q, 1.32, -1, ten=KISI['kas']['ten'], uz=520); bas_(b, X-6, 484+q, 1.32, -1, -.10+.16*eg, 'kas', golge=.2, goz=1.1*goz_kirp(t, 44), bak=(.6, .5), kas=.4+.5*sm(t, e-.8, e), agiz=.25*k0+.14*sm(t, e-.4, e+.3), gul=.5*sm(t, e-.3, e+.6)); b.restore()
    P = X-690; bust(b, P, 760-q*.5, 1.32, 1, rgb('2f4a44'), NAR, None, KISI['gnl']['ten'], yaka='dik', uz=500); bas_(b, P+6, 764-q*.5, 1.32, 1, -.16, 'gnl', golge=.25, goz=.8*goz_kirp(t, 45), bak=(.8, -.5), agiz=.24*kn, kas=.2); b.save(); b.tasi(P+6, 764-q*.5); b.olc(1.32); b.don(-.16); ikili_sapka(b); b.restore()
    w = sm(t, f+.9, e-.2)*(1-.8*sm(t, g, g+1.))
    if w > 0:
        for i in range(3): Q = [(P+118+j*(X-160-P-118)/9, 830-(830-560)*(j/9)**1.2+(12+4*i)*math.sin(j*1.25+t*4+i*2)*math.sin(math.pi*j/9)) for j in range(10)]; m = max(2, int(10*w)); b.altin(ince(Q[:m], 3.2-.8*i), a=.70*min(1, w*2), dolu=True, h=1)
    if u > 0:                                                                              # birkaç adım ötede
        X2 = 760-1500*(1-u); gbust(b, X2, 500+q, 1.62, 1, ten=KISI['dos']['ten'], uz=800); say = max(0, math.sin((t-g)*3.1)); bas_(b, X2+8, 504+q, 1.62, 1, .02, 'dos', golge=.4, goz=.75*goz_kirp(t, 4), bak=(.4, -.35), kas=.35, agiz=.07*say); nefes(b, X2+215, 620, t, 1.5, a=.7*u, tohum=3)
    kar_yag(b, t, 90, 66, 46, (2, 6), -30, .9); cerceve(b, 1 if u <= 0 else 1-.62*u); return b, dict(ASKER_L)
# ---- masadaki tiyatro
def _calisma(b):
    b.boya(tum(), rgb('3a5a52'), doku='kumas', aci=1.5, ton=(0, 0, W, 0, rgb('1c2f34'))); [b.altin(egri([(60+190*i+dx, 80+150*j-26), (60+190*i+dx+14, 80+150*j), (60+190*i+dx, 80+150*j+26), (60+190*i+dx-14, 80+150*j)]), dolu=True, a=.30, h=.6) for j in range(5) for i in range(11) for dx in (95*(j % 2),)]; pencere(b, 1500, 300, 190, 260, gece=rgb('16233f'), isik=rgb('5a7aa8'), demir=False, tohum=8, buz=.8); [b.boya(egri([(1500+k*150, 0, 's'), (1500+k*330, 0, 's'), (1500+k*350, 640), (1500+k*250, 650), (1500+k*205, 330)]), rgb('7a2430'), h=10, kab=40, doku='kumas') for k in (-1, 1)]; [b.altin(egri([(1500+k*250, 650), (1500+k*300, 662), (1500+k*350, 640)], False), 6) for k in (-1, 1)]
def _masa_c(b): b.boya(egri([(-60, 760, 's'), (960, 742, 's'), (1980, 760, 's'), (1980, 1140, 's'), (-60, 1140, 's')]), rgb('3a1c14'), h=6, kab=30, doku='tem', aci=.02); b.boya(egri([(60, 800, 's'), (960, 780, 's'), (1860, 800, 's'), (1960, 1140, 's'), (-40, 1140, 's')]), rgb('1f4a3c'), h=3, kab=20, doku='kumas'); b.altin(egri([(60, 800, 's'), (960, 780, 's'), (1860, 800, 's'), (1960, 1140, 's'), (-40, 1140, 's')]), 3.4, .85)
def oyuncak(b, t, u=1., g=0., us=1., dk=None):
    """Masadaki kâğıt-tahta meydan: her şey elle dizilmiş. u: kaçı yerinde, g: altının yanışı."""
    b.boya(yol([(620, 900), (1560, 900), (1680, 1040), (500, 1040)], True), rgb('e8e4ec'), h=6, kab=14, doku='kar'); b.altin(yol([(620, 900), (1560, 900), (1680, 1040), (500, 1040)], True), 3)
    if u > .02: v = sm(u, 0, .16); b.save(); b.tasi(880, 936-60*(1-v)); b.boya(dik(-190, -70, 190, 14), SIYAHK, a=min(1, v*3), h=6, kab=12, doku='kumas'); b.boya(dik(-200, -82, 200, -66, 3), rgb('4a3a3c'), a=min(1, v*3), h=5, kab=6, doku='tem'); [b.boya(dik(-190-24*j, -52+22*j, -160-24*j, 14), rgb('4a3a3c'), a=min(1, v*3), h=5, kab=6, doku='tem') for j in range(3)]; b.restore()
    for i in range(9):                                                                     # gömlekli bebekler
        v = sm(u, .16+.045*i, .24+.045*i)
        if v > 0: x, y = 730+37*i, 856-46*(1-v); b.sis(daire(x+4, 862, 13, 4), (0, 0, 0), .5*v, 3); b.boya(egri([(x-14, y, 's'), (x-9, y-46), (x, y-54), (x+9, y-46), (x+14, y, 's')]), KETEN, h=7, kab=10, doku=None); b.boya(daire(x, y-64, 9.5), rgb('e8b890'), h=5, kab=6, doku=None); b.boya(egri([(x-10, y-64), (x-7, y-76), (x+6, y-76), (x+10, y-65), (x, y-70)]), RENKH[i % 5], h=3, kab=4, doku=None)
    for i in range(3):                                                                     # direkler
        v = sm(u, .62+.07*i, .72+.07*i) if dk is None else dk[i]
        if v > 0: x, y = 1270+88*i, 964-70*(1-v)+8*i; b.sis(daire(x+6, 970+8*i, 14, 4), (0, 0, 0), .5*v, 3); b.boya(dik(x-7, y-112, x+7, y, 3), rgb('5a4038'), h=6, kab=7, doku='tem', aci=1.5)
    for i in range(7): x, y = 1040+34*i, 1012-4*i; b.boya(egri([(x-9, y, 's'), (x-8, y-34), (x+8, y-34), (x+9, y, 's')]), ASKER, h=5, kab=8, doku=None); b.boya(daire(x, y-42, 7.5), rgb('e6b48c'), h=4, kab=5, doku=None); b.boya(dik(x-9, y-56, x+9, y-47, 3), NAR, h=4, kab=4, doku=None)
    b.save(); b.tasi(600, 1020); b.olc(.16); hasir_araba(b, 0, 0, 1.); b.restore()
    if g > 0: b.isik(yol([(620, 860), (1560, 860), (1680, 1040), (500, 1040)], True), (255, 190, 90), .30*g, 40)
def car_(b, x, y, s, t, yas=1., **f): bust(b, x, y, s, 1, LACI, NAR, None, KISI['car']['ten'], yaka='dik', uz=760); bas_(b, x+5, y+4, s, 1, f.pop('a', .08), 'car' if yas else 'cargenc', **{**dict(golge=.35, goz=.7*goz_kirp(t, 71), bak=(.6, .6), kas=-.05), **f})
def el_uzan(b, x, y, u, poz='tut', X0=430): kol(b, [(X0, 700), (lerp(X0+60, (X0+x)/2, u), 900), (x-24, y)], 190, 120, LACI, poz, 1.25, ten=KISI['car']['ten'], tohum=7, manset=SUT)
def tiyatro(t, S):
    """I03: çar o sabahı dizer. Kâğıt masaya gelir, onaylar, mührü basar. Masadan altın bir arı geçer."""
    b = Lake(S); a = s0('I03'); d = kel('I03', 'Direkleri'); o = kel('I03', 'Çar'); p_ = kel('I03', 'sahnenin'); m = kel('I03', 'affım'); e = s1('I03'); z = 1.06+.08*sm(t, a, e); b.save(); kamera(b, 980, 560, z); kat(b, 'calisma', _calisma); u = .02+.98*ln(t, a+.4, o+.3); ku = sm(t, o-.2, o+.7); mu = sm(t, m-.4, m-.15); kk = sm(t, m+1.1, m+2.2); bk = sm(t, m+.2, m+1.); sh = (-110+470*sm(u, .30, .66))*(1-ku)+250*ku*(1-sm(t, m+1.3, m+2.6)); YC = 338+3*math.sin(t*1.3)
    car_(b, 400+sh, YC, 1.30, t, a=.10-.10*bk, bak=(.6-.1*bk, .7-.6*bk), goz=(.62+.25*bk)*goz_kirp(t, 71)); kat(b, 'masa_c', _masa_c); mum(b, 1740, 900, 1.05, t, boy=130); oyuncak(b, t, u, sm(t, e-1.5, e)); O = (400+sh+196, YC+414)
    def uzan(x, y, poz, w0=150, w1=104): kol(b, [O, ((O[0]+x)/2-16, (O[1]+y)/2+34), (x-24, y)], w0, w1, LACI, poz, 1.12, ten=KISI['car']['ten'], tohum=7, manset=SUT)
    if ku < .99:                                                                          # dizen el
        w = u; tx, ty = (880, 850) if w < .16 else (730+37*min(8, (w-.16)/.045), 800) if w < .60 else (1270+88*min(2, (w-.62)/.07), 860); uzan(lerp(tx-20, 1000, ku), ty-10-30*abs(math.sin(t*5))*(1-ku)-40*ku, 'tut')
    if ku > 0:                                                                            # onay kâğıdı masada, dizilenlerin üstünde
        b.save(); b.tasi(1190+lerp(1000, 0, ku)+lerp(0, 1100, sm(kk, .25, 1)), 872); b.don(-.02); b.olc(1, .82); b.sis(yol([(-250, -110), (262, -118), (330, 150), (-300, 158)], True), (6, 14, 12), .5, 16); kagit(b, [(-240, -128), (244, -134), (306, 132), (-296, 140)], 77, satir=9, yazili=.8); im = sm(t, o+.8, o+2.); (b.cizgi(egri([(30, 96), (74, 74), (92, 112), (130, 80), (150, 106), (232, 86)][:max(2, int(6*im)+1)], False), LACI, 6, 1, 1) if im > .1 else None)
        if mu > 0: b.save(); b.tasi(-150, 74); b.olc(1, .72); muhur(b, 0, 0, lerp(1.9, 1.15, mu), .1); b.restore()
        b.restore()
        if ku < .99: pass
        elif im < 1: xx, yy = 1220+200*im, 938+9*math.sin(im*16); uzan(xx-10, yy-10, 'kalem'); tuy(b, xx+36, yy-34)
        elif kk < .9: h = 150*(1-mu)*sm(t, m-1.4, m-.5)+110*sm(t, m-.1, m+.5); uzan(lerp(1010, 1046, sm(t, m-1.4, m-.5)), 908-h+14*(1-sm(t, m-1.4, m-.5)), 'tut' if t > m-1.2 else 'gevsek')
    # arı: masanın altın gezgini
    q = ln(t, p_-.6, m+.9)
    if 0 < q < 1: f = lambda v: (lerp(1840, 560, v)+70*math.sin(v*11), 730-190*math.sin(v*math.pi)+44*math.sin(v*17)); iz = [f(max(0, q-.10+.10*i/24)) for i in range(25)]; ari(b, 0, 0, .001, t, iz=iz); x, y = f(q); b.save(); b.tasi(x, y); b.olc(-1, 1); ari(b, 0, 0, 1.15, t, .1*math.sin(t*4)); b.restore()
    b.restore(); cerceve(b); return b, dict(MASA_L, noktalar=[(1740, 640, 200, 640, (1.2, .8, .4))])
def isyan(t, S):
    """I04a: başka bir aralık meydanı; saflar, kurşunlar altın çizgi. Genç çar atının üstünde."""
    b = Lake(S); a = s0('I04'); k = kel('I04', 'kurşunlar'); ce = sm(t, k-.1, k+.1); z = 1.35; b.save(); b.tasi(960, 540); b.olc(z); b.tasi(-960, -560); kat(b, 'gokm', _gokm); kat(b, 'kentm', _kentm, 1.6); kat(b, 'zeminm', _zemin); b.restore(); b.sis(tum(), rgb('3a4a78'), .38, 1)
    for s in range(3):
        for i in range(16-2*s): x = 1000+62*i+30*(s % 2); y = 770+66*s; askercik(b, x, y, .92+.12*s, tuf=1)
    sic = 22*ce*math.exp(-max(0, t-k)*2.)*math.sin((t-k)*20) if t > k else 0; suvari(b, t, 'cargenc', LACI, rgb('8a5a3a'), xr=452+sic, bas=-.12*ce, a=-.02-.05*ce, pant=rgb('e8e4e0'), ifade=dict(goz=(.85+.3*ce)*goz_kirp(t, 72), bak=(.9, .05), kas=.2+.5*ce, golge=.3)); r = rg(31, 4)
    for i in range(12):
        t0 = k-.15+.20*i+.1*r.random(); q = ln(t, t0, t0+.34); Y = r.uniform(170, 700); (b.altin(ince([(lerp(1700, -300, q)+520, Y-14), (lerp(1700, -300, q), Y)], 6), dolu=True, h=2, a=.95) if 0 < q < 1 else None); f = ln(t, t0-.05, t0+.5); (b.isik(daire(1180+520*r.random(), 750+90*r.random(), 26+60*f, 20+46*f), (255, 210, 140), .8*(1-f), 12) if 0 < f < 1 else None)
    [b.sis(daire(1100+140*i+30*t % 60, 620-14*math.sin(t+i), 130, 60), (226, 222, 236), .34*ce, 40) for i in range(6)]; kar_yag(b, t, 90, 67, 60, (2, 6), -40, .9); cerceve(b); return b, dict(ASKER_L)
def soz(t, S):
    """I04b: bir gece önce, mum ışığında karısı. Eller."""
    b = Lake(S); a = kel('I04', 'Bir gece'); c = kel('I04', 'Cesur'); e = s1('I04'); b.boya(tum(), rgb('24304e'), doku='kumas', aci=1.5, ton=('r', 960, 620, 900, rgb('7a4a38'))); [b.altin(yaprak(80+150*(i % 13)+75*((i//13) % 2), 60+130*(i//13), -1.57+k*.7, 22, 6), dolu=True, a=.22, h=.6) for i in range(65) for k in (-1, 0, 1)]; q = 2.5*math.sin(t*1.4); kn = sm(t, c, c+.15)*(1-sm(t, e-.15, e))*max(0, .5+.5*math.sin(t*10))*(.6+.4*math.sin(t*3.3)); y = sm(t, a, e)
    b.save(); b.tasi(960, 540); b.olc(1+.06*y); b.tasi(-960, -540); bust(b, 1300, 450-q, 1.42, -1, rgb('c9d6e6'), SUT, None, KISI['aleks']['ten'], yaka='gomlek', uz=700, omuz=.86, apolet=False); bas_(b, 1294, 454-q, 1.42, -1, .06, 'aleks', golge=.35, goz=.95*goz_kirp(t, 73), bak=(.6, -.05), kas=.55, gul=-.15, allik=.4); car_(b, 640, 430+q, 1.45, t, 0, a=.05, goz=.9*goz_kirp(t, 74), bak=(.85, .15), kas=.35, agiz=.28*kn, golge=.4); mum(b, 966, 940, 1.2, t, boy=150)
    kol(b, [(1452, 712), (1512, 820), (1420, 1034), (1120, 985)], 156, 96, rgb('c9d6e6'), 'gevsek', 1.25, ten=KISI['aleks']['ten'], yon=-1, tohum=8, omz=True); kol(b, [(452, 700), (404, 826), (560, 1056), (900, 990)], 190, 118, LACI, 'tut', 1.3, ten=KISI['car']['ten'], tohum=7, manset=SUT, omz=True); b.restore(); cerceve(b); return b, mum_l(966, 700, t, 1.35, 1300, ort=(.24, .22, .30))
def ayni_sabah(t, S):
    """I05: geri verilen hayatla: son direği yerine koyar."""
    b = Lake(S); a = s0('I05'); s_ = kel('I05', 'bu sabahı'); e = s1('I05'); u = lerp(.70, 1., sm(t, s_-.3, s_+.3)); z = 1.75+.12*sm(t, a, e); b.save(); kamera(b, 1080, 800, z); kat(b, 'calisma', _calisma); kat(b, 'masa_c', _masa_c, 2.); mum(b, 1740, 900, 1.05, t, boy=130); oyuncak(b, t, u, sm(t, s_, e), dk=(1, 1, float(t >= s_+.28))); h = 1-sm(t, s_-.8, s_+.25)+sm(t, s_+.7, s_+1.7); b.save(); X, Y = 1446, 868-150*h; (b.boya(dik(X-7, Y-12, X+7, Y+112, 3), rgb('5a4038'), h=6, kab=7, doku='tem', aci=1.5) if t < s_+.28 else None); kol(b, [(760, 420), (1080, 560-60*h), (X-26, Y-20)], 170, 104, LACI, 'tut', 1.05, ten=KISI['car']['ten'], tohum=7, manset=SUT); b.restore(); b.restore(); cerceve(b); return b, dict(MASA_L, noktalar=[(960+660*z, 540-160*z, 240, 900, (1.2, .8, .4))])
def iki_muhur(t, S):
    """I06: ortadan altın çizgi. Solda yaz: çocuk mektubu çiçeğe saklar. Sağda kış: çar affı kâğıtların altına. Mühür aynı. Sonra yalnız çocuk aydınlık kalır."""
    b = Lake(S); a = s0('I06'); m = kel('I06', 'mektubu'); c = kel('I06', 'Çar da'); f = kel('I06', 'Ama'); e = s1('I06'); ac = sm(t, a-.2, a+.8); ac2 = sm(t, c-.6, c+.3); so = sm(t, f, f+1.8); bol = lerp(W+80, 960, ac2); q = 3*math.sin(t*1.5)
    # sağ
    if ac2 > 0:
        b.save(); b.kirp(dik(bol, -60, W+60, H+60)); b.save(); b.tasi(300, 0); kat(b, 'calisma', _calisma, x=-300); b.restore(); car_(b, 1300, 330-q, 1.22, t, a=.14, goz=.6*goz_kirp(t, 71), bak=(.5, .8), golge=.4); kat(b, 'masa_c', _masa_c); v = sm(t, c+.2, c+1.6); b.save(); b.tasi(lerp(1700, 1560, v), lerp(700, 940, v)); b.don(.06); kagit(b, [(-150, -110), (150, -110), (150, 110), (-150, 110)], 78, satir=1, yazili=0); muhur(b, 0, 20, 1.15); b.restore(); b.save(); b.tasi(1540, 1010); b.don(-.04); kagit(b, [(-260, -90), (270, -96), (290, 140), (-280, 150)], 79, satir=6); b.restore(); kol(b, [(1092, 706), (1150, 930), (lerp(1520, 1400, v), lerp(752, 930, v))], 150, 104, LACI, 'tut', 1.2, ten=KISI['car']['ten'], tohum=7, manset=SUT); b.sis(dik(bol, -60, W+60, H+60), LAKE, .90*so, 1); b.restore()
    b.save(); b.kirp(dik(-60, -60, bol, H+60)); yaz_arka(b, t, 2300, 1.2, gx=1090); cayir_(b, 2300, 1.2, 760); xk = lerp(960, 470, ac2); mk = sm(t, m+.1, m+1.5); y_a = 130*(1-ac2); bust(b, xk-150-y_a, 420+q, 1.30, 1, rgb('d5412a'), rgb('d5412a'), None, KISI['cocuk']['ten'], yaka='gomlek', uz=760, omuz=.8, apolet=False); bas_(b, xk-144-y_a, 424+q, 1.42, 1, .08, 'cocuk', golge=.1, goz=(.9+.1*so)*goz_kirp(t, 14), bak=(.7, .6-.5*so), gul=.3+.5*so, kas=.4, allik=.7); demetc(b, xk+150, 840, 1.95, .05, t, 1., max(mk, .001), bas_n=2, kurdele=1); xm, ym = xk+150+lerp(-206, 4, mk)*1.95, 840+(lerp(20, -112, sm(mk, 0, .75))-120*math.sin(math.pi*min(1, mk*1.1)))*1.95; kol(b, [(xk+30-y_a, 700), (xk+20-y_a*.5, 960), (xk+128, 890)], 122, 88, rgb('d5412a'), 'tut', 1.2, tohum=6, ten=KISI['cocuk']['ten']); (kol(b, [(xk-330-y_a, 690), (xk-340-y_a, 900), (xm-150, ym+50)], 122, 88, rgb('d5412a'), 'tut', 1.15, tohum=9, ten=KISI['cocuk']['ten']) if mk < .8 else kol(b, [(xk-330-y_a, 690), (xk-300-y_a, 960), (lerp(xm-150, xk+60, sm(mk, .8, 1)), lerp(ym+50, 920, sm(mk, .8, 1)))], 122, 88, rgb('d5412a'), 'tut', 1.15, tohum=9, ten=KISI['cocuk']['ten'])); b.restore()
    if ac2 > 0: b.boya(dik(bol-9, -60, bol+9, H+60), LAKE, doku=None); b.altin(dik(bol-5, -60, bol+5, H+60), dolu=True, h=5)
    cerceve(b); return b, harman(dict(YAZ_L), dict(YAZ_L, kr=(1.16, 1.02, .82), ort=(.44, .44, .48)), ac2)
PLAN = [('biliyor', s0('I01')-.7, biliyor, dict(sure=1.1, aci=.2)), ('tiyatro', s0('I03')-.8, tiyatro, dict(sure=1.4, merkez=(960, 800), en=520)), ('isyan', s0('I04')-.6, isyan, dict(sure=1.2, merkez=(1200, 900), en=480)), ('soz', kel('I04', 'Bir gece')-.7, soz, dict(sure=1.1, merkez=(960, 760), en=440)), ('ayni_sabah', s0('I05')-.6, ayni_sabah, dict(sure=1.1, merkez=(960, 760), en=440)), ('iki_muhur', s0('I06')-.7, iki_muhur, dict(sure=1.2, merkez=(700, 420), en=460))]
