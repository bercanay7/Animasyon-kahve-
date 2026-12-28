"""N: Düzmece. Kilimin altından mor bir uç çıkar, kaybolur, on üç yıl sonra insan olur; akçe duvarı kapıyı örer; duvar yıkılır, mor dallara yürür."""
from ortak import *
import s_l, s_m, s_cd
from s_l import oturan
from erguvan import erguvan
GUM = rgb('d3d7dc')
KIM.update(koylu1=dict(y=dict(sakal=rgb('5a3a26'), sakalt='top', sboy=.55, ten=rgb('c98f66'), en=1.10, goz=1.05, tohum=101), bas=lambda c: bork(c, False, rgb('b8452f'), rgb('5a3a24'), 90, .62), kaf=rgb('5a6a4a'), kusak=HARDAL),
           koylu2=dict(y=dict(sakal=rgb('d0c8ba'), sakalt='uzun', sboy=.5, yas=1., ten=rgb('d8a67e'), en=.94, burun=1.25, goz=.95, tohum=102), bas=lambda c: bork(c, False, rgb('e6dcc4'), rgb('6a4a30'), 90, .62), kaf=rgb('4a6076'), kusak=SAFRAN))
def T0(): return z_('N01')-1.0
def T_per(): return s_('N04')+.10                                                            # Timur'un perdesi ancak çocuktan sonra iner
def T_kay(): return kel('N01', "Ankara'da")-.05                                               # uç geri çekilir
def T_cik(): return kel('N01', 'biri')-.55                                                    # yarıktan bir adam çıkar
def T_n2(): return z_('N02')-.45
def T_kac(): return kel('N02', 'Adam')-.10
def T_yag(i): return (kel('N02', 'salmasınlar')-.35, kel('N02', 'her yıl')+.05, kel('N02', 'üç yüz')-.05, kel('N02', 'akçe')-.05)[i]
def T_goz(): return z_('N03')-.70
def T_el(): return kel('N03', 'tarihçilerin')-.55
def T_ol(): return kel('N03', 'ölünce')-.30
def T_yik(): return kel('N03', 'salındı')-.10
def T_ort(): return kel('N03', 'Sonu')-.15
ALACA = isik_((.44, -.62, .54), (1.05, .74, .62), (.26, .24, .36), (.12, .06, .06), [], (1500, 420, 1500, ((255, 196, 130), (214, 104, 84), (70, 36, 74)), (0, .4, 1), .95), 1.05, ruz=.55)
GUN = dict(s_a.sur_isik(0)); GUN['nok'] = []
GECE_N = isik_((-.40, -.74, .54), (.66, .70, .90), (.20, .22, .34), (.05, .05, .07), [(960, 430, 380, 560, (.55, .40, .22))], (400, 260, 1500, ((150, 160, 200), (80, 84, 140), (26, 28, 60)), (0, .4, 1), .55), 1.08, ruz=.4)
# ---- ilk sahne: Timur'un çadırı iner, alacakaranlık çıkar
def _n_gok(b):
    gok(b, 1500, -300, rgb('b8606a'), rgb('f0a878'), 34, None, 15, tohum=22, ton=.06); [bulut(b, x, y, s, rgb('e9a68c'), .7, tohum=i+420, ic=rgb('ffe0b8'), en=1.6, h=6) for i, (x, y, s) in enumerate(((260, 190, 1.2), (1010, 120, .9), (1660, 230, 1.3)))]
    for P, c1, c2, s in (([(-420, 400), (200, 330), (700, 372), (1200, 318), (1800, 366), (2400, 320)], '6a4a6e', '5a3f66', 41), ([(-420, 470), (300, 430), (900, 452), (1500, 420), (2400, 456)], '6f5a5a', '5a5a5c', 42)): q = tepe(b, P, rgb(c1), h=5, kabH=18); tarla(b, q, P, s, rgb(c1), rgb(c2), 10, 120, .85, .2)
    [cadir(b, x, y, s, rgb(c), .8, i) for i, (x, y, s, c) in enumerate(((330, 446, .26, 'c9b48a'), (520, 452, .20, 'a8603a'), (1650, 440, .28, 'c9b48a')))]
def _n_yer(b): P = [(-420, 560), (300, 540), (1000, 556), (1700, 536), (2400, 556)]; q = tepe(b, P, rgb('4f4a3e'), h=10, kabH=24); tarla(b, q, P, 43, rgb('6a5a44'), rgb('4a5a44'), 10, 170, .9, .25); ot(b, np.linspace(-380, 2300, 26)+30*np.sin(np.arange(26)*2.7), 1068, 1.5, rgb('4f5a3a'), 44)
AX, AY = 1142, 918                                                                          # yarığın yeri
def ncam(t):
    a = s_('M04')+.9; K = [(a, (960, 660, 1.22)), (kel('N01', 'Mustafa')+.4, (1060, 700, 1.55)), (T_kay()+.6, (1080, 690, 1.62)), (z_('N04')+.2, (1150, 560, 1.95)), (s_('N04')+.05, (1150, 556, 2.05)), (T_cik()+.25, (1040, 640, 1.10)), (T_cik()+1.0, (1100, 560, 1.16)), (kel('N01', 'Mustafa', True)+.0 if False else kel('N01', 'benim')-.75, (1126, 540, 1.22)), (kel('N01', 'benim')-.15, (1142, 420, 1.92)), (T_n2(), (1142, 420, 2.0)), (T_n2()+.85, (1330, 480, 1.36)), (z_('N06')-1.0, (1343, 485, 1.39)), (z_('N06')+.05, (1157, 440, 15.)), (s_('N06')+.80, (1157, 440, 15.)), (T_kac()-.02, (1345, 486, 1.40)), (T_kac()+1.5, (OX+760, 600, 1.12)), (T_yag(0), (OX+960, 660, 1.24)), (T_yag(3)+.6, (OX+960, 690, 1.42)), (T_goz(), (OX+960, 700, 1.50)), (T_goz()+.95, (OX+960, 700, 3.0)), (T_el()+.2, (OX+960, 700, 3.15)), (T_el()+1.4, (OX+960, 704, 2.3)), (z_('N03')+5.4, (OX+960, 700, 2.45)), (T_ol()+.1, (OX+980, 590, 1.18)), (T_yik(), (OX+960, 590, 1.06)), (T_yik()+1.2, (OX+800, 640, 1.22)), (T_ort()+.35, (OX+760, 660, 1.32)), (T_ort()+1.7, (OX+800, 650, 1.22)), (T_ort()+4.2, (OX+960, 590, 1.0))]
    if t <= K[0][0]: return K[0][1]
    for (a, p), (c, q) in zip(K, K[1:]):
        if t < c: u = sm(t, a, c); z = math.exp(lerp(math.log(p[2]), math.log(q[2]), u)); return lerp(p[0], q[0], u), lerp(p[1], q[1], u), z
    return K[-1][1]
OX = 2700                                                                                  # surların dünyadaki yeri
def parcalar_(b, t):
    """Kilim parçaları; adam çıkarken ikiye çekilir, sonra tarlaya karışır."""
    a = sm(t, T_cik()-.35, T_cik()+.55); g = sm(t, T_cik()+.9, T_cik()+2.2); tt = min(t, s_('M04')+1.6)
    if g >= 1: return
    for z in (-1, 1):
        for i in s_m.sira(tt):
            b.save(); yan = -1 if s_m._merkez(i)[0]+s_m.parca_yer(i, tt)[0] < AX else 1
            if i == s_m.A_: b.kirp(dik(-600, -200, AX-6, 1500) if z < 0 else dik(AX-6, -200, 2600, 1500)); yan = z
            elif yan != z: b.restore(); continue
            b.tasi(yan*(150*a+300*g*0), 40*a+520*g*g); s_m._parcala(b, tt, (i,)); b.restore()
def mor_uc(b, t):
    """Yarıktan çıkan mor kumaş köşesi; Ankara'da yine kaybolur. Sağdaki parçanın altından çıkar."""
    a = kel('N01', 'Mustafa'); u = yay(t, a-.45, a+.55, .7)*(1-sm(t, T_kay()+.05, T_kay()+.85))
    if u <= .01: return
    f = [15*math.sin(t*4.2+i*.9) for i in range(7)]; X = lambda q: AX+170-q*u; y = AY-190                       # Ankara'da ipte kalan mor bezin aynısı
    p = egri([(AX+175, y-74, 's'), (X(150), y-66+f[1]), (X(300), y-86+f[2]), (X(450), y-58+f[3]), (X(610), y-92+f[4], 's'), (X(552), y+2+f[4]), (X(628), y+86+f[5], 's'), (X(450), y+84+f[3]), (X(300), y+58+f[2]), (X(150), y+82+f[1]), (AX+175, y+70, 's')]); q = _p(Color=renk((0, 0, 0), .5), MaskFilter=bul(18)); b.C.save(); b.C.translate(8, 26); b.C.drawPath(p, q); b.C.restore(); b.parca(p, MTF, 'atlas', 40, 40, 24); [b.kivrim([(X(90+150*k), y-70+f[k]), (X(130+150*k), y+f[k+1]), (X(100+150*k), y+70+f[k])], 30, 18, p) for k in range(4)]
    b.dikis(egri([(AX+150, y-48), (X(150), y-40+f[1]), (X(300), y-60+f[2]), (X(450), y-32+f[3]), (X(570), y-58+f[4])], False), kar(MTF, KEMIK, .5), 16, 12, 4.6)
    tt = min(t, s_('M04')+1.6); b.save(); b.kirp(dik(AX-6, -200, 2600, 1500)); s_m._parcala(b, tt, (s_m.A_,)); b.restore()
def cocuk_yarim(b, kim, x, y, s, yon, a=0., **k):
    """Çocuğun başı ve omuzları."""
    K = KIM[kim]; b.save(); b.tasi(x, y); b.olc(s*yon, s); g = egri([(-54, 70), (-120, 128), (-156, 300, 's'), (-170, 520, 's'), (170, 520, 's'), (156, 300, 's'), (120, 128), (54, 70)]); b.parca(g, K['kaf'], 'kadife', 50, 40, 26); b.parca(egri([(-30, 84, 's'), (0, 112), (34, 84, 's'), (26, 300), (28, 520, 's'), (-22, 520, 's'), (-20, 300)]), FIL, 'atlas', 53, 9, 5); [b.kordon(egri(P, False), rgb('c9a24a'), 7) for P in ([(-46, 90), (-22, 130), (-22, 520)], [(50, 90), (28, 130), (28, 520)])]
    cocuk_bas(b, kim, .84, a, **k); b.boya(daire(-30, 32, 20, 14), (220, 100, 80), .30, 8); b.boya(daire(58, 30, 13, 12), (220, 100, 80), .28, 7); b.restore()
def ucuncu(b, t):
    """N04: aynı yarıktan önce çocuk bakar: kitabın başındaki üçüncü."""
    a, e = z_('N04')-.45, s_('N04')+.10; u = yay(t, a, a+.75, .8)*(1-sm(t, e, e+.45))
    if u <= .01: return
    q = kel('N04', 'üçüncü'); x = 1262; b.save(); b.kirp(dik(-600, -900, 2600, 470)); cocuk_yarim(b, 'mustafa', x, lerp(690, 316, u), .74, -1, .05*math.sin(t*1.6)-.05, bak=(kf_(t, (a+.8, .7), (a+1.0, -.55), (q-.1, -.55), (q+.15, .05), (9e9, .05)), -.05), goz=1.34*kirp_goz(t, a+.92, q+.55), gozr=rgb('58a83e'), kas=.6, gul=1.6*sm(t, q, q+.35), agiz=0); b.restore()
    tt = min(t, s_('M04')+1.6); s_m._parcala(b, tt, (s_m.A_,))
def kf_(t, *K):
    for (a, p), (c, q) in zip(K, K[1:]):
        if t < c: return lerp(p, q, sm(t, a, c))
    return K[-1][1]
# ---- N06: onun gözünden. Örtünün aralığından kardeşine bakarız.
def goz_ortusu(b, us, al, t, T):
    """Yüzümüzdeki kumaş: üst kenar us, alt kenar al."""
    w = 6*math.sin(t*1.3)
    for P, z in ((egri([(-80, -120, 's'), (2000, -120, 's'), (2000, us+70, 's'), (1500, us+10+w), (960, us-16), (420, us+14-w), (-80, us+80, 's')]), -1), (egri([(-80, al-90, 's'), (420, al-10+w), (960, al+18), (1500, al-14-w), (2000, al-96, 's'), (2000, 1260, 's'), (-80, 1260, 's')]), 1)):
        b.parca(P, T if z > 0 else kar(T, SIYAH, .18), 'bez', 150, 60, 34, dokuH=1.3); y0 = al if z > 0 else us
        [b.kivrim([(-60, y0+z*(90+130*j)), (500, y0+z*(130+150*j)+w), (1000, y0+z*(150+150*j)), (1500, y0+z*(120+146*j)-w), (1990, y0+z*(70+130*j))], 60, 26, P) for j in range(4)]
        if z > 0: b.kordon(egri([(-80, al-90, 's'), (420, al-10+w), (960, al+18), (1500, al-14-w), (2000, al-96, 's')], False), ALTIN, 16, h=10)
def N6(w, *a): return kel('N06', w, *a)
def cocuk_an(t): return sm(t, N6('söylüyorsun')+.05, N6('söylüyorsun')+.45)*(1-sm(t, N6('Kardeşin')-.12, N6('Kardeşin')+.22))
def gozunden(t, S):
    a, e = z_('N06'), s_('N06'); ad, kd_, de = N6('Adını'), N6('Kardeşin'), N6('değilsin'); T = kar(KIM['mustafa']['sar']['col'], MTF, .30)
    def sahne_(cocuk_mu):
        b = Bez(S); yr = lerp(0, 1, sm(t, a+.7, ad)); ad_ = 7*math.sin((t-a)*7.6)*sm(t, a+.7, a+1.2)*(1-sm(t, ad-.3, ad)); gi = sm(t, de+.25, e+.55)
        b.save(); kamera(b, 960, 420, 1.28+.05*yr); bas(b, 'n_gok', _n_gok, pay=430); bas(b, 'n_yer', _n_yer, pay=430); b.restore(); s = lerp(1.22, 1.62, yr)-.16*gi; x, y = 990+240*gi, lerp(520, 470, yr)+ad_
        if cocuk_mu: cocuk_yarim(b, 'mehmed', x-10, y+34, s*1.20, -1, .03*math.sin(t*1.5), bak=(.02, .0), goz=1.34*kirp_goz(t, 757.95), kas=.7, gul=2.6, agiz=.05)
        else:
            sn = sm(t, ad+.05, ad+.5)*(1-sm(t, kd_-.1, kd_+.1)); hy = .075*math.sin((t-N6('sen'))*7.4)*sm(t, N6('sen')-.05, N6('sen')+.2)*(1-sm(t, de+.35, de+.7)); in_ = sm(t, de+.05, de+.55); yarim(b, 'mehmed', x, y, s, -1 if gi < .5 or True else 1, hy+.05*in_, uz=900, bak=(lerp(lerp(.45, -.02, sm(t, a+.5, a+.9)), .95, in_)+hy*3, lerp(-.02, .55, in_)), kas=lerp(.1, .75, sn)+.35*in_, cat=lerp(.45, 0., sn)-.45*in_*0, goz=lerp(1.0+.22*sn, .72, in_)*kirp_goz(t, a+1.4, kd_+.05), agiz=konus(t, N6('sen')-.02, de+.55)*.7)
        return b.dizi()
    c = cocuk_an(t); A = sahne_(False) if c < 1 else None
    if c > 0: D = sahne_(True); A = D if A is None else [np.where(c > .5, p, k) if i == 1 else (k*(1-c)+p*c+.5).astype(np.uint8) for i, (p, k) in enumerate(zip(D, A))]
    # aralık: açılır, bir kez kırpılır; adını söylerken örtü iner; sonunda yine örtülür
    ac = sm(t, a+.05, a+.55)*(1-.92*sm(t, a+.62, a+.72)*(1-sm(t, a+.76, a+1.0))); ka = sm(t, e+.12, e+.72); us = lerp(500, 236, ac); al = lerp(520, 700, ac); in2 = sm(t, ad-.12, ad+.45); us, al = lerp(us, 60, in2), lerp(al, 1250, in2); us, al = lerp(us, 505, ka), lerp(al, 515, ka)
    U = Bez(S, saydam=True); goz_ortusu(U, us, al, t, T); el = sm(t, ad-.75, ad-.15)*(1-sm(t, ad+.35, ad+.85))
    if el > 0: kol(U, [(1980, 1500), (1720, 1230), (lerp(1700, 1270, el), lerp(1340, al+30, el))], 250, 170, MTF, h=190, ten=KIM['mustafa']['y'].get('ten', TEN), els=4.2, a=-1.2, tut=True)
    return ustune(A, U), harman(harman(ALACA, GUN, .35*in2), s_cd.SICAK, .85*c)
def pov_g(t): return sm(t, z_('N06')-.34, z_('N06')-.04)*(1-sm(t, s_('N06')+.82, s_('N06')+1.10))
def golgeli(b, ciz, a, y0, y1, renk_=(34, 20, 52)):
    """Figürü ayrı katmana çizer, tepesinden aşağı koyultur: arkasından ışık alan adam. y0, y1 dünya yüksekliği."""
    if a <= .01: ciz(b); return
    f = Bez(b.S, saydam=True); m = b.C.getTotalMatrix(); [c.setMatrix(m) for c in f.k]; ciz(f); u, v = m.mapXY(0, y0).y(), m.mapXY(0, y1).y(); f.C.save(); f.C.resetMatrix(); f.C.drawPaint(skia.Paint(Shader=skia.GradientShader.MakeLinear([(0, u), (0, v)], [renk(renk_, a), renk(renk_, a*.92), renk(renk_, a*.22)], [0, .45, 1]), BlendMode=skia.BlendMode.kSrcATop)); f.C.restore(); b.save(); [(c.resetMatrix(), c.scale(b.S, b.S)) for c in b.k]; b.koy(f.resim(), 0, 0, b.S); b.restore()
def _pece(c):
    """Sarığın ucu yüzün alt yarısını örter: kim olduğu belli değil."""
    K = KIM['mustafa']; p = egri([(-94, -34, 's'), (-60, -2), (0, 14), (56, 6), (92, -30, 's'), (98, 40), (78, 104), (26, 146), (-34, 140), (-82, 96), (-102, 30)]); T = kar(K['sar']['col'], MTF, .30); c.parca(p, T, 'bez', 26, 30, 18); [c.kivrim([(-88+6*i, -10+22*i), (-20, 40+26*i), (84-6*i, 0+24*i)], 14, 9, p) for i in range(4)]; c.kordon(egri([(-94, -34), (-60, -2), (0, 14), (56, 6), (92, -30)], False), ALTIN, 5, h=3)
    q = dict(K['sar']); en, by = q.pop('en')*.76, q.pop('boy')*.76; sarik(c, -6, -76, en, by, tohum=K['y']['tohum'], **q)
KIM['mustafa_p'] = dict(KIM['mustafa'], bas=_pece)
def mustafa_(b, t):
    """Yarıktan doğrulan adam; yüzü gölgede kalır."""
    u = 1-(1-ln(t, T_cik(), T_cik()+1.0))**2.4; k = ln(t, T_kac(), T_kac()+1.75); gir = sm(t, T_kac()+1.45, T_kac()+1.75)
    if u <= 0 or t > T_kac()+2.2: return
    be = kel('N01', 'benim'); h = sm(t, be-.55, be-.1)*(1-sm(t, T_n2()+.5, T_n2()+.9)); kr = sm(t, kel('N02', '"düzmece"')-.05, kel('N02', '"düzmece"')+.35); s = lerp(1.08, .80, gir); X = lerp(AX, OX+960, k**1.35); Y = lerp(lerp(AY+620*(1-u), 1000, sm(k)), 984, gir); f = t*13*(0 < k < 1); ko = 0 < k < 1
    b.save(); (b.kirp(dik(-600, -900, 9000, AY-4)) if u < 1 else None); gz = lerp(.05, .75, sm(t, T_n2()+.3, T_n2()+.7))
    golgeli(b, lambda q: boydan(q, 'mustafa_p', X, Y, s, 1, ifade=dict(bak=(gz, .0), goz=.95*kirp_goz(t, be+.4, kel('N02', 'sahte')), kas=.3+.4*kr, cat=.2, agiz=konus(t, be-.55, s_('N01')), gozr=rgb('30302a')), kol1=((lerp(-34, -30, h), lerp(76, 72, h)), (lerp(18, 62, h)+30*math.sin(f)*ko, lerp(128, 62, h))), kol2=((40, 76), (36-30*math.sin(f)*ko, 130)), tut=(False, False), faz=f, yur=1.25*ko, egil=.10*ko, bas=.05*kr+.02*math.sin(t*1.2), t=t), max(.30*(1-.35*sm(k, .2, .6)), .97*sm(t, T_kac()+1.6, T_kac()+2.1)), Y-600*s, Y-250*s); b.restore()
def tanik(b, t):
    """İki köylü omuz başından bakar, birbirine döner."""
    c = kel('N01', 'çıktı')
    for x, k, yo, j in ((745, 'koylu1', 1, 0), (1545, 'koylu2', -1, 1)):
        u = yay(t, c-.35+.12*j, c+.35+.12*j, .7)*(1-sm(t, T_kac()+.2, T_kac()+.7))*(1 if j == 0 or t < T_n2()+.6 else 1-sm(t, T_n2(), T_n2()+.5))
        if u > .01: be = kel('N01', 'benim'); w = sm(t, be+.05, be+.35); yarim(b, k, x, lerp(1500, 640, u)+4*math.sin(t*1.5+j), .92, yo, (-.05+.03*math.sin(t*1.3+j)), uz=700, bak=(lerp(.75, .5, w), lerp(-.45, -.1, w)), kas=.4+.5*w, goz=(1.05+.1*w)*kirp_goz(t, c+1.1+j*.5, be+.9), agiz=.22*w)
def akce(b, x, y, r=30, a=0., en=1., h=60):
    b.save(); b.tasi(x, y); b.don(a); b.olc(max(.12, abs(en)), 1); q = _p(Color=renk((0, 0, 0), .35), MaskFilter=bul(7)); b.C.drawPath(daire(3, 7, r), q); b.parca(daire(0, 0, r), GUM, 'atlas', h, 7, 6, ton=('r', -r*.3, -r*.4, r*1.6, rgb('8e959e')), dokuH=.2); b.ip(daire(0, 0, r*.74), rgb('6f767e'), r*.07, .9, 1.6, .5); [b.ip(yol([(r*x0, r*y0) for x0, y0 in P]), rgb('5f666e'), r*.09, .9, 1.8, .5) for P in ([(-.26, -.34), (.02, -.30), (.28, -.36)], [(-.50, .02), (-.20, -.04), (.14, .04), (.50, -.02)], [(-.28, .36), (.04, .30), (.26, .36)])]; [b.ip(daire(r*x0, r*y0, r*.05), rgb('5f666e'), r*.06, .9, 1.6, .5) for x0, y0 in ((-.46, -.24), (.46, .26))]; b.restore()
def mehmed_on(b, t):
    """Mehmed ön planda; sahte akçeyi iki parmağıyla tutar, atar."""
    a = yay(t, T_n2()-.05, T_n2()+.75, .6)*(1-sm(t, T_kac()+.25, T_kac()+.9))
    if a <= .01: return
    dz, sh = kel('N02', '"düzmece"'), kel('N02', 'sahte'); X = lerp(2500, 1690, a); w = sm(t, sh-.55, sh-.10); g = sm(t, sh+.25, sh+.5); yarim(b, 'mehmed', X, 470+4*math.sin(t*1.4), 1.12, -1, .04*math.sin(t*1.2)-.05*g, uz=760, bak=(lerp(.75, .55, w)+.2*g, lerp(.05, .45, w)-.4*g), kas=.15+.4*w*(1-g), cat=.65, goz=1.0*kirp_goz(t, dz-.35, sh+.1), agiz=max(konus(t, dz-.2, dz+.75), konus(t, sh-.2, sh+.7)*.7))
    hx, hy = X-330-40*g, lerp(1100, 700, w)+36*g; kol(b, [(X-190, 760), (X-130, 1010), (hx, hy)], 118, 78, KIM['mehmed']['kaf'], h=100, ten=KIM['mehmed']['y'].get('ten', TEN), els=2.2, a=-2.5+.6*g, tut=g < .5)
    if w > .02 and g < .1: akce(b, hx-56, hy-54, 40, .2, 1., 120)
def ilk_akce(b, t):
    sh = kel('N02', 'sahte')+.32; u = ln(t, sh, sh+.62)
    if u > 0 and t < T_kac()+1.4: x = lerp(1300, AX+30, u); y = lerp(660, AY+18, u)-260*math.sin(u*math.pi)*(1-u*.3); akce(b, x, y, 34, t*3 if u < 1 else .3, math.cos(u*math.pi*5) if u < 1 else 1., 90)
# ---- surların dibi
def _n_sur(b): b.save(); s_a._sur(b); s_a._duvar(b, -460, 90, 560, 1120); s_a._duvar(b, 1830, 2380, 560, 1120); b.restore()
def _n_yol(b): s_a._yol_on(b); P = [(-460, 1000), (-80, 1000)]; [b.parca(yol([(x0, 1000), (x1, 1000), (x1, 1500), (x0, 1500)], True), rgb('8f7a42'), 'kece', 51, 10, 5) for x0, x1 in ((-460, -60), (1980, 2400))]
def ERGN(t): return [(x, y, s, to, yo, x) for x, y, s, to, yo in s_a.ERG_YER]
YX, YY = 520, 1012                                                                          # örtünün indiği yer
def ac_(x, t): d = abs(x-YX)/1300; T = T_ort()+1.35; return sm(t, T+1.9*d, T+1.9*d+1.7)
def sur_(b, t, on=True):
    """A03'ün surları; dallar N03'ün sonuna dek çıplaktır."""
    bas(b, 'n_surarka', s_a._sur_arka, pay=430); bas(b, 'n_sur', _n_sur, pay=430); kp = s_a.KAPI
    n = sm(t, T_kac()+.8, T_kac()+1.6)*(1-sm(t, T_yik()+.1, T_yik()+1.6)); b.save(); b.kirp(kp(2)); b.parca(kp(4), kar(rgb('f0c878'), rgb('2a2036'), n), 'bez', 20, 40, 0, kal=.5, ton=('r', 960, 760, 420, kar(rgb('fff0c8'), rgb('5a4058'), n))); (b.isik(kp(4), (255, 206, 120), .55*(1-n)) if n < 1 else None); [b.isik(yaprak(960, 700, a+.12*math.sin(t*.6), 620, 40), (255, 200, 110), .16*(1-n), 12) for a in np.linspace(.2, 6., 9)] if n < 1 else None
    if T_kac()+2.0 < t < T_yik()+.55: tutsak(b, t)
    b.restore(); bas(b, 'n_kapion', s_a._kapi_on, pay=430)
    for x, y, s, to, yo, x_ in ERGN(t):
        a = ac_(x_, t)
        if a <= 0: bas(b, f'n_dal', lambda c: [erguvan(c, X, Y, S_, 0., T_, 0., Y_) for X, Y, S_, T_, Y_ in s_a.ERG_YER], pay=430); break
        if a >= 1 and all(ac_(q[0], t) >= 1 for q in s_a.ERG_YER): bas(b, 'n_ergdip', s_a._erg_dip, pay=430); break
        erguvan(b, x, y, s, a, to, 0., yo)
    bos_taht(b, t); bas(b, 'n_yol', _n_yol, pay=430)
def yuz_yeri(t): return 960+3*math.sin(t*.9), 706+4*math.sin(t*1.3)
def cocuk_u(t): c = kel('N03', 'gerçek'); return sm(t, c-1.15, c-.45)*(1-sm(t, c+2.0, c+2.7))
def tutsak(b, t):
    """Kapının içinde Mustafa; gözleri C04'teki çocuğun gözleri."""
    x, y = yuz_yeri(t); g = T_goz(); u = cocuk_u(t); v = sm(t, T_kac()+2.0, T_yag(0)+.1); sk = lerp(.58, .86, v); y = lerp(650, y, v); o = dict(bak=(.25*math.sin(t*1.1)*(1-u)-.2*(t < g), lerp(-.35*(t < g), .0, sm(t, g-.2, g+.3))), goz=1.15*kirp_goz(t, g+1.5, g+3.0, g+5.2, g+6.9, T_yag(1)+.2, T_yag(3)-.2), kas=.45, gozr=rgb('58b03e')); koy_ = lerp(.97, .62, v)*(1-.72*sm(t, g+.2, g+.9))
    dn = max(.03, abs(math.cos(math.pi*u))); b.save(); b.tasi(x, 0); b.olc(dn, 1); b.tasi(-x, 0)                    # akçe gibi döner: öbür yüzünde çocuk
    if u < .5: golgeli(b, lambda q: yarim(q, 'mustafa', x, y, sk, -1, .02*math.sin(t), uz=560, **o), koy_, y-180, y+330)
    if u >= .5:
        b.kat(1); b.parca(dik(x-190, y-260, x+190, y+420), rgb('2a2036'), 'bez', 44, 20, 0, kal=.4); b.save(); b.tasi(x-2, y-4); b.olc(-1, 1); b.parca(egri([(-54, 70), (-120, 128), (-150, 300, 's'), (150, 300, 's'), (120, 128), (54, 70)]), MTF, 'kadife', 50, 40, 26); b.kordon(egri([(-44, 92), (4, 116), (56, 92)], False), rgb('c9a24a'), 7); cocuk_bas(b, 'mustafa', .84, .05*math.sin(t*1.3), bak=(.0, .0), goz=1.40*kirp_goz(t, g+3.0, g+5.2), gozr=rgb('58a83e'), kas=.75, gul=1.3, agiz=0)
        b.boya(daire(-30, 32, 20, 14), (220, 100, 80), .30, 8); b.boya(daire(58, 30, 13, 12), (220, 100, 80), .28, 7); b.restore(); b.restore()
    b.restore()
def _akceler():
    """Duvardaki akçeler: (x, y, yıl, sıra içindeki gecikme, tohum sayıları)."""
    r = _r(381); L = []; n = 0
    for j in range(13):
        for i in range(8 if j % 2 else 9): L.append((960+(i-(3.5 if j % 2 else 4))*46+r.uniform(-3, 3), 968-37*j+r.uniform(-2, 2), min(3, j*4//13), (j % 4)*.13+r.uniform(0, .16), r.uniform(-1, 1, 5)))
    return L
_AKL = _akceler()
def el_yeri(t):
    """Akçeyi döken yeşil kol: gelir, dört kez döker; Mehmed ölünce boşalır, düşer."""
    a = 1-(1-ln(t, T_yag(0)-.8, T_yag(0)-.1))**2; return a
def duvar(b, t):
    gz = T_goz(); w = sm(t, gz+.15, gz+.55); gen = sm(t, T_el()+.55, T_el()+1.3); x0, y0 = yuz_yeri(gz); rx, ry = lerp(0, 118, w), lerp(0, 36, w); rx, ry = lerp(rx, 128, gen), lerp(ry, 142, gen); yk = T_yik(); cy = y0-8+18*gen
    for k, (x, y, yil, gec, R) in enumerate(_AKL):
        T = T_yag(yil)+gec; u = ln(t, T-.42, T)
        if u <= 0: continue
        X, Y, a, en = x, y, .4*R[0], 1.
        if u < 1: X = lerp(1196+30*R[1], x, sm(u, 0, .8)); Y = lerp(410, y, u*u*.8+.2*u); a += 6*(1-u)*R[2]; en = math.cos((1-u)*9+R[3])
        d = ((x-x0+14)/max(1, rx))**2+((y-cy)/max(1, ry))**2 if rx > 1 else 9
        if d < 1:                                                                          # aralık: önce kendisi düşer, sonra bir el alır
            ilk = ((x-x0+14)/118)**2+((y-(y0-8))/36)**2 < 1; f = t-(gz+.15+.25*abs(R[1])) if ilk else t-(T_el()+.55+.6*abs(R[1]))
            if f <= 0: pass
            elif f > 1.1: continue
            else: X += 90*R[2]*f; Y += -60*f+900*f*f; a += 5*f*R[3]; en = math.cos(8*f)
        f = t-yk-.05-.45*(1-(968-y)/450)*.8-.10*abs(R[4])
        if f > 0:
            X += (260*R[1]+120*(1 if x > 960 else -1))*f*1.2; Y += -(170+160*abs(R[2]))*f+1250*f*f; a += 7*R[3]*f; en = math.cos(7*f*R[2]); yer_ = 1002+34*abs(R[0])
            if Y > yer_: Y = yer_; en = 1.; a = R[0]; X = x+(260*R[1]+120*(1 if x > 960 else -1))*.85
            so = 1-sm(t, T_ort()+1.6+.5*abs(R[4]), T_ort()+2.4+.5*abs(R[4]))
            if so <= 0: continue
            if so < 1:                                                                     # yerdeki akçe döner, öbür yüzü mor tomurcuktur
                (akce(b, X, Y, 27, a, math.cos(math.pi*(1-so)), 80+k % 5) if so > .5 else b.parca(daire(X, Y-60*(1-2*so), max(2, 26*math.sin(math.pi*so)), max(2, 24*math.sin(math.pi*so)*(1-so))), ERG_[k % 3], 'kadife', 100, 9, 8)); continue
        akce(b, X, Y, 27, a, en, 74+(12-k//9)*1.5)
    p = T_el()
    if p-.1 < t < p+1.9: q = sm(t, p, p+.55)*(1-sm(t, p+1.25, p+1.85)); hx, hy = lerp(1500, x0+118, q), lerp(1180, y0+26, q); cig_kol(b, [(hx+420, hy+330), (hx+230, hy+190), (hx, hy)], 86, 56, 130, 1.5, a=-2.5, tut=True); (akce(b, hx-26, hy-18, 27, .3, 1., 150) if t > p+.55 else None)
def yesil_kol(b, t):
    a = el_yeri(t)*(1-sm(t, T_goz()-.2, T_goz()+.4))+sm(t, T_ol()-.75, T_ol()-.15); ol_ = max(0, t-T_ol()-.15)
    if a <= .01 or ol_ > 1.0: return
    dk = max([0]+[1-abs(t-(T_yag(i)+.15))/.42 for i in range(4)]); x, y = lerp(1700, 1225, a), lerp(-60, 330, a); b.save(); (b.tasi(0, -500*ol_*ol_) if ol_ > 0 else None); kol(b, [(1720, -40), (1560, 190+40*ol_), (x+66, y)], 150, 108, KIM['mehmed']['kaf'], h=150, ten=KIM['mehmed']['y'].get('ten', TEN), els=2.4, a=2.9+.5*dk, tut=ol_ <= 0); b.restore()
    b.save(); b.tasi(x+10+60*0, y+30+1250*ol_**2); b.don(-.5-1.2*dk-3*ol_); do = 1-sm(t, T_yag(3), T_yag(3)+.6)*.75; b.parca(egri([(-20, -40), (22, -40), (46*do+14, 10), (54*do+14, 66), (0, 92*do+12), (-54*do-12, 66), (-44*do-12, 10)]), rgb('7a4a2a'), 'kadife', 158, 26, 20); b.kordon(yol([(-24, -34), (26, -34)]), ALTIN, 9, h=6); b.parca(egri([(-20, -40), (-34, -66), (0, -58), (34, -68), (24, -40)]), rgb('8a5a34'), 'kadife', 158, 10, 8); b.restore()
def imparator_(b, t):
    a = sm(t, T_kac()+.9, T_kac()+1.5)
    if a <= 0 or t > T_ort()+1.2: return
    e = max([0]+[1-abs(t-(T_yag(i)+.3))/.5 for i in range(4)]); sag = t > T_goz()+1.6; g = sm(t, T_ol()+.1, T_ol()+.6); X = 1340+520*(1-sm(t, T_goz()+1.6, T_goz()+2.5)) if sag else 612-520*sm(t, T_goz()+.7, T_goz()+1.6); kp = sm(t, T_kac()+1.2, T_kac()+1.5)*(1-sm(t, T_yag(0)-.5, T_yag(0))); so = 1-sm(t, T_ort()+.2, T_ort()+1.2)
    X += 640*(1-so); boydan(b, 'imparator', X, 1010, .98, -1 if sag and so >= 1 else 1, ifade=dict(bak=(.8, .15-.6*e*(not sag)-.5*g*(1-sm(t, T_yik(), T_yik()+.4))), kas=.35+.4*e+.4*g, gul=.6*(1-g), goz=kirp_goz(t, T_kac()+2.2, T_yag(1)-.2, T_yag(3)+.9, T_yik()+.9)), kol1=((-30, 76), (lerp(30, 46, e), 108-16*e)), kol2=((lerp(40, 58, kp), lerp(76, 44, kp)), (lerp(12, 104, kp), lerp(118, 34, kp))), tut=(True, kp < .5), faz=t*9, yur=1.*(0 < so < 1), t=t)
def yuruyen(b, t):
    """Duvar yıkılınca kapıdan çıkar, tahta yürür; ilk kez yüzü ışıktadır."""
    a = T_yik()+.35; u = ln(t, a, T_ort()+.25)
    if u <= 0 or t > T_ort()+.53: return
    s = lerp(.86, 1.05, sm(u, 0, .4)); X = lerp(960, YX+16, 1-(1-u)**1.4); f = t*7.5; boydan(b, 'mustafa', X, lerp(984, YY, sm(u, 0, .4)), s, -1, ifade=dict(bak=(.7, -.02-.5*sm(t, T_ort()-.15, T_ort()+.1)), goz=1.1*kirp_goz(t, a+.7), kas=.4+.5*sm(t, T_ort()-.15, T_ort()+.1), gul=.3, gozr=rgb('58b03e')), faz=f, yur=1.05*(u < .98), kol1=((-34, 76), (14+22*math.sin(f), 128)), kol2=((40, 76), (36-22*math.sin(f), 130)), tut=(False, False), t=t)
def bos_taht(b, t):
    """Yer çizgisinin ardından yükselen, sonra oraya inen boş taht."""
    a = yay(t, T_yik()-.2, T_yik()+.45, .7)*(1-sm(t, T_ort()+1.5, T_ort()+2.4))
    if a > .01: taht(b, 236, 1006+520*(1-a), .80, h=38)
def besinci(b, t):
    """Beşinci örtü: mor kumaş iner, kabarır, yassılır; kenarından iplikler dallara yürür."""
    T = T_ort(); d = dus_(t, T, T+.55); x, y = YX, YY; e = sm(t, T+.75, T+1.55); cek = sm(t, T+1.75, T+2.75); so = 1-sm(t, T+3.0, T+3.9)
    if t < T or so <= 0: return
    H = lerp(560, 26, e)*(1-.5*cek); w = lerp(172, 330, e)*(1-cek); y0 = y-980*(1-d); s_ = 8*math.sin(t*2.7)*(1-e); L = 40*(1-d)
    h1 = lerp(330, 22, e); hb = lerp(86, w*.5, e)
    sr = lerp(1.14, 1., e); bo_ = 1.
    p = egri([(x-w*1.30, y0+26+L, 's'), (x-w*1.12, y0-h1*.35), (x-w*.98, y0-h1*.92), (x-w*.80, y0-lerp(400, 24, e)), (x-hb*bo_+s_, y0-lerp(432, 25, e)), (x-hb*1.12*sr+s_, y0-H*.95), (x-hb*.80*sr+s_, y0-H*1.08), (x+s_, y0-H*1.13), (x+hb*.80*sr+s_, y0-H*1.08), (x+hb*1.12*sr+s_, y0-H*.95), (x+hb*bo_+s_, y0-lerp(432, 25, e)), (x+w*.80, y0-lerp(400, 24, e)), (x+w*.98, y0-h1*.92), (x+w*1.12, y0-h1*.35), (x+w*1.30, y0+26+L, 's'), (x+w*.7, y0+40), (x, y0+30), (x-w*.7, y0+42)])
    if t > T+1.3:                                                                          # iplikler yer boyunca ağaçlara
        for i, (X, Y, S_, to, yo) in enumerate(s_a.ERG_YER):
            q = abs(X-x)/1300; g = ln(t, T+1.15+.2*q, T+1.45+1.9*q); P = ornek([(x+(40 if X > x else -40), y+6), ((x+X)/2, y+30+10*(i % 3)), (X, Y+2), (X, Y-70*S_)], 60)
            if g > 0: k0 = min(int(59*(1-so)), int(60*g)-2) if so < 1 else 0; b.save(); b.kordon(yol(P[max(0, k0):max(2, int(60*g))]), ERG[i % 3] if False else MTF, 10, met=0, h=8); r = _r(391, i); [b.parca(daire(*(P[k]+[r.uniform(-12, 12), r.uniform(-12, 6)]), r.uniform(7, 13)), ERG_[int(r.integers(0, 3))], 'kadife', 96, 7, 7) for k in range(4, int(59*g), 4) if k >= k0]; b.restore()
    if cek >= .985: return
    b.save(); q = _p(Color=renk((0, 0, 0), .4), MaskFilter=bul(22)); b.C.drawPath(egri([(x-w*1.4, y+30), (x, y+4), (x+w*1.4, y+30), (x, y+60)]), q); b.parca(p, MTF, 'kadife', 90, 60*(1-e)+14, 44*(1-e)+8); [b.kivrim([(x+k*w*.25+s_, y0-H*.95), (x+k*w*.62, y0-H*.45), (x+k*w*1.0, y0+16)], 26, 15*(1-e)+3, p) for k in (-1, -.5, 0, .5, 1)]; b.kordon(egri([(x-w*1.35, y0+26+L, 's'), (x-w*.7, y0+42), (x, y0+30), (x+w*.7, y0+40), (x+w*1.35, y0+26+L, 's')], False), rgb('c9a24a'), 7)
    if e > .2: r = _r(392); [b.parca(daire(x+r.uniform(-1.1, 1.1)*w, y0+r.uniform(-H*.2, 26), r.uniform(8, 16)*sm(e, .2+.05*i % .6, .5+.05*i % .6)), ERG_[i % 3], 'kadife', 100+i, 8, 8) for i in range(26)]
    b.restore()
ERG_ = [rgb(c) for c in ('b04a9a', 'c868b0', '96408c')]
def yaprak_yag(b, t):
    T = T_ort()+2.3
    if t < T: return
    r = _r(395)
    for i in range(46):
        x, h, v, f, z = r.uniform(-80, 2000), r.uniform(700, 900), r.uniform(60, 120), r.uniform(0, 6.3), r.uniform(.8, 1.6); q = (t-T-r.uniform(0, 2.6)); 
        if q < 0: continue
        Y = h-150+v*q; X = x+26*math.sin(q*1.7+f)-18*q; a = sm(q, 0, .5)*(1-sm(Y, 985, 1030))
        if a > .02: b.parca(yaprak(X, Y, q*2.1+f, 23*z, 9*z*abs(math.cos(q*2.6+f))+1.5), ERG_[i % 3], 'atlas', 130, 4, 4, a=a)
def n3(b, t):
    """N03'ün sonu: A03'ün suru, kapısı açık, dibinde erguvanlar. Kamera (960, 590, 1.0)'da durur."""
    if t < T_ort()+4.2: x, y, z = ncam(t); b.save(); kamera(b, x-OX, y, z)
    else: b.save(); kamera(b, 960, 590, 1.)
    sur_(b, t); imparator_(b, t); (duvar(b, t) if t > T_yag(0)-.5 else None); yuruyen(b, t); besinci(b, t); yesil_kol(b, t); yaprak_yag(b, t); b.restore(); return n3_isik(t)
def n3_isik(t):
    n = sm(t, T_goz()-.6, T_goz()+.5)*(1-sm(t, T_ol()-.3, T_yik()+.9)); L = harman(GUN, GECE_N, n); return harman(L, s_a.sur_isik(t), sm(t, T_ort()+1.5, T_ort()+3.6))
def n12(b, t):
    """Yarık, alacakaranlık, Mehmed; sonra surlara koşu."""
    c = ncam(t); b.save(); kamera(b, *c); d = sm(t, T_per(), T_cik()+.92); d1 = sm(t, T_per(), T_cik()+.25); x1 = c[0]+960/c[2]
    if c[0]-960/c[2] < 2330:
        if d < 1: bas(b, 'n_gok', _n_gok, pay=430) if d > 0 else None; b.save(); b.kirp(dik(-600, -500, 2600, 400+900*sm(t, T_per()+.4, T_cik()+.92))); b.save(); b.tasi(0, 1500*d1**2.2); b.save(); b.kirp(dik(-600, -900, 2600, 400)); bas(b, 'm_kyer', s_m._klm_yer, pay=400); b.restore(); b.restore(); b.restore(); b.save(); b.kirp(dik(-600, 398+900*sm(t, T_per()+.4, T_cik()+.92), 2600, 1800)); bas(b, 'm_kyer', s_m._klm_yer, pay=400); b.restore()
        else: bas(b, 'n_gok', _n_gok, pay=430)
        g = sm(t, T_cik()-.6, T_cik()+.9)
        if g > 0: bas(b, 'n_yer', _n_yer, pay=430, y=560*(1-g))
        parcalar_(b, t); mor_uc(b, t); ucuncu(b, t); tanik(b, t) if t < T_n2()+.7 else None
        if t < T_kac(): mustafa_(b, t)
        ilk_akce(b, t); (tanik(b, t) if t >= T_n2()+.7 else None)
    if x1 > OX-540:
        b.save(); b.tasi(OX, 0); sur_(b, t); imparator_(b, t); b.restore(); b.parca(dik(OX-520, -400, OX-400, 1200), rgb('6a4a36'), 'iplik', 60, 40, 24, aci=1.57)
    if t >= T_kac(): mustafa_(b, t)
    mehmed_on(b, t); b.restore(); return harman(harman(s_m.KLM, ALACA, d), GUN, sm(c[0], 1500, 2900))
def sahne(t, S):
    b = Bez(S)
    g = pov_g(t)
    if g >= 1: A, L = gozunden(t, S); return A, L, None
    if g > 0: L1 = n12(b, t); A, L = gozunden(t, S); return [np.where(g > .5, p, k) if i == 1 else (k*(1-g)+p*g+.5).astype(np.uint8) for i, (p, k) in enumerate(zip(A, b.dizi()))], harman(L1, L, g), None
    if t < T_kac()+1.75: return b, n12(b, t), None
    return b, n3(b, t), None
kare = kareci(sahne)
def olay():
    a = kel('N01', 'Mustafa'); T = T_ort(); return [(a-.4, 'kumaş çıkar', .5, .8), (T_kay()+.1, 'kumaş çekilir', .5, .7), (T_kay()+.5, 'perde iner', .6, 1.2), (T_cik(), 'kilim aralanır', .5, .8), (T_cik()+.3, 'biri doğrulur', .6, .8), (kel('N02', 'sahte')+.3, 'akçe fırlar', .5, .3), (kel('N02', 'sahte')+.94, 'akçe düşer', .5, .3), (T_kac(), 'koşan adım', .6, 1.7)]+[(T_yag(i)-.1, 'akçe yağar', .7, .7) for i in range(4)]+[(T_goz()+.3, 'akçe kayar', .5, .4), (T_el()+.6, 'akçe alınır', .4, .3), (T_ol()+.1, 'kese düşer', .5, .6), (T_yik(), 'akçe duvarı yıkılır', .9, 1.2), (T, 'ağır kumaş iner', .8, .6), (T+.8, 'kumaş yassılır', .5, .8), (T+1.4, 'tomurcuk patlar', .5, 3.)]
