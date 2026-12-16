#!/usr/bin/env python3
"""Kapak taslakları ve test seti: python3 uyku-derlemesi/tools/kapak_seti.py
Çizim gecis.html?kapak=A|B (lib/sahneler.js KAPAK); çıktı kapak/kapak_A.jpg, kapak_B.jpg (1280×720, < 2 MB)
ve küçültmeler kapak/test/*_246x138.png, *_168x94.png, *_120x68.png + yan yana akış taklidi (koyu zemin)."""
import subprocess
from pathlib import Path
from PIL import Image

KOK = Path(__file__).resolve().parent.parent
OUT = KOK / 'kapak'; TEST = OUT / 'test'; TEST.mkdir(parents=True, exist_ok=True)
tmp = TEST / '_png'
for k in 'AB':
    subprocess.run(['node', str(KOK / 'tools' / 'kare.js'), 'kapak', k, str(tmp)], check=True)
    im = Image.open(tmp / f'kapak_{k}.png').convert('RGB')
    f = OUT / f'kapak_{k}.jpg'; im.save(f, quality=92, optimize=True, progressive=True)
    print(f, f'{f.stat().st_size / 1e6:.2f} MB')
    for w, h in ((246, 138), (168, 94), (120, 68)):
        im.resize((w, h), Image.LANCZOS).save(TEST / f'kapak_{k}_{w}x{h}.png')
# akış taklidi: iki kapak koyu zeminde üç boyda yan yana
akis = Image.new('RGB', (2 * 246 + 60, 138 + 94 + 68 + 80), (15, 15, 15)); y = 20
for w, h in ((246, 138), (168, 94), (120, 68)):
    for i, k in enumerate('AB'): akis.paste(Image.open(TEST / f'kapak_{k}_{w}x{h}.png'), (20 + i * (246 + 20), y))
    y += h + 20
akis.save(TEST / 'akis_koyu.png')
for f in tmp.iterdir(): f.unlink()
tmp.rmdir()
