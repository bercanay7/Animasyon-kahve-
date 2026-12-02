#!/usr/bin/env python3
"""Sokrates kapakları: A (filmin kâse karesi) ve B (David 1787 + ok).

Kaynak kare: node tools/kare.js <dizin> P070:0.70 --notext --jpg  → kapak/kaynak_P070_0.70.jpg
Çalıştır:   python3 filozoflar/sokrates/kapak/yap.py   → kapak/A.jpg, kapak/B.jpg (1280×720), test_*.jpg
"""
import os, subprocess, sys
import numpy as np
from PIL import Image, ImageDraw, ImageEnhance, ImageOps

K = os.path.dirname(os.path.abspath(__file__))
B_PARLAK = 2.0


def zemin_a():
    im = ImageOps.mirror(Image.open(f'{K}/kaynak_P070_0.70.jpg').convert('RGB'))   # figür sağda, yüzü yazıya
    im = ImageEnhance.Contrast(ImageEnhance.Brightness(im).enhance(1.55)).enhance(1.08)
    a = np.asarray(im).astype(float)
    # K4 (Fable hassasiyet [11]): parlatınca kâsenin kenarı ve kulpları altın sarısına kayıyordu (kupa okuması) → sarıyı
    # vurgu turuncusuna (#E07E40, pişmiş toprak) çek: yeşil kanal kırmızıya göre düşer, ışık değeri korunur
    R, G, B = a[..., 0], a[..., 1], a[..., 2]
    yel = np.clip((G - .45 * R) / 60, 0, 1) * np.clip((R - 150) / 50, 0, 1) * np.clip((G - B - 40) / 40, 0, 1)
    a[..., 1] = G - yel * (G - R * .58); a[..., 2] = B - yel * (B - R * .3)
    im = Image.fromarray(a.clip(0, 255).astype('uint8'))
    col = a[:, 1880:1915].mean(axis=1)                       # karenin en koyu kenarı: zemin rengi
    base = np.repeat(col[:, None, :], 1920, axis=1)
    yy, xx = np.mgrid[0:1080, 0:1920]
    g = np.exp(-(((xx - 1050) / 620) ** 2 + ((yy - 700) / 420) ** 2))[..., None]
    base = base * (1 - g * .55) + np.array([38, 52, 88.]) * g * .55   # kâsenin arkasında lacivert ışık (K4: kısıldı)
    c = Image.fromarray(base.clip(0, 255).astype('uint8'))
    k = 0.72                                                  # figür küçülür, sağ alta yaslanır: yazıyla çakışmaz
    sm = im.resize((int(1920 * k), int(1080 * k)), Image.LANCZOS)
    m = Image.new('L', sm.size, 255); d = ImageDraw.Draw(m)
    for i in range(160):
        d.rectangle([i, i, sm.width + 300, sm.height + 300], outline=int(255 * (i / 160) ** 1.5))
    c.paste(sm, (1920 - sm.width, 1080 - sm.height), m)
    x = np.asarray(c).astype(float); l = x.mean(2, keepdims=True) / 255
    x = x + np.array([30, 40, 72.]) * (1 - l) ** 3            # gölgeleri laciverte kaldır (rakip medyan parlaklığı)
    Image.fromarray(x.clip(0, 255).astype('uint8')).save(f'{K}/A_zemin.jpg', quality=93)


def cek():
    html = open(f'{K}/kapak.html').read().replace('BPARLAK', str(B_PARLAK))
    tmp = f'{K}/_kapak_tmp.html'; open(tmp, 'w').write(html)
    js = f"""const {{chromium}}=require('playwright');(async()=>{{const b=await chromium.launch({{args:['--allow-file-access-from-files']}});
const p=await b.newPage({{viewport:{{width:1920,height:2160}}}});await p.goto('file://{tmp}');await p.waitForTimeout(1500);
for(const id of ['A','B']){{await (await p.$('#'+id)).screenshot({{path:'{K}/_'+id+'.png'}});}}await b.close();}})()"""
    subprocess.run(['node', '-e', js], check=True)
    os.remove(tmp)
    for k in 'AB':
        im = Image.open(f'{K}/_{k}.png').convert('RGB'); os.remove(f'{K}/_{k}.png')
        im.resize((1280, 720), Image.LANCZOS).save(f'{K}/{k}.jpg', quality=90)
        s = Image.new('RGB', (1636, 720), '#222')
        s.paste(Image.open(f'{K}/{k}.jpg'), (0, 0))
        for (w, h), y in (((336, 188), 0), ((168, 94), 220), ((120, 68), 340)):
            s.paste(im.resize((w, h), Image.LANCZOS), (1300, y))
        s.save(f'{K}/test_{k}.jpg', quality=88)
        a = np.asarray(im.resize((160, 90), Image.LANCZOS), dtype=np.float32) / 255
        L = ((0.2126 * a[..., 0] + 0.7152 * a[..., 1] + 0.0722 * a[..., 2]) * 100).mean()
        print(k, f'{os.path.getsize(f"{K}/{k}.jpg") / 1e6:.2f} MB', f'parlaklık {L:.1f}')


if __name__ == '__main__':
    zemin_a(); cek()
