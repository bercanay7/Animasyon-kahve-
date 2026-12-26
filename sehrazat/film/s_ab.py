"""A: kılıç havada, sabah, ad. B: Şehrazat ve kral."""
from sahne import *
A0 = Z['A01'][0]; ATI = sz('A01', 'fırlatmış'); CIN = sz('A02', 'cin'); KAL = sz('A03', 'Kaldırmış'); S1 = AN['sabah1']; KU = 74.
AD_YOL = yazi_yol('ŞEHRAZAT', 236, 960, 610, 16); AD_P = doldur(AD_YOL, N_ISIK)
def cekirdek_yeri(u): return (kar(-122, 78, u), kar(178, 92, u)+150*u*(1-u))
def ilk_masal(t, dur=None):
    """hurma, tüccar, cin; hem A'da hem E'de aynı resim"""
    p = Perde(); kork = ss((t-CIN-.2)/.7); yol(p, -390, 390, 92); agac(p, -300, 92, 1.32, t); at = ss((t-ATI+.25)/.35); yemek = .5+.5*math.sin((t-A0)*5.2); K = [(20, 62), (kar(36, 40, at), kar(46, 66, at)), (kar(kar(16, 22, yemek), 52, at), kar(kar(70, 60, yemek), 88, at))]
    yal = ss((t-Z['A03'][0])/.5)*(1-ss((t-KAL)/.5)); tuccar(p, -205, 92, 1.32, kork, .9*yal*abs(math.sin(t*9)), t, 1, t < ATI, K if kork < .02 else None)
    u = (t-ATI)/1.0
    if 0 < u < 1:
        for i in range(7): x, y = cekirdek_yeri(max(0, u-.035*i)); p.dol(elips(x, y, 3.6-.4*i, 4.4-.5*i), AK, 1-.14*i)
        x, y = cekirdek_yeri(u); p.dol(elips(x, y, 15), AMB, .5, 6)
    b = (t-CIN+.35)/1.9
    if u >= 1 and b < 1: p.dol(elips(78, 94, 40*min(1, (u-1)*3), 9), SARI, .8*(1-max(0, b)), 5)
    if b > 0: cin(p, KU, t, b, max(.12*ss((t-sz('A02', 'elinde'))/.5), ss((t-KAL)/1.1)), 1., (-1. if t < SIM-.2 or Y3 < t < KAL else 0., -.9), agiz=.25+.75*konus(t) if t > sz('A02', 'Attığın') and t < Z['A02'][1] else .5)
    return p
SEN = sz('A02', 'Attığın'); SIM = sz('A02', 'Şimdi'); Y3 = Z['A03'][0]
def _kam_a(t):
    """cin yükselirken baş kalkar; söz kime gidiyorsa göz ona; sabah olunca kadına iner"""
    return kam(t, [(0., dict(pitch=9.5, dz=-110, f=1.0, yaw=-9)), (A0+.6, dict(f=1.08, yaw=-12)), (ATI-.5, dict(pitch=9., f=1.62, dz=-60, yaw=-15.5)), (ATI+.1, dict(f=1.60, yaw=-14)), (ATI+1.1, dict(pitch=7.5, f=1.42, yaw=4, dz=-70)), (CIN+.1, dict(f=1.46)), (CIN+1.9, dict(pitch=17.5, dz=-120, f=.90, yaw=3)), (SEN-.3, dict(pitch=17.8, yaw=2)), (SEN+.9, dict(pitch=11.5, dz=-20, f=1.0, yaw=-7)), (SIM-.4, dict(yaw=-6, dz=-10)), (SIM+.7, dict(pitch=21, dz=-70, f=1.12, yaw=5)), (Y3-.1, dict(pitch=21.6, f=1.17)), (Y3+.9, dict(pitch=8.5, dz=10, f=1.22, yaw=-14)), (KAL-.25, dict(f=1.27)), (KAL+1.0, dict(pitch=22, dz=-120, f=.96, yaw=3)), (S1+.4, dict(pitch=22.6, dz=-105)), (S1+1.9, dict(pitch=-1., dz=0, f=1.02, yaw=-1)), (Z['A05'][0]+.6, dict(pitch=-3)), (Z['A05'][0]+1.8, dict(pitch=-9.5, f=1.04)), (AN['ad'], dict(pitch=-9, f=1.14))])
def A(t):
    k = _kam_a(t); T = Tuval(); g = sabah(t, S1, 1.4); ben = res = None
    if g < 1:
        p = ilk_masal(min(t, S1+1.5)); u = (t+1.0)/(A0+1.4); res = dusur(k, p)*ss((u-.62)/.5); res = un(res, g); ben = topla(k, 'A', p, u, t) if t < CIN-.4 else None
    if t > S1+.5: a = ss((t-S1-1.7)/1.5); xy = kadin(T, k, t, gul=0., bak=(.3*(1-a), .35*(1-a))); a < .98 and el(T, xy[0]+(330-30*a)*xy[2], xy[1]+(20+620*a)*xy[2], 1.25*xy[2], rot=.42+.4*a, poz='yassi', yen=SEH_R['kaf'], isik=1.1)
    eller(T, t, y=30, isik=kar(.85, 1.15, ss((t-CIN)/1.5)))
    im = kare_(k, T, t, res, ben, .5, g*.95, ton=min(1., .35+t*1.2)); u = (t-AN['ad']+.25)/.45
    if u > 0: im = goz_kapagi(im, ss(u))
    return im
def AD(t):
    """göz kapalı: karanlıkta benekler filmin adını yazar"""
    a, b = AN['ad']+.2, AN['Ason']; u = np.clip((t-a)/1.0-_h[:, 0]*.5, 0, 1); u = u*u*(3-2*u); v = np.clip((t-b+.75)/.7-_h[:, 1]*.35, 0, 1); th = _h[:, 2]*6.283; R0 = np.stack([960+np.cos(th)*(500+900*_h[:, 3]), 540+np.sin(th)*(300+560*_h[:, 3])], -1); P = R0+(AD_P-R0)*u[:, None]+np.stack([np.cos(th+2)*v*260, -v*v*330+np.sin(th)*60*v], -1); g = np.minimum(1, u*3+.15)*(1-v)*(.82+.18*np.sin(t*5+_h[:, 1]*30))
    s, c = _yuzey(); d = ss((t-a-.75)/.6)*(1-ss((t-b+.75)/.4)); c.drawPath(AD_YOL, skia.Paint(AntiAlias=True, Color=skia.Color(214, 128, 52, int(150*d)))); q = _dizi(s); I = ekran_benek(P, 3.3, g)
    im = np.zeros((PH, PW, 3), f32)+np.array([.0009, .0006, .0012], f32)+q*.55+yay_buyuk(q, 18)*.4+yay(I, 1.)*1.9+yay_buyuk(I, 12)*1.1; return bitir(im, t)
def _lamba(p, x, y, s, al):
    with p.yer(x, y, s), p.kat(al):
        g = egri([(-46, 6), (-30, -12), (18, -14), (44, 0), (92, 22), (84, 30), (46, 18), (18, 26), (-26, 26), (-48, 18)], True); p.dol(g, ((-40, 0), (80, 20), TUR, SARI)); p.cz([(-44, 12), (-76, 28), (-80, 4), (-52, 0)], 7, SARI, .6, .6); p.dol(egri([(-22, 27), (-8, 40), (0, 50), (8, 40), (20, 26)], True), MERC); p.dol(elips(0, 54, 4.5), SARI); p.dol(egri([(-20, -13), (-28, -28), (28, -28), (16, -14)], True, .3), TUR); [p.cz(q, 2.2) for q in ([(-40, 8), (0, 2), (44, 10)], [(-24, 20), (0, 17), (30, 18)])]
        for i in range(5): t_ = i*.6; p.dol(uzuv([(90+i*5, 30+i*17), (98+i*7+8*math.sin(t_), 42+i*18), (94+i*8, 58+i*19)], [3, 9+3*i, 3]), TURK, .75-.1*i)
def _kup(p, x, y, s, al, r=(TUR, SARI), ac_=0.):
    with p.yer(x, y, s), p.kat(al):
        g = egri([(-20, 0), (-44, 34), (-46, 70), (-26, 100), (-17, 112), (17, 112), (26, 100), (46, 70), (44, 34), (20, 0)], True); p.dol(g, ((-40, 40), (44, 60), *r)); p.cz([(-40, 70), (0, 62), (42, 70)], 3); p.cz([(-38, 36), (0, 28), (40, 36)], 3); [p.dol(egri([(a, 58), (a+8, 48), (a, 38), (a-8, 48)], True, .3), KOY, .85) for a in (-26, 0, 26)]
        p.dol(egri([(-23, 112), (-20, 122), (20, 122), (23, 112)], True, .3), SARI)
        if ac_ < 1: p.dol(egri([(-16, 122), (-12, 134), (12, 134), (16, 122)], True, .4), MERC, 1-ac_)
def _hali(p, x, y, s, al, t):
    with p.yer(x, y, s), p.kat(al):
        d = lambda a: 9*math.sin(a*.05+t*3.2); U = [(a, 26+d(a)) for a in range(-110, 111, 22)]; A_ = [(a*1.08-16, -22+d(a+30)) for a in range(110, -111, -22)]; g = egri(U+A_, True, .3); p.dol(g, ((-110, 0), (110, 0), NARC, MERC)); p.cz([(a*.94-4, 16+d(a)) for a in range(-110, 111, 22)], 4, SARI, .9, .9); p.cz([(a*1.0-13, -12+d(a+30)) for a in range(-110, 111, 22)], 4, SARI, .9, .9); [p.dol(egri([(a-8, 12+d(a)), (a+6, 2+d(a)), (a-10, -9+d(a)), (a-24, 1+d(a))], True, .3), (TURK, SARI)[i % 2]) for i, a in enumerate(range(-84, 105, 30))]
        for a in range(-108, 111, 18): p.cz([(a*1.08-16, -23+d(a+30)), (a*1.08-18, -34+d(a+26))], 3, SARI)
BA, BL, BK, BM = B['B'], sz('B01', "Alaaddin'i"), sz('B01', 'Ali'), sz('B01', 'Binbir')
O2 = sz('B02', 'öldürecek')
def B_(t):
    e = Z['B03'][0]; k = kam(t, [(BA, dict(pitch=-6, f=1.10, dz=2)), (BL-.4, dict(f=1.16)), (BL+.7, dict(pitch=1.5, f=.98, dz=-14)), (Z['B01'][1], dict(pitch=2., f=1.0)), (Z['B02'][0]+.4, dict(pitch=-6, f=1.12, dz=6)), (O2-.2, dict(pitch=-6.5, f=1.18)), (O2+.9, dict(pitch=-13, f=1.10)), (e+.3, dict(pitch=-12)), (e+1.6, dict(pitch=-3.5, f=1.26, dz=16)), (Z['B03'][1], dict(f=1.42, dz=22))])
    p = Perde(); f = lambda a, b: ss((t-a)/.45)*(1-ss((t-b)/.45)); a1, a2, a3 = f(BL, BK), f(BK, BM), f(BM, Z['B02'][0]-.1)
    if a1 > 0: _lamba(p, -6, 236+4*math.sin(t*1.4), 1.25*kar(.8, 1, a1), a1)
    if a2 > 0: [_kup(p, x, 150+y, s*kar(.85, 1, a2), a2, r) for x, y, s, r in ((-130, 40, .8, (LACI, TURK)), (4, 20, 1.15, (TUR, SARI)), (140, 40, .8, (NARC, MERC)))]
    if a3 > 0: _hali(p, kar(-250, 190, ss((t-BM)/(Z['B01'][1]-BM+.6)*.9)), 235+12*math.sin(t*1.6), 1.25, a3, t)
    T = Tuval(); gec = max(a1, a2, a3); x, y, s = kadin(T, k, t, bak=(0, 0), agiz=0., gul=.35*ss((t-BL)/.6)*(1-ss((t-Z['B02'][0])/.5)), kas=.4*gec)
    if gec > .02: el(T, x+330*s, y+kar(470, -10, ss((t-BL+.2)/.7)*(1-ss((t-Z['B02'][0]+.5)/.7)))*s, 1.2*s, rot=.40+.05*math.sin(t*2), poz='yassi', yen=SEH_R['kaf'], isik=1.25)
    bs = ss((t-sz('B02', 'öldürecek')-.5)/.4)*(1-ss((t-sz('B02', 'öldürecek')-2.4)/.5)); eller(T, t, y=26-60*ss((t-sz('B02', 'öldürecek'))/.9)*(1-ss((t-e-.4)/1.)), bas=bs, it=26*bs, isik=1.1)
    return kare_(k, T, t, dusur(k, p) if gec > 0 else None, bosta(k, t, 1-.75*gec), .95)
