#!/usr/bin/env python3
"""2. tur: PNG'leri JPG'ye çevirir (1280×720), tabaka2.jpg ve akis2.jpg'yi kurar, ara PNG'leri siler.
Kullanım: python3 tabaka2.py [png klasörü] (bas.js'in çıktısı; verilmezse yalnız tabakalar yeniden kurulur)"""
import os, sys, glob
from PIL import Image, ImageDraw, ImageFont
D = os.path.dirname(os.path.abspath(__file__))
if len(sys.argv) > 1:
    for p in sorted(glob.glob(os.path.join(sys.argv[1], 'kapak_P*_1920.png'))):
        a = os.path.basename(p)[6:-9]
        Image.open(p).convert('RGB').resize((1280, 720), Image.LANCZOS).save(os.path.join(D, f'kapak_{a}.jpg'), quality=93, subsampling=0); os.remove(p)
SIRA = ['P1', 'P1b', 'P1c', 'P2', 'P3a', 'P3b', 'P3c', 'P10', 'P8', 'P4', 'P5', 'P6', 'P7', 'P9', 'N1', 'N2']
YAZI = {'P1': 'GEMIYE BINMEDI', 'P1b': 'GEMI HAZIRDI', 'P1c': 'KACAR MIYDIN? (gemi)', 'P2': 'KACAR MIYDIN? (pencere)', 'P3a': 'KACMAYI REDDETTI', 'P3b': 'IMPARATORU DURDURDU', 'P3c': 'KACMADI',
        'P4': 'GUN BITMEDEN', 'P5': 'IKI IMPARATOR', 'P6': 'TAC YOKTU', 'P7': 'IKI METRE ALTINDA', 'P8': 'BINMEDI (yuz + gemi)', 'P9': 'BIR GUNDE 30.000', 'P10': 'KAC DEDILER', 'N1': '(1. tur)', 'N2': '(1. tur)'}
kap = [(a, Image.open(os.path.join(D, f'kapak_{a}.jpg')).convert('RGB')) for a in SIRA if os.path.exists(os.path.join(D, f'kapak_{a}.jpg'))]
try: F = ImageFont.truetype('/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf', 20); F2 = ImageFont.truetype('/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf', 14)
except Exception: F = F2 = ImageFont.load_default()
W, B, C = 640, 14, 4; HH = 34 + 360 + 94 + 3 * B; n = len(kap)
t = Image.new('RGB', (B + C * (W + B), HH * -(-n // C) + B), (236, 236, 236)); d = ImageDraw.Draw(t)
for i, (a, im) in enumerate(kap):
    x = B + (i % C) * (W + B); y = B + (i // C) * HH
    d.text((x, y), f'{a}  {YAZI.get(a, "")}', fill=(20, 20, 20), font=F)
    t.paste(im.resize((640, 360), Image.LANCZOS), (x, y + 34))
    k = Image.new('RGB', (168 + 2 * B, 94 + 2 * B), (15, 15, 15)); k.paste(im.resize((168, 94), Image.LANCZOS), (B, B)); t.paste(k, (x, y + 34 + 360))
    t.paste(im.resize((168, 94), Image.LANCZOS), (x + 168 + 3 * B, y + 34 + 360 + B))
    t.paste(im.resize((120, 68), Image.LANCZOS), (x + 2 * (168 + 3 * B), y + 34 + 360 + B))
t.save(os.path.join(D, 'tabaka2.jpg'), quality=92)
a2 = Image.new('RGB', (B + n * (168 + B), 94 + 2 * B + 26), (15, 15, 15)); d = ImageDraw.Draw(a2)
for i, (a, im) in enumerate(kap):
    a2.paste(im.resize((168, 94), Image.LANCZOS), (B + i * (168 + B), B)); d.text((B + i * (168 + B), B + 98), a, fill=(200, 200, 200), font=F2)
a2.save(os.path.join(D, 'akis2.jpg'), quality=95)
print('tamam', [a for a, _ in kap])
