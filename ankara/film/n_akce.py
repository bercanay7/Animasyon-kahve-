"""J12-J14: babasının tahtı, darphane, müzede tırnak kadar bir gümüş. Akçenin üstünde Musa ile babası; Mehmed'in yeşil teyeli ise Musa'nın elinde sökülür."""
from ortak import *
from s_h import kf
from s_n import akce
from s_l import oturan
from n_izin import _gumus, CX, CY, R, GUM_
K12 = lambda s, son=False: ykel('J12', s, son)
K13 = lambda s, son=False: ykel('J13', s, son)
K14 = lambda s, son=False: ykel('J14', s, son)
def T0(): return y0('J12')-1.3
def T_or(): return K12('para')-.55                                                         # darphane
def VUR(): a = K12('para'); return (a+.12, a+.62, a+1.12)
def T_mu(): return y0('J13')-.75                                                           # müze
def T_yk(): return K13('Üstünde')-.55                                                      # akçe bütün kare
# ---- taht
def _salon(b): otag_ici(b, rgb('4a1420'), rgb('8a5a1c'), 5, 800, rgb('5a2a22'))
def taht_(b, t):
    T = T0(); u = sm(t, K12('babasının')-.2, T_or()); b.save(); kamera(b, 960, lerp(560, 590, u), lerp(1.02, 1.42, u)); bas(b, 'aksalon', _salon, 1.2, pay=170); b.isik(daire(960, 620, 420), (255, 190, 90), .16, 160); taht(b, 960, 980, 1.42); ot = sm(t, T+.1, T+.5)
    oturan(b, 'musa', 960, 980, 1.42, 1, ifade=dict(bak=kf(t, (T, (0., -.1)), (K12('tahtına')-.2, (-.75, .55)), (K12('tahtına')+.5, (.75, .55)), (T_or(), (.1, 0))), cat=.25, kas=.15, goz=1.*kirp_goz(t, K12('tahtına')+.15)), kol1=((-50, 86), (-104, 150)), kol2=((52, 86), (108, 150)), t=t); b.restore()
TAHT_L = isik_((-.40, -.70, .58), (1.10, .86, .62), (.28, .25, .30), (.10, .07, .05), [(960, 420, 380, 760, (.40, .26, .12))], (960, 240, 1500, ((255, 214, 150), (170, 96, 70), (50, 26, 40)), (0, .42, 1), .6), 1.04, ruz=.2)
# ---- darphane
def _darp(b):
    b.parca(tum(), rgb('5a4438'), 'keten', 0, 1, 0, dokuH=.5); r = _r(781)
    for j in range(-1, 8):
        x = -160+r.uniform(-60, 0)
        while x < 2100: w = r.uniform(130, 210); b.parca(dik(x+4, 112*j+5, x+w-4, 112*j+107, 12), kar(rgb('6e5344'), rgb('4a372e'), r.random()), 'keten', 8, 12, 8, dokuH=.45); x += w
    P = egri([(1330, 900, 's'), (1330, 470), (1380, 350), (1560, 280, 's'), (1740, 350), (1790, 470), (1790, 900, 's')]); b.parca(P, rgb('3a231c'), 'bez', 20, 20, -14); b.kordon(P, rgb('a4563e'), 22, h=14, met=0); b.parca(dik(-80, 880, 2000, 1200), rgb('3f322b'), 'kece', 14, 10, 6)
def darp(b, t):
    V = VUR(); v = [t-a for a in V]; sar = max([math.exp(-q*9)*(q >= 0) for q in v]); a = V[2]; sic = sm(t, a+.05, a+1.25); b.save(); b.tasi(0, 7*sar*math.sin(t*70)); kamera(b, *kf(t, (T_or()-.3, (930, 600, 1.30)), (a, (940, 610, 1.42)), (a+1.2, (960, 560, 1.30)))); bas(b, 'akdarp', _darp, 1.2, pay=170)
    fl = .85+.15*math.sin(t*13)*math.sin(t*5.3); P = egri([(1350, 890, 's'), (1390, 760), (1450, 700+20*math.sin(t*7)), (1500, 610+26*math.sin(t*9)), (1560, 540+30*math.sin(t*8)), (1620, 620+24*math.sin(t*10)), (1680, 690+20*math.sin(t*6)), (1740, 770), (1770, 890, 's')]); b.parca(P, rgb('e2632a'), 'atlas', 30, 30, 20); b.parca(egri([(1430, 890, 's'), (1470, 780), (1560, 660+26*math.sin(t*9+1)), (1650, 780), (1690, 890, 's')]), rgb('f7c04a'), 'atlas', 40, 26, 16); b.isik(P, (255, 150, 60), .55*fl, 26)
    # örs: kütük, demir, alt damga
    b.C.drawPath(daire(960, 1010, 330, 40), _p(Color=renk((0, 0, 0), .4), MaskFilter=bul(20))); b.parca(egri([(790, 800, 's'), (1130, 800, 's'), (1160, 1010, 's'), (960, 1034), (760, 1010, 's')]), rgb('6e4526'), 'iplik', 46, 40, 26, aci=1.57); b.kordon(yol([(778, 890), (1144, 890)]), rgb('4a4650'), 22, h=10, met=0); b.parca(egri([(700, 700, 's'), (1130, 690, 's'), (1260, 712), (1130, 760), (1060, 806, 's'), (850, 806, 's'), (800, 760), (706, 748, 's')]), rgb('5b606c'), 'atlas', 60, 24, 18); b.parca(dik(890, 664, 1030, 700, 6), rgb('7d8390'), 'atlas', 72, 12, 10)
    # çekiç: soldan inen kol
    an = min([1.05]+[1.05*sm(a_-t, 0, .20) if t < a_ else 1.05*sm(t, a_+.06, a_+.30) for a_ in V[:2]]+[1.05*sm(V[2]-t, 0, .20) if t < V[2] else 1.25*sm(t, V[2]+.06, V[2]+.6)]) if t < V[2]+.3 else 1.25*sm(t, V[2]+.06, V[2]+.6)          # iki vuruşun arasında kol en yakın vuruşa uyar, sıçramaz
    b.save(); b.tasi(330, 800); b.don(-an); b.tasi(-330, -800); kol(b, [(120, 1010), (330, 830), (600, 640)], 130, 88, rgb('6a5a48'), h=90, ten=rgb('c98d63'), els=2.4, a=-.40, tut=True); b.save(); b.tasi(630, 632); b.don(.02); b.parca(dik(-60, -15, 330, 15, 8), rgb('8a5a30'), 'iplik', 104, 10, 9); b.parca(dik(268, -84, 392, 48, 14), rgb('4d525e'), 'atlas', 122, 20, 18); b.restore(); b.restore()
    if sar > .03 and t > V[0]: [b.isik(daire(960+(q-3.5)*(70+260*(1-sar)), 640-(90+30*(q % 3))*(1-sar)*3*sar-20*(q % 2), 7*sar+2), (255, 214, 120), .95*sar, 2) for q in range(8)]; b.isik(daire(960, 660, 130), (255, 220, 150), .5*sar, 50)
    if t < a+.05: (akce(b, 960, 662, 40, 0, 1., 110) if False else b.parca(daire(960, 656, 46, 13), GUM_, 'atlas', 96, 8, 8))
    b.restore(); return sic
def sicra(b, t):
    """Pul örsten sıçrar, dönerek büyür, kareyi doldurur; ortasında söz verilen adın teyeli belirir."""
    a = VUR()[2]+.05; u = ln(t, a, a+1.35)
    if u <= 0: return 0.
    q = sm(u); r = math.exp(lerp(math.log(46*1.42), math.log(R*1.0), q)); X = 960; Yy = lerp(700, 540, q)-330*math.sin(math.pi*u)*(1-q*.6); c = math.cos(3*math.pi*(1-u)**1.0*1.0) if u < 1 else 1.; f = sm(t, a+.85, a+1.35)
    if f > 0: b.kat(f); bas(b, 'akzem', _zem2, 1.2, pay=170); b.restore()
    b.save(); b.tasi(X, Yy); b.olc(max(.06, abs(c)), 1); b.olc(r/R); b.tasi(-CX, -CY); b.C.drawPath(daire(CX+14, CY+24, R+4), _p(Color=renk((0, 0, 0), .45), MaskFilter=bul(26))); bas(b, 'sgum', _gumus, 1.4)
    g = sm(t, K12('Mehmed')-.35, K12('adı')+.5); (teyel(b, t, g) if g > 0 else None); b.restore(); return f
def _zem2(b):
    b.parca(tum(), rgb('3a2226'), 'kadife', 0, 1, 0); r = _r(782); [b.kivrim(egri([(x, -40), (x+r.uniform(-60, 60), 540), (x+r.uniform(-90, 90), 1120)], False) if False else [(x, -40), (x+r.uniform(-60, 60), 540), (x+r.uniform(-90, 90), 1120)], 60, 9) for x in range(-40, 2000, 210)]
YF = None
def harf(m, x, y, boy):
    """Yazının harf yolları ve toplam eni."""
    f = skia.Font(skia.Typeface.MakeFromFile(os.path.join(YER, 'font', 'EBGaramond_500Medium.ttf')), boy); G = f.textToGlyphs(m); E_ = f.getWidths(G); X = x-sum(E_)/2; O = []
    for g, w in zip(G, E_): p = f.getPath(g); p.offset(X, y); O.append((p, X, w)); X += w
    return O, sum(E_)
MY_ = 700; MB = 128
def teyel(b, t, u, sok=0.):
    """Mehmed adı: yalnız yeşil teyel. u: dikiliş, sok: sağdan sökülüş; ardında iğne delikleri kalır."""
    O, w = harf('Mehmed', CX, MY_, MB); x0 = CX-w/2
    if sok > 0: [b.dikis(p, rgb('7a828d'), 3.2, 9.5, 3.4, .75, .6) for p, *_ in O]
    s = x0+(w+30)*u-(w+30)*sok; b.save(); b.kirp(dik(x0-20, MY_-160, s, MY_+60)); [b.dikis(p, rgb('1f7a49'), 11, 5, 7, 1., 3.) for p, *_ in O]; b.restore(); return s
# ---- müze
def _muze(b):
    b.parca(tum(), rgb('2b303c'), 'kece', 0, 1, 0); b.parca(dik(-60, 800, 1980, 1200), rgb('1f232d'), 'kece', 8, 10, 6); b.parca(egri([(520, 720, 's'), (1400, 720, 's'), (1470, 1010, 's'), (450, 1010, 's')]), rgb('5a1a2a'), 'kadife', 40, 40, 22); b.kordon(egri([(520, 720, 's'), (1400, 720, 's'), (1470, 1010, 's'), (450, 1010, 's')]), ALTIN, 8)
    b.parca(dik(420, 1006, 1500, 1090, 6), rgb('6a4426'), 'iplik', 60, 16, 12); b.parca(egri([(800, 716, 's'), (1120, 716, 's'), (1160, 890, 's'), (760, 890, 's')]), rgb('7a2438'), 'kadife', 58, 40, 30)
def muze(b, t):
    T = T_mu(); n = K13('tırnak')-.25; cx, cy, z = kf(t, (T-.3, (960, 620, 1.02)), (n, (960, 660, 1.20)), (T_yk()-.35, (960, 716, 1.5)), (9e9, (960, 716, 1.5))); v = sm(t, T_yk()-.45, T_yk()+.55); (cx, cy, z) = (cx, lerp(cy, 800+(540-540)/1., min(1, v*2.2)), math.exp(lerp(math.log(z), math.log(R*1.10/36), v**1.6))) if v > 0 else (cx, cy, z); b.save(); kamera(b, cx, cy, z); bas(b, 'akmuze', _muze, 1.6, pay=170); b.isik(egri([(860, -60), (1060, -60), (1260, 900), (660, 900)]), (255, 236, 200), .20, 60)
    b.parca(dik(1180, 850, 1390, 940, 4), rgb('efe6d0'), 'keten', 74, 8, 5, dokuH=.4); [b.ip(yol([(1200, y), (1200+w, y)]), rgb('6a5a4a'), 5, .9, 3, .4) for y, w in ((874, 150), (894, 120), (914, 160))]
    pr = .5+.5*math.sin(t*2.); b.C.drawPath(daire(966, 812, 38), _p(Color=renk((0, 0, 0), .4), MaskFilter=bul(8))); b.save(); b.tasi(960, 800); b.olc(36/R); b.tasi(-CX, -CY); bas(b, 'sgum', _gumus, 1.4); b.restore(); (b.isik(daire(948, 784, 9), (255, 255, 255), (.35+.3*pr)*(1-v), 5) if v < 1 else None)
    e = sm(t, n, n+.5)*(1-sm(t, T_yk()-.55, T_yk()-.1))                                   # bir başparmak: tırnak kadar
    if e > 0:
        x, y = 1046+420*(1-e), 838+330*(1-e); b.save(); b.tasi(x, y); b.don(-.62); TN = rgb('d9a680'); [b.parca(egri([(30, y0_), (78+w_, y0_-26), (118+w_, y0_+6), (112+w_, y0_+48), (60, y0_+66), (20, y0_+50)]), kar(TN, (255, 240, 225), .04*k_), 'ten', 96+k_*4, 24, 16) for k_, (y0_, w_) in enumerate(((306, 40), (240, 52), (174, 56), (108, 44)))]; b.parca(egri([(-44, 0), (-34, -44), (0, -60), (34, -44), (46, 0), (52, 120), (90, 420, 's'), (-90, 420, 's'), (-50, 120)]), TN, 'ten', 120, 34, 26); b.parca(egri([(-28, -6), (-24, -36), (0, -48), (24, -36), (28, -6), (0, 6)]), rgb('f3d6c0'), 'atlas', 150, 10, 8); b.kivrim([(-34, 74), (0, 82), (34, 74)], 7, -9); b.restore()
    # camın kenarları ve yansıması
    b.kordon(dik(470, 250, 1450, 1010, 10), rgb('b8c4d0'), 9, h=12, met=.6); b.isik(egri([(560, 270, 's'), (690, 270, 's'), (560, 700, 's'), (500, 700, 's')]), (220, 235, 255), .10, 6); b.restore()
def yazilar(b, u1, u2, par=0.):
    k = kar(rgb('4b525d'), rgb('b8892f'), .0); (yazi(b, 'Musa', CX, 470, 176, k, u1, 'atlas', 104, tohum=2) if u1 > 0 else None); (yazi(b, 'Bayezid\'in oğlu', CX, 568, 82, k, u2, 'atlas', 100, tohum=3) if u2 > 0 else None)
MUZE_L = isik_((-.20, -.78, .58), (.92, .92, .96), (.22, .24, .30), (.06, .06, .08), [(960, 800, 200, 620, (.60, .52, .40))], None, 1.06, ruz=0., parla=.9)
def iki_at(b, u, t):
    """Kenar halkasının iç yanında kabartma: iki at, bir tahtırevan, yanında yürüyen biri."""
    b.save(); b.tasi(CX, 356); b.olc(.30); b.kat(u); C = rgb('8b939e'); at(b, -290, 100, .74, -1, t*4, col=C, yele=rgb('6d7580'), dizgin=C, yur=.5, ortu=C, t=t); at(b, 290, 100, .74, -1, t*4+2, col=C, yele=rgb('6d7580'), dizgin=C, yur=.5, ortu=C, t=t); b.restore(); b.restore()
def yakin(b, t):
    """Akçe bütün karede: adlar kabarır, yeşil teyel sökülür."""
    T = T_yk(); a, c, d = K13('Musa'), K13("Bayezid'in"), K14('kardeşini'); bz = K14('Bu'); bi = K14('bırakan'); z = kf(t, (T, (960, 540, 1.10)), (y1('J13'), (960, 540, 1.16)), (d-.2, (960, 560, 1.18)), (K14('yazmamıştı', True), (1010, 610, 1.30)), (bi+.6, (1130, 640, 1.22)), (y1('J14')+.05, (1130, 650, 1.24)), (y1('J14')+1.15, (960, 540, 1.04)), (y1('J14')+3., (960, 540, 1.04))); b.save(); kamera(b, *z); bas(b, 'akzem', _zem2, 1.2, pay=170); b.C.drawPath(daire(CX+14, CY+24, R+4), _p(Color=renk((0, 0, 0), .45), MaskFilter=bul(26))); bas(b, 'sgum', _gumus, 1.4)
    yazilar(b, sm(t, a-.25, a+.45), sm(t, c-.2, c+.75)); par = sm(t, K14('Babasını')-.1, K14('Babasını')+.3)*(1-sm(t, d-.4, d)); (b.isik(dik(690, 500, 1230, 590, 20), (255, 206, 110), .42*par, 24) if par > 0 else None)
    g = sm(t, d-.75, d-.05); sok = sm(t, K14('yazmamıştı')-.15, bz+.1); s = teyel(b, t, g, sok) if g > 0 else 0; el = sm(t, d+.15, K14('yazmamıştı')-.15)
    if el > 0:
        O, w = harf('Mehmed', CX, MY_, MB); x0 = CX-w/2; br = sm(t, bi-.05, bi+.35); ge = sm(t, bi+.9, bi+1.6); so = 5*math.sin(t*1.5); hx, hy = lerp(2100, 1360, el)+130*sok, lerp(1160, 742, el)-30*sok+so; hx0 = hx; hx += 520*ge; hy += 300*ge
        # iplik: sökülen uçtan ele; bırakılınca kıvrılıp düşer
        L_ = 260+520*sok; n = 40; q = np.linspace(0, 1, n); A = np.array([min(s, x0+w+10), MY_-20]); E = np.array([hx-46, hy+4]); sark = lerp(26, 120, sok); P = A+(E-A)*q[:, None]; P[:, 1] += sark*np.sin(math.pi*q)+7*np.sin(q*15-t*3)*sok; P[:, 0] += 16*np.sin(q*19+1)*sok
        if br > 0: dY = ln(t, bi, bi+1.1)**2; F = np.stack([hx0-90+52*np.cos(q*17)*(1-.3*q)-40*q, 830+60*np.sin(q*17)*.45+34*q], 1); P = P*(1-sm(br))+(P*(1-br)+F*br)*sm(br); P[:, 1] += 30*math.sin(math.pi*br)
        b.C.drawPath(yol(P+np.array([5, 9])), _p(Color=renk((0, 0, 0), .35), Style=skia.Paint.kStroke_Style, StrokeWidth=7, MaskFilter=bul(4))); b.ip(yol(P), rgb('1f7a49'), 8, 1., 6, .5)
        K = KIM['musa']; kol(b, [(hx+760, hy+420), (hx+400, hy+200), (hx+70, hy+30)], 170, 104, K['kaf'], h=150, ten=K['y']['ten'], els=3.2, tut=br < .4, a=math.pi+.42)
    b.restore()
YK_L = isik_((-.50, -.62, .60), (1.20, 1.10, .96), (.32, .33, .38), (.09, .08, .08), [], (700, 160, 1700, ((255, 246, 224), (214, 200, 190), (110, 96, 110)), (0, .5, 1), .34), 1.0, ruz=.06, parla=.95)
DARP_L = isik_((-.42, -.66, .60), (.72, .62, .56), (.22, .19, .22), (.10, .06, .04), [(1500, 620, 300, 980, (1.0, .50, .20))], None, 1.06, ruz=0., parla=.8)
def isikli(b, L, t, S): return np.asarray(isikla(b, L, t, S))
def kare(t, S=1.):
    To, Tm, Ty = T_or(), T_mu(), T_yk()
    if t < To+.30:
        a = Bez(S); taht_(a, t); A = isikli(a, TAHT_L, t, S)
        if t < To-.05: return A
    if t < Tm+.5:
        b = Bez(S); darp(b, t); f = sicra(b, t); B = isikli(b, harman(DARP_L, YK_L, f), t, S)
        if t < To+.30: import gecisler; return gecisler.savur_(A, B, (t-To+.05)/.35, t, S)
        if t < Tm: return B
    if t < Ty+.75:
        c = Bez(S); muze(c, t); C = isikli(c, MUZE_L, t, S)
        if t < Tm+.5: u = (t-Tm)/.5; import gecisler; return gecisler.disk(B, C, u, t, S, a=(960, 540, R), b=((960-960)*1.0+960, 540+(800-625)*1.03, 37), tur=0)
        if t < Ty+.45: return C
    d = Bez(S); yakin(d, t); D = isikli(d, YK_L, t, S)
    if t < Ty+.75: u = sm(t, Ty+.45, Ty+.75); return (C*(1-u)+D*u).astype(np.uint8)
    return D
