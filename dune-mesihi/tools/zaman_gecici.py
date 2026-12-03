#!/usr/bin/env python3
"""Geçici zaman çizelgesi (ses dosyaları gelmeden): vo/kelimeler.json'daki ElevenLabs kelime zamanlarından,
her bölüm için seçilen çekimle (varsayılan a) bölümleri GAP sn arayla dizer. Her segment kendi [calmly] etiketiyle
başladığı için segment sınırı etiketlerden çıkar. → timeline.js (CUES, WORDS, DUR). build_vo ses gelince aynı biçimde
gerçek çizelgeyi yazar. Kullanım: python3 tools/zaman_gecici.py [sec.json]"""
import json, os, re, sys
ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
kel = json.load(open(os.path.join(ROOT, 'vo', 'kelimeler.json')))
bol = json.load(open(os.path.join(ROOT, 'vo', 'bolumler.json')))
sec = json.load(open(sys.argv[1])) if len(sys.argv) > 1 else {}
GAP, BAS, KUYRUK = 0.7, 0.5, 20.0
def norm(w): return re.sub(r"[^\wçğıöşü]", '', w.lower().replace('İ', 'i').replace('I', 'ı').lower().replace('â', 'a').replace('î', 'i').replace('û', 'u'))
cues, words, t0 = {}, [], BAS
for k, b in enumerate(bol):
    ad = f"{b['onek']}_{sec.get(b['onek'], 'a')}"
    ws = kel[ad]['kelimeler']; ids = b['ids']; i = -1
    for w, s, e in ws:
        if w.startswith('['):
            i += 1; continue
        sid = ids[i]
        c = cues.setdefault(sid, {'s': round(t0 + s, 3), 'e': round(t0 + e, 3), 'sec': k})
        c['e'] = round(t0 + e, 3)
        words.append({'id': sid, 'w': norm(w), 's': round(t0 + s, 3), 'e': round(t0 + e, 3)})
    assert i + 1 == len(ids), (ad, i + 1, len(ids))
    t0 += kel[ad]['sure'] + GAP
# bitiş ekranı son 20 sn: 'ekranda' sözcüğü onun içinde başlasın (Sokrates dersi) → DUR = ekranda + 19,9
ek = [w for w in words if w['w'].startswith('ekranda')][-1]['s']
dur = round(ek + KUYRUK - 0.1, 2)
with open(os.path.join(ROOT, 'timeline.js'), 'w') as f:
    f.write('// GEÇİCİ: tools/zaman_gecici.py (kelimeler.json, ses dosyası yok). build_vo gelince yenilenir.\n')
    f.write('window.CUES = ' + json.dumps(cues, ensure_ascii=False) + ';\n')
    f.write('window.WORDS = ' + json.dumps(words, ensure_ascii=False) + ';\n')
    f.write(f'window.DUR = {dur};\n')
e = [w for w in words if w['w'].startswith('ekranda')][-1]['s']
print('segment', len(cues), 'kelime', len(words), 'DUR', dur, '| ekranda', e, '≥ DUR−20 =', round(dur - 20, 2), 'OK' if e >= dur - 20 - 1e-6 else 'DIŞARIDA')
print('B01 başlangıcı (hikâye):', cues['B01']['s'])
