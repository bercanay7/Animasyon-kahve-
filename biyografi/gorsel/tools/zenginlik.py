"""Görsel zenginlik karşılaştırması (Tur 7'den; merkezin ölçütü). python3 tools/zenginlik.py <çıktı.jpg> <kare1> <kare2> <kare3> [--etiket=a,b,c]
Üç deneme karesi (532 açılış, saray içi, belge) iki başvuru karesiyle yan yana basılır: Marcus (filozoflar/marcus/kapi/kareler/C1_2_kandil.jpg)
ve Ölümsüzlük (olumsuzluk/kurgu/ozet1.jpg'den P23 paneli). Karar gözle verilir (daha yoksul / denk / daha zengin); yanında dört sayı yardımcıdır:
  ton   : parlaklık histogramının entropisi (bit; 8'e yakın = çok ton basamağı)
  kenar : kenar yoğunluğu (Sobel büyüklüğü > 24 olan piksel oranı, %)
  renk  : renklilik (Hasler–Süsstrunk M)
  doku  : yüksek geçirgen süzgecin std'si (ince doku/lif/tram miktarı)
  aralık: parlaklığın %3–%97 aralığı (ışık havuzu ile gölge arasındaki değer yapısı)
Not: sayılar zenginliği yakalamaz (Tur 6 kareleri sayıca başvurulara denk çıktı ama gözle belirgin yoksul); karar gözle.
Hepsi 480×270'te ölçülür (telefon boyu)."""
import sys, os
import numpy as np
from PIL import Image, ImageDraw, ImageFont, ImageFilter
REPO = os.path.dirname(os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__)))))
args = [a for a in sys.argv[1:] if not a.startswith('--')]; opt = dict(a[2:].split('=', 1) for a in sys.argv[1:] if a.startswith('--'))
out, kareler = args[0], args[1:4]
etiket = opt.get('etiket', '532 açılış,saray içi,belge').split(',')
def olc(im):
    a = np.asarray(im.convert('RGB').resize((480, 270), Image.LANCZOS)).astype(np.float32)
    g = .299 * a[..., 0] + .587 * a[..., 1] + .114 * a[..., 2]
    h, _ = np.histogram(g, 64, (0, 256)); p = h / h.sum(); ent = -(p[p > 0] * np.log2(p[p > 0])).sum()
    gx = np.zeros_like(g); gy = np.zeros_like(g); gx[:, 1:-1] = g[:, 2:] - g[:, :-2]; gy[1:-1] = g[2:] - g[:-2]; ked = (np.hypot(gx, gy) > 24).mean() * 100
    rg = a[..., 0] - a[..., 1]; yb = .5 * (a[..., 0] + a[..., 1]) - a[..., 2]; renk = np.hypot(rg.std(), yb.std()) + .3 * np.hypot(rg.mean(), yb.mean())
    bl = np.asarray(Image.fromarray(g.astype(np.uint8)).filter(ImageFilter.GaussianBlur(1.5))).astype(np.float32); doku = (g - bl).std()
    aralik = np.percentile(g, 97) - np.percentile(g, 3)
    return ent, ked, renk, doku, aralik
marcus = Image.open(os.path.join(REPO, 'filozoflar/marcus/kapi/kareler/C1_2_kandil.jpg'))
oz = Image.open(os.path.join(REPO, 'olumsuzluk/kurgu/ozet1.jpg')); olm = oz.crop((768 + 6, 34, 1152 - 6, 288 - 6))   # P23 paneli (etiket şeridi dışı)
gir = [(etiket[i], Image.open(k)) for i, k in enumerate(kareler)] + [('Marcus (başvuru)', marcus), ('Ölümsüzlük P23 (başvuru)', olm)]
W, Hh = 640, 360; sheet = Image.new('RGB', (W * 3, (Hh + 60) * 2), (18, 16, 14)); d = ImageDraw.Draw(sheet)
try: font = ImageFont.truetype('/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf', 18)
except Exception: font = ImageFont.load_default()
satir = []
for i, (ad, im) in enumerate(gir):
    x, y = (i % 3) * W, (i // 3) * (Hh + 60)
    t = im.convert('RGB').copy(); t.thumbnail((W, Hh)); sheet.paste(t, (x + (W - t.width) // 2, y + (Hh - t.height) // 2))
    e, k, r, dk, ar = olc(im); satir.append((ad, e, k, r, dk, ar))
    d.text((x + 10, y + Hh + 6), f'{ad}', fill=(236, 226, 200), font=font)
    d.text((x + 10, y + Hh + 30), f'ton {e:.2f}  kenar %{k:.1f}  renk {r:.1f}  doku {dk:.1f}  aralık {ar:.0f}', fill=(200, 190, 170), font=font)
sheet.save(out, quality=86)
print('| kare | ton (bit) | kenar % | renk | doku | değer aralığı |\n|---|---|---|---|---|---|')
for ad, e, k, r, dk, ar in satir: print(f'| {ad} | {e:.2f} | {k:.1f} | {r:.1f} | {dk:.1f} | {ar:.0f} |')
