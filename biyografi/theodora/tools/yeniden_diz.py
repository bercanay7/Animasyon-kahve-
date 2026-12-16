"""Yeniden kurgu (16 Aralık): zaman eşlemesi (WARP). Kilitli film (zaman/eski/: timeline, film, planlar) olduğu gibi kalır;
yeni sıradaki her an, eski filmdeki karşılığı olan ana eşlenir. Planlar, kamera, sözcüğe bağlı eylemler değişmez.
- Bir cümlenin konuşma kısmı eski filmde aynı klip olduğu için hız 1 ile eşlenir (eylem-sözcük senkronu korunur).
- Cümleden sonraki boşluk, eski filmdeki boşluğa doğrusal gerilerek eşlenir (yeni boşluk daha uzunsa yavaşlar; donma yok).
- Yeni cümleler (sira 'yeni'): tools/yeniden.json 'yeni' tarifindeki eski pencerelere eşlenir.
- Araya sokma ('ekle'): yeni bir sözcük aralığı eski filmin başka bir anına eşlenir (ör. E07 "affet"te kilisedeki iki adam).
Girdi: zaman/eski/timeline.js, timeline.js (yeni sıra; tools/build_vo.py), vo/sira_*.json, tools/yeniden.json.
Çıktı: zaman/yeni.js (window.WARP, window.WARP_DUR, window.WARP_ETIKET) + rapor.
Kullanım: python3 tools/yeniden_diz.py vo/sira_v3.json"""
import json, re, os, sys
ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__))); os.chdir(ROOT)
L = 0.2   # kesme ilk sözcükten 0,2 sn önce (zamanla.py)
ESKI_DUR = 644.0   # kilitli film süresi (ortak.js: soru 631,63'te biter, 12,4 sn bitiş)
def tl(p):
    s = open(p, encoding='utf-8').read()
    return (json.loads(re.search(r'window\.CUES = (\{.*?\});', s, re.S).group(1)), json.loads(re.search(r'window\.WORDS = (\[.*?\]);', s, re.S).group(1)),
            float(re.search(r'window\.DUR = ([\d.]+)', s).group(1)))
OC, OW, _ = tl('zaman/eski/timeline.js'); NC, NW, NDUR = tl('timeline.js')
SIRA = json.load(open(sys.argv[1] if len(sys.argv) > 1 else 'vo/sira_v3.json'))
R = json.load(open('tools/yeniden.json'))
FILM = {f['id']: f for f in json.load(open('zaman/eski/film.json'))['planlar']}
eski_sira = sorted(OC, key=lambda k: OC[k]['s'])
yeni_sira = [i for _, ids in SIRA['bolumler'] for i in ids]
assert yeni_sira == sorted(NC, key=lambda k: NC[k]['s']), 'timeline.js bu sıra dosyasıyla kurulmamış'
def o_next(sid):   # eski filmde cümleden sonraki cümlenin kesme anı (yoksa film sonu)
    k = eski_sira.index(sid); return OC[eski_sira[k + 1]]['s'] - L if k + 1 < len(eski_sira) else ESKI_DUR
def kaynak(spec):   # yeni cümle penceresi: {"cue": id, "ofs": sn} ya da {"plan": id, "ofs": sn} → eski mutlak sn
    if 'plan' in spec: return FILM[spec['plan']]['bas'] + spec.get('ofs', 0)
    return OC[spec['cue']]['s'] - L + spec.get('ofs', 0)
P = []   # parçalar: [n0, n1, o0, o1, etiket]
son_yeni = yeni_sira[-1]
for k, sid in enumerate(yeni_sira):
    n0 = NC[sid]['s'] - L if k else 0.0
    n1 = NC[yeni_sira[k + 1]]['s'] - L if k + 1 < len(yeni_sira) else None
    if sid in SIRA.get('yeni', {}):
        tarif = R['yeni'][sid]; top = sum(x['pay'] for x in tarif); t = n0
        for j, x in enumerate(tarif):
            d = (n1 - n0) * x['pay'] / top; o0 = kaynak(x)
            P.append([t, t + d, o0, o0 + d, f"{sid}:{x.get('plan') or x.get('cue')}"]); t += d
        continue
    o0 = OC[sid]['s'] - L if k else 0.0; ne = NC[sid]['e']; oe = OC[sid]['e']
    assert abs((ne - n0) - (oe - o0)) < .02 or k == 0, (sid, ne - n0, oe - o0)
    if n1 is None:   # son cümle: bitiş beklemesi eskisi kadar
        n1 = ne + (ESKI_DUR - oe); P.append([n0, ne, o0, oe, sid]); P.append([ne, n1, oe, ESKI_DUR, sid + ' son']); continue
    P.append([n0, ne, o0, o0 + (ne - n0), sid]); P.append([ne, n1, oe, o_next(sid), sid + ' boşluk'])
DUR = P[-1][1]
# araya sokma: yeni sözcük aralığı → eski an (hız 1). {"cue": id, "kelime": w, "sure": sn, "eski": {"plan"|"cue", "ofs"}}
for e in R.get('ekle', []):
    w = next(x for x in NW if x['id'] == e['cue'] and x['w'].startswith(e['kelime']))
    a = w['s'] - e.get('once', .3); b = a + e['sure']; o0 = kaynak(e['eski'])
    Q = []
    for p in P:
        if p[1] <= a or p[0] >= b: Q.append(p); continue
        f = lambda t: p[2] + (t - p[0]) * (p[3] - p[2]) / (p[1] - p[0])
        if p[0] < a: Q.append([p[0], a, p[2], f(a), p[4]])
        if not any(q[4] == 'ekle ' + e['cue'] for q in Q): Q.append([a, b, o0, o0 + (b - a), 'ekle ' + e['cue']])
        if p[1] > b: Q.append([b, p[1], f(b), p[3], p[4]])
    P = Q
# yeni zamanda ekran etiketleri: {"cue", "kelime", "metin", "sure"}
ET = []
EKLE_AN = []
for e in R.get('ekle', []):
    w = next(x for x in NW if x['id'] == e['cue'] and x['w'].startswith(e['kelime'])); a = w['s'] - e.get('once', .3); EKLE_AN.append((a, a + e['sure']))
for e in R.get('etiket', []):
    if 'ekle' in e: t0, t1 = EKLE_AN[e['ekle']][0] + .1, EKLE_AN[e['ekle']][1] - .05   # etiket araya sokulan planın içinde kalır (başka figürün üstüne düşmez)
    else:
        w = next(x for x in NW if x['id'] == e['cue'] and (x['w'].startswith(e['kelime']) or (x.get('d') or '').lower().startswith(e['kelime']))); t0, t1 = w['s'] - .1, w['s'] + e.get('sure', 2.6)
    ET.append({'t0': round(t0, 3), 't1': round(t1, 3), 'metin': e['metin'], 'alt': e.get('alt', ''), 'x': e.get('x', 140), 'y': e.get('y', 760), 'align': e.get('align', 'left')})
P = [[round(a, 3), round(b, 3), round(c, 3), round(d, 3), n] for a, b, c, d, n in P if b - a > .001]
open('zaman/yeni.js', 'w').write('// tools/yeniden_diz.py: yeni sıra → kilitli filmin zamanı (parça: [yeni0, yeni1, eski0, eski1, ad])\nwindow.WARP = ' + json.dumps(P, ensure_ascii=False)
                                 + ';\nwindow.WARP_DUR = ' + str(round(DUR, 3)) + ';\nwindow.WARP_ETIKET = ' + json.dumps(ET, ensure_ascii=False) + ';\n')
# rapor: süreksizlikler (eski zamanda sıçrama = yeni kesme) ve hız
f = lambda t: '%d:%04.1f' % (t // 60, t % 60)
print(f'yeni film {f(DUR)} ({DUR:.2f} sn); parça {len(P)}')
for a, b in zip(P, P[1:]):
    if abs(b[2] - a[3]) > .01: print(f'  kesme {f(b[0])}: eski {f(a[3])} → {f(b[2])}  ({a[4]} → {b[4]})')
for p in P:
    h = (p[3] - p[2]) / (p[1] - p[0])
    if abs(h - 1) > .05: print(f'  hız {h:.2f} {f(p[0])}–{f(p[1])} {p[4]}')
