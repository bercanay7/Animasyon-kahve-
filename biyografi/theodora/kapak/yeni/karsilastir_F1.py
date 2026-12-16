#!/usr/bin/env python3
"""F1 ile F1v2'yi yan yana koyar: yarı boy + altlarında 168x94 (koyu ve açık zemin) ve 120x68. Çıktı: karsilastir_F1.jpg"""
import os
from PIL import Image, ImageDraw, ImageFont
D = os.path.dirname(os.path.abspath(__file__)); B = 16
try: F = ImageFont.truetype('/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf', 22)
except Exception: F = ImageFont.load_default()
t = Image.new('RGB', (4 * B + 3 * 640, 40 + 360 + 94 + 4 * B), (236, 236, 236)); d = ImageDraw.Draw(t)
for i, a in enumerate(['F1', 'F1v2', 'F1v3']):
    im = Image.open(os.path.join(D, f'kapak_{a}.jpg')).convert('RGB'); x = B + i * (640 + B); k = im.resize((168, 94), Image.LANCZOS)
    d.text((x, 8), a, fill=(20, 20, 20), font=F); t.paste(im.resize((640, 360), Image.LANCZOS), (x, 40))
    for j, c in enumerate([(15, 15, 15), (255, 255, 255)]):
        z = Image.new('RGB', (168 + 2 * B, 94 + 2 * B), c); z.paste(k, (B, B)); t.paste(z, (x + j * (168 + 3 * B), 40 + 360 + B))
    t.paste(im.resize((120, 68), Image.LANCZOS), (x + 2 * (168 + 3 * B) + B, 40 + 360 + 2 * B))
t.save(os.path.join(D, 'karsilastir_F1.jpg'), quality=93); print('tamam')
