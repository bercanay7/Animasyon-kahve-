"""Fırça yardımcıları: tel demetleri, tarama, kontur."""
from lake import *
def demet(K, U, n, r, dag=.02, boy=(.75, 1.05), dal=3., w=(1.6, 2.6), uc=.4, yay=0.):
    """K kök eğrisinden U uç eğrisine akan n fırça teli; her tel ucu incelen dolu yol. Komşu teller birlikte kıvrılır."""
    A, B = ornek(K, 64), ornek(U, 64); L = []; f = r.uniform(0, 6.28, 3)
    for i in range(n):
        u = min(.999, max(0, (i+r.uniform(0, 1))/n)); j = u*63; a = A[int(j)]*(1-j % 1)+A[min(63, int(j)+1)]*(j % 1); v = min(.999, max(0, u+r.normal(0, dag))); k = v*63; e = B[int(k)]*(1-k % 1)+B[min(63, int(k)+1)]*(k % 1)
        e = a+(e-a)*r.uniform(*boy); d = e-a; q = max(1e-6, math.hypot(*d)); g = dal*(.8*math.sin(u*17+f[0])+.5*math.sin(u*41+f[1])+.35*r.normal()); n_ = np.array([-d[1], d[0]])/q; v_ = np.linspace(0, 1, 13)[:, None]; Q = a+d*v_+n_*(yay*q*4*v_*(1-v_)+g*(1.9*np.sin(math.pi*v_)*(1-.45*v_))); L.append(serit(Q, np.linspace(r.uniform(*w), uc, 13)))
    return topla(L)
def fir(b, p, col, a=1.): b.C.drawPath(p, skia.Paint(AntiAlias=True, Color=renk(col, a)))
def tara(b, K, U, n, col=None, w=1.5, a=.8, tohum=1, boy=(.6, 1.), dag=.01, dal=1.5, h=.35):
    """Paralel ince tarama: col None ise altın."""
    p = demet(K, U, n, rg(tohum, n), dag, boy, dal, (w*.8, w*1.3))
    if col is None: b.altin(p, a=a, dolu=True, h=h)
    else: fir(b, p, col, a)
def kontur(b, P, w=2.6, col=UMBER, a=.95): fir(b, ince(P, w, 26, .55), col, a)
__all__ = [n for n in globals() if not n.startswith('__')]
