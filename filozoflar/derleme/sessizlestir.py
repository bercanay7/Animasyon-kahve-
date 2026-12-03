"""kurgu.json'daki 'sessiz' aralıklarını bölüm kopyasının anlatım izinde (is/<bölüm>/vo/vo.wav) susturur.
build_vo.py'den sonra, score.py'den önce çalışır: müziğin anlatım altındaki kısması (ducking) vo.wav'dan
okunduğu için susturulan aralıkta müzik tam düzeyde kalır. Kenarlarda 30 ms yumuşatma.
  python3 sessizlestir.py <bölüm>"""
import json, os, sys, wave, numpy as np
HERE = os.path.dirname(os.path.abspath(__file__)); b = sys.argv[1]
R = json.load(open(os.path.join(HERE, 'kurgu.json')))['bolumler'][b].get('sessiz', [])
p = os.path.join(HERE, 'is', b, 'vo', 'vo.wav')
with wave.open(p) as w: prm = w.getparams(); x = np.frombuffer(w.readframes(prm.nframes), np.int16).copy().reshape(-1, prm.nchannels)
sr, k = prm.framerate, int(.03 * prm.framerate)
for a, e in R:
    i, j = int(a * sr), min(int(e * sr), len(x))
    env = np.ones(j - i); env[:k] = np.linspace(1, 0, k); env[-k:] = np.linspace(0, 1, k); env[k:-k] = 0
    x[i:j] = (x[i:j] * env[:, None]).astype(np.int16)
    print(f'{b}: {a}–{e} sn susturuldu')
with wave.open(p, 'wb') as w: w.setparams(prm); w.writeframes(x.tobytes())
