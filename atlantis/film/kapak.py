"""Kapaklar: python kapak.py CIKTI_KLASORU [sayfa.jpg]. Görüntü filmin kendi çizimleriyle kurulur."""
import sys, os
import tam, esya, s_h; from s_g import *; from s_e import _dibe, AKSAM, GECE; from sehir import _rs; from s_a import L, Rr
C = sys.argv[1]; os.makedirs(C, exist_ok=True); D = os.path.dirname(os.path.abspath(__file__)); TF = next(skia.Typeface.MakeFromFile(os.path.join(k, a)) for k, _, f in os.walk(os.path.join(D, '..', '..')) if 'node_modules' not in k for a in f if a.lower() == 'bebas.ttf'); S = 1.
def bas(dosya, im, satir, x, y, boy, ara_=.92, golge=(6, 12, 34), guc=.62):
    im = cv2.resize(im, (1280, 720), interpolation=cv2.INTER_AREA); s = skia.Surface(3840, 2160); c = s.getCanvas(); c.clear(0); c.scale(3, 3)
    for i, sa in enumerate(satir):
        px = x
        for m, rk in sa: f = skia.Font(TF, boy); f.setHinting(skia.FontHinting.kNone); f.setSubpixel(True); c.drawString(m, px, y+i*boy*ara_, f, skia.Paint(AntiAlias=True, Color=skia.Color(*rgb(rk)))); px += f.measureText(m)
    k = cv2.resize(s.toarray(colorType=skia.kRGBA_8888_ColorType).astype(f32)/255, (1280, 720), interpolation=cv2.INTER_AREA); a = k[:, :, 3:]; al = a[:, :, 0]; h = np.clip(cv2.GaussianBlur(al, (0, 0), 34)*1.5, 0, 1)*guc; h = np.maximum(h, np.clip(cv2.GaussianBlur(al, (0, 0), 6)*1.6, 0, 1)*.75)[:, :, None]
    o = im/255*(1-h)+np.array(golge)/255*h; o = o*(1-a)+k[:, :, :3]; o = (np.clip(o, 0, 1)*255).astype(np.uint8); cv2.imwrite(os.path.join(C, dosya), o[:, :, ::-1], [cv2.IMWRITE_JPEG_QUALITY, 95]); return o
def kA():
    """altın tapınak hâlâ ışıyor, su evleri çoktan aldı"""
    k = Kat(S); c = k.c; X, Z_, yw = 1405, 1.34, 800; c.drawPaint(boya('sal', ('gece', 'civit', 'lacivert', 'mavi', 'mor'), 1.7, 0, 0, 40)); isik_hale(c, X, 420, 760, 'kor', .55); isik_hale(c, X, 380, 520, 'altin', .75); A = k.al()
    E = cv2.warpAffine(s_h._sehir_kati(S), np.float32([[Z_*math.cos(-.055), -Z_*math.sin(-.055), 0], [Z_*math.sin(-.055), Z_*math.cos(-.055), 0]])+np.float32([[0, 0, X-Z_*960], [0, 0, 262-Z_*70]]), (1920, 1080), flags=cv2.INTER_AREA); O = ustune(A, E); q = Kat(S); d = q.c; isik_hale(d, X+10, 560, 420, 'altin', .55); O = ustune(O, q.al()); Y, _ = np.mgrid[0:1080, 0:1920].astype(f32)
    der = np.clip((Y-yw)/400, 0, 1)[..., None]; sa = np.clip((Y-yw)/3+.5, 0, 1)[..., None]*(.55+.4*der**.6); q = Kat(S); q.c.drawPaint(boya('dalga', GECE, 1.1)); O = np.clip(O.astype(f32)*(1-sa)+q.al().astype(f32)*sa, 0, 255).astype(np.uint8); q = Kat(S); d = q.c
    for i in range(3): y = yw+i*(38+22*i); koy(d, serit([(x, y+(15+5*i)*math.sin(x*.0062+i*2)+6*math.sin(x*.017+i)) for x in range(-120, 2061, 70)], (16+3*i, 24+4*i, 14+3*i), 90), boya('dalga', AKSAM if i % 2 else GECE, .8, 0, 0, y), [('krem', 6-i), ('acik', 2.4)])
    esya.kivrik(d, 1440, 1330, 760, 1, .4, 1, 4, None, en=1.2, kal=1.5, kopuk=.32); esya.kivrik(d, 640, 1360, 620, -1, .9, 2, 4, None, en=1.2, kal=1.5, kopuk=.32); return ustune(O, q.al())[..., :3].copy()
def kB():
    """iki şehir: biri göz alıyor"""
    k = Kat(S); c = k.c; c.drawPaint(boya('dalga', AKSAM, 1.3)); c.drawPaint(duz('gece', .35)); isik_hale(c, 1440, 640, 640, 'zirnik', .8); [(c.save(), c.translate(x, 660), c.scale(z, z), f(), c.restore()) for x, z, f in ((490, 1.16, lambda: sade(c, 20.)), (1440, 1.16, lambda: halkali(c, 40., parla=1.3)))]; return k.al()[..., :3]
def kC():
    """Platon ve yarım kalan çizim"""
    k = Kat(S); c = k.c; c.drawPaint(boya('kumas', ('toprak', 'asi', 'is_', 'toprak', 'kiremit'), 2.0, 90)); isik_hale(c, 700, 640, 900, 'kor', .35); koy(c, yol([(-60, 380, 1), (1120, 330, 1), (1230, 1130, 1), (-160, 1130, 1)]), boya('kumas', ('krem', 'su', 'kum', 'krem', 'su'), 1.3, goz=0), [('kum', 9), ('krem', 4)], ('bal', 3)); uc = plan(c, 560, 800, 1.55, .93, 'civit', True, 11.); yarim(c, 'platon', 1500, 210, 3.0, False, 1., 1, egik=2, kas=.5, bak=-.5, goz_=1.15); kalem(c, uc[0], uc[1], -34, 1.2, 'platon', 0., omuz=(1480, 1000)); return k.al()[..., :3]
O = [bas('kapak_A.jpg', kA(), [[('SAVAŞI', 'krem')], [('KAYBETTİ', 'isik')]], 46, 190, 172), bas('kapak_B.jpg', kB(), [[('HANGİSİ ', 'krem'), ('ATLANTİS?', 'isik')]], 50, 170, 176, guc=.7), bas('kapak_C.jpg', kC(), [[('KİTAP ', 'krem'), ('YARIM', 'isik')]], 48, 186, 190, golge=(30, 14, 6), guc=.72)]
if len(sys.argv) > 2:
    ust = np.hstack([cv2.resize(o, (800, 450), interpolation=cv2.INTER_AREA) for o in O]); z = np.full((130, ust.shape[1], 3), 24, np.uint8)
    for i, o in enumerate(O): z[18:112, 40+i*800:208+i*800] = cv2.resize(o, (168, 94), interpolation=cv2.INTER_AREA); z[30:98, 260+i*800:380+i*800] = cv2.resize(o, (120, 68), interpolation=cv2.INTER_AREA)
    cv2.imwrite(sys.argv[2], np.vstack([ust, z])[:, :, ::-1])
