"""Bütün filmin müziği ve efektleri (numpy sentezi, örnek ses yok). python ses.py CIKTI.wav"""
import sys, wave; from motor import C, CE, A, np; from scipy.signal import butter, sosfilt, fftconvolve; import film as FLM, pilot as PL_, bc as B_, de as D_, fgh as F_
SR = 48000; P1 = PL_.SON; SON = 653.39; N = int(SON*SR); L = np.zeros((2, N+SR*4), np.float32); FX = np.zeros((2, N+SR*4), np.float32); r = np.random.default_rng(1482)
hz = lambda m: 440*2**((m-69)/12)
def ekle(B, x, t, g=1., pan=0.): i = int(t*SR); a = np.array((np.cos((pan+1)*np.pi/4), np.sin((pan+1)*np.pi/4)))*1.41; n = min(len(x), B.shape[1]-i); (i >= 0 and n > 0) and B.__setitem__((slice(None), slice(i, i+n)), B[:, i:i+n]+a[:, None]*x[:n]*g)
def bp(x, a, b, o=2): return sosfilt(butter(o, [a, b], 'band', fs=SR, output='sos'), x)
def lp(x, a, o=2): return sosfilt(butter(o, a, 'low', fs=SR, output='sos'), x)
def hp(x, a, o=2): return sosfilt(butter(o, a, 'high', fs=SR, output='sos'), x)
def tel(m, d=2.2, sert=.5):   # ud benzeri tel (Karplus-Strong)
    f = hz(m); P = SR/f; n = int(d*SR); p = int(P); b = lp(r.normal(0, 1, p), 1800+5200*sert, 1); b -= b.mean(); y = np.zeros(n); y[:p] = b; k = .5; g = .5**(1/(f*d*.42))
    for i in range(p, n, p): s = y[i-p:i]; m2 = min(p, n-i); y[i:i+m2] = (g*(.62*s+.38*np.roll(s, 1)))[:m2]
    y = np.interp(np.arange(n)*(p/P), np.arange(n), y); return y/np.abs(y).max()*np.minimum(1, np.arange(n)/60)*np.exp(-np.arange(n)/SR*.9)
def davul(f=72, d=.5, tok=.4): t = np.arange(int(d*SR))/SR; return np.sin(2*np.pi*(f*t+f*.35*(1-np.exp(-t*34))/34*3))*np.exp(-t*9)+tok*bp(r.normal(0, 1, len(t)), 500, 2600)*np.exp(-t*70)*.5
def para(g=1.):   # tek altın
    t = np.arange(int(.55*SR))/SR; f0 = r.uniform(3300, 4300); return g*sum(a*np.sin(2*np.pi*f0*k*t+r.uniform(0, 6))*np.exp(-t*q) for k, a, q in ((1, 1, 13), (1.52, .7, 17), (2.33, .55, 25), (2.94, .3, 34)))*.35+bp(r.normal(0, 1, len(t)), 5000, 12000)*np.exp(-t*240)*.6
def nefes(m, d, v=.02):   # ney
    t = np.arange(int(d*SR))/SR; f = hz(m)*(1+.006*np.sin(2*np.pi*5.1*t)*np.minimum(1, t/.7)-.03*np.exp(-t*14)); ph = 2*np.pi*np.cumsum(f)/SR; e = np.minimum(1, t/.16)*np.minimum(1, (d-t)/.3); return e*(np.sin(ph)+.34*np.sin(2*ph)+.12*np.sin(3*ph)+.5*bp(r.normal(0, 1, len(t)), hz(m)*.9, min(9000, hz(m)*3.2)))*.5
def hisir(d, a=900, b=6000): t = np.arange(int(d*SR))/SR; return bir(bp(r.normal(0, 1, len(t)), a, b)*np.sin(np.pi*t/d)**1.4*(1+.5*np.clip(lp(r.normal(0, 1, len(t)), 26)*20, -1, 1.5)))
bir = lambda x: x/np.abs(x).max()
def vur(d=1.4, f=46): t = np.arange(int(d*SR))/SR; return bir(np.sin(2*np.pi*f*t*(1+.6*np.exp(-t*22)))*np.exp(-t*3.6)+lp(r.normal(0, 1, len(t)), 240)*np.exp(-t*16)*2.2)
t1 = np.arange(N+SR*4, dtype=np.float64)/SR
# ── pes tel: bölüm bölüm kök ses; büyük anlarda susar ──
def pes(kok, t0, t1_, g=1., gir=1.5, cik=1.5):
    i0, i1 = int(max(0, t0-gir/2)*SR), int(min(SON+3, t1_+cik/2)*SR); t = t1[i0:i1]; q = sum(a*np.sin(2*np.pi*hz(kok+m)*t*(1+d)+p) for m, a, d, p in ((0, 1, 0, 0), (0, .7, .0021, 1), (7, .42, .0011, 2), (12, .22, -.0013, 3), (-12, .8, 0, 1))); q *= (.8+.2*np.sin(2*np.pi*.11*t))*np.clip((t-t[0])/gir, 0, 1)*np.clip((t[-1]-t)/cik, 0, 1); L[:, i0:i1] += (q*g*.055).astype(np.float32)
ty = A('B08@senin')-.05
z0 = [0, .4, PL_.t2, PL_.t3, PL_.t4, PL_.t5, PL_.t6, PL_.t8, ty-.05, ty+.02, ty+.7, PL_.t10+1, A('B10@olmaz'), P1, P1+2]; z1 = [.5, 1, 1.1, .7, .95, .7, .8, .7, .75, .1, .15, .8, 1.1, .8, 0]
i1 = int((P1+2)*SR); q = sum(a*np.sin(2*np.pi*hz(m)*t1[:i1]*(1+d)+p) for m, a, d, p in ((38, 1, 0, 0), (38, .7, .0021, 1), (45, .42, .0011, 2), (50, .22, -.0013, 3), (26, .8, 0, 1))); L[:, :i1] += (q*(.8+.2*np.sin(2*np.pi*.11*t1[:i1]))*np.interp(t1[:i1], z0, z1)*.055).astype(np.float32); SAH = CE('D10')+.2
for k, a, b, g in ((38, P1, B_.b13, .9), (43, B_.b13, B_.b16, .7), (38, B_.b16, A('B19@ben')-.4, .7), (36, A('B19@ben')-.4, C('B20')-.1, 1.), (38, B_.b21, B_.c1-.4, .9), (33, B_.c1, B_.c4, .7), (38, B_.c4, B_.c6, .6), (33, B_.c6, C('C07')-.1, .9), (31, B_.c8, B_.c11, .75), (33, B_.c11, B_.c15, .6), (38, B_.c15, D_.d1-.3, .9), (38, D_.d1, D_.d6, .7), (36, D_.d6, D_.d8, .9), (35, D_.d8, D_.d10, 1.), (26, D_.d10, SAH, 1.5), (36, D_.d11, D_.d13, .6), (38, D_.d14, D_.d17, .8), (31, D_.d17, D_.d20, .7), (38, D_.d20, D_.dson-.4, .9), (33, D_.e1, D_.e6, .6), (38, D_.e6, D_.e9, .8), (37, A('E09@söyledi'), D_.e12, .9), (33, D_.e13, D_.e16, .6), (31, D_.e17, D_.eson-.3, .8), (33, F_.f1, F_.f4, .6), (38, F_.f4, F_.f8, .6), (31, F_.f8, F_.f11-.3, .8), (33, F_.f11, F_.f14-.2, .45), (38, F_.f14, F_.f18, .7), (26, F_.f18, F_.f20, 1.3), (38, F_.f20, F_.f24, .5), (31, F_.f24, F_.f27-.2, .7), (38, F_.f27, F_.fson-.4, 1.1), (33, F_.g1, F_.g5, .8), (31, F_.g5, F_.g9, .7), (31, F_.g9, F_.g12, 1.), (36, F_.g12, F_.g14, .9), (26, F_.g14, A('G14@öldü')-.1, 1.2), (31, F_.g17, F_.g20, .8), (38, F_.g20, F_.h3, .6), (38, F_.h3, F_.h5, .8), (36, F_.h5, A('H07@allah')-.2, .9), (26, F_.h8, F_.h10-.3, 1.3), (38, F_.h10, F_.h13, 1.), (33, F_.h13, F_.h16, .8), (38, F_.h16, F_.h18, .8), (36, F_.h18, F_.h21, .9), (38, F_.h21, A('H22@ben')-.4, .7), (36, A('H22@ben')-.4, C('H23')-.4, 1.), (26, C('H23')+.9, SON-1, 1.4)): pes(k, a, b, g)
# ── ezgi: hicaz (re mi♭ fa# sol la si♭ do) ──
def dizi(t0, adim, notalar, g=.24, d=2.2, sert=.5, pan=-.2):
    for i, m in enumerate(notalar):
        if m: ekle(L, tel(m, d, sert), t0+i*adim+r.uniform(-.008, .008), g*r.uniform(.85, 1.1), pan)
dizi(.15, .62, [50, 0, 51, 54, 0, 55, 54, 51, 50, 0], .26); dizi(PL_.t2+.25, .82, [45, 0, 50, 0, 51, 0, 48, 0, 45, 0, 0, 0], .28, 3, .35)
ad = np.pi/4.3; k0 = PL_.t3+.12
for i in range(int((PL_.t4-k0)/ad)+1):   # katır yürüyüşü: davul ve nal
    T = k0+i*ad; ekle(L, davul(84 if i % 2 else 66, .4), T, .30 if i % 2 == 0 else .18); [ekle(FX, bp(r.normal(0, 1, 2600), 700, 2300)*np.exp(-np.arange(2600)/330.), T+q, .30, p) for q, p in ((.02, -.2), (.19, .1), (.37, -.1), (.52, .3))]
    if i % 2: ekle(FX, para(.18), T+.1, .5, .2)
dizi(k0, ad/2, [50, 57, 54, 57, 51, 57, 54, 55, 50, 57, 54, 57, 51, 58, 57, 54, 55, 54, 51, 50], .20, 1.4, .65); dizi(PL_.t4+.3, 1.24, [38, 0, 50, 51, 0, 45, 0, 44], .30, 3.4, .3)
dizi(PL_.t5+.1, .55, [50, 54, 55, 57, 0, 58, 57, 0], .24, 2, .55); dizi(PL_.t7+.1, .9, [50, 0, 45, 51, 0, 50], .26, 2.6, .4)
g0 = A('B03@iki')-.05; tk = A('B04@yakaladılar')
T = g0
while T < tk-.02: [ekle(FX, davul(110, .16, 1.2), T+q, .20*v, p) for q, v, p in ((0, .8, -.3), (.11, .7, .1), (.22, 1, .3))]; ekle(L, davul(64, .4), T, .20); T += .483
dizi(g0, .2415, [50, 51, 50, 54, 50, 51, 50, 55, 50, 51, 50, 54, 50, 51, 50, 57], .16, .8, .8)
for t0, m, d in ((PL_.t8+.5, 69, 1.5), (PL_.t8+2.1, 70, .8), (PL_.t8+2.95, 69, .7), (PL_.t8+3.7, 66, 2.0), (PL_.t10+.5, 62, 1.6), (PL_.t10+2.2, 63, 1.8)): ekle(L, nefes(m, d), t0, .085, .25)
# ── efekt ──
for i, (X, a, b) in enumerate(PL_.PAR):
    if a > 0:
        n = int((b-a)*24)
        for j in range(n): ekle(FX, para(), a+(b-a)*(j/n)+r.uniform(-.01, .01), .10+.05*r.random(), X/960-1+.1)
        ekle(FX, vur(.5, 70), b, .22, X/960-1); ekle(FX, para(), b, .32, X/960-1)
ekle(FX, hisir(.5, 1500, 7000), A('A03@öldürme')-.3, .30, .3); tt = np.arange(int(1.1*SR))/SR; ekle(FX, sum(np.sin(2*np.pi*f*tt)*np.exp(-tt*q) for f, q in ((2110, 4), (3340, 5), (5230, 7)))*np.minimum(1, tt/.03), A('A03@öldürme')-.1, .05, .2)
a4 = A('A04@para'); [ekle(FX, para(), a4+.1+1.3*(j/85)**.9+r.uniform(-.02, .02), .09+.09*r.random(), r.uniform(-.5, .5)) for j in range(85)]
ekle(FX, hisir(.6, 700, 5000), C('A08')+.08, .42); tm = A('A08@mühürlü'); ekle(FX, vur(1.0, 58), tm+.02, .42); ekle(FX, hisir(.16, 400, 2500), tm, .5); ekle(FX, hisir(.6, 200, 1900), PL_.t5-.62, .8); ekle(FX, vur(.6, 62), PL_.t5-.14, .34)
a = C('B02')-.05; [ekle(FX, para(), a+1.25*i/17+.22, .22+.01*i, i/9-1) for i in range(18)]; [ekle(FX, para(), PL_.t6-.3+i*.013, .10, i/9-1) for i in range(18)]
ekle(FX, vur(1.4, 44), tk, .75); ekle(FX, hisir(.5, 300, 2400), tk-.42, .4, .5); ekle(FX, hisir(.9, 1200, 7000), tk+.08, .22, .3); tc = A('B05@cem')-.12; ekle(FX, hisir(.6, 900, 7000), tc-.05, .45, .3); th = A('B05@bastırdı')+.05; ekle(FX, para(), th, .75); ekle(FX, vur(.5, 82), th, .3); [ekle(FX, para(), th+q, g) for q, g in ((.37, .3), (.74, .18), (1.05, .1))]
x = hisir(.75, 700, 9000); x *= 1+1.2*(r.random(len(x)//300+1).repeat(300)[:len(x)] > .55); ekle(FX, x, ty, .85); ekle(FX, vur(1.2, 40), ty+.1, .35)
to = A('B10@olmaz')+.2; ekle(FX, vur(2.2, 38), to, 1.0); [ekle(FX, para(), to+r.uniform(0, .35), .22, r.uniform(-.3, .3)) for _ in range(26)]; ekle(FX, bp(r.normal(0, 1, SR), 900, 3800)*np.exp(-np.arange(SR)/SR*22), to, .4)
# ══ 70. saniyeden sonrası ══
HZ = [50, 51, 54, 55, 57, 58, 60, 62]; Fr = F_
def yuru(t0, t1_, notalar=None, ad=np.pi/4.3, g=1., nal=True, altin=True, dav=True):
    k = 0; T = t0+.1
    while T < t1_-.1:
        dav and ekle(L, davul(84 if k % 2 else 66, .4), T, (.30 if k % 2 == 0 else .18)*g)
        if nal: [ekle(FX, bp(r.normal(0, 1, 2600), 700, 2300)*np.exp(-np.arange(2600)/330.), T+q, .26*g, p) for q, p in ((.02, -.2), (.19, .1), (.37, -.1), (.52, .3))]
        if altin and k % 2: ekle(FX, para(.18), T+.1, .5, .2)
        k += 1; T += ad
    notalar and dizi(t0+.1, ad/2, notalar[:int((t1_-t0)/ad*2)], .20*g, 1.4, .65)
def nalla(t0, t1_, g=.2, adim=.483):
    T = t0
    while T < t1_-.05: [ekle(FX, davul(110, .16, 1.2), T+q, g*v, p) for q, v, p in ((0, .8, -.3), (.11, .7, .1), (.22, 1, .3))]; ekle(L, davul(64, .4), T, g*.9); T += adim
def lavta(t0, t1_, akor, adim=.42, g=.13):   # Avrupa: yumuşak, kırık akor
    k = 0; T = t0+.15; D = [0, 2, 1, 3, 2, 1]
    while T < t1_-.4: h = akor[int((T-t0)/(adim*6)) % len(akor)]; ekle(L, tel(h[D[k % 6] % len(h)], 1.9, .22), T+r.uniform(-.01, .01), g*r.uniform(.8, 1.1)*(1.25 if k % 6 == 0 else 1), .25); k += 1; T += adim
Am, Dm, Gm, FM, CM, EM = [45, 52, 57, 60], [50, 57, 62, 65], [43, 50, 58, 62], [41, 53, 57, 60], [48, 55, 60, 64], [40, 52, 56, 59]
def ney(t0, L_, g=.085):
    for dt, m, d in L_: ekle(L, nefes(m, d), t0+dt, g, .25)
def kagit_s(t, g=.42, d=.5): ekle(FX, hisir(d, 700, 6500), t, g)
def muhur_s(t, g=.42): ekle(FX, vur(1.0, 58), t, g); ekle(FX, hisir(.16, 400, 2500), t-.02, g*1.1)
def yagmur(t0, t1_, n, g=.1): [ekle(FX, para(), t0+(t1_-t0)*(j+r.random())/n, g*r.uniform(.6, 1.2), r.uniform(-.6, .6)) for j in range(n)]
def kafes_s(t, X, sure=.45, g=1.): [ekle(FX, para(), t+sure*j/12, .10*g, X) for j in range(12)]; ekle(FX, vur(.6, 66), t+sure, .30*g, X); ekle(FX, para(), t+sure, .26*g, X)
def ruzgar(t0, t1_, g=.10): d = t1_-t0; n = int(d*SR); t = np.arange(n)/SR; ekle(FX, bir(bp(r.normal(0, 1, n), 180, 900))*(.6+.4*np.sin(2*np.pi*.23*t))*np.minimum(1, t/.8)*np.minimum(1, (d-t)/.8), t0, g)
def deniz_s(t0, t1_, g=.13): d = t1_-t0; n = int(d*SR); t = np.arange(n)/SR; ekle(FX, bir(bp(r.normal(0, 1, n), 250, 2600))*(.45+.55*np.sin(np.pi*t/3.4)**2)*np.minimum(1, t/.7)*np.minimum(1, (d-t)/.7), t0, g)
def can(t, f=196, g=.12): t_ = np.arange(int(4*SR))/SR; ekle(FX, sum(a*np.sin(2*np.pi*f*k*t_)*np.exp(-t_*q) for k, a, q in ((.5, .7, .7), (1, 1, 1.1), (1.19, .6, 1.5), (1.5, .4, 1.9), (2, .5, 2.4), (2.74, .25, 3.6)))*np.minimum(1, t_/.004), t, g)
def gicir(t, d=1.3, g=.2): n = int(d*SR); u = np.arange(n)/n; f = 90+60*np.sin(u*5)+r.normal(0, 1, n).cumsum()*.02; ekle(FX, bir(bp(np.sign(np.sin(2*np.pi*np.cumsum(f)/SR))*r.uniform(.6, 1, n), 380, 2400))*np.sin(np.pi*u)**.6, t, g)
def kalp(t0, n, ad=1.15, g=.42):
    for j in range(n): ekle(FX, vur(.5, 48), t0+j*ad, g); ekle(FX, vur(.5, 44), t0+j*ad+.27, g*.7)
kilic = lambda t, g=.30: (ekle(FX, hisir(.5, 1500, 7000), t-.1, g, .3), ekle(FX, sum(np.sin(2*np.pi*f*tt)*np.exp(-tt*q) for f, q in ((2110, 4), (3340, 5), (5230, 7)))*np.minimum(1, tt/.03), t+.1, g*.17, .2))
b = B_
# B
[kilic(b.b11+q, .24) for q in (.15, .8, 1.3)]; [ekle(FX, vur(.6, 60), b.b11+q, .4) for q in (.1, .55, .95, 1.4)]; ts = A('B11@kaçarken')-.12; nalla(ts, b.b12-.2); yagmur(A('B11@soyuldu')-.2, A('B11@soyuldu')+.7, 16, .14); kagit_s(A('B11@soyuldu')-.1, .4)
ruzgar(b.b12, b.b13+.3, .16); ney(b.b12+.6, [(0, 57, 1.8), (2.0, 58, 1.2), (3.3, 57, 1.9)]); kagit_s(A('B12@çıkarıp')-.3, .34, .8)
yuru(b.b13, A('B13@mısır')-.2, [50, 57, 54, 57, 51, 57, 54], altin=False); dizi(b.b13+1.9, .6, [55, 0, 58, 57, 55, 0], .22); dizi(b.b14+.4, 1.1, [50, 0, 51, 0], .26, 3.2, .3); ney(b.b14+2.2, [(0, 62, 2.2)], .06)
nalla(b.b15, b.b16-.2, .18, .45); kilic(A('B15@yine'), .22); dizi(b.b16+.1, .4, [50, 54, 55, 57, 58, 57, 55, 54], .2, 1.6); [kagit_s(b.b16+q, .22, .6) for q in (.35, 1.15, 1.95, 2.6)]
dizi(b.b17+.4, .8, [50, 0, 57, 0, 55, 54, 0], .24, 2.6); dizi(b.b19+.2, .62, [62, 0, 60, 58, 57, 0, 55], .20, 2.4, .35); kk = A('B19@ben')-.35; ekle(FX, hisir(1.8, 300, 3800), kk, .30); ney(kk+.5, [(0, 57, 1.5), (1.6, 55, 1.0), (2.6, 54, 1.6)], .075); ekle(FX, vur(2.2, 38), C('B20'), .75)
deniz_s(b.b21, b.b23, .16); nalla(b.b21, b.b21+1.5, .2); nalla(b.b22, b.b23, .11, .42); dizi(b.b21+.2, .5, [50, 51, 54, 51, 50, 0, 57, 55, 54, 51], .18, 1.6); kagit_s(A('B23@yazılmamıştı')-.3, .4, .7); ekle(FX, vur(.7, 60), A('B24@beş'), .3)
# C
deniz_s(b.c1-.4, b.c2+.2, .20); lavta(b.c1, b.c4, [Am, Dm, FM, EM]); [ekle(FX, vur(1.1, 50), A('C02@fatih')-.05+.75+i*.3, .34, -.2+.1*i) for i in range(6)]; kagit_s(A('C03@yazılı')-.45, .42); kagit_s(b.c4, .2); muhur_s(A('C04@diyordu'), .4)
deniz_s(b.c5, b.c6, .12); dizi(b.c5+.2, .8, [50, 0, 54, 55, 0], .22, 2.4); ekle(FX, hisir(.5, 900, 7000), b.c6-.05, .3); ekle(FX, vur(.8, 54), A('C06@binme'), .5); deniz_s(b.c7, b.c8+.3, .26); gicir(C('C07')+.5, 1.6, .10); ekle(FX, vur(1.2, 42), C('C07')+.5, .4)
lavta(b.c8, b.c11, [Gm, Dm, Gm, CM], .34, .15); ekle(FX, para(), A('C09@zehre')+.38, .16); kalp(A('C09@zehre')+.6, 2, 1.1, .22); [ekle(FX, bp(r.normal(0, 1, 5000), 1200, 5200)*np.exp(-np.arange(5000)/1400.), b.c10+2.4+j*.5, .16) for j in range(4)]
[ekle(FX, bir(bp(r.normal(0, 1, 9000), 2200, 8000))*np.sin(np.pi*np.arange(9000)/9000), b.c11+.5+j*.42, .055, .2) for j in range(6)]; lavta(b.c12, b.c15, [CM, FM, Am, EM], .30, .16); [ekle(FX, vur(1.6, 44), A('C12@toplarla')-.35+i*.17, .5, -.3+.15*i) for i in range(5)]; can(A('C12@sokaklara')-.2, 262, .07); can(A('C12@sokaklara')+.7, 330, .05); deniz_s(b.c13, b.c14, .2)
[ekle(FX, bp(r.normal(0, 1, 3000), 800, 2600)*np.exp(-np.arange(3000)/500.), T, .22) for T in (b.c14+.2, A('C14@fransa')-.1, A('C14@macaristan')+.1, A('C14@ülkesine')+.2)]; ekle(FX, vur(1.8, 40), b.c15+1.27, .9); dizi(b.c15+1.5, .8, [38, 0, 50, 0], .3, 3, .3)
# D
d = D_; can(C('D01')-.05, 147, .16); can(C('D01')+1.3, 147, .10); dizi(d.d2+.2, .7, [50, 0, 51, 54, 0, 55, 54], .2, 2.2, .4); gicir(A('D04@şövalyeler')-.1, .7, .06); yagmur(A('D04@kırk')-.2, A('D04@kırk')+1.6, 60, .11); ekle(FX, vur(.7, 60), A('D04@kırk')+1.6, .3)
dizi(d.d5+.2, .6, [50, 51, 50, 0, 45], .24, 2.6, .35); muhur_s(A('D06@mühürlü')-.1, .5); yuru(d.d7, d.d8, [50, 57, 54, 57, 51, 57, 54], altin=False); ekle(FX, bir(bp(r.normal(0, 1, 9000), 500, 4200))*np.exp(-np.arange(9000)/900.), A('D08@kırıyor')-.05, .60); ekle(FX, vur(.8, 50), A('D08@kırıyor')-.05, .45); dizi(d.d9+.3, 1.3, [62, 61], .12, 3, .2); kalp(d.d10+.2, 4, 1.18, .40); gicir(d.d13+.1, 1.5, .09)
ekle(FX, vur(3.0, 34), d.d14-.02, .0); [kafes_s(d.d14-.1+i*.08, -.8+.3*i, .8, .5) for i in range(4)]; muhur_s(A('D14@yeğenine')-.05, .5); dizi(d.d15+.2, .8, [50, 0, 51, 0, 54, 0], .22, 2.6, .35); deniz_s(A('D15@cem')-.25, d.d16, .16); deniz_s(A('D16@ona')-.25, d.d17, .16); yagmur(A('D16@ona'), d.d17-.2, 34, .07); ney(d.d16+.4, [(0, 57, 1.6), (1.8, 55, 1.4), (3.4, 54, 2.0)], .055)
dizi(d.d17+.3, 1.0, [50, 0], .22, 3, .3); ney(d.d18+.2, [(0, 62, 1.4), (1.5, 60, .9), (2.5, 58, 1.5), (4.1, 57, 2.4), (6.6, 55, 1.2), (7.8, 54, 1.6)], .085); [ekle(FX, bir(bp(r.normal(0, 1, 9000), 2200, 8000))*np.sin(np.pi*np.arange(9000)/9000), d.d18+.2+j*.4, .05, .2) for j in range(6)]; yagmur(A('D19@karun')-.5, A('D19@karun')+.5, 50, .10); gicir(A('D19@değişmezdim'), .8, .09); ekle(FX, vur(.9, 50), A('D19@değişmezdim')+.55, .4)
yuru(d.d20, d.d21, [50, 57, 54, 57, 51, 57]); gicir(A('D21@sandıkları')-.1, .7, .16); yagmur(A('D21@sandıkları')+.5, d.d22, 30, .12); yagmur(d.d22, d.d22+.8, 14, .08); muhur_s(A('D22@biliyordum')-.06, .30); kalp(d.d23+.3, 2, 1.2, .3)
# E
lavta(d.e1, d.e3, [Am, EM, FM, Dm], .44, .12); k = 0
[ekle(FX, bp(r.normal(0, 1, 2600), 300, 1500)*np.exp(-np.arange(2600)/330.), d.e2+.1+j*.314, .13, (-1)**j*.2) for j in range(15)]; ekle(FX, vur(1.4, 42), A('E02@birden')-.12, .7); ekle(FX, hisir(.4, 900, 7000), A('E02@birden')-.12, .4)
[ekle(FX, bp(r.normal(0, 1, 5000), 250, 1600)*np.exp(-np.arange(5000)/700.), d.e3+.15+j*.21, .40, (-1)**j*.25) for j in range(9)]; ruzgar(d.e4, d.e5, .14); ekle(FX, vur(.7, 52), A('E04@cem')+.7, .35); lavta(d.e5, d.e6, [Dm, Am], .5, .13)
ekle(FX, para(.5), d.e6+.35, .5); ekle(FX, para(.5), A('E06@kopyalattı')+.25, .6); dizi(d.e6+.2, .42, [45, 0, 50, 0, 51, 0, 50, 0, 45, 0, 50, 0, 53, 0], .18, 1.4, .5); ekle(FX, para(.5), d.e7-.4, .5)
k0 = d.e7+.1
for j in range(int((d.e8-k0)/.31)): ekle(L, davul(70 if j % 4 == 0 else 96, .25), k0+j*.31, .20 if j % 2 == 0 else .11)
dizi(k0, .31, [50, 0, 51, 50, 54, 0, 51, 0, 50, 0, 55, 54, 51, 0, 50, 0, 50, 57, 0, 55, 54, 0, 51, 0, 50, 51, 54, 55, 57, 0], .15, 1., .7); kilic(A('E07@adamları')+.35, .2); nalla(A('E07@hep')+2.0, d.e8, .15); [ekle(FX, para(.3), d.e9+.2+j*.55, .4) for j in range(3)]
ts = A('E09@söyledi')-.35; ekle(FX, vur(.6, 70), ts+.28, .5); ekle(FX, bir(bp(r.normal(0, 1, 60000), 300, 2600))*np.exp(-np.arange(60000)/14000.), ts+.26, .34); ruzgar(d.e10, d.e11, .10); [ekle(FX, bp(r.normal(0, 1, 2600), 500, 2100)*np.exp(-np.arange(2600)/300.), d.e11+.2+j*.21, .24) for j in range(9)]; [ekle(FX, bp(r.normal(0, 1, 2600), 400, 1800)*np.exp(-np.arange(2600)/300.), A('E11@sonra')+j*.25, .24) for j in range(8)]; ekle(FX, vur(1.8, 38), A('E12@öğrenildiğini') if any(q['id'] == 'E12' and q['w'].startswith('öğrenildiğini') for q in FLM.WORDS) else d.e12+1.5, .55)
yagmur(d.e13+.8, d.e14-.2, 60, .09); lavta(d.e13, d.e16, [Am, Dm, Gm, EM], .44, .12); ney(d.e14+.6, [(0, 57, 1.6), (1.7, 55, 1.4)], .06); gicir(A('E15@bir')-.1, 1.2, .08); yagmur(A('E15@yirmi')-.1, A('E15@yirmi')+1.7, 60, .11); ekle(FX, hisir(1.1, 200, 2200), d.e16+.5, .25)
yagmur(A('E17@ağabeyi')+.3, A('E17@annesi'), 40, .08); yagmur(A('E17@annesi'), A('E18@kasasına')-.3, 90, .09); dizi(d.e17+.2, .7, [50, 0, 51, 54, 0, 55, 54, 51, 0, 50], .20, 2, .4); ekle(FX, vur(1.0, 56), A('E18@kasasına')+.15, .75)
# F
f = F_; can(f.f1+.3, 196, .14); can(f.f1+2.0, 220, .08); lavta(f.f1+.3, f.f4, [Dm, CM, FM, Am], .36, .14); ekle(FX, vur(.7, 60), A('F02@kardinal')-.12, .45); yagmur(f.f3, f.f4-.3, 34, .06); [ekle(FX, vur(.5, 72), A('F04@diz')+.3+i*.1, .26, -.4+.2*i) for i in range(5)]; ekle(FX, vur(.6, 56), f.f5+.7, .3)
lavta(f.f6, f.f8, [Dm, Am, Gm, EM], .46, .12); [ekle(FX, bp(r.normal(0, 1, 3000), 400, 1900)*np.exp(-np.arange(3000)/360.), A('F06@yürüyüp')-.1+j*.36, .24) for j in range(4)]; ney(f.f8+1.2, [(0, 62, 1.4), (1.6, 60, 1.2), (3.0, 58, 1.0), (4.2, 57, 2.2), (6.7, 55, 1.6)], .075); ekle(FX, para(.2), A('F08@ağladı')+1.2, .5); gicir(A('F10@bırakmadı')-.15, .45, .2); ekle(FX, vur(1.6, 44), A('F10@bırakmadı')+.27, .9)
dizi(f.f11+.2, .5, [57, 0, 55, 57, 60, 0, 57, 0, 55, 0, 53, 55, 57, 0, 0, 57, 0, 55, 53, 0], .15, 1.1, .6); [ekle(FX, vur(.6, 58), f.f13+.1+j*.375, .4) for j in range(4)]; tb = A('F13@günde')-.25; [ekle(FX, para(.4), tb+.25+i*.17, .4, -.5+.25*i) for i in range(5)]; [ekle(FX, vur(.4, 80), C('F13')+2.5+i*.13, .22, -.5+.25*i) for i in range(5)]
yuru(f.f14, A('F15@üç')-.3, [50, 57, 54, 57, 51, 57, 54, 55, 50, 57, 54, 57]); [kafes_s(A('F15@üç')-.1+i*.35, -.5+.5*i, .5, .9) for i in range(3)]; ekle(FX, vur(1.0, 56), A('F16@ama')+.45, .7); gicir(A('F16@ama')+.1, .4, .1); dizi(f.f16+1, .7, [45, 0, 46, 0, 45, 0], .22, 2, .4)
gicir(A('F18@açıldı')-.25, 1.6, .34); ekle(FX, vur(2.4, 38), A('F18@açıldı')-.2, .5); dizi(f.f19+.5, .95, [50, 51, 54, 0, 57], .22, 3.2, .35); ney(f.f20+.2, [(0, 62, 1.6)], .06); [ekle(FX, vur(.5, 66), f.f21+.25+(A('F21@mektubunu')-.6-f.f21-.35)/3*(j+.5), .36) for j in range(3)]; dizi(f.f21+.1, .45, [50, 0, 51, 0, 50, 0, 54, 0, 51, 0, 50, 0, 55, 0, 54, 0, 51, 0, 50, 0], .15, 1.2, .55); kagit_s(A('F21@mektubunu')-.4, .3)
[ekle(FX, bir(bp(r.normal(0, 1, 15000), 900, 4200))*np.sin(np.pi*np.arange(15000)/15000)**2, T0+j*.604, .085) for T0, n in ((A('F21@uzatmadan'), 5), (f.f22+.2, 3)) for j in range(n)]; dizi(f.f24+.2, .8, [50, 0, 55, 54, 0, 51, 50], .18, 2.2, .4); gicir(f.f26+.4, .5, .13); yagmur(f.f26+.6, f.f26+1.6, 26, .12)
ta = A('F27@altının')-.3; [kafes_s(ta+a, x, .8, .9) for a, x in ((0, -.9), (.22, -.6), (.5, -.3), (.62, .3), (.3, .5), (.1, .9))]; tb = A('F28@biterdi')-.35; [ekle(FX, para(), tb+r.uniform(0, .6), .20, r.uniform(-.8, .8)) for _ in range(70)]; ekle(FX, vur(1.4, 42), tb+.45, .7); [kilic(A('F28@kaçarsa')-.2+q, .24) for q in (0, .6, 1.1)]; ekle(FX, vur(.8, 54), A('F28@kaçarsa')-.2, .5)
ti = A('F29@içeride')-.2; [kafes_s(a, x, .42, 1.) for a, x in ((f.f29+.1, -.9), (f.f29+.55, -.6), (A('F29@herkes')-.2, -.3), (ti, .3), (ti+.45, .5), (ti+.9, .9))]; ekle(FX, vur(2.6, 36), ti+1.32, .9); dizi(f.f27+.3, .7, [50, 0, 51, 54, 0, 55, 54, 51, 50, 0, 45, 0, 50, 51, 54, 0, 55], .22, 2.2, .5)
# G
ty_ = A('G01@soyuldu')-.15; nalla(f.g1, ty_-.1, .2); kilic(ty_-.3, .34); ekle(FX, vur(1.0, 46), ty_, .6); muhur_s(f.g2+.42, .4); kagit_s(f.g4-.05, .4); dizi(f.g4+.2, .9, [45, 0, 46, 0, 50, 0, 49], .22, 2.8, .35); yagmur(A('G04@üç')-.1, A('G04@üç')+1.4, 90, .13); ekle(FX, vur(.8, 54), A('G05@gerçekliği'), .4)
[ekle(FX, davul(62, .5, .9), f.g6+.1+j*.55, .52 if j % 2 == 0 else .30) for j in range(9)]; [ekle(FX, bp(r.normal(0, 1, 5000), 300, 1700)*np.exp(-np.arange(5000)/900.), f.g6+.15+j*.275, .20) for j in range(13)]; lavta(f.g7, f.g9, [Gm, Dm, EM], .4, .13); yagmur(A('G08@beş')-.1, A('G08@beş')+.9, 60, .12); dizi(f.g9+.4, 1.15, [50, 0, 49, 0, 46, 0, 45, 0], .24, 3.2, .3)
nalla(f.g12, f.g13-.6, .13, .62); ruzgar(f.g12, f.g14, .13); ney(f.g13+.6, [(0, 57, 1.8), (2.0, 55, 1.4), (3.5, 54, 1.8)], .065); kalp(f.g14+.3, 4, 1.28, .34); to = A('G14@öldü'); ekle(FX, hisir(.5, 600, 5200), to-.1, .30); can(to+.5, 98, .16)
dizi(f.g17+.3, 1.2, [50, 0, 51, 0], .20, 3.4, .25); ney(f.g17+1.2, [(0, 62, 1.5), (1.7, 60, 1.0), (2.8, 58, 1.2), (4.1, 57, 2.4)], .08); n = int((f.g20-f.g19)*SR); ekle(FX, bir(bp(r.normal(0, 1, n), 700, 6200))*(.7+.3*np.sin(np.arange(n)/SR*31))*np.minimum(1, np.arange(n)/4000)*np.minimum(1, (n-np.arange(n))/4000), f.g19, .10); tk = A('G20@sarığının')-.35; [ekle(FX, hisir(.85, 500, 5200), tk+k*.325, .24, (-1)**k*.4) for k in range(6)]; dizi(f.g20+.5, 1.4, [55, 54, 51, 50], .20, 3.6, .25)
# H
ney(f.h1+.8, [(0, 57, 1.6), (1.8, 58, 1.0), (2.9, 57, 1.4), (4.4, 55, 2.0)], .07); dizi(f.h3+.3, .8, [50, 0, 51, 0, 54, 51, 0, 50], .2, 2.4, .4); ta = A('H07@allah'); ekle(FX, vur(3.0, 34), ta-.05, .9); kalp(CE('H07')-1.6, 3, 1.3, .30); kalp(f.h9, 2, 1.25, .3); gicir(f.h10+.05, .9, .09); ekle(FX, vur(.9, 46), f.h10+.9, .5)
tb = A('H11@biter')-.2; [ekle(FX, para(), tb+r.uniform(0, .7), .20, r.uniform(-.8, .8)) for _ in range(80)]; ekle(FX, vur(1.6, 40), tb+.5, .7); tc = A('H12@bitmedi')-.12; [kafes_s(tc+a, x, .35, 1.1) for a, x in ((0, -.9), (.07, -.6), (.14, -.3), (.17, .3), (.08, .5), (.03, .9))]; lavta(f.h13, f.h14, [Am, EM, Dm, EM], .5, .12); ruzgar(f.h13, f.h14, .10); can(A('H13@yıllarca')+.2, 98, .09); can(A('H13@yıllarca')+1.7, 98, .09)
ts = A('H14@sekiz')-.1; [ekle(FX, vur(.35, 90), ts+j*.13, .36, -.6+.17*j) for j in range(8)]; dizi(f.h14+.2, .45, [38, 0, 38, 0, 39, 0, 38, 0], .25, 1.6, .4); deniz_s(f.h15, f.h17+.2, .24); [ekle(FX, davul(58, .6, .6), f.h15+.1+j*.52, .5) for j in range(6)]; gicir(f.h16+.5, 1.4, .08)
yuru(f.h17, f.h18, [50, 57, 54, 57, 51, 57, 54, 55, 50, 57, 54, 57, 51, 58, 57, 54, 55, 54], ad=np.pi/3.2, g=.9, altin=False); ekle(FX, vur(1.8, 40), A('H18@on'), .6); dizi(f.h18+1.2, .9, [50, 0, 45], .24, 3, .35); muhur_s(f.h19+.05, .28); yagmur(f.h19+.3, f.h19+1.6, 12, .08); yuru(f.h20, f.h21-.3, [50, 57, 54, 57, 51, 57, 54, 55, 54, 51, 50], altin=False)
kagit_s(f.h21+.1, .36, .8); ney(f.h21+1.0, [(0, 62, 1.6), (1.8, 60, 1.3)], .07); dizi(f.h22+.2, .62, [62, 0, 60, 58, 57, 0, 55], .20, 2.4, .35); kk = A('H22@ben')-.35; ekle(FX, hisir(1.8, 300, 3800), kk, .30); ney(kk+.5, [(0, 57, 1.5), (1.6, 55, 1.0), (2.6, 54, 1.6)], .075); ekle(FX, vur(2.6, 36), C('H23'), .9); tp = C('H23')-.08+2.35; ekle(FX, para(), tp+1.55, .55, .3); [ekle(FX, para(), tp+1.55+q, g, .3) for q, g in ((.42, .28), (.84, .16), (1.2, .10), (1.42, .07), (1.58, .05))]; dizi(tp+.3, 1.05, [62, 0, 61, 0, 57, 50], .15, 3.6, .2)
L[:, int((SAH+.5)*SR):int((D_.d11-.25)*SR)] *= .15
# ── oda ──
n = int(1.9*SR); ir = np.stack([lp(r.normal(0, 1, n), 4200, 1)*np.exp(-np.arange(n)/SR*3.6) for _ in 'ab']); ir /= np.sqrt((ir**2).sum(1, keepdims=True)); Q = L+FX*.8; yk = np.stack([fftconvolve(hp(Q[i], 160), ir[i])[:Q.shape[1]] for i in (0, 1)]); Y = (L+FX*.8+yk*.24)[:, :N].astype(np.float32); Y *= np.interp(np.arange(N)/SR, [0, .02, SON-1.6, SON-.1], [0, 1, 1, .0]); g = .115/np.sqrt((Y**2).mean()); Y = np.tanh(Y*g*1.15)/1.15; Y *= min(1, .85/np.abs(Y).max()); print('L', np.sqrt((L**2).mean()), 'FX', np.sqrt((FX**2).mean()))
with wave.open(sys.argv[1], 'wb') as w: w.setnchannels(2); w.setsampwidth(2); w.setframerate(SR); w.writeframes((Y.T*32767).astype(np.int16).tobytes())
print('sn', N/SR, [round(float(20*np.log10(np.sqrt((Y[:, int(a*SR):int(a*SR)+SR*5]**2).mean())+1e-6)), 1) for a in range(0, int(SON)-4, 10)])
