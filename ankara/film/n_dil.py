"""K09-K11: anlatıcının masası. İki resmin altında kroniğin sözü var; ortadaki çiçeği kendisi işledi. İplik Musa'ya çıkar. En sonda onu da örter."""
from ortak import *
from yardim import *
from s_h import kf, yama_say
from s_e1 import gen
from s_i import cicek
from s_a import satir
from s_k import koy_resim, isiksiz, kirpik
from n_geri import film_k
K = lambda s, son=False: ykel('K09', s, son)
K1 = lambda s, son=False: ykel('K11', s, son)
def T0(): return y0('K09')-1.35
def T_s(): return K('Süleyman')-.35                                                        # çiçek
def T_c(): return K('Kimi')-.10                                                           # sarı iplik yola çıkar
def T_by(): return K('Beylerini')-.15                                                     # boş kalan sofra
def T_kd(): return K('Sıra')-.05                                                          # Süleyman'ın resmi
def T_su(): return K('sustum')-.06                                                        # üstüne yama
def T_o(): return K("Musa'yı")-.10                                                             # hatıralar
def T_d(): return K('söylemeye')-.25                                                       # el gelir, durur
def T_k(): return y0('K11')-.02
PX, PY = 3080, 452                                                                         # Musa'nın resmi
def _masa(b):
    b.parca(dik(-20, -20, 4820, 1420), CIG, 'keten', 0, 1, 0, kal=.8, dokuH=.7); r = _r(301)
    for i in range(7): y = 60+200*i+r.uniform(-20, 20); b.kivrim([(-100+i*100, y), (1100, y+r.uniform(-30, 30)), (2300, y+r.uniform(-30, 30)), (3600, y+r.uniform(-30, 30)), (4900, y)], 60, 5)
def cam(t):
    k = [(T0(), (960, 540, 1.)), (T_s(), (960, 540, 1.05)), (K('köyden'), (960, 520, 1.62)), (T_c()+.1, (985, 520, 1.68)), (K("Musa'ydı")+.05, (PX, 500, 1.42)), (T_by()-.10, (PX, 500, 1.42)), (T_by()+.45, (PX, 500, 1.02)), (T_o()+.45, (PX, 500, .97)), (T_d(), (PX, 505, .99)), (K('varmadı'), (PX+20, 480, 1.34)), (T_k(), (PX+20, 474, 1.40)), (y1('K11')+2.2, (PX, 460, 1.52))]
    return kf(t, *k)
AN = [(-600, -196, 640, 400, lambda: ykel('C04', 'sarı')+.95, (.30, .10, .72, .92)), (-600, 246, 640, 400, lambda: y0('F08')+2.34, (.22, .22, .78, .98)), (600, -196, 640, 400, lambda: ykel('I13', 'çaldı')+.1, (.06, .06, .80, .98)), (600, 246, 640, 400, lambda: K_mut(), (.08, .10, .92, .96))]
SUL_AN = 437.0
AN += [(0, 0, 0, 0, lambda: ykel('J15', 'öldürttü')+1.4, (.10, .08, .90, .98)), (0, 0, 0, 0, lambda: SUL_AN, (.10, .08, .90, .98))]
def K_mut(): return ykel('J22', 'Musa')+.9
def t_an(i): return T_o()+.05+.34*i
_R = {}
def ani_(i, S):
    k = (i, round(S, 4))
    if k not in _R: x0, y0_, x1, y1_ = AN[i][5]; R = isiksiz(film_k(AN[i][4](), S), S); h, w = R[0].shape[:2]; _R[k] = [p[int(y0_*h):int(y1_*h), int(x0*w):int(x1*w)] for p in R]
    return _R[k]
def kronik(b, x, y, u, tohum):
    """Kroniğin satırı: kâğıt şerit açılır, söz sağdan sola yazılır."""
    if u <= 0: return
    w = 300*sm(u, 0, .45); b.parca(egri([(x-w, y-44, 's'), (x-w+14, y), (x-w, y+44, 's'), (x+w, y+44, 's'), (x+w-14, y), (x+w, y-44, 's')]), rgb('f3e6c4'), 'keten', 24, 10, 6, dokuH=.4); L = satir(x-250, x+262, y+4, tohum, .9); n = int(len(L)*sm(u, .3, 1.)+.99); [b.ip(egri(q, False), LACI, 6, 1., 5., .5) for q in L[:n]] if u > .3 else None
def musa_(b, t):
    """Resim: çerçeve içinde Musa, bize bakar."""
    x, y = PX, PY; q = dik(x-250, y-330, x+250, y+330, 10); b.parca(dik(x-268, y-348, x+268, y+348, 14), KIREM, 'kadife', 16, 12, 9); b.parca(q, rgb('e9c879'), 'atlas', 24, 12, 5); b.kordon(q, ALTIN, 8, met=.6); [gunes_(b, x+z*200, y+w*280, 26, ALTIN, KIREM, 10, 16) for z in (-1, 1) for w in (-1, 1)]
    b.save(); b.kirp(q); g = sm(t, T_o(), T_o()+.5); yarim(b, 'musa', x, y-60+3*math.sin(t*1.4), 1.22, 1, .02*math.sin(t*1.1), uz=520, bak=(.0, .0), goz=1.05*kirp_goz(t, K("Musa'ydı")+.35, T_o()+1.0, T_d()+1.3, T_k()-.75), kas=.35, cat=-.3, gul=.5+1.9*g, agiz=0.); b.restore()
def sahne(t, S):
    cx, cy, z = cam(t); sx = lambda x: (x-cx)*z+W/2; sy = lambda y: (y-cy)*z+H/2; b = Bez(S); b.save(); kamera(b, cx, cy, z); gen(b, 'dilmasa', _masa, 4800, 1400, .55, -300, -160)
    gi, gm, gk = K('İsa')-.35, K('Musa')-.30, K('kroniklerin')-.10; kr = [1., 1.]
    if cx < 2300:
        [kronik(b, x, 862, ln(t, gk+.18*i, gk+1.1+.18*i), 61+i) for i, x in enumerate((370, 1550))]
        Q = dik(700, 200, 1220, 760, 6); v = sm(t, T_s()-.05, T_s()+.45); b.dikis(Q, rgb('a58c58'), 24, 18, 5, .9*(1-v)) if v < 1 else None
        if v > 0: b.kat(v); b.parca(Q, rgb('fbf5e6'), 'keten', 14, 12, 7, dokuH=.6); b.dikis(dik(722, 222, 1198, 738, 6), KIZIL, 16, 12, 3.4, .9); b.restore()
        cicek(b, 960, 480, 1.12, ln(t, K('Süleyman')+.05, K('diyen', True)+.05), t)
    if cx > 1500: musa_(b, t)
    # sarı iplik: çiçeğin göbeğinden Musa'ya
    u = sm(t, T_c(), K("Musa'ydı")+.05); R = ornek([(975, 484), (1130, 400), (1330, 520), (1640, 420), (1980, 540), (2330, 430), (2600, 470), (PX-262, 452)], 160)
    if u > 0: b.ip(yol(R[:max(2, int(160*u))]), MUS, 13, 1., 9., .5); b.parca(daire(975, 484, 15), MUS, 'iplik', 50, 9, 9)
    b.restore(); A = b.dizi()
    for i, x, g in ((0, 370, kr[0]), (2, 1550, kr[1])):
        w, h = 560*z, 560*z; X, Y = sx(x), sy(480+70*(1-g))
        if g > 0 and X+w/2 > 0 and X-w/2 < W: A = koy_resim(A, kirpik(i, S, 1.), S, X-w/2, Y-h/2, w, h, a=g, t=t)
    if t < T_s()+.75: A = koy_resim(A, kirpik(1, S, 1.), S, sx(960)-280*z, sy(480)-280*z, 560*z, 560*z, ln(t, T_s()-.45, T_s()+.72), golge=1-ln(t, T_s()+.3, T_s()+.7), t=t)      # sofranın resmi soyulur
    for dx, ta, i in ((-600, T_by(), 4), (600, T_kd(), 5)):
        g = sm(t, ta, ta+.32)
        if g > 0 and t < T_o()+1.7: w, h = 660*z*(1+.2*(1-g)), 470*z*(1+.2*(1-g)); X, Y = sx(PX+dx), sy(PY+20); A = koy_resim(A, ani_(i, S), S, X-w/2, Y-h/2, w, h, a=min(1, g*2)*(1-sm(t, T_o()+1.2, T_o()+1.7)), kal=14+50*(1-g), t=t)
    if t > T_su()-.1:
        V = Bez(S, saydam=True); V.save(); kamera(V, cx, cy, z); g = ln(t, T_su(), T_su()+.55); yama_say(V, PX+600, PY+60, 2, [min(g, .35)+.65*ln(g, .3, .65), ln(g, .6, 1.)], 520, 300, 23, h0=34, soz=False); V.restore(); A = ustune(A, V)
    for i, (dx, dy, w, h, _, _) in enumerate(AN[:4]):
        g = sm(t, t_an(i), t_an(i)+.30)
        if g > 0: w, h = w*z*(1+.25*(1-g)), h*z*(1+.25*(1-g)); X, Y = sx(PX+dx), sy(PY+dy); A = koy_resim(A, ani_(i, S), S, X-w/2, Y-h/2, w, h, a=min(1, g*2), kal=14+50*(1-g), t=t)
    U = Bez(S, saydam=True); U.save(); kamera(U, cx, cy, z)
    # çiçeği işleyen el, iğnesinde kızıl iplik
    a = K('Süleyman')+.05; c = K('diyen', True)+.05; gl = sm(t, a-.6, a)*(1-sm(t, c+.05, c+.7))
    if gl > 0:
        e = (t-a)*7.; r = 60+110*sm(t, a, c); ix, iy = 960+r*math.cos(e*.55-.6), 480+r*.9*math.sin(e*.55-.6); q = 1-gl; ix += 900*q; iy += 700*q; U.ip(egri([(960, 480), ((960+ix)/2+20, (480+iy)/2+46), (ix, iy)], False), SUL, 8, 1-q, 12., .5) if q < .5 else None
        igne(U, ix, iy-14*abs(math.sin(e*1.4)), 230, -.785, 13, (240, 234, 218), h=120, ip_=None); hx, hy = ix+150, iy+150; cig_kol(U, [(hx+1150, hy+900), (hx+470, hy+330), (hx+20, hy+16)], 170, 104, h=130, els=2.8, a=3.6)
    # son örtü: el gelir, durur; sonra kolayca iner
    if t > T_d():
        g = sm(t, T_d(), K('varmadı')-.1); ko = sm(t, T_k(), T_k()+.28); ck = sm(t, T_k()+1.25, T_k()+2.1); tr = (1-ko)*g*(4*math.sin(t*13)+3*math.sin(t*21)); X = lerp(lerp(PX+1500, PX+476, g), PX, ko); Y = lerp(lerp(1250, 330, g), 424, ko)+tr
        s1, s2 = ln(t, T_k()+.30, T_k()+.52), ln(t, T_k()+.66, T_k()+.88); U.save(); U.tasi(X, Y); U.olc(1+.08*(1-ko)); U.don(.12*(1-ko)); yama_say(U, 0, 0, 0, [1.], 400, 400, 9, h0=60-24*ko, soz=False); Q = ornek([(-14, -238), (2, -70), (6, 90), (16, 232)], 40); n = int(40*(.5*sm(s1)+.5*sm(s2)))      # Musa'nın yaması: tek ilmek, iki çekişte
        if n > 1: U.ip(yol(Q[:n]), rgb('b3202a'), 17, 1., 6., .6)
        U.restore(); q2 = sm(t, T_k()+.05, T_k()+.30); q = .5*sm(s1)+.5*sm(s2); ix, iy = lerp(X+140, X-14+30*q, q2), lerp(Y+90, Y-238+470*q, q2); ix += 1500*ck; iy += 900*ck; hx, hy = ix+140, iy+140
        igne(U, ix, iy, 210, -.785, 13, (240, 234, 218), h=150, ip_=None); cig_kol(U, [(hx+1150, hy+900), (hx+470, hy+330), (hx+24, hy+30)], 170, 104, h=140, els=2.8, a=3.6)
    U.restore(); return ustune(A, U), CIG_L, None
kare = kareci(sahne)
def olay(): a = K('Süleyman')+.05; return [(T_by(), 'resim', .5, .3), (T_kd(), 'resim', .5, .3), (T_su()+.05, 'igne', .8, .2), (T_su()+.3, 'igne', .7, .2), (T_s()-.45, 'bez_kaldir', .6, .8), (K('kroniklerin'), 'kalem', .5, 1.2)]+[(a+.35*i, 'igne', .5, .2) for i in range(4)]+[(t_an(i), 'resim', .5, .3) for i in range(4)]+[(T_k(), 'bez_kaldir', .7, .4), (T_k()+.35, 'igne', .9, .2), (T_k()+.72, 'igne', .9, .2)]
