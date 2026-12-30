"""I14: kar. Beyler dörtnala öne atılır, hücum sanılır; karşı sırta varınca sancakları kızıla döner. Musa arkasına bakar: kalanlar da gidiyor."""
from ortak import *
from n_camur import kilic_tut
from yardim import *
from s_h import kf
import s_i, s_e
from s_i import _g_gok, _g_yer, GECEKAR
K4 = lambda s, son=False: ykel('I14', s, son)
def T0(): return K4('topladı.')+1.75
MX, MY = 640, 948
def T_ge(i): return K4('atını')-.15+.34*i                                                  # sancak kızıla döner
def sirt_(b):
    P = [(1050, 900), (1240, 800), (1500, 752), (1800, 744), (2160, 790), (2500, 900)]; q = egri([(980, 1300, 's'), (980, 960, 's')]+P+[(2620, 1300, 's')]); b.parca(q, rgb('dbe1ef'), 'kece', 16, 80, 34); [b.kivrim([(x, y), (x+120, y+50), (x+300, y+60)], 26, 7, q) for x, y in ((1200, 860), (1560, 810), (1900, 830))]
def ucan(b, t):
    """Öne geçen üç bey: sarıyla çıkar, kızılla döner."""
    a = K4('ilk')-.1
    for i in range(3):
        u = ln(t, a+.22*i, T_ge(i)+.10); v = u*u*(3-2*u); X = lerp((330, 190, 40)[i], (1330, 1560, 1120)[i], v); Yy = lerp((880, 905, 930)[i], (806, 772, 880)[i], sm(v, .45, 1)); s = lerp((.80, .86, .92)[i], (.60, .56, .70)[i], v); g = T_ge(i); don = sm(t, g, g+.34); yo = 1 if don < .5 else -1; ez = max(.12, abs(1-2*don)); r = kar(MUS, SUL, sm(t, g+.12, g+.42)); hz = max(0., min(1., u*4, (1-u)*3)); f = t*9.5+i*2
        for j in range(3): w = (t*2.2+j/3.+i*.2) % 1; (bulut(b, X-150*yo-120*w, Yy+8, .20+.30*w, rgb('eef1f8'), .75*(1-w)*sm(w, 0, .2)*hz, tohum=i*5+j+800, h=26, n=5) if hz > .1 else None)
        b.save(); b.tasi(X, Yy); b.olc(ez, 1); b.tasi(-X, -Yy); s_e.sancak(b, X-84*s*yo, Yy-6*s, s*1.02, r, t, yo, ruz=1.2+hz); er(b, X, Yy, s, yo, f, hz, r, (40, 47, 55)[i], t, max(.15*0, hz), mizrakli=False); b.restore()
def kalan(b, t):
    """Arkada kalanlar: o öne bakarken dönüp giderler; karda yalnız nal izi."""
    a = K4('yanına')-.2
    for i in range(4):
        g = a+.20*i; u = ln(t, g+.25, g+5.6); q = u; s0 = (.84, .80, .88, .78)[i]; s = math.exp(lerp(math.log(s0), math.log(.13), q)); k = (s0-s)/(s0-.13); x0, y0_ = (430, 270, 120, -40)[i], (905, 868, 930, 882)[i]; x1, y1_ = -560+70*i, 742; X, Yy = lerp(x0, x1, k), lerp(y0_, y1_, k); don = sm(t, g, g+.30); yo = 1 if don < .5 else -1; hz = min(1., u*8); gor = 1-sm(q, .9, 1)
        for j in range(26):
            v = j/26.
            if v < k: xx, yy, ss = lerp(x0, x1, v), lerp(y0_, y1_, v), lerp(s0, .13, v); b.parca(daire(xx-20*ss, yy+(10 if j % 2 else -4)*ss, 20*ss+2, 8*ss+1.5), rgb('8e9ac0'), 'kece', 8, 4, -5)
        if gor <= .02: continue
        b.save(); b.tasi(X, Yy); b.olc(max(.12, abs(1-2*don)), 1); b.tasi(-X, -Yy); er(b, X, Yy, s, yo, t*8+i*1.7, hz*.7, MUS, (30, 36, 43, 51)[i], t, hz, mizrakli=False); (s_e.sancak(b, X-84*s*yo, Yy-6*s, s, MUS, t, yo, ruz=1.3) if i == 1 else None); b.restore()
def kam(t):
    T, a, y, c = T0(), K4('ilk'), K4('arkasına')-.09, K4('yine')-.35; return kf(t, (T, (470, 700, 1.30)), (a, (560, 690, 1.18)), (T_ge(0)-.2, (1080, 640, 1.10)), (K4('geçti.')+.15, (1170, 640, 1.18)), (y+.55, (700, 560, 2.15)), (K4('baktı', True), (690, 556, 2.30)), (c+.9, (120, 700, 1.42)), (y1('I14')+1.6, (-60, 720, 1.60)))
def kar_(b, t):
    a, y, b_ = K4('ilk'), K4('arkasına')-.09, K4('arkasına'); cx, cy, z = kam(t); b.save(); b.tasi((960-cx)*.05, (560-cy)*.08); bas(b, 'ggok', _g_gok, 1., pay=120); b.restore(); b.save(); kamera(b, cx, cy, z); bolge(b, 'gyer', _g_yer, -900, 480, 2900, 1300, .7); gen_sirt(b)
    # karşı sırt: Süleyman ile kızıllar bekler
    [er(b, 1700+130*i, 752+8*(i % 2)+10*i, .52, -1, t+i, 0., SUL, i+20, t, .0) for i in range(3)]; s_e.sancak(b, 1500, 760, .60, SUL, t, -1, ruz=1.3); atli(b, 'suleyman', 1440, 778, .62, -1, 0., 0., 0., at_=dict(col=YAGIZ, ortu=rgb('7a1f2a')), ifade=dict(bak=(.8, .1), gul=1.2, cat=.1), bin=dict(pelerin=rgb('8c1c28'), ruz=.8), t=t)
    kalan(b, t); [None for _ in ()]
    if t < T_ge(1): ucan(b, t)
    kl = sm(t, a-.3, a+.1)*(1-sm(t, T_ge(0)+.3, T_ge(1)+.5)); bx = kf(t, (T0(), (.8, 0)), (y+.5, (.8, 0)), (b_+.1, (.8, 0)), (b_+.55, (-.95, .12)), (y1('I14')+2, (-.95, .12))); sok = sm(t, T_ge(0)+.2, T_ge(1)+.2)
    hop = 5*abs(math.sin(t*2.1)); s_e.sancak(b, MX-150, MY-4, .98, MUS, t, 1, ruz=1.5) if False else None
    atli(b, 'musa', MX, MY+hop*.3, 1.0, 1, t*2., .10, 0., at_=dict(col=DORU, ortu=rgb('7a4a1c'), boyun=.06*kl, kulak=.5*sok), ifade=dict(cat=lerp(.8, .15, sok), kas=.1+.7*sok, bak=bx, goz=(1.+.18*sok)*kirp_goz(t, T0()+1., b_+.35, K4('gidiyorlardı')+.1)), bin=dict(pelerin=rgb('c98f1e'), ruz=1., dizgin=False, uzak=((27, 58), (67, 90)), kol_=((34, lerp(64, -6, kl)), (lerp(74, 118, kl), lerp(90, -70, kl))), elde=(lambda q, p: kilic_tut(q, p, (0, -130+lerp(64, -6, kl)), lerp(1.35, .62, kl), .95*sm(kl, .0, .45)+.02)) if kl > .01 else None), t=t)
    if t >= T_ge(1): ucan(b, t)
    b.restore(); kar_yagisi(b, t, 110, a=1., ruz=-150)
def gen_sirt(b): bolge(b, 'karsirt', sirt_, 900, 600, 2700, 1300, .8)
def sahne(t, S): b = Bez(S); kar_(b, t); return b, GECEKAR, None
kare = kareci(sahne)
