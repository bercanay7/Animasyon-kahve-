"""Bütün filmin müziği ve efektleri. python film_ses.py cikti.wav [--soz soz.wav]  (söz varsa müzik sözün altında kısılır)"""
import sys, time; from bolum_hl import *; import bolum_abc as A
from saat import SONU, ID, Z, T0
SURE = float(SONU); basla(SURE); t0 = time.time(); [f(0) for f in (A.a01, a2)+A.HEPSI+(d_, e_, f_, g_, son_dakika, h_, i_, j_, k_, l_)]; print('yazıldı', round(time.time()-t0, 1))
n = int(SURE*SR); soz = np.zeros(n, np.float32)
for i in ID: a, b = Z[i]; soz[int(a*SR):int(b*SR)] = 1
I_ = list(ID)
for i, j in zip(I_, I_[1:]):
    if 0 < Z[j][0]-Z[i][1] < 2.4: soz[int(Z[i][1]*SR):int(Z[j][0]*SR)] = .85          # kısa cümle arasında müzik kabarmasın; uzun boşlukta ağır ağır yükselir
from scipy.signal import sosfiltfilt; soz = np.clip(sosfiltfilt(butter(1, .45/(SR/2), output='sos'), soz), 0, 1).astype(np.float32); G21 = s1('G21')
mz, e = karistir(SURE, sus=((s0('G21')+.6, T0+253.6), (T0+300.38, T0+300.45)), soz=soz); x = mz*1.0+e*.9; f = np.ones(n); k = int(1.*SR); f[-k:] = np.linspace(1, 0, k)**1.5; f[:int(.3*SR)] = np.linspace(0, 1, int(.3*SR)); x *= f[:, None]
t = np.abs(x).max(); print('tepe', t); np.save(sys.argv[1]+'.npy', x.astype(np.float32)) if '--ham' in sys.argv else None; yaz_wav(sys.argv[1], np.tanh(x/t*2.2)/np.tanh(2.2)*.9)
