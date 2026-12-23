"""Çekimlerden anlatım izini ve zaman.json'u kurar. python kur.py  -> VERI/ses/vo.wav (video zamanı, 48 kHz tek kanal), ../zaman.json
Hikâye zamanı durmaları saymaz (../film/zaman.py). DEMIR: atın sesi, video zamanı. TEKRAR: geri sarmada yeniden duyulan sözler."""
import json, os, re, subprocess, numpy as np
VO = '/tmp/claude-0/s/168265060195/scratchpad/truva/ses/vo'; K = os.path.dirname(os.path.abspath(__file__)); SR = 48000; B = json.load(open(f'{K}/bolumler.json')); L = [q['id'] for q in json.load(open(f'{K}/../senaryo.json'))]; A = json.load(open(f'{K}/ayar.json'))
def oku(f): return np.frombuffer(subprocess.run(['ffmpeg', '-v', 'error', '-i', f, '-ac', '1', '-ar', str(SR), '-f', 'f32le', '-'], capture_output=True).stdout, np.float32).astype(np.float64)
def lufs(f): s = subprocess.run(['ffmpeg', '-hide_banner', '-nostats', '-i', f, '-af', 'ebur128', '-f', 'null', '-'], capture_output=True, text=True).stderr; return float(re.search(r'I:\s+(-?[\d.]+)', s[s.rindex('Summary'):])[1])
P = {}                                                 # kimlik -> (ses, sözcükler [w,s,e] parçanın başına göre, doğal boşluk)
for r in B:
    c = A['cekim'].get(r['ad'])
    if not c: continue
    f = f"{VO}/{r['ad']}_{c}"; x = oku(f+'.mp3'); W = json.load(open(f+('.el.json' if os.path.exists(f+'.el.json') else '.w.json')))['soz']; g = 1. if c == 'g' else 10**((A['seviye'].get(r['ad'], -18.)-lufs(f+'.mp3'))/20); x = x*g; S = json.load(open(f'{K}/../senaryo.json')); S = {q['id']: len(q['tts'].split()) for q in S}; p = 0; e = np.convolve(np.abs(x), np.ones(480)/480, 'same')
    for j, i in enumerate(r['idler']):
        w = W[p:p+S[i]]; p += S[i]; nx = W[p] if p < len(W) else None; a = w[0][1]; b = w[-1][2]; on = 0. if j == 0 and a < .12 else a-min(.10, a if j == 0 else .10); s1 = min(b+.16, (nx[1]-.03) if nx else len(x)/SR)
        k0, k1 = int(on*SR), int(s1*SR); y = x[k0:k1].copy(); m = int(.018*SR); y[:m] *= np.linspace(0, 1, m); q = int(.07*SR); y[-q:] *= np.linspace(1, 0, q)**1.3; P[i] = dict(y=y, w=[[t, u-on, v-on] for t, u, v in w], dogal=(nx[1]-b) if nx else .8)
        for soz, sure in A.get('ic_bosluk', {}).get(i, []):      # satırın içine sessizlik: soz'den önceki ara 'sure' saniyeye çıkar
            z = P[i]; n = next(n for n, u in enumerate(z['w']) if u[0].startswith(soz)); u0, u1 = z['w'][n-1][2], z['w'][n][1]; c = int((u0+min(.18, (u1-u0)/2))*SR); m = int(.04*SR); sol, sag = z['y'][:c].copy(), z['y'][c:].copy(); sol[-m:] *= np.linspace(1, 0, m); sag[:m] *= np.linspace(0, 1, m); ekle = max(0., sure-(u1-u0)); z['y'] = np.r_[sol, np.zeros(int(ekle*SR)), sag]; z['w'] = z['w'][:n]+[[t, u+ekle, v+ekle] for t, u, v in z['w'][n:]]
    assert p == len(W), (r['ad'], p, len(W))
C, T, OL, D, DEM, TEK, SAH = {}, A['bas'], [], [], [], {}, {'A': 0.}
ek = 0.                                                # o ana kadarki donma toplamı
for i in L:
    if i[1:] == '01' and i[0] != 'A': SAH[i[0]] = T-A['once'].get(i, .25)
    for tk in A['tekrar'].get(i, []):                  # bu satırdan ÖNCE çalınacak tekrar
        q = P[tk['id']]; w = [u for u in q['w']]; s = next(u for u in w if u[0].lower().startswith(tk['soz']))[1]-.05; y = q['y'][int(max(0, s)*SR):]; y = y*np.minimum(1, np.arange(len(y))/(.03*SR)); T += tk.get('on', 0); OL.append((T+ek, y*tk.get('kazanc', .9))); e = T+len(y)/SR; c = e+tk.get('demir', .08); TEK[tk['ad']] = dict(s=round(T, 3), e=round(e, 3), demir=round(c, 3), son=round(c+tk.get('sonra', .9), 3)); DEM.append(round(c+ek, 3)); T = c+tk.get('sonra', .9)
    q = P[i]; C[i] = dict(s=round(T+q['w'][0][1], 3), e=round(T+q['w'][-1][2], 3), w=[[t, round(T+u, 3), round(T+v, 3)] for t, u, v in q['w']]); OL.append((T+ek, q['y'])); T += q['w'][-1][2]
    for soz, L_ in A.get('ic_demir', {}).get(i, []):              # satır içindeki sözün BİTİMİNDEN sonra demir
        b = next(u for u in C[i]['w'] if u[0].startswith(soz)); DEM += [round(b[2]+d+ek, 3) for d in L_]
    if i in A['demir']:
        for d in A['demir'][i]: DEM.append(round(T+d+ek, 3))
    if i in A['durma']:
        d = A['durma'][i]; t0 = T+d['once']; D.append([round(t0, 3), d['sure']]); DEM.append(round(t0+ek+d['demir'], 3)); ek += d['sure']; T = t0+d['sonra']
    else: T += A['bosluk'].get(i, float(np.clip(q['dogal'], A['en_az'], A['en_cok'])))
DEM = [round(v, 3) for v in A['ilk_demir']]+DEM; DUR = T+A['kuyruk']; V = DUR+ek; o = np.zeros(int(V*SR)+SR)
for t, y in OL: k = int(t*SR); o[k:k+len(y)] += y
o = o[:int(V*SR)]; print('tepe', np.abs(o).max().round(3)); subprocess.run(['ffmpeg', '-v', 'error', '-y', '-f', 'f64le', '-ar', str(SR), '-ac', '1', '-i', '-', '-c:a', 'pcm_f32le', '/tmp/claude-0/s/168265060195/scratchpad/truva/ses/vo.wav'], input=o.tobytes(), check=True)
json.dump(dict(DUR=round(DUR, 3), VDUR=round(V, 3), DURMA=D, DEMIR=sorted(DEM), TEKRAR=TEK, SAHNE={k: round(v, 3) for k, v in SAH.items()}, C=C), open(f'{K}/../zaman.json', 'w'), ensure_ascii=False, indent=0)
dk = lambda v: f'{int(v//60)}:{v%60:04.1f}'; print('hikâye', dk(DUR), 'video', dk(V)); print('sahneler', {k: dk(v) for k, v in SAH.items()}); print('durma', D, 'demir', sorted(DEM)); print('tekrar', TEK)
