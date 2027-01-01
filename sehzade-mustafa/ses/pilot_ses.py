"""Pilotun sesi. python pilot_ses.py cikti.wav"""
import sys; from bolum_a import *
SURE = s1('A14')+7.2
basla(SURE); a(); mz, e = karistir(SURE); x = mz*1.0+e*.9; n = len(x); f = np.ones(n); k = int(1.8*SR); f[-k:] = np.linspace(1, 0, k)**1.5; x *= f[:, None]; t = np.abs(x).max(); print('tepe', t, 'rms mz', np.sqrt((mz**2).mean()), 'ef', np.sqrt((e**2).mean())); yaz_wav(sys.argv[1], np.tanh(x/t*1.6)/np.tanh(1.6)*.9)
