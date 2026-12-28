"""I: denizin üstündeki gemi ve dipteki saray, perde, tören, son gecenin dansı; J01'e kadar aynı güverte."""
from kara import *; from kara import _d, _pen; from saat import Z, kel; from s_f import konus; from s_d3 import _ust; import s_h
from kisi import ustluk, Omurga
a_ = lambda i: Z[i][0]; b_ = lambda i: Z[i][1]
def T_i1(): return b_('H07')+2.75
def T_i2(): return a_('I02')-1.75
def T_i3(): return a_('I03')-1.0
def T_i4(): return a_('I04')-1.35
def t_kop(): return kel('I04', 'Bilmediği')+.5
def T_i5(): return a_('I05')-1.5
def t_guv(): return kel('I05', 'kız')-.4
def t_son(): return a_('J01')-2.6                                                          # fenerler sönmeye başlar
def saf(t):
    """Şafağın ilerleyişi: 0 gece, 1 güneş doğmuş."""
    return .16*sm(t, a_('J01')+1.0, b_('J01')+1)+.30*sm(t, a_('J03')-1, b_('J03')+1)+.24*sm(t, a_('J04'), a_('J06'))+.30*sm(t, kel('J07', 'Güneş')-1.2, kel('J07', 'Güneş')+3.)
# ---- güverte
UF = 560                                                                                    # ufuk
def gok_j(c, t, g):
    ust = kar(rgb('141b3c'), rgb('6f8fc0'), g**1.3); alt = kar(kar(rgb('33427e'), rgb('b8788f'), min(1, g*2.4)), rgb('fbd9a6'), max(0, g*1.7-.7)); zemin(c, ust, (0, 0, 0, UF, alt)); yildizlar(c, t, 80, 8, 500, .9*(1-min(1, g*1.6)))
def ufuk(c, t, g, x=1330, y=UF):
    """Doğudaki mercan çizgi: önce ince, sonra kalın."""
    if g <= .005: return
    w = 260+1500*min(1, g*1.8); h = 3+34*min(1, g*1.5); parla(c, x, y, 260+700*g, MERCAN, .55*min(1, g*6)); p = skia.Path(); p.moveTo(x-w, y+2); p.quadTo(x, y-2*h, x+w, y+2); p.close(); c.drawPath(p, boya(kar(MERCAN, rgb('ff9a5c'), g), min(1, g*9)))
def deniz_j(c, t, g, y=UF, k=3):
    R_ = ((rgb('263f7c'), rgb('5c86a8')), (rgb('1f3468'), rgb('3f7793')), (rgb('182a56'), rgb('2f6a80')), (rgb('132247'), rgb('24586e')))
    for i in range(k): dalga_kati(c, y+[0, 52, 130, 250][i], [6, 9, 13, 18][i], 380+60*i, t*(.8+.1*i)*(-1)**i+i, kar(*R_[i], min(1, g*1.1)), 10+5*i, 6+i)
def fener_dizi(c, t, yan, x0=-40, y0=60, x1=1540, y1=-10, sark=190, n=13, r=27, tx=0):
    P = [(x0+(x1-x0)*(i/60), y0+(y1-y0)*(i/60)+4*sark*(i/60)*(1-i/60)) for i in range(61)]; c.drawPath(yol(P), kalem(rgb('4a3a4e'), 3))
    for i in range(n):
        u = (i+.5)/n; x = x0+(x1-x0)*u; y = y0+(y1-y0)*u+4*sark*u*(1-u); o = yan(i+tx) if callable(yan) else yan; c.save(); c.translate(x, y); c.rotate(5*math.sin(t*1.3+i)); fener(c, 0, r+8, r, FEN[i % 5], o); c.restore()
TAH = rgb('8f5f41')
def guverte(c, t, g=0., yan=1., cadir=0., bosluk_=(1120, 1760), y=770):
    """Güverte: ufka bakar. bosluk_: korkuluğun açık yeri. cadir: çadır (0 yok)."""
    K = lambda q, u=.62: kar(kar(q, rgb('171a3c'), u*(1-g)*(1-.45*(yan if not callable(yan) else .5))), rgb('e8a07a'), .10*g)
    kagit(c, _d(1572, -80, 1640, y+20, 10), K(rgb('6d4532')), 10); kagit(c, egri([(1240, -80, 's'), (1990, -80, 's'), (1960, 60), (1820, 118), (1600, 96), (1390, 122), (1270, 50)], True), K(KREM), 12)   # direk, sarılı yelken
    for x0, x1 in ((-60, bosluk_[0]), (bosluk_[1], W+60)):
        if x1-x0 < 40: continue
        [kagit(c, egri([(x-9, y+4, 's'), (x-6, y-34), (x-13, y-62), (x-6, y-92, 's'), (x+6, y-92, 's'), (x+13, y-62), (x+6, y-34), (x+9, y+4, 's')], True), K(rgb('a87350')), 5) for x in np.arange(x0+34, x1-10, 62)]; kagit(c, _d(x0-8, y-114, x1+8, y-90, 10), K(rgb('b98a5e')), 7)
    kagit(c, yol([(-60, y), (W+60, y), (W+60, H+120), (-60, H+120)], True), K(TAH), 14); cc = kalem(K(rgb('5d3a28')), 3, .8); [c.drawPath(yol([(960+(q-960)*.80, y+3), (960+(q-960)*1.75, H+60)]), cc) for q in range(-500, 2500, 118)]
    if cadir > 0: cadir_(c, t, 330, y+40, K)
def cadir_(c, t, x, y, K, s=1.):
    """Mor ve altın şeritli çadır, perdesi kapalı."""
    c.save(); c.translate(x, y); c.scale(s, s); P = [(-300, 0), (-270, -330), (0, -500), (270, -330), (300, 0)]; kagit(c, yol(P, True), K(rgb('6b3f7a')), 16)
    for i in range(-2, 3): kagit(c, yol([(i*108-24, 0), (i*98-20, -330+0*i), (i*8-3, -494), (i*8+3, -494), (i*98+20, -330), (i*108+24, 0)], True), K(rgb('d9a441')), 3)
    [kagit(c, egri([(-270+67.5*i, -334, 's'), (-270+67.5*(i+1), -334, 's'), (-270+67.5*(i+.5), -286)], True), K(rgb('8b5a99') if i % 2 else rgb('ecc268')), 5) for i in range(8)]; kagit(c, _d(-4, -548, 4, -490), K(rgb('6d4532')), 3); kagit(c, yol([(4, -546), (74+8*math.sin(t*3), -528+5*math.sin(t*3+1)), (4, -508)], True), K(ALTIN), 4)
    kagit(c, egri([(-92, 0, 's'), (-70, -160), (-10, -270, 's'), (0, 0, 's')], True), K(rgb('57305f')), 6); kagit(c, egri([(92, 0, 's'), (70, -160), (10, -270, 's'), (0, 0, 's')], True), K(rgb('57305f')), 6); c.restore()
# ---- I01: gemi yukarıda, saray aşağıda
def kare_i1(c, t):
    T1 = T_i1(); a, b = Z['I01']; to = kel('I01', '"Onu')-.1; td = kel('I01', 'dedi'); tb = kel('I01', '"Bir')-.1; E = ara(t, [(T1, 1500), (T1+1.0, 1500), (kel('I01', 'evlenmesini')-.05, 0), (b-.2, 0), (T_i2(), 60)])
    zemin(c, rgb('0f2f3f')); c.save(); c.translate(0, -E)
    if E < 1000:
        c.save(); c.clipRect(skia.Rect.MakeLTRB(-60, -60, W+60, 900)); gok_j(c, t, 0); parla(c, 330, 210, 300, rgb('f4ecc8'), .32); kagit(c, skia.Path().addCircle(330, 210, 70), rgb('f8f0d2'), 9); deniz_j(c, t, 0, 640, 2); c.restore()
        # gemi gövdesi yandan
        HL = [(340, 640, 's'), (480, 664), (1200, 690), (W+80, 690, 's'), (W+80, 960, 's'), (760, 960, 's'), (560, 900), (420, 770)]; kagit(c, _d(1190, -80, 1262, 700, 8), rgb('4d3029'), 9); kagit(c, egri([(1262, 40, 's'), (1560, 90), (1930, 60, 's'), (1960, 470, 's'), (1600, 520), (1262, 470, 's')], True), rgb('a9a3b4'), 12)
        dv = 1 if (t % 3.6) < 3.47 else 0; kon = konus(t, to, td-.05, 9)+konus(t, tb, b, 9); sv = sm(t, tb+1.6, tb+2.6); kiz(c, 690, 676, 1.10, -1, t, basa=.36-.28*sm(t, to-.3, to+.4), kb=(64, 96), ka=(46, 110), gul=-.2+.9*sv, kas=.5, goz=dv, bak=.3, h=7) if t < to-.2 or True else None
        insan(c, 1010, 688, 1.16, -1, t, **{**PRENS, **dict(kb=(70+20*sm(t, tb, tb+.5), 120-30*sm(t, tb, tb+.5)), ka=(24, 170), agiz=kon, gul=.3, kas=.5, basa=.03, goz=1 if (t % 4.3) < 4.17 else 0)})
        [kagit(c, egri([(x-7, 700, 's'), (x-4, 660), (x-10, 632), (x-4, 604, 's'), (x+4, 604, 's'), (x+10, 632), (x+4, 660), (x+7, 700, 's')], True), rgb('6d4a3c'), 4) for x in range(430, 1180, 58)]; kagit(c, _d(380, 586, 1196, 606, 8), rgb('7d5844'), 6); kagit(c, egri(HL, True), rgb('5c382c'), 14); [c.drawPath(yol([(430+40*i, 730+46*i), (W+80, 744+46*i)]), kalem(rgb('3f251e'), 4)) for i in range(4)]; kagit(c, yol([(352, 652), (W+80, 706), (W+80, 726), (366, 676)], True), rgb('b9863c'), 4)
    # su kesiti
    KY = [(900, rgb('1b4a68')), (1160, rgb('173f58')), (1440, rgb('143646')), (1760, rgb('102c3b'))]
    for i, (y, k) in enumerate(KY): (dalga_kati(c, y-30, 12, 440, t*.8, k, 20, 9, alt=y+420) if i == 0 else su_kati(c, y, 34, 70+i, k, 20, t*2, sal=1.6)) if y-E < H+60 else None
    isinlar(c, 620, 900, t, 6, rgb('f4ecc8'), .10, 1500, .7); balik_surusu(c, 1300+60*math.sin(t*.3), 1290, 8, t, .8, -1, 3, SIG, 150)
    saray(c, 1010, 2540, .92, t, 1., 0, .25); parla(c, 1010, 2300, 620, rgb('ffcf7a'), .22)
    v = t-T1; ny = 2030; q = sm(v, .5, 1.6); s_d1_nine(c, 640, ny+6*math.sin(t*1.3), .92, t, q); [yosun(c, x, 2600, 340, t, rgb('1d4d5c'), i, en=50, tur=i % 2) for i, x in enumerate((120, 330, 1640, 1820))]; c.restore(); (kabarciklar(c, t, 12, 5, 0, W, 60) if E > 500 else None)
def s_d1_nine(c, x, y, s, t, q):
    import s_e; s_e.nine(c, t, x, y, s, (42, 60-112*q), (64, 50-108*q), basa=-.42*q, gul=-.2, kas=.7, bak=.1)
def kare_i1w(c, t):
    """İki yüzün önünde su yükselir; altına ineriz."""
    T1 = T_i1(); u = sm(t, T1, T1+1.15)
    if u >= 1: return kare_i1(c, t)
    c.save(); c.translate(0, -420*u); s_h.kare_h7(c, t); c.restore(); e = 1060-1240*u; c.save(); p = _ust(e, t); golge(c, p, 26); c.clipPath(p, True); kare_i1(c, t); c.restore(); c.drawPath(_ust(e, t, 0), kalem(KOPUK, 12))
# ---- perde
PER = rgb('efe2c8')
def perde(c, t, inis, acil, col=PER):
    """Yelken bezi iner (inis), ortadan açılır (acil)."""
    if inis <= 0 or acil >= 1: return
    for z in (-1, 1):
        n = 9; X0 = 960; X1 = 960+z*1020; q = lambda i, y: X0+(X1-X0)*(acil*.93+(1-acil*.93)*(i/n)); e = -140+(H+260)*inis
        for i in range(n):
            xa, xb = q(i, 0), q(i+1, 0); bel = 1-.0*acil; p = skia.Path(); p.moveTo(xa, -60); p.lineTo(xb+z*3, -60); p.lineTo(xb+z*3+6*math.sin(t*1.7+i), e); p.quadTo((xa+xb)/2, e+26, xa+6*math.sin(t*1.7+i-1), e); p.close(); kagit(c, p, kar(col, (150, 120, 110), .20*(i % 2)), 12 if i == 0 else 4)
def salon2(c, t):
    """Komşu kralın sarayı: açık, sabah ışığı; kumsaldaki beyaz yapının içi."""
    zemin(c, rgb('cfe3d6'), ('r', 960, 420, 1200, rgb('f6f3e2')))
    for i in range(5): x = 120+420*i; p = _pen(x, 760, 330, 640); kagit(c, p, rgb('fbf6ea'), 10); p = _pen(x, 760, 262, 580); kagit(c, p, rgb('9fd6d4'), 1); c.save(); c.clipPath(p, True); c.drawRect(skia.Rect.MakeLTRB(x-200, 560, x+200, 800), duz(rgb('6db9b8'))); s_d3_limon(c, x+30*(-1)**i, 780, 1.15, t, i); c.restore(); golge(c, p, 0)
    kagit(c, yol([(-60, 772), (W+60, 772), (W+60, H+80), (-60, H+80)], True), rgb('e9dcc0'), 12); [c.drawPath(yol([(960+(q-960)*.8, 776), (960+(q-960)*1.7, H+60)]), kalem(rgb('d3c19c'), 3)) for q in range(-500, 2500, 150)]; kagit(c, egri([(560, 790, 's'), (1360, 790, 's'), (1720, 1140, 's'), (200, 1140, 's')], True, .1), rgb('5f86b5'), 4)
from s_d3 import limon as s_d3_limon
def kare_i2(c, t):
    T2 = T_i2(); a, b = Z['I02']; ta = a-.35; tk = kel('I02', 'Kıyıda')-.25; ts = kel('I02', '"Sensin')-.15; oy = sm(t, tk+.05, tk+1.0); ke = 1-sm(t, tk+1.85, tk+2.25); CX, CY, CZ = ara(t, [(T2, (960, 540, 1.)), (tk-.2, (960, 540, 1.03)), (tk+1.1, (900, 330, 2.3)), (ts-.5, (900, 330, 2.35)), (ts+.5, (960, 540, 1.04)), (b+2, (960, 540, 1.08))]); c.save(); kam(c, CX, CY, CZ); salon2(c, t); s = 1.36; X, Y = 890, 940
    gl = sm(t, ts, ts+.5); bx, by = gelin(c, X, Y, s, 1, t, sal=.05*math.sin(t*2), kb=(64+30*gl, 110-30*gl), ka=(44, 130), gul=.4+.5*gl, kas=.3+.3*gl, goz=1 if (t % 3.9) < 3.78 else 0, bak=.1)
    fx, fy = X+s*bx, Y+s*by
    if t > tk-.2 and ke > 0:                                                              # kumdaki çizgiler yüzüne oturur
        u = oy; cx, cy, cs = s_h.FX, 1300, s_h.FS; s_h.cizim(c, cx+(fx-cx)*u, cy+(fy-cy)*u, cs+(s-cs)*u, 1., rgb('a57c46'), 2.6+.6*u, ke)
    if t > ts-.5:
        q = ln(t, ts-.5, ts+.55); q = q*q*(3-2*q); kon = konus(t, ts, ts+.8, 10)+konus(t, kel('I02', '"Beni'), b, 10); yr = math.sin(t*9)*(0 < q < 1); insan(c, 2100-(2100-1300)*q, 946, 1.40, -1, t, **{**PRENS, **dict(kb=(104, 60), ka=(96, 90), gul=1., kas=.6, agiz=kon, ay=((-18-34*yr, 0), (18+34*yr, 0)), basa=-.08)})
    kz = sm(t, ts-.2, ts+.9); (kiz(c, 330, 960, 1.36, 1, t, basa=.08+.10*sm(t, b-.6, b+.2), kb=(58, 118), ka=(30, 165), gul=.1-.8*sm(t, ts+.3, ts+1.), kas=.5+.5*sm(t, ts, ts+.6), bak=.3, h=8, goz=1.05 if (t % 4.1) < 3.98 else 0))
    c.restore(); perde(c, t, 1., sm(t, ta, ta+1.25))
def kare_i1p(c, t):
    kare_i1w(c, t); perde(c, t, sm(t, T_i2()-.75, T_i2()+.05), 0)
# ---- I03: bize yakın yüz
def kare_i3(c, t):
    T3 = T_i3(); a, b = Z['I03']; te = kel('I03', 'dedi')-.1; t2 = kel('I03', '"Çünkü')-.1; td = b+.05; k = sm(t, td, td+.7); q = sm(t, T3, T3+1.1); z = 1+.05*sm(t, T3, b+2); salon2(c, t); c.drawRect(skia.Rect.MakeWH(W, H), duz(rgb('f6ecd6'), .35)); c.save(); kam(c, 960, 540, z)
    gelin(c, 1690+500*(1-q), 1010, 1.42, 1, t, gul=.7, kb=(60, 110), ka=(44, 130), goz=1 if (t % 3.9) < 3.78 else 0); kon = konus(t, a+1.9, te, 9)+konus(t, t2, b, 9); insan(c, 1330+500*(1-q), 1120, 1.95, -1, t, **{**PRENS, **dict(kb=(76, 100-10*math.sin(t*2)), ka=(24, 170), gul=.9, kas=.5, agiz=kon, basa=.05, goz=1 if (t % 4.3) < 4.17 else 0)})
    c.save(); c.translate(-500*(1-q), 0); c.translate(560, 560+5*math.sin(t*1.2)); c.scale(3.5, 3.5); sac(c, -24, -8, 2.35, 230, 13, t, 34, 26, col=(ALTIN, BAL), h=6); boyun(c, -6, 14, -14, 52, 7, w=22, omz=36); kagit(c, egri([(-62, 78, 's'), (-14, 62), (34, 76, 's'), (46, 190, 's'), (-80, 190, 's')], True, 1.), MERCAN, 9); se = sm(t, t2-.4, t2+.4); bas_yan(c, 0, 0, .04+.10*k, 1., 1, h=8, goz=(1.-.14*k) if (t % 4.3) < 4.17 else 0, gul=.45-1.2*sm(t, t2+.6, b+.3), kas=.4+.6*k, bak=.35, damla_=k); c.restore(); c.restore()
# ---- I04: tören; etek denize döner
def kare_i4(c, t):
    T4 = T_i4(); a, b = Z['I04']; tk = t_kop(); T5 = T_i5(); q = sm(t, tk, tk+2.2); g = sm(t, tk+.3, T5+.4); v = t-T4; zemin(c, kar(rgb('f3d9a8'), rgb('1a2147'), g), (0, 0, 0, 780, kar(rgb('fdf0cf'), rgb('3a4a86'), g))); (yildizlar(c, t, 90, 8, 600, g) if g > 0 else None)
    git = -1500*sm(t, tk+.1, tk+2.4)**1.3
    c.save(); c.translate(git*.35, 1000*q)
    for i in range(9): x = (260*i-90*v) % 2340-200; p = _pen(x, 730, 200, 560); kagit(c, p, rgb('fbf6ea'), 9); p = _pen(x, 730, 158, 510); c.drawPath(p, boya(rgb('b9dcd6')))
    kagit(c, yol([(-60, 738), (W+60, 738), (W+60, H+700), (-60, H+700)], True), rgb('e6cf9f'), 12); c.restore()
    if q < 1:
        for i in range(7): x = (330*i+120-90*v) % 2310-190; c.save(); c.translate(0, -260*q); c.drawPath(yol([(x, 40), (x+330, 40)]), kalem(rgb('b98a5e'), 3)); [kagit(c, yaprak(x+40+62*j, 40+26*math.sin(math.pi*(j+.5)/5), math.pi/2, 62, 22), (GUL, ALTIN, SIG, LIM, SEFT)[(i+j) % 5], 5) for j in range(5)]; c.restore()
    yr = math.sin(v*5.2); yk = 940; ott = 1100*sm(t, tk+.15, tk+1.75)**1.25; X = 1230+ott*.9; GX = 470
    def kuyruk_(c, al_, on_):                                                               # etek ucu: ince uçtan kalın denize
        if al_ <= .003: return
        (c.saveLayerAlpha(None, int(255*al_)) if al_ < 1 else c.save()); n = 80; u = np.linspace(0, 1, n); x0, x1 = GX+62-700*q, X-62+954*q; Xs = x0+(x1-x0)*u; y0 = (736-(1-u)*0)+(162*(np.clip(u, 0, 1))**.8)+18*np.sin(u*9-t*2.4)*np.sin(np.pi*u); dal = 800+15*np.sin(Xs/70.+t*1.3)+9*np.sin(Xs/31.-t); ust = y0*(1-q)+dal*q; al = y0+26+20*u+10*np.sin(u*12-t*2); alt = al*(1-q)+(H+140)*q; P = list(zip(Xs, ust))+list(zip(Xs[::-1], alt[::-1])); col = kar(GELR, rgb('24427a'), sm(q, .45, 1)); kagit(c, yol(P, True), col, 10, isik=None); [c.drawPath(yol(list(zip(Xs, ust+(alt-ust)*k_))), kalem(kar(rgb('d8cdb8'), KOPUK, q), 2.5, .8*(1-.6*q))) for k_ in (.3, .62)]; (c.drawPath(yol(list(zip(Xs, ust))), kalem(KOPUK, 9*q)) if q > .05 else None); c.restore()
    if ott < 1000:
        kuyruk_(c, 1., False)
        insan(c, X+190, yk+400*q*q, 1.24, 1, t, **{**PRENS, **dict(tac=True, kb=(40, 150), ka=(-60, 130), gul=.9, ay=((-14-30*yr, 0), (16+30*yr, 0)))}); gelin(c, X, yk+400*q*q, 1.24, 1, t, sal=-.10, kb=(66, 130), ka=(30, 150), gul=.8)
    kuyruk_(c, sm(q, 0, .12), True)
    if q < .98: gy = yk+620*q**1.6; kiz(c, GX, gy, 1.24, 1, t, basa=.20-.06*math.sin(v*2.6), kb=(64, 176-30), ka=(50, 150), gul=-.35, kas=.6, ay=((-13-28*yr, 0), (13+28*yr, 0)), h=8, goz=1 if (t % 3.7) < 3.57 else 0, bak=.2)
    if t > tk+1.2:                                                                          # gemi denizin üstüne gelir
        s_ = sm(t, tk+1.4, T5+1.); c.save(); c.clipRect(skia.Rect.MakeLTRB(-60, -60, W+60, 850)); gemi(c, 960, 850+700*(1-s_)+6*math.sin(t*1.2), 1.32, t, 1.2*math.sin(t*1.), 1., 18, sm(t, T5-.3, T5+1.2), .10); c.restore()
        dalga_kati(c, 838+300*(1-s_), 12, 420, -t, rgb('1b3365'), 22, 9); (yansima(c, 960, 860, 1.3, t, sm(t, T5-.3, T5+1.2)) if s_ > .9 else None); dalga_kati(c, 968+300*(1-s_), 16, 470, t*1.05+2, rgb('142850'), 26, 10)
# ---- I05 ve J01: güverte
N2 = 26
def t2_ad(i): return t_guv()+.55+.30*i
def y2(i): i = max(0., min(N2-1., i)); f = i*.52; return 960+430*math.sin(f)*(1-.018*i), 905+74*math.sin(2*f+.4)
def son_(i): return t_son()+.15*((i*5) % 13)
def kare_guv(c, t):
    """Son gecenin dansı, sonra sönen fenerler; kız doğuya bakar."""
    tg = t_guv(); a, b = Z['J01']; g = saf(t); sn = t_son(); dur = sn-.4; CX, CY, CZ = ara(t, [(tg, (960, 500, 1.28)), (tg+1.6, (960, 540, 1.)), (sn, (960, 540, 1.03)), (a+.2, (1000, 540, 1.10)), (b+1, (1120, 520, 1.32))]); yn = lambda i: 1-sm(t, son_(i), son_(i)+.25); ort = float(np.mean([yn(i) for i in range(13)]))
    c.save(); kam(c, CX, CY, CZ); gok_j(c, t, g); ufuk(c, t, g); deniz_j(c, t, g); guverte(c, t, g, ort, 1.); fener_dizi(c, t, yn); fener_dizi(c, t, yn, 1640, -20, 2080, 60, 90, 4, 27, 13); (parla(c, 700, 860, 900, rgb('ffc46a'), .30*ort) if ort > 0 else None)
    git = sm(t, sn+.2, sn+2.2)
    if git < 1:                                                                            # davetliler: çift çift
        for i, (x, y, z) in enumerate(((640, 806, 1), (1290, 802, -1), (1770, 812, 1), (60, 812, -1))):
            X = x+26*math.sin(t*1.3+i)+z*(1+.2*i)*1500*git**1.5*(-1 if i % 2 else 1); s_ = .84; yy = -5*abs(math.sin(t*4+i)); insan(c, X-80, y+yy, s_, 1, t+i, ust=RENK[i], alt=rgb('6a5a50'), kb=(98, 66), ka=(92, 90), gul=.7, sacr=((70+30*i, 50, 44), (50, 36, 34)), kirpik=0); insan(c, X+80, y+yy, s_, -1, t+i, ust=RENK[(i+2) % 6], etek=(kar(RENK[(i+2) % 6], KREM, .3), 185, 205, .07*math.sin(t*2+i)), sactur='topuz', kb=(92, 70), ka=(84, 94), gul=.7, sacr=((96, 60+14*i, 44), (70, 44, 34)))
    for i in range(N2):
        o = sm(t, t2_ad(i), t2_ad(i)+.22)*(1 if t2_ad(i) < dur else 0)
        if o > 0: x, y = y2(i); parla(c, x, y, 52, MERCAN, .34*o*ort); kesik(c, x, y, 62, .25*math.sin(i*2.3), o, .15)
    i = (min(t, dur)-t2_ad(0))/.30; x, y = y2(i); d_ = sm(t, dur, dur+.8); yu = sm(t, dur+.9, a-.1); x = x+(1010-x)*yu; y = y+(868-y)*yu; dn = (min(t, dur)-tg)*2.1; cs = math.cos(dn*math.pi*.6); hop = abs(math.sin(math.pi*max(0, i)))*(1-d_)
    if d_ < 1 and yu <= 0:
        yon = 1 if cs >= 0 else -1; w_ = 1-(1-(.10+.90*abs(cs)))*(1-d_); w_ *= max(.06, math.sin(math.pi/2*min(1., abs(t-dur-.4)/.15))) if yon < 0 else 1.; k_ = math.sin(t*2.1)*(1-d_); c.save(); c.translate(x, y); c.scale(w_, 1); kiz(c, 0, 0, 1.18, yon if d_ < .5 else 1, t, ay=((-15-10*k_, -16*hop), (17+16*hop, -4*(1-d_))), sal=.5*math.sin(dn*2)*(1-d_), en=196+54*(1-d_), boy=192, kb=(96-40*d_, 20-70*max(0, k_)+90*d_), ka=(-88+120*d_, 26-60*max(0, -k_)+110*d_), basa=-.14, gul=.35-.4*d_, goz=0 if math.sin(t*.8) > .6 and d_ < .1 else 1, L=250, sac_=dict(a0=2.4-.4*d_, cek=.4*math.sin(dn*2)*(1-d_)), h=8); c.restore()
    else: ad = math.sin(t*6.5)*(0 < yu < 1); kiz(c, x, y, 1.18, 1, t, ay=((-13-24*ad, 0), (13+24*ad, 0)), kb=(66, 120), ka=(34, 160), basa=.05-.05*sm(t, a, a+1), gul=-.3, kas=.5+.3*sm(t, a+.8, a+1.8), bak=.4, goz=1 if (t % 3.9) < 3.77 else 0, h=8)
    c.restore()
from s_h import RENK
def kare_i5(c, t):
    """Gemi uzaktan; sonra güverteye yaklaşırız."""
    tg = t_guv(); u = sm(t, tg-1.1, tg+.15)
    if u <= 0: return kare_i4(c, t)
    if u < 1: c.save(); kam(c, 960+60*u, 540+190*u, 1+1.5*u**1.6); kare_i4(c, t); c.restore()
    g = sm(t, tg-.45, tg+.1)
    if g >= 1: kare_guv(c, t)
    elif g > 0: c.saveLayerAlpha(None, int(255*g)); kare_guv(c, t); c.restore()
def kare_i(c, t):
    if t < T_i2(): kare_i1p(c, t)
    elif t < T_i4(): kare_i2(c, t)                                                         # I03'ü film.py çizer; dönen sayfanın önü değişmez
    elif t < T_i5(): kare_i4(c, t)
    else: kare_i5(c, t)
