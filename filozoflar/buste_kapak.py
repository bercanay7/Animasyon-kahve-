#!/usr/bin/env python3
"""Üçüncü kapak (C): kamu malı büst fotoğrafı, büyük yüz, iki tonlu baskı + gren, tek renk zemin.

Deneme (4 Aralık): "tanınan yüz konuyu satar" iddiası kendi verimizle sınanıyor. C, A ile aynı yazıyı taşır;
A ile C arasındaki tek fark görüntü (filmin vazo figürü ↔ gerçek büst). Bkz. analiz/2026-12-04-otorite-yuzu.md.

Kullanım: python3 filozoflar/buste_kapak.py sokrates|marcus
Kaynak fotoğraflar (kamu malı, araclar/ASSETS.md): filozoflar/<ad>/kapak/kaynak_buste.jpg
"""
import os, subprocess, sys
import numpy as np
from PIL import Image, ImageFilter

KOK = os.path.dirname(os.path.abspath(__file__))

AYAR = {
    'sokrates': dict(
        # Louvre Ma 59 (Roma kopyası, Lysippos tipi); foto Eric Gaba 2005, kamu malı
        esik=95, kesim=0.905, yukseklik=1220, x=1110, y=-30, ayna=False,
        zemin=(23, 33, 60), golge=(16, 24, 46), isik=(243, 234, 215),
        yazi='KAÇABİLİRDİ.<br><span style="color:#E07E40">KAÇMADI.</span>', boy=300),
    'marcus': dict(
        # Glyptothek München; foto Bibi Saint-Pol 2007, kamu malı
        esik=None, kesim=0.77, yukseklik=1180, x=990, y=10, ayna=False,
        zemin=(92, 34, 26), golge=(50, 18, 14), isik=(243, 234, 215),
        yazi='<span style="color:#E2B04F">KENDİNE</span><br>YAZDI', boy=300),
}


def gren(h, w, tohum):
    r = np.random.default_rng(tohum)          # tohumlu: her çalıştırmada aynı kapak
    return r.normal(0, 1, (h, w))


def zemin(ad):
    a = AYAR[ad]; K = f'{KOK}/{ad}/kapak'
    im = Image.open(f'{K}/kaynak_buste.jpg').convert('RGB')
    if a['ayna']: im = im.transpose(Image.FLIP_LEFT_RIGHT)
    im = im.crop((0, 0, im.width, int(im.height * a['kesim'])))        # kaide dışarıda
    s = a['yukseklik'] / im.height
    im = im.resize((int(im.width * s), a['yukseklik']), Image.LANCZOS)
    L = np.asarray(im.convert('L')).astype(float)
    if os.path.exists(f'{K}/kaynak_maske.png'):
        # karmaşık fon (Marcus: mozaik): GrabCut maskesi önceden üretilir (kaynak_maske.png, aynı kırpma)
        m = Image.open(f'{K}/kaynak_maske.png').convert('L')
        if a['ayna']: m = m.transpose(Image.FLIP_LEFT_RIGHT)
        m = m.crop((0, 0, m.width, int(m.height * a['kesim']))).resize(im.size, Image.LANCZOS)
        m = m.filter(ImageFilter.MinFilter(3)).filter(ImageFilter.GaussianBlur(2))
    else:
        # maske: koyu fon ↔ açık mermer; eşik + yumuşatma
        esik = a['esik'] if a['esik'] is not None else np.percentile(L, 35)
        m = Image.fromarray(((L > esik) * 255).astype('uint8'))
        m = m.filter(ImageFilter.MedianFilter(9)).filter(ImageFilter.MinFilter(5)).filter(ImageFilter.MaxFilter(5))
        m = m.filter(ImageFilter.GaussianBlur(3))
    M = np.asarray(m).astype(float) / 255
    yy = np.arange(M.shape[0])[:, None] / M.shape[0]
    M = M * np.clip((1 - yy) / 0.12, 0, 1)                                # alt kenarda erime
    # iki ton: gölge → zemin koyusu, ışık → fildişi; kontrast eğrisi
    t = np.clip((L - np.percentile(L[M > .5], 3)) / (np.percentile(L[M > .5], 99) - np.percentile(L[M > .5], 3)), 0, 1)
    t = t ** 1.15
    g, i_ = np.array(a['golge'], float), np.array(a['isik'], float)
    buste = g + (i_ - g) * t[..., None]
    H, W = 1080, 1920
    c = np.ones((H, W, 3)) * np.array(a['zemin'], float)
    yy, xx = np.mgrid[0:H, 0:W]
    c *= (1 - 0.35 * np.clip(((xx - 1450) ** 2 + (yy - 520) ** 2) ** .5 / 1300, 0, 1))[..., None]   # kenarlar koyulaşır
    x0, y0 = a['x'], a['y']
    hb, wb = buste.shape[:2]
    ys, xs = max(0, y0), max(0, x0); ye, xe = min(H, y0 + hb), min(W, x0 + wb)
    bb = buste[ys - y0:ye - y0, xs - x0:xe - x0]; mm = M[ys - y0:ye - y0, xs - x0:xe - x0, None]
    c[ys:ye, xs:xe] = c[ys:ye, xs:xe] * (1 - mm) + bb * mm
    c += gren(H, W, 7)[..., None] * 9                                      # baskı greni
    Image.fromarray(c.clip(0, 255).astype('uint8')).save(f'{K}/C_zemin.jpg', quality=94)


def cek(ad):
    a = AYAR[ad]; K = f'{KOK}/{ad}/kapak'
    font = os.path.relpath(f'{KOK}/../ran/fonts', K)
    html = f"""<html><head><style>
@font-face{{font-family:B;src:url('{font}/BebasNeue-latin-ext.woff2')}}
@font-face{{font-family:B;src:url('{font}/BebasNeue-latin.woff2')}}
body{{margin:0}} #C{{position:relative;width:1920px;height:1080px;background:url('C_zemin.jpg')}}
.t{{position:absolute;left:84px;top:60px;font-family:B;line-height:.9;color:#F3EAD7;text-shadow:0 6px 24px rgba(0,0,0,.45)}}
</style></head><body><div id="C"><div class="t" style="font-size:{a['boy']}px">{a['yazi']}</div></div></body></html>"""
    tmp = f'{K}/_c_tmp.html'; open(tmp, 'w').write(html)
    js = f"""const {{chromium}}=require('playwright');(async()=>{{const b=await chromium.launch({{args:['--allow-file-access-from-files']}});
const p=await b.newPage({{viewport:{{width:1920,height:1080}}}});await p.goto('file://{tmp}');await p.waitForTimeout(1200);
const w=await p.evaluate(()=>document.querySelector('.t').getBoundingClientRect().right);console.log('yazi_sag',Math.round(w));
await (await p.$('#C')).screenshot({{path:'{K}/_C.png'}});await b.close();}})()"""
    subprocess.run(['node', '-e', js], check=True)
    os.remove(tmp)
    im = Image.open(f'{K}/_C.png').convert('RGB'); os.remove(f'{K}/_C.png')
    im.resize((1280, 720), Image.LANCZOS).save(f'{K}/C.jpg', quality=90)
    s = Image.new('RGB', (1636, 720), '#222'); s.paste(Image.open(f'{K}/C.jpg'), (0, 0))
    for (w, h), y in (((336, 188), 0), ((168, 94), 220), ((120, 68), 340)):
        s.paste(im.resize((w, h), Image.LANCZOS), (1300, y))
    s.save(f'{K}/test_C.jpg', quality=88)
    print(ad, f'{os.path.getsize(f"{K}/C.jpg") / 1e6:.2f} MB')


if __name__ == '__main__':
    for ad in sys.argv[1:]:
        zemin(ad); cek(ad)
