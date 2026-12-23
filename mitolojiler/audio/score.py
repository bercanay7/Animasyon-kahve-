#!/usr/bin/env python3
"""Kırmızı Başlıklı Kız: özgün müzik ve efektler (numpy/scipy sentezi, örnek ses yok). VO=vo.wav AN=an.json ACILIS=acilis.wav CIKTI=muzik.wav python3 audio/score.py
NİNNİ (müzik kutusu, La minör, 3/4): kızın teması. Hep yarım kesilir; yalnız finalde majöre döner ve tamamlanır.
ARAMA (pizzicato yürüyüş): anlatıcının teması. Makas her kestiğinde müzik de kesilir."""
from motor import *
from motor import _ARR
import motor
motor.LYRE.gain, motor.FX.gain, motor.STR.gain, motor.PERC.gain, motor.DRONE.gain = 1.5, .52, .95, .72, .75   # bu filmde az çalgı var: teller öne
_dd = motor.duck_depth
motor.duck_depth = lambda f, scale=1.0: _dd(f, scale*.72)
D_ = json.load(open(os.environ['AN'])); C_ = D_['c']; PL = {a: (s, e) for a, s, e in D_['plan']}
def S(i): return TCUE[i]['s']
def Se(i): return TCUE[i]['e']
def W(i, w, n=0, end=False):
    k = 0; w = w.lower()
    for x in TWORDS:
        if x['id'] == i and x['w'].startswith(w):
            if k == n: return x['e' if end else 's']
            k += 1
    MISSING.append(f'{i}@{w}'); return S(i)
def P(a): return PL[a][0]
def Pe(a): return PL[a][1]
# ── çalgılar ──
def kutu(t, m, v=.11, pan=0., d=1.0):
    bell(t, note(m)+12, vel=v, decay=d, pan=pan); tick(t, vel=v*.10, pitch=.7, pan=pan)
NIN = [('E5', 1), ('C5', 1), ('A4', 1), ('D5', 1), ('B4', 1), ('G#4', 1), ('C5', 1), ('A4', 1), ('E4', 1), ('B4', 3), ('E5', 1), ('C5', 1), ('A4', 1), ('F5', 1), ('D5', 1), ('B4', 1), ('C5', 1), ('B4', 1), ('G#4', 1), ('A4', 3)]
MAJ = {'C5': 'C#5', 'F5': 'F#5'}
def ninni(t, son=1e9, b=.47, v=.10, bas=0, adet=20, maj=False, cal=None, pan=.15):
    for m, k in NIN[bas:bas+adet]:
        if t >= son-.03: break
        m = MAJ.get(m, m) if maj else m; (cal or kutu)(t, m, v*(.75 if speaking(t) else 1), pan=pan*np.sin(t*3)); t += k*b
    return t
def arama(t0, t1, b=.42, v=.30, kok=('A2', 'E2', 'F2', 'E2'), minor=True):
    A = {'A2': ('A2', 'C4', 'E4'), 'E2': ('E2', 'B3', 'E4'), 'F2': ('F2', 'C4', 'F4'), 'D2': ('D3', 'D4', 'F4'), 'G2': ('G2', 'B3', 'D4'), 'C3': ('C3', 'C4', 'E4')}; t, i = t0, 0
    while t < t1-.05:
        q = A[kok[(i//3) % len(kok)]]; k = i % 3
        if k == 0: pizz(t, q[0], v, pan=-.15, t60=.9, dur=.8)
        else: [pizz(t, m, v*.42, pan=.2) for m in q[1:]]
        t += b; i += 1
def yatak(ch, t0, t1, g=.10, cut=900, **k): consort(ch, t0, t1, gain=g, cutoff=cut, **k)
# ── efektler ──
def zarfgur(t, dur, lo, hi, v, us=2., pan=0., bus=None, sekil=None):
    n = int(dur*SR); x = np.arange(n)/n; e = np.sin(np.pi*x)**us if sekil is None else sekil(x); place(bus or HITS, noise(n, lo, hi)*e, t, gain=v, pan=pan)
def makas(t, v=.34, pan=.1):                          # t: ağızların kapandığı an
    zarfgur(t-.11, .12, 3000, 11000, v*.55, pan=pan, sekil=lambda x: x**1.6); n = int(.42*SR); tt = np.arange(n)/SR; y = noise(n, 3500, 12000)*np.exp(-tt/.006)*1.2+.8*np.sin(2*np.pi*4300*tt)*np.exp(-tt/.045)+.5*np.sin(2*np.pi*6120*tt)*np.exp(-tt/.032)+.35*np.sin(2*np.pi*2380*tt)*np.exp(-tt/.02); place(HITS, y, t, gain=v, pan=pan)
def kagit(t, v=.10, pan=0., dur=.34): zarfgur(t, dur, 1400, 7000, v, pan=pan, sekil=lambda x: np.sin(np.pi*x)**2*(1+.5*np.sin(x*60)))
def pat(t, v=.3, f=70, pan=0.): thud(t, vel=v, f0=f); zarfgur(t, .10, 200, 1800, v*.35, pan=pan, sekil=lambda x: np.exp(-x*7))
def vizz(t, dur=.5, v=.12, pan=0., lo=300, hi=2600):      # geçiş: savrulan kâğıt (sinema "whoosh"u değil)
    zarfgur(t, dur, lo, min(hi, 2200), v*.45, 2.2, pan); zarfgur(t+dur*.15, dur*.8, 1500, 6500, v*.42, pan=pan, sekil=lambda x: np.sin(np.pi*x)**2*(.45+.55*np.abs(np.sin(x*38+np.sin(x*11)*3))))
def kanat(t0, t1, hz=3., v=.10, p0=0., p1=0., lo=260, hi=1900):
    t = t0
    while t < t1: u = (t-t0)/max(t1-t0, .01); zarfgur(t, .62/hz, lo, hi, v*(.7+.3*np.sin(np.pi*min(1, u*1.2))), 3, pan=p0+(p1-p0)*u); t += 1/hz*rng.uniform(.94, 1.06)
def tahta(t, v=.4, f=165, pan=0.):
    n = int(.4*SR); tt = np.arange(n)/SR; y = np.sin(2*np.pi*f*tt)*np.exp(-tt/.06)+.6*np.sin(2*np.pi*f*2.3*tt)*np.exp(-tt/.03)+.5*noise(n, 200, 2200)*np.exp(-tt/.012); place(HITS, y, t, gain=v, pan=pan)
def gicir(t, dur=.7, v=.10, pan=0., f=210):
    n = int(dur*SR); tt = np.arange(n)/SR; rate = 34+26*np.sin(tt*3.1+1)+8*noise(n, None, 5); imp = np.zeros(n); imp[np.nonzero(np.diff(np.floor(np.cumsum(rate)/SR)) > 0)[0]] = 1; y = sum(lfilter([1.], [1, -2*.994*np.cos(2*np.pi*q/SR), .994**2], imp)*.01 for q in (f*2, f*3.7, f*6.4)); place(FX, y/(np.abs(y).max()+1e-9)*env_ar(n, SR, .1, .2), t, gain=v*2.2, pan=pan)
def deniz(t0, t1, v=.10):
    n = int((t1-t0)*SRL); tt = np.arange(n)/SRL; sw = .55+.45*np.sin(2*np.pi*.17*tt+1)*np.sin(2*np.pi*.071*tt); y = np.stack([noise(n, 120, 2400, SRL), noise(n, 120, 2400, SRL)], 1)*(sw*env_ar(n, SRL, .8, .8))[:, None]; place(DRONE, y, t0, gain=v)
def adim(t, v=.30, pan=0.): tahta(t, v*.8, 118, pan); zarfgur(t+.01, .07, 900, 4200, v*.30, pan=pan, sekil=lambda x: np.exp(-x*6))
def sozkes(t): zarfgur(t, .34, 2500, 9000, .16, pan=.2, sekil=lambda x: x**1.2*(1+.4*np.sin(x*70))); makas(t+.33, .44); zarfgur(t+.42, .7, 300, 2600, .10, sekil=lambda x: np.exp(-x*4)); pat(t+1.0, .20, 60)
def alev_(t0, t1, v=.05): crackle(t0, t1, vel=v, density=5, hiss=.10)
def kumas(t, dur=1.3, v=.16): zarfgur(t, dur, 160, 2300, v, 1.6, -.2); zarfgur(t+.06, dur, 200, 2600, v*.8, 1.6, .3)
def nabiz(t0, t1, v=.22): heartbeat(t0, t1, period=1.18, vel=v)
def ip_ger(t, v=.12): gicir(t, .45, v, f=320); zarfgur(t, .3, 400, 1500, v*.5)

def b_acilis():
    with wave.open(os.environ['ACILIS']) as w: x = np.frombuffer(w.readframes(w.getnframes()), np.int16).reshape(-1, 2)/32768.
    place(HITS, x*1.0, 0, gain=1.15)
    drone(['A1', 'E2'], 4.4, 11.3, .13); nabiz(6.9, 11.2, .10)                    # avcı beklenirken; "gelmiyor"da mumla birlikte kesilir
    ninni(21.0, 24.4, b=.56, v=.075, adet=7); drone(['A1'], 20.8, 26.6, .10)      # karındaki kız: ninninin ilk duyuluşu
def b0():
    c = C_; a = c['A0']; pat(a+.36, .8, 58); zarfgur(a+.36, .3, 150, 1800, .20, sekil=lambda x: np.exp(-x*6)); kagit(a+.5, .08)
    arama(S('A11')-.2, c['tKes0']-.1, v=.26)
    n = 7; [makas(t, .12+.015*(i % 2)) for i, t in enumerate(np.linspace(c['tKes0']+.12, c['tKes1']-.05, n))]; makas(c['tKes1']+.05, .30)
    vizz(c['tUc']+.1, c['tGir']-c['tUc'], .16, .3); gicir(c['tUc']+.55, .35, .06); pat(c['tGir'], .3, 90); tahta(c['tGir']+.5, .42)
    for t in np.arange(c['tGir']+.55, c['tKiz']-.05, .13): tahta(t, .20*rng.uniform(.6, 1), rng.uniform(120, 260), rng.uniform(-.4, .4))
    gicir(c['tKiz']-.02, .22, .07); vizz(c['tKiz'], .4, .14); kutu(c['tKiz']+.42, 'E5', .16); [kutu(c['tKiz']+.42+i*.09, m, .13) for i, m in enumerate(['A5', 'C#6', 'E6'], 1)]; tahta(c['tKiz']+1.65, .28)
    vizz(c['tDel']+.1, .8, .12, -.3); yatak('A2 E3 A3', c['tDel']+.6, c['tGeri']+.2, .13, 700); nabiz(c['tDel']+.9, c['tGeri']+.2, .20); ninni(S('A16')-.1, c['tGeri'], b=.55, v=.06, adet=6)
    zarfgur(S('A16')-.2, .9, 200, 1400, .08); arama(c['tGeri']+.1, c['tCek']-.05, v=.24); gicir(c['tGeri']+.12, .3, .06); vizz(c['tGeri']+.4, 1.7, .13, -.1)
    ip_ger(c['tCek']-.05, .18); vizz(c['tCek']+.05, .5, .22, 0, 500, 3600); tahta(c['tCek']+.68, .5); pat(c['tOtur'], .55, 75); metal(c['tOtur'], 520, .10, .5, click=.3)
def b1():
    t0, t1 = P('B1'), Pe('B3'); nabiz(t0+.3, S('B10')-.2, .20); drone(['A1', 'E2'], t0, S('B10')+.6, .22); yatak('A2 C3 E3', t0+.5, S('B10')+.4, .09, 520)
    zarfgur(S('B04')+.3, .9, 300, 2000, .05); zarfgur(S('B05')-.1, .35, 1800, 7000, .05, pan=-.3); kanat(S('B06')-.05, S('B06')+1.0, 3.4, .20, -.4, -.3); [drop(S('B06')+x, .10*rng.uniform(.4, 1), rng.uniform(-.6, .5)) for x in np.sort(rng.uniform(.1, 1.5, 11))]
    ninni(Se('B09')+.1, S('B10')+.1, b=.5, v=.055, adet=3)
    # deniz
    kumas(C_['tSu']+.05, 1.9, .20); deniz(C_['tSu']+.2, P('B7')+.1, .115); b = P('B4'); ch = ['A2 E3 C4 E4', 'F2 C3 A3 F4', 'C3 G3 E4', 'G2 D3 B3 G4']; e = S('B18')-.1; L = (e-b-.6)/6
    for i in range(6): yatak(ch[i % 4], b+.6+i*L, b+.6+(i+1)*L+.5, .15, 1500)
    lute_arp_(b+.8, e, ['A2 E3 A3 C4 E4', 'F2 C3 F3 A3 C4', 'C3 E3 G3 C4 E4', 'G2 D3 G3 B3 D4'], .30, .21, L)
    zarfgur(S('B11')-.2, .8, 60, 500, .22); pat(W('B12', 'oturmuş')+.12, .9, 46); quake(W('B12', 'oturmuş'), .5, 1.6); gicir(W('B12', 'oturmuş')+.1, .9, .10, f=140); tahta(S('B13')+.12, .22, 240); gicir(S('B13')+.1, .3, .05, 0, 260); kanat(W('B13', 'kuş')-.1, P('B5')+.2, 3.0, .08)
    g, k, z = C_['tG'], C_['tKr'], C_['tKz']; kanat(g, g+3.6, 3.0, .12, 0, .1); kanat(k, k+3.5, 4.6, .09, 0, .1, 600, 3200); kanat(z, z+2.7, 2.1, .20, -.1, .8, 140, 1100); croak(z+.6, .10); [bell(x, m, .05, 1.2) for x, m in ((g+3.55, 'E6'), (k+3.45, 'A6'))]
    wind(z+2.2, P('B6'), .10)
    pat(P('B6')+.45, .5, 80); kagit(P('B6')+.2, .12); arama(S('B20')+.5, S('B22')-.2, v=.24); kanat(S('B22')-.5, S('B22')+.8, 3.6, .08, -.5, -.3, 600, 3000); kanat(S('B22')-.3, S('B22')+1., 2.2, .10, .7, .4, 150, 1100); kagit(W('B22', 'arasında')+.5, .09, -.4); vizz(W('B22', 'arasında')+.4, .7, .06, -.4)
    drone(['A1'], P('B7'), S('B25')+.4, .20); yatak('A2 E3', S('B23')+.6, S('B25'), .08, 500); kanat(S('B23')+1.8, S('B23')+3.6, 4.4, .05, .3, -.3, 700, 3000); vizz(S('B25'), 1.3, .20, 0, 200, 1800); nabiz(S('B25')+1.2, S('B26')+.8, .2)
    kagit(W('B26', 'uyduruyorum')-1.0, .14, 0, .8); tahta(W('B26', 'uyduruyorum')-.1, .25, 220); arama(W('B26', 'uyduruyorum')-.6, S('B27')-.4, v=.26, kok=('A2', 'F2', 'C3', 'E2'))
    nabiz(P('B9')+.2, S('B30'), .18); drone(['A1', 'E2'], P('B9'), S('B31'), .18); kanat(S('B28')-.1, S('B28')+1.0, 4.4, .10, -.3, .6, 600, 3000); kanat(S('B29')-.3, S('B29')+.7, 4.2, .10, -.8, -.3, 600, 3000); ninni(S('B29')+.8, S('B31')+.6, b=.52, v=.07, adet=8); sozkes(S('B32')+.02)
def lute_arp_(t0, t1, ch, st, v, L):
    t, i = t0, 0
    while t < t1: q = M(ch[int((t-t0)//L) % len(ch)]); lute(t, q[[0, 2, 3, 4, 3, 2][i % 6]], v*(.55 if speaking(t) else 1)); t += st; i += 1
def b2():
    c = C_; t = c['tKutu']; zarfgur(t+.1, .9, 120, 900, .18); tahta(t+1.0, .4, 140); clinks(t+1.0, 4, .3, .08); arama(S('C01'), S('C03'), v=.24); [bell(x, m, .06, 1.6) for x, m in zip(np.arange(S('C03'), c['tAcil']-.3, .42), ['E6', 'F6', 'E6', 'G6', 'F6', 'A6', 'G#6', 'B6', 'A6'])]; riser(c['tAcil'], 1.6, .16); pad(M('A4 E5'), S('C02')+.3, c['tAcil'], gain=.07, att=1.2, rel=.15, cutoff=3200); gicir(c['tAcil']+.02, .5, .12, f=260); metal(c['tAcil']+.6, 900, .10, .3)
    kanat(S('C05')+.2, S('C05')+2.2, 13, .012, 0, .3, 1500, 5000); pizz(S('C05')+1.2, 'E3', .3); pizz(S('C05')+1.5, 'A2', .34)
    for i in range(12): x = c['tKat']+i*.055; kagit(x, .06, -.5+i*.09, .16); kagit(x+.24, .05, -.5+i*.09, .14)
    pat(c['tKat']+1.1, .6, 60); ch = ['D3 A3 D4 F4', 'A2 E3 A3 C4']; yatak(ch[0], S('C07')-.1, S('C07')+2.0, .15, 1500); yatak(ch[1], S('C07')+1.8, S('C08')+.4, .15, 1500); lute_arp_(S('C07'), S('C08'), ['D3 A3 D4 F4 A4', 'A2 E3 A3 C4 E4'], .28, .2, 1.9); [adim(x, .14, -.4) for x in np.arange(W('C07', 'kocaman')-.35, W('C07', 'kocaman')+.3, .17)]
    k = c['tKapak']; tahta(k-.05, .5, 210); quake(k, .8, 3.2); growl(k+.15, 2.6, .30); crowd(k+.3, c['tSon']+.6, .16); hiss(k+.3, c['tSon']+.4, .10, voices=5); kanat(k+.2, c['tSon']+.4, 11, .06, -.6, .6, 300, 2400); kanat(k+.4, c['tSon']+.4, 1.2, .30, -.3, .3, 70, 600); [timp(x, 'D2', .5) for x in (k+.1, k+.9, k+1.6)]; pad(M('D2 Ab2 D3 F3'), k, c['tSon']+.3, gain=.22, att=.4, rel=.4, cutoff=1200)
    tahta(c['tSon']+.16, .6, 200); alev_(c['tSon']+.4, S('C09'), .06); [bell(x, m, .07, 2.0) for x, m in ((W('C08', 'umut'), 'A5'), (W('C08', 'umut')+.4, 'E6'))]
    lute_arp_(S('C09'), S('C10')-.1, ['A2 E3 A3 C4 E4', 'E2 B2 E3 G#3 B3'], .24, .18, 2.2); quill(S('C09')+.6, S('C09')+2.2, .09); quill(c['tYaz'], c['tYaz']+.45, .16); zarfgur(c['tDeg']-.15, .22, 1500, 6000, .14); quill(c['tDeg'], c['tDeg']+.45, .16); tahta(c['tDeg']+.5, .5, 150); clinks(c['tDeg']+.5, 4, .2, .08)
    x = S('C10'); i = 0
    while x < S('C11')-.3: tahta(x, .09+.10*min(1, i/14), rng.uniform(170, 330), rng.uniform(-.8, .8)); gicir(x+.03, .12, .02, rng.uniform(-.8, .8), 300) if i % 3 == 0 else None; x += max(.055, .24-.012*i); i += 1
    arama(S('C10'), S('C11')-.3, b=.30, v=.28)
    drone(['A1', 'E2'], P('C6'), S('C16'), .18); nabiz(P('C6')+.4, S('C14')-.2, .16); [bell(S('C14')+1.0+i*.29, m, .028, .9) for i, m in enumerate(['E6', 'A6', 'C7', 'B6', 'E6', 'G6', 'C7', 'A6', 'E6', 'F6', 'B6', 'A6', 'E6', 'C6'])]; pat(W('C12', 'koyuyorum')+.15, .6, 62); alev_(P('C6'), S('C16'), .05); [bell(x, m, .05, 1.6) for x, m in zip(np.arange(S('C13'), Se('C13'), .36), ['E6', 'C6', 'A5', 'C6', 'D6', 'B5'])]
    heartbeat(S('C14')+1.2, S('C15')+.2, period=1.5, vel=.15); [drop(x, .06, .3) for x in (S('C14')+2.4, S('C14')+4.6)]; ninni(S('C15')+.1, S('C16'), b=.5, v=.07, bas=3, adet=6); sozkes(S('C16')+.02)
def growl(t, dur, v, f=44):
    n = int(dur*SR); tt = np.arange(n)/SR; h = np.cumsum(f+8*np.sin(tt*2.3)+4*noise(n, None, 8))/SR; tit = np.maximum(0, np.sin(2*np.pi*h))**1.5; y = bp(rng.standard_normal(n), 60, 420)*tit*3+.8*bp(rng.standard_normal(n), 450, 1300)*tit**2; place(HITS, y*env_ar(n, SR, .3, .6), t, gain=v)
def b3():
    c = C_; t = c['tD1']; [metal(t+i*.11, 1110+i*24, .05*(1-i*.1), .25, click=.2) for i in range(7)]; metal(t+.82, 990, .12, 1.0); kanat(S('D01')-.05, S('D01')+.9, 3, .13, 0, -.3); kanat(W('D01', 'iki')+.1, W('D01', 'iki')+1.1, 3, .13, 0, .3); G = ['C3 G3 C4 E4 G4', 'F2 C3 A3 C4 F4', 'G2 D3 G3 B3 D4', 'A2 E3 A3 C4 E4']; e = S('D04')-.1; lute_arp_(S('D01'), e, G, .27, .22, 2.6); [yatak(' '.join(G[i % 4].split()[:4]), S('D01')+i*2.6, S('D01')+(i+1)*2.6+.4, .12, 1700) for i in range(int((e-S('D01'))/2.6)+1)]
    kanat(S('D02')+.1, S('D03')+.1, 3, .10, 0, -.2); [pizz(S('D03')+.3+i*.07, rng.choice(['C5', 'E5', 'G5', 'A5']), .13, pan=rng.uniform(-.5, .5)) for i in range(26)]; [tick(S('D03')+.4+i*.17, .10) for i in range(12)]; [zarfgur(W('D03', 'akıl')-.1+i*.14, .1, 2500, 7000, .04) for i in range(7)]; kanat(W('D03', 'sonunda')-.1, W('D03', 'sonunda')+.8, 3, .12, -.2, .3); birds(S('D01'), e, .03, 1.6)
    stab(S('D04'), 'A3 C4 E4', .10); zarfgur(W('D04', 'korkudan'), 1.1, 250, 1500, .06); [pizz(x, m, .15) for x, m in ((S('D05')-.12, 'A2'), (S('D05')+.35, 'E2'))]; vizz(S('D05')+.35, .8, .14)
    nabiz(P('D3'), S('D07')-.2, .13); yatak('A2 E3 C#4 E4', P('D3')+.2, S('D08')+.2, .13, 1400); kanat(S('D06')+.15, S('D06')+1.1, 3.1, .14, -.7, -.2); kanat(S('D06')+.43, S('D06')+1.4, 3.1, .14, .7, .2); ninni(S('D07')-.1, S('D08')-.05, b=.44, v=.11, maj=True, adet=7); alev_(P('D3'), S('D08'), .03)
    page(c['tCev'], .24); zarfgur(c['tCev'], 1.2, 300, 3000, .10); [tick(c['tCev']+i*.16, .10, .6) for i in range(8)]; tahta(c['tCev']+1.2, .3, 110); lute_arp_(S('D09'), S('D12')-.1, ['A2 E3 A3 C4 E4', 'F2 C3 F3 A3 C4', 'D3 A3 D4 F4 A4', 'E2 B2 E3 G#3 B3'], .30, .18, 2.7); yatak('A2 E3 A3', S('D09'), S('D11'), .10, 1100); yatak('E2 B2 G#3', S('D11')-.4, S('D12')+.2, .10, 1100); kanat(S('D11')-.45, S('D11')+.2, 3, .10, .1); kanat(W('D11', 'soluna')-.7, W('D11', 'soluna'), 3, .10, .5)
    [toll(x, 'A3', .07, 2.6) for x in (S('D12')-.1, S('D12')+.75, S('D12')+1.6)]; kanat(S('D12')+.5, S('D12')+1.5, 3, .1); oy = c['tOy']; [makas(x, .30, -.4 if i < 2 else .4) for i, x in enumerate(oy)]; [kagit(x+.12, .07, 0, .5) for x in oy]; kanat(oy[3]+.3, oy[3]+1.4, 3.4, .12, 0, .8)
    n = int(2.9*SR); tt = np.arange(n)/SR; y = sum(np.sin(2*np.pi*f*tt+.8*np.sin(tt*(1.1+i*.3)))*g for i, (f, g) in enumerate([(220, 1), (311.1, .7), (440, .5), (622.3, .4), (880, .2)])); place(FX, y*env_ar(n, SR, 1.0, .8), oy[3]+.35, gain=.045)
    drone(['A1', 'Bb1'], P('D6'), S('D15'), .22); nabiz(P('D6'), S('D15'), .20); kanat(W('D14', 'çekiyorum')-.1, W('D14', 'çekiyorum')+.8, 3.4, .18, 0, .7); arama(S('D15')+.4, S('D16')+.2, b=.5, v=.22); kagit(S('D15')+.9, .16, .2, 1.0); makas(W('D16', 'yakabiliyormuş')+.15, .12); yatak('F2 C3 Ab3', S('D16')-.2, S('D17')-.1, .12, 700)
    ninni(P('D8')+.1, S('D18'), b=.5, v=.07, bas=6, adet=7); drone(['A1'], P('D8'), S('D18'), .15); sozkes(S('D18')+.02); wind(P('D9'), P('E1')+.2, .05)
def b4():
    c = C_; x = P('E1')+.1; i = 0
    while x < c['tYir']-.05: adim(x, .20); x += .8; i += 1
    drone(['D2', 'A2'], P('E1'), ADs(0), .20); ku = c['tYir']; zarfgur(ku, .7, 900, 6500, .34, sekil=lambda x: np.sin(np.pi*x)*(1+.6*np.sin(x*90))); lute(ku+.9, 'D3', .3, pan=-.5); lute(ku+1.05, 'A3', .28, pan=-.5); lute(ku+1.2, 'D4', .26, pan=-.5); [lyre(ku+1.5+i*.16, m, .24, pan=.55, bright=.7, damp=.3) for i, m in enumerate(['D4', 'Eb4', 'G4', 'A4'])]
    a = c['ADIM']; t = a['t0']+a['dt']; k = 0
    while t < a['son']: adim(t, .34, -.05 if k % 2 else .05); t += a['dt']; k += 1
    # lir solda, koto sağda: aynı ezgi, iki gam
    L1, L2 = ['D4', 'F4', 'A4', 'G4', 'F4', 'E4'], ['D4', 'Eb4', 'G4', 'A4', 'G4', 'Eb4']; t = S('E04'); k = 0
    while t < S('E11')-.4: (lute(t, L1[k % 6], .17, pan=-.6) if k % 2 == 0 else lyre(t, L2[k % 6], .16, pan=.6, bright=.7, damp=.3)) if not (S('E08')-.3 < t < S('E09')-.2) else None; t += a['dt']; k += 1
    yatak('D2 A2 D3', S('E03'), S('E08'), .13, 600); yatak('D2 A2 D3', S('E09'), S('E11')+.1, .13, 600); toll(S('E08')+.1, 'D3', .10, 3)
    for d in (-.6, .6): vizz(W('E11', 'bakıyor')-.12, .4, .12, d)
    yatak('D3 F3', S('E12')-.2, S('E13')+.2, .09, 700); [vizz(S('E12')-.1, 1.3, .07, d, 200, 900) for d in (-.6, .6)]; [(lute(S('E13')+i*.33, m, .24, pan=-.5), lyre(S('E13')+i*.33, m, .2, pan=.5, bright=.7)) for i, m in enumerate(['D4', 'F4', 'A4', 'D5'])]; pat(S('E13')+1.05, .3, 90)
    t4 = c['tCek4']; kagit(S('E16')-.2, .12, 0, .8); ip_ger(t4, .10); vizz(t4+.1, .8, .16, .4, 700, 4000); wind(t4+.6, S('E18')-.1, .06); gicir(S('E19')+.3, .4, .05, .4, 150); x = S('E20')+.35
    for i in range(5): adim(x+i*.42, .12+.02*i)
    zarfgur(S('E20')+.2, .9, 700, 4000, .08); drone(['A1', 'Bb1'], S('E21')-.2, P('E4'), .20); pizz(Se('E22')+.3, 'A2', .3)
    nabiz(P('E4')+.2, S('E25'), .16); drone(['A1', 'E2'], P('E4'), S('E25'), .15); kumas(P('E4'), .7, .08); ninni(S('E24')-.1, S('E25'), b=.5, v=.075, bas=10, adet=6); alev_(P('E4'), S('E25'), .03); sozkes(S('E25')+.02)
def ADs(k): a = C_['ADIM']; return a['t0']+a['dt']*k
def b5():
    c = C_; drone(['D2', 'A2'], P('F1')+.3, S('F03'), .22); yatak('D3 A3', S('F01'), S('F03')+.2, .10, 800); [timp(x, 'D2', v) for x, v in ((S('F02'), .2), (S('F02')+.8, .28), (S('F03')-.35, .36), (S('F03'), .6))]; pad(M('D3 F#3 A3 D4'), S('F03')-.05, P('F2')+.3, gain=.24, att=.2, rel=.8, cutoff=2200)
    crowd(P('F2'), c['tBuz'], .13, att=.8, rel=.03); t = P('F2')+.1; i = 0; kr = S('F12')-.1; drone(['D2', 'Eb2'], kr-.2, c['tBuz'], .24); yatak('D3 Ab3', kr, c['tBuz'], .10, 700)   # saldırı anlatılırken sofra müziği susar
    while t < c['tBuz']-.05:            # sofra: 7'li çerçeve davul ve lir
        k = i % 7; fdrum(t, 'dum' if k in (0, 3) else 'tek', (.34 if k == 0 else .22 if k == 3 else .09)*(.8 if speaking(t) else 1)*(1 if t < kr else .55 if k == 0 else 0)); 
        if k in (0, 2, 3, 5) and t < kr: lute(t, ['D3', 'A3', 'D4', 'E4', 'F4', 'E4', 'A3'][(i*3+k) % 7], .20*(.7 if speaking(t) else 1), pan=.3)
        t += .21; i += 1
    [clinks(x, 2, .1, .16, rng.uniform(-.5, .5)) for x in (P('F2')+.6, S('F05')+.2, S('F05')+1.2, S('F06')+.4, S('F07')+.9)]; pat(P('F3')+.45, .5, 85)
    [bell(S('F09')+.1+i*.14, m, .035, .8) for i, m in enumerate(['D6', 'Eb6', 'F6', 'F#6', 'A6', 'Bb6', 'A6', 'F#6', 'F6', 'Eb6', 'D6'])]; [vizz(c[q]+.05, .5, .16, 0, 300, 2400) for q in ('tDon1', 'tDon2')]; [pat(c[q]+.52, .3, 100) for q in ('tDon1', 'tDon2')]
    a = W('F12', 'saldırdı')-.5; zarfgur(a+.2, 1.9, 70, 1500, .20, 1.6, bus=HITS); quake(a+.6, .30, 1.5); pad(M('D3 A3 E4 B4'), S('F13'), c['tDon2']+.4, gain=.16, att=.5, rel=.5, cutoff=3000); hiss(c['tDon2']+.4, S('F14'), .042, voices=3); metal(S('F14')+.24, 930, .16, .5); metal(S('F14')+.25, 1090, .10, .4)
    # bir dakika: her şey durur
    drone(['D2'], S('F16')-.2, Pe('F4'), .16); vizz(c['tDon3']+.05, .7, .10); viol(S('F17')+.2, [('D4', 1.2), ('F4', 1.0), ('E4', 1.4), ('A3', 2.0)], .16); [bell(x, 'D5', .05, 2) for x in (c['tDon3']+.6,)]
    n0 = P('F5'); pad(M('D2 A2'), n0+.3, P('F6')+.1, gain=.16, att=1.4, rel=.6, cutoff=420); choir(M('D4 F4'), S('F21')+1.6, P('F6')+.2, gain=.16, att=1.4, rel=.8, vowel='u')
    lute_arp_(S('F22'), S('F23')-.1, ['D3 A3 D4 F4 A4', 'Bb2 F3 Bb3 D4 F4', 'G2 D3 G3 Bb3 D4', 'A2 E3 A3 C#4 E4'], .32, .17, 1.7); kagit(S('F22')+.2, .12, 0, .8); zarfgur(W('F22', 'duydu'), .9, 700, 3000, .05, pan=.5)
    drone(['D2', 'A2'], P('F7'), P('F8')+.2, .20); [(tahta(x, .34, 90), zarfgur(x, .4, 1200, 5000, .10, sekil=lambda q: np.exp(-q*6))) for x in (W('F23', 'iki')-.2, W('F23', 'kelimeyle')+.15)]; viol(S('F24')-.1, [('D4', .8), ('C4', .7), ('Bb3', 1.4)], .14)
    kagit(P('F8')+.2, .08); d = c['tDam']; drop(d+.18, .17); zarfgur(d+.25, 1.2, 200, 1400, .035); viol(d+.5, [('F4', .9), ('E4', .8), ('D4', 1.6)], .10); vizz(S('F27')+.2, .8, .08); nabiz(P('F9'), P('G1')+.2, .22); drone(['A1'], P('F9'), P('G1')+.3, .15)
def b6():
    c = C_; drone(['A1', 'E2'], P('G1'), S('G04'), .16); arama(S('G01')+.1, S('G03')-.1, b=.5, v=.20); kagit(c['tKalk']+.1, .12, .3, .8); [bell(x, m, .06, 2) for x, m in ((c['tKalk']+.8, 'E5'), (c['tKalk']+1.2, 'F5'))]
    vizz(S('G05')-.05, .6, .20, .3, 700, 4000); [adim(S('G04')+i*.4, .10) for i in range(3)]
    pad(M('D2 A2 D3 F3'), S('G06'), S('G07'), gain=.15, att=.8, rel=.8, cutoff=700); wind(S('G07')-.2, S('G13')+.2, .10); [lyre(S('G07')+.3+i*.5, m, .15, pan=.4, bright=.7, damp=.3) for i, m in enumerate(['D4', 'Eb4', 'A3'])]; choir(M('D4 Eb4'), S('G09'), S('G11')-.2, gain=.10, att=1.2, rel=1.2, vowel='u'); zarfgur(S('G10')-.1, 1.4, 1500, 6000, .05)
    [tick(x, .09, .5, .3) for x in np.arange(S('G11')+.3, S('G13')-.3, .9)]; [drop(x, .05, -.4) for x in (S('G12')-.5, S('G12')+1.3)]
    k = c['tKir']; snap(k+.05, .40); tahta(k+.05, .16, 700); zarfgur(c['tYak']-.05, .5, 900, 6000, .22, sekil=lambda x: np.exp(-x*4)*np.minimum(1, x*30)); alev_(c['tYak'], P('G6'), .08); vizz(c['tGiris'], 1.4, .10, 0, 100, 700)
    drone(['D2', 'Eb2'], P('G5')-.2, P('G6')+.1, .24); hiss(P('G5'), P('G6'), .014, voices=4); [zarfgur(P('G5')+x, .08, 1200, 5000, .026*min(1, (4.-x)/1.2), pan=rng.uniform(-.6, .6)) for x in np.sort(rng.uniform(0, 3.6, 26))]
    lute(S('G16'), 'D4', .2, pan=-.5); lute(S('G16')+.6, 'F4', .18, pan=-.5); lute(S('G16')+1.2, 'A3', .2, pan=-.5); vizz(S('G17')+.2, 1.0, .14, .4); pat(c['tOtr']+.22, .4, 95); riser(S('G18')-.12, .9, .16)
    g = S('G18')-.05; quake(g, .42, 2.2); [timp(g+x, 'D2', v) for x, v in ((0, .5), (.5, .34), (1.0, .4))]; pad(M('D3 Eb3 A3 Bb3 E4'), g, Se('G18')+.2, gain=.34, att=.02, rel=.2, cutoff=2600, trem_=0) if False else pad(M('D3 Eb3 A3 Bb3 E4'), g, Se('G18')+.2, gain=.24, att=.02, rel=.2, cutoff=2200)
    zarfgur(P('G8')+.05, .5, 200, 1200, .08); makas(W('G19', 'kestim')+.25, .34); kagit(W('G19', 'kestim')+.45, .10, .2, .5); pizz(Se('G20')+.2, 'A2', .25)
def b7():
    c = C_; h, HD = c['tHat'], c['HD']
    for k in range(3): t = h+k*HD+.42; zarfgur(t, .34, 1200, 4200, .09, sekil=lambda x: x**1.2); kagit(t+.02, .10, 0, .32); makas(t+.33, .24); kutu(h+k*HD+.05, ['E5', 'C5', 'A4'][k], .12)
    kutu(h+3*HD+.05, 'D5', .12); zarfgur(h+3*HD+.6, .3, 2500, 9000, .06, sekil=lambda x: x)
    drone(['A1', 'E2'], P('H1'), P('H2')+.2, .16); nabiz(P('H1')+.2, P('H2'), .16); [pizz(x, m, .24) for x, m in ((S('H01')+.1, 'A2'), (S('H02'), 'E3'), (S('H02')+.9, 'F2'), (S('H02')+1.8, 'E2'))]; alev_(P('H1'), P('H2'), .03)
    d3 = S('H03')-.15; [kagit(x-.1, .10, q, .3) for x, q in ((W('H01', 'avcıyı'), -.4), (W('H02', 'kahramanı'), .5))]; [pat(x+.2, .22, 95) for x in (W('H01', 'avcıyı'), W('H02', 'kahramanı'))]; bell(W('H02', 'umudu')+.1, 'E6', .06, 1.6); kanat(W('H02', 'güvercinleri')-.5, W('H02', 'güvercinleri')+.4, 3.1, .11, -.5, .5)
    [vizz(d3+i*.1, .6, .10, -.4+.27*i, 200, 1600) for i in range(4)]; kanat(d3+.1, d3+.9, 3.6, .09, 0, .7)
    k = c['tKoy']; metal(k, 760, .26, .7); metal(k+.09, 1130, .13, .5); tahta(k, .4, 120)
    ninni(S('H05')-.4, S('H06')-.3, b=.62, v=.08, adet=5); e = c['tPer']
    # perde açılır: ninni ilk kez majör ve bütün
    zarfgur(e+.25, 2.2, 90, 620, .16, 1.4); [kagit(e+.35+i*.24, .035, -.6+.2*i, .4) for i in range(6)]; [metal(e+.1+i*.07, 2300+60*i, .03, .2, click=.1, pan=-.6+.13*i) for i in range(10)]; ch = ['A2 E3 A3 C#4 E4', 'D3 A3 D4 F#4 A4', 'E3 B3 E4 G#4 B4', 'A2 E3 A3 C#4 E4']; t1 = S('H11')-.2; lute_arp_(e+.3, t1, ch, .235, .24, 1.41*2); [yatak(' '.join(ch[i % 4].split()[:4]), e+.2+i*2.82, e+.2+(i+1)*2.82+.4, .16, 2300) for i in range(int((t1-e)/2.82)+1)]; ninni(e+.55, t1, b=.47, v=.12, maj=True); birds(e+.5, t1, .05, 1.0)
    # oda
    growl(S('H11')-.1, 1.3, .16); drone(['A1'], P('H5'), P('H6'), .16); arama(S('H11')+.9, S('H13')-.3, b=.44, v=.22); zarfgur(W('H12', 'yün')-.2, .8, 700, 3500, .07); [ip_ger(W('H12', 'bağlıyor')-.1+x, .06) for x in (0, .25)]; gicir(W('H12', 'bağlıyor')+.3, .8, .08, -.5); birds(S('H13')-.8, S('H16'), .035, 1.5)
    [adim(S('H13')+.2+i*.33, .12, -.2+.05*i) for i in range(5)]; ip_ger(S('H14')+.2, .07); pat(S('H14')+1.0, .14, 120); [ip_ger(S('H15')+.2+i*.32, .10) for i in range(3)]; zarfgur(c['tDug'], .35, 2000, 7000, .07)
    b = c['tB']; [adim(b+1.1+i*.24, .10*(1-i*.12), .1+.12*i) for i in range(6)]                       # parmak ucunda uzaklaşır
    t = c['tK1']; i = 0
    while t < S('H16')-.15: pizz(t, 'A2' if i % 4 == 0 else 'E2' if i % 4 == 2 else 'A2', .20+.012*i, t60=.4); tick(t+.24, .07, .5); t += .48; i += 1
    pad(M('A2 Bb2'), c['tK1'], S('H16')-.05, gain=.10, att=3, rel=.05, cutoff=500); growl(c['tK1']+.3, 1.4, .045); ip_ger(c['tK1']+1.2, .22); [(ip_ger(x, .18), zarfgur(x+.1, .5, 1800, 7000, .12)) for x in (c['tK2']+.38, c['tK2']+1.08)]; growl(c['tK3']+.3, 1.5, .05, 38)
    # koşu
    r = S('H16')-.05; e = c['tKap']; t = r; i = 0
    while t < e-.1:
        f = t < c['tCekis'] or t > P('H15'); fdrum(t, 'dum' if i % 4 == 0 else 'tek', .42 if i % 4 == 0 else .16); m = [('A4', 'C#5', 'E5', 'C#5'), ('D5', 'F#5', 'A5', 'F#5'), ('E5', 'G#5', 'B5', 'G#5'), ('A5', 'E5', 'C#5', 'E5')][(i//8) % 4][i % 4]; lute(t, m, .24 if f else .10, pan=.2); 
        if i % 2 == 0: pizz(t, ['A2', 'D3', 'E3', 'A2'][(i//8) % 4], .32)
        t += .1525; i += 1
    a = r+.05
    while a < c['tCekis']: adim(a, .22, rng.uniform(-.1, .1)); a += 1/4.7
    vizz(r, 2.4, .10, 0, 200, 1400); x = c['tCekis']; growl(x+.05, 1.4, .20); ip_ger(x+.2, .3); snap(x+.42, .2); zarfgur(x+.45, .9, 1500, 7000, .14, pan=-.5)
    a = P('H15')+.05
    while a < S('H18')-.3: adim(a, .16, -.4+.4*(a-P('H15'))/1.6); a += .217
    gicir(S('H17'), .4, .07); tahta(e+.16, .85, 105); pat(e+.16, .7, 60)
    drone(['A1', 'E2'], S('H19')-.3, S('H20')+.3, .13); zarfgur(S('H19')+.25, 1.2, 700, 3500, .07, pan=.4)
    k = P('H16'); n = int(4.6*SR); tt = np.arange(n)/SR; y = sum(np.sin(2*np.pi*f*tt+.8*np.sin(tt*(1.1+i*.3)))*g for i, (f, g) in enumerate([(220, 1), (329.6, .7), (440, .5), (554.4, .45), (659.3, .3)])); place(FX, y*env_ar(n, SR, 1.6, 1.2), k+.2, gain=.055); kagit(W('H20', 'boşluk')-1.2, .12, 0, 1.2); birds(W('H20', 'boşluk'), DUR-1, .05, 1.1)
    drone(['A1'], P('H17'), S('H22')+.4, .12); ninni(S('H21')+.1, S('H22')-.1, b=.6, v=.06, adet=4)
    # son: ninni majör, tamamlanır
    g = c['tGec']; vizz(g, 1.0, .08, 0, 200, 2000); d = c['tDal']; pad(M('A2 E3 A3 C#4 E4'), d-.4, DUR-.1, gain=.20, att=1.0, rel=2.6, cutoff=2300); ninni(d+.1, DUR, b=.42, v=.14, bas=10, maj=True); lute_arp_(d+.1, d+4.6, ['A2 E3 A3 C#4 E4', 'E2 B2 E3 G#3 B3', 'A2 E3 A3 C#4 E4'], .42, .17, 1.7); kanat(d+.35, d+1.75, 4.6, .10, -.7, 0, 600, 3200); zarfgur(d+1.75, .5, 1800, 7000, .07); [adim(d+.2+i*.26, .12*(1-i/16), .2+.04*i) for i in range(15)]
def susku(n):                                        # makas müziği de keser; kuzgundan sonra ve "bir dakika"da gerçek sessizlik
    tg = np.arange(0, n/SR+.01, .005); g = np.ones(len(tg))
    def kes(a, b, dip=0., ini=.03, cik=.3):
        nonlocal g; g = np.minimum(g, np.interp(tg, [a, a+ini, b, b+cik], [1, dip, dip, 1], left=1, right=1))
    for k in C_['KESLER']: kes(k+1.15, k+1.35, .25, .1, .2)
    kes(S('B19')-.35, P('B6')-.05, .30, .6, .2); kes(C_['tBuz'], S('F16')-.3, 0., .012, .4); kes(Se('G18')+.35, S('G19')-.2, .12, .5, .4); kes(C_['tKoy']+1.6, S('H05')-.5, .10, .8, .3); g *= np.interp(tg, [DUR-2.0, DUR-.05], [1, 0], left=1, right=0); return tg, g
motor.master_gain = susku; SECTIONS = [b_acilis, b0, b1, b2, b3, b4, b5, b6, b7]
if __name__ == '__main__':
    for f in SECTIONS: t = time.time(); f(); print(f'{f.__name__} {time.time()-t:.1f}', end=' · ', flush=True)
    if MISSING: print('YOK', MISSING)
    mix, _ = mixdown(); write_wav(OUT, mix); print('tamam', len(mix)/SR)
