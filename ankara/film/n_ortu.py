"""K07: örtmenin nasıl yapıldığı. Kelime, üstüne yama, yamanın üstüne en güzel resim: üç kez. Aşağıda dördüncüsü: filin yarıda kestiği söz; iplik kopar, gerisini izleyici diker. Son kare n_dil'in ilk karesidir."""
from ortak import *
from yardim import *
from s_h import kf, yama_say
from s_e1 import gen
from s_a import satir
from s_k import koy_resim, isiksiz, kirpik
from n_geri import film_k
from n_dil import _masa
K = lambda s, son=False: ykel('K07', s, son)
def T0(): return y0('K07')-1.15
KX, KY, KW = (370, 960, 1550), 480, 560                                                    # n_dil'in kartları
FX, FY, FW, FH = 960, 1392, 1060, 596                                                      # filin resmi
IY = 1812                                                                                  # kopan satır
def t_y(i): return (K('üç'), K('kez'), K('örttüm')+.06)[i]-.10                             # yamalar
def t_r(i): return (K('her')-.05, K('en güzel')-.18, K('resmi')-.12)[i]                    # resimler
def T_f(): return K('Savaşta')-.62                                                         # kamera aşağı iner
def T_ko(): return K('yarıda')+.05                                                         # iplik kopar
def T_se(): return K('sen')-.10                                                            # iğne izleyiciye uzanır
def T_ge(): return K('Bunlarda')-.55                                                           # kamera açılır
def cam(t): return kf(t, (T0(), (960, 500, 1.06)), (t_y(2)+.2, (960, 490, 1.12)), (T_f(), (960, 480, 1.04)), (T_f()+1.0, (FX, 1528, 1.05)), (T_ko(), (FX, 1532, 1.08)), (T_se()+.1, (FX, 1540, 1.10)), (T_ge(), (FX, 1544, 1.12)), (T_ge()+1.35, (960, 520, .97)), (K('benim')+.1, (960, 516, 1.02)), (y0('K09')-1.35, (960, 540, 1.)))
def fil_an(t):
    """Fil sahnesinin saati: borunun sözü kestiği an, "yarıda"ya denk gelir."""
    u = t-T_ko(); return y1('E04')+(u if u < .5 else .5+.6*(1-math.exp(-.36*(u-.5))))     # yavaşlar, bir sonraki sahneye varmadan durur
_F = {}
def fil_(t, S):
    k = (round(fil_an(t)*600), round(S, 4))                                           # yavaşlarken de her kare yeni: adım adım yürümez
    if k not in _F: _F.clear(); _F[k] = isiksiz(film_k(k[0]/600, S, False), S)
    return _F[k]
def soz(b, x, y): yazi(b, 'öldürdüler', x, y+26, 92, rgb('6b1b26'))                         # K05'te üstü açılan kelime
def sahne(t, S):
    cx, cy, z = cam(t); b = Bez(S); b.save(); kamera(b, cx, cy, z)
    if z < .95: [(b.save(), b.tasi(-1500, y), gen(b, 'dilmasa', _masa, 4800, 1400, .55, -300, -160), b.restore()) for y in (1190, 0)]
    gen(b, 'dilmasa', _masa, 4800, 1400, .55, -300, -160)
    if cy+540/z > 1240: b.save(); b.tasi(0, 1190); gen(b, 'dilmasa', _masa, 4800, 1400, .55, -300, -160); b.restore()
    for i, x in enumerate(KX):
        Q = dik(x-KW/2, KY-KW/2, x+KW/2, KY+KW/2, 6); acik = ln(t, t_r(i), t_r(i)+.5)
        if acik >= 1: continue
        b.dikis(Q, rgb('a58c58'), 24, 18, 5, .85); soz(b, x, KY); g = ln(t, t_y(i), t_y(i)+.26); w = ln(t, t_y(i)+.14, t_y(i)+.50)
        if g > 0: yama_say(b, x, KY+4, 3-i, [min(g, .35)+w*.65, ln(w, .3, .8), ln(w, .5, 1.)][:3-i], 452, 214, 21+i, h0=30, soz=False)      # 3, 2, 1 ilmek: filmdeki sayı
    # fil satırı: iplik sağdan sola yürür, boru sözü keser
    if cy+540/z > IY-120:
        kp = sm(t, T_ko(), T_ko()+.16); L = ornek([(FX+520-13*i, IY+13*math.sin(i*.9)*(.5+.5*math.sin(i*.23))) for i in range(81)], 240); yr = ln(t, T_f()+.5, T_ko()); n = max(3, int(122*yr)); sar = 40*kp*math.exp(-3.2*max(0, t-T_ko()))
        P = L[:n].copy()
        if kp > 0: q = np.linspace(0, 1, 16); P[-16:, 1] += q**2*(70*kp+sar*math.sin((t-T_ko())*17)); P[-16:, 0] += 34*q**2*kp
        b.ip(yol(P), rgb('6b1b26'), 16, 1., 8., .6); gv = sm(t, T_se()+.25, K('tamamlamıştın', True)-.05); m = int(gv*112)
        b.dikis(yol(L[126:]), rgb('b7a06c'), 22, 17, 5, .7*sm(t, T_ko()+.1, T_ko()+.6))           # sözün boş kalan yeri
        if m > 2: b.ip(yol(L[126:126+m]), rgb('f6c65a'), 16, 1., 8., .6)
    b.restore(); A = b.dizi(); sx = lambda x: (x-cx)*z+W/2; sy = lambda y: (y-cy)*z+H/2
    for i, x in enumerate(KX):
        g = ln(t, t_r(i), t_r(i)+.55)
        if g > 0 and sy(KY+KW/2) > -20:                                                    # resim yamanın içinden açılır
            e = 1-(1-g)**3; e += .05*math.sin(math.pi*g); w = KW*z*lerp(.30, 1, e); h = KW*z*lerp(.12, 1, e); A = koy_resim(A, kirpik(i, S, 1.), S, sx(x)-w/2, sy(KY)-h/2, w, h, a=min(1, g*4), kal=14+46*(1-e), t=t)
    if sy(FY-FH/2) < H:
        g = sm(t, T_f()+.15, T_f()+.75); sars = 9*math.exp(-4*max(0, t-T_ko()))*math.sin((t-T_ko())*46)*(t > T_ko()); w, h = FW*z, FH*z; A = koy_resim(A, fil_(t, S), S, sx(FX)-w/2+sars, sy(FY)-h/2+60*(1-g), w, h, a=g, kal=16+30*(1-g), t=t)
    U = Bez(S, saydam=True); U.save(); kamera(U, cx, cy, z)
    # yamaları diken iğne; sonra kopan ipin ucunda, izleyiciye sapından uzatılan iğne
    if t < t_r(0)+.1:
        i = 0 if t < t_y(1)-.08 else 1 if t < t_y(2)-.08 else 2; a = t_y(i); q = sm(t, a-.30, a+.12); xa = KX[max(0, i-1)]+150 if i else KX[0]+620; x = lerp(xa, KX[i]-120, q)+270*ln(t, a+.14, a+.50); y = KY+20-150*math.sin(math.pi*q)*(q < 1)-46*abs(math.sin(ln(t, a+.14, a+.50)*3*math.pi)); k = sm(t, t_y(2)+.5, t_r(0)+.1); x += 1300*k; y += 760*k
        igne(U, x, y, 250, -.785, 13, (240, 234, 218), h=130, ip_=None); hx, hy = x+165, y+165; cig_kol(U, [(hx+1150, hy+900), (hx+470, hy+330), (hx+20, hy+16)], 170, 104, h=140, els=2.8, a=3.6)
    v = sm(t, T_se()-.25, T_se()+.30); k = sm(t, T_ge()-.15, T_ge()+.45)
    if v > 0 and k < 1:
        L = [(FX+520-13*i) for i in range(81)]; gv = sm(t, T_se()+.25, K('tamamlamıştın', True)-.05); X = FX-24-484*gv; Y = IY+16-26*abs(math.sin(gv*math.pi*4)); X, Y = lerp(X+700, X, v)-200*k, lerp(Y+620, Y, v)+500*k
        U.ip(egri([(X+150, Y+150), (X+250, Y+40), (X+330, Y+130), (X+430, Y+60)], False), rgb('f6c65a'), 10, 1., 9., .6); igne(U, X, Y, 215, -.785, 14, (244, 238, 222), h=150, ip_=None)      # bu iğneyi kimse tutmaz: el izleyicinin
    U.restore(); return ustune(A, U), CIG_L, None
kare = kareci(sahne)
def olay(): return [(t_y(i)+.05, 'igne', .8, .25) for i in range(3)]+[(t_r(i), 'bez_kaldir', .6, .5) for i in range(3)]+[(T_f(), 'kamera', .5, .8), (T_ko()-.02, 'boru_kisa', 1., 1.2), (T_ko(), 'iplik_kop', .8, .3)]+[(T_se()+.3+.24*i, 'igne', .7, .2) for i in range(4)]
