"""Filmin sazları; hepsi hesapla. Perdeler sent olarak, dügâh (re) 0: segâh 150 (tam ses değil, üçte ikisi), çargâh 294, nevâ 498, hüseynî 702, acem 792, gerdâniye 996, muhayyer 1200.
Ölümden sonra saba: 0 150 294 400 (nevâ iner). Ezgi özgün: üç kaşık, üç ses."""
from calgi2 import *
from scipy.signal import lfilter
from calgi import _son, _B
def pr(c): return 62+c/100.
KASIK = [(702, 1.5), (792, .5), (702, 1), (498, 1), (294, 1.5), (498, .5), (294, 1), (150, 1), (0, 1.5), (150, .5), (294, 1), (150, 1), (0, 4)]
CEVAP = [(996, 1.5), (1200, .5), (996, 1), (792, 1), (702, 2), (498, 1), (702, 1), (294, 1.5), (498, .5), (150, 1), (294, 1), (0, 4)]
SABA = [(400, 1.5), (294, .5), (400, 1), (150, 1), (294, 2), (150, 1), (0, 1), (150, 1.5), (294, .5), (150, 1), (-204, 1), (0, 4)]
def rast(E): return [({150: 204, 294: 386, 792: 906}.get(c, c), d) for c, d in E]            # aynı ezginin aydınlık hâli; gölge düşünce eski perdelerine iner
def tanbur(c, t, g=.2, p=0., s=3.6, y=.35, sert=.5, okt=-1):
    """Uzun saplı mızraplı saz: tel gecikme hattıyla; tele dokunuşun tıkırtısı, yanındaki açık telin inlemesi."""
    def f():
        q = hz(pr(c)+12*okt); m = int(s*SR); N = SR/q-.5; k = int(N); fr = N-k; r = np.random.default_rng(int(abs(c))+7); n = k+2; x = np.zeros(m); u = alcak(r.uniform(-1, 1, n), 2200+4200*sert, 1); j = max(2, int(n*.13)); u = u-np.roll(u, j); x[:n] = u*np.hanning(n)**.15
        R = .5**(1/(q*(1.05 if q < 200 else .8))); a = np.zeros(k+3); a[0] = 1; w = .5+.28*(1-sert); a[k] = -R*(1-fr)*(1-w*.5); a[k+1] = -R*(fr*(1-w*.5)+(1-fr)*w*.5); a[k+2] = -R*fr*w*.5; z = lfilter([1.], a, x); z = z/np.abs(z).max(); v = np.arange(m)/SR; z += .10*np.sin(2*np.pi*hz(pr(-1200))*v)*np.exp(-v*1.1)*(1-np.exp(-v*9)); h = bant(gur(int(.012*SR)), 900, 4200)*np.exp(-np.arange(int(.012*SR))/110); z[:len(h)] += .18*sert*h; return bant(z, 70, 7000, 1)*zarf(m, .001, .4)*.55
    koy(_son('tan', c, s, sert, okt, f=f), t+rg.normal(0, .006), g*rg.uniform(.9, 1.06), p, y)
def ney(E, t, q, g=.1, p=.1, y=.5, okt=0, nefes=1., son=.5, parlak=.62):
    """Bir solukta ney: E = [(sent, vuruş)], perdeler arası kayar; titreşim geç gelir, üfleyiş duyulur."""
    D = [d*q for _, d in E]; s = sum(D)+son; m = int(s*SR); u = np.arange(m)/SR; T = np.cumsum([0]+D); c = np.zeros(m); z = np.ones(m)
    for i, (k, _) in enumerate(E): c[int(T[i]*SR):] = k
    k = int(.055*SR); c = np.convolve(np.pad(c, (k, k), 'edge'), np.hanning(2*k+1)/np.hanning(2*k+1).sum(), 'valid')[:m]; vb = np.zeros(m)
    for i in range(len(E)): a = int(T[i]*SR); b = min(m, int((T[i+1]+(son if i == len(E)-1 else 0))*SR)); v = (np.arange(b-a)/SR); vb[a:b] = np.clip((v-.45)/.8, 0, 1)*min(1, D[i]/1.2); z[a:b] *= 1-.32*np.exp(-v/.045)*(i > 0)
    f = hz(62)*2**okt*2**(c/1200)*(1+.0058*vb*np.sin(2*np.pi*4.9*u+.6)+.0016*np.sin(2*np.pi*.9*u)); ph = 2*np.pi*np.cumsum(f)/SR; a = z*zarf(m, .11, min(.6, son+.15))*(1+.10*vb*np.sin(2*np.pi*4.9*u))*(.86+.14*np.sin(2*np.pi*u/max(1., s)*.5))
    x = np.sin(ph)+.52*np.sin(2*ph+.4)*(.7+.5*a)+.24*np.sin(3*ph+1.1)*a+.10*np.sin(4*ph+.3)*a+.05*np.sin(5*ph); n = gur(m); h = bant(n, 700, 2600, 1)*(.055+.03*np.sin(ph))+bant(n, 2600, 6500, 1)*.016*parlak; uf = np.exp(-u/.05)*.5; koy(alcak(x*a*.30+h*nefes*a*(1+uf*4), 6000*parlak), t, g, p, y)
def kemence(E, t, q, g=.08, p=-.2, y=.5, okt=0, son=.5):
    """Yaylı: pürüzlü, insana yakın; perdeler kayarak bağlanır."""
    D = [d*q for _, d in E]; s = sum(D)+son; m = int(s*SR); u = np.arange(m)/SR; T = np.cumsum([0]+D); c = np.zeros(m); vb = np.zeros(m); z = np.ones(m)
    for i, (k, _) in enumerate(E): a = int(T[i]*SR); b = m if i == len(E)-1 else int(T[i+1]*SR); c[a:] = k; v = np.arange(b-a)/SR; vb[a:b] = np.clip((v-.25)/.5, 0, 1); z[a:b] *= 1-.25*np.exp(-v/.06)*(i > 0)
    k = int(.07*SR); w = np.hanning(2*k+1); c = np.convolve(np.pad(c, (k, k), 'edge'), w/w.sum(), 'valid')[:m]; f = hz(62)*2**okt*2**(c/1200)*(1+.0062*vb*np.sin(2*np.pi*5.3*u)); ph = 2*np.pi*np.cumsum(f)/SR; x = np.zeros(m); F0 = hz(62)*2**okt*2**(np.mean([e[0] for e in E])/1200)
    for k_ in range(1, int(min(26, 6500/F0))): F = k_*F0; A = (np.exp(-((F-430)/190)**2)+.42*np.exp(-((F-1000)/330)**2)+.07*np.exp(-((F-2200)/500)**2)+.10)/k_**.95; x += A*np.sin(ph*k_+k_*k_*.7)
    x = x/np.sqrt((x*x).mean()+1e-9)*.16+bant(gur(m), 700, 2000, 1)*.005; koy(alcak(x, 2500)*z*zarf(m, .16, son+.1)*(.8+.2*np.sin(np.pi*np.clip(u/s, 0, 1))), t, g, p, y)
def mum_c(t, s, g=.03):
    """Mum çıtırtısı: seyrek, yumuşak; düzenli tıkırtıya benzemez."""
    q = t+.4
    while q < t+s: m = int(rg.uniform(.006, .016)*SR); ef(alcak(bant(gur(m), 700, 2600), 2200)*np.exp(-np.arange(m)/(m/3.5)), q, g*rg.uniform(.15, .7), rg.uniform(0, .5), .3); q += rg.exponential(1.1)+.12
def kudum(t, g=.2, vur='d', p=0., y=.4):
    """Küçük çift davul, yumuşak tokmak. d: düm, t: tek."""
    f0, d = (92, 7.) if vur == 'd' else (168, 13.); m = int(.8*SR); u = np.arange(m)/SR; ef((np.sin(2*np.pi*(f0+f0*.5*np.exp(-u*45))*u)+.35*np.sin(2*np.pi*f0*1.59*u)*np.exp(-u*9))*np.exp(-u*d)*.8+bant(gur(m), 200, 1100)*np.exp(-u*60)*.25, t, g*rg.uniform(.92, 1.05), p, y)
def bendir(t, g=.2, p=0., y=.5):
    """Geniş çerçeve davul: içindeki kiriş vızıldar."""
    m = int(1.5*SR); u = np.arange(m)/SR; x = np.sin(2*np.pi*(68+40*np.exp(-u*30))*u)*np.exp(-u*3.6)+.4*np.sin(2*np.pi*111*u)*np.exp(-u*6); ef((x+.10*bant(np.tanh(6*x)+.3*gur(m), 700, 3400)*np.exp(-u*5))*.8+bant(gur(m), 120, 900)*np.exp(-u*45)*.3, t, g*rg.uniform(.93, 1.05), p, y)
def dem(c, t, s, g=.05, p=0., y=.5, atak=1.5, birak=2.):
    """Dem: alttan tutulan ses. Kesintisiz uğultu değil, soluk alıp veren iki ses; pes olan kısık, telefonda duyulan sekizlisi önde."""
    q = t; i = 0
    while q < t+s-.5: d = min(5.6+1.1*(i % 3), t+s-q); w = .78 if i % 2 == 0 else 1.; yayli(pr(c)-12, q, d, g*.40*w, p-.2, min(atak, d*.45), birak, .55, y); yayli(pr(c), q+.35, d, g*.42*w, p+.25, min(atak, d*.45)*1.2, birak, .6, y); q += max(d-.7, .9); i += 1
def ezg(E, t, q, g=.2, a=0, b=99, **k):
    for c, d in E[a:b]: tanbur(c, t, g, **k); t += d*q
    return t
# ---- nesneler
def hali_s(t, g=.1, p=0.):
    """Halıya düşen küçük tahta: boğuk, kısa."""
    m = int(.25*SR); u = np.arange(m)/SR; ef((alcak(bant(gur(m), 120, 700), 620)*np.exp(-u*48)+.5*np.sin(2*np.pi*(170+60*np.exp(-u*60))*u)*np.exp(-u*40)+.10*np.sin(2*np.pi*640*u)*np.exp(-u*70)), t, g, p, .08)
def kasik_s(t, g=.16, p=0., tiz=1.):
    """Tahta kaşığın bakıra konması: kuru tahta, altında ince maden."""
    m = int(.9*SR); u = np.arange(m)/SR; ef(sum(w*np.sin(2*np.pi*f*tiz*u+i)*np.exp(-u*d) for i, (f, w, d) in enumerate(((620, .8, 46), (1180, .6, 62), (2050, .3, 90))))*.8+bant(gur(m), 700, 4200)*np.exp(-u*150)*.6+sum(w*np.sin(2*np.pi*f*u+i)*np.exp(-u*d) for i, (f, w, d) in enumerate(((418, .10, 5), (977, .07, 7), (1610, .04, 9)))), t, g, p, .4)
def kase_s(t, g=.12, p=0.):
    """Dolu çini kâsenin bakır siniye konması: tok bir vuruş, kısa bir çini tınısı, altında sininin inlemesi."""
    m = int(1.6*SR); u = np.arange(m)/SR; ef(.9*np.sin(2*np.pi*(150+40*np.exp(-u*60))*u)*np.exp(-u*30)+sum(w*np.sin(2*np.pi*f*u+i)*np.exp(-u*d) for i, (f, w, d) in enumerate(((742, .34, 22), (1490, .16, 30), (2310, .07, 40), (209, .16, 3.4), (331, .09, 4.2), (523, .05, 5.))))+bant(gur(m), 300, 2400)*np.exp(-u*120)*.5, t, g, p, .4)
def kir_s(t, g=.4, p=0.):
    """Kaşık kırılır: iki kısa çatırtı, lif sesi."""
    for dt, k in ((-.045, .35), (-.02, .5), (0, 1.)): m = int(.16*SR); u = np.arange(m)/SR; ef(alcak(bant(gur(m), 420, 3200)*np.exp(-u*110)+.55*np.sin(2*np.pi*610*u)*np.exp(-u*80)+.25*np.sin(2*np.pi*1180*u)*np.exp(-u*110), 2900), t+dt, g*k, p, .42)
def halka_s(t, s=1.1, g=.07, p=0.):
    """Perdenin halkaları: kumaş kayar, halkalar seker."""
    kumas(t, s, g, p)
    for i in range(int(s*13)): f = rg.uniform(1500, 2600); m = int(.08*SR); u = np.arange(m)/SR; ef(np.sin(2*np.pi*f*u)*np.exp(-u*55)*.4+np.sin(2*np.pi*f*1.6*u)*np.exp(-u*80)*.2, t+s*(i+rg.random())/(s*13), g*.35*np.sin(np.pi*(i+.5)/(s*13)), p+rg.uniform(-.2, .2), .3)
def oksap(t, g=.3, p=.3):
    """Ok çadır bezine saplanır: kısa bir hava, yumuşak bir bez tokluğu. Metal ve gövde titremesi yok."""
    m = int(.20*SR); u = np.linspace(0, 1, m); ef(alcak(bant(gur(m), 500, 1800, 1), 1800)*u**3, t-.20, g*.30, p-.2, .2); m = int(.5*SR); u = np.arange(m)/SR; a_ = 1-np.exp(-u/.004); ef((.55*alcak(bant(gur(m), 140, 800, 1), 900)*np.exp(-u*30)+.28*np.sin(2*np.pi*(118+30*np.exp(-u*50))*u)*np.exp(-u*30)+.12*bant(gur(m), 500, 1500, 1)*np.exp(-u*9)*(.5+.5*np.sin(2*np.pi*11*u)))*a_, t, g, p, .3)
# ---- üçüncü geçiş: kanun, dokuz vuruşlu oyun, annenin mırıltısı; kumaş ve adım yumuşadı
def kanun(c, t, g=.12, p=.15, s=2.2, y=.4, okt=0):
    """Her perdede üç tel, mızrap parlak: telli, çabuk söner."""
    def f():
        m = int(s*SR); u = np.arange(m)/SR; q = hz(pr(c)+12*okt); x = np.zeros(m)
        for j, dt in enumerate((-.0011, 0, .0013)): x += sum(np.sin(np.pi*n*.14)/n**.9*np.sin(2*np.pi*q*(1+dt)*n*(1+.00011*n*n)*u+j+.7*n)*np.exp(-u*(1.5+.85*n+q*.0012*n)) for n in range(1, int(min(16, 9000/q))))
        h = int(.01*SR); x[:h] += bant(gur(h), 1500, 6000)*np.exp(-np.arange(h)/90)*.25; return x/np.abs(x).max()*zarf(m, .001, .3)*.5
    koy(_son('kan', c, s, okt, f=f), t+rg.normal(0, .005), g*rg.uniform(.88, 1.08), p, y)
def kan(E, t, q, g=.12, a=0, b=99, **k):
    for c, d in E[a:b]: kanun(c, t, g, **k); t += d*q
    return t
def titrek(c, t, s, g=.06, p=.2, q=.085): [kanun(c, t+i*q, g*(.55+.45*np.sin(np.pi*(i+.5)/(s/q)))*(1 if i % 2 == 0 else .7), p, 1.2) for i in range(int(s/q))]
OYUN = [(0, 2), (204, 2), (386, 2), (498, 3), (702, 2), (498, 2), (386, 2), (702, 3), (906, 2), (702, 2), (498, 2), (386, 3), (498, 2), (386, 1), (204, 1), (386, 2), (0, 3)]
def aksak(t, n, q=.19, g=.05, p=.1):
    """Dokuz vuruş: 2+2+2+3."""
    for i in range(n): [kudum(t+(9*i+v)*q, g*w, k, p) for v, k, w in ((0, 'd', 1), (2, 't', .6), (4, 'd', .7), (6, 't', .7), (7, 't', .3), (8, 't', .45))]
    return t+9*n*q
def ninni(E, t, q, g=.06, p=-.1, y=.55, son=.9, okt=0):
    """Ağzı kapalı mırıltı; kadın sesi, yorgun, perdeler kayarak bağlanır. Söz yoktur."""
    D = [d*q for _, d in E]; s = sum(D)+son; m = int(s*SR); u = np.arange(m)/SR; T = np.cumsum([0]+D); c = np.zeros(m); vb = np.zeros(m); z = np.ones(m); r = np.random.default_rng(int(t*3)+5)
    for i, (k, _) in enumerate(E): a = int(T[i]*SR); b = m if i == len(E)-1 else int(T[i+1]*SR); c[a:] = k; v = np.arange(b-a)/SR; vb[a:b] = np.clip((v-.35)/.6, 0, 1); z[a:b] *= 1-.18*np.exp(-v/.09)*(i > 0)
    k = int(.10*SR); w = np.hanning(2*k+1); c = np.convolve(np.pad(c, (k, k), 'edge'), w/w.sum(), 'valid')[:m]; oy = np.interp(u, np.linspace(0, s, int(s*6)+4), r.normal(0, 5, int(s*6)+4)); f = hz(62)*2**okt*2**((c+oy)/1200)*(1+.0075*vb*np.sin(2*np.pi*4.7*u+.3)); ph = 2*np.pi*np.cumsum(f)/SR
    x = np.sin(ph)+.46*np.sin(2*ph+.5)+.17*np.sin(3*ph+1.2)+.06*np.sin(4*ph)+.03*np.sin(5*ph+.8); n = bant(gur(m), 300, 1500, 1)*(.045+.03*np.sin(ph)); koy(alcak((x*.30+n)*z*zarf(m, .22, son)*(.82+.18*np.sin(2*np.pi*.21*u+1)), 2600), t, g, p, y)
def kumas(t, s=.8, g=.05, p=0.):
    """Kumaş: dalga değil sürtünme. Hızlı girer, pütür pütür, kuru söner."""
    m = int(s*SR); u = np.linspace(0, 1, m); n = int(s*46)+4; k = np.interp(u, np.linspace(0, 1, n), rg.uniform(.15, 1, n)**1.8); k = np.convolve(k, np.ones(700)/700, 'same'); e = np.minimum(1, u/.12)*(1-u)**1.25; ef((bant(gur(m), 900, 4200, 1)*.75+bant(gur(m), 240, 800, 1)*.30*np.exp(-u*5))*k*e, t, g*.95, p, .10)
def adim_tas(t, g=.2, p=0., y=.35):
    """Halıda yumuşak taban."""
    m = int(.2*SR); u = np.arange(m)/SR; ef(alcak(bant(gur(m), 100, 700), 900)*np.exp(-u*38)*.9+.5*np.sin(2*np.pi*(64+20*np.exp(-u*40))*u)*np.exp(-u*26), t, g*.85, p, y)
def cirpi(t, s, g=.012):
    """Yaz gecesi, uzakta; kısık."""
    m = int(s*SR); u = np.arange(m)/SR; ef(alcak(np.sin(2*np.pi*3900*u)*np.convolve((np.sin(2*np.pi*27*u) > .2)*1., np.ones(160)/160, 'same')*(.5+.5*np.sin(2*np.pi*.31*u))*(np.sin(2*np.pi*1.3*u) > -.2), 4600)*zarf(m, 1.5, 1.5), t, g*.20, .7, .3)
# ---- dördüncü geçiş (on dördüncü metin): herkesin bir sesi var
def ud(c, t, g=.2, p=0., s=2.8, y=.38, okt=-1):
    """Kısa saplı, geniş karınlı saz: kiriş tel, tok ve sıcak. Gecenin sazı."""
    def f():
        q = hz(pr(c)+12*okt); m = int(s*SR); N = SR/q-.5; k = int(N); fr = N-k; r = np.random.default_rng(int(abs(c))+31); n = k+2; x = np.zeros(m); u = alcak(r.uniform(-1, 1, n), 1700, 2); j = max(2, int(n*.24)); u = u-.85*np.roll(u, j); x[:n] = u*np.hanning(n)**.2
        R = .5**(1/(q*.62)); w = .74; a = np.zeros(k+3); a[0] = 1; a[k] = -R*(1-fr)*(1-w*.5); a[k+1] = -R*(fr*(1-w*.5)+(1-fr)*w*.5); a[k+2] = -R*fr*w*.5; z = lfilter([1.], a, x); z = z/np.abs(z).max(); z = .55*z+sum(w_*bant(z, f_*.84, f_*1.18, 1) for f_, w_ in ((118, .9), (212, .8), (350, .55), (540, .3)))
        h = int(.018*SR); z[:h] += bant(gur(h), 350, 1500)*np.exp(-np.arange(h)/190)*.16; z = bant(z, 60, 4000, 1)*zarf(m, .002, .6); return z/np.abs(z).max()*.5
    koy(_son('ud', c, s, okt, f=f), t+rg.normal(0, .007), g*rg.uniform(.9, 1.07), p, y)
def udk(E, t, q, g=.13, a=0, b=99, **k):
    for c, d in E[a:b]: ud(c, t, g, **k); t += d*q
    return t
def dortnal(t, s, g=.05, p0=-.4, p1=.4, d=.44, e=None):
    """Dörtnala ulak: üç vuruş, bir soluk. Her tur biraz başka."""
    q = t
    while q < t+s: v = (q-t)/s; w = e(v) if e else np.sin(np.pi*np.clip(v*.94+.03, 0, 1))**.6; [nal_kar(q+dt+rg.uniform(-.012, .012), g*w*a, p0+(p1-p0)*v) for dt, a in ((0, .55), (.105, .8), (.205, 1.))]; q += d*rg.uniform(.95, 1.07)
def atyuru(t, s, g=.04, p0=0., p1=0., d=1.16, e=None):
    """Yürüyen at: dört ayak, hiçbiri öbürüyle aynı değil."""
    q = t
    while q < t+s-.2:
        v = (q-t)/s; w = e(v) if e else min(1., .4+v/.2, .35+(1-v)/.25); [nal_kar(q+dt*d+rg.uniform(-.045, .045), g*a*w*rg.uniform(.7, 1.1), p0+(p1-p0)*v) for dt, a in ((0, 1.), (.27, .55), (.57, .85), (.86, .5)) if q+dt*d < t+s]; q += d*rg.uniform(.93, 1.09)
def damla(t, g=.05, p=0.):
    """Mürekkep damlası: yuvarlak, ıslak, kısa."""
    m = int(.5*SR); u = np.arange(m)/SR; f = 430+260*np.exp(-u*55); ef(alcak(np.sin(2*np.pi*np.cumsum(f)/SR)*np.exp(-u*24)*(1-np.exp(-u/.004))+.25*np.sin(2*np.pi*205*u)*np.exp(-u*16), 1500), t, g, p, .6)
def sondur(t, g=.04, p=0.):
    """İki parmak fitili sıkar: kısacık bir hava."""
    m = int(.30*SR); u = np.arange(m)/SR; ef(alcak(bant(gur(m), 900, 3200, 1), 2600)*np.exp(-u*17)*(1-np.exp(-u/.006)), t, g, p, .3)
def yaprak_s(t, s=.34, g=.02, p=0.):
    """Defter yaprağı döner: önce hava, sonda kâğıdın yerine yatışı."""
    m = int(s*SR); u = np.linspace(0, 1, m); k = np.interp(u, np.linspace(0, 1, int(s*30)+4), rg.uniform(.3, 1, int(s*30)+4)); ef(alcak(bant(gur(m), 700, 3600, 1), 3200)*k*(np.sin(np.pi*u**.8)**1.4+.9*np.exp(-((u-.90)/.05)**2)), t, g, p, .22)
def uyq(E, t0, t1, a=0, b=99, lo=.5, hi=1.1): return float(np.clip((t1-t0)/sum(d for _, d in E[a:b]), lo, hi))                  # ezgi iki an arasına sığsın
__all__ = [n for n in globals() if not n.startswith('__')]
