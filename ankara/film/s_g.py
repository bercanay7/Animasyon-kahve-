"""G01-G03: ip gerilir, ülke üç parça kalır; üç taht birbirinin gölgesinde; tahtın direği terazi, terazinin arkası surlu şehir."""
from ortak import *
import s_f
from s_e1 import gen
def T0(): return z_('G01')-1.05
def T_kur(): return T0()+1.45                                                             # ip haritayı çizdi
def T_at(): return kel('G01', 'geri verdi')-.05                                            # ip atar
def T_uc(): return kel('G01', 'birkaç')-.35
P_AD = dict(suleyman='Süleyman', isa='İsa', mehmed='Mehmed')
def T_s(): return kel('G01', 'Edirne')-.10
def T_i(): return kel('G01', 'Bursa')-.10
def T_m(): return kel('G01', 'Amasya')-.10
def T_2(): return z_('G02')-.65                                                            # parçalar dikilip üç duvar olur
def T_mu(): return kel('G02', 'Dördüncüsü')-.35
def T_3(): return z_('G03')-1.0                                                            # tahtın tepesi uzar
def T_kon(): return T_3()+1.25
def T_nf(): return kel('G03', 'derin')-.05
def T_hs(): return kel('G03', 'Oradaki')-.25
def T_gu(): return kel('G03', 'güçlenirse')-.35
def T_el(): return kel('G03', 'ötekini')-.45
# ---- harita (kare koordinatı)
RUM = [(170, 330), (260, 226), (420, 196), (548, 238), (640, 300), (672, 352), (606, 396), (560, 452), (468, 456), (396, 530), (300, 506), (222, 430)]
BUR = [(704, 398), (780, 368), (870, 350), (985, 332), (1016, 440), (960, 548), (850, 566), (744, 548), (650, 520), (640, 486), (676, 440)]
AMA = [(1132, 342), (1220, 340), (1310, 314), (1450, 342), (1566, 328), (1588, 436), (1500, 526), (1360, 548), (1204, 524), (1124, 436)]
BEY = [([(985, 332), (1060, 322), (1132, 342), (1124, 436), (1204, 524), (1090, 556), (960, 548), (1016, 440)], 'b98127', 8, -46), ([(650, 520), (744, 548), (850, 566), (840, 660), (770, 706), (700, 652), (664, 590)], '7a4a86', -46, 26), ([(850, 566), (960, 548), (1090, 556), (1080, 680), (1010, 792), (930, 806), (842, 778), (770, 706), (840, 660)], '5f7a3a', -14, 48), ([(1090, 556), (1204, 524), (1360, 548), (1390, 640), (1376, 752), (1250, 736), (1164, 806), (1010, 792), (1080, 680)], '2f7a86', 10, 52), ([(1360, 548), (1500, 526), (1588, 436), (1566, 328), (1690, 372), (1744, 520), (1702, 644), (1600, 696), (1480, 706), (1376, 752), (1390, 640)], 'a8683a', 50, 22)]
ANA = [(704, 398), (780, 368), (870, 350), (985, 332), (1060, 322), (1132, 342), (1220, 340), (1310, 314), (1450, 342), (1566, 328), (1690, 372), (1744, 520), (1702, 644), (1600, 696), (1480, 706), (1376, 752), (1250, 736), (1164, 806), (1010, 792), (930, 806), (842, 778), (770, 706), (700, 652), (664, 590), (650, 520), (640, 486), (676, 440)]
UC = (('suleyman', RUM, SUL, 'Edirne', (430, 392), (424, 486), T_s), ('isa', BUR, ISA, 'Bursa', (822, 494), (826, 588), T_i), ('mehmed', AMA, MEH, 'Amasya', (1360, 470), (1362, 572), T_m))
def _hr_arka(b):
    """Keten sayfada deniz: mavi bez, dalga dikişleri; kenarda sırma çerçeve."""
    b.parca(dik(-300, -300, W+300, H+300, 2), rgb('eadcb8'), 'keten', 0, 1, 0, kal=.8, dokuH=.7); q = dik(60, 70, 1860, 1010, 18); b.parca(q, rgb('7fb0b8'), 'bez', 4, 40, -8, ton=('r', 960, 500, 1000, rgb('a8ccc4'))); b.save(); b.kirp(q); r = _r(401)
    for i in range(120): x, y = r.uniform(60, 1860), 90+15.2*(i % 60)+r.uniform(-4, 4); b.ip(egri([(x, y), (x+16, y-9), (x+32, y), (x+48, y-9), (x+64, y)], False), rgb('4f8a9a'), 4, .7, 1.6, .3)
    b.restore(); b.kordon(q, ALTIN, 9, h=4); b.kordon(dik(38, 48, 1882, 1032, 22), KIZIL, 6, met=0)
def merkez(P): A = np.array(P, float); return A.mean(0)
def kardes(b, i, t, x, y, s, u, k=1., **f):
    """Haritada ya da sahnede duran kardeş; u: diklemesine açılışı."""
    kim = UC[i][0]; e = dict(bak=(.0, .05), goz=kirp_goz(t, T_s()+1.1+i*.8, T_2()+.9+i*.5, T_2()+3.1+i*.3)); e.update(f); b.save(); b.tasi(x, y); b.olc(1, max(.03, u)); boydan(b, kim, 0, 0, s, k, e, t=t+i, kol1=((-40, 62), (-6, 104)), kol2=((44, 66), (30, 112))); b.restore()
def harita(b, t, kardes_=True, uc=True):
    T, K, A, U = T0(), T_kur(), T_at(), T_uc(); a, c, m = [sm(t, f()-.55, f()+.35) for f in (T_s, T_i, T_m)]; g = sm(t, T_m()+1.05, T_2()+.1); cx, cy, z = 960, 540, lerp(1.10, 1.03, sm(t, T, K+1)); w = .10*sm(t, U-.2, T_s()-.5); z += w
    for u, (x, y, q) in ((a, (560, 372, 1.62)), (c, (830, 470, 1.62)), (m, (1290, 460, 1.62)), (g, (960, 520, 1.06))): cx, cy, z = lerp(cx, x, u), lerp(cy, y, u), lerp(z, q, u)
    b.save(); kamera(b, cx, cy, z); bas(b, 'hrarka', _hr_arka, 1.3, pay=290); on = sm(t, K-.45, K+.1); ger = sm(t, K, A)*(1-sm(t, A, A+.05)); tit = math.sin(t*70)*2.4*ger; ku = sm(t, U-.1, U+.7)
    # beyliklerin parçaları: önce kızıl ülkenin içinde, ip atınca kendi rengine döner ve çekilir
    for j, (P, col, dx, dy) in enumerate(BEY):
        f = ln(t, A+.05+.13*j, A+.42+.13*j); cc = math.cos(math.pi*f); M = merkez(P); k = yay(t, A+.05+.13*j, A+.75+.13*j, 1.3) if t > A else 0; b.save(); b.tasi(M[0]+dx*k, M[1]+dy*k+tit*.4); b.olc(max(.07, abs(cc)), 1); b.tasi(-M[0], -M[1]); p = egri(P); (b.kat(on) if on < 1 else None)
        if on > .01: b.parca(p, KIZIL if cc > 0 else kar(rgb(col), rgb('c8b48e'), (.15+.45*ku)), 'kece', 12, 26, 14-4*ku); b.dikis(egri([tuple(M+(np.array(q)-M)*.90) for q in P]), kar(rgb(col), KEMIK, .55) if cc <= 0 else rgb('e08a6a'), 14, 9, 4, .9); ((b.save(), b.kirp(p), [gunes_(b, M[0]+dx, M[1]+dy, 27, ALTIN, rgb('7a1626'), 14, 24) for dx, dy in ((-70, -30), (64, 34), (0, 110), (90, -90), (-110, 80))], b.restore(), b.kordon(p, ALTIN, 6, h=4)) if cc > 0 and YT[0] is not None else None); (sancakcik(b, M[0]-4, M[1]+34, rgb(col), t, j, yay(t, A+.5+.13*j, A+.95+.13*j)) if f >= 1 else None)
        (b.restore() if on < 1 else None); b.restore()
    for i, (kim, P, col, ad, F, Y_, TT) in enumerate(UC if uc else ()):
        n = sm(t, TT()-.18, TT()+.45); M = merkez(P); b.save(); b.tasi(0, -9*ku+tit*.4); (b.kat(on) if on < 1 else None)
        if on > .01:
            p = egri(P); b.parca(p, KIZIL, 'kadife', 16+26*ku, 34, 18+8*ku)
            if YT[0] is not None: b.save(); b.kirp(p); [gunes_(b, M[0]+dx, M[1]+dy, 27, ALTIN, rgb('7a1626'), 14, 24) for dx, dy in ((-170, -34), (-60, 24), (52, -36), (160, 22), (-172, 80), (54, 90), (-60, -100))]; b.restore(); b.kordon(p, ALTIN, 7, h=5)      # düz kızıl kadife çiğ et gibi okunuyordu: sırma güneşli kaftan kumaşı
            if n > 0: b.save(); b.kirp(p); b.parca(daire(F[0], F[1], 20+420*n), col, 'kadife', 46, 34, 14); b.restore()
            b.dikis(egri([tuple(M+(np.array(q)-M)*.92) for q in P]), kar(col if n > .5 else KIZIL, KEMIK, .5), 15, 10, 4.6, 1.); (b.kordon(p, ALTIN, 7*ku, h=5) if ku > .02 else None)
        (b.restore() if on < 1 else None); b.restore()
    # Musa: yeşilin arkasında, sarı
    mu = sm(t, T_m()+.95, T_m()+1.4)
    if mu > 0 and kardes_ and YT[0] is None: b.save(); b.kirp(dik(1100, 0, 1700, 462)); boydan(b, 'musa', 1452, lerp(560, 452, mu), .50, -1, dict(bak=(.7, 0), kas=.2, cat=.4), t=t); b.restore()
    for i, (kim, P, col, ad, F, Y_, TT) in enumerate(UC):
        u = yay(t, TT(), TT()+.42, 1.4)
        sn_ = (1-sm(t, T_2()-.50, T_2()-.05)) if kardes_ else 0            # künyeler, eller gelmeden kapanır
        if sn_ > 0: b.kat(sn_); adlik(b, P_AD[kim], Y_[0], Y_[1]+78, col, sm(t, TT()+.35, TT()+.95), 50, 70); (levha(b, ad, *Y_, col, t, TT()) if u > 0 else None); b.restore()
        if u > 0 and kardes_: b.boya(daire(F[0]+26, F[1]-6, 76, 15), (20, 6, 16), .4*min(1, u), 9); kardes(b, i, t, F[0], F[1]-9, .52, u, (1, 1, -1)[i], bak=((.2, 0), (-.6, 0), (.6, 0))[i])
    # sınır ipi
    if t < A+.75:
        P0 = s_f.yazi_yol(); L0 = np.concatenate([np.array(p, float) for p in P0]); q = ln(t, T+.15, K); C = np.array(ornek(ANA+[ANA[0]], 200)); R = np.array(ornek(RUM+[RUM[0]], 120)); col = rgb('5a1a2a')
        if t < A:
            n1 = len(L0)*3//5; [b.ip(yol(G), col, 8+3*q, 1., 5+3*q, .5) for G in (ip_gez(L0[:n1], C, q, 26, 260), ip_gez(L0[n1:], R, q, 20, 160))]
            if q >= 1: [b.ip(yol(G*1.0+[0, tit]), rgb('e08a6a'), 3, .9, 8, .3) for G in (C, R)]
        else:                                                                              # kopan ip iki yana savrulur
            v = ln(t, A, A+.75); n = 200; k = np.linspace(0, 1, n)[:, None]; s = np.where(k < .5, -1, 1); G = C+np.concatenate([s*(260+900*v)*v*(.3+np.abs(k-.5)), -240*v*(1-v)*np.sin(k*22+v*9)-60*v+900*v*v*v], 1); [b.ip(yol(g_), col, 11, 1-v**3, 9, .5) for g_ in (G[:n//2], G[n//2:])]; R2 = R+np.array([-700*v*v, -160*v+500*v*v]); b.ip(yol(R2), col, 11, 1-v**3, 9, .5)
    b.restore(); return cx, cy, z
def levha(b, ad, x, y, col, t, T):
    """Şehir adı: fildişi kurdele üstünde nakış."""
    u = sm(t, T+.05, T+.40); w = (68+25*len(ad))*u
    if u < .05: return
    p = egri([(x-w-34*u, y-46, 's'), (x+w+34*u, y-46, 's'), (x+w+10*u, y, 's'), (x+w+34*u, y+46, 's'), (x-w-34*u, y+46, 's'), (x-w-10*u, y, 's')]); b.parca(p, FIL, 'atlas', 74, 14, 9); b.kordon(p, col, 6, h=4); yazi(b, ad, x, y+25, 84, kar(col, SIYAH, .35), ln(t, T+.15, T+.75), mat='atlas', h=84, kont=kar(col, SIYAH, .55), tohum=len(ad))
def sancakcik(b, x, y, col, t, i, u):
    """Beyin küçük sancağı ve çadırı."""
    if u <= 0: return
    b.save(); b.tasi(x, y); b.olc(.52*u); cadir(b, 0, 0, .62, kar(col, SIYAH, .12), .4, i+3); b.parca(serit(np.linspace([96, 4], [96, -176], 8), 8), rgb('6a4024'), 'iplik', 30, 4, 5, aci=1.57); w = 6*math.sin(t*4+i); b.parca(egri([(100, -174, 's'), (150, -170+w), (206, -160-w, 's'), (150, -138+w), (100, -122, 's')]), kar(col, KEMIK, .12), 'atlas', 36, 12, 9); b.restore()
HARITA = isik_((-.50, -.68, .54), (1.16, 1.04, .86), (.34, .35, .38), (.10, .08, .06), [], (800, 320, 1600, ((255, 240, 204), (236, 220, 178), (170, 160, 130)), (0, .5, 1), .32), 1.0, ruz=.35)
# ---- G02: üç duvar, üç eş taht. Dünya genişliği 2700
TX3 = (420, 1000, 1580); TYE = 900; TS = 1.18; X_M = 2090
def _uc_yer(b):
    """Tahtların halısı ve tavan saçağı."""
    P = [(-60, 560), (2760, 560)]; b.parca(yol([(-60, 300), (2760, 300), (2760, 760), (-60, 760)], True), rgb('5a1c2a'), 'kece', 24, 30, 10); [b.kordon(yol([(-60, y), (2760, y)]), rgb('d9b56a'), 7, met=0) for y in (322, 344, 640)]; [gunes_(b, 90+180*i, 480, 44, rgb('d9b56a'), rgb('24406e'), 12, 30) for i in range(15)]; [b.dikis(yol([(-60, y), (2760, y)]), rgb('b98a5a'), 16, 10, 4) for y in (380, 580)]
def _uc_sacak(b): sacakli(b, 150, 66, 16, rgb('6a1a2c'), x0=-60, x1=2760, ust=-200); b.kordon(yol([(-60, 14), (2760, 14)]), ALTIN, 18, h=9)
def duvar_yol(i): x0, x1 = ((-80, 716), (704, 1296), (1284, 2000))[i]; return [(x0, 60), ((x0+x1)/2, 50), (x1, 60), (x1+(10 if i < 2 else 0), 420), (x1, 860), ((x0+x1)/2, 868), (x0, 860), (x0-(10 if i else 0), 420)]
def _duvar_ic(b, i): 
    x0, x1 = ((-80, 716), (704, 1296), (1284, 2000))[i]; c = (SUL, ISA, MEH)[i]; b.kordon(yol([(x0+34, 150), (x0+34, 830)]), ALTIN, 6); b.kordon(yol([(x1-34, 150), (x1-34, 830)]), ALTIN, 6); [gunes_(b, x, y, 26, ALTIN, kar(c, SIYAH, .4), 12, 20) for x in np.arange(x0+110, x1-60, 118) for y in (250, 420, 590, 760)]
def goz_yolu(t):
    """G02 kamerası."""
    a, c = sm(t, T_2(), T_2()+1.0), sm(t, T_mu()-.2, T_mu()+.75); z = lerp(lerp(1.04, 1.0, a), 1.36, c)+.05*sm(t, T_mu()+.8, T_3()); return lerp(1000, 1930, c)-30*(1-a)+20*sm(t, T_mu()+.8, T_3()), lerp(566, 610, c), z
_HK = [982.304, 515.945, 1.0978]                                                          # harita bırakıldığı andaki kamera: ülkeler tam oradan kalkar
def ucler(b, t, tavan=True, uz=0.):
    """uz: yeşil tahtın tepe topunun uzaması (px)."""
    T, M = T_2(), T_mu(); cx, cy, z = goz_yolu(t); b.save(); kamera(b, cx, cy, z); q = sm(t, T+.05, T+.95); (b.parca(dik(-100, -400, 2800, 1500, 2), rgb('4a3a1e'), 'kadife', 0, 1, 0), [pano(b, x, 90, x+318, 852, rgb(c), rgb('7a5a20'), h=5, tohum=j) for j, (x, c) in enumerate(((2012, 'a8842e'), (2342, '94702a')))]) if q >= 1 else None
    for i in (2, 1, 0):
        A, B = np.array(ornek(UC[i][1]+[UC[i][1][0]], 120)), np.array(ornek(duvar_yol(i)+[duvar_yol(i)[0]], 120)); A = np.roll(A[:-1], -int(np.argmin(A[:-1].sum(1))), 0); B = np.roll(B[:-1], -int(np.argmin(B[:-1].sum(1))), 0); A = (A-[_HK[0], _HK[1]+9])*_HK[2]/1.04+[cx, cy]; P_ = A*(1-q)+B*q; p = yol(P_, True); b.parca(p, (SUL, ISA, MEH)[i], 'kadife', lerp(42, 6+2*i, q), 40, 22, kal=lerp(1., .8, q)); (b.dikis(yol(P_.mean(0)+(P_-P_.mean(0))*lerp(.92, .97, q), True), kar((SUL, ISA, MEH)[i], KEMIK, .5), 16, 11, 5, 1-sm(q, .15, .7)) if q < .7 else None); b.kordon(p, ALTIN, 8, h=5)
        if q >= 1: b.save(); b.kirp(p); b.kat(sm(t, T+.95, T+1.45)); _duvar_ic(b, i); b.restore(); b.restore()
    y0 = lerp(1500, 0, sm(t, T+.2, T+.9)); gen(b, 'ucyer', _uc_yer, 2760, 860, .8, 0, 440+y0) if y0 < 1400 else None
    dk = [kel('G02', 'babasının')-.10+.24*i for i in range(3)]; ka = [kel('G02', 'tahtını')+.5+.10*i for i in range(3)]
    for i in (2, 1, 0):                                                                    # gölge komşusunun üstüne düşer
        u = yay(t, dk[i], dk[i]+.34, 1.2)
        if u > 0:
            X = TX3[i]; g = sm(t, dk[i]+.2, dk[i]+.9); b.save(); b.tasi(X, TYE-20); b.boya(yol([(-190, 0), (210, 0), (210+330*g, -470*g), (150+330*g, -560*g), (-40+330*g, -560*g), (-150+330*g, -430*g)], True), (18, 4, 14), .46*g, 16); b.restore()
    for i in (0, 1, 2):
        u = yay(t, dk[i], dk[i]+.34, 1.2); X = TX3[i]
        if u > 0: b.save(); b.tasi(X, TYE); b.olc(u, u); taht(b, 0, 0, TS, h=40); b.restore()
        if u > 0 and i == 2 and uz > 0: b.parca(dik(X-13, TYE-506*TS-uz, X+13, TYE-506*TS+8, 8), ALTIN, 'sirma', 70, 12, 14, aci=1.57)
        k = sm(t, dk[i]+.6, dk[i]+1.1); el_ = lerp(0, 1, k); s_ = 1.16; q2 = sm(t, T, T+.8); A = (np.array(UC[i][4], float)-[_HK[0], _HK[1]+9])*_HK[2]/1.04+[cx, cy]; B = np.array([X-(280, 270, 278)[i], TYE+66]); P_ = A*(1-q2)+B*q2; bk = ((.75, .1), (.8*math.cos(max(0, t-ka[1])*1.9), .1), (-.75, .1))[i] if t > ka[i] else (.7, .3); bk = tuple(lerp(u0, u1, q2) for u0, u1 in zip(((.2, 0), (-.6, 0), (.6, 0))[i], bk)); dq = sm(t, T+.26, T+.46); dn = max(.55, abs(1-2*dq)) if i == 2 else 1.; (b.boya(daire(P_[0]+28, P_[1]+3, 80, 16), (20, 6, 16), .4*(1-q2), 9) if q2 < 1 else None); b.save(); b.tasi(P_[0], P_[1]); b.olc(dn, 1); boydan(b, UC[i][0], 0, 0, lerp(.52*_HK[2]/1.04, s_, q2), -1 if i == 2 and dq < .5 else 1, dict(bak=bk, cat=.7*k, kas=-.2*k+.2*(1-k), goz=lerp(1., .95, q2)*kirp_goz(t, T+1.2+i*.4, T+2.7+i*.3)), kol1=((lerp(-40, -34, q2), lerp(62, 74, q2)), (lerp(-6, 22, q2), lerp(104, 128, q2))), kol2=((lerp(44, 66, el_), lerp(66, 58, el_)), (lerp(30, 128, el_), lerp(112, 66, el_))), t=t+i); b.restore()
    # Musa: yeşil tahtın arkasında, kimsenin bakmadığı yerde bekler
    ay_ = abs(math.sin(max(0, t-M-1.2)*7.5))*(M+1.2 < t < T_3()-.2); mb = lerp(-.8, .05, sm(t, kel('G02', 'şimdilik')-.1, kel('G02', 'şimdilik')+.15)); mb = lerp(mb, -.8, sm(t, kel('G02', 'bekliyordu')+.1, kel('G02', 'bekliyordu')+.35)); b.boya(daire(X_M+60, TYE+52, 170, 22), (16, 4, 10), .5, 14); boydan(b, 'musa', X_M, TYE+44, 1.16, -1, dict(bak=(-mb, .05), cat=.55, kas=.1+.4*(abs(mb) < .3), goz=.92*kirp_goz(t, M+1.0, M+2.4)), kol1=((-46, 70), (44, 70)), kol2=((52, 66), (-26, 84)), t=t, egil=-.03, bas=.03*math.sin(t*1.4)+.02*ay_)
    if tavan and t > T+.35: s0 = lerp(-420, 0, sm(t, T+.35, T+1.)); b.save(); b.tasi(0, s0-10); _uc_sacak(b); b.restore()
    b.restore(); return cx, cy, z
UCL = isik_((-.52, -.60, .58), (1.10, .90, .66), (.27, .24, .28), (.12, .07, .05), [], (900, 200, 1600, ((255, 214, 150), (214, 130, 80), (80, 30, 40)), (0, .45, 1), .6), 1.06, ruz=.35)
# ---- G03: surlu şehir ve terazi (J03 aynı işlevleri çağırır)
def _sh_gok(b): gok(b, 960, 1400, rgb('6fa6bc'), rgb('f6e0b0'), 32, None, 16, tohum=41, ton=.06); [bulut(b, x, y, s, rgb('fbf6e8'), .8, tohum=i+410, ic=rgb('c4dcd8'), en=1.5, h=6) for i, (x, y, s) in enumerate(((260, 170, 1.0), (1000, 110, .8), (1690, 200, 1.2)))]
def _sh_sehir(b):
    """Tepede damlar ve kubbeler (üstlerinde yalnız topuz), önünde iki kat sur."""
    P = [(-80, 640), (300, 520), (700, 420), (1000, 400), (1400, 440), (1700, 530), (2000, 640)]; q = tepe(b, P, rgb('a9a06a'), h=6, kabH=18); tarla(b, q, P, 111, rgb('b8ac72'), rgb('94945e'), 9, 120, .8, .2); r = _r(411)
    for k in range(3):
        for i in range(24):
            x = 40+i*80+r.uniform(-16, 16)+30*k; y = float(np.interp(x, [p[0] for p in P], [p[1] for p in P]))+30+64*k; h, w = r.uniform(46, 96), r.uniform(56, 84); c = (rgb('d9c09a'), rgb('c8a27c'), rgb('e6d3ac'), rgb('cfae94'))[int(r.integers(4))]; b.parca(dik(x, y-h, x+w, y+70, 3), c, 'keten', 9+k, 13, 6, dokuH=.4); b.parca(yol([(x-7, y-h+3), (x+w/2, y-h-24), (x+w+7, y-h+3)], True), rgb('a4482f'), 'kadife', 11+k, 10, 6); b.parca(dik(x+w*.36, y-h+18, x+w*.6, y-h+42, 3), rgb('4a3040'), 'bez', 12+k, 4, -2)
        if k == 0: [_kubbe(b, *a) for a in ((960, 430, 1.25), (560, 486, .7), (1420, 486, .75), (1190, 440, .55))]
    s_a._duvar(b, -80, 2000, 590, 760, rgb('c4ae86'), 22); [s_a._kule(b, x, 118, 540, 760, 28) for x in range(60, 2000, 300)]
def _kubbe(b, x, y, s):
    b.save(); b.tasi(x, y); b.olc(s); b.parca(dik(-130, -36, 130, 110, 4), rgb('dcc39a'), 'keten', 12, 20, 9, dokuH=.4); [b.parca(egri([(i*52-14, 40, 's'), (i*52-14, 4), (i*52, -12), (i*52+14, 4), (i*52+14, 40, 's')]), rgb('4a3040'), 'bez', 16, 4, -3) for i in (-2, -1, 0, 1, 2)]; b.parca(dik(-96, -72, 96, -34, 4), rgb('cfae84'), 'keten', 13, 10, 7); p = egri([(-100, -70, 's'), (-92, -128), (-52, -176), (0, -194), (52, -176), (92, -128), (100, -70, 's')]); b.parca(p, rgb('6f8f96'), 'atlas', 16, 34, 26); [b.dikis(egri([(k*96, -72), (k*70, -140), (0, -192)], False), rgb('c4d6d2'), 11, 8, 3) for k in (-.9, -.45, 0, .45, .9)]; b.parca(daire(0, -204, 11), ALTIN, 'sirma', 24, 9, 9, ol=.6); b.restore()
def _sh_sur(b):
    """Ön sur: kare genişliğinde, iki yanda birer büyük kule."""
    s_a._duvar(b, -80, 2000, 700, 1130, rgb('d2bd96'), 40); [s_a._kule(b, x, 150, 640, 1130, 54) for x in (640, 1280)]; [s_a._kule(b, x, 230, 540, 1130, 62) for x in (150, 1770)]
def _deniz(b, t):
    for i, (y, c) in enumerate(((880, '3f86a0'), (950, '34748e'), (1020, '2a617c'))): X = np.linspace(-80, 2000, 27); p = egri([(-80, 1300, 's'), (-80, y, 's')]+[(x, y+13*math.sin(x*.012+t*(1.1+.2*i)+i*2)) for x in X[1:-1]]+[(2000, y, 's'), (2000, 1300, 's')]); b.parca(p, rgb(c), 'atlas', 70+14*i, 30, 18); b.dikis(egri([(x, y+13*math.sin(x*.012+t*(1.1+.2*i)+i*2)+16) for x in X], False), rgb('cfe8e6'), 16, 13, 4, .8)
KULE = {-1: (150, 600), 1: (1770, 600)}                                                      # elin çıktığı mazgallar
def agirlik_altin(b):
    """Varsayılan ağırlık: iki kulplu altın külçe."""
    b.parca(egri([(-44, 0, 's'), (-34, -58, 's'), (34, -58, 's'), (44, 0, 's')]), ALTIN, 'sirma', 150, 20, 20, ol=.7); b.kordon(egri([(-14, -58), (-12, -80), (12, -80), (14, -58)], False), SAFRAN, 8, h=6); b.kordon(yol([(-40, -20), (40, -20)]), FIL, 5)
def surlu_sehir(b, t, el=None, agirlik=None, nefes=0., yanit=1, on=None, halk=0.):
    """Kareyi dolduran surlu şehir. el: (x, y) elin ucu ya da None; agirlik: elde duran şeyi çizen işlev (b, taban ortası 0,0); nefes 0-1: surların göğsü kabarır;
    yanit: el hangi yandaki kuleden çıkar (-1 sol, 1 sağ); on: denizle sur arasına bir şey çizer (gemi); halk 0-1: mazgalların arasından başlar uzanır."""
    bas(b, 'shgok', _sh_gok, pay=60); b.save(); b.tasi(960, 1000); b.olc(1+.016*nefes, 1+.045*nefes); b.tasi(-960, -1000); bas(b, 'shsehir', _sh_sehir, pay=60); b.restore(); (surdakiler(b, t, halk) if halk > 0 else None); b.save(); b.tasi(960, 1100); b.olc(1+.030*nefes, 1+.085*nefes); b.tasi(-960, -1100); bas(b, 'shsur', _sh_sur, pay=60); b.restore()
    if nefes > .02: [bulut(b, 960+k*(330+260*nefes), 640-30*nefes, .5+.5*nefes, rgb('fbf6e8'), .5*math.sin(math.pi*min(1, nefes)), tohum=k+415, h=60) for k in (-1, 1)]
    _deniz(b, t); (on(b) if on else None)
    if el: sur_eli(b, el[0], el[1], t, yanit, agirlik)
def surdakiler(b, t, u):
    """Mazgalların arkasından uzanan başlar; soldaki kulede imparator."""
    C = (rgb('8a4a5a'), rgb('4f7a86'), rgb('c08a3a'), rgb('6f8a5a'), rgb('9a5a3a'))
    for i, x in enumerate((318, 420, 540, 760, 880, 1062, 1170, 1410, 1530)):
        v = yay(u, .06*i, .06*i+.45, 1.4)
        if v <= 0: continue
        b.save(); b.tasi(x, 790-186*v+2*math.sin(t*3+i)); s = .34; b.parca(egri([(-46, 24), (0, 12), (46, 24), (54, 120, 's'), (-54, 120, 's')]), C[i % 5], 'kece', 34, 14, 9); yuz(b, 0, 0, s, a=.06*math.sin(t*2+i), ten=(rgb('e0b088'), rgb('cf9a70'), rgb('ecc4a0'))[i % 3], sakal=(rgb('4a3020'), rgb('8a5a30'), rgb('c9c0b0'))[i % 3], sakalt=('yok', 'kisa', 'uzun')[i % 3], biyik=0 if i % 3 == 0 else .8, sboy=.4, bak=(.5*math.sin(t*.9+i), .3), kas=.5, gul=.5, agiz=.35*(u < 1), goz=1.05*kirp_goz(t, T_nf()+1.1+.23*i, T_nf()+3.+.17*i), tohum=90+i); b.save(); b.olc(s); b.parca(egri([(-96, -30), (-92, -92), (-50, -134), (0, -146), (50, -134), (92, -92), (96, -30), (60, -64), (0, -76), (-60, -64)]), kar(C[(i+2) % 5], KEMIK, .3), 'kece', 40, 30, 20); b.restore(); b.restore()
    v = yay(u, .1, .7, 1.1); (b.save(), b.tasi(150, lerp(760, 366, v)), b.olc(.55), yarim(b, 'imparator', 0, 0, 1., 1, .02*math.sin(t*1.5), uz=420, bak=(.8, .25), kas=.3, goz=kirp_goz(t, T_nf()+1.6, T_nf()+4.)), b.restore()) if v > 0 else None
def kusatma(b, t, u):
    """Beri kıyıda yıllanmış kuşatma: çadırlar ve mızraklar. u: 1 yerinde, 0 kare altında."""
    if u <= 0: return
    b.save(); b.tasi(0, 330*(1-u)); gen(b, 'kusat', _kusat, 2040, 640, .8, -60, 560); b.restore()
def _kusat(b):
    r = _r(421); mizrak(b, np.linspace(10, 2030, 60)+r.uniform(-9, 9, 60), 420, 190, rgb('4a2c22'), 7, rgb('f4e4c0'), 12, .06, (rgb('b03a30'), rgb('8a2a30'), rgb('c0803a'))); [cadir(b, x, 446, .82, c, .5, i+3) for i, (x, c) in enumerate(((180, KIZIL), (560, rgb('c8b48e')), (1010, BORDO), (1450, rgb('c8b48e')), (1840, KIZIL)))]; P = [(-60, 440), (600, 424), (1300, 444), (2100, 426)]; q = tepe(b, P, rgb('8a7a48'), h=120, kabH=26); tarla(b, q, P, 122, rgb('9a8850'), rgb('74683e'), 10, 120, .85, .2)
def imp_kol(b, P, w0, w1, **k):
    """İmparatorun kolu: fildişi yen, enine vişne ve sırma şeritler (mor Mustafa'nındır, bu kolda kullanılmaz)."""
    k.setdefault('manset', ALTIN); kol(b, P, w0, w1, rgb('e2d4b4'), **k); Q = ornek(P, 24)
    for i in (7, 13, 19):
        d_ = Q[i+1]-Q[i-1]; d_ = d_/max(1e-6, np.hypot(*d_)); w = lerp(w0, w1, i/23.)*.5-2; q = np.array([-d_[1], d_[0]])*w; h = k.get('h', 60)+3; b.kordon(yol([tuple(Q[i]-q), tuple(Q[i]+q)]), rgb('9a3048'), 12, h=3, met=0); b.kordon(yol([tuple(Q[i]-q+d_*10), tuple(Q[i]+q+d_*10)]), ALTIN, 5, h=4)
def sur_eli(b, x, y, t, yan=1, agirlik=None, pa=1., ic=1.):
    """Kulenin mazgalından uzanan uzun kol; yüzü yok. Erguvan yen, sırma manşet; kimin olduğu yazmaz."""
    kx, ky = KULE[yan]; X0, Y0 = kx, ky+76; b.save(); b.tasi(kx, ky+126); b.olc(1, max(.02, pa)); b.tasi(-kx, -ky-126);                  # mazgal açılır, kol içinden yükselir
    b.save(); b.tasi(x, y); (agirlik or agirlik_altin)(b) if agirlik is not False else None; b.restore(); k = egri([(kx-76, ky+126, 's'), (kx-76, ky+10), (kx, ky-46), (kx+76, ky+10), (kx+76, ky+126, 's')]); b.parca(k, rgb('2a1c2c'), 'bez', 66, 12, -8); b.kordon(k, rgb('b4543a'), 9, h=5, met=0); b.restore(); hx, hy = x+yan*30, y-104; b.save(); (b.kirp(k), b.tasi(0, 230*(1-ic))) if ic < 1 else None; ic > .02 and imp_kol(b, [(X0, Y0), ((X0+hx)/2+yan*34, (Y0+hy)/2-46), (hx, hy)], 96, 66, mat='atlas', h=160, ten=rgb('d8a684'), els=2.5, a=math.pi/2+yan*.55); b.restore(); b.parca(dik(kx-96, ky+108, kx+96, ky+136, 5), rgb('c0a878'), 'keten', 176, 9, 8, dokuH=.4)
def _kefe_ici(b, r, on):
    ry = r*.34
    if not on: b.parca(egri([(-r, 0, 's'), (-r*.8, r*.34), (0, r*.52), (r*.8, r*.34), (r, 0, 's')]), rgb('b98127'), 'sirma', 90, 40, 26, ol=.8); p = daire(0, 0, r, ry); b.parca(p, rgb('8a5a22'), 'sirma', 96, 30, -14, ol=.9); b.kordon(p, ALTIN, 11, h=6)
    else: b.kordon(egri([(-r, 0), (-r*.7, ry*.72), (0, ry), (r*.7, ry*.72), (r, 0)], False), ALTIN, 13, h=8)
KFR = 236; TRZ = (960, 250, 470, 330)                                                      # kefe yarıçapı; mil x, mil y, kol boyu, ip boyu
def kefe_yeri(yan, e):
    """e: eğim (+ sol iner). Kefenin ekran yeri."""
    x, y, L, h = TRZ; a = -.30*e; X, Y = x+yan*L*math.cos(a), y+yan*L*math.sin(a); return X, Y+h
def terazi(b, t, e, sol=None, sag=None, ac=1., direk=True):
    """Terazi; sol/sag: kefenin içindekini çizen işlev (b; (0,0) kefenin ortası). ac: kolların açılması 0-1."""
    x, y, L, h = TRZ; a = -.30*e
    if direk:                                                                              # boğumlar yuvarlak: yatay çubuk haç okunuyordu
        b.parca(egri([(x-15, y-4, 's'), (x+15, y-4, 's'), (x+20, 1300, 's'), (x-20, 1300, 's')]), ALTIN, 'sirma', 110, 14, 16, aci=1.57, ol=.8)
        for k, r_ in ((y-10, 22), (560, 24), (800, 24)): b.parca(daire(x, k, r_), SAFRAN, 'atlas', 130, 12, 13)
    if ac <= .01: return
    b.save(); b.tasi(x, y); b.don(a); b.olc(ac, 1); p = egri([(-L-12, -8), (-L*.5, -30), (0, -22), (L*.5, -30), (L+12, -8), (L*.5, -2), (0, 22), (-L*.5, -2)]); b.parca(p, ALTIN, 'sirma', 130, 14, 16, ol=.8); [gunes_(b, k*L*.42, -14, 20, SAFRAN, KIZIL, 10, 146) for k in (-1, 1)]; b.restore(); gunes_(b, x, y, 46, ALTIN, KIZIL, 14, 150)
    if ac < .15: return
    q = min(1., ac)                                                                        # kollar açılırken kefeler de iner; direk kolun üstüne taşmaz (haç okunmasın)
    for yan, ic in ((-1, sol), (1, sag)):
        X, Y = kefe_yeri(yan, e); X = x+(X-x)*q; Y -= h*(1-q); sl = 7*math.sin(t*1.9+yan); b.save(); b.tasi(X+sl, Y); b.olc(q); [b.kordon(yol([(-sl, -h), (k*KFR*.93, -4+(KFR*.34*.5 if k == 0 else 0)*-1)]), ALTIN, 6, h=5) for k in (-1, 0, 1)]; _kefe_ici(b, KFR, False); (ic(b) if ic else None); _kefe_ici(b, KFR, True); b.restore()
SEHIR = isik_((-.46, -.70, .58), (1.20, 1.10, .92), (.33, .35, .40), (.13, .11, .08), [], (960, 260, 1500, ((255, 246, 212), (220, 224, 190), (110, 150, 176)), (0, .42, 1), .60), 1.0, ruz=.55)
KEFE_ISIK = SEHIR
def egim(t):
    """+ : kızıl iner; - : yeşil iner (ağırlık binince)."""
    g, k = T_gu(), T_el()+.62; e = .10*math.sin(t*1.5)*(1-sm(t, g-.2, g)); a = max(0, t-g); e += .95*(1-math.exp(-a*4.2)*math.cos(a*7)) if a > 0 else 0; c = max(0, t-k); return e-(1.70*(1-math.exp(-c*3.4)*math.cos(c*5.2)) if c > 0 else 0)
def _ic_taht(kim, s, k, y=1): return lambda b: (taht(b, -30, 40, s*.62, h=100), boydan(b, kim, 84*y, 52, s*.74, -y, dict(bak=(.5, .2), kas=.3, cat=.5*k)))
def sahne3(b, t, y_=0.):
    """G03'ün son düzeni; t, G03'ün sonundan 3 sn sonrasına kadar çizilir."""
    g, E_ = T_gu(), T_el(); nf = math.sin(math.pi*ln(t, T_nf(), T_nf()+1.55))**1.3; e = egim(t); ac = yay(t, T_hs()-.25, T_hs()+.35, .8); el = None; kon = E_+.62
    pa = sm(t, E_-.62, E_-.40)*(1-sm(t, kon+1.38, kon+1.62)); ic = sm(t, E_-.44, E_-.16)*(1-sm(t, kon+1.10, kon+1.40))
    if t > E_-.62:                                                                          # el kuleden uzanır, ağırlığı bırakır, çekilir
        if t < kon: u = sm(t, E_-.18, kon); Xk, Yk = kefe_yeri(1, egim(kon)); el = (lerp(1690, Xk+140, u), lerp(700, Yk+30, u)-150*math.sin(math.pi*u))
        else: v = sm(t, kon+.30, kon+1.15); Xk, Yk = kefe_yeri(1, egim(kon)); el = (lerp(Xk+140, 1690, v), lerp(Yk+30, 690, v)-120*math.sin(math.pi*v)) if pa > .02 else None
    hk = ln(t, T_nf()+.35, T_nf()+1.35); ks = sm(t, T_kon()-.15, T_kon()+.55)*(1-sm(t, T_nf()-.25, T_nf()+.75)); surlu_sehir(b, t, nefes=nf, halk=hk); by = 1+.30*sm(t, g-.45, g+.3); kz = _ic_taht('suleyman', .62*by, 1.); ys = _ic_taht('mehmed', .62, 1., -1)
    def sag(q): ys(q); (q.save(), q.tasi(140, 30), agirlik_altin(q), q.restore()) if t >= kon else None
    terazi(b, t, e, kz, sag, ac); kusatma(b, t, ks)
    if el: sur_eli(b, el[0], el[1], t, 1, (None if t < kon else False) if ic >= 1 or t >= kon else False, pa, ic)
def KEFE(t=None): x, y = kefe_yeri(1, egim(t if t is not None else z_('H01')-1.15)); return x, y, KFR
def son_kefe(b, t): sahne3(b, t)
# ---- akış
def sahne(t, S):
    b = Bez(S); T, T2, T3, K = T0(), T_2(), T_3(), T_kon()
    if t < T+.55:                                                                          # kronik sayfası denizli haritaya döner; satırların ipi üstte kalır
        u = sm(t, T, T+.55); s_f.sayfa4(b, t); g = Bez(S); harita(g, t); X, Y = izgara(S); m = cv2.GaussianBlur((X+90*np.sin(Y*.006+1) < lerp(-160, W+160, u)).astype(np.float32), (0, 0), 1.4*S)[..., None]; A = [np.where(m > .5, q, p) if i == 1 else (p*(1-m)+q*m+.5).astype(np.uint8) for i, (p, q) in enumerate(zip(b.dizi(), g.dizi()))]; return A, harman(s_f.KETEN, HARITA, u), None
    if t < T2: harita(b, t); k = t-T_at(); return b, HARITA, (topla(halka(S, 1000, 540, 40+1900*k, 12*math.exp(-k*3.6))) if 0 < k < .8 else None)
    if t < T2+.96: u = sm(t, T2, T2+.9); _HK[:] = harita(b, T2, False, False); f = Bez(S, saydam=True); ucler(f, t); return ustune(b.dizi(), f), harman(HARITA, UCL, u), None
    if t < T3: ucler(b, t); return b, UCL, None
    if t < K:                                                                              # tepe topu uzar, kamera onunla yükselir; direk terazinin direğidir
        g = ln(t, T3, T3+.75); p = sm(t, T3+.30, K); cx, cy, z = goz_yolu(t); xs = (TX3[2]-cx)*z+960; ys = (TYE-506*TS-cy)*z+540; D_ = 1500; b.save(); b.tasi((960-xs)*p, D_*p); ucler(b, t, uz=0); b.restore(); f = Bez(S, saydam=True); f.save(); f.tasi(0, -D_*(1-p)); f.kirp(dik(-60, -200, W+60, H+100)); surlu_sehir(f, t); f.restore()
        x1 = lerp(xs, 960, p); yb = ys+D_*p+8; yt = TRZ[1]-4-D_*(1-p) if g >= 1 else ys-(ys+400)*g*g+D_*p; w = 20; f.parca(egri([(x1-15, yt, 's'), (x1+15, yt, 's'), (x1+w, min(yb, 1300), 's'), (x1-w, min(yb, 1300), 's')]), ALTIN, 'sirma', 110, 14, 16, aci=1.57, ol=.8); f.parca(daire(x1, yt-6, 22), SAFRAN, 'atlas', 130, 16, 16); return ustune(b.dizi(), f), harman(UCL, SEHIR, sm(p, .2, .9)), None
    sahne3(b, t); kon = T_el()+.62; k = t-kon; return b, SEHIR, (topla(halka(S, *kefe_yeri(1, egim(t)), 30+900*k, 8*math.exp(-k*4))) if 0 < k < .7 else None)
kare = kareci(sahne)
def olay():
    A = T_at(); return [(T0()+.2, 'ip akar', .5, 1.2), (T_kur(), 'ip gerilir', .7, A-T_kur()), (A, 'ip kopar', 1., .5), (A+.1, 'kumaş parçaları döner', .6, 1.), (T_s(), 'yama basılır', .8, .3), (T_i(), 'yama basılır', .8, .3), (T_m(), 'yama basılır', .8, .3), (T_2(), 'kumaş kalkar', .6, .9), *[(kel('G02', 'babasının')-.10+.24*i, 'taht iner', .9, .4) for i in range(3)], (T_mu(), 'kamera kayar', .3, .8), (T_mu()+1.2, 'ayak tıkırtısı', .3, 1.8), (T_3(), 'metal uzar', .6, 1.2), (T_nf(), 'şehir nefes alır', .9, 1.6), (T_hs()-.25, 'terazi açılır', .6, .6), (T_gu(), 'kefe iner', .8, .7), (T_el()+.62, 'ağırlık kefeye', 1., .5), (T_el()+.7, 'kefe iner', .7, .8)]
__all__ = [n for n in globals() if not n.startswith('__')]
