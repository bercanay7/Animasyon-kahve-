"""Ses gelmeden önce kaba saat: senaryodan cümle ve kelime zamanlarını kestirir → film/saat.json
Gerçek ses gelince zamanla.py aynı dosyayı kelime kelime yazar; film tek bu dosyadan okur."""
import re, json, pathlib, sys
K = pathlib.Path(__file__).resolve().parent.parent
HIZ = 14.2           # karakter/sn (Emrullah'ın önceki filmlerdeki ortalamasına yakın)
ARA = {'nokta': .42, 'cumle': .55, 'bolum': 1.6}
NEFES = {'A03': .9, 'A05': 3.4, 'A06': 3.2, 'B02': 1.2, 'B03': 1.6, 'C03': 3.0, 'E08': 2.6, 'H11': 4.0, 'I02': 5.0, 'I07': 4.0}
t, out, once = 1.6, {}, None
for l in (K / 'senaryo.md').read_text(encoding='utf-8').split('\n'):
    m = re.match(r'^- ([A-I]\d+) ([ES]) (.*)', l)
    if not m: continue
    ad, kim, s = m.groups()
    if once and once[0] != ad[0]: t += ARA['bolum']
    k = []; bas = t
    for w in s.split():
        d = (len(w) + 1) / HIZ; k.append([w, round(t, 3), round(t + d, 3)]); t += d
        if w[-1] in '.?!:': t += ARA['nokta']
        elif w[-1] == ',': t += .16
    out[ad] = {'kim': kim, 'bas': round(bas, 3), 'son': round(k[-1][2], 3), 'soz': s, 'k': k}
    t = k[-1][2] + ARA['cumle'] + NEFES.get(ad, 0); once = ad
(K / 'film' / 'saat.json').write_text(json.dumps({'tur': 'kaba', 'sure': round(t + 6, 2), 'c': out}, ensure_ascii=False), encoding='utf-8')
print('süre', round(t + 6, 1), 'sn', {a: out[a]['bas'] for a in ('A01', 'B01', 'C01', 'D01', 'E01', 'F01', 'G01', 'H01', 'I01')})
