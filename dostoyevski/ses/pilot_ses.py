"""Pilotun sesi. python pilot_ses.py cikti.wav"""
import sys; from bolum_abc import *
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', 'film')); from pilot import O1, O2, SURE
basla(SURE); a01(-O1); [f(-O2) for f in HEPSI]; mz, e = karistir(SURE); x = mz*1.0+e*.9; n = len(x); f = np.ones(n); k = int(1.6*SR); f[-k:] = np.linspace(1, 0, k)**1.5; f[:int(.3*SR)] = np.linspace(0, 1, int(.3*SR)); x *= f[:, None]; t = np.abs(x).max(); print('tepe', t, 'rms mz', np.sqrt((mz**2).mean()), 'ef', np.sqrt((e**2).mean())); yaz_wav(sys.argv[1], np.tanh(x/t*1.6)/np.tanh(1.6)*.9)
