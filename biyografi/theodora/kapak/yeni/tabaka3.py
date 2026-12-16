#!/usr/bin/env python3
"""3. tur: R PNG'lerini JPG'ye çevirir (1280×720), tabaka3.jpg ve akis3.jpg'yi kurar, ara PNG'leri siler.
Kullanım: python3 tabaka3.py [png klasörü]"""
import os, sys, glob
from PIL import Image, ImageDraw, ImageFont
D = os.path.dirname(os.path.abspath(__file__))
if len(sys.argv) > 1:
    for p in sorted(glob.glob(os.path.join(sys.argv[1], 'kapak_R*_1920.png'))):
        a = os.path.basename(p)[6:-9]
        Image.open(p).convert('RGB').resize((1280, 720), Image.LANCZOS).save(os.path.join(D, f'kapak_{a}.jpg'), quality=93, subsampling=0); os.remove(p)
SIRA = [('R1', 'KACMAYI REDDETTI'), ('R2a', 'BIR GUNDE 30.000'), ('R2b', 'KAPILAR KAPANDI'), ('R3', 'KACAR MIYDIN?'), ('R4', 'BIRI KACACAKTI'), ('P3a', '(2. tur)'), ('P1', '(2. tur)'), ('P2', '(2. tur)'), ('M', '(eski)'), ('K', '(eski)')]
yol = lambda a: os.path.join(D, '..' if a in 'MK' else '.', f'kapak_{a}.jpg')
kap = [(a, e, Image.open(yol(a)).convert('RGB')) for a, e in SIRA if os.path.exists(yol(a))]
try: F = ImageFont.truetype('/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf', 20); F2 = ImageFont.truetype('/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf', 14)
except Exception: F = F2 = ImageFont.load_default()
W, B, C = 640, 14, 5; HH = 34 + 360 + 94 + 3 * B; n = len(kap)
t = Image.new('RGB', (B + C * (W + B), HH * -(-n // C) + B), (236, 236, 236)); d = ImageDraw.Draw(t)
for i, (a, e, im) in enumerate(kap):
    x = B + (i % C) * (W + B); y = B + (i // C) * HH; k168 = im.resize((168, 94), Image.LANCZOS)
    d.text((x, y), f'{a}  {e}', fill=(20, 20, 20), font=F); t.paste(im.resize((640, 360), Image.LANCZOS), (x, y + 34))
    k = Image.new('RGB', (168 + 2 * B, 94 + 2 * B), (15, 15, 15)); k.paste(k168, (B, B)); t.paste(k, (x, y + 34 + 360))
    k = Image.new('RGB', (168 + 2 * B, 94 + 2 * B), (255, 255, 255)); k.paste(k168, (B, B)); t.paste(k, (x + 168 + 3 * B, y + 34 + 360))
    t.paste(im.resize((120, 68), Image.LANCZOS), (x + 2 * (168 + 3 * B) + B, y + 34 + 360 + B))
t.save(os.path.join(D, 'tabaka3.jpg'), quality=92)
SW = B + n * (168 + B); a3 = Image.new('RGB', (SW, 2 * (94 + 2 * B + 22)), (15, 15, 15)); d = ImageDraw.Draw(a3); d.rectangle((0, 94 + 2 * B + 22, SW, 2 * (94 + 2 * B + 22)), fill=(255, 255, 255))
for i, (a, e, im) in enumerate(kap):
    k168 = im.resize((168, 94), Image.LANCZOS)
    for j, c in enumerate([(200, 200, 200), (40, 40, 40)]):
        yy = j * (94 + 2 * B + 22) + B; a3.paste(k168, (B + i * (168 + B), yy)); d.text((B + i * (168 + B), yy + 97), a, fill=c, font=F2)
a3.save(os.path.join(D, 'akis3.jpg'), quality=95)
print('tamam', [a for a, _, _ in kap])
