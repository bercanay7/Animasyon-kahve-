"""Sesin bant bant düzeyi, 2 sn'lik dilimlerle: python olc.py ses.wav"""
import sys, wave, numpy as np, math
from scipy.signal import butter, sosfilt
w = wave.open(sys.argv[1]); x = np.frombuffer(w.readframes(w.getnframes()), '<i2').reshape(-1, 2).astype(float).mean(1)/32768; n = 48000*2
for a, b in ((40, 120), (120, 300), (300, 1000), (1000, 4000), (4000, 12000)): y = sosfilt(butter(4, [a/24000, b/24000], 'band', output='sos'), x); print(a, b, ' '.join(f'{20*math.log10(np.sqrt((y[i*n:(i+1)*n]**2).mean())+1e-9):.0f}' for i in range(len(y)//n)))
