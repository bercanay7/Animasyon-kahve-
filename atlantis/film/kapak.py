"""Kapaklar: python kapak.py CIKTI_KLASORU [sayfa.jpg]. Görüntü filmin kendi çizimleriyle kurulur."""
import sys, os
import tam; from s_g import *; from s_e import _dibe, AKSAM, GECE; from sehir import _rs; from s_a import L, Rr
C = sys.argv[1]; os.makedirs(C, exist_ok=True); D = os.path.dirname(os.path.abspath(__file__)); TF = next(skia.Typeface.MakeFromFile(os.path.join(k, a)) for k, _, f in os.walk(os.path.join(D, '..', '..')) if 'node_modules' not in k for a in f if a.lower() == 'bebas.ttf'); S = 1.
def bas(dosya, im, satir, x, y, boy, ara_=.92, golge=(6, 12, 34), guc=.62):
    im = cv2.resize(im, (1280, 720), interpolation=cv2.INTER_AREA); s = skia.Surface(1280, 720); c = s.getCanvas(); c.clear(0)
    for i, sa in enumerate(satir):
        px = x
        for m, rk in sa: f = skia.Font(TF, boy); c.drawString(m, px, y+i*boy*ara_, f, skia.Paint(AntiAlias=True, Color=skia.Color(*rgb(rk)))); px += f.measureText(m)
    k = s.toarray(colorType=skia.kRGBA_8888_ColorType).astype(f32)/255; a = k[:, :, 3:]; al = a[:, :, 0]; h = np.clip(cv2.GaussianBlur(al, (0, 0), 34)*1.5, 0, 1)*guc; h = np.maximum(h, np.clip(cv2.GaussianBlur(al, (0, 0), 6)*1.6, 0, 1)*.75)[:, :, None]
    o = im/255*(1-h)+np.array(golge)/255*h; o = o*(1-a)+k[:, :, :3]; o = (np.clip(o, 0, 1)*255).astype(np.uint8); cv2.imwrite(os.path.join(C, dosya), o[:, :, ::-1], [cv2.IMWRITE_JPEG_QUALITY, 95]); return o
def kA():
    """batan altın şehir: su kapanıyor"""
    k = Kat(S); c = k.c; X, Y = 1370, 590; c.drawPaint(boya('dalga', AKSAM, 1.3)); c.saveLayerAlpha(None, 190); c.drawPaint(boya('dalga', GECE, 1.3)); c.restore(); isik_hale(c, X, Y, 760, 'altin', .5); m = Kat(S); d = m.c; d.save(); d.translate(X, Y); d.scale(1.20, 1.20); d.rotate(-9); halkali(d, 40., parla=1.35); d.restore(); E = Harita(S).tarak(0, 84, 0, 30, 14).girdap(X, Y, -.5, 520).bas(m.al()); k.al(); O = ustune(k.al(), E); u = Kat(S); d = u.c
    for i, (R_, gn) in enumerate(((600, 110), (505, 84), (405, 50))):
        for j in range(2): a0 = 62+i*28+j*62; P = [((R_+22*math.sin(th*4+i))*math.cos(th)+X, (R_+20*math.sin(th*3+i*2))*math.sin(th)+Y) for th in np.linspace(math.radians(a0), math.radians(a0+84), 18)]; d.drawPath(serit(P, (.5, gn, .5), 50), boya('dalga', AKSAM if i % 2 else GECE, .9, 20*i)); d.drawPath(serit(P, (.4, 6, .4), 50), duz('krem', .8))
    O = ustune(O, u.al())[..., :3]; x = np.linspace(0, 1, O.shape[1])[None, :, None]; return np.clip(O*(1-.55*np.clip(1-x*2.1, 0, 1)), 0, 255).astype(np.uint8)
def kB():
    """iki şehir: biri göz alıyor"""
    k = Kat(S); c = k.c; c.drawPaint(boya('dalga', AKSAM, 1.3)); c.drawPaint(duz('gece', .35)); isik_hale(c, 1440, 640, 640, 'zirnik', .8); [(c.save(), c.translate(x, 660), c.scale(z, z), f(), c.restore()) for x, z, f in ((490, 1.16, lambda: sade(c, 20.)), (1440, 1.16, lambda: halkali(c, 40., parla=1.3)))]; return k.al()[..., :3]
def kC():
    """Platon ve yarım kalan çizim"""
    k = Kat(S); c = k.c; c.drawPaint(boya('kumas', ('toprak', 'asi', 'is_', 'toprak', 'kiremit'), 2.0, 90)); isik_hale(c, 700, 640, 900, 'kor', .35); koy(c, yol([(-60, 380, 1), (1120, 330, 1), (1230, 1130, 1), (-160, 1130, 1)]), boya('kumas', ('krem', 'su', 'kum', 'krem', 'su'), 1.3, goz=0), [('kum', 9), ('krem', 4)], ('bal', 3)); uc = plan(c, 560, 800, 1.55, .93, 'civit', True, 11.); yarim(c, 'platon', 1500, 210, 3.0, False, 1., 1, egik=2, kas=.5, bak=-.5, goz_=1.15); kalem(c, uc[0], uc[1], -34, 1.2, 'platon', 0., omuz=(1480, 1000)); return k.al()[..., :3]
O = [bas('kapak_A.jpg', kA(), [[('SAVAŞI', 'krem')], [('KAYBETTİ', 'isik')]], 48, 200, 186), bas('kapak_B.jpg', kB(), [[('HANGİSİ ', 'krem'), ('ATLANTİS?', 'isik')]], 50, 170, 176, guc=.7), bas('kapak_C.jpg', kC(), [[('KİTAP ', 'krem'), ('YARIM', 'isik')]], 48, 186, 190, golge=(30, 14, 6), guc=.72)]
if len(sys.argv) > 2:
    ust = np.hstack([cv2.resize(o, (800, 450), interpolation=cv2.INTER_AREA) for o in O]); z = np.full((130, ust.shape[1], 3), 24, np.uint8)
    for i, o in enumerate(O): z[18:112, 40+i*800:208+i*800] = cv2.resize(o, (168, 94), interpolation=cv2.INTER_AREA); z[30:98, 260+i*800:380+i*800] = cv2.resize(o, (120, 68), interpolation=cv2.INTER_AREA)
    cv2.imwrite(sys.argv[2], np.vstack([ust, z])[:, :, ::-1])
