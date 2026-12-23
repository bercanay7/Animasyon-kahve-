"""Anlatımı filmin vo.wav'ından cümle cümle keser, Shorts sırasına dizer. python3 tools/ses.py <shorts> <film vo.wav>
Girdi: <shorts>/metin.json {"bas": sn, "sira": [["A01", sonraki boşluk], …], "son": sn}. Çıktı: <shorts>/vo/vo.wav (depoya girmez), <shorts>/zaman.js"""
import json, re, sys, os, wave, numpy as np
K = os.path.dirname(os.path.dirname(os.path.abspath(__file__))); s, vo = sys.argv[1:3]; D = f'{K}/{s}'; SR = 48000
z = open(f'{K}/../../mitolojiler/zaman.js', encoding='utf-8').read(); al = lambda a: json.JSONDecoder().raw_decode(z[z.index(f'window.{a}=')+len(a)+8:])[0]
CUES, WORDS, SOZ = al('CUES'), al('WORDS'), al('SOZ'); M = json.load(open(f'{D}/metin.json')); sirali = sorted(CUES, key=lambda k: CUES[k]['s'])
with wave.open(vo) as w: x = np.frombuffer(w.readframes(w.getnframes()), np.int16).astype(np.float32)
tem = lambda q: re.sub(r'[^\wçğıöşü]', '', q.replace('İ', 'i').replace('I', 'ı').lower().replace('â', 'a').replace('î', 'i').replace('û', 'u'))
def goster(k):                                       # sesli sözcükler ↔ ekrandaki yazım (yıllar tek sözcük olur)
    W = [q for q in WORDS if q['id'] == k]; B = SOZ[k].split()
    if len(W) == len(B): return [(b, q['s'], q['e']) for b, q in zip(B, W)]
    i = 0
    while i < min(len(W), len(B)) and tem(B[i]) == W[i]['w']: i += 1
    j = 0
    while j < min(len(W), len(B))-i and tem(B[-1-j]) == W[-1-j]['w']: j += 1
    ara = B[i:len(B)-j]; assert len(ara) == 1, (k, B, [q['w'] for q in W]); o = W[i:len(W)-j]
    return [(b, q['s'], q['e']) for b, q in zip(B[:i], W)]+[(ara[0], o[0]['s'], o[-1]['e'])]+[(B[len(B)-j+n], W[len(W)-j+n]['s'], W[len(W)-j+n]['e']) for n in range(j)]
t = M.get('bas', .12); Y = np.zeros(SR*70, np.float32); ZC, SW, SIRA = {}, [], []
for k, bos in M['sira']:
    c = CUES[k]; i = sirali.index(k); on = CUES[sirali[i-1]]['e'] if i else 0; so = CUES[sirali[i+1]]['s'] if i+1 < len(sirali) else 1e9
    a = max(c['s']-.12, (on+c['s'])/2); b = min(c['e']+.24, (c['e']+so)/2+.02); y = x[int(a*SR):int(b*SR)].copy(); f = int(.012*SR); y[:f] *= np.linspace(0, 1, f); f = int(.05*SR); y[-f:] *= np.linspace(1, 0, f)
    o = t-c['s']; p = int((a+o)*SR); y = y[max(0, -p):]; p = max(0, p); Y[p:p+len(y)] += y; ZC[k] = dict(s=round(t, 3), e=round(c['e']+o, 3)); SIRA.append(k); SW += [dict(id=k, w=tem(d), d=d, s=round(q+o, 3), e=round(r+o, 3)) for d, q, r in goster(k)]; t = c['e']+o+bos
DUR = round(round((t+M.get('son', 0))*30)/30, 3); os.makedirs(f'{D}/vo', exist_ok=True)
with wave.open(f'{D}/vo/vo.wav', 'wb') as w: w.setnchannels(1); w.setsampwidth(2); w.setframerate(SR); w.writeframes(Y[:int(DUR*SR)].clip(-32768, 32767).astype(np.int16).tobytes())
J = lambda q: json.dumps(q, ensure_ascii=False)
open(f'{D}/zaman.js', 'w', encoding='utf-8').write(f"// tools/ses.py yazdı; elle değiştirilmez\nwindow.SZ={J(dict(DUR=DUR, SIRA=SIRA, ZC=ZC, WORDS=SW, CUES=ZC, KESIT=[dict(ad=s, t0=0, t1=DUR)]))};\n")
print(DUR, ' '.join(f"{k}:{v['s']}-{v['e']}" for k, v in ZC.items())); print(' '.join(q['d'] for q in SW))
