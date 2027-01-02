"""Yatağın bölüm bölüm rengi: düzey, ağırlık merkezi, dört bandın payı. python renk.py FON.wav t0 t1 [adim]"""
import sys, numpy as np, wave
import os; sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', 'film'))
from saat import Z
def oku(p, a, b):
    w = wave.open(p); sr = w.getframerate(); ch = w.getnchannels(); w.setpos(int(a*sr)); x = np.frombuffer(w.readframes(int((b-a)*sr)), '<i2').astype(float)/32768; return x.reshape(-1, ch).mean(1), sr
P = sys.argv[1].split(','); t0, t1 = float(sys.argv[2]), float(sys.argv[3])
ids = [(k, v[0], v[1]) for k, v in sorted(Z.items(), key=lambda q: q[1][0]) if v[1] > t0 and v[0] < t1]
for p in P:
    print(p.split('/')[-1])
    for i, (k, a, b) in enumerate(ids):
        e = ids[i+1][1] if i+1 < len(ids) else b
        x, sr = oku(p, a, e); X = np.abs(np.fft.rfft(x*np.hanning(len(x))))**2; f = np.fft.rfftfreq(len(x), 1/sr); X = X[f > 40]; f = f[f > 40]; T = X.sum()+1e-20
        A = X*(f/1000)**1.0; c = np.exp((X*np.log(f)).sum()/T); pay = [100*X[(f >= lo) & (f < hi)].sum()/T for lo, hi in ((40, 200), (200, 500), (500, 1200), (1200, 3000), (3000, 20000))]
        tel = X[f > 300].sum()/len(x); print(f'{k} {a:6.1f}-{e:6.1f}  düzey {10*np.log10((x*x).mean()+1e-12):6.1f}  telefonda {10*np.log10(tel/len(x)*2+1e-15):6.1f}  merkez {c:5.0f} Hz  '+' '.join(f'{q:4.0f}' for q in pay))
