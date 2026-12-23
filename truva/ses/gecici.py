"""Henüz seslendirilmemiş bölümler için geçici zamanlama: gerçek çekimlerden ölçülen okuma hızıyla sözcük zamanları, sessiz mp3.
Gerçek ses gelince ayar.json'daki 'g' harfi 'a' ya da 'b' olur, kur.py yeniden çalışır; sahneler sözcüklere bağlı olduğu için kendiliğinden kayar."""
import json, os, re, subprocess, numpy as np
VO = '/tmp/claude-0/s/168265060195/scratchpad/truva/ses/vo'; K = os.path.dirname(os.path.abspath(__file__)); B = json.load(open(f'{K}/bolumler.json'))
X, Y, Pv, Pn, Pp = [], [], [], [], []
for f in ('s0_a', 's0_b', 's3_a', 's3_b'):
    if not os.path.exists(f'{VO}/{f}.w.json'): continue
    W = json.load(open(f'{VO}/{f}.w.json'))['soz']; r = next(q for q in B if q['ad'] == f[:-2]); par = set(np.cumsum([len(re.sub(r'\[[^\]]*\]\s*', '', p).split()) for p in r['metin'].split('\n\n')]))
    for i, (w, s, e) in enumerate(W):
        n = len(re.sub(r'\W', '', w)); X.append((1, n)); Y.append(e-s)
        if i+1 < len(W): g = W[i+1][1]-e; (Pp if i+1 in par else Pn if w[-1] in '.?!' else Pv if w[-1] in ',:' else []).append(g)
k = np.linalg.lstsq(np.array(X, float), np.array(Y), rcond=None)[0]; med = lambda q, v: float(np.median(q)) if q else v; pv, pn, pp = med(Pv, .25), med(Pn, .6), med(Pp, .85); print(f'sözcük {k[0]:.3f}+{k[1]:.3f}*harf  virgül {pv:.2f} nokta {pn:.2f} paragraf {pp:.2f}')
hiz = dict(la=.80, lb=.80, ka=.95, kb=.95, p=1.08, s5=1.03, s12=1.08, s11=1.0)
for r in B:
    if any(os.path.exists(f"{VO}/{r['ad']}_{c}.mp3") for c in 'ab'): continue
    t = .1; W = []; h = hiz.get(r['ad'], 1.)
    for p in re.sub(r'\[[^\]]*\]\s*', '', r['metin']).split('\n\n'):
        S = p.split()
        for i, w in enumerate(S): d = max(.10, (k[0]+k[1]*len(re.sub(r'\W', '', w)))*h); W.append([w, round(t, 3), round(t+d, 3)]); t += d+((pn if w[-1] in '.?!…' else pv if w[-1] in ',:' else .015) if i+1 < len(S) else pp)
    json.dump(dict(sure=t+.2, soz=W, fark=[], gecici=1), open(f"{VO}/{r['ad']}_g.w.json", 'w'), ensure_ascii=False); subprocess.run(['ffmpeg', '-v', 'error', '-y', '-f', 'lavfi', '-i', f'anoisesrc=a=0.0004:r=44100:d={t+.2:.2f}', '-ac', '1', '-q:a', '6', f"{VO}/{r['ad']}_g.mp3"], check=True); print(r['ad'], round(t, 1))
