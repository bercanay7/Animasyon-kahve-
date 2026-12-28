"""F: balo, şarkı, cadı, pazarlık, kesik."""
from dunya import *; from dunya import _d, _pen; from kisi import kol, bas_yan, kiz_on, SUS; from saat import Z, kel; from s_c import ABLA; import s_d1
a_ = lambda i: Z[i][0]; b_ = lambda i: Z[i][1]
KOYU = rgb('0d2a2b'); CAD = rgb('3a2c55'); CADK = rgb('261b3b')
def konus(t, a, b, h=10.): return (.30+.30*math.sin(t*h)+.12*math.sin(t*h*1.7)) if a < t < b else 0.
def T_f1(): return a_('F01')-1.6
def t_sar(): return kel('F01', 'şarkı')-.1
def t_alk(): return a_('F02')-1.5
def t_yos(): return kel('F02', 'sessizce')-.1
def T_f3(): return a_('F03')-2.6
# ---- salon
HALK = [(250, 700, .74, 1, 0), (470, 770, .80, 1, 1), (690, 700, .70, 1, 2), (1240, 700, .70, -1, 3), (1460, 770, .80, -1, 4), (1680, 700, .74, -1, 5)]
def ses_yolu(t, u, n=150):
    """Ağızdan çıkan şerit: yukarı süzülür, salonu dolanır, herkesin üstünden geçer."""
    K = np.array([(964, 458), (1052, 400), (1180, 400), (1400, 520), (1660, 500), (1800, 330), (1620, 170), (1240, 150), (900, 190), (560, 150), (240, 210), (110, 420), (280, 560), (560, 540), (760, 640), (1000, 780), (1300, 830), (1640, 880), (2050, 860)], float)
    s = np.linspace(0, 1, len(K)); q = np.linspace(0, u, n); from scipy.interpolate import CubicSpline; P = CubicSpline(s, K)(q); g = np.minimum(1, q*14)
    P[:, 1] += (20*np.sin(q*21-t*2.3)+9*np.sin(q*47-t*3.1))*g; P[:, 0] += 12*np.sin(q*17-t*1.7)*g; return P
def salon(c, t, sarki=1.):
    zemin(c, rgb('1c4c5e'), ('r', 960, 430, 1250, rgb('3f8c8c')))
    for i, x in enumerate((-60, 330, 730, 1190, 1590, 1980)):                               # cam duvarın arkasında deniz
        p = _pen(x, 800, 330, 640); kagit(c, p, rgb('8d6f8f'), 8); p = _pen(x, 800, 286, 596); kagit(c, p, rgb('17606b'), 1); c.save(); c.clipPath(p, True); parla(c, x, 330, 330, KOPUK, .20); balik_surusu(c, x-260+(37*(t-T_f1())+i*170) % 620, 380+50*(i % 3), 5, t, .5, 1, i, (GUL, LIM, SEFT)[i % 3], 90); c.restore(); golge(c, p, 0)
    for i, x in enumerate((135, 530, 1390, 1785)):                                          # mavi alevli dev midyeler
        midye(c, x, 742-8*(i % 2), 88, -math.pi/2, (GUL, rgb('86b98c'))[i % 2], 8, 1.); f = 34+5*math.sin(t*9+i*2); parla(c, x, 628, 200, rgb('8fd8f2'), .34+.05*math.sin(t*7+i)); kagit(c, damla(x, 628, f*.62), rgb('7cc4ea'), 4); kagit(c, damla(x, 636, f*.34), rgb('e8fbff'), 1)
    kagit(c, yol([(-100, 806), (W+100, 806), (W+100, 1200), (-100, 1200)], True), rgb('3a3158'), 14); kagit(c, egri([(700, 806, 's'), (1220, 806, 's'), (1560, 1200, 's'), (360, 1200, 's')], True), rgb('2b7f8a'), 0); [c.drawPath(yol([(960+(q-960)*1.0, 830+60*j), (960+(q-960)*1.0+130, 830+60*j)]), kalem(KOPUK, 3, .35)) for j in range(4) for q in ((720+90*j+(t*60) % 260),)]
def halk(c, t, al=0.):
    for i, (x, y, s, yon, k) in enumerate(HALK):
        sr, us = ABLA[k] if k < 5 else ((206, 208, 214), (150, 154, 168)), rgb('6b4a78')
        if k < 5: sr, us = ABLA[k]
        el = 16*abs(math.sin(t*9+i))*al; r_ = ((38, 100, 56, 88), (26, 104, 72, 60), (50, 74, 88, 48))[i % 3]; R = lambda j, q: r_[j]+(q-r_[j])*min(1, al*1.6); denizkizi(c, x, y+8*math.sin(t*1.2+i*1.7)-20, s, yon, t+i, a0=1.56, kiv=(0, .2, .5), vur=.06, hiz=1.6, basa=-.14+.05*math.sin(t*1.3+i), ka=(R(0, 66), R(1, 30-el)), kb=(R(2, 74), R(3, 30+el)), sac_=dict(L=190, n=9, a0=2.3), sacr=sr, ust=us, gul=.8, bak=-.1, h=5, sus=0)
def sarkici(c, t, x=960, y=470, s=1.18):
    q = t > t_sar() and t < t_alk()-.5; kagit(c, egri([(790, 836, 's'), (820, 772), (960, 748), (1100, 772), (1130, 836, 's')], True), rgb('d9a3a0'), 9); midye(c, 960, 838, 150, -math.pi/2, rgb('e8bfb6'), 8, 1.)
    v = sm(t, t_sar()-.3, t_sar()+.8)*(1-sm(t, t_alk()-.6, t_alk())); kiz_on(c, x, y+8*math.sin(t*1.4), s, t, kolA=(-70-46*v, 96-60*v+8*math.sin(t*1.7)), kolB=(70+46*v, 96-60*v+8*math.cos(t*1.7)), sacL=230, sal=.12*math.sin(t*1.1), basa=.06*math.sin(t*1.5), agiz=(.55+.35*math.sin(t*3.1)+.12*math.sin(t*7.3))*v if q else 0, gul=.75, bak=(.5*math.sin(t*.7)*v, -.5*v), h=6)
# ---- eller, yosun kolları
def kol_el(c, x, y, a, s, u, t, i, col, L0=330.):
    """Aşağıdan uzanan kol ve el; u=1 olunca parmakları uzayıp kıvrılan yosun kolu."""
    n = 30; q = np.linspace(0, 1, n); L = L0*(1+.35*u)*s; f = a+u*(.45*np.sin(2.6*q-t*1.5+i)*q)+0*q; X = x+np.concatenate([[0], np.cumsum(np.cos(f[:-1]))])*L/(n-1); Y = y+np.concatenate([[0], np.cumsum(np.sin(f[:-1]))])*L/(n-1); w = (62-22*q)*s*(1-.25*u); hx, hy, b = X[-1], Y[-1], f[-1]
    for j in range(5):                                                                     # beş parmak
        z = (j-2)/2.; l = (74-12*abs(z) if j else 52)*(1+3.4*u)*s; m = 22; g = np.linspace(0, 1, m); fa = b+z*(.26+.50*u)+u*(1.5*z*g**1.3*.8+.8*np.sin(3.6*g-t*(1.7+.2*j)+i*1.3+j)*g); px = hx+math.cos(b+math.pi/2)*z*20*s+np.concatenate([[0], np.cumsum(np.cos(fa[:-1]))])*l/(m-1); py = hy+math.sin(b+math.pi/2)*z*20*s+np.concatenate([[0], np.cumsum(np.sin(fa[:-1]))])*l/(m-1); kagit(c, serit(np.stack([px, py], 1), (19-g*(6+9*u))*s*(1+.5*u*(1-g))), kar(col, (0, 0, 0), .05*j*u), 7)
    kagit(c, serit(np.stack([X, Y], 1), w), col, 9); kagit(c, skia.Path().addOval(skia.Rect.MakeXYWH(hx-31*s*(1-.3*u), hy-31*s*(1-.3*u), 62*s*(1-.3*u), 62*s*(1-.3*u))), col, 0)
KOLX = [150, 560, 975, 1390, 1810, 2230, 2640, 3060, 3480]
def kollar(c, t, u, al, k0=0, k1=9, y=1230):
    for i in range(k0, min(k1, 9)):
        x = KOLX[i]; g = sm(t, t_alk()-.35+.07*(i % 5), t_alk()+.45+.07*(i % 5)); cp = abs(math.sin((t-t_alk())*8.6+i*.5))*al
        for z in (-1, 1): col = kar((AK, ABLA[i % 5][1] if False else rgb('d9c3ae'))[z > 0], (rgb('1a5a4e'), rgb('123f3c'))[(i+(z > 0)) % 2], u); kol_el(c, x+z*(52+50*u), y+330*(1-g), -math.pi/2-z*(.02+.17*(1-cp)*0-.26*cp*0)+z*(.05+.16*cp)*(1-u)+z*.10*u, 1.12, u, t, i*2+(z > 0), col)
def kizx(t):
    a, b = t_yos()-.4, T_f3()+1.2; return 960+1720*ln(t, a, b)**1.25
def kare_f1(c, t):
    ts = t_sar(); tk = t_alk(); ty = t_yos(); T3 = T_f3(); al = sm(t, tk-.3, tk+.3)*(1-sm(t, ty+.1, ty+.9)); u = sm(t, ty+.15, ty+1.9); g = max(0., t-(ty-.4)); kx = kizx(t); cx = 960+max(0., kx-960-120)*(sm(t, ty, ty+1.5)) if t > ty-.4 else 960
    ko = sm(t, ty+.2, ty+2.4); z = 1+.05*sm(t, T_f1(), ts+3)-.05*sm(t, tk-1, tk+1); sol = 1.35*(cx-960)
    zemin(c, KOYU, ('r', 1500, 380, 1300, rgb('1d4d46')))                                   # cadının ormanı
    if ko < 1:
        c.save()
        if ko > 0: c.saveLayerAlpha(None, int(255*(1-ko)))
        c.translate(-sol*.45, 0); kam(c, 960, 500, z); salon(c, t); P = ses_yolu(t, sm(t, ts, tk-1.2)**.9*(1.)); u0 = sm(t, tk-1.6, tk+.4); n = len(P); i0 = int(n*u0)
        U = max(.001, sm(t, ts, tk-1.2)**.9); m0, m1 = int(n*min(1, .045/U)), int(n*min(1, .70/U)); tw = lambda i, j: (-t*1.3+i/n*U*15*math.pi, (j-i)/n*U*15); (t > ts and i0 < m1 and kurdele(c, P[max(i0, m0):m1+1], 34, *tw(max(i0, m0), m1), 8, uc=m1 >= n-1))
        halk(c, t, al); (don_(c, t, ty-.4, 960, lambda: sarkici(c, t), lambda: None) if t < ty-.4 else kagit(c, egri([(790, 836, 's'), (820, 772), (960, 748), (1100, 772), (1130, 836, 's')], True), rgb('d9a3a0'), 9))
        if t > ts: (i0 < m0 and kurdele(c, P[i0:m0+1], 26, *tw(i0, m0), 6, uc=m0 >= n-1)); (m1 < n-2 and u0 < 1 and kurdele(c, P[max(i0, m1-1):], 40, *tw(max(i0, m1-1), n), 14))
        if ko > 0: c.restore()
        c.restore()
    if ko > 0:                                                                              # gövdeler
        c.save(); c.translate(0, 780*(1-sm(ko, 0, .55))); [yosun(c, 300+330*i-(cx-960)*.55, 1010, 640+90*math.sin(i*2.1), t, kar(KOYU, rgb('1f544c'), .55), i, en=60, tur=i % 2, h=9) for i in range(9)] if ko > .02 else None; c.restore()
    if t > ty-.4: s = 1.18-.16*sm(t, ty-.4, ty+1.); don_(c, t, ty-.4, kx-(cx-960), lambda: None, lambda: denizkizi(c, kx-(cx-960), 470+90*math.sin(g*2.1)*sm(g, 0, 1), s, 1, t, a0=1.57+1.0*sm(g, 0, .7), kiv=(0, .1, .1), vur=.08+.26*sm(g, 0, .6), hiz=8.5, basa=-.08, ka=(96, 10), kb=(112, 26), sac_=dict(L=250, n=11, a0=2.9), gul=.35-.6*u, kas=.7*u, bak=.4, h=9))
    if t > tk-.5: c.save(); c.translate(-(cx-960)*1.25, 0); kollar(c, t, u, al); c.restore()
    if ko > 0: k_ = .55*ko; c.drawRect(skia.Rect.MakeWH(W, H), skia.Paint(Shader=skia.GradientShader.MakeRadial((960, 500), 1150, [renk((4, 16, 18), 0), renk((4, 16, 18), k_)], [.35, 1])))
# ---- cadı: ikiye katlanıp kesilmiş koyu kâğıt
def yilan(c, x, y, a, L, t, i, col, s=1.):
    n = 34; q = np.linspace(0, 1, n); f = a+.95*np.sin(5.2*q-t*1.5+i*1.9)*q**.6; X = x+np.concatenate([[0], np.cumsum(np.cos(f[:-1]))])*L/(n-1); Y = y+np.concatenate([[0], np.cumsum(np.sin(f[:-1]))])*L/(n-1); kagit(c, serit(np.stack([X, Y], 1), (25-9*q)*s), col, 6)
    for j in range(3, n-4, 4): c.drawCircle(X[j], Y[j], 3.6*s, duz(kar(col, KREM, .55), .8))
    c.save(); c.translate(X[-1], Y[-1]); c.rotate(D2(f[-1])); c.scale(s, s); [c.drawPath(yol([(30, 0), (42+4*math.sin(t*11+i), z*5)]), kalem(MERCAN, 2.2)) for z in (-1, 1)]; kagit(c, egri([(-10, -9), (10, -15), (32, -5), (32, 5), (10, 15), (-10, 9)], True), col, 5); [c.drawCircle(13, z*7, 2.8, duz(LIM)) for z in (-1, 1)]; c.restore()
def cadi(c, x, y, s, t, kolA=None, kolB=None, agiz=0., bak=0., kas=0., gul=.3, eg=0.):
    """(x,y) çene altı. Sağ yarı sol yarının aynısı; ortada kat yeri."""
    c.save(); c.translate(x, y); c.scale(s, s); [yilan(c, (i-4)*13, -150+abs(i-4)*9, -math.pi/2+(i-4)*.36, 178+22*math.sin(i*2.3), t, i, (rgb('2f7f74'), rgb('8b8a3c'), rgb('3f6f8f'))[i % 3]) for i in (0, 8, 1, 7, 2, 6, 3, 5, 4)]
    R = [(0, 26), (40, 22), (92, 46), (132, 100), (150, 210), (176, 420), (230, 640)]; G = skia.Path(); G.moveTo(0, 26); [G.lineTo(*q) for q in R[1:]]; [G.lineTo(-q[0], q[1]) for q in R[::-1][:-1]]; G.close(); G = egri([(q[0], q[1]) for q in R]+[(-q[0], q[1]) for q in R[::-1][:-1]], True, .9)
    for z in (-1, 1):                                                                      # gövdedeki kesikler: iki yanda aynı
        for k, (u, v, r) in enumerate(((44, 120, 17), (92, 160, 13), (40, 200, 24), (104, 250, 18), (52, 300, 30), (128, 350, 21), (54, 410, 26), (150, 450, 24), (60, 510, 30))): G.addPath(yaprak(z*u, v-r*1.3, math.pi/2, r*2.6, r*.55)); (G.addPath(yaprak(z*u-r*1.0, v, 0, r*2.0, r*.30)) if k % 2 == 0 and False else None)
    G.setFillType(skia.PathFillType.kEvenOdd); parla(c, 0, 300, 420, rgb('8fbf6a'), .30); c.drawPath(egri([(q[0]*.97, q[1]+3) for q in R]+[(-q[0]*.97, q[1]+3) for q in R[::-1][:-1]], True, .9), boya(rgb('a9c766'))); kagit(c, G, CAD, 7)
    if kolA: kol(c, -104, 84, *kolA, yon=1, u=150, l=150, w=40, ten=rgb('55447a'), h=10, el=1.6, om=33); kagit(c, skia.Path().addCircle(-104, 84, 9), rgb('a9c766'), 3)
    if kolB: kol(c, 104, 84, *kolB, yon=-1, u=150, l=150, w=40, ten=rgb('55447a'), h=10, el=1.6, om=33); kagit(c, skia.Path().addCircle(104, 84, 9), rgb('a9c766'), 3)
    kagit(c, yol([(-26, 44), (-22, -30), (22, -30), (26, 44)], True), CADK, 4)
    c.save(); c.translate(0, -78); c.rotate(D2(eg)); Y_ = [(0, -96), (44, -88), (74, -52), (70, -6), (50, 34), (24, 66), (0, 84)]; f = egri([(q[0], q[1]) for q in Y_]+[(-q[0], q[1]) for q in Y_[::-1][1:-1]], True, .95); D = skia.Path()
    for z in (-1, 1):
        g = skia.Path(); g.moveTo(14*z, -10); g.quadTo(30*z, -34-4*kas, 58*z, -30-6*kas); g.quadTo(46*z, -4, 14*z, -10); D.addPath(g); D.addPath(yaprak(12*z, -46-6*kas, math.atan2(-14, 40*z), 46, 4.5)); D.addPath(yaprak(34*z, 14, math.atan2(24, -8*z), 26, 4)); D.addPath(yaprak(4.5*z, 22, math.pi/2-.3*z, 13, 2.4))
    m = 5+17*max(0, agiz); g = skia.Path(); g.moveTo(-32, 44-5*gul); K = [(-20, 48), (-13, 44), (-6, 50), (0, 45), (6, 50), (13, 44), (20, 48), (32, 44-5*gul)]; [g.lineTo(*q) for q in K]; K = [(20, 51+m*.7), (13, 47+m), (6, 53+m), (0, 48+m), (-6, 53+m), (-13, 47+m), (-20, 51+m*.7)]; [g.lineTo(*q) for q in K]; g.close(); D.addPath(g); f.addPath(D); f.setFillType(skia.PathFillType.kEvenOdd)
    c.drawPath(D, duz(rgb('f6e08a'))); [c.drawPath(yaprak((36+8*bak)*z+8*bak*0, -30, math.pi/2, 26, 4.6), duz(CADK)) for z in (-1, 1)]; c.save(); c.translate((7*bak), 0); c.restore(); kagit(c, f, rgb('4a3a6c'), 8); c.save(); c.clipPath(f, True); c.drawRect(skia.Rect.MakeLTRB(0, -120, 100, 110), duz((10, 6, 24), .20)); c.restore(); c.drawPath(yol([(0, -94), (0, 40)]), kalem(rgb('7a69a4'), 2, .8)); c.restore(); c.restore()
def in_(c, t, ko=1.):
    """Cadının yeri: koyu çalılık, solgun yeşil ışık."""
    zemin(c, KOYU, ('r', 1330, 420, 1050, rgb('2f6a55'))); [yosun(c, 180+250*i, 980, 620+120*math.sin(i*2.1), t*.7, kar(KOYU, rgb('22594e'), .5), i+3, en=58, tur=i % 2, h=9) for i in range(8)]; su_kati(c, 900, 40, 77, rgb('123634'), 14, 0)
# ---- kâğıt kız: kesilir, ikiye ayrılır, yürür
def kagit_kiz(c, x, y, s, ay=0., v=0., yur=0., h=7, alt=None, ka=None):
    """(x,y) kalça. ay: kuyruğun ayrılması (0 kuyruk, 1 iki bacak); v: adım evresi."""
    c.save(); c.translate(x, y); c.scale(s, s)
    if alt is not None: c.clipRect(skia.Rect.MakeLTRB(-300, -300, 300, alt))
    for z in (-1, 1):
        K = [(0, -6), (z*24, -6), (z*27, 30), (z*20, 90), (z*9, 146), (z*30, 178), (z*58, 196), (z*22, 192), (0, 180)]; B = [(z*1, -6), (z*24, -6), (z*22, 30), (z*17, 84), (z*13, 150), (z*13+14, 160), (z*13+26, 170), (z*13-6, 172), (z*3, 120)]
        P = morf(K, B, ay); sal = .34*math.sin(v+(0 if z > 0 else math.pi))*yur+z*.05*sm(ay, 0, .5)*(1-yur); ky = -13*max(0, math.cos(v+(0 if z > 0 else math.pi)))*yur; kagit(c, egri(don(P, -sal, 0, ky), True, .8), AK, h if z > 0 else h*.7)
    sac(c, -12, -128, 2.2+.06*math.sin(v*2), 128, 7, v*.6, 24, 17, .8, .25, 1.2, (AK, kar(AK, (190, 176, 160), .25)), h*.6); kagit(c, egri([(-25, -4), (-17, -38), (-26, -70), (-12, -88), (10, -88), (24, -68), (18, -38), (26, -4)], True), AK, h); q = 10*math.sin(v)*yur; kol(c, 4, -78, *(ka or (46+q, -36-abs(q))), u=38, l=36, w=11, h=h*.7); kagit(c, yol([(-6, -84), (-4, -108), (8, -108), (8, -84)], True), AK, 2); p = egri(don(YUZ_K, 0, 5, -128, .62), True); kagit(c, p, AK, h*.8); [c.drawPath(yaprak(-10+0*k, -30-16*k, .2, 22, 2.6), duz(rgb('8d7f8f'), .8)) for k in range(3)]; c.restore()
from kisi import YUZ as YUZ_K, TUTAM
def masa(c, t): kagit(c, egri([(520, 838, 's'), (700, 800), (1200, 800), (1390, 838, 's'), (1420, 1200, 's'), (490, 1200, 's')], True), rgb('54747a'), 18); kagit(c, egri([(500, 846), (690, 806), (1220, 806), (1410, 846), (1200, 878), (700, 878)], True), rgb('7f9c98'), 8)
def t_kes(): return b_('F08')+.12
ADIM = lambda: [kel('F04', 'yürüyüşüne')-.1+.52*i for i in range(9)]
def kare_f3(c, t):
    """F03-F05. Cadı sağda, kız solda, ortada taş masa; beyaz kâğıttan bir kız kesilir."""
    T3 = T_f3(); a3, b3 = Z['F03']; a4, b4 = Z['F04']; a5, b5 = Z['F05']; tk = kel('F03', 'Yine')-.2; kn = a4-.5; ta = kel('F04', 'ikiye')-.1; tb = kel('F04', 'bacakların')-.1; tuf = kel('F05', 'köpük')-.5; AD = ADIM(); tt = kel('F05', '"Bir daha')-.2
    a6, b6 = Z['F06']; a7, b7 = Z['F07']; a8, b8 = Z['F08']; tc = t_kes(); ts = kel('F07', '"Güzelliğin')-.3
    CX, CY, CZ = ara(t, [(T3, (960, 540, 1.)), (a4-.9, (960, 540, 1.)), (a4+.9, (940, 635, 1.42)), (a5-.4, (940, 635, 1.42)), (a5+1., (950, 590, 1.22)), (a6-1.1, (950, 590, 1.22)), (a6+.3, (610, 424, 2.0)), (b6+.1, (600, 420, 2.08)), (a7+.9, (880, 470, 1.40)), (ts, (880, 470, 1.40)), (b8, (850, 480, 1.58)), (tc+3.2, (870, 480, 1.50))])
    c.save(); kam(c, CX, CY, CZ); in_(c, t)
    gel = sm(t, T3+.2, T3+1.7); kon = konus(t, a3, b3)+konus(t, a4, b4)+konus(t, a5, b5)+konus(t, a7, kel('F07', '"Sesimi')-.3)+konus(t, ts+.3, b7); kes = (t > tk and t < kn); ac = .12+.50*abs(math.sin((t-tk)*5.2)) if kes else .16
    X0, Y0 = 940, 668; ps = 1.0; ay = sm(t, ta, ta+.9)*.55+.45*sm(t, tb, tb+.6); yur = sm(t, AD[0]-.25, AD[0]+.1)*(1-sm(t, AD[7]+.1, AD[7]+.45)); v = (t-AD[0])/.52*math.pi; X = X0-150*sm(t, tb+.1, AD[0]-.2)+290*ln(t, AD[0], AD[7]) if t > tb else X0
    kay = sm(t, tuf-1.3, tuf-.5); mk = sm(t, a3+.2, a3+1.)*(1-sm(t, kn, kn+.6)); mx, my = 1130-64*ln(t, tk, kn), 470+330*ln(t, tk, kn)
    el1 = ((X+18-1400)/1.5, (Y0+172-470)/1.5); eA = (-150, 190); wA = (eA[0]*(1-mk)+((mx+150-1400)/1.5)*mk, eA[1]*(1-mk)+((my-70-470)/1.5)*mk)
    kay *= 1-sm(t, tuf+1.9, tuf+2.6); wB = (150-20*math.sin(t*1.7), 170-60*konus(t, a4, b4, 3)); mz = 0.
    if t > a7-.4:                                                                           # sağ el şeridi sarar, sol el makası getirir
        q = sm(t, a7-.2, a7+.8); s2 = sm(t, a8-.7, a8+.5)*(1-sm(t, tc+.9, tc+1.9)); mz = sm(t, a8-.7, a8+.5)*(1-sm(t, tc+.9, tc+1.9)); wB = (wB[0]*(1-q)+(-147+5*math.sin(t*2))*q, wB[1]*(1-q)+(60-26*sm(t, tc+.2, tc+1.4)+4*math.sin(t*1.4))*q); wA = (eA[0]*(1-s2)-213*s2, eA[1]*(1-s2)-93*s2)
    CYY = 470+30*(1-gel)+5*math.sin(t*1.1)*(1-sm(t, a7-1, a7)); cadi(c, 1400+240*(1-gel), CYY, 1.5, t, None if kay > 0 else wA, wB, agiz=kon, kas=.4*math.sin(t*1.3), gul=.6, bak=-1, eg=.05*math.sin(t*1.4)-.04)
    ist = konus(t, kel('F06', '"İstiyorum'), b6, 8)+konus(t, kel('F07', '"Sesimi'), ts-.2, 9); ge = sm(t, tc, tc+.12)*(1-sm(t, tc+.5, tc+1.5)); aci = sm(t, tc, tc+.1)*(1-sm(t, tc+1.3, tc+1.9)); bos = sm(t, tc+1.7, tc+2.1); GX, GY = 420-26*ge, 430+7*math.sin(t*1.2)*(1-sm(t, a7-1, a7)); se = sm(t, a6-1.4, a6-.2); bogaz = sm(t, tc+.35, tc+1.1)
    BS = .02+.14*sm(t, a4, a4+.6)*(1-se)-.05*ist-.24*ge+.12*bos; ses_ = sm(t, ts-.1, ts+.3)*(1-sm(t, tc+.2, tc+.7))
    denizkizi(c, GX, GY, 1.42, 1, t, a0=1.60, kiv=(0, -.2, -.5), vur=.07, hiz=2., basa=BS, ka=(50, 78), kb=(56-34*bogaz, 62-46*bogaz), sac_=dict(L=225, n=11, a0=2.35), gul=-.15-.5*sm(t, AD[0], AD[2])+.45*se-.6*sm(t, tc, tc+.4), kas=.7+.3*sm(t, AD[0], AD[2])-.55*se+.7*sm(t, tc, tc+.1), bak=.3, yanak=.55*(1-sm(t, a6-1.6, a6-.2)), agiz=max(min(1, ist)+.55*bos*(1-sm(t, tc+3., tc+3.4)), .62*ses_), h=8, goz=(1. if (t % 3.9) < 3.77 else 0)*(1-aci))
    masa(c, t)
    for i, k in enumerate(AD[:8]):                                                          # her adımın altında bir kesik
        o = sm(t, k+.10, k+.34); xk = X0-150+290*(i+.35)/7.+(10 if i % 2 else -6); (parla(c, xk, 846, 46*o, MERCAN, .5*o) if o > 0 else None); kesik(c, xk, 846+5*(i % 2), 52, -.06+.12*(i % 3), o)
    kg = sm(t, a3-.2, a3+.5)
    if kay > 0: kol(c, 1232, 587, X+34, Y0+190-10*0, yon=1, u=225, l=225, w=60, ten=rgb('55447a'), h=12, el=1.7, ela=math.pi+.05)
    if t > tuf:                                                                             # avuçta ufalanır
        q = ln(t, tuf, tuf+1.7); al = max(-46, 176-330*q); al_b = 1-sm(q, .60, .84); rr = np.random.default_rng(31)
        if al_b > .01: c.saveLayerAlpha(None, int(255*al_b)); kagit_kiz(c, X, Y0, 1., 1., v, 0, alt=al); c.restore()
        for i in range(60):
            f = rr.uniform(0, 1); t1 = tuf+1.7*min(f, .62+.16*((i*.618) % 1)); d = t-t1; y1 = Y0+176-330*f; x1 = X+rr.uniform(-26, 30); R = rr.uniform(4, 12); vx = rr.uniform(-46, 46)
            if d > 0: y = min(Y0+178-rr.uniform(0, 26), y1+260*d*d) if i % 3 else y1+40*d+420*d*d; (kopuk(c, x1+vx*min(d, .9), y, R) if y < 1100 else None)
    elif t > tk-.6 or True:
        if kg > 0 and t < kn+1.2:                                                           # kâğıt: kesildikçe çevresi düşer
            dus = max(0., t-kn); q = ln(t, tk, kn); c.save(); c.translate(X0, Y0+600*(1-kg)*0); PR = [yol([(-104, -186), (-20, -186), (-34, -60), (-28, 40), (-66, 200), (-104, 200)], True), yol([(-20, -186), (104, -186), (104, 200), (66, 200), (26, 40), (30, -60)], True)]
            for z, p in zip((-1, 1), PR): c.save(); c.translate(z*(16*dus+0), 980*dus**2); c.rotate(z*50*dus); c.translate(0, 0); kagit(c, p, AK, 6, kg); c.restore()
            if t < kn+.05: c.drawPath(yol([(-104, -186), (104, -186), (104, 200), (-104, 200)], True), boya(AK, kg)); (c.drawPath(yol([(30+8*math.sin(s_*9), -186+386*s_) for s_ in np.linspace(0, q, 30)]), kalem(rgb('8d7f8f'), 2.6)) if q > 0 else None)
            c.restore()
        if t > kn-.02: kagit_kiz(c, X, Y0, 1., ay, v, yur)
    if mk > .02: makas(c, mx, my-120*(1-mk), 2.72+.18*math.sin(t*2), .92, ac)
    if t > ts:                                                                              # ses: ağzından çıkan şerit
        u = sm(t, ts, ts+2.9); n = 150; q = np.linspace(0, 1, n); HX, HY = 1400+1.5*wB[0]-22, CYY+1.5*wB[1]-6; BX, BY = GX+1.42*(9+30*math.sin(BS)+41*math.cos(BS)-20*math.sin(BS)), GY+1.42*(-38+10*abs(BS)+20*math.cos(BS)+41*math.sin(BS)); g = np.minimum(1, q/.70); X_ = BX+(HX-BX)*g; Y_ = BY+(HY-BY)*g**1.4+(34*np.sin(g*7.4-t*1.5)+14*np.sin(g*15-t*2.2))*np.sin(np.pi*g)**.8+26*np.sin(np.pi*g); sr = np.maximum(0, (q-.70)/.30); R = 30-8*sr; X_ += (R*np.sin(sr*13))*(sr > 0); Y_ += (-34*sr+R*.45*(1-np.cos(sr*13)))*(sr > 0); P = np.stack([X_, Y_], 1)
        if t < tc: m = int(n*u); kurdele(c, P[:m], 25, -t*1.1, 9*u, 9)
        else:
            k = int(n*.42); d_ = t-tc; w_ = P[k:].copy(); cs = 1-.62*sm(d_, .05, 2.2); r = np.linspace(0, 1, len(w_)); f = r-0; z_ = (1-np.minimum(1, r/.52)); w_[:, 0] = w_[:, 0]*(1-0)+(HX-w_[:, 0])*(1-cs)*z_*1.35; w_[:, 1] += 120*np.sin(math.pi*min(1, d_*1.0))*z_**1.4*(1-sm(d_, .6, 1.6))*.7; ro = sm(d_, .5, 2.2)*z_**.8*9; w_[:, 0] += 34*np.sin(ro)*z_*sm(d_, .4, 1.6); w_[:, 1] += (46*(1-np.cos(ro))*.8+30*z_)*sm(d_, .4, 1.6); kurdele(c, w_[::-1], 25, 1.2-t*.3, 5, 9)
            y1 = P[:k].copy(); r = np.linspace(0, 1, k); y1[:, 0] -= (y1[:, 0]-BX)*r*sm(d_, 0, .5)*.55; y1[:, 1] += (430*d_**2)*r**.6+900*max(0, d_-.35)**2; (d_ < 1.3 and kurdele(c, y1, 25, -tc*1.1, 4, 7, a=1-sm(d_, .9, 1.3)))
    if mz > 0: kap = .62-.60*sm(t, tc-.16, tc); makas(c, 975+150*(1-mz), 407-230*(1-mz), 2.51, .92, max(.05, kap*sm(t, a8-.3, a8+.5)+.05), 14)
    c.restore()
def kopuk(c, x, y, r, a=1.): kagit(c, skia.Path().addCircle(x, y, r), KOPUK, 5, a); c.drawCircle(x-r*.3, y-r*.3, r*.28, duz((255, 255, 255), .7*a))

def yosun_perde(c, t, T, s=1.0):
    """Koyu yosun kolları iki yandan kapanır (T anında tam kapalı), sonra çekilir."""
    g = sm(t, T-s, T-.12)*(1-sm(t, T+.12, T+s))
    if g <= 0: return
    for k in range(22):
        z = -1 if k % 2 else 1; i = k//2; y = -10+110*i+20*math.sin(k*2.1); n = 30; q = np.linspace(0, 1, n); L = 1320*min(1, g*(1.0+.16*math.sin(k*1.7)**2)); X = (-120 if z > 0 else W+120)+z*q*L; Y = y+(46*np.sin(q*5-t*2.2+k)+90*(1-g)*math.sin(k*3.3)*q)*q; kagit(c, serit(np.stack([X, Y], 1), 190*(1-.55*q**3)*min(1, g*1.7)), (rgb('0e2b2c'), rgb('123a38'), rgb('0a2224'))[k % 3], 10)
