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
    while q < t+s:
        d = r.uniform(.11, .24); m = int(d*SR); u = np.arange(m)/SR; f = f0*r.uniform(.88, 1.16)*(1-.12*u/d); a, b = r.choice([310, 420, 560, 680]), r.choice([900, 1250, 1700, 2100]); n = gur(m)
        x = n if fis_ else 2*((np.cumsum(np.full(m, f))/SR) % 1)-1+.08*n; ef((bant(x, a*.8, a*1.2)+.6*bant(x, b*.88, b*1.12)+(.22*bant(n, 1900, 3800) if fis_ else 0))*np.sin(np.pi*u/d)**(1.3 if fis_ else .7), q, g*(.6 if fis_ else 1)*r.uniform(.6, 1), p, .2); q += d*r.uniform(.9, 1.15)+(.25 if r.random() < .13 else 0)
def bagir(t, g=.12, p=0., f0=190, s=.5):
    m = int(s*SR); u = np.linspace(0, 1, m); f = f0*(1+.35*np.sin(np.pi*u**.6)); x = 2*((np.cumsum(f)/SR) % 1)-1; ef((bant(x, 520, 900)+.8*bant(x, 1150, 1700)+.35*bant(x, 2500, 3300))*np.sin(np.pi*u)**.5, t, g, p, .8)
def kus(t, g=.05, p=0., n=3):
    """Serçe: kısa cik."""
    for i in range(n):
        m = int(.075*SR); u = np.linspace(0, 1, m); f = 3900+1500*np.sin(np.pi*u*1.3)+rg.uniform(-200, 200); ef((np.sin(2*np.pi*np.cumsum(f)/SR)+.3*np.sin(4*np.pi*np.cumsum(f)/SR))*np.sin(np.pi*u)**1.2, t+i*rg.uniform(.13, .19), g*rg.uniform(.7, 1), p, .35)
def ari_s(t, s, g=.05, p0=-.6, p1=.6, f=168):
    """Tombul bir arı: alçak, yumuşak vızıltı."""
    g = g*.62
    m = int(s*SR); u = np.linspace(0, 1, m); r = np.interp(np.arange(m), np.linspace(0, m, int(s*7)+3), rg.normal(0, 1, int(s*7)+3)); ph = np.cumsum(f*(1+.035*r))/SR; x = alcak(bant(2*(ph % 1)-1, 150, 1100, 1), 1300)*(1+.18*np.sin(2*np.pi*9*u*s)); z = np.sin(np.pi*u)**.5
    ef(x*z*(1-u), t, g, p0, .1); ef(x*z*u, t, g, p1, .1)
def trampet(t, s, g=.2, d=.062, art=0.):
    """Kılıf gibi gergin: sürekli vuruş."""
    q = t; i = 0
    while q < t+s:
        m = int(.16*SR); u = np.arange(m)/SR; k = (q-t)/s; ef((bant(gur(m), 1600, 7800)*np.exp(-u*30)*.8+np.sin(2*np.pi*(182+60*np.exp(-u*60))*u)*np.exp(-u*32))*.8, q, g*(1+art*k)*(1.25 if i % 8 == 0 else rg.uniform(.6, .85)), rg.uniform(-.12, .12), .5); q += d*rg.uniform(.94, 1.06); i += 1
def vurus(t, g=.3, y=.5): m = int(.7*SR); u = np.arange(m)/SR; ef(np.sin(2*np.pi*(62+70*np.exp(-u*34))*u)*np.exp(-u*7)+.35*bant(gur(m), 90, 700)*np.exp(-u*26), t, g, 0, y)          # büyük davul
def kalp(t, g=.16): vurus(t, g, .1); vurus(t+.24, g*.6, .1)
def kagit_s(t, s=.7, g=.06, p=0.):
    m = int(s*SR); k = np.interp(np.arange(m), np.linspace(0, m, int(s*38)+3), rg.uniform(0, 1, int(s*38)+3)**2.4); ef(bant(gur(m), 1400, 9000)*k*np.sin(np.pi*np.linspace(0, 1, m))**.5, t, g, p, .15)
def kumas(t, s=.8, g=.05, p=0.): m = int(s*SR); k = np.interp(np.arange(m), np.linspace(0, m, 9), rg.uniform(.2, 1, 9)); ef(bant(gur(m), 350, 3200)*k*np.sin(np.pi*np.linspace(0, 1, m))**1.2, t, g, p, .15)
def muhur_s(t, g=.25, p=0.): m = int(.35*SR); u = np.arange(m)/SR; ef(np.sin(2*np.pi*(94+50*np.exp(-u*50))*u)*np.exp(-u*22)+.4*bant(gur(m), 300, 1800)*np.exp(-u*55), t, g, p, .3)
def cekic(t, g=.2, p=0.):
    m = int(1.6*SR); u = np.arange(m)/SR; ef(sum(w*np.sin(2*np.pi*f*u+i)*np.exp(-u*d) for i, (f, w, d) in enumerate(((742, 1, 5), (1267, .8, 7), (2113, .7, 9), (3391, .5, 14), (5120, .3, 22))))*.35+bant(gur(m), 1200, 6000)*np.exp(-u*90), t, g, p, .7)
def zincir_s(t, s=.8, g=.06, p=0.):
    q = t
    while q < t+s: f = rg.uniform(2400, 5200); m = int(.09*SR); u = np.arange(m)/SR; ef(sum(np.sin(2*np.pi*f*k*u)*np.exp(-u*(50+20*i)) for i, k in enumerate((1, 1.47, 2.09)))*.4, q, g*rg.uniform(.4, 1), p+rg.uniform(-.2, .2), .3); q += rg.uniform(.025, .10)
def tufek(t, g=.12, p=0.): ef(bant(gur(int(.05*SR)), 900, 5000)*np.exp(-np.linspace(0, 6, int(.05*SR))), t, g, p, .4); m = int(.2*SR); u = np.arange(m)/SR; ef((np.sin(2*np.pi*1820*u)+.6*np.sin(2*np.pi*2870*u))*np.exp(-u*38)*.5, t+.015, g, p, .4)
def tikirti(t, s, g=.05, p=0., d=.085):
    """Titreyen tüfeğin kayış halkası."""
    q = t
    while q < t+s: m = int(.05*SR); u = np.arange(m)/SR; ef(np.sin(2*np.pi*rg.uniform(3000, 3900)*u)*np.exp(-u*85), q, g*rg.uniform(.3, 1)*np.sin(np.pi*(q-t)/s)**.5, p, .15); q += d*rg.uniform(.6, 1.5)
def bilya(t, s, g=.07):
    """Rulet: dönen top, yavaşlar, zıplar, oturur."""
    m = int(s*SR); u = np.linspace(0, 1, m); w = np.sin(2*np.pi*np.cumsum(5.2*(1-.75*u))/SR); ef(bant(gur(m), 700, 3600)*(.55+.45*w)*(1-u)**.5*np.minimum(1, u*12), t, g, 0, .2); ef(bant(gur(m), 1500, 5200)*(.5-.5*w)*(1-u)**.8*np.minimum(1, u*12)*.6, t, g, .5, .2); q = t+s*.78; d = .20
    while d > .03: ef(bant(gur(int(.03*SR)), 1800, 7000)*np.exp(-np.linspace(0, 6, int(.03*SR))), q, g*2.2*(d/.2)**.5, .1, .3); q += d; d *= .78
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
UNLU = {'a': ((690, 1., 110), (1130, .7, 130), (2550, .35, 190), (3300, .20, 240)), 'e': ((470, 1., 90), (1750, .55, 150), (2500, .40, 190), (3350, .20, 240)), 'o': ((460, 1., 90), (840, .8, 110), (2500, .22, 190), (3200, .14, 240)), 'm': ((250, 1., 90), (1050, .10, 160), (2200, .05, 200), (3000, .02, 240))}
def ses_kis(n, t, s, g=.08, p=0., y=.45, u_=None):
    """Hücrede bağıra bağıra söylenen şarkı: tek erkek sesi, 'la ley lo' diye; her nota dille başlar, ünlü değişir, ses gülümser."""
    m = int((s+.10)*SR); u = np.arange(m)/SR; q = hz(n); say = int(round(t*7+mid(n)*3)); un = UNLU[u_ or 'aaeoaeao'[say % 8]]; f = q*(1-.045*np.exp(-u*22))*(1+.016*np.sin(2*np.pi*5.7*u)*np.minimum(1, np.maximum(0, u-.12)/.22)); ph = 2*np.pi*np.cumsum(f)/SR; x = np.zeros(m); d = np.clip((u-.035)/.05, 0, 1); d = d*d*(3-2*d)                                   # d: 'l'den ünlüye
    for k in range(1, int(min(34, 5200/q))):
        w = lambda F: sum(a*np.exp(-((k*q-c)/b)**2) for c, a, b in F)+.012; x += np.sin(ph*k+k)*(w(un)*d+.55*w(UNLU['m'])*(1-d))*k**-.12
    z = zarf(m, .03, .10)*(1-.22*np.clip(u/max(.1, s), 0, 1)); koy((x+.04*bant(gur(m), 900, 4000))*z*.10, t, g, p, y, 'ef')
