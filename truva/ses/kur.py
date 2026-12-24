"""Çekimlerden anlatım izini ve zaman.json'u kurar. python kur.py  -> VERI/ses/vo.wav (video zamanı, 48 kHz tek kanal), ../zaman.json
Hikâye zamanı durmaları saymaz (../film/zaman.py). DEMIR: atın sesi, video zamanı. TEKRAR: geri sarmada yeniden duyulan sözler. KAYIT: itirafta arka arkaya çalınan iki eski kayıt (demirsiz).
Donma satırın içindeyse (durma.soz) söz tam o örnekte kesilir, donma bitince kaldığı yerden sürer: gerçek bir takılma gibi. Bütün donmalar tam kareye oturur (30 kare/sn)."""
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
C, T, OL, D, DEM, TEK, KAY, KES, SAH = {}, A['bas'], [], [], [], {}, {}, {}, {'A': 0.}; KR = lambda t: round(round(t*30)/30, 5); yum = lambda y, a, b: y*np.minimum(1, np.minimum((np.arange(len(y))+1)/max(1, a*SR), (len(y)-np.arange(len(y)))/max(1, b*SR)))
ek = 0.                                                # o ana kadarki donma toplamı
for i in L:
    if i[1:] == '01' and i[0] != 'A': SAH[i[0]] = T-A['once'].get(i, .25)
    for tk in A['tekrar'].get(i, []):                  # bu satırdan ÖNCE çalınacak tekrar
        q = P[tk['id']]; w = q['w']; n0 = next(n for n, u in enumerate(w) if u[0].lower().startswith(tk['soz'])); s = max(0., w[n0][1]-.05); s1 = KES.get(tk['id'], len(q['y'])/SR)
        if 'kadar' in tk: n1 = next(n for n, u in enumerate(w) if n >= n0 and u[0].lower().startswith(tk['kadar'])); s1 = min(w[n1][2]+.09, (w[n1+1][1]-.02) if n1+1 < len(w) else 1e9, len(q['y'])/SR)
        y = yum(q['y'][int(s*SR):int(s1*SR)], .03 if s > 0 else .002, .004 if tk['id'] in KES else .05); T += tk.get('on', 0); OL.append((T+ek, y*tk.get('kazanc', .9))); e = T+len(y)/SR
        if tk.get('demir') is None: KAY[tk['ad']] = dict(s=round(T, 3), e=round(e, 3), id=tk['id'], a=round(C[tk['id']]['w'][n0][1], 3), b=round(C[tk['id']]['w'][n1 if 'kadar' in tk else -1][2], 3)); T = e+tk.get('sonra', .3); continue
        c = e+tk['demir']; TEK[tk['ad']] = dict(s=round(T, 3), e=round(e, 3), demir=round(c, 3), son=round(c+tk.get('sonra', .9), 3)); DEM.append(round(c+ek, 3)); T = c+tk.get('sonra', .9)
    q = P[i]; C[i] = dict(s=round(T+q['w'][0][1], 3), e=round(T+q['w'][-1][2], 3), w=[[t, round(T+u, 3), round(T+v, 3)] for t, u, v in q['w']]); T0_ = T; dn = A['durma'].get(i, {}); T += q['w'][-1][2]
    if 'soz' not in dn: OL.append((T0_+ek, q['y']))
    for soz, L_ in A.get('ic_demir', {}).get(i, []):              # satır içindeki sözün BİTİMİNDEN sonra demir
        b = next(u for u in C[i]['w'] if u[0].startswith(soz)); DEM += [round(b[2]+d+ek, 3) for d in L_]
    if i in A['demir']:
        for d in A['demir'][i]: DEM.append(round(T+d+ek, 3))
    if dn:
        if 'soz' in dn: u = next(u for u in C[i]['w'] if u[0].lower().startswith(dn['soz'])); t0 = KR(u[2]+dn['son'] if 'son' in dn else u[1]+dn['ic']); KES[i] = t0-T0_; k = int(round(KES[i]*SR)); OL += [(T0_+ek, yum(q['y'][:k], 0, .003)), (t0+ek+dn['sure'], yum(q['y'][k:], .003, 0))]; T += dn['bosluk']
        else: t0 = KR(T+dn['once']); T = t0+dn['sonra']
        D.append([t0, dn['sure']]); DEM.append(round(t0+ek+dn['demir'], 3)); ek += dn['sure']
    else: T += A['bosluk'].get(i, float(np.clip(q['dogal'], A['en_az'], A['en_cok'])))
DEM = [round(v, 3) for v in A['ilk_demir']]+DEM; DUR = T+A['kuyruk']; V = DUR+ek; o = np.zeros(int(V*SR)+SR)
for t, y in OL: k = int(t*SR); o[k:k+len(y)] += y
o = o[:int(V*SR)]; print('tepe', np.abs(o).max().round(3)); subprocess.run(['ffmpeg', '-v', 'error', '-y', '-f', 'f64le', '-ar', str(SR), '-ac', '1', '-i', '-', '-c:a', 'pcm_f32le', '/tmp/claude-0/s/168265060195/scratchpad/truva/ses/vo.wav'], input=o.tobytes(), check=True)
json.dump(dict(DUR=round(DUR, 3), VDUR=round(V, 3), DURMA=D, DEMIR=sorted(DEM), TEKRAR=TEK, KAYIT=KAY, SAHNE={k: round(v, 3) for k, v in SAH.items()}, C=C), open(f'{K}/../zaman.json', 'w'), ensure_ascii=False, indent=0)
dk = lambda v: f'{int(v//60)}:{v%60:04.1f}'; print('hikâye', dk(DUR), 'video', dk(V)); print('sahneler', {k: dk(v) for k, v in SAH.items()}); print('durma', D, 'demir', sorted(DEM)); print('tekrar', TEK); print('kayıt', KAY)
