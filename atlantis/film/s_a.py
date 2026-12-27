"""A: iki damla, iki şehir"""
from film import *
L, Rr, OY = (500, 520), (1420, 520), 1.02
def adim(t, a, b): return max(0., min(1., (t-a)/(b-a)))
def dusen(c, x, y, t, td, renk):
    """yukarıdan düşen damla (kuşbakışı): küçülür, gölgesi altına gelir"""
    u = (t-td+.55)/.55
    if 0 < u < 1: k = 1-u; r = 13+46*k*k; c.drawPath(daire(x+120*k*k, y+170*k*k, r*.9), skia.Paint(AntiAlias=True, Color=ren('toprak', .32*u), MaskFilter=skia.MaskFilter.MakeBlur(skia.kNormal_BlurStyle, 3+26*k))); koy(c, daire(x, y, r), duz(renk), [(kar(renk, 'beyaz', .35), r*.16), (renk, r*.08)]); koy(c, daire(x-r*.32, y-r*.34, r*.2, r*.15), duz('beyaz', .8))
def yayil(u): return 0 if u <= 0 else 1-math.exp(-u*2.6)*(1+1.1*u) if u < 4 else 1.
def a_zaman():
    return dict(d1=.75, d2=1.55)
def kamera(t, K):
    """anahtarlar (t, x, y, büyütme) arasında akan kamera (PCHIP)"""
    from scipy.interpolate import PchipInterpolator as P
    T = [q[0] for q in K]; t = min(max(t, T[0]), T[-1]); return [float(P(T, [q[i] for q in K])(t)) for i in (1, 2)]+[math.exp(float(P(T, [math.log(q[3]) for q in K])(t)))]
def a_kamera(t):
    z = lambda *a: kel(*a); a2, a3 = Z['A02'][0], Z['A03'][0]; sr = z('A03', 'Surlarından'); X, Y = Rr
    return kamera(t, [(0, 960, 540, 1.0), (Z['A01'][1], 960, 540, 1.03), (a2+2.2, L[0]+20, 520, 1.42), (z('A02', 'Askerleri')-.2, L[0]+10, 560, 1.7), (z('A02', 'Askerleri')+2.2, L[0]+8, 440, 2.35), (z('A02', 'Altını')+.2, L[0]+30, 450, 2.3), (z('A02', 'Kendilerine')+.4, 1000, 500, 1.15), (a3, X-20, Y, 1.5), (sr-.4, X-10, Y, 1.42), (sr+1., X-255, Y-215, 2.3), (z('A03', 'En içteki')+.3, X-70, Y-70, 2.6), (z('A03', 'Tapınağı')+.9, X, Y-4, 3.0), (z('A03', 'Yerden')+1., X+4, Y+62, 3.4), (z('A03', 'Adada')+.9, X+214, Y+60, 3.2), (Z['A03'][1]+.1, X+208, Y+54, 3.0), (Z['A04'][0]+1.4, 960, 540, 1.0), *(_devam() if 'A06' in Z else [(Z['A05'][1]+9, 960, 540, 1.05)])])
def _devam(): a, b = Z['A06'], Z['A07']; return [(a[0]-.1, 960, 540, 1.05), (a[0]+2.3, 1400, 520, 1.5), (kel('A06', 'Yüzyıllardır')+.6, 1420, 512, 2.1), (a[1]+.5, 1424, 508, 2.3), (kel('A07', 'pek')+.5, 700, 530, 1.18), (b[1]+2.5, 640, 530, 1.24)]
def kayma(t):
    """soldaki şehir kenara itilir, kareden çıkar"""
    if 'A06' not in Z: return 0.
    a = kel('A07', 'pek')-.1; return 1500*adim(t, a, a+3.9)**1.9
def iz(c, t):
    """giden şehrin suda bıraktığı renkler"""
    a = kel('A07', 'pek')-.1
    if 'A06' not in Z or t < a: return
    d = kayma(t); r = np.random.default_rng(8)
    for i, q in enumerate(('zeytin', 'kum', 'fistik', 'kiremit', 'krem', 'zeytin', 'bal', 'fistik', 'kum')):
        y = L[1]-150+i*37; x1 = L[0]+150-abs(i-4)*52+30*r.random(); x0 = x1-min(d, 900+120*r.random()); P = [(x0+(x1-x0)*u, y+13*math.sin(u*7+i*1.7+t*.5)+6*math.sin(u*17+i)) for u in np.linspace(0, 1, 9)]; c.drawPath(serit(P, (2, 11+5*r.random(), 7, 3, .4), 46), duz(q, .85)); i % 2 and c.drawPath(serit([(x, y_+5) for x, y_ in P], (1, 2.4, 2, 1, .3), 46), duz('krem', .8))
def sehirler(k, t):
    c = k.c; x, y, z = a_kamera(t); c.save(); c.translate(960, 540); c.scale(z, z); c.translate(-x, -y); _sehirler(k, t); c.restore()
def _sehirler(k, t):
    c = k.c; q = a_zaman(); r1, r2 = yayil((t-q['d1'])*.9), yayil((t-q['d2'])*.9); dusen(c, *L, t, q['d1'], 'zeytin'); dusen(c, *Rr, t, q['d2'], 'altin'); s2, s3 = Z['A02'], Z['A03']; sl = 7*math.sin(t*.55)
    itme = 26*math.sin(min(1, max(0, (t-q['d2'])/1.6))*math.pi)                                                                                           # ikinci damla birinciyi iter, sonra yer yerine oturur
    kg = kayma(t); kg > 0 and iz(c, t); a5 = Z['A05'][0]; w5 = ara(t, a5-.2, a5+.5)*(1-ara(t, Z['A06'][0]-.8, Z['A06'][0]-.1)) if 'A06' in Z else 0; n1, n2 = [1+.045*w5*max(0, q*math.sin((t-a5)*2.3)) for q in (1, -1)]               # hangisi? sırayla öne gelirler
    if r1 > 0 and kg < 1400:
        c.save(); c.translate(L[0]-itme-kg, L[1]+sl*.6); c.scale(OY*r1*(1-itme*.0012)*n1, OY*r1*n1); on = ara(t, s2[0]-.2, s2[0]+1.4)
        if on < 1: _ham(c, ('fistik', 'zeytin', 'yesil', 'kum', 'bal'), t)
        if on > 0:
            c.save(); c.clipPath(daire(0, 0, 402*on), True)
            b = kel('A02', 'Toprağı'); s_ = kel('A02', 'suyu'); e = kel('A02', 'Askerleri'); sade(c, t, tarla=ara(t, b-.1, b+1.8), agac=(t-b+.7)/3.2, pinar=(t-s_+.2)/1.9, evler=(t-e)/2.8, tepe=(t-s2[0]-.2)/1.7, halk=(t-e-1.)/2.4, asker=(t-e+.15)/1.1); c.restore()
        a = kel('A02', 'Altını'); u = (t-a)/3.6                                                                                                          # altın damla tutunamaz, öteki şehre kayar
        c.restore()
        if 0 < u < 1:
            v = yumusak(u); x = L[0]+60+(Rr[0]-L[0]-60)*yumusak(max(0, (u-.22)/.78)); y = L[1]+30-210*math.sin(max(0, (u-.22)/.78)*math.pi); g = 17*min(1, u*7)*(1-.0*v); koy(c, yol([(x+g*1.05*math.cos(z)*(1+.35*math.sin(v*math.pi)), y+g*math.sin(z)) for z in np.linspace(0, 6.283, 9)[:-1]]), duz('altin'), [('isik', g*.36), ('altin', g*.18), ('beyaz', 1)])
    if r2 > 0:
        c.save(); c.translate(Rr[0]+itme*.3, Rr[1]-sl*.6); c.scale(OY*r2*n2, OY*r2*n2); on = ara(t, s3[0]-.3, s3[0]+.9)
        if on < 1: _ham(c, ('bal', 'altin', 'zirnik', 'kum', 'tunc'), t+9)
        if on > 0:
            c.save(); c.clipPath(daire(0, 0, 402*on), True); h = s3[0]+.1; sr = kel('A03', 'Surlarından'); tp = kel('A03', 'Tapınağı'); pn = kel('A03', 'Yerden'); fl = kel('A03', 'Adada')
            halkali(c, t, parla=ara(t, tp, tp+1.5), gemi_=(t-h-1.4)/2.4, fil_=(t-fl+.1)/.9, halka_=(t-h)/3., kopru=ara(t, sr-1.2, sr-.1), sur=(t-sr+.1)/3.6, saray_=(t-tp+.1)/1.9, evler=(t-h-1.)/3.4, pinar=ara(t, pn, pn+1.2)); c.restore()
        c.restore()
def _ham(c, K, t):
    """henüz şehir olmamış damla: içinde boya dönüyor"""
    D = daire(0, 0, 400); koy(c, D, boya('bulbul', (K[0], K[1], kar(K[0], K[1], .5), K[3], K[2]), 1.0, t*3, 0, 0), [('krem', 15), (K[1], 9), (kar(K[0], 'krem', .3), 3)]); ciz(c, D, 'krem', 7)
