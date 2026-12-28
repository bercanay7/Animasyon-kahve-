"""Kapaklar: python kapak.py CIKTI_KLASORU [sayfa.jpg]. Filmin kendi kâğıtlarıyla kurulur; hiçbiri sonu ya da sayfa oyununu söylemez."""
import sys, os
from dunya import *; from dunya import _d; from kisi import *; import cv2, s_j, s_a
C = sys.argv[1]; os.makedirs(C, exist_ok=True); D = os.path.dirname(os.path.abspath(__file__))
TF = skia.Typeface.MakeFromFile(D+'/font/Fraunces-Black.ttf')
def harf(c, m, x, y, boy, col, h=16):
    f = skia.Font(TF, boy); f.setSubpixel(True); f.setHinting(skia.FontHinting.kNone); p = skia.Path()
    for g, X in zip(f.textToGlyphs(m), f.getXPos(f.textToGlyphs(m), x)):
        q = f.getPath(g)
        if q: q.offset(X, y); p.addPath(q)
    c.drawPath(p, skia.Paint(AntiAlias=True, Color=skia.Color(6, 8, 24, 150), MaskFilter=skia.MaskFilter.MakeBlur(skia.kNormal_BlurStyle, 26))); kagit(c, p, col, h); return f.measureText(m)
def yaz(dosya, f):
    y = tuval(1.); c = y.getCanvas(); f(c); im = isikla(oku(y)[..., :3], .22); o = cv2.resize(im, (1280, 720), interpolation=cv2.INTER_AREA); cv2.imwrite(f'{C}/{dosya}', o[..., ::-1], [cv2.IMWRITE_JPEG_QUALITY, 95]); return o
def kizyuz(c, x, y, s, yon=1, a=0., gul=-.5, kas=.8, bak=.2, damla_=0., goz=1., agiz=0., t=2.):
    c.save(); c.translate(x, y); c.scale(yon*s, s); sac(c, -24, -8, 2.35, 235, 13, t, 34, 26, col=(ALTIN, BAL), h=6); boyun(c, -6, 14, -14, 52, 7, w=22, omz=36); kagit(c, egri([(-62, 78, 's'), (-14, 62), (34, 76, 's'), (46, 190, 's'), (-80, 190, 's')], True, 1.), MERCAN, 9); bas_yan(c, 0, 0, a, 1., 1, h=8, goz=goz, gul=gul, kas=kas, bak=bak, damla_=damla_, agiz=agiz, dolgu=rgb('0f3a47')); c.restore()
def kA(c):
    """bıçak kızla prensin arasında; ağzında prensin yüzü"""
    zemin(c, rgb('1b1a45'), ('r', 1330, 900, 1150, rgb('c2584f'))); yildizlar(c, 2., 60, 4, 620); dalga_kati(c, 850, 20, 420, .6, rgb('1b3365'), 20, 9); kizyuz(c, 1480, 400, 3.35, -1, -.06, -.6, .9, .35)
    def yn(c):
        c.saveLayerAlpha(None, 214); c.translate(175, 8); c.rotate(180); c.scale(-.42, .42); boyun(c, -6, 16, -14, 46, 2, w=24, omz=36); kagit(c, egri([(-92, 74, 's'), (-14, 50), (52, 70, 's'), (80, 160, 's'), (-120, 160, 's')], True), rgb('27508a'), 2); bas_yan(c, 0, -16, 0, 1., 1, h=3, onsac=False, sacr=((38, 34, 44), (22, 20, 28)), kirpik=0, yanak=.3, gul=.1); erkek_sac(c, ((38, 34, 44), (22, 20, 28)), 'kisa'); c.restore()
    s_j.bicak(c, 1420, 905, math.pi+.10, 3.7, .0, 26, yn); el_(c, 1590, 922)
    dalga_kati(c, 1030, 16, 380, 2.2, rgb('142850'), 20, 9); harf(c, 'YA O,', 70, 330, 300, KREM); harf(c, 'YA SEN', 70, 620, 300, MERCAN)
def el_(c, x, y):
    kagit(c, serit(np.array([(1990, 700), (1900, 800), (x+90, y-6)]), np.array([150, 130, 100])), MERCAN, 12); kagit(c, egri([(x-66, y-60), (x+40, y-84), (x+104, y-40), (x+92, y+70), (x-10, y+84), (x-72, y+50)], True), AK, 14)
    for j in range(4): kagit(c, egri([(x-84+44*j, y-82, 's'), (x-50+44*j, y-84), (x-38+44*j, y), (x-44+44*j, y+74), (x-72+44*j, y+78), (x-82+44*j, y)], True), kar(AK, (170, 150, 160), .04+.05*j), 8)
def kB(c):
    """sesi: ağızdan çıkan mercan şerit ve ona uzanan makas"""
    zemin(c, rgb('0f3f49'), ('r', 1250, 260, 1300, rgb('2f9a95'))); [su_(c, i) for i in range(3)]; kizyuz(c, 1500, 470, 3.5, -1, .10, .1, .2, .1, agiz=.75)
    P = np.array([(1360, 560), (1230, 596), (1040, 700), (840, 800), (640, 842), (420, 800), (240, 850), (-40, 960)], float); from scipy.interpolate import CubicSpline; s = np.linspace(0, 1, len(P)); q = np.linspace(0, 1, 160); kurdele(c, CubicSpline(s, P)(q), 88, .5, 2.2, 14, uc=False); makas(c, 985, 1010, -1.30, 1.72, .50, 20)
    harf(c, 'SESİYLE', 70, 330, 270, KREM); harf(c, 'ÖDEDİ', 70, 620, 290, MERCAN)
def su_(c, i): kagit(c, yol([(-100, 1200)]+[(x, 760+110*i+22*math.sin(x/170.+i*2)) for x in range(-100, 2060, 20)]+[(2060, 1200)], True), kar(rgb('1a5a62'), rgb('0c343d'), i/2.), 16)
def kC(c):
    """gözyaşı biçiminde boş kesik"""
    zemin(c, rgb('12404c'), ('r', 1500, 300, 1300, rgb('2b8783'))); isinlar_(c); kizyuz(c, 1545, 520, 5.2, -1, -.08, -.55, .9, .1, damla_=1.)
    harf(c, 'NEDEN', 70, 400, 268, KREM); harf(c, 'SUSTU?', 70, 700, 268, MERCAN)
def isinlar_(c): [c.drawPath(yol([(1800, -80), (300+330*i, 1200), (460+330*i, 1200)], True), duz(KOPUK, .05)) for i in range(5)]
O = [yaz('kapak_A.jpg', kA), yaz('kapak_B.jpg', kB), yaz('kapak_C.jpg', kC)]
if len(sys.argv) > 2:
    ust = np.hstack([cv2.resize(o, (800, 450), interpolation=cv2.INTER_AREA) for o in O]); z = np.full((130, ust.shape[1], 3), 24, np.uint8)
    for i, o in enumerate(O): z[18:112, 40+i*800:208+i*800] = cv2.resize(o, (168, 94), interpolation=cv2.INTER_AREA); z[30:98, 260+i*800:380+i*800] = cv2.resize(o, (120, 68), interpolation=cv2.INTER_AREA)
    cv2.imwrite(sys.argv[2], np.vstack([ust, z])[:, :, ::-1])
