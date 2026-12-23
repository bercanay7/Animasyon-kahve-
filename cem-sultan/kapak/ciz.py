"""Kapaklar: kitaptaki Cem, altın parmaklık arkasında. python kapak/ciz.py"""
import sys, os; sys.path.insert(0, os.path.dirname(os.path.abspath(__file__))+'/../film')
from parca import *
def zem(renk): F = np.zeros((H, W, 3), f32)+np.array(renk, f32); g = np.clip(1-np.sqrt(((xx-1350)/1300)**2+((yy-520)/900)**2), 0, 1)[..., None]; return F*(.25+1.25*g)
def yaz(F, L, x=86):
    for s, y, b, renk in L: yazi(F, s, x-30+9, y+10, b, 'bebas', .55, (0, 0, 0), 'l'); yazi(F, s, x-30, y, b, 'bebas', 1, renk, 'l')
def bar(F, L): [koy(F, SUT[i % 4], X, H/2, 1.03, golge=.75, off=(24, 12), par=1.18) for i, X in enumerate(L)]
def A_():
    F = zem((.055, .045, .30)); p = cem_goz(.05, .05); q = CEM72B(); Z = [(900+x/1.0588, 1050+y/1.0588) for x, y in [(290, 90), (335, 53), (387, 63), (457, 183), (503, 208), (473, 272), (447, 292), (442, 350), (428, 382), (482, 430), (520, 520), (540, 610), (90, 610), (113, 530), (178, 400), (248, 343), (300, 343), (268, 300), (283, 265), (238, 222), (232, 180)]]
    m = np.zeros(p.ink.shape, np.uint8); cv2.fillPoly(m, [np.array([p.yer(*z) for z in Z]).astype(np.int32)], 255, cv2.LINE_AA); c = m.astype(f32)/255; mm = cv2.GaussianBlur(cv2.dilate(m, np.ones((19, 19), np.uint8)).astype(f32)/255, (0, 0), 1.2); P_ = P(p.ink*c, mm, p.o, p.k); bas(F, P_, MT(P_, 1286, 1322, 1510, 590, 4.0), golge=.7, off=(26, 30), ton=1.12); bar(F, (1262, 1512, 1748)); return F
def B_():
    F = zem((.055, .045, .30)); Z = [(1862, 1218), (1905, 1190), (1960, 1060), (2030, 1015), (2110, 1055), (2112, 1085), (2135, 1090), (2130, 1130), (2110, 1190), (2140, 1290), (2160, 1390), (2170, 1470), (2180, 1700), (1780, 1700), (1780, 1560), (1830, 1430), (1900, 1380), (1935, 1330), (1905, 1290), (1915, 1235)]
    p = kes(89, Z, 3.0, 5); bas(F, p, MT(p, 1985, 1265, 1440, 520, 3.5), golge=.7, off=(26, 30), ton=1.12); bar(F, (1170, 1435, 1700)); return F
SARI = (248, 192, 62)
for ad, f in (('A', A_), ('B', B_)): F = f(); yaz(F, [('ÇIKMASIN', 290, 256, KREM), ('DİYE', 540, 256, KREM), ('ÖDEDİ', 800, 300, SARI)]); im = cv2.resize(cv2.convertScaleAbs(np.clip(F, 0, 1), alpha=255), (1280, 720), interpolation=cv2.INTER_AREA); cv2.imwrite(os.path.dirname(os.path.abspath(__file__))+f'/kapak_{ad}.jpg', im, [1, 93])
