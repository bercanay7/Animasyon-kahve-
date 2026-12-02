#!/usr/bin/env python3
"""Rakip akış testi: kapağımız, aynı konudaki gerçek videoların kapakları arasında nasıl duruyor?

Neden (2 Aralık 2026, `analiz/2026-12-02-hikaye-ve-kapak-formatlari.md`): test setindeki mobil akış taklidi kapağı
boş gri kutuların yanına koyuyor. Ana sayfada ve aramada kapak ise aynı konudaki başka kapakların arasında görülür;
"etraftaki 11 kapağa benzememek" ancak onların yanında ölçülür.

Ne yapar:
  - YouTube aramasından (hl=tr, gl=TR) ilk N videonun kimliğini, başlığını, süresini, kanalını alır;
  - kapaklarını (mqdefault, 320×180) indirir;
  - iki sayfa çizer: koyu mobil akış (kapağımız 2. sırada) ve 3×3 ızgara (kapağımız ortada);
  - her kapak için ortalama parlaklık, kontrast (parlaklığın std'si), doygunluk ve baskın renk tonunu ölçer;
    kapağımızın rakip medyanından farkını ve en yakın komşusuna renk uzaklığını yazar;
  - rakip başlıkları listeler (başlık kalıbı da ayrışıyor mu?).
Araç işaret koyar, karar vermez. Tıklanmayı tahmin etmez.

Telif: rakip kapakları yalnız yerel karşılaştırma içindir. Çıktı sayfası depoya girmez (`.gitignore`: `*rakip_akis*`),
yayımlanmaz, paylaşılmaz.

Kullanım:
  python3 araclar/kapak/rakip_akis.py "çernobil" cernobil/kapak/A.jpg \
      --baslik "Çernobil'in Çayı: Sen İçer miydin?" --sure 13:20 --cikti /tmp/... [--n 8]
"""
import argparse, io, json, os, re, sys, urllib.parse, urllib.request
import numpy as np
from PIL import Image, ImageDraw, ImageFont

H = {'User-Agent': 'Mozilla/5.0', 'Accept-Language': 'tr-TR,tr;q=0.9'}
FONT = '/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf'
FONT_B = '/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf'


def font(px, kalin=False):
    try:
        return ImageFont.truetype(FONT_B if kalin else FONT, px)
    except OSError:
        return ImageFont.load_default()


def ara(q, n):
    u = 'https://www.youtube.com/results?hl=tr&gl=TR&search_query=' + urllib.parse.quote(q)
    t = urllib.request.urlopen(urllib.request.Request(u, headers=H), timeout=20).read().decode('utf-8', 'replace')
    m = re.search(r'var ytInitialData = (\{.*?\});</script>', t, re.S)
    if not m:
        return []
    out = []

    def gez(o):
        if isinstance(o, dict):
            if 'videoRenderer' in o:
                v = o['videoRenderer']
                out.append({
                    'id': v.get('videoId'),
                    'baslik': ''.join(r.get('text', '') for r in v.get('title', {}).get('runs', [])),
                    'sure': v.get('lengthText', {}).get('simpleText', ''),
                    'kanal': (v.get('ownerText', {}).get('runs') or [{}])[0].get('text', ''),
                    'izlenme': v.get('viewCountText', {}).get('simpleText', ''),
                })
            for x in o.values():
                gez(x)
        elif isinstance(o, list):
            for x in o:
                gez(x)
    gez(json.loads(m.group(1)))
    return [v for v in out if v['id']][:n]


def kapak_indir(vid):
    b = urllib.request.urlopen(urllib.request.Request(f'https://i.ytimg.com/vi/{vid}/mqdefault.jpg', headers=H), timeout=20).read()
    return Image.open(io.BytesIO(b)).convert('RGB').resize((320, 180), Image.LANCZOS)


def olc(img):
    a = np.asarray(img.resize((160, 90), Image.LANCZOS).convert('RGB'), dtype=np.float32) / 255
    L = (0.2126 * a[..., 0] + 0.7152 * a[..., 1] + 0.0722 * a[..., 2]) * 100
    hsv = np.asarray(img.resize((160, 90), Image.LANCZOS).convert('HSV'), dtype=np.float32)
    s = hsv[..., 1] / 255; h = hsv[..., 0] / 255 * 360
    dolu = s > .25   # baskın ton yalnız doygun piksellerden
    if dolu.sum() > 50:
        ac = np.deg2rad(h[dolu]); w = s[dolu]
        ton = (np.rad2deg(np.arctan2((np.sin(ac) * w).sum(), (np.cos(ac) * w).sum())) + 360) % 360
    else:
        ton = None
    return {'L': float(L.mean()), 'kontrast': float(L.std()), 'doygun': float(s.mean() * 100),
            'ton': ton, 'renk': a.reshape(-1, 3).mean(0) * 255}


def ton_adi(t):
    if t is None:
        return 'renksiz'
    for sinir, ad in ((20, 'kırmızı'), (45, 'turuncu'), (70, 'sarı'), (160, 'yeşil'), (200, 'camgöbeği'),
                      (255, 'mavi'), (290, 'mor'), (340, 'pembe'), (361, 'kırmızı')):
        if t < sinir:
            return ad


def satir(d, x, y, w, metin, f, renk, en_cok=2):
    kel, satirlar, s = metin.split(), [], ''
    for k in kel:
        if d.textlength((s + ' ' + k).strip(), font=f) > w:
            satirlar.append(s); s = k
        else:
            s = (s + ' ' + k).strip()
    satirlar.append(s)
    if len(satirlar) > en_cok:
        satirlar = satirlar[:en_cok]; satirlar[-1] = satirlar[-1][:-2] + '…'
    for i, s in enumerate(satirlar):
        d.text((x, y + i * (f.size + 4)), s, fill=renk, font=f)
    return len(satirlar)


def mobil_akis(ogeler):
    G = 390; th = round(G * 9 / 16); oh = th + 92
    P = Image.new('RGB', (G, oh * len(ogeler)), (15, 15, 15)); d = ImageDraw.Draw(P)
    for i, o in enumerate(ogeler):
        y = i * oh
        P.paste(o['img'].resize((G, th), Image.LANCZOS), (0, y))
        f = font(12, True); tw = d.textlength(o['sure'] or '0:00', font=f)
        d.rounded_rectangle([G - tw - 16, y + th - 24, G - 6, y + th - 6], 4, fill=(0, 0, 0))
        d.text((G - tw - 11, y + th - 22), o['sure'] or '0:00', fill=(255, 255, 255), font=f)
        d.ellipse([12, y + th + 10, 46, y + th + 44], fill=(70, 62, 48))
        n = satir(d, 58, y + th + 10, G - 70, o['baslik'], font(15, True), (241, 241, 241))
        d.text((58, y + th + 12 + n * 19), (o['kanal'] + ' · ' + o['izlenme'])[:52], fill=(170, 170, 170), font=font(12))
        if o.get('biz'):
            d.rectangle([1, y + 1, G - 2, y + th - 2], outline=(0, 230, 255), width=4)
            d.rectangle([0, y, 44, y + 20], fill=(0, 230, 255)); d.text((6, y + 2), 'BİZ', fill=(0, 0, 0), font=font(13, True))
    return P


def izgara(ogeler):
    w, h = 320, 180; P = Image.new('RGB', (3 * w + 4 * 16, 3 * (h + 54) + 16), (15, 15, 15)); d = ImageDraw.Draw(P)
    for i, o in enumerate(ogeler[:9]):
        x = 16 + (i % 3) * (w + 16); y = 16 + (i // 3) * (h + 54)
        P.paste(o['img'], (x, y))
        satir(d, x, y + h + 6, w, o['baslik'], font(13, True), (235, 235, 235))
        if o.get('biz'):
            d.rectangle([x - 3, y - 3, x + w + 2, y + h + 2], outline=(0, 230, 255), width=4)
            d.rectangle([x - 3, y - 3, x + 41, y + 17], fill=(0, 230, 255)); d.text((x + 3, y), 'BİZ', fill=(0, 0, 0), font=font(13, True))
    return P


def main():
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument('sorgu'); ap.add_argument('kapak')
    ap.add_argument('--baslik', default='Başlık'); ap.add_argument('--sure', default='12:00')
    ap.add_argument('--n', type=int, default=8); ap.add_argument('--cikti', default='.'); ap.add_argument('--ad')
    a = ap.parse_args(); os.makedirs(a.cikti, exist_ok=True)
    ad = a.ad or os.path.splitext(os.path.basename(a.kapak))[0]

    rakip = ara(a.sorgu, a.n)
    if not rakip:
        sys.exit('arama sonucu alınamadı')
    for r in rakip:
        try:
            r['img'] = kapak_indir(r['id'])
        except Exception:
            r['img'] = Image.new('RGB', (320, 180), (60, 60, 60))
    biz = {'img': Image.open(a.kapak).convert('RGB').resize((320, 180), Image.LANCZOS), 'baslik': a.baslik,
           'sure': a.sure, 'kanal': 'Zaman Kuryesi', 'izlenme': '—', 'biz': True}

    mob = mobil_akis([rakip[0], biz] + rakip[1:3])
    izg = izgara(rakip[:4] + [biz] + rakip[4:8])
    P = Image.new('RGB', (mob.width + izg.width + 60, max(mob.height, izg.height) + 60), (34, 34, 34))
    d = ImageDraw.Draw(P)
    d.text((20, 14), 'mobil akış, koyu', fill=(230, 230, 230), font=font(16, True))
    d.text((mob.width + 40, 14), f'"{a.sorgu}" araması, 3×3 ızgara (camgöbeği çerçeve: bizim)', fill=(230, 230, 230), font=font(16, True))
    P.paste(mob, (20, 44)); P.paste(izg, (mob.width + 40, 44))
    hedef = os.path.join(a.cikti, ad + '_rakip_akis.jpg'); P.save(hedef, quality=86)

    ob = olc(biz['img']); orr = [olc(r['img']) for r in rakip]
    med = {k: float(np.median([o[k] for o in orr])) for k in ('L', 'kontrast', 'doygun')}
    uz = [float(np.linalg.norm(ob['renk'] - o['renk'])) for o in orr]
    tonlar = [ton_adi(o['ton']) for o in orr]
    ayni_ton = sum(t == ton_adi(ob['ton']) for t in tonlar)
    yaz = [
        f'sorgu: "{a.sorgu}" · {len(rakip)} rakip kapak',
        f'parlaklık: biz {ob["L"]:.0f} · rakip medyan {med["L"]:.0f} (fark {ob["L"] - med["L"]:+.0f})',
        f'kontrast: biz {ob["kontrast"]:.0f} · rakip medyan {med["kontrast"]:.0f} (fark {ob["kontrast"] - med["kontrast"]:+.0f})',
        f'doygunluk: biz %{ob["doygun"]:.0f} · rakip medyan %{med["doygun"]:.0f} (fark {ob["doygun"] - med["doygun"]:+.0f})',
        f'baskın ton: biz {ton_adi(ob["ton"])} · rakiplerde {", ".join(tonlar)} → aynı tonda {ayni_ton} rakip',
        f'ortalama renge en yakın rakip: {min(uz):.0f} birim (RGB; 30 altı "renk olarak ayrışmıyor" işareti)',
        'rakip başlıklar:',
    ] + [f'  {i + 1}. {r["baslik"]}  [{r["kanal"]}, {r["sure"]}, {r["izlenme"]}]' for i, r in enumerate(rakip)]
    with open(os.path.join(a.cikti, ad + '_rakip_akis.txt'), 'w') as f:
        f.write('\n'.join(yaz) + '\n')
    print(hedef); print('\n'.join('  ' + s for s in yaz))


if __name__ == '__main__':
    main()
