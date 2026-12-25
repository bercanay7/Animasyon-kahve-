"""Kavalcı'nın müziği, efektleri ve miksi. python muzik.py [yalniz] -> VERI/ana.wav (-14 LUFS)
Kaval hep sağ kulakta, çocuk sesleri solda; her notada bir çocuk sesi eksilir. 'susar' sözünde müzik kesilir, yedi saniye gerçek sessizlik.
Ezgi özgün (beş nota: la do re fa mi). Çalgılar truva/ses/calgi.py (sentez); kavalın tek notası ve beş efekt ElevenLabs ses efekti."""
import sys, os, wave, json, functools, subprocess; Y = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, Y+'/../film'); sys.path.append(Y+'/../../truva/ses')
import numpy as np
import calgi; KL = '/tmp/claude-0/s/168265060195/scratchpad/kaval'; calgi.ONB = KL+'/onbellek'; os.makedirs(calgi.ONB, exist_ok=True)
from calgi import *; from calgi import cam as _cam
from scipy.ndimage import maximum_filter1d
from saat import Z, B, AN, NOTA, SON, sz
cam = lambda m, *a, **k: _cam(nota(m), *a, **k); VERI = KL+'/veri'; SFX = KL+'/sfx'; D = SON; N_ = int((D+4)*SR); M_, E_, K_ = [np.zeros((N_, 2)) for _ in range(3)]; rg = np.random.default_rng(42)
def ikili(x, pan): return x if x.ndim == 2 else np.stack([x*np.cos((pan+1)*np.pi/4), x*np.sin((pan+1)*np.pi/4)], 1)
def koy(iz, x, t, g=0., pan=0., yer=None, dal=-12.):
    x = ikili(x, pan); x = yankila(x, yer, dal) if yer else x; i = int(t*SR)
    if i < 0: x = x[-i:]; i = 0
    n = min(len(x), len(iz)-i); n > 0 and iz[i:i+n].__iadd__(x[:n]*db(g))
gurl = lambda x: x*db(REF-gur(x))
@functools.lru_cache(None)
def ham(ad): return oku(f'{SFX}/{ad}.mp3').astype(float)
def fx(ad, a=0., b=None, gir=.004, cik=.06, hiz_=1.): x = ham(ad)[int(a*SR):int(b*SR) if b else None].copy(); x = hizla(x, hiz_) if hiz_ != 1 else x; return gurl(uclar(x, gir, cik))
def esinti(sn, a, b, egri, tohum=1): r = np.random.default_rng(tohum); n = int(sn*SR); return gurl(bant(r.standard_normal(n), a, b, n=1)*egri(np.linspace(0, 1, n)))
hav = lambda t: np.sin(np.pi*t)**2
def gez(x, p0, p1): p = np.linspace(p0, p1, len(x)); return np.stack([x*np.cos((p+1)*np.pi/4), x*np.sin((p+1)*np.pi/4)], 1)
@functools.lru_cache(None)
def flut(m, sn):
    """kayıttaki tek kaval notası, istenen perdeye; bitişi yumuşak"""
    k = 2**((nota(m)-78.82)/12); x = ham('kaval'); i = int(np.argmax(np.abs(x) > .02)); x = hizla(x[max(0, i-200):int(3.62*SR)], k); n = min(len(x), int(sn*SR)); return gurl(uclar(yuk(x[:n], 300), .012, min(.30, sn*.4)))
EZ = ['A5', 'C6', 'D6', 'F6', 'E6']; UZ = [.46, .46, .56, .60, 1.5]
def ezgi(ad, g=-6., pan=.85, dal=-8.): [koy(K_, flut(m, d+.12), t, g+(1.5 if i == 3 else 0), pan, 'salon', dal) for i, (m, d, t) in enumerate(zip(EZ, UZ, NOTA[ad]))]
def cal(L, t0, bpm, tur='lavta', g=-9., pan=0., yer=('oda', -13.), son=1e9, v=.55, kay=.005, iz=None, ok=0):
    t = t0; b = 60/bpm
    for j, (n, d) in enumerate(L):
        if t >= son: break
        if n is not None: koy(M_ if iz is None else iz, tel_ses(nota(n)+ok, tur, min(.9, v+rg.uniform(-.08, .08)), j), t+rg.normal(0, kay), g+rg.uniform(-1., .6), pan, *yer)
        t += d*b
    return t
def dem(L, t0, t1, g=-20., ses='pes', atak=1.2, birak=1.2, yer='salon', iz=None): [koy(M_ if iz is None else iz, yay([(nota(m), max(.2, t1-t0-birak*.5), 0., '')], ses, np.random.default_rng(int(nota(m)*3)), atak=atak, birak=birak, vib=4.), t0, g, (-.3, .3, 0)[i % 3], yer, -8.) for i, m in enumerate(L)]
def yayla(L, t0, bpm, ses='tenor', g=-13., pan=0., **p): b = 60/bpm; koy(M_, yay([(None if n is None else nota(n), d*b, 0., 'b' if i % 3 else '') for i, (n, d) in enumerate(L)], ses, np.random.default_rng(len(L)), **p), t0, g, pan, 'salon', -7.)
def vur(t, tur='dum', v=.6, g=-14., pan=0., iz=None): koy(M_ if iz is None else iz, bendir(tur, v, np.random.default_rng(int(t*37) % 9)), t, g, pan, 'oda', -13.)
def parilti(t0, sn, n, g=-24., cik=1, pan=.6, iz=None):
    L = N('D5 F5 A5 C6 D6 F6 A6 C7 D7'); [koy(E_ if iz is None else iz, cam(L[int(np.clip((i/n if cik else 1-i/n)*len(L)+rg.integers(-1, 2), 0, len(L)-1))], .5, np.random.default_rng(i), .35), t0+sn*i/n+rg.normal(0, .015), g+rg.uniform(-4, 2), rg.uniform(-pan, pan), 'salon', -9.) for i in range(n)]
DANS = [('D4', 1), ('A4', .5), ('D5', 1), ('C5', .5), ('A4', 1), ('C5', .5), ('D5', 1.5), ('F5', 1), ('E5', .5), ('D5', 1), ('C5', .5), ('A4', 1), ('G4', .5), ('A4', 1.5), ('D4', 1), ('A4', .5), ('D5', 1), ('E5', .5), ('F5', 1), ('G5', .5), ('E5', 1.5), ('D5', .5), ('C5', .5), ('A4', .5), ('G4', .5), ('A4', .5), ('C5', .5), ('D5', 1.5), (None, 1.5)]
BASD = [('D3', 1.5), ('A3', 1.5), ('D3', 1.5), ('A3', 1.5), ('C3', 1.5), ('G3', 1.5), ('D3', 1.5), ('A3', 1.5)]
def dans(t0, t1, bpm=176, g=0., iz=None, kat=4):
    """üç vuruşlu köy dansı; kat: kaç çalgı"""
    t = t0; b = 60/bpm
    while t < t1-.1: 
        if kat > 2: cal(DANS, t, bpm, 'lir', -11+g, .18, son=t1, iz=iz, v=.62)
        cal(BASD*2, t, bpm, 'lavta', -13+g, -.2, son=t1, iz=iz, v=.5)
        if kat > 3: cal([(n, d) for n, d in DANS], t, bpm, 'altin', -19+g, .4, son=t1, iz=iz, v=.4, ok=12)
        t += 24*b
    i = 0
    while kat > 1 and t0+i*b*1.5 < t1-.05: q = t0+i*b*1.5; vur(q, 'dum' if i % 2 == 0 else 'tek', .6, -13+g, -.05, iz); vur(q+b, 'tek', .35, -21+g, .15, iz) if q+b < t1 else None; i += 1
def dur_bant(iz, t, sn=.85):
    """bant yavaşlayıp durur"""
    i, n = int(t*SR), int(sn*SR); u = np.linspace(0, 1, n); s = np.cumsum((1-u)**1.3)/1.; x = iz[i:i+n+10].copy(); y = np.stack([np.interp(s, np.arange(len(x)), x[:, c]) for c in (0, 1)], 1)*(1-u**4)[:, None]; iz[i:] = 0; iz[i:i+n] = y
KIK = [(1.18, 1.62), (1.62, 2.1), (2.95, 3.35)]
def kikir(i, sn=.42):
    """tek çocuk gülüşü: üç kayıttan perdesi değişmiş dokuz çocuk"""
    L = [('kikir', 1.15, 1.75), ('cocuklar', .35, .85), ('kikir', 1.55, 2.05), ('cocuklar', .75, 1.25), ('kikir', 1.75, 2.15), ('cocuklar', 1.35, 1.85), ('kikir', 2.95, 3.35), ('cocuklar', 1.65, 2.15), ('cocuklar', 4.75, 5.3)]; a, p, q = L[i % 9]; return fx(a, p, q, .01, .08, (1., 1.12, .92, 1.05, .88, 1.18, .97, 1.1, .94)[i % 9])
def cocuk_yatak(t0, t1, g, p0=-.75, p1=-.75, n=1.8, tohum=3, iz=None):
    """dağınık oyun sesi: saniyede n gülüş/bağırış"""
    r = np.random.default_rng(tohum); t = t0
    while t < t1: u = (t-t0)/(t1-t0); x = fx('cocuklar', *((.3, 1.2), (1.2, 2.3), (4.7, 5.5), (5.4, 6.4))[r.integers(0, 4)], .02, .15, r.uniform(.9, 1.15)); koy(E_ if iz is None else iz, x, t, (g(u) if callable(g) else g)+r.uniform(-5, 1), kar_(p0, p1, u)+r.uniform(-.2, .2), 'acik', -8.); t += r.exponential(1/n)+.12
kar_ = lambda a, b, u: a+(b-a)*u
def tirnak(t, g, pan=0., tohum=1): r = np.random.default_rng(tohum); n = int(.13*SR); koy(E_, gurl(uclar(bant(r.standard_normal(n), 2400, 6500, n=1)*np.linspace(1, .25, n), .004, .05)), t, g, pan, 'oda', -12.); koy(E_, cam(N('D6 F6 A6 C7')[tohum % 4], .35, r, .12), t+.06, g-3, pan, 'salon', -9.)
def isikses(t0, t1, zarf, g=-19.):
    """boşluktan gelen ışığın sesi: zarfı ışıkla birlikte açılıp kapanan ince akor"""
    for i, m in enumerate(('A4', 'E5', 'A5', 'C6')): x = yay([(nota(m), t1-t0, 0., '')], 'tenor', np.random.default_rng(i), atak=.4, birak=.4, vib=4.); x = ikili(x, (-.2, .2, .3, 0)[i]); koy(M_, x*zarf(np.linspace(0, 1, len(x)))[:, None], t0, g-i*2, 0, 'salon', -7.)
def ayak(t0, t1, hz_, g, pan=0., hz2=None):
    t = t0; i = 0
    while t < t1: u = (t-t0)/(t1-t0); koy(E_, tahta(.3, np.random.default_rng(i % 5), .55), t, g+rg.uniform(-2, 1), pan if not callable(pan) else pan(u), 'acik', -10.); t += 1/kar_(hz_, hz2 or hz_, u); i += 1
def cizik(t0, sn, g=-22.):                                             # tüy kalem
    r = np.random.default_rng(int(t0*10)); n = int(sn*SR); e = np.abs(yavas(r, n//480+2, 9, 100)); e = np.repeat(e, 480)[:n]; koy(E_, gurl(bant(r.standard_normal(n), 2200, 7000)*e), t0, g, .1, 'oda', -14.)
def beste():
    z = lambda i: Z[i][0]
    # A
    ezgi('k1', -3.); dem(['D3', 'A3'], 2.1, 12.6, -22.); a = z('A02')-.3; i = 0; L = N('D4 A4 D5 F5 E5 D5 A4 C5 D5 A5 F5 D5')
    while a+i*.17 < Z['A03'][1]+.2: t = a+i*.17; koy(M_, tel_ses(L[i % 12], 'lavta', .45, i), t, -19+min(6, i*.16), .1*(-1) ** i, 'oda', -13.); i += 1
    [vur(a+k*.51, 'dum' if k % 2 == 0 else 'tek', .5, -20+min(6, k*.6)) for k in range(int((Z['A03'][1]-a)/.51))]
    koy(K_, flut('D6', .8), z('A02')+.6, -13., .8, 'salon', -6.); [koy(K_, flut(m, .5), z('A02')+1.7+j*.52, -14., .8, 'salon', -6.) for j, m in enumerate(EZ+EZ[::-1])]
    [koy(E_, cam(m, .5, np.random.default_rng(j), .5), z('A02')+.05+j*.115*2, -21., .4-.9*(j % 5)/5, 'salon', -9.) for j, m in enumerate((EZ+['A6', 'G6', 'D6'])*3)]
    cocuk_yatak(z('A02')+1.0, Z['A03'][1]+.9, lambda u: -17+5*np.sin(np.pi*min(1, u*.8+.2))-9*max(0, u-.8)*5, -.5, .8, 3.4); parilti(sz('A02', 'gitmiş')+.6, 2.6, 16, -27., 0, .5); ayak(z('A02')+1.2, Z['A03'][1]+1., 11, -24., lambda u: kar_(-.5, .8, u)); koy(E_, esinti(3.2, 200, 1100, hav, 4), Z['A03'][1]-.3, -25., 0, 'acik', -10.)
    # B: dans, sonra bant durur
    from s_zaman import TK, DURB, SF, SP, SI
    G = np.zeros((N_, 2)); dans(B['B']+.15, TK+1.2, iz=G); dur_bant(G, TK); M_.__iadd__(G); ezgi('k2', -7.)
    for d in DURB: koy(E_, esinti(.7, 300, 2400, hav, 7), d-.05, -23., .2, 'salon', -12.); koy(E_, tahta(.5, np.random.default_rng(3), 1.1), d+.52, -20., 0, 'salon', -9.)
    koy(E_, fx('fare', .2, 3.6, .3, .8), z('B01')+1.6, -17., .1, 'oda', -14.); koy(E_, fx('fare', 0, 3.2, .3, .8, 1.1), z('B03')-.1, -19., .1, 'oda', -14.); koy(E_, esinti(2.4, 250, 900, hav, 9), Z['B03'][1]-1.7, -18., 0, 'salon', -10.)
    [koy(E_, cam(m, .7, np.random.default_rng(j), .3), sz('B02', 'para')+j*.09, -17., .3, 'oda', -14.) for j, m in enumerate(['E7', 'G7', 'B7'])]; koy(E_, tokmak(.6, np.random.default_rng(2)), Z['B04'][1]-.35, -15., 0, 'oda', -13.); cocuk_yatak(NOTA['k2'][2], Z['B06'][0], -20., -.4, .3, 2.5)
    koy(E_, tokmak(.8, np.random.default_rng(4)), TK+.02, -13., 0, 'salon', -8.); koy(E_, gicirti(1.6, r=np.random.default_rng(4)), TK+.15, -22., 0, 'salon', -10.); koy(E_, esinti(2.4, 900, 5000, lambda x: x**2, 12), B['C']-2.3, -21., 0, 'salon', -8.)
    # C
    for t, k, g in ((SF, 1., -13.), (SP, 1.35, -15.), (SI, .78, -11.)): koy(E_, fx('cam', 0, 3.6, .002, .8, k), t+.28, g, .1, 'salon', -10.); koy(E_, tahta(.6, np.random.default_rng(int(t)), .5), t, -18., 0, 'salon', -10.)
    dem(['D3', 'F3'], B['C']+.3, z('C02')-.2, -25.); from s_zaman import gecisler; P = gecisler(); koy(E_, esinti(z('C03')-.9-z('C02'), 260, 2600, hav, 14), z('C02')-.2, -17., .1, 'salon', -9.)
    [koy(E_, cam(N('D5 F5 A5 C6')[j % 4]+(12 if j == 27 else 0), .5, np.random.default_rng(j), .16), t, -22.+(6 if j == 27 else 0), .3*np.sin(j), 'salon', -12.) for j, t in enumerate(P)]; koy(E_, fx('fare', 1., 1.7, .02, .2, 1.1), Z['C02'][1]+.0, -17., .2, 'oda', -12.)
    [cizik(z('C03')+q, w) for q, w in ((0., .75), (.85, .7), (1.65, .6), (2.45, .7))]; koy(E_, fx('fare', 0, 3.4, .25, .9), sz('C03', 'fareleriyle')-.5, -16., .4, 'oda', -13.); dem(['A2', 'E3'], z('C03')-.2, Z['C03'][1]+.5, -25.)
    parilti(z('C04')-.4, 2.6, 22, -25.); dem(['D3', 'A3', 'E4'], z('C04')-.2, B['D']+.2, -23.)
    # D: sayfa, üç söz, köprü, kaval
    koy(E_, esinti(sz('D01', 'sayfasına')-B['D']-.1, 700, 5200, lambda x: (1-x)*(.6+.4*np.sin(x*70)**2), 15), B['D']+.15, -19., 0, 'oda', -12.); dem(['D3', 'A3'], sz('D01', 'sayfasına')-.4, z('D02')+.2, -24.); parilti(sz('D01', 'daha')-.2, 1.2, 8, -27.)
    for j, (w, m) in enumerate((('gün', 'D5'), ('kapı', 'F5'), ('sayı', 'A5'))): koy(E_, cam(m, .8, np.random.default_rng(j), 1.6), sz('D02', w)-.1, -12., -.2+.2*j, 'salon', -7.); koy(M_, tel_ses(nota(m)-24, 'bas', .6, 0), sz('D02', w)-.1, -13., 0, 'oda', -12.)
    YUR = [('D4', 1), ('A4', .5), ('F4', .5), ('G4', 1), ('A4', 1), ('C5', 1), ('A4', .5), ('G4', .5), ('F4', 1), ('E4', 1)]; cal(YUR*3, z('D03')-.2, 104, 'lavta', -13., 0, son=z('D04')+2.6); [vur(z('D03')-.2+k*60/104, 'dum' if k % 2 == 0 else 'tek', .45, -19.) for k in range(int((z('D04')+2.4-z('D03'))/(60/104)))]; dem(['D3'], z('D03')-.2, z('D04')+2.4, -25.)
    t = z('D04')-.1; [koy(K_, flut(m, d), t+q, -10., .55+.03*j, 'salon', -6.) for j, (m, q, d) in enumerate((('D6', .3, .5), ('F6', .82, .4), ('E6', 1.3, .7), ('C6', 2.1, .4), ('D6', 2.55, .5), ('A5', 3.1, 1.3)))]
    tm = AN['meydan']; n1, n2 = NOTA['oyun1'], NOTA['oyun2']; cocuk_yatak(tm+.1, n1[0], -10., -.6, -.6, 3.6, 5)
    r = np.random.default_rng(8)                                     # dokuz ses; her notada biri susar
    for i in range(9):
        t = n1[0]-.2+r.uniform(0, .5)
        while t < n1[i]+.5: koy(E_, kikir(i), t, -15.+r.uniform(-3, 1), -.85+.07*i, 'acik', -8.); t += r.uniform(.9, 1.7)
    OY = ['A5', 'C6', 'D6', 'F6', 'E6', 'D6', 'F6', 'G6', 'A6', 'E6']; AK_ = ['D3 A3 F4', 'F3 C4 A4', 'Bb2 F3 D4', 'F3 A3 C4', 'A2 E3 C4', 'D3 A3 F4', 'F3 C4 A4', 'G3 Bb3 D4', 'D3 F3 A4', 'A2 E3 A3']
    for i, (m, t) in enumerate(zip(OY, n1)):
        koy(K_, flut(m, 1.05 if i < 9 else 1.9), t, -4.+(i == 8)*1., .8, 'salon', -8.); C = N(AK_[i]); g = -21+i*.7; [koy(M_, tel_ses(c+12*(j//3), 'altin', .5, j), t+.02+j*.075, g+3-j*.4, .1+.12*j, 'salon', -9.) for j, c in enumerate(C+C)]
        dem(AK_[i].split(), t-.05, t+1.35 if i < 9 else t+2., g-1.5, 'tenor', .25, .5); koy(E_, esinti(.6, 500, 3200, hav, i), t+.05, -25., .6, 'acik', -9.) if i < 9 else None; vur(t, 'dum', .6, -17+i*.4)
    koy(E_, esinti(4.5, 200, 900, hav, 21), n1[9]+1.4, -29., 0, 'acik', -9.); tr = Z['D08'][1]-.15; [koy(E_, cam(N('A6 F6 D6 C6 A5 F5')[j % 6], .4, np.random.default_rng(j), .3)[::-1].copy()[-int(.5*SR):], tr-.2+j*.06, -20., -.5+.1*j, 'salon', -9.) for j in range(9)]
    for i, (m, t) in enumerate(zip(OY, n2)):
        koy(K_, flut(m, .9 if i < 9 else 2.0), t, -6., .8, 'salon', -7.)
        if i < 9: koy(E_, kikir(i), t-.42, -8., -.8+.07*i, 'acik', -9.); x = np.concatenate([cam(q, .4, np.random.default_rng(j), .2)[:int(.05*SR)]*.8 for j, q in enumerate(N('D6 F6 A6 C7 D7 F7 A7'))]); koy(E_, gez(uclar(x, .01, .05), -.6, .7), t+.28, -22., yer='salon', dal=-8.)
    dem(['D3', 'A3', 'F4'], z('D09')-.6, B['E']+.6, -18., 'tenor', 1.0, 1.4); yayla([('A4', 2), ('C5', 1), ('D5', 3)], z('D09')+.4, 80, 'tenor', -17.)
    # E
    yayla([('D4', 3), ('F4', 1), ('E4', 3), ('C4', 1), ('D4', 4), ('A3', 3), ('Bb3', 1), ('A3', 4)], B['E']+.6, 76, 'tenor', -16., -.1); dem(['D3', 'A2'], B['E']+.4, z('E02')-.2, -23.); ayak(B['E']+.3, Z['E01'][1], 6.5, -26., lambda u: kar_(-.5, .6, u), 5); cocuk_yatak(B['E']+.2, Z['E01'][1]-.6, lambda u: -22-16*u, -.3, .7, 1.6)
    q = z('E02')-.45; e = Z['E02'][1]+.4; x = dongu(ham('kosu')[int(.15*SR):int(3.7*SR)], int((e-q)*SR)); u = np.linspace(0, 1, len(x)); x = gurl(uclar(x, .1, .3))*(1-.75*u**2); koy(E_, gez(x, -.4, .1), q, -13., yer='acik', dal=-8.); [vur(q+.1+k*.5+.012*k*k, 'dum', .5, -17-k*.6) for k in range(9)]; dem(['D3', 'Eb4'], q, e+.5, -23., 'tenor')
    koy(E_, esinti(5., 180, 800, hav, 22), z('E03')-1., -27., 0, 'acik', -9.); koy(M_, tel_ses(nota('A3'), 'lir', .4, 0), Z['E03'][1]+.4, -15., 0, 'salon', -6.)
    # F
    MER = [('D4', .5), (None, .5), ('F4', .5), ('A4', .5), (None, .5), ('G4', .5), ('F4', .5), ('E4', .5), ('D4', .5), (None, .5), ('C4', .5), ('E4', .5), (None, 1), ('A3', 1)]; cal(MER*3, B['F']+.2, 92, 'lir', -15., -.1, son=z('F03')-.4); dem(['D3'], B['F']+.2, z('F03')-.3, -26.)
    for q in (.98, 1.66, 2.34, 3.0): koy(E_, tahta(.35, np.random.default_rng(int(q*9)), .4), B['F']+q, -23., .15, 'oda', -13.); koy(E_, cam('F6', .3, np.random.default_rng(3), .1), B['F']+q, -27., .15, 'oda', -13.)
    for q in (.62, 1.32, 2.02, 2.67): koy(E_, tahta(.6, np.random.default_rng(int(q*9)), .6), B['F']+q+.2, -17., .1, 'oda', -13.)
    for t, m in ((sz('F02', 'Vebadan')+.75, 'D2'), (sz('F02', 'Haçlı')+.75, 'F2')): koy(E_, davul(.5, np.random.default_rng(3)), t, -15., .3 if m == 'D2' else -.3, 'salon', -9.); koy(M_, tel_ses(nota(m)+12, 'bas', .6, 0), t, -13., 0, 'oda', -12.)
    cal([('F4', 1), ('A4', .5), ('C5', .5), ('D5', 1), ('C5', .5), ('A4', .5), ('G4', 1), ('A4', 1), ('F4', 1), ('C4', 1)]*3, z('F03')-.1, 100, 'altin', -16., .15, son=Z['F03'][1]+.6); dem(['F3', 'C4'], z('F03')-.3, Z['F03'][1]+.8, -22., 'tenor'); koy(E_, esinti(1.6, 250, 1500, hav, 31), sz('F03', 'doğuda')-.9, -20., 0, 'oda', -12.)
    [koy(E_, tahta(.4, np.random.default_rng(j), .8), sz('F03', 'köylere')-.35+j*.13, -20., -.3+.1*j, 'oda', -13.) for j in range(7)]; ayak(sz('F03', 'doğuda')+.4, Z['F03'][1]+.3, 5, -26.)
    dem(['A2', 'E3'], z('F04')-.2, B['G']-.4, -22., birak=2.); koy(E_, esinti(5.5, 180, 800, lambda x: x**.6*(1-x)**.3, 23), z('F04')+.6, -24., .3, 'acik', -9.); koy(E_, cam('E6', .4, None, 2.), Z['F04'][1]+.5, -20., .5, 'salon', -5.)
    # G
    x = ham('cam')[:int(3.*SR)][::-1].copy(); koy(E_, gurl(uclar(x, .3, .02)), z('G01')-.6, -17., 0, 'salon', -9.); koy(E_, fx('fare', 0, 3., .4, .8), z('G01')+.8, -19., .1, 'oda', -13.); cal(MER*2, z('G02')-.2, 100, 'lavta', -15., 0, son=Z['G02'][1]+.2)
    for i, t in enumerate((sz('G02', 'kendilerinde')+.1, sz('G02', 'cimrilik')-.1, sz('G02', 'cimrilik')+.5, sz('G02', 'akılsızlık')-.1, sz('G02', 'akılsızlık')+.45)): koy(E_, tokmak(.5, np.random.default_rng(i)), t-.05, -20., -.6+.3*i, 'oda', -12.); [koy(E_, cam(m, .6, np.random.default_rng(q), .22), t+.02+q*.055, -20.-q, -.6+.3*i, 'oda', -13.) for q, m in enumerate(('E7', 'B7', 'G7'))]; koy(E_, fx('fare', .3+.5*i, .8+.5*i, .01, .1, 1.15), t+.1, -18., -.5+.3*i, 'oda', -12.)
    t0, t1 = z('G03')+1.5, sz('G03', 'neden', 1)+.3; k5 = NOTA['k5']; isikses(z('G03')-.4, t1+.5, lambda u: np.clip(1.05-u*1.1, 0, 1)**1.1); isikses(k5[0]-.1, B['H']+.3, lambda u: np.clip(u*1.6, 0, 1), -17.)
    [koy(E_, tokmak(.35+.2*(i/30), np.random.default_rng(i)), t0+(t1-t0)*(i/30)**.85+.02, -22.+i*.16, .15+.25*np.sin(i*1.9), 'oda', -13.) for i in range(30)]; n_ = int((t1-t0+1.)*SR); koy(E_, dongu(fx('fare', .2, 3.4, .1, .1), n_)*uclar(np.ones(n_), .8, .8), t0-.7, -22., .1, 'oda', -13.); [koy(M_, tel_ses(N('D3 D3 F3 E3')[i % 4], 'bas', .5, i), t0+i*.42, -17.+i*.1, 0, 'oda', -12.) for i in range(int((t1-t0)/.42))]; koy(E_, tokmak(.8, np.random.default_rng(3)), t1+.05, -14., .1, 'salon', -9.); dem(['D3', 'F3'], t1, k5[0]+.2, -24.)
    ezgi('k5', -4.); koy(E_, fx('fare', 0, 3.6, .1, 1.), NOTA['k5'][1], -14., .5, 'oda', -13.)
    # H: dans renk kaybettikçe çalgı kaybeder; "susar" sözünde kesilir
    sus = sz('H02', 'susar', uc=1)-.05; dans(NOTA['k5'][3]+.2, B['H']+2.2, 168, 0.); G = np.zeros((N_, 2)); dans(B['H']+2.2, B['H']+4.0, 160, -1., G, 3); dans(B['H']+4.0, Z['H01'][1]+.6, 150, -2., G, 2); dans(Z['H01'][1]+.6, sus+.4, 138, -3., G, 2); i0, i1 = int((B['H']+2.)*SR), int((sus+.4)*SR); x = G[i0:i1]; k = np.linspace(0, 1, len(x))[:, None]; G[i0:i1] = x*(1-k)+alc(x, 700, n=1)*k*1.3; M_.__iadd__(G); dem(['D3', 'A3'], B['H'], sus, -24.)
    h = Z['H03'][0]; o, y_ = sz('H03', 'on')-.9, sz('H03', 'yüz')-.9; T = [o-1.2]+list(np.linspace(o-.9, o+.7, 9))+list(y_-.55+1.75*np.linspace(0, 1, 31)[1:]**.85); [tirnak(t, -18.+(j > 9)*2-(j > 9)*(j % 3), -.6+.03*j, j) for j, t in enumerate(T)]; koy(M_, tel_ses(nota('D3'), 'bas', .6, 1), o+.85, -13., 0, 'oda', -11.); koy(M_, tel_ses(nota('D3')-5, 'bas', .7, 1), y_+1.3, -11., 0, 'salon', -9.); dem(['D2', 'A2', 'D3'], o-.6, B['I']-.2, -19., birak=1.4)
    # I
    dem(['A2', 'E3'], B['I']+.4, z('I02')+.4, -25.); koy(E_, cam('D5', .6, None, 1.6), sz('I02', 'Johann')-.05, -17., .2, 'salon', -7.); g = sz('I02', 'Onun')-.35; dem(['D3', 'A3', 'F4', 'C5'], g-.3, Z['I03'][0]-.1, -21., 'tenor', 1.2, 1.2); koy(E_, cam('A5', .7, None, 2.), g+.1, -15., -.2, 'salon', -6.); cocuk_yatak(g+.7, Z['I02'][1]+.8, -27., -.3, .4, 2.2)
    koy(E_, esinti(4., 180, 800, hav, 24), Z['I03'][0]-.4, -27., 0, 'acik', -9.); [koy(M_, cam(nota(m)-12, .6, np.random.default_rng(j), 1.8), z('I04')-.3+j*.62, -14., -.1+.05*j, 'salon', -6.) for j, m in enumerate(EZ)]; dem(['D3', 'A3'], z('I04')-.4, z('I05')-.2, -23., 'tenor')
    G = np.zeros((N_, 2)); K2 = np.zeros((N_, 2)); dans(z('I05')-.2, AN['dur']+5.6, 150, -5., G, 3); t = z('I05')
    while t < AN['dur']+4.6: [koy(K2, flut(m, d+.1), t+e, -9., .8, 'salon', -7.) for m, d, e in zip(EZ, UZ, (0, .46, .92, 1.5, 2.1))]; t += 4.3
    G2 = np.zeros((N_, 2)); cocuk_yatak(z('I05'), AN['dur']+4.2, -17., -.1, .6, 3., iz=G2)
    T_ = np.arange(N_)/SR; u = np.clip((T_-AN['dur'])/5.2, 0, 1); s = (1-u)**1.8
    for Q, hedef in ((G, M_), (K2, K_), (G2, E_)): m = Q.mean(1); L_ = Q[:, 0]*(1-u*.98); Rr = Q[:, 1]*(1-u*.2)+m*u*.5; X = np.stack([L_, Rr], 1); i0 = int(AN['dur']*SR); X[i0:] = X[i0:]*(1-u[i0:, None])+alc(X[i0:], 900, n=1)*u[i0:, None]; hedef.__iadd__(X*s[:, None])
    koy(E_, esinti(5.2, 200, 1400, hav, 25), AN['dur']-.2, -19., .5, 'acik', -9.); koy(M_, cam('D5', .5, None, 2.4), Z['I07'][0]-.4, -18., -.6, 'salon', -5.)
    [koy(E_, fx('cam', .02, 1.6, .002, .5, k), sz('I03', 'adını')+q, g, .1, 'salon', -9.) for q, k, g in ((.45, 1.45, -22.), (.85, 1.7, -25.))]; parilti(sz('I04', 'gün')-.1, 1.5, 12, -26., 1, .3); dk = sz('I05', 'durdurdu')-.5; parilti(dk, .7, 7, -25., 1, .1); parilti(dk+.95, .8, 7, -28., 0, .1)
    koy(M_, cam('A4', .6, None, 1.6), sz('I05', 'Büyümüş')+.1, -17., -.5, 'salon', -6.); koy(M_, cam('D5', .6, None, 1.4), sz('I05', 'oğlu')-.1, -17., -.4, 'salon', -6.); koy(E_, fx('cocuklar', .35, .85, .01, .1, 1.05), sz('I05', 'olmuş')+.35, -20., -.45, 'acik', -9.)
    gg, ge = AN['geri'], AN['gerison']; from s_zaman import CAMT                # on cam sağdan kayıp üst üste biner: her biri bir nota, bir taş vuruşu, biraz daha karanlık
    for j, (m, a) in enumerate(zip(N('A5 C6 D6 F6 E6 D6 C6 A5 E5 D5'), CAMT)): koy(E_, gez(esinti(.36, 260, 1500, lambda u: u**.7*(1-u)**.3, 40+j), .9, -.2), a-.01, -17., yer='oda', dal=-12.); koy(E_, tokmak(.6, np.random.default_rng(j)), a+.29, -15., -.5, 'salon', -10.); koy(E_, cam(m, .7, np.random.default_rng(j), .9), a+.30, -13., -.6, 'salon', -7.); koy(M_, tel_ses(nota(('D3', 'A2', 'D3', 'F2', 'A2', 'D3', 'C3', 'A2', 'A2', 'D2')[j]), 'bas', .55+.03*j, j), a+.30, -16.+j*.4, -.2, 'oda', -12.)
    dem(['D3', 'A3'], gg-.2, ge+.2, -25., 'tenor')
    ezgi('k6', -5., .9, -6.)
def miks(dm=-6., de=-5., dk=-3.5, gm=7., ge=6., gk=5.):
    w = wave.open(VERI+'/vo.wav'); v = np.frombuffer(w.readframes(w.getnframes()), np.int16).astype(float)/32768; ham_ = np.pad(v, (0, max(0, N_-len(v))))[:N_]; f_ = VERI+'/_vo.wav'; yaz(f_, ham_); subprocess.run(['ffmpeg', '-v', 'error', '-y', '-i', f_, '-af', 'highpass=f=75,equalizer=f=230:t=q:w=1.1:g=-1.5,equalizer=f=3400:t=q:w=1.2:g=2,acompressor=threshold=-20dB:ratio=2.4:attack=12:release=160:makeup=1', '-c:a', 'pcm_f32le', f_+'2.wav'], check=True); v = oku(f_+'2.wav')[:N_]; v = np.pad(v, (0, N_-len(v))).astype(float)
    for i in range(0, 1): pass
    b = sorted(B.values())+[D]                                       # bölümler arası söz seviyesi eşitlenir
    for a, c in zip(b, b[1:]): q = slice(int(a*SR), int(c*SR)); k = kagir(v[q]); m = maximum_filter1d((np.abs(k) > .01).astype(np.uint8), 4801) > 0; v[q] *= db(-15-(-.691+10*np.log10((k[m]**2).mean()+1e-12))) if m.any() else 1.
    env = np.sqrt(np.convolve(v[::48]**2, np.ones(120)/120, 'same')); so = maximum_filter1d((env > .012).astype(float), 260); k1 = np.exp(-1/(1000*.10)); so = lfilter([1-k1], [1, -k1], so); so = lfilter([1-k1], [1, -k1], so[::-1])[::-1]; so = np.repeat(so, 48)[:N_]; so = np.pad(so, (0, N_-len(so)))
    m = M_*db(gm)*db(dm*so)[:, None]; e = E_*db(ge)*db(de*so)[:, None]; k = K_*db(gk)*db(dk*so)[:, None]; vs = yankila(v, 'oda', -21.)[:N_]; r_ = np.random.default_rng(11); od = np.stack([alc(yuk(r_.standard_normal(N_), 70, n=1), 520, n=1) for _ in (0, 1)], 1); od *= db(-56)/np.sqrt((od**2).mean())
    t = np.arange(N_)/SR; ses0 = sz('H02', 'susar', uc=1); kes = 1-np.clip((t-ses0)/.25, 0, 1)*np.clip((AN['susson']-t)/.05, 0, 1); alt = (m+e+k+od)*kes[:, None]; o = vs*(1-np.clip((t-AN['sus']-.05)/.25, 0, 1)*np.clip((AN['susson']-t)/.05, 0, 1))[:, None]+alt
    for ad, x in (('ana', o), ('ana_sozsuz', alt)):
        x = x[:int(D*SR)]; x = np.tanh(x*.9)/.9; yaz(VERI+f'/_{ad}.wav', x); r = subprocess.run(['ffmpeg', '-hide_banner', '-i', VERI+f'/_{ad}.wav', '-af', 'loudnorm=I=-14:TP=-1.5:LRA=14:print_format=json', '-f', 'null', '-'], capture_output=True, text=True).stderr; j = json.loads(r[r.rindex('{'):]); g = -14-float(j['input_i']) if ad == 'ana' else g
        subprocess.run(['ffmpeg', '-v', 'error', '-y', '-i', VERI+f'/_{ad}.wav', '-af', f'volume={g:.2f}dB,alimiter=limit=0.68:level=false:attack=3:release=60:asc=1', '-ar', '48000', '-c:a', 'pcm_s16le', VERI+f'/{ad}.wav'], check=True); print(ad, j['input_i'], j['input_tp'], round(g, 2))
    s = lambda x, m_: round(-.691+10*np.log10((np.stack([kagir(x[:, 0]), kagir(x[:, 1])], 1)[m_]**2).sum(1).mean()+1e-12), 1)
    for ad, a in list(B.items()): c = min([q for q in B.values() if q > a]+[D]); p = (t >= a) & (t < c); print(ad, 'söz', s(vs, p & (so > .9)), 'altında müzik/efekt/kaval', s(m, p & (so > .9)), s(e, p & (so > .9)), s(k, p & (so > .9)), '| boşlukta', s(m, p & (so < .1)), s(e, p & (so < .1)), s(k, p & (so < .1)))
if __name__ == '__main__':
    f = VERI+'/_ME.npy'
    if 'yalniz' in sys.argv: M_[:], E_[:], K_[:] = np.load(f)
    else: beste(); np.save(f, np.stack([M_, E_, K_]).astype(f32))
    miks()
