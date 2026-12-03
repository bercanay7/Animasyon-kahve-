#!/usr/bin/env python3
"""Kapak hunisi: teslim boyları ve ucuz ölçümler.

Kullanım: python3 olc.py <ana_klasör (huni.js çıktısı)> <adaylar_klasörü> [--sayfa küçük_boy_sayfası.png]
Her aday için:
  - <id>.jpg 1280×720 (kalite 92, < 2 MB), <id>_168.png (168×94), <id>_120.png (120×68);
  - süre rozeti bölgesi (1080 ölçeğinde x 1440–1874, y 829–1034): ortalama, std, en az/en çok parlaklık;
  - yazı–figür boşluğu: yazı pikselleri 30 px genişletilir; o halkada yazısız karede güçlü kenar (görüntüdeki
    çizgi ya da nesne sınırı) var mı? Kâğıt dokusu ve degrade eşiğin altında kalır;
  - büyük harf yüksekliği (huni.js'in ölçtüğü 'H') ve karenin yüzdesi.
Ekrana tablo satırı yazar, <ana>/olcum.json'a kaydeder.
"""
import json, os, sys
import numpy as np
from PIL import Image, ImageFilter, ImageDraw

ana, cik = sys.argv[1], sys.argv[2]
sayfa = sys.argv[sys.argv.index('--sayfa') + 1] if '--sayfa' in sys.argv else None
os.makedirs(cik, exist_ok=True)
ROZ = (1440, 829, 1874, 1034)
sonuc = {}
ids = sorted(f[:-5] for f in os.listdir(ana) if f.endswith('.json') and f != 'olcum.json')
kucukler = []
for i in ids:
    meta = json.load(open(os.path.join(ana, i + '.json')))
    yaz = Image.open(os.path.join(ana, f'{i}_1920.png')).convert('RGB')
    yzs = Image.open(os.path.join(ana, f'{i}_yazisiz_1920.png')).convert('RGB')
    # teslim boyları
    k1280 = yaz.resize((1280, 720), Image.LANCZOS)
    jp = os.path.join(cik, f'{i}.jpg'); k1280.save(jp, quality=92, optimize=True, progressive=True)
    k168 = yaz.resize((168, 94), Image.LANCZOS); k168.save(os.path.join(cik, f'{i}_168.png'))
    k120 = yaz.resize((120, 68), Image.LANCZOS); k120.save(os.path.join(cik, f'{i}_120.png'))
    kucukler.append((i, k168, k120))
    # rozet bölgesi (yazılı karede)
    L = np.asarray(yaz.convert('L')).astype(float)
    r = L[ROZ[1]:ROZ[3], ROZ[0]:ROZ[2]]
    # rozet bölgesinde kenar yoğunluğu (nesne var mı?)
    Ly = np.asarray(yzs.convert('L')).astype(float)
    gx = np.abs(np.diff(Ly, axis=1))[:-1, :]; gy = np.abs(np.diff(Ly, axis=0))[:, :-1]
    G = np.maximum(gx, gy)
    kenar = G > 28  # çizim konturu ve nesne sınırı; kâğıt dokusu ~ 2–8
    rk = kenar[ROZ[1]:ROZ[3], ROZ[0]:ROZ[2]].mean() * 100
    # yazı maskesi: yazılı ile yazısız farkı
    fark = np.abs(np.asarray(yaz).astype(int) - np.asarray(yzs).astype(int)).sum(2) > 60
    m = Image.fromarray((fark * 255).astype(np.uint8))
    gen = np.asarray(m.filter(ImageFilter.MaxFilter(61))) > 0  # 30 px genişletme
    halka = gen & ~fark
    halka = halka[:-1, :-1]
    kenar_halka = int((kenar & halka).sum())
    sonuc[i] = dict(metin=meta['metin'], kare=meta['kare'], t=meta['t'], capH=meta['capH'], capYuzde=meta['capYuzde'], yazi_kutusu=meta['kutu'],
                    rozet_ort=round(r.mean(), 1), rozet_std=round(r.std(), 1), rozet_kenar_yuzde=round(rk, 2),
                    yazi_30px_halkasinda_kenar_px=kenar_halka, jpg_kb=round(os.path.getsize(jp) / 1024))
    s = sonuc[i]
    print(f"{i:12s} H {s['capH']}px ({s['capYuzde']}%)  rozet ort {s['rozet_ort']} std {s['rozet_std']} kenar %{s['rozet_kenar_yuzde']}  "
          f"30px-halka kenar {kenar_halka}  jpg {s['jpg_kb']} KB")
json.dump(sonuc, open(os.path.join(ana, 'olcum.json'), 'w'), ensure_ascii=False, indent=1)
if sayfa:  # küçük boyların yan yana sayfası (göz kontrolü; 2× büyütmeden önce gerçek boy)
    W = 20 + len(kucukler) * 190
    pg = Image.new('RGB', (W, 260), (24, 24, 24)); d = ImageDraw.Draw(pg)
    for n, (i, a, b) in enumerate(kucukler):
        x = 20 + n * 190
        pg.paste(a, (x, 20)); pg.paste(b, (x, 130)); d.text((x, 225), i, fill=(220, 220, 220))
    pg.save(sayfa)
