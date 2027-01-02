"""Karışımdaki yatağı ve sözü ayrı ayrı çıkarır, satır satır telefonda duyulan farkı yazar: python ayir.py VO FON [kayit.npz]"""
import sys, os, numpy as np
R = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, R)
s = open(R+'/miks.py').read(); a = "    mix = X+v[:, None]*np.float32(.7071)\n"; assert s.count(a) == 1
i = s.index(a); s = s[:i]+"    return X, v*np.float32(.7071)\n"; g = {'__name__': 'x', '__file__': R+'/miks.py'}; exec(compile(s, 'miks_', 'exec'), g)
X, v = g['main'](sys.argv[1], sys.argv[2], None); SR = 48000
from scipy.signal import butter, sosfilt
from saat import Z
sb = butter(4, [350, 6000], 'bandpass', fs=SR, output='sos'); B = (sosfilt(sb, X, axis=0)**2).sum(1); V = 2*sosfilt(sb, v)**2; h = int(.1*SR); n = len(B)//h; B = B[:n*h].reshape(n, h).mean(1); V = V[:n*h].reshape(n, h).mean(1); T = (np.arange(n)+.5)*.1
if len(sys.argv) > 3: np.savez(sys.argv[3], B=B, V=V)
ids = sorted(Z.items(), key=lambda q: q[1][0]); o = []
for j, (k, (a, b)) in enumerate(ids):
    m = (T > a) & (T < b); e = ids[j+1][1][0] if j+1 < len(ids) else b+1; q = (T > b+.1) & (T < e-.1); s_ = 10*np.log10(V[m][V[m] > V[m].max()*.03].mean()); y = 10*np.log10(B[m].mean()+1e-12); z = 10*np.log10(B[q].mean()+1e-12) if q.sum() > 3 else float('nan'); o.append((k, a, y-s_, z-s_))
print('satır: sözün altında dB (boşlukta dB)'); print('  '.join(f'{k}@{a:.0f} {y:.0f}({z:.0f})' for k, a, y, z in o))
