"""J11: iki kardeş karşı karşıya. Uzaktan ikisi, sonra tek tek yüzleri: gözler birbirini arar, denk gelmez. "Yazmıyor"da yine uzak."""
from ortak import *
from yardim import *
from s_h import kf
import film, gecisler, ulke
from ulke import zemin, SABAH_U
K = lambda s, son=False: ykel('J11', s, son)
def T0(): return y0('J11')-1.2
def T1(): return K('Göz')-.35
def T2(): return K('bir')-.30
def T3(): return K('Yazmıyor')-.25
_Z = {}
def _uzak(t, S):
    """Eski kare: tarlada el sıkışır gibi yakın ama birbirine bakmayan iki kardeş."""
    a, b = z_('J11'), s_('J11'); q = a-.25+(t-T0())*.55 if t < T1()+.8 else b-.35+.35*(t-T3()); return film.eski_kare(q, S, 's_j')
def _yakin(kim, t, S):
    """Omuz üstünden yüz. Arkada ülke bulanık değil, yalnız geniş ve sakin."""
    m = kim == 'musa'; u = (t-(T1() if m else T2())); k = (1500 if m else 2300, 760, 1.55+.012*u); q = round(u*15) if False else 0; key = (kim, S)
    b = Bez(S); A, _ = zemin(S, k, 409.4, 1., 0., (1, 1, 1), cerceve=False, catlakli=False); U = Bez(S, saydam=True); U.save(); z = 1+.012*u; kamera(U, 960, 540, z)
    if m: g = kf(t, (T1(), (.15, .85)), (K('göze')-.25, (.15, .85)), (K('göze')+.05, (.95, .0)), (K('mi')+.1, (.95, .0)), (K('mi')+.4, (.55, .75))); ot_, x, yo, ox, on = 'mehmed', 760, 1, 1790, -1; sk = dict(cat=-.35, kas=.35+.25*sm(t, K('göze')-.2, K('göze')+.1), agiz=0.)
    else: g = kf(t, (T2(), (.75, .15)), (K('dediler')-.2, (.75, .15)), (K('dediler')+.1, (.1, .9)), (9e9, (.1, .9))); ot_, x, yo, ox, on = 'musa', 1160, -1, 130, 1; sk = dict(cat=-.15, kas=.3, agiz=.20*math.sin(math.pi*ln(t, K('şey')-.1, K('dediler')-.05)))
    yarim(U, kim, x, 400+3*math.sin(t*1.5), 1.62, yo, .02*math.sin(t*1.1)+(.05 if g[1] > .5 else 0)*yo, uz=760, bak=g, goz=1.02*kirp_goz(t, (T1() if m else T2())+.55, (T1() if m else T2())+1.9), gul=-.1, **sk)
    if m: dikis5(U, (510, 742), (470, 868), 92, 2.2, 60)                                    # dikişli kol burada da görünür
    U.save(); U.tasi(ox+(-6 if m else 6)*u, 520); yarim(U, ot_, 0, 0, 2.3, on, .03, uz=760, bak=(.55, .80), goz=.60, kas=.45, cat=-.25, agiz=0); U.restore(); U.restore()
    return isikla(ustune(A, U), SABAH_U, 0., S)
def kare(t, S):
    C = [(T1(), 'musa'), (T2(), 'mehmed'), (T3(), None)]
    def ham(i, t): return _uzak(t, S) if i < 0 or C[i][1] is None else _yakin(C[i][1], t, S)
    i = max([j for j, c in enumerate(C) if t >= c[0]]+[-1])
    return ham(i, t)
def olay(): return []
