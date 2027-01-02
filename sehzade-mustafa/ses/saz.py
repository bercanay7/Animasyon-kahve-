"""Filmin sazları; hepsi hesapla. Perdeler sent olarak, dügâh (re) 0: segâh 150 (tam ses değil, üçte ikisi), çargâh 294, nevâ 498, hüseynî 702, acem 792, gerdâniye 996, muhayyer 1200.
Ölümden sonra saba: 0 150 294 400 (nevâ iner). Ezgi özgün: üç kaşık, üç ses."""
from calgi2 import *
from scipy.signal import lfilter
from calgi import _son, _B
KK = [0.]
def kok(x=0.):
    """Karar perdesi (yarım ses). 0 = re: babasının sofrası. Mustafa uzaklaştıkça dörtlü dörtlü uzar: Manisa ve Ereğli sol (+5), Amasya do (-2), Bursa fa (+3)."""
    KK[0] = x
def pr(c): return 62+KK[0]+c/100.
KASIK = [(702, 1.5), (792, .5), (702, 1), (498, 1), (294, 1.5), (498, .5), (294, 1), (150, 1), (0, 1.5), (150, .5), (294, 1), (150, 1), (0, 4)]
CEVAP = [(996, 1.5), (1200, .5), (996, 1), (792, 1), (702, 2), (498, 1), (702, 1), (294, 1.5), (498, .5), (150, 1), (294, 1), (0, 4)]
SABA = [(400, 1.5), (294, .5), (400, 1), (150, 1), (294, 2), (150, 1), (0, 1), (150, 1.5), (294, .5), (150, 1), (-204, 1), (0, 4)]
def rast(E): return [({150: 204, 294: 386, 792: 906}.get(c, c), d) for c, d in E]            # aynı ezginin aydınlık hâli; gölge düşünce eski perdelerine iner
def tanbur(c, t, g=.2, p=0., s=3.6, y=.35, sert=.5, okt=-1):
    """Uzun saplı mızraplı saz: tel gecikme hattıyla; tele dokunuşun tıkırtısı. Uzun çınlatılınca çan sanılıyordu: yanındaki telin uğultusu kalktı, tel daha çabuk söner."""
    def f():
        q = hz(pr(c)+12*okt); m = int(s*SR); N = SR/q-.5; k = int(N); fr = N-k; r = np.random.default_rng(int(abs(c))+7); n = k+2; x = np.zeros(m); u = alcak(r.uniform(-1, 1, n), 2200+4200*sert, 1); j = max(2, int(n*.13)); u = u-np.roll(u, j); x[:n] = u*np.hanning(n)**.15
        R = .5**(1/(q*(.66 if q < 200 else .56))); a = np.zeros(k+3); a[0] = 1; w = .5+.28*(1-sert); a[k] = -R*(1-fr)*(1-w*.5); a[k+1] = -R*(fr*(1-w*.5)+(1-fr)*w*.5); a[k+2] = -R*fr*w*.5; z = lfilter([1.], a, x); z = z/np.abs(z).max(); v = np.arange(m)/SR; h = bant(gur(int(.012*SR)), 900, 4200)*np.exp(-np.arange(int(.012*SR))/110); z[:len(h)] += .18*sert*h; return bant(z, 70, 7000, 1)*zarf(m, .001, .4)*.55
    koy(_son('tan', c, s, sert, okt, KK[0], f=f), t+rg.normal(0, .006), g*rg.uniform(.9, 1.06), p, y)
def ney(E, t, q, g=.1, p=.1, y=.5, okt=0, nefes=1., son=.5, parlak=.62):
    """Bir solukta ney: E = [(sent, vuruş)], perdeler arası kayar; titreşim geç gelir, üfleyiş duyulur."""
    D = [d*q for _, d in E]; s = sum(D)+son; m = int(s*SR); u = np.arange(m)/SR; T = np.cumsum([0]+D); c = np.zeros(m); z = np.ones(m)
    for i, (k, _) in enumerate(E): c[int(T[i]*SR):] = k
    k = int(.055*SR); c = np.convolve(np.pad(c, (k, k), 'edge'), np.hanning(2*k+1)/np.hanning(2*k+1).sum(), 'valid')[:m]; vb = np.zeros(m)
    for i in range(len(E)): a = int(T[i]*SR); b = min(m, int((T[i+1]+(son if i == len(E)-1 else 0))*SR)); v = (np.arange(b-a)/SR); vb[a:b] = np.clip((v-.45)/.8, 0, 1)*min(1, D[i]/1.2); z[a:b] *= 1-.32*np.exp(-v/.045)*(i > 0)
    f = hz(pr(0))*2**okt*2**(c/1200)*(1+.0058*vb*np.sin(2*np.pi*4.9*u+.6)+.0016*np.sin(2*np.pi*.9*u)); ph = 2*np.pi*np.cumsum(f)/SR; a = z*zarf(m, .11, min(.6, son+.15))*(1+.10*vb*np.sin(2*np.pi*4.9*u))*(.86+.14*np.sin(2*np.pi*u/max(1., s)*.5))
    x = np.sin(ph)+.52*np.sin(2*ph+.4)*(.7+.5*a)+.24*np.sin(3*ph+1.1)*a+.10*np.sin(4*ph+.3)*a+.05*np.sin(5*ph); n = gur(m); h = bant(n, 700, 2600, 1)*(.055+.03*np.sin(ph))+bant(n, 2600, 6500, 1)*.016*parlak; uf = np.exp(-u/.05)*.5; koy(alcak(x*a*.30+h*nefes*a*(1+uf*4), 6000*parlak), t, g, p, y)
def kemence(E, t, q, g=.08, p=-.2, y=.5, okt=0, son=.5):
    """Yaylı: pürüzlü, insana yakın; perdeler kayarak bağlanır."""
    D = [d*q for _, d in E]; s = sum(D)+son; m = int(s*SR); u = np.arange(m)/SR; T = np.cumsum([0]+D); c = np.zeros(m); vb = np.zeros(m); z = np.ones(m)
    for i, (k, _) in enumerate(E): a = int(T[i]*SR); b = m if i == len(E)-1 else int(T[i+1]*SR); c[a:] = k; v = np.arange(b-a)/SR; vb[a:b] = np.clip((v-.25)/.5, 0, 1); z[a:b] *= 1-.25*np.exp(-v/.06)*(i > 0)
    k = int(.07*SR); w = np.hanning(2*k+1); c = np.convolve(np.pad(c, (k, k), 'edge'), w/w.sum(), 'valid')[:m]; f = hz(pr(0))*2**okt*2**(c/1200)*(1+.0062*vb*np.sin(2*np.pi*5.3*u)); ph = 2*np.pi*np.cumsum(f)/SR; x = np.zeros(m); F0 = hz(pr(0))*2**okt*2**(np.mean([e[0] for e in E])/1200)
    for k_ in range(1, int(min(26, 6500/F0))): F = k_*F0; A = (np.exp(-((F-430)/190)**2)+.42*np.exp(-((F-1000)/330)**2)+.07*np.exp(-((F-2200)/500)**2)+.10)/k_**.95; x += A*np.sin(ph*k_+k_*k_*.7)
    x = x/np.sqrt((x*x).mean()+1e-9)*.16+bant(gur(m), 700, 2000, 1)*.005; koy(alcak(x, 2500)*z*zarf(m, .16, son+.1)*(.8+.2*np.sin(np.pi*np.clip(u/s, 0, 1))), t, g, p, y)
def mum_c(t, s, g=.03):
    """Mum çıtırtısı: seyrek, yumuşak; düzenli tıkırtıya benzemez."""
    q = t+.4
    while q < t+s: m = int(rg.uniform(.006, .016)*SR); ef(alcak(bant(gur(m), 700, 2600), 2200)*np.exp(-np.arange(m)/(m/3.5)), q, g*rg.uniform(.15, .7), rg.uniform(0, .5), .3); q += rg.exponential(1.1)+.12
def kudum(t, g=.2, vur='d', p=0., y=.4):
    """Küçük çift davul, yumuşak tokmak. d: düm, t: tek."""
    f0, d = (92, 7.) if vur == 'd' else (168, 13.); m = int(.8*SR); u = np.arange(m)/SR; x = np.sin(2*np.pi*(f0+f0*.5*np.exp(-u*45))*u)+sum(w*np.sin(2*np.pi*f0*r*u*(1+.02*np.exp(-u*30))+r)*np.exp(-u*k) for r, w, k in ((1.59, .55, 6.), (2.14, .55, 9.), (2.65, .42, 12.), (3.4, .22, 18.))); ef(x*np.exp(-u*d)*.62+alcak(bant(gur(m), 220, 1500, 1), 1600)*np.exp(-u*58)*.34, t, g*rg.uniform(.92, 1.05)*1.25, p, y)
def bendir(t, g=.2, p=0., y=.5):
    """Geniş çerçeve davul: içindeki kiriş vızıldar."""
    m = int(1.5*SR); u = np.arange(m)/SR; x = np.sin(2*np.pi*(68+40*np.exp(-u*30))*u)*np.exp(-u*3.6)+.4*np.sin(2*np.pi*111*u)*np.exp(-u*6); ef((x+.10*bant(np.tanh(6*x)+.3*gur(m), 700, 3400)*np.exp(-u*5))*.8+bant(gur(m), 120, 900)*np.exp(-u*45)*.3, t, g*rg.uniform(.93, 1.05), p, y)
def dem(c, t, s, g=.05, p=0., y=.5, atak=1.5, birak=2.):
    """Dem: alttan tutulan ses. Kesintisiz uğultu değil, soluk alıp veren iki ses; pes olan kısık, telefonda duyulan sekizlisi önde."""
    q = t; i = 0
    while q < t+s-.5: d = min(5.6+1.1*(i % 3), t+s-q); w = .78 if i % 2 == 0 else 1.; yayli(pr(c)-12, q, d, g*.40*w, p-.2, min(atak, d*.45), birak, .55, y); yayli(pr(c), q+.35, d, g*.42*w, p+.25, min(atak, d*.45)*1.2, birak, .6, y); q += max(d-.7, .9); i += 1
def ezg(E, t, q, g=.2, a=0, b=99, s=None, **k):
    """Ezgi tek telde: yeni perdeye basılınca eskisi susar; yalnız son ses çınlar."""
    L = E[a:b]
    for i, (c, d) in enumerate(L): tanbur(c, t, g, s=s or (3.6 if i == len(L)-1 else round(d*q+.42, 2)), **k); t += d*q
    return t
# ---- nesneler
def hali_s(t, g=.1, p=0.):
    """Halıya düşen küçük tahta: boğuk, kısa."""
    m = int(.25*SR); u = np.arange(m)/SR; ef((alcak(bant(gur(m), 120, 700), 620)*np.exp(-u*48)+.5*np.sin(2*np.pi*(170+60*np.exp(-u*60))*u)*np.exp(-u*40)+.34*np.sin(2*np.pi*452*u)*np.exp(-u*52)+.24*np.sin(2*np.pi*760*u)*np.exp(-u*70)), t, g, p, .08)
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
def kanun(c, t, g=.12, p=.15, s=2.2, y=.4, okt=0, yum=0.):
    """Her perdede üç tel, mızrap parlak: telli, çabuk söner. yum: mızrabın yumuşaklığı (sözün altındaki doku)."""
    def f():
        m = int(s*SR); u = np.arange(m)/SR; q = hz(pr(c)+12*okt); x = np.zeros(m)
        for j, dt in enumerate((-.0011, 0, .0013)): x += sum(np.sin(np.pi*n*.14)/n**(.9+yum)*np.sin(2*np.pi*q*(1+dt)*n*(1+.00011*n*n)*u+j+.7*n)*np.exp(-u*(1.5+.85*n+q*.0012*n)) for n in range(1, int(min(16, 9000/q))))
        h = int(.01*SR); x[:h] += bant(gur(h), 1500, 6000)*np.exp(-np.arange(h)/90)*.25*max(.2, 1-1.8*yum); return x/np.abs(x).max()*zarf(m, .001, .3)*.5
    koy(_son('kan', c, s, okt, yum, KK[0], f=f), t+rg.normal(0, .005), g*2.8*rg.uniform(.88, 1.08), p, y)
def kan(E, t, q, g=.12, a=0, b=99, **k):
    for c, d in E[a:b]: kanun(c, t, g, **k); t += d*q
    return t
def titrek(c, t, s, g=.06, p=.2, q=.085): [kanun(c, t+i*q, g*(.55+.45*np.sin(np.pi*(i+.5)/(s/q)))*(1 if i % 2 == 0 else .7), p, 1.2) for i in range(int(s/q))]
OYUN = [(0, 2), (204, 2), (386, 2), (498, 3), (702, 2), (498, 2), (386, 2), (702, 3), (906, 2), (702, 2), (498, 2), (386, 3), (498, 2), (386, 1), (204, 1), (386, 2), (0, 3)]
def aksak(t, n, q=.19, g=.05, p=.1):
    """Dokuz vuruş: 2+2+2+3."""
    for i in range(n): [kudum(t+(9*i+v)*q, g*w, k, p) for v, k, w in ((0, 'd', 1), (2, 't', .6), (4, 'd', .7), (6, 't', .7), (7, 't', .3), (8, 't', .45))]
    return t+9*n*q
def mirilti(E, t, q, g=.06, p=-.1, y=.55, son=.9, okt=0):
    """Ağzı kapalı mırıltının ilk hâli: yumuşak ve yankılı. Torunla sofrada iki kör dinlemede de bu seçildi, orada bu kaldı."""
    D = [d*q for _, d in E]; s = sum(D)+son; m = int(s*SR); u = np.arange(m)/SR; T = np.cumsum([0]+D); c = np.zeros(m); vb = np.zeros(m); z = np.ones(m); r = np.random.default_rng(int(t*3)+5)
    for i, (k, _) in enumerate(E): a = int(T[i]*SR); b = m if i == len(E)-1 else int(T[i+1]*SR); c[a:] = k; v = np.arange(b-a)/SR; vb[a:b] = np.clip((v-.35)/.6, 0, 1); z[a:b] *= 1-.18*np.exp(-v/.09)*(i > 0)
    k = int(.10*SR); w = np.hanning(2*k+1); c = np.convolve(np.pad(c, (k, k), 'edge'), w/w.sum(), 'valid')[:m]; oy = np.interp(u, np.linspace(0, s, int(s*6)+4), r.normal(0, 5, int(s*6)+4)); f = hz(pr(0))*2**okt*2**((c+oy)/1200)*(1+.0075*vb*np.sin(2*np.pi*4.7*u+.3)); ph = 2*np.pi*np.cumsum(f)/SR
    x = np.sin(ph)+.34*np.sin(2*ph+.5)+.09*np.sin(3*ph+1.2)+.025*np.sin(4*ph); n = bant(gur(m), 300, 1100, 1)*(.040+.03*np.sin(ph)); koy(alcak((x*.30+n)*z*zarf(m, .22, son)*(.82+.18*np.sin(2*np.pi*.21*u+1)), 1700), t, g*1.05, p, y*.62)
def kumas(t, s=.8, g=.05, p=0.):
    """Kumaş: dalga değil sürtünme. Hızlı girer, pütür pütür, kuru söner."""
    m = int(s*SR); u = np.linspace(0, 1, m); n = int(s*46)+4; k = np.interp(u, np.linspace(0, 1, n), rg.uniform(.15, 1, n)**1.8); k = np.convolve(k, np.ones(700)/700, 'same'); e = np.minimum(1, u/.12)*(1-u)**1.25; ef((bant(gur(m), 900, 4200, 1)*.75+bant(gur(m), 240, 800, 1)*.30*np.exp(-u*5))*k*e, t, g*.95, p, .10)
def adim_tas(t, g=.2, p=0., y=.35):
    """Halıda yumuşak taban."""
    m = int(.2*SR); u = np.arange(m)/SR; ef(alcak(bant(gur(m), 100, 700), 900)*np.exp(-u*38)*.9+.5*np.sin(2*np.pi*(64+20*np.exp(-u*40))*u)*np.exp(-u*26), t, g*.85, p, y)
# ---- dördüncü geçiş (on dördüncü metin): herkesin bir sesi var
def ud(c, t, g=.2, p=0., s=2.8, y=.38, okt=-1):
    """Kısa saplı, geniş karınlı saz: kiriş tel, tok ve sıcak. Gecenin sazı."""
    def f():
        q = hz(pr(c)+12*okt); m = int(s*SR); N = SR/q-.5; k = int(N); fr = N-k; r = np.random.default_rng(int(abs(c))+31); n = k+2; x = np.zeros(m); u = alcak(r.uniform(-1, 1, n), 1700, 2); j = max(2, int(n*.24)); u = u-.85*np.roll(u, j); x[:n] = u*np.hanning(n)**.2
        R = .5**(1/(q*.62)); w = .74; a = np.zeros(k+3); a[0] = 1; a[k] = -R*(1-fr)*(1-w*.5); a[k+1] = -R*(fr*(1-w*.5)+(1-fr)*w*.5); a[k+2] = -R*fr*w*.5; z = lfilter([1.], a, x); z = z/np.abs(z).max(); z = .55*z+sum(w_*bant(z, f_*.84, f_*1.18, 1) for f_, w_ in ((118, .9), (212, .8), (350, .55), (540, .3)))
        h = int(.018*SR); z[:h] += bant(gur(h), 350, 1500)*np.exp(-np.arange(h)/190)*.16; z = bant(z, 60, 4000, 1)*zarf(m, .002, .6); return z/np.abs(z).max()*.5
    koy(_son('ud', c, s, okt, KK[0], f=f), t+rg.normal(0, .007), g*.84*rg.uniform(.9, 1.07), p, y)
def udk(E, t, q, g=.13, a=0, b=99, s=None, **k):
    L = E[a:b]
    for i, (c, d) in enumerate(L): ud(c, t, g, s=s or (2.8 if i == len(L)-1 else round(d*q+.55, 2)), **k); t += d*q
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
# ---- beşinci geçiş (gerçek sesin saati): yürüyen yaylılar, sofranın dokusu, ulağın mızrabı; doğa yumuşadı
def yatak(A, t, q, g=.026, son=1.6, atak=.7, e=None, p=.5, parlak=.75, bag=.30):
    """Yürüyen yaylılar. A = [((pes, .., tiz) sent, vuruş)]; değişmeyen ses kesilmeden sürer. e(0..1): bütünün soluğu."""
    T = [t]; [T.append(T[-1]+d*q) for _, d in A]; n = len(A[0][0]); B = max(.1, T[-1]-t)
    for v in range(n):
        i = 0
        while i < len(A):
            j = i
            while j+1 < len(A) and A[j+1][0][v] == A[i][0][v]: j += 1
            w = .5*(e((T[i]-t)/B)+e((T[j+1]-t)/B)) if e else 1.; yayli(pr(A[i][0][v]), T[i]-(.08 if i else 0), T[j+1]-T[i], g*w*(1.2 if v == 0 else .85), -p+2*p*v/max(1, n-1), atak if i == 0 else bag, son if j+1 == len(A) else bag+.15, parlak); i = j+1
    return T[-1]
# CEVAP'ın altında basamak basamak inen bas: do si la sol fa# mi la, sonra re. Re yalnız filmin sonunda gelir
CEV = [((-1404, -702, 204, 498), 3), ((-1494, -702, 0, 498), 1), ((-1698, -814, 0, 386), 2), ((-1902, -702, 0, 498), 2), ((-2014, -498, 0, 386), 2), ((-2196, -702, -294, 204), 1), ((-1698, -498, -294, 204), 1), ((-2400, -498, 0, 386), 4)]
CEV_K = [((-204, 204, 498, 996), 3), ((-294, 0, 498, 906), 1), ((-498, 0, 386, 702), 2), ((-702, 0, 498, 906), 2), ((-814, 0, 386, 702), 2), ((-702, -294, 204, 498), 1), ((-498, 204, 702, 906), 1)]                     # aynı yürüyüşün kanundaki akışı
SONVUR = dict(D='G', F='A', h='A')                                                       # ezginin dördüncü vuruşunda doku da onunla döner
AKOR = dict(D=(0, 386, 702, 1200), F=(-814, 0, 386, 702), h=(-294, 0, 386, 702), G=(-702, 0, 498, 906), A=(-498, 204, 498, 702), m=(0, 294, 702, 996), b=(-204, 294, 498, 996))
def sofra_(t, q, n, g=.050, akis='DFhD', p=-.2, e=None, okt=0, s=1.9, v0=0, y=.4, yum=.35):
    """Sofranın dokusu: kanunda akan sekizlikler. Çocuk mutluyken akar, yemediğinde durur. n: vuruş."""
    for i in range(int(round(n*2))): j = i+2*v0; k = akis[(j//8) % len(akis)]; c = AKOR[SONVUR.get(k, k) if j % 8 > 5 else k][(0, 2, 1, 2, 3, 2, 1, 3)[j % 8]]; kanun(c, t+i*q*.5, g*(1. if j % 8 == 0 else .72 if j % 2 == 0 else .55)*(e(i/max(1, 2*n)) if e else 1.), p+.10*((j % 4)-1.5), s, y, okt, yum)
    return t+n*q
def akan_(A, t, q, n, g=.05, p=-.2, e=None, okt=0, y=.4, yum=.35):
    """Aynı akış, verilen uyguların üstünde. A = [((dört ses), vuruş)], n: vuruş."""
    i = 0
    for C, d in A:
        for j in range(int(d*2)):
            if i >= n*2: return
            kanun(C[(0, 2, 1, 2, 3, 2)[j % 6]], t+i*q*.5, g*(1. if j == 0 else .70 if j % 2 == 0 else .55)*(e(i/max(1, 2*n)) if e else 1.), p+.10*((j % 4)-1.5), round((d-j*.5)*q+.25, 2), y, okt, yum); i += 1
def ulak_(t, s, g=.05, p=.2, E=(0, 0, 0, -204), d=.44, e=None):
    """Ulağın mızrabı: dörtnalın ayaklarıyla aynı anda, pes telde koşar."""
    q = t; i = 0
    while q < t+s-.1: w = e((q-t)/s) if e else 1.; [ud(E[i % len(E)], q+dt, g*a*w, p, 1.1, .2, -2) for dt, a in ((0, .55), (.105, .65), (.205, 1.))]; q += d; i += 1
def titrer(c, t, s, g=.03, p=0., atak=1.2, birak=.7, hiz=9., y=.5):
    """Yaylı titremesi: çok kısık; ezgisi yok, tedirginliği var."""
    m = int((s+birak)*SR); u = np.arange(m)/SR; q = hz(pr(c)); x = np.zeros(m)
    for i in range(5): x += 2*((np.cumsum(q*2**(rg.normal(0, 7)/1200)*(1+.003*np.sin(2*np.pi*5*u+i)))/SR+rg.random()) % 1)-1
    k = .30+.70*np.abs(np.sin(np.pi*hiz*u+.35*np.sin(2*np.pi*.7*u))); koy(alcak(x, min(2600, q*3+500), 2)*k*zarf(m, atak, birak)*.10, t, g*3.2, p, y)
def yel(t, s, g=.05, tohum=1, parlak=0., gen=.7, bas=2., son=2.5):
    """Rüzgâr: dar bantlar; esinti yükselince parlar, düşünce kararır. Beyaz gürültüye varmaz."""
    m = int(s*SR); r = np.random.default_rng(tohum); N = int(s*.55)+4; a = np.arange(m); e_ = np.interp(a, np.linspace(0, m, N), r.uniform(.05, 1, N)**1.4); w = int(1.1*SR); c = np.cumsum(np.pad(e_, (w//2, w-w//2), 'edge')); e_ = (c[w:]-c[:-w])[:m]/w
    for p in (-gen, gen):
        n = r.normal(0, 1, m); M = int(s*.8)+4; mer = np.log2(215)+1.25*e_+parlak+np.interp(a, np.linspace(0, m, M), r.uniform(-.25, .25, M)); y = np.zeros(m)
        for f in (165, 230, 320, 445, 620, 860, 1190): x = bant(n, f*.82, f*1.22, 1); y += x/np.sqrt((x*x).mean())*np.exp(-((np.log2(f)-mer)/.42)**2)
        ef(y*(.15+.85*e_**1.3)*zarf(m, min(bas, s/3), min(son, s/3))*.05, t, g, p, .12)
def cirpi(t, s, g=.012):
    """Yaz gecesi: uzakta üç böcek, her biri kendi hızında; arada susarlar. Tizi kısık, döngüsü yok."""
    m = int(s*SR); u = np.arange(m)/SR; r = np.random.default_rng(int(t*7) % 99991)
    for j, (f, w, p) in enumerate(((3150, 1., .7), (2750, .8, -.65), (3500, .4, .2))):
        x = np.zeros(m); q = r.uniform(0, 1.2)
        while q < s-.5:
            k = int(r.integers(2, 5))
            for i in range(k): a, L = int((q+i*.055)*SR), int(.036*SR); x[a:a+L] += np.hanning(L)[:max(0, m-a)]
            q += k*.055+(r.uniform(.45, .95) if r.random() < .84 else r.uniform(1.6, 3.2))
        ef(alcak(x*np.sin(2*np.pi*f*u+j), 3600)*zarf(m, min(1.5, s/3), min(1.5, s/3)), t, g*.17*w, p, .5)
def saka(t, g=.02, p=0., tohum=1):
    """Bahçe kuşu: kısa bir cümle, her seferinde başka."""
    r = np.random.default_rng(tohum); q = t; f = r.uniform(2100, 2700)
    for _ in range(int(r.integers(4, 8))): d = r.choice([.06, .09, .14]); m = int(d*SR); u = np.linspace(0, 1, m); z = np.cumsum(f*r.choice([.84, .94, 1.06, 1.19, 1.33])*(1+r.uniform(-.10, .16)*u))/SR; ef((np.sin(2*np.pi*z)+.15*np.sin(4*np.pi*z))*np.sin(np.pi*u)**1.1, q, g*r.uniform(.5, 1), p, .5); q += d+r.uniform(.02, .09)
def kumru(t, g=.03, p=0.):
    """Kumru: üç heceli, pes, uzakta. Annesinin evinin kuşu."""
    for dt, d, f in ((0, .22, 505), (.34, .62, 560), (1.10, .34, 500)): m = int(d*SR); u = np.linspace(0, 1, m); z = np.cumsum(f*(1+.05*np.sin(np.pi*u)-.03*u)*(1+.006*np.sin(2*np.pi*19*u*d)))/SR; ef((np.sin(2*np.pi*z)+.22*np.sin(4*np.pi*z)+.05*alcak(gur(m), 900))*np.sin(np.pi*u)**.8, t+dt, g, p, .6)
def kilic_s(t, g=.05, p=.2):
    """Kılıç elden ele geçer: kayış, tahta kın, kısık bir maden."""
    kumas(t-.12, .5, g*.45, p); m = int(.9*SR); u = np.arange(m)/SR; ef(sum(w*np.sin(2*np.pi*f*u+i)*np.exp(-u*d) for i, (f, w, d) in enumerate(((212, .8, 34), (468, .35, 20), (905, .16, 9), (1390, .07, 11))))*(1-np.exp(-u/.003))+.25*alcak(bant(gur(m), 300, 1500, 1), 1500)*np.exp(-u*55), t, g, p, .4)
def davul(t, g=.2, p=0., y=.6):
    """Uzakta büyük davul: yumuşak tokmak; telefonda duyulsun diye üst sesi önde."""
    m = int(1.3*SR); u = np.arange(m)/SR; f = 2*np.pi*np.cumsum(64+34*np.exp(-u*26))/SR; ef((.8*np.sin(f)*np.exp(-u*4.2)+.65*np.sin(2.01*f)*np.exp(-u*6.5)+.50*np.sin(3.1*f)*np.exp(-u*9)+.34*np.sin(4.3*f+1)*np.exp(-u*12)+.20*np.sin(5.9*f)*np.exp(-u*17)+.35*alcak(bant(gur(m), 140, 1100, 1), 1100)*np.exp(-u*32))*(1-np.exp(-u/.005)), t, g*rg.uniform(.93, 1.05), p, y)
def sayfa_s(t, s=.42, g=.02, p=0.):
    """Defter yaprağı: geniş, yumuşak; tizi yok."""
    m = int(s*SR); u = np.linspace(0, 1, m); k = np.interp(u, np.linspace(0, 1, int(s*22)+4), rg.uniform(.4, 1, int(s*22)+4)); ef(alcak(bant(gur(m), 320, 1700, 1), 1700)*k*(np.sin(np.pi*u**.8)**1.4+.6*np.exp(-((u-.88)/.07)**2)), t, g, p, .25)
def kapi_y(t, g=.1, p=0.):
    """Büyük kapının kapanışı: vuruştan önce hava; sonra tok tahta, geniş bir avluya dağılır."""
    m = int(.34*SR); u = np.linspace(0, 1, m); ef(alcak(bant(gur(m), 120, 620, 1), 700)*u**2.2, t-.33, g*.55, p, .3); m = int(1.6*SR); u = np.arange(m)/SR; ef((sum(w*np.sin(2*np.pi*f*u)*np.exp(-u*d) for f, d, w in ((74, 6.5, .6), (128, 10, .7), (197, 14, .6), (311, 20, .50), (468, 28, .34), (690, 40, .16)))+.55*alcak(bant(gur(m), 130, 1500, 1), 1500)*np.exp(-u*26))*(1-np.exp(-u/.004)), t, g, p, 1.1)
def yolcu(t, s, q=.29, g=.060, A=((0, 702, 1200, 702),), p=-.1, okt=-1, e=None, cal=None):
    """Yol: atın dört ayağıyla aynı hızda dönen dört nota. A: her dört vuruşta bir uygu."""
    cal = cal or ud
    for i in range(int(s/q)): c = A[(i//4) % len(A)][i % 4]; cal(c, t+i*q, g*(1., .55, .75, .5)[i % 4]*(e(i*q/s) if e else min(1., .5+i/10, .35+(s-i*q)/1.4)), p+.12*((i % 4) > 1), 1.5, .3, okt)
def cek_(t, s=.8, g=.03, p=0.):
    """Dolu kâse bakır sininin üstünde çekilir: uzun, pes bir sürtünme; sonunda küçük bir tınlama."""
    m = int(s*SR); u = np.linspace(0, 1, m); k = np.interp(u, np.linspace(0, 1, int(s*34)+4), rg.uniform(.45, 1, int(s*34)+4)); ef((alcak(bant(gur(m), 240, 980, 1), 1100)+.10*np.sin(2*np.pi*np.cumsum(331+9*np.sin(9*u))/SR))*k*np.sin(np.pi*u**.7)**1.2, t, g, p, .3); m = int(.5*SR); u = np.arange(m)/SR; ef((np.sin(2*np.pi*742*u)*np.exp(-u*16)+.5*np.sin(2*np.pi*523*u)*np.exp(-u*9))*(1-np.exp(-u/.002)), t+s*.95, g*.35, p, .4)
def uyq(E, t0, t1, a=0, b=99, lo=.5, hi=1.1): return float(np.clip((t1-t0)/sum(d for _, d in E[a:b]), lo, hi))                  # ezgi iki an arasına sığsın
# ---- yedinci geçiş (dış kulağın bütün filmi dinleyişi): kumaş naylon, kalem zımpara, uzun tanbur çan gibi duyuluyordu
def _yum(k, n):
    """Kenarı koruyan yumuşatma; uzun pencerede FFT ile (doğrudan çarpım dakikalar sürüyordu)."""
    w = np.hanning(2*n+1); w /= w.sum(); x = np.pad(k, n, 'edge')
    if n < 400: return np.convolve(x, w, 'valid')
    N = 1 << int(np.ceil(np.log2(len(x)+2*n))); return np.fft.irfft(np.fft.rfft(x, N)*np.fft.rfft(w, N), N)[2*n:len(x)]
def kumas(t, s=.8, g=.05, p=0.):
    """Kumaş: koyu, yumuşak bir sürtünme; çıtırtısı yok."""
    m = int(s*SR); u = np.linspace(0, 1, m); n = int(s*11)+4; k = _yum(np.interp(u, np.linspace(0, 1, n), rg.uniform(.35, 1, n)), 1500)[:m]; ef(alcak(bant(gur(m), 240, 980, 1), 1250)*k*np.sin(np.pi*u**.6)**1.6*1.15, t, g, p, .12)
def perde_(t, s=1.2, g=.03, p=0., otur=1.):
    """Çadırın ağır perdesi: keçe gibi koyu, kat kat kayar; sonunda kendi ağırlığıyla oturur."""
    m = int(s*SR); u = np.linspace(0, 1, m); n = int(s*5)+4; k = _yum(np.interp(u, np.linspace(0, 1, n), rg.uniform(.25, 1, n)), 4000)[:m]; ef((alcak(bant(gur(m), 105, 430, 1), 520)*k+.50*alcak(bant(gur(m), 380, 860, 1), 950)*k*k)*np.sin(np.pi*u**.7)**1.3*1.7, t, g, p, .25)
    if otur: m = int(.7*SR); u = np.arange(m)/SR; ef((.55*np.sin(2*np.pi*(76+24*np.exp(-u*28))*u)*np.exp(-u*9)+.70*alcak(bant(gur(m), 150, 620, 1), 700)*np.exp(-u*11))*(1-np.exp(-u/.022)), t+s*.80, g*.75*otur, p, .35)
def kagit_s(t, s=.7, g=.06, p=0.):
    """Kâğıt: kuru ama yumuşak; tizi kısık, altında yaprağın küçük gövdesi."""
    m = int(s*SR); u = np.linspace(0, 1, m); n = int(s*24)+3; k = _yum(np.interp(u, np.linspace(0, 1, n), rg.uniform(0, 1, n)**1.7), 260)[:m]; ef((alcak(bant(gur(m), 720, 3000, 1), 3000)*k+.35*bant(gur(m), 240, 700, 1)*k*k)*np.sin(np.pi*u)**.7*1.35, t, g, p, .15)
def kalem_s(t, s, g=.04, p=.2):
    """Tüy kalem: kâğıda yumuşak dokunuşlar, kelime kelime; arada mürekkebe uzanır. Kazımaz."""
    q = t
    while q < t+s-.1:
        for _ in range(int(rg.integers(2, 5))):
            if q > t+s-.1: break
            d = rg.uniform(.07, .16); m = int(d*SR); u = np.linspace(0, 1, m); ef(alcak(bant(gur(m), 480, 1350, 1), 1300)*np.sin(np.pi*u)**2, q, g*.20*rg.uniform(.3, 1), p, .2); q += d+rg.uniform(.02, .07)
        q += rg.uniform(.12, .30)
def kanat_s(t, s=.6, g=.05, p=0., hz_=15, y=.35):
    """Uzakta küçük bir kuşun kanadı: havayı döver, mikrofonun dibinde değildir."""
    for i in range(int(s*hz_)): m = int(.05*SR); u = np.linspace(0, 1, m); ef(alcak(bant(gur(m), 260, 900, 1), 1000)*np.sin(np.pi*u)**2, t+i/hz_, g*.55*np.sin(np.pi*(i+.7)/(s*hz_+.6))**.5, p, y)
def nal_kar(t, g=.2, p=0., y=.15):
    """Toprakta nal: tok ve boğuk; taş tıkırtısı yok."""
    m = int(.24*SR); u = np.arange(m)/SR; ef((.27*np.sin(2*np.pi*(90+30*np.exp(-u*42))*u)*np.exp(-u*36)+.95*alcak(bant(gur(m), 130, 620, 1), 760)*np.exp(-u*25)+.05*bant(gur(m), 700, 1500, 1)*np.exp(-u*55))*(1-np.exp(-u/.007)), t, g*rg.uniform(.6, 1.05), p, y)
def kilic_s(t, g=.05, p=.2):
    """Kılıç belden çözülür, kınıyla halıya bırakılır: kayış, tahta, neredeyse hiç maden."""
    kumas(t-.15, .5, g*.35, p); m = int(.7*SR); u = np.arange(m)/SR; ef((sum(w*np.sin(2*np.pi*f*u+i)*np.exp(-u*d) for i, (f, w, d) in enumerate(((148, .8, 26), (233, .6, 30), (391, .30, 34), (664, .05, 16))))+.55*alcak(bant(gur(m), 180, 900, 1), 950)*np.exp(-u*40))*(1-np.exp(-u/.004)), t, g, p, .35)
def kir_s(t, g=.4, p=0.):
    """Tahta kaşık kırılır: lifler tek tek kopar, sonra gövde."""
    for i in range(7): dt = -.075+.011*i+rg.uniform(-.003, .003); m = int(.03*SR); u = np.arange(m)/SR; ef(alcak(bant(gur(m), 380, 2400, 1), 2500)*np.exp(-u*210), t+dt, g*(.10+.05*i), p+rg.uniform(-.1, .1), .25)
    m = int(.22*SR); u = np.arange(m)/SR; ef(alcak(bant(gur(m), 260, 2000, 1), 2200)*np.exp(-u*85)*1.3+.50*np.sin(2*np.pi*(372-60*u)*u)*np.exp(-u*52)+.22*np.sin(2*np.pi*718*u+.7)*np.exp(-u*75)+.25*np.sin(2*np.pi*166*u)*np.exp(-u*40), t, g*.9, p, .35)
def altin_s(t, g=.05, p=0.):
    """Avuca bırakılan altın: kısa, ince bir maden; et çınlamasını hemen keser."""
    m = int(.5*SR); u = np.arange(m)/SR; ef(sum(w*np.sin(2*np.pi*f*u+i)*np.exp(-u*d) for i, (f, w, d) in enumerate(((2480, .5, 17), (3910, .34, 21), (5350, .16, 27), (1230, .10, 30))))*(1-np.exp(-u/.0015))+.30*alcak(bant(gur(m), 200, 900, 1), 900)*np.exp(-u*60), t, g, p, .25)
def ova_(t, s, g=.05, tohum=1, bas=3., son=1.):
    """Ovada yel: üç dar ses ağır ağır gezinir, arkada otların hışırtısı. Dalga gibi kabarıp çekilmez, hiç de kesilmez."""
    m = int(s*SR); r = np.random.default_rng(tohum); a = np.arange(m); gez = lambda T, lo, hi: _yum(np.interp(a, np.linspace(0, m, int(s/T)+3), r.uniform(lo, hi, int(s/T)+3)), int(1.1*SR))[:m]; ort = gez(5., .62, 1.)
    for p in (-.75, .75):
        y = np.zeros(m)
        for f0, w, T in ((205, 1., 4.2), (345, .72, 3.4), (590, .34, 2.6)):
            n = r.normal(0, 1, m); alt, ust = bant(n, f0*.80, f0*.98, 1), bant(n, f0*1.06, f0*1.30, 1); k = gez(T, 0., 1.); x = alt*(1-k)+ust*k; y += w*gez(T*1.3, .45, 1.)*x/np.sqrt((x*x).mean())
        o = bant(r.normal(0, 1, m), 1500, 2900, 1); ef((y*.040+o/np.sqrt((o*o).mean())*.0028*gez(3., .3, 1.))*ort*zarf(m, min(bas, s/3), min(son, s/3)), t, g, p, .10)
def bogu(c, t, g=.1, p=0., okt=-1):
    """Avuçla susturulmuş pes tel: kuru, kısa."""
    def f():
        q = hz(pr(c)+12*okt); m = int(.42*SR); u = np.arange(m)/SR; x = sum(w*np.sin(2*np.pi*q*n*u+n*.6)*np.exp(-u*(10+6*n)) for n, w in ((1, .8), (2, .62), (3, .46), (4, .26), (5, .14), (6, .08))); h = int(.02*SR); x[:h] += alcak(bant(gur(h), 260, 1400, 1), 1500)*np.exp(-np.arange(h)/260)*.5; return x/np.abs(x).max()*zarf(m, .002, .1)*.5
    koy(_son('bog', c, okt, KK[0], f=f), t+rg.normal(0, .006), g*rg.uniform(.85, 1.1), p, .25)
def sinsi_(t0, t1, q=.31, g=.09, p=0., okt=-1, e=None, E=(0, None, 0, 102, None, 0, -204, None)):
    """Fısıltının yürüyüşü: Rüstem Paşa'nın geçtiği her yerde aynı susturulmuş tel, karar perdesinin yarım ses üstüne basıp kaçar."""
    i = 0; t = t0
    while t < t1-.02:
        c = E[i % len(E)]; v = (t-t0)/(t1-t0)
        if c is not None: bogu(c, t, g*(1. if i % 8 == 0 else .72)*(e(v) if e else min(1., .45+v*3)), p, okt)
        i += 1; t += q
# ---- sekizinci geçiş (kör karşılaştırma: 'mızraplılar örneklem gibi, pes yaylı korno gibi'): teller baştan kuruldu (teller.py). Aynı perde dört ayrı vuruşla çalınır, güç arttıkça ses parlar
import teller as _tl
_rv = np.random.default_rng(73)
DUZ = {'tanbur': .66, 'ud': .73, 'kanun': .83, 'bogu': 1., 'baba': .90, 'ince': .87, 'yayli': 1.06}                # eski sazla aynı yükseklikte duyulsun (ölçülmüş çarpan)
def _kg(x):
    """Kulağın duyduğu düzey (BS.1770 ağırlıklı)."""
    y = lfilter([1.53512485958697, -2.69169618940638, 1.19839281085285], [1, -1.69065929318241, .73248077421585], x); y = lfilter([1., -2., 1.], [1, -1.99004745483398, .99007225036621], y); return np.sqrt((y*y).mean()+1e-12)
def _vur(ad, c, s, sert, okt, kay=0., carp=0., sus=0.):
    """Nota: uzun hâli bellekte durur, gereken yerden kesilip söndürülür."""
    S_ = 7.2 if s > 3.7 else 3.7 if s > 1.5 else 1.5; h = round(float(np.clip(sert, .15, .9))*5)/5; v = int(_rv.integers(4)); q = hz(pr(c)+12*okt); f = lambda: _tl.cal(ad, q, S_, h, int(abs(c)*7+okt*131+v*1009+KK[0]*17) % (1 << 30), kay, sus, carp).astype(np.float32)
    x = f() if kay or carp else _son('tl', ad, c, S_, h, okt, KK[0], v, sus, f=f); m = min(len(x), int(s*SR)); x = np.array(x[:m]); x -= (.24*yuksek(x, 3000, 1)).astype(np.float32); n = min(m//2, int(.38*SR)); x[m-n:] *= .5+.5*np.cos(np.pi*np.arange(n)/n); return x
def tanbur(c, t, g=.2, p=0., s=3.6, y=.35, sert=.5, okt=-1, kay=0., carp=0.): koy(_vur('tanbur', c, s, sert, okt, kay, carp), t+rg.normal(0, .006), g*DUZ['tanbur']*rg.uniform(.9, 1.06), p, y)
def ud(c, t, g=.2, p=0., s=2.8, y=.38, okt=-1, kay=0., carp=0.): koy(_vur('ud', c, s, .22+g*3.2, okt, kay, carp), t+rg.normal(0, .007), g*DUZ['ud']*rg.uniform(.9, 1.07), p, y)
def kanun(c, t, g=.12, p=.15, s=2.2, y=.4, okt=0, yum=0.): koy(_vur('kanun', c, s, (.25+g*2.9)*(1-.9*yum), okt), t+rg.normal(0, .005), g*DUZ['kanun']*rg.uniform(.88, 1.08), p, y)
def bogu(c, t, g=.1, p=0., okt=-1): koy(_vur('tanbur', c, .5, .30+g*1.5, okt, sus=1.), t+rg.normal(0, .006), g*DUZ['bogu']*rg.uniform(.85, 1.1), p, .25)
def _sus_(L, i, q):
    """Ezgide insan eli: yakın perdeye ara sıra kayarak ya da üst komşusuna değerek girilir. (kay, carp)"""
    c, d = L[i]; r = _rv.random()
    if i == 0 or d*q < .5 or len(L) < 4: return {}
    D_ = L[i-1][0]-c; return dict(kay=float(np.clip(D_, -200, 200))*.85) if 0 < abs(D_) <= 300 and r < .34 else dict(carp=float(D_) if 100 < D_ < 260 else 180.) if d*q > .8 and .34 <= r < .56 else {}
def ezg(E, t, q, g=.2, a=0, b=99, s=None, **k):
    """Ezgi tek telde: yeni perdeye basılınca eskisi susar; yalnız son ses çınlar."""
    L = E[a:b]
    for i, (c, d) in enumerate(L): tanbur(c, t, g*(1. if i == 0 or d >= 1 else .86), s=s or (3.6 if i == len(L)-1 else round(d*q+.42, 2)), **{**k, **_sus_(L, i, q)}); t += d*q
    return t
def udk(E, t, q, g=.13, a=0, b=99, s=None, **k):
    L = E[a:b]
    for i, (c, d) in enumerate(L): ud(c, t, g*(1. if i == 0 or d >= 1 else .86), s=s or (2.8 if i == len(L)-1 else round(d*q+.55, 2)), **{**k, **_sus_(L, i, q)}); t += d*q
    return t
def kemence(E, t, q, g=.08, p=-.2, y=.5, okt=0, son=.5):
    """Yaylı: perdeler kayarak bağlanır, iki üç notada bir yay döner; titretme uzun sesin içinde geç gelir, hızı ve genişliği gezinir."""
    D = [d*q for _, d in E]; s = sum(D)+son; m = int(s*SR); u = np.arange(m)/SR; T = np.cumsum([0]+D); r = np.random.default_rng(int(t*7)+okt+11); c = np.full(m, float(E[0][0])); vb = np.zeros(m); a = np.ones(m); ba = [0.]; yay_d = 0
    for i, (k, d) in enumerate(E):
        i0 = int(T[i]*SR); i1 = m if i == len(E)-1 else int(T[i+1]*SR); v = np.arange(i1-i0)/SR; L_ = (i1-i0)/SR; yay_d += 1; don = i > 0 and (yay_d >= 3 or (yay_d == 2 and r.random() < .5))
        if i: w = .060+.00016*min(400, abs(k-E[i-1][0]))+r.uniform(-.01, .02); x_ = np.clip((u-(T[i]-w*.6))/w, 0, 1); c += (k-E[i-1][0])*(x_*x_*(3-2*x_))
        vb[i0:i1] = np.clip((v-.22-r.uniform(0, .10))/.55, 0, 1)*min(1., L_/.7)*r.uniform(.75, 1.15); a[i0:i1] *= (.84+.16*np.sin(np.pi*np.clip(v/max(.4, L_), 0, 1)))*(1-(.50 if don else .14)*np.exp(-((v-.012)/.040)**2)*(i > 0))
        if don: ba.append(float(T[i])); yay_d = 0
    if okt >= 0: a = a*(1+.0*u)
    c = c+np.interp(u, (0, .12), (-22, 0)); hv = 5.15+_tl._yav(r, m, .9, .45); f = hz(pr(0))*2**okt*2**((c+14.*vb*np.sin(2*np.pi*np.cumsum(hv)/SR))/1200); ad = 'baba' if okt < 0 else 'ince'
    x = _tl.yay(f, a*zarf(m, .11, son+.1), int(t*13)+3, ad, 1. if okt < 0 else .9, 1., ba); koy(x, t, g*DUZ[ad], p, y)
def yayli(n, t, s, g=.1, p=0., atak=.7, birak=1., parlak=1., y=.4):
    """Yaylılar: beş ayrı el; her birinin titretmesi, gücü ve girişi biraz başka. Hepsi aynı ağaçtan duyulur."""
    m = int((s+birak)*SR); u = np.arange(m)/SR; q = hz(n); x = np.zeros(m); nz = np.zeros(m)
    for i in range(5):
        r = np.random.default_rng(int(t*11+n*3+i*101) % (1 << 31)); yd = np.ones(m); tb = r.uniform(.9, 2.4)
        while tb < s+birak-.6: yd *= 1-.42*np.exp(-np.abs((u-tb)/.055)**1.5); yd *= 1+.16*np.clip(1-np.abs(u-tb-.28)/.28, 0, 1); tb += r.uniform(1.5, 2.9)
        v = (r.normal(0, 4.5)+_tl._yav(r, m, 2.2, 2.6)+(5.+1.6*i)*np.minimum(1, u/1.1)*np.sin(2*np.pi*(4.7+.28*i+_tl._yav(r, m, .7, .2))*u+i*1.7))/1200; ph = np.cumsum(q*2**v)/SR+r.random(); w = ph % 1.; e = np.maximum(.25, 1+_tl._yav(r, m, 1.1, .30))*yd; x += (2*w-1)*e; nz += r.normal(0, 1, m)*np.exp(-((w-.1)/.12)**2)*e
    h = alcak(alcak(x, min(9000, (q*3.4+420)*parlak), 2), min(12000, 2600*parlak+q), 1); x = alcak(x, min(9000, (q*3.4+420)*parlak*1.2), 2)+.16*bant(nz, 700, 3600, 1)*parlak; x = alcak(fftconvolve(x, _tl.GOV['baba' if q < 420 else 'ince'])[:m], min(12000, 2600*parlak+q), 1)
    koy(x*zarf(m, atak, birak)*.10*_kg(h)/_kg(x), t, g*3.2*DUZ['yayli'], p, y)                                   # gövde perdeden perdeye ses düzeyini oynatmasın
# ---- dokuzuncu geçiş (kör karşılaştırma yeni telleri seçti; kalan kusur: hızlı geçişler makine gibi düzgün, yalnız kalan yay düz, tahta sesi kuru; kuş, rüzgâr, kalem ve at yapay)
def _el(tohum, z_=.0085, g_=.065):
    """Çalanın eli: zamanı ve gücü küçük bir gezintiyle oynar. Komşu notalar birbirine benzer; rastgele titremez, nefes alır."""
    r = np.random.default_rng(int(abs(tohum)) % (1 << 31)); d = [0., 0.]
    def f(q=.3): d[0] = .72*d[0]+r.normal(0, z_)*min(1., q/.22); d[1] = .55*d[1]+r.normal(0, g_); return d[0]+r.normal(0, .004), float(np.clip(1+d[1]+r.normal(0, .045), .74, 1.26)), r
    return f
def _ark(i, n): return .90+.14*np.sin(np.pi*(i+.6)/n) if n > 3 else 1.                        # cümlenin soluğu: ortaya doğru açılır
def ezg(E, t, q, g=.2, a=0, b=99, s=None, **k):
    """Ezgi tek telde: yeni perdeye basılınca eskisi susar; yalnız son ses çınlar, o da bir nefes geç gelir."""
    L = E[a:b]; n = len(L); f = _el(t*997)
    for i, (c, d) in enumerate(L): dt, w, _ = f(d*q); tanbur(c, t+dt+(.018 if 3 < n == i+1 else 0), g*(1. if i == 0 or d >= 1 else .84)*w*_ark(i, n), s=s or (3.6 if i == n-1 else round(d*q+.42, 2)), **{'sert': .02+.36*w, **k, **_sus_(L, i, q)}); t += d*q
    return t
def udk(E, t, q, g=.13, a=0, b=99, s=None, **k):
    L = E[a:b]; n = len(L); f = _el(t*995)
    for i, (c, d) in enumerate(L): dt, w, _ = f(d*q); ud(c, t+dt+(.018 if 3 < n == i+1 else 0), g*(1. if i == 0 or d >= 1 else .84)*w*_ark(i, n), s=s or (2.8 if i == n-1 else round(d*q+.55, 2)), **{**k, **_sus_(L, i, q)}); t += d*q
    return t
def kan(E, t, q, g=.12, a=0, b=99, **k):
    """Kanunda ezgi. Yakın perdeye ara sıra komşu tele değilerek girilir; oyun havasında uzun nota bir kez daha, hafifçe vurulur."""
    L = E[a:b]; n = len(L); f = _el(t*977, .016, .12) if E is OYUN else _el(t*977)
    for i, (c, d) in enumerate(L):
        dt, w, r = f(d*q)
        if E is OYUN:                                                                    # oyun havası iki elle: sağ el ezgi, sol el pes sekizliden karşılık verir; vurgular eşit değil
            A_ = (1.10, .70, .90, .96)[i % 4]; dt += SALIN[(0, 2, 4, 6)[i % 4]]*q; (kanun(c+(204 if c in (0, 498, 702) else 182), t+dt-.050, g*.24*w, **{**k, 's': .4}) if i % 4 == 3 or r.random() < .22 else None); kanun(c, t+dt, g*A_*w, **k); (kanun(c-1200, t+dt+.019, g*.44*w, **k) if i % 4 in (0, 3) else None)
            for h in range(1, int(d)): dh, wh, r = f(q); (kanun(c-1200 if h == 1 else c, t+h*q+dh+(.06+SALIN[(0, 2, 4, 6)[i % 4]])*q, g*(.30 if h == 1 else .48)*wh, **{**k, 's': 1.1}) if r.random() < .72 else None)
            t += d*q; continue
        kanun(c, t+dt, g*w*_ark(i, n), **k); K_ = L[i-1][0]-c if i else 0
        if n > 2 and 100 < abs(K_) <= 320 and d*q > .30 and r.random() < .24: kanun(c+K_, t+dt-.052, g*.30, **{**k, 's': .5})
        t += d*q
    return t
SALIN = {0: 0., 2: -.05, 3: -.02, 4: -.10, 6: .06, 7: .10, 8: .05}                                # ikinci ve üçüncü kümeye biraz erken girilir, uzun son küme bekletilir
_EL8 = ((0, 2, 1, 2, 3, 2, 1, 3), (0, 2, 3, 2, 1, 2, 3, 1), (0, 1, 2, 3, 2, 1, 2, 3), (0, 2, 1, 3, 2, 3, 1, 2))
def sofra_(t, q, n, g=.050, akis='DFhD', p=-.2, e=None, okt=0, s=1.9, v0=0, y=.4, yum=.35):
    """Sofranın dokusu: kanunda akan sekizlikler. Çocuk mutluyken akar, yemediğinde durur. Her ölçüde parmaklar biraz başka gezer; ara sıra bir nota boş kalır, ara sıra pes iki telle tutulur. n: vuruş."""
    f = _el(t*991+7, .0075); m = int(round(n*2))
    for i in range(m):
        j = i+2*v0; o = j//8; k = akis[o % len(akis)]; C = AKOR[SONVUR.get(k, k) if j % 8 > 5 else k]; c = C[_EL8[(0, 1, 0, 2, 0, 3)[o % 6]][j % 8]]; dt, w, r = f(q*.5); w *= e(i/max(1, 2*n)) if e else 1.
        if j % 8 in (3, 7) and i < m-1 and r.random() < .18: continue
        kanun(c, t+i*q*.5+dt+(.013 if j % 2 else 0), g*(1.06 if j % 8 == 0 else .84 if j % 8 == 4 else .70 if j % 2 == 0 else .52)*w, p+.10*((j % 4)-1.5), s, y, okt, yum)
        if j % 8 == 0 and r.random() < .45: kanun(C[2], t+i*q*.5+dt+.030, g*.40*w, p+.1, s, y, okt, yum)
    return t+n*q
def akan_(A, t, q, n, g=.05, p=-.2, e=None, okt=0, y=.4, yum=.35):
    """Aynı akış, verilen uyguların üstünde. A = [((dört ses), vuruş)], n: vuruş."""
    i = 0; f = _el(t*989+5, .0075)
    for o, (C, d) in enumerate(A):
        for j in range(int(d*2)):
            if i >= n*2: return
            dt, w, _ = f(q*.5); kanun(C[((0, 2, 1, 2, 3, 2), (0, 1, 2, 3, 2, 1))[o % 2][j % 6]], t+i*q*.5+dt+(.012 if j % 2 else 0), g*(1.05 if j == 0 else .70 if j % 2 == 0 else .53)*w*(e(i/max(1, 2*n)) if e else 1.), p+.10*((j % 4)-1.5), round((d-j*.5)*q+.25, 2), y, okt, yum); i += 1
def yolcu(t, s, q=.29, g=.060, A=((0, 702, 1200, 702),), p=-.1, okt=-1, e=None, cal=None):
    """Yol: atın dört ayağıyla aynı hızda dönen dört nota. A: her dört vuruşta bir uygu. Hiçbir adım öbürünün aynı değil."""
    cal = cal or ud; f = _el(t*983+3, .0085)
    for i in range(int(s/q)):
        o, j = divmod(i, 4); dt, w, r = f(q); C = A[o % len(A)]
        if j == 1 and o % 2 and r.random() < .30: continue
        cal(C[(0, 2, 1, 3)[j] if o % 4 == 3 else j], t+i*q+dt+(.012 if j % 2 else 0), g*(1.04, .52, .78, .48)[j]*w*(e(i*q/s) if e else min(1., .5+i/10, .35+(s-i*q)/1.4)), p+.12*(j > 1), 1.5, .3, okt)
def ulak_(t, s, g=.05, p=.2, E=(0, 0, 0, -204), d=.44, e=None):
    """Ulağın mızrabı: dörtnalın ayaklarıyla aynı anda, pes telde koşar. Mızrap ara sıra ilk ayağı atlar."""
    q = t; i = 0; f = _el(t*981, .007)
    while q < t+s-.1:
        w = e((q-t)/s) if e else 1.
        for j, (dt, a) in enumerate(((0, .52), (.105, .66), (.205, 1. if i % 2 == 0 else .84))):
            z, v, r = f(.14)
            if j or i == 0 or r.random() > .22: ud(E[i % len(E)], q+dt+z, g*a*w*v, p, 1.1, .2, -2)
        q += d; i += 1
def aksak(t, n, q=.19, g=.05, p=.1):
    """Dokuz vuruş: 2+2+2+3. El her turda biraz başka düşer; son turda küçük bir dolgu."""
    f = _el(t*979, .010, .12)
    for i in range(n):
        for v, k, w in ((0, 'd', 1), (2, 't', .6), (3, 't', .18), (4, 'd', .7), (6, 't', .7), (7, 't', .3), (8, 't', .45)):
            dt, a, r = f(q)
            if v != 3 or i % 2: kudum(t+(9*i+v+SALIN[v])*q+dt, g*w*a, k, p)
    return t+9*n*q
def sinsi_(t0, t1, q=.31, g=.09, p=0., okt=-1, e=None, E=(0, None, 0, 102, None, 0, -204, None)):
    """Fısıltının yürüyüşü: Rüstem Paşa'nın geçtiği her yerde aynı susturulmuş tel, karar perdesinin yarım ses üstüne basıp kaçar."""
    i = 0; t = t0; f = _el(t0*973, .006)
    while t < t1-.02:
        c = E[i % len(E)]; v = (t-t0)/(t1-t0); dt, w, _ = f(q)
        if c is not None: bogu(c, t+dt, g*w*(1. if i % 8 == 0 else .72)*(e(v) if e else min(1., .45+v*3)), p, okt)
        i += 1; t += q
def kemence(E, t, q, g=.08, p=-.2, y=.5, okt=0, son=.5):
    """Yaylı: perdeler kayarak bağlanır. Uzun ses açılıp çekilir, titretme onunla derinleşir; yay iki üç notada bir döner, arada üst perdeye bir kez değilir."""
    D = [d*q for _, d in E]; s = sum(D)+son; m = int(s*SR); u = np.arange(m)/SR; T = np.cumsum([0]+D); r = np.random.default_rng(int(t*7)+okt+11); c = np.full(m, float(E[0][0])); vb = np.zeros(m); a = np.ones(m); ba = [0.]; yay_d = 0
    for i, (k, d) in enumerate(E):
        i0 = int(T[i]*SR); i1 = m if i == len(E)-1 else int(T[i+1]*SR); v = np.arange(i1-i0)/SR; L_ = (i1-i0)/SR; yay_d += 1; don = i > 0 and (yay_d >= 3 or (yay_d == 2 and r.random() < .5)); uz = float(np.clip((L_-.55)/.9, 0, 1))
        if i: w = .060+.00018*min(400, abs(k-E[i-1][0]))+r.uniform(-.012, .035); x_ = np.clip((u-(T[i]-w*.6))/w, 0, 1); c += (k-E[i-1][0])*(x_*x_*(3-2*x_))
        o = np.clip(v/max(.4, L_), 0, 1); tep = r.uniform(.34, .58); kab = np.where(o < tep, np.sin(np.pi/2*o/tep), np.cos(np.pi/2*(o-tep)/(1-tep)))
        vb[i0:i1] = np.clip((v-.16-r.uniform(0, .14))/.5, 0, 1)*min(1., L_/.7)*r.uniform(.75, 1.2)*(.62+.55*kab); a[i0:i1] *= (1-(.15+.24*uz)*(1-kab))*(1-(.50 if don else .14)*np.exp(-((v-.012)/.040)**2)*(i > 0))
        if L_ > 1.0 and r.random() < .30: c[i0:i1] += r.choice((150., 190.))*np.exp(-((v-L_*r.uniform(.40, .58))/.034)**4)
        if don: ba.append(float(T[i])); yay_d = 0
    c = c+np.interp(u, (0, .15, s-min(.35, son*.8), s), (-34, 0, 0, -12)); hv = 5.05+_tl._yav(r, m, .9, .55); f = hz(pr(0))*2**okt*2**((c+17.*vb*np.sin(2*np.pi*np.cumsum(hv)/SR))/1200); ad = 'baba' if okt < 0 else 'ince'; a = a*(.88+.12*np.sin(np.pi*np.clip(u/s, 0, 1)))*(1+.05*vb*np.sin(2*np.pi*np.cumsum(hv)/SR+.8))
    x = _tl.yay(f, a*zarf(m, .11, son+.1), int(t*13)+3, ad, 1. if okt < 0 else .9, 1., ba); koy(x, t, g*DUZ[ad], p, y)
def hali_s(t, g=.1, p=0.):
    """Halıya düşen küçük tahta: boğuk, kısa; oda da duyar."""
    m = int(.25*SR); u = np.arange(m)/SR; w = rg.uniform(.94, 1.06); ef((alcak(bant(gur(m), 120, 700), 620)*np.exp(-u*48)+.5*np.sin(2*np.pi*(170+60*np.exp(-u*60))*u*w)*np.exp(-u*40)+.30*np.sin(2*np.pi*452*u*w)*np.exp(-u*52)+.17*np.sin(2*np.pi*760*u*w)*np.exp(-u*70)), t, g, p, .24)
def oda(t, s, g=.02):
    """Kapalı yerin havası: durgun ve sıcak. Tizi her sekizlide yarıya iner; kabarıp çekilmez ki yel sanılmasın. Büsbütün kesilince çalgılar boş bir salonda çınlıyor gibi duyuluyordu."""
    m = int(s*SR)
    for p in (-.6, .6): n = gur(m); ef((alcak(bant(n, 95, 300, 1), 360, 1)+.17*alcak(bant(gur(m), 420, 1500, 1), 1700, 1)+.036*bant(gur(m), 1800, 5200, 1))*zarf(m, min(1.2, s/3), min(1.2, s/3)), t, g*.56, p, 0)
def at_nefes(t, g=.12, p=0.):
    """At burnundan solur: dudakları titreten boğuk bir üfleyiş; kişneme değil."""
    s = rg.uniform(.62, .85); m = int(s*SR); u = np.arange(m)/SR; fl = .5+.5*np.sin(2*np.pi*np.cumsum((23-10*u/s)*(1+.06*np.sin(2*np.pi*3*u)))/SR); ef((alcak(bant(gur(m), 130, 560, 1), 680)*(.30+.70*fl**1.4)*1.5+.30*alcak(bant(gur(m), 480, 1150, 1), 1200)*(.45+.55*fl))*(1-np.exp(-u/.022))*np.exp(-(u/(.46*s))**1.7), t, g*1.5, p, .40)
def kus(t, g=.05, p=0., n=3):
    """Serçe, birkaç adım ötede: kısa, kuru cik. Açık havada yankısı yok; uzatılınca martı sanılıyor."""
    q = t
    for i in range(n): m = int(rg.uniform(.042, .060)*SR); u = np.linspace(0, 1, m); z = np.cumsum(3500+rg.uniform(-180, 180)+1500*np.exp(-((u-.22)/.20)**2)-700*u)/SR; ef(alcak((np.sin(2*np.pi*z)+.20*np.sin(4*np.pi*z))*np.minimum(1, u/.12)*(1-u)**1.3, 6200), q, g*1.15*rg.uniform(.55, 1), p, .07); q += rg.uniform(.16, .33)
def saka(t, g=.02, p=0., tohum=1):
    """Bahçe kuşu, ağacın arkasında: kısa bir cümle, her seferinde başka; ilk hecesi çekingen."""
    r = np.random.default_rng(tohum); q = t; f = r.uniform(1850, 2350)
    for i in range(int(r.integers(4, 8))): d = r.choice([.07, .10, .15]); m = int(d*SR); u = np.linspace(0, 1, m); z = np.cumsum(f*r.choice([.84, .94, 1.06, 1.19, 1.33])*(1+r.uniform(-.10, .14)*u))/SR; ef(alcak((np.sin(2*np.pi*z)+.06*np.sin(4*np.pi*z))*np.sin(np.pi*u)**1.4, 4200), q, g*r.uniform(.5, 1)*min(1., .35+.28*i), p, .36); q += d+r.uniform(.03, .12)
def kanat_s(t, s=.6, g=.05, p=0., hz_=15, y=.5):
    """Uzakta küçük bir kuşun kanadı: havayı yumuşakça döver; hışırtısı yok."""
    q = t
    for i in range(int(s*hz_)): m = int(.06*SR); u = np.linspace(0, 1, m); ef(alcak(bant(gur(m), 170, 600, 1), 640)*np.sin(np.pi*u)**2.4, q, g*.62*np.sin(np.pi*(i+.7)/(s*hz_+.6))**.6*rg.uniform(.75, 1.1), p, y); q += rg.uniform(.90, 1.12)/hz_
def kalem_s(t, s, g=.04, p=.2):
    """Kamış kalem: her harf başka uzunlukta bir sürtünüş; basınca koyulaşır, kalkınca susar. Aynı hışırtı iki kez gelmez."""
    q = t
    while q < t+s-.1:
        for _ in range(int(rg.integers(1, 6))):
            if q > t+s-.1: break
            d = float(np.clip(rg.lognormal(np.log(.12), .5), .05, .34)); m = int(d*SR); u = np.linspace(0, 1, m); b = rg.uniform(.75, 1.25); k = _yum(np.interp(u, np.linspace(0, 1, 7), rg.uniform(.35, 1, 7)), 300)[:m]; ef(alcak(bant(gur(m), 380*b, 1050*b, 1), 1050*b)*k*np.sin(np.pi*u**rg.uniform(.6, 1.4))**1.6, q, g*.24*rg.uniform(.3, 1), p+rg.uniform(-.05, .05), .22); q += d+rg.uniform(.02, .11)
        q += rg.uniform(.14, .46)
def ova_(t, s, g=.05, tohum=1, bas=3., son=1.):
    """Ovada yel: üç dar ses ağır ağır gezinir; otların hışırtısı yok denecek kadar az. Dalga gibi kabarıp çekilmez, hiç de kesilmez: kabarınca deniz, üstü açık kalınca mikrofona üfleyen gürültü sanılıyor."""
    m = int(s*SR); r = np.random.default_rng(tohum); a = np.arange(m); gez = lambda T, lo, hi: _yum(np.interp(a, np.linspace(0, m, int(s/T)+3), r.uniform(lo, hi, int(s/T)+3)), int(1.1*SR))[:m]; ort = gez(5., .80, 1.)
    for p in (-.75, .75):
        y = np.zeros(m)
        for f0, w, T in ((215, .62, 2.9), (330, .80, 2.2), (520, .42, 1.7)):
            n = r.normal(0, 1, m); alt, ust = bant(n, f0*.80, f0*.98, 1), bant(n, f0*1.06, f0*1.30, 1); k = gez(T, 0., 1.); x = alcak(alt*(1-k)+ust*k, 1.9*f0, 1); y += w*gez(T*1.3, .60, 1.)*x/np.sqrt((x*x).mean())
        o = bant(r.normal(0, 1, m), 1100, 3600, 1); ef((y*.036+o/np.sqrt((o*o).mean())*.0022*gez(4., .70, 1.))*ort*zarf(m, min(bas, s/3), min(son, s/3)), t, g, p, .10)
# ---- on birinci geçiş (kör dinleyici mırıltıyı ney sandı, oyun havasını makine gibi düzgün, yaylıların girişini kuru buldu)
def _burun(f):
    """Ağzı kapalı sesin geçtiği yol: kalın bir burun tınısı, üstü kısık. Ortası çukur bırakılınca ses inceliyor, kamış gibi vızıldıyordu."""
    return 1./(1+((f-290)/170.)**2)+.42/(1+((f-690)/240.)**2)+.20/(1+((f-1020)/170.)**2)+.075/(1+((f-2250)/300.)**2)+.035*np.exp(-f/1400.)
def ninni(E, t, q, g=.06, p=-.1, y=.55, son=.9, okt=0, cocuk=0.):
    """Ağzı kapalı mırıltı: yorgun bir kadın sesi. Perdeler kayarak bağlanır, cümle alttan tutulur, arada nefes alınır; gürlük ve titretme gezinir. cocuk: ses incelir, titretmesi kalkar."""
    r = np.random.default_rng(int(t*3)+5); D = np.array([d*q for _, d in E]); n = len(D); d_ = D*(1+r.normal(0, .030, n)); d_ *= D.sum()/d_.sum(); s = float(D.sum())+son; m = int(s*SR); u = np.arange(m)/SR; T = np.concatenate([[0.], np.cumsum(d_)])
    c = np.full(m, float(E[0][0])); a = np.ones(m); vb = np.zeros(m); sn_ = 0.; NF = []
    for i, (k, _) in enumerate(E):
        son_ = T[i+1] if i < n-1 else s; L_ = son_-T[i]; v = u-T[i]; ic = (v >= 0) & (u < son_)
        if i: w = .12+.00016*min(500, abs(k-E[i-1][0]))+r.uniform(-.015, .035); x_ = np.clip((v+w*.55)/w, 0, 1); c += (k-E[i-1][0])*(x_*x_*(3-2*x_)); a *= 1-.20*np.exp(-((v-.02)/.055)**2)
        vb[ic] = np.clip((v[ic]-.30-r.uniform(0, .15))/.6, 0, 1)*min(1., L_/.8)*r.uniform(.6, 1.15)*(1-.85*cocuk); a[ic] *= .86+.14*np.sin(np.pi*np.clip(v[ic]/max(.45, L_), 0, 1))
        if i < n-1 and son_-sn_ > 3.1 and L_ > .55 and s-son_ > 1.6: a *= 1-np.exp(-np.clip((np.abs(u-(son_-.13))-.06)/.055, 0, 9)**1.6); NF.append(son_-.22); sn_ = son_     # nefes
    hv = 4.75+_tl._yav(r, m, .8, .40); c = c+np.interp(u, (0, .20, max(.25, s-.5), s), (-70, 0, 0, -45))+_tl._yav(r, m, 1.1, 8)+_tl._yav(r, m, 9, 3.5)+15*vb*np.sin(2*np.pi*np.cumsum(hv)/SR); f = hz(pr(0))*2**okt*2**(c/1200); ph = 2*np.pi*np.cumsum(f)/SR
    gz = a*(1+_tl._yav(r, m, 1.3, .10)+_tl._yav(r, m, 7, .035)); acik = np.clip(.55+.45*gz, .3, 1.1); x = np.zeros(m)
    for h in range(1, 11): x += h**-(.55+.5*cocuk)*_burun(h*f/(1+.22*cocuk))*acik**(.35*(h-1))*np.sin(h*ph+.7*h*h)
    hv_ = bant(gur(m), 220, 1000, 1)*(.045+.045*np.maximum(0, np.sin(ph+.6))); x = alcak((x*.245+hv_*.8)*gz*zarf(m, .20, son), 3400, 1); koy(x, t, g*1.05, p, y*.62)
    for z in NF: w_ = int(.26*SR); u_ = np.linspace(0, 1, w_); koy(bant(gur(w_), 650, 2300, 1)*np.sin(np.pi*u_**1.5)**2, t+z, g*.10, p, y*.5)
def icin_(t, g=.03, p=0.):
    """Tutulan ağlama, biraz uzaktan: iki kesik iç çekiş, sonra titreyerek bırakılan nefes. Ses yok, yalnız hava."""
    q = t
    for d, a_ in ((.13, .7), (.19, 1.)): m = int(d*SR); u = np.linspace(0, 1, m); n_ = gur(m); ef((bant(n_, 620, 980, 1)+.55*bant(n_, 1350, 1900, 1))*np.sin(np.pi*u**1.6)**1.6, q, g*.55*a_, p, .12); q += d+rg.uniform(.05, .09)
    q += .10; m = int(1.15*SR); u = np.linspace(0, 1, m); n_ = gur(m); tt = 1-.42*np.clip(1.2-u, 0, 1)*(.5+.5*np.sin(2*np.pi*np.cumsum(6.4-1.6*u+.5*_tl._yav(rg, m, 3.))/SR)); ef((bant(n_, 380, 680, 1)+.32*bant(n_, 980, 1350, 1))*tt*np.minimum(1, u/.10)*(1-u)**1.5, q, g*.8, p, .12)
# ---- on ikinci geçiş: 'orta bölüm hep aynı' şikâyetine ekleyerek değil eksilterek cevap. Zilli def, zurna, taneli perde, üç ayrı kaşık denendi; anlatıcının altında kalabalık etti, ters sırayla yapılan kör dinlemede kaybetti, silindi
# Kalan iki yeni ses: çeng Cihangir'in sazı (beli bükük arp; divan şairleri kamburu ona benzetir) · yazan elin sesi, karedeki satırın aşağı çekişlerinden
_tl.SAZ['ceng'] = dict(tel=((0, 0),), T=3.1, us=.55, Th=.50, tz=.42, be=.36, gen=.80, tik=.050, tb=(260, 1400), kl=5, vib=0., g=_tl._govde(((128, 1.4, .040), (196, 1.9, .034), (284, 1.9, .028), (398, 1.7, .020), (560, 1.4, .014), (810, 1.1, .010), (1180, .8, .007)), 61, 24, .85), ust=5200)
DUZ['ceng'] = .80
def ceng(c, t, g=.12, p=.15, s=2.9, y=.42, okt=0):
    """Bir çeng teli. Gövdenin çınladığı perdeler öne fırlamasın diye her nota kulağın duyduğu düzeye getirilir."""
    x = _vur('ceng', c, s, .22+g*2.6, okt); k = (.150/_kg(x[int(.01*SR):int(.13*SR)]))**.9; koy(x*k, t+rg.normal(0, .005), g*DUZ['ceng']*rg.uniform(.9, 1.07), p, y)
def cengk(E, t, q, g=.12, a=0, b=99, **k):
    """Çengde ezgi: teller susturulmaz, notalar birbirinin üstüne çınlar; el her notada biraz bekler ya da acele eder."""
    L = E[a:b]; n = len(L); f = _el(t*967, .014, .09)
    for i, (c, d) in enumerate(L): dt, w, _ = f(d*q); ceng(c, t+dt+(.03 if 3 < n == i+1 else 0), g*w*_ark(i, n)*(1. if d >= 1 or i == 0 else .82), **{'s': 4. if i == n-1 else 1.5+.5*(d >= 1), **k}); t += d*q
    return t
def _satir(x0, x1, h, tohum):
    """Karedeki eski yazı satırının harfleri (film/yer.py satir ile aynı sayılar): her harf eşit süre alır; ağırlık ve çizgi parçaları, kelime arasında None."""
    r = np.random.default_rng([tohum, 21]); x = x1; B = []
    while x > x0:
        w = r.uniform(1.1, 2.3); k = int(r.integers(0, 4)); r.random(); ara = r.random() < .28; P = np.array([(0, 0), (-w*.25, -(.9 if k == 0 else .35)), (-w*.5, (.5 if k == 1 else .05)), (-w*.8, -(.5 if k == 2 else .1)), (-w, (.15 if k != 3 else .6))]); B += [(.82, P), (.18, None)] if ara else [(1., P)]; x -= h*w+(h*.55 if ara else -h*.05)
    return B
def _bati(x0, x1, h, tohum):
    """Elçinin soldan sağa akan eğik yazısı (film/s_a.py latin ile aynı sayılar): harfin süresi eni kadar."""
    r = np.random.default_rng([tohum, 22]); x = x0; B = []
    while x < x1:
        for i in range(int(r.integers(2, 7))):
            k = r.random(); w = r.uniform(.50, .74); B.append((w, np.array([(0, -.1)]+([(w*.15, -.55), (w*.45, -.62), (w*.6, -.1), (w, -.06)] if k < .34 else [(w*.75, -.56), (w*.25, -.5), (w*.2, -.04), (w, -.22)] if k < .62 else [(w*.6, -.9), (w*.52, -1.5), (w*.25, -1.2), (w*.34, -.12), (w, -.08)] if k < .82 else [(w*.55, -.5), (w*.52, .5), (w*.22, .86), (w, -.16)])))); x += w*h
        B.append((.62, None)); x += h*.62
    return B
def yaz_s(t0, t1, x0, x1, h=27, tohum=1, g=.010, p=.2, v=1., bati=False):
    """Yazan elin sesi, karedeki satırın kendisinden. Duyulan yalnız aşağı çekişlerdir: kısa, kuru, her biri ayrı; yukarı kaçarken kalem neredeyse susar, iki kelime arasında kalkar. (İlk hâli harfleri birbirine bağlıyordu; kör dinleyici onu yel sandı.) v: satırın ne kadarı yazılıyor."""
    B = (_bati if bati else _satir)(x0, x1, h, tohum); top = sum(w for w, _ in B)*v; T = t1-t0; r = np.random.default_rng(tohum*7+3); kalkik = True; el_ = 1.; q = 0.; son_ = -1.
    for w, P in B:
        if q >= top: break
        a_, b_ = q/top*T, min(1., (q+w)/top)*T; q += w
        if P is None: kalkik = True; continue
        D = np.diff(P, axis=0); L = np.hypot(*D.T)+1e-6; c = np.concatenate([[0], np.cumsum(L)])/L.sum(); el_ = .7*el_+.3*r.uniform(.5, 1.45)
        for j in range(len(D)):
            asagi = D[j, 1]/L[j]; z0 = a_+(b_-a_)*c[j]; s_ = (b_-a_)*(c[j+1]-c[j]); guc_ = .10+.90*max(0., asagi)**.8
            if z0-son_ < .050 or (guc_ < .2 and not kalkik) or r.random() < .22: continue                          # çok sık düşen çekişler tek çekiş sayılır
            s_ = float(np.clip(s_*1.5, .030, .085)); n_ = int((s_+.018)*SR); u = np.arange(n_)/SR; e_ = (1-np.exp(-u/.0022))*np.exp(-u/(s_*.55))*np.clip((s_+.018-u)/.012, 0, 1); ru = .55+.45*np.sign(np.sin(2*np.pi*r.uniform(70, 120)*u+r.uniform(0, 6)))*r.uniform(.4, 1.)
            f = r.uniform(.88, 1.14); y = alcak(.62*bant(gur(n_), 620*f, 1250*f, 1)+.55*bant(gur(n_), 1350*f, 2300*f, 1)*alcak(ru, 900, 1)+(.5 if kalkik else .12)*bant(gur(n_), 260, 560, 1)*np.exp(-u*120), 2500); ef(y*e_, t0+z0, g*.29*guc_*el_*(1.25 if kalkik else 1.), p, .16); kalkik = False; son_ = z0
def satirlar(L, h, tohum, g=.030, p=.2, **k):
    """Karede yazılan satırların sesi: L = [(başlar, biter, x0, x1[, yazılan oran])], filmdeki sayıların aynısı."""
    [yaz_s(t0, t1, x0, x1, h, tohum+i, g, p, *(v or (1.,)), **k) for i, (t0, t1, x0, x1, *v) in enumerate(L) if t1 > t0]
def at_nefes(t, g=.12, p=0., boy=1., s=None, kes=0):
    """At burnundan solur: dudakları titreten boğuk bir üfleyiş; kişneme değil. boy: büyük at daha pes ve ağır; kes: önce kısa bir püf."""
    if kes: m = int(.17*SR); u = np.linspace(0, 1, m); ef(alcak(bant(gur(m), 200/boy, 760/boy, 1), 800/boy)*np.sin(np.pi*u**.6)**1.6, t-.24, g*.75, p, .34)
    s = s or rg.uniform(.62, .85)*boy**.6; m = int(s*SR); u = np.arange(m)/SR; f0 = rg.uniform(20, 25)/boy; fl = .5+.5*np.sin(2*np.pi*np.cumsum((f0-.45*f0*u/s)*(1+.09*_tl._yav(np.random.default_rng(int(t*17)), m, 7., 1.)))/SR); ef((alcak(bant(gur(m), 120/boy, 520/boy, 1), 640/boy)*(.26+.74*fl**1.6)*1.6+.26*alcak(bant(gur(m), 430/boy, 1000/boy, 1), 1050/boy)*(.40+.60*fl))*(1-np.exp(-u/.030))*np.exp(-(u/(.46*s))**1.7), t, g*1.5, p, .36)
def sayfa_s(t, s=.42, g=.02, p=0.):
    """Defter yaprağı: parmak kenarı bulur, yaprak havalanır, öbür yana yatar. Her yaprak başka."""
    a = rg.uniform(.55, 1.25); m = int(.07*SR); u = np.linspace(0, 1, m); ef(alcak(bant(gur(m), 700, 2100, 1), 2100)*np.sin(np.pi*u)**2, t-.05, g*.40*a, p+.1, .2)
    s = s*rg.uniform(.85, 1.25); m = int(s*SR); u = np.linspace(0, 1, m); n = int(s*15)+4; k = _yum(np.interp(u, np.linspace(0, 1, n), rg.uniform(.25, 1, n)), 700)[:m]; f = rg.uniform(.85, 1.2); ef(alcak(bant(gur(m), 300*f, 1300*f, 1), 1400*f)*k*np.sin(np.pi*u**.85)**1.5*1.15, t, g, p, .24); m = int(.16*SR); u = np.arange(m)/SR; ef(alcak(bant(gur(m), 190, 620, 1), 700)*(1-np.exp(-u/.008))*np.exp(-u*34), t+s*.86, g*.75*a, p-.12, .24)
# ---- on üçüncü geçiş: nesneler gerçek kayıttan. Hesapla üretilen perde, kaşık, soluk, adım, kâğıt, böcek tek başına dinletilince tanınmadı (etiketiyle bile 10 üzerinden 0–3); gerçek kayıt 8–10 aldı.
# Kesitleri kayit.py hazırlar; çağrılar ve saniyeler değişmedi. Hesapla kalanlar aynı sınavda ya da resimle birlikte öne geçenler: kılıç, ok, kaşık, sürgü, halıya düşen tahta, ova yeli, kapı, dörtnal, küçük kanat.
# İkinci ders: kayıt ne kadar az ellenirse o kadar iyi. Kısa kesilen, zarfı değiştirilen, hızı ya da yankısı oynanan kesitler aynı kaydın doğal hâlinden 4–5 puan aşağıda kaldı.
import kayit as _ky, calgi as _cg
_H = {n: globals()[n] for n in ('perde_', 'at_nefes', 'kanat_s', 'kir_s', 'kasik_s', 'hali_s', 'yaz_s', 'kagit_s')}                                                                                        # hesapla yapılan hâlleri: resimle birlikte kör dinletmede öne geçtikleri yerde duruyorlar
_GEZ = {}
def _sira(ad, n, t):
    """Kesitler sırayla gelir, aynısı arka arkaya çalmaz; her bölüm kendi başından sayar."""
    iz = _cg.IZ.get('ef')
    if _GEZ.get('_') is not iz or not _GEZ: _GEZ.clear(); _GEZ['_'] = iz
    _GEZ[ad] = (_GEZ[ad]+1 if ad in _GEZ else int(t*10)) % n; return _GEZ[ad]
def _hiz(x, h): return x if h == 1. else np.interp(np.arange(int(len(x)/h))*h, np.arange(len(x)), x)
def _orn(ad, t, g, p=0., y=.1, hiz=1., i=None, pes=None, tiz=None):
    """Gerçek kayıttan bir kesit, olduğu gibi; vuruşu tam t'ye düşer. hiz: çalma hızı (yavaş: daha büyük, daha ağır); pes, tiz: alttan ve üstten süzgeç (uzaklık)."""
    K = _ky.al(ad); x, v = K[_sira(ad, len(K), t) if i is None else i % len(K)]; x = _hiz(x, hiz); x = yuksek(x, pes) if pes else x; x = alcak(x, tiz) if tiz else x; ef(x, t-v/hiz/SR, g, p, y)
def _ak(ad, t, s, g, p=0., y=.08, a=0., i=0, hiz=1., giris=.05, cikis=.4, pes=None, tiz=None):
    """Kaydın kendi akışından s saniye, a. saniyesinden: iç dengesine dokunulmaz, yalnız uçları yumuşar."""
    x = _hiz(_ky.al(ad)[i][0][int(a*SR):int((a+s*hiz)*SR)], hiz); x = yuksek(x, pes) if pes else x; x = alcak(x, tiz) if tiz else x; ef(x*zarf(len(x), giris, min(cikis, .5*len(x)/SR)), t, g, p, y)
DNK = dict(perde=1.8, at=1.4, kumas=1.17, kagit=2.2, sayfa=1.2, kir=2., kar=.72, yuru=.42, kanat=.46, saka=4.1, kus=3.9, kumru=7.5, kalem=.27, gece=.75, mir=.5, kase=3.4, gicir=1.9, cadir=.95, bez=1.24, cek=1.33, muhur=2.7, esele=.7)        # eski sesle aynı g'de aynı duyulsun (ölçüldü)
_YER = dict(perde=.50, at=.72, kumas=.80, kagit=.85, sayfa=.65, kar=.80, yuru=.90, kanat=.80, saka=.85, kalem=.42, gece=.60, mir=.80, cadir=.45, esele=.72, gicir=.85)                     # yakın mikrofondan uzağa: filmde aynı gürlükte çalan gerçek ses 'yapıştırılmış' duyuluyor
DNK = {k: v*_YER.get(k, 1.) for k, v in DNK.items()}
def perde_(t, s=1.2, g=.03, p=0., otur=1.):
    """Çadırın ağır perdesi: kalın bez tek hamlede kayar. Kısık olanı yalnız yelde kımıldayan bezdir. otur 0: altı süzülür, hiçbir yerinde vuruş duyulmaz."""
    if g < .016: _ak('bez', t, min(1.85, s+.7), g*DNK['bez'], p, .05, hiz=.75, giris=.4, cikis=.7, tiz=1700)
    else: _H['perde_'](t, s, g*.40, p, otur*.6); _orn('perde', t-.03, g*DNK['perde'], p, .22, hiz=float(np.clip(1.3/s, .92, 1.12)), pes=None if otur else 200, tiz=3000)
def at_nefes(t, g=.12, p=0., boy=1., s=None, kes=0, i=None):
    """At burnundan solur: dudakları titreten kısa, yumuşak bir soluk. boy: büyük at daha pes. Binek taşında ürken iki at hesapla yapılan: gerçek kaydın serti kişneme sanıldı."""
    if 299 < t < 307.5: _H['at_nefes'](t, g, p, boy, s, kes)
    else: _orn('soluk3', t-.25, g*DNK['at'], p, .05, hiz=boy**-.4*rg.uniform(.95, 1.05), tiz=6000)
_KMS = ((.05, 1.50), (.90, 1.45), (0., 2.30))                                                                                                         # kaftan kaydında hareketlerin başı, süresi
def kumas(t, s=.8, g=.05, p=0.):
    """Kumaş: omza oturan kalın bir kaftan; kayıt biraz ağırlaştırılmış, tizi kısık (ince ve parlak olanı naylon sanılıyor)."""
    a, m = _KMS[2 if s >= 1.3 else _sira('kumas', 2, t)]; n = float(np.clip(s*1.6, .60, m)); _ak('kumas', t-.08, n, g*DNK['kumas'], p, .05, a, hiz=.90*rg.uniform(.97, 1.05), cikis=.45*n, tiz=3800)
_KGT = (('kagit', 0, .05, 2.15), ('kagit2', 0, .05, 1.48), ('kagit', 1, .05, 1.52), ('kagit', 0, .95, 1.25))
def kagit_s(t, s=.7, g=.06, p=0.):
    """Kâğıt: katları açılan bir mektup, baştan sona. Çok kısası parmağın kâğıda değişidir."""
    if 886 < t < 898: _H['kagit_s'](t, s, g, p); return                                                                                             # 'Merhum oğlum': yazan el yok, kâğıt da kalem de hesaptan; orada hafif olan kazandı
    if s < .3: _ak('kagit', t, .42, g*DNK['kagit'], p, .05, (.12, .95, .30)[_sira('kgtk', 3, t)], giris=.04, cikis=.25); return
    ad, i, a, m = _KGT[_sira('kagit', 4, t)]; n = float(np.clip(s*1.9, .8, m)); _ak(ad, t-.05, n, g*DNK['kagit'], p, .06, a, i, cikis=.4*n)
def sayfa_s(t, s=.42, g=.02, p=0.):
    """Defter yaprağı döner: kalın kâğıt yavaşça kalkar, yumuşakça yerleşir."""
    _orn('sayfa', t-.16, g*DNK['sayfa'], p, .06, hiz=.9*rg.uniform(.95, 1.06), tiz=3600)
def kasik_s(t, g=.16, p=0., tiz=1.):
    """Tahta kaşık sofraya konur: hesaptan. Resimle birlikte dinletilince iki sırada da bu kazandı (gerçek kaydı örtünün üstüne konmuş gibi boğuktu); bir adım geriye alındı."""
    _H['kasik_s'](t, g*.90, p, tiz)
def hali_s(t, g=.1, p=0.):
    """Halıya düşen tahta. Hesapla yapılan vuruşun perdesi var: ne kadar kısılsa da altı dinlemenin altısında taşa ya da parkeye düşmüş gibi duyuldu. Büyük düşüş bu yüzden halıya basan yumuşak tabanın kaydı, küçültülmüş; tahtadan yalnız belli belirsiz bir tık kalır. Tıkı da silip büsbütün boğuklaştıran sürüm (2 Ocak) kör dinlemede iki sırada da kaybetti."""
    if g < .055: _H['hali_s'](t, g, p); return
    K = _ky.al('hali'); x = _hiz(K[_sira('halid', len(K), t)][0], 1.22*rg.uniform(.96, 1.05)); x = alcak(x, 620)[:int(.34*SR)].copy(); n = int(.014*SR); x[:n] *= np.linspace(0, 1, n)**1.3; x *= zarf(len(x), .001, .16); ef(x/np.sqrt((x*x).mean())*.034, t-.014, g, p, .10)
    m = int(.09*SR); u = np.arange(m)/SR; ef(alcak(np.sin(2*np.pi*610*u)+.5*np.sin(2*np.pi*940*u), 1100)*np.exp(-u*110)*(1-np.exp(-u/.002)), t, g*.022, p, .08)
def kir_s(t, g=.4, p=0.):
    """Tahta kaşık kırılır: gövdesi hesaptan (küçük, tok), kuru çıtırtısı kayıttan. Ondan önceki küçük çatırtılar yalnız hesap. Kamış kalem aynı sesin incesi."""
    _H['kir_s'](t, g, p)
    if g >= .03: _orn('kirik' if g > .08 else 'kirik2', t, g*DNK['kir']*.42, p, .14, hiz=1. if g > .08 else 1.25, i=0, tiz=6500)
def kase_s(t, g=.12, p=0.):
    """Dolu kâse sofraya konur: tok, çınlamaz."""
    _orn('kase', t, g*DNK['kase'], p, .12, i=0)
def cek_(t, s=.8, g=.03, p=0.):
    """Dolu kâse deri sofranın üstünde çekilir: koyu, yumuşak bir sürtünme. Tizi açıkken 'dijital vuuş' sanılıyordu."""
    _orn('cek', t, g*DNK['cek'], p, .04, hiz=float(np.clip(1.2/s, .9, 1.)), tiz=800)
def muhur_s(t, g=.25, p=0.):
    """Mühür kâğıda basılır: kuru, yumuşak, küçük."""
    _orn('muhur', t, g*DNK['muhur'], p, .10)
def adim_kar(t, g=.2, p=0., y=.12):
    """Karda, kuru toprakta adım; sırayla on üç ayrı adım."""
    u_ = 649 < t < 662; _orn('kar', t, g*DNK['kar']*rg.uniform(.82, 1.1)*(.76 if u_ else 1.), p, y*.3, hiz=rg.uniform(.95, 1.06), tiz=3200 if u_ else None)          # gecedeki nöbetçi uzakta: kısık, çıtırtısız
def adim_tas(t, g=.2, p=0., y=.35):
    """Çadırın halılarında yumuşak taban, sırayla yedi ayrı adım. Çocuğunki (1526) başka: küçük bir pıtırtı, altında halının sürtünmesi."""
    def ay(ad, hiz, tiz, atak): K = _ky.al(ad); x = _hiz(K[_sira(ad, len(K), t)][0], hiz).copy(); n = int(atak*SR); x = alcak(x, tiz); x[:n] *= np.linspace(0, 1, n)**1.5; return x/np.sqrt((x*x).mean())*.1
    if 920 < t < 939: a, b = ay('kilim', 1.35, 600, .018), ay('kar', 1.3, 2400, .025); n = min(len(a), len(b)); x = a[:n]+.35*b[:n]
    else: x = ay('hali', rg.uniform(.97, 1.04), 850, .026)
    ef(x, t-.01, g*DNK['cadir']*rg.uniform(.85, 1.08), p, y*.6)
_ADM = np.array((.15, .51, .89, 1.26, 1.65, 2.04, 2.40, 2.77, 3.11, 3.49, 3.90, 4.27, 4.64))                                                             # yürüyen at kaydında ayakların yere bastığı anlar
def atyuru(t, s, g=.04, p0=0., p1=0., d=1.16, e=None, tiz=None):
    """Yürüyen at: toprakta gerçek bir atın kendi yürüyüşü; ayaklar arası tempoya göre kısalır, yerin hışırtısı hiç kesilmez."""
    x0 = _ky.al('yuru')[0][0]; q = d/4; N = int(s*SR); y = np.zeros(N+SR); k = int(t*3) % 3*4; z = 0.
    while z < s:
        b0, b1 = _ADM[k], _ADM[k+1]; h = float(np.clip((b1-b0)/q, 1., 1.12)); x = _hiz(x0[int((b0-.05)*SR):int((b1+.06)*SR)], h); n = min(len(x), int((q+.07)*SR)); w = zarf(n, .035, .06); i = int(z*SR); m = min(n, len(y)-i); y[i:i+m] += (x[:n]*w)[:m]; z += q*rg.uniform(.97, 1.03); k = (k+1) % 12
    v = np.linspace(0, 1, 60); y = y[:N]*np.interp(np.linspace(0, 1, N), v, [e(u) if e else min(1., .4+u/.2, .35+(1-u)/.25) for u in v])*zarf(N, .05, .25); y = alcak(y, tiz) if tiz else y; P = np.linspace(0, 1, N)
    if p0 == p1: ef(y, t, g*DNK['yuru'], p0, .04)
    else: ef(y*(1-P), t, g*DNK['yuru'], p0, .04); ef(y*P, t, g*DNK['yuru'], p1, .04)
def esele(t, g=.03, p=0., i=0):
    """At huysuzlanır: ayağını yere vurur, toprağı eşeler."""
    _orn('esele', t, g*DNK['esele'], p, .04, i=i)
def kanat_s(t, s=.6, g=.05, p=0., hz_=15, y=.5):
    """Küçük kuşların çırpışı hesaptan: kayıttaki kanat serçe için fazla iri. Uzun süreni ağır çırpan büyük kuştur, o kayıttan."""
    if hz_ < 9: _ak('kanat', t, min(s, 1.5), g*.72*DNK['kanat'], p, .05, 0., 1, hiz=.78, giris=.15, cikis=.5)
    else: _H['kanat_s'](t, s, g*(.84 if 155 < t < 165 else 1.), p, hz_, y)
def kanat_ince(t, s=.45, g=.03, p=0., p1=None, hz_=18):
    """Serçe eyerden kalkar: ince, kuru, hızlı bir pır; uzaklaşırken söner. Pes çırpış, kapalı çadırın önünde içeriden gelen boğuk bir boğuşma sanıldı; burada altı yok."""
    r = np.random.default_rng(int(t*31)); n = int(s*hz_); q = t; p1 = p if p1 is None else p1
    for i in range(n): v = i/max(1, n-1); m = int(.036*SR); u = np.linspace(0, 1, m); x = gur(m); ef((bant(x, 850, 2100, 1)+.42*bant(x, 2100, 4300, 1))*np.sin(np.pi*u**.8)**1.8, q, g*(1-.78*v)*min(1., .55+.3*i)*r.uniform(.72, 1.1), p+(p1-p)*v, .03); q += r.uniform(.90, 1.12)/hz_*(1+.18*v)
def saka(t, g=.02, p=0., tohum=1):
    """Bahçede ötücü kuş: her seferinde başka bir cümle."""
    _orn('kus', t, g*DNK['saka'], p, .10, hiz=.96+.015*(tohum % 5), i=tohum*5, tiz=7500)
def kus(t, g=.05, p=0., n=3):
    """Eyere konan kuş, birkaç adım ötede: iki kısa ses. Açık havada yankısı yok."""
    _orn('cik', t, g*DNK['kus'], p, .03)
def kumru(t, g=.03, p=0.):
    """Pencerede kumru."""
    _orn('kumru', t, g*DNK['kumru'], p, .10)
def cirpi(t, s, g=.012):
    """Uzakta böcekler, kat kat; iki yanda iki ayrı yerden. Tizi kısık: uzaktalar."""
    for i, p in enumerate((-.65, .65)): n = min(s, 27.5); _ak('gece', t, n, g*DNK['gece'], p, .03, (t*3.7) % max(.1, 28-n), i, giris=min(1.6, s/3), cikis=min(1.8, s/3), tiz=3800)
def mir(t, s, g=.05, p=0., f0=118, tohum=1, fis_=False):
    """Uzaktan gelen kalabalık uğultusu: sesler birbirine karışır, söz seçilmez."""
    _ak('ugultu', t, s+.6, g*DNK['mir'], p, .03, (tohum*2.9) % 18, giris=.5, cikis=.8, tiz=1300)
def gicir(t, s=.8, g=.1, p=0., f=230, y=.4):
    """Eyer derisi bir kez gıcırdar."""
    _orn('deri', t, g*DNK['gicir'], p, .05, i=0)
_KLM = ((.05, .50), (.32, .43), (.60, .48), (.86, .34), (.95, .36), (1.08, .44), (1.36, .44), (1.60, .24), (.60, .22))                                   # kalem kaydında çekiş öbekleri: (baş, süre)
def yaz_s(t0, t1, x0, x1, h=27, tohum=1, g=.010, p=.2, v=1., bati=False):
    """Yazan elin sesi: her kelimeye kayıttan bir çekiş öbeği, kendi temposuyla; kelime arasında kalem kalkar, susar. Kelimelerin yeri karedeki satırdan."""
    if 886 < t0 < 898 or (h == 40 and 509 < t0 < 512): _H['yaz_s'](t0, t1, x0, x1, h, tohum, g, p, v, bati); return                                    # satırların kendiliğinden belirdiği iki yer: yazan el görünmüyor, ses de belli belirsiz
    B = (_bati if bati else _satir)(x0, x1, h, tohum); top = sum(w for w, _ in B)*v; T = t1-t0; r = np.random.default_rng(tohum*7+3); q = 0.; W = []; a_ = None; son_ = -1
    for w, P in B+[(0., None)]:
        if P is not None and q < top: a_ = q if a_ is None else a_
        elif a_ is not None: W.append((a_/top*T, min(q, top)/top*T)); a_ = None
        q += w
    for a, b in W:
        z = a
        while z < b-.10:
            K = [i for i in range(len(_KLM)) if i != son_ and _KLM[i][1] < (b-z)*1.3+.04] or [len(_KLM)-1]; i = K[int(r.integers(len(K)))]; son_ = i; a1, n = _KLM[i]; hz_ = r.uniform(.94, 1.08); _ak('kalem', t0+z, n/hz_, g*DNK['kalem']*r.uniform(.62, 1.08), p, .10, a1, hiz=hz_, giris=.012, cikis=.03, tiz=4300); z += n/hz_+r.uniform(.07, .20)
__all__ = [n for n in globals() if not n.startswith('__')]
