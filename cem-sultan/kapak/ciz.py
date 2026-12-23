"""Kapaklar: kitaptaki Cem, altın parmaklık arkasında. python kapak/ciz.py"""
import sys, os; sys.path.insert(0, os.path.dirname(os.path.abspath(__file__))+'/../film')
from parca import *
def para_dibi(F): [koy(F, SIK, x, y, .62, rot=q, sy=e, par=p, golge=.6, off=(8, 10)) for y, x, e, q, p, k in yigin(46, 1500, 1120, 300, 150, 5)]
def zem(renk): F = np.zeros((H, W, 3), f32)+np.array(renk, f32); g = np.clip(1-np.sqrt(((xx-1350)/1300)**2+((yy-520)/900)**2), 0, 1)[..., None]; return F*(.25+1.25*g)
def yaz(F, L, x=86):
    for s, y, b, renk in L: yazi(F, s, x-30+9, y+10, b, 'bebas', .55, (0, 0, 0), 'l'); yazi(F, s, x-30, y, b, 'bebas', 1, renk, 'l')
def bar(F, L): [koy(F, SUT[i % 4], X, H/2, 1.03, sx=.80 if i == 1 else 1, golge=.75, off=(24, 12), par=1.18) for i, X in enumerate(L)]
SARI, SIYAH, KIRMIZI = (248, 192, 62), (22, 15, 11), (176, 22, 24)
def cem_kes(s, X, Y, F, ton=1.12):
    p = cem_goz(.05, .05); Z = yum([(900+x/1.0588, 1050+y/1.0588) for x, y in [(290, 90), (335, 53), (387, 63), (457, 183), (503, 208), (473, 272), (447, 292), (442, 350), (428, 382), (482, 430), (520, 520), (540, 610), (90, 610), (113, 530), (178, 400), (248, 343), (300, 343), (268, 300), (283, 265), (238, 222), (232, 180)]], 2)
    m = np.zeros(p.ink.shape, np.uint8); cv2.fillPoly(m, [np.array([p.yer(*z) for z in Z]).astype(np.int32)], 255, cv2.LINE_AA); q = P(p.ink*(m.astype(f32)/255), cv2.GaussianBlur(cv2.dilate(m, np.ones((13, 13), np.uint8)).astype(f32)/255, (0, 0), 1.2), p.o, p.k); return bas(F, q, MT(q, 1286, 1322, X, Y, s), golge=.75, off=(26, 30), ton=ton)
ASIN = np.clip((gur(W, H, 5)*.9+gur(W, H, 22)*.7+1.55)*1.6, 0, 1).astype(f32)      # baskı aşınması
def basili(F, s, x, y, b, renk):   # harfi kâğıda basar: kenarı pürüzlü, içi yer yer aşınmış
    t = np.zeros((H, W, 3), f32); yazi(t, s, x, y, b, 'bebas', 1, (255, 255, 255), 'l'); m = t[..., 0]; m = cv2.remap(m, *BOIL[1], cv2.INTER_LINEAR); m = np.clip((cv2.GaussianBlur(m, (0, 0), 1.3)-.5)*4+.5, 0, 1)*(.80+.20*ASIN)*np.clip(ASIN*3, .0, 1); carp(F, 1-m); F += cv2.merge([m*f32(q/255) for q in renk[::-1]])
def cerceve(F, renk, k=20, p=26):   # kitaptaki kalın baskı çerçevesi
    m = np.zeros((H, W), f32); cv2.rectangle(m, (p, p), (W-p, H-p), 1., k); m = cv2.remap(m, *BOIL[0], cv2.INTER_LINEAR); m = np.clip((cv2.GaussianBlur(m, (0, 0), 1.5)-.5)*4+.5, 0, 1)*np.clip(ASIN*2.2, 0, 1); carp(F, 1-m); F += cv2.merge([m*f32(q/255) for q in renk[::-1]])
def figur(s, X, Y): 
    p = cem_goz(.05, .05); Z = yum([(900+x/1.0588, 1050+y/1.0588) for x, y in [(290, 90), (335, 53), (387, 63), (457, 183), (503, 208), (473, 272), (447, 292), (442, 350), (428, 382), (482, 430), (520, 520), (540, 610), (70, 610), (107, 530), (178, 398), (248, 341), (300, 343), (266, 300), (283, 265), (234, 224), (228, 180)]], 2)
    m = np.zeros(p.ink.shape, np.uint8); cv2.fillPoly(m, [np.array([p.yer(*z) for z in Z]).astype(np.int32)], 255, cv2.LINE_AA); return P(p.ink*(m.astype(f32)/255), None, p.o, p.k), (s, X, Y)
def tara_zemin(F, renk, a):   # figürün arkasında oyma çizgileri (gölge taraması), yazının olduğu yer boş
    m = np.zeros((H, W), f32); r = random.Random(4)
    for y in range(60, H-40, 19):
        x = 1610+r.uniform(-30, 30)
        while x < W-50: l = r.uniform(80, 300); cv2.line(m, (int(x), y+r.randint(-2, 2)), (int(min(W-50, x+l)), y+r.randint(-2, 2)), 1., 5, cv2.LINE_AA); x += l+r.uniform(12, 50)
    return m*a
def C_():
    F = zemin(0, 40, 0, 1.12); q, (s, X, Y) = figur(3.75, 1490, 640); m = tara_zemin(F, 0, .85); k = cv2.dilate((warp(q.ink, MT(q, 1286, 1322, X, Y, s)) > .4).astype(np.uint8), np.ones((3, 3))); G = np.zeros((H, W), np.uint8); p = cem_goz(.05, .05)
    Z = yum([(900+x/1.0588, 1050+y/1.0588) for x, y in [(290, 88), (335, 50), (389, 61), (460, 182), (507, 208), (476, 274), (450, 294), (446, 350), (432, 382), (486, 430), (524, 520), (544, 640), (66, 640), (103, 530), (175, 395), (246, 337), (296, 339), (262, 300), (279, 265), (230, 226), (224, 180)]], 2); M = MT(q, 1286, 1322, X, Y, s); cv2.fillPoly(G, [np.array([M@np.array((*q.yer(*z), 1), f32) for z in Z]).astype(np.int32)], 255, cv2.LINE_AA); g = cv2.GaussianBlur(cv2.dilate(G, np.ones((9, 9), np.uint8)).astype(f32)/255, (0, 0), 1); cizgi(F, m*(1-g)); bas(F, q, M); cerceve(F, SIYAH); bar(F, (1225, 1484, 1732)); para_dibi(F); return F
def D_(): F = C_ters(); return F
def C_ters():
    F = np.zeros((H, W, 3), f32)+np.array((.050, .040, .040), f32); m = tara_zemin(F, 0, .30); cizgi(F, m, 1, KAGIT*.9); cem_kes(3.75, 1490, 640, F, 1.18); cerceve(F, KREM); bar(F, (1225, 1484, 1732)); para_dibi(F); return F
SARI2 = (250, 190, 52)
def B_ordo():   # bordo mürekkeple basılmış zemin: düz geçiş yok, kâğıt ve oyma izi var
    k = kagit(40, 0, 1.); doku = (k.mean(2)/k.mean()); g = np.clip(1-np.sqrt(((xx-1450)/1500)**2+((yy-540)/1000)**2), 0, 1); F = (np.array((.085, .060, .36), f32)[None, None]*((doku**2.2)*(.62+.62*g))[..., None]).astype(f32); m = np.zeros((H, W), f32); r = random.Random(4)
    for y in range(52, H-40, 17):
        x = 46+r.uniform(-60, 40)
        while x < W-50: l = r.uniform(120, 420); cv2.line(m, (int(max(46, x)), y+r.randint(-2, 2)), (int(min(W-50, x+l)), y+r.randint(-2, 2)), 1., 5, cv2.LINE_AA); x += l+r.uniform(12, 60)
    a = np.clip((xx-300)/1500, .10, .62)*ASIN; cizgi(F, m*a, 1., (.030, .018, .11)); cem_kes(3.75, 1490, 640, F, 1.18); cerceve(F, KREM); bar(F, (1225, 1484, 1732)); para_dibi(F); return F
for ad, f, r in (('A', B_ordo, (KREM, KREM, SARI2)), ('B_bej', C_, (SIYAH, SIYAH, KIRMIZI))):
    F = f(); [basili(F, s, 74, y, b, q) for (s, y, b), q in zip([('ÇIKMASIN', 285, 246), ('DİYE', 528, 246), ('ÖDEDİ', 806, 326)], r)]; im = cv2.resize(cv2.convertScaleAbs(np.clip(F, 0, 1), alpha=255), (1280, 720), interpolation=cv2.INTER_AREA); cv2.imwrite(os.path.dirname(os.path.abspath(__file__))+f'/kapak_{ad}.jpg', im, [1, 93])
