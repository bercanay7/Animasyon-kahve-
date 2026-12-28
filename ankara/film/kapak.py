"""Kapaklar: python kapak.py CIKTI_KLASORU [sayfa.jpg]. Görüntü filmin kendi çizimleriyle kurulur; hiçbiri filmin oyununu ve sonunu söylemez."""
import sys, os
from ortak import *; from fil import fil_yan; import s_a, s_f, s_d; from at import gunes_; import cv2
from at import *; from oyuncu import *; from mekan import *; from kadro import *
C = sys.argv[1]; os.makedirs(C, exist_ok=True); D = os.path.dirname(os.path.abspath(__file__))
TF = next(skia.Typeface.MakeFromFile(os.path.join(k, a)) for k, _, f in os.walk(os.path.join(D, '..', '..')) if 'node_modules' not in k for a in f if a.lower() == 'bebas.ttf'); KREM = (243, 234, 215); SARI_ = (255, 196, 74); KIZ = (238, 62, 46)
def bas_(dosya, im, satir, x, y, boy, ara_=.92, golge=(24, 8, 10), guc=.62):
    im = cv2.resize(im, (1280, 720), interpolation=cv2.INTER_AREA); s = skia.Surface(3840, 2160); c = s.getCanvas(); c.clear(0); c.scale(3, 3); f = skia.Font(TF, boy); f.setHinting(skia.FontHinting.kNone); f.setSubpixel(True)
    for i, sa in enumerate(satir):
        px = x
        for m, rk in sa: c.drawString(m, px, y+i*boy*ara_, f, skia.Paint(AntiAlias=True, Color=skia.Color(*rk))); px += f.measureText(m)
    k = cv2.resize(s.toarray(colorType=skia.kRGBA_8888_ColorType).astype(np.float32)/255, (1280, 720), interpolation=cv2.INTER_AREA); a = k[:, :, 3:]; al = a[:, :, 0]; h = np.clip(cv2.GaussianBlur(al, (0, 0), 34)*1.5, 0, 1)*guc; h = np.maximum(h, np.clip(cv2.GaussianBlur(al, (0, 0), 6)*1.6, 0, 1)*.75*min(1, guc*1.6))[:, :, None]
    o = im/255*(1-h)+np.array(golge)/255*h; o = o*(1-a)+k[:, :, :3]; o = (np.clip(o, 0, 1)*255).astype(np.uint8); cv2.imwrite(os.path.join(C, dosya), o[:, :, ::-1], [cv2.IMWRITE_JPEG_QUALITY, 95]); return o
def ciz(f): return kareci(f)(0., 1.)[..., :3]
def kA():
    """dağ gibi fil, önünde tek atlı"""
    def f(t, S):
        b = Bez(S); b.save(); kamera(b, 960, 540, 1.12); s_a._a1_arka(b); b.restore(); fil_yan(b, 1560, 1130, 1.50, 1, .6, hort=None, agiz=.5, kulak=.5, bas=-.10, t=2., goz=1.15, tohum=2); atli(b, 'bayezid', 350, 1040, .80, 1, .8, 0, 0, sah=.0, at_=dict(bas=-.10, kulak=1., goz=1.2, yele=SIYAH), ifade=dict(bak=(.9, -.6), kas=-.4, cat=-.5, goz=1.3, agiz=.35), bin=dict(pelerin=KOYUY, ruz=.8), t=2.); return b, s_a.L_a1(0.) if hasattr(s_a, 'L_a1') else dict(AKSAM, nok=[]), None
    return ciz(f)
KOLL = (KIZIL, ISA, MEH, SARI if 'SARI' in globals() else rgb('d9a02a'), rgb('6a2f86'))
def kB():
    """boş taht, ona uzanan beş yen"""
    def f(t, S):
        b = Bez(S); otag_ici(b, rgb('3a1420'), rgb('1f2a4a'), 5, 860); taht(b, 1230, 930, 1.55, h=30); H_ = [((1950, 260), (1640, 330), (1452, 420)), ((1960, 700), (1700, 700), (1512, 660)), ((700, 1130), (800, 930), (968, 780)), ((1560, 1140), (1500, 960), (1392, 870)), ((900, -60), (960, 150), (1096, 330))]
        for i, P in enumerate(H_): d = np.array(P[2], float)-np.array(P[1], float); kol(b, [tuple(p) for p in P], 150, 100, KOLL[i], h=110+6*i, ten=rgb('e2b088'), els=2.6, manset=ALTIN, a=math.atan2(d[1], d[0]))
        return b, isik_((-.45, -.70, .55), (1.18, .98, .78), (.30, .26, .30), (.12, .08, .06), [(1230, 520, 420, 900, (.5, .34, .16))], (1230, 420, 1300, ((255, 216, 150), (200, 90, 60), (60, 20, 36)), (0, .45, 1), .7), 1.0, ruz=.3), None
    return ciz(f)
def kC():
    """parmaklığın ardında padişah"""
    t = 214.6; im = s_f.kare(t, 1.)[..., :3]; return im[60:60+855, 0:1520]
O = [bas_('kapak_A.jpg', kA(), [[('OSMANLI', KREM)], [('BİTTİ', SARI_)]], 46, 196, 188, .98, guc=.85), bas_('kapak_B.jpg', kB(), [[('5 KARDEŞ', KREM)], [('1 TAHT', SARI_)]], 46, 196, 182, .98), bas_('kapak_C.jpg', kC(), [[('PADİŞAH', KREM)], [('ESİR', KIZ)]], 46, 196, 182, .98)]
if len(sys.argv) > 2:
    ust = np.hstack([cv2.resize(o, (800, 450), interpolation=cv2.INTER_AREA) for o in O]); z = np.full((130, ust.shape[1], 3), 24, np.uint8)
    for i, o in enumerate(O): z[18:112, 40+i*800:208+i*800] = cv2.resize(o, (168, 94), interpolation=cv2.INTER_AREA); z[30:98, 260+i*800:380+i*800] = cv2.resize(o, (120, 68), interpolation=cv2.INTER_AREA)
    cv2.imwrite(sys.argv[2], np.vstack([ust, z])[:, :, ::-1], [cv2.IMWRITE_JPEG_QUALITY, 92])
