"""Ankara'nın sesleri: Atlantis'in hesapla üretilen çalgıları + kopuz, davul, zurna, dikiş, bez, yırtık, gök gürültüsü; gerçek fil kayıtları (CC0, kayit.py). Ezgi özgün: Hüseyni, Türk aksağı (5/8)."""
import os, importlib.util, wave, numpy as np
_y = os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', '..', 'atlantis', 'ses', 'calgi.py'); _s = importlib.util.spec_from_file_location('calgi_su', _y); _m = importlib.util.module_from_spec(_s); _s.loader.exec_module(_m)
_mid = _m.mid; _m.mid = lambda s: _mid(s[:-1])-.36 if s[-1] == '-' else _mid(s)                                  # '-' : segâh, yarım sesten az pest
globals().update({k: v for k, v in vars(_m).items() if not k.startswith('__')})
# ezgi: (nota, süre) 5/8, sekizlik birim; 8 ölçü
EZ = [('E4', 2), ('E4', 1), ('F#4', 1), ('E4', 1), ('D4', 2), ('E4', 1), ('C4', 1), ('D4', 1), ('B3-', 2), ('C4', 1), ('D4', 1), ('B3-', 1), ('A3', 3), ('E4', 2), ('G4', 2), ('F#4', 1), ('E4', 2), ('D4', 1), ('E4', 1), ('F#4', 1), ('D4', 2), ('C4', 1), ('B3-', 1), ('C4', 1), ('B3-', 1), ('A3', 5)]
def okt(n, k): q = n[-1] == '-'; m = n[:-1] if q else n; return m[:-1]+str(int(m[-1])+k)+('-' if q else '')
def kopuz(n, t, g=.3, p=0., s=1.7, sert=.80, cift=True):
    x = tel(n, s, sert); koy(x, t, g, p, .28); (koy(tel(n, s, sert-.06), t+.011, g*.55, p+.18, .28) if cift else None)
def ezgi(t0, q, a=0, b=99, g=.26, p=.1, k=0, cal='kopuz', sus=()):
    """Ezgiyi çalar; q sekizlik süresi. Dönüş: bitiş."""
    t = t0; v = 0
    for n, d in EZ:
        if a*5 <= v < b*5:
            m = okt(n, k)
            if cal == 'kopuz': kopuz(m, t, g*(1.12 if v % 5 == 0 else .9), p); (kopuz(m, t+(d-1)*q, g*.5, p) if d >= 3 else None)
            elif cal == 'zurna': zurna(m, t, d*q*.94, g, p)
            elif cal == 'ney': ney(m, t, d*q*1.05, g, p)
            elif cal == 'cin': cin(m, t, g, 2.2, p)
            t += d*q
        v += d
    return t
def usul(t0, q, n, g=.3, vel=1.):
    """Türk aksağı: düm . tek . tek"""
    for i in range(n): t = t0+i*5*q; def_(t, g, 0, -.1); def_(t+2*q, g*.55, 1, .15); def_(t+4*q, g*.5, 1, .2); (def_(t+3*q, g*.35*vel, 0, 0) if vel > .5 else None); (def_(t+q, g*.22*vel, 1, .25) if vel > .8 else None)
def davul(t0, g=.6, p=0., f=52, s=.9):
    """Koca davul: tokmak ve deri."""
    m = int(s*SR); u = np.arange(m)/SR; x = np.sin(2*np.pi*(f+60*np.exp(-u*26))*u+.0)*np.exp(-u*5.2)+.4*np.sin(2*np.pi*f*1.59*u)*np.exp(-u*9)+bant(rg.normal(0, 1, m), 90, 700)*np.exp(-u*30)*.35; ef(np.tanh(1.5*x)/1.4, t0, g, p, .35)
def gumbur(t0, g=.8, s=2.2):
    """Yer sarsan adım: çok pes, tozlu."""
    m = int(s*SR); u = np.arange(m)/SR; x = np.sin(2*np.pi*(38+30*np.exp(-u*14))*u)*np.exp(-u*3.1)+.55*np.sin(2*np.pi*76*u)*np.exp(-u*6)+bant(rg.normal(0, 1, m), 60, 420)*np.exp(-u*7)*.5+bant(rg.normal(0, 1, m), 800, 4200)*np.exp(-((u-.10)/.12)**2)*.05; ef(np.tanh(1.8*x)/1.3, t0, g, 0, .3)
def zurna(n, t0, s, g=.06, p=.1):
    m = int(max(.12, s)*SR); u = np.arange(m)/SR; f = hz(n)*2**((-.5*np.exp(-u*30)+.22*np.sin(2*np.pi*5.6*u)*np.minimum(1, u/.25))/12); ph = 2*np.pi*np.cumsum(f)/SR; x = sum(a*np.sin(h*ph+h) for h, a in ((1, .5), (2, .9), (3, 1.), (4, .7), (5, .5), (6, .35), (7, .2))); x = bant(x, 500, 5200)*np.minimum(1, u/.012)*np.minimum(1, (s-u)/.03).clip(0); koy(x/3.2, t0, g, p, .5)
def dikis_s(t0, g=.16, p=0.):
    """İğne beze girer, iplik çekilir."""
    m = int(.03*SR); u = np.arange(m)/SR; ef(bant(rg.normal(0, 1, m), 900, 3200)*np.exp(-u*190), t0, g, p, .1); m = int(.13*SR); u = np.linspace(0, 1, m); ef(bant(rg.normal(0, 1, m), 2200, 8500)*np.sin(np.pi*u)**1.6/3, t0+.035, g*.7, p, .1)
def bez_s(t0, s=.9, g=.3, p=0., a=140, b=2400): m = int(s*SR); u = np.linspace(0, 1, m); r = np.interp(np.arange(m), np.arange(0, m, 900), rg.uniform(.35, 1, len(np.arange(0, m, 900)))); ef(bant(rg.normal(0, 1, m), a, b)*np.sin(np.pi*u**.7)**1.4*r/2.4, t0, g, p, .2)     # bezin şişip inmesi
def cirp(t0, g=.3, p=0.): m = int(.16*SR); u = np.arange(m)/SR; ef((bant(rg.normal(0, 1, m), 180, 1500)*np.exp(-u*34)+bant(rg.normal(0, 1, m), 1500, 7000)*np.exp(-u*60)*.4)/1.2, t0, g, p, .2)                       # kumaş şaplağı
def yirt_s(t0, s=.9, g=.3, p=0.):
    m = int(s*SR); u = np.linspace(0, 1, m); e = np.zeros(m); k = int(55*s*4)
    for i in np.sort(rg.integers(0, m-400, k)): e[i:i+400] += np.exp(-np.arange(400)/rg.uniform(30, 110))*rg.uniform(.3, 1)
    ef(bant(rg.normal(0, 1, m), 700, 7500)*np.minimum(e, 1.6)*np.sin(np.pi*u)**.4/2.2, t0, g, p, .2)
def gok_s(t0, g=.7): m = int(4.2*SR); u = np.arange(m)/SR; r = np.interp(u, np.linspace(0, 4.2, 34), rg.uniform(.2, 1, 34)); ef((bant(rg.normal(0, 1, m), 32, 210)*np.exp(-u*.95)*r*1.6+bant(rg.normal(0, 1, m), 400, 6500)*np.exp(-u*16)*1.1), t0, g, 0, .5)
def catir(t0, s, g=.1):
    """Ateş: uğultu ve çıtırtı."""
    m = int(s*SR); e = zarf(m, .1, .25); x = bant(rg.normal(0, 1, m), 90, 600)*e*.6
    for i in rg.integers(0, m-600, int(34*s)): x[i:i+600] += rg.normal(0, 1, 600)*np.exp(-np.arange(600)/rg.uniform(12, 70))*rg.uniform(.2, 1.1)
    ef(x/1.6, t0, g, 0, .2)
def nal(t0, s, hiz, g=.16, p0=0., p1=0.):
    t = t0; i = 0
    while t < t0+s: m = int(.09*SR); u = np.arange(m)/SR; q = (t-t0)/s; ef(np.sin(2*np.pi*(150+rg.uniform(-20, 40))*u)*np.exp(-u*60)+bant(rg.normal(0, 1, m), 300, 1500)*np.exp(-u*70)*.7, t, g*rg.uniform(.7, 1), p0+(p1-p0)*q, .15); t += hiz*(.62 if i % 3 else 1.5); i += 1
def yagmur_s(t0, s, g=.12): m = int(s*SR); [ef(bant(rg.normal(0, 1, m), 900, 9000)*zarf(m, .12, .25)/3, t0, g, p, .1) for p in (-.7, .7)]
KAYIT = os.environ.get('ANKARA_KAYIT', '')
def fil(ad, t0, g=.6, p=0., hiz=1., y=.35, a=None, b=None):
    """Gerçek kayıt (kayit.py)."""
    w = wave.open(os.path.join(KAYIT, ad+'.wav')); x = np.frombuffer(w.readframes(w.getnframes()), '<i2')/32768.; x = np.interp(np.arange(0, len(x)-1, hiz), np.arange(len(x)), x) if hiz != 1 else x; x = bant(x, a or 60, b or 12000); ef(x, t0, g, p, y)
