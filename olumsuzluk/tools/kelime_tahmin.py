"""Kelime zamanı gelmeyen çekim için tahmin (s06, 9 Aralık): ElevenLabs bu bölümde words vermedi; Whisper yok, transkripsiyon kredi ister.
Cümle sınırları harf oranıyla tahmin edilip en yakın gerçek duraklamaya (≥ 0,2 sn) oturtulur; kelimeler cümle içinde harf sayısına göre dağıtılır.
Kullanım: python3 tools/kelime_tahmin.py s06_a s06_b → vo/s06_x.words.json"""
import json, re, subprocess, sys, numpy as np
SR = 16000
segs = {s['id']: s for s in json.load(open('senaryo.json'))['segments']}
bol = {b['onek']: b for b in json.load(open('vo/bolumler.json'))}
for ad in sys.argv[1:]:
    on = ad.split('_')[0]
    a = np.frombuffer(subprocess.run(['ffmpeg', '-v', 'error', '-i', f'vo/{ad}.mp3', '-ac', '1', '-ar', str(SR), '-f', 'f32le', '-'], capture_output=True).stdout, np.float32)
    hop = SR // 100; r = np.sqrt(np.convolve(a ** 2, np.ones(hop * 3) / (hop * 3), 'same'))[::hop]
    thr = max(1e-4, np.percentile(r, 20) * 2.2); v = r > thr
    idx = np.where(v)[0]; t0, t1 = idx[0] * .01, idx[-1] * .01
    pauses = []; i = 0
    while i < len(v):
        if not v[i]:
            j = i
            while j < len(v) and not v[j]: j += 1
            if (j - i) >= 20 and i * .01 > t0 and j * .01 < t1: pauses.append(((i + j) / 2 * .01, (j - i) * .01))
            i = j
        else: i += 1
    sents = [re.sub(r'\[[^\]]*\]\s*', '', segs[x]['tts']).strip() for x in bol[on]['ids']]
    L = [len(s) for s in sents]; tot = sum(L); cum = np.cumsum(L)[:-1] / tot
    bounds = [t0]; used = set()
    for c in cum:
        est = t0 + c * (t1 - t0)
        cand = [(abs(p - est) - min(d, 1.0) * .5, k) for k, (p, d) in enumerate(pauses) if k not in used and abs(p - est) < 2.5 and p > bounds[-1]]
        if cand: k = min(cand)[1]; used.add(k); bounds.append(pauses[k][0])
        else: bounds.append(max(est, bounds[-1] + .5))
    bounds.append(t1)
    out = []
    for k, s in enumerate(sents):
        s0, s1 = bounds[k] + (.12 if k else 0), bounds[k + 1] - (.12 if k < len(sents) - 1 else 0)
        ws = s.split(); n = sum(len(w) + 1 for w in ws); c = s0
        for w in ws:
            d = (s1 - s0) * (len(w) + 1) / n; out.append({'w': w, 's': round(c, 3), 'e': round(c + d * .85, 3)}); c += d
    json.dump(out, open(f'vo/{ad}.words.json', 'w'), ensure_ascii=False)
    print(ad, len(out), 'kelime;', len(pauses), 'duraklama;', 'sınırlar', [round(b, 1) for b in bounds])
