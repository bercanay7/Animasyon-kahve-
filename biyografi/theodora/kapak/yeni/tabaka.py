#!/usr/bin/env python3
"""ara/kapak_N*_1920.png → kapak_N*.jpg (1280×720, < 2 MB) ve tabaka.jpg (N1–N3 + mevcut M ve K: tam boy, 168×94, 120×68).
Kullanım: python3 tabaka.py [adlar: N1,N2,N3]"""
import os, sys
from PIL import Image, ImageDraw
D = os.path.dirname(os.path.abspath(__file__))
adlar = (sys.argv[1] if len(sys.argv) > 1 else 'N1,N2,N3').split(',')
for a in adlar:
    p = os.path.join(D, 'ara', f'kapak_{a}_1920.png')
    if os.path.exists(p):
        Image.open(p).convert('RGB').resize((1280, 720), Image.LANCZOS).save(os.path.join(D, f'kapak_{a}.jpg'), quality=93, subsampling=0)
kap = [(a, os.path.join(D, f'kapak_{a}.jpg')) for a in adlar] + [('M', os.path.join(D, '..', 'kapak_M.jpg')), ('K', os.path.join(D, '..', 'kapak_K.jpg'))]
kap = [(a, Image.open(p).convert('RGB')) for a, p in kap if os.path.exists(p)]
W, n, B, C = 640, len(kap), 14, 3            # üç sütun: üstte yeni adaylar, altta mevcut M ve K
HH = 30 + 360 + B + 94 + B + 68 + B
t = Image.new('RGB', (B + C * (W + B), HH * -(-n // C)), (236, 236, 236)); d = ImageDraw.Draw(t)
for i, (a, im) in enumerate(kap):
    x = B + (i % C) * (W + B); y = (i // C) * HH
    d.text((x, y + 8), f'{a}' + (f'  ({os.path.getsize(os.path.join(D, f"kapak_{a}.jpg")) // 1024} KB)' if a.startswith('N') else '  (mevcut)') + '   tam boy (1/2) | 168x94 | 168x94 koyu akis | 120x68', fill=(20, 20, 20))
    t.paste(im.resize((640, 360), Image.LANCZOS), (x, y + 30))
    t.paste(im.resize((168, 94), Image.LANCZOS), (x, y + 30 + 360 + B))
    k = Image.new('RGB', (168 + 2 * B, 94 + 2 * B), (15, 15, 15)); k.paste(im.resize((168, 94), Image.LANCZOS), (B, B)); t.paste(k, (x + 168 + B, y + 30 + 360))
    t.paste(im.resize((120, 68), Image.LANCZOS), (x + 2 * (168 + 2 * B) + B, y + 30 + 360 + B))
t.save(os.path.join(D, 'tabaka.jpg'), quality=93)
# küçük boy denetim tabakası (büyütülmüş): gözle bakmak için
z = Image.new('RGB', (B + n * (504 + B), B + 282 + B + 204 * 1 + B), (20, 20, 20))
for i, (a, im) in enumerate(kap):
    x = B + i * (504 + B)
    z.paste(im.resize((168, 94), Image.LANCZOS).resize((504, 282), Image.NEAREST), (x, B))
    z.paste(im.resize((120, 68), Image.LANCZOS).resize((360, 204), Image.NEAREST), (x, B + 282 + B))
z.save(os.path.join(D, 'ara', 'kucuk_x3.jpg'), quality=92)
print('tamam', [a for a, _ in kap])
