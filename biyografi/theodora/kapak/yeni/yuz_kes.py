#!/usr/bin/env python3
"""N2 için mozaik yüzü kapak_M.jpg'den geri keser (kaynak jpg ve theo_kesik2.png depoda yok; yeni indirme yok).
kapak_M'de yüz: mozaik_m/kur2.py → 1920 tabanında x=1010, y=30, yükseklik 1060 (kırpma 680×1260); 1280'de ölçek 0,5608.
Maske: mozaik_m/maske2.py çokgeni, 7 px içeri alınmış (yangın zemini ve gölge sızmasın), 2 px yumuşak kenar.
Çıktı: yuz.png (RGBA, 1,3× Lanczos + hafif keskinleştirme). Kullanım: python3 yuz_kes.py"""
import os
from PIL import Image, ImageDraw, ImageFilter
D = os.path.dirname(os.path.abspath(__file__))
im = Image.open(os.path.join(D, '..', 'kapak_M.jpg')).convert('RGB')
P = [(110,38),(225,38),(268,78),(280,128),(270,200),(266,330),(272,420),(318,505),(332,630),(8,630),(18,505),(32,420),(34,330),(30,200),(40,128),(62,80)]
k = 1060 / 1260 * 2 / 3 * 2          # çokgen birimi (340×630) → 1280'lik kare pikseli
x0, y0 = 1010 * 2 / 3, 30 * 2 / 3
S = 4                                 # maske üst örnekleme
m = Image.new('L', (im.width * S, im.height * S), 0)
ImageDraw.Draw(m).polygon([((x0 + x * k) * S, (y0 + y * k) * S) for x, y in P], fill=255)
m = m.resize(im.size, Image.LANCZOS).filter(ImageFilter.MinFilter(15)).filter(ImageFilter.GaussianBlur(1.6))
kutu = (int(x0), int(y0), int(x0 + 340 * k) + 1, 720)
rgba = im.copy(); rgba.putalpha(m); rgba = rgba.crop(kutu)
B = 1.3
rgba = rgba.resize((round(rgba.width * B), round(rgba.height * B)), Image.LANCZOS)
r, g, b, a = rgba.split()
rgb = Image.merge('RGB', (r, g, b)).filter(ImageFilter.UnsharpMask(1.6, 55, 2))
out = Image.merge('RGBA', (*rgb.split(), a)); out.save(os.path.join(D, 'yuz.png')); print(out.size)
