"""Seslendirmeyi cümlelere böler, cümle arası boşlukları elle verilen tabloya göre dizer. python zaman.py VO_KLASORU CIKTI_KLASORU [taslak]
Cümle kimliği: bölüm harfi (A..H) + iki rakam. Çıktı: zaman.js (window.CUES, WORDS, DUR, SOZ), vo.wav (48 kHz)."""
import json, re, sys, subprocess, numpy as np, wave
V, C = sys.argv[1:3]; R = json.load(open('vo/bolumler.json')); SEC = json.load(open('vo/secim.json')); SR = 48000
BOSLUK = SEC['bosluk']; ART = SEC['basla']                 # bosluk: kimlik -> cümleden SONRA sn; basla: kimlik -> mutlak başlangıç
tem = lambda s: re.sub(r'[^\wçğıöşüâîûÇĞİÖŞÜ]', '', s).lower().replace('i̇', 'i'); bol = lambda s: [x for x in re.split(r'(?<=[.?!])\s+', s.strip()) if x]
def ses(f): x = subprocess.run(['ffmpeg', '-v', 'error', '-i', f, '-f', 'f32le', '-ac', '1', '-ar', str(SR), '-'], capture_output=True).stdout; return np.frombuffer(x, np.float32)
U = []; T = 0.0
for r in R:
    i = r['i']; k = SEC['cekim'][i]; w = json.load(open(f'{V}/s{i}{k}.json')); y = ses(f'{V}/s{i}{k}.mp3'); j = 0; n = 0; govde = r['metin'].split('] ', 1)[1]
    for pi, (p, ham) in enumerate(zip(govde.split('\n\n'), r['satir'])):
        A, B = bol(p), bol(ham); assert len(A) == len(B), (A, B)
        for si, (a, b) in enumerate(zip(A, B)):
            n += 1; m = len(a.split()); W = w[j:j+m]; assert tem(W[0]['text']) == tem(a.split()[0]) and tem(W[-1]['text']) == tem(a.split()[-1]), (a, [q['text'] for q in W])
            on = w[j-1]['end'] if j else 0; so = w[j+m]['start'] if j+m < len(w) else len(y)/SR; j += m; kid = f'{chr(65+i)}{n:02d}'; t0 = max(on+(W[0]['start']-on)*.35 if j > m else 0, W[0]['start']-.12); t1 = min(so-.02, W[-1]['end']+.16)
            U.append(dict(id=kid, s=W[0]['start'], bas=t0, son=t1, y=y, w=W, soz=b, okunan=a, para=si == len(A)-1))
    U[-1]['bolum'] = True
for u in U:                                          # yama: tek cümle başka çekimden (kimlik -> [dosya, ilk sözcük, son sözcük])
    if u['id'] in SEC.get('yama', {}): f, i0, i1 = SEC['yama'][u['id']]; w = json.load(open(f'{V}/{f}.json')); W = [dict(q) for q in w[i0:i1+1]]; [q.update(text=t) for q, t in zip(W, u['okunan'].split())]; y = ses(f'{V}/{f}.mp3'); u.update(w=W, y=y, s=W[0]['start'], bas=max(w[i0-1]['end'], W[0]['start']-.12), son=min(W[-1]['end']+.16, w[i1+1]['start']-.02 if i1+1 < len(w) else 1e9))
for u in U:                                          # karakter: cümleyi başka biri söyler (kimlik -> [dosya, metin]); dosya ton.py'den geçmiş wav, sözcük zamanları dosya.json
    if u['id'] in SEC.get('karakter', {}): f, me = SEC['karakter'][u['id']]; w = json.load(open(f'{V}/{f}.json')); y = ses(f'{V}/{f}.wav'); u.update(w=w, y=y, s=w[0]['start'], bas=0.0, son=len(y)/SR, okunan=me, soz=me)
CUES, WORDS, SOZ, yer = {}, [], {}, []
for u in U:
    if u['id'] in ART: T = max(T, ART[u['id']]-(u['s']-u['bas'])) if ART[u['id']] >= T else sys.exit(f"{u['id']} sığmıyor: {T:.2f}")
    o = T-u['bas']; yer.append((T, u)); CUES[u['id']] = dict(s=round(u['s']+o, 3), e=round(u['w'][-1]['end']+o, 3)); SOZ[u['id']] = u['soz']
    A, B = u['okunan'].split(), u['soz'].split()
    WORDS += [dict(id=u['id'], w=re.sub(r'[^\wçğıöşüâîû]', '', q['text'].lower().replace('i̇', 'i').replace('â', 'a').replace('î', 'i').replace('û', 'u')), s=round(q['start']+o, 3), e=round(q['end']+o, 3)) for q in u['w']]
    T += u['son']-u['bas']+BOSLUK.get(u['id'], 1.6 if u.get('bolum') else .62 if u['para'] else .22)
AGIZ = {}                                             # karakterin ağzı sesin kendi zarfından (60 Hz, 0..1): servis sözcük zamanları 0,15 sn'ye kadar kayıyor
for t, u in yer:
    if u['id'] not in SEC.get('karakter', {}): continue
    x = u['y']; e = np.array([np.sqrt((x[max(0, i-480):i+720]**2).mean()) for i in range(0, len(x), SR//60)]); d = 20*np.log10(e+1e-6); v = np.clip((d-(d.max()-15))/11, 0, 1); v = np.convolve(np.pad(v, 1, 'edge'), [.2, .6, .2], 'valid'); AGIZ[u['id']] = dict(t=round(t, 4), v=[round(float(q), 2) for q in v])
DUR = round(T+SEC.get('kuyruk', 3), 2); Y = np.zeros(int(DUR*SR)+SR, np.float32)
for t, u in yer:
    x = u['y'][int(u['bas']*SR):int(u['son']*SR)].copy(); f = int(.012*SR); x[:f] *= np.linspace(0, 1, f); f = int(.05*SR); x[-f:] *= np.linspace(1, 0, f); a = int(t*SR); Y[a:a+len(x)] += x
with wave.open(f'{C}/vo.wav', 'wb') as w_: w_.setnchannels(1); w_.setsampwidth(2); w_.setframerate(SR); w_.writeframes((Y.clip(-1, 1)*32767).astype(np.int16).tobytes())
open('zaman.js', 'w').write('window.DUR='+str(DUR)+';window.CUES='+json.dumps(CUES)+';window.WORDS='+json.dumps(WORDS, ensure_ascii=False)+';window.SOZ='+json.dumps(SOZ, ensure_ascii=False)+';window.AGIZ='+json.dumps(AGIZ)+';\n')
for k, v in CUES.items(): print(f"{k} {v['s']:7.2f}–{v['e']:7.2f}  {SOZ[k]}")
print('DUR', DUR, f'{int(DUR//60)}:{DUR%60:04.1f}')
