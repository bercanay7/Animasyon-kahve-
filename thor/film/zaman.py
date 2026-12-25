"""Geçici zaman çizelgesi: senaryoyu Piper ile okur, cümle ve sözcük zamanlarını yazar. Gerçek ses gelince aynı biçimde zaman_vo.py yazar.
python zaman.py -> VERI/film/zaman.json  {Z: {A01: [a, b]}, W: {A01: [[sözcük, a, b], ..]}, D: süre}"""
import re, os, json, wave, subprocess, hashlib, numpy as np
V = '/tmp/claude-0/s/168265060195/scratchpad/thor'; S = '/tmp/claude-0/s/168265060195/scratchpad/ses'; O = V+'/gecici_ses'; os.makedirs(O, exist_ok=True); os.makedirs(V+'/filmveri', exist_ok=True); SR = 48000
OKU = {'Thor': 'Tor', 'Loki': 'Loki', 'Freyja': 'Freya', 'Heimdall': 'Heymdal', 'Thrym': 'Trüm'}
def satirlar(): return [(m[1], m[2].strip()) for m in re.finditer(r'^- ([A-I]\d\d) (.+)$', open(os.path.dirname(os.path.abspath(__file__))+'/../senaryo.md', encoding='utf-8').read(), re.M)]
ARA = dict(A01=1.5, A02=2.1, A03=.55, A04=1.7, A05=.5, A06=2.6, B01=.5, B08=1.4, C03=.6, C04=.9, C05=2.2, D03=.6, D04=.45, D05=1.1, D08=1.0, D10=.8, D11=1.3, E05=1.8, F03=.5, F04=1.0, F07=1.2, F10=1.8, G03=1.6, H01=.5, H02=1.2, H03=1.6, H04=1.3, H05=1.6, H06=1.6, H07=3.2, I02=.9, I03=1.6, I04=1.0, I05=1.6, I06=5.0)
def ara(i): return ARA.get(i, .42)
if __name__ == '__main__':
    t = .5; Z, W, P = {}, {}, []
    for i, m in satirlar():
        q = m
        for a, b in OKU.items(): q = q.replace(a, b)
        f = f'{O}/{i}_{hashlib.md5(q.encode()).hexdigest()[:8]}.wav'
        if not os.path.exists(f): subprocess.run([f'{S}/v/bin/piper', '-m', f'{S}/model/dfki.onnx', '-f', f, '--length-scale', '1.10'], input=q.encode(), check=True, capture_output=True)
        w = wave.open(f); r = w.getframerate(); x = np.frombuffer(w.readframes(w.getnframes()), np.int16).astype(float)/32768; k = np.abs(x) > .015; a, b = np.argmax(k), len(k)-np.argmax(k[::-1]); x = x[max(0, a-200):b+400]; d = len(x)/r; Z[i] = [round(t, 3), round(t+d, 3)]
        L = m.split(); n = [len(u)+1.2+3.5*(u[-1] in '.?!')+2*(u[-1] in ',:') for u in L]; c = np.concatenate([[0], np.cumsum(n)])/sum(n)*d+t; W[i] = [[u, round(c[j], 3), round(c[j+1], 3)] for j, u in enumerate(L)]; P.append((t, np.interp(np.arange(0, len(x), r/SR), np.arange(len(x)), x))); t += d+ara(i)
    json.dump(dict(Z=Z, W=W, D=round(t, 2), kaynak='gecici'), open(V+'/filmveri/zaman.json', 'w'), ensure_ascii=False); o = np.zeros(int((t+1)*SR), np.float32)
    for a, x in P: k = int(a*SR); o[k:k+len(x)] += x*.8
    np.save(V+'/filmveri/vo.npy', o); print(len(Z), 'cümle', round(t, 1), 'sn', {k: v[0] for k, v in Z.items() if k.endswith('01')})
