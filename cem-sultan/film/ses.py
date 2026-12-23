"""Pilotun müziği ve efektleri (numpy sentezi, örnek ses yok). python ses.py CIKTI.wav"""
import sys, wave; from motor import C, CE, A, np; from scipy.signal import butter, sosfilt, fftconvolve; import pilot as PL_
SR = 48000; SON = PL_.SON; N = int(SON*SR); L = np.zeros((2, N+SR*4)); FX = np.zeros((2, N+SR*4)); r = np.random.default_rng(1482)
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
t1 = np.arange(N+SR*4)/SR
# ── pes tel: bütün parça boyunca re; harita yırtılırken susar ──
ped = sum(a*np.sin(2*np.pi*hz(m)*t1*(1+d)+p) for m, a, d, p in ((38, 1, 0, 0), (38, .7, .0021, 1), (45, .42, .0011, 2), (50, .22, -.0013, 3), (26, .8, 0, 1))); ped *= (.8+.2*np.sin(2*np.pi*.11*t1)); ty = A('B08@senin')-.05
zar = np.interp(t1, [0, .4, PL_.t2, PL_.t3, PL_.t4, PL_.t5, PL_.t6, PL_.t8, ty-.05, ty+.02, ty+.7, PL_.t10+1, A('B10@olmaz'), SON-.3, SON+1.6], [.5, 1, 1.1, .7, .95, .7, .8, .7, .75, .1, .15, .8, 1.1, .8, 0]); L += ped*zar*.055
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
# ── oda ──
n = int(1.9*SR); ir = np.stack([lp(r.normal(0, 1, n), 4200, 1)*np.exp(-np.arange(n)/SR*3.6) for _ in 'ab']); ir /= np.sqrt((ir**2).sum(1, keepdims=True)); Q = L+FX*.8; yk = np.stack([fftconvolve(hp(Q[i], 160), ir[i])[:Q.shape[1]] for i in (0, 1)]); Y = (L+FX*.8+yk*.24)[:, :N]; Y *= np.interp(np.arange(N)/SR, [0, .02, SON-.5, SON], [0, 1, 1, .0]); g = .115/np.sqrt((Y**2).mean()); Y = np.tanh(Y*g*1.15)/1.15; Y *= min(1, .85/np.abs(Y).max()); print('L', np.sqrt((L**2).mean()), 'FX', np.sqrt((FX**2).mean()))
with wave.open(sys.argv[1], 'wb') as w: w.setnchannels(2); w.setsampwidth(2); w.setframerate(SR); w.writeframes((Y.T*32767).astype(np.int16).tobytes())
print('sn', N/SR, [round(float(20*np.log10(np.sqrt((Y[:, int(a*SR):int(a*SR)+SR*5]**2).mean())+1e-6)), 1) for a in range(0, int(SON)-4, 5)])
