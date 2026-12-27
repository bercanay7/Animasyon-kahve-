"""Pilot: A01-A05, B02-B05 (kaba zaman, anlatım altyazıda)."""
from s_b import *
import s_a
PID = ['A01', 'A02', 'A03', 'A04', 'A05', 'B02', 'B03', 'B04', 'B05']; SON = {}
def kur():
    t = 2.0; ara_ = dict(A03=.9, A04=1.1, A05=.9, B02=4.6, B03=1.0, B04=1.9, B05=.9)
    for i in PID: t += ara_.get(i, .5); d = len(SOZ[i])/13.6+.18*SOZ[i].count('.'); Z[i] = (round(t, 2), round(t+d, 2)); KEL[i] = None; t += d
    FILM[:] = [Sahne('sehirler', s_a.sehirler, 0, Z['B02'][0]-1.4), Sahne('kapi', solon_kapi, Z['B02'][0]-1.4, kel('B02', 'bir gemi')-.1, 'damla', 2.6, x=1420, y=520, serpme=0), Sahne('gemi', solon_gemi, kel('B02', 'bir gemi')-.1, Z['B03'][0]-.5, 'tarak', 2.3, aci=0), Sahne('nil', nil, Z['B03'][0]-.5, kel('B03', 'Eskilerden')-.9, 'damla', 2., x=960, y=1000, serpme=7), Sahne('sais', sais_cocuk, kel('B03', 'Eskilerden')-.9, Z['B05'][1]+3.1, 'girdap', 2.4, x=850, y=540), Sahne('su', lambda k, t: None, Z['B05'][1]+3.1, 999, 'damla', 2., x=1330, y=470)]
    q = s_a.a_zaman(); HALKA[:] = [(*s_a.L, q['d1'], 1.), (*s_a.Rr, q['d2'], 1.)]; SON['t'] = Z['B05'][1]+5.
kur()
if __name__ == '__main__':
    import time
    print({k: v for k, v in Z.items()}, 'son', SON['t']); [print(s.ad, round(s.t0, 2), round(s.t1, 2)) for s in FILM]
    T = [float(x) for x in sys.argv[2:]] or np.linspace(.5, SON['t']-.3, 24); S = .34; O = []; t0 = time.time()
    for t in T: im = kare(float(t), S); im = im.copy(); cv2.putText(im, f'{t:.1f}', (8, 22), 0, .6, (255, 0, 0), 2); O.append(im)
    n = 4; O += [O[0]*0]*(-len(O) % n); yaz(np.vstack([np.hstack(O[i:i+n]) for i in range(0, len(O), n)]), sys.argv[1]); print(round((time.time()-t0)/len(T), 2), 's/kare')
