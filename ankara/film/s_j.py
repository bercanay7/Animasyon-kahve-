"""J: Musa. Titreyen sofra, kurbağa, Boğaz, çamur; sarı kaftan güneş olur. (Üçüncü örtü; en güzel sabah.)"""
from yardim import *
import s_h, s_i, ulke, s_cd
from s_i8 import ipliklestir, ORTU_L
import s_g
from s_h import kf, kd, donen
from ulke import zemin, kur, gunes, catlak, tahtta, canli, J_KAM, TUM_KAM, GX, GY, GR, SABAH_U, GECE_U, TUM_L
T_ = lambda i, w, **k: kel(i, w, **k)
def T0(): return z_('J01')-1.0
# ---- J01-J02: Musa'nın sofrası
BEY = [(250, .62, 1, dict(kaf=rgb('6a4a7a'), yk=dict(sakal=rgb('4a3020'), sakalt='catal', sboy=.7, biyik=1.3, ten=rgb('c99068'), en=1.12, burun=1.0, tohum=91), sar=rgb('6a4a7a'))),
       (530, .64, 1, dict(kaf=rgb('3f6f6a'), yk=dict(sakal=rgb('a89a88'), sakalt='sivri', sboy=.6, ten=rgb('dcb088'), en=.88, burun=1.35, yas=.7, tohum=92), sar=rgb('3f6f6a'))),
       (1690, .62, -1, dict(kaf=rgb('8a4a36'), yk=dict(sakal=rgb('2a1a16'), sakalt='kisa', sboy=.5, biyik=1.1, ten=rgb('b07a50'), en=1.0, burun=.9, tohum=93), sar=rgb('d9a441')))]
EX, EY = 1400, 545
def _j_oda(b):                                                                            # şemseler başların arkasına değil aralarına düşer
    o = lambda: otag_ici(b, rgb('3a4a3c'), rgb('8a5a1c'), 5, 760, rgb('5a4a22')); o(); b.save(); b.kirp(dik(-80, -80, 2000, 748)); b.tasi(192, 0); o(); b.restore()
def kurbaga(b, x, y, s, t, seg=0., uz=0.):
    """Kumaştan kurbağa. seg: bacak seğirmesi; uz: sıçrayış (bacaklar uzar)."""
    K = rgb('6f9a3a'); K2 = rgb('55802c'); b.save(); b.tasi(x, y); b.olc(s)
    for z in (-1, 1): L = 60+90*uz; b.parca(serit(egri_p([(z*34, 6), (z*(74-20*uz), -26+40*uz+10*seg*(z > 0)), (z*(58-10*uz), 22+L*.6), (z*(96-46*uz), 26+L*uz)]), np.linspace(24, 12, 24)), K2, 'kadife', 40, 9, 8); [b.parca(yaprak(z*(94-46*uz), 24+L*uz, (.5+.5*k+1.0*uz)*1. if z > 0 else math.pi-(.5+.5*k+1.0*uz), 26, 5), K2, 'kadife', 44, 4, 4) for k in (-1, 0, 1)]
    b.parca(egri([(-56, 14), (-48, -26), (0, -44), (48, -26), (56, 14), (0, 30)]), K, 'kadife', 50, 34, 24); b.parca(egri([(-34, 18), (0, 6), (34, 18), (0, 28)]), rgb('d8d89a'), 'atlas', 54, 9, 5)
    for z in (-1, 1): b.parca(daire(z*24, -42, 16), K, 'kadife', 62, 12, 11); b.parca(daire(z*24, -44, 10), rgb('f6e8b0'), 'atlas', 70, 7, 6); b.parca(daire(z*24+2, -44, 4.6), SIYAH, 'atlas', 76, 3, 3)
    b.ip(egri([(-30, -8), (0, 4), (30, -8)], False), rgb('3a5a20'), 4, 1., 3.); [b.parca(daire(dx, dy, 5), K2, 'kadife', 58, 4, 3) for dx, dy in ((-20, -22), (6, -30), (28, -18), (-36, -4))]; b.restore()
def egri_p(P, n=24): return ornek(P, n)
def kapakli(b, x, y, w, acik):
    """Kubbe kapaklı sahan; acik: kapağın kalkışı."""
    sahan(b, x, y, w, -1)
    if acik < 1: b.save(); b.tasi(x+40*acik, y-12-190*acik); b.don(.35*acik); b.kat(1-sm(acik, .7, 1.)); g = egri([(-w*.92, 0, 's'), (-w*.86, -44), (-w*.40, -84), (0, -94), (w*.40, -84), (w*.86, -44), (w*.92, 0, 's'), (0, 8)]); b.parca(g, rgb('c98a48'), 'sirma', 96, 40, 26); b.kordon(egri([(-w*.92, 0), (0, 8), (w*.92, 0)], False), ALTIN, 8, h=4); b.parca(daire(0, -104, 13), ALTIN, 'sirma', 110, 9, 9); b.dikis(egri([(-w*.8, -26), (0, -36), (w*.8, -26)], False), rgb('8a5420'), 10, 8, 3); b.restore(); b.restore()
sahan = s_i.sahan
def t_kapak(): return T_('J02', 'diye')-.10
def t_lok(): return T_('J02', 'yedi')-1.15
def t_sic(): return s_('J02')+.35
def acik_(t, a, e): return sm(t, a, a+.55)*(1-sm(t, e, e+.35))
J_ = lambda w, *a: kel('J10', w, *a)
def uza(t): return sm(t, J_('Güvenmedikçe')-.10, s_('J10')+.35)*(1-ln(t, T_('J01', 'yanına')-.05, T_('J01', 'çağrılmasın')+.10)**2)     # sofra uzar; Musa yalnız kalır
def yer_(x, q): return 960+(x-960)*(1+1.7*q)
def ani_j(t): return sm(t, J_('Babasını')-.45, J_('Babasını')+.05)*(1-sm(t, s_('J10')*0+J_('Musa')-.55, J_('Musa')-.05))
def kir_ani(A, t, S):
    """J10: Musa'nın ardında, ipliğe dönmüş iki anı: ovada bırakılan baba, halkada bırakılan ağabey."""
    g = ani_j(t)
    if g <= 0: return A, 0.
    import s_e; so = J_('Sonra'); g2 = sm(t, so-.25, so+.25); M = None
    if g2 < 1: D = s_e.sahne(lerp(226.9, 230.3, ln(t, J_('Babasını')-.45, so+.2)), S)[0]; D = D.dizi() if isinstance(D, Bez) else D; M = ipliklestir(D, 1.)
    if g2 > 0:
        c = Bez(S); s_i.tek(c, z_('I10')+.10+.52*max(0, t-so-.1), (735, 520, 1.34)); D = c.dizi(); C = D[0].astype(np.float32); kiz = np.clip((C[..., 0]-1.55*np.maximum(C[..., 1], C[..., 2])-14)/30., 0, 1); D = ipliklestir(D, 1-cv2.GaussianBlur(kiz, (0, 0), 1.5*S+.3)); M = D if M is None else [np.where(g2 > .5, p, k) if i == 1 else (k*(1-g2)+p*g2+.5).astype(np.uint8) for i, (p, k) in enumerate(zip(D, M))]
    u = sm(t, J_('Babasını')-.45, J_('Babasını')+1.1)*(1-sm(t, J_('Musa')-1.5, J_('Musa')-.05)); U = Bez(S, saydam=True); bk = sm(t, so-.1, so+.6); a_ = J_('bıraktılar'); eg = sm(t, a_, a_+.5)*(1-sm(t, J_('Musa')-.7, J_('Musa')-.2))
    yarim(U, 'musa', lerp(MKX, 372, u), lerp(MKY, 470, u)+3*math.sin(t*1.2)+10*eg, lerp(1.196, 1.30, u), 1, .02*math.sin(t*1.2)+.07*eg, uz=900, cat=lerp(1., -.25, sm(t, J_('gidenler'), J_('arasındaydı')+.3)), bak=(lerp(.7, .95, u)*(1-.5*eg), .1+.6*eg), kas=.25*u, goz=(.92-.25*eg)*kirp_goz(t, 489.9, 492.9), gul=-.3*u)
    M = ustune(M, U); return [np.where(g > .5, p, k) if i == 1 else (k*(1-g)+p*g+.5).astype(np.uint8) for i, (p, k) in enumerate(zip(M, A))], g
MKX, MKY = 960-222*1.3, 540-90*1.3
def j1(b, t, bosl=False):
    a, od, ev, kor, i2, ku, yd = z_('J01'), T_('J01', 'ödü'), T_('J01', 'Evrenos'), T_('J01', 'kör'), z_('J02'), T_('J02', 'kurbağa'), T_('J02', 'yedi'); ts = t_sic()
    cx, cy, cz = kf(t, (T0(), (960, 540, 1.0)), (a+1., (960, 545, 1.03)), (od, (960, 580, 1.12)), (z_('J10'), (960, 575, 1.12)), (J_('Babasını')-.45, (1182, 560, 1.30)), (J_('Musa')-.05, (1182, 560, 1.30)), (J_('kimseye')+.3, (960, 556, 1.08)), (J_('Güvenmedikçe'), (960, 556, 1.08)), (s_('J10')+.55, (960, 552, 1.02)), (ev-.05, (yer_(EX, 1.)-40, 585, 1.62)), (T_('J01', 'yanına')-.05, (yer_(EX, 1.)-40, 585, 1.66)), (T_('J01', 'çağrılmasın')+.10, (1300, 590, 1.55)), (i2-.1, (1310, 590, 1.62)), (i2+.7, (1180, 590, 1.30)), (ku-.4, (1240, 610, 1.32)), (ku+.5, (1360, 620, 1.75)), (yd+.5, (1370, 600, 1.85)), (ts+.5, (1200, 640, 1.2)))
    qe = uza(t); Y_ = lambda x: yer_(x, qe); DX = Y_(EX)-EX; cx, cy, cz = sinir(cx, cy, cz, 0, 1920+1100*min(1, qe*3)*(t > s_('J10'))); b.save(); kamera(b, cx, cy, cz); bas(b, 'joda', _j_oda, 1.5); (bas(b, 'joda', _j_oda, 1.5, x=1536) if cx+960/cz > 1915 else None); tit = sm(t, a+.5, od)*(1-.5*sm(t, i2, i2+1.)); q = lambda i: 2.4*tit*math.sin(t*(41+3*i)+i*2)
    [minder_ot(b, Y_(x), 815, 170, c) for x, c in ((250, rgb('7a3a4a')), (530, rgb('8a6a2a')), (1400, rgb('4a5a6a')), (1690, rgb('3f6f4a')))]; minder_ot(b, 960, 800, 300, rgb('8c2230'))
    # Musa başta
    gz = kf(t, (a+.2, -.7), (a+1.2, .7), (od, -.6), (z_('J10'), -.5), (z_('J10')+1.2, .70), (J_('Musa')+.1, .70), (J_('Musa')+.45, -.55), (J_('kimseye')+.05, -.55), (J_('kimseye')+.35, -.95), (J_('güvenmedi')-.05, -.95), (J_('güvenmedi')+.35, .95), (J_('Güvenmedikçe')+.6, .95), (s_('J10')+.3, .1), (ev-.2, .4), (ev+.3, .95), (9e9, .95)); b.save(); b.tasi(960, 812); b.olc(1-.42*qe); b.tasi(-960, -812); yalniz = sm(t, s_('J10')-.6, s_('J10')+.4)*(t < ev+.3); yarim(b, 'musa', 960, 470, .92, 1, .02*math.sin(t*1.2)+.05*sm(t, ev, ev+.4), uz=480, cat=1.-.8*yalniz, bak=(gz, .1+.6*yalniz), kas=-.1+.4*yalniz, goz=.92-.2*yalniz, agiz=0); [kol(b, [(960+z*170, 670), (960+z*250, 800), (960+z*110, 742)], 96, 60, MUS, h=98, ten=KIM['musa']['y']['ten'], els=2.1) for z in (-1, 1) if z < 0 or not on_ek(t, .12)]; b.restore()
    if YT[0] is not None: import beyler_; beyler_.bos_yer(b, Y_(530), 560, .64, 1.)          # yeri boşalan bey: teyelli çizgisi kalır, sarığı sofrada
    for i, (x, s, yo, k) in enumerate(BEY):
     if YT[0] is None or i != 1: b.save(); b.tasi(q(i), 0); ut = sm(t, (J_('kimseye')+.30, J_('Musa')+.40, J_('güvenmedi')+.30)[i], (J_('kimseye')+.62, J_('Musa')+.72, J_('güvenmedi')+.62)[i])*(1-sm(t, i2-.6, i2+.4)); s_i.misafir(b, Y_(x), 560+16*ut, s, yo, k['kaf'], k['yk'], k['sar'], a=.17*ut, bak=(lerp(.9 if i < 2 else .8, .4, ut), lerp(-.2, .95, ut)), kas=.9-.4*ut, goz=lerp(1.25, .5, ut)*kirp_goz(t, a+1.1+i*.8, od+1.2+i*.5), cat=-.6, agiz=0); b.restore()
    # Evrenos
    ac = sm(t, kor+.15, kor+.35)*(1-sm(t, kor+.85, kor+1.0)); lok = sm(t, t_lok(), t_lok()+.45); cig = sm(t, t_lok()+.5, t_lok()+.6)*(1-sm(t, ts, ts+.4)); y = dict(KIM['evrenos']['y']); y.update(goz=.04+.02*ac, bak=(-.6, .1), kas=.1, agiz=.35*sm(t, t_lok()+.25, t_lok()+.42)*(1-sm(t, t_lok()+.45, t_lok()+.6))+.10*abs(math.sin(t*9))*cig)
    b.save(); b.tasi(EX+DX, EY+2.*math.sin(t*1.3)); b.olc(-1, 1); K = KIM['evrenos']; bust(b, 0, 0, .74, 1, K['kaf'], None, None, cap=kar(K['kaf'], FIL, .5), kusak=K['kusak'], uz=520, tohum=26); yuz(b, 0, 0, .74, a=.03*math.sin(t*1.1), **y); b.save(); b.olc(.74); K['bas'](b); b.restore()
    if ac > 0: yuz_goz(b, .74, ac)
    b.restore()
    if t > yd-.5: u = ln(t, yd-.1, yd+1.3); b.parca(egri([(EX+62, 505+95*u*u-12, 's'), (EX+70, 505+95*u*u+4), (EX+62, 505+95*u*u+12), (EX+54, 505+95*u*u+4)]), rgb('cfeaf4'), 'atlas', 130, 6, 6, a=sm(t, yd-.3, yd))
    sofra_titre(b, t, tit, Y_(110), Y_(1810), qe=qe); X = [(250, 1), (470, 0), (720, 2), (960, 3), (1180, 1), (1690, 0)]; [sahan(b, Y_(x)+q(i)*1.2, 772+abs(q(i+3))*1.1, 72, n) for i, (x, n) in enumerate(X)]; (b.save(), b.tasi(Y_(545), 754), b.don(.32), sarik(b, 0, 0, 80, 56, rgb('f0e6d0'), BEY[1][3]['sar'], n=5, tepeh=30, tohum=92), b.restore()) if YT[0] is not None else None
    # kapaklı sahan
    sg = 1-(1-ln(t, T_('J02', 'Önüne')-.35, T_('J02', 'Önüne')+.45))**2; kx = lerp(1010, EX, sg)
    if t > T_('J02', 'Önüne')-.4:
        ka = sm(t, t_kapak(), t_kapak()+.55); lg = t > t_lok()+.25; b.kat(min(1, sg*6)); kapakli(b, kx, 772, 96, ka if ka > 0 else 0)
        if ka > 0 and t < ts: seg = max(0, math.sin(t*17))*(math.sin(t*2.6) > .1); (kurbaga(b, kx+148, 778-26*abs(math.sin(t*3.1))**8, .52, t+1.3, seg*.6) if t < t_lok()-.02 else None); kurbaga(b, kx-10*(t < t_lok()), 742, .92, t, seg)
        if ka < 1: kapakli_ust(b, kx, 772, 96, ka)
        b.restore(); None
    if on_ek(t): o_ = T_('J02', 'Önüne'); k_ = sm(t, o_-.63, o_-.30)*(1-sm(t, o_+.55, o_+.93)); hk = (lerp(1070, kx-104, k_), lerp(742, 762, k_)); b.kat(sm(t, o_-.75, o_-.63)*(1-sm(t, o_+.93, o_+1.05))); b.kirp(dik(0, -200, 1920, 776+90*k_)); kol(b, [(1130, 670), (lerp(1210, (1130+hk[0])/2+70, k_), lerp(800, 812, k_)), hk], 94, 59, MUS, h=112, ten=KIM['musa']['y']['ten'], els=2.1); b.restore()
    if True: e = sm(t, t_lok()-.45, t_lok()-.02); w = lerp(0, 1, lok)*(1-sm(t, t_lok()+.7, t_lok()+1.3)); hx, hy = lerp(lerp(EX+150, EX+70, e), EX-6, w), lerp(lerp(900, 742, e), 640, w); (b.parca(serit(ornek([(hx-26, hy-26), (hx-44, hy-40), (hx-56, hy-30)], 8), 13), rgb('55802c'), 'kadife', 118, 6, 6) if t_lok()-.02 < t < t_lok()+.42 else None); b.save(); b.tasi(DX, 0); b.kirp(dik(-200, -200, 2200, lerp(776, 1080, sm(t, t_lok()-.52, t_lok()-.14)))); dx, dy = EX+lerp(190, 200, e), lerp(850, 764, e); b.parca(daire(dx-6, dy-2, 45), KIM['evrenos']['kaf'], 'kadife', 104, 14, 9); kol(b, [(EX+130, 700), (dx-10, dy), (hx, hy)], 82, 52, KIM['evrenos']['kaf'], h=112, ten=KIM['evrenos']['y']['ten'], els=1.9); b.restore()
    adlik(b, 'Musa', 960, 902, MUS, acik_(t, z_('J01')+.15, z_('J01')+2.6), 50); adlik(b, 'Evrenos', Y_(EX)+(0 if YT[0] is None else 6), 866 if YT[0] is None else 778, rgb('4b5a50'), acik_(t, ev-.1, T_('J01', 'numarası')+.2), 46)
    b.restore(); return cx, cy, cz
minder_ot = s_i.minder_ot
def kapakli_ust(b, x, y, w, acik): b.save(); b.tasi(x+60*acik, y-10-230*acik); b.don(.5*acik); b.kat(1-sm(acik, .7, 1.)); g = egri([(-w*.92, 0, 's'), (-w*.86, -44), (-w*.40, -84), (0, -94), (w*.40, -84), (w*.86, -44), (w*.92, 0, 's'), (0, 8)]); b.parca(g, rgb('c98a48'), 'sirma', 96, 40, 26); b.kordon(egri([(-w*.92, 0), (0, 8), (w*.92, 0)], False), ALTIN, 8, h=4); b.parca(daire(0, -104, 13), ALTIN, 'sirma', 110, 9, 9); b.restore(); b.restore()
def yuz_goz(b, s, u):
    """Kapalı duran gözlerden biri aralanır."""
    b.save(); b.olc(s); p = egri([(14, -8, 's'), (30, -8-13*u), (48, -6, 's'), (30, 2+3*u)]); b.parca(p, rgb('fbf4e4'), 'atlas', 66, 4, 2); b.parca(daire(28, -5, 6*min(1, u*1.4)), rgb('2a1a14'), 'atlas', 72, 4, 3); b.restore()
def sofra_titre(b, t, tit, x0=110, x1=1810, y=800, qe=0.):
    """Örtünün altında dizler titrer."""
    ust = egri([(x0, y-26, 's'), (x1, y-26, 's'), (x1+26, y+18, 's'), (x0-26, y+18, 's')]); et = egri([(x0-26, y+16, 's'), (x1+26, y+16, 's'), (x1+10, y+330, 's'), ((x0+x1)/2, y+345), (x0-10, y+330, 's')]); b.parca(et, rgb('efe6d2'), 'keten', 56, 30, 14, dokuH=.5); [b.kivrim([(x, y+20), (x+10*math.sin(i*2.), y+170), (x+16*math.sin(i*3.), y+330)], 36, 11, et) for i, x in enumerate(np.linspace(x0+20, x1-20, 15))]
    for i, x in enumerate((250, 530, 1690)):
        x = yer_(x, qe)
        for z in (-1, 1): d = 11*tit*math.sin(t*(38+3*i)+z*1.3+i); p = egri([(x+z*62+d-48, y+100, 's'), (x+z*62+d-44, y+52), (x+z*62+d, y+34), (x+z*62+d+44, y+52), (x+z*62+d+48, y+100, 's'), (x+z*62+d*1.4, y+230)]); b.kabart(p, 26, 20, et); b.boya(p, (120, 90, 70), .10, 16)
    b.parca(ust, rgb('fbf6e8'), 'keten', 62, 16, 7, dokuH=.5); b.kordon(yol([(x0-26, y+18), (x1+26, y+18)]), rgb('d9c9a0'), 6, met=0); b.dikis(yol([(x0-22, y+34), (x1+22, y+34)]), rgb('c23a34'), 14, 10, 3.6)
MUSA_L = isik_((-.30, -.76, .56), (1.16, .92, .66), (.24, .25, .32), (.16, .10, .05), [(960, 330, 360, 760, (.42, .26, .12))], (960, 200, 1300, ((255, 214, 140), (190, 130, 70), (50, 60, 50)), (0, .4, 1), .55), 1.02, ruz=.25)
# ---- J03: Boğaz
def on_ek(t, p=0.): o_ = T_('J02', 'Önüne'); return o_-.75+p < t < o_+1.05-p                       # Musa sahanı iterken
def T_b(): return t_sic()+.62                                                            # kurbağa suya düşer
SUYX, SUYY = 960, 880
def _b_gok(b):
    gok(b, 1000, -500, rgb('7fb6cc'), rgb('f6e6b8'), 36, None, 15, tohum=26, ton=.06); [bulut(b, x, y, s, rgb('fbf4e4'), .9, 'bez', tohum=i+230, ic=rgb('c0d6da'), en=1.5, h=6) for i, (x, y, s) in enumerate(((1040, 150, 1.0), (1700, 230, 1.2), (560, 260, .7)))]
    P = [(800, 470), (1100, 420), (1400, 452), (1700, 410), (2000, 450)]; q = egri([(780, 520, 's')]+P+[(2000, 520, 's')]); b.parca(q, rgb('8fa59a'), 'kece', 12, 40, 16)
def _b_kiyi(b):
    """Sağ kıyı: Anadolu yakası, yeşil otağ."""
    P = [(1330, 1100), (1400, 900), (1480, 800), (1620, 740), (1800, 716), (2020, 700)]; q = egri([(1330, 1200, 's')]+P+[(2020, 1200, 's')]); b.kordon(q, rgb('f6f4ea'), 12, met=0); b.parca(q, rgb('a8b056'), 'kece', 24, 60, 26); tarla(b, q, P[2:], 111, rgb('b8b458'), rgb('7f9a4e'), 5, 190, .85, .2); cadir(b, 1770, 745, .92, MEH, .25); agac(b, 1950, 760, .7, ZEYTIN, 4)
def sehir(b, t, el, gx, gy):
    """Solda surlu şehir; imparatorun eli surdan uzanır, suya gemi koyar."""
    TS = rgb('d6c098'); b.save(); b.tasi(0, 0); P = [(-60, 700), (160, 660), (360, 672), (560, 720), (640, 830), (650, 1200)]
    def f(c):
        c.parca(egri([(-60, 1200, 's')]+P[:-1]+[(650, 1200, 's')]), rgb('b9a070'), 'kece', 20, 40, 18); r = _r(820)
        for k in range(4):
            for x in np.arange(10+30*k, 560-60*k, 76): h = r.uniform(50, 84); y0 = 640-54*k; c.parca(dik(x, y0-h, x+66, y0+90, 3), kar(rgb('ecdcb6'), rgb('d3a882'), r.random()), 'keten', 24-k, 12, 6, dokuH=.4); c.parca(yol([(x-7, y0-h+3), (x+33, y0-h-26), (x+73, y0-h+3)], True), rgb('b0523a'), 'kadife', 26-k, 9, 6); c.parca(dik(x+24, y0-h+20, x+42, y0-h+42, 3), rgb('4a3040'), 'bez', 27, 4, -2)
        k = egri([(170, 470, 's'), (174, 400), (220, 340), (290, 316), (360, 340), (406, 400), (410, 470, 's')]); c.parca(dik(180, 440, 400, 560, 4), rgb('e2cda0'), 'keten', 27, 14, 8, dokuH=.4); c.parca(k, rgb('7f96a8'), 'kadife', 30, 60, 34); [c.dikis(egri([(290+z*110, 462), (290+z*88, 390), (290, 322)], False), rgb('dfe8ea'), 10, 9, 3) for z in (-1, -.5, 0, .5, 1)]; c.parca(daire(290, 306, 13), ALTIN, 'sirma', 40, 8, 8)
        [c.parca(p, TS, 'keten', 44, 7, 6, dokuH=.4) for p in s_a._dis(c, -60, 620, 690, 32, 34)]; c.parca(yol([(-60, 690), (620, 690), (640, 900), (-60, 900)], True), TS, 'keten', 44, 18, 9, dokuH=.45); [c.dikis(yol([(-60, y), (630, y)]), kar(TS, SIYAH, .3), 24, 9, 3, faz=y) for y in (740, 790, 840)]; [(c.parca(dik(x-46, 640, x+46, 910, 3), kar(TS, FIL, .25), 'keten', 52, 14, 9, dokuH=.45), [c.parca(p, kar(TS, FIL, .25), 'keten', 52, 6, 6, dokuH=.4) for p in s_a._dis(c, x-52, x+52, 640, 22, 24)]) for x in (90, 330, 590)]
    bas(b, 'bsehir', f, 1.2, pay=60); yarim(b, 'imparator', 470, 474, .58, 1, .04*math.sin(t*1.1), uz=330, bak=(.9, .4), cat=.2, gul=.5*sm(t, T_('J03', 'hesap')-.3, T_('J03', 'hesap')+.2), kas=.3, agiz=0); bas(b, 'bon', lambda c: ([c.parca(p, TS, 'keten', 64, 7, 6, dokuH=.4) for p in s_a._dis(c, 384, 556, 690, 32, 34)], c.parca(dik(376, 688, 560, 760, 3), TS, 'keten', 64, 14, 9, dokuH=.45)), 1.2, pay=60)
    b.restore()
def sehir_kol(b, t, el, gx, gy):
    b.save(); s_g.imp_kol(b, [(556, 604), (lerp(600, 820, el), lerp(720, 560, el)), (lerp(580, gx-20, el), lerp(690, gy-360, el))], 74, 48, h=90, ten=KIM['imparator']['y']['ten'], els=2.0)
    b.restore()
def j3(t, S):
    a, gc, ku, im, gm, hs = z_('J03'), T_('J03', 'geçti'), T_('J03', 'kuşatınca'), T_('J03', 'imparator'), T_('J03', 'gemilerle'), T_('J03', 'hesap'); T4 = T_4(); A = s_h.deniz_(S, t, 452, .35, par=0, gokf=lambda b: bas(b, 'bgok', _b_gok), ton2=rgb('8fc0d0')); U = Bez(S, saydam=True); s_h.marti(U, t, 4, y0=90, y1=300); bas(U, 'bkiyi', _b_kiyi, 1., pay=100)
    # beyler birer birer karşıya
    for i in range(3):
        u = ln(t, a-.45+.62*i, a+1.75+.62*i)
        if 0 < u < 1.0: x, y = lerp(690, 1440, sm(u)), 800+56*i+20*u; k = BEY[i][3]; kucuk_kayik(U, x, y, .60, 1, t+i, k, min(1, u*6)*(1-sm(u, .94, 1.)))
    say = [sm(t, a+1.75+.62*i-.15, a+1.75+.62*i+.25) for i in range(3)]
    for i in range(3):
        if say[i] > 0: k = BEY[i][3]; x = 1900-105*i; U.kat(say[i]); adam(U, x, 905+20*i, .46, -1, k['kaf'], kusak=(KIREM, HARDAL, KIZIL)[i % 3], yuzk=dict(k['yk'], bak=(.8, 0)), baslik=lambda c, k=k: sarik(c, -6, -76, 118, 84, col=rgb('f0e6d0'), tepe=k['sar'], tepeh=46, n=5, tohum=k['yk']['tohum']), tohum=k['yk']['tohum'], t=t); U.restore()
    # Musa'nın eri: kuşatma
    kz = sm(t, ku-1.1, ku-.1)
    if kz > 0:
        for i in range(6): x = -110+96*i+(-420)*(1-sm(t, ku-1.1+.06*(5-i), ku-.25+.06*(5-i))); yaya(U, x, 1040+16*(i % 2), .62, 1, MUS, i+50, t, faz=t*7+i, yur=1-kz, on=lambda c: igne(c, 84, -10, 470, .05+.05*math.sin(t*6+i)*kz, 9, h=60)) if False else None
    el = sm(t, im-.1, gm-.35)*(1-sm(t, gm+.45, gm+1.0)); ind = sm(t, im-.05, gm+.10); gx0, gy0 = 1230, 900; sail = max(0, t-gm-.55); gx = gx0-min(1500, 40*sail+72*sail**2); gy = gy0-430*(1-ind)
    sehir(U, t, 0, gx, gy); sc = sm(t, im-.1, gm-.35)**.8                 # gemi elin içinde büyür, suya konur
    if kz > 0:
        mu_ = 1-sm(t, ku-1.0, ku-.15); boydan(U, 'musa', 588-600*mu_, 1150, .80, 1, ifade=dict(bak=(.8, -.35), cat=.7, kas=.3), t=t, faz=t*7, yur=mu_ and min(1, 1.2-abs(1-2*mu_)*.6), kol2=((44, 60), (104, 24+4*math.sin(t*2))))         # kuşatan Musa'dır
        for i in range(6): x = -60+100*i-520*(1-sm(t, ku-1.1+.06*(5-i), ku-.2+.06*(5-i))); yaya(U, x, 1100+18*(i % 2), .74, 1, MUS, i+50, t, faz=t*7+i, yur=(1-kz), ifade=dict(bak=(.8, -.5)), kol2=((56, 30), (92, -10+14*math.sin(t*8+i)*kz)), on=lambda c, i=i: igne(c, 96, 40+14*math.sin(t*8+i)*kz, 430, .06, 9, h=70))
    if t > im-.1: 
        ic_ = lambda c: (c.save(), c.kirp(yol([(-400, -900), (400, -900), (400, -20), (-400, -20)], True)), boydan(c, 'mehmed', -96, 92, .56, 1, ifade=dict(bak=(.7, 0), gul=.3), t=t), c.restore()); U.save(); bin_ = sm(t, gm+.2, gm+.55); gx_, gy_ = (gx, gy) if t > gm-.3 else (lerp(580, gx-20, sm(t, im-.1, gm-.35))+20*sc, lerp(690, gy-360, sm(t, im-.1, gm-.35))+360*sc); gemi(U, gx_, gy_, max(.04, sc), -1, t, rgb('6a4430'), FIL, MEH, icinde=ic_ if bin_ > .5 else None, flama=MEH); U.restore()
        if el > 0: sehir_kol(U, t, el, gx, gy)
    if t < gm+.5: q = sm(t, gm-.1, gm+.45); boydan(U, 'mehmed', lerp(1560, 1330, q), 930-90*math.sin(math.pi*q)-60*q, .56, -1, ifade=dict(bak=(.8, 0)), t=t, faz=t*8, yur=.6*math.sin(math.pi*q)) if q < 1 else None
    A = ustune(A, U)
    if ind > .98 and t < gm+1.4: u = t-(gm+.10); d = alan(S, lambda X, Y: 20*np.exp(-u*2.)*np.sin((np.hypot(X-gx0, (Y-gy0-10)*2.4)-430*u)/26.)*np.exp(-((np.hypot(X-gx0, (Y-gy0-10)*2.4)-430*u)/90.)**2)); A = yuk_ekle(A, d)
    return A
def kucuk_kayik(b, x, y, s, yon, t, k, a=1.):
    b.kat(a); b.save(); b.tasi(x, y+4*math.sin(t*1.7)); b.don(.03*math.sin(t*1.5)); b.olc(s*yon, s); b.save(); b.kirp(yol([(-900, -1400), (900, -1400), (900, 20), (-900, 20)], True)); adam(b, 0, 130, .86, 1, k['kaf'], kusak=HARDAL, yuzk=dict(k['yk'], bak=(.8, 0), kas=.3), baslik=lambda c: sarik(c, -6, -76, 118, 84, col=rgb('f0e6d0'), tepe=k['sar'], tepeh=46, n=5, tohum=k['yk']['tohum']), tohum=k['yk']['tohum'], t=t); b.restore()
    g = egri([(-230, -56, 's'), (-120, -26), (0, -16), (120, -26), (230, -64, 's'), (180, 14), (90, 44), (-90, 44), (-180, 14)]); b.parca(g, rgb('7a4a2c'), 'iplik', 60, 30, 20, aci=.02); b.kordon(egri([(-230, -56), (-120, -26), (0, -16), (120, -26), (230, -64)], False), ALTIN, 8, h=5); b.ip(egri([(-250, 44), (0, 58), (250, 40)], False), rgb('eef6f4'), 8, .9, 5., .5); b.restore(); b.restore()
BOGAZ_L = isik_((-.42, -.72, .56), (1.24, 1.10, .88), (.33, .37, .43), (.12, .10, .07), [], (1000, 200, 1600, ((255, 246, 210), (210, 220, 200), (110, 150, 170)), (0, .4, 1), .5), 1.02, ruz=.5, parla=.7)
# ---- J04: çamur
def T_4(): return z_('J04')-1.35
CX, CY = 1180, 1000                                                                       # çamurun yeri (ekran)
def t_sap(): return T_('J04', 'çamura')+.05
def camur(b, x, y, u, t):
    """Ağır kadife çamur: önde katlanan dudak."""
    p = egri([(x-420, y+70, 's'), (x-330, y+6-10*u), (x-140, y-14-20*u), (x+60, y+4-26*u), (x+240, y-12-12*u), (x+430, y+70, 's'), (x+200, y+130), (x-240, y+126)]); b.parca(p, rgb('5a3a26'), 'kadife', 90, 60, 34); [b.kivrim([(x-300+80*i, y+20-10*u), (x-240+80*i, y+50+8*math.sin(t*3+i)), (x-180+80*i, y+18)], 20, 14, p) for i in range(7)]
def _camur_yer(b): p = egri([(CX-620, CY+30), (CX-380, CY-70), (CX-60, CY-92), (CX+260, CY-70), (CX+520, CY-10), (CX+420, CY+90), (CX-300, CY+120)]); b.parca(p, rgb('6a4830'), 'kadife', 34, 70, -16); [b.kivrim([(CX-460+110*i, CY-20+14*(i % 3)), (CX-380+110*i, CY+12+10*(i % 2)), (CX-300+110*i, CY-16)], 22, -10, p) for i in range(8)]; [b.parca(daire(CX+x, CY+y, r, r*.34), rgb('8a7a78'), 'atlas', 34, 8, 5) for x, y, r in ((-330, 40, 60), (120, 60, 80), (330, 10, 46))]
KAM_ = [None]                                                                              # n_ogece kamerayı kendi sürer
def kam4(t):
    if KAM_[0]: return KAM_[0]
    a, y, g, sp, yk, ge, n5 = z_('J04'), T_('J04', 'yenildi'), T_('J04', 'geldi'), t_sap(), T_('J04', 'Yakalayıp'), T_('J04', 'getirdiler'), z_('J05'); x, y_, z = kf(t, (a-.5, (960, 540, 1.)), (y, (1000, 700, 1.42)), (y+.5, (1040, 700, 1.42)), (g-.4, (1000, 660, 1.22)), (g+1.6, (1080, 690, 1.34)), (sp-1.1, (900, 700, 1.36)), (sp+.25, (1060, 730, 1.62)), (yk, (1080, 730, 1.62)), (ge+.2, (1330, 720, 1.66)), (ge+1.6, (1350, 730, 1.70)), (z_('J09')+.2, (1357, 790, 1.86)), (s_('J09')+.9, (1357, 785, 1.96)), (z_('J11')+.5, (1357, 632, 2.45)), (s_('J11')+.6, (1357, 612, 2.85)), (n5-1.0, (1357, 612, 2.85)), (n5+.35, (1200, 745, 1.50)), (t_kaybol(), (1240, 750, 1.45)), (t_kaybol()+1.6, (1470, 720, 1.36)), (s_('J05')+1.0, (960, 540, 1.))); return (x+960, y_+260, z)
def gec_(t): return sm(t, z_('J05')-1.5, z_('J05')+.2)                                      # gece iner
def j4(b, t):
    """Ülkenin önünde: Mehmed gelir, döner, yine gelir; Musa'nın atı batar."""
    a, y, dn, g, sp, yk, ge = z_('J04'), T_('J04', 'yenildi'), T_('J04', 'döndü'), T_('J04', 'geldi'), t_sap(), T_('J04', 'Yakalayıp'), T_('J04', 'getirdiler'); f = t*9.6; n5 = z_('J05')
    bas(b, 'camur', _camur_yer, 1.2, a=sm(t, a-.6, a)*(1-sm(t, n5+.1, n5+1.9)), pay=100)
    # Mehmed ve yanındakiler (sağdan)
    mx = kd(t, (a-.75, 2500), (y-.05, 1150), (y+.35, 1230), (dn+.35, 1500), (dn+1.0, 2350), (g-.75, 2400), (g+.35, 1640), (sp-1.0, 1590), (sp+.4, 1600)); mv = donen(t, (0, -1), (y+.10, 1), (g-.8, -1), (9e9, -1)); vv = min(1., abs(mx-kd(t-.06, (a-.75, 2500), (y-.05, 1150), (y+.35, 1230), (dn+.35, 1500), (dn+1.0, 2350), (g-.75, 2400), (g+.35, 1640), (sp-1.0, 1590), (sp+.4, 1600)))/36.); yn = 1 if mv > 0 else -1; in_ = sm(t, yk-.20, yk+.0)
    sol = 1-sm(t, ge+.9, ge+2.3); KAL = 6 if t > g-.8 else 2; REN = (MEH, MEH, BEY[0][3]['kaf'], BEY[1][3]['kaf'], BEY[2][3]['kaf'], rgb('4b5a50'))
    if sol > 0:
        b.kat(sol)
        for i in range(KAL-1, -1, -1): er(b, mx-yn*(210+118*i), 880+20*(i % 3), .62+.03*(i % 3), mv, f+i*1.7, vv, REN[i], i+60, t, max(.1, vv), sah=.3*math.sin(math.pi*ln(t, y-.05, y+.5))*(i == 0))
        if in_ < 1: b.kat(1-in_); atli(b, 'mehmed', mx, 948, .82, mv, f, max(.1, vv), vv, sah=.42*math.sin(math.pi*ln(t, y-.1, y+.5)), at_=dict(col=KIR, yele=rgb('5a5058'), ortu=rgb('24583a')), ifade=dict(bak=(.8, 0), cat=.4), t=t, bin=dict(kol_=((30, 40), (96, 20)), pelerin=rgb('2b6238'), ruz=.7*vv)); b.restore()
        else: at(b, 1720, 930, .82, -1, 0, KIR, rgb('5a5058'), ortu=rgb('24583a'), t=t, tohum=3)
        b.restore()
    # Musa (soldan)
    ux = lambda q: kd(q, (a-.75, -300), (y-.05, 850), (y+.4, 930), (dn+.6, 900), (g-.3, 720), (g+.6, 620), (sp-1.0, 560), (sp, 1000), (sp+.35, 1060)); x = ux(t); v2 = min(1., abs(x-ux(t-.06))/36.); bt = sm(t, sp-.10, sp+.9); cik = sm(t, yk-.20, yk+.0)
    if t < g+1.2: [er(b, x-200-130*i, 884+20*(i % 2), .62+.03*(i % 2), 1, f+i*1.9, v2, MUS, i+70, t, max(.1, v2)) for i in range(2)]
    elif t < sp+.6: [(b.kat(1-sm(t, sp-.2+.1*i, sp+.4+.1*i)), er(b, x-220-130*i-260*ln(t, sp-.3, sp+.6), 884+20*(i % 2), .62, 1, f+i*1.9, v2, MUS, i+70, t, max(.1, v2)), b.restore()) for i in range(2)]
    sal = .03*math.sin(t*5)*bt*(1-cik)
    if t < n5+.4:
        b.kat(1-sm(t, n5-.6, n5+.3)); b.save(); b.tasi(x, 950+112*bt); b.don(.12*bt+sal); 
        if cik < 1: b.kat(1-cik) if cik > 0 else None; atli(b, 'musa', 0, 0, .86, 1, f*(1-.6*bt), max(.1, v2)+.35*bt*(1-cik), v2*(1-bt), at_=dict(col=DORU, ortu=rgb('7a4a1c'), goz=1.+.3*bt), ifade=dict(cat=.95, bak=(.8, .4*bt), agiz=.4*bt*(1-cik)), bin=dict(pelerin=rgb('c98f1e'), ruz=.3+.8*v2, kol_=((34, 30), (104, -4))), t=t); b.restore() if cik > 0 else None
        if cik > 0 and YT[0] is None: b.kat(cik*(1-kucul(t))); at(b, 0, 0, .86, 1, t*2, DORU, SIYAH, yur=.15, ortu=rgb('7a4a1c'), t=t, tohum=4, bas=.3); b.restore()
        b.restore(); b.restore()
    if t < y+1.7: [adlik(b, ad, X, 520, c, acik_(t, a-.45, y+1.0), 40) for ad, X, c in (('Musa', x+6, MUS), ('Mehmed', mx-6, MEH))]
    if bt > 0: b.kat(min(1, bt*2)*(1-sm(t, n5-.6, n5+.3))); camur(b, 1040, 985, bt, t); b.restore()
    # yaya: yüz yüze
    if cik > 0:
        ku = kucul(t); yu = sm(t, yk-.1, ge+.1); hx = lerp(1050, 1195, yu); hy = lerp(985, 1000, yu); mxx = 1520; yr = math.sin(math.pi*yu)
        tut = 1-sm(t, ge+.5, ge+1.)
        if sol > 0: [(b.kat(cik*sol), yaya(b, hx-60+z*96-60, hy-14+18*(z > 0), .72, 1, MEH, 80+z, t, faz=t*7+z, yur=yr, kol2=((44, 60), (80, 80))), b.restore()) for z in (-1,)]
        mus = 1. if t < t_kaybol() else 0.; gl_ = sm(t, kel('J09', 'okumuşlardı')-.15, kel('J09', 'okumuşlardı')+.25)
        for kim, X, Y, yo, al in (('mehmed', mxx, 1000, -1, in_*(1-sm(t, t_kaybol()-.2, t_kaybol()+.6)) if YT[0] is None else in_*(1-sm(t, tah_an(mxx)-.05, tah_an(mxx)+.55))), ('musa', hx, hy, 1, cik*mus)):
            if al <= 0: continue
            b.kat(al)
            eg = sm(t, t_kaybol()-.46, t_kaybol()-.10) if kim == 'musa' else 0.             # tahtırevana eğilip biner
            X -= 74*ku*yo*-1; bk = bakis(t, kim)
            if ku < 1: b.save(); b.tasi(X, Y-150*eg); b.olc(1-.42*ku-.14*eg, 1-.42*ku-.56*eg); b.kat(1-sm(ku, .35, .65)); boydan(b, kim, 0, 0, .84, yo, ifade=dict(bak=(.85, lerp(0, .95, bk)), goz=lerp(1.04, .56, bk)*kirp_goz(t, 535.2, 543.9, 546.9), cat=(.3 if kim == 'musa' else .1)-.5*sm(t, z_('J11')-.8, z_('J11')), kas=.2+.3*sm(t, z_('J11')-.8, z_('J11'))), bas=.10*bk, t=t, faz=t*7, yur=yr if kim == 'musa' else 0); b.restore(); b.restore()
            if ku > 0: b.save(); b.tasi(X, Y); b.olc(.86+.14*ku); b.kat(sm(ku, .35, .65)); cocuk(b, kim, 0, 0, .60, yo, ifade=dict(bak=(.7, lerp(.85, -.05, gl_)), gul=1.2+1.4*gl_, goz=lerp(.8, 1.3, gl_)*kirp_goz(t, 537.1)), t=t, bas=.10*(1-gl_), kol1=((-28, 72), (30, 104)), kol2=((36, 72), (74, 92))); b.restore(); b.restore()
            b.restore()
        if ku > .05: b.kat(ku) if ku < 1 else None; s_cd.kitap(b, 1357, 868, .62*(.7+.3*ku), 0, 1, 0, h=96); (b.restore() if ku < 1 else None)
        if tut > 0 and sol > 0 and False: b.kat(cik*sol); yaya(b, hx+92, hy+16, .74, -1, MEH, 82, t, faz=t*7+1, yur=yr, kol1=((40, 60), (76, 84))) if False else None; b.restore()
def kucul(t): return sm(t, z_('J09')-.75, z_('J09')-.20)*(1-sm(t, s_('J09')+.95, s_('J09')+1.45))      # J09: iki çocuk, bir kitap
def bakis(t, kim):
    """J11: gözler birbirini arar, hiç denk gelmez. 1: yere bakıyor."""
    a = z_('J11'); g, m, y = kel('J11', 'Göz'), kel('J11', 'bir'), kel('J11', 'Yazmıyor')
    if kim == 'musa': return sm(t, a-1.3, a-.9)*(1-sm(t, g+.45, g+.70)*(1-sm(t, m-.10, m+.12)))*(1-sm(t, t_kaybol()-1.2, t_kaybol()-.9)*0)
    return sm(t, a-1.1, a-.7)*(1-sm(t, m+.22, m+.46)*(1-sm(t, y+.05, y+.3)))*(1-sm(t, z_('J05')-1.5, z_('J05')-1.1))
def toz_j4(b, t):
    u = ln(t, T_('J04', 'Yakalayıp')-.52, T_('J04', 'Yakalayıp')+.34)
    if 0 < u < 1: q = min(1, 2.6*math.sin(math.pi*u)); [bulut(b, 800+106*i+60*(u-.5)*(1 if i % 2 else -1), 990-(i % 3)*104-50*u+260*(1-q), (.62+.22*((i*.618) % 1))*(.6+.4*q), kar(rgb('a88460'), rgb('cdb08a'), (i*.37) % 1), min(1, q*1.15), 'kece', tohum=i+360, ic=rgb('e8d2ac'), h=120, n=6) for i in range(10)]
# ---- J05: tahtırevan ve güneş
def t_kaybol(): return T_('J05', 'gece')+.02
def T_uz(): return s_('J05')-.35                                                         # sarı uç uzamaya başlar
def T_dg(): return s_('J05')+2.1                                                         # güneş doğmaya başlar
def tah_an(x):
    """Tahtırevanın x'e vardığı an: Mehmed perdenin ardına geçerken söner."""
    a, b_ = t_kaybol(), s_('J05')+2.4
    for _ in range(30): m = (a+b_)/2; a, b_ = (m, b_) if tah(m)[0] < x else (a, m)
    return a
def tah(t):
    """Tahtırevanın yeri, boyu."""
    x = kd(t, (z_('J05')-1.6, -560), (t_kaybol(), 1230), (t_kaybol()+1.7, 1500), (s_('J05')+1.2, 2060), (s_('J05')+2.4, 2500)); return x, kd(t, (z_('J05')-1.6, 1004), (t_kaybol(), 1000), (s_('J05')+1.2, 948), (s_('J05')+2.4, 925)), kd(t, (0, .86), (t_kaybol()+.5, .86), (s_('J05')+2., .62))
def sari_uc(b, t):
    """Perdeden çıkan sarı kumaş; uzar, tepeyi aşar, ardında toplanır."""
    u, dg = T_uz(), T_dg()
    if t < t_kaybol()-.3 or t > dg+.9: return
    x, y, s = tah(t); x0, y0 = x+20*s, y-330*s; g = sm(t, u, u+1.9); g0 = .06*sm(t, t_kaybol()-.3, t_kaybol()+.2); bir = sm(t, u+1.5, dg+.7); GXs, GYs = GX-960, 1010-260
    # ekran noktaları: perde -> yükselen kavis -> sırtın ardı
    K = [(x0, y0), (x0-60, y0-120), (lerp(x0, GXs, .35)-90, 360), (lerp(x0, GXs, .7), 250), (GXs+40, 330), (GXs+24, 480), (GXs, 620), (GXs, 760)]; Q = ornek(K, 160); a = max(g, g0); i0, i1 = int(159*bir), max(int(159*a), int(159*bir)+3)
    if i1-i0 < 4: return
    q = Q[i0:min(160, i1)].copy(); n = len(q); v = np.linspace(0, 1, n); d = np.gradient(q, axis=0); d /= np.maximum(np.hypot(d[:, 0], d[:, 1]), 1e-6)[:, None]; w_ = (26 if YT[0] is None else 40*min(1, n/60))*np.sin(v*(9 if YT[0] is None else 9+10*n/160)-t*6.5)*np.sin(np.pi*np.clip(v, 0, 1))**.5*(.3+.7*g); q += np.stack([-d[:, 1], d[:, 0]], 1)*w_[:, None]; w = lerp(34, 96, g)*(.55+.45*np.sin(v*5+t*3))*np.clip(v*6+.35, 0, 1) if YT[0] is None else lerp(26, 60, g)*(.78+.22*np.sin(v*13-t*7))*np.clip(np.minimum(v*7+.18, (1-v)*7+.30), 0, 1); p = serit(q, w); yk = yol([(GXs-260, 585), (GXs-60, 560), (GXs+100, 546), (GXs+180, 552), (GXs+180, 1200), (GXs-260, 1200)], True); b.save(); b.kirp(skia.Op(dik(-900, -900, 3200, 2400, 0), yk, skia.PathOp.kDifference_PathOp)) if t > T_uz()+.9 else None; b.parca(p, MUS, 'kadife', 60, 26, 18); [b.kordon(egri(serit_kenar_(q, z*(w/2-5)), False), ALTIN, 6, h=3) for z in (-1, 1)]; [b.kivrim([tuple(q[int(k)]), tuple(q[int(k)+n//9])], 22, 9, p) for k in np.linspace(2, n*.8, 6) if n > 24]; b.restore()
def acil_(t): return 0. if t < T_dg()-.4 else sm(t, T_dg()+.1, T_dg()+4.4)**1.15
def dog_(t): return sm(t, T_dg()+.15, T_dg()+3.3)
def dikis_(t):
    a = z_('J06')-.2; b_ = T_('J06', 'parçaları'); return ln(t, a, a+2.3), ln(t, a+2.4, b_+.35), ln(t, b_+.45, s_('J06')-1.2)
def igne_j(b, t, uc):
    """Yarıkları diken iğne (dünya koordinatında); sonunda güneşin altına küçük yama."""
    a, tp = z_('J06'), s_('J06')-1.05; D = dikis_(t)
    if t < a-.8 or t > s_('J06')+2.: return
    i = 0 if D[0] < 1 else 1 if D[1] < 1 else 2; x, y = uc[i]; S0 = [ulke.CAT[k] for k in range(3)]
    if i > 0: e_ = (a-.2+2.3, T_('J06', 'parçaları')+.35)[i-1]; u = sm(t, e_, e_+.28); x, y = lerp(uc[i-1][0], x, u), lerp(uc[i-1][1], y, u)          # bir yarıktan ötekine kayar
    if t > tp: u = sm(t, tp, tp+.35); x, y = lerp(x, YX-70, u), lerp(y, YY-40, u); tk = max(0, math.sin((t-tp-.4)*9))*(t < s_('J06')+.35); y -= 16*tk; k = sm(t, s_('J06')+.6, s_('J06')+1.6); x += 900*k; y -= 700*k
    g = sm(t, a-.8, a-.2); x += 1700*(1-g); y -= 1200*(1-g); igne(b, x, y, 330, .75+.12*math.sin(t*16)*(0 < D[i] < 1), 13, (238, 232, 216), h=110, ip_=KIZIL)
YX, YY = GX+6, 800
def yama_gunes(b, t, u, kip=0.):
    if u <= 0: return
    b.save(); b.tasi(YX, YY-10*kip*abs(math.sin(t*9))); b.don(.05*kip*math.sin(t*13)); b.tasi(-YX, -YY); s_h.yama_say(b, YX, YY, 1, [u], 150, 78, 7); b.restore()
def j_sahne(t, S, k=None):
    """J05'in sonundan J07'ye: aynı ülke."""
    k = k or (kam4(t) if t < s_('J05')+3. else kamj(t)); ac = acil_(t) if t > z_('J05')-2 else 1.; dg = dog_(t); A, uc = zemin(S, k, t, max(ac, 1-gec_(t)), dg, dikis_(t)); U = Bez(S, saydam=True); U.save(); kur(U, k); gc = gec_(t)*(1-sm(ac, 0, .3))
    if gc > 0: U.kat(gc); yildizlar(U, 150, 9, 640, t=t, x0=900, x1=2900); U.restore()
    if t > z_('J06')+1.: tahtta(U, t, 'mehmed', yay(t, T_('J06', 'tahta')-.9, T_('J06', 'tahta')-.2, .9), sm(t, T_('J06', 'tahta')-.05, T_('J06', 'tahta')+.35), ifade={'goz': kirp_goz(t, 417.2, 420., 423.2), **sessiz_bak()})
    yk_ = YT[0] is not None and y0('J07')+.2 < YT[0] < y0('K01')+2; yama_yakin(U) if yk_ else yama_gunes(U, t, ln(t, s_('J06')-.65, s_('J06')+.30), sm(t, z_('J08')-.5, z_('J08')-.2) if YT[0] is None else 0.); igne_j(U, t, uc) if t > z_('J06')-1 else None
    if t > z_('J07')-1.4: U.kat(sm(t, z_('J07')-1.4, z_('J07'))); canli(U, t, k); U.restore()
    U.restore(); return A, U
def sessiz_kip():
    T = YT[0]; return max([0]+[math.sin(math.pi*ln(T, a, a+.55)) for a in (y1('J07')+.35, y1('J07')+1.55, y0('J08')-.75)])      # soru beklerken yamanın kenarı kıpırdar
def sessiz_bak():
    T = YT[0]
    if T is None or not y0('J07')-1 < T < y0('K01'): return {}
    u = sm(T, y1('J07')+.75, y1('J07')+1.0)*(1-sm(T, y1('J07')+2.15, y1('J07')+2.4)); return dict(bak=(.95*u, -.35*u), goz=1.02*kirp_goz(T, y0('J07')+.6, y1('J07')+.4, y1('J07')+2.2, y1('J08')+.5))
def kamj(t):
    """Soru sorulurken kamera güneşin altındaki yamaya iner, sessizlikte orada bekler."""
    if YT[0] is not None and y1('J06')+1.5 < YT[0] < y0('K01'):
        k = _kamj(t); T = YT[0]; u = sm(T, ykel('J07', 'Soracağın')-.45, y1('J07')+1.25); z = math.exp(lerp(math.log(k[2]), math.log(4.5), u)+.05*sm(T, y1('J07')+1., y0('J08')+1.)); f = (1/z-1/4.5)/(1/k[2]-1/4.5); return (lerp(YX, k[0], f), lerp(YY+12, k[1], f), z)
    return _kamj(t)
def yama_yakin(b):
    """Yamanın yakını: iki dikişinden biri gevşer, köşesi kalkar, altında koyu bir harf ucu görünür; "Peki" deyince kapanır; J09'da yeniden, bu kez açık kalır."""
    T = YT[0]; a = y1('J07')+.95; pk = y0('J08'); ka = (.55*sm(T, a, a+.55)+.45*sm(T, a+1.15, a+1.75)+.05*math.sin(T*17)*sm(T, a+.2, a+.6))*(1-sm(T, pk+.05, pk+.28))+(1.12*sm(T, y0('J09')-.40, y0('J09')+.45)+.04*math.sin(T*13)*sm(T, y0('J09')-.4, y0('J09')+.2)); w, h = 150, 78; b.save(); b.tasi(YX, YY); b.don(-.05)
    P = [(-w/2-3, -h/2+2, 's'), (0, -h/2-3), (w/2+4, -h/2-2, 's'), (w/2+5, 0), (w/2+1, h/2+3, 's'), (0, h/2), (-w/2+2, h/2-2, 's'), (-w/2-4, 0)]; kes = 62*ka                                      # sağ alt köşe, kes kadar kıvrılır
    if ka > .02:
        A, B = (w/2+3, h/2+3-kes*.92), (w/2+3-kes*1.5, h/2+3); D = egri([(w/2-104, -h/2+8, 's'), (w/2-2, -h/2+8, 's'), (w/2-3, h/2-3, 's'), (w/2-104, h/2-3, 's')]); b.save(); b.kirp(egri([A+('s',), (w/2+3, h/2+3, 's'), B+('s',)])); b.parca(D, rgb('8d7a4c'), 'keten', 6, 6, -6, dokuH=.8); b.boya(D, (30, 18, 10), .34, 7); [b.ip(yol(q), rgb('4a1218'), 7.5, 1., 4., .5) for q in ([(26, 4), (27, 33)], [(38, 33), (39, 16), (50, 16), (51, 33)], [(63, 2), (63, 30), (70, 33)])]; b.restore()
        q = egri([P[0], P[1], P[2], A+('s',), B+('s',), P[5], P[6], P[7]])
    else: q = egri(P)
    b.parca(q, rgb('f3e7cd'), 'keten', 20, 9, 5, dokuH=.9); b.save(); b.kirp(q); b.dikis(egri([(p[0]*.88, p[1]*.80) for p in P]), rgb('b9a67c'), 9, 8, 2.2, .9); b.restore()
    if ka > .02:                                                                            # kıvrılan köşe: katın arka yüzü
        n = np.array([-(B[1]-A[1]), B[0]-A[0]]); n = n/np.hypot(*n); C = np.array([w/2+3, h/2+3]); m = (np.array(A)+np.array(B))/2; R = C-2*np.dot(C-m, n)*n; R = R+(m-R)*.18; b.parca(egri([A+('s',), (float(R[0]), float(R[1])), B+('s',)]), rgb('e2d0a8'), 'keten', 34, 10, 9, dokuH=.7)
    sal = 3*math.sin(T*2.1)*sm(T, a-.5, a); g = 1+.5*ka; Q = ornek([(-9*g, -h*.72), (3, -h*.1), (11*g, h*.72), (15+sal+10*ka, h*.72+22*ka+6)], 24); b.ip(yol(Q), rgb('b3202a'), 6.5, 1., 4.5, .6); b.restore()
def _kamj(t):
    a, b_ = s_('J06')+.75, s_('J06')+2.9; q = sm(t, a, b_); q = q*q*(3-2*q) if False else q; z = math.exp(lerp(0, math.log(.5), q)); f = (1/z-1)/(1/.5-1); return (lerp(J_KAM[0], TUM_KAM[0], f), lerp(J_KAM[1], TUM_KAM[1], f), z)
def L_j(t):
    ac = acil_(t) if t > z_('J05')-2 else 0; L = harman(SABAH_U, GECE_U, gec_(t)*(1-sm(ac, 0, .75))); L = harman(L, s_cd.SICAK, .62*kucul(t)); return harman(L, TUM_L, sm(t, s_('J06')+.8, s_('J06')+2.6))
def sahne(t, S):
    T, Tb, T4 = T0(), T_b(), T_4()
    if t < Tb+.95:
        b = Bez(S); c = j1(b, t); A = b.dizi(); L = MUSA_L; ts = t_sic(); A, g_ = kir_ani(A, t, S); L = harman(L, ORTU_L, .8*g_)
        if t < T+.95:                                                                     # tepeden bakış yana iner: örtü sofranın yüzü olur
            u = sm(t, T, T+.95); D = s_i.sofra_ust(t, S); h, w = D[0].shape[:2]; y0, y1 = lerp(0, 774, u)*S, lerp(1080, 818, u)*S; M = np.float32([[1, 0, 0], [0, (y1-y0)/h, y0]]); K = np.float32([[1, 0, 0]]); m = cv2.warpAffine(np.ones((h, w), np.float32), M, (w, h), flags=cv2.INTER_AREA)[..., None]*(1-sm(u, .86, 1.)); o = []
            alt = [x_.copy() for x_ in A]; dy = int((1-u)*(1080-818)*S)                    # örtünün önü alttan yükselir
            if dy > 0: yy = int(818*S+dy*0)
            for i in range(5): d = cv2.warpAffine(D[i].astype(np.float32), M, (w, h), flags=cv2.INTER_LINEAR); r = alt[i].astype(np.float32)*(1-m)+d*m; o.append(r if i == 1 else np.clip(r, 0, 255).astype(np.uint8))
            return o, harman(s_i.SOFRA_UST, MUSA_L, u), None
        if t < ts: return A, L, None
        # kurbağa sıçrar, suya düşer
        u = ln(t, ts, Tb); cx, cy, cz = c; x0, y0 = W/2+(EX-cx)*cz, H/2+(742-cy)*cz; x, y = lerp(x0, SUYX, u), lerp(y0, SUYY, u)-1000*u*(1-u)
        if t >= Tb: B = j3(t, S); v = t-Tb; R = 60+1900*sm(v, 0, .95)**1.2; m = alan(S, lambda X, Y: np.clip((R-np.hypot(X-SUYX, (Y-SUYY)*1.25)+14*np.sin(np.arctan2(Y-SUYY, X-SUYX)*9+t*5))/8., 0, 1), 2)[..., None]; A = [np.where(m > .5, b_, a_) if i == 1 else (a_*(1-m)+b_*m).astype(np.uint8) for i, (a_, b_) in enumerate(zip(A, B))]; d = alan(S, lambda X, Y: 30*np.exp(-v*1.6)*np.cos((np.hypot(X-SUYX, (Y-SUYY)*1.25)-R)/34.)*np.exp(-((np.hypot(X-SUYX, (Y-SUYY)*1.25)-R)/150.)**2)); A = yuk_ekle(A, d, renk_=.1); L = harman(MUSA_L, BOGAZ_L, sm(v, 0, .8))
        U = Bez(S, saydam=True)
        if t < Tb: b2 = U; kurbaga(b2, x, y, .92*cz*lerp(1, 1.5, math.sin(math.pi*u)), t, 0, math.sin(math.pi*min(1, u*1.1)))
        elif t < Tb+.6: v = (t-Tb)/.6; [U.parca(daire(SUYX+(i-4.5)*46*v*1.6, SUYY-math.sin(math.pi*v)*(120+60*math.sin(i*2.)), 11*(1-v)+3), rgb('cfe6f0'), 'atlas', 80, 8, 8) for i in range(10)]
        return ustune(A, U), L, None
    if t < T4+1.05:
        A = j3(t, S)
        if t < T4: return A, BOGAZ_L, None
        u = ln(t, T4, T4+1.05); B, _ = zemin(S, kam4(t), t, 1., 0., (0, 0, 0), cerceve=False); U = Bez(S, saydam=True); U.save(); kur(U, kam4(t)); U.tasi(960, 260); (j4(U, t), toz_j4(U, t)); U.restore(); m = np.clip(alan(S, lambda X, Y: (u*1.6-.3-(X/1920.))*6+1.3*np.sin(Y*.011+X*.004+t)*.5, 4), 0, 1)[..., None]; C = [np.where(m > .5, b_, a_) if i == 1 else (a_*(1-m)+b_*m).astype(np.uint8) for i, (a_, b_) in enumerate(zip(A, B))]; return ustune(C, U), harman(BOGAZ_L, SABAH_U, sm(u)), None
    A, U = j_sahne(t, S)
    if t < s_('J05')+3.:
        V = Bez(S, saydam=True)
        V.save(); kur(V, kam4(t)); V.tasi(960, 260)
        if t < z_('J05')+2.2: (j4(V, t), toz_j4(V, t))
        if t > z_('J05')-1.7:
            x, y, s = tah(t); sari_uc(V, t) if t > T_uz()+.3 else None; tahtirevan(V, x, y, s, 1, t*4.6, 1., t, .7, rgb('3a4a3c'), uc=MUS if t > t_kaybol()-.15 else None, perde=.5+.3*math.sin(t*2)); V.isik(daire(x, y-250*s, 200*s), (255, 150, 60), .20*gec_(t)*(1-acil_(t)), 60); sari_uc(V, t) if t <= T_uz()+.3 else None
        V.restore(); A = ustune(A, U); A = ustune(A, V); return A, L_j(t), None
    return ustune(A, U), L_j(t), None
kare = kareci(sahne)
def olay():
    O = [(T0(), 'bez_kay', .6, .9), (T_('J04', 'Yakalayıp')-.45, 'coker', .5, .8), (T_('J01', 'ödü')-.6, 'titreme', .6, 2.), (T_('J02', 'Önüne')-.2, 'sahan_kay', .7, .6), (t_kapak()+.05, 'kapak', .8, .5), (t_kapak()+.7, 'kurbaga', .6, .5), (t_lok()+.45, 'cigneme', .5, 1.2), (t_sic(), 'sicrama', .7, .5), (T_b(), 'su_sicrat', .9, .9), (T_b()+.3, 'deniz', .6, 9.), (T_('J03', 'kuşatınca')-.7, 'ordu_yuru', .6, 1.4), (T_('J03', 'gemilerle')+.05, 'su_sicrat', .6, .7), (z_('J04')-.6, 'at_kos', .8, 1.2), (T_('J04', 'yenildi')-.05, 'carpisma', .9, 1.), (T_('J04', 'geldi')-.7, 'at_kos', .8, 1.2), (t_sap()-1.0, 'at_kos', .8, 1.), (t_sap(), 'camur', 1., 1.2), (z_('J05')-1.6, 'tahtirevan', .6, 6.), (T_uz(), 'ruzgar_bez', .8, 2.6), (T_dg()+.1, 'safak', 1., 6.), (T_('J06', 'tahta')-.6, 'taht', .7, .6)]; a = z_('J06')-.2
    return O+[(a+.32*i, 'igne', .5, .2) for i in range(18)]+[(s_('J06')-.1, 'igne', .8, .3), (z_('J08')-.4, 'nal_uzak', .7, 4.)]
__all__ = [n for n in globals() if not n.startswith('__')]
