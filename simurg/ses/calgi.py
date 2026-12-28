"""Simurg'un sesleri: Atlantis'in hesapla üretilen çalgıları + koma aralıkları (E4-40 = 40 sent pes), kuş sesleri, kanat, çini tıkırtısı. Dış varlık yok, ezgiler özgün."""
import os, sys, re, importlib.util, numpy as np
_y = os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', '..', 'atlantis', 'ses', 'calgi.py'); _s = importlib.util.spec_from_file_location('calgi_su', _y); _m = importlib.util.module_from_spec(_s); _s.loader.exec_module(_m)
def _mid(s): q = re.match(r'([A-G])([#b]?)(\d)([+-]\d+)?$', s); return _m.NT[q[1]]+(1 if q[2] == '#' else -1 if q[2] == 'b' else 0)+12*(int(q[3])+1)+(int(q[4])/100 if q[4] else 0)
_m.mid = _mid
globals().update({k: v for k, v in vars(_m).items() if not k.startswith('__')}); mid = _mid

def tel_(n, t, g=.3, p=0., s=3.2, sert=.42): koy(tel(n, s, sert), t, g, p, .5)
def kanun(ns, t0, dt, g=.2, p=-.2, sert=.62):                                            # parlak kısa tel; None es
    for i, n in enumerate(ns):
        if n: koy(tel(n, 1.9, sert), t0+i*dt+rg.normal(0, .003), g*(1.15 if i % 4 == 0 else .85), p+.2*np.sin(i*.9), .42)
def titret(n, t0, s, g=.12, p=0., hiz=13): [koy(tel(n, .9, .6), t0+i/hiz+rg.normal(0, .004), g*np.sin(np.pi*(i+.5)/(s*hiz))**.7, p, .4) for i in range(int(s*hiz))]
def tik(t0, g=.10, p=0., f=2300, y=.25):                                                 # sırlı karoya tırnak
    m = int(.09*SR); u = np.arange(m)/SR; x = sum(a*np.sin(2*np.pi*f*r*u+r)*np.exp(-u*k) for r, a, k in ((1, 1, 70), (1.71, .6, 95), (2.63, .35, 130)))+bant(rg.normal(0, 1, m), 3000, 9000)*np.exp(-u*420)*.5; ef(x/1.8, t0, g, p, y)
def tikirti(t0, s, n, g=.07, a=1500, b=3300, us=1.): [tik(t0+s*rg.random()**us, g*rg.uniform(.35, 1), rg.uniform(-.8, .8), rg.uniform(a, b)) for _ in range(n)]
def civ(t0, f0, f1, s=.09, g=.12, p=0., y=.35, titre=0., hz_=28., h2=.18):               # tek cıvıltı: kayan ıslık
    m = int(s*SR); u = np.linspace(0, 1, m); f = f0*(f1/f0)**u*(1+titre*np.sin(2*np.pi*hz_*u*s)); ph = 2*np.pi*np.cumsum(f)/SR; ef((np.sin(ph)+h2*np.sin(2*ph))*np.sin(np.pi*u)**.6/1.2, t0, g, p, y)
def civilti(t0, s, n, g=.08):                                                            # kalabalık
    for _ in range(n):
        t = t0+s*rg.random(); f = rg.uniform(1900, 4600); p = rg.uniform(-.85, .85); k = rg.integers(1, 5); q = rg.uniform(.6, 1.6); d = rg.uniform(.05, .11); G = g*rg.uniform(.3, 1); [civ(t+i*d*1.6, f, f*q, d, G, p) for i in range(k)]
def bulbul(t0, s, g=.13, p=.25):                                                         # uzun ıslıklar, sonra hızlı şakıma
    t = t0; i = 0
    while t < t0+s-.3:
        if i % 3 == 0:
            for j in range(3): civ(t, 2350, 2500, .26, g*(.35+.3*j), p, .6); t += .33
        elif i % 3 == 1:
            f = rg.uniform(2600, 3400)
            for j in range(9): civ(t, f*1.25, f*.85, .055, g*.9, p, .5, h2=.3); t += .072
            t += .1
        else: civ(t, 3100, 4300, .13, g, p, .5); civ(t+.15, 4300, 2300, .22, g, p, .5, .03, 36); t += .5
        i += 1
def huthut(t0, n=3, g=.30, p=0.):                                                        # hüp hüp hüp
    for i in range(n): m = int(.13*SR); u = np.linspace(0, 1, m); f = 520*(1-.10*u); ph = 2*np.pi*np.cumsum(f)/SR; ef((np.sin(ph)+.22*np.sin(2*ph)+.06*np.sin(3*ph))*np.sin(np.pi*u)**.5, t0+i*.215, g*(.8 if i == 0 else 1), p, .6)
def vak(t0, g=.2, p=.2, s=.17):                                                          # ördek
    m = int(s*SR); u = np.linspace(0, 1, m); f = 235*(1-.22*u); ph = 2*np.pi*np.cumsum(f)/SR; x = np.sign(np.sin(ph))*.5+((ph/(2*np.pi)) % 1-.5); x = bant(x, 700, 1500)*1.6+.5*bant(x, 2100, 3100); ef(x*np.sin(np.pi*u**.7)**.6, t0, g, p, .3)
def baykus(t0, g=.26, p=0.):
    for d, s, f in ((0, .34, 372), (.62, .16, 366), (.86, .55, 360)): m = int(s*SR); u = np.linspace(0, 1, m); ph = 2*np.pi*np.cumsum(f*(1+.03*np.sin(np.pi*u)))/SR; ef((np.sin(ph)+.12*np.sin(2*ph)+.10*bant(rg.normal(0, 1, m), 300, 700))*np.sin(np.pi*u)**.7, t0+d, g, p, .75)
def kanat(t0, g=.16, p=0., s=.13, a=220, b=1500): m = int(s*SR); u = np.linspace(0, 1, m); ef(bant(rg.normal(0, 1, m), a, b)*np.sin(np.pi*u)**1.5/2, t0, g, p, .2)
def kanatlar(t0, s, n, g=.1, hiz=6.5):                                                   # n kuş, s saniye çırpar
    for _ in range(n): t = t0+rg.uniform(0, .3); p = rg.uniform(-.8, .8); h = hiz*rg.uniform(.8, 1.3); G = g*rg.uniform(.4, 1); [kanat(t+i/h, G, p) for i in range(int(s*h))]
def zil(t0, g=.06, p=0., n=5): [cin(('E6', 'A6', 'B6', 'G#6')[i % 4], t0+i*.055+rg.random()*.02, g*rg.uniform(.5, 1), .8, p) for i in range(n)]
def kudum(t0, dt, kalip, g=.24):                                                         # D düm, t tek, k ke, . es
    for i, k in enumerate(kalip):
        if k == 'D': def_(t0+i*dt, g, 0, -.12)
        elif k == 't': def_(t0+i*dt, g*.62, 1, .2)
        elif k == 'k': def_(t0+i*dt, g*.36, 1, .3)
