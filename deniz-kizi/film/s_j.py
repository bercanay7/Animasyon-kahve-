"""J: kesik saçlar, bıçağın iki yüzü, çadır, titreyen el, fırlatılan bıçak, köpük; K01'de kırpıntılar kıpırdar."""
from kara import *; from kara import _d, _pen; from saat import Z, kel; from s_f import konus, cadi, yilan; from s_c import ABLA; from s_i import *; from s_i import _ust; import s_i
from kisi import erkek_sac, ustluk, Omurga
def T_j2(): return a_('J02')-1.0
def T_j3(): return a_('J03')-1.0
def T_j4(): return a_('J04')-1.75
def T_j5(): return a_('J05')-.75
def T_j6(): return a_('J06')-1.6
def t_at(): return kel('J06', 'fırlattı')-.25
def t_bir(): return kel('J07', 'dalgalara')-.55
def t_gun(): return kel('J07', 'Güneş')-.3
CEL, CEL2 = rgb('dfe8ee'), rgb('8fa0b2')
def bicak(c, x, y, a, s=1., g=0., h=10., yansi=None):
    """Sapı (x,y)'de, ucu a yönünde; L=300. g: üstündeki şafak ışığı. yansi(c): ağız düzleminde çizer (0..300, -34..34)."""
    c.save(); c.translate(x, y); c.rotate(D2(a)); c.scale(s, s); p = egri([(0, -27, 's'), (150, -33), (240, -22), (308, 8, 's'), (220, 25), (110, 28), (0, 27, 's')], True, 1.); kagit(c, p, CEL, h, isik=(0, -34, 0, 30, CEL2)); c.save(); c.clipPath(p, True); c.drawPath(yol([(-4, -40), (320, -40), (320, -4), (-4, -9)], True), duz((255, 255, 255), .34))
    if yansi: yansi(c)
    if g > 0: c.drawRect(skia.Rect.MakeLTRB(-5, -40, 320, 40), skia.Paint(Shader=skia.GradientShader.MakeLinear([(120, 0), (320, 0)], [renk(MERCAN, 0), renk(MERCAN, .75*g)])))
    c.restore(); c.drawPath(yol([(4, 9), (150, 11), (262, 8)]), kalem((255, 255, 255), 2.2, .75)); kagit(c, egri([(-16, -44, 's'), (4, -44, 's'), (8, 0), (4, 44, 's'), (-16, 44, 's'), (-20, 0)], True), rgb('b08a3c'), 6); kagit(c, egri([(-14, -19, 's'), (-70, -22), (-128, -17), (-150, 0), (-128, 17), (-70, 22), (-14, 19, 's')], True), rgb('3a2c55'), 7); [c.drawPath(yol([(-34-26*i, -19), (-42-26*i, 19)]), kalem(rgb('8fbf6a'), 3)) for i in range(4)]; c.restore()
def kisa(c, x, y, s, t, i, ka=(52, 90), kb=(66, 88), **k):
    """Saçı kesik abla, yandan."""
    denizkizi(c, x, y, s, 1, t+i, a0=1.5, kiv=(0, .1, .2), ka=ka, kb=kb, sac_=dict(L=74, n=9, a0=2.2, kes=.72, genis=38), sacr=ABLA[i][0], ust=ABLA[i][1], h=7, sus=0, **k)
SX2 = [(1190, 742), (1300, 704), (1405, 752), (1505, 712), (1715, 750)]
def kolum(c, a, b, d, w0, w1, col, h=12): q = np.linspace(0, 1, 26)[:, None]; P = (1-q)**2*np.array([a], float)+2*q*(1-q)*np.array([b], float)+q*q*np.array([d], float); kagit(c, serit(P, w0+(w1-w0)*q[:, 0]), col, h)
def ablalar(c, t, cik=1., uz=0., agiz=0.):
    for i in (1, 3, 0, 2, 4):
        x, y = SX2[i]; s = (.98 if i in (1, 3) else 1.1); y = y+330*(1-sm(cik, .08*i, .55+.08*i))+7*math.sin(t*1.3+i*1.4); c.save(); c.translate(x, y); c.scale(-1, 1); e = uz if i == 0 else .4*uz; kisa(c, 0, 0, s, t, i, ka=(52, 90-60*e), kb=(66+40*e, 88-96*e), basa=-.10-.05*uz, gul=-.35, kas=.9, agiz=agiz*(.8 if i in (0, 2) else .5)*(1 if (int(t*2.2)+i) % 3 else .3), goz=1.02 if (t+i*.7) % 3.5 < 3.38 else 0); c.restore()
def magara(c, t):
    """Su altında: cadının yeri; ipte beş tutam saç, yanında mercan şerit."""
    zemin(c, rgb('0d2a2b'), ('r', 1150, 520, 1000, rgb('2a5c4b'))); [yosun(c, 90+300*i, 1120, 560+90*math.sin(i*2.1), t*.7, rgb('143c3c'), i+3, en=58, tur=i % 2, h=9) for i in range(7)]; cadi(c, 1530, 470+5*math.sin(t*1.1), 1.25, t, (-170, 40), (150, 190), agiz=.15, gul=.7, bak=-1, kas=.3)
    P = [(150, 210), (420, 262), (760, 284), (1040, 262), (1310, 210)]; c.drawPath(egri(P, False), kalem(rgb('8b8a3c'), 7))
    for i in range(5): x = 270+170*i; y = 238+34*math.sin(math.pi*(x-150)/1160.); sac(c, x, y+4, math.pi/2, 380+30*math.sin(i*2), 9, t+i, 34, 24, .25, .12, 1.0, ABLA[i][0], 7, .26); kagit(c, _d(x-44, y-16, x+44, y+16, 8), rgb('55447a'), 6)
    q = np.linspace(0, 1, 60); x0, y0 = 1130, 262; kurdele(c, np.stack([x0+46*np.sin(q*13+t*.7)*(.4+.6*q), y0+300*q], 1), 30, t*.5, 7, 9); kagit(c, _d(x0-36, y0-16, x0+36, y0+14, 8), rgb('55447a'), 6); parla(c, x0, y0+170, 190, MERCAN, .35+.06*math.sin(t*2))
def t_dal2(): return kel('J02', 'Cadıya')-.45
def t_yuk2(): return kel('J02', 'karşılığında')+.15
GIZ = [0]                                                                                # 1: bıçağı kare_j3 çiziyor
def kam_j2(t): T2 = T_j2(); b = b_('J02'); return ara(t, [(T2-.2, (1120, 520, 1.32)), (T2+1.2, (1310, 610, 1.50)), (t_yuk2(), (1310, 610, 1.50)), (b+.6, (1230, 610, 1.56))])
def kare_j12(c, t):
    """Güverte, ablaların çıkışı, suyun altı, bıçakla yeniden yüzey."""
    T2 = T_j2(); b = b_('J02'); u = sm(t, t_dal2(), t_dal2()+.95)*(1-sm(t, t_yuk2(), t_yuk2()+1.0)); g = saf(t); k = sm(t, T2-.2, T2+1.1); uz = sm(t, t_yuk2()+.5, t_yuk2()+1.5); bas_ = t < T2-.2
    if u < 1:
        c.save(); c.translate(0, -760*u)
        if bas_: s_i.kare_guv(c, t)
        else:
            z = kam_j2(t); m_ = sm(t, T2-.2, T2+1.0); c.save(); kam(c, *z); gok_j(c, t, g); ufuk(c, t, g); deniz_j(c, t, g, k=2); ablalar(c, t, k, uz); deniz_j2(c, t, g); (bicak(c, SX2[0][0]-1.1*112, SX2[0][1]-22+7*math.sin(t*1.3)+400*(1-uz)**2, -math.pi/2-.42, .60, .4*g, 9) if uz > 0 and not GIZ[0] else None); guverte(c, t, g, 0, 1 if m_ < 1 else 0, (1120-110*m_, 1760+100*m_), 770+30*m_); (s_i.fener_dizi(c, t, lambda i: 0) if t < T2+1.2 else None); [kesik(c, *y2(i), 62, .25*math.sin(i*2.3), 1. if y2(i)[1] > 838 else 1-sm(t, T2-.2, T2+.7), .15) for i in range(N2)]; ge = sm(t, T2+.2, T2+1.6); kiz(c, 1010-90*ge, 868+20*m_, 1.18, 1, t, kb=(66+34*uz, 120-64*uz), ka=(34, 160), basa=.12*k, gul=-.3-.05*k, kas=.8, bak=.35, goz=1.08 if (t % 3.9) < 3.77 else 0, h=8, agiz=.45*sm(t, T2+.4, T2+.7)*(1-sm(t, T2+1.6, T2+2.))); c.restore()
        c.restore()
    if u > 0: e = 1090-1230*u; c.save(); p = _ust(e, t); golge(c, p, 26); c.clipPath(p, True); c.translate(0, 300*(1-u)); magara(c, t); (kabarciklar(c, t, 14, 5, 0, W, 130)); c.restore(); c.drawPath(_ust(e, t, 0), kalem(KOPUK, 12))
def deniz_j2(c, t, g): dalga_kati(c, s_i.UF+130+70*sm(t, T_j2()-.2, T_j2()+1.0), 13, 500, t*1.0+2, kar(rgb('182a56'), rgb('2f6a80'), min(1, g*1.1)), 20, 8)   # J01'in üçüncü dalgasıyla aynı
# ---- bıçağın iki yüzü
def kare_j3(c, t):
    """Ablanın elinden kızın eline: ağızda iki yansıma."""
    T3 = T_j3(); a, b = Z['J03']; g = saf(t); tk = kel('J03', 'Kuyruğun')-.2; ty = kel('J03', 'Ya o,')-.15; tc = kel('J03', 'Çabuk')-.2; gok_j(c, t, g); ufuk(c, t, g*1.6, 960); deniz_j(c, t, g, k=3); q = sm(t, T3, T3+1.3); dv = 1-sm(t, ty-.2, ty+.5)
    def yn(c):
        o1 = sm(t, tk, tk+.7)*(1-.55*(1-dv)); o2 = sm(t, ty-.1, ty+.6)
        if o1 > 0: c.save(); c.saveLayerAlpha(None, int(235*o1)); c.drawRect(skia.Rect.MakeLTRB(-5, -40, 150, 40), duz(rgb('2f8790'), .55)); denizkizi(c, 104, -4+1.5*math.sin(t*1.4), .20, 1, t, a0=2.85, vur=.2, hiz=5, basa=-.2, ka=(60, -40), kb=(80, -30), sac_=dict(L=200, n=9, a0=2.9), h=2, gul=.6, sus=0); c.restore(); c.restore()
        if o2 > 0:
            c.save(); c.saveLayerAlpha(None, int(245*o2)); c.drawRect(skia.Rect.MakeLTRB(146, -40, 330, 40), duz(rgb('24427a'), .6)); r = np.random.default_rng(5)
            for i in range(26): v = (t*.35+r.random()) % 1; c.drawCircle(160+r.uniform(0, 125), 26-58*v, r.uniform(2, 6), duz(KOPUK, .95*(1-v*.6)))
            c.restore(); c.restore()
    sar = 1.2*math.sin(t*1.5); s = 4.1+.25*sm(t, a, b+1); X = 520; Y = 560+sar*4; e = sm(t, T3, T3+.95); el_ = sm(t, T3+.30, T3+1.10); bp = (X, Y, -.10+.02*math.sin(t*1.1), s)
    if e < 1:                                                                              # ablanın uzattığı bıçak döner ve büyür; güverte arkada erir
        cx, cy, z = kam_j2(t); x2, y2_ = 960+(SX2[0][0]-1.1*112-cx)*z, 540+(SX2[0][1]-22+7*math.sin(t*1.3)-cy)*z; bp = (x2+(X-x2)*e, y2_+(Y-y2_)*e, (-math.pi/2-.42)*(1-e)+bp[2]*e, math.exp(math.log(.6*z)*(1-e)+math.log(s)*e)); al_ = 1-sm(e, .25, .80)
        if al_ > 0: c.save(); c.saveLayerAlpha(None, int(255*al_)); c.translate(bp[0], bp[1]); c.scale(1+1.8*e, 1+1.8*e); c.translate(-x2, -y2_); GIZ[0] = 1; kare_j12(c, t); GIZ[0] = 0; c.restore(); c.restore()
    ge = sm(t, tc, tc+.8); i = 0; c.save(); c.translate(0, 0)
    c.save(); c.translate(-760*(1-el_), 420*(1-el_)); kolum(c, (X-560, 1330), (X-430, 900), (X-262, Y+56), 176, 128, kar(AK, rgb('8fa0c8'), .28), 14); c.restore(); bicak(c, *bp, 0, 9+9*e, yn); X2 = X-250; c.save(); c.translate(-760*(1-el_), 420*(1-el_))
    kagit(c, egri([(X2-96, Y-34), (X2-20, Y-104), (X2+86, Y-96), (X2+120, Y-30), (X2+110, Y+60), (X2+20, Y+118), (X2-90, Y+90)], True), kar(AK, rgb('8fa0c8'), .20), 12); [kagit(c, egri([(X2-10+58*j, Y-108, 's'), (X2+34+58*j, Y-108), (X2+48+58*j, Y-10), (X2+40+58*j, Y+84), (X2+8+58*j, Y+92), (X2-8+58*j, Y-10)], True), kar(AK, rgb('8fa0c8'), .18+.03*j), 8) for j in range(3)]
    c.restore()
    if ge > 0: Y3 = Y+70; X3 = 1980-560*ge; kolum(c, (2120, 1220), (1960, 860), (X3+126, Y3+54), 180, 112, MERCAN, 12); kagit(c, egri([(X3+140, Y3+10), (X3+40, Y3-40), (X3-80, Y3-34, ), (X3-150, Y3-6), (X3-80, Y3+16), (X3-160, Y3+40), (X3-60, Y3+70), (X3+60, Y3+110), (X3+150, Y3+96)], True), AK, 14)
    c.restore(); T4 = T_j4()
    if t > T4-.62: perde(c, t, 1-sm(t, T4-.62, T4-.02))                                    # çadırın perdesi iki yandan kapanır
# ---- çadır
def perde(c, t, ac):
    for z_ in (-1, 1):
        x0 = 960+z_*(800*ac+260*sm(ac, .8, 1.)*(t < T_j4())); X1 = x0+z_*max(1060-800*ac, 260); n = 5
        for i in range(n, 0, -1): xa = x0+(X1-x0)*(i-1)/n; xb = x0+(X1-x0)*i/n+z_*4; kagit(c, egri([(xa+z_*8*math.sin(t*1.4+i), -60, 's'), (xb, -60, 's'), (xb, H+60, 's'), (xa+z_*90*ac*(1 if i == 1 else .2), H+60, 's'), (xa+z_*(-46*ac if i == 1 else 0), 560)], True, 1.), rgb('4d2a57') if i % 2 else rgb('8f6a36'), 16 if i == 1 else 6)
def yatan_bas(c, x, y, s, a, yon, h=6, tur=None, **k):
    c.save(); c.translate(x, y); c.scale(yon*s, s); c.rotate(D2(a)); boyun(c, -6, 14, -14, 60, 5, w=24, omz=34); kagit(c, egri([(-54, 66, 's'), (-40, 44), (-12, 52), (16, 44), (36, 66, 's'), (60, 170, 's'), (-90, 170, 's')], True), rgb('c9dfe8') if tur == 'kiz' else rgb('8fb0c8'), 4)   # gecelik
    if tur == 'kiz': sac(c, -24, -8, 2.0, 190, 11, 0, 34, 26, col=KIZ2['sacr'], h=4)
    bas_yan(c, 0, 0, 0, 1., 1, h=h, onsac=tur == 'kiz', goz=0, sacr=KIZ2['sacr'] if tur == 'kiz' else (ALTIN, BAL), **k); (erkek_sac(c, ((38, 34, 44), (22, 20, 28)), 'kisa') if tur != 'kiz' else None); c.restore()
def kare_j4(c, t):
    T4 = T_j4(); a, b = Z['J04']; g = saf(t); T5_ = T_j5(); ac = sm(t, T4+.7, T4+2.0)*(1-sm(t, T5_-.62, T5_-.04)); tu = kel('J04', 'Uykusunda')-.2; tn = kel('J04', 'Gelininin')-.2; z = ara(t, [(T4, (960, 540, 1.)), (a+1, (960, 540, 1.)), (tu+.4, (1010, 610, 1.22)), (b+2, (1015, 612, 1.28))]); zemin(c, rgb('5a3560'), ('r', 1010, 420, 1000, rgb('a4685f'))); c.save(); kam(c, *z)
    [kagit(c, yol([(960+(i-5)*36, -120), (960+(i-4)*36, -120), (960+(i-4.0)*330, 840), (960+(i-5)*330, 840)], True), rgb('8a5276') if i % 2 else rgb('b9804a'), 3) for i in range(11)]; f = 1+.05*math.sin(t*7); parla(c, 1010, 300, 520, rgb('ffd08a'), .42*f); c.drawPath(yol([(1010, -60), (1010, 196)]), kalem(rgb('4a3a4e'), 4)); fener(c, 1010, 236, 40, ALTIN, .9)
    kagit(c, yol([(-60, 838), (W+60, 838), (W+60, H+200), (-60, H+200)], True), rgb('6b4038'), 10); nf = 3*math.sin(t*1.5)
    for (x, w, col, k) in ((740, 470, MAVI, 0), (1290, 470, rgb('e9dfcf'), 1)):                # iki ayrı yatak
        kagit(c, _d(x-w/2-30, 800, x+w/2+30, 905, 30), rgb('4b2f3f'), 12); kagit(c, egri([(x-w/2+6, 700), (x-w/2+110, 676), (x-w/2+190, 706), (x-w/2+186, 800), (x-w/2, 806)], True) if k == 0 else egri([(x+w/2-6, 700), (x+w/2-110, 676), (x+w/2-190, 706), (x+w/2-186, 800), (x+w/2, 806)], True), rgb('b3a3cf'), 9)
    yatan_bas(c, 606, 682+nf*.4, 1.30, -1.18, 1, gul=.35, yanak=.3, kirpik=0, agiz=.35*sm(t, tu+.5, tu+.8)*(1-sm(t, tn+1.0, tn+1.4))); yatan_bas(c, 1424, 682-nf*.4, 1.26, -1.18, -1, tur='kiz', gul=.4, yanak=.5)
    for z_, x, col in ((1, 740, MAVI), (-1, 1290, rgb('d9b7a8'))): P = [(-82, 756, 's'), (-60, 724), (40, 716), (180, 742), (262, 770, 's'), (268, 880, 's'), (-90, 880, 's')]; kagit(c, egri([(x+z_*q[0], q[1]+nf*(.6 if 0 < i < 4 else 0), *q[2:]) for i, q in enumerate(P)], True, 1.), col, 9); [c.drawPath(yol([(x+z_*(20+70*i), 734+8*i), (x+z_*(34+74*i), 872)]), kalem(kar(col, (20, 16, 40), .3), 2.4, .7)) for i in range(3)]
    if t > tu+.5:                                                                          # söylediği ad: küçük bir şerit
        u = sm(t, tu+.6, tn+.9); u0 = sm(t, tn+.3, tn+1.5); q = np.linspace(u0, max(u, u0+.001), 60); x = 664+(1400-664)*q; y = 636-150*np.sin(np.pi*q)-40*q+14*np.sin(q*15-t*2.2)*np.sin(np.pi*q); (kurdele(c, np.stack([x, y], 1), 24, -t*1.4, 5, 8, col=(rgb('ecb0c0'), rgb('c67f98'))) if u0 < .99 else None); ko = yay(ln(t, tn+1.2, tn+2.)); (([kagit(c, yaprak(1400, 590, math.pi/2+z_*1.25, 62*ko, 22*ko), rgb('ecb0c0'), 6) for z_ in (-1, 1)], kagit(c, skia.Path().addCircle(1400, 590, 10*ko), rgb('c67f98'), 5)) if ko > .02 else None)
    c.restore()
    perde(c, t, ac)                                                                        # ortadan açılır, sonda kapanır
    el = sm(t, T4+.35, T4+.75)
    if el > 0 and t < T5_-.01: x = 960-800*ac-70-1150*sm(t, T5_-.34, T5_-.02); y = 620; kagit(c, serit(np.array([(-90, 980), (-60+(x+90)*.45, 830), (x-46, y+18)]), np.array([120, 104, 76])), MERCAN, 16, el); kagit(c, egri([(x-70, y-20), (x-6, y-44), (x+64, y-38), (x+76, y-20), (x+22, y-8), (x+80, y+4), (x+76, y+22), (x+16, y+24), (x+62, y+44), (x+10, y+58), (x-60, y+50)], True), AK, 14, el)
    if ac > .4: q = sm(ac, .4, 1); bicak(c, 138-60*(1-q), 985+260*(1-q)+4*math.sin(t*3), -1.24, .92, .25, 18); X, Y = 118-60*(1-q), 1046+260*(1-q); kagit(c, egri([(X-80, Y-20), (X-20, Y-62), (X+50, Y-46), (X+66, Y+10), (X+30, Y+70), (X-70, Y+80)], True), AK, 12)
# ---- titreyen bıçak
def kare_j5(c, t):
    T5 = T_j5(); a = a_('J05'); T6 = T_j6(); v = t-T5; q = sm(t, T5+.05, T5+1.0); gu = ln(t, a+.2, T6-.2); tit = (6+9*gu)*sm(t, a-.2, a+.3)*(1-.97*sm(t, T6-1.0, T6-.45)); dx, dy = tit*math.sin(t*41)*.7, tit*math.sin(t*53+1); zemin(c, rgb('2a1c38'), ('r', 1300, 300, 1150, rgb('6a4352'))); z = 1+.10*gu; pk = 1-sm(t, T5+.1, T5+.9)
    if pk > 0: c.save(); c.saveLayerAlpha(None, int(255*pk)); perde(c, t, 0); c.restore(); c.restore()   # kapanan perde kararıp fon olur
    c.save(); kam(c, 960, 520, z); c.translate(-1800*(1-q), 0)
    c.save(); c.translate(430, 420+4*math.sin(t*1.3)); c.scale(3.7, 3.7); sac(c, -24, -8, 2.35, 230, 13, t, 34, 26, col=(ALTIN, BAL), h=6); boyun(c, -6, 14, -14, 52, 7, w=22, omz=36); kagit(c, egri([(-62, 78, 's'), (-14, 62), (34, 76, 's'), (46, 190, 's'), (-80, 190, 's')], True, 1.), MERCAN, 9); bk = sm(t, a+1.9, a+2.5)*(1-sm(t, a+3.4, a+3.9)); bas_yan(c, 0, 0, .30-.22*bk, 1., 1, h=8, goz=(.92+.16*bk) if (t % 2.9) < 2.79 else 0, gul=-.55, kas=.9, bak=.5-.2*bk, damla_=1.); c.restore()
    def yn(c):                                                                              # ağızda büyüyen güneş
        c.drawRect(skia.Rect.MakeLTRB(-5, -40, 320, 40), skia.Paint(Shader=skia.GradientShader.MakeLinear([(0, -36), (0, 20)], [renk(rgb('4a4f86'), .75), renk(rgb('f0a08a'), .85*min(1, .3+gu))]))); R = 7+30*gu; parla(c, 190, 14, 60+70*gu, MERCAN, .8); c.drawCircle(190, 16+4*(1-gu), R, duz(MERCAN)); c.drawCircle(190, 16+4*(1-gu), R*.72, duz(rgb('f3865c'))); c.drawRect(skia.Rect.MakeLTRB(-5, 15, 320, 40), duz(rgb('24305c'), .92)); [c.drawPath(yaprak(190-(26-5*k)*(.5+gu), 18+3.4*k, 0, 2*(26-5*k)*(.5+gu), 1.6), duz(MERCAN, .9)) for k in range(4)]
    X, Y = 940+dx, 800+dy; bicak(c, X, Y, -.07+.012*math.sin(t*47)*(tit/8), 2.75, 0, 22, yn); parla(c, X+520, Y-30, 420, MERCAN, .30*gu); X2 = X-190
    kagit(c, serit(np.array([(300, 1300), (520, 1060), (X2-70, Y+50)]), np.array([170, 140, 100])), MERCAN, 12); kagit(c, egri([(X2-90, Y-26), (X2-20, Y-84), (X2+66, Y-80), (X2+96, Y-24), (X2+88, Y+50), (X2+16, Y+96), (X2-84, Y+76)], True), AK, 14); [kagit(c, egri([(X2-14+45*j, Y-88, 's'), (X2+22+45*j, Y-88), (X2+34+45*j, Y-8), (X2+28+45*j, Y+66), (X2+2+45*j, Y+72), (X2-10+45*j, Y-8)], True), kar(AK, (170, 150, 160), .04+.05*j), 8) for j in range(3)]; c.restore()
def kare_j5y(c, t):
    """Sonunda bıçaktaki güneşe dalarız: yansıma gerçek ufuk olur."""
    T6 = T_j6(); v = ln(t, T6-.80, T6+.10); f = math.exp(math.log(5.4)*v*v); q = v*v; c.save()
    if v > 0: c.translate(1515+(1230-1515)*q, 856+(712-856)*q); c.scale(f, f); c.translate(-1515, -856)
    kare_j5(c, t); c.restore()
# ---- bıçak denize, kız dalgaya
GX_, GY_ = 1230, 700
def gunes_j(c, t):
    q = sm(t, t_gun()-.5, t_gun()+3.6); y = GY_+390-560*q; (gunes(c, GX_, y, 330, t, h=10) if q > 0 else None); return q
def suda(c, t, kirmizi=0.):
    g = saf(t); kk = (1-sm(t, t_gun()+1.0, t_gun()+4.)); K = [kar(a, b, min(1, g*1.05)) for a, b in ((rgb('24427a'), rgb('6db3b8')), (rgb('1b3365'), rgb('4a9aa4')), (rgb('142850'), rgb('2f7f8c')))]; A = .35+.65*kk
    dalga_kati(c, 722, 13*A, 330, t*1.0*(.4+.6), K[0], 18, 9); return K, A
def kopuk_yer(i, t):
    """Suda duran kırpıntının yeri."""
    r = np.random.default_rng(900+i); x = 700+r.normal(0, 1)*250+(r.random()-.5)*240; y = 842+r.random()**1.2*190; return min(1500, max(130, x))+10*math.sin(t*.5+i), y+5*math.sin(t*1.1+i*1.7), r.uniform(9, 24), r.uniform(0, 6.3)
NK = 88; DA0, DA1, DA2 = .06, .62, .22                                                    # dağılma: ayaktan bele, sonra gövdeyle baş birlikte
def parca(c, x, y, w, a, q=1., h=6, col=AK, al=1.): c.save(); c.translate(x, y); c.rotate(D2(a)); c.scale(1, q); kagit(c, yol([(-w, -w*.5), (w*.7, -w*.8), (w, w*.5), (-w*.6, w*.7)], True), col, h, al); c.restore()
def kare_j6(c, t, su_=True, kir=True):
    T6 = T_j6(); g = saf(t); ta = t_at(); tb = t_bir(); tg = t_gun(); gok_j(c, t, g*1.0); q = gunes_j(c, t); (ufuk(c, t, g*(1-q), 1230, 712) if q < 1 else None); gi = sm(t, tb+3.2, tb+9.)
    [bulut(c, x+6*(t-T6), y, s, kar(rgb('4a4f86'), rgb('f7c3a0'), g), 8, i, .9) for i, (x, y, s) in enumerate(((820, 190, 1.), (1650, 260, .8), (-60, 90, .7)))]
    K, A = suda(c, t); ku = 1500*gi; c.save(); c.translate(-ku*.9, 0)                       # geminin kıçı solda
    if ku < 1400:
        p = egri([(-80, 490, 's'), (300, 506), (446, 482, 's'), (432, 610), (388, 740), (320, 880, 's'), (-80, 880, 's')], True); kagit(c, p, kar(rgb('4a2c26'), rgb('7d4a38'), g), 16); c.drawPath(yol([(-80, 550), (300, 562), (436, 542)]), kalem(rgb('b9863c'), 9)); [c.drawPath(yol([(-80, 630+62*i), (410-22*i, 640+62*i)]), kalem(rgb('3a211c'), 4)) for i in range(4)]
        for i in range(2): kagit(c, skia.Path().addCircle(120+150*i, 668, 32), ALTIN, 4); c.drawPath(skia.Path().addCircle(120+150*i, 668, 23), boya(rgb('2a3646')))
        [kagit(c, egri([(x-9, 502, 's'), (x-6, 466), (x-12, 440), (x-6, 410, 's'), (x+6, 410, 's'), (x+12, 440), (x+6, 466), (x+9, 502, 's')], True), kar(rgb('6d4a3c'), rgb('a87350'), g), 4) for x in range(-20, 330, 58)]; kagit(c, _d(-80, 390, 330, 412, 8), kar(rgb('7d5844'), rgb('b98a5e'), g), 6)
    c.restore(); cik = sm(t, tb-.9, tb+.1); dus = max(0., t-tb-.05); X, Y = 380, 480
    if dus <= 0:                                                                           # güvertede, elinde bıçak
        v = t-ta; ge = sm(t, ta-.85, ta-.30); at = sm(t, ta-.30, ta-.02); ko = sm(t, ta+.9, ta+1.6); kb = ((64-132*ge)*(1-at)+118*at, (100+18*ge)*(1-at)+10*at); kb = (kb[0]*(1-ko)+70*ko, kb[1]*(1-ko)+110*ko); ak = sm(t, tb-.6, tb); kb = (kb[0]*(1-ak)+112*ak, kb[1]*(1-ak)+4*ak); s = .86; kiz(c, X, Y+16, s, 1, t, kb=kb, ka=(34-130*ak, 150-140*ak), basa=-.05-.16*ak+.10*ko*(1-ak), gul=-.2+.35*ak, kas=.7-.4*ak, goz=(1 if (t % 3.9) < 3.77 else 0)*(1-ak), sal=.10*math.sin(t*2), h=8, bak=.3)
        if v < -.02: hx, hy = X+s*(4+kb[0]), Y+16-s*383+s*kb[1]; bicak(c, hx+4, hy, -1.0+3.2*ge-3.0*at, .42, .5, 9)
    fv = t-ta+.02                                                                          # uçuş: döne döne
    FT = 1.55
    if 0 <= fv < FT: x = X+104+(1010-X-104)*(fv/FT); y = Y-318-520*(fv/FT)+(1144-Y)*(fv/FT)**2; bicak(c, x, y, -.8+fv*9.64, .46, .5, 14)
    s_ = t-ta-FT+.05
    dalga_kati(c, 800, 15*A, 380, -t*.9, K[1], 22, 9)
    if s_ > 0:                                                                             # düştüğü yerde su kızarır
        o = sm(s_, 0, .8)*(1-sm(t, tb-1.5, tb-.45)); [c.drawOval(skia.Rect.MakeLTRB(1010-(60+150*w_), 800-(9+20*w_)+26, 1010+(60+150*w_), 800+(9+20*w_)+26), kalem(MERCAN, 7*(1-w_)+1, .9*(1-w_)*o)) for w_ in [((s_*.45+k/3.) % 1.) for k in range(3)]]; parla(c, 1010, 826, 260, MERCAN, .55*o)
        for i in range(12): v = s_*1.25; b_a = -math.pi/2+(i/11-.5)*1.7; (kagit(c, damla(1010+math.cos(b_a)*260*v, 812+math.sin(b_a)*300*v+420*v*v, 9+4*math.sin(i*2.1)), KOPUK if i % 3 else GUL, 7, max(0, 1-v)) if v < 1 else None)
    KT = 3.1                                                                               # kâğıt gibi sallanarak düşer, ufalanır
    if dus > 0:
        w = dus/KT; sal = math.sin(dus*2.6); x = X+30+330*(1-(1-min(1, w))**1.6)+70*sal; y = Y-166+(822-Y+166)*min(1, w)**1.35-22*abs(math.cos(dus*2.6)); don_ = .55+.42*math.sin(dus*2.6+.6); fr = lambda d: (d-DA0)/DA1*.55 if d < DA0+DA1 else .55+.45*(d-DA0-DA1)/DA2; ay_ = min(1, max(0, fr(dus))); al_b = 1-sm(ay_, .55, 1.)
        if ay_ < 1 and al_b > 0:
            c.save(); c.translate(x, y); c.rotate(D2(don_*min(1, dus*1.4))); r = skia.Path(); r.addRect(skia.Rect.MakeLTRB(-400, -400, 400, 190-380*min(.55, ay_))); c.clipPath(r, True); c.saveLayerAlpha(None, int(255*al_b)); kiz(c, 0, 180, .86, 1, t, kb=(112, 4), ka=(-96, 10), basa=-.21, gul=.15, kas=.3, goz=0, sal=.5*sal, h=16, sac_=dict(a0=2.6, cek=.3*sal)); c.restore(); c.restore()
        for i in range(NK):
            r = np.random.default_rng(300+i); f = i/NK; t1 = DA0+DA1*f/.55 if f < .55 else DA0+DA1+DA2*(f-.55)/.45; v = dus-t1
            if v <= 0: continue
            w1 = min(1, t1/KT); s1 = math.sin(t1*2.6); xc = X+30+330*(1-(1-w1)**1.6)+70*s1; yc = Y-166+(822-Y+166)*w1**1.35; d1 = .55+.42*math.sin(t1*2.6+.6); ly = 180-350*f+r.uniform(-14, 14); lx = r.uniform(-60, 60)*(1 if ly > 0 else .6); x0 = xc+lx*math.cos(d1)-ly*math.sin(d1); y0 = yc+lx*math.sin(d1)+ly*math.cos(d1); x1, y1, w_, a_1 = kopuk_yer(i, t); D_ = 2.0+2.1*r.random()+.0026*max(0, y1-y0); u = min(1, v/D_); yy = y0+(y1-y0)*u**1.5; xx = x0+(x1-x0)*(u*u*(3-2*u))+34*math.sin(v*4+i)*(1-u); q_ = .3+.7*abs(math.sin(v*5+i)) if u < 1 else .45
            if kir: col = AK if i % 9 else (MERCAN if i % 18 else ALTIN); parca(c, xx, yy, w_*.8, a_1+v*2.2*(1-u)+(0 if u < 1 else 0), q_, 9*(1-u)+2, col) if (u < 1 or su_) else None
    dalga_kati(c, 1000, 20*A, 460, t*.8+1, K[2], 26, 10)
def kare_j(c, t):
    if t < T_j3(): kare_j12(c, t)
    elif t < T_j4(): kare_j3(c, t)
    elif t < T_j5(): kare_j4(c, t)
    elif t < T_j6(): kare_j5y(c, t)
    else:
        kare_j6(c, t); al_ = 1-sm(t, T_j6(), T_j6()+.40)
        if al_ > 0: c.save(); c.saveLayerAlpha(None, int(255*al_)); kare_j5y(c, t); c.restore(); c.restore()
