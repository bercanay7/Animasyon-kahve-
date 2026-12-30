"""I13: Karaman beyinin kapısı, gece. Kapı aralanır, fener misafirin yüzüne kalkar (K02'nin aynası). Sonra aynı fener sofranın ortasında."""
from ortak import *
from s_h import kf
from s_e1 import gen
KF = lambda s, son=False: ykel('I13', s, son)
def T0(): return KF('Karaman')-.45
def T_vu(): return KF('kapısını')+.02                                                       # kapıyı vurur
def T_ac(): return KF('çaldı')+.42                                                      # kapı aralanır
def T_fe(): return KF("Osmanlı'nın")+.25                                                         # fener kalkar
def T_ic(): return KF('sofrasına', True)+.10                                                          # kapıdan içeri
GR = rgb('5d6478'); AYX, AYY = 262, 128
def _duvar_(b):
    gok(b, 300, -400, rgb('26315c'), rgb('56629a'), 30, None, 14, tohum=77, ton=.05); yildizlar(b, 40, 77, 260); r = _r(771); b.save(); b.kirp(skia.Op(dik(-200, 268, 2160, 1300), dik(930, -200, 2160, 1300), skia.PathOp.kUnion_PathOp)); b.parca(tum(), GR, 'keten', 6, 1, 0, dokuH=.5)
    for j in range(-1, 9):
        x = -200+r.uniform(-60, 0)
        while x < 2160: w = r.uniform(150, 260); b.parca(dik(x+5, 130*j+6, x+w-5, 130*j+124, 14), kar(rgb('6a7288'), rgb('4c5268'), r.random()), 'keten', 8, 14, 9, dokuH=.45); x += w
    b.restore(); b.parca(dik(-220, 244, 946, 276, 6), rgb('a4563e'), 'kece', 26, 12, 8); b.parca(dik(918, -200, 946, 276, 4), rgb('4c5268'), 'keten', 20, 10, 6); P = egri([(1010, 1200, 's'), (1010, 420), (1060, 210), (1290, 60, 's'), (1520, 210), (1570, 420), (1570, 1200, 's')]); b.parca(P, rgb('8a7f78'), 'keten', 30, 26, 16, dokuH=.4)
    for i in range(13): a = math.pi*(1+i/12.); x, y = 1290+262*math.cos(a), 360+262*math.sin(a)*1.06; b.save(); b.tasi(x, y); b.don(a+math.pi/2); b.parca(dik(-26, -36, 26, 36, 6), (rgb('a4563e'), rgb('b9a68c'))[i % 2], 'keten', 40, 9, 8); b.restore()
ARA_ = egri([(1060, 1200, 's'), (1060, 430), (1100, 250), (1290, 120, 's'), (1480, 250), (1520, 430), (1520, 1200, 's')])
def T_gz(): return KF('gözü')-1.05                                              # duvara düşen kızıl elin gölgesi
def golge_el(b, t):
    """Haritada yolu kapatan elin gölgesi: ayı örter, duvardan kapıya uzanır."""
    u = sm(t, T_gz(), T_gz()+.95)
    if u <= .01: return
    x, y = lerp(-420, 800, u), lerp(-60, 322, u)+7*math.sin(t*1.6); a = .66*sm(u, 0, .25)
    for c in b.k: c.saveLayer(None, skia.Paint(Alphaf=a, ColorFilter=skia.ColorFilters.Blend(skia.ColorSetRGB(58, 8, 22), skia.BlendMode.kSrcIn), ImageFilter=skia.ImageFilters.Blur(5*b.S, 5*b.S)) if c is b.C else skia.Paint(Alphaf=0.))
    K = KIM['suleyman']; kol(b, [(x-1250, y-520), (x-620, y-250), (x-60, y-24)], 270, 150, K['kaf'], h=40, ten=K['y']['ten'], els=5.6, a=.36, tut=False); b.restore()
def _iceri(b):
    b.parca(tum(), rgb('8c3a2c'), 'kadife', 0, 1, 0); [b.parca(dik(x, -20, x+46, 1100), rgb('a2492f'), 'atlas', 6, 12, 7) for x in range(1030, 1560, 92)]; b.parca(dik(900, 760, 1700, 1200), rgb('5a2a22'), 'kece', 12, 10, 6); b.kordon(yol([(900, 760), (1700, 760)]), ALTIN, 9)
def kapi_(b, z):
    """Tek kanat: soldan menteşeli, açıldıkça daralır."""
    w = 460*max(.06, 1-z); p = egri([(1060, 1200, 's'), (1060, 430), (1060+w*.09, 250), (1060+w*.5, 120, 's'), (1060+w*.91, 250), (1060+w, 430), (1060+w, 1200, 's')]); b.parca(p, rgb('6e4526'), 'iplik', 54, 20, 14, aci=1.57); b.save(); b.kirp(p); [b.dikis(yol([(1060+w*k/5, 100), (1060+w*k/5, 1200)]), rgb('3c2212'), 40, 6, 5) for k in range(1, 5)]; [b.parca(dik(1050, y, 1070+w, y+40, 4), rgb('3f3a42'), 'atlas', 66, 8, 8) for y in (380, 860)]; [b.parca(daire(1060+w*(k+.5)/6, y+20, 9), ALTIN, 'sirma', 78, 6, 6) for y in (380, 860) for k in range(6)]; b.restore(); b.kordon(daire(1060+w*.82, 660, 30*max(.2, 1-z), 34), rgb('c9a24e'), 9, h=16)
def acilan(v):
    """Bey eşikten çıkarken önünü açan pay: kemerin ağzı iki yana genişler, kaftanı bir karede taşmaz."""
    p = skia.Path(); p.addPath(ARA_); d = 900*v; p.addRect(skia.Rect.MakeLTRB(1078-d, 430-600*v, 1500+d, 1400)); p.setFillType(skia.PathFillType.kWinding); return p
def kapi(b, t):
    a, c, k = T_vu(), T_ac(), T_fe(); z = sm(t, c+.10, c+.85); f = sm(t, c+.45, k+.1); T = T0(); b.save(); cx, cy, cz = kf(t, (T, (930, 540, 1.06)), (c, (930, 545, 1.12)), (k+.15, (890, 535, 1.24)), (T_ic(), (900, 535, 1.30))); kamera(b, cx, cy, cz); bas(b, 'fduvar', _duvar_, 1.2, pay=170); ay = sm(t, T+.92, T+1.12)
    if ay > 0: b.isik(daire(AYX, AYY, 120), (170, 184, 240), .30*ay, 40); b.kat(ay); b.parca(daire(AYX, AYY, 60), rgb('dfe2ea'), 'atlas', 14, 14, 10, ton=('r', AYX-18, AYY-20, 100, rgb('a9b0c0'))); b.restore()
    b.save(); b.kirp(ARA_); bas(b, 'ficeri', _iceri, 1.); b.isik(daire(1300, 520, 330), (255, 170, 80), .34*z, 120); b.restore()
    golge_el(b, t); gz = sm(t, T_gz()+.35, T_gz()+.70)
    # bey: kapının içinden çıkar, feneri kaldırır
    by = lerp(1420, 1270, sm(t, c+.2, c+1.0)); ta = sm(t, k+.15, k+.6)
    if z > .05: b.save(); (b.kirp(acilan(sm(t, c+.35, c+.95))) if t < c+.95 else None); yarim(b, 'karaman', by, 470+4*math.sin(t*1.5), .98, -1, .03-.05*ta, uz=900, bak=(.72, .05-.62*gz), kas=.15+.7*ta, cat=.45*(1-ta)+.30*ta*(1-gz)-.4*gz, goz=(.92+.22*ta+.12*gz)*kirp_goz(t, k+.95), gul=.7*ta*(1-gz)); b.restore()
    kapi_(b, z)
    b.save(); b.kirp(dik(-200, -200, 1010, 1300)); b.restore()
    # Musa ve atı
    at(b, 60, 1190, 1.9, 1, .3, col=DORU, yele=SIYAH, dizgin=KIREM, boyun=.10+.03*math.sin(t*1.3), bas=.04*math.sin(t*1.9), kulak=.5*max(0, math.sin(t*2.3)), t=t, eyer=False)
    vur = max(0, math.sin((t-a+.05)*8.5))*(a-.05 < t < c+.05); yh = sm(t, a-.6, a-.1)*(1-sm(t, c+.15, c+.7)); kis = sm(t, k-.1, k+.2)*(1-sm(t, k+.5, k+.9)); yarim(b, 'musa', 610, 500+3*math.sin(t*1.7), 1.02, 1, .02+.02*kis, uz=900, bak=(lerp(.75, .30, gz), -.02+.1*kis-.66*gz), kas=.2+.2*f+.4*gz, cat=.35*(1-ta)-.3*gz, goz=(.98-.38*kis+.14*gz)*kirp_goz(t, T+1.2, c+.3), gul=.8*sm(t, k+.8, k+1.2)*(1-gz))
    if yh > .01: kol(b, [(700, 760), (840, 930), (lerp(900, 985, yh)+34*vur, lerp(1150, 640, yh))], 118, 78, KIM['musa']['kaf'], h=120, ten=KIM['musa']['y']['ten'], els=2.3, a=-.25, tut=True)
    lx, ly = fen(t); sl = 5*math.sin(t*2.1)
    if f > .002: b.kat(sm(f, 0, .16)); kol(b, [(by-120, 760), (by-190, lerp(1080, 900, sm(f, 0, .5))), (lx+42, ly-176)], 116, 76, KIM['karaman']['kaf'], h=118, ten=KIM['karaman']['y']['ten'], els=2.2, a=math.pi+.15, tut=True); b.restore(); b.save(); b.tasi(lx+18, ly-190); b.don(.012*sl); fener(b, 0, 40, 2.1, 1.); b.restore(); b.isik(daire(lx+18, ly-60, 210), (255, 176, 84), .30*f, 80)
    b.restore(); return cx, cy, cz, lx+18, ly-70, f
def fen(t):
    c, k = T_ac(), T_fe(); u = sm(t, k-.25, k+.35); return lerp(lerp(1330, 1120, sm(t, c+.4, k-.1)), 936, u), lerp(1010, 660, u)+560*(1-sm(t, c+.45, c+1.05))
def _oda2(b): _oda(b, False)                                                               # tabaksız: önünde duran başın ardında hale gibi okunmasın
def _oda(b, tabak=True):
    b.parca(tum(), rgb('7d3328'), 'kadife', 0, 1, 0); [b.parca(dik(x, -40, x+70, 640), rgb('93432f'), 'atlas', 6, 14, 8) for x in range(-60, 2000, 140)]; b.kordon(yol([(-60, 640), (1980, 640)]), ALTIN, 10); b.parca(dik(-60, 640, 1980, 1200), rgb('3f4a5e'), 'kece', 10, 10, 6)
    for x in (300, 1620): P = egri([(x-110, 470, 's'), (x-110, 250), (x, 130, 's'), (x+110, 250), (x+110, 470, 's')]); b.parca(P, rgb('5a241e'), 'keten', 12, 14, -8); b.kordon(P, ALTIN, 8, h=6); b.parca(dik(x-130, 466, x+130, 490, 4), rgb('6a4426'), 'iplik', 26, 8, 8); [(b.parca(egri([(x+q-26, 466, 's'), (x+q-34, 400), (x+q-10, 350), (x+q-12, 318, 's'), (x+q+12, 318, 's'), (x+q+10, 350), (x+q+34, 400), (x+q+26, 466, 's')]), c, 'atlas', 30, 12, 14)) for q, c in ((-52, rgb('3f7d86')), (40, rgb('c9973e')))]
    if tabak: b.parca(daire(960, 300, 120), rgb('8b8e94'), 'sirma', 14, 30, 14); gunes_(b, 960, 300, 92, ALTIN, rgb('3a4152'), 14, 26)
def ic(b, t):
    """Sofra: iki yanda bey ile misafir, ortada aynı fener. Fitil kısalır, geceler geçer."""
    T = T_ic(); m = KF('misafir'); b.save(); kamera(b, *kf(t, (T-.6, (960, 560, 1.30)), (T+1.2, (960, 556, 1.10)), (y1('I13')+1.4, (960, 550, 1.18)))); bas(b, 'foda', _oda, 1.2, pay=170); q = sm(t, T+.2, T+.7)
    yarim(b, 'musa', 540, 440+4*math.sin(t*1.6), .92, 1, .05*math.sin(t*.9), uz=560, bak=(.75, .15), cat=.05, kas=.15, gul=2.6*q, agiz=.03, goz=.95*kirp_goz(t, T+1.3, m+.4)); yarim(b, 'karaman', 1380, 430+4*math.sin(t*1.4+1), .92, -1, .04*math.sin(t*1.1+2), uz=560, bak=(.72, .15), kas=.35, cat=0, gul=2.4, agiz=.5*konus(t, T+.5, m+.4), goz=.95*kirp_goz(t, T+.8, m+.9))
    p = egri([(150, 830, 's'), (400, 800), (960, 790), (1520, 800), (1770, 830, 's'), (1830, 1220, 's'), (90, 1220, 's')]); b.parca(p, rgb('e8dcc0'), 'keten', 86, 26, 16, dokuH=.6); b.dikis(egri([(176, 862), (420, 834), (960, 824), (1500, 834), (1744, 862)], False), rgb('a8502c'), 18, 12, 5); [b.kivrim([(x, 840), (x+k, 1000), (x+2*k, 1200)], 26, 12, p) for x, k in ((330, -14), (700, -5), (1220, 5), (1590, 14))]
    from s_i import sahan
    sahan(b, 420, 824, 118, 1, t); sahan(b, 1500, 824, 118, 0, t); sahan(b, 720, 820, 96, 3, t); sahan(b, 1200, 820, 96, 2, t)
    kol(b, [(400, 700), (470, 850), (lerp(620, 660, q), 812)], 96, 62, KIM['musa']['kaf'], h=130, ten=KIM['musa']['y']['ten'], els=1.9, tut=False, a=-.2); kol(b, [(1520, 700), (1450, 850), (1262, 806-26*max(0, math.sin(t*3)))], 96, 62, KIM['karaman']['kaf'], h=130, ten=KIM['karaman']['y']['ten'], els=1.9, tut=False, a=math.pi+.2)
    fener(b, 960, 712, 1.9, 1.); b.isik(daire(960, 770, 230), (255, 176, 84), .30, 90); b.restore()
F_L = isik_((-.44, -.66, .56), (.34, .40, .66), (.13, .15, .26), (.04, .04, .08), [], (300, 160, 1500, ((120, 136, 190), (64, 76, 130), (20, 24, 56)), (0, .4, 1), .5), 1.12, ruz=.2, parla=.7)
def sahne(t, S):
    b = Bez(S); ti = 1+.05*math.sin(t*11)*math.sin(t*3.7); u = sm(t, T_ic()-.28, T_ic()+.28)
    if u < 1: q = kapi(b, t); X, Y = (q[3]-q[0])*q[2]+960, (q[4]-q[1])*q[2]+540; L = dict(F_L, nok=[(X, Y, 170*q[2], 760, tuple(1.15*ti*q[5]*v for v in (1.0, .60, .26))), (1290, 560, 200, 520, tuple(.5*sm(t, T_ac()+.1, T_ac()+.8)*v for v in (1., .55, .24)))])
    if u <= 0: return b, L, None
    B = Bez(S); ic(B, t); K = kf(t, (T_ic()-.6, (1.30,)), (T_ic()+1.2, (1.10,)), (y1('I13')+1.4, (1.18,)))[0]; L2 = dict(F_L, ort=(.20, .17, .24), nok=[(960, 540+215*K, 220, 900, tuple(1.15*ti*v for v in (1.0, .62, .28)))])
    if u >= 1: return B, L2, None
    A = np.asarray(isikla(b, L, t, S)).astype(np.float32); C = np.asarray(isikla(B, L2, t, S)).astype(np.float32); h, w = A.shape[:2]; X, Y = X*S, Y*S; z = 1+2.4*u*u; M = np.float32([[z, 0, X-z*X], [0, z, Y-z*Y]]); A = cv2.warpAffine(A, M, (w, h), borderMode=cv2.BORDER_REFLECT); yy, xx = np.mgrid[0:h, 0:w]; r = np.hypot(xx-X, yy-Y)/S; R_ = 1600*u**1.6-100; m = np.clip((r-R_+90)/180, 0, 1)[..., None]; hl = np.exp(-((r-R_)/130)**2)[..., None]*math.sin(math.pi*u); return np.clip(C*(1-m)+A*m+hl*np.array([200, 120, 50], np.float32), 0, 255).astype(np.uint8), None, None
kare = kareci(sahne)
