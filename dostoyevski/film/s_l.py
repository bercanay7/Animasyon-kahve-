"""L-M: Demet. Kayıp dakikaları başkaları saklar. Sana verilen dakika da kutuda, çiçeklerin arasında."""
from s_k import *
from s_a import kutu, kutu_on, kapak_resmi, yolcu_kurye, cam_agaci
from s_j import _geceg, _evler, _cadde_kar
LAKEL = lambda t, a, e: dict(key=(-.25, -.5, .8), kr=(1.04, .92, .72), ort=(.38, .34, .34), cila=.42, cx=lerp(200, 1700, ln(t, a, e)), esik=.92, kos=.4, parla=.6)
def kutuya(t, S):
    """L01: kamera geri çekilir; bütün film kutunun kapağıymış. Hatırlıyor musun?"""
    a = s0('L01'); return kutu(t, S, u=1-sm(t, a-.5, a+2.6))
MAD = [(372, 330), (960, 330), (1548, 330), (666, 760), (1254, 760)]; RAD = 196
def _esya(b, i, x, y, s, t):
    """Beş küçük şey: tane, serçe, eldivenli çocuk, genç asker, arı. (x,y) madalyonun ortası, s yarıçap/196."""
    b.save(); b.tasi(x, y); b.olc(s)
    if i == 0: b.boya(daire(0, 0, 200), rgb('cfc8d2'), doku='kumas', aci=.3); [b.sis(ince(P, 30), rgb('8d7f96'), .5, 10) for P in ([(-200, 60), (0, -60), (200, -90)], [(-160, 190), (40, 90), (210, 70)])]; b.sis(daire(8, 14, 90), rgb('6a5a7a'), .4, 16); kristal(b, 0, 0, 120, 1, .1+.04*math.sin(t))
    elif i == 1: b.boya(daire(0, 0, 200), rgb('8aa4cc'), doku='tem', ton=(0, -200, 0, 200, rgb('f0d0b0'))); b.boya(dik(-200, 90, 200, 210), SIYAHK, h=8, kab=20, doku='kumas'); b.altin(yol([(-200, 91), (200, 91)]), 4); serce(b, 6, 92, 1.75, 1, t, 1)
    elif i == 2: b.boya(daire(0, 0, 200), rgb('b8a4c4'), doku='tem', ton=(0, -200, 0, 200, rgb('f2cfa0'))); cocuk_omuzda(b, -30, 240, .52, t, uz=300)
    elif i == 3: b.boya(daire(0, 0, 200), rgb('98a4c8'), doku='tem', ton=(0, -200, 0, 200, rgb('f0d0a8'))); b.save(); b.tasi(30, 6); er_bust(b, 0, 0, .78, -1, t, 1.); b.restore()
    else: b.boya(daire(0, 0, 200), SIYAHK, doku='kumas', aci=.4); b.sis(daire(0, 0, 150, 100), rgb('4a4260'), .6, 40); ari(b, 0, 6, 2.0, t if (t % 1.6) < .5 else 0., -.05); [kristal(b, x_, y_, 16, 1, x_, False) for x_, y_ in ((-110, -90), (120, 90), (96, -110))]
    b.restore()
def madalyon(b, i, x, y, r, t, u=1., g=0.):
    if u <= 0: return
    q = r*sm(u); O = daire(x, y, q); b.sis(daire(x+6, y+10, q), (0, 0, 0), .5, 14); b.save(); b.kirp(O); _esya(b, i, x, y, r/196., t); b.restore(); b.altin(O, 8, 1); b.altin(daire(x, y, max(2, q-13)), 2.2, .9); (b.isik(daire(x, y, q*1.12), (255, 196, 100), .30*g, 30) if g > 0 else None)
def _lake_z(b): b.boya(tum(), LAKE, doku='duz'); b.sis(daire(960, 520, 900, 480), rgb('241418'), .8, 200); [sus(b, X, Y, 1.5, a_, k, 2.6, .5) for X, Y, a_, k in ((150, 170, .5, 1), (1770, 170, math.pi-.5, -1), (150, 920, -.5, -1), (1770, 920, math.pi+.5, 1))]
def _lake_b(b): b.boya(tum(), LAKE, doku='duz'); b.sis(daire(960, 520, 900, 480), rgb('241418'), .8, 200)
L2T = lambda: [kel('L02', w) for w in ('Kolunda', 'Kenarda', 'Omuzda', 'Tüfeği', 'Bir de')]
def bes_sey(t, S):
    """L02: beş küçük resim, siyah lakede altın çerçeveli."""
    b = Lake(S); T = L2T(); a = s0('L02'); e = s1('L02'); g0 = kel('L03', 'O arada'); kat(b, 'lake_b', _lake_b); b.save(); kamera(b, 960, 545, 1+.05*sm(t, e-.4, g0+2.6)); ge = lambda i: max(0, 1-abs(t-(g0+.15+.42*i))/.55)          # "hepsi bir daha geçti": ışık birinden ötekine
    [madalyon(b, i, *MAD[i], RAD*(1+.05*ge(i)), t, ln(t, T[i]-.15, T[i]+.65), max(1-sm(t, T[i]+.6, T[i]+1.8), 1.5*ge(i))) for i in range(5)]; b.restore(); cerceve(b); return b, LAKEL(t, a, e)
# ---- L03: aynı yerlere bir daha bakmak
def _isaret(b, x, y, r, u, i, t):
    """Sahnede gözden kaçan yer: çevre kararır, altın halka oturur; köşede hangi resim olduğu."""
    R = lerp(900, r, u); CE = (lambda q: dik(x-(R+q)*.98, y-(R+q), x+(R+q)*.98, y+(R+q)*1.12, 46)) if i == 2 else (lambda q: daire(x, y, R+q)); d = skia.Path(); d.addRect(skia.Rect.MakeLTRB(-60, -60, W+60, H+60)); b.sis(skia.Op(d, CE(0), skia.PathOp.kDifference_PathOp), LAKE, .66*u, 26); b.altin(CE(0), 8, u); b.altin(CE(14), 2.4, .8*u); b.isik(CE(-.1*R), (255, 210, 130), .10*u, 40)     # yüzün çevresi köşeli: yuvarlağı hale gibi okunuyordu
def geri_bak(i):
    AD = ('şarkı', 'Arı', 'Kızakta', 'Kar tanesi', 'Kırmızı')
    def f(t, S):
        a = kel('L03', AD[i]); q = t-a; u = sm(q, .0, .8)
        if i == 0: T = kel('J01', 'bağıra')+.6+q; b, L = sarki(T, S); x, y, r = 1424+44, 492, 128
        elif i == 1:
            p0, p1 = kel('I03', 'sahnenin')-.6, kel('I03', 'affım')+.9; T = p0+(p1-p0)*(.34+.05*q); b, L = tiyatro(T, S); v = ln(T, p0, p1); a0, e0 = s0('I03'), s1('I03'); X_, Y_, z = tiyatro.ari; x, y, r = 960+(X_-980)*z, 540+(Y_-560)*z, 150
        elif i == 2: T = kel('J04', 'Ağabeyinin')+.6+q*.6; b, L = kolda(T, S); x, y, r = 1310, 420, 300
        elif i == 3: T = kel('J04', 'Ağabeyinin')+2.7+q*.6; b, L = kolda(T, S); x, y, r = 770, 850, 130
        else: T = kel('J04', 'Pencereleri')-.4+q*.6; b, L = evin_onu(T, S); x, y, r = 940, 700, 175
        _isaret(b, x, min(y, 900), r, u, i, t); return b, L
    f.__name__ = f'geri{i}'; return f
GB = [geri_bak(i) for i in range(5)]
geri0, geri1, geri2, geri3, geri4 = GB
def gormezdi(t, S):
    """L04: başı önde yürür; altın küçük şeyler yanından geçer, görmez."""
    b = Lake(S); a = s0('L04'); e = s1('L04'); y = kel('L04', 'İnsan'); cx = 600+(t-a+1)*150; kat(b, 'geceg', _geceg); b.save(); b.tasi(960, 540); b.olc(1.12); b.tasi(-960, -600); dizi_sar_(b, 'evler', _evler, cx*.7, 1.6); dizi_sar_(b, 'cadde_kar', _cadde_kar, cx, 1.6); b.restore(); X = 700
    for i, (x0, yy, r) in enumerate(((1250, 900, 1), (1750, 330, 4), (2250, 760, 0), (2700, 930, 0), (3150, 300, 4))):
        x = x0-(t-a+1)*168; g = .5+.5*math.sin(t*2+i)
        if not -200 < x < W+200: continue
        b.isik(daire(x, yy, 90), (255, 200, 110), .30+.12*g, 30); (serce(b, x, yy+24, .74, -1, t, i) if r == 1 else ari(b, x, yy, 1.0, t, 0) if r == 4 else kristal(b, x, yy, 46, 1, .2))
    adam(b, X, 1010, 1.10, 1, 'yasli', CEKETY, uz=1250, yur=cx/44., basa=.24, egil=.05, kol1=((-230, 480), (60, 560)), kol2=((230, 480), (200, 600)), el1='tut', ifade=dict(goz=.5*goz_kirp(t, 4), bak=(.3, .9), kas=.15, cat=.5, gul=-.2, golge=.4)); nefes(b, X+110, 330, t, .9, a=.5, tohum=3); kar_yag(b, t, 140, 78, 70, (2, 6), -90, .9); cerceve(b); return b, dict(GECEK, kr=(.66, .66, .82), ort=(.32, .32, .44))
def saklayanlar(t, S):
    """L05: üç pencere, üç kişi; her biri onun unuttuğu bir şeyi tutuyor."""
    b = Lake(S); a = s0('L05'); T = [kel('L05', 'Fısıldadığı'), kel('L05', 'Beş'), kel('L05', 'Yeminini')]; kat(b, 'lake_b', _lake_b); q = 2.5*math.sin(t*1.4); C = [('mombe', rgb('5a6a52'), rgb('7aa8c8'), 'f4d8a4'), ('anna', SIYAHE, rgb('8a8a5c'), 'd8c48c'), ('mihail', rgb('4a6a5e'), rgb('b4694a'), 'e0a070')]
    for i, (k, c, z0, z1) in enumerate(C):
        u = sm(t, T[i]-.4, T[i]+.6); x = 340+620*i
        if u <= 0: continue
        G = dik(x-262, 124, x+262, 916, 10); b.save(); b.tasi(0, 60*(1-u)); b.kat(u) if u < 1 else None; b.save(); b.kirp(G); b.boya(G, z0, doku='tem', ton=(0, 100, 0, 960, rgb(z1))); yn = 1 if i < 2 else -1; X = x-20*yn; Y = 400+q*(1-2*(i % 2)); g = sm(t, T[i]+.3, T[i]+1.6)
        bust(b, X, Y, 1.12, yn, c, NAR if i == 0 else SUT, None, KISI[k]['ten'], yaka=('dik', 'gomlek', 'halat')[i], uz=700, omuz=.86 if i == 1 else 1., apolet=i == 0); bas_(b, X+5*yn, Y+4, 1.12, yn, .10, k, golge=.25, goz=.72*goz_kirp(t, 60+i), bak=(.4, .8), gul=.3, kas=.3); xx, yy = x+20*yn, 800; b.isik(daire(xx, yy-40, 150, 120), (255, 196, 100), .34*g, 60)
        if i == 0: demetc(b, xx, yy+20, 1.05, .05, t, 1., 1., bas_n=1)
        elif i == 1: kagit(b, [(xx-110, yy-120), (xx+110, yy-120), (xx+120, yy+40), (xx-120, yy+40)], 97, satir=6); [b.altin(daire(xx-64+32*j, yy-150, 9), dolu=True, a=g, h=5) for j in range(5)]
        else: kagit(b, [(xx-104, yy-130), (xx+104, yy-130), (xx+112, yy+40), (xx-112, yy+40)], 98, satir=7, col=rgb('e6cc98'), murek=rgb('6a4a2c')); ciz(b, [egri([(xx, yy-60), (xx-16, yy-92), (xx-52, yy-98), (xx-70, yy-72), (xx-56, yy-38), (xx, yy+8), (xx+56, yy-38), (xx+70, yy-72), (xx+52, yy-98), (xx+16, yy-92), (xx, yy-60)], False)], g, 5, 1)
        P1, P2 = (([(X-150, Y+340), (X-150, yy+140), (xx-46, yy+66)], [(X+176, Y+350), (X+190, yy+150), (xx+52, yy+88)]) if i == 0 else ([(X-150*yn, Y+340), (X-196*yn, yy+90), (xx-116*yn, yy+(10 if i == 1 else -20))], [(X+160*yn, Y+350), (X+214*yn, yy+110), (xx+118*yn, yy+(16 if i == 1 else 30))])); [kol(b, P_, 124, 80, c, 'tut', (1.0, .92, 1.10)[i], ten=KISI[k]['ten'], yon=yn*k_, tohum=5+i+4*k_, omz=True) for P_, k_ in ((P2, -1), (P1, 1))]; b.restore(); [b.boya(egri([(x+k_*264, 124, 's'), (x+k_*92, 124, 's'), (x+k_*150, 250), (x+k_*226, 420), (x+k_*232, 560), (x+k_*264, 566, 's')]), rgb(('8c3a34', '4a5a44', '7a4a2e')[i]), h=9, kab=30, doku='kumas') for k_ in (-1, 1)]; [b.altin(egri([(x+k_*92, 126), (x+k_*150, 250), (x+k_*226, 420), (x+k_*232, 560)], False), 2.4, .8) for k_ in (-1, 1)]; b.boya(skia.Op(dik(x-284, 102, x+284, 938, 12), G, skia.PathOp.kDifference_PathOp), rgb('5a3426'), h=9, kab=14, doku='tem'); b.altin(G, 4, 1); b.boya(dik(x-306, 916, x+306, 952, 6), rgb('6a4030'), h=9, kab=14, doku='tem'); [fir(b, p_, (240, 244, 252)) for p_ in (egri([(x-304, 918, 's'), (x-150, 896), (x+60, 902), (x+190, 892), (x+304, 918, 's'), (x, 926)]), egri([(x-290, 104, 's'), (x-140, 78), (x+40, 86), (x+170, 74), (x+290, 104, 's'), (x, 112)]))]; b.restore() if u < 1 else None; b.restore()
    cerceve(b); return b, dict(LAKEL(t, a, s1('L05')), kr=(1.08, .96, .78), ort=(.42, .38, .38))
def demet_(t, S):
    """L06: çocuk mektubu çiçeğe saklamıştı; senin beş küçük şeyin de aynı demette."""
    b = Lake(S); a = s0('L06'); h = kel('L06', 'Hani'); d = kel('L06', 'ben de'); e = s1('L06'); kat(b, 'lake_z', _lake_z); z = 1.02+.07*sm(t, a, e+1); b.save(); kamera(b, 960, 540, z); g = sm(t, d-.6, e); b.isik(daire(960, 470, 460, 360), (255, 180, 90), .10+.14*g, 130); mk = sm(t, h+.2, h+1.6); demetc(b, 960, 840, 2.75, .02*math.sin(t*.9), t, 1., mk, bas_n=1, kurdele=1)
    HD = [(600, 330), (1330, 330), (800, 176), (1130, 176), (1400, 560)]; r_ = [.42, .42, .44, .42, .42]
    for i in (0, 1, 2, 3, 4):
        (b.altin(ince([(960+6*(i-2), 800), (lerp(960, HD[i][0], .55)+18*(i-2), 600), HD[i]], 7, 40), dolu=True, a=.9*sm(t, d-.2+.30*i, d+.8+.30*i), h=3) if t > d-.2+.30*i else None)
        t0 = a-.4+.16*i; u = ln(t, t0, t0+.7); v = sm(t, d-.5+.30*i, d+.7+.30*i); x0, y0 = MAD[i]; x0 = lerp(960, x0, 1.12); x, yy = lerp(x0, HD[i][0], v), lerp(y0, HD[i][1], v)-120*math.sin(math.pi*v); madalyon(b, i, x, yy, RAD*lerp(.62, r_[i], v), t, u, .6*math.sin(math.pi*v)) if u > 0 else None
    b.restore(); cerceve(b); return b, dict(LAKEL(t, a, e), kr=(1.14, 1.0, .80), ort=(.44, .40, .40))
def isikli_pencere(kx, dy):
    """_evler'deki ışıklı pencerelerin yeri (dizi_sar_ ile aynı kayma)."""
    x = 0; r = rg(12, 4); i = 0; L = []; m = kx % 2048
    while x < 2048:
        w = min(2048-x, int(r.uniform(260, 360))); w = 2048-x if 2048-x-w < 200 else w; h = r.uniform(420, 560); n = int(w//78)
        L += [(x+w*(k+.5)/n-m+2048*c, 800-h+92+118*j+dy) for j in range(3) for k in range(n) if rg(i, j, k).random() > .52 for c in (0, 1, 2)]; x += w; i += 1
    return [p for p in L if -40 < p[0] < 1960]
def sehir(t, S):
    """L07: gece şehri. Bir pencerede, sonra ötekinde altın bir nokta: birinde duruyor. Pencereler yıldızlara karışır."""
    b = Lake(S); a = s0('L07'); d = kel('L07', 'şu an'); e = s1('L07'); u = sm(t, a-.6, e+2.2); kat(b, 'geceg', _geceg); z = lerp(2.3, 1.0, u); cy = lerp(560, 380, u); b.save(); kamera(b, 960, cy, z)
    for s, (dy, kx) in enumerate(((-60, 700), (90, 1500))): b.save(); b.tasi(0, dy); dizi_sar_(b, 'evler', _evler, kx, 2. if z > 1.5 else 1.4); b.restore(); (b.sis(dik(-200, 200, W+200, 1200), rgb('16233f'), .38, 80) if s == 0 else None)
    r = rg(15, 6); PN = sorted(isikli_pencere(1500, 90), key=lambda p: math.hypot(p[0]-960, p[1]-560))      # altın noktalar gerçekten pencerelerin içinde durur
    for i, (x, y) in enumerate(PN):
        t0 = d-1.2+3.4*r.random() if i else a+.4; w = sm(t, t0, t0+.8)
        if w > 0: b.isik(daire(x, y+6, 34 if i else 52), (255, 206, 120), .60*w*(.8+.2*math.sin(t*2+i)), 14); b.altin(daire(x+9, y+12, 7. if i else 9), dolu=True, a=w, h=5)
    b.restore(); kar_yag(b, t, 110, 79, 40, (2, 5), -18, .9); cerceve(b); k = sm(t, e+1.5, e+3.2); b.sis(tum(), (0, 0, 0), k, 1) if k > 0 else None; return b, dict(GECEK, ort=(.34, .34, .46))
# ---- M: kapanış kartı
def _esik(b):
    """Karlı eşik: ışıklı kapı, tokmak; sağ yan gece göğü (bitiş ekranına yer)."""
    b.boya(dik(-60, -60, 700, 900), rgb('6e5a5e'), h=4, kab=24, doku='tem', ton=(0, 0, 700, 0, rgb('4a4258'))); r = rg(6, 6)
    for j in range(8):
        X = -60+r.uniform(0, 80)
        while X < 700: w = r.uniform(110, 190); q = dik(X+4, 10+112*j, min(698, X+w-4), 112+112*j, 8); b.sis(q, rgb('8a7478') if r.random() > .5 else rgb('5a4a54'), .4, 5); b.kabart(q, 3, 5); X += w
    K_ = egri([(150, 900, 's'), (150, 330), (220, 170), (370, 110), (520, 170), (590, 330), (590, 900, 's')]); b.boya(K_, rgb('3a2018'), h=10, kab=20, doku='tem'); k = egri([(184, 900, 's'), (184, 340), (246, 204), (370, 148), (494, 204), (556, 340), (556, 900, 's')]); b.boya(k, rgb('9c3a2a'), h=8, kab=30, doku='tem', aci=1.5); b.altin(k, 3.4, .95); b.boya(egri([(246, 330), (280, 240), (370, 196), (460, 240), (494, 330), (370, 344)]), rgb('ffcf78'), h=4, kab=10, doku=None); b.altin(egri([(246, 330), (280, 240), (370, 196), (460, 240), (494, 330), (370, 344)]), 4); [b.altin(yol([(370, 340), (x, y)]), 3, .9) for x, y in ((290, 244), (370, 200), (450, 244))]; b.altin(yol([(370, 356), (370, 890)]), 2.4, .7); [b.altin(dik(x0, y0, x1, y1, 8), 2.4, .8) for x0, y0, x1, y1 in ((212, 400, 350, 620), (390, 400, 528, 620), (212, 660, 350, 870), (390, 660, 528, 870))]
    b.boya(dik(100, 896, 660, 940, 4), rgb('8a7a80'), h=9, kab=14, doku='tem'); fir(b, egri([(96, 902, 's'), (240, 884), (500, 886), (664, 902, 's'), (380, 912)]), (244, 246, 252))
def kart(t, S):
    """M01: kutu eşikte. Kapı tokmağı bir kez vurur; ayak izleri ve uzaklaşan kızak. Sağda bitiş ekranına yer kalır."""
    b = Lake(S); a = s0('M01'); k = kel('M01', 'kapını'); e = s1('M01'); kat(b, 'geceg', _geceg); b.boya(egri([(-60, 760, 's'), (700, 740), (1300, 762), (1980, 744, 's'), (1980, 800, 's'), (-60, 800, 's')]), rgb('5a74a4'), h=4, kab=20, doku='kar'); [cam_agaci(b, x, 770, s, i, 1.) for i, (x, s) in enumerate(((800, .8), (900, 1.1), (1780, 1.0), (1880, .75)))]; kat(b, 'cadde2', lambda l: karyer(l, [(-80, 800), (420, 790), (960, 806), (1500, 792), (2000, 800)], tohum=59, n=10, isilti=100)); kat(b, 'esik', _esik); b.isik(yol([(184, 940), (556, 940), (980, 1100), (60, 1100)], True), (255, 190, 90), .28+.03*math.sin(t*3), 40); kz = ln(t, a-1, SONU); xk = lerp(1050, 1660, kz); kizak(b, xk, lerp(812, 772, kz), lerp(.30, .15, kz), t, xk*6, yolcu=yolcu_kurye, tohum=2)
    [b.cizgi(egri([(1040, 830+k_*7), (lerp(1040, xk, .5), lerp(826, 800, .5*kz+.2)+k_*4), (xk-40*lerp(1, .5, kz), lerp(816, 776, kz)+k_*3)], False), rgb('5a74a8'), lerp(5, 3, kz), .7) for k_ in (-1, 1)]      # kızağın izi
    for i in range(13): u = i/12; x, y = lerp(640, 1040, u), lerp(1010, 828, u**.7); s = lerp(1., .28, u); b.sis(daire(x+(16 if i % 2 else -16)*s, y, 17*s, 9*s), rgb('5a74a8'), .8, 2.5*s); b.kabart(daire(x+(16 if i % 2 else -16)*s, y, 17*s, 9*s), -5, 4)
    # tokmak
    vu = max(0, math.sin((t-k)*17))*sm(t, k-.02, k)*(1-sm(t, k+.75, k+.8)); b.altin(daire(438, 560, 17), dolu=True, h=8); b.save(); b.tasi(438, 562); b.don(-.35*vu); b.altin(daire(0, 40, 26, 34), 9, 1.); b.altin(daire(0, 74, 9), dolu=True, h=6); b.restore()
    # serçe kutuya konar, seker, kapağı gagalar; sonra kapı aralanır, ışık kutunun üstüne düşer
    q0 = e+.5; T = t-q0; g_ = sm(T, 4.6, 7.4)
    if g_ > 0: w = 46*g_; b.boya(dik(370-w*.5, 352, 370+w*.5, 892, 2), rgb('ffd68a'), h=2, kab=8, doku=None); b.isik(dik(370-w*1.6, 340, 370+w*1.6, 900, 30), (255, 200, 110), .55*g_, 34); b.isik(yol([(352, 900), (388, 900), (388+230*g_, 1090), (352-230*g_, 1090)], True), (255, 200, 110), .45*g_, 22)
    b.save(); b.tasi(372, 852); b.olc(.40); b.sis(daire(10, 96, 330, 30), (0, 0, 0), .55, 16); q = np.array([(-250, -110), (250, -110), (312, 30), (-312, 30)], float); kutu_on(b, q, 92); b.save(); m = skia.Matrix(); m.setPolyToPoly([skia.Point(0, 0), skia.Point(W, 0), skia.Point(W, H), skia.Point(0, H)], [skia.Point(*p) for p in q.tolist()]); b.ekle(m); b.kirp(tum()); kapak_resmi(b, 3., 300.); cerceve(b); b.restore(); b.restore()
    if T > 0:
        from kadin import serce, ucan
        KX, KY = 322, 826; u = ln(T, 0, 1.15)
        if u < 1: v = sm(u); ucan(b, lerp(1180, KX, v), lerp(330, KY, v)-90*math.sin(math.pi*v), .76, -1, T*30, -.25*(1-v))
        else: i = min(2, int((T-1.6)/.62)) if T > 1.6 else 0; f = ln(T, 1.6+.62*i, 1.85+.62*i); x = KX+44*(min(i, 2)+(sm(f) if i < 2 and T > 1.6 else 0)); hop = 22*math.sin(math.pi*f)*(T > 1.6 and i < 2); gg = max(0, math.sin((T-3.4)*15))*(3.4 < T < 4.25); b.save(); b.tasi(x, KY-hop); b.don((.34*gg) if T < 5 else -.10*sm(T, 5, 5.4)); serce(b, 0, 0, .76, 1, 0. if T < 3.2 else t, 1, golge=0); b.restore()
    kar_yag(b, t, 120, 80, 36, (2, 6), -14, .9); cerceve(b); ac_ = 1-sm(t, a-1.5, a-.3); b.sis(tum(), (0, 0, 0), ac_, 1) if ac_ > 0 else None; son = sm(t, SONU-1., SONU-.05); b.sis(tum(), (0, 0, 0), son, 1) if son > 0 else None; return b, dict(GECEK, kr=(.62, .62, .82), ort=(.30, .32, .46), noktalar=[(370, 300, 220, 900, (1.3, .8, .4))])
_l3 = [kel('L03', w)-.45 for w in ('şarkı', 'Arı', 'Kızakta', 'Kar tanesi', 'Kırmızı')]
def once_(t, S): return bes_sey(t, S)
PLAN = [('kutuya', s0('L01')-1.2, kutuya, dict(sure=1.3, merkez=(960, 540), en=500)), ('bes_sey', s0('L02')-.6, bes_sey, dict(sure=1.0, merkez=(960, 540), en=460))]+[(f'geri{i}', _l3[i], GB[i], dict(sure=.7, aci=(.2, 3., .1, 3.1, .3)[i])) for i in range(5)]+[('gormezdi', s0('L04')-.6, gormezdi, dict(sure=1.0, aci=0.)), ('saklayanlar', s0('L05')-.7, saklayanlar, dict(sure=1.2, aci=3.14)), ('demet', s0('L06')-.6, demet_, dict(sure=1.1, merkez=(960, 700), en=460)), ('sehir', s0('L07')-.8, sehir, dict(sure=1.4, merkez=(960, 420), en=500)), ('kart', s0('M01')-1.5, kart, None)]
