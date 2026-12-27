"""Kapaklar: python kapak.py KAYNAK_ÖNEKİ ÇIKTI_KLASÖRÜ (kareler: node kare.js kA+kB+kC 0 ÖNEK 1920)"""
import sys, os, cv2, numpy as np, skia
ON, C = sys.argv[1], sys.argv[2]; os.makedirs(C, exist_ok=True); D = os.path.dirname(os.path.abspath(__file__))
def yaziTipi():
    for k, _, f in os.walk(os.path.join(D, '..', '..')):
        for a in f:
            if a.lower() == 'bebas.ttf': return skia.Typeface.MakeFromFile(os.path.join(k, a))
TF = yaziTipi()
def bas(ad, dosya, satir, x, y, boy, ara=.92, golge=(30, 14, 4), guc=.62, sol=0):
    im = cv2.resize(cv2.imread(f'{ON}_{ad}_0.png')[:, :, :3], (1280, 720), interpolation=cv2.INTER_AREA)
    if sol: x_ = np.clip(1.15 - np.linspace(0, 1, 1280) * 2.0, 0, 1); y_ = np.clip(1.5 - np.linspace(0, 1, 720) * 2.0, 0, 1); im = (im * (1 - sol * y_[:, None] * x_[None, :])[:, :, None]).astype(np.uint8)
    s = skia.Surface(1280, 720); c = s.getCanvas(); c.clear(0)
    for i, sa in enumerate(satir):
        px = x
        for m, rk in sa:
            f = skia.Font(TF, boy); c.drawString(m, px, y + i * boy * ara, f, skia.Paint(AntiAlias=True, Color4f=skia.Color4f(*[int(rk[j:j + 2], 16) / 255 for j in (1, 3, 5)], 1))); px += f.measureText(m)
    k = s.toarray(colorType=skia.kBGRA_8888_ColorType).astype(np.float32) / 255; a = k[:, :, 3:]; al = a[:, :, 0]
    h = np.clip(cv2.GaussianBlur(al, (0, 0), 34) * 1.5, 0, 1) * guc; h = np.maximum(h, np.clip(cv2.GaussianBlur(al, (0, 0), 6) * 1.6, 0, 1) * .75)[:, :, None]
    o = im / 255 * (1 - h) + np.array(golge[::-1]) / 255 * h; o = o * (1 - a) + k[:, :, :3]; o = (np.clip(o, 0, 1) * 255).astype(np.uint8)
    cv2.imwrite(os.path.join(C, dosya), o, [cv2.IMWRITE_JPEG_QUALITY, 95]); return o
F, A = '#F3EAD7', '#FFC23A'
O = [bas('kA', 'kapak_A.jpg', [[('SONU', F)], [('BU DEĞİL', A)]], 52, 214, 208, guc=.72, sol=.55),
     bas('kB', 'kapak_B.jpg', [[('İYİLEŞİNCE', A)], [('YALVARDILAR', F)]], 50, 190, 176, golge=(16, 10, 8), guc=.72, sol=.5),
     bas('kC', 'kapak_C.jpg', [[('DELİ', F)], [('OLAN', F)], [('KİM?', A)]], 60, 226, 224, golge=(40, 24, 10), guc=.70)]
if len(sys.argv) > 3:
    ust = np.hstack([cv2.resize(o, (800, 450), interpolation=cv2.INTER_AREA) for o in O]); z = np.full((130, ust.shape[1], 3), 24, np.uint8)
    for i, o in enumerate(O): z[18:112, 40 + i * 800:208 + i * 800] = cv2.resize(o, (168, 94), interpolation=cv2.INTER_AREA); z[30:98, 260 + i * 800:380 + i * 800] = cv2.resize(o, (120, 68), interpolation=cv2.INTER_AREA)
    cv2.imwrite(sys.argv[3], np.vstack([ust, z]))
