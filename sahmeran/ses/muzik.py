"""Şahmeran'ın davulu, müziği, efektleri ve miksi. python muzik.py [yalniz] -> VERI/ana.wav (-14 LUFS)
Davul film boyunca hiç durmaz; vuruş listesi görüntüyle ortaktır (film/saat.py). Yeraltında boğuk, yukarıda açık duyulur. I bölümünde susar: iki saniye tam sessizlik.
Ezgiler özgün: S (Şahmeran, hüseynî), AGIT (duvak, hicaz), GUNDUZ (yukarının neşeli yalanı). Çalgılar truva/ses/calgi.py (sentez); davul derisi ve on efekt ElevenLabs ses efekti."""
import sys, os, wave, json, functools, subprocess; Y = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, Y+'/../film'); sys.path.append(Y+'/../../truva/ses')
import numpy as np
from calgi import *; from calgi import cam as _cam
from scipy.ndimage import maximum_filter1d
import saat as T_; from saat import Z, B, AN, V, DAVUL, SUS, DON, SON, sz
cam = lambda m, *a, **k: _cam(nota(m), *a, **k); KL = '/tmp/claude-0/s/168265060195/scratchpad/sahmeran'; VERI = KL+'/veri'; SFX = KL+'/sfx'; D = SON
N_ = int((D+4)*SR); M_, E_, D_ = [np.zeros((N_, 2)) for _ in range(3)]; rg = np.random.default_rng(42); KIRIK = None
def koy(iz, x, t, g=0., pan=0., yer=None, dal=-12.):
    if yer: x = yankila(x if x.ndim == 2 else np.stack([x*np.cos((pan+1)*np.pi/4), x*np.sin((pan+1)*np.pi/4)], 1), yer, dal)
    elif x.ndim == 1: x = np.stack([x*np.cos((pan+1)*np.pi/4), x*np.sin((pan+1)*np.pi/4)], 1)
    i = int(t*SR)
    if i < 0: x = x[-i:]; i = 0
    n = min(len(x), N_-i); n > 0 and iz[i:i+n].__iadd__(x[:n]*db(g))
gurl = lambda x: x*db(REF-gur(x))
@functools.lru_cache(None)
def fx(ad, a=0., b=None, gir=.004, cik=.06, us=0., alt=0.):
    """efektten kesit, gürlüğü REF"""
    x = oku(f'{SFX}/{ad}.mp3').astype(float); x = x[int(a*SR):int(b*SR) if b else None].copy(); x = egim(x, us) if us else x; x = yuk(x, alt) if alt else x; return gurl(uclar(x, gir, cik))
def esinti(sn, a, b, egri, tohum=1): r = np.random.default_rng(tohum); n = int(sn*SR); return gurl(bant(r.standard_normal(n), a, b, n=1)*egri(np.linspace(0, 1, n)))
hav = lambda t: np.sin(np.pi*t)**2
def cal(L, t0, bpm, tur='lavta', g=-9., ok=0, pan=0., yer=('oda', -13.), son=1e9, v=.55, kay=.006):
    t = t0; b = 60/bpm
    for j, (n, d) in enumerate(L):
        if t >= son: break
        if n is not None: koy(M_, tel_ses(nota(n)+ok, tur, min(.9, v*(1.12 if (t-t0)/b % 1 < .01 else .86)+rg.uniform(-.06, .06)), j), t+rg.normal(0, kay), g+(1. if d >= 1 else -.5)+rg.uniform(-.8, .5), pan, *yer)
        t += d*b
    return t
def dem(L, t0, t1, g=-20., ses='pes', atak=1.2, birak=1.2, yer='salon', **p): [koy(M_, yay([(nota(m), max(.2, t1-t0-birak*.5), 0., '')], ses, np.random.default_rng(int(nota(m)*3)), atak=atak, birak=birak, vib=4., **p), t0, g, (-.3, .3, 0)[i % 3], yer, -8.) for i, m in enumerate(L)]
def nefes(L, t0, bpm, g=-11., ok=0, pan=.05, dal=-5., **k): b = 60/bpm; koy(M_, kaval([(None if n is None else nota(n)+ok, d*b) for n, d in L], np.random.default_rng(3), soluk=.75, **k), t0, g, pan, 'salon', dal)
def yayla(L, t0, bpm, ses='tenor', g=-13., ok=0, pan=0., **p): b = 60/bpm; koy(M_, yay([(None if n is None else nota(n)+ok, d*b, 0., 'b' if i % 3 else '') for i, (n, d) in enumerate(L)], ses, np.random.default_rng(len(L)), **p), t0, g, pan, 'salon', -7.)
E2, B2 = 63.5, 70.5                                                    # hüseynînin yarım pes mi ve si'si
S_ = [('A4', 2), ('G4', .5), ('A4', .5), (B2, 1), ('A4', 1), ('G4', .5), ('F4', .5), ('G4', 1), (E2, 1), ('D4', 3), (None, 1), ('D4', 1), ('F4', 1), ('G4', 1), ('A4', 2), ('C5', 1), (B2, .5), ('A4', .5), ('G4', 1), ('A4', 4)]
AGIT = [('A4', 1.5), ('Bb4', .5), ('A4', 1), ('G4', 1), ('F#4', 1), ('G4', .5), ('F#4', .5), ('Eb4', 1), ('D4', 3), (None, 1), ('D4', .5), ('Eb4', .5), ('F#4', 1), ('G4', 1), ('A4', 2), ('C5', .5), ('Bb4', .5), ('A4', 1), ('G4', .5), ('F#4', .5), ('Eb4', 1), ('D4', 4)]
GUNDUZ = [('D5', .5), ('A4', .5), ('D5', .5), ('E5', .5), ('F#5', 1), ('E5', .5), ('D5', .5), ('E5', .5), ('F#5', .5), ('G5', .5), ('F#5', .5), ('E5', 1), ('C#5', 1), ('D5', .5), ('E5', .5), ('F#5', .5), ('A5', .5), ('G5', .5), ('F#5', .5), ('E5', 1), ('D5', .5), ('C#5', .5), ('B4', .5), ('C#5', .5), ('D5', 2)]
KANUN = [('D4', .5), ('A4', .5), ('D5', .5), ('F5', .5), (75.5, .5), ('D5', .5), ('A4', .5), ('F4', .5), ('C4', .5), ('G4', .5), ('C5', .5), (75.5, .5), ('D5', .5), ('C5', .5), ('G4', .5), (E2, .5)]
# ---------- davul ----------
@functools.lru_cache(None)
def deri(i, v):
    """gerçek deri örneği + tokmağın tahtası + alttaki itme"""
    x = oku(f'{SFX}/dum{1+i % 4}.mp3').astype(float)[:int(1.6*SR)]; x = x/np.abs(x).max(); n = len(x); t = np.arange(n)/SR; r = np.random.default_rng(100+i); x = egim(x, .42, 90, 1800); x = x/np.abs(x).max(); k = bant(r.standard_normal(n), 260, 2300, n=1)*np.exp(-t/(.011+.004*(1-v))); a = .55*np.sin(2*np.pi*np.cumsum(58*(1+.5*np.exp(-t/.02)))/SR)*np.exp(-t/.26); y = x+.34*v*k/np.abs(k).max()+a*np.minimum(1, t/.003)
    return uclar(np.tanh(1.5*y), 0, .25)*db(REF-gur(y))
@functools.lru_cache(None)
def cubuk(i): r = np.random.default_rng(300+i); y = bendir('tek', .55, r, 236)*.8; n = len(y); t = np.arange(n)/SR; k = bant(r.standard_normal(n), 2000, 7500, n=1)*np.exp(-t/.0035); return gurl(y+.9*np.abs(y).max()*k/np.abs(k).max())
def davulu_diz():
    bas = lambda q: max((b for b in B if B[b] <= q+1e-6), key=lambda b: B[b]); G = dict(A=-5., B=-9., C=-9., D=-10., E=-6., F=-8., G=-8., H=-8., I=-5., J=-4.)
    for i, (t, a, v) in enumerate(DAVUL):
        g = G[bas(t)]+(4. if t >= Z['G07'][0]-.3 and t < B['H'] else 0)+(3.5 if abs(t-DON) < .1 else 0)+(2. if t > AN['kart'] else 0); koy(D_, deri(i, v) if a == 'dum' else cubuk(i % 7), t+(0 if a == 'dum' and v > .9 else rg.normal(0, .004)), g+20*np.log10(max(.2, v))-(7. if a == 'tek' else 0), -.06 if a == 'dum' else .12, 'salon', -13.)
def yeralti(x):
    """aşağıdayken davul toprağın içinden gelir"""
    a = np.zeros(N_//480+2); t = np.arange(len(a))/100
    for p, q in ((B['B']+10.4, B['B']+16), (Z['B03'][0], Z['B05'][0]-1), (B['C'], B['D']-.2), (Z['E02'][1]+.7, B['F']-.2), (B['F'], B['G']-.4), (Z['I01b'][0]+.6, B['J']-.1)): a = np.maximum(a, np.clip((t-p)/.5+.5, 0, 1)*np.clip((q-t)/.5+.5, 0, 1))
    k = np.repeat(a, 480)[:N_][:, None]; return x*(1-k)+(alc(x, 420, n=1)*1.5+alc(x, 1500, n=1)*.10)*k
def yazi(ad, t0, t1, g=-19., p0=.6): sn = t1-t0; x = fx(ad); L = len(x)/SR-p0; koy(E_, uclar(dongu(x[int(p0*SR):], int(sn*SR)) if sn > L else x[int(p0*SR):int((p0+sn)*SR)].copy(), .03, .12), t0, g)
def parilti(t0, sn, n, g=-24., a='D6', cik=1, pan=.6):
    L = N('D5 F5 G5 A5 C6 D6 F6 G6 A6 C7 D7'); [koy(E_, cam(L[int(np.clip((i/n if cik else 1-i/n)*len(L)+rg.integers(-1, 2), 0, len(L)-1))]+0, .5, np.random.default_rng(i), .35), t0+sn*i/n+rg.normal(0, .015), g+rg.uniform(-4, 2), rg.uniform(-pan, pan), 'salon', -9.) for i in range(n)]
def tok(t, g=-14., boy=.7, pan=0., yer='oda'): koy(E_, tahta(.7, np.random.default_rng(int(t*100)), boy), t, g, pan, yer, -12.)
def beste():
    global KIRIK
    KIRIK = V*4*np.ceil((Z['G07'][1]+.5)/(V*4)-.5)+V*2; KIRIK = KIRIK if KIRIK > Z['G07'][1]+.6 else V*4*np.ceil((Z['G07'][1]+.6)/(V*4)); z = lambda i, e=0: Z[i][e]; davulu_diz()
    # --- A ---
    yazi('kaz1', .0, 1.35, -15); parilti(1.2, 1.9, 22, -25); dem(['D3', 'A3'], 1.6, 4.85, -21, 'tenor', atak=1.4, birak=.12); nefes([('A4', 2), (B2, .5), ('A4', .5), ('G4', 1)], 2.2, 75, -20); koy(E_, fx('cat1'), 4.8-.24, -2, .25, 'oda', -14.); koy(E_, fx('cat2'), 4.86-.33, -9, .5)
    dem(['D2', 'Eb2'], 5.3, B['B']+.3, -17, atak=3.); koy(E_, esinti(6.4, 90, 520, lambda t: t**1.6*(1-t)**.12, 4), 8.2, -17); koy(E_, esinti(1.5, 200, 2400, lambda t: t**2.5, 5), 12.95, -16)
    # --- B ---
    b = B['B']; koy(E_, esinti(1.3, 260, 2600, hav, 91), B['C']+1.05, -17); koy(M_, tel_ses(38, 'bas', .8, 2), B['C']+1.1, -9, 0, 'salon', -8.)          # göz yarığı açılır
    koy(E_, uclar(cirpir(z('B04', 1)-b+.5, np.random.default_rng(5), 5), 1.5, .5), b+.8, -31); parilti(b+.3, 1.6, 9, -28, cik=0); cal([(n, d) for n, d in S_], b+1.6, 100, 'lavta', -14, -12, -.2, son=z('B02')-.2); cal([('D3', 1), ('A3', 1), ('F3', 1), ('A3', 1)]*6, z('B01')-.2, 75, 'bas', -17, son=sz('B02', 'içi')-.4)
    cal(GUNDUZ, z('B02')-.1, 150, 'lavta', -16, -12, .25, son=sz('B02', 'içi')-.5); g = sz('B02', 'içi')-.45; dem(['D3', 'A3', 'F#4'], g, z('B03')+.2, -19, 'tenor', atak=1.2); parilti(g+.6, 1.5, 16, -25, cik=0); koy(E_, esinti(1.9, 160, 1500, hav, 7), g-.1, -21)
    a = z('B03')-.35; koy(E_, gicirti(4.4, r=np.random.default_rng(3)), a, -25, -.2, 'salon'); [(tok(a+1.5+i*.62, -21, .45, .2), koy(E_, tel_ses(50+[0, 3, 5, 7, 10][i], 'lavta', .6, i), a+1.5+i*.62, -14, .1, 'oda')) for i in range(5)]; cal([('D3', 1), ('F3', 1), ('G3', 1), ('A3', 1), ('C4', 1), ('A3', 1)], a+.4, 75, 'bas', -17, son=z('B04')-.3)
    k = sz('B04', 'ipi')+.12; koy(E_, gicirti(1.1, r=np.random.default_rng(8)), k-1.1, -19); koy(E_, fx('kaz2', .5, .9), k-.03, -10); koy(E_, esinti(1.1, 120, 1700, lambda t: t*(1-t)**.4, 9), k+.05, -13); [tok(k+.75+i*.17, -24+i*-1., .4, .3) for i in range(7)]; e = z('B04', 1)+.25; koy(E_, fx('kapak1', 1.6, 4.6, .1, .5), e-1.77, -11, 0, 'salon', -9.)
    y0 = sz('B05', 'incecik')-.25; k0 = sz('B05', 'Eliyle')-.1; k1 = B['C']; koy(E_, fx('hamam1', 0, 8, .5, 1.), e+.4, -31); koy(M_, yay([(nota('A5'), k0-y0+.5, 0.)], 'tiz', np.random.default_rng(3), atak=1.6, vib=6.), y0, -28, .2, 'salon', -5.)
    for i in range(T_.KAZN): q = T_.kaz_t(i+.2); koy(E_, esinti(.24, 700+40*i, 5200, lambda t: t**.4*(1-t), i), q, -18+.35*i, .15*(-1)**i)
    dem(['D3', 'A3', 'D4', 'F#4', 'A4'], k0+.6, k1+1.0, -21, 'tenor', atak=3.2, birak=1.2); parilti(k1-1.7, 2.2, 34, -22); koy(E_, esinti(1.6, 300, 6000, lambda t: t**3, 12), k1-1.55, -15)
    # --- C ---
    c = B['C']; koy(E_, uclar(fx('yil1', 2., 18., 1., 1.5).copy(), 1.5, 1.5), c+1.1, -31, -.3); koy(E_, uclar(fx('yil2', 3., 12., .5, 1.).copy(), .4, 1.), sz('C01', 'Siz')-.25, -23, .2); d1 = z('C05')-.3
    cal(KANUN*8, c+1.6, 75, 'altin', -19, 0, -.3, ('salon', -9.), son=z('C04')-.8, v=.4); cal([('D3', 2), ('A2', 2), ('C3', 2), ('G2', 2)]*4, c+1.6, 75, 'bas', -17, son=z('C04')); g = z('C03')+.25; koy(E_, esinti(1.8, 500, 5200, hav, 13), g-.2, -22); nefes(S_[:10], g+.7, 75, -13); dem(['D3', 'A3', 'F4'], g+.5, z('C04')+.2, -21, 'tenor', atak=2.)
    q = sz('C03', 'gerisi')-.1; [koy(M_, tel_ses(m, 'altin', .5, i), q+i*.11, -17+.3*i, -.6+i*.07, 'salon', -8.) for i, m in enumerate(N('A5 G5 F5 D5 C5 A4 G4 F4 D4 C4 A3 G3 F3 D3 A3 D4 F4 A4'))]
    cal(S_, z('C04')-.3, 75, 'altin', -18, 0, -.2, ('salon', -8.), son=d1, v=.4); cal([('D3', 2), ('F3', 2), ('G3', 2), ('A3', 2)], z('C04')-.3, 75, 'bas', -18, son=d1); k = sz('C05', 'dedi')-.05; dem(['D2', 'Eb3', 'A3'], z('C05')-.2, z('C06')-.9, -20, 'tenor', atak=.9); koy(E_, cam('Eb6', .7, np.random.default_rng(3), .9), k+.35, -20, .1, 'salon', -6.)
    a0, a1 = z('C06')-1.1, z('C07')-.35; j = 0; t = a0+.3
    while t < a1: m, d = KANUN[j % 16]; koy(M_, tel_ses(nota(m)+(12 if (j//16) % 2 else 0), 'altin', .5, j), t, -18, .5*np.sin(j*.4), 'salon', -9.); u = (t-a0)/(a1-a0); t += .4-.27*np.sin(np.pi*min(1, max(0, u)))**1.5; j += 1
    dem(['D3', 'A3', 'D4'], a0, a1+.3, -22, 'tenor', atak=2.); g0 = z('C07')+.2; yazi('kaz1', g0-.1, sz('C07', 'evini')+.2, -21); cal([('D4', 1), ('F4', 1), ('A4', 1.5), ('G4', .5), ('F4', 1), (E2, 1), ('D4', 2)], z('C07')-.1, 75, 'lavta', -14); dem(['D3', 'Bb3'], z('C08')-.4, z('C09')+.1, -22, 'tenor', atak=.7); koy(M_, tel_ses(38, 'bas', .8, 1), z('C09', 1)+.12, -10, 0, 'salon', -9.)
    a = z('C10')-.4; q = sz('C10', 'Sonra')-.25; dem(['D3', 'A3', 'Eb4'], a, q+.1, -20, 'tenor', atak=2.2, birak=.3); [koy(M_, tel_ses(m, 'altin', .55, i), q+.05+i*.07+.35, -16, .5*(-1)**i, 'salon', -9.) for i, m in enumerate([50, 53, 55, 57, 60, 62, 63.5, 65, 67, 69, 72, 74, 77, 79, 81])]; nefes([('D5', 1), ('C5', .5), (B2, .5), ('A4', 2), ('G4', .5), ('A4', 2.5)], q+1.2, 75, -15); [tok(q+1.2+i*.62, -25, .35) for i in range(4)]
    v_ = sz('C11', 'Su')-.35+.42; koy(E_, cam('A6', .9, np.random.default_rng(1), .6), v_, -13, 0, 'salon', -5.); parilti(v_+.05, 1.85, 40, -21, cik=0); parilti(z('C11')+1.9, 1.0, 10, -28); dem(['D3', 'A3'], v_, B['D']+.4, -21, 'tenor', atak=.6)
    # --- D ---
    d = B['D']; koy(E_, esinti(1.0, 300, 3400, hav, 21), d-.2, -19); s_ = z('D02')-.5; cal(GUNDUZ*3, d+.3, 150, 'lavta', -14, 0, .2, son=s_); cal([('D3', 1), ('A3', 1)]*20, d+.3, 150, 'bas', -17, son=s_); koy(E_, esinti(3., 1500, 6500, hav, 22), d+2.6, -31, .5)
    a = z('D02')-.4; dem(['D2', 'A2'], a, z('D04')-.2, -19, atak=.8); [koy(E_, inle((1.5, 1.7, 1.3)[i], np.random.default_rng(i)), q, -16, .1, 'oda', -9.) for i, q in enumerate((a+.3, z('D02', 1)-.6, z('D03', 1)+.0))]; cal(minor(GUNDUZ), z('D03')-.1, 110, 'lavta', -19, 0, .3, son=z('D04')-.3); tok(z('D03')+.6, -20, .9, -.2)
    a = z('D04')-.35; koy(E_, esinti(.7, 700, 5200, hav, 23), a+.65, -19); dem(['D3', 'F3', 'Ab3'], sz('D04', 'Dinlensin')-.6, z('D05')-.2, -18, 'tenor', atak=.8); k = sz('D04', 'Dinlensin')-.1; k2 = z('D04', 1)+.2; [koy(E_, fx('kaz2', .5, .66, .002, .03), k+(k2-k)*i/24, -23, -.3+.6*i/24) for i in range(24)]
    a = z('D05')-.35; s1 = a+1.35; s2 = s1+1.15; cal(GUNDUZ*2, a+.1, 170, 'lavta', -13, 0, .1, son=z('D06')-.4); cal([('D3', 1), ('A3', 1)]*9, a+.1, 170, 'bas', -16, son=z('D06')-.4); koy(E_, kalabalik(1.5, 'soz', 14, 'eeekc', 3), a, -21, 0); koy(E_, fx('altin1', .85, 2.6, .01, .4), s1, -13); [(koy(E_, tahta(.9, np.random.default_rng(i), .75), T_.g_(s2+.1)+i*V/2, -8, .3, 'oda', -14.)) for i in range(4)]
    a = z('D06')-.4; son = z('EL2', 1); koy(E_, uclar(dongu(fx('hamam1'), int((B['E']-a)*SR)), 1., .6), a, -25); koy(E_, uclar(kalabalik(z('D08')-z('D07')+.8, 'soz', 18, 'eeeekk', 5), .5, .6), z('D07')-.5, -25, 0, 'salon', -5.); dem(['D3', 'A3'], a, z('D07')-.2, -22, 'tenor', atak=1.); cal(GUNDUZ*2, z('D07')-.2, 150, 'lavta', -18, 0, .3, ('salon', -7.), son=z('D08')-.4)
    g = sz('D07', 'Gülen')-.25; q = (z('D08')-.3-g)/3; [koy(E_, fx('su1' if i % 2 == 0 else 'su2', .4, 3.0, .01, .8), g+i*q+.10, -13, (.3, -.3, .2)[i], 'salon', -9.) for i in range(3)]
    a = z('D08')-.3; g = sz('D08', 'Sonra')-.3; koy(E_, gicirti(.6, r=np.random.default_rng(31)), g-.75, -17, -.2, 'oda'); koy(M_, tel_ses(38, 'bas', .8, 0), a+.2, -10); cal([('D3', .5), ('Eb3', .5), ('D3', .5), ('F3', .5)]*8, g, 150, 'bas', -13, son=z('D09')-.4); [tok(g+.2+i*.29, -21, .5, .2*(-1)**i) for i in range(int((z('D09')-.5-g)/.29))]
    vur = sz('D09', 'döktüler')-.15; koy(E_, fx('su2', .35, 4.6, .01, 1.2), z('D09')-.05, -10, 0, 'salon', -9.); dem(['D3', 'Eb3', 'A3'], vur, z('EL1')+.3, -17, 'tenor', atak=1.8); parilti(vur+.1, 1.7, 30, -20); koy(E_, esinti(1.3, 1200, 7000, hav, 33), z('EL1')-.9, -21); yazi('bugu1', z('EL1'), z('EL1', 1)-.3, -13, .3); yazi('bugu1', z('EL2'), z('EL2', 1)-.75, -12, .5)
    parilti(z('EL2')-.3, 1.7, 40, -18, pan=1.); dem(['D2', 'Eb2'], z('EL1'), son+.2, -17, atak=2.); koy(M_, tel_ses(26, 'bas', .9, 1), z('EL2', 1)-.6, -8, 0, 'salon', -8.)
    # --- E ---
    e = B['E']; dem(['D2', 'A2', 'Eb3'], e+.2, z('E02')-.3, -16, atak=2.6, birak=.3); s1 = sz('E02', 'söylemedi', uc=1); koy(E_, uclar(fx('yil2', 2.5, 7.5, .5, .8).copy(), .5, .9), s1+.15, -14); koy(E_, uclar(fx('yil1', 5., 9.5, .5, .8).copy(), .7, .9), s1+.35, -17, .4); parilti(s1-.05, .5, 5, -24, cik=0); dem(['D2'], s1+.1, z('E03', 1)+.5, -20, atak=.8)
    # --- F ---
    f = B['F']; [koy(E_, alc(davul(.9, np.random.default_rng(i), 41), 240), f+.15+i*.62, -7, (-.3, .3)[i % 2], 'salon', -10.) for i in range(6)]; [koy(E_, uclar(cirpinti(1.2, np.random.default_rng(i), 34., 900, 5200, .006), .05, .6), f+.25+i*.62, -20, rg.uniform(-.5, .5)) for i in range(6)]; koy(E_, uclar(fx('yil2', 8., 13., .8, 1.).copy(), 1.1, 1.2), f+.7, -11, -.2); koy(E_, uclar(fx('yil1', 9., 13., .8, 1.).copy(), 1.1, 1.2), f+1.0, -12, .4)
    koy(E_, uclar(dongu(gurl(kayit('torches')), int(3.6*SR)), .6, .4), z('F04')-.4, -21)
    a = z('F02')-.3; dem(['D3', 'A3'], a, z('F03')-.2, -21, 'tenor', atak=1.5); yayla(S_[:10], a+.5, 75, 'tenor', -14); q = sz('F02', 'Merak')-.35; nefes(S_[10:], q+.4, 75, -14); koy(E_, cam('D6', .7, np.random.default_rng(3), .8), q+2.1, -19, .1, 'salon', -6.)
    a = z('F03')-.2; cal([('A4', 1), ('G4', 1), ('F4', 1), (E2, 1), ('D4', 3)], a+.6, 75, 'altin', -18, 0, 0, ('salon', -7.), v=.35); koy(E_, uclar(fx('yil1', 12., 16., .5, 1.5).copy(), .4, 2.), a, -24); yazi('kaz1', z('EL3'), z('EL3', 1)-1.0, -17); a = z('F04')-.45; dem(['D2', 'Eb2'], z('EL3', 1)-.5, B['G']-.1, -17, atak=1.5, birak=.4); koy(E_, uclar(alc(kalabalik(3.4, 'soz', 12, 'eeekk', 9), 900), .5, .5), a, -18, 0, 'salon', -6.); koy(E_, esinti(3.4, 500, 4200, lambda t: .7+.3*np.sin(t*90)*np.sin(t*57), 41), a, -29)
    # --- G ---
    g = B['G']; koy(E_, uclar(dongu(fx('hamam1'), int((z('G06', 1)-g)*SR)), 1., 1.), g+.2, -26); nefes(AGIT, g+1.4, 75, -13, dal=-4.); dem(['D3', 'A3'], g+.6, z('G05')-.2, -23, 'tenor', atak=2.); koy(E_, fx('su1', .4, 4.5, .02, 1.2), z('G02')-.05, -13, 0, 'salon', -7.); koy(E_, fx('tac1', 1.30, 3., .002, .3), sz('G03', 'çıkardılar')+.12, -11, 0, 'salon', -8.); q = sz('G03', 'saçını')-.3; [koy(E_, esinti(.7, 1500, 6800, hav, 50+i), q+.15+i*.72, -23, -.2) for i in range(3)]
    q = z('G04')-.35; koy(E_, esinti(1.1, 400, 4200, hav, 55), q, -19); [koy(E_, cam(96+rg.integers(0, 12), .6, np.random.default_rng(i), .16), q+.5+rg.uniform(0, 1.), -27, rg.uniform(-.6, .6)) for i in range(16)]; fs = sz('G05', 'fısıldadı')-.5; [koy(E_, esinti(.24, 1800, 6500, hav, 60+i), fs+i*.27+rg.uniform(0, .05), -25+3*np.sin(i), -.25) for i in range(int((z('EL5', 1)-.8-fs)/.27))]; parilti(fs+.2, 1.4, 14, -26); dem(['D3', 'Eb3', 'A3'], z('EL4')-.6, z('G06')-.1, -20, 'tenor', atak=1.8); nefes(AGIT[10:], z('EL4')-.3, 75, -17); yazi('kaz1', z('EL4'), z('EL4', 1)-.5, -20); yazi('kaz1', z('EL5'), z('EL5', 1)-.8, -20, 2.5)
    q = z('G06')-.3; dem(['D3', 'Bb3'], q, z('G07')-.1, -21, 'tenor', atak=.8); koy(E_, cam('Bb5', .7, np.random.default_rng(4), .8), q+.8, -20, .1, 'salon', -6.); koy(E_, fx('cat2'), KIRIK-.33, -1, -.1, 'oda', -13.); koy(E_, fx('cat1'), KIRIK+.18-.24, -5, -.4, 'oda', -13.); dem(['D2', 'Eb2', 'A2'], KIRIK+.1, B['H']+.6, -12, atak=1.6, birak=.8); koy(E_, esinti(B['H']-KIRIK-.3, 90, 900, lambda t: t**1.4, 61), KIRIK+.5, -12); nefes([('D5', 1.5), ('Eb5', .5), ('D5', 2)], z('G07')-.2, 75, -15)
    # --- H ---
    h = B['H']; koy(E_, uclar(dongu(fx('kazan1'), int((z('H02')-h+.2)*SR)), .6, .5), h+.6, -19); s1 = sz('H02', 'içti', uc=1)+.25; cal(GUNDUZ*3, h+.9, 150, 'lavta', -13, 0, .2, son=s1); cal([('D3', 1), ('A3', 1)]*16, h+.9, 150, 'bas', -16, son=s1); t = s1; j = 0
    while t < s1+3.1: u = (t-s1)/3.1; koy(M_, hizla(tel_ses(nota(GUNDUZ[j % 25][0]), 'lavta', .5, j), 1-.42*u), t, -14-6*u, .2, 'salon', -8.); t += .2+.32*u; j += 1          # ezgi vezirle birlikte erir
    i0 = sz('H02', 'Vezir')-.1; koy(E_, fx('tac1', 1.34, 2.4, .002, .3), i0+.05, -19, .2, 'oda'); [koy(E_, gurl(alc(bendir('tek', .4, np.random.default_rng(i), 150), 500)), i0+.5+i*.34, -20) for i in range(3)]; koy(E_, alc(fx('su1', .5, 5., .1, 1.5), 900), s1+.1, -13); dem(['D2', 'Eb2'], s1, z('H03')-.1, -16, atak=1.); a = z('H03')-.35; i1 = sz('H03', 'içti', uc=1); koy(E_, esinti(.9, 700, 5200, hav, 71), a, -21); [koy(E_, cam(90+i, .4, np.random.default_rng(i), .12), a+i*.08, -30) for i in range(9)]; cal(GUNDUZ, i1+.1, 150, 'lavta', -14, 0, .2, son=z('H04')-.2)
    a = z('H04')-.35; i1 = sz('H04', 'içti', uc=1); kf = sz('H04', 'kendine')-.1; dem(['D3', 'A3', 'D4', 'F#4'], i1, kf+.7, -20, 'tenor', atak=1.6); parilti(i1+.1, 1.0, 14, -23); [koy(M_, tel_ses(m, 'altin', .5, i), i1+.2+i*.15, -17, .6*(-1)**i, 'salon', -8.) for i, m in enumerate(N('D4 F#4 A4 B4 D5 E5 F#5 A5 B5 D6 E6 F#6'))]; koy(E_, esinti(.6, 200, 2200, lambda t: t**2, 73), kf+.05, -14); koy(E_, tahta(.9, np.random.default_rng(4), 1.5), kf+.01, -9, 0, 'salon', -9.); cal(minor(GUNDUZ), z('H05')-.3, 96, 'lavta', -17, 0, .1, ('salon', -5.), son=B['I']-.6)
    # --- I ---
    i_ = B['I']; dem(['D2', 'Eb2'], i_, SUS-.02, -18, atak=2., birak=.05); parilti(i_+1.3, 2., 8, -28); dm = sz('I01', 'Yanılmış', uc=1)-.25; koy(E_, hizla(cam('D4', .9, np.random.default_rng(6), .12), .8), dm+.75, -12, 0, 'salon', -6.); nefes([('A4', 2), ('G4', 1), ('F4', 1), (E2, 2), ('D4', 3)], z('I01b')-.2, 75, -18)
    u = AN['uyan']; n = int((DON-u+.02)*SR); w = np.linspace(0, 1, n)[:, None]; hs = np.stack([dongu(fx('yil2', 2., 22.), n), dongu(fx('yil1', 2., 18.), n)], 1); E_[int(u*SR):int(u*SR)+n] += hs*db(-44+35*w**.55); gr = esinti(DON-u, 45, 190, lambda t: t**2.2, 81); koy(E_, gr, u, -5); [koy(E_, uclar(cirpinti(1.4, np.random.default_rng(i), 30., 500, 4200, .01), .1, .5), u+4.2+i*.8, -19+1.5*i, rg.uniform(-.6, .6)) for i in range(5)]
    koy(E_, uclar(fx('yil2', 14., 17., .3, .3).copy(), .9, .1), DON-2.6, -9); [koy(E_, gurl(alc(bendir('dum', .5, np.random.default_rng(i), 70), 300)), DON-2.4+i*.62, -16+i*2.) for i in range(4)]          # öne gelen
    n = int(3.6*SR); koy(E_, np.stack([dongu(fx('yil2', 2., 22.), n), dongu(fx('yil1', 2., 18.), n)], 1)*np.linspace(1, 0, n)[:, None]**3, DON+.02, -14); koy(E_, alc(davul(1., np.random.default_rng(2), 38), 400), DON, -2, 0, 'salon', -7.)
    yazi('kaz1', z('EL6'), z('EL6', 1)-.9, -18); yazi('kaz1', z('EL7'), z('EL7', 1)-1.1, -16, 2.); dem(['D2', 'A2'], DON+1.5, B['J']-.3, -19, atak=2.); nefes(S_[:10], z('EL7')-.3, 75, -19)
    # --- J ---
    j = B['J']; koy(E_, esinti(z('J03', 1)-j, 400, 3600, lambda t: .7+.3*np.sin(t*210)*np.sin(t*133), 91), j, -35, .5); cal([('D3', 2), ('A2', 2), ('C3', 2), ('G2', 2), ('D3', 4)], j+1.4, 75, 'lavta', -17); yazi('kaz1', z('EL8')+.05, z('EL8')+1.9, -15); yazi('kaz1', z('EL8')+2.6, z('EL8', 1)-.25, -15, 3.); parilti(z('EL8')+2.2, 1.4, 22, -24, pan=1.); nefes([('A4', 2), ('G4', .5), ('A4', .5), (B2, 1), ('A4', 1), ('G4', .5), ('F4', .5), (E2, 1), ('D4', 4)], z('J03')-.4, 75, -15)
    q = z('J03', 1)+.5; yazi('kaz1', q, q+1.3, -15, 1.); k = AN['kart']; yazi('kaz1', k+.1, k+2.3, -17, 2.); cal([('D4', 1), ('F4', 1), ('G4', 1), ('A4', 2)], k+.2, 75, 'altin', -20, 0, 0, ('salon', -6.), v=.35); yazi('kaz1', z('EL9'), z('EL9')+1.5, -16); yazi('kaz1', z('EL9')+1.55, z('EL9', 1)-.3, -16, 3.)
    ucuncu(z)
def ucuncu(z):
    """üçüncü turun hareketleri: her birinin sesi resimle aynı zamandan okur"""
    R_ = np.random.default_rng(77); vin = lambda t, sn, a, b, g, e=hav, pan=0., yer=None: koy(E_, esinti(sn, a, b, e, int(t*10)), t, g, pan, *((yer, -9.) if yer else ())); ALT = N('D4 F4 G4 A4 C5 D5 F5 G5 A5 C6 D6 F6')
    q = sz('B01', 'ben')-.25; parilti(q+.1, .8, 8, -27); q = sz('B01', 'Gece')-.05; vin(q, 1.1, 160, 2000, -18, lambda t: t**.7*(1-t)**.6); koy(M_, hizla(tel_ses(45, 'bas', .6, 7), .9), q+.1, -15, 0, 'salon', -8.); koy(E_, gicirti(.8, r=np.random.default_rng(46)), q+.05, -27)
    # C: yılan seli, çizgiye dönüş, halka, eller, sakal, örgü, göz, kapı
    a = z('C02')-.55; ay = z('C03')-.15; g0 = sz('C03', 'ayrıldı')-.05; g1 = sz('C03', 'geldi', uc=1)+.05; koy(E_, uclar(fx('yil1', 3., 8.5, .3, .8).copy(), .5, .9), a, -21, -.3); [vin(a+.1+i*.42, .55, 350, 2600, -24, pan=.6*(-1)**i) for i in range(6)]; vin(ay, 1.3, 240, 3600, -15, lambda t: t*(1-t)**.6); vin(ay+.2, .4, 700, 4200, -19)
    [koy(M_, tel_ses(ALT[int(i*11/17)]+(12 if i > 13 else 0), 'altin', .55, i), g0+.25+i*.062, -17+.25*i, .7*(-1)**i, 'salon', -8.) for i in range(18)]; parilti(g0+.6, 1., 22, -21); koy(E_, cam('D5', 1., np.random.default_rng(8), .9), g1-.28, -13, 0, 'salon', -5.); dem(['D3', 'A3', 'D4'], g1-.4, g1+2.2, -18, 'tenor', atak=.5)
    a = z('C04')-.25; b = sz('C04', 'dedi', uc=1)+.75; vin(a, b-a, 180, 2200, -15, pan=.3); [koy(M_, tel_ses(ALT[i], 'altin', .5, i), a+(b-a)*(.30+.055*i), -17, -.5+.1*i, 'salon', -8.) for i in range(9)]
    g = sz('C05', 'bir')-.25; b1 = sz('C05', 'bilmiyorum')
    for i in range(1, 17): k = (i*7 % 17)/17; t = g+k*.95; vin(t, .3, 600, 5200, -20, lambda t: t**.5*(1-t), .7*np.cos(i)); koy(E_, gurl(alc(bendir('tek', .4, np.random.default_rng(i), 190), 1500)), t+.22, -20+6*k, .6*np.cos(i), 'salon', -10.); vin(b1-.05+k*.5, .4, 300, 2600, -23, pan=.6*np.cos(i))
    koy(M_, tel_ses(38, 'bas', .9, 3), g+1.2, -8, 0, 'salon', -8.); vin(g+.2, 1.3, 90, 600, -14, lambda t: t**1.6*(1-t)**.2)
    a = sz('C06', 'Camsab')-.35; b = z('C07')-.35; vin(a, b-a+.1, 110, 1100, -15, lambda t: t**1.7*(1-t)**.25); koy(E_, uclar(gicirti(b-a, r=np.random.default_rng(41)), .8, .4), a, -31); [koy(E_, cam(ALT[i % 12]+12, .4, np.random.default_rng(i), .2), a+(b-a)*(.35+.6*(i/20)**.6), -27, .6*(-1)**i) for i in range(20)]
    q = sz('C07', 'evini')+.25; koy(E_, gicirti(.55, r=np.random.default_rng(43)), q, -23, .3, 'oda'); [koy(M_, tel_ses(m, 'altin', .5, i), q+.25+i*.12, -17, .3, 'salon', -8.) for i, m in enumerate(N('D5 F#5 A5'))]; vin(sz('C07', 'Bir'), 2.2, 500, 2600, -28, pan=.4); vin(z('C08')-.5, .9, 250, 3600, -17)
    vin(z('C08')+.25, 1.3, 300, 2400, -20, pan=.5); a = z('C09')-.35; vin(a-.05, .5, 500, 4600, -17, pan=-.2); [(tok(a+q, -18, .35, .2), koy(E_, gicirti(.28, r=np.random.default_rng(50+i)), a+q-.12, -22, .2)) for i, q in enumerate((.48, .70))]
    a = z('C10')-.4; q = sz('C10', 'Sonra')-.25; vin(a+.8, q-a-.3, 100, 900, -16, lambda t: t**2*(1-t)**.12); vin(q, .8, 400, 5200, -14); a1 = z('C11')+1.55; vin(a1-.75, .95, 500, 7000, -14, lambda t: t**2.4*(1-t)**.3); koy(E_, cam('A5', .9, np.random.default_rng(6), .8), a1-.05, -15, 0, 'salon', -5.)
    q = sz('C11', 'Su')+.07+1.9; koy(M_, tel_ses(38, 'bas', .8, 5), q, -10, 0, 'salon', -8.); koy(E_, cam('D6', .6, np.random.default_rng(9), .7), q+.25, -20, 0, 'salon', -6.)
    # D: evler, hamam, şişeler, gölge, büyük su
    e0 = sz('D01', 'Yerini')-.25; e1 = sz('D01', 'söylemedi', uc=1)-.1; h = sz('D01', 'hamama')-.05; [(koy(E_, gicirti(.42, r=np.random.default_rng(60+i)), e0+i*.05, -23, -.6+.24*i, 'oda'), tok(e0+.42+i*.05, -19, .8+.08*i, -.6+.24*i), tok(e1+.2+i*.04, -17, .6+.08*i, -.6+.24*i)) for i in range(6)]
    for i in range(1, 5):
        t = h+.42*i
        if t < z('D02')-.3: koy(E_, alc(davul(.9, np.random.default_rng(70+i), 47), 700), t, -8, .7-.3*i, 'salon', -12.); tok(t, -15, .35, .7-.3*i); vin(t-.3, .3, 200, 1500, -23, pan=.7-.3*i)
    a0 = z('D02')-.4; e = z('D04')-.35; n = sum(17-r for r in range(6)); OK_ = (z('D02')-.1, z('D02', 1)-.6, z('D03', 1))
    for k in range(n): t = a0+.45+(e-a0-1.1)*((k+.5)/n)**.62; koy(E_, cam(ALT[int(R_.integers(3, 12))]+12, .28, np.random.default_rng(k), .12), t, -21-R_.uniform(0, 5), R_.uniform(-.7, .7), 'oda', -12.); k % 3 == 0 and koy(E_, gurl(alc(tahta(.3, np.random.default_rng(k), .3), 2400)), t, -26, R_.uniform(-.5, .5))
    for i, q in enumerate(OK_): [koy(E_, cam(ALT[int(R_.integers(4, 12))]+12, .3, np.random.default_rng(j), .1), q+.12+R_.uniform(0, .5), -25, R_.uniform(-.7, .7)) for j in range(6+10*i)]
    ko = sz('D04', 'yürekli')+.25; vin(ko-1.1, 1.1, 90, 700, -15, lambda t: t**1.4*(1-t)**.3, .4); koy(E_, fx('tac1', 1.30, 3., .002, .3), ko, -13, .4, 'salon', -8.); koy(M_, tel_ses(26, 'bas', .9, 4), ko, -8, .2, 'salon', -8.); dem(['D2', 'Ab2'], ko-.6, ko+1.4, -18, atak=.5)
    a = z('D06')-.4; e = z('D06', 1)+.35; g = sz('D06', 'bütün')-.15; koy(E_, alc(esinti(1.2, 40, 300, hav, 88), 400), a, -9); [koy(E_, alc(davul(.9, np.random.default_rng(80+i), 38), 300), a+.25+i*.4, -10, 0, 'salon', -11.) for i in range(2)]; koy(E_, uclar(dongu(fx('su1', .8, 3.), int((e-g-.1)*SR)), .15, .6), g+.12, -14, 0, 'salon', -9.); koy(E_, uclar(dongu(fx('su2', .9, 3.4), int((e-g-.1)*SR)), .3, .6), g+.2, -17, .2, 'salon', -9.); vin(g, e-g, 60, 420, -13)
    # F: yükseliş; G: iplik; H: ağaç ve sarık
    r0 = sz('F02', 'kalktı')-.1; r1 = sz('F02', 'Merak')-.35; vin(r0, r1-r0+.4, 45, 380, -11, lambda t: t**.8*(1-t)**.3); koy(E_, uclar(dongu(fx('yil2', 3., 7.), int((r1-r0+.2)*SR)), .6, .7), r0, -25); [vin(r0+.7+i*.55, .7, 250, 2200, -24, pan=.4*(-1)**i) for i in range(6)]; vin(r1-.1, .6, 200, 2400, -18); vin(z('F03')-.3, .9, 90, 1400, -15, lambda t: t**1.4*(1-t)**.4)
    for q in (z('EL4')-.1, z('EL5')-.3): parilti(q, 1.3, 14, -24); [koy(M_, tel_ses(m, 'altin', .45, i), q+.2+i*.1, -20, .3*(-1)**i, 'salon', -8.) for i, m in enumerate(N('D5 Eb5 F#5 A5') if q < z('EL4')+1 else N('D5 F#5 A5 D6 F#6'))]
    q = sz('H01', 'düğün')-.35; [(koy(E_, alc(fx('su1', .5, 1.5, .01, .5), 1200), q+k*.42-.05, -14, (-.5, 0, .5)[k], 'salon', -10.), koy(E_, cam(('D5', 'F#5', 'A5')[k], .6, np.random.default_rng(k), .5), q+k*.42+.2, -21, (-.5, 0, .5)[k], 'salon', -7.)) for k in range(3)]; vin(q+.7, 1.4, 500, 3600, -23)
    i1 = sz('H04', 'içti', uc=1); kf = sz('H04', 'kendine')-.1; b = sz('H04', 'Padişah')-.15; koy(E_, uclar(gicirti(b-i1-.5, r=np.random.default_rng(45)), .4, .5), i1+.55, -23, 0, 'oda'); [vin(i1+.9+i*.21, .3, 1400, 6500, -26, pan=.5*(-1)**i) for i in range(12)]; vin(kf-1., 1., 90, 900, -14, lambda t: t**1.6*(1-t)**.25); koy(E_, alc(davul(1., np.random.default_rng(90), 42), 500), kf, -5, 0, 'salon', -10.); tok(kf, -12, .5); vin(kf-.1, 1.4, 1500, 7500, -19, lambda t: t**.2*(1-t)**1.3)
def inle(sn, r):
    """tülün ardındaki inleme: gırtlak dürtüsü, kapalı ünlü"""
    n = int(sn*SR); t = np.arange(n)/SR; f = np.interp(t, [0, .3*sn, .7*sn, sn], [92, 118, 104, 78])*r.uniform(.94, 1.06)*(1+.02*yavas(r, n, 6, SR)); d, _ = testere(f, SR, r); y = sum(a*bant(d, F-b/2, F+b/2, n=1) for F, b, a in ((330, 80, 1.), (820, 120, .45), (2300, 240, .10))); y = y*np.interp(t, [0, .18*sn, .55*sn, sn], [0, 1, .7, 0])*(1+.25*yavas(r, n, 9, SR)); return gurl(y+.05*np.abs(y).max()*bant(r.standard_normal(n), 500, 3000, n=1)*np.interp(t, [0, .3*sn, sn], [0, 1, 0]))
def minor(L): c = {'F#5': 'F5', 'C#5': 'C5', 'B4': 'Bb4'}; return [(c.get(n, n), d) for n, d in L]
def miks(dm=-6., de=-5., dd=-4., gm=8., ge=7., gd=7.5):
    w = wave.open(VERI+'/vo.wav'); v = np.frombuffer(w.readframes(w.getnframes()), np.int16).astype(float)/32768; ham = np.pad(v, (0, max(0, N_-len(v))))[:N_]; f_ = VERI+'/_vo.wav'; yaz(f_, ham); subprocess.run(['ffmpeg', '-v', 'error', '-y', '-i', f_, '-af', 'highpass=f=75,equalizer=f=230:t=q:w=1.1:g=-1.5,equalizer=f=3400:t=q:w=1.2:g=2,acompressor=threshold=-20dB:ratio=2.4:attack=12:release=160:makeup=1', '-c:a', 'pcm_f32le', f_+'2.wav'], check=True); v = oku(f_+'2.wav')[:N_]; v = np.pad(v, (0, N_-len(v)))
    kv = kagir(v); sesli = np.abs(kv) > .01; v *= db(-15-(-.691+10*np.log10((kv[maximum_filter1d(sesli.astype(np.uint8), 4801) > 0]**2).mean()))); env = np.sqrt(np.convolve(v[::48]**2, np.ones(120)/120, 'same')); so = maximum_filter1d((env > .012).astype(float), 260); k1 = np.exp(-1/(1000*.10)); so = lfilter([1-k1], [1, -k1], so); so = lfilter([1-k1], [1, -k1], so[::-1])[::-1]; so = np.repeat(so, 48)[:N_]; so = np.pad(so, (0, N_-len(so)))
    m = M_*db(gm)*db(dm*so)[:, None]; e = E_*db(ge)*db(de*so)[:, None]; d = yeralti(D_)*db(gd)*db(dd*so)[:, None]; vs = yankila(v, 'oda', -21.)[:N_]; r_ = np.random.default_rng(11); od = np.stack([alc(yuk(r_.standard_normal(N_), 70, n=1), 520, n=1) for _ in (0, 1)], 1); od *= db(-54)/np.sqrt((od**2).mean())
    yk = np.zeros((N_, 2))                                                # yankı: onların üstünde kalan iki söz
    for i, a, b, t in (('C01', 'Siz', 'oradaydınız', DON+.75), ('F02', 'Merak', 'etmeyin', DON+2.15)): x = v[int((sz(i, a)-.04)*SR):int((sz(i, b, uc=1)+.06)*SR)]; x = uclar(alc(x, 2600), .01, .08); y = yankila(np.stack([x, x], 1)*.7, 'salon', 0.)*db(-7); p = int(t*SR); yk[p:p+len(y)] += y[:N_-p]
    o = vs+m+e+d+od+yk; t = np.arange(N_)/SR; kes = 1-np.clip((t-SUS+.02)/.05, 0, 1)*np.clip((AN['uyan']-t)/.02, 0, 1); o *= kes[:, None]          # tam sessizlik
    for ad, x in (('ana', o), ('ana_sozsuz', m+e+d)):
        x = x[:int(D*SR)]; x = np.tanh(x*.9)/.9; yaz(VERI+f'/_{ad}.wav', x); r = subprocess.run(['ffmpeg', '-hide_banner', '-i', VERI+f'/_{ad}.wav', '-af', 'loudnorm=I=-14:TP=-1.5:LRA=14:print_format=json', '-f', 'null', '-'], capture_output=True, text=True).stderr; j = json.loads(r[r.rindex('{'):]); g = -14-float(j['input_i']) if ad == 'ana' else g
        subprocess.run(['ffmpeg', '-v', 'error', '-y', '-i', VERI+f'/_{ad}.wav', '-af', f'volume={g:.2f}dB,alimiter=limit=0.68:level=false:attack=3:release=60:asc=1', '-ar', '48000', '-c:a', 'pcm_s16le', VERI+f'/{ad}.wav'], check=True); print(ad, j['input_i'], j['input_tp'], round(g, 2))
    s = lambda x, m_: round(-.691+10*np.log10((np.stack([kagir(x[:, 0]), kagir(x[:, 1])], 1)[m_]**2).sum(1).mean()+1e-12), 1); q = so > .9; b = so < .1; print('söz', s(vs, q), '| söz altında müzik', s(m, q), 'efekt', s(e, q), 'davul', s(d, q), '| boşlukta müzik', s(m, b), 'efekt', s(e, b), 'davul', s(d, b))
if __name__ == '__main__':
    f = VERI+'/_ME.npy'
    if 'yalniz' in sys.argv: M_[:], E_[:], D_[:] = np.load(f)
    else: beste(); np.save(f, np.stack([M_, E_, D_]).astype(f32))
    miks()
