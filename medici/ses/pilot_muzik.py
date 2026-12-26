"""Pilotun müziği ve sesleri (sentez, telifsiz). python pilot_muzik.py CIKTI.wav
Tek ezgi üç yerde: Floransa'da ud soyundan telli çalgı, denizde viol, İstanbul'da kaval; madalya kapanırken kararını bulur."""
import sys, os, math; Y = os.path.dirname(os.path.abspath(__file__)); sys.path.append(Y+'/../../truva/ses')
import numpy as np, calgi; calgi.ONB = os.environ.get('MED', '/tmp/claude-0/s/591165240433/scratchpad/med')+'/ses'; os.makedirs(calgi.ONB, exist_ok=True)
from calgi import *
D = 45.; N_ = int((D+3)*SR); M_, E_ = np.zeros((N_, 2)), np.zeros((N_, 2)); R_ = lambda k: np.random.default_rng(int(k)); rg = R_(7); gurl = lambda x: x*db(REF-gur(x))
def ikili(x, pan): return x if x.ndim == 2 else np.stack([x*np.cos((pan+1)*np.pi/4), x*np.sin((pan+1)*np.pi/4)], 1)
def koy(iz, x, t, g=0., pan=0., yer=None, dal=-12.):
    x = ikili(x, pan); x = yankila(x, yer, dal) if yer else x; i = max(0, int(t*SR)); m = min(len(x), len(iz)-i); iz[i:i+m] += x[:m]*db(g)
def cal(L, t, b, tur, g, pan=0., v=.5, ok=0):
    for j, (m, d) in enumerate(L):
        if m: koy(M_, tel_ses(nota(m)+ok, tur, v+rg.uniform(-.07, .07), j), t+rg.normal(0, .005), g+rg.uniform(-1, .6), pan, 'oda', -13.)
        t += d*b
    return t
def dem(L, t0, t1, g=-21., ses='pes', atak=1.3, birak=1.4): [koy(M_, yay([(nota(m), max(.3, t1-t0-birak*.5), 0., '')], ses, R_(nota(m)*3), atak=atak, birak=birak, vib=4.), t0, g, (-.3, .3, 0)[i % 3], 'salon', -8.) for i, m in enumerate(L.split())]
def yayla(L, t, b, ses, g, pan=0.): koy(M_, yay([(nota(m), d*b, 0., 'b' if i % 3 else '') for i, (m, d) in enumerate(L)], ses, R_(len(L))), t, g, pan, 'salon', -7.)
def es(sn, a, b, us, k): m = int(sn*SR); u = np.linspace(0, 1, m); return gurl(bant(R_(k).standard_normal(m), a, b, n=1)*np.sin(np.pi*u**us)**1.5)
def tik(t, g, pan, k): koy(E_, tokmak(.3+.3*rg.random(), R_(k % 7))if k % 5 == 0 else tahta(.35, R_(k % 9), .35), t, g, pan, 'oda', -14.)
def taslar(a, b, n, g=-27.):                                     # yerine oturan taşlar: önce seyrek, varırken sık
    for i in range(n): u = math.sqrt((i+.5)/n); tik(a+(b-a)*(.18+.8*u)+rg.normal(0, .02), g+5*u+rg.uniform(-3, 2), rg.uniform(-.7, .7), i)
T1 = [('D4', 1), ('F4', .5), ('G4', .5), ('A4', 1.5), ('G4', .5), ('F4', .5), ('E4', .5), ('C4', 1), ('D4', 2)]        # özgün ezgi, re dor
BS = [('D3', 2), ('A3', 1), ('D3', 1), ('C3', 1), ('G3', 1), ('D3', 2)]
b = .5
# 0 mektup: tek tel, mermer
koy(E_, es(1.7, 300, 2600, 1.6, 3), .5, -27, .3, 'oda', -12.); koy(E_, tahta(.7, R_(3), .7), 2.05, -20, 0, 'oda', -12.); dem('D2 A2', 1.2, 8., -25); cal([('D4', 1), ('A4', 1.5), ('G4', 1), ('E4', 1)], 1.3, .62, 'lavta', -14, -.1, .4)
# 4,4 Floransa kurulur
taslar(4.4, 7.2, 46); koy(E_, es(2.6, 200, 1800, 1.8, 5), 4.7, -28, 0, 'salon', -9.); koy(M_, tel_ses(nota('D3'), 'bas', .8, 1), 7.05, -12, 0, 'salon', -10.); koy(M_, davul(.6, R_(2)), 7.05, -17, 0, 'salon', -9.)
cal(T1, 7.1, .42, 'lavta', -11, -.1, .55); cal(BS, 7.1, .42, 'lavta', -15, .15, .45); dem('D3 F3 A3', 7., 11.2, -23, 'pes', .7, 1.2)
# 10,4 deniz
taslar(10.4, 13., 30, -29); x = R_(12).standard_normal(int(12.6*SR)); e = np.repeat(np.abs(yavas(R_(4), int(12.6*100)+4, .55, 100))+.35, 480)[:len(x)]; koy(E_, gurl(uclar(bant(x, 180, 1500, n=1)*e, 1.6, 2.)), 11.2, -26, 0, 'acik', -9.)
dem('G2 D3 Bb3', 10.9, 14.6, -21); dem('F2 C3 A3', 14.3, 18.6, -21); yayla([('D4', 1.5), ('F4', .75), ('G4', .75), ('A4', 2.2), ('G4', .8), ('F4', .8), ('E4', .8), ('F4', 1.2), ('D4', 2.6)], 12.2, .55, 'tenor', -13., .1)
for k in range(5): koy(E_, gicirti(.7, ((0, 8), (.4, 20), (1, 9)), R_(k), ince=.7), 12.8+k*2.05, -31, .15, 'oda', -12.)
# 16,2 İstanbul
taslar(16.2, 18.7, 46, -28); koy(M_, davul(.7, R_(4)), 18.6, -15, 0, 'salon', -9.); dem('D2 A2 D3', 18.4, 24.4, -20); cal([('D3', 1), ('A3', 1), ('Bb3', 1), ('A3', 1)]*2, 18.7, .4, 'lavta', -16, -.25, .45)
koy(M_, kaval([(nota('A4'), 1.1, 0., ''), (nota('Bb4'), .35, 0., 'b'), (nota('A4'), .35, 0., 'b'), (nota('G4'), .9, 0., 'b'), (nota('F#4'), .35, 0., ''), (nota('Eb4'), .5, 0., 'b'), (nota('D4'), 1.7, 0., 'b')], R_(5)), 18.9, -13, .2, 'salon', -7.)
# 21,8 taşlar Fatih olur
taslar(21.8, 24.9, 70, -28); koy(E_, es(2.8, 200, 2200, 1.8, 9), 22.1, -27, 0, 'salon', -9.); koy(M_, tel_ses(nota('D3'), 'bas', .85, 2), 24.75, -11, 0, 'salon', -10.); koy(M_, davul(.75, R_(6)), 24.75, -14, 0, 'salon', -9.)
# 25 soru: neredeyse boş, bendir nabız, ezgi bir basamakta asılı kalır
dem('D2 D3', 24.6, 29.8, -23); dem('Eb2 Bb2', 29.4, 33.9, -22)
for k in range(9): koy(M_, bendir('dum' if k % 2 == 0 else 'tek', .5, R_(k)), 25.9+k*.95, -21+.5*k, 0, 'oda', -13.)
koy(M_, kaval([(nota('D4'), 1.5, 0., ''), (nota('Eb4'), .5, 0., 'b'), (nota('F#4'), 1.2, 0., 'b'), (nota('G4'), .5, 0., 'b'), (nota('A4'), 2.3, 0., 'b')], R_(8)), 27.3, -14, .15, 'salon', -7.)
# 33,4 madalya
taslar(33.4, 35.6, 40, -28); koy(E_, es(2.2, 300, 3000, 2., 11), 33.7, -26, 0, 'salon', -9.); [koy(E_, cam(nota(m), .6, R_(i), 2.4), 35.75+i*.03, -17-i, (-.3, .3, 0)[i], 'salon', -7.) for i, m in enumerate('D5 A5 F6'.split())]
koy(M_, davul(.85, R_(3)), 35.7, -13, 0, 'salon', -8.); koy(M_, tel_ses(nota('D3'), 'bas', .9, 3), 35.7, -10, 0, 'salon', -9.); dem('D2 A2 D3 F3 A3', 35.4, 43.2, -20, 'pes', .5, 3.); [koy(E_, tahta(.5, R_(i), .5), 36.22+.13*i, -19, -.5+.2*i, 'oda', -12.) for i in range(6)]
cal(T1, 37.2, .5, 'lavta', -11, -.1, .55); yayla([('D4', 1), ('F4', .5), ('G4', .5), ('A4', 1.5), ('G4', .5), ('F4', .5), ('E4', .5), ('C4', 1), ('D4', 3)], 37.2, .5, 'tenor', -17., .2); cal([('D3', 2), ('A3', 1), ('F3', 1), ('C3', 2), ('D3', 2)], 37.2, .5, 'lavta', -15, .2, .45)
X = (M_+E_)[:int(D*SR)]; k = int(1.4*SR); X[-k:] *= np.cos(np.linspace(0, np.pi/2, k))[:, None]; yaz(sys.argv[1], X*db(-20-gur(X))); print('tamam', gur(X))
