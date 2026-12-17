#!/usr/bin/env python3
"""Seçilen çekimlerde cümle (segment) zamanlarını sessizliklerden çıkarır: vo/zaman.json.
Kelime zamanı değil, segment sınırı: beklenen sınır = karakter payı × süre; en yakın sessizlik ortasına oturtulur (tekdüze artan).
Kaba ama kredisiz; sesli animatik için yeterli. İnce kelime zamanı gerekirse seçilen çekimlerde ayrıca çıkarılır.
Kullanım: python3 tools/hizala.py   (seri-2/odysseia içinde)"""
import json, re, subprocess
B = json.load(open('vo/bolumler.json')); SEC = json.load(open('vo/secim.json'))['secim']
SEG = {s['id']: s for s in json.load(open('senaryo.json'))['segments']}
def sessizlik(f):
    o = subprocess.run(['ffmpeg', '-v', 'info', '-i', f, '-af', 'silencedetect=noise=-38dB:d=0.22', '-f', 'null', '-'], capture_output=True, text=True).stderr
    a = [float(x) for x in re.findall(r'silence_start: ([\d.]+)', o)]; b = [float(x) for x in re.findall(r'silence_end: ([\d.]+)', o)]
    d = len(subprocess.run(['ffmpeg', '-v', 'error', '-i', f, '-f', 's16le', '-ac', '1', '-ar', '44100', '-'], capture_output=True).stdout) / 88200  # çözülmüş gerçek süre (mp3 başlığındaki süre dosya başına ~0,04 sn uzun: birleştirmede 0,7 sn kayma, 17 Aralık)
    return list(zip(a, b[:len(a)])), d
ELLE = json.load(open('vo/zaman_elle.json'))['bit']
out, t0, rap = [], 0.0, []
for x in B:
    f = f"vo/{x['ad']}_{SEC[x['ad']]}.mp3"; sus, d = sessizlik(f)
    uz = [len(re.sub(r'^\[\w+\] ', '', SEG[i]['tts'])) + 6 for i in x['idler']]; top = sum(uz); kum = 0; son = 0.0; uyum = 0
    for n, i in enumerate(x['idler']):
        kum += uz[n]; bek = d * kum / top
        if n == len(x['idler']) - 1: bit = d
        else:
            ad = [(abs((a + b) / 2 - bek), (a + b) / 2, b - a) for a, b in sus if (a + b) / 2 > son + .4 and b - a >= .3]
            if ad and min(ad)[0] < 2.2: bit = min(ad)[1]; uyum += 1
            else: bit = bek
        if i in ELLE: bit = ELLE[i]
        out.append({'id': i, 'bolum': x['ad'], 'cekim': SEC[x['ad']], 'bas': round(son, 2), 'bit': round(bit, 2), 'film_bas': round(t0 + son, 2), 'film_bit': round(t0 + bit, 2)}); son = bit
    rap.append((x['ad'], len(x['idler']), uyum, round(d, 2), len(sus))); t0 += d
json.dump({'not': 'Segment zamanları sessizlikten (tools/hizala.py); film_* bölümler arasında boşluk olmadan ardışık dizilişe göre. Kaba hizalama.', 'toplam': round(t0, 2), 'segment': out}, open('vo/zaman.json', 'w'), ensure_ascii=False, indent=1)
for r in rap: print('%s  %2d segment, %2d sınır sessizliğe oturdu (%d olası), süre %.1f, sessizlik %d' % (r[0], r[1], r[2], r[1] - 1, r[3], r[4]))
print('toplam', round(t0, 1))
