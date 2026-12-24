"""Thor'un müziği, efektleri ve miksi. Çalgılar truva/ses/calgi.py (sentez), efektler CC0 paket ve kanalın eski kayıtları. python muzik.py -> VERI/filmveri/ana.wav (-14 LUFS), ana_sozsuz.wav
Ezgi özgün: tek bir gelin havası (re, yükseltilmiş dörtlüyle). Şakada zıplar, yolda marş olur, yaşlı kadında kavala kalır, katliamda susar, sonda yarım kalır."""
import sys, os, wave; Y = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, Y+'/../film'); sys.path.insert(0, Y+'/../../truva/ses')
import json, functools, numpy as np
from calgi import *
from scipy.ndimage import maximum_filter1d
_cam = cam; cam = lambda m, *a, **k: _cam(nota(m), *a, **k)
V = '/tmp/claude-0/s/168265060195/scratchpad/thor'; _z = json.load(open(V+'/filmveri/zaman.json')); Z, W, D = _z['Z'], _z['W'], _z['D']; A = lambda i, e=0: Z[i][e]; PAK = '/tmp/claude-0/s/168265060195/scratchpad/truva/ses/dis/oga/tahta_metal/'
_k = lambda q: q.replace('İ', 'i').replace('I', 'ı').lower()
def S(i, k, e=0, n=0): L = [w for w in W[i] if _k(w[0]).strip('.,:?!').startswith(_k(k))]; return L[min(n, len(L)-1)][1+e]
N_ = int((D+3)*SR); M_, E_ = np.zeros((N_, 2)), np.zeros((N_, 2)); rg = np.random.default_rng(42)
def koy(iz, x, t, g=0., pan=0., yer=None, dal=-12.):
    if yer: x = yankila(x if x.ndim == 2 else np.stack([x*np.cos((pan+1)*np.pi/4), x*np.sin((pan+1)*np.pi/4)], 1), yer, dal)
    elif x.ndim == 1: x = np.stack([x*np.cos((pan+1)*np.pi/4), x*np.sin((pan+1)*np.pi/4)], 1)
    i = int(t*SR); 
    if i < 0: x = x[-i:]; i = 0
    n = min(len(x), N_-i); iz[i:i+n] += x[:n]*db(g)
@functools.lru_cache(None)
def pk(ad, hiz=1., us=0.): x = oku(PAK+ad+'.ogg'); x = x[np.argmax(np.abs(x) > .02*np.abs(x).max()):]; x = hizla(x, hiz) if hiz != 1 else x; x = egim(x, us) if us else x; return uclar(x/np.abs(x).max(), 0, .03)*db(REF-gur(x/np.abs(x).max()))
def gurl(x): return x*db(REF-gur(x))
def esinti(sn, a, b, egri, tohum=1): r = np.random.default_rng(tohum); n = int(sn*SR); x = bant(r.standard_normal(n), a, b, n=1); t = np.linspace(0, 1, n); return gurl(x*egri(t))
hav = lambda t: np.sin(np.pi*t)**2
tik_ = lambda i: bant(np.random.default_rng(i).standard_normal(int(.02*SR)), 1100, 6500, n=1)*np.exp(-np.arange(int(.02*SR))/SR/.0035)
def sokul(t0, t1, g=-12., pan=0., d0=.055, d1=.006):
    """sökülme: ilmeklerin peş peşe kopması, giderek sıklaşır"""
    t = t0; i = 0
    while t < t1: u = (t-t0)/(t1-t0); koy(E_, tik_(i % 40)*(.5+.5*rg.random()), t, g-4+6*u, pan+rg.uniform(-.3, .3)); t += (d0*(1-u)**1.4+d1)*rg.uniform(.6, 1.4); i += 1
    koy(E_, esinti(t1-t0, 600, 4200, lambda q: q**1.3*(1-q)**.25, 5), t0, g-9, pan)
# ---------- ezgi ----------
GELIN = [('D5', 1), ('F#5', .5), ('E5', .5), ('D5', 1), ('A4', 1), ('B4', .5), ('C5', .5), ('B4', .5), ('A4', .5), ('G4', 1), ('A4', 1), ('D5', 1), ('F#5', .5), ('G#5', .5), ('A5', 1), ('F#5', 1), ('E5', .5), ('D5', .5), ('C#5', .5), ('B4', .5), ('A4', 2), ('A4', 1), ('B4', .5), ('C#5', .5), ('D5', 1), ('E5', 1), ('F#5', .5), ('E5', .5), ('D5', .5), ('B4', .5), ('C5', 1), ('A4', 1), ('D5', 1), ('E5', .5), ('F#5', .5), ('E5', 1), ('C#5', 1), ('D5', 3), (None, 1)]
OYUN = [('D5', 1), ('F#5', .5), ('E5', .5), ('D5', 1), ('A4', 1), ('B4', .5), ('A4', .5), ('G4', 1), ('A4', 1), ('D5', .5), ('E5', .5), ('F#5', 1), ('G#5', .5), ('A5', .5), ('F#5', 1), ('E5', .5), ('D5', .5), ('E5', 1), ('C#5', 1), ('A4', 1)]
def minor(L): c = {'F#5': 'F5', 'G#5': 'G5', 'C#5': 'C5', 'B4': 'Bb4'}; return [(c.get(n, n), d) for n, d in L]
def cal(L, t0, bpm, tur='lavta', g=-6., ok=0, pan=0., yer=('oda', -14.), son=1e9, v=.6, us=0):
    """çekilen tel"""
    t = t0; b = 60/bpm
    for j, (n, d) in enumerate(L):
        if t >= son: break
        if n is not None: koy(M_, tel_ses(nota(n)+ok, tur, min(.9, v*(1.15 if (t-t0)/b % 1 < .01 else .85)+rg.uniform(-.06, .06)), j), t+rg.normal(0, .006), g+(1. if d >= 1 else -.5)+rg.uniform(-.8, .5), pan, *yer)
        t += d*b
    return t
def yayla(L, t0, bpm, ses='tiz', g=-9., ok=0, pan=0., son=None, dem=None, bag=False, **p):
    """yaylı: Hardanger kemanı gibi; dem: altta sürekli ikinci ses"""
    b = 60/bpm; s_ = []; t = 0.
    for n, d in L:
        q = d*b
        if son and t0+t+q > son: q = son-t0-t
        if q <= .03: break
        s_.append((None if n is None else nota(n)+ok, q, 0., 'b' if bag and rg.random() < .5 else '')); t += q
    koy(M_, yay(s_, ses, np.random.default_rng(len(L)+int(t0*7)), **p), t0, g, pan, 'salon', -9.)
    if dem: [koy(M_, yay([(nota(m), t, -2.)], ses, np.random.default_rng(int(nota(m))), vib=4., parlak=.5), t0, g-6, pan*.5, 'salon', -9.) for m in dem]
def dem(L, t0, t1, g=-14., ses='pes', atak=.6, **p): [koy(M_, yay([(nota(m), t1-t0, 0., '')], ses, np.random.default_rng(int(nota(m)*3)), atak=atak, birak=.8, vib=5., **p), t0, g, (-.3, .3, 0)[i % 3], 'salon', -8.) for i, m in enumerate(L)]
def nefes(L, t0, bpm, g=-8., ok=0, pan=.05):
    b = 60/bpm; koy(M_, kaval([(None if n is None else nota(n)+ok, d*b) for n, d in L], np.random.default_rng(3), soluk=.8), t0, g, pan, 'salon', -6.)
def ritim(t0, t1, bpm, desen='D.t.D.tt', g=-13.):
    b = 60/bpm/2; i = 0; t = t0
    while t < t1-.02: c = desen[i % len(desen)]; c != '.' and koy(M_, bendir('dum' if c == 'D' else 'tek', .7 if c == 'D' else .45, np.random.default_rng(i % 9)), t+rg.normal(0, .004), g+(0 if c == 'D' else -3), -.15, 'oda', -14.); t += b; i += 1
def dav(t, g=-6., v=.8, f0=58): koy(E_, davul(v, np.random.default_rng(int(t*10)), f0), t, g, 0, 'salon', -11.)
def cekic(t, g=-3., buyuk=1.):
    """çekicin sesi: gerçek maden vuruşu yavaşlatılmış, altında davul"""
    koy(E_, pk('metal_slam_01', .52), t, g-2, .05, 'salon', -9.); koy(E_, pk('metal_hit_03', .6), t, g-7, -.1, 'salon', -9.); dav(t, g-1, 1., 44); koy(E_, tahta(1., np.random.default_rng(3), 1.6), t, g-3)
def vus(t, sn=.35, g=-14., pan=0., a=350, b=2600): koy(E_, esinti(sn, a, b, hav, int(t*10)), t, g, pan)
def tok(t, g=-12., boy=.8, pan=0., yer=None): koy(E_, tahta(.7, np.random.default_rng(int(t*100)), boy), t, g, pan, yer)
def beste():
    import film; PL = {p[1].__name__: (p[0], (film.P[i+1][0] if i+1 < len(film.P) else film.SON)) for i, p in enumerate(film.P)}; P0 = lambda n: PL[n][0]; P1 = lambda n: PL[n][1]
    # --- A kanca ---
    a4 = P0('A4')+.12; cal(OYUN*3, .30, 158, 'lavta', -7, son=a4-.05); cal([(n, d) for n, d in [('D3', 1), ('A3', 1), ('A3', 1)]*14], .30, 158, 'bas', -9, son=a4-.05); ritim(.30, a4-.1, 158, 'D.t.t.', -13); yayla(OYUN*2, P0('A2')+.05, 158, 'tiz', -13, son=P0('A3')+.1, dem=['A4']); cal(OYUN*2, P0('A2')+.05, 158, 'lir', -11, 12, .3, son=a4-.05)
    for q in (1.0, 1.75, 2.45, 3.15): tok(q, -9, .55); koy(E_, pk('wood_cracking_02', 1.25), q+.02, -11)
    for q, k in ((3.62, 0), (3.70, 3)): koy(E_, pk('wood_falling_03', 1.3), q, -10, -.3)
    for i in range(8): q = P0('A2')+.25+i*.36; vus(q, .36, -17, -.5 if i % 2 == 0 else .5); soz = q+.34 < A('A02', 1)+.05; koy(E_, tel_ses(62+[0, 2, 4, 7, 9, 12, 14, 16][i], 'lavta', .8, i), q+.34, -16 if soz else -9); tok(q+.36, -21 if soz else -15, .35)          # sayı ve "somon" sözcüğü tellerin altında kalmasın
    vus(S('A03', 'duvağı'), .7, -20, 0, 900, 5000); koy(E_, yay([(38, a4-P0('A3')+.1, 0.)], 'pes', atak=.3), P0('A3')+.9, -30)
    dem(['D2', 'Eb3'], a4+.05, S('A04', 'salonun')-.05, -15, atak=.9); koy(E_, dongu(kayit('ates_yakin' if os.path.exists(EFK+'/ates_yakin.wav') else 'torches'), int(1.6*SR)), a4+.1, -20)
    t0 = S('A04', 'salonun')-.05; vus(t0, 1.15, -8, -.2, 260, 2400); [koy(E_, tel_ses(74-i*2+(i % 2), 'lir', .8, i), t0+.05+i*.075, -9, .4-.09*i) for i in range(14)]; tok(t0+1.15, -3, 1.1, -.5, 'salon'); koy(E_, pk('wood_falling_05', 1.1), t0+1.2, -9, -.5); koy(E_, pk('metal_falling_01', 1.5), t0+1.45, -16, -.5)
    [koy(E_, tik_(i)*3, t0+1.75+i*.052, -8, -.5) for i in range(18)]
    g = S('A05', 'gök'); koy(E_, gurl(kayit('thunder', .4)[:int(5*SR)]), g-.05, -8); dem(['D2', 'A2', 'D3'], P0('A5'), P1('A6')-2.6, -13, atak=.4); yayla([('D4', 2), ('F#4', 1), ('E4', 1), ('D4', 2), ('A3', 2)], P0('A5')+.1, 108, 'tenor', -13, son=P0('A6')-.1); n = S('A06', 'katliamla')+.12; [dav(n-.62*k, -9-1.5*k, .7) for k in range(5, 0, -1)]
    cekic(n, -1); sokul(n+.30, n+2.3, -9, -.2); koy(E_, kapi_gicir(1.6, np.random.default_rng(2)), n+.7, -20, -.4); dav(P1('A6')-.32, -5, 1., 40)
    # --- B ---
    b1 = P0('B1'); koy(E_, dongu(kayit('ruzgar') if os.path.exists(EFK+'/ruzgar.wav') else kayit('wind'), int(9*SR)), b1, -36); cal([('D3', 1), ('A2', 2)], S('B01', 'uyandı'), 90, 'bas', -8); ck = S('B01', 'çekiç'); [koy(E_, gurl(alc(tahta(.5, np.random.default_rng(i), .9), 420)), ck+.2+i*.26, -15, .3) for i in range(5)]; cal([('F3', 1), ('E3', 2)], S('B01', 'yoktu', 1), 90, 'lavta', -8)
    yk = S('B02', 'yoktu'); KOS = [('D4', .5), ('F4', .5), ('A4', .5), ('F4', .5), ('G4', .5), ('Bb4', .5), ('A4', .5), ('F4', .5)]; cal(KOS*6, P0('B2')+.1, 172, 'lavta', -8, son=yk-.1); cal([('D3', 1), ('A2', 1)]*12, P0('B2')+.1, 172, 'bas', -10, son=yk-.1)
    for i in range(9): q = P0('B2')+.5+i*.42; q < yk-.5 and (vus(q, .5, -20, rg.uniform(-.6, .6)), koy(E_, pk(('wood_falling_01', 'wood_hit_05', 'metal_falling_02')[i % 3], 1.1), q+.75, -15, rg.uniform(-.6, .6)))
    cal([('C#3', 1)], yk+.05, 60, 'bas', -6)
    dem(['D3', 'A3'], P0('B3')+.2, P1('B3'), -21); cal([('D4', 1), (None, 1), ('F4', 1), ('E4', 1), (None, 1), ('D4', 1), ('A3', 2)], P0('B3')+.5, 84, 'lavta', -13); cal([('Bb3', 1), ('A3', 2)], S('B03', 'çekicim')+.2, 84, 'lavta', -10)
    k = S('B04', 'devleri'); dem(['D2', 'A2'], P0('B4'), P1('B4')+.3, -15); [dav(k-.3+i*.18+.55*j, -9+i, .8, 46+4*i) for i in range(3) for j in range(2)]; koy(E_, cam('D6', .4), S('B04', 'uzak'), -20); c = S('B04', 'tutuyordu', 1)-.25; koy(E_, esinti(.5, 300, 3000, lambda t: t**3, 7), c-.42, -12); sokul(c, c+.4, -14, -.1); [dav(c+.15+i*.42, -7, .9, 44) for i in range(3)]
    t = P0('B5')+.2; cal([('D4', .5), ('A4', .5), ('D5', .5), ('F#5', .5)]*2+[('G4', .5), ('B4', .5), ('D5', .5), ('G5', .5), ('A4', .5), ('C#5', .5), ('E5', .5), ('A5', .5)], t, 112, 'altin', -11, pan=.2); nefes([('D5', 1.5), ('E5', .5), ('F#5', 2), ('A5', 2)], S('B05', 'altın'), 108, -15); vus(S('B05', 'verirdim'), 1.0, -18, 0, 700, 4200)
    f0 = P0('B6'); f1 = P1('B6'); yayla(GELIN, f0+.05, 168, 'tiz', -9, 12-12, son=f1+.3, dem=['D4', 'A4']); cal([('D3', .5), ('A3', .5), ('D4', .5), ('A3', .5)]*9, f0+.05, 168, 'lavta', -11, son=f1); ritim(f0+.05, f1, 168, 'D.tD.t', -13); koy(E_, uclar(dongu(kayit('wind'), int((f1-f0+.8)*SR)), .3, .8), f0-.1, -21); [vus(f0+.17+i*.698, .42, -15, .1, 200, 1500) for i in range(int((f1-f0)/.698))]
    t = P0('B7')+.3; l = A('B07')-.35; nefes([('A4', 1), ('B4', .5), ('A4', .5), ('F#4', 1), ('D4', 1), ('E4', .5), ('F#4', .5), ('G4', .5), ('E4', .5), ('F#4', 2)], t, 100, -12); cal([('D3', 1), ('A3', 1)]*4, t, 100, 'bas', -13); g = S('B06', 'köpeklerine'); [koy(E_, cam(m, .5, np.random.default_rng(i), .5), g+i*.45, -17, .1) for i, m in enumerate(('A6', 'B6', 'A6', 'D7'))]; vus(l-.2, .7, -13, -.6, 250, 1800); tok(l+.5, -11, .8, -.5); cal([('G3', 1), ('F#3', 2)], S('B07', 'sen'), 100, 'lavta', -11)
    y0 = S('B08', 'yerin'); y1 = S('B08', 'geri')-.12; cal([('A3', .5), ('D4', .5), ('F#4', 1)], P0('B8')+.2, 120, 'lavta', -10); [koy(M_, tel_ses(m, 'bas', .8, i), y0+.02+(y1-.8-y0)*(i/8.)**.9, -5, 0, 'salon', -8.) for i, m in enumerate(N('D4 C4 A3 G3 F3 E3 D3 A2'))]; koy(E_, esinti(y1-y0, 60, 500, lambda t: t*(1-t)**.3, 3), y0, -13); koy(E_, pk('metal_hit_05', .5), y1-.72, -17, 0, 'salon', -5.); cal([('D5', .5), ('F#5', .5), ('E5', .5), ('G5', .5), ('F#5', 2)], S('B08', "freyja'yı"), 116, 'lir', -10)
    # --- C ---
    c1 = P0('C1'); ik = S('C01', 'ikisi')-.05; [tok(ik+i*.3696, -12+(i % 2), .7, -.5+.12*i) for i in range(int((S('C01', 'gitti', 1)-ik)/.3696)+1)]; tok(c1+.12, -14, .7, .4); cal([('D3', 1), ('D3', .5), ('F3', .5), ('G3', 1), ('A3', 1)]*3, c1+.3, 162, 'bas', -8, son=S('C01', 'thor')-.1); cal([('A2', 2)], S('C01', 'etmedi', 1), 80, 'bas', -9)
    vus(P0('C2')+.02, .35, -13, .2, 700, 4500); dem(['D3', 'F3'], P0('C2'), P0('C3'), -21); cal([('Bb2', 1)], S('C02', 'devlerin'), 60, 'bas', -10)
    sokul(S('C03', 'kaptıran')-.1, S('C03', 'kaptıran')+.25, -13, -.2); k = S('C03', 'bedelini'); vus(k, 1., -15, .2, 700, 4200); cal([('D3', 2), (None, .5), ('C#3', 2)], S('C03', 'çekicini'), 80, 'bas', -8)
    s1 = S('C04', 'soludu')-.05; koy(E_, esinti(s1-P0('C4'), 500, 3800, lambda t: t**2, 8), P0('C4'), -13); koy(E_, esinti(2.4, 110, 1900, lambda t: (1-t)**1.2*np.minimum(1, t*30), 9), s1, -5); dav(s1, -4, 1., 50); koy(E_, uclar(pk('wood_squeak_01', .6), .02, .2), s1+.3, -11, .4, 'salon'); koy(E_, pk('wood_cracking_04', .7), S('C04', 'sarsıldı'), -9, -.4, 'salon'); [koy(E_, pk('wood_hit_0%d' % (i % 5+1), 1.2), s1+.4+i*.19, -17, rg.uniform(-.7, .7)) for i in range(8)]
    kp = S('C04', 'koptu')-.05; koy(E_, tik_(3)*6, kp, -3); [koy(E_, cam(m, .7, np.random.default_rng(i), .25), kp+.25+abs(rg.normal(0, .35)), -13+rg.uniform(-5, 0), rg.uniform(-.8, .8)) for i, m in enumerate(N('E7 G7 A7 D7 F7 B6 C7 A6 E7 G7 D7 F7'))]; [koy(E_, cam('G7', .6, np.random.default_rng(i), .2), A('C05', 1)+.35+sum(.30*.72**j for j in range(i)), -15-1.5*i, .3) for i in range(9)]; cal([('A2', 1)], A('C05', 1)+2.0-.2, 60, 'bas', -7); koy(E_, pk('door_open_01', .8), P0('C5')-.05, -13, .5, 'salon')
    # --- D ---
    d1 = P0('D1'); mir = sakla('thor_mirilti', lambda: kalabalik(9., 'soz', 16, 'eeekk', 7, .5, 3, 'salon', -6.)); koy(E_, uclar(dongu(mir, int(5.6*SR)), .5, .8), d1, -23); cal([('D4', .5), ('A4', .5), ('D5', .5), ('E5', .5), ('C4', .5), ('G4', .5), ('C5', .5), ('E5', .5)]*2, d1+.3, 104, 'altin', -11); cal([('D3', 2), ('C3', 2)]*2, d1+.3, 104, 'bas', -11)
    k = S('D02', 'heimdall'); koy(E_, yay([(nota('A3'), .35, 0.), (nota('D4'), .85, 2.)], 'tenor', atak=.05, parlak=1., vib=5., hisir=.12), k-.62, -8, 0, 'salon', -5.); koy(E_, yay([(nota('A2'), .35, 0.), (nota('D3'), .85, 2.)], 'pes', atak=.05, parlak=1., vib=4.), k-.62, -11, 0, 'salon', -5.); th = S('D02', 'thor')-.12; cal([('Bb2', 1)], th+.02, 60, 'bas', -5); tok(th, -12, .8)
    k = P0('D3')+.3; e = S('D03', 'buldu')+.05; yayla(GELIN[:17], k, 60/((e-k)/14.), 'tiz', -11, son=e-.02, dem=['A4'], bag=True); vus(k, e-k, -21, 0, 900, 4800); koy(E_, gurl(alc(tahta(.6, np.random.default_rng(1), .8), 600)), e, -9); cal([('D3', 1)], e+.03, 60, 'bas', -6)
    [vus(P0('D4')+.1+i*.42, .85, -11, (-1)**i*.5, 160, 1300) for i in range(3)]; k = S('D04', 'bundan'); dem(['D3', 'Eb3'], k-.3, P0('D5')+.2, -17, atak=.4); vus(k-.4, .7, -20, .5, 900, 5000)
    k = S('D05', 'erkek'); dem(['D2', 'A2', 'Bb2'], P0('D5')+.2, P1('D5')+.2, -15); [dav(k-.1+i*.55, -10, .7) for i in range(4)]; koy(E_, uclar(dongu(sakla('thor_fis', lambda: kalabalik(6., 'soz', 12, 'kkke', 9, .3, 4, 'salon', -4.)), int(2.6*SR)), .5, .5), k-.1, -20)
    def kalem(t0, t1, g=-24.):
        t = t0
        while t < t1: d = rg.uniform(.07, .2); koy(E_, esinti(d, 2200, 7500, lambda u: hav(u)*(1+.5*np.sin(u*40)), int(t*50)), t, g+rg.uniform(-4, 1), .1); t += d+rg.uniform(.02, .09)
    kalem(P0('D6')+.3, P1('D6')-.5); nefes([('D4', 2), ('F4', 1), ('E4', 1), ('D4', 2), ('C4', 2), ('D4', 3)], P0('D6')+.5, 96, -14, 0)
    d7 = P0('D7'); ritim(d7+.2, P1('D8')-.3, 72, 'D...t...', -9); dem(['D2', 'A2'], d7, P1('D8'), -18); w = S('D07', 'kanun')-.1; koy(E_, pk('metal_hit_04', .7), S('D07', 'söyleyen')+.35, -17, .1, 'salon'); sokul(w, w+1.4, -11, -.5); koy(E_, pk('metal_open_01', 1.), S('D07', 'erkek', 0, 1)-.15, -13, .4); vus(S('D07', 'öldürebilirdi')-.35, .4, -13, .3)
    [tok(S('D08', 'üç')+i*.24, -8, .9, -.3+.3*i, 'oda') for i in range(3)]; koy(E_, uclar(dongu(mir, int(3.*SR)), .4, .6), P0('D8')+.3, -19); [tok(P0('D8')+.55+i*.22, -15, .6, rg.uniform(-.7, .7)) for i in range(6)]
    cal([('D4', 1), ('F4', 1), ('E4', 2)], P0('D9')+.3, 96, 'lavta', -11); dem(['D3'], P0('D9'), P0('D10')+.1, -22); k = S('D10', 'yakında'); [dav(k-.15+i*.27, -6+i*.6, .9, 42+3*i) for i in range(5)]; dem(['D2', 'Eb2'], k-.2, P1('D10')+.1, -12, atak=.5)
    cal([('A3', 1), (None, 1), ('A3', 1), (None, 1), ('A3', 1)], P0('D11')+.5, 74, 'lavta', -11); g = S('D11', 'giydiriyorlar'); n = g+.28; vus(g-.25, .4, -13, 0, 900, 5000); koy(E_, pk('metal_hit_02', .9), n, -5, 0, 'oda'); koy(E_, pk('metal_falling_02', 1.2), n+.05, -13); koy(E_, pk('metal_close_01', 1.), n, -10); cal([('D3', 1)], n+.02, 60, 'bas', -6)
    # --- E: marş kat kat büyür ---
    BP = 126; b = 60/BP; e0 = P0('E1')+.15; e4 = P0('E4'); cal([('D3', 1), ('A3', 1), ('D3', 1), ('A3', 1), ('G3', 1), ('D3', 1), ('A3', 1), ('A2', 1)]*8, e0, BP, 'bas', -9, son=e4); cal(GELIN*2, e0, BP, 'lavta', -8, son=e4); e2 = e0+8*b*np.ceil((P0('E2')-e0)/(8*b)); ritim(e2, e4, BP, 'D.t.D.tt', -14); cal((GELIN*2), e0, BP, 'altin', -13, 12, .3, son=e4)
    [vus(P0('E1')+.3+i*.42, .5, -17, (-1)**i*.5, 800, 4500) for i in range(5)]; k = S('E01', 'kolyesini'); [koy(E_, cam(m, .6, np.random.default_rng(i), .3), k-.05+i*.1, -17, -.4+.1*i) for i, m in enumerate(N('D6 E6 F#6 G6 A6 B6 C#7 D7 E7'))]; [koy(E_, pk('keys_0%d' % (i+1), 1.), P0('E2')+.12+i*.46, -7+(-2*i), .1*i) for i in range(4)]; g = S('E02', 'göğsüne')-.12; [koy(E_, pk('metal_hit_05', 1.3), g+.12+i*.2, -13, (0, -.4, .4)[i]) for i in range(3)]; n = S('E02', 'gelin')+.15; koy(E_, pk('metal_hit_02', .9), n, -6, 0, 'oda'); koy(E_, pk('metal_close_01', 1.), n+.02, -11)
    e5 = P0('E5'); f1_ = P0('F1'); B2 = 168; yayla(GELIN*2, e4+.1, B2, 'tiz', -8, son=e5, dem=['D4', 'A4']); cal(([('D3', .5), ('A3', .5)]*24), e4+.1, B2, 'bas', -8, son=e5); cal(GELIN*2, e4+.1, B2, 'lavta', -10, son=e5); ritim(e4+.1, e5, B2, 'D.tDDt', -10)
    t = e4+.1
    while t < e5: koy(E_, gurl(alc(tahta(.6, np.random.default_rng(int(t*90)), .5), 1500)), t, -15+rg.uniform(-3, 1), .3); t += rg.choice([.125, .125, .16])
    koy(E_, uclar(dongu(kayit('rock_roll', .45, 60.), int((e5-e4)*SR)), .2, .2), e4, -20, -.2); y1 = S('E04', 'yarıldı'); koy(E_, pk('wood_breaking_01', .55), y1-.05, -5, 0, 'salon'); koy(E_, gurl(kayit('rock_crash', .4)), y1, -10); y2 = S('E04', 'alev')-.1; koy(E_, uclar(dongu(gurl(kayit('ates') if os.path.exists(EFK+'/ates.wav') else kayit('torches')), int((f1_-y2+.3)*SR)), .5, .3), y2-.2, -13); koy(E_, esinti(1.1, 120, 1500, lambda t: (1-t)*np.minimum(1, t*8), 12), y2, -9)
    yayla([('D4', 2), ('F#4', 1), ('E4', 1), ('D4', 2), ('A3', 2)], e5+.05, 126, 'tenor', -9, son=f1_-.1, dem=['D3']); dem(['D2', 'A2', 'D3'], e5, f1_, -11, atak=.3); [dav(e5+.05+i*.476, -6, 1., 50) for i in range(int((f1_-e5)/.476))]
    # --- F: düğün ---
    f2 = P0('F2'); cal(KOS*6, P0('F1')+.3, 184, 'lavta', -8, 0, son=f2-.05); cal([('D3', 1), ('A3', 1)]*14, P0('F1')+.3, 184, 'bas', -10, son=f2-.05); i = 0; t = P0('F1')
    while t < f2: tok(t+.29, -14, .55, .5*np.sin((t-P0('F1'))*1.5)); t += .571
    koy(E_, uclar(cirpinti(3.4, np.random.default_rng(3), 26., 2000, 8000, .006), .3, .5)*.5, S('F01', 'kalkın')+.4, -6)
    cal([('G3', 1), ('D4', 1), ('B3', 1), ('D4', 1)], f2+.1, 108, 'lavta', -11); h = S('F02', 'hazinem')-.12; [koy(E_, cam(rg.integers(96, 110), .8, np.random.default_rng(i), .2), h+.1+i*.032, -20+rg.uniform(-4, 3), rg.uniform(-.6, .6)) for i in range(34)]; koy(E_, pk('metal_falling_01', 1.), h+.2, -13); f = S('F02', 'bir')-.12; sokul(f, f+.5, -13, .3); cal([('D4', 1), ('F#4', 1), ('A4', 1)], f+.4, 100, 'lir', -11)
    f3 = P0('F3'); f5 = P0('F5'); cal(OYUN*4, f3+.1, 158, 'lavta', -8, son=f5); cal([('D3', 1), ('A3', 1), ('A3', 1)]*16, f3+.1, 158, 'bas', -10, son=f5); ritim(f3+.1, f5-.05, 158, 'D.t.t.', -13); yayla(OYUN*3, P0('F4')+.05, 158, 'tiz', -13, son=f5, dem=['A4'])
    k = S('F03', 'öküzü')-.1; k2 = S('F03', 'somonları')-.1; koy(E_, pk('wood_falling_03', 1.1), k+.18, -8, -.4); [koy(E_, pk('wood_hit_06', 1.6), k2+.14+i*.05, -14, .2+.06*i) for i in range(8)]
    k = S('F04', 'üstüne')-.15; [(tok(P0('F4')+.35+i*.27+.32, -13, .35), koy(E_, tel_ses(74+[0, 2, 4, 5, 7, 9, 11, 12, 14, 16][i], 'lir', .7, i), P0('F4')+.35+i*.27+.30, -11)) for i in range(10) if P0('F4')+.35+i*.27+.3 < k]
    for q in (S('F04', 'üç')-.1, S('F04', 'fıçı')+.1, S('F04', 'bal')+.15): vus(q, .3, -16); [koy(E_, gurl(alc(tahta(.4, np.random.default_rng(j), .6), 300)), q+.22+j*.11, -12) for j in range(3)]; koy(E_, pk('wood_hit_02', .75), q+.85, -8, .3)
    k = S('F05', 'böyle'); cal([('G3', 1)], P0('F5')+.1, 60, 'bas', -8); cal([('A3', 1), ('Bb3', 1), ('A3', 2)], k, 96, 'lavta', -12); n = S('F06', 'hemen')-.15; vus(n, .3, -12, .2); tok(n+.28, -9, .7, .2); [koy(E_, tel_ses(m, 'lir', .8, i), n+.05+i*.05, -11) for i, m in enumerate(N('D4 F#4 A4 D5 F#5'))]; s8 = S('F06', 'sekiz'); [koy(E_, tel_ses(m, 'altin', .6, i), s8+i*.10, -12, -.5+.1*i) for i, m in enumerate(N('A4 B4 C#5 D5 E5 F#5 G#5 A5'))]; cal([('F#4', 1), ('G4', .5), ('E4', .5), ('D4', 2)], S('F06', 'buraya'), 104, 'lavta', -11)
    a = P0('F7'); g = S('F07', 've')-.12; f = S('F07', 'geri')-.05; dem(['A3', 'E4'], a, g, -21, 'tenor'); nefes([('A4', 1), ('C#5', 1), ('E5', 1), ('F#5', 2)], a+.1, 100, -15); koy(E_, tik_(1)*4, g, -4); dem(['D3', 'Eb3', 'A3'], g, f+.1, -9, 'tenor', atak=.05); vus(f, .9, -7, 0, 260, 2600); [koy(E_, tel_ses(76-i*2+(i % 2), 'lir', .8, i), f+.04+i*.06, -11) for i in range(12)]; koy(E_, pk('wood_falling_05', 1.), f+1.0, -11, -.3, 'salon')
    a = P0('F8'); b_ = P1('F8'); dem(['D2', 'Eb2'], a, b_, -12, atak=1.); koy(E_, uclar(dongu(gurl(kayit('torches')), int((b_-a)*SR)), .6, .2), a, -17); koy(E_, esinti(.9, 200, 2600, lambda t: (1-t)*np.minimum(1, t*6), 15), S('F08', 'ateş')-.2, -13)
    cal([('D4', .5), ('F#4', .5), ('A4', 1), ('G#4', .5), ('A4', 2)], P0('F9')+.1, 120, 'lavta', -10); a = P0('F10')+.3; cal(minor(OYUN), a, 116, 'lavta', -11, son=P1('F10')-.3); cal([('D3', 1), ('A3', 1), ('A3', 1)]*4, a, 116, 'bas', -13, son=P1('F10')-.3)
    # --- G: kaval ---
    a = P0('G1'); koy(E_, kapi_gicir(1.5, np.random.default_rng(6)), a-.2, -15, .4, 'salon'); [tok(a+.9+i*.449, -22, .4, .3-.05*i) for i in range(9)]; nefes([('D5', 2), ('F5', 1), ('E5', 1), ('D5', 2), ('A4', 2), ('Bb4', 1), ('C5', 1), ('Bb4', 1), ('A4', 1), ('G4', 2), ('A4', 4), (None, 1), ('D5', 2), ('E5', 1), ('F5', 1), ('E5', 2), ('C5', 2), ('A4', 5)], a+.8, 118, -9); dem(['D3', 'A3'], a+.6, P1('G3'), -23, 'tenor'); koy(E_, pk('metal_hit_05', 1.8), S('G02', 'kırmızı')+.4, -19)
    # --- H ---
    a = P0('H1'); k = S('H01', 'çekici'); [dav(a+.2+i*.72, -11+.35*i, .7, 54) for i in range(int((P0('H2')-a)/.72))]; dem(['D2', 'A2'], a, P0('H2')+.1, -17); cal([('D3', 1), ('F3', 1), ('G3', 1), ('A3', 1), ('Bb3', 1), ('A3', 1), ('G#3', 1), ('A3', 2)], k, 84, 'bas', -10)
    a = P0('H2'); m = S('H02', 'çekici')+.25; n = S('H02', 'getirtti')+.1; koy(E_, esinti(m-a, 50, 420, lambda t: .3+.7*t, 13), a, -9); koy(E_, uclar(dongu(gurl(kayit('stone_scrape', .3)), int((m-a)*SR)), .3, .1), a, -17); dem(['D2', 'Eb2', 'A2'], a, n, -13, atak=1.5); [dav(m+i*.62, -8+i, .9, 48) for i in range(int((n-m)/.62))]; cekic(n, -4)
    y = S('H03', 'yüreği')-.2; g = S('H03', 'güldü')-.1; [(dav(y+np.pi/2/7.2+i*2*np.pi/7.2-.03, -8+.5*i, .8, 50), dav(y+np.pi/2/7.2+i*2*np.pi/7.2+.17, -14, .5, 46)) for i in range(int((P1('H3')-y)/.873)+1)]; [dav(g+(.5+2*i)*np.pi/17, -11, .5, 66) for i in range(5)]; dem(['D2'], y, P1('H3')+.3, -14, atak=1.2); koy(E_, esinti(1.2, 200, 3200, lambda t: t**3, 17), P1('H3')+.0, -14)
    n = S('H04', "thrym'i")+.12; vus(n-.28, .3, -7, .2, 200, 2600); cekic(n, 0); sokul(n+.12, n+1.5, -8, -.1); koy(E_, pk('metal_falling_01', .9), n+1.0, -11, -.2, 'salon')
    n0 = S('H05', 'bütün')-.1
    for i, x in enumerate((-.6, .8, .3, -.3)): q = n0+i*.50; vus(q-.24, .28, -8, x, 200, 2800); cekic(q, -2+.5*i); sokul(q+.05, q+.9, -11, x)
    a = P0('H6'); n = S('H06', 'kadını', 1)+.55; koy(E_, uclar(dongu(kayit('wind'), int((n-a)*SR)), .5, .03), a, -24); koy(E_, kapi_gicir(1.8, np.random.default_rng(12)), a+.2, -24, .3, 'salon'); dem(['D2', 'Eb2'], S('H06', 'yaşlı')-.1, n, -13, atak=1.2); vus(n-.45, .47, -9, 0, 120, 1700); cekic(n, -1); dav(n, -2, 1., 38)
    a = P0('H7'); koy(E_, cam('A5', .9, np.random.default_rng(1), .5), a+.75, -8); 
    for i in range(16): q = a+.75+sum(.34*.80**j for j in range(i)); koy(E_, cam(nota('A5')+rg.uniform(-.3, .3), .7, np.random.default_rng(i), .18), q, -9-1.1*i, -.1)
    k = S('H07', 'çekiç')-.05; cekic(k, -5)
    # --- I ---
    a = P0('I1'); s_ = S('I01', 'son'); kalem(a+.1, A('I01', 1), -23); nefes([('D4', 3), ('F4', 1), ('E4', 2), ('D4', 2), ('C4', 1), ('D4', 5)], a+.8, 88, -14); sokul(S('I02', 'yok')+.05, S('I02', 'yok')+.9, -17)
    a = P0('I3'); cal(minor(GELIN[:19]), a+.4, 100, 'lavta', -10, son=P1('I3')); cal([('D3', 2), ('A2', 2), ('G2', 2), ('A2', 2), ('D3', 2)], a+.4, 100, 'bas', -13, son=P1('I3')); [tok(a+.5+i*.483, -21, .5, .5-.1*i) for i in range(8)]
    q1 = S('I04', 'çekicini')-.1; cekic(q1+.24, -8); u2 = S('I04', 'thrym')-.0; sokul(u2, u2+.9, -13); dem(['D2', 'A2'], P0('I4'), P1('I5')+.3, -20); u3 = S('I04', 'öldü')-.1; [cal([(m, 1)], q, 60, 'lavta', -11) for m, q in (('D4', S('I04', 'peki')), ('F4', S('I05', 'belki')), ('E4', S('I05', 'belki', 0, 1)), ('Bb3', S('I05', 'gördüğü')))]; sokul(S('I05', 'belki', 0, 1)-.1, S('I05', 'belki', 0, 1)+.6, -20, .4)
    a = P0('I6'); s_, e = A('I06'), A('I06', 1); dem(['D2', 'A2'], a, s_-.18, -19, atak=.3); koy(E_, uclar(dongu(gurl(kayit('torches')), int(2.9*SR)), .7, .6), e+.1, -19); vus(e+.15, 1.2, -20, 0, 900, 4800); cal([('D3', 2)], e+1.45, 60, 'bas', -8); dav(e+2.85, -6, 1., 42)          # son söz çıplak kalır: altında yalnız oda sesi
    a = P0('K1'); end = P1('K1')-.4; cal(GELIN, a+.35, 132, 'lavta', -8, son=end-1.9); cal(GELIN, a+.35, 132, 'altin', -14, 12, .3, son=end-1.9); cal([('D3', 1), ('A3', 1), ('D3', 1), ('A3', 1), ('G3', 1), ('D3', 1), ('A3', 1), ('A2', 1)]*3, a+.35, 132, 'bas', -10, son=end-1.9); [koy(M_, tel_ses(m, 'lavta', .7, i), end-1.75+i*.045, -9, 0, 'oda') for i, m in enumerate(N('D3 A3 D4 F#4 A4 D5'))]
def miks(mg=2.5, eg=1.5, dm=-10., de=-6.):
    # ---------- miks ----------
    w = wave.open(V+'/filmveri/vo.wav'); v = np.frombuffer(w.readframes(w.getnframes()), np.int16).astype(float)/32768; v = np.pad(v, (0, max(0, N_-len(v))))[:N_]; f_ = V+'/filmveri/_vo.wav'; yaz(f_, v); subprocess.run(['ffmpeg', '-v', 'error', '-y', '-i', f_, '-af', 'highpass=f=75,equalizer=f=230:t=q:w=1.1:g=-1.5,equalizer=f=3400:t=q:w=1.2:g=2,acompressor=threshold=-20dB:ratio=2.4:attack=12:release=160:makeup=1', '-c:a', 'pcm_f32le', f_+'2.wav'], check=True); v = oku(f_+'2.wav')[:N_]; v = np.pad(v, (0, N_-len(v)))
    kv = np.stack([kagir(v)]*1, 1)[:, 0]; sesli = np.abs(kv) > .01; v *= db(-15-(-.691+10*np.log10((kagir(v)[maximum_filter1d(sesli.astype(np.uint8), 4801) > 0]**2).mean()))); env = np.sqrt(np.convolve(v[::48]**2, np.ones(120)/120, 'same')); so = maximum_filter1d((env > .012).astype(float), 260); k1 = np.exp(-1/(1000*.10)); so = lfilter([1-k1], [1, -k1], so); so = lfilter([1-k1], [1, -k1], so[::-1])[::-1]; so = np.repeat(so, 48)[:N_]; so = np.pad(so, (0, N_-len(so)))
    m = M_*db(mg)*db(dm*so)[:, None]; e = E_*db(eg)*db(de*so)[:, None]; vs = yankila(v, 'oda', -21.)[:N_] if 'oda' in MEKAN else np.stack([v, v], 1)*.7071; r_ = np.random.default_rng(11); od = np.stack([alc(yuk(r_.standard_normal(N_), 70, n=1), 520, n=1) for _ in (0, 1)], 1); od *= db(-52)/np.sqrt((od**2).mean()); e = e+od; o = vs+m+e          # oda sesi: tam sayısal sessizlik kopukluk gibi duyulmasın
    for ad, x in (('ana', o), ('ana_sozsuz', m+e)):
        x = x[:int(D*SR)]; x = np.tanh(x*.9)/.9; yaz(V+f'/filmveri/_{ad}.wav', x); r = subprocess.run(['ffmpeg', '-hide_banner', '-i', V+f'/filmveri/_{ad}.wav', '-af', 'loudnorm=I=-14:TP=-1.5:LRA=14:print_format=json', '-f', 'null', '-'], capture_output=True, text=True).stderr; j = json.loads(r[r.rindex('{'):]); g = -14-float(j['input_i']) if ad == 'ana' else g
        subprocess.run(['ffmpeg', '-v', 'error', '-y', '-i', V+f'/filmveri/_{ad}.wav', '-af', f'volume={g:.2f}dB,alimiter=limit=0.77:level=false:attack=3:release=60:asc=1', '-ar', '48000', '-c:a', 'pcm_s16le', V+f'/filmveri/{ad}.wav'], check=True); print(ad, j['input_i'], j['input_tp'], round(g, 2))
    s = lambda x, m_: -.691+10*np.log10((np.stack([kagir(x[:, 0]), kagir(x[:, 1])], 1)[m_]**2).sum(1).mean()+1e-12); q = so > .9; print('söz altı müzik+efekt farkı', round(s(vs, q)-s(m+e, q), 1), 'dB; boşlukta', round(s(m+e, so < .1), 1))
if __name__ == '__main__':
    f = V+'/filmveri/_ME.npy'
    if 'yalniz' in sys.argv: M_[:], E_[:] = np.load(f)
    else: beste(); np.save(f, np.stack([M_, E_]).astype(f32))
    miks()
