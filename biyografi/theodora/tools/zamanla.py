"""Çekim listesinin model zamanlarını (94 sözcük/dk) gerçek seslendirmenin sözcük zamanlarına taşır (merkez talimatı §2.6).
Yöntem: cekim.md'nin modeli senaryo tts'inden yeniden kurulur (sözcük başına 60/94 sn, cümle sonu 0,35, planlı sessizlikler);
her plan başlangıcı ve her kamera çapası (`sözcük` y) model zamanından modeldeki sözcüğe, oradan timeline.js'teki gerçek sözcüğe eşlenir.
Kurallar: kesme ilk sözcükten 0,2 sn önce. Çıktı: zaman/planlar.json + rapor (3 sn altı / 9 sn üstü planlar, ortalama, kural ihlalleri).
Kullanım: python3 tools/zamanla.py   (timeline.js ve vo/plan.json güncel olmalı)"""
import json, re, os, sys
ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
os.chdir(ROOT)
segs = json.load(open('senaryo.json'))['segments']
norm1 = lambda w: re.sub(r"[^\wçğıöşüâî]+", '', w.lower().replace('İ', 'i').replace('I', 'ı').replace("'", '').replace('’', '').replace('â', 'a').replace('î', 'i').replace('û', 'u'))
words = lambda t: [w for w in (norm1(x) for x in re.sub(r'\[[^\]]*\]', ' ', t).replace('…', ' ').split()) if w]
# 1) model: sözcük zamanları
SPW, END = 60 / 94, .35
SAYFA, KEFEN = {'A09', 'D10', 'I01', 'J09', 'K01'}, {'G10', 'K03'}
model = []; t = 0.2
for s in segs:
    for i, w in enumerate(words(s['tts'])): model.append({'id': s['id'], 'i': i, 'w': w, 's': t}); t += SPW
    t += .6 if s['id'] in SAYFA else 1.25 if s['id'] in KEFEN else END
MODEL_SON = t - .2
# 2) gerçek: timeline.js
tl = open('timeline.js', encoding='utf-8').read()
WORDS = json.loads(re.search(r'window\.WORDS = (\[.*?\]);', tl, re.S).group(1)); DUR = float(re.search(r'window\.DUR = ([\d.]+)', tl).group(1))
gercek = {}
for s in segs:
    ws = [w for w in WORDS if w['id'] == s['id']]
    for i, w in enumerate(ws): gercek[(s['id'], i)] = w
def esle(tm):   # model zamanı → (modeldeki sözcük, gerçek sözcük); tm'ye en yakın sözcük başlangıcı
    m = min(model, key=lambda x: abs(x['s'] - tm)); g = gercek.get((m['id'], m['i']))
    return m, g
# 3) cekim.md plan tabloları
tab = []
for line in open('cekim.md', encoding='utf-8'):
    if not re.match(r'^\| P\d', line): continue
    c = [x.strip() for x in line.strip().strip('|').split('|')]
    pid, satir, bas, sure, olcek, gorsel, kamera = c[:7]
    mm, ss = bas.split(':'); t0 = int(mm) * 60 + float(ss.replace(',', '.'))
    cap = [(w, float(y.replace(',', '.'))) for w, y in re.findall(r'`([^`]+)`\s*([\d]+,\d+|\d+)', kamera)]
    tab.append({'id': pid, 'satir': satir, 'm0': t0, 'msure': float(sure.replace(',', '.')), 'olcek': olcek, 'capa': cap})
# 4) eşle (metinden): plan başı = Satır'ın ilk cümlesinin ilk sözcüğü; cümle ortasından başlayan plan (a/b eki, "(2/2)")
#    cümle içindeki sözcük sırası, cekim.md'nin kendi plan başlarından (SPW ile) hesaplanır. Çapa = plan aralığındaki ilk eşleşen sözcük.
SIRA = [s['id'] for s in segs]
gws = {sid: [w for w in WORDS if w['id'] == sid] for sid in SIRA}
def satir_ilk(satir):
    tok = satir.split('+')[0].strip(); m = re.match(r'([A-L]\d+)([a-z])?\s*(\((\d)/\d\))?', tok)
    return m.group(1), (m.group(2) is not None and m.group(2) != 'a') or (m.group(4) not in (None, '1'))
# cümlenin cekim.md zamanındaki başı: o cümleyi (ilk ya da sonraki öğe olarak) içeren ilk planın başı + benim modelimdeki göreli uzaklık
mbas = {}
for x in model: mbas.setdefault(x['id'], x['s'])
cumle_m0 = {}
for p in tab:
    sid0, orta = satir_ilk(p['satir'])
    if orta: continue
    for tok in p['satir'].split('+'):
        m = re.match(r'\s*([A-L]\d+)', tok)
        if m and m.group(1) not in cumle_m0: cumle_m0[m.group(1)] = p['m0'] + (mbas[m.group(1)] - mbas[sid0])
out = []; uyar = []; konum = []   # konum: (sid, sözcük sırası) plan başı
for k, p in enumerate(tab):
    sid, orta = satir_ilk(p['satir'])
    i0 = 0
    if orta:   # önce ilk çapadan geriye (yerel, kaymasız): çapa sözcüğü cümlede bulunur, önündeki sözcük sayısı (y - 0,2) / SPW
        i0 = None
        if p['capa']:
            w, y = p['capa'][0]; n = norm1(w); key = n[:max(3, len(n) - 2)]
            hit = next((q for q in range(1, len(gws[sid])) if norm1(gws[sid][q]['w']) == n), None)
            if hit is None: hit = next((q for q in range(1, len(gws[sid])) if norm1(gws[sid][q]['w']).startswith(key)), None)
            if hit is not None: i0 = max(1, hit - round(max(0, y - .2) / SPW))
        if i0 is None: i0 = max(1, round((p['m0'] - cumle_m0.get(sid, p['m0'])) / SPW))
        i0 = min(i0, len(gws[sid]) - 1)
    konum.append((SIRA.index(sid), i0))
    g = gws[sid][i0]; bas = 0.0 if k == 0 else g['s'] - .2
    out.append({**p, 'bas': round(bas, 3), 'm_ilk': g['w'], 'capa_m': p['capa']})
duz = [w for sid in SIRA for w in gws[sid]]
def sira_no(sid_i, i): return sum(len(gws[SIRA[q]]) for q in range(sid_i)) + i
for k, p in enumerate(out):
    a = sira_no(*konum[k]); b = sira_no(*konum[k + 1]) if k + 1 < len(out) else len(duz)
    caps = []; j = a
    for w, y in p['capa_m']:
        n = norm1(w); key = n[:max(3, len(n) - 2)]
        hit = next((q for q in range(j, b) if norm1(duz[q]['w']) == n or norm1(duz[q].get('d') or '') == n), None)
        if hit is None: hit = next((q for q in range(j, b) if norm1(duz[q]['w']).startswith(key) or norm1(duz[q].get('d') or '').startswith(key)), None)
        if hit is None:   # sayı yazımı vb.: modeldeki orana göre
            hit = min(b - 1, a + round(y / SPW)); uyar.append(f"{p['id']} `{w}`: metinde bulunamadı, orandan '{duz[hit]['w']}'")
        caps.append({'w': w, 'g': round(duz[hit]['s'], 3), 'mrel': y, 'sozcuk': duz[hit]['w']}); j = hit + 1
    p['capa'] = caps; del p['capa_m']
for k, p in enumerate(out):
    son = out[k + 1]['bas'] if k + 1 < len(out) else DUR
    p['sure'] = round(son - p['bas'], 3)
    for c in p['capa']: c['rel'] = round(c['g'] - p['bas'], 3)
os.makedirs('zaman', exist_ok=True)
json.dump({'DUR': DUR, 'model_anlatim': round(MODEL_SON, 2), 'planlar': out}, open('zaman/planlar.json', 'w'), ensure_ascii=False, indent=1)
open('zaman/planlar.js', 'w').write('// tools/zamanla.py: plan başları ve çapalar (gerçek sözcük zamanları)\nwindow.ZAMAN = ' + json.dumps({p['id']: {'bas': p['bas'], 'sure': p['sure'], 'msure': p['msure'], 'capa': [[c['w'], c['rel']] for c in p['capa']]} for p in out}, ensure_ascii=False) + ';\n')
# 5) rapor
anl = DUR - json.load(open('vo/plan.json')).get('sonra', 0)
print(f'model anlatım {MODEL_SON:.2f} sn (cekim.md: 789,08) · gerçek anlatım {anl:.2f} sn ({(anl / MODEL_SON - 1) * 100:+.1f}%) · film {DUR:.2f} sn')
sur = [p['sure'] for p in out]; print(f'plan {len(out)} · ortalama {sum(sur) / len(sur):.2f} sn (kartsız {(anl) / len(out):.2f}) · 3 sn altı {sum(1 for x in sur if x < 3)} · 9 sn üstü {sum(1 for x in sur if x > 9)}')
for p in out:
    bay = []
    if p['sure'] < 3: bay.append('KISA')
    if p['sure'] > 9: bay.append('UZUN')
    if p['capa'] and p['capa'][0]['rel'] < .5: bay.append(f"ilk çapa {p['capa'][0]['rel']:.2f}<0,5")
    if p['capa'] and p['sure'] - p['capa'][-1]['rel'] < .7: bay.append(f"son çapa kesmeye {p['sure'] - p['capa'][-1]['rel']:.2f}<0,7")
    ar = [b['rel'] - a['rel'] for a, b in zip(p['capa'], p['capa'][1:])]
    if ar and min(ar) < .6: bay.append(f'çapa arası {min(ar):.2f}<0,6')
    if bay: print(f"  {p['id']:6s} {p['bas']:7.2f} {p['sure']:5.2f} sn (model {p['msure']:.1f}) ", '; '.join(bay))
for u in uyar: print('UYARI', u)
