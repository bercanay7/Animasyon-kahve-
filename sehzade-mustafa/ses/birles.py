"""Bölüm seslerini toplar: python birles.py dizin cikti.wav"""
import sys, glob, numpy as np
from calgi import yaz_wav, SR
T = None
for f in sorted(glob.glob(sys.argv[1]+'/?.npz')): q = np.load(f); o = int(q['o']); T = np.zeros((2, int(q['n']), 2), np.float32) if T is None else T; w = q['x'][:, :T.shape[1]-o]; T[:, o:o+w.shape[1]] += w
mz, e = T; x = mz+e*.9; n = len(x); k = int(2.5*SR); x[-k:] *= np.linspace(1, 0, k)[:, None]**1.5; print('tepe', np.abs(x).max()); yaz_wav(sys.argv[2], np.tanh(x*5.2)*.84)
s = [20*np.log10(np.sqrt((x[i*SR*10:(i+1)*SR*10]**2).mean())*5.2+1e-6) for i in range(n//(SR*10))]; print('10 sn dB:', ' '.join(f'{v:.0f}' for v in s))
