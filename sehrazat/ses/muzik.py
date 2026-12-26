"""Şehrazat'ın müziği, efektleri ve miksi. python muzik.py [yalniz] -> VERI/ana.wav (-14 LUFS)
Oyun: Şehrazat'ın ezgisi (Uşşak) hep son sesinden bir önce kesilir; karar sesi (re) bütün filmde bir kez duyulur: fenerin son deliği açılırken.
Sönen her pencere bir çınlamadır; masalları çizen beneklerin sesi de o çınlamalardır. Gece cırcır böceği, sabah kuş: ses kapanınca sabahın geldiği anlaşılır.
Çalgılar truva/ses/calgi.py (sentez, telifsiz); ezgiler özgün."""
import sys, os, math, wave, json, functools, subprocess; Y = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, Y+'/../film'); sys.path.append(Y+'/../../truva/ses')
import numpy as np
import calgi; KL = os.environ.get('SEH', '/tmp/claude-0/s/591165240433/scratchpad/seh'); calgi.ONB = KL+'/onbellek'; os.makedirs(calgi.ONB, exist_ok=True)
from calgi import *; from calgi import cam as _cam
from scipy.ndimage import maximum_filter1d
from saat import Z, B, AN, SON, sz
VERI = KL+'/veri'; D = SON; N_ = int((D+4)*SR); M_, S_, E_ = [np.zeros((N_, 2)) for _ in range(3)]; rg = np.random.default_rng(42)   # M saray, S masal (sabah olunca kesilir), E efekt
def n(s): return None if s is None else s if not isinstance(s, str) else nota(s[:-1])-.5 if s[-1] == '-' else nota(s)          # 'E4-': yarım bemolden biraz pes (Uşşak ikincisi)
R_ = lambda k: np.random.default_rng(k); cam = lambda m, *a, **k: _cam(n(m), *a, **k); gurl = lambda x: x*db(REF-gur(x)); hav = lambda t: np.sin(np.pi*t)**2; kar_ = lambda a, b, u: a+(b-a)*u
def ikili(x, pan): return x if x.ndim == 2 else np.stack([x*np.cos((pan+1)*np.pi/4), x*np.sin((pan+1)*np.pi/4)], 1)
def koy(iz, x, t, g=0., pan=0., yer=None, dal=-12.):
    x = ikili(x, pan); x = yankila(x, yer, dal) if yer else x; i = int(t*SR)
    if i < 0: x = x[-i:]; i = 0
    m = min(len(x), len(iz)-i); m > 0 and iz[i:i+m].__iadd__(x[:m]*db(g))
def esinti(sn, a, b, egri, tohum=1): m = int(sn*SR); return gurl(bant(R_(tohum).standard_normal(m), a, b, n=1)*egri(np.linspace(0, 1, m)))
def cal(L, t0, bpm, tur='lavta', g=-11., pan=0., yer=('oda', -13.), son=1e9, v=.5, iz=None, ok=0):
    t, b = t0, 60/bpm
    for j, (m, d) in enumerate(L):
        if t >= son: break
        if m is not None: koy(M_ if iz is None else iz, tel_ses(n(m)+ok, tur, min(.9, v+rg.uniform(-.08, .08)), j), t+rg.normal(0, .005), g+rg.uniform(-1., .6), pan, *yer)
        t += d*b
    return t
def dem(L, t0, t1, g=-22., ses='pes', atak=1.2, birak=1.2, yer='salon', iz=None): [koy(M_ if iz is None else iz, yay([(n(m), max(.2, t1-t0-birak*.5), 0., '')], ses, R_(int(n(m)*3)), atak=atak, birak=birak, vib=4.), t0, g, (-.3, .3, 0)[i % 3], yer, -8.) for i, m in enumerate(L)]
def yayla(L, t0, bpm, ses='tenor', g=-14., pan=0., iz=None, **p): koy(M_ if iz is None else iz, yay([(n(m), d*60/bpm, 0., 'b' if i % 3 else '') for i, (m, d) in enumerate(L)], ses, R_(len(L)), **p), t0, g, pan, 'salon', -7.)
def vur(t, tur='dum', v=.6, g=-15., pan=0., iz=None): koy(M_ if iz is None else iz, bendir(tur, v, R_(int(t*37) % 9)), t, g, pan, 'oda', -13.)
PEN = 'D5 F5 G5 A5 C6 D6 F6 G6 A6 C7 D7'.split()                          # pencerelerin sesleri
def cin_(t, k, g=-24., pan=None, son=.5, iz=None, v=.35): koy(E_ if iz is None else iz, cam(PEN[k % len(PEN)], v, R_(k), son), t, g, rg.uniform(-.6, .6) if pan is None else pan, 'salon', -9.)
def parilti(t0, sn, m, g=-25., cik=1, pan=.6, iz=None): [cin_(t0+sn*i/m+rg.normal(0, .015), int(np.clip((i/m if cik else 1-i/m)*11+rg.integers(-1, 2), 0, 10)), g+rg.uniform(-4, 2), rg.uniform(-pan, pan), iz=iz) for i in range(m)]
def kus(k, sn=.5):
    """sabah kuşu: hızlı perde kaymalarıyla iki üç cıvıltı"""
    r = R_(k); m = int(sn*SR); y = np.zeros(m); t = r.uniform(0, .06)
    while t < sn-.1:
        w = int(r.uniform(.045, .10)*SR); u = np.linspace(0, 1, w); f0 = r.uniform(2700, 4300); f = f0*(1+r.uniform(-.22, .28)*u+.05*np.sin(2*np.pi*r.uniform(1, 3)*u)); i = int(t*SR); q = (np.sin(2*np.pi*np.cumsum(f)/SR)+.18*np.sin(4*np.pi*np.cumsum(f)/SR))*np.sin(np.pi*u)**.7*r.uniform(.5, 1); y[i:i+w] += q[:max(0, m-i)]; t += w/SR+r.uniform(.02, .07)
    return gurl(uclar(y, .003, .02))
def kuslar(t0, t1, g=-26., siklik=1.5, tohum=1):
    r = R_(tohum); t = t0
    while t < t1: koy(E_, kus(int(r.integers(1, 40)), r.uniform(.25, .7)), t, g+r.uniform(-7, 0), r.uniform(-.9, .9), 'acik', -7.); t += r.exponential(1/siklik)+.15
def gece(t0, t1, g=-37., tohum=1): x = cirpir(t1-t0, R_(tohum), 4); m = len(x); koy(E_, x*np.minimum(1, np.minimum(np.linspace(0, m/SR/1.2, m), np.linspace(m/SR/.25, 0, m)))[:, None], t0, g, 0, 'acik', -12.)
def celik(sn=1.6, r=None, cek=.35, parlak=1.):
    """kılıç: kından kayma hışırtısı + uyumsuz çelik kipleri"""
    r = r or R_(2); m = int(sn*SR); t = np.arange(m)/SR; w = int(cek*SR); h = np.zeros(m); h[:w] = (bant(r.standard_normal(w), 2300, 8500, n=1)*np.linspace(.25, 1, w)**1.6); y = sum(a*np.sin(2*np.pi*f*t+r.uniform(0, 6))*np.exp(-t/u)*np.clip((t-cek*.5)/.05, 0, 1) for f, u, a in ((1180, .9, .5), (1893, .75, .8), (2710, .6, 1.), (3630, .45, .8*parlak), (4870, .3, .6*parlak), (6400, .2, .4*parlak))); return gurl(uclar(h/h.std()*.6+y, .004, .2))
def su(sn, tohum=1, a=260, b=1700): r = R_(tohum); m = int(sn*SR); e = np.repeat(np.abs(yavas(r, m//480+2, 1.1, 100))+.35, 480)[:m]; return gurl(uclar(bant(r.standard_normal(m), a, b, n=1)*e, .5, .8))
def damla(m='A5', r=None): r = r or R_(1); k = int(.5*SR); t = np.arange(k)/SR; f = float(hz(n(m)))*(1+.55*np.clip(t/.05, 0, 1)); return gurl(uclar(np.sin(2*np.pi*np.cumsum(f)/SR)*np.exp(-t/.07), .002, .1))
def kalp(t, g=-15.): vur(t, 'dum', .5, g); vur(t+.24, 'dum', .3, g-5)
def bez(t, sn=.5, g=-24., pan=0.): koy(E_, esinti(sn, 500, 3400, hav, int(t*7) % 50), t, g, pan, 'oda', -13.)
def goz_k(t, g=-27.): koy(E_, esinti(.34, 90, 420, hav, int(t*11) % 60), t-.16, g, 0, 'oda', -14.)
def donus_s(a, b, k=0, g=0., pan=0., al='salon'):
    """bir şey ötekine dönerken: kabaran esinti, ortasında benek çınlamaları, varınca tek yumuşak tel"""
    w = b-a; koy(E_, esinti(w*1.25, 260, 2500, lambda u: np.sin(np.pi*u)**1.6, 70+k), a-.08*w, -24.+g, pan, al, -9.); parilti(a+.12*w, w*.75, int(12+10*w), -27.+g, 1 if k % 2 == 0 else 0, .5); koy(M_, tel_ses(n(('D5', 'A4', 'F5', 'G4', 'C5', 'A5')[k % 6]), 'altin', .4, k), b-.12, -17.+g, pan, 'salon', -8.)
# ezgiler
TEM = [('A4', 1.5), ('G4', .5), ('F4', .5), ('G4', .5), ('A4', 1.), ('Bb4', .5), ('A4', .5), ('G4', 1.), ('F4', .5), ('E4-', 1.5)]; TB = sum(d for _, d in TEM)
def tema(t0, sn, tur='lavta', g=-11., kac=10, ok=0, pan=0., v=.55, yer=('oda', -12.), iz=None):
    """Şehrazat'ın ezgisi, sn saniyeye sığar; karar sesi yok"""
    return cal(TEM[:kac], t0, 60*sum(d for _, d in TEM[:kac])/sn, tur, g, pan, yer, v=v, iz=iz, ok=ok)
TUC = [('D4', 1), ('Eb4', .5), ('F#4', 1), ('G4', .5), ('A4', 1.5), ('Bb4', .5), ('A4', .5), ('G4', .5), ('F#4', 1), ('G4', .5), ('F#4', .5), ('Eb4', .5), ('F#4', .5), ('G4', 1), ('F#4', .5), ('Eb4', 1.5)]
TBS = [('D3', 1.5), ('A3', 1.5)]*2+[('C3', 1.5), ('G3', 1.5), ('Eb3', 1.5), ('A2', 1.5)]
def tuccar_m(t0, t1, bpm=126, g=0., iz=S_, davul_=False):
    """masalın yürüyen ezgisi (Hicaz, altı sekizlik)"""
    t = t0
    while t < t1-.1: cal(TUC, t, bpm, 'lir', -13+g, .12, son=t1, iz=iz, v=.55); cal(TBS, t, bpm, 'lavta', -15+g, -.15, son=t1, iz=iz, v=.45); t += 12*60/bpm
    if davul_: [vur(t0+k*.75*60/bpm*2, 'dum' if k % 2 == 0 else 'tek', .5, -20+g, iz=iz) for k in range(int((t1-t0)/(1.5*60/bpm)))]
def cin_m(t0, t1, g=0., iz=S_):
    """cin: alttan yükselen Hicaz basamakları, davul"""
    b = (t1-t0)/6; L = ['D2', 'Eb2', 'F#2', 'G2', 'A2', 'Bb2']
    for i, m in enumerate(L): dem([m, L[max(0, i-1)]], t0+i*b, t0+(i+1)*b+.5, -21+i*.9+g, 'pes', .35, .5, iz=iz); koy(iz, tel_ses(n(m)+12, 'bas', .7, i), t0+i*b, -14+g, 0, 'oda', -11.); koy(iz, davul(.6+.06*i, R_(i)), t0+i*b, -14+i*.6+g, 0, 'salon', -9.)
def beste():
    z = lambda i: Z[i][0]; s = lambda i: Z[i][1]; import s_ab, s_cd, s_ef, s_g, s_h, s_i, s_j
    # A: masal ortadan başlar, "ve..." sözünde kesilir
    S1 = AN['sabah1']; gece(0, S1+.15, -36.); parilti(.1, 1.6, 26, -25., 1, .8, S_); tuccar_m(z('A01')-.55, s_ab.CIN-.1, 120, 0.); koy(E_, esinti(.9, 700, 4200, lambda u: u**.5*(1-u), 3), s_ab.ATI, -23., .3, 'acik', -9.); koy(E_, tahta(.35, R_(2), .4), s_ab.BIR-.10, -17., .2, 'acik', -9.); koy(S_, davul(.8, R_(7)), s_ab.BIR-.02, -11., 0, 'salon', -7.); dem(['D2', 'Eb3'], s_ab.BIR, s_ab.KOC+.3, -23., iz=S_); koy(S_, esinti(1.1, 300, 2600, lambda u: np.sin(np.pi*u)**1.4, 9), s_ab.ELI-.62, -17., .25, 'salon', -9.); parilti(s_ab.D0, .8, 14, -26., 1, .3, S_)
    C = s_ab.CIN; koy(S_, esinti(2.4, 70, 600, lambda u: u**1.5*(1-u)**.4, 5), C-.5, -14., .1, 'salon', -8.); cin_m(C-.05, C+3.4); koy(S_, davul(.95, R_(4)), C+.02, -8., 0, 'salon', -7.); koy(S_, celik(1.7), sz('A02', 'elinde'), -19., .3, 'salon', -8.)
    dem(['D2', 'A2', 'Eb3'], C+3.2, z('A03'), -21., iz=S_); [koy(S_, davul(.5, R_(k)), t, -14.+k, 0, 'salon', -9.) for k, t in enumerate((sz('A02', 'oglum') if False else s_ab.SEN-.1, sz('A02', 'öldü'), s_ab.SIM-.1, sz('A02', 'öleceksin')))]
    K = s_ab.KAL; koy(S_, celik(2.2, R_(3), .7), K+.1, -14., .2, 'salon', -7.); cin_m(z('A03'), S1-.45, 1.5); [koy(S_, davul(.6, R_(k)), K+.5+k*.22-.004*k*k, -15.+k*.6, 0, 'salon', -9.) for k in range(max(1, int((S1-K-.7)/.21)))]; koy(S_, yay([(n(m), S1-K, 0., '') for m in ('A4',)], 'tenor', R_(3), atak=1.2, birak=.2, vib=16.), K, -15., .1, 'salon', -7.)
    koy(E_, esinti(2.6, 1500, 7000, lambda u: (1-u)**2, 8), S1+.02, -21., 0, 'acik', -8.); parilti(S1, 1.1, 14, -24., 0, .8); kuslar(S1+.8, AN['ad']-.1, -27.); koy(E_, celik(2.6, R_(11), .35), S1+.12, -21., .2, 'salon', -7.); koy(E_, esinti(2.4, 200, 1500, lambda u: np.sin(np.pi*u)**1.2, 10), S1+.5, -24., 0, 'acik', -9.); koy(E_, tahta(.5, R_(12), 1.1), s_ab.INIS-.02, -13., 0, 'oda', -10.); koy(E_, davul(.55, R_(13)), s_ab.INIS, -13., 0, 'oda', -9.); koy(E_, celik(.5, R_(14), .2), s_ab.INIS+.02, -20., .1, 'oda', -10.); koy(E_, celik(.9, R_(15), .22), s_ab.OLC_-.04, -17., .1, 'oda', -10.); goz_k(s_ab.KAP+.2, -22.)
    a = AN['ad']+.30; tema(a, 2.6, 'altin', -10., 5, pan=0., v=.6, yer=('salon', -7.)); dem(['D3', 'A3'], a, AN['Ason']+.5, -22.); parilti(a-.2, 1.1, 30, -26.); 
    # B
    gece(B['B'], B['C'], -38., 2); LV = [('D3', 1), ('A3', .5), ('D4', 1), ('A3', .5), ('C3', 1), ('G3', .5), ('C4', 1), ('G3', .5)]
    for j, (q, L) in enumerate(((s_ab.BL, ('D5', 'A5', 'F5')), (s_ab.BK, ('F5', 'C6', 'A5')), (s_ab.BM, ('G5', 'D6', 'A6')))): parilti(q-.42, .8, 16, -25.); koy(E_, esinti(.95, 260, 2300, lambda u: np.sin(np.pi*u)**1.5, 40+j), q-.45, -24., -.25+.25*j, 'salon', -9.); [koy(M_, tel_ses(n(m)-12, 'altin', .5, i), q+i*.17, -13., -.3+.3*j, 'salon', -8.) for i, m in enumerate(L)]
    cal(LV*3, z('B01')-.1, 112, 'lavta', -15., son=z('B02')+1.); o = s_ab.O2; dem(['D2', 'A2'], z('B02'), B['C']-.5, -24.); [kalp(o-.2+k*.95, -15.+(k == 0)*2) for k in range(3)]; koy(E_, celik(.9, R_(5), .18), o+.55, -21., .4, 'oda', -11.); tema(z('B03')+.1, 3.6, 'lavta', -14., 8); koy(E_, esinti(1.9, 120, 1100, lambda u: np.sin(np.pi*u)**1.1, 44), s_ab.HL-.05, -19., 0, 'oda', -10.); bez(s_ab.HL+.1, .8, -19., -.2); bez(s_ab.HL+.9, .7, -20., .2); koy(E_, davul(.3, R_(17)), s_ab.HL+1.25, -20., 0, 'oda', -10.); koy(E_, esinti(2.2, 180, 1900, lambda u: u**1.2*(1-u)**.5, 45), s_cd.W0, -21., 0, 'salon', -8.); [koy(M_, tel_ses(n(q_)+0, 'altin', .4, i), s_cd.W0+.15+i*.12, -17.+i*.3, -.4+.1*i, 'salon', -8.) for i, q_ in enumerate(('D4', 'F4', 'A4', 'D5', 'E5', 'F5', 'A5', 'D6'))]; parilti(s_cd.W0+.5, 1.4, 46, -25.)
    # C: her pencere bir ses; ses azalır
    gece(B['C'], z('C03'), -40., 3); dem(['D3', 'F3'], B['C']+.2, z('C02')-.3, -23.); yayla([('A4', 3), ('G4', 1), ('F4', 2), ('E4-', 2), ('D4', 1), ('E4-', 1), ('F4', 2)], z('C01')+.3, 84, 'tenor', -16.); koy(E_, cam('A5', .8, R_(1), 1.8), s_cd.SAO, -13., -.3, 'salon', -6.); koy(M_, tel_ses(n('D2')+12, 'bas', .7, 0), s_cd.SAO+.05, -13., 0, 'oda', -11.)
    dem(['D2', 'A2'], s_cd.SAO, z('C04')+.5, -23., birak=2.); m = len(s_cd.KIR)
    parilti(s_cd.W1+.1, 1.6, 20, -29.); koy(E_, esinti(1.6, 160, 1300, lambda u: np.sin(np.pi*u)**1.3, 50), s_cd.SNR+.05, -25., 0, 'acik', -9.)
    for a_, b_ in zip([s_cd.SAO]+s_cd.KIR[:3], [s_cd.YOL_[i][0] for i in (2, 3, 4, 5)]): parilti(a_+.12, max(.3, b_-a_-.2), 10, -25.); koy(E_, esinti(b_-a_+.1, 400, 2800, lambda u: np.sin(np.pi*u)**1.4, 51), a_+.05, -26., 0, 'acik', -9.)
    koy(E_, tahta(.45, R_(18), .7), s_cd.SAO-.02, -17., 0, 'salon', -9.)
    for j, q in enumerate(s_cd.KIR): koy(E_, tahta(.4, R_(j), .75+.08*j), q-.02, -16., 0, 'salon', -9.); L = ['A5', 'G5', 'F5', 'E5-', 'D5', 'C5', 'A4', 'G4']; koy(E_, cam(L[j % 8], .5, R_(j), .9), q+.05, -16., -.4+.8*(j/max(1, m-1)), 'salon', -7.); koy(E_, esinti(.8, 900, 5200, lambda u: (1-u)**2, j), q+.05, -30., 0, 'oda', -12.)
    parilti(s_cd.C3+1., 2.2, 60, -26.); koy(E_, esinti(.9, 1200, 6000, lambda u: (1-u)**1.5, 53), s_cd.YOK-.4, -23., 0, 'acik', -9.)
    for j, q in enumerate(s_cd.KIR2): [cin_(q+.03+i*.014, int(rg.integers(0, 11)), -25.-min(6, j*.7), son=.35) for i in range(4+j)]; koy(E_, davul(.4, R_(j)), q, -18.+j*.3, 0, 'salon', -10.)
    koy(E_, esinti(5.5, 160, 700, hav, 21), z('C03')+1.6, -27., 0, 'acik', -9.); yayla([('D4', 2), ('F4', 1), ('E4-', 2), ('C4', 1), ('D4', 1), ('E4-', 3)], z('C04')-.1, 76, 'pes', -15.); [koy(E_, cam(('A6', 'D7', 'G6')[k % 3], .25, R_(k), .2), z('C04')+.3+k*.29+rg.uniform(-.05, .05), -28.-k*.35, .1+.03*k, 'acik', -6.) for k in range(18)]
    # D: baba, kız
    parilti(s_cd.VD0, 1.1, 24, -24.); koy(E_, esinti(1.2, 240, 2000, lambda u: np.sin(np.pi*u)**1.4, 54), s_cd.VD0-.05, -23., 0, 'salon', -9.); D_ = s_cd; q = z('D01'); dem(['D3', 'G3'], B['D'], z('D03')-.5, -25.); yayla([('D3', 2), ('F3', 1), ('E3-', 1), ('D3', 2), ('C3', 2), ('A2', 3)], q+.1, 72, 'pes', -15., -.1); [koy(E_, tahta(.35, R_(k), .8), q-.8+k*.62, -25., -.4+.05*k, 'oda', -12.) for k in range(int((sz('D01', 'döndü')-q+1.2)/.62))]
    cal([('F4', .5), ('A4', .5), ('C5', .5), ('A4', .5), ('G4', .5), ('Bb4', .5), ('D5', .5), ('Bb4', .5)]*3, z('D02')+.1, 96, 'altin', -19., .2, son=z('D03')-.3); parilti(sz('D02', 'bu')-.3, 1.4, 16, -28.)
    koy(M_, tel_ses(n('D2')+12, 'bas', .8, 1), z('D03')-.15, -12., 0, 'oda', -11.); tema(z('D03')+.1, 4.2, 'lavta', -11., 7, v=.65); YA, KI, KO = D_.YAL, D_.KIZ, D_.KOR
    for j, (q, L, ses) in enumerate(((YA, ('A4', 'Bb4'), 'tenor'), (KI, ('D3', 'Eb3', 'A3'), 'pes'), (KO, ('D2', 'Eb2', 'A2'), 'pes'))): dem(L, q-.1, q+1.0+.4*j, -19.+j*1.5, ses, .12, .5); koy(E_, davul(.4+.25*j, R_(j)), q, -17.+3.2*j, 0, 'salon', -9.)
    tema(D_.VAZ-.1, 3.4, 'lir', -11., 7, v=.7); [vur(D_.YAO+k*.5, 'dum' if k % 2 == 0 else 'tek', .45, -19.) for k in range(6)]; koy(E_, tahta(.7, R_(9), 1.2), D_.BUR+.1, -18., 0, 'salon', -9.)
    q = z('D05'); [bez(q+.2+k*.33, .3, -26.+rg.uniform(-3, 1), rg.uniform(-.7, .7)) for k in range(12)]; parilti(q, 4.4, 44, -26.); cal([('D4', .5), ('F4', .5), ('A4', .5), ('C5', .5), ('G4', .5), ('Bb4', .5), ('D5', .5), ('F5', .5)]*3, q, 118, 'altin', -17., -.1, son=D_.PLN-.2); koy(M_, tel_ses(n('A4'), 'altin', .7, 1), D_.PLN, -12., 0, 'salon', -7.)
    q = z('D06'); dem(['D3', 'A3'], q, B['E']+.8, -25., 'tenor'); tema(q+.3, 6.2, 'altin', -17., 10, v=.35, yer=('salon', -8.)); gece(q, sz('E05', 'sabah')+.1, -37., 5)
    # E: ilk gece
    q = z('E01'); yayla([('D3', 4), ('C3', 2), ('A2', 4)], B['E']+.2, 76, 'pes', -18.); [goz_k(sz('E01', 'gözüne')+k*1.1, -26.) for k in range(2)]; dem(['D3'], q, z('E03'), -27.); koy(M_, cam('A5', .4, R_(2), 1.2), z('E02')-.35, -20., -.5, 'salon', -7.); dem(['A3', 'E4-'], z('E03')-.2, z('E04')-.5, -23., 'tenor', 1.5, .5); [vur(AN['evet']+.05+k*.52, 'dum', .6, -15.) for k in range(2)]
    parilti(z('E04')-.9, 1.1, 18, -26., 1, .8, S_); tuccar_m(z('E04')-.55, z('E05')+.9, 120, -1.); q = s_ef.KA5; cal([('D3', .5), ('Eb3', .5), ('F#3', .5), ('G3', .5), ('A3', .5), ('Bb3', .5)], q-.9, 170, 'lavta', -13., iz=S_); koy(S_, bendir('tek', .6, R_(2)), q+.2, -14., 0, 'oda', -12.); kuslar(sz('E05', 'sabah')+.3, z('E07'), -29., 1.2, 4); koy(E_, esinti(1.6, 1500, 7000, lambda u: (1-u)**2, 9), sz('E05', 'sabah')+.1, -25., 0, 'acik', -8.)
    tema(z('E07')-.1, 5.4, 'lavta', -12., 10, v=.5); q = z('E08'); dem(['D2', 'A2'], q-.2, B['F'], -23.); [kalp(q+.3+k*1.0, -18.) for k in range(4)]; koy(E_, celik(.7, R_(7), .14, .6), s_ef.GERI-.3, -22., .4, 'oda', -11.); koy(E_, tahta(.5, R_(3), .5), s_ef.GERI+1.1, -17., .4, 'oda', -12.)
    # F
    q = z('F01'); kuslar(B['F']+.3, B['G']-.6, -30., .8, 6); koy(E_, gicirti(1.1, r=R_(4)), B['F']+.35, -24., -.4, 'salon', -8.); yayla([('D3', 3), ('Eb3', 1), ('D3', 2), ('C3', 1), ('D3', 4)], q+.2, 80, 'pes', -15.); dem(['D2'], q, s_ef.DEM, -23.); [koy(M_, tel_ses(n('D3'), 'bas', .4, k), s_ef.KEF+.4+k*1.1, -17., 0, 'oda', -12.) for k in range(3)]
    q = s_ef.DEM; bez(q+.5, .9, -20., -.3); dem(['D3', 'A3', 'F4'], q+.2, B['G']+.2, -20., 'tenor', 1.2, 1.2); [koy(M_, tel_ses(n(m), 'altin', .5, i), q+.7+i*.28, -15., -.1+.1*i, 'salon', -7.) for i, m in enumerate(('D4', 'A4', 'C5', 'F5'))]
    # G: ikinci gece, bütün masal
    gece(B['G'], AN['Gson']-1.2, -37., 7); parilti(z('G01')-.2, 2.2, 26, -26., 1, .8, S_); tuccar_m(z('G02')-.4, z('G03')+.2, 132, -.5, davul_=True)
    for k, m in enumerate(('A5', 'D6', 'F6', 'C6')): cin_(s_g.YL-.2+k*.85, 3+k, -20., -.4+.25*k, 1.)
    IH = s_g.IHT_; MO = (('lavta', [('D3', 1), ('F3', .5), ('G3', 1), ('A3', .5)]), ('lir', [('A3', 1), ('Bb3', .5), ('C4', 1), ('D4', .5)]), ('altin', [('F4', 1), ('G4', .5), ('A4', 1), ('C5', .5)]))
    for j, (tur, L) in enumerate(MO): cal(L*12, IH+j*.62, 108, tur, -14.-j, -.35+.35*j, son=z('G04')+.3, iz=S_); [koy(E_, tahta(.35, R_(k+j), .7), IH-.2+j*.62+k*.55, -25., -.3+.3*j, 'acik', -9.) for k in range(3)]
    dem(['D3'], IH, z('G04'), -25., iz=S_); koy(M_, cam('D6', .5, R_(2), 1.), sz('G04', 'Beğenmiş'), -17., .1, 'salon', -7.); q = s_g.IND; koy(S_, esinti(1.1, 300, 1800, lambda u: u*(1-u), 4), q-.2, -20., 0, 'salon', -9.); koy(E_, celik(1.2, R_(9), .1, .5), q+.55, -20., 0, 'salon', -8.); [koy(M_, tel_ses(n(m), 'altin', .55, i), q+.7+i*.09, -14., -.4+.12*i, 'salon', -7.) for i, m in enumerate('D4 F#4 A4 D5 F#5 A5 D6'.split())]; parilti(q+.7, 1.2, 20, -25.)
    q = z('G05'); dem(['D2', 'Eb3', 'A3'], q-.2, z('G06')+.6, -21., birak=1.5); [kalp(q+k*1.05, -15.+.5*k) for k in range(7)]; koy(M_, tel_ses(n('D2')+12, 'bas', .8, 0), s_g.OLD-.1, -11., 0, 'salon', -9.); koy(M_, cam('E5-', .6, R_(3), 2.4), s('G05')-.4, -16., 0, 'salon', -5.)
    q = z('G06'); koy(E_, celik(.8, R_(5), .2), q+1.5, -20., .4, 'oda', -11.); dem(['A2', 'Bb2'], q, z('G07'), -21.); parilti(z('G07')+.1, .5, 9, -25.); koy(E_, damla('A5'), sz('G07', 'balıkçının')+.0, -14., .2, 'salon', -6.); koy(E_, su(3., 4), sz('G07', 'balıkçının')-.3, -28., .1, 'salon', -9.); tema(z('G07')+.1, 4.2, 'lir', -13., 8)
    [koy(M_, tel_ses(n(m), 'lavta', .5, i), z('G08')+.2+i*.42, -14.+i*.4, .1, 'oda', -12.) for i, m in enumerate(('D4', 'F4', 'G4', 'A4', 'Bb4', 'C5', 'D5'))]; kuslar(z('G09')-.3, B['H'], -29., 1.3, 8); koy(E_, tahta(.4, R_(5), .9), s('G09')+.2, -19., .3, 'oda', -12.); dem(['D3', 'A3', 'F4'], z('G09')-.2, B['H']+.3, -22., 'tenor')
    # H: ezgi elden ele geçer, her kapıda bir perde yukarı
    q = z('H01'); e = z('H02')-.3; m = 6; b = (e-q)/m; [koy(E_, esinti(1., 220, 2400, lambda u: np.sin(np.pi*u)**1.5, 80+i), x-.35, -21., 0, 'salon', -8.) for i, x in enumerate((s_h.IC1, s_h.IC2))]; [tema(q+j*b, b*1.02, ('lavta', 'lir', 'altin')[j % 3], -12.+j*.5, 5, ok=j*2, pan=(-.4, .4, 0)[j % 3], v=.5+.05*j, yer=('salon', -9.)) for j in range(m)]; [vur(q+k*b/2, 'dum' if k % 2 == 0 else 'tek', .5, -18.+k*.3) for k in range(2*m)]; koy(E_, esinti(e-q+1, 200, 2200, lambda u: u**1.5*(1-u)**.2, 12), q, -24., 0, 'salon', -9.); gece(B['H'], z('H03')-.4, -38., 9)
    for j, (w, L) in enumerate((('On', 'D3 A3'), ('Yüz', 'D3 A3 F4 C5'), ('Bin', 'D2 A2 D3 A3 F4 A4 D5 A5'))): q = s_h.GUN[j]; koy(E_, esinti(.7, 300, 2600, lambda u: np.sin(np.pi*u)**1.4, 84+j), q-.3, -22.+j, .1, 'salon', -9.); [koy(M_, tel_ses(n(c), 'altin', .6, i), q+i*.035, -13.+j, -.3+.1*i, 'salon', -7.) for i, c in enumerate(L.split())]; [cin_(q+.05+i*.02, int(rg.integers(0, 11)), -27.) for i in range(3*4**j)]
    q = z('H03'); kuslar(q-.6, s_h.HC0-.6, -31., .8, 10); bez(s_h.MN0+.5, .7, -20.); parilti(s_h.HC0-.3, 1.7, 60, -27., 1, .9); gece(s_h.HC0, B['I'], -39., 10); dem(['D3', 'F3'], q, z('H04'), -25.)
    q = z('H04'); yayla([('F4', 2), ('G4', 1), ('A4', 3), ('C5', 1), ('A4', 1), ('G4', 3)], q-.1, 96, 'tenor', -14.); dem(['F3', 'C4'], q-.2, B['I']+.3, -21., 'tenor'); parilti(q, 3.6, 40, -26., 1, .9); koy(E_, esinti(s_h.HS-s_h.HZ0, 200, 2200, lambda u: np.sin(np.pi*u)**1.3, 88), s_h.HZ0, -22., 0, 'acik', -9.); koy(M_, cam('A5', .5, R_(8), 1.4), s_h.HS-.1, -18., 0, 'salon', -6.)
    # dönüşümler: D'den sonuna kadar her biri aynı aileden bir ses
    DO = [(s_cd.IKI-.22, s_cd.IKI+.64, .1), (s_cd.KOR-.12, s_cd.KOR+.50, -.2), (s_cd.FS0, s_cd.FS1, -.1), (s_ef.CN0, s_ef.CN1, 0), (s_ef.CIZ0-.1, s_ef.CIZ1, .2), (s_ef.KZ0, s_ef.KZ1, 0), (s_g.MS0, s_g.MS1, -.3), (s_g.DD0, s_g.DD1, -.2), (s_g.SH0, s_g.SH1, 0), (s_h.LT0, s_h.LT1, 0), (s_h.MN0, s_h.MN1, 0), (s_i.IB0, s_i.IB1, 0), (s_i.IK0, s_i.IK1, 0), (s_j.MA0, s_j.MA1, .3), (s_j.CD0, s_j.CD1, .3)]
    [donus_s(a, b, k, 0., pan) for k, (a, b, pan) in enumerate(DO)]; [koy(M_, tel_ses(n(m), 'lir', .45, i), q+.05, -15., -.4+.4*i, 'salon', -9.) for i, (q, m) in enumerate(zip(s_g.SOZ, ('D4', 'F4', 'A4')))]
    # I: kitap; kral; sen
    q = z('I01'); [bez(q-.2+k*.42, .32, -26.+rg.uniform(-2, 1), rg.uniform(-.5, .5)) for k in range(int((s('I01')-q)/.42))]; cal(LV*4, q, 100, 'lavta', -16., son=s_i.KES-.1); tema(q+.4, 6.4, 'altin', -17., 10); koy(E_, esinti(.35, 900, 5000, lambda u: u**2, 5), s_i.KES-.3, -20., 0, 'oda', -12.)
    q = z('I02'); dem(['D3', 'G3'], q-.2, z('I03')+1., -25.); cal([('G3', .5), ('D4', .5), ('G4', .5), ('A4', .5), ('Bb4', .5), ('A4', .5), ('G4', .5), ('D4', .5)]*3, q+.1, 112, 'lir', -17., son=s('I02')); koy(E_, tahta(.6, R_(4), 1.), s_i.YAN-.05, -19., .2, 'oda', -12.); koy(E_, gicirti(.7, r=R_(6)), s_i.YAN+.3, -26., .2, 'oda', -12.); [bez(s_i.CIK+.05+k*.08, .3, -25., rg.uniform(-.6, .6)) for k in range(14)]; koy(E_, esinti(1.8, 200, 1900, lambda u: np.sin(np.pi*u)**1.4, 90), s_i.I3+.2, -22., .3, 'salon', -9.); koy(M_, tel_ses(n('A4'), 'altin', .5, 3), s_i.I3+1.9, -16., .3, 'salon', -8.); parilti(z('I03')+.4, 2., 22, -26.); [(koy(E_, cam(m, .4, R_(i), .7), q_+.62, -21., .4, 'salon', -7.), koy(E_, tahta(.3, R_(i), .7), q_+.70, -24., .4, 'salon', -8.)) for i, (q_, m) in enumerate(zip(s_i.KIZL, ('A5', 'G5', 'F5', 'E5-')))]
    bez(s_i.KLG+.05, .6, -22.); koy(E_, tahta(.3, R_(9), .8), s_i.KLG+.62, -21., .2, 'oda', -12.); koy(E_, celik(.6, R_(12), .12, .25), s_i.KLG+.55, -26., .3, 'oda', -12.)      # masal kılıcı geri getirir
    gece(z('I03'), z('I06'), -37., 11); q = z('I04')
    tema(q+.1, 6.4, 'lavta', -14., 10, v=.4)
    for j, (dt, g, pan, yer) in enumerate(((0, -11., 0, ('oda', -12.)), (.55, -16., -.5, ('salon', -9.)), (1.1, -20., .5, ('salon', -5.)), (1.65, -24., -.7, ('salon', -2.)))): tema(s_i.MSL+.1+dt, 6.2, 'lavta', g, 10, pan=pan, yer=yer)              # iç içe odalar: aynı ezgi, gitgide uzaktan
    dem(['D3', 'A3'], q, z('I06'), -24.); [kalp(z('I05')+.2+k*1.05, -18.+k*.3) for k in range(4)]; koy(M_, tel_ses(n('A3'), 'bas', .5, 1), s_i.ELA, -15., 0, 'oda', -11.); K = s_i.NOK-.35; dem(['D2', 'A2', 'D3', 'A3', 'E4-', 'A4'], z('I06')-.2, K+1.7, -23., 'tenor', 2.6, .3); koy(E_, esinti(K+1.7-z('I06'), 200, 3800, lambda u: u**2.5, 14), z('I06'), -18., 0, 'salon', -9.); koy(M_, tel_ses(n('D2')+12, 'bas', .8, 0), K+1.75, -11., 0, 'salon', -8.)
    L = [d[0] for d in s_i.DIZ if d[1] is not None][1:]; koy(E_, esinti(1.4, 80, 500, lambda u: np.sin(np.pi*u)**1.5, 92), s_i.DK0-.2, -19., 0, 'oda', -11.); [kalp(q, -15.) for q in (s_i.DK0+.7, s_i.YUZ+.35, s_i.YUZ+1.4)]; [koy(E_, esinti(.6, 300, 2600, lambda u: np.sin(np.pi*u)**1.3, 93+j), q-.02, -24., -.4+.08*j, 'salon', -9.) for j, q in enumerate(L)]; [(vur(q+.2, 'dum', .55, -16.+.25*j), koy(M_, tel_ses(n(('D3', 'D3', 'F3', 'D3', 'E3-', 'D3', 'G3', 'F3')[j % 8]), 'bas', .55, j), q+.2, -15., 0, 'oda', -12.)) for j, q in enumerate(L)]; dem(['D3', 'A3'], z('I08'), z('I09'), -26.); dem(['D3', 'A3', 'E4-'], z('I09'), z('I10')-.9, -22., 'tenor', 4., .25); q = s_i.SENI; tema(q, 2.6, 'lavta', -10., 7, v=.7)
    q = z('I10'); koy(E_, celik(1.5, R_(21), .14, .5), s_i.TL0+.12, -17., .1, 'salon', -8.); koy(E_, esinti(1.3, 900, 6000, lambda u: u**2.2, 15), q-1.32, -21., 0, 'salon', -9.); parilti(s_i.TL0+.35, 1.1, 18, -27.); koy(M_, tel_ses(n('D2')+12, 'bas', .85, 1), q+.02, -9., 0, 'salon', -7.); koy(M_, davul(.7, R_(6)), q+.02, -11., 0, 'salon', -7.)
    # J: bir kez bağışlanma, bir kez karar sesi
    koy(E_, celik(1.3, R_(17), .04, .7), s_j.DUS+.50, -15., .1, 'salon', -7.); koy(E_, tokmak(.7, R_(5)), s_j.DUS+.47, -15., 0, 'oda', -10.); koy(M_, davul(.45, R_(8)), s_j.DUS+.48, -17., 0, 'salon', -8.); bez(s_j.DUS-.05, .5, -24.)      # kılıç elden düşer
    q = z('J01'); kuslar(q-.6, z('J02'), -28., 1.6, 13); dem(['D3', 'A3', 'F#4'], q-.6, z('J02')+.4, -20., 'tenor'); tema(q-.2, 4.2, 'altin', -12., 10, v=.55, yer=('salon', -7.))
    vr = s_j._varma(); parilti(s_j.JS0-.45, 1.2, 26, -26.); koy(E_, esinti(2.2, 220, 2400, lambda u: np.sin(np.pi*u)**1.4, 95), s_j.JS0-.3, -20., 0, 'salon', -9.); [koy(E_, tahta(.35, R_(int(k)), .7), float(x)-.03, -23., float(rg.uniform(-.6, .6)), 'acik', -9.) for k, x in enumerate(np.sort(vr)[::2])]
    q, e = z('J02')-.2, z('J03')-.2; b = 60/152; DN = [('D4', 1), ('F4', .5), ('G4', 1), ('A4', .5), ('G4', 1), ('F4', .5), ('G4', 1.5), ('A4', 1), ('C5', .5), ('A4', 1), ('G4', .5), ('F4', 1), ('E4-', .5), ('F4', 1.5)]; G = np.zeros((N_, 2)); cal(DN*3, q, 152, 'lir', -10., .2, son=e+2.6, iz=G, v=.65); cal(DN*3, q, 152, 'altin', -17., -.3, son=e+2.6, iz=G, ok=12); cal([('D3', 1.5), ('A3', 1.5), ('C3', 1.5), ('G3', 1.5)]*6, q, 152, 'lavta', -13., 0, son=e+2.6, iz=G); [vur(q+k*1.5*b, 'dum' if k % 2 == 0 else 'tek', .65, -14., iz=G) for k in range(int((e+2.6-q)/(1.5*b)))]
    x = kalabalik(e-q+2.6, 'cosku', 18, tohum=5, uzak=.9, mek='acik'); koy(G, uclar(x, .5, .3), q, -20.); T_ = np.arange(N_)/SR; u = np.clip((T_-e)/2.3, 0, 1)[:, None]; i0, i1 = int(q*SR), int((e+6)*SR); Q = G[i0:i1]; uu = u[i0:i1]; M_[i0:i1] += (Q*(1-uu)+alc(Q, 420, n=1)*uu)*(1-uu**1.4)          # şenlik duvarın arkasında kalır
    q = z('J03'); dem(['D2', 'A2', 'F3'], q+1.2, z('J05'), -23., birak=2.5); [koy(E_, cam(m, .4, R_(k), 1.6), sz('J03', 'üç')+k*.55, -19., -.4+.25*k, 'salon', -5.) for k, m in enumerate(('A5', 'G5', 'F5', 'E5-'))]; koy(E_, esinti(1.7, 110, 900, lambda u: np.sin(np.pi*u)**1.3, 96), s_j.J3-.1, -20., 0, 'acik', -9.); koy(M_, cam('E5-', .5, R_(6), 2.4), s_j.KK-.1, -17., 0, 'salon', -5.); koy(E_, esinti(2.4, 130, 900, lambda u: np.sin(np.pi*u)**1.4, 97), s_j.KC, -22., 0, 'acik', -9.); q = z('J04'); koy(E_, esinti(4.2, 150, 700, hav, 17), q-.4, -27., 0, 'acik', -9.); parilti(sz('J04', 'Bin', 1 if len([w for w in Z if 0]) else 0)-.1, 2.6, 60, -29., 1, .9)
    q = z('J05'); KE = s_j.KEN; parilti(q, KE-q+.2, 150, -29., 1, .95); tema(q+.1, KE-q+.55, 'altin', -11., 10, v=.6, yer=('salon', -6.)); dem(['D3', 'A3'], q, AN['Json']-.6, -23., 'tenor', 2., 2.6)
    q = KE+.75; koy(M_, tel_ses(n('D4'), 'altin', .75, 1), q, -8., 0, 'salon', -5.); koy(M_, tel_ses(n('D3'), 'bas', .6, 1), q, -12., 0, 'salon', -8.); koy(E_, cam('D6', .6, R_(1), 3.2), q, -13., 0, 'salon', -4.); dem(['D4', 'F#4', 'A4'], q-.1, AN['Json']-.5, -21., 'tenor', 1.4, 2.4)                                     # karar: filmde tek
    koy(E_, esinti(1.5, 260, 2800, lambda u: np.sin(np.pi*u)**1.4, 98), s_j.PRT0-.05, -20., 0, 'salon', -8.); parilti(s_j.PRT0, 1.1, 20, -26.)
    # K: balıkçı; yine kesilir
    gece(B['K'], AN['sabah2']+.1, -36., 14); koy(M_, tel_ses(n('A4'), 'lavta', .6, 1), z('K01')+.0, -13., 0, 'oda', -11.); koy(M_, tel_ses(n('Bb4'), 'lavta', .6, 1), s('K01')+.25, -13., 0, 'oda', -11.); q = z('K02'); koy(S_, su(s_j.FIR-q+1.6, 5), q-.6, -24., 0, 'acik', -9.); BAL = [('G3', 1), ('A3', .5), ('Bb3', 1), ('D4', .5), ('C4', 1), ('Bb3', .5), ('A3', 1.5), ('Bb3', 1), ('C4', .5), ('D4', 1), ('F4', .5), ('E4-', 1), ('C4', .5), ('D4', 1.5)]; cal(BAL*2, q-.2, 116, 'lir', -12., .1, son=s_j.FIR-.1, iz=S_); cal([('G2', 1.5), ('D3', 1.5)]*6, q-.2, 116, 'lavta', -14., -.1, son=s_j.FIR-.1, iz=S_)
    koy(E_, cam('G5', .6, R_(3), .5), s_j.MUH, -17., 0, 'salon', -8.); koy(E_, tokmak(.6, R_(2)), s_j.KIR_-.02, -14., 0, 'oda', -11.); F_ = s_j.FIR; koy(S_, esinti(1.6, 90, 1500, lambda u: u**.4*(1-u), 5), F_-.1, -13., 0, 'salon', -8.); koy(S_, davul(.95, R_(4)), F_+.05, -9., 0, 'salon', -7.); cin_m(F_, F_+3.2); cin_m(F_+3.2, z('K04')-.2, 0.)
    q = z('K04'); [koy(S_, davul(.35, R_(k)), t, -17., 0, 'salon', -9.) for k, t in enumerate((s_j.BAK, s_j.SCN))]; tema(s_j.GUL-.1, AN['sabah2']-s_j.GUL-.05, 'lavta', -10., 10, v=.65, iz=S_); dem(['D3', 'A3'], q, AN['sabah2'], -23., 'tenor', 1., .2, iz=S_)
    q = AN['sabah2']; koy(E_, esinti(2.6, 1500, 7000, lambda u: (1-u)**2, 8), q+.02, -21., 0, 'acik', -8.); parilti(q, 1.1, 14, -24., 0, .8); kuslar(q+.7, SON-.4, -28., 1.2, 15); tema(q+3.0, 5.6, 'altin', -13., 10, v=.45, yer=('salon', -6.)); dem(['D3', 'A3'], q+2.8, SON-.3, -25., 'tenor')
    for t in (S1, sz('E05', 'sabah')+.1, AN['sabah2']): i = int(t*SR); j = min(N_, i+int(2.2*SR)); w = np.exp(-np.arange(j-i)/SR/.10)[:, None]; S_[i:j] *= w                                                               # sabah masalı keser
    i, j, k = int((s('I06')+2.0)*SR), int((s('I06')+2.6)*SR), int((z('I08')-.25)*SR)
    for X in (M_, S_, E_): X[i:j] *= np.linspace(1, 0, j-i)[:, None]; X[j:k] = 0                                                                                                                                        # "sıra sende": gerçek sessizlik
def miks(dm=-6., ds=-6., de=-4.5, gm=7., gs=7., ge=6.):
    w = wave.open(VERI+'/vo.wav'); v = np.frombuffer(w.readframes(w.getnframes()), np.int16).astype(float)/32768; v = np.pad(v, (0, max(0, N_-len(v))))[:N_]; sesli = np.abs(v).max() > .01; t = np.arange(N_)/SR
    if sesli:
        f_ = VERI+'/_vo.wav'; yaz(f_, v); subprocess.run(['ffmpeg', '-v', 'error', '-y', '-i', f_, '-af', 'highpass=f=75,equalizer=f=230:t=q:w=1.1:g=-1.5,equalizer=f=3400:t=q:w=1.2:g=2,acompressor=threshold=-20dB:ratio=2.4:attack=12:release=160:makeup=1', '-c:a', 'pcm_f32le', f_+'2.wav'], check=True); v = oku(f_+'2.wav')[:N_]; v = np.pad(v, (0, N_-len(v))).astype(float)
        for i, (a, c) in Z.items():                                    # her cümle aynı gürlükte: üç ayrı ses var
            q = slice(int(max(0, a-.12)*SR), int((c+.25)*SR)); k = kagir(v[q]); m = maximum_filter1d((np.abs(k) > .01).astype(np.uint8), 4801) > 0; v[q] *= db(np.clip(-15-(-.691+10*np.log10((k[m]**2).mean()+1e-12)), -8, 18)) if m.any() else 1.
        env = np.sqrt(np.convolve(v[::48]**2, np.ones(120)/120, 'same')); so = maximum_filter1d((env > .012).astype(float), 260)
    else: so = np.zeros(len(t[::48])); [so.__setitem__(slice(int(a*1000), int(c*1000)), 1.) for a, c in Z.values()]
    k1 = np.exp(-1/(1000*.10)); so = lfilter([1-k1], [1, -k1], so); so = lfilter([1-k1], [1, -k1], so[::-1])[::-1]; so = np.repeat(so, 48)[:N_]; so = np.pad(so, (0, N_-len(so)))
    m, s_, e = M_*db(gm)*db(dm*so)[:, None], S_*db(gs)*db(ds*so)[:, None], E_*db(ge)*db(de*so)[:, None]; vs = yankila(v, 'oda', -21.)[:N_] if sesli else np.zeros((N_, 2)); r_ = R_(11); od = np.stack([alc(yuk(r_.standard_normal(N_), 70, n=1), 520, n=1) for _ in (0, 1)], 1); od *= db(-57)/np.sqrt((od**2).mean())
    alt = (m+s_+e+od)*db(-4.5*np.clip((t-AN['sabah2']-1.4)/1.4, 0, 1))[:, None]; o = vs+alt; g = 0.          # son söz bitince müzik bitiş ekranının altına çekilir
    for ad, x in (('ana', o), ('ana_sozsuz', alt)):
        x = x[:int(D*SR)]; x = np.tanh(x*.9)/.9; yaz(VERI+f'/_{ad}.wav', x); r = subprocess.run(['ffmpeg', '-hide_banner', '-i', VERI+f'/_{ad}.wav', '-af', 'loudnorm=I=-14:TP=-1.5:LRA=14:print_format=json', '-f', 'null', '-'], capture_output=True, text=True).stderr; j = json.loads(r[r.rindex('{'):]); g = -14-float(j['input_i']) if ad == 'ana' and sesli else g
        subprocess.run(['ffmpeg', '-v', 'error', '-y', '-i', VERI+f'/_{ad}.wav', '-af', f'volume={g:.2f}dB,alimiter=limit=0.68:level=false:attack=3:release=60:asc=1', '-ar', '48000', '-c:a', 'pcm_s16le', VERI+f'/{ad}.wav'], check=True); print(ad, j['input_i'], j['input_tp'], round(g, 2))
    q_ = lambda x, m_: round(-.691+10*np.log10((np.stack([kagir(x[:, 0]), kagir(x[:, 1])], 1)[m_]**2).sum(1).mean()+1e-12), 1)
    for ad, a in list(B.items()): c = min([q for q in B.values() if q > a]+[D]); p = (t >= a) & (t < c); print(ad, 'söz', q_(vs, p & (so > .9)), '| altında saray/masal/efekt', *[q_(x, p & (so > .9)) for x in (m, s_, e)], '| boşlukta', *[q_(x, p & (so < .1)) for x in (m, s_, e)])
if __name__ == '__main__':
    f = VERI+'/_MSE.npy'
    if 'yalniz' in sys.argv: M_[:], S_[:], E_[:] = np.load(f)
    else: beste(); np.save(f, np.stack([M_, S_, E_]).astype(f32))
    miks()
