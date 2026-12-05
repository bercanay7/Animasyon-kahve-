#!/usr/bin/env python3
"""Lale kapak C (5 Aralık): gerçek 1635–45 lale kitabı sayfası, lacivert zemin, A ile aynı yazı.

Deneme: "gerçek görsel kapağı" (OY1, analiz/2026-12-04-otorite-yuzu.md) Lale'de yüz yerine dönemin nesnesiyle.
A ile C arasındaki tek fark görüntü: çizilmiş terazi ↔ Jacob Marrel'in suluboya lale sayfası.
Kaynak: The Met 68.66, Jacob Marrel, "Four Tulips" (ca. 1635–45), Open Access (CC0). araclar/ASSETS.md.
Kullanım: python3 lale-cilginligi/kapak/c/yap_c.py
"""
import os, subprocess
import numpy as np
from PIL import Image, ImageFilter

K = os.path.dirname(os.path.abspath(__file__))
KOK = os.path.abspath(os.path.join(K, '../../..'))
W, H = 1920, 1080
ZEMIN = np.array((16, 27, 51), float)           # A'nın yazı laciverti #101B33
KIRMIZI = '#C8323C'                              # Voorwint lalesinin alevi (sayfadan örneklendi)


def zemin():
    src = Image.open(f'{K}/kaynak_marrel.jpg').convert('RGB')
    s = src.width / 913
    sayfa = src.crop(tuple(int(v * s) for v in (474, 78, 899, 472)))      # sağ sayfanın çiçekleri: Grote geplumaceerde + Voorwint
    ch = 830
    sayfa = sayfa.resize((int(sayfa.width * ch / sayfa.height), ch), Image.LANCZOS)
    m = Image.new('L', sayfa.size, 255).rotate(-2, resample=Image.BICUBIC, expand=True, fillcolor=0)   # kartın maskesi
    sayfa = sayfa.rotate(-2, resample=Image.BICUBIC, expand=True, fillcolor=(0, 0, 0))
    c = np.ones((H, W, 3)) * ZEMIN
    yy, xx = np.mgrid[0:H, 0:W]
    c *= (1 - 0.40 * np.clip(((xx - 1500) ** 2 + (yy - 540) ** 2) ** .5 / 1400, 0, 1))[..., None]
    x0, y0 = 945, 100
    # gölge
    g = np.asarray(m.filter(ImageFilter.GaussianBlur(22))).astype(float) / 255
    gx, gy = x0 + 18, y0 + 26
    hb, wb = g.shape
    ys, xs, ye, xe = max(0, gy), max(0, gx), min(H, gy + hb), min(W, gx + wb)
    c[ys:ye, xs:xe] *= (1 - 0.55 * g[ys - gy:ye - gy, xs - gx:xe - gx])[..., None]
    # kart
    a = np.asarray(sayfa).astype(float); mm = np.asarray(m).astype(float)[..., None] / 255
    ys, xs, ye, xe = max(0, y0), max(0, x0), min(H, y0 + hb), min(W, x0 + wb)
    c[ys:ye, xs:xe] = c[ys:ye, xs:xe] * (1 - mm[ys - y0:ye - y0, xs - x0:xe - x0]) + a[ys - y0:ye - y0, xs - x0:xe - x0] * mm[ys - y0:ye - y0, xs - x0:xe - x0]
    c += np.random.default_rng(11).normal(0, 1, (H, W))[..., None] * 6          # tohumlu gren
    Image.fromarray(c.clip(0, 255).astype('uint8')).save(f'{K}/C_zemin.jpg', quality=94)


def cek():
    font = os.path.relpath(f'{KOK}/ran/fonts', K)
    html = f"""<html><head><style>
@font-face{{font-family:B;src:url('{font}/BebasNeue-latin-ext.woff2')}}
@font-face{{font-family:B;src:url('{font}/BebasNeue-latin.woff2')}}
body{{margin:0}} #C{{position:relative;width:{W}px;height:{H}px;background:url('C_zemin.jpg')}}
.t{{position:absolute;left:96px;top:70px;font-family:B;font-size:300px;line-height:.9;color:#F3EAD7;text-shadow:0 6px 24px rgba(0,0,0,.45)}}
</style></head><body><div id="C"><div class="t">BİR <span style="color:{KIRMIZI}">EV</span><br>FİYATINA</div></div></body></html>"""
    tmp = f'{K}/_c_tmp.html'; open(tmp, 'w').write(html)
    js = f"""const {{chromium}}=require('playwright');(async()=>{{const b=await chromium.launch({{args:['--allow-file-access-from-files']}});
const p=await b.newPage({{viewport:{{width:{W},height:{H}}}}});await p.goto('file://{tmp}');await p.waitForTimeout(1200);
const r=await p.evaluate(()=>{{const q=document.querySelector('.t').getBoundingClientRect();return [q.right,q.bottom]}});console.log('yazi sag/alt',r.map(Math.round).join(' '));
await (await p.$('#C')).screenshot({{path:'{K}/_C.png'}});await b.close();}})()"""
    subprocess.run(['node', '-e', js], check=True)
    os.remove(tmp)
    im = Image.open(f'{K}/_C.png').convert('RGB'); os.remove(f'{K}/_C.png')
    out = os.path.join(K, '..', 'kapak_c.jpg')
    im.resize((1280, 720), Image.LANCZOS).save(out, quality=90)
    s = Image.new('RGB', (1636, 720), '#222'); s.paste(Image.open(out), (0, 0))
    for (w, h), y in (((336, 188), 0), ((168, 94), 220), ((120, 68), 340)):
        s.paste(im.resize((w, h), Image.LANCZOS), (1300, y))
    s.paste(im.convert('L').convert('RGB').resize((336, 188), Image.LANCZOS), (1300, 440))
    s.save(f'{K}/test_C.jpg', quality=88)
    print('kapak_c', f'{os.path.getsize(out) / 1e6:.2f} MB')


if __name__ == '__main__':
    zemin(); cek()
