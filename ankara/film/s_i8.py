"""I08 ve I11: Süleyman'ın sofra örtüsünde işlenmiş anı (altmış esir) ile Amasya'da iki kardeşin sofrası."""
from yardim import *
from saat import YT
import s_h, s_a, s_cd
from s_h import kf, kd, donen
def _i():
    import s_i; return s_i
K_ = lambda s, *a: kel('I08', s, *a)
KETEN, IPLIK = np.array([247, 240, 224], np.float32), np.array([88, 48, 34], np.float32)
def T_ort(): return z_('I08')+1.62                                                         # kamera örtüye iner, anı işlenir
def T_ama(): return s_('I08')+1.55                                                        # ikinci örtü: Amasya
def T_cik(): return s_('I11')+.35
# ---- esirler
_ES8 = (('es0', 'd9b48c', '6a4a2a', 'top', .5, lambda c: (sac(c, rgb('6a4a2a'), .7),)), ('es1', 'e6c4a0', 'a8743a', 'kisa', .6, lambda c: (sac(c, rgb('a8743a'), .5, False), kece_sapka(c, rgb('6a5a48'), False))), ('es2', 'cfa27a', '3a2a20', 'uzun', .35, lambda c: (sac(c, rgb('3a2a20'), .9),)), ('es3', 'ecc8a8', 'b8a890', 'top', .8, lambda c: takke(c, rgb('9a8a70'))), ('es4', 'dcb48e', '7a3a1e', 'sivri', .5, lambda c: (sac(c, rgb('7a3a1e'), .6),)), ('es5', 'e2bc96', '4a3626', 'yok', .5, lambda c: (sac(c, rgb('4a3626'), .4),)))
for i_, (k_, tn, sk, st, bo, bs) in enumerate(_ES8): KIM[k_] = dict(y=dict(sakal=rgb(sk), sakalt=st, sboy=bo, biyik=.9 if st != 'yok' else 0, ten=rgb(tn), en=.90+.03*(i_ % 3), burun=.9+.12*(i_ % 3), goz=1.0, kas=.6, yas=.3, tohum=101+i_), bas=bs, kaf=rgb(('7a6a50', '6a6258', '84705a')[i_ % 3]), kusak=rgb('5a4634'), mat='kece', cap=KEMIK)
KIM['suley8'] = dict(KIM['suleyman'], y=dict(KIM['suleyman']['y'], sboy=.34, biyik=.7, goz=.98, en=1.06))       # yirmisinde
def ipliklestir(D, k):
    """Resmi tek renk ipliğe çevirir: açık yer keten, koyu yer kahverengi iplik. k: 0 renkli, 1 işleme."""
    D = list(D); C = D[0].astype(np.float32); L = (C[..., 0]*.36+C[..., 1]*.48+C[..., 2]*.16)/255.; u = np.clip((L-.13)/.60, 0, 1)[..., None]; u = u*u*(3-2*u); k = k[..., None] if isinstance(k, np.ndarray) else k; C[..., :3] = C[..., :3]*(1-k)+(IPLIK*(1-u)+KETEN*u)*k; D[0] = np.clip(C, 0, 255).astype(np.uint8); return D
def _bez8(b):
    p = dik(-900, -500, 4300, 1500, 0); b.parca(p, rgb('f6efdd'), 'keten', 0, 1, 0, dokuH=.9); [b.kivrim([(x, -480), (x+40*math.sin(i*2.1), 500), (x+70*math.sin(i*3.3), 1480)], 90, 9, p) for i, x in enumerate(range(-800, 4300, 330))]
    for y in (70, 1010): b.dikis(yol([(-880, y), (4280, y)]), IPLIK, 16, 10, 4)
    for i in range(-6, 32): x = i*140; [b.dikis(yol([(x-34, y0+34), (x, y0), (x+34, y0+34)]), IPLIK, 9, 7, 3.4) for y0 in (14, 1036)]
PX0, PX1 = 330, 1590                                                                      # zindan penceresi
def _pen8(e=0): return egri([(PX0-e, 1000+e, 's'), (PX0-e, 420), (PX0+170, 190-e), (960, 128-e), (PX1-170, 190-e), (PX1+e, 420), (PX1+e, 1000+e, 's')])
def _duvar8(b):
    W_ = skia.Op(dik(110, 100, 1810, 1000, 26), _pen8(), skia.PathOp.kDifference_PathOp); b.parca(W_, rgb('c9b48c'), 'keten', 30, 26, 16, dokuH=.5); b.save(); b.kirp(W_); r = _r(801)
    for j in range(10):
        y = 100+92*j; b.dikis(yol([(110, y), (1810, y)]), IPLIK, 13, 8, 3.4); [b.dikis(yol([(x, y), (x+r.uniform(-4, 4), y+92)]), IPLIK, 13, 8, 3.) for x in range(110+75*(j % 2), 1810, 150)]
    b.restore(); b.kordon(_pen8(6), IPLIK, 13, met=0, h=6); b.kordon(dik(110, 100, 1810, 1000, 26), IPLIK, 8, met=0)
OGX, OGY = 1190, 560
def t_dus(i): return K_('yakalanmış')-.12+.045*((i*5) % 9)                                 # parmaklık iner
def t_coz(i): return K_('bırakmış')-.02+.085*((i*4) % 9)                                  # ilmek ilmek çözülür
def parmaklik(b, t):
    X = np.linspace(PX0+66, PX1-66, 9)
    for i, x in enumerate(X):
        a, c = ln(t, t_dus(i), t_dus(i)+.20), t-t_coz(i)
        if a <= 0 or c > 1.3: continue
        ust = 128+230*abs((x-960)/630.)**2.4; tit = 7*math.sin(t*70)*max(0, 1-(t-t_dus(i)-.2)/.3)*(a >= 1); d = 0 if c < .0 else 560*c*c+40*c; w = (0 if c < 0 else 46*min(1, c*2)); y1 = lerp(ust, 1010, a*a)
        P = [(x+tit*.3, ust+d), (x+w*math.sin(t*7+i)+tit, lerp(ust, y1, .35)+d), (x-w*math.sin(t*7+i+1), lerp(ust, y1, .7)+d), (x+tit*.3, y1+d)]; b.save(); b.kirp(_pen8()); b.kat(1-sm(c, .7, 1.25)) if c > .7 else None; b.kordon(egri(P, False), IPLIK, 25, met=0, h=96); b.dikis(egri(P, False), rgb('b08a62'), 12, 12, 4); (b.restore() if c > .7 else None)
        if a < 1: igne(b, x, y1+150, 210, math.pi, 13, (150, 140, 130), h=110)
        if a >= 1 and c < .25: b.save(); b.tasi(x, 330+30*(i % 2)); b.olc(1+1.6*max(0, c)*4); b.parca(egri([(-20, 0), (0, -17), (20, 0), (0, 17)]), kar(IPLIK, FIL, .16), 'iplik', 112, 9, 9); b.restore()
        b.restore()
def esirler(b, t):
    """Arka sıralar: önce koşarlar, sonra parmaklığın ardında dururlar."""
    q = sm(t, K_('yakalanmış')-.10, K_('yakalanmış')+.12); ko = sm(t, K_('Altmış')-.55, K_('Altmış')-.1); ks = K_('Altmış')-.6
    if q < 1 and ko > 0:
        b.save(); b.kat(1-q)
        for i in range(18):
            s = (.50, .62, .78)[i % 3]; y = (640, 760, 930)[i % 3]; v = 640*(.7+.5*s); x = -430-(i//3)*300-(0, 150, 60)[i % 3]-90*math.sin(i*4.1)+v*(t-ks)*1.55; f = t*13+i*1.7
            if -300 < x < 2300: boydan(b, f'es{(i*5+i//3) % 6}', x, y-10*abs(math.sin(f)), s, 1, ifade=dict(bak=(.8, 0), kas=.9, agiz=.25), faz=f, yur=1.25, egil=.10, kol1=((-40, 60), (-14-34*math.sin(f), 92)), kol2=((44, 58), (84+30*math.sin(f), 40)), t=t)
        b.restore()
    if q > 0:
        b.save(); b.kat(q) if q < 1 else None; b.kirp(_pen8()); b.parca(_pen8(-4), rgb('3a2a26'), 'bez', 8, 60, -20, ton=(0, 1000, 0, 200, rgb('1c1416'))); um = sm(t, K_('padişahın'), K_('oğlu')+.4); br = sm(t, K_('bırakmış'), K_('bırakmış')+.8)
        G = [(PX0+80+118*i, 380+22*(i % 2), .40) for i in range(11)]+[(PX0+40+148*i, 500+18*(i % 2), .52) for i in range(9)]
        for i, (x, y, s) in enumerate(G): yarim(b, f'es{(i*7+i//3) % 6}', x+3*math.sin(t*.9+i), y+4*math.sin(t*1.1+i*1.7)-14*br*abs(math.sin(t*6+i)), s, 1 if i % 3 else -1, .05*math.sin(i*2.3), uz=900, bak=(.35*math.sin(i*3.1), lerp(.5, -.05, um)), goz=lerp(.55, 1.05, um)*kirp_goz(t, 404.+.31*i % 3), cat=0, kas=lerp(.5, .9, um), gul=2.4*br, agiz=.25*br*(i % 3 == 0))
        for i, x in enumerate((470, 760, 1470)): yarim(b, ('es2', 'es1', 'es4')[i], x+3*math.sin(t*.8+i*2), 612+(i % 2)*26+4*math.sin(t*1.2+i)-10*br, .80, 1 if i < 2 else -1, .04*math.sin(i*2.+1), uz=560, bak=(lerp(.1, .8 if i < 2 else -.8, um), lerp(.65, -.05, um)), goz=lerp(.6, 1.05, um)*kirp_goz(t, 404.4+.5*i, 406.8+.3*i), kas=lerp(.7, 1., um), gul=2.6*br, agiz=.0)
        b.restore()
def centik(b, t):
    """Dokuz çentik: dokuz ay."""
    for i in range(9):
        a = K_('dokuz')-.05+.115*i; u = ln(t, a, a+.13)
        if u > 0: x, y = 1642+30*(i % 5), 400+120*(i//5); b.kordon(yol([(x, y), (x+3, y+78*u)]), IPLIK, 11, met=0, h=7)
def sul_x(t): return kf(t, (K_('Bir'), 1900), (K_('oğlu')+.1, 2310), (K_('istemiş')+.35, 2310), (K_('bırakmış')+.95, 1960))
def baba(b, t):
    """Bayram günü: baba sedirde, üstte fenerler."""
    for k, (x0, x1) in enumerate(((1880, 2700), (2700, 3520))):
        Q = [(x0+(x1-x0)*u, 150+170*u*(1-u)*2+8*math.sin(t*1.7+u*5+k)) for u in np.linspace(0, 1, 15)]; b.ip(egri(Q, False), IPLIK, 7, 1., 6.)
        for j in range(1, 14, 2):
            x, y = Q[j]
            if j % 4 == 1: fener(b, x, y+4, 1.25, .0)
            else: b.parca(egri([(x-32, y, 's'), (x+32, y, 's'), (x+6*math.sin(t*3+j), y+72, 's')]), rgb('8a5a34'), 'atlas', 20, 10, 6)
    taht(b, 2960, 1010, 1.55, col=rgb('a07a50'), h=16); p = sm(t, K_('istemiş')+.15, K_('istemiş')+.6); o = sm(t, K_('Babası')-.05, K_('Babası')+.3); nd = math.sin(math.pi*ln(t, K_('Babası')+.05, K_('Babası')+.55))
    X, Y = 2940, 450+3*math.sin(t*1.4)+16*nd; yarim(b, 'bayezid', X, Y, 1.0, -1, .03+.10*nd, uz=600, bak=(.85, lerp(.15, .0, p)), goz=.92*kirp_goz(t, 407.1, 409.2), kas=.25+.3*p, cat=.35*(1-o), gul=.55*o, agiz=konus(t, K_('Babası')+.25, K_('bırakmış')+.3))
    kol(b, [(X-150, Y+190), (X-lerp(190, 280, o), Y+lerp(330, 250, o)), (X-lerp(90, 420, o), Y+lerp(330, 150, o))], 112, 70, KIM['bayezid']['kaf'], h=80, ten=KIM['bayezid']['y']['ten'], els=2.4, tut=False, a=lerp(.2, 3.3, o))
def oglum(b, t):
    """Süleyman: tek renkli kişi. Eğilir, parmaklığı gösterir, sonra dönüp bakar."""
    x = sul_x(t); eg = sm(t, K_('gidip')-.10, K_('gidip')+.25)*(1-sm(t, K_('onları')-.05, K_('onları')+.3)); el_ = sm(t, K_('onları')+.0, K_('istemiş'))*(1-sm(t, K_('bırakmış')-.1, K_('bırakmış')+.3)); yr = abs(sul_x(t+.05)-sul_x(t-.05))/.1/300.; y = 470-9*abs(math.sin(t*7.5))*min(1, yr)+78*eg; yon = donen(t, (0, 1), (K_('bırakmış')+.05, -1)); son = sm(t, s_('I08')+.1, s_('I08')+.6)
    if t < K_('Bir')-.3: return
    b.save(); b.tasi(x, y); b.don(.20*eg); b.tasi(-x, -y)
    gb = lerp(.8, -.75, sm(t, K_('onları')+.1, K_('istemiş')-.1)*(1-sm(t, K_('istemiş')+.2, K_('istemiş')+.5))); yarim(b, 'suley8', x, y, .92, yon, -.03*(1-eg)+.10*eg, uz=640, bak=(gb, .55*eg), goz=lerp(1., .5, eg)*kirp_goz(t, 406.9, 410.6, s_('I08')+.9), kas=.6*(1-son)+.15, cat=-.35*(1-son), gul=.3+.55*son, agiz=konus(t, K_('onları')-.1, K_('istemiş')+.4))
    SK, tn = KIM['suley8']['kaf'], KIM['suley8']['y']['ten']; yy = 1 if yon > 0 else -1
    kol(b, [(x-yy*140, y+190), (x-yy*lerp(150, 300, el_), y+lerp(350, 260, el_)), (x-yy*lerp(-10, 470, el_), y+lerp(300, 170, el_))], 104, 62, SK, h=84, ten=tn, els=2.2, tut=False, a=lerp(-.4, 3.25, el_) if yy > 0 else lerp(3.6, -.1, el_)); b.restore()
def oglan8(b, t):
    um, br = sm(t, K_('padişahın'), K_('oğlu')+.4), sm(t, K_('bırakmış'), K_('bırakmış')+.8); T = T_ort(); g = sm(t, T+.15, T+.8); ya = sm(t, K_('kaçmış')-.2, K_('kaçmış')+.1)*(1-sm(t, K_('yakalanmış')+.1, K_('yakalanmış')+.5)); zi = sm(t, K_('dokuz')-.1, K_('dokuz')+.4)*(1-um)
    b.save(); b.kat(g) if g < 1 else None; (b.kirp(_pen8()) if t > K_('yakalanmış')+.1 else None)
    yarim(b, 'oglan', OGX, OGY+4*math.sin(t*1.3)+16*zi-12*br, .92, 1, .03*math.sin(t*.9)+.05*zi, uz=620, bak=(lerp(lerp(0., -.8, ya), .85, um), lerp(.0, .7, zi)), goz=lerp(1.06, .62, zi)*kirp_goz(t, 400.2, 403.3, 408.8, s_('I08')+1.2), kas=.4+.6*max(ya, um)+.2*zi, gul=3.2*br-.3*zi, agiz=.35*ya*(1-br))
    tn = KIM['oglan']['y']['ten']; q = sm(t, K_('dokuz')-.3, K_('dokuz')+.2)*(1-sm(t, K_('bırakmış')+.1, K_('bırakmış')+.5)); b.restore()
    if g < 1: pass
    return q, tn
def eller8(b, q, tn, t):
    if q > .02: b.save(); b.kirp(_pen8()); X = np.linspace(PX0+66, PX1-66, 9); [b.parca(egri([(x-34, y-30+260*(1-q)), (x+30, y-34+260*(1-q)), (x+38, y+18+260*(1-q)), (x+4, y+34+260*(1-q)), (x-36, y+24+260*(1-q))]), tn, 'ten', 118, 18, 13) or [b.ip(egri([(x-28+4*k, y-14+13*k+260*(1-q)), (x+2, y-18+13*k+260*(1-q)), (x+30, y-14+13*k+260*(1-q))], False), kar(tn, IPLIK, .5), 3, .8, 121) for k in range(3)] for x, y in ((X[5], 870), (X[7], 850))]; b.restore()
def i8(t, S):
    T = T_ort(); c8 = K_('bırakmış'); so = s_('I08'); cx, cy, cz = kf(t, (T-.2, (OGX-90, 560, 1.34)), (K_('Altmış')-.4, (OGX-60, 560, 1.38)), (K_('kaçmış')+.2, (960, 556, 1.0)), (K_('yatmışlar')+.5, (1000, 560, 1.07)), (K_('padişahın')-.05, (2420, 540, 1.10)), (K_('onları'), (2540, 535, 1.20)), (K_('Babası')+.1, (2620, 535, 1.24)), (c8+.45, (1590, 545, .98)), (so+1.5, (1560, 545, 1.24))); vu = sum(max(0, 1-abs(t-t_dus(i)-.22)/.10) for i in range(9)); cy += 5*vu*math.sin(t*80)
    b = Bez(S); b.save(); kamera(b, cx, cy, cz); bolge(b, 'bez8', _bez8, -900, -500, 4300, 1500, .6)
    if cx-960/cz < 1900: dv = sm(t, K_('yakalanmış')-.2, K_('yakalanmış')+.1); (esirler(b, t), bolge(b, 'duvar8', _duvar8, 80, 70, 1840, 1030, 1., dv) if dv > 0 else None, centik(b, t))
    if cx+960/cz > 1850: baba(b, t)
    b.restore(); ren = sm(t, c8+.1, so+1.1); k = 1.
    if ren > 0: ox, oy = 960+(1960-cx)*cz, 540+(500-cy)*cz; R = 2300*ren**1.4; k = alan(S, lambda X, Y: np.clip((np.hypot(X-ox, Y-oy)-R)/260.+.5, 0, 1)*(X < 1e9)); k = np.clip(k+ (0 if cx < 2300 else 1), 0, 1)
    A = ipliklestir(b.dizi(), k); U = Bez(S, saydam=True); U.save(); kamera(U, cx, cy, cz); q, tn = oglan8(U, t)
    if cx-960/cz < 1700: parmaklik(U, t); eller8(U, q, tn, t)
    oglum(U, t); U.restore(); return ustune(A, U), ORTU_L
ORTU_L = isik_((-.44, -.70, .56), (1.22, 1.06, .84), (.38, .34, .34), (.12, .09, .06), [], (900, 200, 1700, ((255, 240, 206), (238, 204, 156), (170, 130, 110)), (0, .5, 1), .25), 1.0, ruz=.30, parla=.35)
def is_u(t): return sm(t, T_ort()-.05, T_ort()+.42)
# ---- I11: Amasya, her akşam aynı sofra
AT = lambda s: kel('I11', s)
AMA_L = isik_((-.20, -.74, .60), (1.30, 1.00, .66), (.34, .30, .32), (.16, .10, .05), [(960, 250, 300, 760, (.62, .40, .16))], (960, 300, 1500, ((255, 220, 150), (240, 160, 90), (90, 50, 60)), (0, .4, 1), .55), 1.04, ruz=.25, parla=.55)
def _pen11(e=0): return egri([(800-e, 470+e, 's'), (800-e, 210), (960, 90-e), (1120+e, 210), (1120+e, 470+e, 's')])
def _oda11(b):
    W_ = skia.Op(tum(), _pen11(), skia.PathOp.kDifference_PathOp); b.parca(W_, rgb('2f5f5c'), 'kadife', 10, 40, 16); b.save(); b.kirp(W_)
    for i in range(9): x = 60+225*i; q = egri([(x-70, 120, 's'), (x, 60), (x+70, 120, 's'), (x+70, 640, 's'), (x-70, 640, 's')]); (b.parca(q, rgb('356b66'), 'kadife', 16, 14, 7), b.dikis(q, rgb('d9b56a'), 12, 9, 3.4), gunes_(b, x, 330, 34, rgb('d9a441'), rgb('7a2a34'), 12, 22)) if abs(x-960) > 200 else None
    b.restore(); b.kordon(_pen11(10), ALTIN, 13, h=6); b.parca(dik(760, 474, 1160, 512, 5), rgb('7a4a26'), 'iplik', 26, 10, 8)
    for z, C in ((230, ('a8323a', '27507a', 'd9a441')), (1690, ('3f7a4c', 'c98a3a', 'a8323a'))):
        b.parca(dik(z-150, 520, z+150, 544, 4), rgb('7a4a26'), 'iplik', 26, 8, 7)
        for j, c in enumerate(C): x = z-96+96*j; b.parca(egri([(x-34, 520, 's'), (x-40, 470), (x-16, 432), (x-12, 408, 's'), (x+12, 408, 's'), (x+16, 432), (x+40, 470), (x+34, 520, 's')]), rgb(c), 'atlas', 30, 20, 14); b.kordon(egri([(x-34, 480), (x, 490), (x+34, 480)], False), ALTIN, 5)
    p = dik(-60, 700, 1980, 1200, 0); b.parca(p, rgb('7a2a30'), 'kece', 18, 20, 8); b.kordon(yol([(-60, 702), (1980, 702)]), ALTIN, 8, met=.4)
def yil(t): return lerp(0, 6, ln(t, AT('Altı')-.35, AT('Belki')+1.35))                       # altı kış geçer
def disari11(b, t):
    """Pencere: aynı ağaç, altı kış."""
    y = yil(t); kis = .5-.5*math.cos(2*math.pi*y) if y < 6 else 0.; g = sm(y % 1, .5, 1.); gece = .5; b.parca(dik(780, 60, 1140, 500), kar(kar(rgb('f0a45c'), rgb('5a5f98'), .45+.35*kis), rgb('f6c87a'), .25*(1-kis)), 'atlas', 1, 1, 0, ton=(0, 470, 0, 90, kar(rgb('6a5a94'), rgb('3a4478'), kis)))
    b.parca(egri([(780, 380, 's'), (860, 300), (930, 340), (1010, 262), (1090, 330), (1140, 300, 's'), (1140, 500, 's'), (780, 500, 's')]), kar(rgb('7a6a8a'), rgb('c4cbe0'), kis), 'kece', 5, 24, 12); b.parca(egri([(780, 430, 's'), (960, 404), (1140, 430, 's'), (1140, 500, 's'), (780, 500, 's')]), kar(rgb('7f9a4e'), rgb('eef1f8'), kis), 'kece', 9, 20, 10)
    agac(b, 1010, 440, .62, kar(kar(rgb('6f9a48'), rgb('d9843a'), sm(y % 1, .12, .40)*(1-sm(y % 1, .84, 1.))*(y < 6)), rgb('eef1f8'), sm(kis, .55, .95)), 4, t)
def ekmek(b, x, y, s, a=0., parca_=0):
    """0 bütün, 1 büyük parça, 2 küçük parça."""
    b.save(); b.tasi(x, y); b.don(a); b.olc(s); P = {0: [(-104, 6), (-80, -40), (0, -62), (80, -40), (104, 6), (60, 28), (-60, 28)], 1: [(104, 6), (80, -40), (0, -62), (-34, -54, 's'), (-22, -26, 's'), (-38, -8, 's'), (-24, 26, 's'), (60, 28)], 2: [(-36, -54, 's'), (-80, -40), (-104, 6), (-60, 28), (-26, 28, 's'), (-42, -8, 's'), (-24, -26, 's')]}[parca_]; q = egri(P); b.parca(q, rgb('d9a05a'), 'kece', 92, 34, 24, ton=(0, 28, 0, -62, rgb('eec07a')))
    if parca_: b.kordon(yol([(-34, -54), (-22, -26), (-38, -8), (-24, 26)] if parca_ == 1 else [(-36, -54), (-24, -26), (-42, -8), (-26, 28)]), rgb('fbeccb'), 13, met=0, h=5)
    b.save(); b.kirp(q); [b.dikis(egri([(-70+34*k, 20), (-60+36*k, -20), (-40+34*k, -60)], False), rgb('b0743a'), 11, 7, 3.4) for k in range(5)]; b.restore(); b.restore()
def br_(t): return sm(t, AT('akşam')+.60, AT('akşam')+1.05)                                     # Mehmed ekmeği bırakır, Musa kendine çeker
def i11(t, S):
    s_i = _i(); T = T_ama(); so = s_('I11'); cx, cy, cz = kf(t, (T-.1, (960, 960, 3.3)), (T+.35, (960, 940, 2.9)), (T+1.75, (960, 540, 1.05)), (AT('Belki'), (960, 545, 1.12)), (AT('akşam')+.2, (985, 580, 1.42)), (so+.3, (985, 575, 1.46)), (so+1.6, (985, 575, 1.50)))
    b = Bez(S); b.save(); kamera(b, cx, cy, cz)
    if cy-540/cz < 520: b.save(); b.kirp(_pen11(3)); disari11(b, t); b.restore()
    bas(b, 'oda11', _oda11, 1.3, pay=60); [(b.ip(yol([(x, -20), (x+4*math.sin(t*1.2+x), 60)]), ALTIN, 5, 1., 6.), fener(b, x+4*math.sin(t*1.2+x), 62, 1.7, .85+.08*math.sin(t*7+x))) for x in (560, 1360)]
    ka, ve, gu = sm(t, AT('Belki')-.1, AT('Belki')+.35), sm(t, AT('akşam')-.05, AT('akşam')+.55), sm(t, AT('akşam')+.55, so-.25); uz = 1-sm(t, AT('Mehmed')-.1, AT('Mehmed')+.5)         # Musa'nın başı önde; ağabeyi seslenince kalkar
    so_ = sm(t, AT('yanında'), AT('yanında')+.3)*(1-sm(t, AT('Altı'), AT('Altı')+.4)); [s_i.minder_ot(b, x, 812, 250, c) for x, c in ((560, rgb('2f6a3c')), (1380, rgb('b07a24')))]
    kc = 0. if YT[0] is None else sm(YT[0], ykel('I11', 'tepeden')-.1, ykel('I11', 'tepeden')+.4); gu *= 1-.85*kc
    yarim(b, 'mehmed', 580, 468+3*math.sin(t*1.5)+6*kc, .90, 1, .03*math.sin(t*1.1)+.03+.05*kc, uz=480, bak=(lerp(.85, .15, kc), lerp(lerp(.05, .5, ka*(1-ve)), .95, kc)), goz=kirp_goz(t, T+2., 418.4, 421.5), kas=.35+.3*so_, gul=.9+1.4*gu, agiz=0.)
    yarim(b, 'musa', 1370, 478+3*math.sin(t*1.3+1)+22*uz, .88, -1, .02*math.sin(t*.9)+.14*uz, uz=480, bak=(lerp(lerp(.85, .5, uz), -.35, kc), lerp(lerp(lerp(.05, .55, ve*(1-gu)), .95, uz), .9, kc)), goz=lerp(1., .5, uz)*kirp_goz(t, 417.3, 420.0), kas=.5, cat=lerp(-.25, -.5, uz), gul=2.8*gu-.5*uz+.3)
    if YT[0] is not None:                                                                  # söz edilmeyen: aralarında İsa'nın teyelli boş yeri
        import beyler_; u = sm(YT[0], ykel('I11', "ne İsa'dan")-.25, ykel('I11', "ne İsa'dan")+.55); beyler_.bos_yer(b, 978, 520, .66, u, col=kar(ISA, FIL, .45), kal=1.05)
    s_i.sofra_yan(b, 250, 1690, 800, t=t); s_i.sahan(b, 1010, 776, 84, 0); s_i.sahan(b, 1620, 776, 50, 2); s_i.sahan(b, 322, 776, 52, 1)
    ME, MU = KIM['mehmed'], KIM['musa']; tM, tU = ME['y']['ten'], MU['y']['ten']; bo = sm(t, AT('Belki')+.45, AT('Belki')+.80); EX, EY = 790, lerp(744, 672, ka); tit = 3*math.sin(t*40)*(ka > .9)*(bo < .05)
    bx, by = lerp(EX+26*bo, 1196 if YT[0] is None else 1086+110*br_(t), ve), lerp(EY, 706, ve)-70*math.sin(math.pi*ve)*.8-24*gu; kx_, ky_ = EX-34*bo-96*ve, EY+52*ve+6*bo; al = sm(t, AT('akşam')+.10, AT('akşam')+.55); br = br_(t)       # al: Musa uzanır; br: Mehmed bırakır
    uk_ = lambda h: kol(b, [(1500, 670), (1540, 812), (lerp(1430, 1330 if YT[0] is None else bx+108, al), lerp(778, by+(44 if YT[0] is None else 24), al))], 86, 52, MU['kaf'], h=h, ten=tU, els=1.9, tut=False, a=3.2)
    if YT[0] is None or br <= 0: uk_(98)
    def uz_(h):                                                                            # öndeki kol: ekmeğe uzanır, ekmek gelince sofraya döner
        if YT[0] is None: return kol(b, [(1270, 670), (1256, 806), (lerp(1310, bx+40, al), lerp(780, by+40, al))], 86, 52, MU['kaf'], h=h, ten=tU, els=1.9, tut=False, a=3.4)
        a_ = al*(1-br); kol(b, [(1270, 670), (lerp(1256, 1318, br), 806), (lerp(lerp(1310, 1196, br), bx+46, a_), lerp(lerp(780, 790, br), by+20, a_))], 86, 52, MU['kaf'], h=h, ten=tU, els=1.9, tut=False, a=3.3)
    if bo <= 0: ekmek(b, EX, EY, 1.25, tit*.006)
    else: ekmek(b, kx_, ky_, 1.25, -.22*bo, 2); ekmek(b, bx, by, 1.25, .16*bo*(1-ve), 1)
    if YT[0] is not None and br > 0: uk_(118)                                              # ekmek göğse gelince arkadaki el onu önden tutar
    e2 = (lerp(lerp(lerp(880, 872, ka), bx+34, bo), 900, br), lerp(lerp(lerp(776, 712, ka), by+36, bo), 772, br)); kol(b, [(700, 660), (lerp(lerp(790, 940, ve), 800, br), lerp(lerp(806, 800, ve), 812, br)), e2], 88, 54, ME['kaf'], h=130, ten=tM, els=2.0, tut=False, a=-.25)
    kol(b, [(440, 660), (476, 806), (kx_-92, ky_+34)], 88, 54, ME['kaf'], h=130, ten=tM, els=2.0, tut=False, a=-.35); uz_(132)
    if YT[0] is None: [adlik(b, ad, x, 912, c, sm(t, a, a+.5)*(1-sm(t, AT('Altı')-.3, AT('Altı')+.1)), 46) for ad, x, c, a in (('Musa', 1370, MUS, AT('Musa')-.1), ('Mehmed', 580, MEH, AT('Mehmed')-.1))]
    else: q0 = y0('I11'); [adlik(b, ad, x, 330, c, sm(YT[0], q0+a, q0+a+.5)*(1-sm(YT[0], ykel('I11', 'Belki')-.6, ykel('I11', 'Belki')-.1)), 54) for ad, x, c, a in (('Mehmed', 318, MEH, .75), ('Musa', 1640, MUS, 1.15))]
    b.restore(); return b, AMA_L
def sahne8(t, S):
    """I08 başından I11 sonuna: (dizi, ışık)."""
    T = T_ama()
    if t < T: return i8(t, S)
    B, L = i11(t, S)
    if t < T+.5: A, L0 = i8(t, S); u = sm(t, T, T+.5); B = B.dizi(); return [np.where(u > .5, p, k) if i == 1 else (k*(1-u)+p*u+.5).astype(np.uint8) for i, (p, k) in enumerate(zip(B, A))], harman(L0, L, u)
    return B, L
def olay8():
    O = [(T_ort()-.35, 'bez_oksa', .5, .9), (K_('Altmış')-.4, 'ayak_kosu', .7, 1.9)]+[(t_dus(i)+.18, 'igne', .8, .25) for i in range(0, 9, 2)]+[(K_('dokuz')-.05+.115*i, 'igne_hizli', .35, .12) for i in range(9)]+[(t_coz(i), 'kumas_coker', .5, .6) for i in range(0, 9, 2)]+[(AT('Belki')+.18, 'ekmek', .7, .4), (T_ama()+.8, 'tabak', .4, .3), (T_cik(), 'yelken', .8, 1.2)]; return O
__all__ = ['sahne8', 'olay8', 'T_ort', 'T_ama', 'T_cik', 'is_u', 'i11']
