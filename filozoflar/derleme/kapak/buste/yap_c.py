#!/usr/bin/env python3
"""Derleme kapak C (kullanıcının önerisi, 4 Aralık): beş filozof yan yana, beş dikey kart.
Yazı A ile aynı ("BİRİ KALDI. BİRİ KAÇTI."): A ↔ C farkı yalnız görüntü (merkezin "otorite yüzü" denemesi OY1 ile aynı düzen).
Kartlar: iki ton + tohumlu gren (filozoflar/buste_kapak.py dili); vurgu kartı Sokrates (KALDI = kâsenin turuncusu).
Kaynaklar (`kapak/buste/KAYNAK.md`): Sokrates Louvre Ma 59, Marcus Glyptothek (merkezin kopyaları), Aristoteles Altemps,
Seneca Berlin ikili hermesi (adı yazılı tek güvenilir portre), Epiktetos 1715 gravürü (tasavvur: antik portresi yok).
Çalıştır: python3 kapak/buste/yap_c.py → kapak/C.jpg + kapak/test_C.jpg"""
import os, subprocess
import numpy as np
from PIL import Image, ImageFilter

B = os.path.dirname(os.path.abspath(__file__)); K = os.path.dirname(B); F = os.path.dirname(os.path.dirname(K))
# sıra serinin sırası; kırpma (x0, y0, x1, y1) kaynağın oranı olarak, yüz kartın üst üçte birinde
KART = [
    ('sokrates', f'{F}/sokrates/kapak/kaynak_buste.jpg', (0.08, 0.10, 0.82, 0.83), True),
    ('epiktetos', f'{B}/kaynak_epiktetos.jpg', (0.445, 0.160, 0.705, 0.388), False),
    ('seneca', f'{B}/kaynak_seneca.jpg', (0.20, 0.07, 0.70, 0.66), False),
    ('marcus', f'{F}/marcus/kapak/kaynak_buste.jpg', (0.19, 0.055, 0.61, 0.445), False),
    ('aristoteles', f'{B}/kaynak_aristoteles.jpg', (0.16, 0.05, 0.86, 0.80), False),
]
W, H = 1920, 1080
ZEMIN = np.array([23, 33, 60.]); GOLGE = np.array([14, 20, 40.]); ISIK = np.array([243, 234, 215.])
VURGU_ISIK = np.array([236, 150, 92.]); VURGU_GOLGE = np.array([40, 22, 18.])
KX0, KGAP, KY0, KY1 = 30, 14, 430, 990


def kart(path, box, vurgu, w, h, tohum):
    im = Image.open(path).convert('L'); x0, y0, x1, y1 = box
    im = im.crop((int(x0 * im.width), int(y0 * im.height), int(x1 * im.width), int(y1 * im.height)))
    # kartın oranına göre ortadan kırp
    r = w / h
    if im.width / im.height > r:
        nw = int(im.height * r); im = im.crop(((im.width - nw) // 2, 0, (im.width - nw) // 2 + nw, im.height))
    else:
        nh = int(im.width / r); im = im.crop((0, 0, im.width, nh))
    im = im.resize((w, h), Image.LANCZOS).filter(ImageFilter.UnsharpMask(2, 60, 2))
    L = np.asarray(im).astype(float)
    lo, hi = np.percentile(L, 4), np.percentile(L, 99.3)
    t = np.clip((L - lo) / (hi - lo), 0, 1) ** 1.2
    t = np.clip(t + np.random.default_rng(tohum).normal(0, .035, t.shape), 0, 1)
    # kenar kararması: kart kenarındaki fon (duvar, müze) sönsün, yüz öne çıksın
    yy, xx = np.mgrid[0:h, 0:w]
    v = np.exp(-(((xx - w / 2) / (w * .62)) ** 2 + ((yy - h * .40) / (h * .62)) ** 2)) ** .9
    t = t * (.35 + .65 * v)
    g, i = (VURGU_GOLGE, VURGU_ISIK) if vurgu else (GOLGE, ISIK)
    return (g + (i - g) * t[..., None]).clip(0, 255).astype('uint8')


def zemin():
    c = np.tile(ZEMIN, (H, W, 1)) + np.random.default_rng(7).normal(0, 3, (H, W, 1))
    n = len(KART); kw = (W - 2 * KX0 - (n - 1) * KGAP) // n; kh = KY1 - KY0
    for j, (ad, path, box, vurgu) in enumerate(KART):
        x = KX0 + j * (kw + KGAP)
        c[KY0:KY1, x:x + kw] = kart(path, box, vurgu, kw, kh, 11 + j)
    Image.fromarray(c.clip(0, 255).astype('uint8')).save(f'{K}/_C_zemin.jpg', quality=95)


HTML = """<!doctype html><meta charset=utf-8><style>
@font-face{font-family:B;src:url(../levha/fonts/BebasNeue-latin-ext.woff2);unicode-range:U+0100-02BA}
@font-face{font-family:B;src:url(../levha/fonts/BebasNeue-latin.woff2);unicode-range:U+0000-00FF}
body{margin:0}.k{position:relative;width:1920px;height:1080px;overflow:hidden;background:url(_C_zemin.jpg)}
.t{position:absolute;left:44px;top:44px;font-family:B;font-size:190px;color:#F3EAD7;line-height:.92;letter-spacing:4px}
.v{color:#E07E40}</style>
<div class=k id=C><div class=t>BİRİ <span class=v>KALDI.</span><br>BİRİ KAÇTI.</div></div>"""


def cek():
    open(f'{K}/_c.html', 'w').write(HTML)
    js = f"""const {{chromium}}=require('playwright');(async()=>{{const b=await chromium.launch({{args:['--allow-file-access-from-files']}});
const p=await b.newPage({{viewport:{{width:1920,height:1080}}}});await p.goto('file://{K}/_c.html');await p.evaluate(()=>document.fonts.ready);await p.waitForTimeout(600);
await (await p.$('#C')).screenshot({{path:'{K}/_C.png'}});await b.close();}})()"""
    subprocess.run(['node', '-e', js], check=True)
    im = Image.open(f'{K}/_C.png').convert('RGB')
    im.resize((1280, 720), Image.LANCZOS).save(f'{K}/C.jpg', quality=90)
    s = Image.new('RGB', (1280 + 20 + 246, 720 + 200), '#202020'); s.paste(Image.open(f'{K}/C.jpg'), (0, 0)); y = 0
    for w, h in ((246, 138), (168, 94), (120, 68)):
        s.paste(im.resize((w, h), Image.LANCZOS), (1300, y)); y += h + 20
    s.paste(im.convert('L').resize((246, 138), Image.LANCZOS).convert('RGB'), (1300, y)); s.save(f'{K}/test_C.jpg', quality=88)
    a = np.asarray(im.resize((160, 90), Image.LANCZOS), dtype=np.float32) / 255
    print('C', f'{os.path.getsize(f"{K}/C.jpg") / 1e6:.2f} MB', f'parlaklık {((0.2126 * a[..., 0] + 0.7152 * a[..., 1] + 0.0722 * a[..., 2]) * 100).mean():.1f}')
    for f in ('_c.html', '_C.png', '_C_zemin.jpg'): os.remove(f'{K}/{f}')


if __name__ == '__main__':
    zemin(); cek()
