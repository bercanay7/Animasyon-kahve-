"""Marcus Shorts: zaman çizelgesi (kredisiz). vo/cumleler.json (ElevenLabs cümle ve anahtar kelime zamanları) + vo/vo.wav enerji eğrisi
→ zaman.js (sayfa: window.SZ) ve timeline.js (müzik betiği: window.CUES/WORDS/DUR).
    python3 shorts-sart/marcus/tools/zaman.py
Kelime zamanları: cümlenin sesli bölümleri (−40 dB üstü, ≥ 80 ms sessizlikle ayrılan) hece ağırlığıyla paylaştırılır; cumleler.json'daki
anahtar kelimelerin başlangıcı çapa olur (parça parça doğrusal bükme). Cümle sonu enerjiden (json'daki son, ardındaki duraklamayı da içeriyor).
Whisper yok, Scribe kredi ister: bu yüzden kestirim. Altyazı ve sözcüğe bağlı eylemler için yeterli; sapma ±0,15 sn mertebesinde."""
import json, re, wave, os
import numpy as np
HERE = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
P = lambda *a: os.path.join(HERE, *a)
J = json.load(open(P('vo', 'cumleler.json'), encoding='utf-8'))
KEL = J['kelime']
IDS = [k for k in J if re.fullmatch(r'S\d\d', k)]
DUR = 43.4   # ses 43,20 sn; son sözcük 42,91'de biter; 0,2 sn sessiz kuyruk (döngü ve son yazı)

with wave.open(P('vo', 'vo.wav')) as w:
    sr = w.getframerate(); x = np.frombuffer(w.readframes(w.getnframes()), np.int16) / 32768.
hop = sr // 100; k = len(x) // hop
db = 20 * np.log10(np.sqrt((x[:k * hop].reshape(k, hop) ** 2).mean(1)) + 1e-9)
on = db > -40
# kısa sessizlikleri (< 80 ms) doldur
i = 0
while i < k:
    if not on[i]:
        j = i
        while j < k and not on[j]: j += 1
        if j - i < 8 and i > 0: on[i:j] = True
        i = j
    else: i += 1
tg = np.arange(k) * .01

VOW = set('aeıioöuüâîûAEIİOÖUÜ')
def hece(s): return max(1, sum(c in VOW for c in s)) if not re.search(r'\d', s) else 4  # 1914: "bin dokuz yüz on dört" ~ 6 hece, kısaltıldı
def norm(s): return re.sub(r"[^\wçğıöşü]", '', s.lower().replace('İ', 'i').replace('I', 'ı').replace('â', 'a').replace('î', 'i').replace('û', 'u'))
def norm_tr(s):
    s = s.replace('İ', 'i').replace('I', 'ı').lower()
    return re.sub(r"[^0-9a-zçğıöşü]", '', s.replace('â', 'a').replace('î', 'i').replace('û', 'u'))

CUES, WORDS, KESIT = {}, [], []
for n, sid in enumerate(IDS):
    s0, e0, text = J[sid]
    nxt = J[IDS[n + 1]][0] if n + 1 < len(IDS) else DUR
    # gerçek konuşma sonu: s0..nxt aralığındaki son sesli an
    m = (tg >= s0) & (tg < nxt - .12) & on
    e = float(tg[m][-1] + .01) if m.any() else e0
    s = float(tg[m][0]) if m.any() else s0
    s = max(s, s0 - .05) if sid != 'S01' else s
    CUES[sid] = {'s': round(s0 if sid != 'S01' else s, 3), 'e': round(e, 3), 'sec': 0}
    toks = text.split()
    wts = np.array([hece(t) + (.6 if re.search(r'[,:.?]$', t) else 0) for t in toks], float)
    # sesli zaman ekseni: sesli karelerin birikimli toplamı
    seg = (tg >= CUES[sid]['s']) & (tg < e)
    vt = np.cumsum(on & seg) * .01; T = vt[seg][-1] if seg.any() else 1
    def sesliden(v):  # sesli birikimli zaman → mutlak zaman
        idx = np.searchsorted(vt, v, side='left'); idx = min(idx, len(tg) - 1); return float(tg[idx])
    cum = np.concatenate([[0], np.cumsum(wts)]) / wts.sum() * T
    st = [sesliden(c + 1e-4) for c in cum[:-1]]; en = [sesliden(c) for c in cum[1:]]
    # çapalar: anahtar kelime başlangıçları (json); parça parça doğrusal bükme
    anchors = [(0, st[0])]
    for kw, (ks, ke) in KEL.items():
        key = 'bin' if kw.startswith('bin(') else kw
        kn = norm_tr(key.split()[0])
        if not (CUES[sid]['s'] - .05 <= ks <= e + .05): continue
        for wi, t in enumerate(toks):
            if norm_tr(t).startswith(kn) or (kn == 'bin' and t.startswith('1914')):
                if all(a[0] != wi for a in anchors): anchors.append((wi, ks))
                break
    anchors.sort()
    def bük(t):
        # kestirim zamanını (st dizisinde) çapalara göre bük
        xs = [st[a] for a, _ in anchors] + [e]; ys = [v for _, v in anchors] + [e]
        return float(np.interp(t, xs, ys))
    for wi, t in enumerate(toks):
        ws, we = bük(st[wi]), bük(en[wi])
        WORDS.append({'id': sid, 'w': norm_tr(t), 'd': t, 's': round(ws, 3), 'e': round(max(we, ws + .08), 3)})
    KESIT.append({'ad': f'{sid} {text}', 't0': 0.0 if n == 0 else round(s0, 3), 't1': round(nxt if n + 1 < len(IDS) else DUR, 3), 'a0': 0})

SZ = {'CUES': CUES, 'WORDS': WORDS, 'DUR': DUR, 'KESIT': KESIT}
with open(P('zaman.js'), 'w', encoding='utf-8') as f:
    f.write('// shorts-sart/marcus/tools/zaman.py üretti (elle değiştirme): cümleler, kelimeler (kestirim), kesitler = cümleler\n')
    f.write('window.SZ = ' + json.dumps(SZ, ensure_ascii=False) + ';\n')
with open(P('timeline.js'), 'w', encoding='utf-8') as f:
    f.write('// shorts-sart/marcus/tools/zaman.py üretti (müzik betiği için; sayfa zaman.js kullanır)\n')
    f.write('window.CUES = ' + json.dumps(CUES, ensure_ascii=False) + ';\n')
    f.write('window.WORDS = ' + json.dumps(WORDS, ensure_ascii=False) + ';\n')
    f.write(f'window.DUR = {DUR:.3f};\n')
for sid in IDS:
    print(sid, CUES[sid]['s'], CUES[sid]['e'], ' '.join(f"{w['d']}@{w['s']:.2f}" for w in WORDS if w['id'] == sid))
