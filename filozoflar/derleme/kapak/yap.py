#!/usr/bin/env python3
"""Derleme kapakları (kapak sistemi: yazı sol üst, figür sağ, Bebas fildişi, tek vurgu = kâsenin turuncusu).
A "BİRİ KALDI. / BİRİ KAÇTI."  : Sokrates'e kâse uzatılıyor (P070, 492,2 sn; aynalı; Sokrates kapağının P070:0.70 karesinden farklı an)
B "İLKİ / ZEHİRDİ"              : yalnız kâse ve uzatan el (aynı karenin yakın kırpımı; kanıt nesnesi)
Kaynak kare (yeni çizim yok; filmin karesi, 2× çözünürlük, Sokrates teslimindeki gölge eğrisiyle):
  cd is/sokrates && node tools/kare.js /tmp/kk --rs=2 --mb=1 --notext --jpg k=492.2 → kapak/kaynak_P070_492.2_rs2.jpg
Çalıştır: python3 kapak/yap.py → A.jpg, B.jpg (1280×720) + test_A.jpg, test_B.jpg (tam boy, 246, 168, 120, gri)"""
import os, subprocess
import numpy as np
from PIL import Image, ImageDraw, ImageOps

K = os.path.dirname(os.path.abspath(__file__))
SRC = f'{K}/kaynak_P070_492.2_rs2.jpg'
VURGU = '#E07E40'


def egri(im):  # Sokrates teslim eğrisi: curves=all='0/0 0.06/0.085 0.2/0.27 0.45/0.53 0.75/0.8 1/1'
    x = [0, .06, .2, .45, .75, 1]; y = [0, .085, .27, .53, .8, 1]
    a = np.asarray(im).astype(float) / 255
    return Image.fromarray((np.interp(a, x, y) * 255).clip(0, 255).astype('uint8'))


def zeminler():
    im = egri(Image.open(SRC).convert('RGB'))                      # 3840×2160
    # A: bütün kare aynalı (Sokrates sağda, yüzü yazıya), %78, sağ alta; boşalan sol üst karenin koyu zeminiyle dolar
    a = ImageOps.mirror(im).resize((1920, 1080), Image.LANCZOS)
    arr = np.asarray(a).astype(float)
    base = np.tile(arr[:, :40].mean(axis=(0, 1)), (1080, 1920, 1))
    yy, xx = np.mgrid[0:1080, 0:1920]
    g = np.exp(-(((xx - 900) / 700) ** 2 + ((yy - 640) / 420) ** 2))[..., None]
    base = base * (1 - g * .5) + np.array([40, 54, 92.]) * g * .5
    c = Image.fromarray(base.clip(0, 255).astype('uint8'))
    k = .70; sm = a.resize((int(1920 * k), int(1080 * k)), Image.LANCZOS)
    m = Image.new('L', sm.size, 255); d = ImageDraw.Draw(m)
    for i in range(140): d.rectangle([i, i, sm.width + 300, sm.height + 300], outline=int(255 * (i / 140) ** 1.5))
    c.paste(sm, (1920 - sm.width, 1080 - sm.height), m)
    c.save(f'{K}/_A_zemin.jpg', quality=94)
    for f in ('_A_zemin.jpg',):
        x = np.asarray(Image.open(f'{K}/{f}')).astype(float); l = x.mean(2, keepdims=True) / 255
        Image.fromarray((x + np.array([48, 64, 110.]) * (1 - l) ** 2.5).clip(0, 255).astype('uint8')).save(f'{K}/{f}', quality=94)
    # B: kâse yakın kırpımı (2× kaynaktan, büyütme yok): kâse sağ-ortada, el sağdan
    b = im.crop((1680, 465, 1680 + 2160, 465 + 1215)).resize((1920, 1080), Image.LANCZOS)  # yüz dışarıda; uzatan el sağda, alan avuç sol altta
    x = np.asarray(b).astype(float); l = x.mean(2, keepdims=True) / 255
    # merkez K3 notu: lacivert kaldırma koyu teni maviye çekip kolu "hayalet" gösteriyordu → ten tonları (R>B) kaldırmadan korunur, kol opak
    ten = np.clip((x[..., 0] - x[..., 2] - 6) / 14, 0, 1)
    from PIL import ImageFilter
    ten = (np.asarray(Image.fromarray((ten * 255).astype('uint8')).filter(ImageFilter.MaxFilter(5)).filter(ImageFilter.GaussianBlur(6))).astype(float) / 255)[..., None]
    y = x + np.array([48, 64, 110.]) * (1 - l) ** 2.5 * (1 - ten)
    y = y * (1 + .18 * ten)  # kol bir ton açılır ama kâseden koyu kalır (tek parlak odak)
    Image.fromarray(y.clip(0, 255).astype('uint8')).save(f'{K}/_B_zemin.jpg', quality=94)


HTML = """<!doctype html><meta charset=utf-8><style>
@font-face{font-family:B;src:url(../levha/fonts/BebasNeue-latin-ext.woff2);unicode-range:U+0100-02BA}
@font-face{font-family:B;src:url(../levha/fonts/BebasNeue-latin.woff2);unicode-range:U+0000-00FF}
body{margin:0;background:#111}.k{position:relative;width:1920px;height:1080px;overflow:hidden;background-size:cover}
.t{position:absolute;left:84px;top:52px;font-family:B;color:#F3EAD7;line-height:.9;letter-spacing:4px;text-shadow:0 6px 30px rgba(0,0,0,.55)}
.v{color:VURGU}</style>
<div class=k id=A style="background-image:url(_A_zemin.jpg)"><div class=t style="font-size:300px">BİRİ <span class=v>KALDI.</span><br>BİRİ KAÇTI.</div></div>
<div class=k id=B style="background-image:url(_B_zemin.jpg)"><div class=t style="font-size:250px;top:56px">İLKİ <span class=v>ZEHİRDİ</span></div></div>
"""


def cek():
    open(f'{K}/_k.html', 'w').write(HTML.replace('VURGU', VURGU))
    js = f"""const {{chromium}}=require('playwright');(async()=>{{const b=await chromium.launch({{args:['--allow-file-access-from-files']}});
const p=await b.newPage({{viewport:{{width:1920,height:2160}}}});await p.goto('file://{K}/_k.html');await p.evaluate(()=>document.fonts.ready);await p.waitForTimeout(800);
for(const id of ['A','B']){{await (await p.$('#'+id)).screenshot({{path:'{K}/_'+id+'.png'}});}}await b.close();}})()"""
    subprocess.run(['node', '-e', js], check=True)
    for k in 'AB':
        im = Image.open(f'{K}/_{k}.png').convert('RGB')
        im.resize((1280, 720), Image.LANCZOS).save(f'{K}/{k}.jpg', quality=90)
        s = Image.new('RGB', (1280 + 20 + 246, 720 + 200), '#202020')
        s.paste(Image.open(f'{K}/{k}.jpg'), (0, 0))
        y = 0
        for w, h in ((246, 138), (168, 94), (120, 68)):
            s.paste(im.resize((w, h), Image.LANCZOS), (1300, y)); y += h + 20
        g = im.convert('L').resize((246, 138), Image.LANCZOS).convert('RGB'); s.paste(g, (1300, y))
        s.save(f'{K}/test_{k}.jpg', quality=88)
        a = np.asarray(im.resize((160, 90), Image.LANCZOS), dtype=np.float32) / 255
        L = ((0.2126 * a[..., 0] + 0.7152 * a[..., 1] + 0.0722 * a[..., 2]) * 100).mean()
        print(k, f'{os.path.getsize(f"{K}/{k}.jpg") / 1e6:.2f} MB', f'parlaklık {L:.1f}')
    for f in ('_k.html', '_A.png', '_B.png', '_A_zemin.jpg', '_B_zemin.jpg'): os.remove(f'{K}/{f}')


if __name__ == '__main__':
    zeminler(); cek()
