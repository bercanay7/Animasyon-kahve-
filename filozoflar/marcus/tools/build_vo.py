"""Seneca: seçilen bölüm çekimlerini (vo/secim.json) tek anlatım izine (vo/vo.wav, 48 kHz mono) ve
zaman çizelgesine (timeline.js: window.CUES / WORDS / DUR, Sokrates biçimi) çevirir.
Kullanım (filozoflar/marcus içinden): python3 tools/build_vo.py

- Bölümün içi olduğu gibi kalır (doğal duraklamalar); baştaki/sondaki sessizlik en çok 0,3 sn'ye kırpılır.
- Bölümler arasına SEC_GAP sn sessizlik; açılışta ONCE sn.
- Kelime zamanları: vo/<çekim>.words.json (ElevenLabs hizalaması: text/start/end, [etiket]ler atlanır);
  yoksa vo/yerel/<çekim>.words.json (tools/hizala_cumle.py, s04 ve s05: servis zaman vermedi).
- Kelimeler senaryo sırasıyla cümlelere dağıtılır (bolumler.json ids = senaryo.json bolum grupları).
- WORDS w/d altyazı sözcükleridir: tts'te yalnız okunuş için değişen sözcükler (Seneka→Seneca, Tasitus→Tacitus,
  Markus→Marcus, sesters→sestertius, "milattan sonra kırk dokuz"→"MS 49") alt'taki biçimle yazılır; çok kelimelik
  okunuş tek altyazı sözcüğüne birleşir ve zamanı okunuşun bütününü kapsar.
- DUR: bitiş ekranı (son 20 sn) son cümlenin "Seri, ekranda." sözünü içine alacak biçimde: DUR = 'seri'.s - 0.2 + 20,
  ve en az ses sonu + SONRA_MIN.
"""
import json, re, difflib, subprocess, os, wave, numpy as np

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
os.chdir(ROOT)
SR = 48000
ONCE, SEC_GAP, KIRP, SONRA_MIN = 0.5, 1.0, 0.3, 15.0

norm1 = lambda w: re.sub(r"[^\wçğıöşüâî]+", '', w.lower().replace('İ', 'i').replace('I', 'ı').replace("'", '').replace('’', '').replace('â', 'a').replace('î', 'i').replace('û', 'u'))
# WORDS.w için: düzeltme işaretli harfler korunur (çapa 'F12@kâtiplerini')
normw = lambda w: re.sub(r"[^\wçğıöşüâîû]+", '', w.lower().replace('İ', 'i').replace('I', 'ı').replace("'", '').replace('’', ''))
def raw_words(text):
    return [x for x in re.sub(r'\[[^\]]*\]', ' ', text).replace('…', ' ').split() if norm1(x)]

def load(path):
    raw = subprocess.run(['ffmpeg', '-v', 'error', '-i', path, '-ac', '1', '-ar', str(SR), '-f', 'f32le', '-'], capture_output=True).stdout
    return np.frombuffer(raw, np.float32).copy()

def take_words(f):
    base = f.rsplit('.', 1)[0]
    p = f'vo/{base}.words.json'
    if os.path.exists(p):
        return [{'w': norm1(w['text']), 's': w['start'], 'e': w['end']} for w in json.load(open(p)) if not w['text'].startswith('[') and norm1(w['text'])], 'elevenlabs'
    return [{'w': w['w'], 's': w['s'], 'e': w['e']} for w in json.load(open(f'vo/yerel/{base}.words.json'))], 'yerel'

def alt_map(T, A):
    """tts sözcükleri T ile alt sözcükleri A'yı eşler; [(tts indeks listesi, alt sözcük)] döner."""
    sm = difflib.SequenceMatcher(None, [norm1(x) for x in T], [norm1(x) for x in A], autojunk=False)
    out = []
    for op, i1, i2, j1, j2 in sm.get_opcodes():
        if op == 'equal':
            out += [([i1 + k], A[j1 + k]) for k in range(i2 - i1)]
        elif op == 'replace':
            n, m = i2 - i1, j2 - j1
            if m <= n:   # okunuş uzun (milattan sonra kırk dokuz → MS 49): tts öbekleri alt sözcüğüne
                cut = [i1 + round(k * n / m) for k in range(m + 1)]
                out += [(list(range(cut[k], cut[k + 1])), A[j1 + k]) for k in range(m)]
            else:
                out += [([i1 + k], A[j1 + k] if k < n - 1 else ' '.join(A[j1 + k:j2])) for k in range(n)]
        elif op == 'delete':   # yalnız tts'te: zaman komşuya eklenir
            if out: out[-1] = (out[-1][0] + list(range(i1, i2)), out[-1][1])
            else: out.append((list(range(i1, i2)), ''))
        elif op == 'insert':
            if out: out[-1] = (out[-1][0], out[-1][1] + ' ' + ' '.join(A[j1:j2]))
    return out

d = json.load(open('senaryo.json'))
byid = {s['id']: s for s in d['segments']}
bol = json.load(open('vo/bolumler.json'))
sel = {k: v for k, v in json.load(open('vo/secim.json')).items() if not k.startswith('_')}
# bölüm grupları senaryo sırasıyla bolumler.json'a uyuyor mu
sira = []
for s in d['segments']:
    if not sira or sira[-1][0] != s['bolum']: sira.append((s['bolum'], []))
    sira[-1][1].append(s['id'])
assert [x[1] for x in sira] == [b['ids'] for b in bol], 'senaryo bölümleri bolumler.json ile uyuşmuyor'

out = [np.zeros(int(ONCE * SR), np.float32)]; t = ONCE
cues, words, rapor = {}, [], []
for si, b in enumerate(bol):
    f = sel[b['onek']]
    a = load('vo/' + f)
    hw, kaynak = take_words(f)
    # tts sözcükleri ve sahibi
    ref, owner, rawT = [], [], []
    for sid in b['ids']:
        rw = raw_words(byid[sid]['tts']); rawT += rw; ref += [norm1(x) for x in rw]; owner += [sid] * len(rw)
    sm = difflib.SequenceMatcher(None, ref, [w['w'] for w in hw], autojunk=False)
    m = [None] * len(ref)
    for blk in sm.get_matching_blocks():
        for i in range(blk.size): m[blk.a + i] = blk.b + i
    fark = [(ref[i]) for i in range(len(ref)) if m[i] is None]
    if fark or len(ref) != len(hw): rapor.append(f"{b['onek']}: tts ile eşleşmeyen {fark} (çekimde {len(hw)}, metinde {len(ref)} sözcük)")
    st = [hw[j]['s'] if j is not None else None for j in m]; en = [hw[j]['e'] if j is not None else None for j in m]
    for i in range(len(ref)):   # eşleşmeyeni komşulardan doldur
        if st[i] is None:
            p = max([k for k in range(i) if st[k] is not None], default=None)
            n = min([k for k in range(i + 1, len(ref)) if st[k] is not None], default=None)
            if p is not None and n is not None: st[i] = en[p] + (st[n] - en[p]) * (i - p) / (n - p); en[i] = st[i] + .2
            elif p is not None: st[i] = en[p] + .05; en[i] = st[i] + .3
            else: st[i] = max(0, st[n] - .4); en[i] = st[i] + .3
    # baş/son sessizlik kırpma (RMS)
    hop = int(.01 * SR)
    rms = np.sqrt(np.convolve(a ** 2, np.ones(hop * 3) / (hop * 3), 'same'))[::hop]
    thr = max(1e-4, np.percentile(rms, 20) * 2.2)
    vi = np.where(rms > thr)[0]
    v0 = min(vi[0] * .01, st[0]); v1 = max((vi[-1] + 1) * .01, en[-1])
    c0 = max(0.0, v0 - KIRP); c1 = min(len(a) / SR, v1 + KIRP)
    clip = a[int(c0 * SR):int(c1 * SR)].copy()
    fl = int(.01 * SR); clip[:fl] *= np.linspace(0, 1, fl); clip[-fl:] *= np.linspace(1, 0, fl)
    off = t - c0
    lim = c1 - .02   # ElevenLabs son sözcüğün bitişini dosya sonundan öteye yazabiliyor
    en = [min(e, lim) for e in en]; st = [min(x, e) for x, e in zip(st, en)]
    # CUES ve WORDS (altyazı sözcükleriyle)
    pos = 0
    for sid in b['ids']:
        idx = [i for i, o in enumerate(owner) if o == sid]
        cues[sid] = {'s': round(st[idx[0]] + off, 3), 'e': round(en[idx[-1]] + off, 3), 'sec': si}
        T = [rawT[i] for i in idx]; A = raw_words(byid[sid]['alt'])
        for grp, aw in alt_map(T, A):
            g = [idx[k] for k in grp]
            words.append({'id': sid, 'w': normw(aw) if normw(aw) else ref[g[0]], 'd': aw, 's': round(st[g[0]] + off, 3), 'e': round(en[g[-1]] + off, 3)})
    out.append(clip); t += len(clip) / SR
    if si < len(bol) - 1:
        out.append(np.zeros(int(SEC_GAP * SR), np.float32)); t += SEC_GAP
    print(f"{b['onek']} {f} ({kaynak}) {len(clip) / SR:.2f} sn, kırpma baş {v0 - c0:.2f} / son {c1 - v1:.2f}")

ses_sonu = t
son = [w for w in words if w['id'] == bol[-1]['ids'][-1]]
seri = next((w for w in son if w['w'] == 'seri'), None)
eks = next((w for w in words if w['w'] == 'ekranda'), None)
DUR = max(ses_sonu + SONRA_MIN, (seri['s'] - 0.2 + 20) if seri else ses_sonu + 20)
out.append(np.zeros(int(round((DUR - ses_sonu) * SR)), np.float32))
vo = np.concatenate(out)
with wave.open('vo/vo.wav', 'wb') as w:
    w.setnchannels(1); w.setsampwidth(2); w.setframerate(SR)
    w.writeframes((np.clip(vo, -1, 1) * 32767).astype(np.int16).tobytes())
DUR = round(len(vo) / SR, 3)
assert len(cues) == len(d['segments'])
open('timeline.js', 'w').write('// tools/build_vo.py tarafından üretildi\nwindow.CUES = ' + json.dumps(cues) + ';\nwindow.WORDS = ' + json.dumps(words, ensure_ascii=False) + ';\nwindow.DUR = ' + str(DUR) + ';\n')
for r in rapor: print('UYARI', r)
print(f'ses sonu {ses_sonu:.2f} sn; DUR {DUR} sn = {int(DUR // 60)}:{DUR % 60:04.1f}')
if eks: print(f"'ekranda' {eks['s']:.2f} sn; DUR-20 = {DUR - 20:.2f} → {'İÇERİDE' if DUR - 20 <= eks['s'] else 'DIŞARIDA %.2f sn' % (DUR - 20 - eks['s'])}")
