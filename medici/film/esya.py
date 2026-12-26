"""Eşya ve iç mekân. Kapı, zarf, defter, para: filmin dört değişmez nesnesi hep buradan gelir."""
from harita import *; from kisi import *; from figur import _p
from shapely.geometry import MultiPolygon
def siluet(L, k=0.):
    """parçaların dış çizgisi tek çokgen"""
    u = unary_union([Pg(p.P).buffer(.6) for p in L if p.a > .5 and len(p.P) > 3]).buffer(3).buffer(-3+k); u = max(getattr(u, 'geoms', [u]), key=lambda g: g.area); return np.array(u.simplify(.5).exterior.coords)[:-1]
def golge(L, k=.9, tas='kara', dikis=1., kenar=.55):
    """kişinin düz gölgesi: yüz çizgisi yok, tek parça siyah; ışık gelen kenarında ince altın çizgi"""
    u = unary_union([Pg(p.P).buffer(.6) for p in L if p.a > .5 and len(p.P) > 3]).buffer(3).buffer(-3); O = []
    for i, g in enumerate(sorted(getattr(u, 'geoms', [u]), key=lambda g: -g.area)[:4]):
        P = np.array(g.simplify(.5).exterior.coords)[:-1]; O += [Parca(P+A(-2.4, -2.2), 'altin', 1+i, ton=-.05, dikis=0, a=kenar, parla=0), Parca(P, tas, 10+i, .3, 1.2, -.40*k, dikis=dikis, parla=.25)]
    return tek(O, 'K|golge|x')
def oyuk(P, ad='bosluk', a=1., y=1, kenar=.35):
    """taşın sökülmüş yeri: siyah, alt kenarında ince ışık"""
    return [Parca(P+A(2.6, 3.4), 'fildis', y, ton=.1, dikis=0, a=a*kenar, parla=0, ad=ad+'k'), Parca(P, 'kara', y, .3, 1.2, -.35, dikis=1.3, a=a, parla=.35, ad=ad)]
def isik_(P, g=1., tas='altin', ton=.45, yon=None, y=5): return Parca(P, tas, y, ton=ton, dikis=0, a=g, parla=0, yon=yon)
def onbellek(f):
    """önbellekten her seferinde yeni liste verir: `O = duvar(..); O += ..` önbelleğin kendisini şişiriyordu (eski kareler altta kalıyor, çizim ağırlaşıyordu)"""
    g = functools.lru_cache(None)(f)
    @functools.wraps(f)
    def h(*a, **k): q = g(*a, **k); return list(q) if isinstance(q, list) else q
    return h
@onbellek
def duvar(x0, y0, x1, y1, tas='porfir', bw=190, bh=92, s=1, ton=0., oyna=.12, dikis=.9):
    r = R(s); O = []; y = y0; j = 0
    while y < y1:
        h = min(bh, y1-y); x = x0-(j % 2)*bw*.5-r.random()*bw*.2
        while x < x1:
            w = bw*(.8+.4*r.random()); a, c = max(x, x0), min(x+w, x1)
            if c-a > 4: O.append(Parca(kutu(a, y, c-a, h), tas, s*1000+len(O), None, 1., ton+(r.random()-.5)*oyna*2, (.9, .22, .1), dikis=dikis))
            x += w
        y += h; j += 1
    return O
@onbellek
def doseme(y0, y1, vx=960, yv=None, tas1='gri', tas2='karanlik', n=8, m=16, gen=330, s=1, ton=0., us=1.9, sag=2000):
    """kaçışlı satranç döşeme; sag: çizilecek en sağ yer"""
    yv = y0-120 if yv is None else yv; Y = [y0+(y1-y0)*(i/n)**us for i in range(n+1)]; f = lambda i, y: vx+(i-m/2)*gen*(y-yv)/(y1-yv); O = []
    for j in range(n):
        for i in range(m):
            P = A((f(i, Y[j]), Y[j]), (f(i+1, Y[j]), Y[j]), (f(i+1, Y[j+1]), Y[j+1]), (f(i, Y[j+1]), Y[j+1]))
            if P[:, 0].max() > -80 and P[:, 0].min() < sag: O.append(Parca(P, tas1 if (i+j) % 2 else tas2, s*1000+j*m+i, None, .9, ton+.05*math.sin(i*7+j*3), dikis=.8))
    return O
def kanat(w, h, kemerli=True, tas='agac', ton=-.18, s=0):
    """sol kanat: menteşe solda (0,0 alt), sağa doğru w; üstü yarım kemer"""
    K = kemer(w, 0, 2*w, h, .5); K = K[K[:, 0] <= w+.01]; K = np.vstack([K, [w, 0]]) if K[-1][1] != 0 else K; K = np.vstack([[0, 0], K[1:]]); ust = lambda x: np.interp(x, *(K[1:-1] if len(K) > 3 else K).T); O = []; n = 4
    for i in range(n):
        x = np.linspace(w*i/n, w*(i+1)/n, 7); O.append(Parca(np.vstack([[(q, ust(q)) for q in x], [(w*(i+1)/n, 0), (w*i/n, 0)]]), tas, 700+s+i, 1.5+.03*i, .8, ton-.05*(i % 2), (0, .3, .1), dikis=.9))
    for y in (-.16, -.44, -.70): O += [Parca(kutu(2, h*y-9, w-6, 18), 'gri', 710+s+int(-y*10), .1, .6, -.25, (1.57, .4, .2), dikis=.7)]+[Parca(daire(w*(i+.5)/5, h*y, 5.2, n=14), 'altin', 720+s+i, ton=-.05, dikis=.6) for i in range(5)]
    O += [Parca(halka(w*.80, -h*.40+16, 9, 15, 0, 6.28, 22), 'altin', 730+s, ton=-.1, dikis=.6), Parca(daire(w*.80, -h*.40, 8, n=16), 'altin', 731+s, dikis=.6)]; return O
@onbellek
def _kanat(w, h): return kanat(w, h)
def kapi(x, y, w, h, sol=0., sag=None, isik=1., ic=None, cerceve='boz', s=60, ad=None, icton=.42, kton=-.12):
    """iki kanatlı kemerli kapı; sol/sag 0 kapalı 1 açık; ic: aralıktan görünen parçalar"""
    sag = sol if sag is None else sag; O = []; K = kemer(x, y, w, h, .5); D_ = kemer(x, y, w+92, h+52, .5); n = 11; k = len(D_)-2
    O += [Parca(D_, cerceve, s, .1, 1., kton-.25, dikis=1.)]
    a = np.linspace(math.pi, 0, n+1); f = lambda r, q, hh: A(x+r*math.cos(q), y-(hh-r*1.175)-r*1.175*math.sin(q)**.825)
    for i in range(n): O.append(Parca(np.array([f(w/2, a[i], h), f(w/2+46, a[i], h+52), f(w/2+46, a[i+1], h+52), f(w/2, a[i+1], h)]), cerceve, s+1+i, None, .7, kton+.10*(i % 2)-.04, (.8, .3, .15), dikis=.9))
    hy = h-w/2*1.175; m = max(3, int(hy/80))
    for j in range(m):
        for q in (-1, 1): O.append(Parca(kutu(x+q*(w/2+23)-23, y-hy*(j+1)/m, 46, hy/m), cerceve, s+20+j*2+q, None, .7, kton+.08*((j+(q > 0)) % 2), (.1, .3, .1), dikis=.9))
    O += [Parca(K, 'altin' if isik > 0 else 'kara', s+40, .1, 1.4, (icton if isik > 0 else -.4)-.9*(1-isik)*(isik > 0), (1.57, .3, .3), dikis=1., parla=0)]+(kirp(ic, K) if ic else [])
    for q, ac in ((1, sol), (-1, sag)):
        if ac < .995: L = _kanat(w/2, h); M = tasi(x-q*w/2, y)@olc(q, 1)@np.array([[1-.88*ac, 0, 0], [-.16*ac, 1, 0], [0, 0, 1.]]); L = [p.kop(ton=p.ton-.30*ac) for p in L] if ac > .01 else L; O += kirp(T(L, M), D_) if ac > .01 else T(L, M)
    return ad_(O, ad) if ad else O
def kapi_isigi(x, y, w, ac, uz=420, g=.8, kay=0., tas='altin'):
    """kapının altından ve aralığından yere düşen ışık"""
    O = [isik_(A((x-w/2+4, y-5), (x+w/2-4, y-5), (x+w/2-2, y+5), (x-w/2+2, y+5)), g, tas, .6)]; a = .06+.94*ac
    O += [isik_(A((x-w*.5, y+3), (x+w*.5, y+3), (x+w*(.5+.5*v)+kay*v, y+uz*v), (x-w*(.5+.5*v)+kay*v, y+uz*v)), g*a*c, tas, .3) for v, c in ((1., .16), (.62, .22), (.30, .30), (.12, .30))]; return O
def zarf(w=620, h=400, muhur='kizil', kir=0.): return ad_(mektup(w, h, muhur), 'zarf')
@onbellek
def kagit(w=560, h=760, satir=0, s=0, ton=.06):
    """açılmış mektup, kat izleriyle; (0,0) ortası"""
    r = R(s+3); f = lambda y: np.stack([np.linspace(-w/2, w/2, 12), y+(r.random(12)-.5)*5], -1); a, c = f(-h/2), f(h/2); O = [Parca(np.vstack([a, c[::-1]]), 'fildis', 40+s, .1, .8, ton, (.9, .22, .1), dikis=1.)]
    for i, y in enumerate((-h/6, h/6)): O += [Parca(np.vstack([[(-w/2+2, y-h/6 if 0 else y), (w/2-2, y)], [(w/2-2, y+26), (-w/2+2, y+26)]]), 'fildis', 42+i, ton=-.14, yon=(1.57, .0, .3), dikis=0, a=.55)]
    for i in range(satir): y = -h*.36+i*34; O += yazi_satiri(-w*.38, y, w*.76*(1 if i % 4 != 3 else .55), 9, s*50+i)
    return O
def yazi_satiri(x, y, w, k=9, s=0, tas='agac', ton=-.5):
    """okunmaz el yazısı: küçük taş kırıkları"""
    r = R(s+11); O = []; u = 0
    while u < w: g = k*(1.6+3.4*r.random()); g = min(g, w-u); O.append(Parca(serit([(x+u, y+r.random()*3), (x+u+g*.4, y-k*.4*r.random()), (x+u+g*.8, y+k*.3*r.random())], (.6*k/4, k*.42, .5*k/4), 3), tas, s*30+len(O), ton=ton, dikis=0, parla=0)); u += g+k*1.1
    return O
def sikke(x=0, y=0, r=26, tas='altin', s=0, ton=0., yuz_=True):
    n = int(min(96, max(26, r*.7))); O = [Parca(daire(x, y, r, n=n), tas, 800+s, None, .5, ton-.08, (.8, .4, .25), dikis=.8), Parca(daire(x, y, r*.80, n=n), tas, 801+s, None, .5, ton+.06, (-2.3, .35, .2), dikis=.45)]
    return O+(zambak(x, y, r, tas, 802+s, ton-.24) if yuz_ else [])
def zambak(x, y, r, tas, s, ton):
    """Floransa'nın zambağı: florinin üstündeki çiçek"""
    g = lambda P, k, sert=(): _p([(x+r*a, y+r*b) for a, b in P], tas, s+k*.1, ton, dikis=.3, n=6, sert=sert); yan = [(.08, .12), (.17, -.16), (.36, -.38), (.58, -.22), (.52, .02), (.40, -.08), (.31, -.02), (.24, .12)]; alt = [(.08, .22), (.22, .22), (.38, .34), (.30, .46), (.14, .34)]; ay = lambda P: [(-a, b) for a, b in P]
    return [g(yan, 1), g(ay(yan), 2), g(alt, 3), g(ay(alt), 4), g([(-.05, .22), (.05, .22), (.08, .40), (0, .60), (-.08, .40)], 5, (3,)), g([(0, -.62), (.17, -.30), (.09, .12), (-.09, .12), (-.17, -.30)], 6, (0,))]
def yatik(x, y, r, tas='altin', s=0, ton=0.): return [Parca(np.vstack([daire(x, y+r*.17, r, r*.30, 18, 0, math.pi), daire(x, y, r, r*.30, 18, math.pi, 2*math.pi)]), tas, 810+s, ton=ton-.28, yon=(0, .4, .2), dikis=.6), Parca(daire(x, y, r, r*.30, 26), tas, 811+s, ton=ton+.08, dikis=.6)]
def yigin(x, y, n, r=26, tas='altin', s=0, ton=0.): j = R(s+5); return [q for i in range(n) for q in yatik(x+(j.random()-.5)*r*.18, y-i*r*.24, r, tas, s+i*2, ton-.05*(i % 2))]
def torba(x=0, y=0, k=1., ac=1., s=0, tas='agac', ton=-.10, bant='altin'):
    """deri torba: ağzı yukarıda; (0,0) dip ortası. önce arka ağız, sonra ön"""
    g = .45+.55*ac; O = [Parca(daire(0, -300, 92*g, 26*g+4, 30), 'kara', 830+s, ton=-.4, dikis=.9)]
    o = [_p([(-92*g, -300), (-60*g, -284), (0, -274), (60*g, -284), (92*g, -300), (78, -250), (128, -150), (138, -60), (96, -4), (0, 6), (-96, -4), (-138, -60), (-128, -150), (-78, -250)], tas, 831+s, ton, (.4, .5, .2), n=9, sert=(0, 4), dikis=1.)]
    o += [Parca(serit([(a*g*80, -250), (a*112, -150), (a*100, -40)], (1, 8, 2), 8), tas, 833+s+i, ton=ton-.35, dikis=0, a=.7) for i, a in enumerate((-.72, -.3, .12, .55, .82))]+[Parca(serit([(-80, -250), (0, -236), (80, -250)], 13, 7), bant, 840+s, dikis=.7)]
    return T(O, tasi(x, y)@olc(k)), T(o, tasi(x, y)@olc(k))
def pusula(w=120, h=46, s=0, ton=.05, cizgi='agac'): return [Parca(kutu(-w/2, -h/2, w, h), 'fildis', 850+s, None, .6, ton, (.8, .2, .1), dikis=.8)]+yazi_satiri(-w*.36, 3, w*.7, h*.17, 60+s, cizgi, -.5 if cizgi == 'agac' else 0)
def sandalye(k=1., s=0, tas='agac', yan=True, ton=0.):
    """yüksek arkalıklı sandalye, sola bakar; (0,0) ayak ortası; oturma yüksekliği 250"""
    O = [Parca(serit([(76, 0), (72, -250), (92, -520)], (20, 22, 16), 6), tas, 860+s, 1.5, .7, ton-.05, (0, .4, .1), dikis=.9), Parca(serit([(-84, 0), (-80, -240)], 20, 3), tas, 861+s, 1.5, .7, ton, (0, .4, .1), dikis=.9), Parca(kutu(-102, -272, 196, 28), tas, 862+s, .1, .7, ton+.06, (1.57, .4, .1), dikis=.9), Parca(serit([(-78, -76), (72, -80)], 13, 3), tas, 863+s, .1, .7, ton-.12, dikis=.7)]
    return T(O+[Parca(daire(92, -528, 15, n=20), 'altin', 864+s, dikis=.7), Parca(kutu(-96, -292, 180, 22), 'kizil', 865+s, ton=-.1, yon=(1.57, .4, .1), dikis=.8)], olc(k))
def masa(x, y, w, h, ortu='malakit', s=0, ton=0., derin=70, sark=.62, ayak='agac'):
    """örtülü masa: üst yüz kaçışlı; (x: orta, y: ön kenarın üstü)"""
    O = [Parca(kutu(x+q*w*.42-15, y, 30, h), ayak, 870+s+q, 1.5, .7, -.25, (0, .4, .1), dikis=.9) for q in (-1, 1)]+[Parca(A((x-w/2+derin*.8, y-derin), (x+w/2-derin*.8, y-derin), (x+w/2, y), (x-w/2, y)), ortu, 873+s, .1, 1., ton+.06, dikis=.9)]
    P = [(x-w/2, y), (x+w/2, y)]; q = np.linspace(x+w/2, x-w/2, 17); al = np.stack([q, y+h*sark+9*np.sin(np.arange(17)*2.1)], -1); O += [Parca(np.vstack([P, al]), ortu, 874+s, .1, 1., ton-.16, (1.57, .35, .1), dikis=.9)]
    return O+[Parca(serit([(x+w*u, y+6), (x+w*u*1.01, y+h*sark*.9)], (1, 7), 4), ortu, 875+s+i, ton=ton-.45, dikis=0, a=.6) for i, u in enumerate(np.linspace(-.42, .42, 7))]
def mum(x, y, h=90, t=0., s=0, yan=1.):
    u = 3*math.sin(t*9+s)+2*math.sin(t*14.3+s*2); O = [Parca(kutu(x-9, y-h, 18, h), 'fildis', 890+s, ton=.05, yon=(0, .4, .1), dikis=.7), Parca(daire(x, y, 30, 9, 24), 'altin', 891+s, ton=-.2, dikis=.7)]
    return O+([isik_(_p([(x-8, y-h-2), (x-9, y-h-18), (x+u*.5, y-h-48), (x+9, y-h-18), (x+7, y-h-2)], 'altin', 1).P, yan, 'altin', .55), isik_(_p([(x-4, y-h-4), (x-4, y-h-14), (x+u*.3, y-h-30), (x+4, y-h-14), (x+4, y-h-4)], 'altin', 1).P, yan, 'fildis', .9)] if yan > .02 else [])
def hancer(k=1., s=0):
    """uç aşağıda (0,0); kabza yukarıda"""
    return T([Parca(A((0, 0), (15, -60), (13, -190), (-13, -190), (-15, -60)), 'gri', 900+s, ton=.35, yon=(0, .5, .3), dikis=.7), Parca(A((0, -6), (3, -60), (2, -186), (-2, -186), (-3, -60)), 'gri', 901+s, ton=-.35, dikis=0), Parca(serit([(-38, -186), (0, -196), (38, -186)], (8, 13, 8), 6), 'altin', 902+s, ton=-.15, dikis=.7), Parca(serit([(0, -198), (0, -262)], (17, 21), 4), 'agac', 903+s, ton=-.2, yon=(0, .4, .1), dikis=.7), Parca(daire(0, -274, 15, n=20), 'altin', 904+s, dikis=.7)], olc(k))
def kilic(k=1., s=0): return T([Parca(A((0, 0), (16, -46), (16, -520), (-16, -520), (-16, -46)), 'gri', 910+s, ton=.30, yon=(0, .5, .3), dikis=.8), Parca(A((-2.5, -60), (2.5, -60), (2.5, -510), (-2.5, -510)), 'gri', 911+s, ton=-.3, dikis=0), _p([(-86, -506), (-60, -528), (0, -534), (60, -528), (86, -544), (76, -520), (0, -512), (-70, -500)], 'altin', 912+s, -.15, dikis=.8), Parca(serit([(0, -532), (0, -640)], (20, 24), 4), 'agac', 913+s, ton=-.3, yon=(0, .4, .1), dikis=.8), Parca(daire(0, -656, 22, n=22), 'altin', 914+s, dikis=.8)], olc(k))
def mizrak(x, y, h, s=0, egik=0.): return T([Parca(kutu(-4, -h, 8, h), 'agac', 920+s, 1.5, .6, -.12, dikis=.6), Parca(A((-13, -h+4), (0, -h-58), (13, -h+4), (0, -h+16)), 'gri', 921+s, ton=.30, yon=(0, .5, .2), dikis=.7)], tasi(x, y)@don(egik))
def can_(k=1., sal=0., tas='siena', s=0):
    """çan: askı noktası (0,0)"""
    O = [Parca(serit([(0, 60), (0, 300)], (6, 8), 3), 'gri', 930+s, ton=-.4, dikis=.6), Parca(daire(0, 316, 24, n=22), 'gri', 931+s, ton=-.3, yon=(.8, .5, .3), dikis=.8)]; O = T(O, don(-sal*.5))
    O += [Parca(daire(0, 286, 158, 26, 40), 'kara', 932+s, ton=-.3, dikis=.9)]; O = O[2:]+O[:2]
    O += [_p([(-26, 20), (26, 20), (62, 44), (84, 110), (98, 200), (134, 262), (164, 288), (120, 306), (0, 314), (-120, 306), (-164, 288), (-134, 262), (-98, 200), (-84, 110), (-62, 44)], tas, 933+s, -.06, (.15, .5, .25), n=9, dikis=1.)]
    O += [Parca(serit([(-w, y), (0, y+d), (w, y)], 7, 8), tas, 935+s+i, ton=.16, dikis=.4) for i, (w, y, d) in enumerate([(76, 96, 9), (92, 180, 12), (134, 262, 18)])]+[Parca(kutu(-15, -16, 30, 40), 'gri', 939+s, ton=-.2, dikis=.7)]
    return T(O, don(sal)@olc(k))
def kafes(x, y, w, h, n=4, tas='gri', s=0): return [Parca(kutu(x-w/2+w*(i+.5)/n-5, y-h, 10, h), tas, 940+s+i, 1.5, ton=-.3, yon=(0, .5, .3), dikis=.7) for i in range(n)]+[Parca(kutu(x-w/2, y-h*(j+.5)/3-4, w, 8), tas, 950+s+j, ton=-.35, dikis=.6) for j in range(3)]
def cerceve(x, y, w, h, ic=None, tas='altin', s=0, zem='gece', g=26):
    """tablo"""
    O = [Parca(kutu(x-w/2-g, y-h/2-g, w+2*g, h+2*g), tas, 960+s, .1, .7, -.2, (.8, .45, .3), dikis=1.), Parca(kutu(x-w/2-g*.45, y-h/2-g*.45, w+g*.9, h+g*.9), tas, 961+s, .1, .7, .08, (-2.3, .35, .2), dikis=.7), Parca(kutu(x-w/2, y-h/2, w, h), zem, 962+s, .1, 1., -.05, dikis=.8)]
    return O+(kirp(ic, kutu(x-w/2, y-h/2, w, h)) if ic else [])
def arma(k=1., s=0, dolu=1.):
    """Medici arması: altın kalkan, altı top; en üstteki mavi"""
    O = [_p([(-150, -180), (0, -196), (150, -180), (158, -40), (110, 110), (0, 200), (-110, 110), (-158, -40)], 'agac', 970+s, -.1, (.8, .5, .2), n=9, sert=(0, 2, 5), dikis=1.1), _p([(-132, -162), (0, -177), (132, -162), (139, -40), (97, 98), (0, 178), (-97, 98), (-139, -40)], 'altin', 971+s, .0, (.8, .4, .2), n=9, sert=(0, 2, 5), dikis=.9)]
    return T(O+[p for i, (x, y) in enumerate([(0, -112), (-84, -66), (84, -66), (-66, 34), (66, 34), (0, 104)]) for p in top_(x, y, 33, 'lapis' if i == 0 else 'mercan', s+i)], olc(k))
def top_(x, y, r, tas, s=0): return ad_([Parca(daire(x, y, r, n=30), tas, 980+s, ton=-.05, yon=(.8, .55, .3), dikis=.9), Parca(daire(x-r*.3, y-r*.34, r*.24, n=14), 'fildis', 990+s, ton=.5, dikis=0, a=.55)], f'top{s}')
def uctac(k=1., s=0):
    """papanın üç katlı tacı; (0,0) taban ortası"""
    O = [_p([(-58, 0), (-66, -70), (-50, -150), (0, -206), (50, -150), (66, -70), (58, 0), (0, 12)], 'fildis', 1000+s, .05, (.2, .45, .15), n=9, sert=(0, 6), dikis=1.)]
    for i, (y, w) in enumerate([(-14, 62), (-74, 66), (-132, 56)]):
        n = 5; P = [(-w, y+8), (0, y+20), (w, y+8), (w+3, y-10)]+[(w+3-(2*w+6)*(j+.5)/n, y-10+8*math.sin(math.pi*(j+.5)/n)-(20 if 1 else 0)) if m else (w+3-(2*w+6)*(j+1)/n, y-10+8*math.sin(math.pi*(j+1)/n)) for j in range(n) for m in (1, 0)]
        O += [Parca(np.array(P, float), 'altin', 1001+s+i, .1, .5, .0, (.5, .4, .25), dikis=.7)]+[Parca(daire(-w*.7+w*.7*j, y+6+5*(j == 1), 5, n=14), ['kizil', 'lapis', 'malakit'][j], 1010+s+i*3+j, dikis=.5) for j in range(3)]
    return T(O+[Parca(daire(0, -212, 11, n=18), 'altin', 1020+s, dikis=.6)], olc(k))
def sapka(k=1., s=0):
    """kardinal şapkası: geniş siper, iki yana püskül"""
    O = [Parca(daire(0, 0, 150, 26, 40), 'kizil', 1030+s, ton=-.12, yon=(1.57, .4, .15), dikis=1.), _p([(-62, -4), (-56, -44), (-26, -62), (26, -62), (56, -44), (62, -4), (0, 8)], 'kizil', 1031+s, .02, (.4, .45, .2), dikis=.9), Parca(serit([(-61, -10), (0, 0), (61, -10)], 9, 7), 'kizil', 1032+s, ton=-.35, dikis=.6)]
    for q in (-1, 1): O += [Parca(serit([(q*120, 10), (q*128, 70), (q*122, 104)], 5, 6), 'kizil', 1033+s+q, ton=-.2, dikis=.6)]+[Parca(A((q*122+dx, dy), (q*122+dx-11, dy+34), (q*122+dx+11, dy+34)), 'kizil', 1036+s+q*3+j, ton=.0, dikis=.6) for j, (dx, dy) in enumerate([(0, 100), (-13, 132), (13, 132)])]
    return T(O, olc(k))
@onbellek
def gok_(s=0, y1=1100, tas='gece', n=70, ton=0.):
    r = R(s+77); O = ufuk([(tas, ton-.12), (tas, ton), (tas, ton+.04), (tas, ton+.02)], -40, y1, 51+s, egim=-.03)
    return O+[isik_(yildiz_(r.random()*1960-20, r.random()**1.2*(y1-60), 2.2+4.5*r.random()**3), .55+.4*r.random(), 'fildis', .6) for _ in range(n)]
def yildiz_(x, y, r, n=8):
    """sekiz kollu ışıltı: dört uzun dört kısa kol (dört kol tek başına haç gibi okunuyordu)"""
    q = [r*(.34 if i % 2 else 1. if i % 4 == 0 else .84) for i in range(2*n)]; return np.array([(x+q[i]*math.cos(math.pi*i/n+.2), y+q[i]*math.sin(math.pi*i/n+.2)) for i in range(2*n)])
def kar(t, n=60, s=0, g=1.):
    r = R(s+5); q = r.random((n, 4)); return [Parca(daire((q[i, 0]*2100+30*math.sin(t*.9+q[i, 2]*9)-t*28) % 2100-90, (q[i, 1]*1180+t*(70+60*q[i, 3])) % 1180-50, 3+4.5*q[i, 3], n=8), 'fildis', 1100+i, ton=.6, dikis=0, a=g*(.45+.5*q[i, 2]), parla=0) for i in range(n)]
# --- defter: istenen (göz), bedel, kapıyı açan
def goz_yer(i): return 330+i*500
def baslik_(): return [p for i, (s, y) in enumerate([('İSTENEN', 86), ('BEDEL', 640), ('KAPIYI AÇAN', 1000)]) for p in []]
@onbellek
def defter_sayfa(n=8):
    """uzun fildişi sayfa: her sütun bir teslimat"""
    O = [Parca(kutu(-2400, -1600, 9200, 4300), 'agac', 1200, .02, 1.6, -.35, dikis=1.)]
    for i in range(-1, n+1): O += [Parca(kutu(goz_yer(i)-250, -14, 500, 1190), 'fildis', 1201+i, .1, 1., -.02-.04*(i % 2), (1.57, .12, .05), dikis=1.)]
    for i in range(n):
        x = goz_yer(i); O += [Parca(kemer(x, 566, 372, 520, .5), 'altin', 1220+i, .1, .7, -.15, (.8, .4, .25), dikis=1.), Parca(kemer(x, 556, 344, 494, .5), 'karanlik', 1240+i, .1, 1., -.1, (1.57, .3, .0), dikis=.8)]
        O += [Parca(daire(x, 696, 82, n=40), 'fildis', 1260+i, ton=-.20, yon=(-2.3, .3, .2), dikis=.9), Parca(daire(x, 928, 116, n=50), 'altin', 1280+i, .1, .7, -.15, (.8, .4, .25), dikis=1.), Parca(daire(x, 928, 102, n=50), 'karanlik', 1300+i, .1, 1., -.05, dikis=.8)]
        O += [Parca(serit([(x-250, 40), (x-250, 560), (x-250, 1130)], 5, 3), 'altin', 1320+i, ton=-.25, dikis=.5)]+[Parca(A((x-250, y-15), (x-239, y), (x-250, y+15), (x-261, y)), 'kizil', 1340+i*3+j, dikis=.6) for j, y in enumerate((150, 640, 1000))]
    return O
def goz_ic(i): return kemer(goz_yer(i), 556, 344, 494, .5)
def goze(L, i, k=.60, dy=0, dx=0): return kirp(T(L, tasi(goz_yer(i)+dx, 262+dy)@olc(k)), goz_ic(i))     # boydan kişinin üstü göze sığar
ACAN = {0: 'YÖNETİCİ', 1: 'FLORANSA', 2: 'FATİH', 3: 'PAPA', 4: 'PAPA', 5: 'DÜK', 6: 'ANNA MARIA'}
@onbellek
def acan(i, kim):
    """kapıyı açan: yüzü ve altında adı"""
    x = goz_yer(i); D_ = daire(x, 928, 101, n=50); AD = harfler(ACAN[i], x, 1090, 38, 'agac', 'Cinzel_900Black.ttf', y0=5400+i*20, ton=-.1, ad=None)
    if kim == 'halk': return kirp([Parca(kutu(x-110, 820, 220, 130), 'siena', 5480, ton=-.35, dikis=.6)]+[p for j, (dx, dy, r) in enumerate([(-58, 0, 'lapis'), (0, -8, 'kizil'), (56, 0, 'yesil'), (-84, 34, 'siena'), (-30, 36, 'porfir'), (28, 34, 'mercan'), (82, 36, 'malakit')]) for p in T(mini(r, 40+j), tasi(x+dx, 1010+dy)@olc(.80))], D_)+AD
    return kirp(T(boyun(KIM[kim]['y'].get('ten', 'ten'))+T(govde(KIM[kim]['renk'], None, .8, KIM[kim]['ic'], ton=KIM[kim]['ton']), olc(1, .5, 0, 78))+bas_(kim), tasi(x+4, 938)@olc(.82)), D_)+AD
def ad_yaz(i, s, y=606, boy=44): return harfler(s, goz_yer(i), y, boy, 'agac', 'Cinzel_900Black.ttf', y0=5200+i*20, ad=None)
if __name__ == '__main__':
    import sys
    if sys.argv[1] == '1':
        L = duvar(-40, -40, 1980, 700, 'porfir', ton=-.3)+doseme(700, 1120, 560)+kapi(420, 700, 330, 560, .0)+kapi(960, 700, 330, 560, .55, .2)+kapi_isigi(960, 700, 330, .4)
        S_, o = sirt(); L += T(o, tasi(1500, 200)@olc(1.1))+T(oyuk(S_), tasi(1790, 330)@olc(.7)); a, b_ = torba(180, 1040, .8); L += a+b_+T(kagit(300, 380, 6), tasi(700, 900))
    elif sys.argv[1] == '2':
        L = list(defter_sayfa()); L += oyuk(uygula(tasi(goz_yer(0), 262)@olc(.6), siluet(tam('cosimo'))))[:0]
        for i, k in enumerate(['cosimo', 'lorenzo', 'katil']): f = tam(k); L += goze(f, i) if i else kirp(oyuk(uygula(tasi(goz_yer(i), 262)@olc(.6), siluet(f))), goz_ic(i)); L += acan(i, ['rakip', 'fatih', 'papa'][i])+ad_yaz(i, k.upper().replace('I', 'İ'))
        L += sikke(goz_yer(0), 696, 56)
    else:
        L = gok_()+T(arma(.8), tasi(200, 220))+T(uctac(.9), tasi(500, 330))+T(sapka(.9), tasi(800, 200))+T(can_(.9), tasi(1150, 60))+T(hancer(1.), tasi(1420, 330))+T(kilic(.6), tasi(1600, 460))+T(kilic(.6), tasi(1760, 460))
        L += masa(500, 760, 620, 260)+yigin(400, 730, 9)+yigin(470, 742, 5)+mum(640, 740, 90, 1.)+T(sandalye(.9), tasi(1000, 1040))+T(sikke(0, 0, 60), tasi(1200, 700))+cerceve(1500, 780, 300, 380, T(bas_('duk'), tasi(1500, 780)@olc(2)))+kar(3.)+mizrak(1800, 1060, 400)
    cv2.imwrite(sys.argv[2], cv2.resize(kare(L), (1600, 900), interpolation=cv2.INTER_AREA))
