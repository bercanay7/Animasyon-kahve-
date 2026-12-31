"""Meydanın, yazın ve evlerin sesleri; hepsi hesapla."""
from calgi import *
def _es(m, *P): return np.interp(np.arange(m)/m, [p[0] for p in P], [p[1] for p in P])
def uultu(t, s, g=.05, tohum=3, p=.6, yukari=1.):
    """Kalabalık: anlaşılmayan bir uğultu (ses yolu biçimlenmiş gürültü, hece hızında)."""
    m = int(s*SR); r = np.random.default_rng(tohum)
    for k, pp in enumerate((-p, -.2, .25, p)):
        x = r.normal(0, 1, m); y = sum(bant(x, f*.86, f*1.16)*w for f, w in ((r.uniform(300, 460)*yukari, 1), (r.uniform(850, 1300)*yukari, .55), (r.uniform(2200, 2700), .16))); h = np.interp(np.arange(m), np.linspace(0, m, int(s*5)+4), r.uniform(.15, 1, int(s*5)+4)**1.6); ef(y*h*zarf(m, min(1.2, s/3), min(1.5, s/3)), t, g*.6, pp, .3)
def mir(t, s, g=.05, p=0., f0=118, tohum=1, fis_=False):
    """Bir kişinin mırıltısı: sözü yok, ezgisi var. fis_: fısıltı."""
    r = np.random.default_rng(tohum); q = t
    if fis_:                                                                              # fısıltı: tek solukta dalgalanan yumuşak hava; hece başı sert değil, tizi kısık
        m = int(s*SR); h = np.interp(np.arange(m), np.linspace(0, m, int(s*7)+4), r.uniform(.12, 1, int(s*7)+4)); h = np.convolve(h, np.ones(1600)/1600, 'same'); n = gur(m); x = bant(n, 520, 1100, 1)+.55*bant(n, 1200, 2100, 1); ef(alcak(x, 2400)*h*zarf(m, .3, .5), t, g*.30, p, .3); return
    while q < t+s:
        d = r.uniform(.11, .24); m = int(d*SR); u = np.arange(m)/SR; f = f0*r.uniform(.88, 1.16)*(1-.12*u/d); a, b = r.choice([310, 420, 560, 680]), r.choice([900, 1250, 1700, 2100]); n = gur(m)
        x = n if fis_ else 2*((np.cumsum(np.full(m, f))/SR) % 1)-1+.08*n; ef((bant(x, a*.8, a*1.2)+.6*bant(x, b*.88, b*1.12)+(.12*bant(n, 1900, 3000, 1) if fis_ else 0))*np.sin(np.pi*u/d)**(1.3 if fis_ else .7), q, g*(.36 if fis_ else 1)*r.uniform(.6, 1), p, .2); q += d*r.uniform(.9, 1.15)+(.25 if r.random() < .13 else 0)
def bagir(t, g=.12, p=0., f0=190, s=.5):
    m = int(s*SR); u = np.linspace(0, 1, m); f = f0*(1+.35*np.sin(np.pi*u**.6)); x = 2*((np.cumsum(f)/SR) % 1)-1; ef((bant(x, 520, 900)+.8*bant(x, 1150, 1700)+.35*bant(x, 2500, 3300))*np.sin(np.pi*u)**.5, t, g, p, .8)
def kus(t, g=.05, p=0., n=3):
    """Serçe: kısa cik."""
    for i in range(n):
        m = int(.075*SR); u = np.linspace(0, 1, m); f = 3900+1500*np.sin(np.pi*u*1.3)+rg.uniform(-200, 200); ef((np.sin(2*np.pi*np.cumsum(f)/SR)+.3*np.sin(4*np.pi*np.cumsum(f)/SR))*np.sin(np.pi*u)**1.2, t+i*rg.uniform(.13, .19), g*rg.uniform(.7, 1), p, .35)
def cello(n, t, s, g=.08, p=0., y=.4, atak=.05):
    """Hücrede söylenen şarkı viyolonsele verilir: yay darbeyle ısırır, sonra açılır; titreşim gecikerek başlar. İnsan sesini taklit etmez."""
    m = int((s+.16)*SR); u = np.arange(m)/SR; q = hz(n); r = np.random.default_rng(int(round(t*7+mid(n)*3)) % 9999); vb = 1+.0052*np.sin(2*np.pi*5.4*u+r.uniform(0, 6))*np.clip((u-.12)/.22, 0, 1); f = q*vb*(1-.010*np.exp(-u*30)); ph = 2*np.pi*np.cumsum(f)/SR; x = np.zeros(m); bas = np.exp(-u/.10)
    for k in range(1, int(min(34, 4200/q))):
        F = k*q; a = (1.*np.exp(-((F-240)/90)**2)+.85*np.exp(-((F-420)/130)**2)+.42*np.exp(-((F-900)/260)**2)+.30*np.exp(-((F-1500)/420)**2)+.22)/k**.9; x += a*np.sin(ph*k+r.uniform(0, 6))*(1+bas*min(1.2, .10*k))
    x = x/np.sqrt(np.mean(x*x)+1e-9)+bant(gur(m), 700, 2300, 1)*(.05+.22*bas); koy(alcak(x, 3000)*zarf(m, atak, .16)*(.82+.18*np.sin(np.pi*np.clip(u/max(.1, s), 0, 1)))*.16, t, g, p, y)
def ari_s(t, s, g=.05, p0=-.6, p1=.6, f=176):
    """Tombul bir arı: yuvarlak, sıcak vızıltı; yaklaşır, uzaklaşır."""
    m = int(s*SR); u = np.linspace(0, 1, m); w = lambda n, a: np.convolve(np.interp(np.arange(m), np.linspace(0, m, int(s*n)+3), rg.normal(0, a, int(s*n)+3)), np.ones(1200)/1200, 'same'); ph = 2*np.pi*np.cumsum(f*(1+w(5, .03)-.04*(u-.5)))/SR
    x = sum(np.sin(k*ph+k*k)*a for k, a in ((1, 1.), (2, .50), (3, .10), (4, .02)))*(1+w(14, .22)); z = np.sin(np.pi*u)**1.5*.115; ef(x*z*np.cos(u*np.pi/2), t, g, p0, .12); ef(x*z*np.sin(u*np.pi/2), t, g, p1, .12)
def kanat_s(t, s=.6, g=.05, p=0., hz_=15, y=.12):
    """Küçük kuşun kanat çırpışı: yumuşak, art arda hava vuruşları."""
    for i in range(int(s*hz_)): m = int(.045*SR); u = np.linspace(0, 1, m); ef(bant(gur(m), 380, 1900, 1)*np.sin(np.pi*u)**2, t+i/hz_, g*np.sin(np.pi*(i+.7)/(s*hz_+.6))**.5, p, y)
def trampet(t, s, g=.2, d=.062, art=0.):
    """Kılıf gibi gergin: sürekli vuruş."""
    q = t; i = 0
    while q < t+s:
        m = int(.16*SR); u = np.arange(m)/SR; k = (q-t)/s; ef((bant(gur(m), 1100, 4600)*np.exp(-u*24)*.62+(np.sin(2*np.pi*(176+60*np.exp(-u*60))*u)+.45*np.sin(2*np.pi*281*u+1)*np.exp(-u*12)+.25*np.sin(2*np.pi*402*u+2)*np.exp(-u*20))*np.exp(-u*24)*.9)*zarf(m, .0015, .05)*.50, q, g*(1+art*k)*(1.25 if i % 8 == 0 else rg.uniform(.6, .85)), rg.uniform(-.12, .12), .85); q += d*rg.uniform(.94, 1.06); i += 1
def vurus(t, g=.3, y=.5): m = int(.7*SR); u = np.arange(m)/SR; ef(np.sin(2*np.pi*(62+70*np.exp(-u*34))*u)*np.exp(-u*7)+.35*bant(gur(m), 90, 700)*np.exp(-u*26), t, g, 0, y)          # büyük davul
def kalp(t, g=.16): vurus(t, g, .1); vurus(t+.24, g*.6, .1)
def kagit_s(t, s=.7, g=.06, p=0.):
    m = int(s*SR); k = np.interp(np.arange(m), np.linspace(0, m, int(s*38)+3), rg.uniform(0, 1, int(s*38)+3)**2.4); ef(bant(gur(m), 1400, 9000)*k*np.sin(np.pi*np.linspace(0, 1, m))**.5, t, g, p, .15)
def kumas(t, s=.8, g=.05, p=0.): m = int(s*SR); k = np.interp(np.arange(m), np.linspace(0, m, 9), rg.uniform(.2, 1, 9)); ef(bant(gur(m), 260, 1900)*np.convolve(k, np.ones(2400)/2400, 'same')*np.sin(np.pi*np.linspace(0, 1, m))**1.6, t, g*.8, p, .2)
def muhur_s(t, g=.25, p=0.): m = int(.35*SR); u = np.arange(m)/SR; ef(np.sin(2*np.pi*(94+50*np.exp(-u*50))*u)*np.exp(-u*22)+.4*bant(gur(m), 300, 1800)*np.exp(-u*55), t, g, p, .3)
def cekic(t, g=.2, p=0.):
    m = int(1.6*SR); u = np.arange(m)/SR; ef(sum(w*np.sin(2*np.pi*f*u+i)*np.exp(-u*d) for i, (f, w, d) in enumerate(((742, 1, 5), (1267, .8, 7), (2113, .7, 9), (3391, .5, 14), (5120, .3, 22))))*.35+bant(gur(m), 1200, 6000)*np.exp(-u*90), t, g, p, .7)
def zincir_s(t, s=.8, g=.06, p=0.):
    q = t
    while q < t+s: f = rg.uniform(2400, 5200); m = int(.09*SR); u = np.arange(m)/SR; ef(sum(np.sin(2*np.pi*f*k*u)*np.exp(-u*(50+20*i)) for i, k in enumerate((1, 1.47, 2.09)))*.4, q, g*rg.uniform(.4, 1), p+rg.uniform(-.2, .2), .3); q += rg.uniform(.025, .10)
def tufek(t, g=.12, p=0.): ef(bant(gur(int(.05*SR)), 900, 5000)*np.exp(-np.linspace(0, 6, int(.05*SR))), t, g, p, .4); m = int(.2*SR); u = np.arange(m)/SR; ef((np.sin(2*np.pi*1820*u)+.6*np.sin(2*np.pi*2870*u))*np.exp(-u*38)*.5, t+.015, g, p, .4)
def tikirti(t, s, g=.05, p=0., d=.085):
    """Titreyen tüfeğin kayış halkası."""
    q = t; F = 1480.                                                                       # titreme dalga dalga gelir: birkaç hızlı değme, sonra duraklama
    while q < t+s:
        for j in range(int(rg.integers(3, 8))):
            if q >= t+s: break
            m = int(.09*SR); u = np.arange(m)/SR; f = F*rg.uniform(.96, 1.05); x = sum(w*np.sin(2*np.pi*f*r*u+i)*np.exp(-u*(48+26*i)) for i, (r, w) in enumerate(((1, .5), (1.59, .4), (2.31, .22))))+.7*bant(gur(m), 500, 2400)*np.exp(-u*130); ef(alcak(x, 3000), q, g*.62*rg.uniform(.35, 1)*np.sin(np.pi*(q-t)/s)**.5, p, .2); q += d*rg.uniform(.55, 1.15)
        q += rg.uniform(.16, .46)
def bilya(t, s, g=.07):
    """Rulet: dönen top, yavaşlar, zıplar, oturur."""
    m = int(s*SR); u = np.linspace(0, 1, m); w = np.sin(2*np.pi*np.cumsum(5.2*(1-.75*u))/SR); ef(bant(gur(m), 420, 1500, 1)*(.55+.45*w)*(1-u)**.5*np.minimum(1, u*4), t, g, 0, .2); ef(bant(gur(m), 900, 2200, 1)*(.5-.5*w)*(1-u)**.8*np.minimum(1, u*4)*.45, t, g, .5, .2); q = t+s*.78; d = .20
    while d > .03: ef(bant(gur(int(.04*SR)), 700, 3200)*np.exp(-np.linspace(0, 6, int(.04*SR))), q, g*1.5*(d/.2)**.5, .1, .35); q += d; d *= .78
def tahta(t, g=.2, p=0., n=1, d=.34):
    """Kapıya vurmak."""
    for i in range(n): m = int(.22*SR); u = np.arange(m)/SR; ef(np.sin(2*np.pi*(176+60*np.exp(-u*70))*u)*np.exp(-u*30)+.5*np.sin(2*np.pi*412*u)*np.exp(-u*48)+.4*bant(gur(m), 500, 3000)*np.exp(-u*80), t+i*d, g*(1-.12*(i % 2)), p, .5)
def ot(t, s, g=.03, p=0.): ruzgar(t, s, g, 1800, 6500, int(t*10) % 997+3, 0.)
def cirpi(t, s, g=.012):
    """Yaz: uzakta cırcır, yakında kuşlar."""
    m = int(s*SR); u = np.arange(m)/SR; ef(np.sin(2*np.pi*4300*u)*(np.sin(2*np.pi*31*u) > .2)*(np.sin(2*np.pi*1.7*u) > -.3)*zarf(m, 1, 1), t, g*.5, .7, .2); q = t+.3
    while q < t+s-.4: kus(q, g*rg.uniform(.6, 1.6), rg.uniform(-.8, .8), int(rg.integers(1, 5))); q += rg.uniform(.7, 2.2)
def pizz(n, t, g=.12, p=0., y=.3):
    q = hz(n); m = int(.9*SR); u = np.arange(m)/SR; koy(sum(np.sin(2*np.pi*q*i*u+i)*np.exp(-u*(5+3.2*i))/i**1.1 for i in range(1, 9))*np.minimum(1, u/.003)*.5, t, g, p, y)
UNLU = {'a': (660, 1080, 2420, 2900, 3500), 'e': (470, 1650, 2380, 2950, 3500), 'o': (440, 800, 2350, 2850, 3450), 'm': (240, 1000, 2100, 2800, 3400)}; BANT_ = (85, 100, 140, 170, 230)
def _yol(f, F): h = np.ones_like(f, dtype=float); [h.__imul__(c*c/np.sqrt((c*c-f*f)**2+(b*f)**2)) for c, b in zip(F, BANT_)]; return h
def ses_kis(n, t, s, g=.08, p=0., y=.45, u_=None):
    """Hücrede bağıra bağıra söylenen şarkı: tek erkek sesi, 'la ley lo' diye. Gırtlaktan çıkan darbe, ağız boşluğundan geçer; perde hafif oynar, nefesi duyulur."""
    m = int((s+.12)*SR); u = np.arange(m)/SR; q = hz(n); say = int(round(t*7+mid(n)*3)); r = np.random.default_rng(say % 9999); un = UNLU[u_ or 'aaeoaeao'[say % 8]]
    oy = np.convolve(np.interp(np.arange(m), np.linspace(0, m, int(s*9)+4), r.normal(0, .0045, int(s*9)+4)), np.ones(900)/900, 'same'); f = q*(1-.06*np.exp(-u*18))*(1+oy+.011*np.sin(2*np.pi*5.1*u+r.uniform(0, 6))*np.minimum(1, np.maximum(0, u-.16)/.25)); ph = 2*np.pi*np.cumsum(f)/SR; d = np.clip((u-.03)/.07, 0, 1); d = d*d*(3-2*d); K = np.arange(1, int(min(40, 4300/q))); A = _yol(K*q, un)*K**-1.; B = _yol(K*q, UNLU['m'])*K**-1.*.35; x = np.zeros(m)
    for k, a, b in zip(K, A, B): x += np.sin(ph*k+.35*k)*(a*d+b*(1-d))
    ne = bant(gur(m), 500, 2600, 1)*(.5+.5*np.sin(ph))*.10; x = (x/np.sqrt(np.mean(x*x)+1e-9)+ne)*(1+np.convolve(r.normal(0, 1, m), np.ones(700)/700, 'same')*1.2)
    koy(alcak(x, 3600)*zarf(m, .045, .12)*(1-.25*np.clip(u/max(.1, s), 0, 1))*.16, t, g, p, y, 'ef')
