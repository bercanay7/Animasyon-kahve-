#!/usr/bin/env python3
"""Kapak M (aday, 16 Aralık 2026): Ravenna San Vitale mozaiğinden Theodora'nın yüzü, dar kırpma.

Kullanıcının isteği. MERKEZ_KARARLARI 5. madde film için fotoğrafı reddetmişti (hale, niş, dinî bağlam);
bu aday yalnız kapak içindir ve kırpma haleyi, nişi, kadehi ve nedimeleri kadraj dışında bırakır.
Kaynak: Commons "Mosaic of Theodora - Basilica San Vitale(6th Century).jpg" (3840 px küçültme), bkz. KAYNAK.md.
Kullanım: python3 kapak_M.py <kaynak.jpg> [film_karesi_yazisiz_1920.png]   → M_zemin.png (1920×1080); yazı kapak_M.html ile basılır.
Film karesi verilirse (kapak C'nin yazısız baskısı: node ../kapak_bas.js <klasör> C) yatay çevrilip zemin olur: yanan şehir solda, yüz sağda.
"""
import sys
import numpy as np
from PIL import Image, ImageFilter

KUTU = (940, 374, 1640, 1750)      # hale halkasının içi: taç, yüz, yaka
YUK, X0, Y0 = 1400, 1208, -90      # kapakta yükseklik ve yer
ZEMIN = np.array([22, 17, 14], float)

im = Image.open(sys.argv[1]).convert('RGB').crop(KUTU)
w = round(im.width * YUK / im.height)
im = im.resize((w, YUK), Image.LANCZOS).filter(ImageFilter.UnsharpMask(2, 60, 2))
a = np.asarray(im).astype(float)
a = np.clip((a - 128) * 1.12 + 130, 0, 255)                       # hafif kontrast
H, W = 1080, 1920
c = np.ones((H, W, 3)) * ZEMIN
if len(sys.argv) > 2:
    f = Image.open(sys.argv[2]).convert('RGB').transpose(Image.FLIP_LEFT_RIGHT).resize((W, H), Image.LANCZOS)
    c = np.asarray(f).astype(float)
    # çevrilmiş karede mor figür ortada kalır (iki Theodora olur): sütunları solundaki alev şeridinin aynasıyla kapat
    a0, a1 = 452, 880
    yama = c[:, a0 - (a1 - a0):a0][:, ::-1].copy()
    k = np.clip(np.minimum(np.arange(a1 - a0), np.arange(a1 - a0)[::-1]) / 40.0, 0, 1)[None, :, None]
    c[:, a0:a1] = c[:, a0:a1] * (1 - k) + yama * k
ys, ye = max(0, Y0), min(H, Y0 + YUK); xs, xe = X0, min(W, X0 + w)
parca = a[ys - Y0:ye - Y0, 0:xe - xs]
m = np.clip((np.arange(xe - xs) / 170.0), 0, 1) ** 1.4            # sol kenar zemine erir (sert çerçeve yok)
m = m[None, :, None] * np.ones((ye - ys, 1, 1))
c[ys:ye, xs:xe] = c[ys:ye, xs:xe] * (1 - m) + parca * m
c += np.random.default_rng(7).normal(0, 1, (H, W))[..., None] * 5  # tohumlu gren
Image.fromarray(c.clip(0, 255).astype('uint8')).save('M_zemin.png')
