#!/usr/bin/env python3
"""senaryo_kaynak.txt -> senaryo.json (sürüm A: ad ilk kez haykırışta) ve senaryo_B.json (ad A02'de bir kez, sonra Odysseus).
Kullanım: python3 tools/kur.py   (seri-2/odysseia içinde)"""
import json, re, os
K = os.path.join(os.path.dirname(__file__), 'senaryo_kaynak.txt')
seg = []
# Okunuş yazımları (yalnız tts; alt özgün yazımla kalır). DENENMEDİ: ses kapısında kısa deneme çekimiyle kulakla doğrulanacak (17 Aralık).
OKU = [('Polyphemos', 'Polifemos'), ('Aiolos', 'Ayolos'), ('Teiresias', 'Teyresias'), ('Eurylokhos', 'Evrilokos'), ('Skylla', 'Skilla'),
       ('Odysseus', 'Odisseus'), ('Akhalarız', 'Akalarız'), ('Laertes', 'Laertes'), ('Kirke', 'Kirke')]
# Okunuş kararı (17 Aralık; deneme çekimi vo/okunus_denemesi.md, Neon dinledi, merkez karar verdi): fonetik yazımların hepsi kalır.
# s ile biten adlarda kesme işareti TTS'te duraklama yaratıyor ("Laertes [duraklama] in"): yalnız tts'te kesme kaldırılır. alt (SRT, ekran) özgün yazımla.
KESME = re.compile(r"\b(Polifemos|Teyresias|Odisseus|Evrilokos|Ayolos|Laertes|Helios)['’](\w+)")
YOGUN = {'F03', 'H09', 'H10', 'H18', 'H19'}   # bağırılan doğrudan sözler
def oku(t, i=''):
    for a, b in OKU: t = t.replace(a, b)
    t = KESME.sub(r'\1\2', t)
    t = t.replace('«', '').replace('»', '')   # tırnak imi TTS'e gitmez (alt'ta kalır)
    return ('[intense] ' if i in YOGUN else '[calmly] ') + t   # kanalın düzeni: her cümlede ses etiketi (eleven_v4)
for l in open(K, encoding='utf8'):
    l = l.rstrip('\n')
    if not l or l.startswith('#'): continue
    i, oyun, kay, metin = l.split('|', 3)
    seg.append({'id': i, 'bolum': oyun, 'soru': None, 'tts': oku(metin, i), 'alt': metin, 'kaynak': kay})
def yaz(ad, segs, revizyon, notu):
    json.dump({'voice': 'Emrullah (ElevenLabs; voice_id creative_list_voices ile bulunur)', 'revizyon': revizyon, 'segments': segs, 'not': notu},
              open(ad, 'w', encoding='utf8'), ensure_ascii=False, indent=1)
yaz('senaryo.json', seg, 'taslak-A', 'Sürüm A: gerçek ad ilk kez haykırışta (H08); öncesinde "kaptan". Kaynak: Odysseia kitap.dize; denetim kaynak/DOGRULAMA.md.')
# Sürüm B: ad A02'de bir kez verilir, H08'e kadar "kaptan" yerine Odysseus
EK = [(r'\bKaptanla\b', "Odysseus'la"), (r'\bkaptanla\b', "Odysseus'la"), (r'\bKaptan\b', 'Odysseus'), (r'\bkaptan\b', 'Odysseus')]
segB = []
for s in seg:
    t = s['tts']
    if s['id'] == 'A02': t = 'Kaptanları Odysseus tek gemiyle karşı kıyıya geçti. On bir gemi geride bekledi.'
    else:
        for a, b in EK: t = re.sub(a, b, t)
    segB.append({**s, 'tts': t, 'alt': t})
yaz('senaryo_B.json', segB, 'taslak-B', 'Sürüm B: ad A02\'de bir kez verilir; sonra "Odysseus".')
kar = sum(len(s['tts']) for s in seg); kel = sum(len(s['tts'].split()) for s in seg)
print(f'{len(seg)} segment, {kel} kelime, {kar} karakter; ~{kar/14.5/60:.1f} dk (14,5 karakter/sn); iki çekim ~{2*kar} kredi')
from collections import OrderedDict
o = OrderedDict()
for s in seg: o.setdefault(s['bolum'], [0, 0]); o[s['bolum']][0] += len(s['tts']); o[s['bolum']][1] += 1
t = 0
for k, (c, n) in o.items(): print(f'  {t/14.5/60:5.2f} dk  {k:18s} {n:3d} segment {c:5d} karakter  ~{c/14.5:4.0f} sn'); t += c

# Seslendirme bölümleri: her bölüm tek çağrı, iki çekim (vo/bolumler.json)
bl = {}
for s in seg: bl.setdefault(s['bolum'], []).append(s)
os.makedirs('vo', exist_ok=True)
json.dump([{'ad': f's{n:02d}', 'bolum': b, 'idler': [s['id'] for s in ss], 'metin': '\n'.join(s['tts'] for s in ss), 'karakter': sum(len(s['tts']) for s in ss) + len(ss) - 1} for n, (b, ss) in enumerate(bl.items())],
          open('vo/bolumler.json', 'w', encoding='utf8'), ensure_ascii=False, indent=1)
